from additional import *
from collections import Counter
import csv
pages={int(f.name[:2]):f for f in Path('../textbook_v5').glob('*.pdf') if 1<=int(f.name[:2])<=14}
txt={};entries={};counts=Counter()
for j,f in pages.items():
 with fitz.open(f) as d:
  for p in d:txt[j,p.number+1]=p.get_text()
with open('Lecture_Coverage.csv','w',encoding='utf-8-sig',newline='') as f:
 writer=csv.writer(f);writer.writerow(['주차','기본 전사 시작','대조 상태','단원','PDF 쪽','관련 본문','추가 설명'])
 for w in (2,3,4,5,7,8,9,10,11,12,13,14,15):
  entries[w]={}
  for k,raw in src(w):
   j,n=M[w,k];key=(w,k)
   status='해설 보강' if key in notes else '관련 주제' if n>0 else '진행·기타' if n==0 else '의미 불명'
   if n>0:
    text=txt[j,n];topic=text.splitlines()[2];ref='../textbook_v5/'+pages[j].name+'#page='+str(n)
    if key in notes:
     assert k in text,(key,j,n)
     assert notes[key][:6].replace(' ','') in text.replace(' ','').replace('\n',''),(key,j,n)
   else:topic=ref=''
   counts[status]+=1
   entries[w][k]=[status,ref,(f'{j:02}권 {n}쪽 · '+topic) if n>0 else '',notes.get(key,'')]
   writer.writerow([w,k,status,j if n>0 else '',n if n>0 else '',topic,notes.get(key,'')])
print(counts)
s=Path('navigator.py').read_text(encoding='utf8').replace('if j==15:continue','if j in (0,15):continue').replace('html="""','for w in data:data[w]["map"]=entries[w]\nhtml="""')
s=s.replace('왼쪽은 오인식이 포함된 전사 원문입니다. 오른쪽은 교재에 표시한 전사 시각과 가까운 페이지로, 같은 설명이라는 보장은 없습니다.','기본 전사의 오른쪽에 관련 본문과 보강 문장을 표시합니다. 관련 주제는 발언의 세부 내용 전체를 검증했다는 뜻이 아닙니다. 별도 음원 전사는 가까운 시각으로만 연결합니다.').replace('el(l,\x27div\x27,text);let near=', '''el(l,'div',text);
 if(v==='text'){
 const [status,url,label,note]=d.map[stamp];el(r,'small',status);
 if(url){let link=el(r,'a',label);link.href=url;link.target='_blank'}if(note)el(r,'div',note);
 return}
 let near=''').replace("m.value=d.audio?'v2':'text'","m.value='text'").replace(' <audio controls',' <select id="status"><option value="">전체 구간</option><option>해설 보강</option><option>관련 주제</option><option>진행·기타</option><option>의미 불명</option></select> <audio controls')
s=s.replace('const D=DATA;',"""const filter=document.querySelector('#status');filter.onchange=show;
const D=DATA;""").replace('if(!text.toLowerCase()',"""filter.disabled=v!=='text';if(v==='text'&&filter.value&&d.map[stamp][0]!==filter.value)return;if(!text.toLowerCase()""").replace("q.value='';m.options","filter.value='';q.value='';m.options")
exec(s)


