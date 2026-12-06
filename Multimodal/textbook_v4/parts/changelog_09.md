# changelog_09: Chapter 09 (Audio-Video, Week 10) v4

## 산출물

- `Multimodal/textbook_v4/09_audio_video.md` (약 257 KB. 이전 판 182 KB의 약 1.4배)
- `Multimodal/textbook_v4/figures/09_p01.png` ~ `09_p43.png` (슬라이드 43쪽, `tools/render_slides.py`, 모두 700 KB 이하)
- 추가 시각 자료 63장 (본문 임베드): 슬라이드 크롭 25, 논문 그림 18, 직접 그린 도식 20
- `tools/v4_ch09_figs.py` (논문 그림, 슬라이드 크롭, matplotlib 도식 재생성; `paper|crops|diag|all`), `tools/v4_ch09_build.py` (parts/ch09_*.md를 조립하고 이전 판의 검증된 구간을 읽기 전용으로 가져옴), `tools/v4_ch09_verify.py` (검증)
- 조립 원본: `parts/ch09_00_...md` ~ `ch09_10_wrapup.md` (12개 조각)

## 임베드와 제외 쪽

- 임베드: p2-p42 = 41장 (모두 슬라이드 순서, 해당 설명 바로 위)
- 제외: **p1(표지)**, **p43(끝)**

## 이전 판(v3) 대비 새로 한 것

1. **`## 기초 다지기` 신설 (기초 1-10, 약 40 KB)**: 파형과 샘플링 레이트, 스펙트로그램/mel/vocoder/onset, 오디오 표현(feature, codec 토큰, latent), 영상 표현(프레임, fps, 3D VAE latent, keypoint), 생성 모델(diffusion, flow matching, velocity, DiT), 조건과 CFG, attention/cross/joint/마스크/MM-DiT, RoPE와 시간 정렬, 동기화와 지표(SyncNet LSE-D/C, RelSync, AV-Align). 각 항목에 토이 계산과 도식.
2. **블록별 설명**: Syncphony(2.2.1c 표: 12개 블록, 입력/출력, 이유, 빼면 어떻게 되는가)와 JAM-Flow(9.3.5 표: 7개 블록, shape)를 새로 추가하고, 설계 선택이 뜻하는 것(누가 지배하는가, sync 보장의 강도, 희생)을 절마다 표로 정리(1.3, 2.9, 3.4, 4.7.1, 6.5, 7.6, 8.4.2, 9.6.1, 9.13, 10.5).
3. **오디오 가이던스와 텍스트 가이던스**: 논문 식 5, 6(w_a = 2, w_t = 4), 세 번의 순전파, 각 항이 건드리는 경로, 추론 비용 분해(4.6절).
4. **w sweep 표**(w = 0, 1, 2, 4, 두 데이터셋)와 기존 지표가 가이던스에 반응하지 않는다는 분석(4.5, 8.1.5절). ablation 기여를 한 표로(8.4.1절).
5. **JAM-Flow 보강**: 실제 수치(22층, 은닉 1024, 16 head, mel 100-bin/24 kHz/hop 256, 25 fps), 5초 클립 토큰 수(모션 125, mel 469)로 갱신한 토이, 비대칭 마스크의 정확한 규칙과 query 행 구성, 조건 dropout 확률과 CFG γ = 2, Table 4 전체, V2V와 I2V, 사용자 연구, 독점 사용례와 실패 사례, 비대칭 적응.
6. **강의 전사 의존도 축소**: 긴 인용 구간을 `🎓 강의 메모` 상자(1-3문장)로 바꾸고 전사 타임스탬프를 모두 제거. CLOVA 오인식 교정표는 삭제.
7. **오류/모호 표현 수정**: Syncphony의 audio cross-attention이 joint self-attention **앞**에 놓인다(논문 3.1절). Value에는 RoPE를 걸지 않는다. Pyramid Flow의 RoPE 서술이 두 논문 사이에서 일치하지 않음을 명시.

## v3의 불확실성 처리 결과

| 항목 | 결과 |
|---|---|
| p23 w 값 | 아래 행 w = 2는 논문 기본값과 프로젝트 페이지 캡션("Full Model (w=2) hits the exact target")으로 **확인**. 위 행 "ω=3"은 논문 sweep(1, 2, 4)과 프로젝트 페이지 어디에도 없고 슬라이드에서 서체가 달라 덧붙인 주석으로 보임. **끝내 미해결**(6.1.1절) |
| p29 표 | 빨간 박스가 가린 AVSyncD 행과 열 이름(IA, IT, IQ, FC, 사용자 연구 숫자)을 논문 표 1, 2, 9, 10과 완전 대조해 **해결**. 부록 표 9, 10의 w별 값 추가(8.1.5절) |
| p35 박스 | "throw away" = 출력에서 참조 구간을 버림(F5-TTS 추론 구조, Fig. 1), "(Optional) ref." = 선택 참조(e^rest는 학습 중 80% 가림, 텍스트 20% 가림, 논문 supp. A.3)로 **확인**(9.3절). 두 마스크의 경로는 논문 Algorithm 2(스트림별 query 행)로 **해결**, 마스크 반경 r은 미해결 |
| p4 x N, x M | N = 8, M = 16으로 **확인**(논문 D.1.2, Fig. 10) |
| CycleSync δ | 5 ms(C.1) 대 0.05 s(C.2.1) 모순. librosa 기본 hop(23-32 ms)과 통제 실험 결과로 0.05 s가 개연성 높음(추정). 논문 정정 없음, **부분 해결**(7.2.4절) |

## 추가한 그림 목록과 출처

### 슬라이드 크롭 (200 dpi, 25장)
`09_p04_crop_a/b`, `09_p08_crop_a/b`, `09_p09_crop_a`, `09_p13_crop_a`, `09_p14_crop_a`, `09_p26_crop_a`, `09_p27_crop_a`, `09_p28_crop_a/b`, `09_p29_crop_a/b`, `09_p33_crop_a/b/c`, `09_p34_crop_a`, `09_p35_crop_a/b/c/d`, `09_p39_crop_a/b`, `09_p40_crop_a/b` (출처: 강의 슬라이드)

### 논문 그림 (18장, PyMuPDF로 PDF 영역을 잘라 냄)
- Syncphony(arXiv 2509.21893): Fig. 2, 3, 5, 6, 7, 8, 10 (`09_paper_syncphony_fig*`)
- JAM-Flow(arXiv 2506.23552): Fig. 1, 2, 3, A1/A2 (`09_paper_jamflow_*`)
- Pyramid Flow Fig. 3(2410.05954), SD3 Fig. 2(2403.03206), F5-TTS Fig. 1(2410.06885), LivePortrait Fig. 2(2407.03168), AVSyncD Fig. 3(2403.05659), V-AURA Fig. 1(2409.13689), DenseAV Fig. 3(2406.05629)

### 직접 그린 도식 (matplotlib, 20장)
waveform_sampling, spectrogram, av_timeline, latent_video, flow_matching, cfg_vectors, attention_toy, rope_rotation, syncphony_blocks, audio_window, motion_weight, asg_three_pass, cyclesync_toy, syncnet_offset, jamflow_blocks, jamflow_tokens, attn_masks_toy, aligned_rope, keypoint_compact, design_compare

## 검증 (tools/v4_ch09_verify.py)

figure 참조 104개 모두 존재, 800 KB 초과 없음, 슬라이드 41장(p2-p42) 임베드, 이전 판 경로(`textbook_v3`, `../textbook`) 참조 0건, 필수 제목(목표/기초 다지기/한 장 요약/용어집/더 읽을 거리) 존재.

## 남은 불확실성

1. p23 위 행 w = 3의 근거(논문과 프로젝트 페이지에 없음).
2. CycleSync의 δ(0.05 s로 추정)와 식(4)의 합집합 정의, 슬라이드 p26/p28의 지표 값과 부록 표 9의 값이 다른 이유.
3. Syncphony 오디오 feature의 정확한 프레임레이트와 α(HuBERT 50 Hz로 추정), JAM-Flow 마스크 반경 r, p30 영상의 backbone, p42 더빙 영상의 출처.
4. 이 장의 시각 자료 상당수에서 shape와 채널 수는 논문에 명시되지 않아 기호/가정으로 표시했다(latent 채널, 패치 크기 등).

## 작업 메모

- 이전 판(`textbook_v3`)과 `study\`, 원본 슬라이드/전사는 읽기만 했다. 새 파일은 `textbook_v4\`와 `tools\v4_ch09_*.py`에만 만들었다. 작업 중 만든 임시 논문 그림 일부는 크롭 영역 조정을 위해 같은 이름으로 재생성(내 산출물, `--force`)했다.
- 새 실행 파일(`tools/v4_ch09_figs.py`, `v4_ch09_build.py`, `v4_ch09_verify.py`)은 `chmod +x`만 했고 git에는 넣지 않았다. 커밋 시 `git add` 후 `git update-index --chmod=+x`와 `git ls-files -s`(100755 확인)가 필요하다.
- matplotlib은 `python -I`에서 user site의 `packaging`을 못 찾으므로 도식 생성 시 스크립트가 user site 경로를 추가한다.

## 보강 이력 (round D)

- 추가: `## 시험 대비 총정리` 절을 `## 시험 대비: 핵심 용어와 서술` 바로 뒤, `## 용어집` 앞에 삽입(part 파일 `parts\ch09_10_wrapup.md`에 직접 삽입, 빌드 스크립트 변경 없음). 구성: 라벨 문구와 11절(시험 관련 발언 없음) 안내, `### 한 쪽 요약`(약 2,100자), `### 꼭 구분할 것`(비교표 4개: Syncphony vs JAM-Flow, 가이던스 3종, 시간 정렬 장치, 평가 지표), `### 예상 질문과 모범 답안`(12문항, 모두 `(필자 예상)`과 절/슬라이드 포인터), `### 자주 틀리는 포인트`(10개), `### 직접 풀어 보기`(5문제와 풀이).
- 모든 숫자와 식은 이 장에 이미 있는 것(기초 다지기, 3.3, 4.4, 7.3, 8.4.1, 9.4-9.7, 9.12 등)만 사용했고 불확실 표시(CycleSync 허용 오차 0.05초 추정, p23 w = 3 미확인)를 유지했다. 교수의 시험 범위 발언은 없다고 11절을 그대로 따랐다.
- 그림: 이 장에는 미사용 그림이 없어 추가 없음. 기존 본문은 한 줄도 바꾸지 않았다(삽입만, 원본 대비 삭제 0줄).
- 크기: 406 KB -> 417 KB(426,786 bytes). 검증: `v4_ch09_verify.py` OK, `v4_audit_slides.py` 얇은 슬라이드 0, 겹친 이미지 0, 얇은 추가 이미지 0.
- 백업: `parts\backup_round_d\09_audio_video.md`, `ch09_*.md`, `changelog_09.md`.
