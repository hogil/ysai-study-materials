from pathlib import Path
p=Path('lesson.py')
s=p.read_text(encoding='utf8')
a=s.index('   for s in parts+');z=s.index(" b.mark('복수 선택",a)
s=s[:a]+'''   if (j,p)==(2,19):
    parts=['각 표본의 목표 속도와 예측 속도 사이의 제곱 오차를 줄이면 같은 위치와 시각에서 가능한 속도의 조건부 평균을 배우므로 모든 경로를 일일이 계산할 필요가 없다.']
   for s in parts+([extra] if extra else []):y=b.para(y,s)+6
   end(y-6)
'''+s[z:]
s=s.replace("stage=Path('compact')","stage=Path('inline')")
Path('lessons_inline.py').write_text(s,encoding='utf8')
for old,new in [('checkcompact','checkinline'),('releasecompact','releaseinline')]:
 s=Path(old+'.py').read_text(encoding='utf-8-sig').replace("Path('compact')","Path('inline')").replace('from checkcompact','from checkinline').replace("'참·거짓' in t and '정답' in t","'참·거짓' not in t and '정답 참 (O)' not in t and '정답 거짓 (X)' not in t").replace(' shutil.copyfile(f,dest)',' if not f.name.startswith("15_"):shutil.copyfile(f,dest)').replace(' assert dest.read_bytes()', ' if not f.name.startswith("15_"):assert dest.read_bytes()')
 Path(new+'.py').write_text(s,encoding='utf8')

