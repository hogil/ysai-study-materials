from pathlib import Path
s=Path('lessons_inline.py').read_text(encoding='utf8').replace("Path('inline')","Path('emphasis')")
a=s.index('   if (j,p)==(2,19):');z=s.index(" b.mark('복수 선택",a)
s=s[:a]+'''   if (j,p)==(2,19):
    parts=['왼쪽의 속도장(Velocity Field)은 지금 이 위치에서 어느 쪽으로 얼마나 움직일지를 알려 준다. 학습할 때는 도착할 표본까지 알고 있어 각 경로의 속도를 계산할 수 있지만, 새 그림을 만들 때는 도착점이 아직 정해져 있지 않다. 그래서 같은 시각과 위치에 여러 경로가 겹치면 그곳에서 공통으로 사용할 속도를 배워야 한다.']
   if (j,p) in additions and not idx:parts=parts+[additions[j,p]]
   key,q,why=questions[j,p]
   fact=facts.get((j,p,idx),q if key=='O' else why)
   for s in parts+([extra] if extra else []):
    if key=='O' and s==parts[-1] and why not in s and len(''.join(parts))<190 and not extra and (j,p,idx) not in facts:s+=' '+why
    y=b.para(y,s)+6
   end(highlight(y,fact))
'''+s[z:]
s=s.replace('  end(qa(y,q,ans))','  y=b.para(y,ans)+6\n  end(highlight(y,yes))')
s=s.replace('def chapter(j):','''additions={}
for f in ('earlyextra','moreextra','flowextra'):
 if Path(f+'.txt').exists():
  for line in read(f+'.txt').splitlines():
   if line.strip():
    key,body=line.split('|',1);additions[tuple(map(int,key.split()))]=body
facts={
 (1,13,0):'관측한 두 연차 사이의 연봉을 추정하는 것은 보간(Interpolation)이고, 관측 범위 밖을 예측하는 것은 외삽(Extrapolation)이다.',
 (1,16,0):'분류 모델은 입력에 맞는 범주를 고르고, 생성 모델은 학습한 분포를 바탕으로 새로운 표본을 만든다.',
 (1,40,0):'스타일 조건을 지나치게 강하게 적용하면 색과 질감뿐 아니라 원래 인물의 얼굴이나 형태까지 달라질 수 있다.',
 (2,11,0):'Flow Matching은 현재 위치와 시각을 입력받아 그 순간의 속도를 예측하고, 생성할 때는 이 속도를 시간에 따라 누적해 샘플을 옮긴다.',
 (2,15,0):'위치는 지금 어디에 있는지를 나타내고, 속도는 단위 시간에 위치가 얼마나 변하는지를 나타낸다.',
 (2,18,0):'같은 시각과 위치를 지나는 경로 중 더 자주 관측되는 경로의 속도가 조건부 평균에 더 큰 영향을 준다.',
 (2,19,0):'표본별 속도의 제곱 오차를 줄이면 현재 위치와 시각에서의 조건부 평균 속도를 배우므로, 가능한 경로를 매번 전부 계산할 필요가 없다.',
 (2,29,0):'CFG는 같은 시각과 위치에서 조건을 넣고 뺀 두 예측의 차이를 이용해 조건이 생성 방향에 미치는 영향을 키운다.',
 (8,9,0):'첫 프레임을 여러 시점에 공통으로 제공하면 물체의 처음 위치와 모양을 계속 참조할 수 있어 동작의 일관성이 높아진다.',
 (9,4,0):'오디오와 영상의 초당 토큰 수가 다르면 토큰 번호를 실제 시간으로 환산해야 같은 순간의 소리와 동작을 연결할 수 있다.',
 (9,4,1):'소리의 종류가 맞아도 사건의 시작과 끝이 화면 속 동작과 어긋나면 시간 동기화에 실패한 것이다.',
 (9,9,0):'ASG와 CFG는 모두 같은 중간 상태에서 조건의 영향이 다른 두 예측을 비교해 조건이 만든 변화만 강화한다.',
 (9,9,1):'ASG는 소리가 들어온 시점에 달라지는 동작의 예측을 강화하므로 입이 열리거나 발이 닿는 순간이 소리와 더 잘 맞을 수 있다.',
 (10,17,0):'LLaVA의 2단계 학습에서는 비전 인코더를 고정하고 투영기와 언어 모델을 함께 조정해 질문에 필요한 시각 정보를 읽는 법을 배운다.',
 (10,17,1):'패치별 시각 정보와 질문을 함께 처리하면 개별 물체를 구별할 단서가 늘지만 가려진 물체까지 항상 정확하게 세는 것은 아니다.'}
def highlight(y,s):
 h=len(b.wrap(s,12,478,True))*18.72
 b.c.setFillColor(b.HexColor(b.teal));b.c.rect(36,850-y-h+7,3,h+1,stroke=0,fill=1)
 b.t(47,y+5,'핵심',11,True,b.teal)
 return b.para(y+5,s,12,478,85,True,b.teal)
def chapter(j):''')
Path('emphbook.py').write_text(s,encoding='utf8')
for a,z in [('checkinline','checkemph'),('releaseinline','releaseemph')]:
 t=Path(a+'.py').read_text(encoding='utf8').replace("Path('inline')","Path('emphasis')").replace('from checkinline','from checkemph').replace("'서술형' in t and '모범답안' in t","'핵심' in t and '모범답안' not in t").replace("assert '참·거짓' not in t","assert '핵심' in t and '참·거짓' not in t")
 Path(z+'.py').write_text(t,encoding='utf8')


