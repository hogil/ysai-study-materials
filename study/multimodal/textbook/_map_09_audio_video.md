# 매핑: 09_audio_video (Week10 `week10_lecture_transcript.md` <-> `멀티모달및비디오 08 audio-video.pdf`)

녹취는 슬라이드 p.2 설명 도중부터 시작. 슬라이드 p.10-15는 텍스트 없는 그림(guidance 복습), p.35-41은 JAM-Flow 그림 위주.

| 녹취 구간 | 내용 | 슬라이드 | 신뢰도 |
|---|---|---|---|
| 00:00-01:06 | A2V 과업 예시(개 짖음, 볼링) | p.2 | 높음 |
| 01:06-02:21 | 과업 이름의 암묵적 텍스트 가정 | p.2 | 높음 |
| 02:21-03:45 | 기존 방법: magnitude 기반, 사자 예시 | p.3 | 높음 |
| 03:45-05:09 | audio-to-text projection 한계(시간축 비공유) | p.3 | 높음 |
| 05:09-07:27 | Syncphony 입출력, 텍스트 전층/오디오 후반층, autoregressive 장기 생성 | p.4-5 | 중간(구조도 그림 기반) |
| 07:27-14:05 | cross-attention, RoPE, 25fps/0.04초 정렬 | p.4-5 | 높음 |
| 14:05-14:52 | RoPE 없으면 sync 불량 | p.4 | 높음 |
| 14:52-16:19 | 사전학습 DiT 초기화, 초반 freeze, audio projector | p.4-5 | 중간 |
| 16:19-18:43 | 표준 loss 한계, 두 기법 소개, 모션 국소성 | p.5-7 | 높음 |
| 19:02-24:37 | Q&A(linear가 공간 맞춤, 시간 해상도, 특별 loss 없음) | 슬라이드 없음(p.4-5 인접) | 중간 |
| 24:37-26:54 | Motion-aware Loss 수식 | p.8 | 높음 |
| 26:54-28:14 | Audio Sync Guidance 구조 | p.9 | 높음 |
| 28:14-36:44 | guidance 복습: conditioning, classifier/CFG, implicit classifier | p.10-22 | 높음 |
| 36:54-37:37 | Q&A: 비디오만 생성 후 오디오 합침 | 슬라이드 없음 | 높음 |
| 37:37-39:19 | 정성 결과(가이던스/모션 loss ablation) | p.23-24 | 중간 |
| 39:19-41:43 | 기존 지표 문제, CycleSync, 상관 | p.25-28 | 높음 |
| 41:43-44:00 | 정량 결과, 최신 모델 적용, 요약 | p.29-31 | 중간 |
| 44:00-45:51 | JAM-Flow 개요, flexible 입력 | p.32-33 | 높음 |
| 45:51-47:52 | MM-DiT, joint self-attention | p.34 | 높음 |
| 47:52-49:06 | 오디오-모션 MM-DiT, selective fusion | p.35-36 | 높음 |
| 49:06-50:00 | aligned RoPE | p.37 | 중간 |
| 50:00-54:06 | asymmetric masks(모션 local/오디오 global) | p.38 | 중간(51:20-52:00 전사 혼란) |
| 54:13-56:25 | inpainting loss, 마스크 | p.39 | 높음 |
| 56:25-1:00:05 | mel-spectrogram, keypoint, 입 4/21, LivePortrait/Vocos | p.35, p.40 | 높음 |
| 1:00:05-1:01:54 | 결과 시연, 다국어 립싱크, 종료 | p.41-42 | 중간 |
