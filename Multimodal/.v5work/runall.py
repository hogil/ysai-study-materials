from pathlib import Path
import sys,subprocess,concurrent.futures,shutil
s=Path('compose.py').read_text(encoding='utf-8-sig').replace('from revise import *','from assemble import *').replace('groups=grouped(j,rows)','groups=every(j,rows)').replace("for d in g:render(j,k,d)","""for d in g:
   render(j,k,d)
  if j==14:pass""")
s=s.replace(" c.save()", """ missing=sorted(set(range(1,len(glob.glob(f'{j}_*.jpg'))+1))-{p for g in groups for d in g for p in d[0]})
 if missing:
  for a in range(0,len(missing),2):
   b.page('원본 자료    /    표지와 구분 슬라이드')
   if a==0:b.mark('원본 자료','appendix')
   for o,p in enumerate(missing[a:a+2]):
    b.t(38,76+374*o,'강의자료   /   PPT '+str(p),11,True,b.teal)
    photo(f'{j}_{p}.jpg',36,87+374*o,528,332)
 c.save()""")
s=s.replace("b.t(36,96,f'{j:02}',30","b.t(36,96,f'{j:02}',30")
Path('newbook.py').write_text(s,encoding='utf8')
if __name__=='__main__':
 def work(i):subprocess.check_call([sys.executable,'-X','utf8','newbook.py',str(i)])
 with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(work,list(map(int,sys.argv[1:])) or range(1,15)))
 shutil.copyfile('../textbook_v5/Practice_Exam.pdf','numbered/15_Practice_Exam.pdf')

