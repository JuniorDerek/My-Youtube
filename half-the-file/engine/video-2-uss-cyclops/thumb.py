import sys;sys.path.insert(0,'/tmp/c2')
from look import *
from hook2 import P
K=3800/790
LIFT=ImageOps.autocontrast(SHIP,1).point(lambda v:int(255*(v/255)**.72))
def grade(g,c=1.35,b=1.12,cut=2):return ImageEnhance.Brightness(ImageEnhance.Contrast(tone(ImageOps.autocontrast(g,cut),(6,7,9),(112,103,90),(250,240,218))).enhance(c)).enhance(b)
def grainy(im,s=9,seed=1):
    r=np.random.default_rng(seed);g=Image.fromarray((128+r.standard_normal((H,W))*s).clip(0,255).astype('u1'));return ImageChops.overlay(im,Image.merge('RGB',[g]*3))
def back(cx,cy,c=(52,46,40),d=(8,8,9)):
    q=np.clip(np.hypot((xx*4-cx)/1250,(yy*4-cy)/800),0,1)[...,None];a=np.array(c)*(1-q)+np.array(d)*q;return Image.fromarray(a.astype('u1')).resize((W,H),Image.BICUBIC)
def head(im,s,x,y,sz,col,tr=4,anchor='l'):
    f=F('LeagueGothic',sz);w=sum(f.getlength(c)+tr for c in s)-tr;x=x if anchor=='l' else x-w/2
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m);p=x
    for c in s:d.text((p,y),c,font=f,fill=255,anchor='ls');p+=f.getlength(c)+tr
    sh=m.filter(ImageFilter.GaussianBlur(18)).point(lambda v:min(235,int(v*1.6)));im.paste((0,0,0),(5,8),sh);im.paste(col,(0,0),m);return w
def piece(im,ph,poly,edge,ang,pv,to,s):
    """paste a torn piece of a photo: poly = photo area, edge = the same with white torn paper showing"""
    a=math.radians(ang);co,si=math.cos(a),math.sin(a);k=1/s;aff=(co*k,si*k,pv[0]-(co*to[0]+si*to[1])*k,-si*k,co*k,pv[1]-(-si*to[0]+co*to[1])*k)
    def M(q):m=Image.new('L',ph.size);ImageDraw.Draw(m).polygon(q,fill=255);return m.transform((W,H),Image.AFFINE,aff,Image.BICUBIC)
    e_=M(edge);sh=e_.filter(ImageFilter.GaussianBlur(26));im.paste((0,0,0),(10,22),sh.point(lambda v:int(v*.9)));im.paste((240,233,216),(0,0),e_);im.paste(ph.transform((W,H),Image.AFFINE,aff,Image.BICUBIC),(0,0),M(poly))
def t1():
    im=back(960,700,(70,60,50));ph=grade(LIFT,1.12,1.12);r=np.random.default_rng(12)
    x0,x1,y0,y1=60,3560,470,1540;mx=1800;ys=np.linspace(y0,y1,26);J=[(mx+int(46*math.sin(i*.8)+r.integers(-34,35)),int(y)) for i,y in enumerate(ys)];bd=30
    L=[(x0,y0)]+J+[(x0,y1)];LE=[(x0-bd,y0-bd),(J[0][0]+20,y0-bd)]+[(x+int(r.integers(22,44)),y) for x,y in J]+[(J[-1][0]+20,y1+bd),(x0-bd,y1+bd)]
    J2=[(x+6,y) for x,y in J];R=[(x1,y0)]+J2+[(x1,y1)];RE=[(x1+bd,y0-bd),(J2[0][0]-4,y0-bd)]+[(x-int(r.integers(4,12)),y) for x,y in J2]+[(J2[-1][0]-4,y1+bd),(x1+bd,y1+bd)]
    s=.565;piece(im,ph,L,LE,7.5,(mx,y1),(905,1090),s);piece(im,ph,R,RE,-7.5,(mx,y1),(1030,1090),s)
    head(im,'HE WAS ',74,322,340,(250,242,222),8);f=F('LeagueGothic',340);w=sum(f.getlength(c)+8 for c in 'HE WAS ');head(im,'WARNED',74+w,322,340,(228,44,28),8);return im
def t2():
    g=LIFT.copy();s=W/3560;box=(90,57,90+3560,57+2002)
    for a,b,d_ in((600,900,330),(2170,2390,240)):q_=Image.new('L',(b-a,520),0);ImageDraw.Draw(q_).rectangle([45,60,b-a-45,519],fill=255);g.paste(g.crop((a-d_,340,b-d_,860)),(a,340),q_.filter(ImageFilter.GaussianBlur(20)))
    ph=grade(g,1.15,1.12).crop(box).resize((W,H),Image.LANCZOS)
    Q=[(33,214),(70,212),(128,211),(131,196),(142,174),(163,172),(500,174),(502,148),(530,147),(533,196),(562,196),(566,178),(588,178),(592,200),(640,201),(700,200),(738,194),(750,212),(742,232),(728,266),(560,270),(300,270),(40,271)]
    q=[((x*K-box[0])*s,(y*K-box[1])*s) for x,y in Q];m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon(q,fill=255)
    hole=back(960,480,(222,44,28),(150,20,14));im=ph.copy();im.paste((250,244,228),(0,0),m.filter(ImageFilter.MaxFilter(9)));im.paste(hole,(0,0),m)
    sh=ImageChops.multiply(m,ImageChops.invert(ImageChops.offset(m,9,14)).filter(ImageFilter.GaussianBlur(9)));im.paste((0,0,0),(0,0),sh)
    im=shade(im,'b',.8);head(im,'NO S.O.S.',74,1010,380,(250,242,222),8);return im
def t3():
    g=P['bow'] if P['bow'].mode=='L' else P['bow'].convert('L');w,h=g.size;print(w,h)
    ph=grade(g.point(lambda v:int(255*(v/255)**.85)),1.2,1.0);im=ph.resize((1600,int(1600*h/w)),Image.LANCZOS);o=Image.new('RGB',(W,H),(8,8,9));o.paste(im,(W-1600+130,-30))
    a=np.clip((np.arange(W)-460)/560,0,1);m=Image.fromarray((a*255).astype('u1')[None].repeat(H,0));o=Image.composite(o,Image.new('RGB',(W,H),(9,9,10)),m);o=shade(o,'b',.8)
    head(o,'WORSE',74,400,370,(228,44,28),8);head(o,'THAN',74,720,300,(250,242,222),8);head(o,'SINKING',74,1020,300,(250,242,222),8);return o
for i,t in enumerate((t1,t2,t3),1):
    im=grainy(t(),7);im.resize((1280,720),Image.LANCZOS).save(f'th/{i}.png');im.resize((1280,720),Image.LANCZOS).save(f'th/{i}.jpg',quality=93)
o=Image.new('RGB',(1300*1+660,1480),(30,30,30))
for i in range(3):
    m=Image.open(f'th/{i+1}.png');o.paste(m.resize((960,540),Image.LANCZOS),((i%2)*980,(i//2)*560));o.paste(m.resize((168,94),Image.LANCZOS),(1000+i*190,700))
o.save('mat.png')
