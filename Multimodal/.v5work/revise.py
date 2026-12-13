from pathlib import Path
import build as b
import re,glob,sys,fitz,os,math,shutil
from PIL import Image
root=Path('../textbook_v5')
stage=Path('numbered');stage.mkdir(exist_ok=True)
def clean(s):
 s=re.sub(r'\(전사[^)]*\)','',s).replace(chr(96),'').replace('*','').strip()
 for a,v in zip('ₓ−ₜ₀ₕᶜᵏ₆₊‖ₖ',['_x','-','_t','0','_h','^c','^k','6','+','||','_k']):s=s.replace(a,v)
 return s.replace('강의에서는 ','').replace('교수님은 ','').replace('교수는 ','').replace('확대 도식','도식').replace('확대 그림','그림').replace('확대된 ','').strip()
def detailed(j):
 s=Path(glob.glob('../textbook_v4/%02d_슬*'%j)[0]).read_text(encoding='utf-8-sig')
 result={}
 for p,h,body in re.findall(r'(?ms)^## 슬라이드 (\d+)\. (.*?)\n(.*?)(?=^## |\Z)',s):
  body=body.split('**서술형')[0]
  ref=re.findall(r'\(전사\s*([0-9:~]+)',body)
  parts=[clean(x) for x in body.splitlines() if x and not x.startswith('!') and clean(x)]
  result[int(p)]=(clean(h),('W%d '%(j+1)+ref[0] if ref else ''),parts)
 return result
def notes(j):
 f=Path(f'deep{j}.txt')
 if not f.exists():return []
 out=[]
 for l in f.read_text(encoding='utf-8-sig').splitlines():
  if not l.strip():continue
  ps,h,r,v=l.split('|',3);pp=[]
  for a in ps.split(','):
   z=list(map(int,re.findall(r'\d+',a)));pp+=list(range(z[0],z[-1]+1))
  out.append((pp,h,r,clean(v)))
 return out
def src(ref):
 if '본문' in ref or re.search(r'\d:\d\d',ref):return '강의 전사   '+ref
 return '강의자료   '+ref.replace('슬라이드','PPT')
def photo(f,x,y,w,h):
 im=Image.open(f);z=min((w-7)/im.width,(h-7)/im.height);a=im.width*z;d=im.height*z
 b.c.setStrokeColor(b.HexColor('#CCD9DC'));b.c.roundRect(x,850-y-h,w,h,4,stroke=1,fill=0)
 b.c.drawImage(f,x+(w-a)/2,850-y-(h+d)/2,a,d)
def length(parts,z):return sum(len(b.wrap(v,z,518))*z*1.56+8 for v in parts)
def split(parts):
 v=[]
 for part in parts:
  if length(v+[part],11.5)>387 and v:
   yield v;v=[]
  v.append(part)
 if v:yield v
def render(j,k,d):
 ps,h,ref,parts,idx=d
 b.page(f'{j:02}   /   {k:02}     강의 해설')
 b.t(36,77,h+('  ·  계속' if idx else ''),18.5,True)
 b.t(36,101,src(ref),9.6,True,b.teal,363);b.t(407,101,'PPT   '+', '.join(map(str,ps)),10,True,b.muted,155)
 z=13.0 if len(' '.join(parts))>275 else 14.0
 while length(parts,z)>(397 if len(ps)==1 else 265) and z>10.2:z-=.2
 height=min(368 if len(ps)==1 else 502,670-length(parts,z))
 files=[f'{j}_{p}.jpg' for p in ps]
 if idx:
  crops=sorted(glob.glob(f'../textbook_v4/figures/{j:02}_p{ps[0]:02}_crop*.png'))
  if crops:files=[crops[min(idx-1,len(crops)-1)]]
 if j==14:
  from assemble import reviews
  cj,cp,_=reviews[ps[0]]
  z=12
  while length(parts,z)>280 and z>10.1:z-=.2
  height=min(492,670-length(parts,z))
  half=(height-28)/2
  photo(files[0],36,114,528,half)
  b.t(38,114+half+18,'원 강의 그림   /   '+b.names[int(cj)].replace('_',' ')+'    PPT '+cp,10,True,b.teal)
  photo(cj+'_'+cp+'.jpg',36,114+half+28,528,half)
 elif len(files)==1:photo(files[0],36,114,528,height)
 elif len(files)==2:
  for m,f in enumerate(files):photo(f,36,114+m*(height+5)/2,528,(height-5)/2)
 else:
  if len(files)%2:photo(files.pop(0),36,114,528,height-164);y0=height-44
  else:y0=114
  hh=(114+height-y0)/math.ceil(len(files)/2)
  for m,f in enumerate(files):photo(f,36+267*(m%2),y0+m//2*hh,261,hh-3)
 y=114+height+27
 for v in parts:y=b.para(y,v,z,518,40)+8
 if y>816:print('overflow',j,b.n,y)
 if y<737:
  for word,ko,meaning in sorted(b.terms,key=lambda a:(a[0].lower() not in h.lower(),-len(a[0]))):
   if re.search(r'(?<![a-z])'+re.escape(word.lower())+r'(?![a-z])',(h+' '+' '.join(parts)).lower()):
    top=min(y+10,740);b.box(36,top,528,57,b.soft);b.t(50,top+21,word+'   /   '+ko,11,True,b.teal);b.t(50,top+42,meaning,11);break
manual={(5,3):0,(5,4):0,(5,5):0,(5,34):5,(6,11):1,(6,18):3,(7,3):0,(7,4):0,(7,5):0,(7,9):1,(8,3):0,(8,36):7,(12,2):0,(12,3):0,(13,2):0}
def grouped(j,rows):
 groups=[[] for r in rows];taken=set()
 skip=b.skip[j]-({2} if j in (10,11) else set())
 if j in (9,10,11,12):
  for p,(h,ref,parts) in detailed(j).items():
   if p in skip:continue
   ri=next((a for a,r in enumerate(rows) if p in r[0]),manual.get((j,p),0))
   for idx,portion in enumerate(split(parts)):groups[ri].append(([p],h,ref or rows[ri][2],portion,idx))
   taken.add(p)
 for ps,h,ref,v in notes(j):
  ps=[p for p in ps if p not in skip]
  if not ps or set(ps)<=taken:continue
  scores=[len(set(r[0])&set(ps)) for r in rows];ri=scores.index(max(scores))
  if not max(scores):
   ri=manual.get((j,ps[0]),-1)
   if ri<0:print('unassigned',j,ps,h);continue
  if j==7:ref=rows[ri][2]
  groups[ri].append((ps,h,ref,[v],0));taken.update(ps)
 for g in groups:g.sort(key=lambda a:a[0][0])
 print('coverage',j,sorted(set(range(1,len(glob.glob(f'{j}_*.jpg'))+1))-skip-taken))
 return groups

