from PIL import Image,ImageDraw
import sys
a=[tuple(map(int,u.split('_'))) for u in sys.argv[1:]]
out=Image.new('RGB',(4*300,190*((len(a)+3)//4)),'white');d=ImageDraw.Draw(out)
for n,(j,p) in enumerate(a):
 im=Image.open(f'{j}_{p}.jpg');im.thumbnail((298,166));x=n%4*300;y=n//4*190;out.paste(im,(x,y));d.text((x,y+167),f'{j}_{p}',fill='red')
out.save('grid.jpg',quality=88)
