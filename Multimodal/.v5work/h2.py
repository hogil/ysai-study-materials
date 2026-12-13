import fitz,glob,os
for w,ps in [(8,list(range(23,37))),(9,list(range(4,8))+list(range(13,17))+list(range(23,36)))]:
 f=glob.glob(os.path.join(r'D:\project\YSAI-26-2\Multimodal',f'Week{w}','*.pdf'))[0];d=fitz.open(f);print('W',w)
 for p in ps:print(p,' '.join(d[p-1].get_text().split())[:220])
