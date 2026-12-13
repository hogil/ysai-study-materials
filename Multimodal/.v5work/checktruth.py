from assemble import *
from collections import Counter
import hashlib
stage=Path('truth');tot=Counter();issues=[]
for i in range(1,16):
 d=fitz.open(next(stage.glob(f'{i:02}_*.pdf')));cnt=Counter()
 source={hashlib.md5(p.read_bytes()).digest():p.stem for p in Path('.').glob(f'{i}_*.jpg')}
 hashes=set()
 for k,p in enumerate(d):
  txt=p.get_text();cnt['pages']+=1
  assert not any(x in txt for x in ('참·거짓','거짓','표지와 전환','복수 선택','모두 고르','모범답안','정답    ','문항별','참인 것')),(i,k)
  if i<15 and k:assert '핵심 1' in txt and '핵심 2' in txt
  if '강의 해설' in txt:
   cnt['slides']+=1;cnt['words']+=len(txt)
   if '강의 전사' in txt:cnt['trans']+=1
  ims=p.get_images();cnt['pics']+=len(ims)
  for im in ims:
   digest=hashlib.md5(d.extract_image(im[0])['image']).digest()
   hashes.add(digest)
  if ('강의 해설' in txt or '핵심 원리' in txt) and not ims:issues.append((i,k,'nopic'))
  if '강의 해설' in txt and '계속' not in txt:
   sp=int(re.search(r'PPT +(\d+)',txt).group(1));img=Path(f'{i}_{sp}.jpg')
   if hashlib.md5(img.read_bytes()).digest() not in {hashlib.md5(d.extract_image(im[0])['image']).digest() for im in ims}:issues.append((i,k,'mismatch'))
  spans=[s for bl in p.get_text('dict',flags=0)['blocks'] if 'lines' in bl for l in bl['lines'] for s in l['spans'] if s['text'].strip()]
  images=p.get_image_info()
  for l,s in enumerate(spans):
   r=fitz.Rect(s['bbox'])
   if r.x1>596 or r.y1>p.rect.height or '�' in s['text'] or '\x00' in s['text'] or s['size']<7.8:issues.append((i,k+1,'margin',s['text'][:42]))
   for im in images:
    if (r&fitz.Rect(im['bbox'])).get_area()>12:issues.append((i,k+1,'img',s['text'][:16]))
   for q in spans[:l]:
    if (r&fitz.Rect(q['bbox'])).get_area()>.2*r.get_area():issues.append((i,k+1,'overlap',s['text'][:16]))
  if i!=15 and k==0:
   links=p.get_links();assert len(links)==len(b.data(i)),(i,len(links))
   for ll,r in zip(links,b.data(i)):
    if r[1][:7] not in d[int(ll['page'])-1].get_text():issues.append((i,'link',ll['page']))
 if i<=14:
  expected={a[0][0] for g in every(i,b.data(i)) for a in g}
  if i==8:expected.add(20)
  for v in expected:
   if hashlib.md5(Path(f'{i}_{v}.jpg').read_bytes()).digest() not in hashes:issues.append((i,'missing',v))
 cnt['unique']+=len(source.keys()&hashes)
 print(i,len(d),len(source),cnt['trans'],cnt['pics']);tot.update(cnt)
print(tot,len(issues),issues[:24]);Path('issues.txt').write_text(repr(issues),encoding='utf8')



