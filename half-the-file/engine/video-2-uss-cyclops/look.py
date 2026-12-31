import sys,math,subprocess,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageOps,ImageEnhance
W,H=1920,1080;A='/tmp/c2/a/';FD='/tmp/c2/font/'
BONE=(233,225,208);RED=(196,44,30);BLK=(12,11,10)
_c={}
def F(n,s,w=400):
    k=(n,s,w)
    if k not in _c:
        f=ImageFont.truetype(FD+n+'.ttf',s)
        if n in('Caslon','CaslonI','Franklin'):f.set_variation_by_axes([w])
        if n=='LeagueGothic':f.set_variation_by_axes([100])
        _c[k]=f
    return _c[k]
def tone(g,lo=(10,10,11),mid=(98,92,83),hi=(232,222,202)):
    return Image.merge('RGB',[g.point([int(np.interp(v,[0,118,255],[lo[c],mid[c],hi[c]])) for v in range(256)]) for c in range(3)])
def txt(im,p,s,f,col=BONE,a=1.,anchor='ls',tr=0):
    if a<=0:return
    m=Image.new('L',im.size);d=ImageDraw.Draw(m)
    if tr:
        x=p[0]
        for ch in s:d.text((x,p[1]),ch,font=f,fill=int(255*a),anchor=anchor);x+=f.getlength(ch)+tr
    else:d.text(p,s,font=f,fill=int(255*a),anchor=anchor)
    im.paste(col,(0,0),m)
e=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
yy,xx=np.mgrid[0:H//4,0:W//4];rr=np.hypot((xx-W/8)/(W/8),(yy-H/8)/(H/8));VIG=Image.merge('RGB',[Image.fromarray((255*(1-.55*np.clip(rr-.45,0,1)**1.5)).astype('u1')).resize((W,H),Image.BICUBIC)]*3)
def grain(i):
    r=np.random.default_rng(i%12);return Image.fromarray((128+r.standard_normal((H//2,W//2))*13).clip(0,255).astype('u1')).resize((W,H),Image.BILINEAR)
def finish(im,i):
    im=ImageChops.multiply(im,VIG);g=grain(i);im=ImageChops.overlay(im,Image.merge('RGB',[g]*3));r=np.random.default_rng(i)
    dx,dy=round(1.2*math.sin(i*.9)),round(1.6*math.sin(i*1.7));im=ImageChops.offset(im.resize((W+12,H+8),Image.BILINEAR),dx,dy).crop((6,4,W+6,H+4))
    return ImageEnhance.Brightness(im).enhance(1+.018*math.sin(i*2.3))
SHIP=Image.open(A+'ship.png').convert('L');PLAN=Image.open(A+'plan.png').convert('RGB').crop((0,20,3890,800))
PA=Image.fromarray((np.minimum(np.clip(np.arange(780)/110,0,1),np.clip((779-np.arange(780))/60,0,1))*255).astype('u1')[:,None].repeat(3890,1));PC=tuple(int(np.median(np.asarray(PLAN)[60:760:9,200:3700:9,c])) for c in range(3))
CR=ImageOps.autocontrast(Image.open('/tmp/c2/ph/h50636.jpg').convert('L').crop((60,0,560,742)),2)
def cam(im,cx,cy,w):
    h=w*H/W;return im.transform((W,H),Image.AFFINE,(w/W,0,cx-w/2,0,h/H,cy-h/2),Image.BICUBIC)
def shade(im,side='b',k=.85):
    g=np.zeros((H//4,W//4))
    if side=='b':g=np.clip((yy/(H/4)-.5)/.5,0,1)**1.2
    if side=='r':g=np.clip((xx/(W/4)-.38)/.3,0,1)
    if side=='l':g=np.clip(1-(xx/(W/4))/.6,0,1)
    im.paste(BLK,(0,0),Image.fromarray((g*255*k).astype('u1')).resize((W,H),Image.BICUBIC));return im
def s1(t):
    im=tone(cam(SHIP,1900-t*18,1010,3500-t*90));shade(im)
    txt(im,(110,905),'U.S.S. CYCLOPS',F('LeagueGothic',150),a=e((t-.5)*2.5),tr=5);txt(im,(114,965),'Left Barbados on March 4, 1918',F('CaslonI',44),a=e((t-1)*2.5));return im
def s2(t):
    im=Image.new('RGB',(W,H),(17,15,13));p=tone(CR,(16,14,12),(120,108,92),(236,226,204)).resize((640,950),Image.LANCZOS);c=Image.new('RGB',(720,1050),(222,212,190));c.paste(p,(40,40));z=1+.02*t
    m=Image.new('L',c.size,255);c=c.resize((int(720*z),int(1050*z)),Image.BICUBIC);m=m.resize(c.size);an=2.2-.25*t;c=c.rotate(an,Image.BICUBIC,expand=True);m=m.rotate(an,Image.BICUBIC,expand=True);x,y=1410-c.width//2,560-c.height//2
    sh=Image.new('L',(W,H));sh.paste(m,(x+18,y+26));im.paste((3,3,3),(0,0),sh.filter(ImageFilter.GaussianBlur(22)));im.paste(c,(x,y),m)
    txt(im,(130,520),'EARNEST CRAMMER',F('LeagueGothic',136),a=e((t-.4)*2.5),tr=4);txt(im,(134,590),'Seaman, U.S. Navy',F('CaslonI',46),a=e((t-.8)*2.5));txt(im,(134,655),'One of 306 people on board',F('Caslon',38),(170,161,145),a=e((t-1.3)*2.5));return im
def s3(t):
    src=PLAN.copy();o=Image.new('RGBA',src.size,(0,0,0,0));d=ImageDraw.Draw(o);k=e((t-.5)/1.1)
    X=[1462,1745,2036,2322,2612,2893];r=np.random.default_rng(3)
    for a,b in zip(X,X[1:]):
        y0,y1=698,698-int(112*k)
        if k>.02:
            top=[(x,y1+int(r.integers(-7,8))) for x in range(a+22,b-20,16)];d.polygon([(a+22,y0)]+top+[(b-22,y0)],fill=(58,44,38,235))
    src.paste(o,(0,0),o);amp=30*e((t-1.5)/.8)*(math.sin((t-1.5)*2.6)*.5+.5);M=[];cw,chh=0,0;w=3700-60*t;h=w*H/W;x0,y0=1960-w/2,430-h/2
    canvas=Image.new('RGB',(3890,2300),PC);canvas.paste(src,(0,700),PA);n=48
    for i in range(n):
        a,b=i*W//n,(i+1)*W//n;f=lambda x:amp*(1-((x0+x*w/W-1960)/1800)**2*1.9)
        ya,yb=f(a),f(b);xa,xb=x0+a*w/W,x0+b*w/W;M.append(((a,0,b,H),(xa,700+y0-ya,xa,700+y0+h-ya,xb,700+y0+h-yb,xb,700+y0-yb)))
    im=canvas.transform((W,H),Image.MESH,M,Image.BICUBIC);im=ImageChops.multiply(im,Image.new('RGB',(W,H),(236,222,196)));im=ImageEnhance.Contrast(im).enhance(1.25)
    txt(im,(110,190),'10,800 TONS OF ORE',F('LeagueGothic',128),(34,28,24),e((t-.7)*2.5),tr=4);txt(im,(114,246),'The ship\u2019s own builder\u2019s drawing, 1909',F('CaslonI',36),(84,72,60),e((t-.2)*2.5))
    if t>1.9:txt(im,(110,930),'Her deck moved with the waves.',F('CaslonI',62),RED,e((t-1.9)*2.5))
    return im
def s4(t):
    L=['MANY GERMANIC NAMES APPEAR','','I FEAR FATE WORSE THAN SINKING','','THOUGH POSSIBLY BASED ON','INSTINCTIVE DISLIKE FELT','TOWARDS MASTER'];p=Image.new('RGB',(2300,1500),(214,203,176));r=np.random.default_rng(1)
    n=Image.fromarray((r.standard_normal((94,144))*9+128).clip(0,255).astype('u1')).resize(p.size,Image.BICUBIC);p=ImageChops.overlay(p,Image.merge('RGB',[n]*3));f=F('Courier',92);q=0;d=ImageDraw.Draw(p)
    for j,s in enumerate(L):
        for c,ch in enumerate(s):
            q=r.integers(0,34);d.text((190+c*62+r.normal(0,1),240+j*150+r.normal(0,2.2)),ch,font=f,fill=tuple(v+int(q) for v in(36,31,29)))
    z=e((t-.9)/.9)
    if z>0:d.line([(186,240+2*150+104),(186+int(30*62*z),240+2*150+98)],fill=RED,width=11)
    p=p.rotate(-3.2+.3*t,Image.BICUBIC,fillcolor=(60,50,40));w=2130-50*t;im=cam(p,1130,640,w);b=im.filter(ImageFilter.GaussianBlur(9));m=np.clip(np.abs(yy/(H/4)-.42-.05*(xx/(W/4)-.5))/.3-.35,0,1);im=Image.composite(b,im,Image.fromarray((m*255).astype('u1')).resize((W,H)));txt(im,(W-70,H-50),'Recreation. Words from the consul\u2019s message, 1918',F('CaslonI',28),(70,58,46),1,'rs');return im
def s5(t):
    g=Image.open(A+'sea/%03d.jpg'%(1+min(118,int(t*24)))).convert('L').filter(ImageFilter.GaussianBlur(2.2));im=tone(ImageEnhance.Brightness(ImageOps.autocontrast(g,1)).enhance(.62));im=ImageEnhance.Contrast(im).enhance(1.15)
    a=e((t-.5)*2);f=F('LeagueGothic',430);txt(im,(W//2,H//2+155),'CYCLOPS',f,BONE,a,'ms')
    if a>0:txt(im,(W//2,H//2+245),'\u201cSon, she\u2019ll last as long as we do.\u201d',F('CaslonI',50),BONE,e((t-1.1)*2),'ms')
    return im
S=[(s1,3.4),(s2,3.2),(s3,4.6),(s4,3.4),(s5,4.2)];D=sum(d for _,d in S)
def frame(i):
    t=i/24
    for f,d in S:
        if t<d:return finish(f(t),i)
        t-=d
    return finish(s5(4.1),i)
def one(i):frame(i).save(f'/tmp/c2/fr/{i:04d}.jpg',quality=95)
if __name__=='__main__':
    import os;os.makedirs('/tmp/c2/fr',exist_ok=True)
    if sys.argv[1]=='s':
        t=0
        for k,(f,d) in enumerate(S):frame(int((t+d-.25)*24)).save(f'/tmp/c2/still{k+1}.png');t+=d
    else:
        with Pool(4) as p:p.map(one,range(int(D*24)),4)
        print(int(D*24),D)
