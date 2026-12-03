#!/usr/bin/env python
"""Transcribe a Korean lecture recording to a Markdown script (Whisper, HF transformers).

Usage: python tools/transcribe_audio.py <audio> <out.md> [--model openai/whisper-large-v3]
                                         [--title "..."] [--date YYYY-MM-DD]

Output format follows Multimodal/Week10/week10_lecture_transcript.md:
header bullets, '---', then paragraphs headed by an MM:SS / H:MM:SS timestamp line.
Never overwrites an existing output file.
"""
import argparse, re, subprocess, sys, tempfile, time, wave
from collections import Counter
from pathlib import Path

import numpy as np


def to_wav(src, dst):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src),
                    "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", str(dst)], check=True)


def load_wav(path):
    with wave.open(str(path), "rb") as w:
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
    return data.astype(np.float32) / 32768.0


def fmt_ts(sec):
    sec = int(sec)
    h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def remove_loops(segs, min_run=3):
    """Drop segments that repeat the same text min_run+ times in a row (keep the first)."""
    out, removed, i = [], 0, 0
    norm = lambda t: re.sub(r"\W+", "", t)
    while i < len(segs):
        j = i
        while j + 1 < len(segs) and norm(segs[j + 1][2]) == norm(segs[i][2]):
            j += 1
        run = j - i + 1
        if run >= min_run:
            out.append(segs[i]); removed += run - 1
        else:
            out.extend(segs[i:j + 1])
        i = j + 1
    return out, removed


def remove_inner_loops(text, min_run=3):
    """Collapse a sentence/phrase repeated min_run+ times consecutively inside one segment."""
    pat = re.compile(r"(.{4,}?)(?:\s*\1){%d,}" % (min_run - 1))
    new, n = pat.subn(r"\1", text)
    return new, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio"); ap.add_argument("out")
    ap.add_argument("--model", default="openai/whisper-large-v3")
    ap.add_argument("--title", default=None)
    ap.add_argument("--date", default=None)
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--block", type=int, default=60, help="seconds per timestamped paragraph")
    a = ap.parse_args()

    audio, out = Path(a.audio), Path(a.out)
    if out.exists():
        sys.exit(f"refusing to overwrite existing {out}")
    import torch
    from transformers import pipeline

    t0 = time.time()
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / "a.wav"
        to_wav(audio, wav)
        samples = load_wav(wav)
    dur = len(samples) / 16000
    print(f"audio {dur:.0f}s; loading {a.model}", flush=True)

    pipe = pipeline("automatic-speech-recognition", model=a.model,
                    dtype=torch.float16, device="cuda", chunk_length_s=30)
    res = pipe({"raw": samples, "sampling_rate": 16000}, batch_size=a.batch,
               return_timestamps=True,
               generate_kwargs={"language": "korean", "task": "transcribe"})

    segs = []
    for c in res["chunks"]:
        s, e = c["timestamp"]
        s = 0.0 if s is None else s
        t = c["text"].strip()
        if t:
            segs.append((s, e, t))
    segs, removed = remove_loops(segs)
    fixed = []
    for s, e, t in segs:
        t2, n = remove_inner_loops(t)
        removed += n
        fixed.append((s, e, t2))
    segs = fixed

    blocks, cur, start = [], [], 0.0
    for s, e, t in segs:
        if cur and s - start >= a.block:
            blocks.append((start, cur)); cur = []
        if not cur:
            start = s
        cur.append(t)
    if cur:
        blocks.append((start, cur))

    m = re.search(r"week(\d+)", audio.name, re.I)
    title = a.title or (f"멀티모달 및 비디오 — Week {int(m.group(1))} 강의 녹취 스크립트" if m else f"{audio.stem} 강의 녹취 스크립트")
    mm, ss = int(dur // 60), int(dur % 60)
    lines = [f"# {title}"]
    if a.date:
        lines.append(f"- 강의일: {a.date}, {mm}분 {ss}초")
    lines += [f"- 원본 파일: `{audio.name}`",
              f"- 출처: {a.model} 자동 전사 (transformers ASR pipeline, fp16) — **오탈자·오인식 있음 (특히 영어 기술용어)**, 원문 그대로 보존",
              f"- 환각 방지: 동일 문장 3회 이상 연속 반복 {removed}건 제거",
              "", "---", ""]
    for st, ts in blocks:
        lines += [fmt_ts(st), "\n".join(ts), ""]
    out.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size} bytes), loops removed={removed}, wall={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
