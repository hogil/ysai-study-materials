from pathlib import Path
p=Path('recordbook.py')
s=p.read_text(encoding='utf8').replace("read('voice.txt').splitlines()","(read('voice.txt')+'\\n'+read('lastvoice.txt')).splitlines()")
s=s.replace(' if j==14 and p<7:',""" if (j,p)==(1,3):return '강의 전사   W2 02:58~03:41'
 if (j,p)==(12,39):return '강의 전사   W13 55:42~56:46 (CLOVA)'
 if j==14 and p<7:""")
s=s.replace('def para(y,s,*args,**kwargs):',"""changes={'처음의 배치를 매 시점에 조건으로 주더라도':'첫 프레임을 시간축에 반복 배치(tiling)해 조건으로 주더라도','첫 프레임은 참고할 조건이다.':'첫 프레임은 초기 배치와의 일관성(trajectory consistency)을 유지하기 위한 조건이다.','작업마다 보상을 먼저 설계하고':'작업마다 보상 함수(reward function)를 먼저 설계하고','POPE는 오류를 확인하는 평가 도구다.':'POPE는 물체 환각(object hallucination)을 측정하는 benchmark다.','시간과 두 공간 축에 별도 좌표가 있다.':'시간(t), 높이(h), 너비(w)에 서로 다른 rotary ID를 쓴다.'}
def para(y,s,*args,**kwargs):
 if b.i==15:
  for a,z in changes.items():s=s.replace(a,z)""")
p.write_text(s,encoding='utf8')
p=Path('matchrecord.py');s=p.read_text(encoding='utf8').replace(" a=''.join", " for k,v in changes.items():s=s.replace(k,v)\n a=''.join");p.write_text(s,encoding='utf8')

