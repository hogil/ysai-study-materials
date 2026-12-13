from revise import *
import functools
def lines(f):return [x for x in Path(f).read_text(encoding='utf-8-sig').splitlines() if x.strip()]
def msg(v):return clean(v).replace('강의에서 강조한 핵심은 ','핵심은 ').replace('강의는 ','여기서는 ').replace('강의의 ','').replace('교수님의 ','').replace('교수의 ','').replace('→','→').replace('->','→').replace('강의에서는 ','')
fix={};add={}
for l in lines('fix.txt')+lines('lastfix.txt')+lines('technical.txt'):
 j,p,s=l.split(' ',2);fix[int(j),int(p)]=s.split('|',1)
for l in lines('add.txt'):
 j,p,s=l.split(' ',2);add[int(j),int(p)]=s
for j,pp in {1:[6,7,12,13,16,17,18,22,23,26,27,38,40,41,43,44,46,47,48,50,51,53,55,62],2:[5,6,8,10,11,14,23,25,26,28,30,32,34,41,42,47,48,49,54],5:[3,4,5,9,11,15,17,19,21,22,23,25,26,27,28,29,33,34],6:[8,9,13,15,17,21,23,24],8:[4,13,15,18,24,25,26,27,28,29,32,34]}.items():
 for l in lines(f'example{j}.txt'):
  if not l.split('|')[0].isdigit():continue
  p,v=l.split('|',1)
  if int(p) in pp:add.setdefault((j,int(p)),v.split(': ',1)[-1])
add[2,15]='시작점이 (0, 0), 목표가 (4, 2)라면 절반 시점의 입력은 (2, 1)이다. 정답 속도는 목표에서 시작점을 뺀 (4, 2)다. 모델이 (3, 3)을 내면 두 좌표의 오차는 -1과 1이다. 각각을 제곱해 더하면 2가 된다. 서로 반대인 오차가 상쇄되지 않도록 제곱하는 이유다.'
add[2,16]='실제로 생성할 때는 정답 사진이 없다. 처음에는 잡음과 시각만 모델에 넣고 나온 속도에 이동 시간 간격을 곱해 현재 값에 더한다. 이렇게 갱신된 지점을 다음 입력으로 사용한다. 학습 때 끝점을 사용한 것은 계산할 정답을 만들기 위해서다.'
add[6,18]='100개 무작위 트랙에서 V와 M을 함께 사용한 설정은 906 ± 21, V만 사용한 설정은 632 ± 251이다. 이 실험에서는 기억을 추가했을 때 평균이 274점 높았고 결과의 변동 폭도 작았다. 모든 환경에서 같은 수치만큼 오른다는 의미는 아니다.'
add[7,30]='시장 장면과 공놀이 장면을 각각 가로로 따라가며 처음, 2.5초, 5초에서 인물과 동물의 모양이 유지되는지 확인한다. 세로로 비교할 때는 같은 시점의 서로 다른 모델을 보게 된다. 정지 장면의 품질과 실제 생성 지연을 구분해야 한다.'
add[7,31]='서핑하는 수달은 파도와 몸의 운동이 연결되는지, 카멜레온은 배경과 몸의 경계가 남아 있는지 비교하자. 같은 5초 분량이라도 생성에 소요된 실제 시간은 출력 길이와 다르다.'
add[7,32]='한 행에서 학습 방식과 손실을 동시에 바꾸면 결과가 좋아져도 어느 변화의 공인지 확정할 수 없다. 손실이 같은 두 행에서 학습 방식을 먼저 비교한 뒤, 학습 방식이 같은 행에서 손실만 바꿔 보자. 표에서 Self-Forcing과 DMD의 조합이 좋은 결과를 보인 범위는 이 실험의 조건이다.'
add[8,14]='빨간 컵을 왼쪽으로 보내는 시연과 파란 컵을 오른쪽으로 보내는 시연만 보았다고 하자. 빨간 컵을 오른쪽으로 보내라는 요청은 색과 방향이 각각 익숙해도 그 조합은 새롭다. 이 빈 조합에서 성공하는 것이 조합 일반화의 증거다.'
add[8,35]='영상을 한 번 재생하면 미리 정해진 결과 하나만 확인한다. 강화학습에서는 같은 출발점에서 선택한 행동을 바꾸고 다른 결과를 받아야 한다. 영상 속 물체의 궤적을 목표로 쓰고 실제로 어떻게 반응하는지는 시뮬레이터에 맡기는 이유다.'
add[13,30]='표에서 카메라 정확도에는 특징을 직접 옮기는 방식이 유리하고, 화질과 움직임 지표에는 위치 정보를 조정하는 방식이 유리했다. 서로 강점이 다른 두 방식을 함께 쓰는 근거다.'
for key in [(1,41),(1,43),(1,44),(5,27),(6,8),(6,15),(6,17),(6,21),(6,24),(2,14),(2,23)]:add.pop(key,None)
for l in lines('example6.txt')[12:]:
 if '|' not in l:continue
 p,v=l.split('|',1)
 if int(p) in [3,5,6,7,9,10,15,17,19,23,24,27,28,29,33,34,36]:add.setdefault((7,int(p)),v)
reviews={p:l.split(' ',2) for p,l in enumerate(lines('review.txt')+lines('reviewlast.txt'),2)}
fix[13,3]=['생성 모델이 현실처럼 반응하려면','그림의 물리적 상호작용과 장면 기억은 따로 점검해야 한다. 공이 바닥에 닿자마자 궤적이 달라지는 것은 물리 변화다. 잠시 가려졌다가 다시 나타난 공이 같은 색과 크기를 유지하는 것은 과거 정보를 보존하는 문제다.']
fix[2,51]=['Fake Pair와 Real Pair의 출발점','왼쪽은 임의의 잡음에서 출발해 모델이 생성한 그림과 짝을 짓는다. 오른쪽은 실제 데이터의 그림을 먼저 고른 뒤 역방향으로 대응하는 잡음을 찾는다. 앞쪽에는 생성기의 오차가 남고 뒤쪽에는 역으로 찾은 시작점이 얼마나 정확한가라는 문제가 남는다.']
fix[2,52]=['원래 Reflow에서 문제가 이어지는 경로','빨간 상자의 시작점은 정규분포에서 뽑은 잡음이고 도착점은 기존 모델이 만든 결과다. 이 두 점의 차이가 새 학습의 정답이 된다. 모델이 특정 유형의 그림을 빠뜨렸다면 이 쌍만으로 계속 재학습해도 누락된 유형을 보충하기 어렵다.']
fix[2,53]=['Conic Reflow에서 원뿔이 나타나는 이유','실제 사진에 대응하는 잡음을 한 점 찾은 뒤 그 근처로 출발점을 조금씩 바꾼다. 그림의 여러 선은 이웃한 출발점들에서 같은 실제 그림으로 향한다. 구면 보간으로 잡음의 방향을 조절하며 한 쌍만 학습할 때보다 넓은 영역에 실제 데이터의 학습 신호를 제공한다.']
fix[7,31]=['재생 속도와 화면 품질을 구분하기','화면의 x150 slow는 속도 차이를 전달하기 위한 비교 표시다. 정지된 한 장에서는 실제 지연 시간을 잴 수 없으므로 앞의 속도 표와 함께 확인한다. 영상이 선명한가, 첫 화면이 얼마나 빨리 나오는가, 이후 몇 장씩 생성하는가는 서로 다른 질문이다.']
fix[1,5]=['실제 사진과 생성 결과를 구분할 수 있을까?','한 장씩 보면서 실제 사진이라고 판단한 근거를 생각해 보자. 선명한 털이나 사실적인 빛은 자연스러움의 단서지만 촬영됐다는 증거는 아니다. 학습 데이터의 시각적 패턴을 잘 반영하면 실제로 일어난 적 없는 장면도 그럴듯하게 만들 수 있다.']
fix[6,25]=['환경을 모사하는 부분과 행동하는 부분','그림에서 V와 M은 각각 관측을 압축하고 과거 정보를 바탕으로 다음 상태를 예측한다. 이를 합친 내부 환경에서 C가 행동을 고른다. 현실로 옮겼을 때도 성공하는지는 별도로 검증해야 한다.']
@functools.lru_cache(None)
def singles(j):
 out={}
 for f in [f'extra{j}.txt',f'final{j}.txt']:
  if Path(f).exists():
   for l in lines(f):
    p,h,r,v=l.split('|',3);out[int(p)]=[h,r,msg(v)]
 if j in (3,4):
  for l in lines(f'own{j}.txt'):
   p,hv=l.split(' ',1);h,v=hv.split('|');out[int(p)]=[h,'',v]
 for (ch,p),(h,v) in fix.items():
  if ch==j:out[p]=[h,'',v]
 if j==14:
  for p,(ch,no,hv) in reviews.items():
   h,v=hv.split('|');out[p]=[h,'',v]
 return out
def position(j,p,rows):
 return next((k for k,r in enumerate(rows) if p in r[0]),manual.get((j,p),0))
def getref(j,p,r,ref):
 if j==7:return r[2]
 if j==14:return '관련 구간  '+r[2]
 if re.search(r'\d:\d\d',ref):return ref
 if ':' in r[2]:return '관련 구간  '+r[2]
 return 'PPT p.'+str(p)
def every(j,rows):
 if j in (9,10,11,12):
  g=grouped(j,rows)
  for group in g:
   for ps,h,ref,parts,idx in group:
    if not idx and len(' '.join(parts))<220:
     for nums,title,rf,v in notes(j):
      if nums[0]==ps[0]:parts.append(v.split('|')[0]);break
  return g
 groups=[[] for _ in rows];d=singles(j);shared={};used=set()
 for ps,h,ref,v in notes(j):
  ps=[p for p in ps if p not in b.skip[j]]
  if not ps:continue
  if (j,ps[0]) in [(2,26),(5,3),(6,12),(1,8),(5,6),(2,19),(3,9),(3,11),(14,24),(14,21),(1,28),(1,31)]:continue
  candidates=[p for p in ps if (j,p) not in add and p in d]
  if candidates:
   p=min(candidates,key=lambda p:len(d[p][2]));shared[p]=msg(v.split('|')[0])
 for p in range(1,len(glob.glob(str(j)+'_*.jpg'))+1):
  if p in b.skip[j]:continue
  idx=position(j,p,rows);r=rows[idx];h,ref,v=d[p];parts=[v]
  if (j,p) in add:parts.append(add[j,p])
  elif p in shared:parts.append(shared[p])
  if j==14:
   cj,cp,_=reviews[p];cj=int(cj);cp=int(cp)
   text=detailed(cj)[cp][2][0] if 9<=cj<=12 else singles(cj)[cp][2]
   if len(' '.join(parts))<225:parts.append(text)
  if False:
   ex=next((a.split('|')[0] for pp,hh,rr,a in notes(j) if p in pp and len(pp)==1),None)
   if ex and msg(ex) not in parts:parts.append(msg(ex))
  rr=next((rr for pp,hh,rr,vv in notes(j) if p in pp and ':' in rr),None)
  if not ':' in ref and rr and j not in (14,7):ref=rr
  if j==7 and p in (3,4,5):ref='W8 본문 1~15번째 줄 (빈 줄 제외)'
  else:ref=getref(j,p,r,ref)
  if j==13 and p==27:parts=[v,'명시적 방식把공간 정보를 직접 사용한다. MosaicMem은 그 공간 정보를 활용하면서도 관련 패치를 어텐션으로 검색한다. 정적인 구조를 유지하고 움직이는 부분은 새로 그릴 여지를 남긴다는 점에서 두 측면을 함께 검토할 수 있다.'.replace('방식把','방식은 ')]
  groups[idx].append(([p],msg(h),ref,parts,0))
 return groups
if __name__=='__main__':
 for j in range(1,15):
  g=every(j,b.data(j));print(j,len(g),sum(map(len,g)),[a for a,z in enumerate(g) if not z],min(len(' '.join(d[3])) for z in g for d in z))


