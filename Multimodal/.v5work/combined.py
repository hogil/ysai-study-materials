from pathlib import Path
exec(Path('termbook.py').read_text(encoding='utf-8-sig').split('rows.sort')[0])
def read(f):return Path(f+'.txt').read_text(encoding='utf-8-sig').strip().splitlines()
D={}
def refs(s):return [tuple(map(int,x.split('.'))) for x in s.replace(',',' ').split()]
anchors=dict(zip('ASG CFG CLIP Flow_Matching LLaVA UniPi PhysWorld RL_Token MosaicMem World_Model Reflow CG'.replace('_','~').split(),['9.24 9.25 9.30 14.47','2.32 9.26 9.29 14.19','10.9 10.13 10.17 14.50','2.12 2.16 2.21 14.13','10.16 10.17 10.18 14.52','8.6 8.9 8.14 14.40','8.27 8.33 8.40 14.43','12.23 12.30 12.31 14.67','13.19 13.25 13.28 14.72','5.13 5.15 6.11 14.30','2.43 2.44 2.53 14.16','2.30']))
for (en,ko,h,r),s,line in zip(rows,read('glossmain'),read('indexterms'),strict=True):
 assert line.startswith(en+'|')
 k=en.split(' · ')[0];a=anchors.get(k.replace(' ','~'))
 D[k]=[en,ko,s,refs(a) if a else h+r]
A='1.17 1.16 1.18 1.14 1.7 3.12 1.13 1.13 1.28 1.39 1.43 1.52 14.12 2.7 2.7 2.14 2.16 2.21 2.30 2.31 2.46 2.55 2.56 2.53 2.54 3.3 3.9 3.14 3.15 3.17 3.23 3.25 3.24 3.50 3.51 3.55 4.20 4.22 4.22 4.23 4.29 4.29 4.24'
B='5.15 5.13 5.15 5.15 5.27 5.35 6.5 6.12 6.15 6.19 6.20 6.26 6.27 6.28 7.6 7.11 7.36 7.36 7.23 7.39 7.35 7.32 7.42 7.43 8.3 8.17 8.19 8.21 8.40 8.37 8.14 8.15 8.23 9.3 9.6 9.6 9.50 9.49 9.48 9.41 9.50 9.3'
for f in 'ABCDE':
 for i,line in enumerate(read('terms'+f)):
  k,ko,s,*m=map(str.strip,line.split('|'))
  if k in ['Classifier Guidance','Audio-to-Video Generation']:continue
  if f in 'AB':rr=refs([A,B][f=='B'].split()[i])
  elif f=='C':rr=[(int(m[0])-1,int(m[-1]))]
  else:rr=refs(m[-1])
  en=k;k=k.split(' · ')[0]
  if k in D:
   rr+=D[k][-1]
   if f=='C':s=D[k][2]+' '+s
  D[k]=[en,ko,s,rr]
D['Conditional Flow Matching'][2]='목표 표본 등 조건을 고정하면 개별 경로에서 정답 속도를 쉽게 계산할 수 있다. 여러 경로에서 이 속도를 예측하도록 제곱 오차를 줄이면 현재 위치와 시각에 따른 평균 속도장을 학습한다. 여기서 조건은 생성 지시문과 구별된다.'
D['Cheating Behavior'][2]='정책이 학습된 환경의 예측 오류를 이용해 높은 보상을 얻는 현상이다. 예를 들어 모델 속에서만 충돌을 피하는 행동은 실제 환경에서 실패할 수 있다. 모델 안에서 얻은 점수와 실제 수행 결과를 비교해야 하는 이유다.'
for k,v in dict(CLIP='Contrastive Language–Image Pretraining',LLaVA='Large Language and Vision Assistant',VQA='Visual Question Answering',MSE='Mean Squared Error',SNR='Signal-to-Noise Ratio',MLP='Multilayer Perceptron',SFT='Supervised Fine-Tuning',OCR='Optical Character Recognition',PSNR='Peak Signal-to-Noise Ratio',SLAM='Simultaneous Localization and Mapping',FID='Fréchet Inception Distance',FVD='Fréchet Video Distance',A2V='Audio-to-Video Generation',V2A='Video-to-Audio Generation',T2I='Text-to-Image Generation',T2V='Text-to-Video Generation',SAC='Soft Actor-Critic',TD3='Twin Delayed Deep Deterministic Policy Gradient',RoPE='Rotary Position Embedding',**{'Conditional Flow Matching':'CFM','KV Cache':'Key–Value Cache'}).items():D[k][0]=k+' · '+v
extra=set('Seed|Overfitting|Generalization|Cosine Similarity|Feature Space|Bottleneck|Inverse Kinematics|Backpropagation'.split('|'))
def key(k):return re.sub('[^a-z0-9]','',k.lower().replace('π','pi'))
keys=sorted(D,key=key)
for k in keys:
 en,ko,s,r=D[k];D[k][-1]=sorted(set(r))
 if len(set(r))>4 or any(x not in P for x in r):print(k,r,[x for x in r if x not in P])
import json
Path('combined.json').write_text(json.dumps([D,keys,list(extra),{j:p.name for j,p in paths.items()}],ensure_ascii=False),encoding='utf8')
print(len(D))

