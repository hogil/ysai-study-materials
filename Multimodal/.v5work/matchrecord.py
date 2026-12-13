from recordbook import *
def norm(s):
 for k,v in changes.items():s=s.replace(k,v)
 a=''.join(s.split()).replace('−','-')
 for term in terms.values():a=a.replace('('+term.replace(' ','')+')','')
 return a
num=total=0
for j in range(1,16):
 bank={}
 if j<15:
  for r in b.data(j):
   for i in [5,6]:bank[norm(r[i])]=('참' if i==5 else '거짓',norm(r[9 if i==5 else 7]))
 else:
  for l in read('exam.txt').splitlines():
   if l:
    _,s,a=l.split('|');bank[norm(s[2:])]=('참' if s[0]=='O' else '거짓',norm(a))
 d=fitz.open(next(Path('recorded').glob(f'{j:02}_*.pdf')))
 for p in d:
  t=p.get_text()
  if '다음 중 참인 것을 모두 고르시오' not in t:continue
  num+=1
  q,key,a=re.split(r'(?m)^정답 +([\d, ]+)\n',t)
  opts=re.split(r'(?m)^\d\) +',q)[1:]
  reasons=re.split(r'(?m)^\d\) +',a)[1:]
  assert len(opts)==len(reasons)
  correct=[]
  for i,(o,r) in enumerate(zip(opts,reasons),1):
   total+=1
   k,why=bank[norm(o)]
   assert norm(r)==k+why,(j,p.number+1,i,r[:50])
   if k=='참':correct.append(i)
  assert correct==list(map(int,key.split(','))),(j,p.number)
print(num,total)
