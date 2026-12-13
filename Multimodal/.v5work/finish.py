from pathlib import Path
s=Path('assemble.py').read_text(encoding='utf-8-sig')
s=s.replace("for l in lines('fix.txt'):","for l in lines('fix.txt')+lines('lastfix.txt'):")
s=s.replace('reviews={p:',"""for j,pp in {1:[6,7,12,13,16,17,18,22,23,26,27,38,40,41,43,44,46,47,48,50,51,53,55,62],2:[5,6,8,10,11,14,23,25,26,28,30,32,34,41,42,47,48,49,54],5:[3,4,5,9,11,15,17,19,21,22,23,25,26,27,28,29,33,34],6:[8,9,13,15,17,21,23,24],8:[4,13,15,18,24,25,26,27,28,29,32,34]}.items():
 for l in lines(f'example{j}.txt'):
  p,v=l.split('|',1)
  if int(p) in pp:add.setdefault((j,int(p)),v.split(': ',1)[-1])
add[2,15]='시작점이 (0, 0), 목표가 (4, 2)라면 절반 시점의 입력은 (2, 1)이다. 정답 속도는 목표에서 시작점을 뺀 (4, 2)다. 모델이 (3, 3)을 내면 두 좌표의 오차는 -1과 1이다. 각각을 제곱해 더하면 2가 된다. 서로 반대인 오차가 상쇄되지 않도록 제곱하는 이유다.'
add[2,16]='실제로 생성할 때는 정답 사진이 없다. 처음에는 잡음과 시각만 모델에 넣고 나온 속도에 이동 시간 간격을 곱해 현재 값에 더한다. 이렇게 갱신된 지점을 다음 입력으로 사용한다. 학습 때 끝점을 사용한 것은 계산할 정답을 만들기 위해서다.'
add[6,18]='100개 무작위 트랙에서 V와 M을 함께 사용한 설정은 906 ± 21, V만 사용한 설정은 632 ± 251이다. 이 실험에서는 기억을 추가했을 때 평균이 274점 높았고 결과의 변동 폭도 작았다. 모든 환경에서 같은 수치만큼 오른다는 의미는 아니다.'
add[7,30]='시장 장면과 공놀이 장면을 각각 가로로 따라가며 처음, 2.5초, 5초에서 인물과 동물의 모양이 유지되는지 확인한다. 세로로 비교할 때는 같은 시점의 서로 다른 모델을 보게 된다. 정지 장면의 품질과 실제 생성 지연을 구분해야 한다.'
add[7,31]='서핑하는 수달은 파도와 몸의 운동이 연결되는지, 카멜레온은 배경과 몸의 경계가 남아 있는지 비교하자. 같은 5초 분량이라도 생성에 소요된 실제 시간은 출력 길이와 다르다.'
add[7,32]='한 행에서 학습 방식과 손실을 동시에 바꾸면 결과가 좋아져도 어느 변화의 공인지 확정할 수 없다. 손실이 같은 두 행에서 학습 방식을 먼저 비교한 뒤, 학습 방식이 같은 행에서 손실만 바꿔 보자. 표에서 Self-Forcing과 DMD의 조합이 좋은 결과를 보인 범위는 이 실험의 조건이다.'
add[8,14]='빨간 컵을 왼쪽으로 보내는 시연과 파란 컵을 오른쪽으로 보내는 시연만 보았다고 하자. 빨간 컵을 오른쪽으로 보내라는 요청은 색과 방향이 각각 익숙해도 그 조합은 새롭다. 이 빈 조합에서 성공하는 것이 조합 일반화의 증거다.'
add[8,35]='영상을 한 번 재생하면 미리 정해진 결과 하나만 확인한다. 강화학습에서는 같은 출발점에서 선택한 행동을 바꾸고 다른 결과를 받아야 한다. 영상 속 물체의 궤적을 목표로 쓰고 실제로 어떻게 반응하는지는 시뮬레이터에 맡기는 이유다.'
add[13,30]='표에서 카메라 정확도에는 특징을 직접 옮기는 방식이 유리하고, 화질과 움직임 지표에는 위치 정보를 조정하는 방식이 유리했다. 서로 강점이 다른 두 방식을 함께 쓰는 근거다.'
reviews={p:""")
s=s.replace('if j==7 and p in (3,4,5):',"""if j<14 and len(' '.join(parts))<215:
   ex=next((a.split('|')[0] for pp,hh,rr,a in notes(j) if p in pp and len(pp)==1),None)
   if ex and msg(ex) not in parts:parts.append(msg(ex))
  rr=next((rr for pp,hh,rr,vv in notes(j) if p in pp and ':' in rr),None)
  if not ':' in ref and rr and j not in (14,7):ref=rr
  if j==7 and p in (3,4,5):""")
s=s.replace("if j==14:return r[2]","if j==14:return r[2]+' 부근'")
s=s.replace("return r[2]+' 부근'","return '관련 구간  '+r[2]").replace("if j==7:return r[2]","if j==7:return r[2]")
s=s.replace("if j in (9,10,11,12):return grouped(j,rows)","""if j in (9,10,11,12):
  g=grouped(j,rows)
  for group in g:
   for ps,h,ref,parts,idx in group:
    if not idx and len(' '.join(parts))<220:
     for nums,title,rf,v in notes(j):
      if nums[0]==ps[0]:parts.append(v.split('|')[0]);break
  return g""")
Path('assemble.py').write_text(s,encoding='utf8')

