from build import *
from collections import Counter
tot=Counter()
for i in range(1,16):
 d=fitz.open('../textbook_v5/'+names[i]+'.pdf');cnt=Counter();probs=[];pics=[]
 for k,p in enumerate(d):
  txt=p.get_text();cnt['pages']+=1
  if '강의 전사' in txt and '핵심 원리' in txt:cnt['transcripts']+=1
  if '핵심 원리' in txt:cnt['topics']+=1
  if '확대    /' in txt:cnt['zooms']+=1
  ims=p.get_image_info();cnt['pics']+=len(ims)
  spans=[s for bl in p.get_text('dict',flags=0)['blocks'] if 'lines' in bl for l in bl['lines'] for s in l['spans'] if s['text'].strip()]
  for l,s in enumerate(spans):
   r=fitz.Rect(s['bbox'])
   if r.x1>596 or r.y1>849 or '�' in s['text'] or '\x00' in s['text']:probs.append((k+1,'margin',s['text'][:16]))
   for im in ims:
    if (r&fitz.Rect(im['bbox'])).get_area()>12:probs.append((k+1,'img',s['text'][:16]))
   for q in spans[:l]:
    if (r&fitz.Rect(q['bbox'])).get_area()>.2*r.get_area():probs.append((k+1,'overlap',s['text'][:16]))
  if i!=15 and k==0:
   links=p.get_links();assert len(links)==len(data(i)),(i,len(links))
   for ll,r in zip(links,data(i)):
    if r[1][:7] not in d[int(ll['page'])-1].get_text():probs.append(('link',ll['page']))
  if (i,k) in [(10,7),(9,0),(8,1),(15,0),(15,8),(14,1),(7,1)]:p.get_pixmap().save(f'proof{i}-{k}.jpg')
 print(names[i],len(d),cnt['pics'],len(probs),probs[:4]);tot.update(cnt)
print(tot, sum(os.stat(p).st_size for p in glob.glob('../textbook_v5/*.pdf'))//1000000)


