from pathlib import Path
p=Path('additional.py')
s=p.read_text(encoding='utf8').replace("if __name__=='__main__':","""M[3,'29:39']=(2,27)
M[10,'21:48']=(9,7)
M[10,'1:01:26']=(9,52)
M[9,'00:29']=(7,32)
M[2,'35:20']=(9,41)
add(3,82,51,'조건부 이미지 변환에서는 모델 구조를 공개해도 입력과 목표를 어떻게 짝지어 학습 자료를 만들었는지에 따라 결과가 달라질 수 있다. 원본과 편집본의 대응 관계가 공개되지 않았다면 결과 사진만으로 데이터 구성 방식을 확정할 수 없다.')
if __name__=='__main__':""")
p.write_text(s,encoding='utf8')
p=Path('truthbook.py');s=p.read_text(encoding='utf8').replace('exec(s)',"""s=s.replace("  b.t(36,y,f'PPT   {p}","  if j==8 and k==7:p=20\\\\n  b.t(36,y,f'PPT   {p}",1)
s=s.replace("   b.t(40,y,'PPT   20    /    물체 이동 계획과 실제 로봇 실행',10,True,b.teal)\\\\n   y=pic(y+9,'8_20.jpg')\\\\n",'')
exec(s)""")
p.write_text(s,encoding='utf8')
s=Path('checkdetail.py').read_text(encoding='utf-8-sig').replace("Path('expanded')","Path('truth')").replace('len(b.data(i))+1','len(b.data(i))').replace(" for h in source.keys()-hashes:issues.append((i,'missing',source[h]))",""" if i<=14:
  expected={a[0][0] for g in every(i,b.data(i)) for a in g}
  if i==8:expected.add(20)
  for v in expected:
   if hashlib.md5(Path(f'{i}_{v}.jpg').read_bytes()).digest() not in hashes:issues.append((i,'missing',v))""")
s=s.replace("  if '강의 해설' in txt:", """  assert not any(x in txt for x in ('참·거짓','거짓','표지와 전환','복수 선택','모두 고르','모범답안','정답    ','문항별','참인 것')),(i,k)
  if i<15 and k:assert '핵심 1' in txt and '핵심 2' in txt
  if '강의 해설' in txt:""")
Path('checktruth.py').write_text(s,encoding='utf8')

