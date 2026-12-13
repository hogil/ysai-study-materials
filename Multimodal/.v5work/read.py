import fitz,glob,os
for w in [7,8,9]:
 p=glob.glob(os.path.join(r'D:\project\YSAI-26-2\Multimodal',f'Week{w}','*.pdf'))
 for f in p:
  print('\n',f)
  d=fitz.open(f)
  for i in range(len(d)):
   if i+1 in ([3,4,5,11,18,34] if w==7 else [3,4,5,9] if w==8 else [3,36]): print(i+1,' '.join(d[i].get_text().split())[:350])
