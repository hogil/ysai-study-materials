# Multimodal Week 9 정리 — Physical AI: 비디오 모델 == 정책(policy)? (UniPi, PhysWorld)

- 슬라이드: `멀티모달및비디오 physical ai.pdf` (37쪽) / 녹취: week9_lecture_transcript.md (76분, CLOVA 오인식 많음 → 문맥 교정)
- 슬라이드 약칭: [PA] = physical ai.pdf

## 1. 【최우선】 녹취록 ↔ 슬라이드 매칭표

| 녹취 구간 | 내용 요약 | 매칭 슬라이드 |
|---|---|---|
| 00:29~01:32 | 공지: 중간고사 미실시(설문 결과), 퀴즈 2는 결석자 많아 다음 주로 연기 | [PA] p.37 (Next week: Quiz 2, audio-video models) |
| 01:32~03:17 | 지금까지 흐름: flow matching → 비디오 모델(범용 비전 학습기) → diffusion forcing/월드 모델 → 오늘 physical AI(월드 모델의 막바지). 월드 모델 = 세상이 어떻게 움직이는지 아는 인터랙티브 비디오 생성 | [PA] p.2~3 (Overview, So far) |
| 03:17~04:54 | 동기: 자율주행 사고 데이터는 모으기 어려워 월드 모델로 해결. Physical agent = 순차적 의사결정(sequential decision making) 문제를 푸는 에이전트(로봇 팔, 핸들/브레이크) | [PA] p.3 (General-purpose Agent: sequential decision making problem) |
| 04:54~06:34 | 핵심 질문 "비디오 모델이 곧 policy인가?" 정책 = 주어진 환경(상태)에서 어떤 행동을 할지. 논문 2편: UniPi, PhysWorld (좋은 저자/DeepMind 논문 위주로 읽으라는 조언) | [PA] p.3~4 (Video model == policy?, Contents) |
| 07:02~09:38 | UniPi 개요: 텍스트 + 초기 프레임 → 비디오 생성 → 생성 비디오에서 control action 추출 (비디오 모델이 policy 역할). "red block을 옮겨라" 예시 | [PA] p.5~6 (UniPi 그림, "Yes, if we can: extract control actions from a generated video") |
| 09:38~16:23 | **왜 중요한가**: RL/MDP 설정의 문제점 3가지 — (1) 환경마다 state interface 필요 (2) task마다 reward function을 손으로 설계 (3) 환경·에이전트마다 dynamics model 필요 (조합적으로 증가). 축구 선수 에이전트 예시 | [PA] p.7 (Markov Decision Process vs Unified Predictive Decision Process) |
| 16:23~17:49 | UniPi의 해법: Video == state(일반화), reward function 불필요(축구 선수 비디오를 보고 "공에 가까이" 자체가 데이터에 내재), 어떤 video-based planner도 사용 가능 | [PA] p.7 |
| 17:49~18:39 | 비디오 모델은 아무거나(Cosmos, Veo 등) 써도 됨; RL 없이 비디오 모델만으로 | [PA] p.7 (Any video-based planner) |
| 19:19~22:49 | **Video generation 단계**: 첫 프레임에 conditioning, 모든 미래 프레임에 첫 프레임을 tiling해 trajectory consistency 유지(물체 색 변화 등 방지); temporal super-resolution(시간 축으로 coarse-to-fine, 이미지 해상도가 아니라 시간 축 super-res) = hierarchical planning | [PA] p.8~10 (Video generation, Trajectory consistency, Temporal super-res, Coarse-to-fine) |
| 22:49~26:57 | **Action adaptation**: 생성 비디오 → 로봇 액션. inverse dynamics (순기구학 반대 개념의 비유: 목표 움직임을 만들려면 관절을 어떻게 움직여야 하나). 로봇이 랜덤하게 움직인 (action, video) 데이터로 학습한 작은 모델, **task마다 따로** 학습 | [PA] p.11~12 (small model per-task, Inverse Dynamics, Action Execution) |
| 26:57~28:34 | 실행 루프: H프레임 계획 → 액션 실행 → 환경 관찰(첫 프레임 재설정) → 반복. 이것이 policy 역할 | [PA] p.12 (H frames, Action Execution) |
| 28:43~32:39 | **평가**: FID/FVD가 아닌 **task completion accuracy**(성공/실패). 시뮬레이션이면 시뮬레이터 판정, 아니면 VLM에게 물어 판정(스케일 불안정·논란, 보고 시 프로젝트/모델/프롬프트 명시). Place/Relation 태스크, seen vs unseen | [PA] p.13 (Evaluation) |
| 32:39~37:57 | **Combinatorial generalization**: 학습에 없던 목표 조합(예: 본 적 없는 색·물체 조합)에도 잘함. 비디오 모델 덕분에 얼굴 연령 생성 예시(아기 얼굴에 수염)처럼 조합적 일반화 | [PA] p.14~16 (Advantages, Combinatorial generalization: Unseen combination of goals) |
| 37:57~39:39 | Real-world transfer + pre-trained video model이 도움 됨(사전학습 비디오 모델 쓰면 더 잘 유지됨) | [PA] p.17~18 |
| 40:30~43:28 | UniPi 결론: video = action/observation의 universal interface, text = task description의 universal interface. 미해결 문제: 텍스트 조건 해석의 모호성(벽을 밀고 걸을지 등) | [PA] p.19 (Conclusion) |
| 44:13~49:13 | PhysWorld 도입: 월드 모델에서 로봇 학습. VLA(Vision-Language-Action) 설명(이미지+지시 → 모터 액션), VLM과 비교. 비디오 모델엔 로봇 전용 학습이 없음 | [PA] p.21 (Context: How do we make a robot pick up a cup?) |
| 49:13~50:59 | UniPi의 한계: 태스크마다 inverse dynamics 모델 + GT action-video 쌍 필요 | [PA] p.22 (Inverse dynamics? Need GT action-video pairs) |
| 50:59~53:36 | 실세계 RL은 어렵다(강아지 로봇 영상, 시도 많이 필요) → sim에서 하고 transfer하거나 → **월드 모델 안에서 RL** | [PA] p.23~25 (RL, RL in real world, RL in a world model) |
| 53:36~55:56 | RL에 필요한 것: environment + reward function. PhysWorld: 월드 모델이 environment, **reconstruction**(생성 비디오의 물체 움직임을 따라하기)이 reward | [PA] p.26 (RL needs: 1. world model 2. reconstruction) |
| 55:56~57:41 | **파이프라인**: 이미지+텍스트 → 비디오 생성 → depth 추정 → 3D point cloud → 물체별 mesh+texture → 시뮬 가능한 환경 | [PA] p.27~28 (Overview, Generate a simulation environment) |
| 57:41~58:30 | 만든 환경에서 일반 RL 수행 → 실세계 배포(zero-shot이라 표현, 교수는 약간 불만) | [PA] p.29~30 (Run RL, Deploy) |
| 59:11~1:00:23 | 물리 속성: VLM에게 물체 질량 추정("토마토 몇 g?") → 물리 엔진(Unreal 등)에 할당. 지지면 정렬, 가려진 부분(점유) 채우기, 관통 방지 | [PA] p.31~32 (How much does the tomato weigh?, Simulation environment) |
| 1:01:52~1:05:15 | **Reward 구성**: (1) 생성 비디오의 물체 궤적과 시뮬 내 물체 궤적이 비슷하도록(object pose) (2) end effector와 물체가 가깝게 안정적 grasp. 원문은 loss 형태라 부호 뒤집어 reward | [PA] p.33 (Reward: generated vs simulation) |
| 1:06:15~1:08:25 | 실험: Veo 3는 잘 되나 다른 비디오 모델(Cosmos 2B 등)은 usable 비율 낮음 → 비디오 모델이 좋아야 함. 결론: 생성 비디오가 물체 움직임을 제안, 재구성된 시뮬레이터가 물리 피드백 제공 | [PA] p.34~35 (percentage of usable videos, Conclusion) |
| 1:08:25~1:09:52 | 두 논문 종합: 비디오 모델이 policy. 방식1=생성 비디오→액션 regression(inverse dynamics), 방식2=비디오를 따라하도록 reward 설계. 다음 주 퀴즈2 + 오디오-비디오 모델 | [PA] p.36~37 (Summary: Video models == policy, Next week) |
| 1:10:45~1:12:56 | Q&A: 비디오 모델 출력과 로봇 결과가 다른데 괜찮나? → 현재로서는 완전히 괜찮진 않고 해결할 문제(성공률 약 60% 언급) | (슬라이드 없음) |
| 1:13:56~1:15:23 | Q&A: depth는 RGB 한정이라 부정확, Depth Anything 등으로 보완; VLA는 액션을 직접 출력 | (슬라이드 없음) |

## 2. 시험 단서
- 명시적인 "시험에 나온다/꼭" 발언은 녹취에서 확인되지 않음.
- 00:29~01:32: 중간고사는 보지 않음. **퀴즈 2는 다음 주(Week 10)에 실시**(범위는 비디오 모델/월드 모델 등 지금까지 내용으로 추정).
- 18:39 / 28:43: "FID/FVD가 답이 아니고 task completion으로 평가" 라며 평가 방식을 강조 (반복 설명 → 출제 가능성 높음, 추정).
- 09:38~16:23: RL의 3가지 문제와 UniPi의 3가지 해결을 길게 설명(슬라이드 p.7과 대응) — 핵심 비교 대목.
- 10:42 "기억하지 않으시는 분은 모르셔도 상관없습니다" : Markov 성질 세부는 중요도 낮다고 언급.
- 00:29: 분산(dispatch) 구현 방법은 "이론상 중요한 건 아니다" (비중요).

## 3. 핵심 개념·정의
- **Policy**: 주어진 상태/환경(+목표)에서 어떤 action을 할지 결정하는 함수. **Physical agent**: sequential decision making을 푸는 에이전트.
- **MDP/RL의 불편**: (1) 환경별 state interface (2) task별 reward 설계 (3) 환경·에이전트별 dynamics model.
- **UniPi (Unified Predictive Decision Process)**: Video==state, reward 불필요, 임의 video-based planner. 구성: video generation(첫 프레임 조건 + tiling으로 trajectory consistency + temporal super-resolution/hierarchical coarse-to-fine planning) → action adaptation(inverse dynamics, task별 small model) → 실행 후 재계획.
- **Inverse dynamics**: 연속 관측(비디오 프레임) 사이를 만드는 action 추정 (GT action-video 쌍 필요).
- **평가**: task completion accuracy (성공/실패), FID/FVD 아님. VLM 판정은 표준 미정립.
- **Combinatorial generalization**: 학습 때 못 본 목표 조합(seen/unseen)에서도 성공.
- **PhysWorld**: 이미지+텍스트 → 비디오 → depth → point cloud → mesh → 시뮬(VLM이 질량 추정) → RL. Reward = 생성 비디오 물체 궤적 재구성(reconstruction) + 안정적 grasp(end effector–물체 거리). 좋은 비디오 모델(Veo 3)일수록 usable video 비율 높음.
- **결론**: UniPi: video = action/observation의 universal interface, text = task description의 universal interface. PhysWorld: 생성 비디오가 물체 운동 제안, 재구성 시뮬레이터가 physical feedback.

## 4. 슬라이드 vs 녹취 차이
**슬라이드엔 있으나 녹취에서 거의 안 다룸**: p.2 강의 계획표(Course plan), p.20 구분 페이지, 슬라이드 수식 없음. (Markov 성질 세부, 구체 수치 결과표는 슬라이드 텍스트로는 확인 불가 — 이미지로 추정.)
**녹취에만 있고 슬라이드에 없음**: 공지(중간고사 미실시, 퀴즈 연기), 논문 읽는 팁(좋은 저자/DeepMind), 연령별 얼굴 생성 비유, 텍스트 조건 모호성 문제(벽 밀고 걷기), VLA 설명, 평가 시 VLM 판정의 스케일 불안정, 물리 엔진(Unreal) 언급, Q&A(성공률 약 60%, depth 정확도).

## 5. 예상 문제
1. UniPi가 해결하려는 MDP/RL 기반 정책 학습의 3가지 문제와 각각의 해법은? → state interface는 video==state로 통일, reward function은 불필요(비디오에 내재), dynamics model은 임의 video-based planner로 대체.
2. UniPi에서 trajectory consistency와 temporal super-resolution은 각각 어떤 역할인가? → 첫 프레임을 모든 미래 프레임에 tiling하여 조건으로 줘 일관성 유지 / 시간 축 coarse-to-fine로 먼저 듬성한 프레임 생성 후 사이를 채움(hierarchical planning).
3. 생성 비디오에서 로봇 액션을 뽑는 방법과 그 한계는? → inverse dynamics 모델; GT action-video 쌍 필요, task마다 작은 모델 학습.
4. PhysWorld의 reward 두 가지는? → 생성 비디오의 물체 궤적과 시뮬레이션 물체 궤적의 일치(reconstruction), end effector와 물체가 가까운 안정적 grasp.
5. 비디오 정책 평가 지표로 FID/FVD 대신 쓰는 것은, VLM 판정의 문제는? → task completion accuracy; VLM 점수 스케일이 호출마다/모델마다 달라 표준이 정립되지 않음.
