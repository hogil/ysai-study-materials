# 13. Memory: 월드 모델이 "지나온 곳"을 기억하게 하는 법 (명시적 메모리, 암묵적 메모리, 그리고 둘을 섞은 MosaicMem)

## 이 장의 목표와 읽는 법

### 한 문장으로 먼저

비디오를 만들어 주는 AI(비디오 생성 모델)로 가상의 세계를 돌아다니게 하면, 모델은 **방금 본 것만 기억하고 조금 전에 지나온 곳은 잊어버린다.** 복도를 걷다가 문이 하나 있었는데, 돌아서 다시 와 보니 문이 없어져 있는 식이다. 이 장은 그 문제를 푸는 **메모리(memory)** 의 두 계통, 곧 **명시적(explicit) 메모리**(장면을 3D 점이나 3D 조각으로 따로 저장해 두는 방식)와 **암묵적(implicit) 메모리**(과거 프레임이나 네트워크의 중간 특징을 저장해 두고 attention으로 꺼내 쓰는 방식)를 처음부터 설명한 뒤, 둘의 장점만 섞은 논문 **MosaicMem**(Hybrid Spatial Memory for Controllable Video World Models, arXiv 2603.17117)을 블록 단위로 읽는다. 이 장은 14주 수업의 **마지막 강의**이므로, 앞선 장(09~12장)과 이어지는 개념도 함께 정리한다. (슬라이드, 논문)

### 이 장은 무엇이고 무엇이 아닌가

- 이 장은 **강의 녹취가 아니라 교재**다. 뼈대는 (a) 강의 슬라이드 31쪽 PDF(`멀티모달 12 Memory.pdf`)와 (b) 슬라이드가 인용한 논문들이다. 슬라이드 그림을 보여 준 바로 아래에서 상자, 화살표, 식, 표를 하나씩 풀어 쓴다. 녹취는 `> 🎓 강의 메모:` 상자의 짧은 곁다리로만 쓴다.
- **중요한 범위 확인.** 이 주 슬라이드가 다루는 "메모리"는 **비디오 세계 모델(video world model)이 장면의 공간 정보를 장기간 기억하는 문제**다. 요약하면 슬라이드는 월드 모델의 두 요건(물리와 메모리) -> 명시적 대 암묵적 메모리 -> MosaicMem -> 결과 순서다. LLM 에이전트의 장기 기억(대화 요약, 벡터 DB, MemGPT, Mem0 등)이나 test-time training형 신경 메모리(Titans)는 **슬라이드에 나오지 않는다.** 그래도 마지막 강의라 시험에 연결될 수 있는 이웃 개념이므로 `기초 다지기`와 `9절`에서 **일반 지식(일)** 으로 짧게 정리하고, 원 논문을 이번에 읽지 않은 것은 그렇게 표시한다.
- 이 장은 **ML을 처음 배우는 독자**도 읽도록 썼다. 그래서 본론에 들어가기 전에 `## 기초 다지기`에서 문맥 창과 attention 비용, KV 캐시, 임베딩 검색, 비디오 모델의 latent와 DiT, 카메라 기하(내부/외부 파라미터, 깊이, 투영), 3D 표현(점 구름, 복셀, 3D 가우시안), RoPE를 작은 숫자 예와 함께 설명한다.
- 비디오 생성, VLM, VLA, RL의 자세한 내용은 앞 장에서 다뤘다. 이 장은 **장 이름으로만 연결**하고 복사하지 않는다. (09장 오디오-비디오, 10장 VLM, 11장 VLA, 12장 RL Token)
- 슬라이드에 없는 세부(식의 각 기호, 학습 설정, 정확한 수치, 실험 표)는 원 논문 *MosaicMem* (arXiv 2603.17117) 전문을 읽고 보충했으며 (논문) 태그를 붙인다. 슬라이드가 이름만 언급한 논문(PRoPE, Context-as-Memory, WorldMem, GEN3C, LiveWorld, Latent Spatial Memory 등)은 해당 부분을 읽었고, 읽은 범위는 `확인 불가` 목록과 변경 기록에 적어 둔다.

### 학습 목표

이 장을 마치면 다음을 설명하고 손으로 계산할 수 있어야 한다.

1. 문맥 창, attention 비용(n^2), KV 캐시, 임베딩 검색의 뜻과, 왜 "그냥 과거를 전부 넣는" 방식이 안 되는지.
2. 사람의 기억 분류(작업 기억, 일화/의미/절차 기억)와 세계 모델 메모리의 대응.
3. **명시적 메모리**의 정의(2D -> 3D 들어 올리기(lift), 3D 캐시, 광학 기반 렌더로 읽기)와 장점 둘, 단점 하나, 대표 논문(GEN3C, Uni3C, I2VControl-camera, LiveWorld, Latent Spatial Memory).
4. **암묵적 메모리**의 정의(world state를 latent에 저장, posed frame을 feed-back, attention으로 retrieval)와 장점, 단점 둘(카메라 오차와 drift, 중복으로 인한 속도 저하), 대표 논문(Context-as-Memory, WorldPack, WorldPlay, RTFM, WorldMem).
5. **MosaicMem**이 무엇을 explicit처럼, 무엇을 implicit처럼 하는지(표현은 explicit, conditioning과 retrieval은 implicit), 그리고 "패치"가 왜 중간 단위인지.
6. **Warp**(WarpLatent, WarpRoPE)와 식 (u', v') = Pi(K_j T_j T_i^{-1} K_i^{-1} (u, v, D))를 손으로 풀고, 두 방식의 차이와 장단점.
7. **PRoPE**(Projective Positional Encoding)의 식과 블록 대각 구조, **Temporal Unfold**(한 latent 토큰에 카메라 4개)의 세 선택지.
8. 표 1의 수치(Camera Control, Visual Quality, Consistency Score, Dynamic)를 읽고, 명시적/암묵적/MosaicMem 비교와 ablation에서 무엇이 입증되고 무엇이 입증되지 않는지.
9. 메모리 설계의 공통 질문(무엇을 저장하나, 어떻게 쓰나, 읽나, 갱신하나, 잊나)으로 모든 방법을 한 표에 정리.

### 출처 태그

문장 끝에 정보의 출처를 짧게 붙인다. 공부할 때는 (슬라이드)와 (논문)을 가장 믿고, (일)과 (추정)은 이해를 돕는 필자의 보충으로 읽는다.

| 태그 | 뜻 |
|---|---|
| (슬라이드) | 슬라이드에 적힌 글 |
| (슬라이드 이미지) | 슬라이드나 그 안에 붙은 논문 그림, 표, 식을 읽은 것 |
| (논문) | MosaicMem 논문(arXiv 2603.17117)과 그 밖에 이번에 읽은 인용 논문의 내용 |
| (강의) | 교수가 한 말(녹취에서 확인된 것만, 녹취는 기계 전사본이라 오류가 있을 수 있음) |
| (일) | 필자가 직접 계산한 토이 예, 직접 그린 도식, 일반 지식 |
| (추정) | 근거가 약한 필자의 해석. 틀릴 수 있다 |
| 확인 불가 | 슬라이드, 녹취, 논문 어디에서도 확정할 수 없는 것 |

### 자료의 한계와 녹취 처리

- 강의 녹취는 `week14_lecture_transcript_v2.md`(49분 20초, 자동 전사 v2)다. 녹음은 **수업 도중(문장 중간)에서 시작**한다. 기계 전사라 용어가 많이 깨진다(예: "인플리셋" = implicit, "컨텍스트"의 오인식, "레플린테이션" = representation, "스페리션 메모리" = spatial memory, "코스노스3" = Cosmos 3). 이 장은 **슬라이드와 논문으로 확인되는 내용만 기술적 주장에 쓰고**, 녹취는 교수가 어떤 부분을 강조했는지 보여 주는 용도로만 쓴다. 시험·퀴즈 범위에 관한 발언은 `## 시험·퀴즈 관련 강의 언급`에서 따로 다룬다.
- 슬라이드에서 제외한 쪽: **p1(표지)** 하나뿐이다. 이번 슬라이드에는 "끝" 쪽이 따로 없고 p31 "Conclusion"이 마지막이다. 나머지 p2-p31은 모두 해당 절에 그림으로 싣는다. 슬라이드가 쪽 번호 대신 상단에 표시한 4단 진행 표시줄은 `World Model -> Explicit VS Implicit -> MosaicMem -> Result`다. 이 장의 1~8절이 그 순서를 따른다.
- 이 장의 pNN은 PDF 쪽 순서(1~31)이며 슬라이드 오른쪽 아래에 적힌 번호와 같다.

### 슬라이드와 이 장의 절

| 슬라이드 | 내용 | 이 장의 절 |
|---|---|---|
| (사전) | 문맥 창, KV 캐시, 임베딩 검색, 비디오 모델/카메라 기하/3D 표현/RoPE | 기초 다지기 |
| p2-p6 | World Model: 현실을 흉내 내는 생성 모델, 두 요건(물리, 메모리), Out-of-Sight is not Out-of-Mind, 오늘의 주제 | 1절 |
| p7-p8 | 메모리 벤 다이어그램(explicit, implicit, MosaicMem) | 2절 |
| p9-p12 | Explicit memory: 정의, 장단점, Latent Spatial Memory, LiveWorld | 3절 |
| p13-p14 | Implicit memory: 정의, 장단점, 관련 논문 | 4절 |
| p15-p19 | MosaicMem: 구성(Configuration), Representation(패치) | 5절 |
| p20-p23 | MosaicMem: Conditioning(WarpLatent, WarpRoPE), Retrieval(attention) | 6절 |
| p24-p26 | camera conditioning: PRoPE와 Temporal Unfold | 7절 |
| p27-p31 | 결과(vs Explicit, vs Implicit), Ablation, Conclusion | 8절 |
| (종합) | 관련 논문 해설, 메모리 생애 비교, 이웃 개념(LLM 메모리), 한계 | 9절 |
| (끝) | 한 장 요약, 시험 대비 총정리, 용어집, 더 읽을 거리 | 마지막 절들 |

### 이 판의 약속 (이미지와 설명)

이 장에서는 모든 그림(슬라이드 원본, 슬라이드 안 그림을 그대로 뽑아낸 것, 확대 크롭, 논문 그림, 직접 그린 도식) **바로 아래**에 그 그림만을 설명하는 글을 붙인다. 슬라이드 그림은 `figures/13_pNN.png`, 슬라이드에 붙어 있던 래스터 그림을 PDF에서 손실 없이 뽑은 것은 `13_pNN_img_K.png`, 슬라이드 확대는 `13_pNN_crop_*.png`, 논문 그림은 `13_paper_*.png`, 직접 그린 도식은 `13_diag_*.png`다. (일: 직접 그린 도식)에는 그 표시를 붙였다.
