from expanded import *
import expanded as x
import collections
stage=Path('recorded');stage.mkdir(exist_ok=True);e.stage=x.stage=stage
routes={}
for f in ('routes','routes2','routes3'):
 for l in read(f+'.txt').splitlines():
  k,v=l.split('|');routes[tuple(map(int,k.split()))]=v
voices={}
for l in (read('voice.txt')+'\n'+read('lastvoice.txt')).splitlines():
 k,t,v=l.split('|');voices[tuple(map(int,k.split()))]=(t,v)
terms={'역동역학 모델':'inverse dynamics model','보상 함수':'reward function','시뮬레이터':'simulator','궤적 일관성':'trajectory consistency','물체 환각':'object hallucination','객체 환각':'object hallucination','조건부 평균':'conditional mean','속도장':'velocity field','제곱 오차':'squared error','시간 일관성':'temporal consistency','시간적 일관성':'temporal consistency','교차 어텐션':'cross-attention','자기 어텐션':'self-attention','시각 인코더':'vision encoder','비전 인코더':'vision encoder','투영기':'projector','투영 계층':'projection layer','언어 모델':'language model','시각 토큰':'visual token','행동 토큰':'action token','행동 묶음':'action chunk','잠재 공간':'latent space','노출 편향':'exposure bias','잠재 표현':'latent representation','명시적 기억':'explicit memory','암묵적 기억':'implicit memory','상대 위치':'relative position','미세조정':'fine-tuning','강화학습':'reinforcement learning','대조 학습':'contrastive learning','손실 함수':'loss function','조건 드롭아웃':'condition dropout','첫 프레임':'first frame','어텐션 마스크':'attention mask','키포인트':'keypoint','행동 정책':'policy','행동 전문가':'action expert','기댓값':'expected value','시간축 압축':'temporal compression','자기회귀':'autoregressive','학습 데이터':'training data','보상 신호':'reward signal','정답 프레임':'ground-truth frame','정답 영상':'ground-truth video','시각 특징':'visual feature','선호 학습':'preference learning','경계 상자':'bounding box','특징 추출':'feature extraction','패치 임베딩':'patch embedding','잔차 연결':'residual connection','마스킹':'masking','시점 변화':'viewpoint change','카메라 자세':'camera pose','정책 학습':'policy learning','모방 학습':'imitation learning','상태 전이':'state transition','특징 공간':'feature space','샘플링 단계':'sampling step','계산 비용':'computational cost','표본 효율':'sample efficiency','공동 학습':'joint training','공간 구조':'spatial structure','초기 잡음':'initial noise','생성 모델':'generative model','분류기':'classifier','이미지 인코더':'image encoder','텍스트 인코더':'text encoder','위치 인코딩':'positional encoding','공간 해상도':'spatial resolution','정확도':'accuracy','샘플링':'sampling','잡음 제거':'denoising','깊이 지도':'depth map','분할 마스크':'segmentation mask','잠재 변수':'latent variable','궤적':'trajectory','인코더':'encoder','토큰화':'tokenization','프롬프트':'prompt','자연어':'natural language','조건부 분포':'conditional distribution','공동 생성':'joint generation','정책':'policy','행동':'action','보상':'reward','관측':'observation','잡음':'noise','패치':'patch','지시문':'instruction','동기화':'synchronization','어텐션':'attention','특징':'feature','토큰':'token'}
terms.update({'작업':'task','환각':'hallucination','오디오 경로':'audio path','무조건 예측':'unconditional prediction','이미지 생성':'image generation','좌표':'coordinate','시각 인코더':'vision encoder','교사 강제':'teacher forcing','대조 손실':'contrastive loss','투영층':'projection layer','분류':'classification','시각적 단서':'visual cue','물체 수':'object count','제어 명령':'control command','물리적 피드백':'physical feedback','시간 정렬':'temporal alignment','유사도':'similarity','조건부 생성':'conditional generation','강화 학습':'reinforcement learning','추론':'inference','지도 학습':'supervised learning','가중치':'weight','조건부 예측':'conditional prediction','역동역학':'inverse dynamics','프레임 간':'inter-frame','연속 행동':'continuous action','깊이 추정':'depth estimation','행동 공간':'action space','언어 지시':'language instruction','행동 생성':'action generation','상태 표현':'state representation','의미 일치':'semantic alignment','지식 증류':'knowledge distillation','시간 해상도':'temporal resolution','밀도':'density','자동 회귀':'autoregression','영역 분할':'segmentation','기울기':'gradient','경로 교차':'path crossing','순방향':'forward process','역과정':'reverse process','속도 벡터':'velocity vector','첫 화면':'first frame','영상 생성':'video generation','점수 함수':'score function','학습률':'learning rate','선호 답변':'preferred response','배경':'background','행동 계획':'action planning','데이터 분포':'data distribution','궤적 조건':'trajectory condition','분포 이동':'distribution shift','순동역학':'forward dynamics','명시적 메모리':'explicit memory','암묵적 메모리':'implicit memory'})
rx=re.compile('|'.join(map(re.escape,sorted(terms,key=len,reverse=True))))
def bilingual(s,used=None,limit=3):
 if used is None:used=set()
 def add(m):
  w=m.group();eng=terms[w]
  if eng in used or len(used)>=limit or s[m.end():].lstrip().startswith(('(','·','-')) or eng.lower() in s.lower() or (m.start()>0 and s[m.start()-1] not in ' (‘“/'):return w
  if w=='분류기' and s[m.end():].startswith('가이'):return w
  used.add(eng);return w+'('+eng+')'
 return rx.sub(add,s)
origpara=b.para
state={};dense=set()
changes={'처음의 배치를 매 시점에 조건으로 주더라도':'첫 프레임을 시간축에 반복 배치(tiling)해 조건으로 주더라도','첫 프레임은 참고할 조건이다.':'첫 프레임은 초기 배치와의 일관성(trajectory consistency)을 유지하기 위한 조건이다.','작업마다 보상을 먼저 설계하고':'작업마다 보상 함수(reward function)를 먼저 설계하고','POPE는 오류를 확인하는 평가 도구다.':'POPE는 물체 환각(object hallucination)을 측정하는 benchmark다.','시간과 두 공간 축에 별도 좌표가 있다.':'시간(t), 높이(h), 너비(w)에 서로 다른 rotary ID를 쓴다.'}
def para(y,s,*args,**kwargs):
 if b.i==15:
  for a,z in changes.items():s=s.replace(a,z)
 used=state.setdefault((b.i,b.n),set())
 if (b.i,b.n) in dense and args and isinstance(args[0],(float,int)) and args[0]>=11.5:args=(10.9,)+args[1:]
 if y>75 and not s.startswith(('제목을','고른 보기','정답')):s=bilingual(s,used,6)
 return origpara(y,s,*args,**kwargs)
b.para=para
def diagram(j,p,idx,y):
 if idx:return y
 key=(j,p)
 if j==14 and p in reviews:
  cj,cp,_=reviews[p];key=(int(cj),int(cp))
 if key in routes or (j,p) in voices:dense.add((b.i,b.n))
 if key in routes:
  b.t(40,y,'관련 원본 그림 읽기' if j==14 else '그림 읽기',11,True,b.teal)
  y=b.para(y+19,routes[key],11.6)+6
 if (j,p) in voices:
  t,v=voices[j,p]
  b.t(40,y,'녹음 전사  ·  '+t+('  (CLOVA)' if j in [11,12,13,14] else ''),10,True,b.rust)
  y=b.para(y+18,v,11.6)+6
 return y
def stamp(j,p,r):
 if (j,p)==(1,3):return '강의 전사   W2 02:58~03:41'
 if (j,p)==(12,39):return '강의 전사   W13 55:42~56:46 (CLOVA)'
 if j==14 and p<7:return '강의 전사   W15 19:34~23:31  (CLOVA)'
 v=e.stamp(j,p,r)
 if '강의 전사' in v and j in (11,13,14):v+='  (음원 전사 기준)'
 if '강의 전사' in v and j==12:v+='  (전사본별 시각 차이)'
 return v
def pic(y,f):
 with Image.open(f) as im:h=min(310,521*im.height/im.width+7)
 photo(str(f),36,y,528,h);return y+h+21
s=x.chaptertext().replace("   extra=plus.pop","   y=diagram(j,p,idx,y)\n   extra=plus.pop")
s=s.replace(" for k,t in enumerate([r[1]",''' if j==14:
  y=b.para(y,'기말 복습  ·  W15 CLOVA 30:47에서 이번 복습 범위가 시험 문제의 절반 이상이라고 안내했다. 그림에서는 입력과 출력의 종류, 학습할 때만 쓰는 정보, 실제 추론 때 남는 경로를 구별한다.',11.6,col=b.teal)+9
 if j>=11:
  y=b.para(y,'같은 수업의 CLOVA 전사와 별도 녹음은 시작·종료 시점이 달라 시각이 다를 수 있다. 음원 전사 기준은 보관된 녹음의 재생 위치다.',10.4,col=b.muted)+8
 for k,t in enumerate([r[1]''')
s=s.replace('   for s in parts+', '''   if (j,p,idx)==(10,17,0):
    parts=['CLIP ViT는 사진을 여러 패치로 나누어 특징을 추출한다. 초기 LLaVA의 Projector는 선형 변환을 사용했고 이 그림의 LLaVA-1.5는 두 층의 MLP를 사용한다. 두 경우 모두 이미지 특징을 언어 모델의 입력 차원에 맞추는 역할이다.', '시각 지시 미세조정(Visual Instruction Tuning)에서는 시각 토큰, 질문, 앞서 나온 답변 토큰을 보고 다음 답변 토큰을 맞힌다. 답변의 Cross-Entropy Loss가 투영기와 LLM에 전달되므로, 같은 시각 특징이라도 질문에 따라 어떤 단서를 골라 답할지 학습할 수 있다.']
   for s in parts+''')
exec(s)
if __name__=='__main__':
 import sys
 for j in map(int,sys.argv[1:]):
  if j==15:mock()
  else:chapter(j)

