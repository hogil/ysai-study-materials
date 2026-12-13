exec(open('indexfinish.py',encoding='utf-8-sig').read().split('for j,file in files.items()')[0])
from collections import defaultdict,Counter
import shutil
orig=Path('beforeGloss');out=Path('withGloss')
orig.mkdir(exist_ok=True);out.mkdir(exist_ok=True)
for f in files.values():
 if not (orig/f).exists():shutil.copy2(dest/f,orig/f)
G=defaultdict(list)
for line in """1.17|입력과 출력으로 구별하기|고양이 사진 한 장을 넣고 ‘고양이’의 확률을 얻는다면 판별이다. 반대로 ‘고양이’라는 조건과 서로 다른 잡음에서 자세와 배경이 다른 사진을 얻는다면 조건부 생성이다. 같은 이름에 여러 사진이 대응하므로 생성기는 정답 사진 하나를 외우는 것만으로 이 다양성을 설명할 수 없다.
2.21|한 위치에 정답 속도가 두 개라면|같은 위치와 시각을 지나는 두 경로의 속도가 각각 +2와 −1이고 두 경로를 같은 확률로 관측한다고 하자. 모델이 +0.5를 예측할 때 두 제곱 오차의 평균이 가장 작다. 학습 때는 개별 경로의 속도만 알려 줘도 반복해서 오차를 줄이는 동안 이 평균을 배운다. 생성 때는 목표 사진 없이 현재 위치와 시각으로 속도를 구한다.
2.46|네 점으로 보는 분포 보존|출발점 네 개가 각각 A, B, C, D에 한 번씩 도착하다가 재연결 후 B, A, D, C에 한 번씩 도착해도 도착점별 빈도는 같다. 반면 첫 출발점의 짝은 A에서 B로 달라졌다. 따라서 분포 보존만으로 원본과 편집본의 개별 대응까지 보장할 수 없다.
3.3|녹음 전사 W4 00:00  ·  RGB에서 영상으로|가로 640, 세로 480인 RGB 사진은 각 위치에 빨강·초록·파랑 값이 있어 640 × 480 × 3개의 값이 필요하다. 30프레임이면 원본 값이 30배가 된다. 공간을 압축하면 처리할 값은 줄지만, 같은 물체가 다음 프레임의 어느 위치로 옮겨 갔는지는 시간 정보로 따로 연결해야 한다.
4.29|같은 특징이 언제 도움이 되는가|물체의 윤곽은 깊이가 갑자기 변하는 경계이면서 영역을 나눌 단서가 될 수 있다. 두 과제가 같은 윤곽 특징을 개선하면 공동 학습의 이점이 생긴다. 반대로 한 과제에서 무시해도 될 색 차이가 다른 과제의 정답을 좌우할 수 있다. 그래서 평균 점수와 과제별 점수를 함께 봐야 한다.
5.15|상호작용을 확인하는 방법|같은 출발 장면을 두 번 보여 주고 한쪽에서만 왼쪽 이동 키를 누른다. 두 영상 모두 자연스러워도 입력과 무관하게 똑같이 전진한다면 조작에 반응했다고 보기 어렵다. 입력에 맞춰 화면이 변하고 다음 조작 전에 그 결과를 볼 수 있어야 사용자가 경로를 수정할 수 있다.
6.20|관측에서 제어까지|현재 화면에서 공이 중앙에 있다는 사실은 시각 인코더가 포착한다. 직전에 공이 왼쪽에 있었는지 오른쪽에 있었는지는 기억 상태가 담는다. 제어기는 이 둘을 함께 읽고 어느 쪽으로 움직일지 결정한다. 현재 화면이 같아도 과거가 다르면 행동이 달라지는 이유다.
7.11|두 번째 프레임에서 생긴 오차|정답 영상에서 공이 1, 2, 3번 칸을 지난다고 하자. Teacher Forcing에서는 두 번째 위치를 잘못 예측해도 세 번째 위치를 배울 때 정답 2번 칸을 본다. 실제 생성에서는 잘못 만든 두 번째 화면을 다시 읽는다. 이 입력 차이가 길게 생성할수록 오차가 누적되는 원인 중 하나다.
8.33|물체가 미끄러진 거리를 해석하기|생성 영상에서 컵이 멀리 밀렸다면 큰 힘을 받았을 수도 있고 바닥의 마찰이 작았을 수도 있다. 영상 하나로 둘을 유일하게 정할 수는 없다. 먼저 컵의 위치와 회전을 안정적으로 추적하고, 시뮬레이터의 운동이 관측과 맞도록 물리 속성을 조정한다. 이후 새로운 행동에 대한 피드백은 그 환경에서 계산한다.
9.24|두 예측을 빼는 이유|입력 영상과 잡음 수준은 그대로 두고 소리 경로만 바꾼다. 두 예측에서 공통으로 나타나는 배경 변화는 뺄셈에서 약해지고, 박수 소리가 날 때 두 손을 모으는 움직임처럼 오디오에 민감한 차이가 남는다. 이 차이를 더 반영하면 소리와 동작의 시점이 가까워질 수 있다. 강도를 지나치게 키우면 동작이 과장될 수도 있다.
10.17|개수 질문에서 학습과 입력의 역할|이미지 전체와 ‘개가 있다’라는 문장의 유사도가 높아도 두 마리와 세 마리를 구별했다는 뜻은 아니다. LLaVA의 투영기는 여러 위치의 시각 특징을 LLM이 읽을 수 있는 벡터로 바꾼다. 지시 학습 단계에서는 질문과 정답을 이용해 투영기와 LLM을 함께 조정한다. 위치 단서를 남기는 구조와 그 단서를 숫자 답변에 쓰도록 하는 학습이 함께 작용한다.
11.25|학습과 실행을 구별하는 기준|학습 중 미래 카메라 화면과 로봇 팔의 이동량을 둘 다 맞히도록 손실을 계산하면 공동 학습이다. 실행할 때 이동량만 출력해도 이 학습 효과는 남을 수 있다. 실행 중 미래 화면까지 함께 생성하는지를 알아보려면 추론 경로의 출력 화살표를 확인한다.
12.30|복원 오차와 보상의 차이|컵의 손잡이 방향이 압축 과정에서 사라지면 디코더가 원래 시각 특징을 되살리기 어렵다. 이 차이가 첫 단계의 학습 신호다. 하지만 특징을 잘 복원해도 컵을 잘 잡는다는 보장은 없다. 이후에는 실제로 어떤 행동이 높은 누적 보상으로 이어지는지 경험으로 배워야 한다.
13.25|다시 방으로 돌아왔을 때|카메라가 돌아서면 책상은 최근 화면에서 사라진다. 과거 패치를 새 카메라 시점에 맞춰 가져오면 책상의 색과 위치를 추정할 근거가 생긴다. 새 시점에서는 의자가 책상 일부를 가릴 수 있으므로 현재 영상 토큰이 기억을 참고하며 보이는 부분을 다시 생성한다.
14.47|CFG와 ASG의 공통 계산|기준 예측을 b, 조건을 반영한 예측을 c라고 두면 b + s × (c − b)에서 s가 0일 때는 기준 예측, 1일 때는 조건 예측이 된다. 1보다 크면 조건이 만든 차이를 연장한다. CFG에서는 조건을 비운 경로가 기준이고, 여기서 다룬 ASG에서는 오디오 교차 어텐션을 우회한 경로가 기준이다.""".splitlines():
 p,t,s=line.split('|');G[tuple(map(int,p.split('.')))].append((t,s,0))
T={}
for v,f in files.items():
 with fitz.open(orig/f) as d:
  for p in d:T[int(v),p.number+1]=p.get_text()
for i,k in sorted(enumerate(keys),key=lambda z:len(D[z[1]][3])):
 en,ko,s,refs=D[k]
 def rank(r):
  a=tuple(r);h=T[a];return (len(G[a])*3+(r[0]==14)*3-2*(k.lower() in h.lower())-(ko in h)-3*(k.lower() in h.splitlines()[2].lower()))
 a=tuple(min(refs,key=rank));G[a].append((en+'   /   '+ko,s,13+i//6))
for a,prefix in [((10,17),'LLaVA'),((11,25),'Joint Training'),((2,21),'Conditional Flow Matching')]:
 g=G[a];t,s,n=next(x for x in g if x[0].startswith(prefix));g.remove((t,s,n))
 g[0]=(t,g[0][1],n)
print(len(G),max(map(len,G.values())),Counter(j for j,n in G))
ix='00_Term_Index_and_Glossary.pdf'
for v,f in files.items():
 d=fitz.open(orig/f);b.i=int(v);b.c=b.canvas.Canvas('strip.pdf');items=[]
 for p in d:
  b.n=p.number+1;g=G[b.i,b.n]
  if not g:continue
  h=p.rect.height;sz=11.3;items.append((p.number,h,[]))
  def size():return sum(34+len(b.wrap(s,sz,518))*sz*1.42 for t,s,n in g)+12
  while size()+h>1795 and sz>10:sz-=.2
  H=round(size()+.5);assert h+H<1800,(v,b.n,H,h)
  b.H=H;b.c.setPageSize((600,H));y=22
  for t,s,n in g:
   b.box(38,y-17,524,20,'#E8F4F4' if n else '#F9EDE1')
   b.t(44,y-3,t,11.2,True,b.teal if n else b.rust,413 if n else 510)
   if n:
    b.t(474,y-3,f'용어 해설  {n}쪽',9.4,True,b.teal,84)
    items[-1][2].append((y,n))
   y+=17
   for l in b.wrap(s,sz,518):b.t(41,y,l,sz,False,b.ink,518);y+=sz*1.42
   y+=17
  b.c.showPage()
 b.c.save()
 with fitz.open('strip.pdf') as strips:
  for sp,(i,h,ls) in zip(strips,items,strict=True):
   p=d[i];end=h+sp.rect.height;p.set_cropbox(fitz.Rect(0,0,600,end))
   p.show_pdf_page(fitz.Rect(0,h,600,end),strips,sp.number)
   for y,n in ls:p.insert_link({'from':fitz.Rect(468,h+y-17,560,h+y+3),'kind':fitz.LINK_GOTOR,'file':ix,'page':n-1,'to':fitz.Point(0,0),'zoom':0})
 d.save(out/f,garbage=3,deflate=True);d.close()


