
## ch10_09_sec4.md (agent easy-ch10-09)
- ratio new/original: 1.019 (30563 -> 31132 chars). check --dedupe: PASS.
- rewritten paragraphs: 17 (4절 도입의 단계 분리 이유, 읽을 때 질문, 단계별 필요 이유 3개, 통역사 비유 병합, Prismatic 단일 단계 서술 2곳, interleaved 필요성, 환각 이유, reward hacking, DPO 설명, DPO 토이, DPO 처음부터와 숫자 예, 수치적 감각, Prismatic frozen 해석).
- merged duplicates: p22 "비유" 문단을 4절 도입의 통역사 비유를 잇는 한 줄로 합침(비유 하나).
- left unchanged: 슬라이드/그림 읽기 문단(그림 4.2-2, 4.2-3, 4.3-2, 4.3-3 설명, 표 읽는 법), 강의 인용, 표, 코드 블록 두 수식(길이 규칙과 원문 보존), 논문 수치 목록(LLaVA-RLHF, RLAIF-V) - 이미 사실 나열형이라 풀어 쓸 여지가 적고 길이 한도 때문.
- suspected errors (not changed): (1) 4절 도입 "숫자로 감 잡기"에서 "Stage 1이 훨씬 많은 쌍을 쓰지만 ... Stage 2는 데이터가 더 적어도"는 원 LLaVA(595K 대 158K)에는 맞지만 LLaVA-1.5(558K 대 665K)에서는 Stage 2 데이터가 더 많다. (2) 4.1 표에서 BLIP-2 Stage 1 이미지 수 "1.29억"은 표기 확인 필요(원문 유지). (3) 4.4 "LLaVA Stage 2 ... 2행('frozen' 쪽)" 비고 문구가 모호함.
