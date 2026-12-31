from kit import *
import hook as hk
from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageFont,ImageEnhance
import numpy as np,math
XB=lambda s:F('x',s);YEL=(255,206,40);WHT=(255,255,255);RD=(255,58,44)
AV=hk.avenger(1100)
def put(fr,c,px,ang,ghost=False,sh=(46,70),bright=1.35):
    im=AV.resize((px,int(px*AV.height/AV.width)),Image.LANCZOS)
    if ghost:
        a=im.getchannel('A').point(lambda v:255 if v>128 else 0);e=ImageChops.subtract(a.filter(ImageFilter.MaxFilter(9)),a.filter(ImageFilter.MinFilter(3)));o=Image.new('RGBA',im.size,(255,255,255,0));o.putalpha(e.filter(ImageFilter.GaussianBlur(1)));im=o
    else:
        rgb=ImageEnhance.Contrast(ImageEnhance.Brightness(im.convert('RGB')).enhance(bright)).enhance(1.15);rgb.putalpha(im.getchannel('A'));im=rgb
    im=im.rotate(ang,Image.BICUBIC,expand=True);x,y=int(c[0]-im.width/2),int(c[1]-im.height/2)
    if not ghost:
        s=Image.new('L',(W,H));s.paste(im.getchannel('A'),(x+sh[0],y+sh[1]));fr.paste((2,8,14),(0,0),s.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.6)))
    fr.paste(im,(x,y),im)
def big(fr,p,s,size,col,anchor='ls',box=None):
    f=XB(size);m=Image.new('L',(W,H));ImageDraw.Draw(m).text(p,s,font=f,fill=255,anchor=anchor);fr.paste((0,0,0),(0,0),m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14)).point(lambda v:min(255,int(v*1.4))))
    d=ImageDraw.Draw(fr)
    if box:b=d.textbbox(p,s,font=f,anchor=anchor);d.rectangle([b[0]-34,b[1]-28,b[2]+34,b[3]+28],fill=box)
    d.text(p,s,font=f,fill=col,anchor=anchor)
def grad(fr,x1,k=.8):
    g=Image.fromarray((np.clip(1-np.arange(W)/x1,0,1)**.8*255*k).astype('u1')[None].repeat(H,0));fr.paste((2,8,16),(0,0),g)
def oce(b=1.35):return ImageEnhance.Color(ImageEnhance.Brightness(hk.ocean(3,((6,34,58),(18,86,118),(150,214,222)))).enhance(b)).enhance(1.2)
def A():
    fr=oce(1.1);grad(fr,1150,.85)
    for c in((1190,830),(1480,830),(1770,790),(1760,190)):put(fr,c,320,38,True)
    put(fr,(1370,400),760,38)
    big(fr,(70,500),'NEVER',285,WHT);big(fr,(70,785),'FOUND',285,YEL);return fr
def B():
    fr,p=RG.view(-78.25,26.75,6.6)
    fr=ImageEnhance.Color(ImageEnhance.Brightness(fr).enhance(1.75)).enhance(1.5)
    h=p(*FTL);hk.glowline(fr,[h,(760,h[1]-20),(960,640),(1300,610)],RD,22)
    for i in range(3):dot(fr,h,24+i*24,YEL,(1,.4,.2)[i])
    big(fr,(h[0]-10,h[1]+190),'HOME',130,YEL,'ms')
    for o in((0,0),(-190,-130),(-190,130),(-380,-260),(-380,260)):put(fr,(1740+o[0]*.8,680+o[1]*.95),265,-90,sh=(18,26),bright=1.75)
    big(fr,(80,270),'WRONG WAY',215,WHT,'ls',RD);return fr
def C():
    fr=oce(1.05);tri=[(1400,60),(1880,930),(920,930)]
    m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon(tri,fill=80);fr.paste((255,190,30),(0,0),m);hk.glowline(fr,tri+[tri[0]],YEL,16)
    for c in((1400,360),(1280,565),(1520,565),(1160,780),(1640,780)):put(fr,c,235,0,sh=(24,40))
    grad(fr,1000,.75)
    big(fr,(70,490),'14 MEN',230,WHT);big(fr,(70,760),'GONE',290,YEL);return fr
if __name__=='__main__':
    ims=[f() for f in(A,B,C)];o=Image.new('RGB',(1920,1080+0),(20,20,20))
    for n,i in zip('abc',ims):i.resize((1280,720),Image.LANCZOS).save(f'/tmp/v/out/thumb-{n}.png')
    for k,i in enumerate(ims):o.paste(i.resize((952,536),Image.LANCZOS),((k%2)*968,(k//2)*544));o.paste(i.resize((168,94),Image.LANCZOS),(1000+k*220,700))
    o.save('/tmp/v/out/thumbs.png')
