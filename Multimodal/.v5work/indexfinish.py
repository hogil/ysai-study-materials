import json,fitz,math,shutil,re
from pathlib import Path
import build as b
D,keys,extra,files=json.loads(Path('combined.json').read_text(encoding='utf8'))
for line in """GPT · Generative Pre-trained Transformer|생성형 사전 학습 트랜스포머|앞에 주어진 토큰을 바탕으로 다음 토큰의 확률을 예측한다. LLaVA에서는 GPT로 만든 질문과 답변을 시각 지시 학습에 쓴다. 학습 예시를 만드는 모델과 실제로 이미지를 읽고 답하는 모델의 역할이 다르다.|10.16
GPU · Graphics Processing Unit|그래픽 처리 장치|행렬 곱처럼 많은 연산을 병렬로 처리한다. 영상의 해상도나 프레임 수를 늘리면 처리할 토큰과 저장할 중간값이 늘어나므로 모델을 고를 때 연산 시간과 메모리도 함께 고려한다.|4.32
RNN · Recurrent Neural Network|순환 신경망|이전 시점의 은닉 상태와 현재 입력을 결합해 새 상태를 만든다. World Models의 기억 모듈은 과거 관측과 행동의 영향을 상태에 담아 한 장의 이미지로 알기 어려운 이동 방향을 예측하는 데 쓴다.|6.15 6.20 7.10
NLP · Natural Language Processing|자연어 처리|사람의 언어를 컴퓨터가 분석하고 생성하도록 하는 분야다. 시각 질의응답에서는 질문의 의미를 해석하고 이미지 속 근거를 반영해 답변을 생성하는 데 언어 모델이 쓰인다.|10.16
Hidden State|은닉 상태|순차 모델이 지금까지 읽은 정보를 요약해 유지하는 내부 벡터다. 같은 위치에 공이 보이더라도 이전 프레임의 정보가 다르면 다음 위치에 대한 예측이 달라질 수 있다.|6.15 6.20
Next-Token Prediction|다음 토큰 예측|지금까지 주어진 토큰을 조건으로 다음 토큰의 확률 분포를 계산한다. 생성할 때 선택한 토큰을 입력 뒤에 붙이고 같은 계산을 반복한다. 시각 토큰을 함께 넣으면 답변이 영상 내용에도 의존한다.|10.16 10.17""".splitlines():
 en,ko,s,r=line.split('|');D[en.split(' · ')[0]]=[en,ko,s,[list(map(int,x.split('.'))) for x in r.split()]]
D['Joint Training'][2]='여러 과제의 손실을 함께 줄이며 하나의 모델을 학습한다. 예를 들어 로봇이 행동과 미래 영상을 함께 예측하면 행동에 따라 장면이 어떻게 달라지는지도 배울 수 있다. 학습 때 두 목표를 사용해도 실행 때는 행동만 출력할 수 있다.'
D['Joint Generation'][2]='추론할 때 서로 관련된 여러 출력을 함께 만든다. 음성과 얼굴 움직임을 함께 생성하면 발음과 입 모양의 시점을 맞출 수 있다. 로봇에서는 미래 영상과 행동을 함께 예측해 행동의 결과를 시각적으로 표현한다.'
D['Physical AI'][2]='센서로 환경을 관측하고 행동을 선택한 뒤 그 결과를 다시 관측하는 인공지능이다. UniPi는 목표를 달성할 영상 계획에서 행동을 추정한다. PhysWorld는 영상에서 물체의 움직임을 얻고 시뮬레이터를 재구성해 행동의 물리적 결과를 학습에 반영한다.'
D['ASG'][2]='CFG가 조건을 넣고 뺀 예측의 차이를 키우듯, ASG는 같은 중간 영상에서 오디오 어텐션을 켠 예측과 우회한 예측의 차이를 키운다. 소리에 따라 달라지는 입이나 손의 움직임이 강조돼 발음·타격 시점과 동작이 더 잘 맞을 수 있다.'
keys=sorted(D,key=lambda k:re.sub('[^a-z0-9]','',k.lower().replace('π','pi')))
dest=Path('../textbook_v5')
for j,file in files.items():
 with fitz.open(dest/file) as doc:
  for k,(_,_,_,rr) in D.items():
   assert rr==sorted(rr)
   for a,p in rr:
    if str(a)==j:assert '강의 해설' in doc[p-1].get_text() or '핵심 원리' in doc[p-1].get_text(),k
b.i=b.n=0;b.c=b.canvas.Canvas('quick.pdf',pagesize=(600,850));b.c.setTitle('Multimodal  |  용어 색인과 통합 해설')
q=math.ceil(len(keys)/27);total=q+math.ceil(len(keys)/6)
links=[];toc=[]
for page in range(total):
 front=page<q;start=page*27 if front else (page-q)*6;group=keys[start:start+(27 if front else 6)]
 L=[];links.append(L)
 title='용어 색인' if front else '통합 해설'
 if page in [0,q]:toc.append([1,title,page+1])
 toc.append([2,group[0]+'  –  '+group[-1],page+1])
 b.t(28,30,'MULTIMODAL     /     V5                                    '+('TERM INDEX' if front else 'GLOSSARY'),10,True,b.teal)
 b.t(28,64,title,22,True);b.t(157,62,group[0]+'   –   '+group[-1],12,True,b.teal,352)
 b.t(523,62,f'{page+1} / {total}',11,True,b.muted)
 if front:
  b.t(28,89,f'{len(keys)}개 용어   ·   용어를 누르면 통합 해설로, 권·쪽수를 누르면 해당 교재의 설명으로 이동합니다.',10,False,b.muted,544)
  b.box(24,101,552,25,b.ink)
  for x,t in [(30,'English'),(202,'한국어'),(335,'해설'),(380,'관련 교재  ·  권 / PDF 쪽수')]:b.t(x,118,t,10,True,'#FFFFFF')
 else:b.t(28,87,'각 용어 아래에서 관련 교재를 열 수 있습니다.   ‘보충’은 이해를 돕기 위해 덧붙인 기초 개념입니다.',10,False,b.muted,544)
 for j,k in enumerate(group):
  en,ko,s,r=D[k];idx=start+j
  if front:
   y=144+j*25
   if j%2==0:b.box(24,y-16,552,24,'#EEF5F6')
   b.t(30,y,k,10,True,b.ink,166);b.t(202,y,ko,9.6,False,b.ink,128);b.t(335,y,f'{q+idx//6+1}쪽',10,True,b.rust)
   L.append((fitz.Rect(25,y-15,373,y+6),0,q+idx//6+1))
  else:
   y=122+j*118;b.c.setFillColor(b.HexColor('#B9D5D7'));b.c.rect(26,870-y,548,1,stroke=0,fill=1)
   b.t(29,y,en,13,True,b.ink,362);b.t(399,y,ko,11,True,b.teal,172)
   z=11.3
   while len(b.wrap(s,z,542))>4:z-=.2
   assert z>=9
   for a,line in enumerate(b.wrap(s,z,542)):b.t(29,y+21+16*a,line,z,False,b.ink,542)
   y+=87
   if k in extra:b.t(377,y,'보충',10,True,b.rust)
   b.t(490,y,f'색인 {idx//27+1}쪽',10,True,b.teal)
   L.append((fitz.Rect(485,y-13,570,y+5),0,idx//27+1))
  for a,(v,p) in enumerate(r):
   x=379+49*a if front else 29+78*a
   b.t(x,y,f'{v:02}권 {p}쪽',9 if front else 10,True,b.teal,46 if front else 73)
   L.append((fitz.Rect(x,y-12,x+(47 if front else 72),y+5),v,p))
 b.t(28,826,'01–13권   단원별 강의 해설         14권   기말 복습         쪽수는 각 PDF의 첫 장부터 셉니다.',9,False,b.muted)
 b.c.showPage()
b.c.save()
with fitz.open('quick.pdf') as d:
 d.set_toc(toc)
 for p,ls in zip(d,links):
  for rect,v,n in ls:
   l={'kind':fitz.LINK_GOTOR if v else fitz.LINK_GOTO,'from':rect,'page':n-1,'to':fitz.Point(0,0),'zoom':0}
   if v:l['file']=files[str(v)]
   p.insert_link(l)
 d.save('done.pdf',garbage=3,deflate=True)
with fitz.open('done.pdf') as d:
 for p,ls in zip(d,links,strict=True):
  for l,(_,v,n) in zip(p.get_links(),ls,strict=True):
   assert l['page']==n-1 and (not v or l['file']==files[str(v)])
 for i,p in enumerate([0,q+keys.index('ASG')//6]):d[p].get_pixmap(matrix=fitz.Matrix(.68,.68)).save(f'ix{i}.jpg')
print(len(keys),total,sum(map(len,links)))

