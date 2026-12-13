import fitz,glob
f=glob.glob(r'D:\project\YSAI-26-2\Multimodal\Week7\*world models.pdf')[0];d=fitz.open(f)
for i in [9,10,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33]:print(i,' '.join(d[i-1].get_text().split())[:280])
