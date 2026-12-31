import sys;sys.argv=['x','q'];sys.path.insert(0,'/tmp/sh19')
from v import *
import glob
# rusty red dusk sea, the formation, one plane already gone to an outline
t=3.3;P_,Q,fv=CAM['chase'];G=env.view(P_(t),Q(t),fv,9,lay=((-700,.45,.9),));g=env.img(G,1.1)
im=Image.merge('RGB',[g.point([int(np.interp(v,[0,60,130,255],q)) for v in range(256)]) for q in([10,92,204,255],[4,12,40,190],[6,12,24,140])])
L,a=planes('chase',t*24,.8,1.25)
bb=(0,560,1080,1180);k=1.0
fr=Image.new('RGB',(W,H));fr.paste(im);im=fr
Lr=Image.merge('RGB',[L.point([int(np.interp(v,[0,60,200,255],q)) for v in range(256)]) for q in([6,44,240,255],[5,30,214,250],[8,34,190,236])])
S=1.1;sz=(int(W*S),int(H*S));Lr=Lr.resize(sz,Image.BICUBIC);a=a.resize(sz,Image.BICUBIC);ox,oy=-int(W*(S-1)/2)-5,260
sh=Image.new('L',(W,H));sh.paste(a,(ox+40,oy+80));im.paste((20,2,4),(0,0),sh.filter(ImageFilter.GaussianBlur(14)).point(lambda q:int(q*.6)))
m=Image.new('L',(W,H));m.paste(a,(ox,oy));c=Image.new('RGB',(W,H));c.paste(Lr,(ox,oy));im.paste(c,(0,0),m)
gr=np.clip(1-yy/(H/4)/.62,0,1)**.8;im.paste((14,2,4),(0,0),Image.fromarray((gr*225).astype('u1')).resize((W,H),Image.BICUBIC));im=shade(im,'b',.8)
for s,y,z in(('27 MEN',560,440),('ONE NIGHT',890,325)):
    f=F('LeagueGothic',z);h=Image.new('L',(W,H));ImageDraw.Draw(h).text((548,y+12),s,font=f,fill=255,anchor='ms',stroke_width=8);im.paste((0,0,0),(0,0),h.filter(ImageFilter.GaussianBlur(16)));ImageDraw.Draw(im).text((540,y),s,font=f,fill=(255,249,232),anchor='ms');print(f.getlength(s))
n=np.random.default_rng(2).normal(0,5,(H,W,1));im=Image.fromarray((np.asarray(im)+n).clip(0,255).astype('u1'))
im.resize((2160,3840),Image.LANCZOS).save('/tmp/sh19/tn.jpg',quality=92);im.resize((540,960)).save('/tmp/sh19/tn_s.png')
