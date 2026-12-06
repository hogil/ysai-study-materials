# 논문 수치 재대조: 장 07
요약: 확인 대상 19줄 / OK 17 / MISMATCH 0 / NOT FOUND 1 / AMBIGUOUS 1 / unchecked 0
(주 대상 논문은 Self Forcing 2506.08009, CausVid 2412.07772, Diffusion Forcing 2407.01392, MotionStream 2511.01266이다. 모두 arXiv HTML 판 전문에서 대조했다. 절 번호와 그림 번호만 든 줄과 정성 서술 줄은 제외했다.)

## MISMATCH (먼저, 가장 중요)
없음.

## NOT FOUND / AMBIGUOUS
| 장 파일:줄 | 교재 문장(짧게) | 교재 수치 | 논문 수치 | 위치(논문) | 논문(arXiv id) | 판정 |
|---|---|---|---|---|---|---|
| 07_forcing.md:1202 | MotionStream Fig. 1은 양방향 teacher(0.79 FPS, 지연 103초)에 비해 29.5 FPS, 지연 0.39초 | teacher 0.79 FPS, 지연 103초 | 0.79 FPS는 Table(Teacher Wan 2.1-1.3B 480P 행)에서 확인했다. 29.5 FPS와 0.39 s는 Sec 3.3 Tiny VAE 문단("improving Wan 2.1 from 16.7 FPS with 0.69s latency to 29.5 FPS with 0.39s latency")에서 확인했다. "지연 103초"는 MotionStream 텍스트와 표에 없다. 103 s는 Self Forcing Table 1의 Wan2.1 지연이다. 또 Fig. 1 캡션에는 숫자가 없다 | Table (teacher 행), Sec 3.3 | 2511.01266 | NOT FOUND (103초와 "Fig. 1" 출처 표기). 나머지 수치는 OK |
| 07_forcing.md:793 | SiD는 Fisher 발산을 최소화(식 4, α=1 사용) | α=1 | 식 (4)에서 α=0.5가 Fisher divergence의 gradient에 해당하고, "α=1 is typically adopted for better performance"(둘째 항이 불안정). α=1 사용은 맞지만 α=1이 Fisher 발산 최소화는 아니다 | App. (SiD 식 4) | 2506.08009 | AMBIGUOUS (λ=30, σ=0.05, batch 768은 OK) |

## OK 목록
- 35 첫 잠재 프레임은 시간 압축 없이 첫 이미지만 인코딩(Sec 3.4). 2506.08009
- 326, 398 DF/TF 병렬형 구조(Sec 3.1)는 수치 없는 구조 서술이라 정합만 확인. 2506.08009
- 480 DF 실험은 DMLab/Minecraft, 학습 길이를 넘는 1000프레임 롤아웃에서도 안정. 2407.01392 (Fig. 3 본문 서술)
- 573 1.3B, 832x480, 단일 H100에서 17 FPS, 지연 0.69초(chunk-wise)/0.45초(frame-wise), DMD 수렴 약 1.5시간(64 H100). 2506.08009
- 807 CausVid: 128프레임 양방향 219초, 초기 지연 1.3초, 약 9.4 FPS, VBench-Long 84.27, 50스텝을 4스텝으로 증류. 2412.07772
- 902, 922, 942 sliding window KV 재계산 시 10초 영상 4.6 FPS, 학습 조정 후 16.1 FPS(Sec 4). 2506.08009
- 950 Wan2.1 many-step (50x2)-step 표기. 2506.08009 (Table 1-2)
- 969 VidProM 필터 후 약 250k 프롬프트를 Qwen2.5-7B로 확장, ODE 초기화 16k 해. 2506.08009 (App. A)
- 981 4-step 스케줄 [1000, 750, 500, 250], shift k=5(교재의 937.5, 833.3, 625는 이 식으로 계산한 값과 일치). 2506.08009 (App. A)
- 1033 속도는 단일 H100에서 측정. 2506.08009 (Sec 4)
- 1085 CausVid는 오차 누적으로 채도 증가, 지연은 약 150배 빠름("around 150x faster in latency", Sec 4). 2506.08009
- 1025, 1299, 1321, 1356 Table 1: Wan2.1 1.3B 832x480 0.78 FPS, 지연 103초, Total 84.26. CausVid 17.0 FPS, 0.69초, 81.20. Self Forcing chunk-wise 17.0 FPS, 0.69초, 84.31. chunk는 잠재 프레임 3장. 103/0.69 = 약 149배도 맞다. 2506.08009

## 확인하지 못한 논문 / 접근 실패
- 접근 실패 없음.
- Self Forcing 이후 후속 논문(Rolling Forcing 2509.25161, LongLive 2509.22622 등)은 교재가 제목과 초록만 인용하고 수치를 `(논문)`으로 붙인 줄이 없어 대조하지 않았다.
- 슬라이드 그림 캡션 줄(Fig. 번호만 든 587, 615, 840, 848 등)은 수치가 없어 제외했다.
