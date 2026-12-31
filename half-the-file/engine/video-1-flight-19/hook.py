import sys,os,json,math,subprocess,wave,random
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
W,H,FPS=1920,1080,24
DUR=65.25
BG=(7,12,21);INK=(236,231,219);AMB=(236,168,64);RED=(214,69,56);DIM=(128,140,156)
SRC='/mnt/project-files/mystery/video-1-flight-19/voiceover/full-voiceover-algenib.wav'
FD='/usr/share/fonts/'
_f={}
def F(n,s):
    p={'b':'opentype/inter/InterDisplay-Bold.otf','m':'opentype/inter/InterDisplay-Medium.otf','x':'opentype/inter/Inter-ExtraBold.otf','mono':'truetype/jetbrains-mono/JetBrainsMono-Bold.ttf','monor':'truetype/jetbrains-mono/JetBrainsMono-Medium.ttf'}[n]
    if (n,s) not in _f:
        try:_f[n,s]=ImageFont.truetype(FD+p,s)
        except OSError:_f[n,s]=ImageFont.truetype(FD+'truetype/jetbrains-mono/JetBrainsMono-Bold.ttf',s)
    return _f[n,s]
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ez(t,a,b): x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def out(t,a,b): x=cl((t-a)/(b-a)); return 1-(1-x)**3
mix=lambda a,b,k:tuple(int(x+(y-x)*k) for x,y in zip(a,b))
rng=np.random.default_rng(19);R=random.Random(19)
def fnoise(h,w,fn,seed):
    r=np.random.default_rng(seed);n=np.fft.rfft2(r.standard_normal((h,w)).astype('f4'))
    ky=np.fft.fftfreq(h)[:,None]*h;kx=np.fft.rfftfreq(w)[None]*w
    k=np.hypot(kx,ky)+1e-6;a=np.arctan2(ky,kx)
    x=np.fft.irfft2(n*fn(k,a),s=(h,w));x-=x.mean();x/=x.std();return x
def im8(x):return Image.fromarray(np.clip(x,0,255).astype('u1'))
# ---------- textures
def sea(seed):
    s=fnoise(1500,2400,lambda k,a:np.exp(-(k/330)**2)*(k>5)/k**1.05*(.12+np.abs(np.cos(a-1.15))**3),seed)
    gx=np.gradient(s,axis=0)+.5*np.gradient(s,axis=1);gx/=gx.std()
    return im8(92+gx*24+s*9)
def tile(i):
    o=Image.new('L',(i.width*2,i.height*2));[o.paste(i,(x*i.width,y*i.height)) for x in(0,1) for y in(0,1)];return o
SEA=[tile(sea(1)),tile(sea(2))]
def cloud(seed,cut):
    s=fnoise(750,1200,lambda k,a:np.exp(-(k/170)**2)*(k>1.5)/k**1.75,seed)
    m=np.clip((s-cut)/1.5,0,1)**1.1
    return im8(m*215).resize((2880,1800),Image.BICUBIC)
CLD=[tile(cloud(3,.35)),tile(cloud(8,.9))]
yy,xx=np.mgrid[0:H//4,0:W//4];rr=np.hypot((xx-W/8)/(W/8),(yy-H/8)/(H/8))
VIG=im8(255*(1-.5*np.clip((rr-.35)/1.05,0,1)**1.7)).resize((W,H),Image.BICUBIC);VIG=Image.merge('RGB',[VIG]*3)
GR=[Image.merge('RGB',[im8(128+np.random.default_rng(50+i).standard_normal((H,W))*6.5)]*3) for i in range(5)]
def scroll(im,x,y,z=1.):
    return im.transform((W,H),Image.AFFINE,(1/z,0,x,0,1/z,y),Image.BILINEAR)
def lut(im,lo,mid,hi):
    r=[]
    for c in range(3):
        r.append(im.point([int(np.interp(v,[40,100,200],[lo[c],mid[c],hi[c]])) for v in range(256)]))
    return Image.merge('RGB',r)
def ocean(t,pal,vx=14,vy=38):
    a=scroll(SEA[0],(40+vx*t)%2400,(-vy*t)%1500,1.05)
    b=scroll(SEA[1],(60+vx*.75*t)%2400,(-vy*.82*t)%1500,1.0)
    return lut(Image.blend(a,b,.5+.08*math.sin(t*1.3)),*pal)
DAY=((8,26,42),(25,62,86),(142,182,192));NIGHT=((5,13,23),(17,38,57),(108,140,160))
# ---------- aircraft (plan view, nose up), drawn 3x and reduced
def body(d,pts,col,s,cx):  # mirrored polygon in feet
    p=[(cx+x*s,y*s) for x,y in pts]+[(cx-x*s,y*s) for x,y in reversed(pts)];d.polygon(p,fill=col)
def shade(im,k=26):
    a=im.getchannel('A');bl=a.filter(ImageFilter.GaussianBlur(k))
    off=ImageChops.offset(bl,-k,-k);dark=ImageChops.subtract(bl,off,1,128)
    l=np.asarray(dark,'i2')-128
    arr=np.asarray(im).astype('i2').copy();arr[...,:3]=np.clip(arr[...,:3]-l[...,None]*.42,0,255);return Image.fromarray(arr.astype('u1'),'RGBA')
def star(d,x,y,r):
    d.rectangle([x-r*2,y-r*.32,x+r*2,y+r*.32],fill=(222,224,220,255));d.ellipse([x-r,y-r,x+r,y+r],fill=(24,40,66,255))
    d.polygon([(x+(r*.95 if i%2==0 else r*.38)*math.sin(i*math.pi/5),y-(r*.95 if i%2==0 else r*.38)*math.cos(i*math.pi/5)) for i in range(10)],fill=(226,228,224,255))
def avenger(px):
    s=30.;w,h=int(58*s),int(44*s);im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);c=w/2;C=(98,118,140,255);C2=(84,104,126,255)
    body(d,[(0,9.6),(8,9.9),(19,11.4),(25,13.2),(26.8,14.8),(26.9,16.4),(25.4,17.6),(14,18.9),(8,19.6),(0,19.8)],C2,s,c)
    body(d,[(0,33.2),(4,33.5),(9.2,35),(10.5,36.3),(10.2,37.6),(8,38.4),(0,38.8)],C2,s,c)
    for x in (8.6,):
        for q in(-1,1):d.line([(c+q*x*s,10*s),(c+q*x*s,19.4*s)],fill=(48,62,78,255),width=5)
    for q in(-1,1):
        d.line([(c+q*13*s,17.2*s),(c+q*24.8*s,15.9*s)],fill=(50,64,80,255),width=5)
        d.line([(c+q*1.2*s,37*s),(c+q*9.6*s,36.6*s)],fill=(50,64,80,255),width=4)
    star(d,c-17.5*s,14.4*s,2.0*s)
    body(d,[(0,2.2),(1.5,2.3),(2.3,3.1),(2.45,5),(2.5,10),(2.4,17),(2.0,24),(1.2,32),(.55,39),(0,41.2)],C,s,c)
    body(d,[(0,2.2),(1.5,2.3),(2.3,3.1),(2.42,6.4),(0,6.6)],(56,70,86,255),s,c)
    body(d,[(0,9.6),(.9,10),(1.2,11.5),(1.2,20.5),(.8,22.4),(0,22.8)],(24,34,46,255),s,c)
    for y in (11.6,13.4,15.2,17,18.8,20.6): d.line([(c-1.2*s,y*s),(c+1.2*s,y*s)],fill=(112,130,146,255),width=5)
    d.line([(c,34*s),(c,41.4*s)],fill=(96,114,132,255),width=12)
    im=shade(im)
    p=Image.new('RGBA',(w,h));ImageDraw.Draw(p).ellipse([c-6.5*s,1.2*s,c+6.5*s,2.5*s],fill=(200,210,215,60));im.alpha_composite(p)
    return im.resize((px,int(px*h/w)),Image.LANCZOS)
def mariner(px):
    s=15.;w,h=int(124*s),int(88*s);im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);c=w/2;C=(78,94,112,255);C2=(66,82,100,255)
    body(d,[(0,22.5),(14,22.8),(34,25),(54,28.6),(58.4,30.6),(58.8,32.4),(56.5,34),(34,36.6),(14,38.6),(0,39)],C2,s,c)
    body(d,[(0,68.5),(12,69.4),(17,71),(17.4,74),(12,75.6),(0,76.2)],C2,s,c)
    for q in(-1,1):
        d.polygon([(c+q*x*s,y*s) for x,y in[(16.2,65.5),(17.6,66),(18.6,78),(17,79)]],fill=(92,108,126,255))
        d.line([(c+q*22*s,36.6*s),(c+q*53*s,32.8*s)],fill=(50,64,80,255),width=4)
        X=c+q*15.5*s
        d.polygon([(X-2.7*s,18*s),(X-1.8*s,16.4*s),(X+1.8*s,16.4*s),(X+2.7*s,18*s),(X+2.7*s,30*s),(X+1*s,43*s),(X-1*s,43*s),(X-2.7*s,30*s)],fill=C)
        d.rectangle([X-2.7*s,18*s,X+2.7*s,21*s],fill=(54,68,84,255))
    star(d,c-42*s,30.6*s,2.9*s)
    body(d,[(0,3),(2.6,3.8),(4.4,7),(5,13),(5,34),(4.3,48),(2.8,64),(1.5,76),(0,80.5)],C,s,c)
    body(d,[(0,3.2),(2.2,4.2),(2.9,6.6),(0,7.4)],(34,46,60,255),s,c)
    body(d,[(0,12.2),(2.8,13),(3,16.4),(0,17)],(24,34,46,255),s,c)
    d.ellipse([c-1.9*s,18.4*s,c+1.9*s,24*s],fill=(96,112,128,255));d.ellipse([c-1.7*s,44*s,c+1.7*s,48*s],fill=(30,42,56,255))
    im=shade(im,16)
    p=Image.new('RGBA',(w,h));q=ImageDraw.Draw(p)
    for X in(c-15.5*s,c+15.5*s):q.ellipse([X-8.2*s,15*s,X+8.2*s,16.8*s],fill=(200,210,215,55))
    im.alpha_composite(p);return im.resize((px,int(px*h/w)),Image.LANCZOS)
HDG=-24
def prep(im,blur=9):
    im=im.rotate(HDG,Image.BICUBIC,expand=True);a=im.getchannel('A')
    pad=Image.new('L',(im.width+80,im.height+80));pad.paste(a,(40,40));sh=pad.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(v*.5))
    return im,sh
AV=prep(avenger(330));PB=prep(mariner(900),13)
def put(fr,pl,x,y,sx=70,sy=95,al=1.,tint=None):
    im,sh=pl
    fx,fy=x-math.floor(x),y-math.floor(y)
    im=im.transform(im.size,Image.AFFINE,(1,0,-fx,0,1,-fy),Image.BILINEAR);x,y=int(math.floor(x)),int(math.floor(y))
    if al<1: im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*al)));sh=sh.point(lambda v:int(v*al))
    fr.paste((2,6,12),(x-sh.width//2+sx,y-sh.height//2+sy),sh);fr.paste(im,(x-im.width//2,y-im.height//2),im)
def clouds(fr,t,i,v,col,op):
    m=scroll(CLD[i],(100+v*.35*t)%2880,(-v*t)%1800,1.0)
    if op<1:m=m.point(lambda q:int(q*op))
    fr.paste(col,(0,0),m)
# ---------- photos
def photo(f,lo=(5,11,20),mid=(66,86,104),hi=(236,230,214)):
    im=Image.open('/tmp/v/data/ph/'+f).convert('L');im=im.point([int(255*cl((v-12)/232)**1.18) for v in range(256)])
    return Image.merge('RGB',[im.point([int(np.interp(v,[0,115,255],[lo[c],mid[c],hi[c]])) for v in range(256)]) for c in range(3)])
def pan(im,z,cx,cy):  # z=1 fills the width; cx,cy = centre as a fraction
    k=max(W/im.width,H/im.height)*z;w,h=W/k,H/k
    x=cl(cx*im.width-w/2,0,im.width-w);y=cl(cy*im.height-h/2,0,im.height-h)
    return im.transform((W,H),Image.AFFINE,(1/k,0,x,0,1/k,y),Image.BICUBIC)
def tag(fr,t,a,s='Photo: U.S. Navy. Same type of aircraft, not the one lost.'):
    text(fr,(W-60,H-52),s,F('m',26),(190,198,204),out(t,a,a+.5)*.85,'rm')
MPH=photo('mariner.jpg')
# ---------- text
def text(fr,xy,s,f,col=INK,al=1.,anchor='la',track=0,shadow=True):
    if al<=.01:return
    d=ImageDraw.Draw(fr)
    if track:
        w=sum(d.textlength(c,font=f)+track for c in s)-track;x=xy[0]-(w/2 if anchor[0]=='m' else w if anchor[0]=='r' else 0)
        pos=[]
        for c in s:pos.append((x,c));x+=d.textlength(c,font=f)+track
    else:pos=[(xy[0],s)]
    m=Image.new('L',(W,H));q=ImageDraw.Draw(m)
    for x,c in pos:q.text((x,xy[1]),c,font=f,fill=255,anchor=('l'+anchor[1]) if track else anchor)
    bb=m.getbbox()
    if not bb:return
    bb=(max(0,bb[0]-30),max(0,bb[1]-30),min(W,bb[2]+30),min(H,bb[3]+30));m=m.crop(bb)
    if shadow:fr.paste((0,0,0),bb[:2],m.resize((m.width//4+1,m.height//4+1)).filter(ImageFilter.GaussianBlur(3)).resize(m.size).point(lambda v:int(min(255,v*1.1)*al*.75)))
    fr.paste(col,bb[:2],m.point(lambda v:int(v*al)))
def black():return Image.new('RGB',(W,H),(4,7,12))
# ---------- map
LON0,LON1=-83.6,-73.4;S=W/(LON1-LON0);KY=S/math.cos(math.radians(27));LATC=26.95
def P(lo,la):return((lo-LON0)*S,H/2-(la-LATC)*KY)
def rings():
    for f in('ne_10m_land','ne_10m_minor_islands'):
        for g in json.load(open(f'/tmp/v/data/{f}.geojson'))['features']:
            g=g['geometry']
            for poly in([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
                a=np.array(poly[0])[:,:2]
                if a[:,0].max()>LON0-1 and a[:,0].min()<LON1+1 and a[:,1].max()>22 and a[:,1].min()<32:yield a
def basemap():
    k=2;m=Image.new('L',(W*k,H*k));d=ImageDraw.Draw(m);o=Image.new('L',(W*k,H*k));e=ImageDraw.Draw(o)
    for a in rings():
        p=[(np.clip(x*k,-9000,9000),np.clip(y*k,-9000,9000)) for x,y in(P(*c) for c in a)]
        if len(p)>2:d.polygon(p,fill=255);e.line(p+[p[0]],fill=255,width=3)
    m=m.resize((W,H),Image.LANCZOS);o=o.resize((W,H),Image.LANCZOS)
    fr=Image.new('RGB',(W,H),(9,17,29));g=ImageDraw.Draw(fr)
    for lo in range(-83,-73):x=P(lo,27)[0];g.line([(x,0),(x,H)],fill=(16,28,43))
    for la in range(23,32):y=P(-80,la)[1];g.line([(0,y),(W,y)],fill=(16,28,43))
    gl=m.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(9)).resize((W,H),Image.BICUBIC);fr.paste((26,52,74),(0,0),gl.point(lambda v:int(v*.6)))
    fr.paste((44,62,80),(0,0),m);fr.paste((104,126,144),(0,0),o)
    text(fr,(P(-81.55,27.9)),'FLORIDA',F('m',34),(170,184,196),1,'mm',10,False)
    text(fr,(P(-76.75,25.78)),'THE BAHAMAS',F('m',30),(170,184,196),1,'mm',8,False)
    text(fr,(P(-75.2,29.4)),'ATLANTIC OCEAN',F('m',28),(74,96,118),1,'mm',12,False)
    return fr
MAP=basemap()
FL=(-80.15,26.07);RT=[FL,(-77.87,26.03),(-78.2,27.21),FL]
def cam(t,cx,cy,z):return lambda p:((p[0]-cx)*z+W/2,(p[1]-cy)*z+H/2)
def mapv(cx,cy,z):
    return MAP.transform((W,H),Image.AFFINE,(1/z,0,cx-W/2/z,0,1/z,cy-H/2/z),Image.BICUBIC)
def glowline(fr,pts,col,w=5):
    if len(pts)<2:return
    s=Image.new('L',(W//4,H//4));ImageDraw.Draw(s).line([(x/4,y/4) for x,y in pts],fill=200,width=4);s=s.filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BILINEAR)
    fr.paste(col,(0,0),s.point(lambda v:int(v*.75)))
    x0=int(max(0,min(p[0] for p in pts)-20));y0=int(max(0,min(p[1] for p in pts)-20));x1=int(min(W,max(p[0] for p in pts)+20));y1=int(min(H,max(p[1] for p in pts)+20))
    if x1<=x0 or y1<=y0:return
    m=Image.new('L',((x1-x0)*2,(y1-y0)*2));d=ImageDraw.Draw(m);q=[((x-x0)*2,(y-y0)*2) for x,y in pts];d.line(q,fill=255,width=w*2,joint='curve')
    fr.paste(col,(x0,y0),m.resize((x1-x0,y1-y0),Image.LANCZOS))
def dot(fr,p,r,col,al=1.):
    k=4;n=int(r*2+4);m=Image.new('L',(n*k,n*k));ImageDraw.Draw(m).ellipse([2*k,2*k,(n-2)*k,(n-2)*k],fill=int(255*al));fr.paste(col,(int(p[0]-n/2),int(p[1]-n/2)),m.resize((n,n),Image.LANCZOS))
def icon(pl,px,col):
    a=pl.getchannel('A');a=a.resize((px,int(px*a.height/a.width)),Image.LANCZOS);return a
AVI=avenger(400);PBI=mariner(520)
# ---------- audio envelope
w_=wave.open(SRC);SR=w_.getframerate();CH=w_.getnchannels()
AUD=np.frombuffer(w_.readframes(int(DUR*SR)),'i2').reshape(-1,CH)[:,0].astype('f4')/32768
hop=SR//120;ENV=np.sqrt(np.add.reduceat(AUD**2,np.arange(0,len(AUD),hop))/hop)
def env(t):
    i=int(t*120);return float(ENV[max(0,i-1):i+2].mean()) if 0<=i<len(ENV)-2 else 0.
# ---------- scenes
FORM=[(960,400),(660,560),(1240,590),(390,745),(1500,800)]
def flying(t):
    fr=ocean(t,DAY);clouds(fr,t+20,0,95,(150,174,186),.42)
    z=t-4.6
    for i,(x,y) in enumerate(FORM):put(fr,AV,x+z*5+7*math.sin(t*.7+i*1.9),y-z*4+6*math.sin(t*.55+i*2.7))
    clouds(fr,t+7,1,190,(178,196,204),.5)
    return Image.blend(fr,Image.new('RGB',(W,H),BG),.16)
def s_date(t):
    # 2:10 PM on "ten past two", the date on "December fifth", the year on "nineteen forty-five"
    fr=black();a='2:10 PM';b='DECEMBER 5';c=', 1945';f=F('mono',84);g=F('mono',72)
    n=int(cl((t-.8)/.7)*len(a));m=int(cl((t-3.0)/.6)*len(b))+int(cl((t-4.05)/.9)*len(c));b+=c
    x1=W/2-f.getlength(a)/2;x2=W/2-g.getlength(b)/2
    text(fr,(x1,410),a[:n],f,AMB);text(fr,(x2,550),b[:m],g,INK)
    if int(t*2.6)%2==0 or .8<t<1.5 or 3.0<t<3.6 or 4.05<t<4.95:
        xx,yy,h=(x1+f.getlength(a[:n])+10,424,76) if t<2.7 else(x2+g.getlength(b[:m])+10,562,64)
        ImageDraw.Draw(fr).rectangle([xx,yy,xx+34,yy+h],fill=AMB)
    return fr
def lower(fr,t,a,b,big,small,x=120,y=860,a2=None):
    # a2: the second line waits for its own spoken word
    k=out(t,a,a+.45)*(1-ez(t,b-.35,b));k2=k if a2 is None else out(t,a2,a2+.4)*(1-ez(t,b-.35,b))
    if k<.02:return
    dx=(1-out(t,a,a+.45))*-30
    ImageDraw.Draw(fr).rectangle([x+dx,y+4,x+dx+7,y+4+int((112 if a2 is None else 66+46*k2)*k)],fill=AMB)
    text(fr,(x+34+dx,y),big,F('b',62),INK,k)
    if k2>.02:text(fr,(x+36+dx,y+76),small,F('m',40),(206,214,220),k2)
def s_fly(t):
    fr=flying(t);lower(fr,t,8.1,10.35,'Fort Lauderdale, Florida','Five Navy bombers take off')
    if t>10.4:
        k=out(t,10.45,10.8);k2=out(t,11.05,11.4);n=int(round(14*out(t,10.45,11.0)))
        text(fr,(120,740),str(n),F('b',250),AMB,k,'la');text(fr,(120+F('b',250).getlength('14')+36,905),'men on board',F('b',72),INK,k2)
    return fr
def s_route(t):
    z=1.42+.035*(t-12.7);cx,cy=P(-79.0,26.6);fr=mapv(cx,cy,z);C=cam(t,cx,cy,z)
    pts=[C(P(*p)) for p in RT];L=[math.dist(pts[i],pts[i+1]) for i in range(3)];go=ez(t,13.5,17.3)*sum(L);o=[pts[0]];pos=pts[0];ang=0
    for i in range(3):
        q=cl(go/L[i]);go-=L[i];pos=(pts[i][0]+(pts[i+1][0]-pts[i][0])*q,pts[i][1]+(pts[i+1][1]-pts[i][1])*q);o.append(pos);ang=math.degrees(math.atan2(pts[i+1][0]-pts[i][0],-(pts[i+1][1]-pts[i][1])))
        if go<=0:break
    glowline(fr,o,AMB,5);dot(fr,pts[0],11,INK);text(fr,(pts[0][0]-26,pts[0][1]+34),'Fort Lauderdale',F('b',36),INK,1,'rm')
    a=icon(AVI,64,0).rotate(-ang,Image.BICUBIC,expand=True)
    if t>13.4:fr.paste(INK,(int(pos[0]-a.width/2),int(pos[1]-a.height/2)),a)
    lower(fr,t,13.2,17.75,'Training flight','About three hours, out and back',a2=15.85)
    return fr
def s_none(t):
    fr=black();f=F('b',104);ws='None of them came back.'.split();at=(17.78,18.02,18.14,18.38,18.75);x=W/2-f.getlength(' '.join(ws))/2
    for w,a in zip(ws,at):
        q=out(t,a,a+.18)
        if q>.02:text(fr,(x,H/2),w,f,INK,q,'lm',0,False)
        x+=f.getlength(w+' ')
    return fr
def s_night(t):
    fr=ocean(t+30,NIGHT);clouds(fr,t,0,80,(58,76,94),.5);clouds(fr,t+4,1,170,(66,84,102),.45)
    fr=Image.blend(fr,Image.new('RGB',(W,H),BG),.12);lower(fr,t,20.75,22.75,'That same evening','A second crew goes out',a2=22.15);return fr
def s_pbm(t):
    fr=ocean(t+30,NIGHT);clouds(fr,t,0,80,(58,76,94),.5)
    al=1-ez(t,29.6,30.8);z=t-20.2
    if al>0.01:
        put(fr,PB,980+z*7,500-z*6+5*math.sin(t*.8),110,150,al)
        bl=(math.sin(t*5.2)>.75)*al
        if bl:
            c=(980+z*7-255,500-z*6+110)
    clouds(fr,t+4,1,170,(66,84,102),.45);fr=Image.blend(fr,Image.new('RGB',(W,H),BG),.12+.25*ez(t,28.5,31))
    if t>27.2:
        m=int(27+23*ez(t,27.5,29.5));text(fr,(120,858),f'7:{m:02d} PM',F('mono',96),AMB if m<50 else RED,out(t,27.25,27.6)*(1-ez(t,30.9,31.2)))
    return fr
def s_pbmphoto(t):
    u=t-22.3;fr=pan(MPH,1.0+.02*u,.485,.5)
    g=Image.linear_gradient('L').resize((W,H)).point(lambda v:int(max(0,v-130)*1.5));fr.paste((4,8,14),(0,0),g)
    lower(fr,t,22.95,24.75,'Navy flying boat','Sent to look for them',a2=23.65);lower(fr,t,24.9,26.85,'13 more men','On board the search plane',a2=25.9);tag(fr,t,22.6);return fr
def s_count(t):
    fr=Image.new('RGB',(W,H),BG)
    for i in range(6):
        im=icon(PBI if i==5 else AVI,220 if i==5 else 150,0);a=31.38+.05*i;k=out(t,a,a+.3);b=34.6+.17*i;off=ez(t,b,b+.25)
        x=300+i*255+(20 if i==5 else 0);fr.paste(mix(mix(BG,AMB,k),(46,58,74),off),(int(x-im.width/2),int(300-im.height/2)),im)
    k=out(t,31.38,31.7);text(fr,(520,560),'6',F('b',300),INK,k,'mm');text(fr,(520,760),'aircraft',F('b',64),DIM,out(t,31.75,32.05),'mm',0,False)
    k=out(t,33.05,33.35);n=int(round(27*out(t,33.05,33.6)));text(fr,(1360,560),str(n),F('b',300),INK,k,'mm');text(fr,(1360,760),'men',F('b',64),DIM,out(t,33.75,34.05),'mm',0,False)
    return fr
SH=(-81.0,23.9,-75.2,30.1)
def s_search(t):
    u=t-36.85;z=1.0+.02*u;cx,cy=P(-78.6,26.95);fr=mapv(cx,cy,z);C=cam(t,cx,cy,z);n=17;pr=ez(t,37.3,42.4)
    ov=Image.new('L',(W,H));d=ImageDraw.Draw(ov);heads=[]
    for i in range(n):
        x=-80.4+i*(5.6/(n-1))+.0;st=(i*7%n)/n*.35;q=cl((pr-st)/.62);y0,y1=(24.2,30.0) if i%2 else(30.0,24.2)
        a=C(P(x,y0));yb=y0+(y1-y0)*q;b=C(P(x,yb));
        if q>0:d.line([a,b],fill=120,width=3)
        if 0<q<1:heads.append((b,0 if i%2 else 180))
    fr.paste(AMB,(0,0),ov)
    ic=icon(AVI,46,0)
    for b,r in heads:
        a=ic.rotate(r,Image.BICUBIC,expand=True);fr.paste(INK,(int(b[0]-a.width/2),int(b[1]-a.height/2)),a)
    day=min(5,1+int(5*cl((t-38.1)/3.9)))
    lower(fr,t,38.15,42.6,f'Search day {day} of 5','More than 200 planes a day',a2=39.95)
    k=ez(t,42.6,43.0);kk=ez(t,44.55,44.9)
    if k>0:
        fr=Image.blend(fr,Image.new('RGB',(W,H),(4,7,12)),.72*k);text(fr,(W/2,450),'0',F('b',330),RED,k,'mm');text(fr,(W/2,690),'confirmed pieces found',F('b',70),INK,kk,'mm')
    return fr
# drawn legends
def glow(im,q,col,k=1.):im.paste(col,(0,0),q.filter(ImageFilter.GaussianBlur(10)).resize(im.size,Image.BICUBIC).point(lambda v:int(min(255,v*k))))
OW,OH=2112,1188
def art_ufo():
    im=lut(SEA[0].crop((0,0,2112,1188)),(3,8,12),(8,22,30),(40,80,86));sky=Image.linear_gradient('L').resize((OW,760));top=Image.composite(Image.new('RGB',(OW,760),(16,44,50)),Image.new('RGB',(OW,760),(3,7,13)),sky);im.paste(top,(0,0))
    d=ImageDraw.Draw(im)
    for _ in range(170):
        x,y=R.randrange(OW),R.randrange(560);v=R.randrange(60,190);d.ellipse([x,y,x+2,y+2],fill=(v,v,v))
    q=Image.new('L',(OW//4,OH//4));e=ImageDraw.Draw(q);cx,cy=1056,360
    e.polygon([((cx-90)/4,cy/4),((cx+90)/4,cy/4),((cx+330)/4,880/4),((cx-330)/4,880/4)],fill=130);e.ellipse([(cx-420)/4,820/4,(cx+420)/4,960/4],fill=150);glow(im,q,(130,226,196),.8)
    q=Image.new('L',(OW//4,OH//4));ImageDraw.Draw(q).ellipse([(cx-360)/4,(cy-60)/4,(cx+360)/4,(cy+80)/4],fill=200);glow(im,q,(90,190,170),.6)
    k=3;s=Image.new('RGBA',(900*k,360*k));e=ImageDraw.Draw(s);e.ellipse([255*k,40*k,645*k,250*k],fill=(58,84,92,255));e.ellipse([285*k,55*k,520*k,160*k],fill=(92,126,132,255));e.ellipse([60*k,130*k,840*k,280*k],fill=(22,34,42,255));e.ellipse([60*k,122*k,840*k,246*k],fill=(66,88,98,255));e.ellipse([150*k,130*k,750*k,206*k],fill=(82,106,116,255))
    for i in range(9):x=130+i*80;yy=232+22*math.sin(math.pi*i/8);e.ellipse([(x-13)*k,(yy-9)*k,(x+13)*k,(yy+9)*k],fill=(255,214,130,255))
    s=s.resize((900,360),Image.LANCZOS);im.paste(s,(cx-450,cy-190),s);return im
def art_atl():
    g=Image.linear_gradient('L').resize((OW,OH));im=Image.composite(Image.new('RGB',(OW,OH),(3,14,22)),Image.new('RGB',(OW,OH),(24,98,110)),g)
    q=Image.new('L',(OW//4,OH//4));e=ImageDraw.Draw(q)
    for x,w,s in((500,60,-260),(820,110,-160),(1200,90,40),(1500,140,260)):e.polygon([(x/4,-10),((x+w)/4,-10),((x+w*2.6+s)/4,OH/4),((x-w+s)/4,OH/4)],fill=80)
    glow(im,q,(150,226,220),.62)
    def temple(x0,y0,s,col,hi,n,broken):
        d=ImageDraw.Draw(im);w=n*92*s
        for j in range(3):d.rectangle([x0-(3-j)*16*s,y0-(j+1)*16*s,x0+w+(3-j)*16*s,y0-j*16*s],fill=mix(col,hi,j*.22))
        for i in range(n):
            x=x0+(18+i*92)*s;h=(300 if i not in broken else broken[i])*s;d.rectangle([x,y0-48*s-h,x+52*s,y0-48*s],fill=col)
            for f in range(4):d.line([x+(8+f*12)*s,y0-48*s-h,x+(8+f*12)*s,y0-48*s],fill=mix(col,hi,.75-.2*f),width=max(1,int(4*s)))
            if i not in broken:d.rectangle([x-8*s,y0-362*s,x+60*s,y0-346*s],fill=hi)
        a=min(broken) if broken else n
        d.rectangle([x0,y0-400*s,x0+a*92*s,y0-362*s],fill=mix(col,hi,.5));d.polygon([(x0-14*s,y0-400*s),(x0+a*92*s,y0-400*s),(x0+a*70*s,y0-470*s),(x0+w*.42,y0-520*s)],fill=mix(col,hi,.3))
    ImageDraw.Draw(im).polygon([(1000,OH)]+[(x,960+90*((x-1500)/420)**2+6*math.sin(x/40)) for x in range(1040,2112,16)]+[(OW,OH)],fill=(9,44,54))
    temple(1290,966,.62,(14,58,70),(38,104,114),6,{4:170,5:80});temple(430,1080,1.12,(8,34,44),(40,106,114),7,{5:190,6:90})
    d=ImageDraw.Draw(im);p=[(0,OH)]+[(x,1075+26*math.sin(x/170)+14*math.sin(x/61)) for x in range(0,OW+40,40)]+[(OW,OH)];d.polygon(p,fill=(3,14,20))
    for _ in range(70):x,y,r=R.randrange(OW),R.randrange(OH),R.choice((2,3,3,5));d.ellipse([x-r,y-r,x+r,y+r],outline=(120,190,190))
    return im
def clock(n):
    k=2;im=Image.new('RGBA',(n*k,n*k));d=ImageDraw.Draw(im);c=n*k/2;r=c-6
    d.ellipse([c-r,c-r,c+r,c+r],fill=(16,22,36,255),outline=(190,150,84,255),width=int(r*.035))
    for i in range(60):
        a=i*math.pi/30;l=.86 if i%5==0 else .92;d.line([c+r*l*math.sin(a),c-r*l*math.cos(a),c+r*.95*math.sin(a),c-r*.95*math.cos(a)],fill=(222,196,144,255),width=int(r*(.018 if i%5==0 else .006)))
    f=ImageFont.truetype(FD+'truetype/liberation/LiberationSerif-Bold.ttf',int(r*.15))
    for i,s in enumerate('XII I II III IV V VI VII VIII IX X XI'.split()):a=i*math.pi/6;d.text((c+r*.74*math.sin(a),c-r*.74*math.cos(a)),s,font=f,fill=(222,196,144,255),anchor='mm')
    d.ellipse([c-r*.6,c-r*.6,c+r*.6,c+r*.6],fill=(8,12,22,255),outline=(120,96,58,255),width=int(r*.012))
    return im.resize((n,n),Image.LANCZOS)
CLK=clock(1500);UFO=art_ufo();ATL=art_atl()
def zoom(im,z,x=0,y=0):return im.transform((W,H),Image.AFFINE,(1/z,0,im.width/2-W/2/z+x,0,1/z,im.height/2-H/2/z+y),Image.BILINEAR)
T0,T1,T2=48.58,49.50,50.48
def s_blame(t):
    fr=ocean(t,NIGHT,10,30);clouds(fr,t,0,90,(58,76,94),.5);fr=Image.blend(fr,Image.new('RGB',(W,H),(4,7,12)),.35)
    f=F('b',104);x=W/2-f.getlength('People have blamed')/2
    for w,a in(('People',47.75),('have',47.98),('blamed',48.16)):
        q=out(t,a,a+.18)
        if q>.02:text(fr,(x,H/2),w,f,INK,q,'lm')
        x+=f.getlength(w+' ')
    return fr
def s_leg(t):
    if t<T1:fr=zoom(UFO,.96+.06*(t-T0),0,-6);s='Aliens?'
    elif t<T2:fr=zoom(ATL,.96+.05*(t-T1),12*(t-T1),0);s='Atlantis?'
    else:
        u=t-T2;fr=Image.new('RGB',(W,H),(5,8,16));s='Holes in time?';ph=(u*.55)%1
        for i in range(9):
            r=1500*.62**(i-1-ph+1)*1.25
            if r<24:break
            r=int(r);c=CLK.resize((r,r),Image.BILINEAR).rotate((-1)**(i-int(u*.55))*(u*46+i*25),Image.BICUBIC)
            fr.paste(c,(W//2-r//2,H//2-r//2),c)
        fr=Image.blend(fr,Image.new('RGB',(W,H),(5,8,16)),.18)
    g=Image.linear_gradient('L').resize((W,H)).point(lambda v:int(max(0,v-120)*1.5));fr.paste((3,7,12),(0,0),g)
    a=T0+.03 if t<T1 else T1+.05 if t<T2 else T2+.05
    text(fr,(120,880),s,F('b',96),INK,out(t,a,a+.2));fl=max(0,1-(t-(T0 if t<T1 else T1 if t<T2 else T2))/.16)
    return Image.blend(fr,Image.new('RGB',(W,H),(225,232,228)),.55*fl)
def dialbase():
    k=2;im=Image.new('RGB',(W,H),(6,9,15));q=Image.new('L',(W//4,H//4));e=ImageDraw.Draw(q);e.pieslice([(960-560)/4,(640-560)/4,(960+560)/4,(640+560)/4],180,360,fill=120);glow(im,q,(120,72,20),.75)
    m=Image.new('RGBA',(W*k,H*k));d=ImageDraw.Draw(m);c=(960*k,640*k)
    d.pieslice([c[0]-470*k,c[1]-470*k,c[0]+470*k,c[1]+470*k],180,360,fill=(48,31,14,255),outline=(150,104,48,255),width=5*k)
    for i in range(61):
        a=math.radians(-80+i*160/60);l=52 if i%10==0 else 34 if i%5==0 else 20
        d.line([c[0]+430*k*math.sin(a),c[1]-430*k*math.cos(a),c[0]+(430-l)*k*math.sin(a),c[1]-(430-l)*k*math.cos(a)],fill=(247,198,112,255),width=(5 if i%10==0 else 2)*k)
        if i%10==0:d.text((c[0]+338*k*math.sin(a),c[1]-338*k*math.cos(a)),str(3000+i*50),font=F('mono',30*k),fill=(247,198,112,255),anchor='mm')
    d.text((c[0],c[1]-190*k),'KILOCYCLES',font=F('m',24*k),fill=(190,140,72,255),anchor='mm')
    m=m.resize((W,H),Image.LANCZOS);im.paste(m,(0,0),m);ImageDraw.Draw(im).rectangle([0,641,W,H],fill=(6,9,15));return im
DIAL=dialbase()
AVB=prep(avenger(620),12)
def s_men(t):
    u=t-52.5;fr=ocean(t+12,NIGHT,10,46);clouds(fr,t,0,120,(58,76,94),.45)
    put(fr,AV,1530-u*8,300+u*4,70,95,.75);put(fr,AVB,840+u*16,590-u*10+4*math.sin(t*1.3),110,150)
    clouds(fr,t+4,1,230,(66,84,102),.4);return Image.blend(fr,Image.new('RGB',(W,H),(4,7,12)),.1)
def wavef(fr,t,y,amp,col,flat=0.):
    pts=[]
    for x in range(0,W+1,5):
        tt=t-(W-x)/W*2.2;e=env(tt) if x<W else env(t);ph=x*.115-t*24
        pts.append((x,y+(1-flat)*amp*e*(math.sin(ph)+.55*math.sin(ph*2.3+1.1))*(.45+.55*math.sin(math.pi*x/W))+(1-flat)*2*math.sin(x*1.7+t*50)))
    glowline(fr,pts,col,4)
def s_radio(t):
    fr=DIAL.copy();fl=.90+.06*math.sin(t*9)+.04*math.sin(t*23);a=math.radians(-80+160*(.5+.5*math.sin((t-54.1)*.55-1.5)*.72)+2*math.sin(t*7)*env(t)*8)
    glowline(fr,[(960+30*math.sin(a),640-30*math.cos(a)),(960+425*math.sin(a),640-425*math.cos(a))],(255,120,60),5)
    ImageDraw.Draw(fr).rectangle([0,641,W,H],fill=(6,9,15))
    fr=Image.blend(Image.new('RGB',(W,H),(0,0,0)),fr,cl(fl*out(t,54.05,54.45)))
    wavef(fr,t,800,340,AMB)
    TT=[('3:40',54.65),('4:45',54.95),('5:20',55.3),('6:04',55.65),('7:04',56.05)];y=965
    k=out(t,54.5,54.8);d=ImageDraw.Draw(fr);x0,x1=460,1460
    d.line([(x0,y),(x0+(x1-x0)*cl((t-54.65)/1.4),y)],fill=mix(BG,(92,104,120),k),width=3)
    for i,(s,a) in enumerate(TT):
        q=out(t,a,a+.35);x=x0+i*(x1-x0)/4;last=i==4
        if q>0:dot(fr,(x,y),9*q+1,RED if last else INK);text(fr,(x,y+44),s+' PM',F('mono',32),RED if last else INK,q,'mm',0,False)
    return fr
def s_title(t):
    fr=ocean(t,NIGHT,8,18);fr=Image.blend(fr,Image.new('RGB',(W,H),(4,7,12)),.2)
    al=1-ez(t,61.9,62.2)
    if al>.02:
        for i,(x,y) in enumerate(FORM):
            q=cl(1-ez(t,60.0+i*.27,60.7+i*.27))
            if q>.02:put(fr,AV,x+(t-59.5)*6,y-(t-59.5)*5,70,95,q*.9)
    clouds(fr,t,0,60,(52,70,88),.45);fr=Image.blend(fr,Image.new('RGB',(W,H),(4,7,12)),.25+.3*ez(t,61.2,62.2))
    k=ez(t,61.9,62.4);fz=F('b',250);text(fr,(W/2,480),'FLIGHT 19',fz,INK,k,'mm',10+int(6*out(t,61.9,65)))
    k=ez(t,62.7,63.2);w=int(520*out(t,62.3,63.2));ImageDraw.Draw(fr).rectangle([W//2-w,636,W//2+w,640],fill=AMB) if t>62.3 else 0
    text(fr,(W/2,704),'What really happened in the Bermuda Triangle?',F('m',52),(206,214,218),k,'mm')
    return fr
SC=[(0,s_date,0),(5.8,s_fly,.4),(12.95,s_route,.4),(17.66,s_none,.08),(20.5,s_night,.4),(22.55,s_pbmphoto,.35),(26.95,s_pbm,.5),(31.25,s_count,.2),(36.85,s_search,.4),(47.45,s_blame,.25),(T0,s_leg,.05),(52.45,s_men,.3),(54.05,s_radio,.3),(59.5,s_title,.6)]
def frame(n):
    t=n/FPS;i=max(j for j,s in enumerate(SC) if s[0]<=t);s0,fn,fd=SC[i];fr=fn(t)
    if i and t-s0<fd:fr=Image.blend(SC[i-1][1](t),fr,ez(t,s0,s0+fd))
    fr=ImageChops.multiply(fr,VIG);fr=ImageChops.add(fr,GR[n*3%5 if n%2 else (n*7+2)%5],1,-128)
    k=1-ez(t,64.6,65.2)
    if t<.3:k=t/.3
    return fr if k>=1 else Image.blend(Image.new('RGB',(W,H)),fr,k)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        ts=[float(x) for x in sys.argv[2:]];sh=Image.new('RGB',(3*640,((len(ts)+2)//3)*360))
        import time
        for i,t in enumerate(ts):
            a=time.time();f=frame(int(t*FPS));print(t,round(time.time()-a,2));sh.paste(f.resize((640,360),Image.LANCZOS),(i%3*640,i//3*360))
        sh.save('/tmp/v/out/sheet.jpg',quality=88)
    else:
        N=int(DUR*FPS);n=4;ps=[];ONLY=[int(x) for x in sys.argv[2:]] or list(range(16))
        cuts=[N*i//16 for i in range(17)]
        for w in range(n):
            pid=os.fork()
            if pid==0:
                for c in ONLY[w::n]:
                    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-threads','1','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',f'/tmp/v/out/c{c:02d}.mp4'],stdin=subprocess.PIPE)
                    for k in range(cuts[c],cuts[c+1]):p.stdin.write(frame(k).tobytes())
                    p.stdin.close();p.wait()
                os._exit(0)
            ps.append(pid)
        bad=[p for p in ps if os.waitpid(p,0)[1]];print('failed',bad)
