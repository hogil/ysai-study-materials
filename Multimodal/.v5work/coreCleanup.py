from pathlib import Path
p=Path('moreCoreRender.py')
s=p.read_text(encoding='utf-8-sig')
s=s[:s.index("  if k in ['CLIP'")]+"""  if flat.index(k)<219 and k not in {'Explicit Memory','Cross-Attention','ControlNet','Depth Map','ImageWAM','Object Motion','Autoregressive Model','IDM','KV Cache','MosaicMem','PhysWorld','Ground-Truth Conditioning','Teacher Forcing','World Model','Projector','Camera Pose','SigLIP','DPO','Implicit Memory','Action Expert','Critic','Causal Attention','Reinforcement Learning','Vision Encoder','DiT','Diffusion Model'}:c=''
  if k=='LLaVA':a='LLaVA는 사진을 여러 위치의 시각 토큰으로 표현하고 질문과 함께 읽어 답변을 생성한다. CLIP의 전역 유사도 하나로 후보 문장을 고르는 방식과 달리 답변을 한 토큰씩 만들 수 있다.'
  if k=='Flow Matching':a='Flow Matching은 현재 위치와 시각에서 표본이 움직일 속도를 학습한다. 그림에서 Flow는 출발점이 시간에 따라 어디로 가는지를, Velocity는 그 궤적에서 순간적으로 어느 방향으로 얼마나 빠르게 움직이는지를 나타낸다.'
  if k=='GenCeption':a='GenCeption은 비디오를 그리도록 학습한 모델을 깊이 추정, 영역 분할, 관절 위치 추정에 활용한다. 생성 중 익힌 공간과 시간의 정보를 다른 시각 과제로 옮길 수 있는지 살피는 방법이다.'
""" +s[s.index('  paras[k]='):]
s=s.replace('return p,r',"""import numpy as np
 pm=p.get_pixmap(clip=r,matrix=fitz.Matrix(1,1),colorspace=fitz.csGRAY)
 ar=np.frombuffer(pm.samples,dtype=np.uint8).reshape(pm.height,pm.width)
 yy,xx=np.where(ar<219)
 if len(xx):
  w,h=r.width,r.height
  trim=fitz.Rect(r.x0+w*max(0,xx.min()-6)/pm.width,r.y0+h*max(0,yy.min()-6)/pm.height,r.x0+w*min(pm.width,xx.max()+7)/pm.width,r.y0+h*min(pm.height,yy.max()+7)/pm.height)
  if trim.width>90 and trim.height>55:r=trim
 return p,r""")
p.write_text(s,encoding='utf8')
