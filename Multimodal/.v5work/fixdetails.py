from pathlib import Path
p=Path('expanded.py')
s=p.read_text(encoding='utf8').replace('exec(chaptertext())','''op[8,3]='계획의 시간 해상도를 높여도 개별 프레임의 픽셀 수는 그대로일 수 있으므로 시간 초해상도와 공간 초해상도는 구분된다.'
op[9,5]='오디오 특징을 0으로 바꿔도 어텐션 층의 계산은 남으므로 오디오 경로 자체를 우회하는 것과 반드시 같은 예측이 나오지는 않는다.'
new[9,6,0]='움직임 손실은 학습할 때 위치별 오차의 가중치를 바꾸고 ASG는 추론할 때 고정된 모델의 예측을 조합해 이동 방향을 바꾼다.'
new[9,7,0]='인접 프레임의 잠재 특징 차이는 움직임을 강조할 단서지만 조명의 변화나 카메라 이동에도 커질 수 있다.'
new[10,17,0]='초기 LLaVA의 1단계에서는 시각 인코더와 언어 모델을 고정하고 이미지와 캡션을 이용해 두 모델 사이의 투영기를 학습한다.'
new[10,17,1]='전역 특징이 비슷한 두 장면도 각 위치에 어떤 특징이 나타나는지 비교하면 물체가 한 개 더 있는 영역을 구별할 단서를 얻을 수 있다.'
bonus[10,17,0]=['정답 문장의 다음 토큰을 예측하는 손실은 시각 정보를 질문에 맞게 사용하도록 학습 신호를 주며, 별도의 물체 계수기가 있어야만 숫자를 출력할 수 있는 것은 아니다.']
exec(chaptertext())''')
p.write_text(s,encoding='utf8')
for a,z in [('checkemph','checkdetail'),('releaseemph','releasedetail')]:
 s=Path(a+'.py').read_text(encoding='utf8').replace("Path('emphasis')","Path('expanded')").replace('from checkemph','from checkdetail').replace("assert '핵심' in t","assert '핵심 1' in t and '핵심 2' in t and '거짓이다.' not in t")
 s=s.replace('t=p.get_text()',"""t=p.get_text()
   if '강의 해설' in t or '핵심 원리' in t:
    counts['facts']+=len(re.findall(r'핵심 [12345]',t))""")
 Path(z+'.py').write_text(s,encoding='utf8')

