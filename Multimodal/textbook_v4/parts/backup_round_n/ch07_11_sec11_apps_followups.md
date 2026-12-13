## 11. 쓰임새, 후속 연구, 그리고 수업 공지 (슬라이드 33-37)

마지막 절은 세 가지를 다룬다. Self Forcing이 **어디에 쓰이는가**(슬라이드 33-34), 이후 **후속 연구가 얼마나 나왔는가**(35-36), 수업 공지(37)다. 슬라이드의 글이 짧고 교수도 짧게 훑고 지나갔으므로, 이 장이 논문과 슬라이드 그림을 직접 읽어 보충한다.

### 11.1 Self Forcing은 어디에 쓰이나 (슬라이드 33)

![p33 Self-forcing 어디에 쓰이나요?: Any-conditional DiT Model -> Real-time streaming model, 조건 목록, 그리고 MotionStream, ShotStream, AvatarForcing 논문 검색 결과](figures/07_p33.png)

**슬라이드 읽기.** 제목 "Self-forcing 어디에 쓰이나요?". 가운데 위에 굵은 글씨 두 덩어리가 화살표로 이어진다: 왼쪽 **`Any-conditional DiT Model`**(어떤 조건이든 받는 DiT 모델) -> 오른쪽 **`Real-time streaming model`**(실시간 스트리밍 모델). 왼쪽 아래에 목록: `Track conditioned video model`, `Depth conditioned video model`, `Skeleton conditioned video model`, `BBox conditioned video model`, `Audio-to-video`, `Inpainting video model`, `....`. 오른쪽 아래에는 **구글 학술 검색 결과 세 개**의 캡처가 있다. 위부터 (1) "**Motionstream**: Real-time video generation with interactive motion controls" (Shin, Li, Zhang, Zhu, Park, Shechtman, Huang, arXiv:2511.01266, 2025), (2) "**ShotStream**: Streaming Multi-Shot Video Generation for Interactive Storytelling" (Luo 등, arXiv, 2026; 요약에 "intra-shot self-forcing ... inter-shot self-forcing using self-generated histories"), (3) "**AvatarForcing**: One-Step Streaming Talking Avatars via Local-Future Sliding-Window Denoising" (Cui 등, arXiv, 2026; 요약에 "Autoregressive (AR) forcing enables streaming inference but suffers from exposure bias ... dual-anchor temporal forcing"). (슬라이드 이미지)

![p33 확대: 세 개의 후속 논문 검색 결과 캡처](figures/07_p33_crop_a.png)

**이 슬라이드의 논리.** 먼저 장면 하나. 주문을 받으면 요리 한 접시를 통째로 완성해야 내놓는 주방에서는, 손님이 중간에 "소금을 빼 주세요" 해도 이미 늦다. 왼쪽 목록이 그런 모델들, 곧 **조건을 받는 비디오 DiT**들이다. 트랙(궤적), 깊이, 뼈대(skeleton), 바운딩 박스, 오디오, 인페인팅 같은 조건을 받는 모델은 모두 **통 생성** 방식이라, 한 번 만들 때 오래 걸리고 사용자가 조건을 **중간에 바꿀 수 없다**. 화살표는 "이들을 Self Forcing으로 후처리하면 같은 조건을 **실시간으로 스트리밍**하는 모델이 된다"는 뜻이다. 교수의 설명도 "월드 모델용으로 설명했지만 웬만한 비디오 모델에 이걸 다 합쳐서 쓸 수 있다"였다. (강의) 오른쪽 검색 결과가 그 실제 사례의 일부다. 어디에나 붙는 이유는 Self Forcing이 새 아키텍처가 아니라 **base 모델의 종류와 무관한 학습 레시피**(post-training), 곧 '이어 쓰기 능력을 주입하는 방법'이라서 조건의 종류를 바꾸어도 그대로 적용되기 때문이다. (필자 해석)

**세 사례를 한 줄씩.** **MotionStream**은 다음 슬라이드에서 자세히 본다. **ShotStream**은 슬라이드에 보이는 초록 하이라이트("intra-shot self-forcing", "inter-shot self-forcing using self-generated histories")로 보아, 먼저 **한 장면(샷) 안**에서 self forcing을 하고 이어서 **샷 사이**로 넓혀, 여러 샷으로 된 이야기를 스트리밍하는 모델로 읽힌다. **AvatarForcing**은 말하는 아바타를 한 단계(one-step)로 스트리밍하는 모델이다. 요약에는 "AR forcing은 스트리밍 추론을 가능하게 하지만 exposure bias(자기 출력을 이어 쓰며 오차가 쌓이는 문제)가 있다"는 문제의식과 "dual-anchor temporal forcing"이라는 처방이 보인다. 두 논문의 본문은 이 장에서 읽지 못했고 슬라이드의 검색 요약문이 전부라, 세부(구조, 수치)는 확인 불가다. (슬라이드 이미지, 확인 불가)

**스스로 점검 (33)**
- Q1. 슬라이드 33의 'Any-conditional DiT -> Real-time streaming model'의 뜻은?
  A1. 다양한 조건(트랙, 깊이, 뼈대 등)을 받는 통 생성 DiT에 Self Forcing을 적용해 같은 조건을 실시간으로 스트리밍하는 모델로 바꾼다는 것.
- Q2. Self Forcing이 응용에서 재사용되는 이유는?
  A2. 새 구조가 아니라 base 모델에 얹는 post-training 레시피이기 때문이다(필자 해석).

### 11.2 MotionStream: 궤적으로 조종하는 실시간 비디오 (슬라이드 34)

![p34 MotionStream: (MotionStream) = (MotionPrompting) + self-forcing style score distillation. 얼굴 영상 위의 분홍 점과 초록 점으로 입을 벌리는 데모 썸네일, "CONTROL AI VIDEOS REAL-TIME!"](figures/07_p34.png)

**슬라이드 읽기.** 제목 "MotionStream". 한 줄: "**[MotionStream] = [MotionPrompting] + self-forcing style score distillation**". 아래에 영상 썸네일이 있다. 위에 노란 바탕 검은 글씨 "CONTROL AI VIDEOS", 아래에 빨간 바탕 흰 글씨 "REAL-TIME!". 가운데는 세 장면으로, 얼굴 근접 영상이 (1) 입을 다문 상태 -> 노란 화살표 -> (2) 입술 위치에 **분홍색 작은 사각형 두 개와 초록색 사각형 하나**가 찍힌 중간 장면(좌상단에 작은 글씨 "total_frames: 477") -> 노란 화살표 -> (3) **입이 크게 벌어진** 장면이다. (슬라이드 이미지)

**읽는 법.** 사진 속 점에 "이 점을 이렇게 움직여라" 하고 길을 그려 주면 영상이 그대로 따라 움직인다고 생각하면 된다. "MotionPrompting"이 바로 이미지의 점이 **어떻게 움직여야 하는가를 궤적으로 그려** 비디오의 움직임을 제어하는 방법이다(필자 해석: 슬라이드 썸네일의 점들이 그 궤적의 시작과 끝으로 보인다). 썸네일은 사용자가 입술 근처에 점을 찍어 "이 점들을 아래로 움직여라"고 하자 입이 벌어지는 결과가 **실시간으로** 나온다는 데모다. 슬라이드의 식은 "(이미 있는 움직임 제어 방법) + (self forcing 방식의 score 증류)"가 곧 MotionStream이라는 뜻이다. 여기서 score 증류는 느린 모델의 생성 솜씨를 빠른 모델이 배워 가는 것이다. 교수는 "이미지에서 물체를 이렇게 움직여 달라고 그려서 제어하는 Motion Prompting을 실시간으로 하기 위해서 셀프 포싱을 썼더니 이런 게 된다"고 설명했다. (강의) 분홍과 초록 점의 정확한 의미(고정점과 이동점 등)는 슬라이드가 설명하지 않았다. (확인 불가)

![논문 Fig. 2 (MotionStream): 1단계 양방향 teacher 학습(위, 트랙 헤드 + Wan2.1 DiT), 2단계 인과 증류(아래, self-rollout + rolling KV cache + attention sink)](figures/07_paper_ms_fig2.png)

**논문 그림 읽기 (MotionStream Fig. 2, 논문 그림).** 이 그림은 "Self Forcing을 새 문제에 적용하는 표준 절차"를 한 장으로 보여 준다. 한 줄로 줄이면 "느리지만 정확한 선생(양방향 teacher)을 먼저 학습하고, 그 선생에게서 빠른 학생(인과 student)을 증류한다"이다. **위 Stage 1 (Bidirectional Teacher Training)**: 학습 비디오에서 50 x 50 격자의 **트랙(궤적)**을 무작위로 1,000-2,500개 뽑아(`Track Random Sampling`), 사인파 위치 인코딩을 붙이고(`Assign Sinusoidal PE`), **트랙 헤드**(시간을 채널로 묶는 `Pack Time -> Channel Dim` 후 1x1x1 3D 합성곱 둘)로 `Track Embedding`을 만든다. 이것을 `Gaussian Noise`와 입력 프레임에 `Concat`해 `Diffusion Transformer`(`G_teacher`)에 넣고, 텍스트 프롬프트는 `Text encoder`(umT5)를 거쳐 cross attention으로 들어간다(Wan 2.1에서는 입력 프레임의 CLIP 특징도 cross attention). 학습은 `Diffusion Loss`(flow matching)다. **아래 Stage 2 (Causal Distillation)**: 이 teacher를 **`Self Forcing-Style Distillation (DMD)`**(오른쪽 굵은 화살표)로 인과 `G_student`에게 증류한다. 아래쪽 회색 영역 `Diverse set of attention masks`에는 세 종류의 마스크가 나열된다: `Full causal`(전체 인과), `Local sliding window`(국소 슬라이딩 창), `Local sliding window with sink`(**싱크가 있는** 국소 슬라이딩 창). 위의 확대 상자 `KV cache ... Autoregressive rollout with rolling KV cache and attention sink`에서 **빨간 1번 칸이 계속 남아 있는 채** 가운데 칸(2)이 밀려나가고 새 칸(4, 5)이 들어오는 것이 보인다. 즉 **첫 chunk를 '싱크'로 영구 보존**하고 나머지는 rolling으로 밀어낸다. (논문)

**이 장과의 연결.** (1) 9절의 rolling KV cache를 그대로 쓰되, Self Forcing 논문이 "첫 chunk를 못 보게 막아" 푼 첫 프레임 문제를 MotionStream은 **반대 방향**으로 푼다: **attention sink**(첫 chunk를 항상 보이게 유지)와 변하는 창 크기로 학습한다. 두 방식 모두 "학습 때 추론의 캐시 상태를 흉내 낸다"는 같은 원칙이다. (2) 논문 초록의 표현: "self-rollout with attention sinks and KV cache rolling during training"으로 "고정 컨텍스트 창에서의 추론 외삽을 올바르게 모사해, 임의로 긴 비디오를 **일정한 속도로** 생성한다". (3) DMD 갱신비: "생성기와 fake score 추정기를 **1:5의 비율**로 갱신한다(Yin 등)". 이 문장이 Self Forcing 논문 Table 3의 '갱신비 5'가 **critic을 생성기보다 5배 자주 갱신**한다는 읽기를 뒷받침한다(추정이 강해짐). (논문 MotionStream) (4) 결과: 논문 표는 양방향 teacher(Wan 2.1-1.3B, 480P)가 0.79 FPS이고, 3.3절은 Tiny VAE를 쓰면 Wan 2.1 기반이 16.7 FPS, 지연 0.69초에서 **29.5 FPS, 지연 0.39초**가 된다고 쓴다. (teacher의 "지연 103초"는 MotionStream 논문에서 찾지 못했다. 103초는 Self Forcing 논문 Table 1의 Wan2.1 지연이다. 두 논문의 측정 설정이 같다고 보장할 수 없으므로 비교하지 않는다.) 초록은 "sub-second latency, up to 29 FPS, 단일 GPU, 두 자릿수 배 빠름"이라 쓴다. (논문)

**자주 헷갈리는 점**

| 헷갈림 | 정리 |
|---|---|
| MotionStream은 Self Forcing과 같은 모델인가? | 아니다. Self Forcing의 **학습 레시피**를 모션 제어 teacher에 적용한 후속 연구다(논문 초록: "Self Forcing with DMD"). |
| attention sink는 무엇인가? | 윈도우가 밀려도 **첫 chunk(들)의 KV를 영구히 남겨** 두는 장치다(LLM의 attention sink에서 온 개념. 논문 MotionStream, Self Forcing 3.4절의 [92]와 같은 계통). Self Forcing 본 논문의 rolling cache는 sink 없이 오래된 것을 모두 버리고 첫 chunk 의존을 학습에서 끊는다. |

**스스로 점검 (34)**
- Q1. 슬라이드 34의 등식은?
  A1. MotionStream = MotionPrompting(궤적으로 움직임 제어) + self-forcing 방식의 score 증류.
- Q2. MotionStream의 2단계 절차는?
  A2. (1) 트랙 조건을 받는 양방향 teacher를 flow matching으로 학습, (2) 그것을 Self Forcing 방식의 DMD로 인과 student에 증류(rolling KV cache와 attention sink 사용).

### 11.3 Self Forcing 이후: 초기 논문, 그리고 후속 비교 (슬라이드 35)

![p35 Self-forcing 이후: "Comparison results in (Pack Forcing), (Self forcing) 은 forcing 류 초기논문!" 수달 서핑 비디오를 6가지 방법이 t=0-120초에서 생성한 결과](figures/07_p35.png)

**슬라이드 읽기.** 제목 "Self-forcing 이후", 부제 "Comparison results in [Pack Forcing], [Self forcing] 은 forcing 류 초기논문!"(Pack Forcing 논문의 비교 결과, Self forcing은 forcing 류의 **초기 논문**이다). 그림은 서핑하는 수달 비디오를 **6줄**로 보여 준다: `CausVid`, `SelfForcing`(**빨간 사각형으로 강조**), `LongLive`, `Rolling Forcing`, `Deep Forcing`, `Pack Forcing`. 열은 `t=0s, 20s, 40s, 60s, 80s, 100s, 120s`. 맨 아래에 수달 프롬프트: "A charming 3D digital render art style image showcasing an adorable and happy otter confidently standing on a surfboard, wearing a bright yellow lifejacket. The otter is depicted with a joyful expression, its fur soft and detailed, and it appears to glide gracefully through turquoise tropical waters..." (슬라이드 이미지)

![p35 원본 래스터: 여섯 방법의 120초 롤아웃](figures/07_raw_p35_followups.png)

**줄별로 읽기.** **CausVid**: 20초 이후 수달이 분홍-보라로 변하고 형태가 바뀐다(슬라이드 16의 Model A와 같은 모양). **SelfForcing**(빨간 박스): 20-40초부터 어두워지며 가로 줄무늬가 생기고 60초 이후 자주색 노이즈로 **붕괴**한다(슬라이드 16의 Model B와 같은 모양). **LongLive, Rolling Forcing, Deep Forcing, Pack Forcing**: 120초까지 수달과 서핑보드가 유지된다(서핑보드의 형태, 배경의 구성은 방법마다 약간 달라 보인다). 이 비교가 보여 주는 것: **초기 Self Forcing은 120초 길이에서는 오차가 쌓이는 exposure bias형 열화가 남고**, 그 뒤에 나온 방법들이 이를 줄였다. 이것은 Self Forcing 논문 스스로의 한계("학습 맥락 길이를 크게 넘는 생성에서는 품질 저하가 관찰된다")와 일치한다. (슬라이드 이미지, 논문)

**슬라이드 16과의 연결.** 5절의 Model A, B 수달 두 줄은 이 슬라이드의 CausVid, SelfForcing 줄과 같아 보인다. 부제가 이 그림을 **Pack Forcing 논문의 비교 그림**이라고 밝히므로, 슬라이드 16도 같은 논문에서 가져왔을 가능성이 높다(추정). 교수는 이 슬라이드 부근에서 "DF가 이렇게 망한대요"라고 말했는데, 빨간 박스는 SelfForcing 줄에 있어 지칭 대상이 어긋난다. 녹취 오인식이거나 말실수일 수 있어 어느 방법을 가리켰는지 확정하지 않는다. 그리고 부제의 "forcing 류 초기논문"은 **Self Forcing이 이 계열의 선구**라서 이해의 기반으로 삼기에 적합하다는 교수의 취지와 연결된다. 교수는 "Self Forcing이 나온 지 1년이 아직 안 됐는데 벌써 이렇게 많은 것들이 나왔다"며 Self Forcing을 "초기 논문이라 일단 이해를 하는 데 기반을 닦아 드리는 정도로" 설명했다고 했다. (강의)

**후속 중 이 장이 확인한 것.** Rolling Forcing(arXiv 2509.25161, "Autoregressive Long Video Diffusion in Real Time")과 LongLive(arXiv 2509.22622, "Real-time Interactive Long Video Generation")는 arXiv 검색으로 존재와 제목을 확인했다. 초록에서 확인한 범위: Rolling Forcing은 스트리밍 비디오 생성에서 **오차 누적**을 줄이는 것을 목표로 하고, LongLive는 **프레임 단위 AR**로 실시간 대화형 긴 비디오를 만든다. Deep Forcing, Pack Forcing 등은 본문을 읽지 못했다. (확인 불가)

### 11.4 후속 논문 목록 (슬라이드 36)

![p36 Self-forcing 이후...: 'forcing' 이름이 붙은 후속 논문 검색 결과 12편](figures/07_p36.png)

**슬라이드 읽기.** 제목 "Self-forcing 이후...". 구글 학술 검색 결과를 **두 열**로 캡처해 쌓은 슬라이드다. 왼쪽 열(위에서 아래): **Rolling forcing**: Autoregressive long video diffusion in real time(Liu 등, arXiv:2509.25161, 2025, "46회 인용"), **Memory forcing**: Spatio-temporal memory for consistent scene generation on minecraft(Huang 등, 2025), **Reward forcing**: Efficient streaming video generation with rewarded distribution matching distillation(Lu 등, 2026), **Deep forcing**: Training-free long video generation with deep sink and participative compression(Yi 등, 2025), **Light Forcing**: Accelerating Autoregressive Video Diffusion via Sparse Attention(Lv 등, 2026), **Self-forcing++**: Towards minute-scale high-quality video generation(Cui 등, 2025). 오른쪽 열: **Context Forcing**: Consistent Autoregressive Video Generation with Long Context(Chen 등, 2026), **Relax Forcing**: Relaxed KV-Memory for Consistent Long Video Generation(Zhao 등, 2026), **Anchor Forcing**: Anchor Memory and Tri-Region RoPE for Interactive Streaming Video Diffusion(Yang 등, 2026), **FloodDiffusion**: Tailored Diffusion Forcing for Streaming Motion Generation(Cai 등, 2026), **Knot Forcing**: Taming Autoregressive Video Diffusion Models for Real-time Infinite Interactive Portrait Animation(Xiao 등, 2025). (슬라이드 이미지)

![p36 왼쪽 열 확대: Rolling forcing, Memory forcing, Reward forcing, Deep forcing, Light Forcing, Self-forcing++](figures/07_p36_crop_a.png)

**왼쪽 열을 주제별로 묶기.** 책을 표지의 제목만 보고 서가에 나누듯, 제목과 요약의 단어만으로 읽은 **필자의 분류**다(논문 본문은 읽지 않았다). **긴 비디오와 오차 누적**: Rolling forcing("minimal error accumulation", 롤링으로 오차 줄임), Self-forcing++(분 단위 길이, "CausVid와 Self-Forcing의 방법론 위에서 ... 이 방식을 자기 롤아웃으로 확장"). **메모리**: Memory forcing(마인크래프트에서 시공간 메모리로 장면 일관성). **학습 목적/효율**: Reward forcing("rewarded distribution matching distillation", DMD 대신 보상을 쓰는 증류), Deep forcing(**학습 없이**(training-free) deep sink와 참여적 압축으로 긴 비디오), Light Forcing(희소 어텐션으로 AR 비디오 가속).

![p36 오른쪽 열 확대: Context Forcing, Relax Forcing, Anchor Forcing, FloodDiffusion, Knot Forcing](figures/07_p36_crop_b.png)

**오른쪽 열을 주제별로.** **메모리와 문맥**: Context Forcing(긴 문맥), Relax Forcing(KV 메모리를 완화), Anchor Forcing(앵커 메모리와 Tri-Region RoPE, 프롬프트 전환 대응). **다른 대상**: FloodDiffusion(모션 시퀀스 생성; "diffusion forcing"의 변형), Knot Forcing(실시간 무한 초상 애니메이션). 이 목록에서 반복되는 **주제어**는 `긴 비디오`, `오차 누적`, `메모리/일관성`, `속도/효율`, `새로운 응용(모션, 초상, 아바타)`이다. 즉 Self Forcing이 열어 놓은 문제를 후속들이 **(1) 더 긴 길이, (2) 더 오랜 기억(rolling cache의 한계), (3) 더 빠르게, (4) 더 다양한 응용**의 네 방향으로 확장하고 있다고 요약할 수 있다. 9절 끝에서 지적한 rolling cache의 '윈도우 밖은 잊는다'는 한계(공책 한 쪽만 쓰며 앞 장을 지워 가는 셈이다)가 Memory/Context/Relax/Anchor Forcing의 동기와 직접 이어진다. (필자 해석)

**'forcing'이라는 이름의 확장.** 이 목록의 많은 이름에 'Forcing'이 붙어 있지만, 어떤 것은 **학습 방법**(Self-forcing++, Reward forcing), 어떤 것은 **추론 기법**(Deep forcing은 training-free), 어떤 것은 **새 구조**(Light, Relax, Anchor)다. 이름이 같다고 방법이 같지는 않다. 이 장에서 배운 '조건 자리에 무엇을 넣는가'라는 틀로 새 논문을 읽을 때는 먼저 그 논문이 **조건, loss, 캐시** 중 무엇을 바꾸는지를 물어 보는 것이 좋은 첫 걸음이다. (필자 해석) 교수는 후속 논문은 각자 읽을 것이라고 안내했다. (강의)

![후속 연구의 계보 도식: TF -> DF -> CausVid -> Self Forcing -> MotionStream, 그리고 슬라이드 35-36의 후속들](figures/07_diag_family_tree.png)

**(일: 직접 그린 도식)** 이 장의 이야기를 가계도처럼 이어 놓은 그림이다. 위 줄은 이 장이 다룬 핵심 계보다. **Teacher Forcing**(RNN 시대부터, 슬라이드 10) -> **Diffusion Forcing**(arXiv 2407.01392, NeurIPS 2024) -> **CausVid**(arXiv 2412.07772, CVPR 2025; DF식 입력 + DMD) -> **Self Forcing**(arXiv 2506.08009, NeurIPS 2025; self-rollout + holistic loss) -> **MotionStream**(arXiv 2511.01266, ICLR 2026 게재본; 슬라이드 34). 아래 줄은 슬라이드 35-36의 후속이며 이 장이 arXiv 번호까지 확인한 것은 Rolling Forcing(2509.25161)과 LongLive(2509.22622)뿐이다. 화살표는 '바탕으로 했는가'의 대략적 계보이고(필자 정리), 제출 연도와 학회 표기는 논문 PDF 첫 쪽에서 확인한 것이다. 이 계보를 한 문장으로: "**정답 조건(TF) -> 노이즈 낀 정답 조건(DF) -> DF 입력 + 증류(CausVid) -> 자기 출력 조건(SF) -> 긴 길이, 기억, 응용으로 확장**".

**스스로 점검 (35-36)**
- Q1. 슬라이드 35에서 빨간 박스가 친 방법과 그 결과는?
  A1. SelfForcing 줄. 20-40초부터 어두워지다가 60초 이후 붕괴해, 초기 Self Forcing도 120초에서는 열화한다는 것을 보인다.
- Q2. 후속 연구들의 대표 방향 네 가지는?
  A2. 더 긴 길이/오차 누적, 메모리/일관성, 속도/효율, 새로운 응용(모션, 초상, 아바타 등).
- Q3. rolling cache의 어떤 한계가 후속 연구의 동기가 되었나?
  A3. 윈도우 밖의 과거를 잊어 오래 전의 장면/인물의 일관성을 보장하지 못한다.

### 11.5 8주차 수업 공지 (슬라이드 37)

![p37 8주차 == 중간고사: cheatsheet A4 앞뒤 1장, 퀴즈와 비슷한 유형, 9:15pm 이후 퇴실 가능 && 입실 불가](figures/07_p37.png)

**슬라이드 읽기.** 이 슬라이드는 **강의 내용이 아니라 수업 운영 공지**다. 글만 있다: 제목 "8주차 == 중간고사"(8주차가 중간고사라는 뜻), 항목 "cheetsheet A4 앞뒤 1장"(치트시트 A4 앞뒤 1장; 원문 철자 "cheetsheet"), "퀴즈와 비슷한 유형", "9:15pm 이후 퇴실 가능 && 입실 불가"(오후 9시 15분 이후에는 퇴실이 가능하고 입실은 불가능). `==`와 `&&`는 프로그래밍 기호를 빌린 표기다. (슬라이드)

**녹취로 확인한 내용(강의).** 교수는 이 수업의 끝에서 "다음 주에는 중간고사를 보려고 합니다. 요즘은 외우는 시대가 아니기 때문에 치트 시트를 만들어 오실 수 있고요. A4 앞뒤 한 장 가능하고, 인쇄가 아니고 손글씨로 할 겁니다. 그리고 손글씨도 복사해 오시면 안 됩니다"라고 말했다. 또 "퀴즈 때 보시면 막 외워야 하는 느낌의 문제는 아니었죠. 이해를 했으면 충분히 풀 수 있는 그런 유형"이라고 했고, "9시 15분 이후 퇴실 가능으로 설정할 건데 퇴실 이후에 누가 들어오시면 문제 유출 등의 문제가 있기 때문에 그때부터 입실 불가"라고 설명했다. 슬라이드의 세 항목이 이 발언과 일치한다. (강의)

**읽을 때 주의해야 할 점 셋.** (1) **주차 표기 불일치**: 슬라이드 제목은 "8주차 == 중간고사"이지만 교수는 8주차 수업이 끝날 때 "다음 주에" 중간고사를 본다고 했다. 둘은 어긋나며 녹취만으로 해소되지 않는다. (2) **범위와 성적 비율은 확정되지 않았다**: 교수는 "범위는 어떻게 해야 되나, 오늘 한 것까지 전부..."라고 **질문 형태**로 말했고 학생들의 응답은 확인되지 않는다. 성적 비율("퀴즈 30, 중간 30, 기말 30 이러면 괜찮겠죠?")도 **의견을 묻는 질문형**이다. 녹취는 자동 전사라서 오류가 있을 수 있다. (3) **이후에 변경됨**: 9주차 녹취에서 교수는 "저번 시간에 원래 여러분들 중간고사를 보겠다고 말씀드렸었는데... 설문조사 해 보니까 아니었구나 했고 그래서 오늘은 수업을 합니다"라고 해서 **중간고사는 실시되지 않았다**. 이어서 퀴즈 2도 참석자가 적어 다음 주로 미뤘고, 10주차 녹취에서 "오늘 퀴즈 보고 수업 들으시느라 고생하셨고"라고 말해 **퀴즈 2는 10주차에 실시**되었음을 알 수 있다. 기말고사는 15주차로 11주차 녹취에 언급된다.

**슬라이드 37이 이 장의 학습에 주는 간접적 의미.** 교수가 시험을 암기형이 아닌 이해형이라고 했으니, 외우기보다 **그림을 보고 설명을 직접 다시 만들어 보는** 공부가 맞다. 세 가지를 제안한다. 첫째, 슬라이드 11, 12, 18의 세 그림을 백지에 그려 보고, 각 위치의 조건이 무엇인지 색(빨강/초록)과 부호(`!=`/`=`)로 표시한다. 둘째, 치트시트(A4 앞뒤 1장)에 무엇을 적을지 고르는 과정이 핵심 개념을 고르는 연습이 된다. 이 장의 `시험 대비 총정리`의 개념 12개를 한 장에 압축해 보는 것도 좋다. 셋째, 슬라이드 하단의 "퀴즈와 비슷한 유형"은 이전 퀴즈를 참고하라는 말이지만 이 장은 그 퀴즈의 내용을 알지 못하므로 이전 퀴즈의 형태나 범위를 가정하지 않는다. 이 세 가지는 모두 **필자의 제안**이며 교수의 지시가 아니다. (필자 해석)

**이 장은 시험 범위를 말하지 않는다.** 이 장의 `시험 대비 총정리`는 필자의 학습용 정리이며 **교수가 공지한 범위가 아니다.** 녹취가 자동 전사본이라 위 발언 일부가 틀렸을 수 있고, 어떤 단원이 어느 시험에 포함되는지에 대해서는 교수의 명시적 발언을 확인하지 못했다. 다만 교수가 "이해를 하면 풀 수 있는 유형"이라고 말했으므로, 이 장의 `스스로 점검`과 `시험 대비 총정리`를 **용어를 외우는 대신 자기 말로 설명하는 연습**으로 쓰기를 권한다. (필자 해석)

**스스로 점검 (37)**
- Q1. 슬라이드 37의 내용은 이 장의 개념과 관련 있는가?
  A1. 없다. 수업 운영 공지(치트시트, 퇴실 규칙)다.
- Q2. 슬라이드의 "8주차 == 중간고사"는 실제로 시행되었나?
  A2. 아니다. 9주차 녹취에서 중간고사를 보지 않고 수업을 한다고 했다.
- Q3. 교수가 말한 시험 문제의 성격은?
  A3. 외우는 문제가 아니라 이해하면 풀 수 있는 유형(퀴즈와 비슷한 유형).
