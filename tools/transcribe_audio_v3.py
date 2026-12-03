#!/usr/bin/env python
"""Transcribe a Korean lecture recording to Markdown (faster-whisper large-v3, v2 method).
v3 = v2 + --base-terms / --prompt-intro so the hotword list is not locked to the VLA lecture vocabulary
(v2's BASE_TERMS biased a World-Model/Memory lecture towards VLA/RL terms).

Usage: python tools/transcribe_audio_v3.py <audio> <out.md> [--vocab-from <slides.pdf>]
           [--base-terms "a,b,c"] [--prompt-intro "..."] [--title "..."] [--date YYYY-MM-DD] [--model large-v3] [--compute-type float16]
           [--workdir DIR] [--no-rescue]

Differences from tools/transcribe_audio.py (HF pipeline, chunk_length_s=30):
  * faster-whisper sequential long-form decoding (no pipeline chunk mode)
  * beam 5, temperature fallback, condition_on_previous_text=False, Silero VAD,
    no_speech / compression-ratio / log-prob thresholds, hallucination_silence_threshold
  * domain vocabulary (built from the slide PDF + a base list) passed as `hotwords`
    (applied to every 30 s window; initial_prompt would only reach the first window)
  * ffmpeg 16 kHz mono + 80 Hz highpass + fixed gain (soft limiter) pre-processing
  * logged hallucination filter, loop removal, VAD/transcript coverage check and a
    VAD-off, gain-boosted re-transcription of every >30 s transcript gap
Side files next to <out.md>: <out>.segments.json (raw segments), <out>.log.json (decisions).
Never overwrites an existing output file.
"""
import argparse, json, os, re, subprocess, sys, tempfile, time, zlib
from collections import Counter
from pathlib import Path

import numpy as np

# ---- make CUDA 12 / cuDNN 9 DLLs (shipped with torch or nvidia-* wheels) visible on Windows ----
def _add_cuda_dlls():
    import importlib.util
    dirs = []
    spec = importlib.util.find_spec("torch")
    if spec and spec.submodule_search_locations:
        dirs.append(os.path.join(list(spec.submodule_search_locations)[0], "lib"))
    for sp in sys.path:
        nv = os.path.join(sp, "nvidia")
        if os.path.isdir(nv):
            for sub in os.listdir(nv):
                dirs.append(os.path.join(nv, sub, "bin"))
    for d in dirs:
        if os.path.isdir(d):
            try:
                os.add_dll_directory(d)
            except (AttributeError, OSError):
                pass
            os.environ["PATH"] = d + os.pathsep + os.environ.get("PATH", "")

_add_cuda_dlls()
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

BASE_TERMS = [
    "VLA", "VLM", "RL token", "imitation learning", "reinforcement learning", "fine-tuning",
    "pi0", "OpenVLA", "RT-2", "action chunk", "flow matching", "diffusion", "actor", "critic",
    "TD3", "SAC", "PPO", "HIL-SERL", "Gemma", "PaliGemma", "SigLIP", "ViT", "LLaVA", "Qwen",
    "tokenizer", "encoder", "decoder", "projector", "embedding", "WAM", "Fast-WAM", "LLM",
    "vision encoder", "Q-function", "replay buffer", "KV cache",
]
STOP = set("""the of and to in is for with that this on as an are be it by or from at which can
we our not more also each have has was were their its into than then these those such when
only all one two use used using based given may will new per via any other both over under
about between during after before while what how why where who whom whose if so but""".split())

HALLUCINATIONS = [  # known Whisper(ko) silence/boundary hallucinations; only dropped under the rules in classify()
    r"예수님의 이름으로", r"MBC\s*뉴스", r"김성현입니다", r"시청해\s*주셔서", r"구독", r"좋아요",
    r"자막\s*(제공|제작|by)", r"한글\s*자막", r"다음\s*(영상|시간)에서\s*만나", r"알림\s*설정",
    r"영상\s*시청", r"감사합니다\.?$", r"아멘",
]
HALL_RE = re.compile("|".join(HALLUCINATIONS))


def fmt_ts(sec):
    sec = int(sec)
    h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def run(cmd):
    subprocess.run(cmd, check=True)


def preprocess(src, dst):
    """16 kHz mono + 80 Hz highpass (ffmpeg), then a fixed gain (p90 of 1 s RMS -> -26 dBFS, 0..+20 dB) with a soft limiter.
    loudnorm/dynaudnorm were tried and made Silero VAD drop quiet speech (loud transients dominate), so plain gain is used."""
    import wave
    tmp = Path(str(dst) + ".hp.wav")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vn", "-ac", "1", "-ar", "16000",
         "-af", "highpass=f=80", "-c:a", "pcm_s16le", str(tmp)])
    x = read_wav(tmp)
    sec = x[:len(x) // 16000 * 16000].reshape(-1, 16000)
    db = 20 * np.log10(np.sqrt((sec ** 2).mean(1)) + 1e-9)
    gain_db = float(np.clip(-26 - np.percentile(db, 90), 0, 20))
    y = x * 10 ** (gain_db / 20)
    a = np.abs(y)
    y = np.where(a > 0.8, np.sign(y) * (0.8 + 0.2 * np.tanh((a - 0.8) / 0.2)), y)
    with wave.open(str(dst), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    tmp.unlink()
    return gain_db


def read_wav(path):
    import wave
    with wave.open(str(path), "rb") as w:
        d = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
    return d.astype(np.float32) / 32768.0


def build_vocab(pdf, base=None):
    """Frequent English technical terms from the slide PDF (PyMuPDF) + base terms (default BASE_TERMS)."""
    terms = list(BASE_TERMS if base is None else base)
    if pdf:
        import fitz
        text = " ".join(p.get_text() for p in fitz.open(pdf))
        cnt = Counter()
        for m in re.finditer(r"\b[A-Za-z][A-Za-z0-9]*(?:[-\.][A-Za-z0-9]+)*\b", text):
            w = m.group(0).strip(".")
            if len(w) < 2 or w.lower() in STOP:
                continue
            # keep acronyms / CamelCase / hyphenated / digit-containing names, plus frequent capitalised words
            if re.search(r"[A-Z]{2,}|[a-z][A-Z]|-|\d", w) or w[0].isupper():
                cnt[w] += 1
        seen = {t.lower() for t in terms}
        for w, n in cnt.most_common(80):
            if n >= 2 and w.lower() not in seen:
                terms.append(w); seen.add(w.lower())
    return terms


PROMPT_INTRO = "이 강의는 멀티모달 모델, 비전 언어 액션 모델을 다루며, "


def build_prompt(terms, tokenizer=None, max_tokens=200):
    """Korean sentence mixing the terms; shrink until it fits max_tokens."""
    for n in range(len(terms), 5, -1):
        t = terms[:n]
        s = (PROMPT_INTRO + ", ".join(t[:-1]) + ", " + t[-1] +
             " 같은 용어가 나옵니다.")
        if tokenizer is None or len(tokenizer.encode(" " + s)) <= max_tokens:
            return s
    return s


def zratio(t):
    b = t.encode("utf-8")
    return len(b) / max(1, len(zlib.compress(b)))


def norm(t):
    return re.sub(r"\W+", "", t)


def classify_halluc(seg, speech, dur):
    """Return a reason string if seg is a known hallucination in silence / at a file boundary, else None."""
    t = seg["text"].strip()
    if not HALL_RE.search(t):
        return None
    # fraction of segment overlapping VAD speech
    ov = sum(max(0.0, min(seg["end"], e) - max(seg["start"], s)) for s, e in speech)
    frac = ov / max(1e-6, seg["end"] - seg["start"])
    boundary = seg["start"] < 8 or seg["end"] > dur - 10
    short = len(norm(t)) <= 40
    if (seg["no_speech_prob"] > 0.5 or frac < 0.3 or boundary) and short:
        return f"phrase match; no_speech={seg['no_speech_prob']:.2f} vad_overlap={frac:.2f} boundary={boundary}"
    return None


def drop_loops(segs, log, min_run=3):
    out, i = [], 0
    while i < len(segs):
        j = i
        while j + 1 < len(segs) and norm(segs[j + 1]["text"]) == norm(segs[i]["text"]) and norm(segs[i]["text"]):
            j += 1
        if j - i + 1 >= min_run:
            out.append(segs[i])
            for s in segs[i + 1:j + 1]:
                log.append({"type": "loop", "t": fmt_ts(s["start"]), "text": s["text"]})
        else:
            out.extend(segs[i:j + 1])
        i = j + 1
    return out


def drop_degenerate(segs, log):
    out = []
    for s in segs:
        t = s["text"]
        if len(t) > 40 and zratio(t) > 3.0:
            log.append({"type": "degenerate(zlib>3)", "t": fmt_ts(s["start"]), "text": t[:120]})
        else:
            out.append(s)
    return out


def paragraphs(segs, target=420, gap=3.0):
    paras, cur = [], []
    for s in segs:
        if cur:
            chars = sum(len(x["text"]) for x in cur)
            g = s["start"] - cur[-1]["end"]
            if (g >= gap and chars >= 150) or (chars >= target and re.search(r"[.?!요다까죠]$", cur[-1]["text"].strip())):
                paras.append(cur); cur = []
        cur.append(s)
    if cur:
        paras.append(cur)
    return paras


def union_len(segs):
    iv = sorted((s["start"], s["end"]) for s in segs)
    tot, cs, ce = 0.0, None, None
    for a, b in iv:
        if ce is None or a > ce:
            if ce is not None:
                tot += ce - cs
            cs, ce = a, b
        else:
            ce = max(ce, b)
    return tot + (ce - cs if ce is not None else 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio"); ap.add_argument("out")
    ap.add_argument("--vocab-from"); ap.add_argument("--title", default="")
    ap.add_argument("--date", default=""); ap.add_argument("--model", default="large-v3")
    ap.add_argument("--compute-type", default="float16")
    ap.add_argument("--workdir"); ap.add_argument("--no-rescue", action="store_true")
    ap.add_argument("--base-terms", help="comma-separated hotword list replacing BASE_TERMS")
    ap.add_argument("--prompt-intro", help="Korean intro of the hotword sentence (ends with ', ')")
    a = ap.parse_args()
    global PROMPT_INTRO
    if a.prompt_intro:
        PROMPT_INTRO = a.prompt_intro
    out = Path(a.out)
    if out.exists():
        sys.exit(f"refusing to overwrite {out}")
    work = Path(a.workdir or tempfile.mkdtemp(prefix="tx2_"))
    work.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    wav = work / (Path(a.audio).stem[:20].encode("ascii", "ignore").decode() or "audio")
    wav = wav.with_suffix(".wav")
    print("[1] preprocess", flush=True)
    gain_db = preprocess(a.audio, wav)
    print(f"    gain {gain_db:.1f} dB", flush=True)
    audio = read_wav(wav)
    dur = len(audio) / 16000
    print(f"    duration {dur:.1f}s", flush=True)

    from faster_whisper import WhisperModel
    from faster_whisper.vad import VadOptions, get_speech_timestamps
    model = WhisperModel(a.model, device="cuda", compute_type=a.compute_type)
    terms = build_vocab(a.vocab_from, [t.strip() for t in a.base_terms.split(",") if t.strip()] if a.base_terms else None)
    tok = None
    try:
        from faster_whisper.tokenizer import Tokenizer
        tok = Tokenizer(model.hf_tokenizer, True, task="transcribe", language="ko")
    except Exception:
        pass
    prompt = build_prompt(terms, tok)
    print("[2] prompt:", prompt, flush=True)

    vad = dict(threshold=0.3, min_silence_duration_ms=700, speech_pad_ms=300, min_speech_duration_ms=250)
    speech = [(c["start"] / 16000, c["end"] / 16000) for c in get_speech_timestamps(audio, VadOptions(**vad))]
    speech_dur = sum(e - s for s, e in speech)
    print(f"[3] VAD speech {speech_dur:.0f}s of {dur:.0f}s", flush=True)

    def decode(x, use_vad, offset=0.0, label=""):
        gen, info = model.transcribe(
            x, language="ko", task="transcribe", beam_size=5, best_of=5,
            temperature=(0.0, 0.2, 0.4, 0.6), condition_on_previous_text=False,
            vad_filter=use_vad, vad_parameters=vad if use_vad else None,
            no_speech_threshold=0.6, compression_ratio_threshold=2.4, log_prob_threshold=-1.0,
            hallucination_silence_threshold=2.0, word_timestamps=True,
            hotwords=prompt, suppress_blank=True)
        segs = []
        for s in gen:
            segs.append(dict(start=s.start + offset, end=s.end + offset, text=s.text.strip(),
                             avg_logprob=s.avg_logprob, no_speech_prob=s.no_speech_prob,
                             compression_ratio=s.compression_ratio))
            if label == "main" and len(segs) % 20 == 0:
                print(f"    {fmt_ts(s.end)} / {fmt_ts(dur)}  ({time.time()-t0:.0f}s elapsed)", flush=True)
        return segs

    print("[4] transcribe", flush=True)
    raw = decode(audio, True, 0.0, "main")
    Path(str(out) + ".segments.json").write_text(json.dumps(raw, ensure_ascii=False, indent=1), "utf-8")

    log = {"prompt": prompt, "vad": vad, "dropped": [], "gaps": [], "elapsed_main_s": time.time() - t0}
    drops = []
    kept = []
    for s in raw:
        if not s["text"]:
            continue
        r = classify_halluc(s, speech, dur)
        if r:
            drops.append({"type": "hallucination", "t": fmt_ts(s["start"]), "text": s["text"], "why": r})
        else:
            kept.append(s)
    kept = drop_loops(kept, drops)
    kept = drop_degenerate(kept, drops)

    # ---- coverage + gap rescue ----
    def find_gaps(segs):
        pts = [0.0] + [x for s in segs for x in (s["start"], s["end"])] + [dur]
        g = []
        prev_end = 0.0
        for s in segs:
            if s["start"] - prev_end > 30:
                g.append((prev_end, s["start"]))
            prev_end = max(prev_end, s["end"])
        if dur - prev_end > 30:
            g.append((prev_end, dur))
        return g

    for (g0, g1) in find_gaps(kept):
        a0, a1 = max(0, g0 - 2), min(dur, g1 + 2)
        span = audio[int(a0 * 16000):int(a1 * 16000)]
        rms_db = 20 * np.log10(np.sqrt(np.mean(span ** 2)) + 1e-9)
        peak = float(np.max(np.abs(span))) + 1e-6
        boosted = np.clip(span * min(30.0, 0.7 / peak), -1, 1)
        rec = decode(boosted, False, a0, "gap") if not a.no_rescue else []
        good = []
        for s in rec:
            if not s["text"]:
                continue
            if classify_halluc(s, speech, dur) or HALL_RE.search(s["text"]) or zratio(s["text"]) > 2.4 and len(s["text"]) > 40:
                drops.append({"type": "gap-rescan hallucination", "t": fmt_ts(s["start"]), "text": s["text"]})
            elif s["no_speech_prob"] < 0.6 and s["start"] >= g0 - 1 and s["end"] <= g1 + 1:
                good.append(s)
        log["gaps"].append({"span": f"{fmt_ts(g0)}-{fmt_ts(g1)}", "start": g0, "end": g1, "rms_dbfs": round(float(rms_db), 1),
                            "rescan_segments": len(rec), "inserted": len(good),
                            "rescan_text": " / ".join(s["text"] for s in rec)[:600]})
        kept.extend(good)
    kept.sort(key=lambda s: s["start"])

    log["dropped"] = drops
    log["speech_vad_s"] = speech_dur
    log["transcript_cover_s"] = union_len(kept)
    log["segments"] = len(kept)
    log["chars"] = sum(len(s["text"]) for s in kept)
    log["residual_gaps_gt30s"] = [f"{fmt_ts(x)}-{fmt_ts(y)}" for x, y in find_gaps(kept)]
    log["elapsed_total_s"] = time.time() - t0

    # ---- markdown ----
    m, s_ = int(dur // 60), int(dur % 60)
    head = [f"# {a.title or Path(a.audio).stem} — 강의 녹취 스크립트 (v2)"]
    if a.date:
        head.append(f"- 강의일: {a.date}, {m}분 {s_}초")
    head += [f"- 원본 파일: `{Path(a.audio).name}`",
             f"- 출처: faster-whisper {a.model} ({a.compute_type}) 자동 전사 v2 — 순차 long-form 디코딩(beam 5, temperature fallback, "
             f"condition_on_previous_text=False), Silero VAD(threshold {vad['threshold']}, min_silence {vad['min_silence_duration_ms']}ms, "
             f"pad {vad['speech_pad_ms']}ms), ffmpeg 16kHz mono + highpass 80Hz + 고정 게인 {gain_db:.0f}dB(소프트 리미터), 슬라이드 기반 용어 힌트(hotwords) 적용. "
             "**오탈자·오인식 가능성 있음**, 원문 그대로 보존 (용어 사후 치환 없음)",
             f"- 환각 처리: 침묵·파일 경계의 알려진 환각 문구/3회 이상 반복 {len(drops)}건 제거 (목록은 transcription_v2_report.md)",
             "", "---", ""]
    body = []
    for p in paragraphs(kept):
        body.append(fmt_ts(p[0]["start"]))
        body.append(" ".join(x["text"] for x in p))
        body.append("")
    out.write_text("\n".join(head + body), "utf-8")
    Path(str(out) + ".log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), "utf-8")
    print(f"done: {out}  ({time.time()-t0:.0f}s)  dropped={len(drops)} chars={log['chars']}", flush=True)


if __name__ == "__main__":
    main()
