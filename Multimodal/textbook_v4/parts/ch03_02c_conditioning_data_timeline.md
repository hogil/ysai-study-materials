### 5.4 Axis 3: Conditioning, "조건을 어떻게 넣는가" (슬라이드 p21)

![p21 Axis 3: Conditioning. cross-attention(왼쪽)과 in-context(token concatenation, 오른쪽)](figures/03_p21.png)

이 슬라이드에는 설명 문장이 없고 그림 하나와 두 문구뿐입니다. 하단 참조는 Wan 2.1(cross-attention for text), HunyuanVideo(dual -> single stream), Esser et al.의 MMDiT(ICML 2024), NVIDIA Cosmos 3(2026)입니다. 그림의 두 방식을 읽고, 그 선택이 무엇을 뜻하는지 정리하겠습니다.

![p21 원본 그림: cross-attention (one fixed slot per modality, decided at design time) 대 in-context (add a modality by appending tokens)](figures/03_raw21_1.png)

**왼쪽 "cross-attention".** 맨 위 "cross-attention layer" 상자 아래에 회색 "video tokens" 칸 6개가 있고, 아래에서 파란 "text tokens" 상자 하나가 화살표로 이 층에 들어옵니다. 영상 토큰이 Query가 되어 텍스트 토큰(Key/Value)을 읽는 구조입니다. 오른쪽 회색 문구 "one fixed slot per modality, decided at design time"은 **modality(텍스트, 이미지 등)마다 모델 구조에 고정된 자리(slot)를 설계 때 미리 만들어 두어야 한다**는 뜻입니다. 텍스트용 cross-attention 층이 있다면 이미지 조건을 주려면 이미지용 새 경로를 설계해야 합니다.

**오른쪽 "in-context (token concatenation)".** "self-attention over one sequence"라는 한 상자 아래에 `text, text, image, video, video, video, action` 일곱 토큰이 한 줄로 이어 붙어 있습니다. 텍스트(파랑), 이미지와 action(주황), 영상(회색) 토큰이 같은 시퀀스에서 서로를 봅니다. 문구 "add a modality by appending tokens, including ones you did not plan for"는 **새로운 modality는 토큰을 덧붙이기만 하면 되고 설계 때 계획하지 않은 것도 가능하다**는 뜻입니다. LLM이 질문, 답변, 검색된 문서를 모두 토큰으로 이어 붙여 처리하듯 비디오 모델도 텍스트 + 이미지 + 생성할 latent 프레임을 한 시퀀스에 넣는 것입니다(강의).

![누가 누구를 보나: cross-attention형(영상 query만 텍스트를 봄)과 in-context형(전체가 서로를 봄), T=텍스트 2, V=영상 5 (일: 직접 그린 도식)](figures/03_diag_cond_masks.png)

이 도식은 두 방식의 **attention 마스크(누가 누구를 보는가)**입니다. 행이 보는 쪽(query), 열이 보이는 쪽(key/value)이고 진한 칸이 "볼 수 있음"입니다. 왼쪽 cross-attention형에서는 아래쪽 영상 행(V)이 영상 열과 텍스트 열을 모두 보지만, 위쪽 텍스트 행(T)의 영상 열은 비어 있습니다. 즉 **텍스트는 영상을 못 봅니다**(텍스트 표현은 텍스트 인코더에서 이미 끝난 고정된 입력). 오른쪽 in-context형은 모든 칸이 진합니다. 텍스트 토큰도 층마다 영상 토큰의 정보를 받아 갱신됩니다. 빨간 십자선은 텍스트와 영상의 경계입니다.

진한 칸을 세면 차이가 숫자로 보입니다. cross-attention형에서 영상 query 5개는 각각 영상 5개와 텍스트 2개, 총 7개를 보고(`5x7 = 35`), 텍스트 query 2개는 텍스트끼리만 보므로 `2x2 = 4`로 합계 39칸입니다. in-context형은 7개 query가 모두 7개를 봐서 `7x7 = 49`칸입니다. 장난감에서는 약 26% 차이이지만 실제 비디오(영상 111,600, 텍스트 512)에서는 텍스트 쪽 비중이 작아 0.92%만 다릅니다.

![DiT 논문 Fig. 3: 세 가지 조건 주입 블록(adaLN-Zero, cross-attention, in-context conditioning) (논문)](figures/03_paper_dit_fig3.png)

DiT 논문이 같은 선택지를 이미지 확산에서 비교했습니다. 왼쪽 큰 그림은 전체 구조(Noised Latent -> Patchify, Timestep t와 Label y 임베딩 -> N개의 DiT 블록 -> Layer Norm -> Linear and Reshape -> Noise와 Σ)입니다. 가운데 진한 블록 "DiT Block with adaLN-Zero"는 앞서 본 AdaLN 구조(`γ, β, α`)입니다. 오른쪽 두 연한 블록은 **cross-attention 변형**(영상 self-attention 뒤에 별도의 Multi-Head Cross-Attention 층)과 **in-context conditioning 변형**(조건 토큰을 입력 시퀀스에 "Concatenate on Sequence Dimension"으로 붙임)입니다. 논문의 정리는 이렇습니다. in-context는 `cls` 토큰처럼 두 개의 추가 토큰으로 붙여 표준 ViT 블록을 수정 없이 쓸 수 있고 연산 증가가 거의 없습니다. cross-attention은 세 방식 중 Gflops를 가장 많이 더 써서 약 15%의 오버헤드가 생깁니다. 최종적으로는 adaLN-Zero가 가장 낫다고 보고합니다(논문). 이 그림은 슬라이드 p21의 두 방식이 어디서 온 것인지 보여 줍니다. 다만 DiT는 **클래스 라벨이라는 짧은 조건**을 다뤘고, 비디오 모델에서 "긴 텍스트를 어떻게 넣을까"는 여전히 열려 있는 질문입니다.

![CogVideoX 논문 Fig. 3: 전체 구조. 텍스트(T5)와 3D causal VAE 영상 토큰을 이어 붙여 Expert Transformer 블록 N개에 넣고, Text/Vision Expert AdaLN이 각 modality를 따로 변조 (논문)](figures/03_paper_cogvideox_fig3.png)

CogVideoX는 in-context 계열의 한 구현입니다. 아래쪽에서 "A train enters the station."이라는 문장이 Text Encoder(T5)를 거쳐 `z_text`가 되고, 영상은 3D Causal VAE를 거쳐 `z_vision`이 되며, 두 토큰열이 **한 시퀀스로 이어 붙어** 위의 Expert Transformer 블록(N개 반복)에 들어갑니다. 블록 안에는 3D Full Attention, Feed Forward가 있고 각각 앞뒤에 Scale & Shift(`α, β`)와 Gate(`γ`)가 **텍스트용(왼쪽, `Text Expert AdaLN`)과 영상용(오른쪽, `Vision Expert AdaLN`)으로 따로** 있습니다. 시간 `t`는 두 AdaLN 모두로 들어갑니다. 왜 따로 둘까요? 논문 설명대로 두 modality의 특징 공간과 수치 스케일이 크게 다르기 때문입니다. 한 시퀀스 안에서 함께 처리하되 변조(정규화) 파라미터만 modality별로 분리해 정렬을 돕는 것이 expert adaptive LayerNorm이고, 추가 파라미터는 최소입니다(논문). 즉 attention은 텍스트와 영상이 완전히 섞이지만(in-context) 정규화는 각자의 전문가가 맡습니다. HunyuanVideo의 dual -> single stream이 "앞부분에서 파라미터를 분리하고 뒷부분에서 합치는" 것도 같은 고민(두 modality의 분포 차이)을 다른 방식으로 푼 것입니다.


![HunyuanVideo 논문 Fig. 8: 확산 backbone. caption -> CLIP-Large + MLLM(Token Refiner), Dual-stream DiT Block x1/3N -> Single-stream DiT Block x2/3N (논문)](figures/03_paper_hunyuan_fig8.png)

HunyuanVideo는 두 방식의 절충을 택했습니다("Dual-stream to Single-stream hybrid", 슬라이드 하단의 "dual -> single stream"). 처음에는 각자 자기 방에서 일하다가 나중에 한 방에 모이는 구조입니다. 왼쪽 큰 도식을 보면 Caption이 CLIP-Large(전역 텍스트 표현, MLP를 거쳐 시간 임베딩과 합쳐 변조에 사용)와 MLLM(Token Refiner를 거친 텍스트 토큰열)으로 나뉘고, Noisy Input은 Patchify, Linear를 거친 영상 토큰열이 됩니다. 이 두 줄이 먼저 **Dual-stream DiT Block**(전체 블록의 1/3)에 들어갑니다. 가운데 그림처럼 영상과 텍스트가 각자의 Norm, Scale&Shift, QK-Norm을 가지면서 **Attention (w 3D RoPE)**은 둘을 함께 계산하고 각자의 Gate와 MLP로 돌아갑니다. 논문 설명대로 이 단계에서 "각 modality가 서로 간섭 없이 자기에게 맞는 변조(modulation)를 배웁니다." 그 뒤 **Single-stream DiT Block**(2/3N)에서는 오른쪽 그림처럼 두 토큰열을 이어 붙여 하나의 Norm, Attention, MLP로 처리해 "효과적인 다중 modality 융합"을 합니다(논문). 모델 규모는 13B 파라미터, dual 20블록 + single 40블록, 모델 차원 3072, 24개 head입니다(논문 Table 2). 텍스트 인코더는 decoder-only 구조의 MLLM이라 인과적 attention이므로 양방향 정보를 위해 token refiner를 덧붙인다는 점도 눈에 띕니다.

**수치로 비교 (일).** 텍스트가 영상보다 아주 짧다는 점을 숫자로 봅니다. 영상 토큰 111,600개, 텍스트 512개로 가정합니다.
- cross-attention: 점수 `111,600 x 512 = 5.71 x 10^7`쌍. 영상끼리 full self-attention(`1.2455 x 10^10`)의 약 **0.46%**.
- in-context: 한 시퀀스 `112,112`개의 self-attention이므로 `112,112² = 1.2569 x 10^10`쌍. 영상만의 self-attention 대비 약 **0.92%** 증가.
- 즉 텍스트가 영상에 비해 짧아서 두 방식의 비용 차이는 작습니다. 선택 기준은 비용이 아니라 **유연성과 모달리티 간 상호작용**입니다.

**이 설계 선택이 의미하는 것 (강조와 희생).**
- *cross-attention*은 텍스트를 "읽기 전용 참고서"로 취급합니다. 영상이 필요할 때 텍스트를 읽지만 텍스트 표현은 영상에 따라 바뀌지 않습니다. 장점은 구조가 단순하고 사전학습된 텍스트 인코더를 그대로 두며 이미지 모델에서 넘어오기 쉽다는 것입니다(그래서 inflation 시기부터 써 왔습니다). 희생은 새로운 modality(이미지, action)를 붙일 때마다 구조 설계가 필요하다는 것입니다.
- *in-context*는 모든 입력을 "같은 지위의 토큰"으로 봅니다. 텍스트가 영상 토큰과 서로 섞이므로 텍스트-영상 정합이 깊어지고(CogVideoX는 text와 video 임베딩을 이어 붙이되 두 modality의 수치 스케일이 달라 modality별 Expert AdaLN으로 정규화하는 장치를 둠, 논문) 새 modality를 토큰으로 덧붙이면 됩니다. 희생은 텍스트 토큰도 영상과 같은 연산을 겪어 파라미터와 연산이 늘고, 학습 중 텍스트 표현이 흔들릴 수 있다는 것입니다(필자의 추론).
- 교수의 정리: **"어느 쪽이 더 낫다고 정착되지 않은 접근"**이고 "이 개념을 잘 알아두셨으면 좋겠다"(강의). Wan(cross-attention)은 "긴 문맥에서도 지시 이행을 보장한다"고 설명하고(논문), HunyuanVideo와 MMDiT 계열은 이어 붙이기를 택했습니다.

**p21이 다음 장들과 이어지는 곳.** 슬라이드의 `action` 토큰은 이 장 마지막(12절)의 closed loop와, 이후 월드 모델 장에서 "action as a native modality"로 이어집니다.

![in-context로 modality를 덧붙이는 토큰 줄: T2V, I2V, T2V+action (일: 직접 그린 도식)](figures/03_diag_seq_layouts.png)

위 도식은 슬라이드의 한 줄짜리 토큰열을 세 가지 사용 시나리오로 풀어 쓴 것입니다. 첫 줄 T2V는 텍스트 토큰 T, 생성할 영상 토큰 V만 있습니다. 둘째 줄 I2V는 이미지 토큰 I를 영상 토큰 앞에 덧붙입니다. 셋째 줄은 action 토큰 A까지 덧붙여 월드 모델처럼 "행동이 조건인 영상"을 만드는 모습입니다. 어느 줄도 모델 구조를 바꾸지 않고 시퀀스만 길어집니다. 그래서 슬라이드가 "including ones you did not plan for"라고 쓴 것입니다.

**스스로 점검 (Axis 3)**
1. Q. cross-attention과 in-context의 차이를 마스크 관점에서? A. cross-attention은 영상 query만 텍스트를 보고 텍스트는 영상을 못 보는 단방향. in-context는 한 시퀀스 전체가 서로를 보는 양방향.
2. Q. "one fixed slot per modality, decided at design time"은 무슨 뜻인가? A. modality마다 구조에 고정된 연결 경로를 미리 설계해야 하므로 새 modality 추가가 어렵다는 뜻.
3. Q. 111,600 영상 토큰 + 512 텍스트에서 in-context가 영상 self-attention 대비 늘리는 비용은? A. 약 0.92%(`112,112² = 1.2569 x 10^10`).
4. Q. HunyuanVideo의 dual -> single stream은 무엇인가? A. 초반 블록은 영상과 텍스트가 자기 파라미터로 각각 처리하며 attention만 공유하고, 뒤쪽 블록은 두 토큰열을 이어 붙여 한 스트림으로 처리하는 하이브리드.
5. Q. 교수가 이 주제에 대해 한 평가는? A. 어느 쪽이 낫다고 정착되지 않았다.

**자주 헷갈리는 점.** in-context가 항상 우월하다는 근거는 없습니다. in-context를 few-shot 프롬프팅과 혼동하지 마세요(예시를 주는 방식이 아니라 모든 modality를 토큰으로 이어 붙인 하나의 self-attention 구조). 또 "AdaLN으로 `t`를 넣는 것"과 "텍스트를 넣는 방식"은 서로 다른 문제입니다.

### 5.5 Axis 4: Data, "무엇을 학습 데이터로 삼는가" (슬라이드 p22)

![p22 Axis 4: Data. VLM recaption, motion/aesthetic/overlay 필터링, open-closed 격차는 데이터에 있다](figures/03_p22.png)

슬라이드는 세 불릿과 한 줄짜리 파이프라인 그림으로 이루어져 있습니다. (1) **Recaption with a VLM: the model learns the caption distribution, not English**(VLM으로 캡션을 다시 쓴다. 모델은 영어가 아니라 캡션의 분포를 배운다). (2) **Filter motion, aesthetics, overlays: under-filtering shows up as static, watermarked video**(움직임, 미관, 덧씌운 요소를 거른다. 덜 거르면 정지된, 워터마크 있는 영상이 나온다). (3) **Most of the open–closed gap lives here**(공개 모델과 비공개 모델의 격차 대부분이 여기에 있다). 하단 참조는 SVD의 큐레이션 단계, HunyuanVideo, Meta Movie Gen입니다.

![p22 원본 그림: raw video -> shot detection -> motion + aesthetics -> logo/text removal -> VLM recaption -> training set](figures/03_raw22_1.png)

**파이프라인을 한 칸씩.** 공장 조립 라인처럼 단계마다 원료가 걸러지는 과정입니다. (1) **raw video**: 인터넷에서 크롤링한 원본(칸이 가장 큼: 가장 많다). (2) **shot detection**: 장면 전환(컷)을 찾아 한 장면 단위로 자릅니다. 한 클립에 컷이 섞이면 모델이 "갑자기 장면이 바뀌는 영상"을 정상으로 배웁니다. (3) **motion + aesthetics**: 움직임이 너무 적은(정지된) 영상과 미관이 낮은 영상을 거릅니다. (4) **logo/text removal**: 워터마크, 로고, 자막이 큰 영상을 제거합니다. (5) **VLM recaption**(파랑으로 강조): 비전-언어 모델이 영상을 보고 자세한 캡션을 새로 씁니다. (6) **training set**(주황): 최종 (비디오, 캡션) 쌍. 아래 문장 "the surviving fraction is model-specific and rarely published. the stages are not optional."은 **각 단계 후 살아남는 비율은 모델마다 다르고 거의 공개되지 않으며, 이 단계들은 선택사항이 아니다**라는 뜻입니다. 칸의 크기가 줄어드는 것이 살아남는 비율이 점점 작아짐을 암시합니다.

![Stable Video Diffusion 논문 Fig. 2: 컷 검출 전후 비디오당 클립 수(2.65 -> 11.09)와 광학 흐름 점수 분포: 정지 클립이 많음 (논문)](figures/03_paper_svd_fig2.png)

이 그림이 "필터링이 선택이 아닌 이유"를 데이터로 보여 줍니다. 왼쪽 막대 둘은 같은 원본 영상 집합에서 컷 검출 전(Raw, 파랑 2.65)과 후(Processed, 주황 11.09)의 영상당 클립 수이고 비율은 `11.09/2.65 = 4.2`배입니다. 약 4배 더 많은 클립이 나왔다는 것은 원래 하나로 취급되던 영상 안에 컷이 4배 넘게 숨어 있었다는 뜻입니다. 오른쪽 히스토그램의 가로축은 평균 광학 흐름(optical flow, 프레임 사이 움직임의 크기) 점수(0이면 정지), 세로축은 그 점수를 가진 클립 수(단위 10^7)입니다. 0.00 근처의 막대가 가장 높아 분포가 0 쪽에 쏠려 있으니 **거의 정지한 클립이 매우 많다**는 증거이고, 논문은 평균 흐름이 임계값보다 작은 영상을 제거한다고 설명합니다(논문). 거르지 않고 학습하면 모델이 움직이지 않는 영상을 정상으로 배웁니다. 슬라이드의 "under-filtering shows up as static video"가 바로 이것입니다.

![데이터 정제: SVD의 실제 숫자(577M -> 152M 클립)와 슬라이드 p22 파이프라인의 '남는 비율' 예시(가정) (일: 직접 그린 도식)](figures/03_diag_data_funnel.png)

왼쪽 막대는 SVD 논문 Table 1의 실제 숫자입니다(논문). 필터 전 LVD는 577M 클립(212.09년 분량)이고 필터 후 LVD-F는 152M 클립(50.64년 분량)으로, 클립 기준 약 26%, 길이 기준 약 24%만 남습니다. 공개 데이터셋 WebVid-10M(10.7M 클립)과 InternVid(234M 클립)와 비교해 보면 규모 감각이 잡힙니다. 오른쪽은 슬라이드 파이프라인을 깔때기로 그린 것으로, **남는 비율(100, 85, 60, 52...%)은 설명을 위한 가정**입니다(일). 슬라이드가 "거의 공개되지 않는다"고 했으므로 실제 비율은 확인 불가입니다. 핵심은 "처음 양이 많아도 각 단계를 거치면 절반 이하가 남으니 양만 크다고 되는 것이 아니다"입니다.

**실제 모델들의 정제 (논문).**
- *SVD*: 컷 검출(세 가지 fps 수준에서 연속 적용), 클립마다 세 가지 합성 캡션(이미지 캡셔너 CoCa를 중간 프레임에 적용, 비디오 캡셔너 V-BLIP, 둘을 요약하는 LLM), 2fps 광학 흐름으로 정지 장면 제거, OCR로 글자가 많은 클립 제거, 첫/중간/끝 프레임의 CLIP 임베딩으로 미관 점수와 텍스트-이미지 유사도 계산.
- *CogVideoX*: 약 35M개 단일 샷 클립(평균 약 6초) + 이미지 20억 장. 6가지 부정 라벨(Editing 후반 편집, Lack of Motion Connectivity, Low Quality, Lecture Type, Text Dominated, Noisy Screenshots)로 2만 개를 사람이 라벨링해 Video-LLaMA 기반 필터 6개를 학습, 광학 흐름과 미관 점수도 학습 중 임계값을 조정. 캡션은 짧은 캡션 + 프레임별 CogVLM 밀집 캡션을 GPT-4로 요약하고, 속도를 위해 LLaMA2와 CogVLM2-Caption으로 증류.
- *Wan 2.1*: 네 단계 정제. 기본 속성(OCR 텍스트 검출, LAION 미관 분류, NSFW, 워터마크/로고 검출과 자르기, 검은 테두리 자르기, 과노출, 합성 이미지 검출, 흐림, 길이 4초 초과 등), 시각 품질(100개 클러스터에서 고르게 뽑고 사람 점수 1-5로 학습한 평가 모델), 모션 품질(6등급: 최적, 중간, 정지, 카메라 주도, 저품질, 흔들림), 밀집 캡션. 합성 이미지가 10%만 섞여도 성능이 크게 떨어진다고 합니다.
- *Wan-Move*: 캡션 프롬프트가 "움직임과 카메라 시점을 중심으로" 쓰도록 설계되어 모션 조건 모델의 캡션 분포를 맞춤.

**캡션 분포를 배운다는 말.** 교과서 문체로만 공부한 학생이 일상 대화에 서툰 것과 비슷합니다. 모델은 "영어를 이해"하는 것이 아니라, 학습 때 비디오에 붙어 있던 **캡션 문체의 분포**와 영상의 대응을 배웁니다. VLM이 쓴 캡션은 길고 자세하고(카메라, 조명, 움직임까지) 사용자가 쓰는 짧은 문장과 분포가 다릅니다. 이 간극이 7절의 prompt rewriter를 낳습니다(강의에서 "VLM 캡션의 함정"으로 예고).

**open-closed 격차.** 교수는 오픈 모델은 데이터(또는 수집 방법)를 공개하는 편이고 대기업은 비공개라는 점, 그리고 Meta가 Movie Gen에서 제작과 데이터 방법을 자세히 써서 좋아한다는 점을 말했습니다(강의). 슬라이드는 "격차의 대부분이 데이터에 있다"고 주장하지만 이를 정량화한 근거는 슬라이드에 없습니다(확인 불가). 일화: 메타의 비디오 모델 토크에서 "자동차는 잘 만드는데 농구 경기는 못 만든다, 어떻게 보완하나?"라는 질문에 발표자가 "농구 경기 데이터셋을 많이 모으면 됩니다"라고 답했고, 교수는 "그만큼 데이터가 중요하다"고 평했습니다(강의).

> 🎓 강의 메모: 교수는 캡션을 사람이 일일이 붙이는 것은 너무 비싸서 VLM으로 한다, 그리고 움직임이 부드럽고 진짜 같은 영상, 미관이 좋은 영상, 전환이나 자료 화면이 없는 영상만 모은다고 설명했습니다. "모델을 굽는다"는 모델을 학습시킨다는 속어입니다.

**스스로 점검 (Axis 4)**
1. Q. p22의 파이프라인 순서는? A. raw video -> shot detection -> motion + aesthetics -> logo/text removal -> VLM recaption -> training set.
2. Q. "the model learns the caption distribution, not English"의 뜻은? A. 모델은 언어 자체가 아니라 학습 캡션의 문체/분포와 영상의 대응을 배운다.
3. Q. 덜 거를 때 나타나는 현상은? A. 정지한 영상, 워터마크가 있는 영상이 생성된다(HARIVO의 Shutterstock 워터마크가 한 예).
4. Q. SVD가 577M을 필터링해 남긴 비율은? A. 152M 클립으로 약 26%.
5. Q. open-closed 격차가 어디에 있다고 슬라이드가 말하나? A. 대부분 데이터에.

**자주 헷갈리는 점.** recaption이 "영어 실력을 높인다"는 뜻이 아닙니다. 또 필터링은 선택이 아니라 필수 단계("the stages are not optional")이고, 필터를 많이 한다고 무조건 좋은 것도 아닙니다(다양성 손실, 필자의 주의).

---

## 6. 타임라인: 오픈 대 클로즈드 (슬라이드 p23)

![p23 Timeline: closed / API only(위)와 open weights(아래), 2022-2026](figures/03_p23.png)

가운데 화살표 위가 **closed / API only**(코드와 가중치를 공개하지 않고 API로만 쓰게 하는 모델), 아래가 **open weights**(가중치를 공개한 모델)입니다. 슬라이드의 내용을 표로 옮기고, 필자가 이번에 논문으로 확인한 사실을 덧붙입니다.

| 연도 | closed / API only | open weights |
|---|---|---|
| 2022 | Imagen Video, Make-A-Video | Video Diffusion Models |
| 2023 | Gen-2 | Video LDM, SVD, AnimateDiff |
| 2024 | Sora | CogVideoX, Mochi, HunyuanVideo, LTX-Video |
| 2025 | Veo 3, Sora 2, Kling, Seedance, Genie 3 | Wan 2.1 / 2.2 |
| 2026 | ? | Cosmos 3, Helios, HunyuanVideo 1.5, LTX-2 |

**읽는 법.** 표를 가로(연도)로 읽으면 같은 해에 비공개 모델이 앞서고 공개 모델이 한두 해 뒤따르는 구도가 보입니다. 세로(위아래)로 읽으면 "이 비공개 모델의 대안으로 무엇을 쓸 수 있는가"를 찾을 수 있습니다. 교수가 이 타임라인을 만든 이유가 바로 이것입니다. 대기업 모델은 코드 공개 없이 API call로만 쓰게 하는데(교수는 "그런 애들을 저는 좀 미워하는 편"이라고 농담), 예를 들어 Veo 3를 쓰고 싶은데 토큰 비용이 크면 상응하는 오픈 모델을 받아 직접 돌려서 "완전히 같은 품질은 아니어도 근접한 것"을 얻을 수 있다는 것입니다(강의). 같은 의미에서 마지막 칸 2026년의 closed 칸의 "?"는 "아직 알 수 없다"는 표시입니다.

**필자가 확인한 오픈 모델 사실 (논문).**
- *CogVideoX(2024, Tsinghua + Zhipu AI)*: 2B와 5B 모델을 공개했고 text-to-video와 image-to-video 버전이 있으며, 논문 초록은 최대 10초, 16fps, 768x1360 해상도의 영상을 생성한다고 적습니다. 논문은 "첫 상용급 오픈소스 비디오 생성 모델"이라고 표현합니다.
- *HunyuanVideo(2024)*: 13B 파라미터의 기반 모델과 causal 3D VAE, MLLM 텍스트 인코더를 공개했습니다.
- *LTX-Video(2024)*: 1:192 압축 VAE로 5초 24fps 768x512 영상을 H100에서 약 2초에 생성합니다(실시간보다 빠름).
- *Wan 2.1(2025)*: 1.3B와 14B 모델을 공개했고, 논문은 Wan-Bench 가중 점수에서 Wan 14B가 0.724로 Sora 0.700, HunyuanVideo 0.673, Mochi 0.639보다 높고, VBench 총점 86.22%(시각 품질 86.67%, 의미 일관성 84.44%)로 리더보드 1위를 주장합니다. 이 숫자들은 13절에서 다시 다룹니다. 비교 대상에 Sora와 중국 상용 모델들이 들어 있다는 점이 "오픈 모델이 비공개 모델과의 격차를 줄였다"는 슬라이드의 흐름과 맞습니다.
- *Mochi, Wan 2.2, Cosmos 3, Helios, HunyuanVideo 1.5, LTX-2, Veo 3, Sora, Sora 2, Kling, Seedance, Genie 3, Gen-2*: 슬라이드에는 이름만 있고 이 장에서 상세 사양을 확인하지 않았습니다(확인 불가). 특히 2026년 항목은 슬라이드의 주장을 그대로 따릅니다.

**이 타임라인에서 배울 것 (필자의 정리).** (1) 2022년의 공개 모델은 VDM뿐이고 구조는 이 장 2-4절의 inflation/factorized 계열이었습니다. (2) 2024년에 공개 모델이 한꺼번에 나왔고(CogVideoX, Mochi, HunyuanVideo, LTX-Video) 이들이 5절의 네 축 체크리스트를 만들었습니다. (3) 2025년 이후 closed 모델은 오디오(Veo 3의 native audio)와 월드 모델(Genie 3)처럼 비디오 밖으로 확장되고, 공개 모델도 Wan을 중심으로 빠르게 따라갑니다. 이 확장은 7절 이후와 다음 장들의 주제입니다.

**스스로 점검 (6절)**
1. Q. 2025년 오픈 모델의 대표는? A. Wan 2.1 / 2.2. 같은 해 closed: Veo 3, Sora 2, Kling, Seedance, Genie 3.
2. Q. 이 타임라인을 왜 만들었나? A. closed 모델에 상응하는 오픈 대안을 찾을 수 있게(교수).
3. Q. closed / API only와 open weights의 차이는? A. 가중치와 코드를 공개하지 않고 API로만 쓰게 하는 것 대 가중치를 공개해 직접 내려받아 돌릴 수 있는 것.

**자주 헷갈리는 점.** open weights는 "데이터와 학습 코드까지 모두 공개"를 뜻하지 않습니다. 가중치가 공개되어도 학습 데이터 수집 과정은 비공개일 수 있고, 그래서 슬라이드 p22가 "격차의 대부분이 데이터에 있다"고 한 것입니다.

---
