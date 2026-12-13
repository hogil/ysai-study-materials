from revise import *
def historical(j):
 s=Path(glob.glob('../textbook_v4/%02d_*.md'%j)[0]).read_text(encoding='utf8')
 matches=list(re.finditer(r'(?m)^!\[([^\n]+)\]\(figures/%02d_p(\d+)\.png\)'%j,s))
 out={}
 for idx,m in enumerate(matches):
  p=int(m[2]);text=s[m.end():matches[idx+1].start() if idx+1<len(matches) else len(s)][:3300].split('\n## ')[0]
  cand=[]
  for l in text.splitlines():
   if l.startswith(('|','#','>','!','-','1.','2.','3.','4.','5.','6.')):continue
   if re.search(r'교수|전사|수업|학생|강의자|[\\$]|https?:|녹취|큐알|타임스탬프|추정|확인 불가|필자|저자|원문|[가-힣]절에서|부록|내가|본문에서|불릿|쪽 참조|슬라이드 상태|한 줄 요약|이 절|이 장|물어|슬라이드에는|중간고사|기말고사|시험|슬라이드의 제목|장에서는|퀴즈|참고문헌|PPT|다음 절|\\n|답안|^[(\d①②③④]|이 교재|아래 그림|위 그림|[QqAa][.:]|줄임말이다\.$|이라고 적|문단|가리킨다\. 이|출처',l):continue
   l=re.sub(r'\((?:강의|일[,:)]|슬라이드|논문|설명용|원 논문)[^()]*?\)','',l)
   l=re.sub(r'\s*\(일\)','',l)
   l=clean(l).replace('->','→').replace('슬라이드가 보여 주는 것. ','').replace('슬라이드 읽기. ','').replace('이 슬라이드가 말하는 것. ','')
   if not 108<=len(l)<=340 or l[-1] not in '.다?!' or not re.search('[가-힣]',l):continue
   if re.search(r'^(이때|그다음|이어서|반대로 위|위에서|다시 |이제 |그런데 이|이 말|이것|즉 |왜냐하면|정리하면|앞의 |앞에서|바로 |그렇|그 결과|이 수치|위 두|이 질문|이 식|두 번째|셋째|둘째|또한|따라서|정답|해설|이 중|그림 읽|이런|그래서|그러면|그 이유|그 말|위 식|이 둘|여기서도|아까|예상|서술|정리|쉽게 말해|이렇게|마지막으로|위의|첫째|세 번째|한편|아래의|이 차이)',l):continue
   score=2*sum(x in l for x in ('예를 들어','예컨대','가령','그림','때문','하면','이유','위치','화살표','오른쪽','왼쪽','비교','가령','반면','무엇'))+min(3,l.count('.'))-len(cand)*.4
   cand.append((score,l))
  if cand:out[p]=max(cand)[1]
 return out
if __name__=='__main__':
 for j in [1,2,3,4,5,6,7,8,13,14]:
  a=historical(j)
  print(j,len(a),[(p,l[:23]) for p,l in list(a.items())[:3]])
  Path(f'candidate{j}.txt').write_text('\n'.join(str(p)+'|'+l for p,l in a.items()),encoding='utf8')

