"""Вырезает хромакей #00ff00 из site_kit/png/_raw_*.png -> site_kit/png/*.png, обрезка по контенту."""
import glob,os
from PIL import Image
for f in glob.glob('site_kit/png/_raw_*.png'):
    im=Image.open(f).convert('RGBA'); px=im.load(); W,H=im.size
    for y in range(H):
        for x in range(W):
            r,g,b,a=px[x,y]
            if g>150 and r<120 and b<120 and g-max(r,b)>90: px[x,y]=(0,0,0,0)
            elif g-max(r,b)>30 and g>100:  # зелёная кайма сглаживания
                px[x,y]=(r,min(g,max(r,b)+10),b,max(0,int(255*(1-(g-max(r,b))/120))))
    bb=im.getbbox()
    if bb: im=im.crop((max(bb[0]-10,0),max(bb[1]-10,0),min(bb[2]+10,W),min(bb[3]+10,H)))
    im.save(f.replace('_raw_',''))
    os.remove(f)
