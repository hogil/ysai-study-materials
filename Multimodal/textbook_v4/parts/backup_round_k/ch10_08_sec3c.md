### 3.7 해상도와 토큰 수 (2): 이미지 크기에 따라 토큰 수가 변하는 Qwen2-VL (p19)

![p19 Resolution vs. token count: Dynamic resolution (Qwen2-VL). 위: QwenLM Decoder, 아래 Vision Encoder(Native Resolution Input). 입력 4종과 토큰 수: Picture 1(높이 8204, 너비 1092의 블로그 페이지) 11427 tokens, Picture 2(높이 28, 너비 224) 8 tokens, Picture 3(높이 700, 너비 1260의 산과 바다) 1125 tokens, Video 1(16s, 높이 336, 너비 644의 요트) 2208 tokens](figures/10_p19.png)

**슬라이드가 말하는 것** (슬라이드): p18과 같은 제목 "Resolution vs. token count"와 첫 줄 "More pixels → more tokens → more compute", 소제목 **"Dynamic resolution (Qwen2-VL)"**.

**그림 읽기** (슬라이드 이미지): 아래에서 위로 읽는다.

1. **맨 아래: 입력 4종 (원본 크기대로)**
   - Picture 1: 높이 **8204** x 너비 **1092**. 세로로 아주 긴 블로그 웹페이지("Hello Qwen2" 소개글 스크린샷).
   - Picture 2: 높이 **28** x 너비 **224**. 한 줄짜리 작은 이미지(수식 같은 글줄).
   - Picture 3: 높이 **700** x 너비 **1260**. 바다 위의 산 풍경.
   - Video 1: 길이 **16s**, 높이 **336** x 너비 **644**. 바다 위의 요트가 찍힌 프레임들.
2. **Vision Encoder, "Native Resolution Input" (회색 가로 상자)**: 이미지를 **resize하지 않고 원래 크기대로** 받는다.
3. **토큰 개수 괄호 (색 괄호)**: Picture 1 → **11427 tokens**, Picture 2 → **8 tokens**, Picture 3 → **1125 tokens**, Video 1 → **2208 tokens**. 각 입력의 크기에 비례해서 토큰 수가 변한다.
4. **QwenLM Decoder (큰 회색 상자)**: 위 토큰들(그림 위쪽의 이미지/비디오 토큰과 글 토큰이 섞인 줄)을 **이어 붙여** 한 LLM이 처리한다. 글 토큰은 "Images and videos here.", "Picture 1 is an image from a blog" 같은 문장이다.

> 🎓 강의 메모 (강의) [45:23-46:57]: "큐원 2 VL(전사 '큐원'은 Qwen의 오인식)은 요즘 VLM을 쓴다 그러면 거의 기본으로 쓰는 모델 중 하나죠. 이 모델은 LLM에 이런 이미지를 토큰으로 넣기 위해서, 되게 **다양한 사이즈의 이미지**가 있을 때 이걸 그냥 아무렇게나 나와도 다 똑같은 방식으로 ..." (강의, 오인식 정리). 즉 교수는 **방법의 세부를 설명하지 않았다**. 아래는 논문에서 확인한 세부다.

**Qwen2-VL의 방법 (논문, arXiv 2409.12191, Qwen Team, 2024, 3.1절)**:

1. **Naive Dynamic Resolution**: 이미지를 임의의 해상도로 받아 **가변 개수의 시각 토큰(visual token)**으로 바꾼다.
2. **ViT 수정**: 원래의 **절대 위치 임베딩(positional embedding)을 제거**하고 **2D-RoPE**를 도입했다. 해상도가 다른 이미지들을 하나의 시퀀스로 **패킹**하되 GPU 메모리를 위해 패킹 길이를 제한한다. ViT는 **675M** 파라미터(parameter)이고 2B, 7B, 72B의 모든 LLM에 같은 ViT를 쓴다.
3. **2 x 2 토큰 병합(token merging)**: ViT 뒤의 **간단한 MLP 층**이 **인접한 2 x 2 토큰을 하나**로 압축한다. 압축된 토큰 앞뒤에 특수 토큰 `<|vision_start|>`와 `<|vision_end|>`를 둔다. 논문 예: **224 x 224 이미지를 patch_size = 14의 ViT로 인코딩하면 LLM에 들어가기 전에 66 토큰**이 된다.
4. **토큰 수 공식 (일 + 논문)**: 224 / 14 = 16 → 16 x 16 = 256 패치 → 2 x 2 병합으로 /4 = 64 토큰 + 시작/끝 특수 토큰 2개 = 66. 일반적으로 이미지를 **28의 배수**로 맞추고(14 x 2) 토큰 수는 (H / 28) x (W / 28)이다(특수 토큰 제외). Qwen2.5-VL 논문도 "28의 배수로 resize"한다고 적는다.

**슬라이드 숫자를 이 공식으로 검산 (일)**:

| 입력 | H, W | H/28 | W/28 | 토큰 수 | 슬라이드 |
|---|---|---|---|---|---|
| Picture 1 | 8204 x 1092 | 293 | 39 | 293 x 39 = **11,427** | 11427 |
| Picture 2 | 28 x 224 | 1 | 8 | 1 x 8 = **8** | 8 |
| Picture 3 | 700 x 1260 | 25 | 45 | 25 x 45 = **1,125** | 1125 |

세 값이 모두 **정확히 일치**한다(14px 패치 기준으로 보면 Picture 1은 586 x 78 = 45,708개, Picture 3은 50 x 90 = 4,500개, Picture 2는 2 x 16 = 32개이고 모두 /4). 또 교수의 "28 x 224 → 8개"와도 같다. **attention 비용의 감각**: Picture 1을 한 번에 LLM에 넣으면 11,427^2 = 약 1.3억 쌍이고 Picture 2는 8^2 = 64쌍이다. 이미지마다 토큰 수가 이렇게 다르다.

**비디오의 2208 (논문 + 일 계산)**: 논문은 비디오를 **초당 2프레임**으로 샘플링하고 **깊이 2의 3D convolution**으로 시간 방향 두 프레임을 묶어 "2D 패치 대신 3D 튜브"를 처리한다고 한다(이미지는 같은 프레임 2장을 복제한 것으로 취급). 비디오 한 개의 총 토큰은 학습(training) 때 **16,384개**로 제한한다. Video 1의 해상도 336 x 644는 28의 배수로 12 x 23 = 276개의 토큰이 두 프레임 묶음당 나온다. 2208 / 276 = **8**이므로 8개의 시간 묶음, 즉 16 프레임에 해당한다. 길이 16s이므로 **초당 1프레임**의 샘플링이다. 논문 본문(2 fps)대로라면 16초는 32프레임 = 4,416 토큰이 된다. 따라서 슬라이드 그림의 2208이 어떤 샘플링 설정으로 만든 값인지는 **확인 불가**이며 위 설명은 숫자의 일치만 보인 것이다. (이 슬라이드의 숫자 11427, 8, 1125, 2208은 논문 본문 텍스트에서는 찾지 못했고, 논문의 그림 이미지에만 있는 값으로 보인다. 일.)

**토큰 개수의 제한 (논문 3.3.1절 ablation)**: dynamic resolution을 쓸 때 min_pixels = 100 x 28 x 28, max_pixels = 16384 x 28 x 28로 제한한다. 즉 이미지 하나가 **최소 100 토큰, 최대 16,384 토큰**이다(ablation 설정 기준). 평균 시각 토큰(visual token)은 **1,924개**이고, 고정 해상도 설정(64, 576, 1600, 3136 토큰)과 비교한 표 7에서 InfoVQA 75.89, RealWorldQA 70.07, OCRBench 866, MMMU 53.44를 보고한다. 즉 문서나 인포그래픽처럼 해상도가 중요한 과제에서 이득이 크다.

**학습(training) 단계 (논문 3.2절)**: 3단계로 나눈다.

| 단계 | 학습되는 것 | 데이터 |
|---|---|---|
| 1단계 | **ViT만** (DFN으로 초기화, 고정 위치 임베딩(positional embedding)을 2D-RoPE로 교체) | 약 6,000억 토큰 |
| 2단계 | **모든 파라미터(parameter)** 해제 | 추가 8,000억 토큰의 이미지 관련 데이터 |
| 3단계 | **ViT는 잠그고 LLM만** 지시 데이터로 미세조정(fine-tuning) | ChatML 형식 대화 |

사전학습(pretraining) 전체에서 **글 토큰에만 supervision**을 준다. 누적 처리 토큰은 1.4조 개다(Qwen2.5-VL 논문은 Qwen2-VL이 1.2T였다고 적어 두 논문이 서로 다르다).

**LLaVA 방식과 무엇이 다른가 (일)**: LLaVA-HD는 **고정 크기의 인코더를 여러 번** 쓴다(타일). Qwen2-VL은 **인코더 자체를 임의 해상도에 맞게 바꾼다**(절대 위치 임베딩(positional embedding) 제거 + 2D-RoPE). 그래서 타일 경계 문제가 없고 토큰 수가 이미지 크기에 자연스럽게 비례하지만, 인코더를 새로 학습해야 한다(1단계가 ViT 단독 학습인 이유).

#### 3.7 보강 1: 슬라이드 p19의 출처와 숫자 확인

![p19 그림 확대](figures/10_p19_crop_a.png)

*그림 3.7-1 (슬라이드 p19 확대). 아래부터 입력 4종(Picture 1 8204 x 1092, Picture 2 28 x 224, Picture 3 700 x 1260, Video 1 16 s 336 x 644), 가운데 Vision Encoder("Native Resolution Input"), 위로 올라가며 이미지/영상별 토큰 수(11427, 8, 1125, 2208 tokens)가 표시되고, 맨 위 QwenLM Decoder가 이 토큰들과 글 토큰("Images and videos here.", "Picture 1 is an image from a blog")을 한 줄로 처리한다.*

**이 그림을 보는 순서 (슬라이드 이미지)**: 맨 위 두 줄이 슬라이드의 문구다. "More pixels → more tokens → more compute"와 "Dynamic resolution (Qwen2-VL)"이다. 그림은 아래에서 위로 읽는다. 맨 아래에 입력 네 개가 있다. 왼쪽부터 Picture 1(세로로 긴 문서 캡처, Height 8204), Picture 2(Height 28, Width 224의 매우 얇은 띠), Picture 3(풍경 사진, Height 700, Width 1260), Video 1(Time 16s, Height 336, Width 644의 프레임 묶음)이다. 입력 위의 "Native Resolution Input" 화살표가 "Vision Encoder" 상자로 올라간다. 그 위 줄에는 색칠된 토큰 칸이 이어지고 아래에 괄호로 각 입력의 토큰 수가 적혀 있다. Picture 1 11427 tokens, Picture 2 8 tokens, Picture 3 1125 tokens, Video 1 2208 tokens다. 맨 위 "QwenLM Decoder"가 이 토큰들과 양쪽의 글 토큰("Images and videos here.", "Picture 1 is an image from a blog")을 한 줄로 처리한다. 읽을 때 입력 크기가 달라도 크기를 하나로 고정하지 않고 그대로 받아 토큰 수가 달라진다는 점을 보자.

이 슬라이드는 **Qwen2-VL 논문의 Figure 2를 그대로 가져온 것**이다. 논문 4쪽의 같은 그림이다.

![Qwen2-VL 논문 Fig. 2](figures/10_paper_qwen2vl_fig2.png)

*그림 3.7-2 (논문 2409.12191, Fig. 2). 캡션: "Qwen2-VL은 선명도, 해상도, 극단적인 가로세로 비율과 관계없이 이미지 내용을 정확히 식별하고 이해할 수 있다". 슬라이드와 같은 그림이며, 숫자 11427, 8, 1125, 2208은 본문 텍스트가 아니라 이 그림 안에만 적혀 있다(논문 PDF의 텍스트에서 검색되지 않음).*

**토큰 수 공식 검산 (일 + 논문).** 논문 2.1절은 ViT 뒤의 MLP가 이웃한 2 x 2 토큰을 하나로 압축하며 "224 x 224 이미지를 patch_size 14의 ViT로 인코딩하면 LLM에 들어가기 전에 66 토큰이 된다"고 적는다. 16 x 16 = 256패치를 4로 나눠 64, 여기에 `<|vision_start|>`, `<|vision_end|>` 두 개를 더한 값이다. 그러므로 (특수 토큰을 빼면) 토큰 수는 (H/28) x (W/28)이다.

![슬라이드 숫자와 공식의 일치](figures/10_diag_m_qwen_slide_tokens.png)

*그림 3.7-3 (일: 직접 계산). 왼쪽: Picture 1 293 x 39 = 11,427, Picture 2 1 x 8 = 8, Picture 3 25 x 45 = 1,125로 슬라이드 숫자와 정확히 일치. 오른쪽: Video 1의 2,208을 만드는 세 가지 계산(아래 설명).*

**Video 1의 2,208: 이번에 확인한 것과 남은 불확실성.** 이 숫자는 처음 보면 논문 본문의 "초당 2프레임"과 맞지 않아 보인다. 이번에 확인한 사실은 다음과 같다.

1. 336 x 644를 28로 나누면 12 x 23 = 276토큰이 **시간 묶음 하나**(연속한 두 프레임을 깊이 2의 3D convolution으로 합친 것)에서 나온다. 2,208 = 8 x 276이므로 시간 묶음이 8개, 즉 프레임이 16개다.
2. 논문 본문은 영상을 "초당 2프레임으로 샘플링하고 깊이 2의 3D convolution으로 처리하며, 영상 하나의 토큰 총합을 16,384로 제한한다"고 적는다(논문 2.1절). 이 규칙을 16초에 그대로 적용하면 프레임 32개, 묶음 16개, 16 x 276 = **4,416**이다(그림 3.7-3의 (B)). 2,208이 되려면 (A) 1 fps(프레임 16개)이거나, (C) 2 fps에 프레임 해상도를 절반(168 x 644, 6 x 23 = 138토큰)으로 줄여야 한다. 후자는 16,384 한도에 걸리지 않는 4,416토큰에는 필요 없는 조정이라 가능성이 낮다.
3. 후속 논문 Qwen2.5-VL의 Figure 1은 **같은 구성의 그림**(Picture 1-3은 그대로, Video 1만 8초 392 x 644로 교체)에서 영상 토큰 수를 "644 / 1288 / 2576"으로 적고, 그림 안에 "0.5 FPS / 1 FPS / 2 FPS, Dynamic FPS sampling"이라고 표시한다. 392 x 644는 14 x 23 = 322토큰이 한 묶음이고, 8초를 0.5 fps(프레임 4개 = 묶음 2개)로 보면 644, 1 fps(프레임 8개, 묶음 4개)면 1,288, 2 fps(프레임 16개, 묶음 8개)면 2,576이다.

![Qwen2.5-VL 논문 Fig. 1](figures/10_paper_qwen25vl_fig1.png)

*그림 3.7-4 (논문 2502.13923, Fig. 1). Qwen2.5-VL 프레임워크. 위 Qwen2.5 LM Decoder, 아래 Vision Encoder(Native Resolution Input). Video 1(8s, 높이 392 x 너비 644) 위의 작은 표는 fps(0.5, 1, 2)에 따른 "Sampled MRoPE Time IDs"를 보이고 "Tokens per second: 2", "Absolute time 0.0s ... 8.0s"가 적혀 있다. 오른쪽은 ViT 블록(Window Attention을 쓰는 블록 x M개와 Full Attention 블록 x 1이 반복)과 아래 Conv3D(2x14x14), "Window partition 112 x 112".*

이 유추로 보면 Qwen2-VL 그림의 2,208도 **16초를 1 fps로 샘플링한 값**(가설 A)으로 읽는 것이 가장 자연스럽다. 그러나 이것은 Qwen2-VL 논문이 직접 말한 것이 아니라 후속 논문 그림과의 숫자 유사성에서 온 **추정**이다. 그림이 설명용이라 본문의 2 fps 설정과 일부러 맞추지 않았을 수도 있다. 정리: 슬라이드 p19 = 논문 Fig. 2(확인), 세 이미지 토큰 수 = (H/28)(W/28)(확인), Video 1의 2,208 = 묶음 8개 x 276(확인), 그 묶음 8개가 1 fps에서 나왔는지는 **확인 불가(추정: 1 fps)**.

#### 3.7 보강 2: Qwen2-VL을 블록별로

![Qwen2-VL-7B의 forward 모양](figures/10_diag_m_qwen_forward.png)

*그림 3.7-5 (일: 직접 그린 도식, 설정은 공개 config.json). 700 x 1260 이미지 한 장: 3 x 700 x 1260(28의 배수이므로 리사이즈 없음) -> 14 x 14 패치 50 x 90 = 4,500개(이미지는 같은 프레임 2장으로 취급되어 패치당 2 x 14 x 14 x 3 = 1,176개 값) -> ViT(약 675M, 32층, 폭 1280, 16 head, 2D-RoPE, 절대 위치 임베딩(positional embedding) 없음) 4,500 x 1280 -> 2 x 2 병합 MLP(이웃 4개를 이어 붙인 1,125 x 5,120을 MLP로 1,125 x 3,584) -> `<|vision_start|>` + 시각 토큰(visual token) 1,125개 + `<|vision_end|>`가 글 토큰과 한 줄 -> Qwen2-7B(28층, 폭 3584, 28 head, KV head 4(GQA), M-RoPE).*

1. **가변 크기 입력**: 이미지는 28의 배수로 맞추고(min_pixels, max_pixels 범위 안에서) 리사이즈 없이 비율을 보존한다. LLaVA가 336 x 336으로 눌러 담는 것과 다른 점이다.
2. **ViT에서 절대 위치 임베딩(positional embedding)을 없애고 2D-RoPE**: 학습(training) 때 본 크기에 묶인 위치 표를 쓰지 않고, 패치의 (행, 열) 좌표를 회전각으로 쓰는 상대 위치 방식이라 어떤 해상도에도 적용된다(기초 3절 RoPE, 기초 4-4절).
3. **2 x 2 병합 MLP**: 이웃 4개를 **평균이 아니라 이어 붙여**(4 x 1280 = 5120) MLP로 LLM 차원(3584)으로 바꾼다. 정보를 버리는 것이 아니라 4개의 패치 벡터를 한 토큰의 벡터 안에 담는 것이다. LLM이 감당할 토큰 수가 4분의 1이 된다. (병합 MLP 구성은 공개 구현에 따른 것으로 논문 본문에는 "간단한 MLP"로만 적혀 있다.)
4. **시작/끝 특수 토큰**: 이미지가 어디서 시작하고 끝나는지를 글 토큰처럼 알려 준다. 이미지 여러 장과 글이 섞여도 경계가 분명하다.
5. **통합 이미지/영상**: 영상은 2 fps로 샘플링한 프레임을 3D convolution(깊이 2)으로 두 프레임씩 묶어 시퀀스 길이를 늘리지 않고 프레임 수를 늘린다. 이미지는 같은 프레임 2장으로 취급한다(논문).

**M-RoPE.** 위치를 시간, 높이, 너비 세 성분으로 나눈다(기초 3-4절의 맛보기를 이어서). 각 어텐션(attention) head의 회전 차원 64쌍을 (t, h, w) = (16, 24, 24)쌍으로 나눠 쓴다(공개 config의 `mrope_section`, 코드 확인). 규칙은 논문 2.1절에 이렇게 적혀 있다. 글은 세 성분이 같은 ID를 써서 1D RoPE와 똑같다. 이미지에서는 시간 ID가 모든 시각 토큰(visual token)에서 고정이고 높이, 너비 ID가 격자 위치를 따른다. 영상에서는 시간 ID가 프레임(묶음)마다 늘고 높이, 너비는 이미지와 같다. 여러 모달리티가 이어질 때는 앞 모달리티의 최대 ID + 1에서 새로 시작한다.

![Qwen2-VL 논문 Fig. 3](figures/10_paper_qwen2vl_fig3.png)

*그림 3.7-6 (논문 2409.12191, Fig. 3). M-RoPE 시연. 영상 프레임(개 사진 격자)에 (시간, 높이, 너비) 위치 ID가 붙고, 그 뒤 글 토큰 "This video features a dog, specifically a Shiba ..."은 ID가 (4,4,4), (5,5,5), ... 처럼 세 성분이 같은 값으로 이어진다.*

**이 그림을 보는 순서 (논문)**: 왼쪽에는 개 사진(검은 모자를 쓴 시바견)이 세 장 겹쳐 있다. 각 장은 3 x 4 격자로 나뉘어 칸마다 (시간, 높이, 너비) 세 숫자가 적혀 있다. 맨 앞 프레임은 (0, 0, 0), (0, 0, 1), ..., (0, 2, 3), 가운데 프레임은 (1, 0, 0) ... , 맨 뒤 프레임은 (2, 0, 0) ...이다. 시간 성분은 프레임 번호이고 높이와 너비는 한 프레임 안의 행과 열 번호다. 가운데에는 영상 뒤에 이어지는 글 "This video features a dog, specifically a Shiba ......"이 있고 글자 아래의 위치 ID가 (4, 4, 4), (5, 5, 5), (6, 6, 6), ...처럼 세 성분이 같은 값으로 하나씩 늘어난다. 글은 영상이 쓴 최대 ID(3) 다음인 4부터 시작한다. 오른쪽의 비스듬한 파란 칸 묶음은 "(Time, height, width)"로 위치 정보가 세 축으로 구성된다는 개념 그림이다. 읽을 때 글 토큰에서는 세 성분이 같아 일반 1D RoPE와 똑같이 동작하고, 이미지와 영상에서만 세 성분이 다르다는 점을 확인하자.

![M-RoPE 위치 ID 토이](figures/10_diag_m_mrope_ids.png)

*그림 3.7-7 (일: 직접 계산, 논문 규칙). 글 "Describe this :"(ID 0-2) + `<|vision_start|>`(3) + 이미지 격자 2 x 3 + `<|vision_end|>` + 글. 이미지 토큰 6개는 t = 4로 같고 (h, w)가 (4,4), (4,5), (4,6), (5,4), (5,5), (5,6)이다. 이미지 안의 최대 ID는 6이므로 다음 토큰(vision_end)은 7에서 시작한다. 같은 줄을 1D로 번호를 매겼다면 이미지 토큰이 4-9, vision_end가 10, 그 뒤 글이 11이다.*

이것이 주는 효과는 두 가지다. (1) **2D 구조 유지**: 바로 아래 이웃 패치(h + 1)와의 거리가 1이고, 1D로 펼친 번호에서는 격자 너비(이 토이에서는 3)만큼 떨어진다. 해상도가 크면 이 차이가 크다(예: 폭 45 격자면 45). (2) **ID가 천천히 커진다**: 시각 토큰(visual token)이 많아도 최대 ID가 높이/너비 폭만큼만 늘어 더 긴 입력으로 외삽하기 쉽다. 논문은 이 장점을 두 가지로 확인한다. 아래 표는 Qwen2-1.5B와 ViT-L 설정의 ablation(Table 8)이다.

![Qwen2-VL 논문 Table 8과 Fig. 5](figures/10_paper_qwen2vl_tab8_fig5.png)

*그림 3.7-8 (논문 2409.12191, Table 8과 Fig. 5). 위: 1D-RoPE 대 M-RoPE. 이미지 벤치마크 MathVista 39.2 대 43.4, MMB 58.6 대 60.6, DocVQA 82.5 대 82.8, ChartQA 68.0 대 68.4, TextVQA 71.3 대 71.8(InfoVQA 50.8 대 50.3, RWQ 54.5 대 53.7은 M-RoPE가 약간 낮음). 영상 벤치마크 PerceptionTest 46.6 대 47.4, NextQA 43.9 대 46.0, STAR 55.5 대 57.9로 영상에서 이득이 더 일관된다. 아래: Qwen2-VL-72B를 Video-MME 중간 길이 영상에서 추론(inference) 길이를 바꿔 평가한 결과. 학습(training) 길이는 16K 토큰이었는데 추론 길이가 8K에서 약 68, 16K 70.1, 32K 70.4, 48K 71.3, 64K 70.4, 80K 71.1로, 학습 길이를 넘어서도 성능이 유지되었다.*

**학습(training) 단계와 무엇이 학습되나.** 1단계: **ViT만** 학습(DFN으로 초기화하고 고정 위치 임베딩(positional embedding)을 2D-RoPE로 교체, 약 6,000억 토큰의 이미지-글 쌍), 2단계: 모든 파라미터(parameter)를 풀어 추가 약 8,000억 토큰, 3단계: ViT를 얼리고 LLM만 지시 데이터로 미세조정(논문 2.2절). 글 토큰에만 손실(loss)을 준다. LLaVA의 "CLIP은 얼린다"와 달리 Qwen2-VL은 **눈 자체를 해상도 유연한 형태로 새로 학습**한다. 대신 1단계의 학습 비용과 데이터가 필요하다.

![해상도 정책별 토큰과 KV cache](figures/10_diag_m_policy_curve.png)

*그림 3.7-9 (일: 직접 계산). 왼쪽: 정사각 입력 한 변에 따른 이미지당 시각 토큰(visual token) 수. 고정 336 px는 576으로 일정, AnyRes식 타일은 타일 수의 제곱에 비례해 계단식, 네이티브는 (변/28)^2로 연속적으로 는다. 오른쪽: 같은 토큰 수에서 KV cache. Vicuna-7B식(MHA, 토큰당 0.5 MiB)은 576토큰에 288 MiB, 11,427토큰에 약 5.6 GiB이지만, Qwen2-7B(KV head 4인 GQA, 토큰당 2 x 28층 x 4 x 128 x 2 B = 약 0.055 MiB)는 같은 토큰 수에서 약 9분의 1(11,427토큰 약 625 MiB)이다.*

이 그림은 중요한 설계 교훈을 하나 더 준다. **토큰 수가 같아도 LLM이 GQA 같은 KV 절약 구조를 쓰면 이미지 하나가 먹는 메모리가 훨씬 줄어든다**. 따라서 고해상도 이미지를 감당하는 데는 토큰 압축(2 x 2 병합)과 KV 구조(GQA)가 함께 기여한다(일, 계산).

#### 3.7 보강 3: Qwen2.5-VL, 달라진 점과 절대 시간

Qwen2.5-VL(논문 2502.13923)은 네 가지를 바꾼다. (1) ViT를 **처음부터** 새로 학습하고 **window attention**을 쓴다. 공개 설정으로 윈도 크기 112 px(= 8 x 8 패치), **전체 어텐션(attention)은 4개 블록(7, 15, 23, 31번)**뿐이다(코드/config 확인). 대부분의 블록이 국소 창 안에서만 attention을 계산하므로 비용이 토큰 수의 제곱이 아니라 선형에 가깝게 는다. (2) **dynamic FPS**: 영상의 샘플링 속도를 가변으로 두어 시간 방향으로도 동적 해상도(dynamic resolution)를 확장한다(논문). (3) **절대 시간에 정렬된 MRoPE**: Qwen2-VL에서는 시간 ID가 입력 프레임 수에 묶여 있어 "초당 몇 프레임인지"를 반영하지 못했다. 이제 시간 ID 간격을 실제 시간 간격에 비례하게 만들어 같은 시각에는 fps와 무관하게 같은 ID가 되게 한다(논문). 공개 코드의 규칙은 `interval = tokens_per_second x (한 시간 묶음이 덮는 초)`이고 7B 설정이 `tokens_per_second = 2`이므로 **ID 한 칸이 0.5초**다. 이 값은 논문 본문에는 없고 코드 문서와 설정 파일에서 확인했다(코드 확인, 논문 본문에는 없음). (4) 사전학습(pretraining) 규모가 1.2조에서 약 4.1조 토큰으로 늘었다(논문). 또 박스와 점 좌표를 이미지의 **절대 크기**로 쓰고(정규화 좌표 대신), 문서를 HTML 형식으로 파싱하는 데이터를 넣었다(논문).

![절대 시간 정렬 M-RoPE 토이](figures/10_diag_m_abs_time_ids.png)

*그림 3.7-10 (일: 직접 그린 도식, 코드 규칙). 6초 영상을 2 fps(묶음 6개, 묶음당 1초)와 1 fps(묶음 3개, 묶음당 2초)로 샘플링하면 묶음의 시간 ID는 각각 0, 2, 4, 6, 8, 10과 0, 4, 8이다. 묶음이 몇 개인가와 관계없이 같은 시각(예: 4초 지점)은 같은 ID(8)를 갖는다.*

**이 그림을 보는 순서 (일)**: 그림은 위아래 두 줄로 같은 6초 영상을 다르게 샘플링한 결과를 비교한다. 위 줄은 2 fps다. 프레임 12개가 시간 묶음 6개(묶음당 1초)가 되고 묶음마다 시간 ID가 0, 2, 4, 6, 8, 10으로 붙는다. 아래 줄은 1 fps다. 프레임 6개가 시간 묶음 3개(묶음당 2초)가 되고 시간 ID는 0, 4, 8이다. 그림 위의 코드 규칙은 "시간 ID 간격 = tokens_per_second x (한 묶음이 덮는 초)"이며 7B 설정에서 tokens_per_second는 2다. 그래서 1초짜리 묶음은 간격 2, 2초짜리 묶음은 간격 4다. 읽을 때 핵심은 4초 지점이 두 줄 모두 시간 ID 8을 갖는다는 것이다. 위 줄에서는 다섯째 묶음(시작 4초)이, 아래 줄에서는 셋째 묶음이 같은 ID 8을 받는다. 즉 ID가 몇 번째 프레임인가가 아니라 실제 시각에 맞춰지므로, 샘플링 속도가 달라도 같은 시각은 같은 위치 값이 된다. 이것이 절대 시간 정렬의 의미이고 한 칸은 0.5초에 해당한다.

**설계 선택의 의미 (Qwen2-VL 계열).**

| 설계 선택 | 의미 | 강조하는 것 | 희생하는 것 |
|---|---|---|---|
| 네이티브 해상도 | 토큰 수가 픽셀 수에 비례 | 문서, 웹페이지, 작은 글자처럼 해상도에 민감한 과제(논문 ablation: 평균 1,924토큰 설정이 고정 해상도보다 InfoVQA, OCRBench 등에서 유리) | 입력마다 비용이 달라 최악의 경우(예 11,427토큰)에 맞춰 메모리를 잡아야 함, min/max pixels로 상한을 둠 |
| 2 x 2 병합(MLP) | 4배 압축, 정보는 한 토큰 벡터 안에 담음 | 토큰 비용 절감, 세부는 대부분 보존 | 28 x 28 영역 안의 미세한 위치 구분은 병합 벡터 하나가 책임 |
| ViT 새로 학습(training) + 2D-RoPE | 눈이 해상도에 열려 있음 | 타일 경계 문제 없음, 임의 크기 | 1단계에 큰 비용(수천억 토큰), CLIP 같은 기존 눈의 이점(재사용)을 잃음 |
| 입력 이어 붙이기 + 질문은 뒤 | 질문이 시각 표현을 못 바꿈(LLaVA와 같음) | 단순, 시각 토큰(visual token) 재사용 | 시각 토큰이 질문 정보 없이 만들어짐 |
| M-RoPE, 절대 시간 | 2D/시간 구조를 위치 ID에 반영 | 이미지 2D 관계, 영상의 시간 구조, 길이 외삽, 초 단위 사건 위치 | 규칙이 복잡하고 구현이 모델 전용 |

#### 스스로 점검 (3.7)

1. Q. 28 x 224 이미지가 Qwen2-VL에서 8 토큰인 이유는? A. 14px 패치로 2 x 16 = 32 패치, 2 x 2 병합으로 32 / 4 = 8(28의 배수 기준 1 x 8).
2. Q. 8204 x 1092 이미지의 토큰 수는? A. 293 x 39 = 11,427.
3. Q. Qwen2-VL이 ViT에서 바꾼 두 가지는? A. 절대 위치 임베딩(positional embedding) 제거와 2D-RoPE 도입, 그리고 ViT 뒤에서 2 x 2 토큰을 MLP로 병합.
4. Q. 교수가 Qwen2-VL의 방법 세부를 어떻게 다뤘나? A. "다 설명하지 않고, 이런 걸 가능하게 하는 접근이 있다는 정도만" 말했다.

### 3.8 비교표와 한 문장 정리 (p20)

![p20 Comparison 표. Model / Connector / Visual tokens per image / LLM: Flamingo(Perceiver Resampler + gated xattn, 64, Frozen), BLIP-2(Q-Former, 32, Frozen), LLaVA-1.5(MLP projector, 576 (336 px), Fine-tuned), Qwen2-VL(MLP + 2 x 2 merge, Dynamic, Fine-tuned)](figures/10_p20.png)

**슬라이드가 말하는 것** (슬라이드): 제목 "Comparison". 4행 x 4열 표다.

| Model | Connector | Visual tokens / image | LLM |
|---|---|---|---|
| Flamingo | Perceiver Resampler + gated xattn | 64 | Frozen |
| BLIP-2 | Q-Former | 32 | Frozen |
| LLaVA-1.5 | MLP projector | 576 (336 px) | Fine-tuned |
| Qwen2-VL | MLP + 2 x 2 merge | Dynamic | Fine-tuned |

**표를 읽는 법** (슬라이드 이미지 + 일): 열 하나씩 본다.

- **Connector 열**은 "눈과 뇌 사이의 통역기"의 종류다. 앞의 둘(Perceiver Resampler, Q-Former)은 **learned query + cross-attention**이고, 뒤의 둘(MLP)은 **토큰별 독립 변환**이다. Qwen2-VL은 MLP에 **2 x 2 병합**이 더해진다.
- **Visual tokens / image 열**은 LLM이 이미지 한 장에 쓰는 비용이다. 64, 32는 **query 수가 정한 고정값**, 576은 **336px 해상도가 정한 값**(24 x 24), Dynamic은 해상도에 비례한다.
- **LLM 열**의 Frozen/Fine-tuned는 **학습(training) 방식**이다. Flamingo와 BLIP-2는 LLM을 얼리고 connector만(Flamingo는 gated xattn 층 포함) 학습해 LLM의 언어 능력을 보존하고, LLaVA-1.5와 Qwen2-VL은 LLM도 미세조정해 시각 지시 수행 능력을 끌어올린다. (이 열은 최종 학습 상태의 요약이다. LLaVA는 1단계에서 LLM이 frozen이고, Qwen2-VL도 1단계는 ViT만 학습하므로 "단계마다 다르다"는 점은 4절 p25 표에서 다시 본다.)

> 🎓 강의 메모 (강의) [46:57-47:59]: "여기까지 나온 걸 정리해 보면, 커넥터 부분, 즉 비전 입력을 LLM에게 어떻게 줬느냐가 이렇게 나뉘죠. Flamingo는 퍼시버 리샘플러가 있었고 그걸 LLM 안에는 gated cross-attention으로 넣었다는 거고요(궁금하신 분들은 찾아보세요), BLIP-2는 Q-Former를 썼고요. ..." (강의, 오인식 정리).

**압축률 감각 (일)**: 336px 이미지의 기본 패치는 576개다. 이것을 기준으로,

| 방식 | 토큰 수 | 576 대비 |
|---|---|---|
| MLP projector (LLaVA-1.5) | 576 | 1배 (압축 없음) |
| MLP + 2 x 2 병합 (Qwen2-VL) | 144 | 4배 압축 |
| Perceiver Resampler (Flamingo) | 64 | 9배 압축 |
| Q-Former (BLIP-2) | 32 | 18배 압축 |

**압축과 정보의 trade-off (일)**: learned query 방식은 출력 토큰 수가 query 수로 정해지므로 **입력 해상도와 분리**된다. 대신 query가 고르지 못한 세부(작은 글씨, 정밀 위치)는 영구히 사라진다. MLP 방식은 정보를 보존하지만 토큰 수가 해상도에 비례해 비용이 커진다. 이 대비가 이후 오픈 VLM이 MLP 계열을 많이 택하고, 비용은 해상도 정책(3.6, 3.7절)과 토큰 압축(5절)으로 관리하는 방향으로 흐른 이유라고 볼 수 있다(일, 필자의 해석).

**통합 비교 (슬라이드 + 논문 + 일)**:

| 항목 | Flamingo | BLIP-2 | LLaVA-1.5 | Qwen2-VL |
|---|---|---|---|---|
| 연도 | 2022 | 2023 | 2023 | 2024 |
| 비전 인코더(vision encoder) | NFNet-F6 (frozen, 435M) | CLIP ViT-L/14 또는 EVA ViT-g/14 (frozen) | CLIP ViT-L/14-336 (frozen) | 자체 ViT 675M (2D-RoPE, 1단계에서 학습(training)) |
| Connector | 6층 Perceiver Resampler (~194M) | Q-Former (BERT-base 초기화, 188M) + FC | 2층 MLP | MLP + 2 x 2 병합 |
| 이미지당 토큰 | 64 | 32 | 576 | 가변 (28 x 28 영역당 1개) |
| 시각 정보 주입 | LM 블록 사이 gated cross-attention | LLM 입력 앞 soft prompt | 입력 줄에 이어 붙임 | 입력 줄에 이어 붙임 (+ M-RoPE) |
| LLM | Chinchilla 1.4B/7B/70B (frozen) | OPT, FlanT5 (frozen) | Vicuna (미세조정(fine-tuning)) | Qwen2 계열 1.5B/7B/72B (미세조정) |
| 핵심 학습(training) 데이터 | M3W 등 interleaved 웹 문서 | 1.29억 이미지 + CapFilt | GPT-4 생성 지시 158K + 학술 VQA (총 665K) | 수천억 토큰 규모 (1.4T 토큰 누적) |
| 강점 | few-shot, interleaved, 영상 | 적은 학습(training) 파라미터(parameter), LLM 보존 | 단순함, 적은 데이터와 시간 | 임의 해상도, 영상, 문서 |
| 한계 | 구조 복잡, 학습(training) 비용 큼 | in-context 약함, 고정 32 토큰의 정보 손실(loss) | 고정 해상도 (HD 변형은 비용 증가) | 큰 입력은 토큰 폭증 |

(표의 Qwen2-VL "28 x 28 영역당 1개"는 3.7절 공식에 근거한 요약이다.)

**한 문장**: **눈(비전 인코더(vision encoder))과 뇌(LLM)는 재사용하고, 둘 사이의 통역기(connector)만 새로 학습한다. 통역기가 무엇이냐가 토큰 수, 주입 위치, freeze 대상을 결정하고, 시간이 가면서 "복잡한 압축기(Resampler, Q-Former)"에서 "단순한 MLP + 해상도/토큰 정책(policy)"으로 이동했다.**

#### 3.8 보강: 표 확대와 확장 비교

![p20 비교표 확대](figures/10_p20_crop_a.png)

*그림 3.8-1 (슬라이드 p20 확대). 4행 x 4열 표. 열은 Model, Connector, Visual tokens / image, LLM이고 행은 Flamingo(Perceiver Resampler + gated xattn, 64, Frozen), BLIP-2(Q-Former, 32, Frozen), LLaVA-1.5(MLP projector, 576 (336 px), Fine-tuned), Qwen2-VL(MLP + 2 x 2 merge, Dynamic, Fine-tuned)이다.*

슬라이드의 표에는 "주입 위치"와 "비전 인코더(vision encoder)를 학습하는가", "질문이 시각 표현을 바꾸는가"가 빠져 있다. 이 장에서 쌓은 내용으로 열을 보태 보자. (확인하지 못한 칸은 확인 불가로 적었다.)

| 모델 | 비전 인코더(vision encoder) | 인코더 학습(training)? | connector | 이미지당 토큰 | 주입 위치 | 질문이 시각 표현을 바꾸나 | LLM 학습? |
|---|---|---|---|---|---|---|---|
| Flamingo | NFNet-F6 | frozen | Perceiver Resampler | 64 | LM 블록 사이 cross-attention | 요약은 아니오, 읽는 층마다 글 상태가 질의 | frozen (gated 층만 학습(training)) |
| BLIP-2 | ViT-g/14 | frozen | Q-Former + FC | 32 | 입력 앞 soft prompt | 사전학습(pretraining)은 아니오(VQA 미세조정(fine-tuning)은 예) | frozen |
| LLaVA | CLIP ViT-L/14 (224) | frozen | 선형 | 256 (코드에서 계산) | 입력 이어 붙임 | 아니오 (attention 선택만) | 2단계 학습(training) |
| LLaVA-1.5 | CLIP ViT-L/14-336 | frozen | 2층 MLP | 576 | 입력 이어 붙임 | 아니오 | 2단계 학습(training) |
| LLaVA-1.5-HD | CLIP ViT-L/14 (224, 타일) | frozen | 2층 MLP | 타일 + 전체 (448 정사각 예 1,312) | 입력 이어 붙임 | 아니오 | 학습(training) |
| Qwen2-VL | 자체 ViT 675M (2D-RoPE) | 1, 2단계 학습(training), 3단계 frozen | MLP + 2 x 2 병합 | (H/28)(W/28) | 입력 이어 붙임 + M-RoPE | 아니오 | 2, 3단계 학습 |
| Qwen2.5-VL | 자체 ViT (window attention) | 확인 불가(논문 단계별 표 참조) | MLP 병합 | 동적 | 입력 이어 붙임 + 절대 시간 M-RoPE | 아니오 | 학습(training) |

**한 문장씩.** Flamingo: 글이 층마다 이미지를 질의하는 late fusion으로 LLM 문맥을 쓰지 않는다. BLIP-2: 두 모델을 얼린 채 32토큰 요약 하나로 연결한다. LLaVA: 가장 단순한 투영 + 입력 이어 붙임 + GPT-4 지시 데이터. LLaVA-1.5: 같은 구조에 MLP, 336 px, 학술 VQA 데이터. HD: 224 px 타일로 해상도만 올린다. Qwen2-VL: 눈을 임의 해상도로 다시 학습하고 2 x 2 병합과 M-RoPE를 쓴다. Qwen2.5-VL: window attention과 절대 시간으로 긴 영상과 정밀한 좌표를 겨냥한다.

**이 표에서 읽을 수 있는 경향 (일).** (1) 질문이 시각 표현을 바꾸는 모델은 거의 없다. 대부분의 후기 모델은 **시각 토큰(visual token)을 질문과 독립적으로 만들고, 질문은 LLM 안에서 선택**한다. (2) connector가 단순해질수록 **시각 토큰 수를 해상도와 압축 정책(policy)으로 관리**하는 쪽으로 중심이 옮겨 갔다. (3) 눈을 얼리는가는 모델마다 다르며, 얼리면 재사용이 쉽고 풀면 해상도 유연성 등 새 능력을 얻는다. 이 선택의 실험적 근거는 4.4절에서 본다.

#### 스스로 점검 (3.8)

1. Q. 슬라이드 p20 표의 네 모델과 토큰 수는? A. Flamingo 64, BLIP-2 32, LLaVA-1.5 576(336px), Qwen2-VL 가변.
2. Q. 576에서 Resampler, Q-Former, 2 x 2 병합의 압축률은? A. 9배(64), 18배(32), 4배(144).
3. Q. 교수가 Qwen의 토큰 수를 어떻게 표현했나? A. "고무줄"(왔다 갔다 한다).
4. Q. 어느 모델이 LLM을 가장 보존하는가, 그 이유는? A. BLIP-2. LLM에 모듈을 끼우지 않고 입력 앞에 soft prompt만 붙이기 때문(교수 발언).
