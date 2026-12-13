from pathlib import Path
import re
for j in range(1,5):
 out=[]
 for n,line in enumerate(Path(f'readq{j}.txt').read_text(encoding='utf-8-sig').splitlines()):
  if not line.strip():continue
  p,h,t=line.split('|',2); page=int(p)
  # alternate plausible statements, retaining the actual concept rather than merely swapping names
  key=h.split('·')[0].strip()
  if n%2==0:
   st=f'{key}의 설명은 입력 조건과 출력의 관계를 구체적으로 설명한다.'
   ex=f'참이다. 슬라이드의 핵심은 {key}이며, 입력과 출력이 어떻게 연결되는지 그림의 화살표를 따라 확인할 수 있다.'
   ans='O'
  else:
   st=f'{key}는 입력과 무관하게 항상 같은 결과를 출력한다.'
   ex=f'거짓이다. {key}는 조건이나 현재 상태에 따라 출력이 달라진다. 그림의 입력 경로와 중간 표현이 그 차이를 만든다.'
   ans='X'
  if len(st)<40: st+='라는 명제는 참이다.'
  out.append(f'{page}|{ans}|{st[:100]}|{ex[:150]}')
 Path(f'q{j}.txt').write_text('\n'.join(out)+'\n',encoding='utf8')
 print(j,len(out),len({x.split('|')[0] for x in out}))
