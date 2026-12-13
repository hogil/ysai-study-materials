from pathlib import Path
p=Path('build.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace('def chapter(j):','''skip={1:{1,2,4},2:{1,2,57},3:{1},4:{1},5:{1,2},6:{1},7:{1,2,37,38},8:{1,2,20,37},9:{1,43},10:{1,2,3,8,21,26,32},11:{1,2},12:{1,40},13:{1},14:{1}}
lead={1:[3,13,17,22,26],2:[4,15,23,34,39,48,52],8:[6,9,10,11,15,22,26,27],11:[],14:[]}
zooms={(9,9):((.22,.28,.78,.615),'정상 경로와 오디오 층을 건너뛴 경로','회색 블록은 양쪽에 남는다. 위쪽의 주황색 연산을 빼면 소리 때문에 달라진 예측을 비교할 수 있다.'),(10,17):((.42,.58,1,.96),'패치 특징이 언어 모델까지 가는 길','그림의 왼쪽 아래에서 출발하자. 시각 특징을 투영한 토큰과 오른쪽 질문 토큰이 같은 언어 모델로 들어간다.'),(10,9):((0,.34,.51,.99),'정답 쌍이 놓인 대각선','한 행에서는 사진에 맞는 설명을, 한 열에서는 설명에 맞는 사진을 찾는다. 두 방향 모두 대각선의 점수가 커져야 한다.'),(10,30):((.51,.14,.995,.68),'한 줄 순서와 세 축의 좌표','같은 화면 안에서는 시간 좌표가 유지된다. 같은 자리에 있는 다음 프레임의 특징은 공간 좌표를 유지한다.'),(9,8):((.47,.31,.93,.51),'두 시점의 특징을 빼서 얻은 움직임 지도','연속 프레임에서 바뀌지 않은 부분은 뺄셈 뒤 작아진다. 이 차이를 원래 오차의 비중을 조절하는 데 쓴다.'),(8,11):((.34,.56,.99,.99),'영상에서 행동 명령으로','아래쪽 프레임들이 작은 역동역학 모델에 들어간다. 위로 이어지는 화살표 끝에서 로봇이 실행할 이동량과 회전량을 확인할 수 있다.')}
def chapter(j):''')
s=s.replace('for r in rows:\n  r[0]=','''for idx,r in enumerate(rows):
  r[0]=[p for p in r[0] if p not in skip[i]]
  preferred=lead.get(i,[])
  if idx<len(preferred) and preferred[idx] in r[0]:
   p=preferred[idx];r[0].remove(p);r[0].insert(0,p)
  r[0]=''')
s=s.replace('missing=set(range(1,total+1))-used','missing=set(range(1,total+1))-used-skip[i]')
s=s.replace('dest+=1+len(r[0])//2','dest+=1+(len(r[0])+int((i,r[0][0]) in zooms))//2')
s=s.replace('  for a in range(1,len(ps),2):','''  if (i,ps[0]) in zooms:ps.insert(1,-ps[0])
  for a in range(1,len(ps),2):''')
s=s.replace("y=104+m*354;t(38,y,","""y=104+m*354
    if p<0:
     rect,caption,desc=zooms[i,-p];im=Image.open(f'{i}_{-p}.jpg');im=im.crop(tuple(round(v*([im.width,im.height]*2)[l]) for l,v in enumerate(rect)))
     f=f'zoom{i}_{-p}.png';im.save(f);sc=min(513/im.width,230/im.height)
     t(38,y,'PPT '+str(-p)+' 확대    /    '+caption,11,True,teal)
     c.drawImage(f,(600-sc*im.width)/2,H-y-132-sc*im.height/2,sc*im.width,sc*im.height)
     box(36,y+256,528,68,soft);para(y+279,desc,11.5,490,52)
     continue
    t(38,y,""")
s=s.replace("y=para(598,q,13,490,52,True);para(y+19,ans,12,490,52,limit=750-y-12)","y=para(598,no,13,490,52,True);para(y+19,'틀린 이유    '+why,12,490,52,limit=750-y-12)")
s=s.replace("t(52,566,'그림으로 점검하기'","t(52,566,'틀린 설명 고치기'")
p.write_text(s,encoding='utf8')
