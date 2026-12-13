exec(open('enrich.py',encoding='utf-8-sig').read().split('for v,f in files.items():\n d=fitz')[0])
c=0
for v,f in files.items():
 with fitz.open(orig/f) as a,fitz.open(out/f) as b:
  for p,r in zip(a,b,strict=True):
   g=G[int(v),p.number+1];ls=[l for l in r.get_links() if l.get('file')==ix]
   assert [l['page']+1 for l in ls]==[n for _,_,n in g if n]
   assert len(r.get_links())==len(ls)+len(p.get_links())
   assert r.get_text().startswith(p.get_text()),(v,p.number)
   assert len(r.get_images())==len(p.get_images())
   if g:
    assert all(''.join(s.replace('−','-').split()) in ''.join(r.get_text().split()) for t,s,n in g),(v,p.number)
    assert max(x[3] for x in r.get_text('blocks'))<r.rect.height
   c+=len(ls)
   if (int(v),p.number+1) in [(10,17),(9,24),(3,3)]:
    r.get_pixmap(matrix=fitz.Matrix(.74,.74),clip=fitz.Rect(0,p.rect.height-85,600,r.rect.height)).save('sample'+v+'.jpg')
print(c)
assert c==324


