# Flight 19 vertical Short. Times v = seconds in the full voiceover / finished video.
import sys;sys.path[:0]=['/tmp/sh19','/tmp/sh']
from hook2v import *
import env,wave,re,random
SEG=[(31.18,36.25),(.62,30.45),(36.72,47.0),(52.28,58.92),(59.44,63.95)];TOT=sum(b-a for a,b in SEG)
WD=[]
for l in sorted(open('/tmp/sh19/words.txt'),key=lambda l:float(l.split('-')[0])):
    a,b=map(float,l.split()[0].split('-'));q=[z.split('±')[0].split('@') for z in l.split()[1:]];q=[[w,float(t)] for w,t in q];q[0][1]=a
    q[-1][0]+='.' if q[-1][0] in('men','board','back','too','hours','night','day','them','listening','survives') else ','
    if q[-1][0]=='day,' or q[-1][0]=='bombers,':q[-1][0]='day.'
    WD+=q
FX={'let':'let\u2019s','us':None,'seven':'seven'}
i=0;W_=[]
for w,t in WD:
    if w=='us':continue
    W_.append(('let\u2019s' if w=='let' else w,t))
WD=W_
HIDE=[(31.1,34.3),(2.7,5.8),(10.1,12.2),(17.6,19.6),(24.3,26.3),(37.7,41.2),(42.3,47.)]
GR=[];cur=[]
for w,t in WD:
    if not any(a<=t<b for a,b in SEG) or any(a<=t<b for a,b in HIDE):
        if cur:GR.append(cur);cur=[]
        continue
    if cur and (t-cur[-1][1]>1.2 or sum(len(x[0])+1 for x in cur)+len(w)>19 or cur[-1][0][-1] in '.,:'):GR.append(cur);cur=[]
    cur.append((w,t))
if cur:GR.append(cur)
def caption(im,v):
    g=None
    for i,q in enumerate(GR):
        if q[0][1]<=v+.02:g=(i,q)
    if not g:return
    i,q=g;end=q[-1][1]+1.0
    if i+1<len(GR):end=min(end,GR[i+1][0][1])
    if v>=end or any(a<=v<b for a,b in HIDE):return
    f=F('LeagueGothic',118);sp=26;ws=[w.upper().rstrip(',') for w,_ in q];L=sum(f.getlength(x) for x in ws)+sp*(len(ws)-1);x=525-L/2;y=1395;n=sum(1 for _,t in q if v>=t-.02)
    m=Image.new('L',(W//4,H//4));d=ImageDraw.Draw(m);X=x
    for s in ws[:n]:d.text((X/4,y/4),s,font=F('LeagueGothic',30),fill=255,anchor='ls',stroke_width=3);X+=f.getlength(s)+sp
    im.paste((0,0,0),(0,0),m.filter(ImageFilter.GaussianBlur(3)).point(lambda q:min(225,q*2)).resize((W,H),Image.BICUBIC));X=x
    for s in ws[:n]:txt(im,(X,y),s,f,BONE);X+=f.getlength(s)+sp
ap=lambda v,t,sp=12:max(0,min(1,(v-t)*sp+.35)) if v>=t-.02 else 0
def line(im,y,ws,sz,v,col=BONE,sp=.2,tr=4,fn='LeagueGothic',x=None,halo=.55):
    """words [(word,time)] landing one by one on one centred line"""
    f=F(fn,sz);g=sz*sp;L=[f.getlength(w)+tr*(len(w)-1) for w,_ in ws];X=(525-(sum(L)+g*(len(ws)-1))/2) if x is None else x
    if halo:
        m=Image.new('L',(W//4,H//4));d=ImageDraw.Draw(m);q=X
        for (w,t),l in zip(ws,L):
            if v>=t-.02:d.text((q/4,y/4),w,font=F(fn,max(8,sz//4)),fill=int(255*ap(v,t)),anchor='ls',stroke_width=2)
            q+=l+g
        im.paste((0,0,0),(0,0),m.filter(ImageFilter.GaussianBlur(7)).point(lambda q:min(255,int(q*2.2*halo))).resize((W,H),Image.BICUBIC))
    for (w,t),l in zip(ws,L):txt(im,(X,y),w,f,col,ap(v,t),tr=tr);X+=l+g
_pl={}
def planes(shot,n,g=1.0,b=1.0):
    n=max(0,int(n));k=f'/tmp/sh19/r/{shot}{n:04d}.png'
    while not __import__('os').path.exists(k) and n>0:n-=1;k=f'/tmp/sh19/r/{shot}{n:04d}.png'
    im=Image.open(k).resize((W,H),Image.BICUBIC);a=im.getchannel('A');L=im.convert('L').point(lambda q:int(min(255,(q/255)**g*255*b)));return L,a
CAM={'chase':(lambda t:(-78+8*t,-330+13*t,190-6*t),lambda t:(2-1.5*t,-62,-32),58),'over':(lambda t:(84-9*t,196-8*t,-74+4*t),lambda t:(0,-46,-2),54),'solo':(lambda t:(-74+3.5*t,34-9*t,13),lambda t:(0,-17+1.2*t,-7),44)}
def air(shot,t,with_=True,lay=((-700,.5,.9),),g=1.,mul=1.,bank=0,pg=.85,pb=1.15,**k):
    P_,Q,fv=CAM[shot];G=env.view(P_(t),Q(t),fv,t+3,lay=lay,**k);im=env.img(G,g)
    if mul!=1:im=ImageEnhance.Brightness(im).enhance(mul)
    if with_:
        L,a=planes(shot,t*24,pg,pb*mul)
        if bank>0:   # a cloud bank closes over them
            m=bankm(t,bank);a=ImageChops.multiply(a,ImageChops.invert(m))
        im.paste(L,(0,0),a)
    if bank>0:im=Image.composite(ImageEnhance.Brightness(BK[1]).enhance(mul*.95),im,m)
    return im
BK=[]
def bankm(t,k):
    if not BK:
        n=env.fn(1024,lambda q,a:np.exp(-(q/200)**2)*(q>1)/q**1.75,21);l=(n-np.roll(n,(20,-20),(0,1)))/.35;BK.append(n);BK.append(None);BK.append(l)
    n,l=BK[0],BK[2];o=int(t*60)
    c=np.roll(n,(o,-o//3),(0,1))[:960,:540];s=np.roll(l,(o,-o//3),(0,1))[:960,:540];BK[1]=Image.fromarray(np.clip(168+22*s,60,235).astype('u1')).resize((W,H),Image.BICUBIC)
    yv=np.linspace(-.6,.6,960)[:,None];m=np.clip((c*.8-yv*0+k*5.2-3.0)/1.5,0,1);return Image.fromarray((m*m*(3-2*m)*255).astype('u1')).resize((W,H),Image.BICUBIC)
def cap_shade(im,k=.55):return shade(im,'b',k)
def grad(im,y1,k):
    g=np.clip(1-yy/(H/4)/(y1/H),0,1)**1.1;im.paste(BLK,(0,0),Image.fromarray((g*255*k).astype('u1')).resize((W,H),Image.BICUBIC));return im
# ---- clock
def clockface():
    n=1900;im=Image.new('L',(n,n),0);d=ImageDraw.Draw(im);c=n/2
    d.ellipse([20,20,n-20,n-20],fill=70);d.ellipse([70,70,n-70,n-70],fill=26);d.ellipse([95,95,n-95,n-95],fill=196)
    for i in range(60):
        a=i*math.pi/30;r1=835;r0=760 if i%5==0 else 800;w=16 if i%5==0 else 5;d.line([c+r0*math.sin(a),c-r0*math.cos(a),c+r1*math.sin(a),c-r1*math.cos(a)],fill=30,width=w)
    f=F('LeagueGothic',190)
    for i in range(1,13):a=i*math.pi/6;d.text((c+635*math.sin(a),c-635*math.cos(a)),str(i),font=f,fill=28,anchor='mm')
    g=Image.fromarray((env.fn(1024,lambda k,a:np.exp(-(k/200)**2)/k**1.3,9)*9+128).clip(0,255).astype('u1')).resize((n,n),Image.BICUBIC);y,x=np.mgrid[0:n,0:n]
    l=(1.12-.55*np.hypot((x-n*.36)/n,(y-n*.3)/n)).clip(0,1.2);im=ImageChops.overlay(im,g);return Image.fromarray((np.asarray(im)*l).clip(0,255).astype('u1'))
CK=[]
def clock(v):
    if not CK:CK.append(clockface())
    im=CK[0].copy();u=v-.62;mn=130-6.*(1-e(u/1.0))+.0;c=950;sh=Image.new('L',im.size,0);ds=ImageDraw.Draw(sh);d=ImageDraw.Draw(im)
    def hand(dr,ang,l,w,o,fl):
        s,co=math.sin(ang),math.cos(ang);dr.polygon([(c+s*l+o,c-co*l+o*1.6),(c+co*w+o,c+s*w+o*1.6),(c-s*120+o,c+co*120+o*1.6),(c-co*w+o,c-s*w+o*1.6)],fill=fl)
    A_=[(mn/720*2*math.pi,440,27),(mn%60/60*2*math.pi,740,18)]
    for a,l,w in A_:hand(ds,a,l,w,16,150)
    im.paste(20,(0,0),sh.filter(ImageFilter.GaussianBlur(12)))
    for a,l,w in A_:hand(d,a,l,w,0,18)
    d.ellipse([c-38,c-38,c+38,c+38],fill=24);bg=Image.new('L',(2700,3400),14);bg.paste(im,(400,560),MSK());im=cam(bg,1350+25-20*u,1510+240,1500-60*u);return tone(im)
_m=[]
def MSK():
    if not _m:m=Image.new('L',(1900,1900));ImageDraw.Draw(m).ellipse([20,20,1880,1880],fill=255);_m.append(m)
    return _m[0]
# ---- map
FL=(-80.15,26.07);TR=[FL,(-77.87,26.03),(-78.2,27.21),FL]
import hook2v as H2
IC=[]
def icon(im,p,ang,px,col=INK,a=1.):
    if not IC:
        m=Image.open('/tmp/sh19/top.png').getchannel('A');IC.append(m.crop(m.getbbox()))
    m=IC[0].resize((px,int(px*IC[0].height/IC[0].width)),Image.LANCZOS).rotate(-ang,Image.BICUBIC,expand=True)
    if a<1:m=m.point(lambda q:int(q*a))
    im.paste(col,(int(p[0]-m.width/2),int(p[1]-m.height/2)),m)
def lab(im,p,s,sz=56,a=1.,anc='ls',col=INK,fn='Caslon'):txt(im,p,s,F(fn,sz,700),col,a,anc)
def geo(w,lo,la):return mapv(lo,la,w)
def route_(v):
    u=v-12.55;im,p=geo(330-6*u,-78.95,26.45);q=[p(*a) for a in TR];L=[math.dist(a,b) for a,b in zip(q,q[1:])];go=e((v-13.1)/3.9)*sum(L);o=[q[0]];pos,ang=q[0],90
    for i,l in enumerate(L):
        k=max(0,min(1,go/l));pos=(q[i][0]+(q[i+1][0]-q[i][0])*k,q[i][1]+(q[i+1][1]-q[i][1])*k);o.append(pos);ang=math.degrees(math.atan2(q[i+1][0]-q[i][0],-(q[i+1][1]-q[i][1])));go-=l
        if go<=0:break
    dash(im,o,RED,10);dot(im,q[0],17,INK);lab(im,(q[0][0]-20,q[0][1]+86),'Fort Lauderdale',58,1,'ms') if False else lab(im,(q[0][0]+34,q[0][1]-34),'Fort Lauderdale',58)
    x,y=p(-78.25,27.72);lab(im,(x,y),'The Bahamas',54,A(v,12.8),'ms')
    if v>13.0:
        t=math.radians(ang)
        for a,b in((0,-34),(-34,0),(34,0),(-68,34),(68,34)):icon(im,(pos[0]+a*math.cos(t)-b*math.sin(t),pos[1]+a*math.sin(t)+b*math.cos(t)),ang,62,(24,20,17))
    return im
def search(v):
    u=v-36.72;im,p=geo(560-7*u,-78.3,27.4);hz=[]
    n=15;pr=(v-37.2)/4.6;ov=Image.new('L',(W,H));d=ImageDraw.Draw(ov)
    for i in range(n):
        x=-80.3+i*.36;s=(i*7%n)/n*.4;q=max(0,min(1,(pr-s)/.6));y0,y1=(23.6,31.4) if i%2 else(31.4,23.6)
        if q>0:
            a=p(x,y0);b=p(x,y0+(y1-y0)*q);d.line([a,b],fill=205,width=5)
            if q<1:hz.append((b,0 if i%2 else 180))
    im.paste(RED,(0,0),ov.filter(ImageFilter.GaussianBlur(.8)))
    for b,r in hz:icon(im,b,r,58,(24,20,17))
    a=p(*FL);dot(im,a,14,INK);lab(im,(a[0]-14,a[1]+70),'Fort Lauderdale',46,1,'rs') if False else None
    return grad(im,900,.8*e((v-37.7)/.3))
# ---- radio
def dialm():
    k=1;im=Image.new('L',(1500,1500),9);d=ImageDraw.Draw(im);g=Image.new('L',(375,375));ImageDraw.Draw(g).ellipse([37,37,338,338],fill=120);im.paste(150,(0,0),g.filter(ImageFilter.GaussianBlur(20)).resize((1500,1500)).point(lambda q:q//2))
    d.ellipse([170,170,1330,1330],fill=34,outline=96,width=12);d.ellipse([196,196,1304,1304],fill=178)
    for i in range(61):
        a=math.radians(-120+i*4);b=i%5==0;r1=520;r0=r1-(62 if b else 34);d.line([750+r0*math.sin(a),750-r0*math.cos(a),750+r1*math.sin(a),750-r1*math.cos(a)],fill=24,width=9 if b else 4)
        if i%10==0:d.text((750+385*math.sin(a),750-385*math.cos(a)),str(3+i//10),font=F('LeagueGothic',110),fill=24,anchor='mm')
    d.text((750,1035),'MEGACYCLES',font=F('LeagueGothic',62),fill=40,anchor='mm')
    y,x=np.mgrid[0:1500,0:1500];l=(1.16-.8*np.hypot((x-600)/1500,(y-520)/1500)).clip(0,1.2);return Image.fromarray((np.asarray(im)*l).clip(0,255).astype('u1'))
DL=[];w_=wave.open('/mnt/project-files/mystery/video-1-flight-19/voiceover/full-voiceover-algenib.wav');SR=w_.getframerate();_ch=w_.getnchannels();VO=np.frombuffer(w_.readframes(SR*66),'i2').reshape(-1,_ch)[:,0].astype('f4')/32768
def lev(t):i=int(t*SR);return float(np.sqrt((VO[max(0,i-SR//60):i+SR//60]**2).mean())) if i>0 else 0
def radio(v):
    if not DL:DL.append(dialm())
    u=v-53.75;m=DL[0].copy();d=ImageDraw.Draw(m);a=math.radians(-60+95*(.5-.5*math.cos(u*.95))+2.2*math.sin(v*13)*lev(v)*8);s,c=math.sin(a),math.cos(a)
    for o,fl,w in((9,90,13),(0,14,11)):d.polygon([(750+505*s+o,750-505*c+o),(750+c*w+o,750+s*w+o),(750-90*s+o,750+90*c+o),(750-c*w+o,750-s*w+o)],fill=fl)
    d.ellipse([705,705,795,795],fill=22);B=Image.new('L',(1500,2667),9);B.paste(m,(0,330));w=1330-26*u;im=tone(cam(B,750,1170,w));fl=.93+.05*math.sin(v*21)+.03*math.sin(v*47);im=ImageEnhance.Brightness(im).enhance(fl)
    pts=[]
    for x in range(0,W+1,6):
        tt=v-(W-x)/W*1.6;q=lev(tt)*520*(.35+.65*math.sin(math.pi*x/W));pts.append((x,1600+q*(math.sin(x*.11-v*26)+.5*math.sin(x*.27+1))))
    g=Image.new('L',(W//4,H//4));ImageDraw.Draw(g).line([(x/4,y/4) for x,y in pts],fill=210,width=3);im.paste(RED,(0,0),g.filter(ImageFilter.GaussianBlur(5)).resize((W,H),Image.BICUBIC));ImageDraw.Draw(im).line(pts,fill=(226,96,72),width=5,joint='curve');return im
def fit(m,cx,k,cy=.5):
    h=m.height*k;w=h*W/H;return cam(m,min(max(cx*m.width,w/2),m.width-w/2),min(max(cy*m.height,h/2),m.height-h/2),w)
def sea(n,br):return tone(ImageEnhance.Brightness(ImageOps.autocontrast(cam(Image.open(f'/tmp/c2/fm/sea/{max(1,int(n)):03d}.jpg').convert('L'),960,540,607).filter(ImageFilter.GaussianBlur(2)),1)).enhance(br))
MR=ImageOps.autocontrast(Image.open('/tmp/v/data/ph/mariner.jpg').convert('L'),1)
def scene(v):
    if 31<v<36.7:
        t=(v-31.18)*.95;im=tone(air('chase',t,g=1.1,mul=.85,bank=max(0,(v-34.15)/1.7),pg=.9,pb=1.45));grad(im,1000,.6);k=e((v-35.75)/.4)
        line(im,430,[('6',31.28),('AIRCRAFT',31.63)],270,v);line(im,690,[('27',32.91),('MEN',33.68)],270,v,RED);return Image.blend(im,black(),k*.9) if k else im
    if v<2.72:im=clock(v);return shade(im,'b',.75)
    if v<5.8:
        im=tone(air('over',(v-2.72)*.8,False,lay=((900,.35,.9),(2600,-.1,.8),),mul=.72,g=1.1));line(im,800,[('DECEMBER',2.92),('5',3.33)],270,v);line(im,1200,[('1945',3.96)],420,v,RED);return im
    if v<10.1:
        im=tone(air('over',v-5.8,lay=((900,.45,.9),(2600,0.,.8)),mul=.92,pg=.95,pb=.95));return cap_shade(im,.7)
    if v<12.5:
        im=tone(air('chase',2.6+(v-10.1),mul=.9,pg=.8));grad(im,1000,.55);line(im,560,[('14',10.22),('MEN',10.96)],420,v,tr=8);line(im,690,[('on board',11.35)],110,v,fn='CaslonI',tr=0);return im
    if v<17.6:return route_(v)
    if v<20.2:
        im=tone(air('over',(v-17.6)+4,False,lay=((900,.2,.9),(2600,-.2,.8)),mul=.6,g=1.15));line(im,800,[('NONE',17.74),('OF',17.95),('THEM',18.05)],232,v);line(im,1080,[('CAME',18.31),('BACK.',18.65)],282,v,RED);return im
    if v<26.7:
        u=v-20.2;im=tone(fit(MR,.40+.035*u,.92-.055*u,.52));im=shade(im,'b',.8);txt(im,(525,1690),'Same type of aircraft, not the one lost',F('CaslonI',40),BONE,.85*A(v,20.5),'ms')
        if v>24.3:im=grad(im,1000,.75*e((v-24.3)/.3))
        line(im,560,[('13',24.71),('MORE',25.45)],330,v);line(im,860,[('MEN',25.77)],330,v,RED);return im
    if v<31:
        u=v-26.7;P_=(0,0,0);G=env.view((0,0,60),(0,100,52),46,u+9,alt=420,v=60,lay=((1500,.3,.9),(700,.75,.6)),night=True,sky=(70,120),sun=(.14,1));im=tone(ImageEnhance.Brightness(env.img(G,1.35)).enhance(.62))
        x,y=300+92*u,700-34*u;b=(1-e((v-29.5)/.35))*(.55+.45*(math.sin(v*9)>-.2))
        if b>.02:
            g=Image.new('L',(W//4,H//4));d=ImageDraw.Draw(g)
            for r,q in((26,40),(13,90),(5,255)):d.ellipse([x/4-r,y/4-r,x/4+r,y/4+r],fill=int(q*b))
            im.paste((255,214,150),(0,0),g.filter(ImageFilter.GaussianBlur(3)).resize((W,H),Image.BICUBIC));dot(im,(x,y),7,(255,246,224),b)
            g=Image.new('L',(W//4,H//4));ImageDraw.Draw(g).polygon([(x/4-3,275),(x/4+3,275),(x/4+16,470),(x/4-16,470)],fill=int(46*b));im.paste((255,204,140),(0,0),g.filter(ImageFilter.GaussianBlur(6)).resize((W,H),Image.BICUBIC))
        return im
    if v<42.2:
        im=search(v);line(im,430,[('5',38.02),('DAYS',38.5)],300,v);line(im,660,[('200+',39.85),('PLANES',40.41),('A',40.82),('DAY',40.88)],158,v);return im
    if v<47.3:
        im=sea(250+(v-42.2)*24,.46);s=205
        for y,w in((640,[('NOBODY',42.53),('FOUND',42.96)]),(860,[('A',43.43),('SINGLE',43.88)]),(1080,[('CONFIRMED',44.7)]),(1300,[('PIECE',45.2),('OF',45.58),('ANY',45.81)]),(1520,[('OF',46.36),('THEM.',46.5)])):line(im,y,w,s,v,RED if y==1080 else BONE)
        return im
    if v<53.75:
        im=tone(air('solo',(v-52.28)*1.,lay=((-500,.35,.9),(1800,.1,.7)),mul=.88,g=1.1,pg=1.,pb=1.1));return cap_shade(im,.7)
    if v<59.2:return cap_shade(radio(v),.35)
    im=sea(90+(v-59.44)*24,.5);line(im,860,[('FLIGHT',59.6),('19',59.75)],330,v,tr=8);line(im,985,[('The full story is on Half The File',60.1)],58,v,fn='CaslonI',tr=0);k=e((v-63.45)/.45);return Image.blend(im,black(),k) if k>0 else im
def vt(t):
    for a,b in SEG:
        if t<b-a:return a+t
        t-=b-a
    return SEG[-1][1]-.01
def fr2(i):v=vt(i/24);im=scene(v);caption(im,v);return finish(im,i)
N=int(TOT*24)
def still(a):fr2(int(a[1])).resize((270,480),Image.LANCZOS).save(f'/tmp/sh19/s{a[0]:02d}.png')
def chunk(k,m):
    a,b=N*k//m,N*(k+1)//m;p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-threads','1',f'/tmp/sh19/c{k:02d}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(fr2(i).tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__':
    if sys.argv[1]=='s':
        q=[int(N*(i+.6)/28) for i in range(28)]
        with Pool(4) as p:p.map(still,list(enumerate(q)))
        o=Image.new('RGB',(270*7,480*4))
        for i in range(28):o.paste(Image.open(f'/tmp/sh19/s{i:02d}.png'),(i%7*270,i//7*480))
        o.save('/tmp/sh19/sheet.png');print(TOT,N,[' '.join(w for w,_ in g) for g in GR])
    elif sys.argv[1]!='q':chunk(int(sys.argv[1]),int(sys.argv[2]))
