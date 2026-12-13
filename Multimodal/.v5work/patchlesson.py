from pathlib import Path
p=Path('lesson.py');s=p.read_text(encoding='utf-8-sig')
s=s.replace('for i in range(0,n,2):\n  ids=', 'for i in range(0,n,2):\n  ids=')
a=s.index(' for i in range(0,n,2):');z=s.index('   items.append',a)
s=s[:a]+''' blocks=[2]*(n//2)+[1]*(n%2)
 counts=blocks.copy()
 if n%2:counts[-2],counts[-1]=1,2
 else:counts[:2]=[1,3]
 pos=0;neg=2
 for i,(ntrue,nfalse) in enumerate(zip(blocks,counts)):
  ids=[(m,True) for m in range(pos,pos+ntrue)]+[(m%n,False) for m in range(neg,neg+nfalse)]
  assert len(set(m for m,_ in ids))==len(ids)
  pos+=ntrue;neg+=nfalse;items=[]
  for m,ok in ids:
   r=rows[m]
'''+s[z:]
s=s.replace('multi(i//2+1,items)','multi(i+1,items)').replace('pos=0;neg=2','pos=0;neg=3 if n%2==0 else 2')
s=s.replace("extra=plus.pop(f'{j} {p}',None)","""extra=plus.pop(f'{j} {p}',None)
   if (j,p)==(2,11):
    extra+=' 예를 들어 1초 동안 위치 2에서 8까지 직선으로 일정하게 움직이면 0.5초의 위치는 5이고 속도는 초당 6이다. 학습할 때는 위치 5와 시각 0.5를 주고 속도 6을 맞히게 한다. 생성할 때는 도착점을 모르므로 예측한 속도로 0.1초만큼 전진해 5.6으로 옮긴 뒤 그 자리에서 속도를 다시 묻는다.'""")
p.write_text(s,encoding='utf-8')

