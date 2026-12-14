from pathlib import Path
p=Path('render_opt.py')
s=p.read_text(encoding='utf-8-sig').replace(' z=11.35',""" dense=u+13 in (35,41,47,62)
 spacing=1.33 if dense else 1.39
 def body(k):return [' '.join(content[k])] if dense else content[k]
 z=11.35""").replace('sum(53+','sum((45 if dense else 53)+').replace('z*1.39','z*spacing').replace('for t in content[k]','for t in body(k)').replace('zip(content[k],','zip(body(k),').replace('y+=27','y+=19 if dense else 27').replace("f'ev{u}.png'","f'optSlide{u}.png'")
p.write_text(s,encoding='utf8')
p=Path('optimized277.py')
s=p.read_text(encoding='utf8').replace('examples={}',"""ex.update({
72:'이전 모델이 여러 단계를 거쳐 만드는 분포를 더 적은 단계로 따라가는 것이 목표다. 같은 시작 잡음마다 이전 모델의 특정 결과 한 장을 정확히 복사할 필요는 없다.',
73:'두 답변에 대한 모델의 확률이 모두 낮아지더라도 기각한 답의 확률이 훨씬 더 크게 낮아지면 두 답 사이의 상대적 선호는 개선될 수 있다.',
74:'한 강아지의 사진을 배경만 달리해 여러 장 제공하면 특정 식별자와 강아지의 외형을 연결하기 쉬워진다. 모두 같은 소파에서 찍으면 소파까지 대상의 일부처럼 익힐 수 있다.',
110:'처음에는 닫힌 서랍이 보이고 편집한 목표 사진에는 열린 서랍이 보인다면, 두 사진은 시작과 끝을 지정한다. 중간 손의 경로는 행동 모델이 정해야 한다.',
137:'예를 들어 영상에서 나온 특징과 기존 이미지 모델의 입력 채널 수가 다르면 그대로 연결할 수 없다. 이때 학습 가능한 변환층이 두 표현을 이어 준다.',
139:'체스의 다음 가능 수는 현재 판과 차례 외에도 캐슬링 가능 여부처럼 과거에서 온 정보를 요구한다. 이를 상태에 포함하면 과거 수순 전체를 다시 읽을 필요가 없다.',
201:'한 번의 시도에서 행동·관측·보상을 차례로 기록하면 컵을 처음 놓친 시점을 찾을 수 있다. 성공률은 이런 시도를 여러 번 모아 계산한다.',
224:'위치가 t²이면 시각 0부터 1까지 실제 이동 거리는 1이고 시작 속도는 0이다. 처음 속도로 한 번만 갱신하면 출발점에 머문다. 같은 거리를 일정한 속도 1로 이동했다면 한 번에 도착한다.'})
examples={}""")
p.write_text(s,encoding='utf8')
p=Path('test_opt.py')
s=p.read_text(encoding='utf8').replace("wb.save('OptEvidence.xlsx')","""for i,row in enumerate(ws.iter_rows(min_row=2),2):
 if row[3].value=='해설 보강':
  ws.row_dimensions[i].height=76
  row[6].value='보충 해설'
w.column_dimensions['A'].width=42
guide.column_dimensions['A'].width=145
wb.save('OptEvidence.xlsx')""")
p.write_text(s,encoding='utf8')
