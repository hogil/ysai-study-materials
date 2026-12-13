import build as b
from pathlib import Path
groups=[[s.split('|') for s in l.splitlines()] for l in Path('exam.txt').read_text(encoding='utf-8-sig').strip().split('\n\n')]
b.start(15)
def head(label,title,sub,key):
 b.page(label);b.mark(title,key);b.t(36,80,title,20,True);b.t(36,106,sub,11,False,b.muted)
for o in range(0,12,2):
 head('PART I    /    복수 정답형','참인 보기를 모두 고르세요','선택한 참 보기 +1점, 거짓 보기 -1점  /  미선택 0점  /  각 문항 최저 0점',str(o))
 for k,g in enumerate(groups[o:o+2]):
  y=149+332*k;b.t(36,y,'문제  %02d'%(o+k+1),14,True,b.teal);b.t(385,y,'선택    ____________________',11,False,b.muted)
  for a,(_,s,_) in enumerate(g):
   y+=28;b.t(39,y,chr(65+a),11,True,b.teal);y=b.para(y,s[2:],11.5,486,70,limit=46)-8
  assert y<470+332*k,y
tf=[(j,b.data(j)[k-1],u) for j,k,u in [(1,7,6),(2,7,5),(3,4,6),(4,4,5),(5,3,5),(6,3,6),(7,5,5),(8,4,6),(9,5,6),(10,8,5),(11,7,6),(12,4,5),(13,6,5),(14,6,6)]]
for o in (0,7):
 head('PART II    /    참과 거짓','각 명제의 참과 거짓을 판단하세요','틀린 문장에서는 어느 부분을 고치면 참이 되는지도 생각해 보세요.','tf'+str(o))
 for a,(j,r,u) in enumerate(tf[o:o+7]):
  y=155+91*a;b.t(36,y,'%02d'%(a+o+1),12,True,b.teal);b.para(y,r[u],12,410,70,limit=73);b.t(499,y,'참  /  거짓',10,True,b.muted)
for o in range(0,12,2):
 head('PART I    /    해설','복수 정답형 해설','문항별 정답과 각 보기의 판단 근거입니다. 대괄호 안은 복습할 교재명입니다.','k'+str(o))
 for k,g in enumerate(groups[o:o+2]):
  y=147+337*k;correct=', '.join(chr(65+a) for a,(_,s,_) in enumerate(g) if s[0]=='O');b.t(36,y,'문제 %02d     정답   '%(o+k+1)+correct,14,True,b.teal)
  for a,(j,s,reason) in enumerate(g):
   y+=27;b.t(36,y,chr(65+a)+'   '+('참' if s[0]=='O' else '거짓'),11,True,b.teal if s[0]=='O' else b.rust);y=b.para(y,reason+'  ['+b.names[int(j)].replace('_',' ')+']',11.2,460,98,limit=46)-8
  assert y<474+337*k,y
for o in (0,7):
 head('PART II    /    해설','참과 거짓 해설','관련 교재의 제목과 설명을 함께 확인하세요.','tk'+str(o))
 for a,(j,r,u) in enumerate(tf[o:o+7]):
  y=145+94*a;b.t(36,y,'%02d    '%(a+o+1)+('참' if u==5 else '거짓'),12,True,b.teal if u==5 else b.rust);b.t(110,y,b.names[j].replace('_',' ')+'    /    '+r[1],10,True,b.muted,448);b.para(y+22,r[9] if u==5 else r[7],11,510,38,limit=65)
b.c.save()
