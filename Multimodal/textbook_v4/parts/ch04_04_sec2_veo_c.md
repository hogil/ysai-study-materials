### 2.5 Reasoning과 Chain-of-Frames: 프레임이 풀이 과정이다 (p.12)

![p12 Reasoning (Chain-of-Frames; CoF): CoT 도식과 미로 pass@k 그래프](figures/04_p12.png)

**슬라이드가 보여 주는 것.** 제목은 "Reasoning (Chain-of-Frames; CoF)"이다. 위의 불릿 셋: "LLM의 Chain-of-Thought(CoT)처럼 / **비디오 모델은 프레임을 순차적으로 생성(CoF)하며 시공간적 추론을 수행**(파란 강조) / 특히 reasoning task에서 image model보다 좋다." 왼쪽 아래 그림은 **CoT 논문의 그림**(Wei et al., 2022)이고, 오른쪽 그림은 **미로 풀이**(논문 Fig. 7)다. 두 그림이 서로 다른 논문에서 와서 한 슬라이드에 놓여 있으므로 따로 읽어야 한다.

#### 왼쪽: Chain-of-Thought가 무엇인가

![p12 확대 왼쪽: 표준 프롬프팅과 Chain-of-Thought 프롬프팅의 비교(LLM의 예)](figures/04_p12_crop_a.png)

**쉬운 정의.** **Chain-of-Thought(CoT)**는 LLM에게 답만 쓰지 말고 **풀이 과정을 단계별로 글로 쓰게** 하면 정확도가 오르는 기법이다. 사람이 암산을 할 때 중간 결과를 머릿속에 적어 두는 것과 같다. 이 확대 그림을 정확히 읽자(슬라이드 원본 오독을 피하려고 칸별로 적는다).

1. **왼쪽 열 "Standard Prompting"**, 위 칸(Model Input, 파랑): 예시 문제 "Roger has 5 tennis balls. He buys 2 more cans of tennis balls. Each can has 3 tennis balls. How many tennis balls does he have now?" 그리고 그 예시의 답 "A: The answer is 11." 다음에 **실제로 풀어야 할 질문**: "The cafeteria had 23 apples. If they used 20 to make lunch and bought 6 more, how many apples do they have?" 아래 칸(Model Output, 초록): "A: The answer is 27." 옆에 빨간 X. **틀린 답**이다.
2. **오른쪽 열 "Chain-of-Thought Prompting"**, 위 칸: 같은 질문이지만 예시의 답에 풀이가 들어 있다(하이라이트): "Roger started with 5 balls. 2 cans of 3 tennis balls each is 6 tennis balls. 5 + 6 = 11. The answer is 11." 같은 실제 질문. 아래 칸: "The cafeteria had 23 apples originally. They used 20 to make lunch. So they had 23 - 20 = 3. They bought 6 more apples, so they have 3 + 6 = 9. The answer is 9." 옆에 초록 체크. **맞은 답**이다.

**두 문제를 섞지 말자.** "5 + 6 = 11"은 **예시 풀이(Roger의 테니스공)**의 일부이고, 모델이 실제로 푸는 것은 **사과 문제(23 - 20 + 6 = 9)**다. 27(오답)과 9(정답)은 둘 다 **사과 문제에 대한 모델의 출력**이다. CoT는 "예시 풀이처럼 단계를 쓰면" 사과 문제를 한 번에 찍어 틀리던 것(27)을 단계로 풀어 맞히게(9) 한다. (슬라이드 설명 중 이 둘을 섞어 쓰기 쉬워 정오표를 부록에 적었다.)

**왜 단계를 쓰면 더 잘 푸는가(일).** 26+35를 머릿속에서 한 번에 답만 말하라면 틀리기 쉽지만, 한 자리씩 적어 가며 더하면 맞힌다. LLM도 같다. LLM은 한 번에 한 토큰씩 출력하며, 그 토큰이 **다음 토큰의 입력**이 된다. 풀이를 한 줄씩 쓰면 앞 단계의 결과가 다음 단계의 입력으로 직접 들어가 "큰 문제를 작은 문제로 쪼개서 순차적으로 푸는" 효과가 난다. 이것이 1절에서 말한 "입력과 출력이 같은 형식(텍스트)"의 이점이다. 발표자도 26+35를 푸는 예로 "6+5=11이고 1을 올리고, 2+3+1=6이므로 61"처럼 순차적으로 생각한다고 설명했다(검산: 26+35 = 61. 녹취에는 "101 해서 10 위에 올리고" 같은 오인식이 있다).

> 🎓 강의 메모: 발표자는 LLM은 입력도 텍스트, 출력도 텍스트라 하나의 문제를 잘게 쪼개 하나의 답을 그다음 문제의 입력으로 쓰는 연속된 생각을 할 수 있지만, 이미지 모델에서는 이것이 안 되고, 비디오 모델은 프레임을 순차적으로 생성하면서 비슷하게 시공간적 추론을 할 수 있을 것이라고 저자들이 생각했다고 설명했다.

#### 오른쪽: 미로 실험 (논문 Fig. 7)

![p12 확대 오른쪽: 네 종류 미로(5x5, 7x7, 9x9, irregular)와 pass@k 그래프](figures/04_p12_crop_b.png)

위 확대는 슬라이드에 들어 있는 축소본이라 숫자 라벨이 작게 보인다. 슬라이드 속 그림은 논문 Fig. 7을 줄여 붙인 것이므로 아래에 원본 해상도 그림을 놓고 그것으로 숫자를 읽는다. 슬라이드의 네 그래프(5x5, 7x7, 9x9, Irregular)는 가로축이 시도 횟수 k, 세로축이 pass@k이고 각 곡선 끝의 숫자가 k=10의 값이다. 눈여겨볼 곳은 분홍색(Veo 3) 곡선이 irregular 패널에서만 다른 모든 곡선(0 근처)보다 위에 있다는 점이다. 눈금 함정도 있다. y축 눈금이 패널마다 달라서(5x5는 0~90, 7x7은 0~70, 9x9는 0~25, irregular는 0~80 정도) 9x9 패널에서 Veo 3의 12가 Nano Banana의 22보다 낮은 것처럼 작은 차이는 눈에 덜 띈다. 그래서 곡선 모양만 보지 말고 끝점의 숫자 라벨로 비교해야 한다.

![논문 Fig. 7(원본 해상도): 미로 풀기 pass@k. 숫자 라벨은 k=10의 값](figures/04_paper_veo_fig7_maze.png)

**미로 설정을 먼저 이해하자.** 빨간 공을 길을 따라 굴려 초록 출구에 넣는 영상을 만들게 하는 실험이다. 위쪽 네 그림이 그 미로다. **흰 길, 검은 벽, 빨간 원(시작), 초록 원(목표)**. 크기가 5x5, 7x7, 9x9 격자 미로와 손으로 그린 **불규칙(irregular)** 미로다. 비디오 모델의 프롬프트는 "[...] The red circle slides smoothly along the white path, stopping perfectly on the green circle [...]"이고 전체 프롬프트에는 "빨간 원은 검은 영역으로 지나가지 않는다", "카메라는 정적인 탑뷰" 등이 있다(논문 B.5). **성공 판정**: 영상을 프레임 단위로 분석해 빨간 원의 경로를 추출하고 **벽 통과, 경계 침범, 목표 위치 변경 같은 불법 이동이 없이** 목표에 도달해야 한다. 데이터는 rectangular 미로는 크기별 50개(maze-dataset 라이브러리로 생성), irregular는 손으로 그린 10개를 뒤집고 돌려 40개를 만들었다(논문 B.5).

![미로 풀이를 프레임 열로 보기(장난감 미로)](figures/04_diag_cof_maze.png)

**(일: 직접 그린 장난감 예)** 위 그림은 **chain-of-frames**를 가장 단순한 5x5 미로로 만든 것이다. 가로로 다섯 프레임이 시간순이고 빨간 원이 길(흰색)을 따라 한 칸씩 이동하며 마지막 프레임에서 목표(초록 원 자리)에 도착한다. 이 **프레임 열 전체가 곧 풀이 과정**이고, 벽을 통과하는 순간 "불법 이동"으로 실패 처리된다. 이와 비교되는 방식이 있다. Nano Banana는 **한 장의 이미지**에 경로 전체를 파란 선으로 한 번에 그린다. Gemini 2.5 Pro는 **좌표 리스트**([(r1,c1), ...])를 글로 낸다. 그래서 논문은 "시각 과제를 시각 매체에서 한 단계씩 푸는 것의 이점"을 말한다(논문 4.5절의 결론).

**그래프를 읽자.** 아래 네 그래프는 미로 크기별로 x축이 k(1~10), y축이 Pass@k(%)다. 범례 다섯 가지는 **Veo 3, Veo 2, Nano Banana(이미지 편집 모델), Gemini 2.5 Pro I2T(미로를 이미지로 입력), Gemini 2.5 Pro T2T(미로를 ASCII 텍스트로 입력)**다. 곡선 끝(k=10)의 숫자 라벨을 논문 그림에서 읽으면 다음과 같다.

| 미로 | Veo 3 | Veo 2 | Nano Banana | Gemini I2T | Gemini T2T |
|---|---|---|---|---|---|
| 5x5 | 78 | 14 | 74 | 16 | 92 |
| 7x7 | 38 | 2 | 40 | 8 | 72 |
| 9x9 | 12 | 2 | 22 | 0 | 8 |
| irregular | **75** | 0 | **0** | 0 근처 | 표시 없음 |

(5x5, 7x7의 Gemini I2T는 점선, T2T는 점-선 혼합 곡선이다. 9x9에서 I2T는 0, T2T는 8로 읽힌다. 곡선 모양과 본문 서술("T2T는 작은 미로에서 Veo 3보다 높지만 9x9에서는 뒤진다")이 이 읽기와 일치한다. 과거 판본에서 이 칸을 "곡선 안 보임"으로 처리했던 것을 논문 그림 원본으로 정정했다. irregular에서 Gemini의 입력 방식은 그림에서 구분되지 않아 확인 불가로 둔다.)

![미로 pass@10을 막대로 다시 그림(논문 Fig. 7의 숫자 라벨)](figures/04_diag_maze_results.png)

**(일: 직접 그린 도식, 수치는 논문 Fig. 7)** 위 막대그래프는 표를 시각화한 것이다. 한눈에 보이는 것: ① **Veo 2는 거의 못 푼다**(14, 2, 2, 0). 논문은 "초기 생성부터 불법 이동이 많다"고 설명한다. ② **Veo 3는 5x5에서 78**로 크게 올랐다(Veo 2 대비 5.6배, 78/14). ③ 정사각 격자에서는 **Nano Banana가 Veo 3와 비슷하거나 더 높다**(5x5: 74 대 78, 7x7: 40 대 38, 9x9: 22 대 12). ④ **Gemini 2.5 Pro는 ASCII 텍스트(T2T)로 주면 작은 미로(5x5 92, 7x7 72)에서 Veo 3를 크게 앞선다**. 그러나 같은 미로를 이미지(I2T)로 주면 낮다. ⑤ **irregular 미로에서는 Veo 3(75)만 풀고 Nano Banana는 0**이다.

**정직한 해석.** 결론부터 말하면 슬라이드의 문구 "특히 reasoning task에서 image model보다 좋다"는 위 표와 맞지 않는 곳이 있다. 정사각 격자 미로에서는 이미지 모델(Nano Banana)이 비디오 모델과 비슷하거나 더 높다. 비디오 모델이 **확실히** 앞서는 곳은 irregular 미로(75 대 0)다. 논문 본문도 이렇게 정리한다. "Nano Banana가 직사각 미로에서는 Veo 3와 같거나 낫지만 **불규칙 미로는 아예 풀지 못한다**", "Gemini 2.5 Pro는 ASCII 입력으로 작은 미로에서 Veo 3를 앞서지만 9x9에서는 뒤지고, 이미지 입력으로는 대체로 고전한다". 저자들의 결론은 "**시각 과제를 시각 매체에서 한 단계씩 푸는 이점**"이다(논문 4.5절). 왜 irregular에서만 크게 앞서는지는 논문이 설명하지 않는다(확인 불가). 필자의 추정은 두 가지다. 불규칙 경로는 격자 좌표로 나눠 한 번에 그리기 어렵고 연속적으로 움직이며 푸는 쪽이 유리할 수 있다. 또는 Nano Banana가 불규칙 미로를 입력으로 받는 방식이 학습 분포 밖일 수 있다(추정).

> 🎓 강의 메모: 발표자는 미로 찾기를 이미지 모델 기반(나노 바나나, 제미나이 2.5)과 비디오 모델 기반으로 비교해 보면 "확실히 비디오 모델에서 시공간적 추론이 요구되는 문제를 더 잘 풀 수 있다"고 소개했고, 프레임을 순차 생성하는 것이 reasoning task에 도움이 될 것이라는 점을 보여 준다고 정리했다. 위 정직한 해석은 이 요약을 수치로 한정한 것이다.

#### 논문의 다른 추론 실험: 시각 대칭과 시각 유추 (슬라이드에 없음)

![논문 Fig. 8: 시각 대칭 완성. 모양(shapes)과 무작위 패턴(random patterns)에서 best/last frame pass@k](figures/04_paper_veo_fig8_symmetry.png)

**(논문 그림, 출처: arXiv 2509.20328, Fig. 8)** 이 과제는 거울에 비친 모습을 그리는 일과 같다. 격자의 왼쪽 절반 패턴을 중앙 세로축에 대해 **반사해 오른쪽을 채우는 것**이다. 모든 칸이 올바르게 칠해져야 성공이다(shapes는 하트, 글자 같은 모양, random은 무작위 색칠). 곡선 끝 숫자를 읽으면 shapes에서 Veo 3 best 88, last 44이고 random에서 Veo 3 best 100, last 72다. Nano Banana는 shapes 37(best, last), random 28이고 Veo 2는 shapes best 20, 나머지 0이다. **프롬프트 민감도**는 논문 부록 C의 Table 2에서 정리된다. 같은 의도의 10개 프롬프트 중 pass@1이 shape에서 **8~48%**, random에서 **4~68%**로 달랐다. 가장 좋은 것은 "Instantly reflect this pattern along the central, vertical axis while keeping the existing colored pattern without modification."이고 가장 나쁜 것(8%)은 "A timelapse of a professional pixel artist drawing a symmetrical pattern..." 같은 서술형이다. 모호하고 영상적인 서술일수록 Veo가 "그럴듯한 영상"을 만드는 쪽으로 흘러 과제 정확도가 떨어진 것으로 읽힌다(추정).

![논문 Fig. 9: 시각 유추 완성(KiVA). Color, Resize, Reflect, Rotate별 pass@1](figures/04_paper_veo_fig9_analogy.png)

**(논문 그림, 출처: arXiv 2509.20328, Fig. 9)** A:B = C:? 형태의 2x2 격자에서 빠진 칸을 채우는 과제다. A에서 B로 바뀐 규칙을 C에도 적용하라는 유추 문제다. 변환 네 종류별 pass@1(%)을 읽으면 Veo 3는 Color 95, Resize 67, Reflect 29, Rotate 19이고 Veo 2는 68, 40, 23, 22다. 점선 chance는 33이다. 논문은 "Veo 3는 color와 resize는 맞히지만 **reflect와 rotate에서는 두 모델 모두 chance(0.33) 아래**로 내려가 체계적 편향을 시사한다"고 쓴다(논문 4.7절). **읽는 요령**: ① 점선 아래의 막대는 "아무 것도 모르는 것"보다도 못하다. 이는 모델이 무작위가 아니라 **일관되게 틀린 방향의 변환**을 한다는 증거다. ② 추론 능력은 "있다/없다"가 아니라 변환의 종류마다 다르다. Color 과제는 색 규칙을 한 칸에 적용하면 되고 Reflect/Rotate는 도형을 뒤집거나 돌리는 기하 변환이 필요한데 후자에서 약하다는 것은 논문 1이 말하는 '추론 능력은 변환의 종류에 따라 다르다'의 구체적 예다. 그림은 왼쪽 두 그림(원본과 Veo 3의 완성 결과)을 먼저 보고 오른쪽 막대를 읽으면 된다.

![Veo 3 대 Veo 2 대 Nano Banana의 정량 결과를 한 장에 모은 막대그래프(논문 4절의 숫자 라벨)](figures/04_diag_veo_quant.png)

**(일: 직접 그린 도식, 수치는 논문 Fig. 3, 4, 8, 9)** 위 그래프는 논문 4절의 일곱 과제 중 지각(엣지, 분할), 추론(대칭, 유추)의 숫자 라벨을 한 장에 모은 것이다. 한 가지 일관된 패턴이 있다. **Veo 2 -> Veo 3의 도약**이다. 엣지 0.57 -> 0.77, 대칭 shapes 20 -> 88, random 0 -> 100(best frame). 논문은 이를 "모델이 새 세대로 갈 때 **큰 폭으로 일관되게** 향상되므로 비디오 모델은 빠르게 범용 비전 모델로 가고 있다"고 해석한다. 또 하나는 **best 대 last의 간극**(대칭 shapes 88 대 44)이다. 비판적으로 읽으면 이 도약은 **두 모델의 학습 데이터, 크기, 프롬프트 rewriter 변경이 섞인 것**이어서 "비디오 모델이 추론을 배웠다"는 직접 증거로 쓰기에는 한계가 있다(추정).

**Pass@k가 k에 따라 계속 오르는 것의 해석.** pass@10은 열 번 풀게 해서 한 번이라도 맞으면 통과시키는 시험과 같다. 논문 5절은 "pass@10이 pass@1보다 **일관되게** 높고 plateau가 보이지 않으므로 추론 시간 확장(inference-time scaling)과 자동 검증기를 쓴 post-training으로 성능을 올릴 수 있을 것"이라고 말한다. 이 말은 "pass@10 = 모델의 실제 성능"이 아니라 "**좋은 답이 생성 분포 안에 있다**"는 뜻이다. 현실의 사용에서 정답을 알 수 없다면(검증기가 없다면) 10개 중 어느 것이 맞는지 모르므로 이 이득을 얻을 수 없다(일).

**스스로 점검 (2.5)**

1. Q. CoT 그림의 27과 9는 무엇인가? A. 둘 다 **사과 문제**에 대한 모델 출력이다. 27은 표준 프롬프팅의 오답, 9는 CoT 프롬프팅의 정답이다. Roger의 테니스공(답 11)은 예시 풀이다.
2. Q. chain-of-frames는 chain-of-thought와 어떻게 대응하는가? A. CoT는 풀이 과정이 글 토큰으로, CoF는 프레임 순서로 나타난다. 둘 다 한 단계의 결과가 다음 단계의 입력이 된다.
3. Q. 미로에서 비디오 모델이 확실히 앞선 곳은? A. irregular 미로(Veo 3 75, Nano Banana 0). 정사각 격자에서는 이미지 모델이 비슷하거나 더 높다.
4. Q. Gemini 2.5 Pro T2T가 5x5에서 92로 Veo 3(78)보다 높은 의미는? A. 작은 격자 미로는 ASCII 텍스트로 풀면 LLM이 더 잘한다는 것이다. 논문은 "9x9에서는 Veo 3(12)가 T2T(8)를 앞선다"고 강조한다.
5. Q. 시각 유추에서 reflect와 rotate가 chance(0.33) 아래인 의미는? A. 두 모델이 무작위보다 못한, 체계적으로 틀린 변환을 하고 있다는 뜻이다.

> **자주 헷갈리는 점.** "CoF = 비디오 모델이 추론한다"가 아니다. 논문의 표현은 "**early signs of**"(초기 징후)이고 "while not always perfect"라는 단서가 붙는다. 또 Veo 3는 LLM 프롬프트 rewriter를 거치므로 일부 과제의 해답은 LLM이 낸 것일 수 있다(스도쿠 예, 논문 2절). 미로, 대칭, 내비게이션은 독립 LLM이 이미지만 보고는 안정적으로 풀지 못함을 확인해 이 우려를 일부 완화했다.

### 2.6 Veo 3의 능력과 한계 요약 (p.13)

![p13 Veo 3's zero-shot abilities: 62개 과제의 성공률 막대그래프와 능력/한계](figures/04_p13.png)

**슬라이드가 보여 주는 것.** 위쪽에 네 색 띠(Perception 파랑, Modeling 보라, Manipulation 자주, Reasoning 진분홍)와 각 띠의 대표 사진 두 장(앵무새 선화와 분할, 검은 공이 있는 들판과 홀의 반사, 장난감 쥐와 로봇 손, 퍼즐과 미로)이 있고, 그 아래 막대그래프가 **계층별로 높은 순** 정렬되어 있다. 아래 왼쪽: 손으로 "허용" 표시를 하는 이모지와 두 불릿 "**하나의 frozen model로 다양한 tasks 해결 / prompting으로 task specification**". 아래 오른쪽: 모래시계 이모지와 세 불릿 "**어느 프레임을 최종 output으로 사용해야 하는가? / Native mask / depth / coordinate output 못함 / task-specific model 대체할 수 없다.(성능 아래로 향한 엄지)**".

![p13 확대: 계층별 task 막대그래프(x축 라벨 포함)](figures/04_p13_crop_a.png)

**막대그래프 읽는 법.** 세로축 Success rate(0~1), 막대 하나 = 과제 하나. x축의 작은 글씨를 읽을 수 있는 범위에서 정리하면 다음과 같다(일부 판독이 흐리다). **Perception**(11개): Blind deblurring, Blind denoising, Dalmatian illusion, Shape cue-conflict, Rorschach blots, Edge detection, Low-light enhancing, Super-resolution, Conjunctive search, Keypoint localization, Segmentation(맨 오른쪽, 약 0.33). **Modeling**: Rigid bodies, Material optics mirror, Memory, Material optics glass, Colors: additive, Buoyancy stone, Object packing, Colors: subtractive, Soft bodies, Buoyancy bottle cap, Visual Jenga, Air resistance: earth/moon, Parsing into parts, Categorizing objects, Character recognition, Flammability, Character generation. **Manipulation**: Inpainting, Outpainting, Editing with doodles, Manipulation: jar/throw, Novel view synthesis, Background removal, Reposing, Style transfer, Scene composition, Affordance, Professional headshot, Text manipulation, Drawing, Visual instructions, Transfiguration, Colorization(약 0.08), Manipulation: balls. **Reasoning**: Sequence: arrows, squares, circles, Sudoku, Robot navigation, Water puzzle, Sequence: dots, Connecting colors, Spatial reasoning, Tree BFS, Water solving, Graph traversal, Sorting numbers, Tool use, Rule extrapolation. 모든 계층에서 1.0 근처의 막대부터 0에 가까운 막대까지 넓게 퍼진다. 62개 과제 이름은 논문 Fig. 1에 모두 있다.

**왼쪽 두 불릿(가능한 것).** "하나의 frozen model로 다양한 tasks를 해결"과 "prompting으로 task specification"이다. 모델 하나, 가중치 고정, 지시는 글로. 앞서 정리한 NLP식 interface의 일부를 비디오가 달성했다는 주장이다.

**오른쪽 세 불릿(한계)을 자세히 풀자.**

1. **"어느 프레임을 최종 output으로 사용해야 하는가?"** 8초 영상은 한 장의 답안이 아니라 이어진 여러 장면이다. 어느 프레임이 정답인가? 마지막이 항상 최선이 아니고 중간 프레임이 더 좋을 수 있다. 앞에서 본 분할의 best 0.74 대 last 0.56이 그 크기다. 해결책은 두 가지가 보인다. 하나는 영상 속에 **정답 완료를 알리는 시각 표시**를 넣는 것("목표에 도달하면 빨간 점을 빛나게 하라" 같은 프롬프트; 논문 부록 C의 요령), 다른 하나는 GenCeption처럼 **출력 위치를 구조로 고정**하는 것이다(3절).
2. **"Native mask / depth / coordinate output 못함."** 모델은 RGB 영상만 낸다. 정확한 **수치**(마스크 번호, 깊이 값, 좌표)는 바로 읽을 수 없고 그림에서 해석해야 한다. 논문 부록 D는 깊이 추정을 직접 시도한 **실패 사례**를 보인다(아래 그림). "Veo 3는 깊이를 전경/배경의 이진 구분 이상으로 칠하지 못하고 특히 주어진 컬러맵을 쓰는 데 서툴다"(논문 Fig. 62). 표면 법선도 마찬가지로 "정면의 상자에서는 가능성이 보이나 **색이 일관되지 않고** 비탈에서 색을 올바로 보간하지 못한다"(Fig. 63).
3. **"task-specific model을 대체할 수 없다."** 엣지는 Veo 3의 0.77이 SOTA 0.90에 못 미치고 분할은 SAMv2에 못 미친다. 논문 자신도 "여러 과제에서 SOTA 전문 모델보다 낮다"고 인정한다(논문 5절). 대신 두 가지 논거로 장래를 낙관한다. **첫째**, Veo 2에서 Veo 3로 간 향상 폭, **둘째**, pass@10이 pass@1보다 계속 높아 추론 시간 확장의 여지가 있다. 또 GPT-3도 초기에 미세 조정 모델보다 낮았으나 foundation model이 되었다는 역사적 유비를 든다(논문 5절).

![논문 Fig. 62: 단안 깊이 추정 실패 사례. 컬러맵을 따르지 못하고 전경/배경 이진 구분에 머문다](figures/04_paper_veo_fig62_depth_fail.png)

**(논문 그림, 출처: arXiv 2509.20328, 부록 D, Fig. 62)** 왼쪽 두 장은 탁자 위의 나무 도형 사진(입력)과 중간 프레임, 오른쪽은 결과다. 프롬프트는 "이미지가 깊이 지도로 변한다. 어두운 색이 멀고 밝은 색이 가깝다. 사용할 컬러맵은 이미지 오른쪽에 있다"이고, 오른쪽 끝에 컬러맵 막대가 그려져 있다. 결과는 **가까운 부분은 밝고 먼 배경은 거의 흰색으로 평평**한 이진 구분에 가깝다. 정량적 깊이(예: 이 물체는 40 cm, 저 벽은 2 m)로 읽을 수 없다. **읽는 요령**: 실패의 모양은 '시도는 하지만 수치로 읽을 수 있는 규칙을 일관되게 따르지 못함'이다. 깊이는 zero-shot 프롬프트로 안 되므로 **파인튜닝**이 필요하고, 파인튜닝하려면 "출력 위치(어느 프레임?)와 출력 형식(깊이는 어떤 색 규칙?)"을 정해야 한다(3절). 그래서 이 그림은 GenCeption이 왜 필요한지를 보여 주는 동기 그림이다. 3절에서 GenCeption이 같은 깊이 과제를 합성 데이터의 정확한 깊이 라벨로 학습해 해결하는 방식과 나란히 떠올리면 좋다. (일)

![논문 Fig. 63: 단안 표면 법선 추정 실패 사례. 색이 일관되지 않고 경사면에서 보간이 틀림](figures/04_paper_veo_fig63_normal_fail.png)

**(논문 그림, 출처: arXiv 2509.20328, 부록 D, Fig. 63)** 법선 지도는 R, G, B 채널이 표면의 방향을 뜻한다. 오른쪽 구(球) 그림이 방향별 색의 기준이다. 결과 영상에서 **같은 방향을 향한 두 상자의 색이 서로 다르다**(논문이 "두 큐브를 비교하라"고 지적하는 부분). 또 삼각 프리즘의 경사면에서 색이 연속적으로 변해야 하는데 불연속적으로 칠한다. 읽는 요령은 "지시한 색 규칙을 **한 번 따르는 것**과 **전체 영상에서 일관되게 따르는 것**은 다르다"는 점이다. 이 일관성은 구조적으로 보장되지 않으므로 학습이 필요하다.

**이 한계가 GenCeption으로 이어지는 방식(필자 정리).** 한계 1(정해진 출력 지점 없음)은 "t=0, 한 번 통과"로, 한계 2(출력이 RGB뿐, 수치를 못 냄)는 "dense는 RGB 영상 + 학습, sparse는 학습 토큰 + MLP"로, 한계 3(정밀도 부족)은 "합성 데이터로 파인튜닝"으로 하나씩 겨냥한다. 이 세 줄이 3절 전체의 요약이다(아래 3.8의 표에서 다시).

**논문이 정리한 "프롬프트 요령" (부록 C, 참고).** 슬라이드에는 없지만 Veo류를 실제로 쓸 때 도움이 되는 일곱 가지가 있다. ① **모호성 제거**("대칭"보다 "중앙의 세로축에 대해 대칭"). ② **바뀌면 안 되는 것을 명시**("기존의 색 패턴은 수정하지 말 것"). ③ **모션 배출구 제공**: Veo는 항상 무언가 움직이려는 prior가 강해서, 예를 들어 "회전하는 공"을 같이 넣어 두면 나머지 장면이 정적으로 남는다. ④ **모델이 끝을 알리게 함**("목표에 도달하면 빨간 점이 켜진다"). ⑤ **장면/카메라 통제**("static camera, no zoom, no pan, no dolly"). ⑥ **속도 통제**(미로는 단계적으로, 이미지-이미지 과제는 "즉시"). ⑦ **현실감**(추상 도형을 실사 3D 장면으로 바꾸면 더 잘 된다). 이 요령들이 모두 "모델이 **영상**을 만들려 한다"는 성향을 달래는 것임을 알 수 있다.

> 🎓 강의 메모: 발표자는 이 논문에서 얻을 것으로, 하나의 frozen model로 프롬프트만 다양하게 주어 여러 task에 적용할 수 있음을 확인했다는 점을 들었다. 한계로는 정답이 꼭 마지막 프레임이 아닐 수 있어 어느 프레임을 최종 출력으로 정해야 하는지가 어렵다는 것, 마스크, 깊이, 좌표처럼 정확한 수치가 필요한 출력은 어렵다는 것, 성능이 낮아 아직 task-specific 모델을 대체할 수 없다는 것을 들며 "이게 이 논문의 한계였다"고 정리했다.

**스스로 점검 (2.6)**

1. Q. Veo 3 실험의 세 가지 한계를 말하라. A. (1) 어느 프레임이 최종 출력인지 모름, (2) native mask/depth/coordinate를 못 냄, (3) task-specific 모델을 대체할 만큼 성능이 높지 않음.
2. Q. 논문 부록 D에서 깊이와 법선 추정이 실패한 모습은? A. 깊이는 전경/배경의 이진 구분 이상으로 칠하지 못하고 컬러맵을 못 따른다. 법선은 같은 방향의 면이 다른 색으로 칠해지고 경사면 보간이 틀린다.
3. Q. 논문이 낙관하는 두 근거는? A. Veo 2에서 Veo 3로의 큰 향상, pass@10이 pass@1보다 꾸준히 높아 추론 시간 확장 여지가 있다는 것.
4. Q. "모션 배출구(outlet)" 요령이란? A. 장면을 계속 움직이려는 Veo의 prior를 달래려고 회전하는 공 같은 움직이는 물체를 따로 넣어 나머지를 정적으로 유지하는 방법이다.

### 2.7 논문 1의 근거 수준 점검: 이 결과가 무엇을 증명하고 무엇을 증명하지 못하는가

이 소절은 슬라이드에 없는, 필자가 정리한 **비판적 독해**다(일: 필자 해석; 논문 내용에 근거한 부분은 논문 태그).

1. **"zero-shot"의 한계**: 비슷한 문제를 미리 풀어 본 학생이 잘 푼 것을 처음 보는 문제를 푼 실력이라 하기는 어렵다. Veo 3도 비디오 생성으로 사전학습될 때 엣지 검출이나 미로 풀이가 학습 데이터에 암묵적으로 들어 있었을 수 있고, 논문은 이를 직접 배제하지 못한다(학습 데이터가 비공개). 독립 LLM이 이미지만 보고는 풀지 못함을 확인한 것은 "LLM만으로는 안 된다"를 보였을 뿐 "비디오 모델이 일반 능력으로 풀었다"를 증명하지는 않는다.
2. **판정이 저자에 의한 것**: 성공률은 저자들이 판정했다(논문 3절). 정량 4절은 자동 평가(OIS, mIoU, 연결 요소 수, 경로 검증)와 사람 평가를 섞는다.
3. **프롬프트 탐색의 선택 효과**: 논문 부록 C는 "3, 4절의 결과는 신중히 고른 프롬프트로 얻은 최선 추정(best-effort)"이라고 쓴다. 따라서 보고된 수치는 일반 사용자가 얻을 결과보다 높을 수 있다. 반대로 이 정도 프롬프트 민감도는 **능력의 안정성이 낮다**는 증거이기도 하다.
4. **블랙박스 시스템**: 모델 구조, 학습 데이터, rewriter 사양이 공개되지 않아 인과 분석이 불가능하다. 반복 가능성도 API 버전에 의존한다(예: `veo-3.0-generate-preview` ID).
5. **그럼에도 의미 있는 것**: 12번의 성공률이라는 보수적 정의, 세대 간 비교(Veo 2 -> 3), 이미지 모델과 LLM의 대조군(Nano Banana, Gemini 2.5 Pro)을 함께 보였다는 점에서 단순한 데모 모음보다는 한 걸음 더 나아간 비교다.

이 읽기를 한 줄로 줄이면, **논문 1은 "비디오 모델이 프롬프트만으로 놀랄 만큼 다양한 시각 과제의 징후를 보인다"를 설득력 있게 보였지만 "그래서 비전 foundation model이다"를 증명하지는 않는다**는 것이다. 이 틈을 메우려는 것이 3절(파인튜닝 후 SOTA 비교, 사전학습 효과 분석)이다.
