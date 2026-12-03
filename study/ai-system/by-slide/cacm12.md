# cacm12 (10쪽) 논문 핵심 논지 정리

논문: Pedro Domingos, "A Few Useful Things to Know About Machine Learning", Communications of the ACM, 2012년 10월, vol.55 no.10, pp.78-87.

## 이 PDF를 설명한 녹취
- 2주차(2026-09-07) 3교시 29:00-31:52: 읽기자료 안내만 함(논문 본문을 슬라이드로 설명하지 않음).
- 관련 슬라이드: 1_deep_learning_overview_1 p.14-15(논문 소개와 12가지 교훈 목록). 3주차 1교시 16:16-19:06, 19:06-21:19에서 bias/variance, overfitting, "데이터가 더 중요하다"를 논문 내용으로 가볍게 언급.
- 본문 10쪽 자체에 대한 교수님 설명: 강의 미다룸.

## 교수님이 이 논문에 대해 한 말 (2주차 3교시 29:00-31:52)
- e-class에 올려 둔 꽤 오래된 논문. "좋은 ML 모델과 데이터란 무엇인가, ML을 잘 알려면 어떤 생각을 해야 하는가"를 알려 줌. 지금 현업(ChatGPT류 활용, 하드웨어/소프트웨어 개발)에 직접 도움은 적을 수 있지만 연구든 개발이든 어떤 생각으로 해야 하는지 알려 줌.
- 내용은 대부분 이미 아는 것: 오버피팅하지 말 것, 데이터만 많다고 되는 게 아니라 잘 구분/정규화되어 있어야 함, 딥러닝은 피처를 알아서 잡지만 그 전에 무엇이 중요한지 아는 게 중요, 데이터가 많은 것 vs 똑똑한 알고리즘 중 데이터가 더 중요하다는 주장.
- 논문 내용은 간단히 정리되어 있으니 시간 있으면 읽어보라고 권함. 시험 출제 언급은 없음.

## 논문 핵심 논지 요약
- 문제의식: ML 응용을 성공시키는 데 필요한 "folk knowledge(경험칙)"는 교재에 잘 없어서 프로젝트가 길어지거나 결과가 나쁘다. 이 글은 연구자/실무자가 배운 12가지 핵심 교훈(피해야 할 함정, 집중할 문제, 자주 묻는 질문)을 정리. 설명은 분류(classification)를 예로 듦.
- 12가지 교훈(슬라이드 p.15와 동일, 논문 소제목 기준):
  1. Learning = Representation + Evaluation + Optimization: 모든 학습기는 표현(가설 공간), 평가함수, 최적화 방법의 조합.
  2. It's Generalization That Counts: 목표는 학습 데이터 맞추기가 아니라 새 데이터 일반화. 테스트 데이터는 학습에 쓰면 안 되며 교차 검증으로 보완.
  3. Data Alone Is Not Enough: 지식/가정 없이 데이터만으로는 안 됨("no free lunch": 모든 문제에서 최고인 학습기는 없음). 가정을 인코딩한 표현이 필요.
  4. Overfitting Has Many Faces: 오버피팅은 bias와 variance로 분해해 이해. 데이터에 우연히 맞는 것을 학습하는 문제이며 교차 검증, 정규화 등으로 완화.
  5. Intuition Fails In High Dimensions: 차원의 저주. 차원이 커지면 일반화가 어려워지고 저차원 직관이 안 맞음.
  6. Theoretical Guarantees Are Not What They Seem: 이론적 보장(예: 필요한 샘플 수 경계)은 실제 선택의 기준이라기보다 이해를 돕는 용도.
  7. Feature Engineering Is The Key: 좋은 피처가 성공 여부를 가르는 가장 큰 요인. 도메인 지식이 필요하고 반복 과정.
  8. More Data Beats A Clever Algorithm: 데이터를 더 모으는 것이 알고리즘을 정교하게 하는 것보다 효과적인 경우가 많음.
  9. Learn Many Models, Not Just One: 여러 모델의 앙상블(예: Netflix prize 우승팀)이 단일 모델보다 낫다.
  10. Simplicity Does Not Imply Accuracy: Occam's razor 식의 "단순한 모델이 더 정확"은 일반적으로 성립하지 않음.
  11. Representation Does Not Imply Learnable: 어떤 함수를 표현할 수 있다고 학습할 수 있는 것은 아님.
  12. Correlation Does Not Imply Causation: 상관이 인과를 뜻하지 않음.
- 이 수업과의 연결: 일반화, bias/variance, 오버피팅, 데이터 크기의 중요성(DL1 p.16, p.20-22)의 출처 읽기자료. 시험에서 직접 요구되는지는 강의에서 언급되지 않음.

---

## 핵심 개념 (이 PDF)
1. Learning = Representation + Evaluation + Optimization.
2. 중요한 것은 일반화(generalization)이며 테스트 데이터를 학습에 쓰면 안 됨.
3. Data alone is not enough: no free lunch, 가정이 필요.
4. Overfitting과 bias-variance 분해.
5. 차원의 저주.
6. Feature engineering이 성공의 열쇠.
7. 더 많은 데이터가 더 똑똑한 알고리즘을 이기는 경우가 많음.
8. 모델 앙상블(Learn many models).
9. 단순함과 정확도는 별개(Occam's razor 오해).
10. 상관관계 != 인과관계.

## 예상 문제 (정답 포함)
1. Q: Domingos 논문에서 "learning"을 구성하는 세 요소는? A: Representation, Evaluation, Optimization.
2. Q: ML에서 "generalization이 중요하다"는 것은 무슨 뜻이고 테스트 데이터를 어떻게 다뤄야 하나? A: 학습 데이터가 아니라 새 데이터에서 잘 맞는 것이 목표. 테스트 데이터는 학습에 쓰지 않으며 교차 검증 등으로 보완.
3. Q: "More data beats a clever algorithm"의 의미는? A: 단순한 알고리즘이라도 데이터가 훨씬 많으면 데이터가 적은 정교한 알고리즘보다 나은 경우가 많다(강의 슬라이드 rule of thumb과 동일).
4. Q: 오버피팅이란 무엇이고 bias/variance와 어떤 관계인가? A: 데이터의 우연한 패턴까지 학습해 학습 오차만 낮고 새 데이터에서 성능이 떨어지는 현상. 일반화 오차를 bias와 variance로 분해해 이해(variance가 큰 경우가 전형적).
5. Q: 모든 문제에서 최고인 학습기가 없다는 정리의 이름과 시사점은? A: no free lunch. 데이터만으로는 부족하고 문제에 맞는 가정(표현)을 넣어야 한다.
