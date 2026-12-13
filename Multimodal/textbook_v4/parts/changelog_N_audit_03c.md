# changelog_N_audit_03c (정독 감사, 묶음 03c)

고친 곳: 2개 (백업: parts\backup_round_n\)

## ch03_03b_dense_structure_traj_intro.md
- 수정 없음. 참조(7.2절 open loop, p25 표 6열, 8.2/9절, 9.2-9.6)와 8.1 숫자 예(0.10/0.30/0.52, 4.9도)를 확인했고 이상 없음.
- easy_check: PASS

## ch03_03c_motionprompting_wanmove.md
1. (종류 2, 개정 이력) "...CFG를 이 그림에서 언급하지 않습니다(이전 판본의 검증 지적을 반영한 정정)." -> 괄호 삭제. 사실은 앞 문장에 남아 있음.
2. (종류 1, 깨진 문장) 9.6 결과 문장 "Wan-Move는 ... ImageConductor(...), ... MagicMotion(17.5, 96.7, 3.2)입니다." (주어와 서술 불일치) -> "...MagicMotion(17.5, 96.7, 3.2)보다 앞섭니다."
- easy_check: PASS (숫자, 백틱, 그림, 제목, 태그 모두 보존)

## ch03_04a_camera_motion_other.md
- 수정 없음. 참조(8-9절, 9절, 2.1절, 5.4절, p47 표의 motion 열 "drag, warped noise", 09장)를 확인했고 이상 없음.
- easy_check: PASS

## 고치지 않고 남긴 의심
- ch03_03c 9.5절 끝: "논문의 정량 비교는 9.6에서 봅니다"는 9.6절에 Wan-Move와 다른 기준선의 비교표만 있고 Motion Prompting과의 직접 정량 비교는 없음(9.6은 오히려 직접 비교 불가라고 적음). 의미가 어긋나지만 확정 근거가 없어 그대로 둠.
- ch03_04a 11.1: "앞의 방법들과 완전히 다릅니다" 문장이 다소 어색하나 뜻은 통해 그대로 둠.
- ch03_04a 11.2: 5.4절의 "계획하지 않은 modality 덧붙이기"는 따옴표 인용이지만 5.4절의 실제 문구는 "설계 때 계획하지 않은 것도 가능하다"의 취지(말바꿈). 그대로 둠.
