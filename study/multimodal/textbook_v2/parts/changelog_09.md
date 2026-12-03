# changelog 09 (audio_video) v2

원본 41.5KB -> v2 약 84KB. 모든 이미지 경로 존재 확인 완료.

## 리뷰 수정 반영 (verify_06-10.md, 09 절)
| # | 항목 | 변경 | 검증 |
|---|---|---|---|
| M1 | p.23 w=3 단정 | 첫 행 w=3, 둘째 행 w=2로 샘플별 상이, 고정값 아님. 시험 포인트 5 수정, w=2 토이 계산 추가 | p.23 130dpi 이미지 직접 확인 |
| M2 | p.13-14 누락 | p.13 score CFG (1-w)∇log p(x)+w∇log p(x|y), p.14 flow CFG ũ=(1-w)u+w u(x|y)(Gaussian paths 가정, classifier guidance 식 포함) 명시. w_new=w-1 변환 유도와 수치 검산, 표 7.4 추가 | p.13/p.14 고해상도 이미지로 식 확인, 산술 직접 재계산 |
| L3 | p.28 음의 상관 | 슬라이드상 음의 상관 2개(RelSync, AlignSync), AV-Align 0 근처 주석. CI 전체 표 | p.28 이미지 |
| L4 | p.29 표 | 열 이름, 모델 행, Ours CycleSync 16.48/16.18, 전 열 1등 아님 주석, 사용자 연구 합 300 추정(추정 태그) | p.29 이미지 |
| L6 | 세 번 치는 예 | 어느 조건 열인지 전사상 불명 명시 | 전사 L314-319 |
| 시험 | 시험 문구 | "시험엔 w=3" 삭제, 지지되는 것만 남김 | |

## 주요 확장
- Syncphony(p.4)와 JAM-Flow(p.33, p.35 hi, p.40) 블록별 해설표, 번호 데이터 흐름, ASCII 도표
- p.9 ASG, p.27 CycleSync, p.34 MM-DiT, p.40 렌더러 그림 블록 해설
- p.24, 25, 30, 42 슬라이드 서술 추가 (p.42는 Familiar Alpha 더빙 라벨, JAM-Flow 결과인지 불명 명시)
- 토이 계산: cross-attention softmax, w=2/3 ASG, 정지/움직임 loss, 피크 매칭, 마스크 경계
- 절마다 스스로 점검 Q&A, 헷갈림 표
