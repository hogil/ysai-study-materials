from pathlib import Path
p=Path('revise.py');s=p.read_text(encoding='utf-8-sig')
s=s.replace(' if len(files)==1:photo',""" if j==14:
  from assemble import reviews
  cj,cp,_=reviews[ps[0]]
  z=12
  while length(parts,z)>280 and z>10.1:z-=.2
  height=min(492,670-length(parts,z))
  half=(height-28)/2
  photo(files[0],36,114,528,half)
  b.t(38,114+half+18,'원 강의 그림   /   '+b.names[int(cj)].replace('_',' ')+'    PPT '+cp,10,True,b.teal)
  photo(cj+'_'+cp+'.jpg',36,114+half+28,528,half)
 elif len(files)==1:photo""")
s=s.replace("if y<737:","if y<737:").replace("b.t(36,77,h+","b.t(36,77,h+")
s=s.replace("if '본문' in ref","if '본문' in ref")
s=s.replace('if v and not','if v and not')
p.write_text(s,encoding='utf8')
