from optimized277 import *
import statistics,math,io,collections
from reportlab.lib.utils import ImageReader
root=Path('coreExpansion');root.mkdir(exist_ok=True)
new={}
for f in sorted(Path('.').glob('coreRicher?_v6.txt')):
 for line in linesof(f):
  if not line.strip():continue
  k,t,s=line.replace('s′|s,a','s′ given s,a').replace('π(a|s)','π(a given s)').split('|')
  assert k not in new,k
  new[k]=[t,s]
assert set(new)==priority,(set(new)-priority,priority-set(new))
figs={k:tuple(D[k][-1][0]) for k in sel}
figs.update({'ASG':(9,24),'Action Expert':(11,17),'BLIP-2':(10,23),'Flamingo':(10,22),'Q-Former':(10,24),'Syncphony':(9,6),'M-RoPE':(10,36),'CLIP':(10,9),'PhysWorld':(8,33),'MosaicMem':(13,25),'LLaVA':(10,16),'Fast WAM':(11,33),'Stable Diffusion':(1,29),'Transfusion':(10,41),'Teacher Forcing':(7,11),'Diffusion Forcing':(7,14),'Motion-Aware Loss':(9,12),'VLA':(11,16),'VLM':(10,15),'Projector':(10,18),'WAM':(11,24),'RL Token':(12,30),'World Model':(5,15),'SigLIP':(10,11),'IDM':(8,14),'UPDP':(14,40),'Visual Instruction Tuning':(10,17),'KV Cache':(7,25),'Rolling KV Cache':(7,32),'Exposure Bias':(7,19),'Actor–Critic':(12,16),'TD Learning':(12,19),'Bellman Equation':(12,17),'Action Planning':(11,12),'CFG':(9,26),'Conditional Flow Matching':(2,21),'Reflow':(2,44),'Euler Method':(2,11),'Trajectory Consistency':(8,9),'ImageWAM':(11,44),'Explicit Memory':(13,12),'Implicit Memory':(13,16),'Velocity Field':(2,16),'Token Merging':(10,34),'DPO':(10,29),'ControlNet':(1,51),'Video DiT':(11,32),'Temporal Layer':(3,9),'Object Motion':(3,51),'Text Encoder':(10,8),'Vision Encoder':(10,14)})
figs={k:v for k,v in figs.items() if k in flat}
def cleantext(t):
 return t.replace('s′ given s,a','s′|s,a').replace(' 이를 점검한다.','').replace(' 별도 평가가 필요하다.','').replace(' 토큰 내용이나 장면 의미가 같다는 뜻은 아니다.','').replace('−','-').replace('π(a given s)','π(a|s)').replace('x₀','x0').replace('x₁','x1').replace('∈',' in ').replace('↔','와').replace('chunk','청크').replace('결론내리','결론 내리')
for line in linesof('enrichCoreCorrections.txt'):
 k,a,c=line.split('|')
 if a:new[k][0]=a
 if c:new[k][1]=c
def pic(v,n):
 p=docs[v][n-1];r=fitz.Rect(p.get_image_info()[0]['bbox']);return p,r
seen=set()
for k in sorted(list(figs),key=lambda x:x not in priority):
 p,r=pic(*figs[k]);im=p.get_image_info(hashes=True)[0]['digest']
 if im in seen:del figs[k]
 seen.add(im)
paras={}
for k in flat:
 a,c=content[k]
 if k in priority:
  x,y=new[k]
  if k in ['CLIP','ASG','CFG','Conditional Flow Matching','Sigmoid Loss','Diffusion Forcing','Self-Forcing','POPE','Physical AI','Policy','Reflow','Action Head','SigLIP','Motion-Aware Loss','M-RoPE','Flow Matching','LLaVA','DPO','RL Token','Fast WAM','PhysWorld','Exposure Bias','IDM','Reward Function','MosaicMem','RoPE','Bellman Equation','Autoregressive Model','Teacher Forcing','Token Merging','Trajectory Consistency','UniPi']:
   if k not in ['Teacher Forcing','Token Merging','Trajectory Consistency','UniPi','Flow Matching','LLaVA','IDM','Reward Function','PhysWorld','RL Token']:c=''
  paras[k]=[('',a+(' '+c if c else '')),('원리',x),('적용',y)]
 else:paras[k]=[('',a+' '+c),('보충',examples[k])]
 paras[k]=[(l,cleantext(t)) for l,t in paras[k]]
print('terms/figures',len(flat),len(figs),'median',statistics.median(sum(len(s) for _,s in paras[k]) for k in priority))
if __name__=='__main__' and 'preview' in __import__('sys').argv:
 from PIL import Image,ImageDraw
 m=Image.new('RGB',(1000,((len(figs)+5)//6)*100),'white');draw=ImageDraw.Draw(m)
 for i,k in enumerate(sorted(figs)):
  p,r=pic(*figs[k]);pm=p.get_pixmap(clip=r,matrix=fitz.Matrix(.32,.32));im=Image.frombytes('RGB',(pm.width,pm.height),pm.samples);im.thumbnail((162,81));x=i%6*166;y=i//6*100;m.paste(im,(x,y));draw.text((x,y+81),str(i)+' '+k[:17].encode('ascii','ignore').decode(),'black')
 m.save('coreExpansion/contact.jpg');exit()


