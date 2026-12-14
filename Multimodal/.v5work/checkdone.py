exec(open('pubopen.py').read().split('old=root')[0])
import json,re
res=json.loads(Path('alltest.json').read_text(encoding='utf8'))
assert len(d)==66 and len(res)==324
def norm(s):return re.sub(r'\s','',''.join(s)).replace('−','-')
for i,(k,(s,a)) in enumerate(res.items()):
 p=d[12+i//6];txt=norm(p.get_text());assert a and norm(s) in txt and norm(a) in txt and '기말힌트' not in txt,k
 assert max(x[3] for x in p.get_text('blocks'))<p.rect.height
print(sum(len(p.get_links()) for p in d),len(set(p.get_images()[0][0] for p in list(d)[12:])))
for n in (15,59,40):d[n-1].get_pixmap(matrix=fitz.Matrix(.56,.56)).save(f'test{n}.jpg')
