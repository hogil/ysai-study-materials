## 10. 결과: 정량 비교, 정성 비교, ablation (슬라이드 28-32)

### 10.1 정량 비교 표 (슬라이드 28)

![p28 Quantitative comparison: 논문 Table 1 (VBench). 모델, 파라미터, 해상도, 처리량(FPS), 지연(s), Total/Quality/Semantic 점수](figures/07_p28.png)

**슬라이드 읽기.** 제목 "Quantitative comparison"(정량 비교), 오른쪽 위에 "[VBench]"라는 표시. 표는 논문 Table 1이다: "Comparison with relevant baselines. We compare Self Forcing with representative open-source video generation models of similar parameter sizes and resolutions." 열: `Model`, `#Params`, `Resolution`, `Throughput (FPS) ↑`, `Latency (s) ↓`, 그리고 `Evaluation scores ↑` 아래의 `Total Score`, `Quality Score`, `Semantic Score`. 행은 세 묶음이다. 아래 값은 모두 슬라이드 이미지에서 읽었고 논문 원문 표와 대조해 일치함을 확인했다. (슬라이드 이미지, 논문)

| 분류 | 모델 | Params | 해상도 | Throughput(FPS) | Latency(s) | Total | Quality | Semantic |
|---|---|---|---|---|---|---|---|---|
| Diffusion | LTX-Video | 1.9B | 768x512 | 8.98 | 13.5 | 80.00 | 82.30 | 70.79 |
| Diffusion | Wan2.1 | 1.3B | 832x480 | 0.78 | 103 | 84.26 | **85.30** | 80.09 |
| Chunk-wise AR | SkyReels-V2 | 1.3B | 960x540 | 0.49 | 112 | 82.67 | 84.70 | 74.53 |
| Chunk-wise AR | MAGI-1 | 4.5B | 832x480 | 0.19 | 282 | 79.18 | 82.04 | 67.74 |
| Chunk-wise AR | CausVid* | 1.3B | 832x480 | **17.0** | 0.69 | 81.20 | 84.05 | 69.80 |
| (ours) | **Self Forcing chunk-wise** | 1.3B | 832x480 | **17.0** | 0.69 | **84.31** | 85.07 | **81.28** |
| Autoregressive† | NOVA | 0.6B | 768x480 | 0.88 | 4.1 | 80.12 | 80.39 | 79.05 |
| Autoregressive† | Pyramid Flow | 2B | 640x384 | 6.7 | 2.5 | 81.72 | 84.74 | 69.62 |
| (ours) | **Self Forcing frame-wise** | 1.3B | 832x480 | 8.9 | **0.45** | 84.26 | 85.25 | 80.30 |

각주: `*` CausVid는 같은 base 모델(Wan-1.3B)을 쓰는 **공식 구현**과 비교했다. `†` "The distinction of AR/non-AR applies to the temporal dimension."(AR/비AR의 구분은 시간 차원에 대한 것이다). 굵은 글씨는 열별 최고값이다(슬라이드 이미지, 단 17.0은 CausVid와 Self Forcing chunk-wise 둘 다 굵게 표시).

![p28 표 원본 래스터(고해상도)](figures/07_raw_p28_table1.png)

**표를 읽는 법(열 하나씩).** 식당에 비유하면 `Throughput`은 시간당 나가는 접시 수이고, `Latency`는 주문하고 첫 접시가 나올 때까지의 시간이다. `Throughput`: 초당 만드는 프레임 수. 클수록 좋다. `Latency`: 요청 후 **첫 화면**까지의 시간. 작을수록 좋다(기초 6). `Total/Quality/Semantic`: **VBench**(비디오 생성 평가 벤치마크)의 점수다. Quality는 프레임 품질과 시간적 일관성(예: 깜빡임, 움직임 부드러움, 미적 품질), Semantic은 프롬프트와의 일치(예: 물체, 행동, 색, 공간 관계)를 재는 묶음이다. **Total은 두 점수의 가중 평균**이다. 말로 하면 Quality를 4, Semantic을 1의 비율로 섞은 평균이다. 표의 숫자로 확인하면 Total = (4 x Quality + Semantic) / 5이다(예: Self Forcing chunk-wise는 (4 x 85.07 + 81.28) / 5 = 84.31, Wan2.1은 (4 x 85.30 + 80.09) / 5 = 84.26, LTX는 (4 x 82.30 + 70.79) / 5 = 80.00). (일: 표의 숫자로 직접 확인한 값이며 VBench의 가중치로 알려진 0.8:0.2와 일치한다)

**한 줄씩 이해하기.**

- (1) **Wan2.1**은 통 생성(DiT) base다. 화질 점수(Quality 85.30)는 표에서 가장 높지만 **처리량 0.78 FPS, 지연 103초**로 스트리밍과는 거리가 멀다.
- (2) **LTX-Video**는 효율을 내세우는 디퓨전 모델이라 처리량(8.98)이 높은 편이지만 Total 80.00으로 점수가 낮다.
- (3) **SkyReels-V2, MAGI-1**은 chunk-wise AR이지만 처리량이 0.49와 0.19, 지연이 112와 282초로 **전혀 실시간이 아니다**(양방향 attention을 쓰는 Diffusion-Forcing 계열이라 논문의 (a)에 해당한다. 논문 3.4절).
- (4) **CausVid**는 17.0 FPS, 0.69초로 빠르지만 Total 81.20으로 Wan2.1보다 낮다.
- (5) **NOVA, Pyramid Flow**는 시간 방향 AR이지만 Total이 80.12와 81.72이다.
- (6) **Self Forcing**은 chunk-wise에서 **17.0 FPS, 0.69초, Total 84.31**이고 frame-wise에서 **8.9 FPS, 0.45초, Total 84.26**이다.

**계산으로 확인(일).** Wan2.1 대비 Self Forcing chunk-wise의 처리량은 17.0 / 0.78 = 약 21.8배, 지연은 103 / 0.69 = 약 149배 줄었다. frame-wise는 103 / 0.45 = 약 229배다. chunk-wise와 frame-wise의 지연 비는 0.69 / 0.45 = 약 1.53배, 처리량 비는 17.0 / 8.9 = 약 1.91배다.

**이 표의 '요점': 속도와 화질을 한 줄에서 함께 본다.** 두 가지 비교를 하면 요점이 나온다. 첫째, 속도를 맞춘 비교다. Self Forcing은 CausVid와 **속도가 똑같으면서**(17.0 FPS, 0.69초) Total이 81.20에서 84.31로 **+3.11** 높다. 즉 Self Forcing의 기여는 **속도 향상이 아니라 같은 속도에서의 화질 향상**이다. 둘째, 화질을 맞춘 비교다. Wan2.1과 Total이 84.26 대 84.31로 같은 수준이면서 지연이 약 150배 낮다. 이 두 비교를 합치면 "DiT의 화질, AR의 스트리밍"이라는 슬라이드 7-8의 목표가 이 벤치마크에서 달성되었다는 논문의 주장이 된다. (논문 4절, 필자 정리)

**교수의 해석(강의).** 교수는 chunk-wise가 처리량(17 FPS)이 frame-wise(8.9)의 약 2배라고 짚으며, 3프레임씩 만드니 3배가 나와야 하는 것 아니냐는 질문에 "그 이외에 여러 다른 요인들이 더 있다"고만 답했다. 숫자로는 17.0 / 8.9 = 1.9배다. 지연은 반대로 chunk-wise가 더 길다(0.69 대 0.45): "한 청크를 만드는 데 드는 시간은 3프레임을 한 번에 만들어야 해서 더 오래 걸리지만 스루풋이 더 좋으니까 이렇게 한다"고 설명했다. 교수의 가상 예: 같은 시간에 frame-wise가 5번, chunk-wise가 4번 돌 수 있다면 5프레임 대 4 x 3 = 12프레임이다. (강의, 실제 표와 다른 가상 예시)

![논문 Table 1을 처리량-지연 평면에 다시 그린 산점도(원 크기 = VBench Total)](figures/07_diag_speed_scatter.png)

**(일: 직접 그린 도식)** 같은 숫자를 속도 평면에 그렸다. 가로 축은 처리량(오른쪽일수록 빠름), 세로 축은 지연(위쪽일수록 짧음; 축을 뒤집었다), 둘 다 로그 눈금이다. 원 크기는 VBench Total이다. **위 오른쪽 구석이 '빠르고 이른' 영역**이다. CausVid와 Self Forcing(chunk-wise)은 같은 자리(17.0 FPS, 0.69초)에서 겹치고 원의 크기만 다르다. Self Forcing(frame-wise)은 약간 아래(지연 0.45초)로 더 위에 있다. 반대로 Wan2.1, SkyReels-V2, MAGI-1은 아래 왼쪽 구석(느리고 늦음)에 있고, 그중 Wan2.1만이 큰 원(높은 점수)이다. 이 그림이 보여 주는 것: **느린 쪽의 높은 점수와 빠른 쪽의 낮은 점수라는 상충 관계**를 Self Forcing이 위쪽 오른쪽 구석의 큰 원으로 깨뜨렸다는 논문의 주장이다.

**이 비교의 한계와 주의.** (1) 해상도와 파라미터가 완전히 같지 않다(SkyReels 960x540, NOVA 0.6B, MAGI-1 4.5B 등). (2) 처리량과 지연은 **단일 H100 GPU**에서 측정한 값이다(논문 4절). (3) VBench Total은 하나의 벤치마크 점수일 뿐이며, 사람의 선호는 별도 연구가 필요하다(아래 그림). (4) CausVid는 **공식 구현**을 쓴 것이어서 같은 틀에서 재현한 `DF + DMD`(10.4절)와 다를 수 있다. (논문)

![논문 Fig. 4: 사용자 선호 조사. Ours(chunk-wise)가 CausVid 66.1%, Wan2.1 62.7%, SkyReels-V2 57.9%, MAGI-1 54.2%로 선호됨](figures/07_paper_sf_fig4.png)

**논문 그림 읽기 (Fig. 4, 논문 그림).** 막대 네 개, 각각 `Ours`(파랑)와 상대(회색)의 선호율이고 점선은 50%다. 위에서 아래로: CausVid 상대 **66.1%** 대 33.9%, Wan2.1 상대 **62.7%** 대 37.3%, SkyReels-V2 상대 **57.9%** 대 42.1%, MAGI-1 상대 **54.2%** 대 45.8%다. 모든 막대에서 Ours가 50%를 넘는다. 실험 방식(논문 부록 E): 같은 프롬프트의 두 비디오를 나란히 보여 주고 품질과 프롬프트 일치를 함께 고려해 더 나은 것을 고르게 했다. **MovieGenBench의 1,003개 프롬프트를 모두** 쓰고 프롬프트마다 한 사람이 평가했다. 놀라운 점은 base인 **Wan2.1보다도** 62.7%가 Ours를 골랐다는 것이다. 다만 개별 비교의 신뢰구간이나 평가자 수 등은 이 장에서 확인하지 못했다. (논문, 확인 불가)

![논문 Fig. 8: 16개 VBench 차원별 점수의 레이더 차트(부록 C)](figures/07_paper_sf_fig8.png)

**논문 그림 읽기 (Fig. 8, 부록 C).** 16개 VBench 지표를 방사형으로 놓았다. 지표 이름은 시계 방향으로 subject consistency, overall consistency, temporal style, appearance style, scene, spatial relationship, color, human action, multiple objects, object class, imaging quality, aesthetic quality, dynamic degree, motion smoothness, temporal flickering, background consistency이고, 일곱 색의 선이 Self Forcing(chunk-wise, 주황), Self Forcing(frame-wise, 남색), SkyReels-V2, MAGI-1, CausVid, Wan-1.3B, LTX이다. 논문의 서술: Self Forcing은 **scene, object class, multiple objects, human action 같은 의미 정렬 차원에서 대체로 높고**, aesthetic quality와 imaging quality 같은 프레임 품질도 좋다. frame-wise 변형은 **dynamic degree(움직임의 정도)** 가 높지만 **시간적 일관성(background consistency, motion smoothness, temporal flickering)** 은 chunk-wise보다 나쁘다. (논문 부록 C) 이 마지막 문장이 "chunk-wise가 시간적 일관성이 좋다"는 앞 절의 설계 선택 해석을 뒷받침한다. 그림의 가장 바깥쪽 지표들은 모든 모델이 거의 겹쳐 있어 그곳에서는 차이를 읽기 어렵다.

**스스로 점검 (28)**
- Q1. Self Forcing chunk-wise와 frame-wise의 처리량 비율은?
  A1. 17.0 / 8.9 = 약 1.9배. 3배가 아닌 이유는 교수가 "다른 요인들"이라고만 말했다.
- Q2. 지연이 더 낮은 쪽과 이유는?
  A2. frame-wise(0.45초 대 0.69초). chunk는 3프레임을 한 번에 만들어야 첫 결과가 늦다.
- Q3. CausVid와 Self Forcing chunk-wise의 속도와 화질 차이는?
  A3. 속도는 같다(17.0 FPS, 0.69초). Total은 81.20 대 84.31.
- Q4. Total, Quality, Semantic 사이의 관계는?
  A4. 표의 값에서 Total = (4 Quality + Semantic) / 5.

### 10.2 같은 표에서 Self Forcing 줄 강조 (슬라이드 29)

![p29 Quantitative comparison: 슬라이드 28과 같은 표에서 Self Forcing (Ours, chunk-wise) 줄에 빨간 박스](figures/07_p29.png)

**슬라이드 읽기.** 슬라이드 29는 슬라이드 28의 표와 **같은 표**이고, **`Self Forcing (Ours, chunk-wise)` 줄에 빨간 사각형**이 쳐져 있다는 점만 다르다. 새 숫자는 없다. (슬라이드 이미지)

![p29 확대: 빨간 박스로 강조된 Self Forcing chunk-wise 줄과 그 위아래 비교 줄](figures/07_p29_crop_a.png)

**빨간 박스가 가리키는 것.** 확대한 줄을 읽으면: 1.3B, 832x480, **17.0 FPS**, **0.69 s**, Total **84.31**, Quality 85.07, Semantic **81.28**. 이 줄의 굵은 값은 세 개다(17.0, 84.31, 81.28). 즉 이 줄은 **처리량 최고(공동), Total 최고, Semantic 최고**다. 위 줄 CausVid(17.0, 0.69, 81.20, 84.05, 69.80)와 비교하면 속도 열은 같고 점수 열이 모두 높다. 특히 **Semantic 점수는 69.80에서 81.28로 11.48점**이 올랐다. 가장 큰 폭의 향상이 의미 일치에서 나온 점이 흥미롭다. 의미 일치는 긴 시간에 걸쳐 프롬프트의 내용이 유지되어야 높기 때문이다(오차가 쌓여 장면이 변질되면 의미도 어긋난다. 필자 해석, 논문이 직접 이렇게 설명한 것은 아니다).

**왜 같은 표를 두 번 보여 주는가.** 이 강의에서 교수는 표를 한 번 훑으며 읽고 두 번째에서는 "우리 모델 줄"에 시선을 모으게 하려는 것으로 보인다(필자 해석). 학습자에게는 같은 표를 두 번째로 볼 때 **세 가지 질문**을 던지라고 권한다. (1) 이 줄의 모델은 다른 줄보다 무엇이 높은가(점수) 무엇이 같은가(속도)? (2) 이 비교는 같은 조건인가(해상도, 파라미터)? (3) 표에 없는 정보는 무엇인가(사람의 선호, 긴 비디오 품질, 다양한 프롬프트)? 이 질문들은 논문을 읽을 때마다 쓸 수 있는 틀이다. 예컨대 표는 **5초 안팎의 짧은 비디오** 기준이고 슬라이드 16/35가 보여 준 **수십-120초의 장시간 열화**는 이 표에 담기지 않는다. 표만 보고 "긴 비디오도 문제가 없다"고 읽으면 안 된다. (필자 해석)

**표에 없는 세부: 평가의 구체.** 논문 4절에 따르면 VBench 평가는 프롬프트를 Qwen2.5-7B로 다시 쓴 뒤 수행하고(Wan2.1 base의 VBench 결과도 같은 방식), 가능한 한 비교 대상도 프롬프트 재작성을 지원하면 적용해 보고한다. (논문 부록 A) 즉 점수는 **프롬프트 확장이 포함된 설정**의 값이다.

**굵은 글씨를 읽는 법.** 굵은 글씨는 "그 열의 1등"이라는 표시일 뿐이고, 1등은 열마다 다른 모델에서 나온다. 이 표의 1등은 다음과 같다.

- **처리량 최고(17.0)**: CausVid와 Self Forcing(chunk-wise) 공동
- **Total 최고(84.31)**: Self Forcing(chunk-wise)
- **Quality 최고(85.30)**: Wan2.1
- **Semantic 최고(81.28)**: Self Forcing(chunk-wise)
- **지연 최저(0.45)**: Self Forcing(frame-wise)

즉 **모든 열에서 이기는 모델은 없고**, Self Forcing은 다섯 개 굵은 값 중 세 개(Total, Semantic, 지연)를 단독으로 가져갔고, 처리량은 CausVid와 공동 1등이며, Quality는 Wan2.1에 내줬다. 굵은 글씨가 많은 줄이 항상 완승이라고 읽지 말고, **어느 열에서 지는지**를 같이 보는 습관을 들이자. Self Forcing이 지는 열은 Quality(85.30 대 85.07/85.25)와, frame-wise에서의 처리량(8.9 FPS < 17.0 FPS), chunk-wise에서의 지연(0.69초 > 0.45초)이다. 이 약점들이 슬라이드 28의 표에 이미 드러나 있어서 논문의 주장이 '일방적 승리'가 아니라 '트레이드오프를 크게 완화'임을 알 수 있다. (필자 정리)

**한 줄 요약.** 이 표를 보고 말해야 할 문장: "Self Forcing은 CausVid와 같은 속도에서 화질을 올렸고, Wan2.1과 같은 화질에서 지연을 약 150배 줄였다. 다만 Quality 점수는 Wan2.1이 근소하게 높고, 지연과 처리량은 chunk-wise와 frame-wise 중 응용에 맞게 고른다." 

**스스로 점검 (29)**
- Q1. 슬라이드 29의 빨간 박스 줄에서 굵게 표시된 세 값은?
  A1. 17.0(처리량), 84.31(Total), 81.28(Semantic).
- Q2. CausVid 줄 대비 이 줄에서 가장 크게 오른 점수는?
  A2. Semantic: 69.80 -> 81.28 (+11.48).

### 10.3 정성 비교 (슬라이드 30-31)

![p30 Qualitative comparison: Wan2.1 (Basemodel)과 비슷한 visual fidelity. 시장 장면(왼쪽)과 강아지와 다람쥐 공놀이(오른쪽)를 Wan2.1, SkyReels-V2(x150 slow), CausVid, Ours가 t=0, 2.5, 5초에서 생성](figures/07_p30.png)

**슬라이드 읽기.** 제목 "Qualitative comparison"(정성 비교), 부제 "Wan2.1 (Basemodel) 과 비슷한 visual fidelity"(Wan2.1 base 모델과 비슷한 시각적 충실도). 그림은 점선으로 둘로 나뉜다. 왼쪽은 **시장 풍경**(과일 가판대, 천막), 오른쪽은 **초록 잔디밭의 강아지와 다람쥐가 붉은 공을 가지고 노는 장면**이다. 각 반의 열은 `t=0s`, `t=2.5s`, `t=5s`이고 행은 `Wan2.1`, `SkyReels-V2`(이름 아래 빨간 작은 글씨 **`x150 slow`**), `CausVid`, `Ours`다. 아래 캡션(논문 Fig. 5): "Qualitative comparisons. We visualize videos generated by Self Forcing (Ours) against those by Wan2.1, SkyReels-V2, and CausVid at three time steps. All models share the same architecture with 1.3B parameters." (슬라이드 이미지)

![p30 원본 래스터: 시장 장면과 강아지-다람쥐 장면](figures/07_raw_p30_qual_a.png)

**행별로 읽기.** **Wan2.1**(base): 시장과 잔디 장면 모두 5초 동안 안정적이고 선명하다. **SkyReels-V2**: 이 행은 슬라이드 해상도로는 세부를 단정하기 어렵다. 프레임마다 인물과 동물의 구성이 달라 보이는 정도로만 읽는다(필자의 눈 관찰, 확정 아님). **CausVid**: 논문은 시간이 갈수록 **채도가 올라간다**고 서술한다. 슬라이드의 이 행에서도 시장의 색과 잔디, 공의 색이 Wan2.1 행보다 진해 보인다(필자의 눈 관찰). **Ours**: Wan2.1과 비슷한 색감과 구성이 5초까지 유지된다. 논문의 서술: "CausVid는 오차 누적으로 시간이 갈수록 **채도가 증가하는** 문제를 보인다. 우리 방법은 Wan2.1/SkyReels-V2보다 시각적 품질이 약간 낫고, 지연은 **약 150배 빠르다**." (논문 4절) 이 CausVid의 채도 증가는 슬라이드 16의 Model A와 같은 증상이다.

**`x150 slow`의 정체 (이 장이 확정한 것).** 슬라이드의 빨간 `x150 slow`는 **SkyReels-V2 행의 이름 바로 아래**에 있다. 이전 판 교재는 이 라벨을 Wan2.1 103초 / Ours 0.69초 = 149배와 연결했으나 라벨이 SkyReels-V2 행에 붙어 있어서 근거가 없다고 수정했었다. 이번에 **논문의 문장**을 확인했다. "Our approach obtains slightly better visual quality than Wan2.1/SkyReels-V2, while being **around 150x faster in latency**." 즉 `x150`은 **Wan2.1과 SkyReels-V2 둘에 대한 'Ours의 지연이 약 150배 낮다'**는 논문 주장에서 온 것이다. 숫자로는 Wan2.1 103 / 0.69 = 149배, SkyReels-V2 112 / 0.69 = 162배이므로 '약 150배'는 둘 사이의 근사다. 슬라이드가 이 라벨을 SkyReels-V2 행에만 붙인 이유와 교수가 이를 따로 설명했는지는 확인되지 않는다. (논문, 일: 계산, 이전 판의 미해결 항목이 이번에 해소됨)

> 🎓 강의 메모: 교수는 정성 비교를 보며 "이렇게만 보고는 잘 모르겠긴 한데"라고 전제한 뒤, SkyReels나 Pyramid Flow 같은 기존 AR 방법들은 시간이 지나면 열화한다(예: 강아지가 점점 하얗게 되거나 그래픽 같은 느낌)고 짚고, "자기네 것은 괜찮아요"라고 정리했다. 정성 비교는 선택된 장면이므로 정량표와 함께 읽으라는 신중한 태도였다.

![p31 Qualitative comparison (계속): 수달 서핑 장면(왼쪽)과 카멜레온 장면(오른쪽)](figures/07_p31.png)

**슬라이드 31 읽기.** 슬라이드 30과 같은 제목, 같은 부제와 같은 `x150 slow` 라벨, 같은 캡션이지만 **다른 장면**이다. 왼쪽: 구명조끼를 입은 수달이 서핑보드 위에 서 있는 해변 장면(슬라이드 16, 35의 수달과 같은 계열의 프롬프트). 오른쪽: 초록과 파랑 비늘의 **카멜레온(도마뱀)이 혀를 내미는** 근접 장면. 열은 t=0s, 2.5s, 5s로 보이고(눈금 라벨은 이 슬라이드의 그림 위에는 보이지 않음), 행은 Wan2.1, SkyReels-V2, CausVid, Ours다. 이 슬라이드는 논문 Fig. 5의 **나머지 절반**을 보여 준다. (슬라이드 이미지)

![p31 원본 래스터: 수달 서핑과 카멜레온](figures/07_raw_p31_qual_b.png)

**행별 관찰.** 수달 장면에서 Wan2.1과 Ours는 수달과 서핑보드의 구도가 세 시점에서 비슷하게 유지되어 보이고, SkyReels-V2 행은 수달이 작고 어두워 보이며, CausVid 행은 색이 더 선명해 보인다. 카멜레온 장면에서도 CausVid는 색이 강하고 Ours는 Wan2.1과 비슷한 색감이다(모두 필자의 눈 관찰이며 확정이 아니다). 모든 모델이 **같은 아키텍처와 1.3B 파라미터**라는 캡션은 비교의 공정성을 주장하는 문장이다(단 SkyReels-V2의 해상도 등 설정은 표에서 보듯 다르다). (슬라이드 이미지, 논문)

**시간 축과 프레임 번호의 대응 (일, 계산).** 세 열이 영상의 어디를 보여 주는지 먼저 정리하자. 이 비디오들은 16 FPS이므로 `t=2.5s`는 약 40번째, `t=5s`는 약 80번째 프레임이다(5초 x 16 = 80프레임, 잠재 프레임으로는 약 21장). 즉 세 열은 **비디오의 시작, 중간, 끝**을 각각 보여 준다. 정성 비교에서 AR 모델이 흔들리는지를 보려면 첫 열과 마지막 열을 비교하면 된다. 첫 열은 모든 모델이 거의 동일한 시작(프롬프트에서 만든 첫 장면)이라 비슷하고, 마지막 열에서 차이가 벌어지면 그것이 **누적된 오차**다. 이 슬라이드의 그림은 5초 구간이므로, 슬라이드 35의 120초 비교와는 **스케일이 24배** 다르다(120 / 5 = 24). 5초에서는 CausVid의 증상이 '색이 진해지는' 정도지만, 120초에서는 형체가 바뀔 정도로 커진다. 이것이 두 슬라이드를 함께 읽을 때 얻는 교훈이다. (필자 해석)

**그림 자료의 한계를 정직하게 적어 두기.** 슬라이드 30-31의 그림은 논문 Fig. 5를 둘로 나눠 싣고 해상도가 낮아(슬라이드에 들어 있는 원본 이미지가 가로 약 2,000픽셀을 한 슬라이드 폭에 줄여 넣은 형태) 행마다의 작은 결함은 눈으로 단정하기 어렵다. 이 장이 위에서 쓴 행별 관찰도 큰 색감과 구도 수준에 한정했고, 작은 결함은 논문이 서술한 내용(CausVid의 채도 증가)만 근거로 삼았다. 더 정확히 비교하려면 논문의 프로젝트 사이트에서 **영상**을 직접 보아야 한다(이 장은 접속하지 않았다). 정지 이미지 몇 장으로 시간적 일관성과 움직임의 자연스러움을 판단하는 것은 구조적으로 한계가 있다는 점이 정성 비교의 가장 큰 약점이다. (필자 해석)

**정성 비교를 읽을 때의 주의.** (1) 그림은 **연구자가 고른** 장면이다. 실패 사례를 숨길 수 있으므로 정량표(VBench), 사용자 조사(Fig. 4)와 함께 읽는다. (2) 5초(t=0-5s)는 **학습 길이 안**이다. 슬라이드 16/35의 120초 같은 장시간 열화는 여기서 드러나지 않는다. (3) 프레임 한 장씩 보는 비교로는 시간적 일관성(깜빡임, 움직임)을 판단하기 어렵다. 이런 이유로 교수도 "이렇게만 보고는 잘 모르겠다"고 말했다. (강의, 필자 정리)

**스스로 점검 (30-31)**
- Q1. 슬라이드 30의 `x150 slow`의 근거는?
  A1. 논문 4절의 "Wan2.1/SkyReels-V2보다 지연이 약 150배 빠르다"는 문장이다. 103/0.69 = 149, 112/0.69 = 162.
- Q2. CausVid가 정성 비교에서 보이는 전형적 증상은?
  A2. 시간이 갈수록 채도가 증가한다(오차 누적의 한 모습).
- Q3. 정성 비교만으로 결론을 내리면 안 되는 이유는?
  A3. 선택된 장면이고, 짧은 구간이며, 시간적 일관성을 프레임 몇 장으로 판단하기 어렵다.

### 10.4 Ablation: 무엇이 효과를 냈는가 (슬라이드 32)

![p32 Ablation study (논문 Table 2): Chunk-wise AR(왼쪽)과 Frame-wise AR(오른쪽). "-> Self-forcing + DMD loss 가 제일 좋다." DF + DMD 줄에 빨간 박스](figures/07_p32.png)

**슬라이드 읽기.** 제목 "Ablation study". 맨 위 손글씨: "-> Self-forcing + DMD loss 가 제일 좋다." 논문 Table 2가 두 표로 나란히 놓인다. 왼쪽 `Chunk-wise AR`, 오른쪽 `Frame-wise AR`. 각 표에 `Total / Quality / Semantic Score` 열이 있고 두 묶음의 행이 있다: `Many (50x2)-step models`(많은 단계: Diffusion Forcing, Teacher Forcing)와 `Few (4)-step models`(적은 단계: DF + DMD, TF + DMD, Self Forcing (Ours, DMD), (Ours, SiD), (Ours, GAN)). **`DF + DMD` 줄 전체에 빨간 사각형**이 두 표에 걸쳐 쳐져 있다. 캡션: "We conduct controlled ablation studies comparing different training paradigms and distribution matching objectives under our training setup across chunk-wise (left) and frame-wise (right) AR models. Self Forcing works well with all different distribution matching objectives and consistently outperforms alternative training approaches." (슬라이드 이미지, 논문)

![p32 원본 래스터(고해상도)](figures/07_raw_p32_ablation.png)

**표의 값 (슬라이드 이미지와 논문 원문 대조).**

| 설정 | chunk-wise Total | Quality | Semantic | frame-wise Total | Quality | Semantic |
|---|---|---|---|---|---|---|
| (Many 50x2-step) Diffusion Forcing | 82.95 | 83.66 | 80.09 | 77.24 | 79.72 | 67.33 |
| (Many 50x2-step) Teacher Forcing | 83.58 | 84.34 | 80.52 | 80.34 | 81.34 | 76.34 |
| (Few 4-step) DF + DMD | 82.76 | 83.49 | 79.85 | 80.56 | 81.02 | 78.71 |
| (Few 4-step) TF + DMD | 82.32 | 82.73 | 80.67 | 78.12 | 79.62 | 72.11 |
| **Self Forcing (DMD)** | **84.31** | 85.07 | **81.28** | **84.26** | **85.25** | **80.30** |
| Self Forcing (SiD) | 84.07 | **85.52** | 78.24 | 83.54 | 84.71 | 78.86 |
| Self Forcing (GAN) | 83.88 | 85.06 | 79.16 | 83.27 | 84.57 | 78.08 |

**표를 읽는 요령: 무엇을 무엇과 비교해야 하나.** 요리에서 소금과 불 세기를 동시에 바꾸면 어느 쪽 때문에 맛이 달라졌는지 알 수 없다. 한 번에 하나만 바꿔야 한다. 이 표가 그런 **통제 비교**다. 바뀌는 것은 두 가지뿐이다: (1) **학습 방식**(DF, TF, Self Forcing), (2) **분포 매칭 목적함수**(DMD, SiD, GAN)와 단계 수. 읽는 길은 세 가지다.

**길 1: 같은 DMD 안에서 학습 방식만 바꾸기.** 묻는 것은 "loss가 같을 때 학습 방식만으로 얼마나 달라지나"다. `DF + DMD`, `TF + DMD`, `Self Forcing (DMD)`만 비교한다. chunk-wise에서 Total은 82.76, 82.32, **84.31**; frame-wise에서 80.56, 78.12, **84.26**이다. 즉 **loss와 단계 수를 고정하면 조건을 정답에서 자기 출력으로 바꾼 것만으로** chunk-wise +1.55(DF+DMD 대비), +1.99(TF+DMD 대비), frame-wise +3.70, +6.14가 오른다. 이것이 Self Forcing의 핵심 아이디어(조건 = 자기 출력)의 순수 효과다. 앞의 `DF + DMD`가 바로 **CausVid의 재현**이라는 점에서 이 비교는 8.4절의 주장("CausVid는 엉뚱한 분포를 맞춘다")을 실험으로 점검한 것이다. (논문 4절)

**길 2: 같은 Self Forcing 안에서 목적함수만 바꾸기.** 묻는 것은 "loss를 바꿔도 이득이 남나"다. DMD, SiD, GAN. chunk-wise 84.31, 84.07, 83.88; frame-wise 84.26, 83.54, 83.27. 셋 모두 `DF + DMD`와 `TF + DMD`보다 높다. 그러므로 **이득이 DMD 때문만은 아니다**(SiD나 GAN으로도 이긴다). 다만 DMD가 약간 최고다. 슬라이드 손글씨 "Self-forcing + DMD loss가 제일 좋다"가 이 점이다. (논문, 슬라이드)

**길 3: chunk-wise에서 frame-wise로 갈 때의 낙폭.** 묻는 것은 "프레임을 하나씩 만들면 얼마나 나빠지나"다. AR 전개 횟수가 3배(프레임이 3배 더 자주 자기 출력을 이어 쓴다) 늘어난다. 이어 쓰는 횟수가 많을수록 작은 오차가 쌓일 기회도 늘어난다. 낙폭은 DF(many-step) 82.95 -> 77.24 (-5.71), TF(many-step) 83.58 -> 80.34 (-3.24), DF + DMD 82.76 -> 80.56 (-2.20), TF + DMD 82.32 -> 78.12 (-4.20)이다. 반면 Self Forcing은 DMD 84.31 -> 84.26 (**-0.05**), SiD -0.53, GAN -0.61로 **거의 변하지 않는다**. 논문의 해석: "기준선들은 AR 전개 단계가 늘어나는 것에 따른 오차 누적 때문에 chunk-wise에서 frame-wise로 갈 때 눈에 띄는 품질 하락을 보이고, 보통 점점 과포화되거나 과선명해지는 모습으로 나타난다. Self Forcing은 두 설정에서 일관된 성능을 유지해 exposure bias를 다루는 효과를 보여 준다." (논문 4절) **이것이 이 장 전체의 핵심 증거**다. exposure bias를 직접 다룬 방법만이 AR 단계가 늘어나도 무너지지 않는다는 것이다.

![논문 Table 2의 VBench Total을 막대로 다시 그린 도식(세로축 75에서 시작)](figures/07_diag_ablation_bars.png)

**(일: 직접 그린 도식)** 위 표의 Total 열을 막대로 그렸다(파랑 = chunk-wise, 주황 = frame-wise). 세로축이 **75에서 시작**하므로 막대 길이의 비율이 아니라 **차이**만 읽어야 한다. 왼쪽 네 쌍(DF, TF, DF+DMD, TF+DMD)에서는 주황(frame-wise)이 파랑(chunk-wise)보다 모두 눈에 띄게 **낮다**. 특히 DF(many-step)의 frame-wise(77.24)가 가장 낮다. 오른쪽 세 쌍(Self Forcing의 DMD, SiD, GAN)에서는 두 막대가 **거의 같은 높이**다. 이 막대의 모양이 "정답 조건 기반의 방법은 AR 단계 수에 민감하고, 자기 출력 조건 기반의 방법은 둔감하다"는 요약이다.

**주의: DMD를 쓴다고 항상 좋아지지는 않는다.** 예컨대 frame-wise에서 `TF + DMD`(78.12)는 `TF (many-step)`(80.34)보다 **낮다**. 즉 증류 loss를 붙인 것 자체가 만능은 아니고, 입력 분포가 어긋나면 오히려 나빠질 수 있다(필자 해석). 또 `DF + DMD`의 frame-wise(80.56)가 `DF (many-step)`(77.24)보다 높은 것은 증류의 이득이 있다는 것을 보인다. 두 사례를 함께 보면 **'학습 방식이 맞아야 증류가 도움이 된다'**고 읽을 수 있다. 교수는 이 슬라이드에서 "여기가 제일 좋다"는 결론만 짚었고 세부 비교는 하지 않았다. (강의)

**자주 헷갈리는 점**

| 헷갈림 | 정리 |
|---|---|
| `Many (50x2)-step`의 `50x2`는? | 50단계에 CFG(조건/무조건 두 번 호출)로 모델 호출이 2배라는 표기로 보인다(추정). 논문 본문이 풀어쓰지 않아 확인 불가. |
| 빨간 박스가 `DF + DMD`에 있는 이유는? | 이 줄이 CausVid를 같은 틀에서 재현한 것이라서 Self Forcing의 직접 비교 대상이기 때문이다(논문 4절). 교수가 이 박스의 의미를 따로 설명했는지는 확인되지 않는다. |
| Self Forcing이 Quality에서 항상 최고인가? | 아니다. chunk-wise에서 Quality 최고는 SiD(85.52)이고 Semantic 최고는 DMD(81.28)다. Total 기준으로 DMD가 최고다. |
| Wan2.1(통 생성)보다 정말 좋은가? | Total은 비슷(84.26 대 84.31), Quality는 Wan2.1이 약간 높음(85.30), Semantic과 사용자 선호는 Self Forcing이 높다. "비슷하거나 약간 낫다"가 정확하다. |

**스스로 점검 (32)**
- Q1. frame-wise에서 가장 높은 행은?
  A1. Self Forcing (DMD), Total 84.26.
- Q2. 같은 DMD loss에서 DF, TF, SF의 chunk-wise Total은?
  A2. 82.76, 82.32, 84.31.
- Q3. chunk-wise -> frame-wise 낙폭이 거의 없는 방법과 그 의미는?
  A3. Self Forcing(DMD -0.05 등). AR 단계가 늘어도 오차 누적에 강하다는 뜻이다.
- Q4. `DF + DMD`는 무엇을 재현한 것인가?
  A4. CausVid를 Self Forcing 구현 틀 안에서 재현한 것이다(논문 4절).
- Q5. `TF + DMD`(frame-wise 78.12)가 `TF`(80.34)보다 낮은 것이 시사하는 바는?
  A5. 증류 loss가 만능이 아니라 학습 입력 분포가 맞아야 도움이 된다는 점(필자 해석).
