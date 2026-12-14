from audited import *
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Alignment,Font,PatternFill
from openpyxl.utils import get_column_letter
import shutil
d=fitz.open('verified.pdf');assert len(d)==66
norm=lambda s:re.sub(r'\s','',s.replace('−','-'))
for i,g in enumerate(groups):
 p=d[12+i];txt=norm(p.get_text())
 for k in g:
  assert all(norm(t) in txt for t in content[k]),k
 assert len(p.get_images())==1
 assert max(x[3] for x in p.get_text('blocks'))<p.rect.height
assert not any(k in ''.join(p.get_text() for p in list(d)[:12]).splitlines() for k in ['Seed','Parameter'])
for p in d:
 for l in p.get_links():
  assert 0<=l['page']<len(docs[int(l['file'][:2])] if 'file' in l else d)
print(sum(len(p.get_links()) for p in d),Counter(r[3] for r in audit),Counter(r[6] for r in audit if r[3]!='색인 제외'))
wb=Workbook();ws=wb.active;ws.title='문장별 검토'
ws.append(['영문 용어','해설 쪽','문장','처리','기존 문장','반영한 문장','대조 분류','관련 자료 위치','대조한 구간 발췌'])
for r in sorted(audit,key=lambda x:(sortkey(x[0]),x[2])):
 if r[3]=='색인 제외':r[6]='일반어 정리'
 if r[7].startswith(('T','V','P')):
  r[7]={'T':'전사 W','V':'전사 v2 W','P':'PPT W'}[r[7][0]]+r[7][1:]
 ws.append(r)
ws.freeze_panes='B2';ws.auto_filter.ref=ws.dimensions
for i,w in enumerate([30,10,8,14,51,51,16,28,76],1):ws.column_dimensions[get_column_letter(i)].width=w
for i,row in enumerate(ws,1):
 ws.row_dimensions[i].height=26 if i==1 else 105
 for c in row:
  c.alignment=Alignment(wrap_text=True,vertical='center')
  c.font=Font(name='맑은 고딕',size=10,bold=i==1,color='FFFFFF' if i==1 else '172C3D')
  c.fill=PatternFill('solid',fgColor='135E63' if i==1 else ('EDF6F6' if i%2 else 'FFFFFF'))
guide=wb.create_sheet('읽는 법')
guide.column_dimensions['A'].width=120
for t in ['문장별 검토는 기존 해설 1,131개와 추가 항목을 포함합니다.','전사 대조와 강의자료는 해당 설명을 검토한 관련 구간입니다. 문장 전체가 그대로 인용되었다는 뜻은 아닙니다.','전사 v2는 같은 주차의 추가 전사입니다. W8은 원문에 시각이 없어 행 번호를 사용합니다.','보충 해설은 강의의 직접 근거를 확정하기 어려운 정의, 예시 또는 추론입니다.','일반어 정리는 독립 색인에서 제외한 항목입니다. 일부 용어는 다른 기술의 원리를 설명하는 문장에 등장합니다.','강의 전사에는 음성 인식 오류가 남아 있습니다. PPT 쪽수는 원본 기준이며 PDF의 해설 쪽수와 다릅니다.']:
 guide.append([t])
wb.save('Evidence.xlsx');assert load_workbook('Evidence.xlsx',read_only=True).active.max_row==len(audit)+1
