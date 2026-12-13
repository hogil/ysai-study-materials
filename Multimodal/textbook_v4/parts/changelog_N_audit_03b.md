# changelog_N_audit_03b: 고친 곳 4개

대상: ch03_02b_videonative_latent_arch.md, ch03_02c_conditioning_data_timeline.md, ch03_03a_part2_text_image.md (백업: parts\backup_round_n\)

## ch03_02b_videonative_latent_arch.md (2곳)
1. [종류 3/4 잘못된 참조] 수치 예시 목록: "슬라이드 p19의 9칸 예시(latent 9개)는 픽셀 프레임 1+4x8=33개" -> "슬라이드 p28의 latent 9칸 예시는 픽셀 프레임 1+4x8=33개". 근거: 같은 절의 p19 원본 그림 설명은 픽셀 9프레임(1+4+4)이 latent z1~z3 3개가 되는 예이고, latent 9칸 줄은 p28(7.4)의 그림이다.
2. [종류 1] DiT adaLN-Zero 설명: "cross-attention이나 in-context 방식보다 가장 좋았다" -> "...보다 좋았다" (비교 조사와 최상급 중복).

## ch03_02c_conditioning_data_timeline.md (2곳)
3. [종류 1] 5.4 왼쪽 cross-attention 설명: "텍스트용 cross-attention 층이 있다면 이미지 조건을 주려면" -> "텍스트용 cross-attention 층만 있는 모델에 이미지 조건을 주려면" (조건절 중복).
4. [종류 1] 6절 읽는 법: "마지막 칸 2026년의 closed 칸의" -> "2026년 closed 칸의" (중복된 수식어).

## ch03_03a_part2_text_image.md (0곳)
고칠 곳 없음. 참조(8, 9, 10, 11.1, 12절, 13절, p47, 5.2/5.5절)와 개수(여섯 소절, 여섯 열, 세 행, 네 상자)를 대조해 모두 맞음. 개정 이력 문장 없음.

## 고치지 않고 남긴 의심
- 02b: 잠재 압축 표기 순서가 표(CogVideoX `8x8x4`, HunyuanVideo `4x8x8`)와 본문 "CogVideoX, HunyuanVideo, Wan은 `4x8x8`로 수렴"에서 다르다. 값은 같고(공간 8, 시간 4) 표기 순서만 다르다. 숫자 확정 문제가 아니어서 두었다.
- 02c: CogVideoX Fig. 3 설명의 "Scale & Shift(`α, β`)와 Gate(`γ`)"가 02b의 AdaLN 설명(gate = `α`)과 기호가 다르다. 논문 그림의 표기일 수 있어 확인 못 하고 두었다.
- 02c 6절 도입 "필자가 이번에 논문으로 확인한 사실"의 "이번에"는 교재 버전 이야기가 아니라 집필 시 확인이라 두었다.

## easy_check 결과
- 02b: FAIL (numbers added=['28']): 의도한 수정 1번(p19 -> p28)로 숫자 28이 새로 생긴 것. lost=[] 이고 백틱/그림/제목/태그는 모두 OK.
- 02c: PASS
- 03a: PASS
