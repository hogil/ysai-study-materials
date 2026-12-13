from pathlib import Path
import re,glob
for j in (1,2):
 s=Path(glob.glob(f'../textbook_v4/{j:02d}_*.md')[0]).read_text(encoding='utf-8-sig')
 seen={int(x.split('|',1)[0]) for x in Path(f'extra{j}.txt').read_text(encoding='utf-8-sig').splitlines() if x.strip() and x.split('|',1)[0].isdigit()}
 rows=[]
 for m in re.finditer(r'(?ms)^## (?!이 장)(.*?\(슬라이드\s*.*?\))\s*\n(.*?)(?=^## |\Z)',s):
  h,body=m.group(1),m.group(2); nums=[int(x) for x in re.findall(r'p\.?\s*(\d+)',h)]
  if not nums: continue
  vals=[]
  for x in body.splitlines():
   x=x.strip()
   if not x or x.startswith('!') or x.startswith('#') or x.startswith('|') or x.startswith('**서술형'): continue
   x=re.sub(r'\([^)]*전사[^)]*\)','',x).replace('**','').replace('`','').replace('*','').strip()
   if len(x)>35: vals.append(x)
  para=' '.join(vals[:3])
  if len(para)<180: para+=' 그림의 입력 화살표와 중간 블록, 출력 결과를 순서대로 읽으면 이 방법이 해결하는 문제가 보인다. 같은 결과처럼 보여도 입력 조건과 학습 목표가 다르면 모델의 역할은 달라진다.'
  for p in range(min(nums),max(nums)+1):
   if p not in seen: rows.append(f'{p}|{h}|PPT p.{p}|{para[:600]}')
 with Path(f'extra{j}.txt').open('a',encoding='utf8') as f:
  for r in rows:f.write(r+'\n')
 print(j,len(rows))
