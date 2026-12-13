from pathlib import Path
p=Path('assemble.py')
s=p.read_text(encoding='utf-8-sig').replace("+lines('lastfix.txt'):", "+lines('lastfix.txt')+lines('technical.txt'):")
s=s.replace("reviews={p:", """for key in [(1,41),(1,43),(1,44),(5,27),(6,8),(6,15),(6,17),(6,21),(6,24),(2,14),(2,23)]:add.pop(key,None)
for l in lines('example6.txt')[12:]:
 if '|' not in l:continue
 p,v=l.split('|',1)
 if int(p) in [3,5,6,7,9,10,15,17,19,23,24,27,28,29,33,34,36]:add.setdefault((7,int(p)),v)
reviews={p:""")
s=s.replace("if j==14:return '관련 구간  '+r[2]","if j==14:return '관련 구간  '+r[2]")
s=s.replace("if j in (9,10,11,12):\\n  g=", "if j in (9,10,11,12):\\n  g=")
s=s.replace('if not idx and len(','''if not idx and len(''')
s=s.replace("if (j,ps[0]) in [","if (j,ps[0]) in [(2,26),(5,3),(6,12),(1,8),")
s=s.replace("if j<14 and len(' '.join(parts))<215:", "if False:")
s=s.replace("if j==14:\\n   cj,cp", "if j==14:\\n   cj,cp")
s=s.replace("  groups[idx].append", """  if j==13 and p==27:parts=[v,'명시적 방식把공간 정보를 직접 사용한다. MosaicMem은 그 공간 정보를 활용하면서도 관련 패치를 어텐션으로 검색한다. 정적인 구조를 유지하고 움직이는 부분은 새로 그릴 여지를 남긴다는 점에서 두 측면을 함께 검토할 수 있다.'.replace('방식把','방식은 ')]
  groups[idx].append""")
p.write_text(s,encoding='utf8')
p=Path('revise.py');s=p.read_text(encoding='utf8')
s=s.replace('y=114+height+27','y=114+height+27').replace("if y<737:", "if y<737:")
s=s.replace("b.box(36,741,528,57,b.soft);b.t(50,762,word+'   /   '+ko,11,True,b.teal);b.t(50,783,meaning,11);break","top=min(y+10,740);b.box(36,top,528,57,b.soft);b.t(50,top+21,word+'   /   '+ko,11,True,b.teal);b.t(50,top+42,meaning,11);break")
s=s.replace("z=12.6","z=13.0 if len(' '.join(parts))>275 else 14.0").replace("348 if len(ps)==1","368 if len(ps)==1")
s=s.replace("if y>814:","if y>816:")
p.write_text(s,encoding='utf8')

