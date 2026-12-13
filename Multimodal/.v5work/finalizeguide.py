from pathlib import Path
p=Path('recordbook.py')
s=p.read_text(encoding='utf8').replace("'routes','routes2'","'routes','routes2','routes3'")
s=s.replace('rx=re.compile',"""terms.update({'작업':'task','환각':'hallucination','오디오 경로':'audio path','무조건 예측':'unconditional prediction','이미지 생성':'image generation','좌표':'coordinate','시각 인코더':'vision encoder','교사 강제':'teacher forcing','대조 손실':'contrastive loss','투영층':'projection layer','분류':'classification','시각적 단서':'visual cue','물체 수':'object count','제어 명령':'control command','물리적 피드백':'physical feedback','시간 정렬':'temporal alignment','유사도':'similarity','조건부 생성':'conditional generation','강화 학습':'reinforcement learning','추론':'inference','지도 학습':'supervised learning','가중치':'weight','조건부 예측':'conditional prediction','역동역학':'inverse dynamics','프레임 간':'inter-frame','연속 행동':'continuous action','깊이 추정':'depth estimation','행동 공간':'action space','언어 지시':'language instruction','행동 생성':'action generation','상태 표현':'state representation','의미 일치':'semantic alignment','지식 증류':'knowledge distillation','시간 해상도':'temporal resolution','밀도':'density','자동 회귀':'autoregression','영역 분할':'segmentation','기울기':'gradient','경로 교차':'path crossing','순방향':'forward process','역과정':'reverse process','속도 벡터':'velocity vector','첫 화면':'first frame','영상 생성':'video generation','점수 함수':'score function','학습률':'learning rate','선호 답변':'preferred response','배경':'background','행동 계획':'action planning','데이터 분포':'data distribution','궤적 조건':'trajectory condition','분포 이동':'distribution shift','순동역학':'forward dynamics','명시적 메모리':'explicit memory','암묵적 메모리':'implicit memory'})
rx=re.compile""")
s=s.replace('if y>75 and not s.startswith',"""if (b.i,b.n) in dense and args and isinstance(args[0],(float,int)) and args[0]>=11.5:args=(10.9,)+args[1:]
 if y>75 and not s.startswith""").replace("s=bilingual(s,used,6)","s=bilingual(s,used,6)").replace('state={}',"state={};dense=set()")
s=s.replace(" if key in routes:"," if key in routes or (j,p) in voices:dense.add((b.i,b.n))\n if key in routes:")
s=s.replace('exec(s)',"""s=s.replace('   for s in parts+', '''   if (j,p,idx)==(10,17,0):
    parts=['CLIP ViT는 사진을 여러 패치로 나누어 특징을 추출한다. 초기 LLaVA의 Projector는 선형 변환을 사용했고 이 그림의 LLaVA-1.5는 두 층의 MLP를 사용한다. 두 경우 모두 이미지 특징을 언어 모델의 입력 차원에 맞추는 역할이다.', '시각 지시 미세조정(Visual Instruction Tuning)에서는 시각 토큰, 질문, 앞서 나온 답변 토큰을 보고 다음 답변 토큰을 맞힌다. 답변의 Cross-Entropy Loss가 투영기와 LLM에 전달되므로, 같은 시각 특징이라도 질문에 따라 어떤 단서를 골라 답할지 학습할 수 있다.']
   for s in parts+''')
exec(s)""")
p.write_text(s,encoding='utf8')
for a,z in [('checkdetail','checkrecord'),('releasedetail','releaserecord'),('matchcheck','matchrecord')]:
 s=Path(a+'.py').read_text(encoding='utf-8-sig').replace("Path('expanded')","Path('recorded')").replace('from checkdetail','from checkrecord').replace('if not f.name.startswith("15_"):','').replace("from lesson import *","from recordbook import *").replace("Path('../textbook_v5')","Path('recorded')" if a=='matchcheck' else "Path('../textbook_v5')")
 if a=='matchcheck':
  s=s.replace("def norm(s):return ''.join(s.split()).replace('−','-')","""def norm(s):
 a=''.join(s.split()).replace('−','-')
 for term in terms.values():a=a.replace('('+term.replace(' ','')+')','')
 return a""").replace("if norm(r)!=k+why:print('error',j,p.number+1,i,r[:50])","assert norm(r)==k+why,(j,p.number+1,i,r[:50])")
 if a=='releasedetail':s=s.replace("t=p.get_text()","t=p.get_text();counts['guide']+=int('그림 읽기' in t);counts['marked']+=int('녹음 전사  ' in t)")
 Path(z+'.py').write_text(s,encoding='utf8')

