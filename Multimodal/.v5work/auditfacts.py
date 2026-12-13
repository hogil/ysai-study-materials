from emphbook import *
new={}
for ff in Path('.').glob('facts*.txt'):
 for l in read(ff).splitlines():
  if not l.strip() or ff.name=='facts134.txt':continue
  k,v=l.split('|',1);key=tuple(map(int,k.split()));key=key+(0,)*(3-len(key));new[key]=v
for j in range(1,15):
 miss=[];dup=[]
 for g in every(j,b.data(j)):
  for (p,),h,r,t,i in g:
   if (j,p,i) not in new:miss.append(p);continue
   a=new[j,p,i]
   if a in ''.join(t)+additions.get((j,p),'')+plus.get(f'{j} {p}',''):dup.append(p)
 print(j,'missing',len(miss),'dup',len(dup))


