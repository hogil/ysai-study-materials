from moreCoreRender import *
import json,shutil
from openpyxl import load_workbook
from copy import copy
idx='00_Term_Index_and_Glossary.pdf'
detail=json.loads((root/'detail.json').read_text(encoding='utf8'))
d=fitz.open(root/idx)
def norm(s):return re.sub(r'\s+','',s.replace('−','-'))
assert len(d)==max(detail.values())
for k,n in detail.items():
 t=norm(d[n-1].get_text())
 assert norm(k) in t,(k,n)
 for lab,s in paras[k]:
  assert norm(s) in t,(k,n,s[:50])
nlink=0;seen=[]
for p in d:
 for l in p.get_links():
  n=l['page'];assert n>=0
  if l.get('file'):
   assert n<len(docs[int(l['file'][:2])])
  else:
   assert n<len(d)
   if p.number<12:
    k=flat[len(seen)]
    assert detail[k]==n+1,(k,n+1)
    seen.append(k)
  nlink+=1
 assert all(0<=box[0] and box[2]<601 and box[3]<850 for box in p.get_text('blocks')),(p.number,'bounds')
assert len(seen)==len(flat)
checked=0;bound=set()
for j,f in files.items():
 before=docs[int(j)]
 with fitz.open(root/f) as doc:
  assert len(doc)==len(before)
  for a,p in zip(before,doc):
   assert p.get_text().startswith(a.get_text()),(j,p.number)
   assert len(a.get_images())==len(p.get_images())
   for l in p.get_links():
    if l.get('file')!=idx:continue
    rect=l['from'];tx=p.get_text(clip=fitz.Rect(38,rect.y0-1,567,rect.y1+1))
    n=l['page']+1
    assert f'용어해설{n}쪽' in norm(tx),(tx,n)
    k=tx.split('   /   ')[0].split(' · ')[0].strip()
    assert k in detail and detail[k]==n,(k,n,tx)
    bound.add(k);checked+=1
assert bound==set(flat),(len(bound),set(flat)-bound)
print('checked',nlink,checked,len(d),sum(len(p.get_image_info()) for p in d))
wb=load_workbook(dest/'Evidence.xlsx')
ws=wb['문장별 검토'];choices=wb['우선 복습 선정 기준']
for r in range(2,choices.max_row+1):choices.cell(r,8).value=detail[choices.cell(r,1).value]
data=[];cached={}
for row in ws.iter_rows(min_row=2,values_only=True):
 if row[0] not in detail:data.append(row)
 elif row[5]:cached[row[0],norm(row[5])]=list(row)
for k in flat:
 ix=0
 for lab,t in paras[k]:
  for sentence in re.split(r'(?<=다\.)\s+',t):
   ix+=1
   row=cached.get((k,norm(sentence)),[k,0,0,'핵심 해설 보강' if k in priority else '정리','',sentence,'보충 해설','',''])
   row[1]=detail[k];row[2]=ix
   data.append(row)
styles=[copy(c._style) for c in ws[2]],[copy(c._style) for c in ws[3]]
ws.delete_rows(2,ws.max_row-1)
for i,row in enumerate(sorted(data,key=lambda r:(sortkey(r[0]),r[2])),2):
 ws.append(row)
 for cell,style in zip(ws[i],styles[i%2]):cell._style=copy(style)
 ws.row_dimensions[i].height=110 if row[8] else 78
ws.auto_filter.ref=ws.dimensions
guide=wb['읽는 법']
guide['A1']='현행 교재의 문장별 대조 목록입니다. 새 원리 설명과 사례는 보충 해설로 구분합니다. 기존 색인에서 제외한 일반어는 쪽수가 비어 있습니다.'
guide.append(['우선 복습 100개는 내용의 깊이를 보강했습니다. 원리와 적용 문단에는 개념을 설명하기 위한 계산과 가상 사례가 포함됩니다.'])
wb.save(root/'Evidence.xlsx')
assert load_workbook(root/'Evidence.xlsx',read_only=True).active.max_row==len(data)+1
print(len(data),'rows',len(priority),'core terms')

