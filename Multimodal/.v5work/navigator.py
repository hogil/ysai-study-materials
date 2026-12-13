from sourceaudit import *
from html import escape
import fitz,json
def seconds(s):
 n=0
 for z in s.split(':'):n=n*60+int(z)
 return n
data={}
for w in [2,3,4,5,*range(7,16)]:
 p=base(w)
 if w==8:
  lines=[l.strip() for l in p.read_text(encoding='utf8').split('---\n')[-1].splitlines() if l.strip()]
  rows=[(str(i+1)+'행',' '.join(lines[i:i+5])) for i in range(0,len(lines),5)]
 else:rows=blocks(p)
 data[w]={'text':rows,'src':'../'+str(p.relative_to('..')).replace('\\','/'),'pages':[]}
 if w>=12:
  f=next(p.parent.rglob('*v2.md'))
  audio=next(z for z in p.parent.iterdir() if z.suffix.lower() in ('.mp3','.m4a'))
  data[w].update(audio='../'+str(audio.relative_to('..')).replace('\\','/'),v2=blocks(f))
for f in sorted(Path('../textbook_v5').glob('*.pdf')):
 j=int(f.name[:2])
 if j==15:continue
 w=j+1 if j<=4 or j>=6 else 7
 for p in fitz.open(f):
  t=p.get_text()
  if '강의 해설' not in t:continue
  a=t.splitlines();cap=a[3]; ref=re.findall(r'(?:\d:)?\d\d:\d\d',cap)
  if w==8:ref=[re.search(r'본문\s*(\d+)',cap)[1]] if '본문' in cap else []
  key='v2' if w>=12 and '음원 전사 기준' in cap else 'text'
  if w==13 and 'CLOVA' not in cap:key='v2' if 20<=int(re.search(r'PPT\s+(\d+)',cap)[1])<=25 else 'text'
  data[w]['pages'].append(['../textbook_v5/'+f.name+'#page='+str(p.number+1),f'{j:02}단원 {p.number+1}쪽 · '+a[2],cap,key,seconds(ref[0]) if ref else -1])
assert sum(len(r['pages']) for r in data.values())==545
html="""<!doctype html><html lang="ko"><meta charset="utf-8"><title>Multimodal 강의 대조</title>
<style>body{background:#f5f7fb;color:#142941;margin:0;font:16px/1.75 'Malgun Gothic',sans-serif}header{background:white;border-bottom:1px solid #ccd6db;position:sticky;top:0;padding:13px 4%}select,input,button{font:inherit;border:1px solid #aac3c5;padding:4px 10px;border-radius:6px;background:white;color:#006f68}main{max-width:1120px;margin:auto;padding:16px}article{background:white;display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:25px;padding:18px;margin:10px 0}a,b{color:#006f68}small{display:block;color:#486578}a{display:block;text-decoration:none}audio{height:34px;vertical-align:middle;max-width:100%}button{cursor:pointer}aside{border-left:2px solid #e5eeee;padding-left:18px}aside a{margin:9px 0} @media(max-width:740px){article{display:block}header{position:static}}</style>
<header><b>Multimodal　강의 대조</b>　<select id="week"></select> <select id="mode"><option value="text">기본 전사</option><option value="v2">음원 전사</option></select> <input id="search" placeholder="선택한 전사에서 검색"> <audio controls id="player" preload="none"></audio>
<small id="summary"></small></header><main><small>왼쪽은 오인식이 포함된 전사 원문입니다. 오른쪽은 교재에 표시한 전사 시각과 가까운 페이지로, 같은 설명이라는 보장은 없습니다. 8주차는 빈 줄을 뺀 본문 행 번호입니다. 기본 전사와 음원의 시작점이 달라 음원 전사에서만 시각을 눌러 재생할 수 있습니다.</small><a id="origin" target="_blank">기본 전사 파일 열기</a><section></section></main><script>
const D=DATA;
const [w,m,q,a,summary,origin,box]=['#week','#mode','#search','#player','#summary','#origin','section'].map(s=>document.querySelector(s));
Object.keys(D).forEach(k=>w.add(new Option(k+'주차',k)));
function pos(s){return s.split(':').reduce((n,v)=>60*n+parseInt(v),0)}
function el(p,k,s){let t=document.createElement(k);t.textContent=s;p.append(t);return t}
function show(){
 const d=D[w.value],v=m.value,rows=d[v];let count=0;box.replaceChildren();
 rows.forEach(([stamp,text])=>{if(!text.toLowerCase().includes(q.value.toLowerCase()))return;count++;
 let art=el(box,'article',''),l=el(art,'div',''),r=el(art,'aside',''),sec=pos(stamp);
 if(v==='v2')el(l,'button',stamp+' 재생').onclick=()=>{a.currentTime=sec;a.play()};else el(l,'b',stamp);
 el(l,'div',text);let near=d.pages.filter(x=>x[3]===v&&x[4]>=0&&Math.abs(x[4]-sec)<=(w.value==='8'?20:150)).sort((x,y)=>Math.abs(x[4]-sec)-Math.abs(y[4]-sec)).slice(0,3);
 el(r,'small',near.length?'가까운 전사 위치의 교재':'이 시간대에 직접 표시된 교재 없음');
 near.forEach(x=>{let link=el(r,'a',x[1]);link.href=x[0];link.target='_blank';el(r,'small',x[2])})});
 summary.textContent=count+' / '+rows.length+' 구간 · '+d.pages.length+'개 강의 해설'+(d.audio?' · 별도 음원 있음':' · 기본 전사만 있음')
}
function setup(){let d=D[w.value];q.value='';m.options[1].disabled=!d.audio;m.value=d.audio?'v2':'text';a.pause();a.hidden=!d.audio;if(d.audio)a.src=d.audio;else a.removeAttribute('src');origin.href=d.src;show()}
w.onchange=setup;m.onchange=()=>{a.pause();q.value='';show()};q.oninput=show;setup();
</script></html>"""
Path('Lecture_Reference.html').write_text(html.replace('=DATA;', '='+json.dumps(data,ensure_ascii=False).replace('</','<\\/')+';'),encoding='utf8')
print(sum(len(d['text']) for d in data.values()),sum(len(d.get('v2',[])) for d in data.values()))

