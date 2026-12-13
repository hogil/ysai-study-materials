from checkdetail import *
assert not issues
counts=Counter()
for f in sorted(stage.glob('*.pdf')):
 with fitz.open(f) as d:
  for p in d:
   t=p.get_text()
   if '강의 해설' in t or '핵심 원리' in t:
    counts['facts']+=len(re.findall(r'핵심 [12345]',t))
   if '강의 해설' in t:
    assert '핵심 1' in t and '핵심 2' in t and '거짓이다.' not in t and '참·거짓' not in t and '정답 참 (O)' not in t and '정답 거짓 (X)' not in t
    counts['tf']+=1
   elif '핵심 원리' in t:
    assert '핵심 1' in t and '핵심 2' in t and '거짓이다.' not in t and '모범답안' not in t
    counts['essay']+=1
   elif ' / 복수 선택' in ' '.join(t.split()):
    assert '정답' in t
    counts['multi']+=1
   elif f.name.startswith('15_'):
    counts['mocktf']+=t.count('정답 ')
print(counts)
assert counts['essay']==115 and counts['tf']==545 and counts['multi']>60
for f in sorted(stage.glob('*.pdf')):
 dest=Path('../textbook_v5')/f.name
 assert dest.exists()
 if not f.name.startswith("15_"):shutil.copyfile(f,dest)
 if not f.name.startswith("15_"):assert dest.read_bytes()==f.read_bytes()
print('verified',len(list(dest.parent.glob('*.pdf'))))

