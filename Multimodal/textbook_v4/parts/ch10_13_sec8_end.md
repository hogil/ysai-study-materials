## 8. 종합: 설계 선택 비교와 "어떻게 고르나 / 무엇이 깨지나"

앞의 절마다 따로 나왔던 숫자를 한 줄로 이어 본다. 이미지 한 장이 모델 안을 지나가며 어떤 숫자로 바뀌는지 처음부터 끝까지 따라가는 것이다(일, 모든 수치는 앞 절에서 확인한 값에서 가져왔고 연결은 필자의 정리다).

### 8.1 LLaVA-1.5 계열의 한 번의 추론(inference) 따라가기

입력: 336 x 336 이미지 한 장과 질문 "What is unusual about this image?"(20 토큰이라 가정). 택배 상자가 단계마다 포장이 바뀌며 나아가듯, 이미지도 단계마다 모양이 바뀐다. 각 단계의 모양(shape)만 따라가면 길을 잃지 않는다.

1. **비전 인코더(vision encoder)**: 눈 역할이다. CLIP ViT-L/14-336이 이미지를 14 x 14 패치 24 x 24 = 576개로 자르고, 패치마다 1,024개의 숫자(1,024차원 feature)로 바꾼다. 출력 Z_v의 모양은 [576, 1024]다. (2.4절의 설명대로 마지막 층 바로 앞의 feature를 쓴다.)
2. **connector**: 통역기 역할이다. 2층 MLP가 토큰을 하나씩 따로 LLM이 읽는 크기로 바꾼다. H_v의 모양은 [576, 4096](Vicuna-7B 가정)이고, 토큰 수는 그대로다.
3. **입력 조립**: 시각 토큰과 질문 토큰을 한 줄로 잇는다. [H_v ; H_q]의 길이는 576 + 20 = 596 토큰이다.
4. **prefill**: 뇌가 입력을 한꺼번에 읽는 단계다. LLM이 596 토큰을 한 번에 처리한다(self-attention 쌍 약 35만). 이때 계산한 KV를 저장해 두므로 KV cache가 596 x 0.5 MiB = 약 298 MiB 쌓인다(기초 3절 가정).
5. **decode**: 뇌가 답을 한 글자씩 말하는 단계다. 답 토큰을 한 개씩 생성하고, 각 단계는 596개 이상의 KV를 읽는다. 시각 토큰(visual token)은 입력에만 있고 출력으로는 나오지 않는다(이 점이 6절 통합 모델과 다르다).
6. **학습(training)이라면**: 위 [시각 토큰(visual token)][질문][답] 중 **답 토큰에서만** 손실(loss)을 계산한다(3.5절).

같은 이미지와 질문을 다른 모델에 넣으면 눈과 뇌를 잇는 길이 모델마다 이렇게 달라진다.

| 모델 | 이미지 → 시각 토큰(visual token) | 시각 토큰이 LLM에 들어가는 길 | 이미지당 LLM이 보는 시각 토큰 |
|---|---|---|---|
| Flamingo | NFNet → Perceiver Resampler | 각 LM 블록 앞의 gated cross-attention (K, V) | 64 |
| BLIP-2 | ViT → Q-Former(32 query) → FC | 입력 앞에 soft prompt로 붙임 | 32 |
| LLaVA-1.5 | CLIP ViT → MLP | 입력 줄에 이어 붙임 | 576 |
| Qwen2-VL | 자체 ViT(2D-RoPE) → 2 x 2 병합 MLP | 입력 줄에 이어 붙임(+M-RoPE) | 336 x 336이면 12 x 12 = 144(+특수 토큰 2) |

(Qwen2-VL의 144는 336 / 28 = 12이므로 12 x 12다. 3.7절의 공식을 적용한 일 계산이다.)

### 8.2 영상이면 어떻게 달라지나: 같은 질문에 64프레임을 넣는 경우

| 단계 | 처리 | 토큰 |
|---|---|---|
| 원영상 | 30 fps x 60초 = 1,800프레임 | (이미지 1,800장) |
| ① 샘플링(5.2절) | 1,800 → 64프레임(약 28프레임 간격) | |
| ② 비전 인코더(vision encoder) | 프레임당 576 | 36,864 (슬라이드 p27) |
| ③ 압축(5.3절) | pooling 144/프레임 | 9,216 |
| | 또는 LLaMA-VID 2/프레임 | 128 |
| ④ 시간 위치(5.4절) | M-RoPE 또는 절대 시간 ID | (토큰 수 불변, 위치만 부여) |
| ⑤ LLM | 질문 토큰과 함께 입력 | 9,216 또는 128 + 질문 |

1분짜리 영상(1,800프레임)에서 64장만 고르면 1,800 / 64 = 28.1프레임 간격이다. 사진첩에서 사진을 먼저 추리고, 남긴 사진을 다시 작게 줄여 붙이는 것과 비슷하다. 샘플링(① 단계)은 장수를 1,800 → 64(약 28배)로 줄여 가장 크게 절감하고, ③ 단계는 프레임 한 장의 토큰을 4배(pooling)에서 288배(LLaMA-VID)까지 줄인다. 두 절감은 더해지는 것이 아니라 **곱해서** 작용한다. 만약 샘플링도 압축도 없이 1,800프레임을 576 토큰씩 넣으면 1,036,800 토큰이다(일 계산, 컨텍스트 창을 크게 넘는다).

### 8.3 세 질문으로 모델 가로지르기

모델이 많아 헷갈릴 때는 모든 모델에 같은 세 질문만 던지면 된다. 슬라이드 p14의 세 질문은 ① 시각 토큰이 몇 개인가(토큰 수), ② 어디에 꽂는가(주입 위치), ③ 학습 때 무엇을 얼리는가(freeze 대상)다. 이를 이 장의 모든 모델에 적용하면 다음과 같다. 6절의 통합 모델에서는 "주입 위치"가 입력뿐 아니라 **출력 쪽의 문제**(이미지를 어떻게 내보내는가)까지 넓어진다.

| 모델 | ① 토큰 수 | ② 주입(입력) / 생성(출력) | ③ 학습(training)/freeze |
|---|---|---|---|
| Flamingo | 64 | cross-attention / (글만 출력) | 인코더와 LM frozen |
| BLIP-2 | 32 | soft prompt / (글만 출력) | 인코더와 LLM frozen, Q-Former만 |
| LLaVA-1.5 | 576 | 이어 붙임 / (글만 출력) | 인코더 frozen, 1단계 LLM frozen, 2단계 LLM 학습(training) |
| Qwen2-VL | 가변 | 이어 붙임 / (글만 출력) | 3단계(ViT → 전체 → LLM) |
| Chameleon | 1,024(512px) | 이산 토큰 이어 붙임 / 이산 토큰으로 이미지 생성 | 전부 학습(한 모델) |
| Transfusion | latent 패치 수 | 패치를 이어 붙임 / diffusion으로 이미지 생성 | 한 모델, 두 손실(loss) |
| Janus | 이해 576, 생성 576(384px) | 두 인코더 / VQ 토큰 예측 | 3단계, 인코더 분리 |
| BAGEL | 가변(1,024 @512px VAE) | 두 인코더 / rectified flow | MoT 전문가 둘 |

### 8.4 자주 하는 혼동 모음

1. **"토큰 수 = 정보량인가?"** 아니다. 같은 "토큰 하나"라도 담긴 양이 모델마다 다르다. 요약문 32줄과 원문 576줄을 줄 수만으로 비교할 수 없는 것과 같다. Q-Former의 32 토큰은 learned query가 골라 낸 정보이고, MLP의 576 토큰은 패치 전부다. VQ 토큰 하나는 13비트(코드북 8,192), SigLIP feature 하나는 수만 비트다(6.3절 토이).
2. **"frozen이면 학습(training)에 관여하지 않나?"** 아니다. frozen은 그 부품의 숫자(파라미터(parameter))를 고치지 않는다는 뜻일 뿐이다. 오차 신호(gradient)는 그 부품을 지나 앞쪽 부품까지 전달된다(4.4절).
3. **"CLIP은 VLM인가?"** 아니다. CLIP은 이미지와 글의 **임베딩(embedding) 모델**이고 글을 **생성하지** 못한다. VLM은 CLIP류의 인코더를 눈으로 쓰고 LLM이 글을 생성한다(2.4절).
4. **"Resampler와 Q-Former는 같은 것인가?"** 원리(learned query + cross-attention)는 같지만 크기, 주입 위치, 학습(training) 방식이 다르다(3.4절 비교표).
5. **"LLaVA-1.5는 576 토큰인가, 타일링인가?"** 기본형은 576, HD 변형이 타일링이다(3.6절).
6. **"Janus와 Chameleon은 어떻게 다른가?"** Chameleon은 이해와 생성에 **하나의 VQ 토크나이저**를 쓰고, Janus는 이해에 SigLIP, 생성에 VQ를 **따로** 쓴다(6.3절).
7. **"이 장의 모델들은 생성도 하나?"** 2-5절의 모델(CLIP, Flamingo, BLIP-2, LLaVA, Qwen)은 **글만** 생성한다. 이미지를 생성하는 것은 6절의 네 모델이다.

### 8.5 설계 선택 종합 비교표

모델마다 설계가 어떻게 다른지 한눈에 보도록 모든 모델을 같은 열로 나란히 놓는다. 열은 두 종류다. 하나는 "무엇을 선택했는가"(눈, connector, 토큰 수, 주입 위치)이고, 다른 하나는 "그 선택으로 무엇을 강조하고 무엇을 내주었는가"다. 설계마다 얻는 것과 치르는 것이 있다는 점을 보는 표다. 모든 칸은 앞 절에서 확인한 값에서 가져왔고 확인하지 못한 칸은 확인 불가로 적었다.

**표 A. 이해 중심 모델 (입력 쪽 설계).**

| 모델 | 눈 (학습(training)?) | connector | 이미지당 토큰 | 주입 위치 / 마스크 | 질문이 시각 표현에 개입 | LLM | 강조하는 것 | 희생하는 것 |
|---|---|---|---|---|---|---|---|---|
| CLIP / SigLIP (눈 단독) | ViT, 대조 학습(contrastive learning) | (연결 없음, 선형 투영) | 벡터 1개 | (임베딩(embedding) 비교) | 없음 | 해당 없음 | 의미 정렬, zero-shot, 검색 | 개수, 위치, 어순 |
| Flamingo | NFNet-F6 (frozen) | Perceiver Resampler, 64 latent | 64 | LM 블록 사이 gated cross-attention. 글은 직전 이미지만 봄 | 층마다 글 상태가 질의 | frozen | 글 능력 보존, 교차 이미지 few-shot, 문맥 비소비 | 64토큰 요약 세부, 구현 복잡 |
| BLIP-2 | ViT-g/14 (frozen) | Q-Former 32 query + FC | 32 | 입력 앞 soft prompt, causal. soft prompt는 질문을 못 봄 | 사전학습(pretraining) 아니오 (VQA 미세조정(fine-tuning), InstructBLIP은 예) | frozen | 적은 학습(training), 짧은 입력, LLM 보존 | 32토큰 병목, in-context 약함 |
| LLaVA | CLIP ViT-L/14 224 (frozen) | 선형 W | 256 (계산) | 입력 이어 붙임, causal. 이미지가 앞이면 질문을 못 봄 | 아니오 (attention 선택만) | 2단계 학습(training) | 단순함, GPT-4 지시 데이터 | 해상도, CLIP이 놓친 세부 |
| LLaVA-1.5 | CLIP ViT-L/14-336 (frozen) | 2층 MLP + GELU | 576 | 입력 이어 붙임, causal | 아니오 | 2단계 학습(training) | 형식 프롬프트, 학술 VQA 데이터, 세부 보존 | 고정 해상도, 토큰 576 |
| LLaVA-1.5-HD | CLIP 224 (frozen) | 2층 MLP | 타일 + 전체 (예 1,312) | 입력 이어 붙임 | 아니오 | 학습(training) | 해상도 증가, 위치 임베딩(positional embedding) 보간 불필요 | 타일 간 문맥 단절, 비용 |
| Qwen2-VL | 자체 ViT 675M (1-2단계 학습(training)) | 2 x 2 병합 MLP | (H/28)(W/28) | 입력 이어 붙임 + M-RoPE | 아니오 | 2-3단계 학습 | 네이티브 해상도, 영상, 문서 | 입력마다 비용 변동, 1단계 학습 비용 |
| Qwen2.5-VL | 자체 ViT (window attention) | MLP 병합 | 동적 | 입력 이어 붙임 + 절대 시간 M-RoPE | 아니오 | 학습(training) | 긴 영상, 초 단위 시간, 절대 좌표 | 확인 불가(학습 비용 세부) |
| LLaMA-VID | CLIP 등 (frozen) | context token(질문 의존) + content token | 2 / 프레임 | 입력 이어 붙임 | **예** (context attention) | 학습(training) | 긴 영상, 질문 맞춤 압축 | 질문마다 재계산, 세부 |

**표 B. 통합 모델 (이해 + 생성).**

| 모델 | 이미지 표현 (입력/출력) | 손실(loss) | 마스크 | 가중치(weights) 공유 | 강조하는 것 | 희생하는 것 |
|---|---|---|---|---|---|---|
| Chameleon | 이산 VQ 토큰 (512 px -> 1,024, 코드북 8,192) | 다음 토큰 하나 | causal | 전부 | 단일 손실(loss), 섞인 문서 | VQ 세부 손실, 학습(training) 불안정 |
| Transfusion | 연속 VAE 잠재 패치 | L_LM + 5 L_DDPM | 글 causal, 이미지 안 양방향 | 전부 | 생성 품질(FID), 낮은 계산 | 두 손실(loss) 균형, 생성 단계 비용 |
| Janus | 입력 두 가지(이해 SigLIP, 생성 VQ), 출력은 VQ 토큰 | 다음 토큰 | causal | LLM만 | 이해-생성 표현 충돌 해소 | 인코더 둘, VQ 세부 |
| BAGEL | SigLIP2 + FLUX VAE (연속) | CE + MSE (rectified flow) | 공유 self-attention | attention만 공유, FFN/QKV는 전문가별 | 이해 + 생성 모두 강함, 창발 능력 | 총 파라미터(parameter) 증가 (활성 7B / 전체 14B) |

### 8.6 어떻게 고르나, 그리고 무엇이 깨지나

**어떻게 고르나 (일: 요구에서 설계로).**

| 요구 | 먼저 고려할 설계 | 이유 (이 장의 근거) |
|---|---|---|
| 학습(training) 자원이 매우 작고 LLM을 건드리고 싶지 않다 | BLIP-2식 frozen 두 모델 + Q-Former, 또는 LLaVA식 단계 1(projector만) | 학습 파라미터(parameter) 수십 M으로 시작(3.4절, 기초 6-7절) |
| 범용 대화와 세부 질의응답을 단순하게 | LLaVA-1.5식 MLP + 입력 이어 붙임 | 세부 보존, 구현 단순, 데이터와 형식 프롬프트가 성능을 좌우(3.5절) |
| 문서, 표, 작은 글자 | 네이티브 해상도(Qwen2-VL) 또는 타일(HD) | 14 px 패치에 글자가 뭉개지는 문제를 토큰 수로 해결(3.5-3.7절) |
| 긴 영상 | 샘플링 + 압축 + 절대 시간 위치 (Qwen2.5-VL, LLaMA-VID) | 토큰 예산이 지배(5절) |
| 이미지를 그려야 한다 | 통합 모델 (Transfusion, BAGEL) 또는 이해 모델 + 별도 생성기 | 이산 VQ는 세부 손실(loss), 연속 잠재는 품질(6절) |
| 많은 이미지를 섞은 few-shot | Flamingo식 cross-attention 또는 섞인 문서 데이터 (OBELICS) | 문맥 비소비, 섞인 데이터가 few-shot에 기여(3.3절, 4.2절) |
| 환각(hallucination)을 줄이고 싶다 | 선호 학습(DPO, 사실 보강 보상) + 높은 해상도 | 언어 prior와 약한 시각 근거(4.3절) |

**무엇이 깨지나 (일: 증상 -> 설계 선택 -> 처방).**

| 증상 | 원인이 되는 설계 선택 | 처방 | 관련 절 |
|---|---|---|---|
| 작은 글자, 정밀한 위치를 못 읽는다 | 14 px 패치, frozen CLIP의 전역 정렬 학습(training), 토큰 576 | 해상도/타일/네이티브, OCR 데이터 혼합 | 3.5-3.7, 4.2 |
| 개수, 공간 관계, 어순을 틀린다 | 전역 벡터 사전학습(pretraining), 풀링/병합으로 반복 물체 뭉침, 1D 위치 | 시각 토큰(visual token) 격자 유지, 2D/3D 위치, 관계 데이터 | 2.4, 5.3, 5.4 |
| 없는 물체를 말한다 (환각(hallucination)) | 강한 LLM의 언어 prior, 약한 시각 근거, 데이터 | DPO, 사실 보강, 높은 해상도, POPE로 점검 | 4.3, 7.1 |
| 메모리 부족, 지연 급증 | 토큰 수 제곱의 attention, KV cache 선형 증가 | 압축, 프레임 샘플링, GQA 같은 KV 절약 구조 | 기초 3, 3.7, 5.1 |
| 답이 항상 한 단어이거나 항상 장황하다 | 학습(training) 데이터 혼합과 출력 형식 불균형 | 형식 프롬프트, 데이터별 형식 명시 | 3.5 (LLaVA-1.5 ablation) |
| 같은 모델인데 템플릿을 바꾸면 성능이 떨어진다 | 학습(training) 때 쓴 `<image>` 위치, 시스템 프롬프트 형식 | 학습과 같은 대화 템플릿 사용 | 기초 6-4, 3.5 |
| 영상에서 짧은 사건을 놓친다 | 균등 샘플링의 aliasing | 키프레임, 동적 FPS, 구간 검색 | 5.2 |
| 긴 영상의 시간 순서, 인과를 틀린다 | 프레임 간 정보가 토큰 압축으로 사라짐, 위치 정보 부족 | 절대 시간 M-RoPE, 메모리/검색 구조 | 5.4, 5.5 |
| 여러 이미지에서 서로 다른 이미지를 혼동한다 | 입력 이어 붙임에서 이미지 경계 표시 부족 | 시작/끝 특수 토큰(Qwen2-VL), Flamingo식 직전 이미지 마스크 | 3.3, 3.7 |
| 인코더가 못 본 것은 끝내 못 답한다 | frozen 인코더의 맹점 | 해상도 높은 인코더, 인코더 재학습(데이터가 충분할 때) | 4.4 |
| 벤치마크 점수만 높고 실제는 나쁘다 | 오염, 텍스트 지름길, 심판 편향 | 빈 이미지 점검, MG/ML, 사람 평가 | 7.1 |
| 통합 모델이 불안정하거나 흐릿한 이미지를 낸다 | 공유 softmax의 로짓 드리프트(Chameleon), VQ 반올림 | QK-Norm, z-loss, 연속 잠재 + diffusion | 6.1, 6.2 |

**한 장 체크리스트 (일).** 처음 보는 VLM도 일곱 가지만 물으면 어떤 설계인지 파악할 수 있다. 새 VLM을 만나면 이 순서로 묻는다. (1) 눈은 무엇이고 학습되나? (2) 이미지 한 장이 몇 토큰이고 어떻게 줄이나? (3) 시각 토큰(visual token)은 어디에 주입되고 질문을 볼 수 있나? (4) 단계별로 무엇이 frozen인가? (5) 위치 정보는 2D/시간 구조를 반영하나? (6) 출력은 글만인가, 이미지/행동(action)도 내나? (7) 점수는 오염과 텍스트 지름길을 점검했나?

### 8.7 교수가 강조한 지점

수업 중 교수가 "중요하다", "기억해 두라", "잘 고민하라"고 한 대목만 모았다. 공부 순서를 정할 때 참고하는 목록이다(출제 예측이 아니다. 전사에 출제 범위 언급은 없다).

| # | 강조 | 이 장의 절 |
|---|---|---|
| 1 | VLM은 생성 모델 수업에서 조건 인코더, 데이터 엔진, 평가자로 쓰인다. 다음 주 VLA | 1절, 7.3 |
| 2 | VLM judge를 쓴 논문은 프롬프트와 점수 척도를 확인하라 | 1.5 |
| 3 | CLIP = 대칭 InfoNCE, zero-shot = 클래스 이름 프롬프트의 코사인 argmax | 2.1, 2.2, 기초 5 |
| 4 | SigLIP은 CLIP의 softmax 부분만 pairwise sigmoid로 바꾼 것. 이후 대부분 SigLIP | 2.3 |
| 5 | CLIP/SigLIP의 한계(전역 벡터, counting, 공간, bag of words) 때문에 LLM이 시각을 읽는 설계로 | 2.4 |
| 6 | 공통 템플릿과 세 설계 선택(토큰 수, 주입 위치, freeze 대상) | 3.2 |
| 7 | Perceiver Resampler(learned query cross-attention)는 여기저기 계속 쓰인다 | 3.3, 기초 6 |
| 8 | BLIP-2는 LLM을 그대로 둔다 | 3.4 |
| 9 | LLaVA: GPT-4가 캡션과 박스만 보고 만든 지시 데이터, 2단계 학습(training)이 표준 | 3.5 |
| 10 | 해상도 대 토큰 비용의 trade-off를 고민하라 | 3.6, 3.7 |
| 11 | 작은 connector를 먼저, 큰 모델은 나중에 | 4.4 |
| 12 | 비디오: 샘플링 + 토큰 압축 + M-RoPE + 절대 시간 | 5절 |
| 13 | 긴 비디오는 메모리, 스트리밍, 검색. 시간 추론(inference), 인과, 사건 세기는 미해결 | 5.5 |
| 14 | Transfusion은 글 next-token + 이미지 diffusion, Janus는 인코더 분리, BAGEL은 전문가 분리 | 6절 |

### 8.8 확인 불가 항목과 해결 내역

**v4에서 해결한 것.**

| 항목 | 해결 전 상태 | 결론 | 근거 |
|---|---|---|---|
| 슬라이드 p19 Video 1의 2,208토큰 | 논문 본문의 2 fps와 맞지 않아 확인 불가 | 그림은 Qwen2-VL 논문 Fig. 2 그대로. 2,208 = 8 묶음 x 276. Qwen2.5-VL Fig. 1이 같은 그림에서 fps별 토큰을 644/1288/2576으로 표시 | 3.7절. 샘플링 설정 자체는 여전히 확인 불가(추정: 1 fps) |
| LLaVA 토큰 수 256, 576, GELU | 논문에 없어 확인 불가 | 공개 코드의 `mlp2x_gelu`, `mm_vision_select_layer -2`, vision tower 이름으로 확정 | 3.5절 |
| LLaVA-1.5-HD의 타일 크기 | 336인지 224인지 불명 | 224 px 타일 + 224 px CLIP (논문 A.1) | 3.6절 |
| Qwen2.5-VL의 시간 ID 한 칸 | 논문에 명시 없음 | 공개 코드/설정: `tokens_per_second = 2`이므로 한 칸 = 0.5초 | 3.7절 |
| POPE 수치 | 확인 없음 | LLaVA-1.5 7B 87.3/86.1/84.2 (논문 Table 4) | 3.6절 |
| 환각(hallucination) 벤치마크가 POPE인가 | 추정 | POPE는 존재 여부 질문이고 교수의 예는 속성 질문이라 같다고 단정 불가 | 7.1절 |
| "world navigation" | 교수가 정의하지 않음 | BAGEL 논문의 예시 그림으로 보충 | 6.4절 |
| M-RoPE 규칙 | 논문 문장에서 풀어 씀 | 공개 코드 문서와 설정으로 확인 (`mrope_section = [16, 24, 24]`, 시간 ID 규칙) | 3.7절 |

**여전히 남은 것.**

1. **Qwen2-VL Fig. 2의 영상 샘플링 설정**: 영상에서 초당 몇 장을 뽑았는지 알 수 없다. 2,208을 만드는 가설이 둘 이상이다(1 fps, 또는 2 fps에 해상도 절반). Qwen2.5-VL 그림과 비슷하므로 1 fps가 자연스럽지만 확정은 아니다.
2. **LLaVA-1.5-HD에서 전체 축소본을 앞에 두는지 뒤에 두는지, 타일 겹침 여부**: 논문에 명시가 없다.
3. **Qwen2.5-VL ViT 단계별 학습(training)의 세부**: 이 장에서 학습 단계별 표를 옮기지 않았다.
4. **p5의 "Axis 3: Conditioning" 그림의 출처와 p6 하단 rewriter 세 줄**: 비디오 모델 수업 자료와 연결되는 그림으로 보이나(추정) 그 덱을 열어 보지 않았다. 교수가 낭독하지 않았다.
5. **슬라이드 주차 표기**: p30 "(Week 3)", p34 "(Week 2)"는 수업 자료 폴더 구성과 맞지 않는다.
6. **전사 손상**: 일부 구간(p29-p31 일부, p35 Janus 한 문장, "무니 드림")은 복원할 수 없어 요지만 적었다.
7. **논문 내부의 수치 불일치**: 같은 논문 안, 또는 논문과 후속 논문 사이에서 숫자가 다르게 적힌 곳들이다. CLIP 어휘 크기(49,152 대 49,408), SigLIP 식과 Algorithm 1의 b 부호, BLIP-2 학습(training) 파라미터(188M 대 103-108M), Qwen2-VL 크기(8B 대 7B)와 누적 토큰(1.4T 대 후속 논문의 1.2T), Chameleon 토큰 수 표기(4.4T 대 9.2T seen), ViT-L 파라미터(논문 307M 대 이 장의 계산 304.3M)는 본문에 병기했다.
8. **일부 기초 절의 일반 지식**: 논문이 아니라 일반 상식으로 적은 값이다. Vicuna/Llama의 차원, Adam의 메모리 계수 등 기초 1-3절에 `(일)`로 표시한 값은 원 논문을 이번에 열어 확인하지 않았다.

## 한 장 요약

| 모델 / 주제 | 한 줄 핵심 | 입력 → 출력 | 이미지 표현, 토큰 수 | 시각 정보 주입 | 학습(training) / freeze | 핵심 손실(loss), 데이터 | 한계 | 슬라이드 |
|---|---|---|---|---|---|---|---|---|
| **CLIP** | 이미지와 글을 같은 공간에 정렬 | (이미지, 글) → 유사도 | 이미지당 벡터 1개 | (임베딩(embedding) 비교) | 두 인코더 함께 학습(training) | 대칭 InfoNCE(softmax), 4억 쌍, 배치 32,768 | 전역 벡터, counting/공간/순서에 약함 | p9-10, p12 |
| **SigLIP** | softmax를 pairwise sigmoid로 | 동일 | 동일 | (임베딩(embedding) 비교) | 동일 | sigmoid 이진 CE(z = +1/-1), t'=log10, b=-10 초기값 | 전역 벡터 한계 동일 | p11-12 |
| **Flamingo** | learned query로 64 토큰, cross-attn 주입 | interleaved 이미지/글 → 글 | 64 (Perceiver Resampler) | LM 블록 사이 gated xattn(tanh 게이트, 0 초기화) | 인코더(NFNet-F6)와 LM frozen | LM 손실(loss), M3W + ALIGN + LTIP + VTP | 구조 복잡, LM의 환각(hallucination) 상속 | p15 |
| **BLIP-2** | Q-Former 32 query, LLM 완전 frozen | 이미지(+글) → 글 | 32 (Q-Former 32 x 768) | 입력 앞 soft prompt | 인코더, LLM frozen, Q-Former만 (188M) | Stage 1 ITC/ITM/ITG, Stage 2 LM 손실(loss), 1.29억 이미지 | in-context 약함, 32 토큰 병목 | p16 |
| **LLaVA(-1.5)** | GPT-4 생성 지시 데이터 + MLP projector | 이미지 + 질문 → 답 | 576 (336px, 24 x 24) | 입력 줄에 이어 붙임 | Stage 1 projector만, Stage 2 projector + LLM | 답 토큰 CE, 595K/558K 정렬 + 158K/665K 지시 | 고정 해상도(HD는 토큰 증가) | p17, p20 |
| **LLaVA-1.5-HD** | 타일 + 전체 축소 | 동일 | 2 x 2 + 1이면 1,280(행 끝 토큰 제외, 포함한 448 정사각 예는 1,312) | 입력 줄 | 동일(추가 사전학습(pretraining) 없음) | 동일 | 타일 경계, 비용 | p18 |
| **Qwen2-VL** | 임의 해상도 + 2 x 2 병합 | 이미지/영상 + 질문 → 답 | 가변(28 x 28당 1토큰) | 입력 줄 + M-RoPE | ViT → 전체 → LLM, 3단계 | 글 토큰 supervision, 1.4T 토큰 | 큰 입력은 토큰 폭증 | p19-20 |
| **샘플링 / 압축 (비디오)** | 프레임 수와 프레임당 토큰을 줄임 | 영상 → 토큰 | uniform 8-32, dynamic FPS, pooling, merge | | | | 세부 손실(loss) | p27-29 |
| **LLaMA-VID** | 프레임당 2 토큰(context + content) | 영상 + 질문 → 답 | 2/프레임 | 입력 줄 | 3단계(정렬, 지시, 긴 영상) | 79만 / 76.3만 / 1.5만 | 세밀한 질문에 약함 | p29 |
| **M-RoPE / 절대 시간** | t, h, w 별도 ID, 시간 ID를 초에 정렬 | (위치 부여) | 토큰 수 불변 | 위치 | | | ID 간격 미확인 | p30 |
| **긴 영상** | memory bank, 스트리밍, 클립 검색 | | 컨텍스트 창 초과 대응 | | | | 시간 추론(inference), 인과, 사건 세기 미해결 | p31 |
| **Chameleon** | 모든 것을 이산 토큰으로 early fusion | 글/이미지 섞인 열 → 섞인 열 | VQ 1,024 토큰(512px) | 한 줄 | 전부 학습(training), QK-Norm 등 | next-token, 4.4T 토큰 | VQ 디테일 손실(loss), 불안정 | p33 |
| **Transfusion** | 한 transformer 두 손실(loss) | 글 + 이미지 → 글 + 이미지 | 연속 latent 패치 | BOI/EOI로 감싼 패치 | 한 모델 | L_LM + 5 L_DDPM, 이미지 내부 양방향 | 생성이 여러 step | p34 |
| **Janus** | 이해 인코더(SigLIP) != 생성 토크나이저(VQ) | 이미지/글 → 글 / 이미지 | 이해 576, 생성 576 (384px) | 두 adaptor(2층 MLP) | 3단계 | next-token | 규모 1.3B, 384px | p35 |
| **BAGEL** | MoT: 이해 전문가 + 생성 전문가 | 글/이미지/영상 → 글/이미지/영상 | SigLIP2 + FLUX VAE | 공유 multi-modal self-attention | alignment → PT → CT → SFT | CE + rectified flow MSE (0.25 : 1) | world navigation 정의 모호 | p35 |
| **평가** | MMMU, Video-MME, POPE | | | | | | contamination, judge bias, text-only shortcut | p36 |

**세 줄 요약**: (1) 눈과 뇌를 재사용하고 둘 사이의 통역기(connector)만 새로 학습한다. (2) 영상에서는 총 토큰 = 프레임당 토큰 x 프레임 수가 제약이므로 샘플링, 압축, 시간 위치 인코딩이 설계다. (3) 이해와 생성은 한 transformer로 합치는 방향으로 가며 다음 주 VLA는 여기에 action 출력을 더한다.

## 시험 대비: 핵심 용어와 서술

영어 약어와 한글 뜻을 함께 기억하자. 아래 표의 번역은 이해를 돕는 표현이며 논문과 강의에서는 영어 명칭이 그대로 쓰일 수 있다.

| 영어 용어 | 한글 용어 | 핵심 뜻 |
|---|---|---|
| vision-language model (VLM) | 비전-언어 모델(vision-language model) | 이미지나 영상과 언어를 함께 다뤄 질문에 답하거나 설명하는 모델이다. |
| vision encoder / language model | 비전 인코더(vision encoder) / 언어 모델(language model) | 이미지를 특징으로 변환 / 언어 토큰의 확률을 모델링한다. |
| token / embedding | 토큰 / 임베딩(벡터 표현) | 모델이 처리하는 단위 / 그 단위를 나타내는 연속 벡터다. |
| vision transformer (ViT) / patch | 비전 트랜스포머(vision transformer) / 패치(이미지 조각) | 이미지를 패치 토큰으로 나누어 트랜스포머로 처리하는 구조 / 그 조각이다. |
| self-attention / cross-attention | 자기 어텐션(self-attention) / 교차 어텐션(cross-attention) | 같은 토큰 집합 내부를 참조 / 한 집합의 질의가 다른 집합의 키와 값을 참조한다. |
| causal mask / bidirectional mask | 인과 마스크(causal mask) / 양방향 마스크(bidirectional mask) | 미래 토큰을 가림 / 허용된 범위에서 앞뒤 토큰을 모두 볼 수 있게 한다. |
| contrastive learning | 대조 학습(contrastive learning) | 짝이 맞는 표현은 가깝게, 맞지 않는 표현은 구별되게 학습한다. |
| positive / negative pair | 양성 쌍(positive pair) / 음성 쌍(negative pair) | 서로 대응하는 쌍 / 대조 대상으로 쓰이는 대응하지 않는 쌍이다. |
| CLIP / InfoNCE | 클립 / 정보 잡음 대조 추정 손실(loss) | 이미지와 텍스트를 대조 학습한 모델 / 정답 쌍을 다른 후보와 구별하는 손실이다. |
| SigLIP | 시그립 | 이미지-텍스트 쌍별 시그모이드 손실(loss)을 사용하는 대조 학습(contrastive learning) 계열이다. |
| zero-shot classification | 영점 학습(zero-shot learning) 분류 | 새 클래스별 추가 학습(training) 없이 이미지와 클래스 설명의 유사도를 비교해 분류한다. |
| connector / projector | 연결기(connector) / 투영기(projector) | 시각 특징(visual features)을 언어 모델(language model)이 활용할 수 있는 표현으로 연결한다. |
| visual token / learned query | 시각 토큰(visual token) / 학습된 질의 | 이미지에서 얻은 입력 벡터 / 학습(training) 가능한 질의 벡터다. |
| Perceiver Resampler / Q-Former | 퍼시버 리샘플러 / 큐 포머 | 학습된 질의로 시각 특징(visual features)을 추출·압축하는 연결기다. 각각 Flamingo와 BLIP-2에서 쓰인다. |
| visual instruction tuning | 시각 지시 미세조정(visual instruction tuning) | 이미지, 지시 또는 질문, 답으로 학습해 사용자 지시에 응답하도록 맞춘다. |
| supervised fine-tuning (SFT) | 지도 미세조정(supervised fine-tuning) | 입력과 정답 출력의 쌍으로 사전학습(pretraining) 모델을 추가 학습한다. |
| dynamic resolution / token merging | 동적 해상도(dynamic resolution) / 토큰 병합(token merging) | 입력 크기에 따라 시각 토큰(visual token) 수를 조절 / 유사한 토큰을 합쳐 처리량을 줄인다. |
| multimodal RoPE (M-RoPE) | 멀티모달 회전 위치 임베딩(rotary positional embedding) | 영상의 시간과 이미지의 높이·너비 등 여러 축의 위치 정보를 표현한다. |
| hallucination / grounding | 환각(hallucination) / 시각적 접지 | 입력에 없는 내용을 사실처럼 생성 / 언어 표현을 시각적 대상이나 영역과 연결한다. |
| early fusion / mixture of transformers (MoT) | 조기 융합 / 트랜스포머 혼합 | 모달리티 정보를 모델의 이른 단계에서 결합 / 전문가별 가중치(weights)와 공유 어텐션(attention)을 활용하는 구조다. |
| vector quantization (VQ) | 벡터 양자화(vector quantization) | 연속 특징을 유한한 코드북의 이산 코드로 표현한다. |
| retrieval-augmented generation (RAG) | 검색 증강 생성(retrieval-augmented generation) | 관련 정보를 검색해 입력 문맥에 넣고 답변을 생성한다. |
| benchmark contamination | 벤치마크 오염(benchmark contamination) | 평가 문제나 그 정보가 학습(training) 과정에 섞여 평가의 독립성이 손상되는 현상이다. |

### 서술형 연습과 답안 예시

**1. VLM이 이미지를 이해하고 답하는 과정을 설명하라.** 비전 인코더(vision encoder)가 이미지를 패치 등의 시각 특징(visual features)으로 바꾸고, 연결기(connector)가 그 특징을 언어 모델(language model)이 활용할 수 있는 표현으로 전달한다. 언어 모델은 시각 정보와 질문을 함께 조건으로 다음 토큰을 순차적으로 예측해 답을 만든다. 연결 방법은 모델마다 다르므로 모든 VLM이 같은 투영기나 입력 배치를 쓰는 것은 아니다.

**2. CLIP의 대조 학습(contrastive learning)과 생성형 VLM의 역할을 비교하라.** CLIP은 이미지와 텍스트를 각각 인코딩하고 맞는 쌍의 유사도가 높아지도록 학습하여 검색과 영점 분류에 사용할 수 있다. 생성형 VLM은 시각 정보를 조건으로 언어 토큰을 생성해 자유로운 답을 만든다. 두 접근은 배타적이지 않으며 CLIP 계열 비전 인코더(vision encoder)가 생성형 VLM의 구성 요소가 될 수 있다.

**3. 시각 토큰(visual token)을 압축하는 이유와 손실(loss)을 설명하라.** 고해상도 이미지나 긴 영상은 많은 시각 토큰을 만들어 어텐션(attention)과 메모리 비용을 늘린다. 리샘플링이나 토큰 병합(token merging)으로 토큰 수를 줄이면 비용을 낮출 수 있지만 작은 글자나 드문 사건 같은 세부 정보가 사라질 수 있다. 따라서 정확도와 계산량을 함께 고려해야 한다.

**4. 환각(hallucination) 평가에서 정답률 하나만으로 부족한 이유는 무엇인가?** 모델은 이미지에 없는 대상을 있다고 말하거나 질문의 언어적 단서만으로 답할 수 있다. 따라서 정답률과 함께 거짓 양성, 응답 편향, 시각 정보가 실제로 필요한지, 평가 데이터가 학습(training)에 섞였는지를 살펴야 한다. 높은 점수만으로 시각적 접지가 보장되지는 않는다.
## 시험 대비 총정리

> 필자가 정리한 공부 안내이며 교수가 공지한 시험 범위가 아니다.

수업 끝에서 기말고사 시기와 퀴즈 이야기가 잠깐 나왔다. 그러나 전사가 훼손되어 날짜와 범위는 확인 불가다(7.3절의 강의 메모). 교수가 "중요하다", "잘 고민하라"고 한 대목은 8.7절에 모아 두었고 그것도 출제 예측이 아니다. 아래 질문과 답안은 모두 이 장에 이미 있는 내용으로 필자가 만든 연습용이다. 이 장의 숫자는 앞 절에서 확인한 값에서 가져왔다.

### 한 쪽 요약

**VLM의 틀.** 눈이 이미지를 읽고, 통역기가 그 결과를 뇌에 건네고, 뇌가 글로 답하는 구조다. 비전 인코더(눈) -> connector(통역기) -> LLM(뇌). 이미지 X_v가 눈을 거쳐 특징 Z_v = g(X_v)가 되고, 통역기를 거쳐 시각 토큰 H_v = W Z_v가 된다. 글은 H_q가 되고, LLM이 [H_v ; H_q]를 읽고 답 X_a를 한 토큰씩 만든다. 모델을 가르는 세 질문은 (1) 시각 토큰이 몇 개인가, (2) 어디에 주입하는가(입력 이어 붙임 / cross-attention), (3) 무엇을 freeze하는가(p14). 생성 모델 수업에서 VLM은 조건 인코더, 데이터 엔진(캡션, rewriter), 평가자(VLM-as-a-judge) 세 역할을 한다(p4-7).

**눈: CLIP과 SigLIP.** CLIP은 이미지와 글의 짝을 맞히는 연습으로 눈을 키운다. 배치 N쌍에서 N x N 유사도 행렬을 만들고, 대각이 positive(맞는 짝), 나머지가 negative(틀린 짝)인 **대칭 InfoNCE**(행 softmax와 열 softmax의 평균, 온도 t)로 학습한다(4억 쌍, 배치 32,768). zero-shot은 "a photo of a {class}." 문장을 만들어 argmax cos(image, prompt)로 분류한다. SigLIP은 softmax를 쌍별 sigmoid(z = +1/-1, b 초기값 -10)로 바꾼 것이다. 한계는 세 가지다. 이미지 한 장을 전역 벡터 하나로만 요약하고, counting과 공간 관계에 약하며, 단어 순서를 구분하지 못하는 bag of words처럼 동작한다. 그래서 시각 토큰을 읽는 LLM이 필요하다(p12).

**Connector 비교(p20).** 네 모델은 시각 정보를 LLM에 넣는 방법이 다르다. Flamingo는 NFNet frozen + Perceiver Resampler(learned query 64개) + LM 블록 사이 gated cross-attention(tanh 게이트, 0 초기화), LM frozen. BLIP-2는 ViT와 LLM을 둘 다 frozen하고 Q-Former(32 query, 32 x 768, 188M)만 학습, 출력은 입력 앞 soft prompt. LLaVA는 CLIP ViT-L/14 + MLP projector + LLM, 이미지 토큰을 입력 줄에 이어 붙임. LLaVA-1.5는 336px에서 576 토큰. Qwen2-VL은 임의 해상도, 2 x 2 병합, 토큰 수 = (H/28)(W/28).

**학습 3단계(p22, p25).** 쉬운 일부터 어려운 일 순서로 키운다. Alignment(캡션 쌍, connector만 학습) -> Instruction tuning(VQA, 대화, OCR, 차트; connector + LLM) -> Preference(RLHF/DPO, 환각 감소; 주로 LLM). frozen이어도 gradient는 통과한다. LLaVA의 지시 데이터는 GPT-4가 캡션과 박스 텍스트로 만든 158K(대화 58K + 상세 설명 23K + 추론 77K)이고 손실은 답 토큰에서만 잰다. DPO 손실은 -ln sigma(beta x (y_w의 변화 - y_l의 변화)).

**비디오(p26-31).** 영상은 이미지를 여러 장 넣는 것이라 토큰이 순식간에 불어난다. 총 토큰 = 프레임당 토큰 x 프레임 수. 줄이는 두 축은 샘플링(uniform 8-32, keyframe, dynamic FPS)과 압축(pooling, LLaMA-VID 2토큰/프레임, 토큰 병합)이다. 시간은 M-RoPE(t, h, w 별도 ID)와 Qwen2.5-VL의 절대 시간 ID로 준다. 긴 영상은 memory bank, 스트리밍, 클립 검색이며 시간 추론, 인과, 사건 세기는 미해결이다.

**통합 모델(p33-35).** 글만 내던 모델이 이미지까지 만들게 하는 네 가지 방법이다. Chameleon: 이산 VQ 토큰(512px -> 1,024개, 코드북 8,192)에 next-token 하나의 손실, 한 AR transformer. Transfusion: 글은 next-token, 이미지는 연속 latent 패치의 diffusion, L = L_LM + 5 L_DDPM, 이미지 안은 양방향. Janus: 이해는 SigLIP, 생성은 VQ로 인코더를 분리하고 transformer는 공유(576토큰, 384px). BAGEL: 이해 전문가와 생성 전문가(MoT)가 공유 self-attention으로 엮임(CE : MSE = 0.25 : 1, 활성 7B / 전체 14B).

**평가(p36).** MMMU, Video-MME, POPE. 주의점은 contamination, judge bias, text-only shortcut이다.

### 꼭 구분할 것

**(1) 네 가지 연결 방식** (→ 3.2, 3.8, 8.3, 8.5절)

| | Flamingo | BLIP-2 | LLaVA-1.5 | Qwen2-VL |
|---|---|---|---|---|
| 이미지당 토큰 | 64 | 32 | 576(336px) | 가변 |
| 연결 모듈 | Perceiver Resampler | Q-Former + FC | 2층 MLP | 2 x 2 병합 MLP |
| 주입 위치 | LM 블록 사이 gated cross-attention | 입력 앞 soft prompt | 입력 줄에 이어 붙임 | 입력 줄에 이어 붙임 + M-RoPE |
| freeze | 인코더와 LM frozen, Resampler/xattn 학습 | 인코더와 LLM frozen, Q-Former만 학습 | 인코더 frozen, 1단계 LLM frozen, 2단계 LLM 학습 | 3단계(ViT -> 전체 -> LLM) |
| 질문이 시각 읽기에 개입 | 층마다 글 상태가 질의(요약은 질문과 무관) | 사전학습 때는 없음(InstructBLIP은 있음) | 모든 층 self-attention | 모든 층 self-attention |
| 강조 / 희생 | LM 보존, 교차 이미지 few-shot / 64토큰 요약, 구현 복잡 | 적은 학습, LLM 보존 / 32토큰 병목, in-context 약함 | 단순함, 세부 보존 / 고정 해상도 | 해상도 유연 / 토큰 폭증 |

**(2) 학습 단계별 학습 대상** (→ 4.1, 4.4절, 슬라이드 p25)

| 단계 | 데이터 | Vision encoder | Connector | LLM |
|---|---|---|---|---|
| 1. Alignment | (이미지, 캡션) 쌍 | Frozen | **Train** | Frozen |
| 2. Instruction tuning | VQA, 대화, OCR, 차트, 문서 | Frozen 또는 tuned | Train | **Train** |
| 3. Preference | 선호 쌍(충실 답 vs 환각 답) | Frozen | Frozen 또는 train | Train |

**(3) 비디오 토큰을 줄이는 세 가지** (→ 5.2-5.4절)

| 방법 | 언제 | 무엇을 줄이나 | 잃는 것 |
|---|---|---|---|
| 프레임 샘플링 | 토큰이 되기 전 | 프레임 수(1,800 -> 64) | 짧은 사건(aliasing) |
| 토큰 압축(pooling, LLaMA-VID, 병합) | 토큰이 된 뒤 | 프레임당 토큰 | 세밀한 질문, 반복 물체의 개수 |
| 시간 위치 인코딩(M-RoPE, 절대 시간 ID) | (토큰 수 불변) | 줄이지 않음. 순서와 시간을 알려 줌 | 해당 없음 |

**(4) 통합 모델 네 가지** (→ 6.5, 8.5절 표 B)

| | Chameleon | Transfusion | Janus | BAGEL |
|---|---|---|---|---|
| 이미지 표현 | 이산 VQ 토큰 | 연속 VAE 잠재 패치 | 이해 SigLIP 연속 feature, 생성 VQ 토큰 | SigLIP2 + FLUX VAE |
| 손실 | next-token 하나 | L_LM + 5 L_DDPM | next-token | CE + rectified flow MSE |
| 파라미터 공유 | 전부 | 전부 | transformer 공유, 인코더 둘 | MoT(전문가 분리), attention 공유 |
| 마스크 | causal | 글 causal, 이미지 안 양방향 | causal | 글 causal, 시각 양방향 |
| 약점 | VQ 세부 손실, 학습 불안정 | 두 손실 균형, 생성 여러 step | VQ에 묶여 384px, 1.3B | 총 파라미터 증가 |

### 예상 질문과 모범 답안

**Q1. (정의) 생성 모델 수업에서 VLM이 하는 세 가지 역할과 각각의 주의점을 말하라. (필자 예상)**
첫째, 조건 인코더로서 글이나 이미지에서 생성기에 줄 feature(토큰)를 만들며 주입 방식(cross-attention 대 이어 붙이기)을 골라야 한다. 둘째, 데이터 엔진으로서 학습 영상에 긴 캡션을 달아 주는데 캡션 분포가 곧 프롬프트 분포이므로 rewriter가 필요하다. 셋째, 평가자(VLM-as-a-judge)로서 생성물을 보고 피드백과 점수를 내는데 질문과 척도에 따라 신뢰도가 달라지므로 논문을 읽을 때 프롬프트와 점수 척도를 확인해야 한다. 세 역할은 같은 부품의 다른 쓰임이다. (→ 1.2-1.6절, 슬라이드 p4-7)

**Q2. (계산/정의) CLIP의 대칭 InfoNCE를 설명하고, 온도 t를 10에서 1로 낮추면 손실이 왜 커지는지 말하라. (필자 예상)**
배치 N쌍의 이미지와 글을 각각 인코딩해 N x N 유사도 행렬을 만든다. 대각 N개가 positive이고 한 행당 negative가 N - 1개다. 행 방향 softmax(이미지 하나에 맞는 글 찾기)와 열 방향 softmax(글 하나에 맞는 이미지 찾기)의 cross-entropy를 평균한 것이 대칭 InfoNCE다. logit은 t x (코사인)이므로 t를 낮추면 logit 차이가 줄어 softmax가 평평해지고 정답 확률이 낮아져 손실이 커진다. 이 장의 3 x 3 토이에서 행 방향 평균이 0.039(t = 10)에서 0.817(t = 1)로 올랐다. (→ 2.1절, 슬라이드 p9)

**Q3. (이유) CLIP은 어떻게 새 클래스를 추가 학습 없이 분류하는가? zero-shot이 "아무것도 학습하지 않았다"는 뜻인가? (필자 예상)**
클래스 이름을 "a photo of a {class}." 템플릿에 끼워 N개의 문장을 만들고 텍스트 인코더로 벡터 T_1..T_N을 얻는다. 이미지 벡터 I와의 코사인을 모두 구해 가장 큰 클래스를 고른다(argmax cos). 학습 때 분류 라벨이 아니라 임의의 문장과 이미지를 정렬했으므로 텍스트 인코더가 클래스 이름으로 분류기를 즉석에서 만들어 준다. zero-shot은 그 분류 작업의 라벨로는 학습하지 않았다는 뜻일 뿐이다. 사전학습 4억 쌍에 비슷한 개념이 들어 있었을 수 있다. (→ 2.2절, 슬라이드 p10)

**Q4. (비교 + 한계) CLIP과 SigLIP의 차이, 그리고 둘의 한계와 그 한계가 VLM으로 이어지는 이유를 쓰라. (필자 예상)**
CLIP은 배치 전체에 걸친 softmax(행과 열)이고 SigLIP은 모든 (i, j) 쌍을 독립 이진 분류(z = +1/-1)하는 pairwise sigmoid다. SigLIP은 쌍 하나만 보면 되어 분모 정규화(all-gather)가 필요 없어 큰 배치에 유리하고, negative가 N^2 - N개로 압도적이므로 b를 -10으로 초기화해 균형을 맞춘다. 이후 대부분의 VLM이 SigLIP을 기본 비전 인코더로 쓴다. 둘의 한계는 이미지당 전역 벡터 하나, counting과 공간 관계와 fine-grained grounding에 약함, 텍스트 인코더가 bag of words처럼 동작함이다. 그래서 시각 토큰을 읽는 언어 모델이 필요하다는 결론으로 이어진다. (→ 2.3, 2.4절, 슬라이드 p11-12)

**Q5. (비교) 슬라이드 p14의 세 가지 설계 질문은 무엇이며 Flamingo, BLIP-2, LLaVA-1.5, Qwen2-VL은 각각 어떻게 답하는가? (필자 예상)**
질문은 (1) 시각 토큰을 몇 개 쓰나, (2) 어디에 주입하나(입력 이어 붙임 대 cross-attention), (3) 무엇을 freeze하나다. Flamingo는 64토큰, LM 블록 사이 gated cross-attention, 인코더와 LM frozen이다. BLIP-2는 32토큰, 입력 앞 soft prompt, 인코더와 LLM 둘 다 frozen(Q-Former만 학습)이다. LLaVA-1.5는 576토큰(336px), 입력 줄에 이어 붙임, 인코더 frozen이고 2단계에서 LLM을 학습한다. Qwen2-VL은 해상도에 따라 가변, 입력 줄에 이어 붙임 + M-RoPE, 3단계 학습이다. 교수는 해상도 대 토큰 비용의 trade-off를 잘 고민하라고 했다. (→ 3.2, 3.8절, 슬라이드 p14, p20)

**Q6. (이유) Flamingo의 gate는 왜 0으로 시작하고, BLIP-2의 Q-Former는 왜 병목이 되는가? (필자 예상)**
Flamingo의 gated cross-attention은 tanh(게이트) 값을 곱하는데 게이트를 0으로 초기화하면 tanh(0) = 0이라 학습 시작 시 모델이 사전학습 LM과 똑같이 동작하여 LM의 지식을 보호한다(논문: 제거하면 -4.2%에 불안정). BLIP-2는 이미지 인코더와 LLM을 완전히 frozen으로 두고 Q-Former의 32 query가 이미지 feature를 32 x 768로 요약한다. 요약이 32토큰으로 고정되고 사전학습 때 Q-Former가 질문을 보지 못하므로 세부와 OCR에 약한 병목이 된다. 또 사전학습 샘플이 이미지-글 쌍 하나뿐이라 in-context 학습이 약하다. 대신 학습 파라미터가 188M으로 Flamingo(10.2B)보다 훨씬 적은데도 zero-shot VQAv2에서 65.0 대 56.3으로 앞섰다(논문). (→ 3.3, 3.4절, 슬라이드 p15-16)

**Q7. (이유) LLaVA는 왜 두 단계로 학습하고, 1단계에서 projector만 학습하는가? (필자 예상)**
1단계는 (이미지, 캡션) 쌍으로 projector만 학습해 시각 feature를 LLM의 단어 임베딩 공간에 맞춘다. 비전 인코더와 LLM은 이미 잘 학습된 큰 모델이라 frozen으로 두고 작은 connector부터 맞춘다(교수: 안 그러면 "휘청휘청"). frozen이어도 gradient는 LLM을 통과해 connector에 도달하므로 학습이 가능하다. 2단계에서 projector와 LLM을 함께 지시 데이터(GPT-4가 캡션과 박스로 만든 158K)로 학습하며 손실은 어시스턴트의 답 토큰에서만 계산한다. LLaVA-1.5는 2층 MLP, 336px(576토큰), 학술 VQA 데이터와 응답 형식 프롬프트(총 665K)로 바꿨다. (→ 3.5, 4.4절, 슬라이드 p17, p25)

**Q8. (그림 읽기 + 계산) 슬라이드 p19의 Picture 1(8204 x 1092)이 11,427토큰, Picture 2(28 x 224)가 8토큰인 이유를 설명하라. (필자 예상)**
Qwen2-VL은 14px 패치로 자르고 ViT 뒤에서 이웃한 2 x 2 토큰을 하나로 병합하므로 이미지를 28의 배수로 보고 토큰 수는 (H/28) x (W/28)다. Picture 1은 293 x 39 = 11,427, Picture 2는 1 x 8 = 8이다(Picture 3 700 x 1260도 25 x 45 = 1,125). 224 x 224는 16 x 16 = 256패치를 4로 나눈 64에 시작/끝 특수 토큰 2개를 더해 66이다. 같은 모델에서 입력마다 토큰 수가 "고무줄"처럼 변한다. 이것이 타일링(LLaVA-1.5-HD, 224px 타일 4개 + 전체 축소본 1개 = 5 x 256 = 1,280토큰)과 다른 점이다. 타일링은 고정 크기 인코더를 여러 번 쓰는 반면 Qwen2-VL은 인코더 자체(절대 위치 임베딩 제거 + 2D-RoPE)를 바꿨다. (→ 3.6, 3.7절, 슬라이드 p18-19)

**Q9. (한계/실패) VLM은 왜 환각을 일으키고 어떻게 줄이며, 평가할 때 정답률 하나로는 왜 부족한가? (필자 예상)**
이미지에 없는 대상을 말하는 환각은 강한 LLM의 언어 prior와 약한 시각 근거에서 나온다. 슬라이드의 해법은 LLaVA-RLHF(factually augmented reward model), RLAIF-V(오픈소스 모델의 피드백), DPO(충실한 답과 환각 답의 쌍)다. DPO는 충실 답의 확률을 올리고 환각 답의 확률을 내리는 쪽으로 학습한다. 평가에서는 POPE처럼 "Is there a X in the image?"를 묻되 Yes 비율을 함께 봐야 한다. 이 장의 토이에서 F1이 67.6%로 그럴듯해도 정확도는 52%이고 모델이 98%를 "예"라고 답한다. 또 contamination, judge bias, text-only shortcut(이미지 없이 55점, VLM 60점이면 시각 기여는 5점)이 점수를 부풀린다. (→ 4.3, 7.1절, 슬라이드 p24, p36)

**Q10. (계산/추적) 비디오 VLM의 토큰 예산이 곧 설계인 이유를 1분짜리 30 fps 영상으로 설명하라. (필자 예상)**
총 토큰 = 프레임당 토큰 x 프레임 수다. 원영상은 30 x 60 = 1,800프레임이고 uniform으로 64프레임을 뽑으면 약 28프레임 간격이다. 프레임당 576토큰이면 576 x 64 = 36,864토큰이고 attention 비용은 8프레임 대비 64배다. 프레임당 pooling 144토큰이면 9,216, LLaMA-VID(context + content, 프레임당 2토큰)이면 128로 36,864에서 288배 줄어든다. 두 단계(샘플링, 압축)는 곱해서 작용한다. 샘플링도 압축도 없이 1,800프레임을 넣으면 1,036,800토큰이다. 대가로 uniform은 짧은 사건을 놓치고 압축은 세밀한 질문에 약하다. (→ 5.1-5.3, 8.2절, 슬라이드 p27-29)

**Q11. (비교) M-RoPE는 1D 위치와 무엇이 다르고, Qwen2.5-VL은 시간 ID를 왜 절대 시간에 맞추는가? (필자 예상)**
프레임마다 2 x 2 토큰을 1D로 펼치면 두 프레임의 같은 위치가 거리 4(= H x W)로 멀어지지만 M-RoPE는 시간(t), 높이(h), 너비(w)에 별도 ID를 줘서 t ID만 1 차이난다. 텍스트는 세 성분이 같은 ID를 받고 비디오는 프레임마다 t가 증가한다. Qwen2.5-VL은 시간 ID 한 칸을 절대 시간(tokens_per_second = 2이므로 0.5초)에 맞춘다. FPS가 달라도 ID 간격이 같은 시간을 뜻해서 "7초에 넘어진다" 같은 초 단위 사건 위치 지정이 가능해진다. 긴 영상은 이 외에도 memory bank, 스트리밍, 클립 검색을 쓰며 시간 추론, 인과, 사건 세기는 미해결이다. (→ 5.4, 5.5절, 슬라이드 p30-31)

**Q12. (비교) Chameleon, Transfusion, Janus, BAGEL은 각각 무엇을 통일하고 무엇을 분리했는가? 한 문장 평가도 덧붙여라. (필자 예상)**
Chameleon은 모든 것을 이산 VQ 토큰으로 바꿔 하나의 AR transformer와 next-token 손실 하나로 통일(early fusion)했고 대가로 VQ의 세부 손실과 학습 불안정(QK-Norm, z-loss로 완화)을 치른다. Transfusion은 한 transformer에 두 손실(글 next-token, 이미지 diffusion, L_LM + 5 L_DDPM)을 쓰고 이미지 안은 양방향 attention으로 연속 latent의 품질을 얻는다. Janus는 transformer는 공유하되 이해 인코더(SigLIP)와 생성 토크나이저(VQ)를 분리해 두 표현의 충돌을 푼다. BAGEL은 이해 전문가와 생성 전문가(MoT)를 두고 공유 self-attention으로 엮어 둘 다 강하게 만들지만 총 파라미터가 늘어난다. 다음 주 VLA는 여기에 action 출력을 더한다. (→ 6.1-6.5절, 슬라이드 p33-35)

### 자주 틀리는 포인트

- **토큰 수 = 정보량이 아니다.** Q-Former의 32토큰은 learned query가 골라 낸 요약이고 MLP의 576토큰은 패치 전부이며, VQ 토큰 하나는 13비트(코드북 8,192)다(8.4절).
- **frozen은 gradient가 없다는 뜻이 아니다.** 그 부품의 숫자(파라미터)를 고치지 않을 뿐, 오차 신호(gradient)는 그 부품을 통과해서 앞쪽 connector를 학습시킨다.
- **CLIP은 VLM이 아니다.** 이미지와 글의 임베딩 모델이고 글을 생성하지 못한다. VLM은 CLIP류를 눈으로 쓰고 LLM이 글을 생성한다.
- **Resampler와 Q-Former는 같지 않다.** 원리(learned query + cross-attention)는 같지만 크기(64 대 32), 주입 위치(LM 블록 사이 대 입력 앞), 학습 방식이 다르다. 또 BLIP-2의 soft prompt는 질문을 보지 못하고, LLaVA류에서 이미지를 앞에 두면 인과 마스크 때문에 시각 토큰이 질문을 못 본다.
- **LLaVA-1.5는 576토큰이 기본이고 타일링은 HD 변형**이다(p18과 p20이 어긋나 보이는 이유). 교수도 p18의 타일을 "패치화는 아니다"라고 정정했다. 타일은 224px짜리 이미지 조각이고 패치는 14px다.
- **Chameleon과 Janus는 다르다.** Chameleon은 하나의 VQ 토크나이저로 이해와 생성을 모두 하고, Janus는 이해에 SigLIP, 생성에 VQ를 따로 쓴다.
- **2-5절의 모델(CLIP, Flamingo, BLIP-2, LLaVA, Qwen)은 글만 생성한다.** 이미지를 생성하는 것은 6절의 네 모델뿐이다.
- **zero-shot은 학습이 없다는 뜻이 아니다.** 그 분류 작업의 라벨로 학습하지 않았다는 뜻이다. 사전학습 4억 쌍에 비슷한 개념이 있었을 수 있다.
- **SigLIP의 b 부호.** b는 점수를 한쪽으로 미리 기울여 두는 보정값이다. 슬라이드 식의 b 부호는 논문 Algorithm 1과 반대로 읽는다(이 장은 logit = t x·y + b, 손실 log(1 + exp(-z logit))). b = -10 초기화는 negative가 압도적이라서다.
- **POPE는 정확도만 보면 속는다.** "예"라고만 답해도 어느 정도 점수가 나오므로 Yes %를 같이 본다. DPO 식에서는 충실한 답 y_w의 변화가 올라가고 환각 답 y_l의 변화가 내려갈수록 손실이 준다(0.554 -> 변화 폭이 커지면 0.2014).

### 직접 풀어 보기

**문제 1 (Qwen2-VL 토큰 수).** 560 x 840 이미지가 Qwen2-VL에서 만드는 토큰 수는? (특수 토큰 제외) 224 x 224 이미지는 특수 토큰을 포함해 몇 토큰인가?
*풀이.* (560/28) x (840/28) = 20 x 30 = **600**. 14px 패치 기준으로는 40 x 60 = 2,400개이고 2 x 2 병합으로 4로 나누면 같은 600이다. 224 x 224는 16 x 16 = 256패치 -> 64 + 시작/끝 2개 = **66**이다.

**문제 2 (비디오 토큰 예산).** 30 fps, 60초 영상에서 uniform으로 8프레임을 뽑을 때 프레임 간격(프레임 수와 초)은? 64프레임, 프레임당 576토큰, 그리고 pooling 144토큰/프레임과 LLaMA-VID 2토큰/프레임일 때 총 토큰은?
*풀이.* 1,800 / 8 = **225프레임**, 30 fps이므로 **7.5초** 간격이다. 64프레임이면 576 x 64 = **36,864**, pooling 144/프레임이면 144 x 64 = **9,216**(4배 감소), LLaMA-VID 2/프레임이면 2 x 64 = **128**(36,864 / 128 = 288배 감소)이다.

**문제 3 (LLM 입력 길이).** 336 x 336 이미지 한 장(LLaVA-1.5, 576토큰)과 질문 20토큰이면 LLM 입력 길이는? 같은 이미지 32장을 LLaVA 방식(576토큰)과 BLIP-2 방식(32토큰)으로 넣을 때 입력 길이와 attention 칸 수의 비율은? (글은 20토큰)
*풀이.* 576 + 20 = **596**토큰이고 H_v의 모양은 [576, 4096](Vicuna-7B 가정)이다. 32장이면 LLaVA 방식은 576 x 32 + 20 = **18,452**, BLIP-2 방식은 32 x 32 + 20 = **1,044**다. attention 칸 수는 길이의 제곱이므로 18,452^2 = 340,476,304 대 1,044^2 = 1,089,936으로 약 **312배** 차이다.

**문제 4 (InfoNCE 한 행과 SigLIP의 쌍 수).** 3 x 3 행렬에서 t = 10일 때 이미지 I1의 logit이 [8, 3, 1]이다. I1 행의 손실은? SigLIP으로 같은 3 x 3 배치를 학습하면 positive와 negative 쌍은 각각 몇 개인가?
*풀이.* exp = [2980.96, 20.09, 2.72]이고 합이 3003.77이므로 정답(T1)의 확률은 0.9924, 손실은 -ln 0.9924 = **0.0076**이다. SigLIP은 모든 (i, j)쌍을 독립적으로 보므로 총 9쌍이고 positive 3개(z = +1), negative 6개(z = -1, N^2 - N)다.

**문제 5 (DPO 손실).** beta = 0.1이고 기준 모델 대비 로그 확률이 충실 답 +7.5, 환각 답 -7.5 변했다. 손실은? 변화가 전혀 없을 때와 비교하라.
*풀이.* 안쪽은 0.1 x (7.5 - (-7.5)) = 0.1 x 15 = 1.5이고 sigma(1.5) = 0.8176이므로 손실은 -ln 0.8176 = **0.2014**다. 변화가 없으면 sigma(0) = 0.5이므로 손실은 0.693이다. 학습이 진행되어 충실 답과 환각 답이 갈라질수록 손실이 준다(+1.5, -1.5이면 0.554).


## 용어집

| 용어 | 뜻 |
|---|---|
| VLM | Vision-Language Model. 이미지나 영상을 보고 글로 답하는 모델 |
| VLA | Vision-Language-Action. 눈으로 본 것(시각 관측, observation)과 말로 준 지시를 바탕으로 몸이 할 행동(action)을 정하는 모델(다음 주) |
| Condition encoder | 생성 모델에 "이런 것을 그려라"는 조건(글, 이미지)을 숫자(feature)로 바꿔 건네는 인코더(p4-5) |
| Data engine | 학습(training) 데이터(캡션)를 자동으로 만들어 내는 역할. 영상에 설명을 다시 다는 re-captioning(p6) |
| Prompt rewriter | 사용자가 쓴 짧은 프롬프트를, 학습(training) 때 본 캡션처럼 긴 프롬프트로 늘려 주는 모듈(p6) |
| VLM-as-a-judge | VLM이 기준표에 따라 심사위원처럼 피드백과 점수를 내는 평가 방식(p7) |
| ROUGE / SPICE / METEOR | 응답과 정답이 글로 얼마나 겹치는지로 점수를 매기는 기존 지표(p7) |
| Prometheus-Vision | 사용자가 정한 채점 기준(rubric)을 입력받아 채점하는 13B VLM judge(논문) |
| CLIP | Contrastive Language-Image Pre-training. 이미지 인코더와 글 인코더를 짝 맞히기(대조 학습(contrastive learning))로 함께 키운 모델 |
| InfoNCE | 배치 안의 다른 짝들을 오답으로 삼아 맞는 짝을 고르게 하는 contrastive 손실(softmax CE). 대칭형은 두 방향(이미지 -> 글, 글 -> 이미지)의 평균 |
| positive / negative pair | 대각(맞는 쌍) / 비대각(틀린 쌍) |
| temperature / logit scale t | 유사도에 곱하는 배율. 클수록 softmax가 뾰족해진다(1등 후보에 확률이 몰린다) |
| zero-shot classification | 클래스 이름을 프롬프트 문장으로 만들어, 이미지와 코사인 유사도가 가장 큰 클래스를 선택 |
| prompt ensembling | 여러 문장 틀로 만든 글 임베딩(embedding)을 평균 냄(CLIP 논문, 약 +3.5%) |
| SigLIP | CLIP의 softmax를 쌍마다 따로 보는 pairwise sigmoid로 바꾼 손실(loss)로 학습한 인코더 |
| z_ij | SigLIP에서 쌍의 라벨(짝이면 +1, 아니면 -1) |
| bias b | SigLIP의 학습되는 편향. 구현 규약 logit = t x·y + b, 초기값 -10 |
| 구현 규약 | logit_ij = t x_i·y_j + b, 손실(loss) log(1 + exp(-z logit)). 슬라이드 식의 b는 부호 반대로 읽음 |
| chunked sigmoid loss | 여러 장치가 부분 합을 나눠 계산해 sigmoid 손실(loss)을 구하는 방식(메모리 |B|^2 → b^2) |
| bag of words | 단어 순서를 구분하지 못하고 단어 묶음으로만 보는 표현 |
| grounding | 글에 나온 표현이 이미지의 어느 위치/영역을 가리키는지 연결하는 능력 |
| ViT / 패치 | 이미지를 P x P 조각으로 잘라 토큰으로 만드는 Transformer / 그 조각 |
| 비전 인코더(vision encoder) | 이미지를 feature(토큰 열)로 바꾸는, 미리 학습된 사전학습(pretraining) 모델(CLIP, SigLIP, NFNet) |
| Connector / projector | 비전 feature를 LLM이 읽는 토큰 형식으로 옮기는 모듈 |
| 시각 토큰(visual token) H_v | connector가 만든 LLM 입력 벡터 열 |
| learned query | 입력에서 오는 것이 아니라 학습되는 파라미터(parameter)로 둔 query 벡터. 무엇을 물어볼지를 학습으로 정해 둔 질문지 |
| Perceiver Resampler | learned query(64개)가 cross-attention으로 이미지 feature에서 정보를 뽑아, 입력 길이와 관계없이 항상 같은 개수를 내놓는 모듈(Flamingo) |
| GATED XATTN-DENSE | Flamingo가 LM 블록 사이에 넣은 gated cross-attention + FFN. 출력에 tanh(alpha) 게이트를 곱하고 alpha는 0에서 시작 |
| Q-Former | 32개의 query를 쓰는 Querying Transformer(BLIP-2). BERT-base로 초기화, 188M |
| ITC / ITM / ITG | Image-Text Contrastive / Matching / Generation. 같은 Q-Former에 다른 attention mask |
| soft prompt | 단어가 아니라 연속 벡터로 만든 프롬프트. LLM 입력 앞에 붙인다 |
| Interleaved data | 이미지와 글이 번갈아 나오는 데이터(M3W, MMC4, OBELICS) |
| Visual instruction tuning | (이미지, 질문, 답) 예시로 VLM을 SFT해 지시를 따르게 하는 것(LLaVA) |
| response formatting prompt | "Answer the question using a single word or phrase." 같은 출력 형식 지시(LLaVA-1.5) |
| LLaVA-1.5-HD | 이미지를 224px 격자로 쪼개 각각 따로 인코딩하고, 전체를 줄인 이미지 한 장을 더한 변형 |
| Dynamic resolution | 이미지 크기에 따라 시각 토큰(visual token) 수가 변하는 방식(Qwen2-VL) |
| 2 x 2 merge | 이웃한 2 x 2 토큰 네 개를 MLP로 한 개로 합쳐 줄임 |
| 3단계 파이프라인 | Alignment(connector) → Instruction tuning(SFT) → Preference(RLHF/DPO) |
| SFT / RLHF / DPO | 지도 미세조정(supervised fine-tuning) / 사람 피드백 강화학습(reinforcement learning) / 선호 쌍 직접 최적화 |
| Hallucination | 이미지에 없는 내용을 말하는 현상 |
| Factually augmented RLHF | reward model(점수 매기는 모델)에 캡션/정답 선택지 같은 사실 정보를 더해 주는 RLHF(LLaVA-RLHF) |
| RLAIF-V | 오픈소스 모델이 답변의 주장 하나하나에 준 피드백으로 DPO하는 방법 |
| reward hacking | 점수 매기는 모델의 약점(예: 긴 응답을 좋아함)을 파고들어 실제 품질과 무관하게 점수만 올리는 현상 |
| Keyframe | 변화가 크거나 질문에 중요한 프레임 |
| Dynamic FPS | 영상마다 샘플링 속도를 달리하는 방식(Qwen2.5-VL) |
| Spatial pooling | 한 프레임 안의 가로세로 토큰을 평균으로 합쳐 줄임 |
| LLaMA-VID | 프레임당 context token + content token 2개로 압축 |
| Token merging (ToMe) | 비슷한 토큰끼리 평균으로 합치는 방법(bipartite soft matching) |
| M-RoPE | Multimodal RoPE. 시간, 높이, 너비마다 따로 위치 ID를 주는 방식(Qwen2-VL) |
| 절대 시간 정렬 | 시간 ID의 간격이 실제 시간(초)과 맞도록 한 M-RoPE(Qwen2.5-VL) |
| Memory bank | 긴 영상에서 중요한 것을 저장해 두었다가 필요할 때 꺼내 쓰는 구조 |
| RAG | 관련 조각을 검색해 모델에 넣고 답하게 하는 방식 |
| Early fusion | 글과 이미지를 LLM에 넣기 전부터 같은 토큰으로 섞는 설계(Chameleon) |
| VQ tokenizer | 이미지를 코드북 번호의 열로 바꾸는 토크나이저(번호로 바꾸는 과정에서 디테일 손실(loss)) |
| QK-Norm / z-loss | query와 key에 layer norm / log Z에 대한 패널티. 둘 다 학습(training)이 흔들리지 않게 잡아 준다(Chameleon) |
| Transfusion | 한 transformer에서 글은 next-token, 이미지는 diffusion. L = L_LM + 5 L_DDPM |
| BOI / EOI | begin / end of image 특수 토큰 |
| Janus | 이해(SigLIP)와 생성(VQ) 인코더를 분리하고 transformer는 공유 |
| BAGEL | MoT 구조의 통합 모델. SigLIP2와 FLUX VAE, CE + rectified flow |
| MoT | Mixture-of-Transformers. 모달리티(글, 이미지 등)마다 따로 둔 전문가 + 모두가 함께 쓰는 self-attention |
| rectified flow / velocity | 노이즈에서 데이터까지 가는 직선 경로와, 그 길을 가는 이동 속도(velocity)를 예측하는 것 |
| MMMU / Video-MME / POPE | 대학 수준 멀티모달 추론(inference) / 영상 이해 / 객체 환각(hallucination) 벤치마크 |
| Yes % | POPE에서 모델이 "예"라고 답한 비율(과신 지표) |
| Benchmark contamination | 벤치마크 문제가 학습(training) 데이터에 섞여 들어가는 것(시험지를 미리 본 셈) |
| Text-only shortcut | 이미지를 안 봐도 글만으로 풀리는 문제 |

**기초 다지기와 보강 절에서 추가된 용어** (등장 순서)

| 용어 | 뜻 |
|---|---|
| 파라미터(parameter) | 학습(training)으로 조정되는 숫자(가중치(weights), 편향). "7B"는 70억 개 |
| 손실(loss) | 모델이 얼마나 틀렸는지를 한 숫자로 나타낸 값. 학습(training)은 이것을 줄이는 과정 |
| 경사 하강법 | 손실(loss)이 줄어드는 방향으로 파라미터(parameter)를 조금씩 옮기는 방법. 학습률이 한 걸음의 크기 |
| 역전파 | 연쇄 법칙으로 모든 파라미터(parameter)의 기울기(gradient)를 한 번에 구하는 계산. 오차가 뒤에서 앞으로 거슬러 전달된다 |
| frozen / trained | 파라미터(parameter)를 갱신하지 않음 / 갱신함. frozen이어도 기울기(gradient)는 그 위를 통과할 수 있다 |
| softmax / cross-entropy | 점수를 확률로 바꾸는 함수 / 정답 확률의 -log. 분류의 기본 손실(loss) |
| 토큰 / BPE / 어휘 | 글을 쪼갠 조각 / 자주 붙는 글자쌍을 합쳐 조각을 만드는 방법 / 조각 전체의 목록 |
| 임베딩(embedding) | 토큰 id를 d차원 벡터로 바꾸는 표. LLM 입력은 L x d 행렬 |
| 다음 토큰 예측 | 앞의 토큰들을 보고 다음 토큰의 확률분포를 내는 학습(training) 목표(자기회귀) |
| temperature (샘플링) | 생성 때 확률분포를 날카롭게/평평하게 만드는 배율. CLIP의 온도 t(logit 배율)와 용도가 다름 |
| self-attention / Q, K, V | 토큰이 다른 토큰에서 필요한 정보를 가져오는 연산 / 질의, 키, 값 |
| multi-head attention | attention을 여러 관점(부분공간)에서 동시에 수행 |
| 위치 인코딩 / RoPE | 순서 정보를 넣는 방법 / 위치에 따라 q, k를 회전시켜 상대 거리를 반영 |
| 잔차 연결 / LayerNorm / RMSNorm | 입력을 출력에 더하는 지름길 / 층 정규화 |
| causal mask / prefix-LM | 뒤의 토큰을 못 보게 하는 마스크 / 접두부는 양방향, 나머지는 causal |
| KV cache | 이미 계산한 키와 값을 저장해 디코딩 때 재사용. 토큰 수에 선형으로 메모리 증가 |
| GQA | KV head 수를 줄여 KV cache를 줄이는 attention 구조(Qwen2-7B는 KV head 4) |
| cross-attention | 질의는 한 시퀀스에서, 키와 값은 다른 시퀀스에서 오는 attention |
| 패치 / patch token | 이미지를 자른 P x P 조각 / 그 조각이 된 토큰 |
| [CLS] | 이미지 전체를 요약하도록 학습되는 추가 토큰 |
| 코사인 유사도 | 두 벡터의 방향이 얼마나 같은지(-1 ~ 1). 정규화 후 내적 |
| two-tower (dual encoder) | 이미지와 글을 각각 인코딩해 같은 공간에 놓는 구조 |
| 모달리티 간극 | 같은 개념인데 이미지 임베딩(embedding)과 글 임베딩이 공간에서 떨어져 있는 현상 |
| 시각 토큰(visual token) / `<image>` 자리표시 | connector가 만든 LLM 입력 벡터 / 입력 줄에서 시각 토큰으로 교체되는 특수 토큰 |
| 손실(loss) 마스킹 (-100) | 정답이 없는 위치(시각, 질문)를 손실 계산에서 빼는 처리 |
| instruction-aware | 질문을 시각 특징(visual features)을 뽑는 단계에도 반영하는 설계(InstructBLIP, LLaMA-VID) |
| row-end 토큰 | 행 우선으로 펼친 타일 토큰에서 줄바꿈을 알리는 토큰(LLaVA-1.5-HD) |
| window attention | 국소 창 안에서만 attention을 계산해 비용을 줄이는 방식(Qwen2.5-VL ViT) |
| MG / ML | multi-modal gain(이미지가 더한 점수) / multi-modal leakage(백본 대비 이미지 없이 얻은 초과 점수) |
| aliasing (샘플링) | 샘플 간격보다 짧은 사건이 입력에서 빠져 버리는 현상 |
| DPO의 beta, pi_ref | 기준 모델에서 벗어나는 정도 / 학습(training) 시작 시점의 고정 기준 모델 |

## 더 읽을 거리

이 장에서 실제로 읽은 논문이다. 번호는 arXiv ID다. 각 항목 옆의 절은 해당 내용이 쓰인 곳이다.

| 주제 | 논문 | arXiv | 쓰인 곳 |
|---|---|---|---|
| Transformer | Attention Is All You Need | 1706.03762 | 기초 3 |
| RoPE | RoFormer | 2104.09864 | 기초 3 |
| LLaMA | LLaMA: Open and Efficient Foundation Language Models | 2302.13971 | 기초 3 |
| ViT | An Image is Worth 16x16 Words | 2010.11929 | 기초 4 |
| 자기지도 비전 | DINOv2 / MAE | 2304.07193 / 2111.06377 | 기초 4 |
| CLIP | Learning Transferable Visual Models From Natural Language Supervision | 2103.00020 | 기초 5, 2절 |
| SigLIP | Sigmoid Loss for Language Image Pre-Training | 2303.15343 | 기초 5, 2.3 |
| CLIP의 한계 | When and why VLMs behave like bags-of-words (ARO) / Winoground | 2210.01936 / 2204.03162 | 2.4 |
| Flamingo | Flamingo: a Visual Language Model for Few-Shot Learning | 2204.14198 | 3.3 |
| BLIP-2, InstructBLIP | BLIP-2 / InstructBLIP | 2301.12597 / 2305.06500 | 3.4 |
| LLaVA | Visual Instruction Tuning | 2304.08485 | 3.5 |
| LLaVA-1.5 | Improved Baselines with Visual Instruction Tuning | 2310.03744 | 3.5, 3.6 |
| Qwen2-VL, Qwen2.5-VL | Qwen2-VL / Qwen2.5-VL Technical Report | 2409.12191 / 2502.13923 | 3.7 |
| PaliGemma | PaliGemma: A versatile 3B VLM for transfer | 2407.07726 | 기초 6 (prefix-LM) |
| 설계 공간 | Prismatic VLMs / MM1 | 2402.07865 / 2403.09611 | 4절 |
| 데이터 | OBELICS | 2306.16527 | 4.2 |
| 환각(hallucination), 선호 학습(training) | LLaVA-RLHF / RLAIF-V / DPO | 2309.14525 / 2405.17220 / 2305.18290 | 4.3 |
| 영상 압축 | LLaMA-VID / ToMe / Chat-UniVi | 2311.17043 / 2210.09461 / 2311.08046 | 5.3 |
| 위치 인코딩 | Revisiting Multimodal Positional Encoding in VLMs | 2510.23095 | 5.4 |
| 통합 모델 | Chameleon / Transfusion / Janus / BAGEL / Mixture-of-Transformers | 2405.09818 / 2408.11039 / 2410.13848 / 2505.14683 / 2411.04996 | 6절 |
| 평가 | MMMU / Video-MME / POPE / MMStar | 2311.16502 / 2405.21075 / 2305.10355 / 2403.20330 | 7.1 |
| 심판 평가 | MT-Bench (Judging LLM-as-a-Judge) / MLLM-as-a-Judge / Prometheus-Vision | 2306.05685 / 2402.04788 / 2401.06591 | 1.5, 7.1 |

(MT-Bench, MLLM-as-a-Judge, Prometheus-Vision과 DINOv2, MAE는 초록과 주요 결과 수준에서 확인했다. 그 밖의 논문은 구조, 학습(training), 표를 읽고 본문에 옮겼다.)

## 부록: 읽기 안내

이 부록은 장의 맨 앞에 있던 읽기 안내(태그 설명, 슬라이드와 절의 대응, 학습 목표 등)를 내용 그대로 옮겨 모은 것이다. 본문을 읽는 데 꼭 필요하지 않으므로 필요할 때 찾아본다.

### 이 장의 성격과 독자 가정

> 이 장은 Week 11 강의 슬라이드(`멀티모달및비디오 09 vlm.pdf`, 38쪽)를 뼈대로 하고, 슬라이드가 이름만 적어 둔 모델들의 **원 논문**을 직접 읽어 살을 붙인 교재다. 슬라이드는 키워드와 그림 위주로 매우 성글기 때문에, 설명의 대부분은 필자가 논문에서 확인한 구조, 텐서 모양, 학습(training) 단계, 수치로 채웠다. 강의 녹음(CLOVA 자동 전사)은 보조 자료이며, 교수가 강조한 지점을 `🎓 강의 메모`라는 짧은 인용 상자로만 옮긴다. 기술적 주장은 전사만을 근거로 삼지 않는다.
>
> 이 장은 **기초 다지기**(신경망, 토큰, attention, 이미지 패치, 대조 학습(contrastive learning), connector)로 시작해서 본문 1-8절로 넘어간다. 기계학습(machine learning)을 처음 접하는 독자가 위에서 아래로 읽으면 본문의 모든 설계 선택(왜 CLIP을 쓰는가, 왜 connector가 필요한가, 왜 어떤 부분은 얼리는가)을 기초에서 배운 개념만으로 따라갈 수 있게 구성했다.

### 출처 태그

문장마다 정보가 어디에서 왔는지 표시한다. 공부할 때는 (슬라이드)와 (논문)을 먼저 믿고, (일)과 (추정)은 이해를 돕는 보충으로 읽으면 된다. 태그는 문단 끝에 드물게 붙인다.

| 태그 | 뜻 |
|---|---|
| (슬라이드) | 슬라이드에 적힌 글자 |
| (슬라이드 이미지) | 슬라이드의 그림, 표, 수식을 눈으로 읽은 것 |
| (논문) | 슬라이드가 인용한 원 논문(arXiv)에서 이번에 확인한 내용 |
| (강의) | 교수가 실제로 한 말(전사 기반, 짧게 바꿔 쓴 것) |
| (일) | 필자가 직접 만든 토이 계산, 직접 그린 도식, 일반 지식 |
| (추정) | 근거가 약한 해석. 틀릴 수 있다 |
| 확인 불가 | 슬라이드, 논문, 전사 어디에서도 확정하지 못한 것 |

(일)로 표시한 모든 토이 예제의 숫자는 Python으로 직접 계산해서 옮겼다. 손으로 따라 해 보고 같은 값이 나오는지 확인해 보기를 권한다.

### 어떻게 읽을 것인가

- **처음 배우는 독자**: 기초 다지기를 순서대로 읽는다. 기초 1-2는 "컴퓨터가 학습한다는 것"과 "글자가 숫자가 되는 과정"이고, 기초 3-6은 이 장의 주인공인 VLM에 필요한 부품(attention, 이미지 토큰, CLIP, connector)이다. 각 기초 절 끝의 `스스로 점검`을 풀고 넘어가자.
- **이미 transformer와 LLM을 아는 독자**: 기초 다지기를 건너뛰고 1절부터 읽어도 된다. 본문에서 모르는 개념이 나오면 해당 기초 절로 돌아오면 된다. 본문은 기초에서 정의한 용어를 쓸 때마다 핵심 한 문장을 다시 적어 준다.
- **수식이 두려운 독자**: 모든 수식은 말로 먼저 풀고, 그 다음 기호를 하나씩 설명하고, 마지막에 2-4개의 숫자로 계산한다. 수식은 LaTeX가 아닌 일반 글자로 쓴다.

### VLM이란 무엇인가: 한 문단 답

**VLM(Vision-Language Model, 비전-언어 모델(vision-language model))** 은 이미지나 영상을 입력으로 받고 **글로 답하는** 모델이다. "이 사진에서 사람이 무엇을 하고 있어?" 같은 질문에 문장으로 대답한다. 구조는 사람에 빗대면 쉽다. **눈**은 비전 인코더(vision encoder)로, 픽셀을 받아 "무엇이 어디에 있는가"를 담은 숫자 덩어리(특징 벡터)로 바꾼다. **뇌**는 LLM(대형 언어 모델(language model))으로, 이미 방대한 글을 읽어서 말을 잇고 추론하는 능력을 갖고 있다. 그런데 눈이 내놓는 숫자와 뇌가 읽는 숫자는 "언어"가 다르다. 그래서 둘 사이에 **통역기**(connector 또는 projector)를 둔다. 통역기는 눈의 출력을 뇌가 읽을 수 있는 형식의 **시각 토큰(visual token)**으로 바꾼다. 뇌는 시각 토큰과 질문 글 토큰을 한 줄로 이어서 읽고, 다음 글자를 하나씩 이어 붙이며 답한다. 이 장의 모든 모델(Flamingo, BLIP-2, LLaVA, Qwen2-VL 등)은 이 눈-통역기-뇌 구조를 조금씩 바꾼 것이다. 모델 사이의 차이는 세 가지다. 통역기가 토큰을 몇 개 내놓는가, 그것을 뇌의 어디에 꽂는가, 세 부품 중 무엇을 학습시키고 무엇을 고정하는가다(일, 슬라이드 p14가 같은 구조를 보여 준다).

### 이 장의 지도

![roadmap: 이미지가 글 답으로 바뀌는 길과 이 장의 절 배치](figures/10_diag_a_roadmap.png)

*그림: VLM 한 장 지도 (일: 직접 그린 도식). 가운데 줄이 데이터가 흐르는 길이고, 위의 노란 상자는 그 부품을 이해하는 데 필요한 기초 절, 아래의 파란 상자는 그 부품을 본문 어느 절이 다루는지 보여 준다.*

그림을 왼쪽부터 읽는다. 이미지가 숫자로 바뀌어 답이 되기까지의 길이다. 먼저 **이미지/영상**(H x W x 3 숫자, 즉 높이 x 너비 x RGB)이 **비전 인코더(vision encoder)**에 들어간다. 비전 인코더는 보통 ViT(기초 4)이고, CLIP이나 SigLIP(기초 5)처럼 대조 학습(contrastive learning)으로 미리 학습한 것을 가져다 쓴다. 출력은 패치 N개의 특징 벡터, 즉 N x Dv 행렬(Dv는 비전 쪽 차원)이다. 다음으로 **connector**(기초 6, 3절)가 이것을 LLM의 은닉 차원 d에 맞춘 N' x d의 시각 토큰(visual token)으로 바꾼다. 한편 **질문 글**은 토크나이저와 임베딩(embedding) 표(기초 2)를 거쳐 L x d 행렬이 된다. 이 두 행렬을 이어 붙인 한 줄이 **LLM**(Transformer 디코더, 기초 3)에 들어가고, LLM은 다음 토큰 확률을 계산해(기초 2) 답을 한 토큰씩 만든다. 이 전체를 학습시키는 방법(4절)은 기초 1의 파라미터(parameter), 손실(loss), 경사 하강법, freeze 개념 위에서 설명한다. 영상(5절)은 같은 구조에 입력 이미지가 수십~수백 장으로 늘어난 경우이며, 토큰 수가 폭발하는 것이 문제다. 6절은 모델이 글뿐 아니라 이미지도 **만들어 내게** 하는 확장이다.

### 슬라이드와 절의 대응

| 슬라이드 | 내용 | 이 장의 절 |
|---|---|---|
| p1 | 표지 | (싣지 않음) |
| p2, p4-p7 | 오늘의 위치, VLM의 세 역할(condition encoder, data engine, evaluator), 다음 주 예고 | 1절 |
| p3 | 목차 | (싣지 않음) |
| p8-p12 | Contrastive representation: CLIP, zero-shot, SigLIP, 둘의 한계 | 2절 (배경은 기초 5) |
| p13-p20 | 비전을 LLM에 연결: 공통 템플릿, Flamingo, BLIP-2, LLaVA, 해상도와 토큰 수, 비교표 | 3절 (배경은 기초 3, 4, 6) |
| p21-p25 | 학습(training) 레시피: 3단계, 데이터, 환각(hallucination)과 선호 학습, 단계별 freeze/train 표 | 4절 (배경은 기초 1) |
| p26-p31 | 비디오 VLM: 토큰 폭발, 프레임 샘플링, 시공간 토큰 압축, 시간 위치 인코딩, 긴 영상 | 5절 |
| p32-p35 | 이해와 생성의 통합: Chameleon, Transfusion, Janus, BAGEL | 6절 |
| p36-p38 | 평가, 요약, 다음 주(VLA) 예고 | 7절 |
| (슬라이드 없음) | 설계 선택 비교와 "어떻게 고르나 / 무엇이 깨지나" | 8절 |

p1(표지)과 p3(목차)는 내용이 없는 쪽이라 그림으로 싣지 않는다. 나머지 36쪽(p2, p4-p38)은 본문 각 절에서 설명 바로 앞에 한 번씩 싣는다. 기초 다지기에는 대응하는 슬라이드가 없다. 슬라이드는 CLIP, ViT, attention이 "이미 안다"는 전제로 시작하기 때문이다. 이 간극을 메우는 것이 기초 다지기의 목적이다(일).

### 학습(training) 목표

이 장을 마치면 다음을 설명할 수 있어야 한다.

1. **(기초 1-2)** 신경망의 파라미터(parameter), 손실(loss), 경사 하강법, 역전파, freeze/train의 뜻을 작은 숫자 예제로 직접 계산해 보일 수 있고, 글이 토큰, id, 임베딩(embedding) 행렬, 다음 토큰 확률로 바뀌는 길을 모양(shape)과 함께 설명할 수 있다.
2. **(기초 3)** attention(Q, K, V), causal mask, 위치 정보(RoPE), 자기회귀 생성을 작은 예로 계산하고, 시각 토큰(visual token)이 글 토큰 앞에 놓이면 어떤 마스크 효과가 생기는지 말할 수 있다.
3. **(기초 4)** 이미지가 패치, 토큰 격자가 되는 과정과 토큰 수 공식 (H/P) x (W/P)를 쓸 수 있고, 해상도를 두 배로 올리면 토큰과 attention 비용이 얼마나 늘어나는지 계산할 수 있다.
4. **(기초 5, 2절)** CLIP의 대칭 InfoNCE 손실(loss)을 N x N 유사도 행렬 위에서 계산하고, SigLIP이 softmax를 pairwise sigmoid로 바꾼 것이 무엇을 바꾸는지, 그리고 CLIP/SigLIP의 한계 네 가지가 왜 "LLM이 시각 토큰(visual token)을 읽는" 설계로 이어지는지 설명할 수 있다.
5. **(기초 6, 3절)** VLM 공통 템플릿(vision encoder, connector, LLM)과 세 가지 설계 선택(토큰 수, 주입 위치, freeze 대상)으로 Flamingo, BLIP-2, LLaVA, Qwen2-VL을 구분할 수 있다.
6. **(3절)** Perceiver Resampler와 Q-Former가 "고정 개수의 learned query가 cross-attention으로 시각 특징(visual features)을 요약한다"는 같은 원리임을 텐서 모양으로 보일 수 있다.
7. **(4절)** 3단계 학습(정렬, 지시 튜닝, 선호 학습(training))에서 단계마다 무엇이 얼고 무엇이 학습되는지, 왜 작은 connector를 먼저 맞추는지 설명할 수 있다.
8. **(5절)** 이미지/비디오의 토큰 수를 직접 계산하고, 비디오 토큰을 줄이는 두 축(프레임 수, 프레임당 토큰)과 대표 기법, 그리고 M-RoPE와 절대 시간 정렬이 1차원 RoPE의 어떤 문제를 푸는지 설명할 수 있다.
9. **(6절)** Chameleon, Transfusion, Janus, BAGEL이 "이해와 생성을 한 모델로" 만들기 위해 각각 무엇을 통일하고 무엇을 분리했는지 비교표로 말할 수 있다.
10. **(1, 7, 8절)** VLM의 세 가지 역할(조건 인코더, 데이터 엔진, 평가자)과 평가 시 주의점(contamination, judge bias, text-only shortcut)을 말하고, 주어진 과제에 어떤 설계를 고를지, 그 설계가 어디서 깨지는지 논할 수 있다.
