from pathlib import Path
p=Path('build.py');s=p.read_text()
s=s.replace('def chapter(j):',"""terms=[v.strip().split('|') for v in open('terms.txt',encoding='utf-8-sig') if v.strip()]
def chapter(j):""")
s=s.replace("  if end>784:", """  if end<722:
   for word,ko,meaning in sorted(terms,key=lambda e:(e[0].lower() not in title.lower(),-len(e[0]))):
    if re.search(r'(?<![a-z])'+re.escape(word.lower())+r'(?![a-z])',(title+' '+body+' '+guide).lower()):
     t(51,735,word+'   /   '+ko,10.8,True,teal,485);t(51,752,meaning,10.6,False,muted,485);break
  if end>784:""")
s=s.replace("s=str(s); f=","s=str(s).replace('−','-'); f=")
p.write_text(s)
for i in [13,1]:
 p=Path(f'{i}.txt');s=p.read_text(encoding='utf-8-sig').replace('MosaicMem은 3D 기준점과 특징 검색을 결합한다 MosaicMem','3D 기준점과 특징 검색을 결합하는 MosaicMem').replace('거짓이다. 강의자료는 Explicit의 점·splat과 Implicit의 프레임 사이 중간인 latent patch 표현을 설명한다.','MosaicMem은 사진을 통째로 저장하지 않고, 장면을 압축한 작은 특징 조각인 잠재 패치를 저장한다.').replace('확산 모델의 직관: 흐림을 거꾸로 되돌리기','잡음에서 그림을 복원하는 과정')
 p.write_text(s,encoding='utf8')
