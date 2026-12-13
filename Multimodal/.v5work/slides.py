import fitz,glob,os
from PIL import Image,ImageDraw
paths=sorted(glob.glob('../Week*/*.pdf'),key=lambda p:(int(p.split('Week')[1].split(os.sep)[0]),-len(p) if 'Week4' in p else len(p)))
for i,p in enumerate(paths,1):
 d=fitz.open(p); print(i,p,len(d)); o=Image.new('RGB',(1000,160*((len(d)+3)//4)),'white')
 for j,s in enumerate(d):
  a=s.get_pixmap(matrix=fitz.Matrix(1600/s.rect.width,1600/s.rect.width)); im=Image.frombytes('RGB',(a.width,a.height),a.samples);im.save(f'{i}_{j+1}.jpg',quality=90);im.thumbnail((248,139));x=j%4*250;y=j//4*160;o.paste(im,(x,y));ImageDraw.Draw(o).text((x,y+139),str(j+1),fill='black')
 o.save(f'm{i}.jpg')
