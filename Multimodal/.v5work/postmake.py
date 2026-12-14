from pathlib import Path
p=Path('completeopen.py')
s=p.read_text(encoding='utf8')
s=s[:s.index('  if not s.lower()')]+"""  a=a.replace(' 이 특성을 고려해 평가 조건과 오차 원인을 따로 살펴야 한다.','').replace(' 적용 조건을 함께 확인해야 한다.','')
  if k not in hint and len(a)<83:
   for v1,n1 in rr:
    tx=docs[v1][n1-1].get_text()
    opts=[' '.join(m.split()) for m in re.findall(r'핵심 [123]\\n(.*?)(?=\\n핵심 |$)',tx,re.S)]
    opts=[m for m in opts if k.lower() in m.lower() and len(m)<125 and m not in used and max(SequenceMatcher(None,m,x).ratio() for x in [*s.split('. '),a])<.42]
    if opts:
     a+=' '+opts[0];used.add(opts[0]);break
""" +s[s.index('  results[k]'):]
p.write_text(s,encoding='utf8')
