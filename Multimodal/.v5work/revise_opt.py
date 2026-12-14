from pathlib import Path
p=Path('optimized277.py')
s=p.read_text(encoding='utf-8-sig').replace(' if i==26:pass','').replace('examples={}',"""ex.update({
23:'화면 한가운데 놓인 물체가 광축 위에 있다면 깊이가 2 m일 때와 5 m일 때 모두 같은 픽셀에 찍힐 수 있다. 역투영할 때 입력한 깊이에 따라 복원되는 점이 달라진다.',
61:'한 장의 사진을 완성하기 위해 20번 갱신해도 결과는 사진 한 장이다. 영상도 여러 프레임을 한꺼번에 정제할 수 있으므로 갱신 횟수로 영상 길이를 계산할 수 없다.',
65:'정답 프레임에 잡음을 더하면 원래 컵의 위치가 흐려질 수 있다. 반면 모델은 컵을 또렷하지만 엉뚱한 위치에 그릴 수 있다. Self-Forcing은 후자의 오류까지 학습 입력으로 경험한다.',
78:'긴 영수증을 정사각형에 강제로 맞추면 숫자가 지나치게 작아질 수 있다. 세로로 긴 패치 배열을 유지하면 작은 글씨가 차지하는 영역을 확보하기 쉽다.',
85:'원래 자료에 검은 개가 있어도 이전 모델이 흰 개만 만들었다면 그 모델의 출력만으로 구성한 새 학습 쌍에는 검은 개가 없다. 재학습 목표가 이전 모델의 한계를 물려받는 예다.',
218:'점수가 2와 1인 두 후보에 같은 값 10을 더해도 확률은 그대로다. 분자와 분모에 똑같은 배수가 곱해져 사라지므로 절대 점수보다 후보 간 차이가 중요하다.',
42:'목표 표본을 고정해 계산하기 쉬운 경로를 정의하는 것과 사용자 지시문을 조건으로 이미지를 생성하는 것은 별개의 선택이다. 문장 입력이 없는 모델도 이 학습법을 쓸 수 있다.',
111:'같은 잠재 표현을 디코딩해 복원한 사진과 원본을 비교하면 압축 단계에서 잃은 정보를 확인할 수 있다. 생성 모델을 거치지 않아도 생기는 손실이다.'})
examples={}""")
p.write_text(s,encoding='utf8')
s=Path('finishcheck.py').read_text(encoding='utf-8-sig').replace('from audited import','from optimized277 import').replace('rechecked.pdf','optimized_base.pdf').replace('verified.pdf','optimized.pdf')
s=s.replace("b.t(26,94,'주황색은 강의의 비교 설명과 복습 자료를 바탕으로 선정한 우선 복습 용어입니다.',10,False,b.muted)","b.t(26,94,f'주황색은 복습 자료·전사·예시문제를 대조해 고른 우선 복습 용어 {len(priority)}개입니다.  ‘보충’은 이해를 위한 추가 설명입니다.',9.5,False,b.muted,547)")
s=s.replace("z=11.2","z=11.35").replace("56+sum","53+len(b.wrap(examples[k],z-.25,503))*(z-.25)*1.36+sum").replace("height()>850 and z>9.8","height()>850 and z>10.2").replace("min(288,max(192,850-height()-28))","min(285,max(164,850-height()-28))")
s=s.replace("  if k==k0:", """  b.t(30,y,'보충',9.1,True,b.teal)
  for line in b.wrap(examples[k],z-.25,503):
   b.t(62,y,line,z-.25,False,'#244A56',503);y+=(z-.25)*1.36
  if k==k0:""").replace("y+=30","y+=27")
s=s.replace("elif not tags[k]:b.t(314,y,'보충 개념',9,False,b.muted)","elif any(t.startswith('P') for t in tags[k]):b.t(314,y,'강의자료 대조',9,False,b.muted)")
Path('render_opt.py').write_text(s,encoding='utf8')
s=Path('checkfinalwork.py').read_text(encoding='utf-8-sig').replace('from audited import','from optimized277 import').replace('verified.pdf','optimized.pdf').replace("for t in content[k]","for t in content[k]+[examples[k]]").replace("wb.save('Evidence.xlsx')","""w=wb.create_sheet('우선 복습 선정 기준')
w.append(['영문 용어','우선 복습','복습 자료 연관','전사 대조 구간','강의 슬라이드 반복','복습 PPT 직접 연관','힌트 용어 일치','해설 쪽'])
for u,g in enumerate(groups):
 for k in g:w.append([k,*['○' if x else '' for x in (k in priority,*basis[k],k in examrefs)],u+13])
w.auto_filter.ref=w.dimensions;w.freeze_panes='B2'
for j in range(1,9):w.column_dimensions[get_column_letter(j)].width=38 if j==1 else 22
for c in w[1]:c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='135E63')
for t in ['우선 복습은 출제 예측이 아닌 자료 기반 선별입니다.', '복습 PPT에 용어가 나오거나 해당 슬라이드를 대조한 경우, 또는 예시문제에서 용어가 확인되는 경우에 표시합니다.', '그 밖에는 복습 교재나 15주차 자료와 연결되고, 전사 대조 구간이 있거나 본 강의 PPT 두 장 이상에서 용어가 발견될 때 표시합니다.','추가로 작성한 적용 예와 수치는 보충 해설로 분류했습니다.']:
 guide.append([t])
print('sizes',min(p.rect.height for p in d), max(p.rect.height for p in d))
for j in (0,14,39,60,max(range(66),key=lambda i:d[i].rect.height)):
 d[j].get_pixmap(matrix=fitz.Matrix(.64,.64)).save(f'previewOpt{j}.jpg')
print('tallest',max(range(66),key=lambda i:d[i].rect.height))
wb.save('OptEvidence.xlsx')""").replace("load_workbook('Evidence.xlsx'","load_workbook('OptEvidence.xlsx'")
Path('test_opt.py').write_text(s,encoding='utf8')
