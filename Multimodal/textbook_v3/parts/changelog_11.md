# changelog_11: Chapter 11 (Vision-Language-Action models, Week 12) v3

## 산출물

- `Multimodal/textbook_v3/11_vla.md` (약 250 KB = 256,591 바이트, 15개 `##` 절, 75개 `###` 절). 첨부 slide 이미지 36장.
- `Multimodal/textbook_v3/figures/11_p01.png` ~ `11_p37.png` (37장, `tools/render_slides.py`로 dpi 130 렌더링, 모두 700 KB 미만, 최대 688 KB(p03), dpi 자동 하향 없음). 본문은 `figures/` 상대 경로만 쓰고 `../textbook`, `textbook_v2` 참조는 0건.
- `tools/render_slides.py`는 수정하지 않고 그대로 재사용. 기존 파일 삭제, 덮어쓰기, 이동 없음. git add/commit 없음. `tools/transcribe_audio.py`와 Week12/Week13 전사 파일은 읽기만 했다.

## 장의 구성

0절 읽는 법(태그, 교정표와 환각 목록, 덱 대응표, 학습 목표) + 선수 지식 refresher 9개(로봇 정책, 행동 공간과 DoF, behavior cloning과 compounding error, action chunking과 receding horizon, 행동 토큰화와 FAST, diffusion/flow policy, mask와 KV cache와 별개 가중치/한 통 attention, world model과 DiT와 VAE latent와 IDM, 약어) -> 1절 VLM 복습과 OpenVLA 소개(p2-p7) -> 2절 문제 설정(p8-p11) -> 3절 OpenVLA(p12) -> 4절 pi0(p13-p16) -> 5절 WAM(p17-p25) -> 6절 Fast-WAM(p26-p34) -> 7절 ImageWAM(p35-p36) -> 8절 Discussion(p37) -> 9절 종합(한 주기 비교, 평가 조건 주의, 혼동 모음) -> 10절 교수 강조점 -> 11절 확인 불가 -> `## 한 장 요약` -> `## 용어집`.

## 임베드와 제외 쪽

- 임베드: **36장** = p2-p37 (슬라이드 순서, 해당 설명 바로 위, 중복 없음). 같은 그림이 쪽마다 빨간 상자만 바뀌는 애니메이션 단계 슬라이드(p9-p11, p14-p16, p21-p23, p24-p25, p26-p28, p29-p30, p31-p32, p33-p34)도 모두 싣고 "이번 쪽에서 새로 강조된 부분"을 적었다.
- 제외(렌더링은 했으나 본문에 임베드하지 않음): **p1(표지)** 한 쪽뿐. p7은 링크만 있는 거의 빈 쪽이지만 도입 발화가 있어 싣고, p8, p17은 질문만 있는 쪽이지만 질문의 반복 구조(p8, p17, p24, p25)가 이 장의 줄거리라 실었다.
- 검증 스크립트(`scratchpad/c11/verify.py`) 결과: 모든 `figures/11_pNN.png` 참조 존재, 이미지 참조 36개, 중복 0, 순서가 슬라이드 순서, 미포함 쪽 [1], 구 경로 참조 0건, 크기 250.6 KB. 이미지 대체 텍스트 안의 `[` `]`는 마크다운 파싱을 깨므로 `(` `)`로 바꿨다(5개 이미지).

## 전사 문제와 처리

| 문제 | 처리 |
|---|---|
| 영어 기술 용어 오인식(VR 램=VLM, 비전 리퍼더=vision encoder, 오픈 VLN=OpenVLA, 파이제로=pi0, 액션 엑스포트=action expert, 램/WEM/패스트 램=WAM/Fast-WAM, KBRU 캐시=KV cache, 다이노=DINOv2, 시글립=SigLIP, 인바디드=embodied 등) | 0.2절 교정표 약 28행. 슬라이드 글자나 그림 라벨로 대조 가능한 것은 확정, 문맥으로만 고친 것은 (추정). 본문에서는 [교정] 태그 |
| Whisper 환각("예수님의 이름으로 기도합니다", "MBC 뉴스 김성현입니다", 카카오톡 플러스친구 자막 광고, "구독 좋아요", "다음 영상에서 만나요", "기상캐스터 배혜지") | 0.2절에 목록과 위치를 적고 모두 근거로 쓰지 않음. 환각 앞뒤의 중복 문장도 확인해 요지 중복으로 처리 |
| 반복 루프 환각([27:33] "0, 1, 2, ... 59" 숫자 나열) | 무시, 5.3절에 명시 |
| 약 1.8만 자 / 55분이라 빠진 구간(특히 [48:48]-[52:14] 3분 반 공백, [02:02]-[03:26] VLA 역사, [22:03] 학생 질문 본문) | (전사 불명)으로 표기. 이 구간만을 근거로 한 주장은 없음 |
| 이전 장에서 보였다는 "임펄스먼트 러닝", "이미테이션" | 이번 전사에는 나오지 않아 교정표에 넣지 않음. "컴퓨터 레슬링"([00:00])은 computer vision일 가능성으로 (추정) |
| 퀴즈, 시험 범위 | 전사에 언급이 없어 장에서 어떤 주제가 평가에 나온다고 주장하지 않음(10.2절에 명시) |

전사는 "무엇을 강조했고 어떤 곁가지를 말했는가"의 용도로만 썼고 기술 주장은 슬라이드와 논문에서 가져왔다. 교수 발화 인용은 모두 "(강의, 정리)"로 전사 문장을 다듬었음을 표시했다.

## 논문에서 확인해 반영한 내용 (태그 (논문))

하위 에이전트(sonnet 3개)가 arXiv 원문을 읽고 스크래치 노트를 만들었고, 필자가 노트의 인용문, 숫자, 절/표 번호를 본문에 옮겼다.

- **OpenVLA** 2406.09246: Prismatic-7B 구성, SigLIP + DINOv2 channel-wise concat, 224 px, 2층 MLP, 256 bin(1-99 분위수), Llama 어휘 마지막 256개 덮어쓰기, 행동 토큰에만 cross-entropy, 970k OXE 궤적, A100 64장 14일, 27 epoch, lr 2e-5, 비전 인코더 fine-tuning(46.7 대 80.0), 6 Hz(4090), 15 GB, 양자화, Bridge 70.6/Google 85.0 대 RT-2-X, LoRA, 한계. RT-2 2307.15818(8개 정수, 어휘 제한 디코딩, co-fine-tuning), OXE 2310.08864, FAST 2501.09747(DCT + BPE, 700 -> 53 토큰), Octo 2405.12213(맥락만).
- **pi0** 2410.24164: 3.3B(PaliGemma 3B + 300M expert), Gemma 2B 설정(폭 2048, 깊이 18, KV 헤드 1)과 expert(폭 1024, MLP 4096), 가중치 두 벌 + 공동 self-attention, 3블록 blockwise causal mask(이유까지), flow matching 식과 tau = 0이 노이즈 규약, Beta(1.5, 1) 샘플링, Euler 10 step, KV cache, 추론 시간 14 + 32 + 27 = 73 ms, 청크 H = 50 중 16/25개 실행, 데이터(903M 타임스텝, 68 과제, 9.1% 공개 데이터, 18차원 패딩), 실험과 한계. pi0.5 2504.16054(맥락 한 단락).
- **ACT** 2304.13705(청크 k = 100, 유효 horizon k배 감소, temporal ensembling), **Diffusion Policy** 2303.04137(receding horizon, DDIM 10 step, 46.9%는 상대 향상), **DAgger** 1011.0686(T^2 epsilon은 최악 상한).
- **Fast-WAM** 2603.16666: 제목, 연구 질문, 세 패러다임, Wan2.2-5B + 1B expert(총 6B), MoT shared attention, h = 32, 9 프레임, mask 문장, 손실 식 5-9, 10 step, CFG 1.0, 190 ms 대 810 ms, 표 1, 2 전 수치.
- **LingBot-VA(Causal World Modeling)** 2601.21998: 영상/행동 두 스트림 MoT(5.3B), frozen T5, noisy history augmentation, KV cache, 비동기 + FDM, 16K 시간 데이터, RoboTwin 92.9/91.5, LIBERO 98.5.
- **ImageWAM** 2606.19531: 끝 프레임 한 장 정식화, 백본(OmniGen2, Ovis-U1, FLUX.2 4B/9B), 학습/추론, 표 1-5, 지연 1081/302/263 ms와 FLOPs 63.65/13.21/9.72 TFLOPs, 한계. Motus 2512.13030, LIBERO 2306.03310, RoboTwin 2.0 2506.18088(맥락).

## 슬라이드 대비 논문에서 찾은 함정(본문에 반영)

1. p13의 "SigLIP (400M) + Gemma (2.6B)"는 pi0 논문에 없고 PaliGemma 3B로 서술됨(4.1절).
2. p36의 "1/4 지연, 1/6 FLOPs"는 영상 rollout WAM(FastWAM-IDM) 대비이고 Fast-WAM 대비는 약 1.15배, prefix만 쓰면 이득 없음(7.2절).
3. p30의 "x4"는 IDM 변형(810 ms 대 190 ms) 기준이고 Joint의 지연은 확인 불가(6.5절).
4. pi0는 tau = 0이 노이즈, Fast-WAM은 t = 0이 데이터로 방향과 부호가 반대(6.1절).
5. p21-p23 그림의 "Language Model/Video Model/Action Model" 세 상자는 LingBot-VA 본문 서술(영상, 행동 두 스트림 + frozen T5)과 일치하지 않음. 그림 이미지를 직접 못 봐서 판단 유보(5.5절).
6. Fast-WAM 논문의 (B) 패러다임 이름은 "Causal WAMs"/"video-then-action"이고 "IDM"은 변형 이름에서만 나옴(5.4절).
7. 표 숫자 불일치: Motus from WAN2.2 Clean 77.56 대 Motus 논문 w/o Pretrain 72.8, LingBot-VA 수치의 여러 표기, ImageWAM 표 2의 GR00T N1 행 복사 의심(9.3절, 7.3절).
8. ImageWAM의 VAE frozen은 슬라이드 그림(눈송이)에만 있고 논문 텍스트에는 명시 없음(7.1절).

## 새 토이 계산 (모두 (일), 스크래치 `toy.py`로 검산)

행동 binning(0.6.5, 3.4: 구간 너비, 복호 오차, 분위수 대 min-max 10배, 7토큰 복호 표), BC 상한 T^2 epsilon 표와 다봉 MSE 토이, 청크 크기별 결정 횟수, flow matching 한 샘플 계산과 Euler 중간값, Beta(1.5, 1) 샘플링(평균 tau 0.40, P(tau < 0.5) = 0.646), pi0 blockwise mask 허용 칸 수(663,683/703,921), KV cache FLOP(4.10 대 0.306 TFLOP, 9.4배)과 메모리(14.5 MB)와 FLOP 대 실측 차이, 청크 소비 시간 비율(73/500), OpenVLA 6 Hz 외삽(700토큰 16.7초), Fast-WAM mask 5 x 5 허용 칸(13/25, 7/9), 영상 토큰-패스 비용 대 실측 지연 차(620 ms), LIBERO/RoboTwin 평균 검산과 차이(4.1p, 8.0p, 10.5p, 11.6p, 14.5p, 11.2p), ImageWAM 평균과 지연/FLOPs 비율(0.243, 0.153), 규약 비교 토이(pi0 대 Fast-WAM 부호).

## 출처 태그 체계

`(강의) (슬라이드) (슬라이드 이미지) (논문) (일) (추정) (전사 불명) 확인 불가 [교정]` 사용. 정확한 형태 집계(본문 기준): (강의) 16(대부분 "(강의, 정리)" 변형으로 표기), (슬라이드) 39, (슬라이드 이미지) 33, (논문) 40(+ "(논문 ..." 변형 다수), (추정) 32, (전사 불명) 33, 확인 불가 36, [교정] 16. 일부 문장은 "(논문 + 일)"처럼 합친 태그를 썼다.

## 남은 불확실성 (상위 항목은 본문 11절과 같음)

1. **pi0의 VLM freeze 여부**와 슬라이드 크기 표기(2.6B): 교수 발화 모호, 논문에서 확인 못 함.
2. **p21-p23 그림의 세 상자와 LingBot-VA 본문 설명의 대응**, **Fast-WAM Joint의 지연**, **p32 주장의 출처**, Action Encoder, lambda, VAE 압축률: 그림 이미지나 논문 텍스트로 확정 못 함.
3. **전사 손상 구간**(특히 [48:48]-[52:14] 공백, [22:03] 학생 질문, [14:07] freeze 문장, [53:18] 다음 주제): 요지만 기술.
4. 논문 수치의 일부는 **그림 이미지에만** 있어 확인 못 함(Fast-WAM 실세계, 슬라이드 p36 (c) 막대, ImageWAM 실세계 시도 횟수 100 대 50 모순 등).
5. 하위 에이전트가 만든 노트를 필자가 본문에 옮겼고, 원문 재대조는 노트의 절/표 번호까지만 했다. 2026년 논문은 접근 가능한 판본만 읽었다(버전에 따라 숫자가 바뀔 수 있음).
6. 4.1절 pi0의 "상태 = 한 토큰"과 "이미지당 256 토큰"은 논문에 명시가 없어 (추정), (일)로 표기.

## 작업 중 참고 사항

- `11_vla.md`는 스크래치패드 `c11/`에서 쓴 조각 10개를 순서대로 이어 붙인 것이다(조각을 쓸 때마다 즉시 파일에 추가하는 방식, `app.py`). 다른 에이전트(12장)와 스크래치패드를 공유해서 내 파일은 `c11/` 하위에만 두었다. 작업이 한 번 중단되어 첫 조각 63 KB까지 쓴 상태에서 이어서 작성했다.
- 파일 이름 접두사는 `11_`, `changelog_11`, 그림 `11_pNN.png`만 사용했고 12장 파일은 건드리지 않았다.
- 이전 장과 달리 `10_vlm.md` 형식의 "교수 강조점"은 10절에 시각 표로 정리했고, "시험 포인트" 절은 두지 않았다.
