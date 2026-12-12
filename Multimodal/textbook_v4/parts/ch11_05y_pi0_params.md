### 4.13 심화: 파라미터(parameter) 산수로 pi0의 구조를 검산하기 (일)

논문이 준 구성(폭, MLP 차원, 층 수, KV 헤드 수)만으로 "3B + 300M"이 정말 나오는지 계산해 본다. 가게 매출을 품목별로 더해 총액을 맞춰 보는 것과 같다. 층 하나의 행렬 크기를 곱해 모으고, 18층을 곱해 합친다. 가정: Gemma 2B 계열의 표준 구성(헤드 8개, head_dim 256, KV 헤드 1개, 게이트가 있는 FFN이라 행렬 3개)과 층 수 18. 논문 부록 B의 표기 `{width=2048, depth=18, mlp dim=16384, num heads=18, num kv heads=1, head dim=256}` 중 `num heads=18`은 `depth=18`과 혼동된 표기로 보여 헤드 8개로 두었다(확인 불가, 추정).

| 항목 | 계산 | 값 |
|---|---|---|
| VLM 한 층의 attention | $Q$: $2048\times(8\cdot256)$, $K,V$: 각 $2048\times256$, $O$: $(8\cdot256)\times2048$ | 약 9.4M |
| VLM 한 층의 FFN | $3\times2048\times16384$ | 약 100.7M |
| VLM 18층 | $18\times110.1$M | 약 1.98B |
| VLM 단어 임베딩(embedding) | $256000\times2048$ (Gemma 어휘) | 약 0.52B |
| **언어 모델(language model) 합계** | 1.98B + 0.52B | **약 2.51B** |
| SigLIP So400m (27층, 폭 1152, MLP 4304) | $27\times(4\cdot1152^2+2\cdot1152\cdot4304)$ | 약 0.41B |
| **PaliGemma 합계** | 2.51B + 0.41B | **약 2.92B (= "3B")** |
| expert 한 층 | attention $\approx4.7$M + FFN $3\times1024\times4096=12.6$M | 약 17.3M |
| **expert 18층** | $18\times17.3$M | **약 0.31B (= "300M")** |
| **전체** | 2.92B + 0.31B | **약 3.23B (논문 표기 3.3B)** |

이 산수에서 알 수 있는 것: (1) 슬라이드의 "SigLIP 400M"은 계산한 0.41B와 일치하고, (2) 언어 모델(language model)은 약 2.51B로 슬라이드의 "2.6B"보다 0.1B 작아 2.6은 반올림이나 다른 구성(예: 어휘 확장분 포함)에서 온 표기로 보인다(확인 불가). (3) 어쨌든 PaliGemma 3B(2.92B)와 expert 300M(0.31B)의 합은 3.2-3.3B로 논문의 "3.3B"와 맞는다. (4) **FFN이 파라미터(parameter)의 대부분**이다(VLM 층의 91%, expert 층의 73%). 그래서 FFN을 1/4(16384→4096)로 줄인 것이 expert를 작게 만든 가장 큰 요인이다. (5) 임베딩(embedding)은 입력 토큰의 번호로 해당 줄을 찾아보는 표라서 forward 때 계산량은 거의 없고 메모리만 차지한다(추정).

**계산량 감각(일)**: 토큰당 순전파 FLOP을 $2\times$파라미터(parameter)로 보면, prefix 788토큰은 $788\times2\times2.51\times10^9\approx3.96$ TFLOP, expert 10 step은 $10\times51\times2\times0.31\times10^9\approx0.32$ TFLOP이다. 둘이 같은 GPU에서 이 FLOP 비로 걸린다면 prefix가 약 93%($3.96/(3.96+0.32)=0.925$, 4.7절의 2.6B 기준 계산도 93%)를 차지해야 하는데 논문 실측은 prefix 46 ms(이미지 인코더(image encoder) 포함) 대 expert 27 ms다. 실측에서 expert의 비중이 훨씬 큰 이유는 4.7절의 설명대로 작은 일을 10번 반복하는 구조의 고정 비용 때문이다(추정).

