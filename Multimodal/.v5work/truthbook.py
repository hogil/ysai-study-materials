from recordbook import *
import recordbook as rb
from additional import M,notes
import re
stage=Path('truth');stage.mkdir(exist_ok=True);e.stage=x.stage=rb.stage=stage
by_page=collections.defaultdict(list)
for (w,k),v in notes.items():
 by_page[M[w,k]].append((w,k,v))
def insertnotes(y):
 for w,k,v in by_page[b.i,b.n]:
  dense.add((b.i,b.n))
  b.t(40,y,'녹음 전사  ·  W'+str(w)+'  '+k+('  (CLOVA)' if w>=12 else ''),10,True,b.rust)
  y=b.para(y+17,v,10.9)+7
 return y
op[8,1]='UniPi는 영상의 상태 변화를 계획에 사용하므로 task마다 별도의 reward function을 설계할 필요가 없다.'
op[8,2]='초기 장면은 각 시점이 참고할 공통 조건이다. 미래 프레임의 픽셀은 별도로 생성되므로 물체와 로봇 팔이 움직일 수 있다.'
op[8,7]='생성된 비디오는 움직임을 제안하고, 재구성한 simulator는 선택한 action에 따른 접촉과 충돌의 물리적 피드백을 제공한다.'
op[8,8]='물체의 자세(pose)가 부정확하면 시뮬레이터에서 표면 위치와 접촉 시점이 달라지므로 안정적으로 자세를 추정할 수 있는 영상이 필요하다.'
s=rb.s.split(" b.mark('복수 선택 연습'")[0]+' save()\n'
s=s.replace("+['복수 선택 연습과 풀이']",'').replace(" for k,t in enumerate([r[1]"," y=insertnotes(y)\n for k,t in enumerate([r[1]")
s=s.replace('   more=new[j,p,idx]','   y=insertnotes(y)\n   more=new[j,p,idx]')
s=s.replace("  y=b.para(y,body)+6", """  if j==8 and k==7:
   b.t(40,y,'PPT   20    /    물체 이동 계획과 실제 로봇 실행',10,True,b.teal)
   y=pic(y+9,'8_20.jpg')
   y=b.para(y,'왼쪽의 여러 과제에서 이동할 물체를 찾고, 오른쪽의 World Model과 실제 환경의 결과를 비교한다. 화면에서 목표 궤적을 만드는 단계와 물체에 접촉해 그 움직임을 실현하는 단계에는 서로 다른 정보가 필요하다.',11)+6
  y=b.para(y,body)+6""")
s=s.replace("  y=b.para(y,ans)+6","  y=b.para(y,ans)+6\n  y=insertnotes(y)")
s=s.replace("   y=page('강의 해설',h+", "   y=page('강의 해설',h+")
s=s.replace("  b.t(36,y,f'PPT   {p}","  if j==8 and k==7:p=20\n  b.t(36,y,f'PPT   {p}",1)
s=s.replace("   b.t(40,y,'PPT   20    /    물체 이동 계획과 실제 로봇 실행',10,True,b.teal)\n   y=pic(y+9,'8_20.jpg')\n",'')
exec(s)
def factsbook():
 b.names[15]='Key_Facts';b.titles[15]='기말 핵심 문장'
 start(15)
 for a,g in enumerate(read('summaryfacts.txt').split('\n\n')):
  y=page('핵심 문장', ['생성 모델과 시각 인식','월드 모델과 물리적 행동','소리·이미지·언어의 연결','로봇 행동과 장기 기억'][a])
  for l in g.splitlines():
   if re.match(r'^\d\d   ',l):
    b.mark(l,'k'+l[:2]);b.box(36,y-9,528,26,b.soft);b.t(45,y+9,l,12.3,True,b.teal);y+=36
   else:
    b.t(39,y,'•',10,True,b.teal)
    y=origpara(y,l,11.5,506,54)+5
  end(y)
 save()
if __name__=='__main__':
 import sys
 for j in map(int,sys.argv[1:]):
  if j==15:factsbook()
  else:chapter(j)


