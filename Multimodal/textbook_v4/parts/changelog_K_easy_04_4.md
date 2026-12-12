# changelog K easy 04 group 4 (SPEC_EASY2, 강한 강도 + 길이 규칙)

백업: parts\backup_round_k\ch04_09_sec4_wrapup.md, ch04_10_end.md (새로 생성, 덮어쓰기 없음). 검사 `v4_easy_check.py --dedupe` 두 파일 모두 PASS.

## ch04_09_sec4_wrapup.md
- 글자 수 8882 -> 9318, 비율 1.049 (<= 1.10).
- 고친 문단/항목 17곳: 4.1 한 문장씩 풀자 1-4번, 느슨한 "world" 괄호, "필자 평가" 문단, 4.2 비용 도식 문단과 읽는 법과 결론 문장, 쟁점 1 근거 층위, 쟁점 2 도입과 결론, 쟁점 3 interface 설명과 계보 문단, 쟁점 4 도입, 4.3 산수 문단과 큰 그림 문단. 방법: 일상 장면(그림 그리는 사람, 같은 창구) 또는 한 줄 평이한 풀이를 원 문장에 합쳐 넣음.
- 손대지 않은 것과 이유: 슬라이드가 보여 주는 것 두 문단(슬라이드 인용 그대로), 표 3개, 🎓 강의 메모 2개와 자기 점검 Q&A(규칙상 고정), 발표자 말과 실측 비교 문단의 숫자 서술(숫자 밀집, 정보 손실 위험).
- 의심 오류: 없음. (참고: "50 step 약 4분"은 5.11 x 50 = 255.5초 기준 계산이라 일치.)

## ch04_10_end.md
- 글자 수 22014 -> 22413, 비율 1.018 (<= 1.10).
- 고친 곳 32: 한 쪽 요약 산문 7곳(출발점, 논문 1 핵심 2곳, GenCeption 핵심, 왜 비디오 backbone인가, Joint training, 간접 증거 문장)과 용어집 뜻 25개(AbsRel, ATE/RPE, backbone, bijection, CoF, delta1, DiT, emergent, feed-forward, foundation model, frozen, head, instruction tuning, J&F, joint training, learnable token, L2 loss, mAE, mIoU, MPJPE, OIS, RoPE, Rectified Flow, sim-to-real, VAE). 용어 이름과 식은 그대로.
- 손대지 않은 것과 이유: 요약표 1-3과 모든 표 셀, 출처 태그 표(태그 개수 규칙), A. 핵심 문장, B-C, D. 서술형 모범 답안, E. 흔한 오답, 예상 질문 Q1-Q8 모범 답안, 자주 틀리는 포인트(규칙상 Q&A 정답 고정이고 이미 문장 단위로 짧음), 용어집 중 이미 평이한 뜻(CoT, dense task, interface, pass@k, post-training, success rate 등), 부록 D-E와 더 읽을 거리(출처, 불확실성 목록이라 고정).
- 의심 오류: 없음. (참고: 용어집 delta1 "예측/정답 비율이 1.25 이내"는 원문 표현을 유지해 의미를 바꾸지 않았다. 정식 정의는 max(pred/gt, gt/pred) < 1.25이며 원문이 이를 생략한 것으로 보이나 수정하지 않음.)
