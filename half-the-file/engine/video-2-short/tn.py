import sys;sys.path.insert(0,'/tmp/c2')
exec(open('/tmp/c2/thumb2.py').read().split("if __name__")[0])
from hook2 import *
s=a1(330,-95,' ').convert('RGB');print(s.size)
k=s.width/1280;s=s.crop((int(150*k),int(150*k),int(1130*k),int(720*k)));s=s.resize((1080,int(1080*s.height/s.width)),Image.LANCZOS)
top=np.asarray(s)[:6].mean(0);y0=1060;im=np.zeros((1920,1080,3),float)
c=np.array([176,18,14.])
for y in range(y0+170):
    f=(y/(y0+170))**1.3;im[y]=c*(1-f)+top*f
im=Image.fromarray(im.clip(0,255).astype('u1')).filter(ImageFilter.GaussianBlur(24));m=Image.new('L',s.size,255);a=np.ones((s.height,1080));a[:170]=(np.linspace(0,1,170)**1.5)[:,None];im2=Image.new('RGB',(1080,1920),(6,4,5));im2.paste(im.crop((0,0,1080,y0+170)),(0,0));im2.paste(s,(0,y0),Image.fromarray((a*255).astype('u1')));im=im2
f=ImageFont.truetype(FD+'LeagueGothic.ttf',430);f.set_variation_by_axes([100])
sh=Image.new('L',im.size);d=ImageDraw.Draw(sh);L=[('HE WAS',640),('WARNED',1075)]
for t,y in L:d.text((548,y+12),t,font=f,fill=255,anchor='ms',stroke_width=8)
im.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(16)));d=ImageDraw.Draw(im)
for t,y in L:d.text((540,y),t,font=f,fill=(255,249,232),anchor='ms')
g=np.random.default_rng(2).normal(0,5,(1920,1080,1));im=Image.fromarray((np.asarray(im)+g).clip(0,255).astype('u1'))
im.resize((2160,3840),Image.LANCZOS).save('/tmp/sh/tn.jpg',quality=92);im.resize((540,960)).save('/tmp/sh/tn_s.png')
