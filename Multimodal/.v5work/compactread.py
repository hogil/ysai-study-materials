from sourceaudit import *
import fitz,sys
def src(w):
 if w!=8:return blocks(base(w))
 a=[l.strip() for l in base(w).read_text(encoding='utf8').split('---\n')[-1].splitlines() if l.strip()]
 return [(f'{i+1}행',' '.join(a[i:i+5])) for i in range(0,len(a),5)]
def doc(j):return fitz.open(next(Path('../textbook_v5').glob(f'{j:02}_*.pdf')))
if __name__=='__main__':
 for w in map(int,sys.argv[1:]):
  for j in ([5,6] if w==7 else [w-1]):
   print(' '.join(str(p.number+1)+p.get_text().splitlines()[2][:7] for p in doc(j) if '강의 해설' in p.get_text()))
  for i,(k,s) in enumerate(src(w)):
   ss=re.split(r'[.?!] ',s);v=max(ss,key=lambda z:len(set(z))*(1+sum(x in z for x in ('중요','예를','즉 ','왜냐','특징','여기서'))))
   print(i,s[:12],v[len(v)//2-10 if len(v)>20 else 0:len(v)//2+16])
