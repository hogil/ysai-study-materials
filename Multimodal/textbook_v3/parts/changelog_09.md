# changelog_09: Chapter 09 (Audio-Video) v3

## 산출물

- `Multimodal/textbook_v3/09_audio_video.md` (약 178 KB, v1 41.5 KB의 약 4.3배, v2 84 KB의 약 2.1배)
- `Multimodal/textbook_v3/figures/09_p01.png` ~ `09_p43.png` (43장, `tools/render_slides.py`로 렌더링, 모두 700 KB 미만; 일부 쪽은 dpi 자동 하향: p07/p08/p32 110, p24 93, p25 110, p30 79)
- `tools/render_slides.py` (재사용 CLI, 기존 파일은 덮어쓰지 않고 건너뜀)

## 임베드와 제외 쪽

- 임베드: p2-p42 = 41장 (모두 슬라이드 순서, 해당 설명 바로 위)
- 제외: **p1(표지)**, **p43(끝)**. p6(Method 구분 슬라이드)과 p5(p4 위 박스 덮개)도 내용이 있어 포함.
- 검증 스크립트: 모든 `figures/09_pNN.png` 참조 존재, `../textbook` 참조 0건.

## v2 대비 변경점

1. **구조**: 장 소개(학습 목표, 태그 범례, CLOVA 교정표, 덱 대응표) + 선수 지식 refresher(latent/VAE, flow matching, DiT, attention 3종, RoPE, 오디오 기초/mel/vocoder/onset, SyncNet 계열 지표, guidance) 신설. 이후 슬라이드 순서 `##` 절 9개 + 비교/강조/불확실성 + `## 한 장 요약` + `## 용어집`.
2. **슬라이드 그림**: v2는 약 20장이었고 `../textbook`을 참조했다. v3는 41장, 자체 `figures/`만 참조한다.
3. **블록별 설명 확대**: p4 (표 11행), p9, p27, p33, p34, p35(좌/중/우 구역과 p36-38 강조판), p39, p40을 상자와 화살표 단위로 해설. p10-22 가이던스 복습은 13장 전부 개별 해설(v2는 p13/p14/p17/p18/p22만).
4. **논문 원문 확인(arXiv 2509.21893, 2506.23552)을 통해 새로 반영한 내용** (태그 `(논문)`):
   - Syncphony backbone = Pyramid Flow(24블록 중 마지막 16블록 학습), 오디오 인코더 DenseAV, 16kHz, 380x640/24fps/5초, 학습 설정, Audio RoPE의 정확한 절차(Delta=1, 보간 시간 인덱스), ASG 식(2)와 CFG 결합식(6)(w_a=2, w_t=4), ASG 추론 비용, ASG/Motion-aware Loss/Audio RoPE ablation 수치, STG와의 관계, I2V backbone 선택 이유.
   - CycleSync 식(4), V-AURA, librosa onset, 통제 지연 실험(Table 5/6), 사람 평가 규모(9명/20영상), 한계(C.5).
   - 표 열 약어 해결: IA = ImageBind 기반 Image-Audio, IT = CLIP 기반 Image-Text, IQ = Image Quality, **FC = Frame Consistency**. 사용자 연구 270/282/222 vs 30/18/78 = 쌍 비교 투표 수(합 300), 선호율 IQ 90 / FC 94 / Sync 74 %로 확인(v2는 추정이었음).
   - JAM-Flow: **Aligned RoPE의 정확한 식** phi(p,d) = (p/L) L_ref theta_d (v2의 (idx+0.5)/L 토이는 논문과 달라 교체), 비대칭 마스크의 정확한 규칙, F5-TTS 초기화와 2단계 학습, keypoint shape(e^mouth: T x 4 x 3, e^rest: T x 17 x 3, X = s(x_c R + e) + t), 22층 중 11층 joint ablation, 45초/20초 영상 속도, 정량 표 일부.
5. **새 토이 계산**: 정규화 RoPE(125 vs 500 토큰), 마스크 key 수(6/9), 8프레임 Motion-aware 가중 기여도(25% -> 35.3%), 가중치 (1 + lambda m^2), ASG+CFG 결합, CFG 베이즈 유도, flow 버전 CFG 유도(가우시안 경로), joint 대 분리 층 attention 비용 비교(32%), 입 keypoint 차원 비교 등. 모두 `(일)` 표기.
6. v2의 ASCII 도표는 유지하되 주석을 보강했고, v2에 있던 "RoPE 없이 collapse" 서술은 논문 ablation(14.41 vs 15.31)과 대조해 "강조 표현"임을 명시.

## 적용한 검증 보고서 수정 사항 (`verify_06-10.md` 09장 절)

| # | 심각도 | 요구 사항 | 적용 위치 |
|---|---|---|---|
| 1 | M | p23: 첫 행 w=3, 둘째 행 w=2. 고정 하이퍼파라미터 아님 | 4.5절, 6.1절, 12절 4번, 한 장 요약 |
| 2 | M | p13/p14의 CFG 식 명시, w_new = w - 1 | 5.4, 5.5, 5.10.2절(표 포함), 12절 3번 |
| 3 | L | 교수의 "하나는 0, 하나는 음의 상관"은 부정확, 음의 상관은 2개(RelSync -0.623, AlignSync -0.625) | 7.3절, 12절 9번 |
| 4 | L | p29를 열 이름과 Ours 값(16.48 / 16.18) 포함해 서술 | 8.1절 전체(열 설명표, Table 1/2 재현) |
| 5 | L | 세 번 치는 예에서 "공중에서 오다 마는" 열은 전사상 불명 명시 | 6.1절 |
| 6 | L(매핑) | p13/p14는 "텍스트 없는 그림"이 아니라 수식 슬라이드 | 0.4절 대응표와 5.4-5.5절에서 수식 직접 전사 |
| 7 | (완결성) | p13-14, p29-30, p42를 더 깊게 | 5.4-5.5, 8.1-8.2, 9.9.2절 |
| 8 | 보강 | 퀴즈 2는 이 수업 전에 실시, 범위 발언 없음 | 11절 |

추가 정정: p42의 라벨(Familiar Alpha)이 외부 서비스임을 명시하고 JAM-Flow 결과로 단정하지 않음. 교수의 "오디오만 주면 비디오와 자막" 발언이 슬라이드/논문 출력(모션+오디오)과 다름을 `[교정 주의]`로 표기.

## 출처 태그 체계

`(강의) (슬라이드) (슬라이드 이미지) (추정) 확인 불가 [교정]`에 더해 **`(논문)`**(arXiv 원문 확인)과 **`(일)`**(일반 지식 또는 필자 토이 계산)를 추가로 사용. 이 둘은 이번 작업에서 새로 도입한 태그다.

## 남은 불확실성

1. p23의 w가 샘플마다 다른 이유(위 행 3, 아래 행 2). 논문 ablation은 w = 1, 2, 4만 다룸.
2. p30 영상이 어느 backbone의 결과인지(슬라이드/전사에 이름 없음). 교수는 "화질 좋은 요즘 모델"이라고만 말함.
3. CycleSync: 논문이 δ를 5 ms(C.1)와 0.05 s(C.2.1)로 모순되게 적었고, 식(4)의 합집합 해석이 모호해 토이 계산은 직관용에 그침.
4. JAM-Flow 두 attention mask가 각각 어떤 경로에서 쓰이는지, 그리고 p35의 "(Optional) ref."/"throw away"의 정확한 대응은 그림 해석(추정).
5. p42 더빙 영상의 출처(JAM-Flow 결과인지 외부 예시인지).
6. 퀴즈 2의 범위, 기말 범위는 전사에 없음.
7. CLOVA 전사가 손상된 구간(예: 51:20-52:00 마스크 설명 정정, 1:00:59-1:01:54 데모 설명)은 문장 단위로 복원할 수 없어 요지만 기술.
8. p4의 x N / x M 값(N=8, M=16)은 논문의 "마지막 16블록 학습" 서술에서 역산한 추정이며 슬라이드에는 숫자가 없음.

## 작업 중 참고 사항

- `tools/render_slides.py`를 만든 직후 `git update-index --add --chmod=+x`를 실행했으나 즉시 `git reset -q -- tools/render_slides.py`로 index에서 되돌렸다. 파일은 워킹트리에 있고 staged 상태가 아니다. 커밋 전에 사용자 규칙대로 `git add` 후 `git update-index --chmod=+x tools/render_slides.py`와 `git ls-files -s`(100755 확인)가 필요하다.
- 기존 파일은 삭제, 덮어쓰기, 이동하지 않았다. `D:\project\study`는 읽기만 했다.
