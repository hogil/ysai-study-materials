from compactread import *
for w in map(int,sys.argv[1:]):
 for j in ([5,6] if w==7 else [w-1]):print(' '.join(str(p.number+1)+p.get_text().splitlines()[2][:6] for p in doc(j) if '강의 해설' in p.get_text()))
 for i,(k,s) in enumerate(src(w)):
  words=list(dict.fromkeys(a[:7] for a in re.findall(r'[a-zA-Z가-힣0-9]+',s) if re.search(r'데이터|디퓨|프레임|액션|월드|로봇|프롬|샘플|레이어|손실|플로|학습|입력|출력|퀴즈|생성|모델|조건|이미지|인코|메모|시험|확률|속도|박스|프러|그림|질문|아키|정답|노이|카메라|위치|로스|비디오|소리|오디오|와이|예측|시뮬|변환|토큰|어텐|로봇|벡터|교수|기울|색깔|모션|텍스트|피처|버전|액터|보상|공간|[a-zA-Z]{2}',a)))
  print(i,s[:8],','.join(words[0:4]),s[len(s)//2:len(s)//2+9])
