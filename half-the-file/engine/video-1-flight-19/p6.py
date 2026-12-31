from kit import *
import p2
from p3 import labels
# ===== PART 6: how it became aliens
def saucer(t):
    a=T(94,'how');b=T(94,'aliens');k=ez(t,b+.02,b+.6);fr=black();pts=[]
    for x in range(0,W+1,6):
        tt=t-(W-x)/W*2.2;w=860+300*env(tt)*(math.sin(x*.115-t*24)+.55*math.sin(x*.264-t*11))*(.45+.55*math.sin(math.pi*x/W));pts.append((x,w))
    top=[];bot=[]
    for x,w in pts:
        u=(x-960)/430;h=max(0,1-u*u)**.5;v=(x-960)/190;dome=max(0,1-v*v)**.5*105;top.append((x,w+(430-h*48-dome-w)*k if abs(u)<1 else w+(430-w)*k));bot.append((x,w+(430+h*58-w)*k if abs(u)<1 else w+(430-w)*k))
    z=1-ez(t,b,b+.4)
    if k<.98:glowline(fr,top,AMB,4);glowline(fr,bot,AMB,4) if k>.02 else 0
    else:
        q=[(x,y) for x,y in top if 535<x<1385];r=[(x,y) for x,y in bot if 535<x<1385];glowline(fr,q,AMB,5);glowline(fr,r,AMB,5)
        for i in range(7):dot(fr,(660+i*100,452),7,(255,226,160),.5+.5*math.sin(t*6+i))
        g=Image.new('L',(W//4,H//4));ImageDraw.Draw(g).polygon([(215,122),(265,122),(320,H//4),(160,H//4)],fill=int(90*ez(t,b,b+.5)));glow(fr,g,(130,226,196),.8)
    say(fr,t,ws(94),170,72);return fr
def inprint(t):
    fr=DESK.copy();fr=dark(fr,.45);say(fr,t,ws(95,0,1),540,150,x=None,al=1);say(fr,t,ws(95,1),720,110);return fr
def newspaper():
    p=paper(1250,1500);d=ImageDraw.Draw(p);c=(36,34,30);d.text((625,80),'EVENING EDITION',font=SF(104,'Bold'),fill=c,anchor='mm');d.line([(60,150),(1190,150)],fill=c,width=4);d.text((625,178),'ILLUSTRATION, NOT A REAL NEWSPAPER',font=SF(24),fill=c,anchor='mm');d.line([(60,206),(1190,206)],fill=c,width=2)
    return p
NP=newspaper();NPb=NP.copy();_d=ImageDraw.Draw(NPb)
for i in range(3):fill(_d,70+i*380,760,340,15,44,20+i,(160,155,144))
def news(t):
    a=T(96);u=t-a;p=NPb.copy();d=ImageDraw.Draw(p);c=(36,34,30)
    if t>T(96,'grouped'):d.text((625,300),'SEA OF LOST PLANES',font=SF(98,'Bold'),fill=c,anchor='mm')
    if t>T(96,'Flight'):d.text((625,430),'FLIGHT 19 VANISHED IN',font=SF(80,'Bold'),fill=c,anchor='mm')
    if t>T(96,'complete'):d.text((625,540),'COMPLETE',font=SF(96,'Bold'),fill=c,anchor='mm')
    if t>T(96,'radio'):d.text((625,650),'RADIO SILENCE',font=SF(124,'Bold'),fill=c,anchor='mm')
    e=T(96,'silence')+.55;k=ez(t,e,e+.3)
    if k>0:d.line([(120,662),(120+1010*k,640)],fill=(200,44,36),width=16)
    z=.94+.008*u;im=rot(p.resize((int(1250*z),int(1500*z)),Image.BILINEAR),2.4-.1*u);fr=DESK.copy();lay(fr,im,(W/2+260,700-u*9));fr=dark(fr,.08)
    k=out(t,T(96,'nineteen')+.05,T(96,'fifty')+.2);text(fr,(70,820),'1950',F('b',190),AMB,k);return fr
def magazine():
    im=Image.new('RGB',(860,1130),(24,64,74));g=Image.linear_gradient('L').resize((860,1130));im=Image.composite(Image.new('RGB',(860,1130),(10,28,40)),im,g);s=SEA[0].crop((200,200,1060,700)).convert('L');im.paste(lut(s,(6,24,34),(22,74,86),(150,206,206)),(0,680));d=ImageDraw.Draw(im)
    d.rectangle([0,0,860,150],fill=(206,64,44));d.text((430,75),'STORIES',font=F('x',118),fill=(244,236,214),anchor='mm');d.polygon([(430,640),(770,1010),(120,1040)],outline=(236,190,90),width=8);return im.convert('RGBA')
MG=magazine()
def mag(t):
    a=T(97);u=t-a;p=MG.copy();d=ImageDraw.Draw(p);c=(244,236,214)
    for w,s,y,f in(('the','The',240,60),('deadly','Deadly',330,130),('Bermuda','Bermuda',455,130),('Triangle','Triangle',580,130)):
        if t>T(98,w)+.04:d.text((430,y),s,font=F('x',f),fill=(255,206,96) if w!='the' else c,anchor='mm')
    im=rot(p,-3+.12*u);fr=DESK.copy();lay(fr,im,(1240,560-u*4))
    text(fr,(110,300),'1964',F('b',190),AMB,out(t,T(97,'nineteen')+.05,T(97,'nineteen')+.5));lab(fr,(118,560),'Vincent Gaddis',64,INK,out(t,T(97,'Vincent')+.05,T(97,'Vincent')+.4),'lm');lab(fr,(120,640),'names the place',44,(206,214,220),out(t,T(97,'gave')+.05,T(97,'gave')+.4),'lm','m')
    lab(fr,(W-70,H-40),'Cover drawn for this video',24,(170,176,182),.8,'rm','m');return fr
def book(w=760,h=92,c=(150,52,42),s='THE BERMUDA TRIANGLE'):
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,w-1,h-1],9,fill=c+(255,));d.rectangle([40,8,52,h-9],fill=(230,190,110,255));d.rectangle([w-53,8,w-41,h-9],fill=(230,190,110,255));d.text((w/2,h/2),s,font=SF(44,'Bold'),fill=(244,232,204,255),anchor='mm');d.rectangle([0,h-12,w,h],fill=tuple(int(v*.6) for v in c)+(120,));return im
BK=[book(),book(c=(36,74,96)),book(c=(150,52,42)),book(c=(74,64,44))]
def books(t):
    a=T(99);u=t-a;fr=DESK.copy();b=T(99,'bestseller')
    for i in range(8):
        s=T(99,'Charles')+.05+i*.0 if i==0 else b-.35+i*.13;k=out(t,s,s+.22)
        if k>0:im=BK[i%4 if i else 0];lay(fr,im,(1300+(i*37%50)-25,960-i*92-(1-k)*260),12)
    text(fr,(110,300),'1974',F('b',190),AMB,out(t,T(99,'nineteen')+.05,T(99,'nineteen')+.5));lab(fr,(118,560),'Charles Berlitz',64,INK,out(t,T(99,'Charles')+.05,T(99,'Charles')+.4),'lm');lab(fr,(120,640),'A bestseller',44,(206,214,220),out(t,b+.05,b+.4),'lm','m');return fr
STF=stamp('FALSE',RED,240)
def falseq(t):
    fr=radio(t,0,200);b=T(100,'They');al=1-ez(t,T(100,'look')-.35,T(100,'look')-.1)
    j=[k for _,k,_ in WT[100]].index('they');say(fr,t,ws(100,0,j),330,64,(206,214,220))
    l=ws(100,j);l=[('“'+l[0][0],l[0][1])]+l[1:-1]+[(l[-1][0]+'”',l[-1][1])];say(fr,t,l,540,96,width=1300)
    say(fr,t,ws(101),930,60);hit(fr,STF,(W/2,530),t,T(101,'false')+.05,-10);return fr
def folder(w,h,c,tab):
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle([30,0,340,90],16,fill=tuple(int(v*.88) for v in c)+(255,));d.rounded_rectangle([0,46,w-1,h-1],14,fill=c+(255,));d.line([(0,h-10),(w,h-10)],fill=tuple(int(v*.7) for v in c)+(255,),width=4);d.text((185,26),tab,font=F('b',26),fill=(60,46,30,255),anchor='mm');return im
FO=[folder(620,430,(190,152,98),s) for s in('CYCLOPS','FLIGHT 19','STAR TIGER','STAR ARIEL')]
def kusche(t):
    fr=DESK.copy();u=t-T(102)
    for i,(x,y,a) in enumerate(((1450,330,8),(1180,480,-7),(1500,640,5),(1230,790,-3))):
        k=out(t,T(103,'looked')-.3+.3*i if i else T(102)-.3,T(103,'looked')+.05+.3*i if i else T(102));lay(fr,rot(FO[i],a),(x+(1-k)*700,y)) if k>0 else 0
    c=(1330,560);x=c[0]+170*math.sin(t*.9);y=c[1]+90*math.sin(t*1.3);n=360
    s=fr.crop((int(x-n/3),int(y-n/3),int(x+n/3),int(y+n/3))).resize((n,n),Image.BICUBIC);m=Image.new('L',(n,n));ImageDraw.Draw(m).ellipse([6,6,n-6,n-6],fill=255);k=out(t,T(102,'checked')-.2,T(102,'checked')+.3)
    if k>.5:glowline(fr,[(x+n*.35,y+n*.35),(x+n*.35+190,y+n*.35+190)],(34,28,24),22);fr.paste(s.point(lambda v:min(255,int(v*1.15+8))),(int(x-n/2),int(y-n/2)),m);ring(fr,(x,y),n/2-4,(176,150,96),12)
    say(fr,t,ws(102),400,84,width=760,x=110,al=1-ez(t,T(103)-.25,T(103)));lab(fr,(110,400),'Larry Kusche',92,INK,out(t,T(103)+.05,T(103)+.4),'lm');lab(fr,(113,500),'checked the original reports',50,AMB,out(t,T(103,'original')+.05,T(103,'original')+.4),'lm','m');return fr
def pin(fr,p,k,col=RED,s=1.):
    if k<.02:return
    x,y=p;y-=(1-k)*160;r=26*s;m=Image.new('L',(int(r*6),int(r*8)));d=ImageDraw.Draw(m);cx=r*3;d.ellipse([cx-r,r,cx+r,3*r],fill=255);d.polygon([(cx-r*.92,r*2.4),(cx+r*.92,r*2.4),(cx,r*5)],fill=255);d.ellipse([cx-r*.4,r*1.6,cx+r*.4,r*2.4],fill=0);fr.paste(col,(int(x-cx),int(y-r*5)),m.filter(ImageFilter.GaussianBlur(.7)).point(lambda v:int(v*k)))
DAY_=(-81.02,29.21)
def daytona(t):
    a=T(104);b=T(104,'crashed');fr,p=RG.view(*key(t,[(a,-78.4,28.0,9.5),(b-.4,-78.4,28.1,9.2),(b+.8,-80.0,28.9,4.4)]));labels(fr,p,.6,'FA')
    z=ez(t,b,b+.55);s,e=p(-76.6,28.4),p(*DAY_);k=out(t,T(104,'plane')+.05,T(104,'plane')+.35)
    if z>0:dash(fr,s,(s[0]+(e[0]-s[0])*z,s[1]+(e[1]-s[1])*z),(170,180,190),4)
    if z<1:pin(fr,s,k*(1-z*.75),(150,160,170) if z>0 else RED)
    pin(fr,e,z,AMB);lab(fr,(s[0]+44,s[1]-92),'“Vanished” 1937',44,INK,out(t,T(104,'vanished')+.05,T(104,'vanished')+.4)*(1-z),'lm')
    lab(fr,(e[0]+60,e[1]-92),'Daytona Beach',56,INK,out(t,T(104,'Daytona')+.05,T(104,'Daytona')+.4),'lm');botgrad(fr);lab(fr,(W/2,950),'Crashed in front of hundreds of people',66,AMB,out(t,T(104,'hundreds')+.05,T(104,'hundreds')+.4));return fr
def pacific(t):
    a=T(105);fr,p=WD.view(*key(t,[(a,-70,22,110),(T(105,'Pacific')-.6,-72,22,118),(T(105,'Pacific')+.3,-92,20,150)]))
    s,e=p(-60,30),p(-125,18);b=T(105,'Pacific');z=ez(t,b-.35,b+.25);k=out(t,T(105,'ship')+.05,T(105,'ship')+.35)
    if z>0:
        o=[(s[0]+(e[0]-s[0])*i/30*z,s[1]+(e[1]-s[1])*i/30*z-260*math.sin(math.pi*i/30*z)) for i in range(31)];glowline(fr,o,AMB,4)
    pin(fr,s,k,RED if z<=0 else (130,140,150));pin(fr,e,out(t,b+.1,b+.4),AMB);lab(fr,(s[0]+46,s[1]-90),'Listed: Atlantic',46,INK,out(t,T(105,'Atlantic')+.05,T(105,'Atlantic')+.4),'lm')
    lab(fr,(e[0],e[1]+56),'Really lost: Pacific',50,AMB,out(t,b+.1,b+.45));return fr
def manu(t):
    fr=dark(DESK.copy(),.72);b=T(106,'a');say(fr,t,ws(106,0,-3),350,66,(200,208,214));l=ws(106,-3);l=[('“'+l[0][0],l[0][1])]+l[1:-1]+[(l[-1][0]+'”',l[-1][1])];say(fr,t,l,560,120,hot=('manufactured',),width=1750);return fr
LN=[[(-74,40),(-50,43),(-20,48),(-5,49),(2,51)],[(-80,26),(-60,32),(-30,40),(-9,38),(-5.5,36)],[(-90,28),(-84,24),(-80,25),(-74,33),(-72,39)],[(-79.5,9.5),(-74,19),(-66,30),(-40,42),(-10,49)],[(-5.5,36),(10,37.5),(24,34.5),(32,31.5)],[(43,12),(60,12),(78,6),(95,6),(103,1.5),(110,8),(120,22),(130,32),(140,35)],[(140,35),(180,46)],[(-180,46),(-150,48),(-124,40)],[(-80,8),(-100,14),(-118,33)],[(18,-35),(5,-10),(-12,12),(-12,35),(-8,45)],[(18,-35),(50,-25),(80,0)],[(-45,-25),(-32,-5),(-18,20),(-10,40)],[(103,1),(112,-8),(118,-20)],[(-80,8),(-120,5),(-180,-20)],[(150,-34),(172,-38)]]
def lanes(t):
    fr,p=WD.view(*key(t,[(T(107),-60,26,100),(T(108),-55,24,130),(T(109),-10,14,235)]));k=ez(t,T(107),T(107)+.8);m=fr.copy()
    d=ImageDraw.Draw(m)
    for l in LN:
        q=[p(*c) for c in l];q=curve(q);d.line(q,fill=(120,150,170),width=2)
        L=np.cumsum([0]+[math.dist(a,b) for a,b in zip(q,q[1:])])
        for s in np.arange((t*46)%90,L[-1],90):
            i=min(len(q)-2,int(np.searchsorted(L,s)-1));i=max(0,i);f=(s-L[i])/(L[i+1]-L[i]+1e-6);x,y=q[i][0]+(q[i+1][0]-q[i][0])*f,q[i][1]+(q[i+1][1]-q[i][1])*f;d.ellipse([x-4,y-4,x+4,y+4],fill=(255,208,120))
    fr=Image.blend(fr,m,k);s=[p(*c) for c in p2.TR];g=ImageDraw.Draw(fr);g.line(s,fill=AMB,width=4)
    say(fr,t,ws(107),170,84,al=1-ez(t,T(108)-.25,T(108)));botgrad(fr)
    lab(fr,(110,140),'NOAA',84,AMB,out(t,T(108,'Noah')+.05,T(108,'Noah')+.35),'lm');lab(fr,(112,215),'U.S. ocean agency',42,INK,out(t,T(108,'American')+.05,T(108,'American')+.4),'lm','m')
    i=[k for _,k,_ in WT[108]].index('theres');say(fr,t,ws(108,i),910,60,width=1650);return fr
def curve(q,n=10):
    o=[]
    for i in range(len(q)-1):
        a,b,c,d=q[max(0,i-1)],q[i],q[i+1],q[min(len(q)-1,i+2)]
        for j in range(n):
            u=j/n;o.append(tuple(.5*((2*b[k])+(-a[k]+c[k])*u+(2*a[k]-5*b[k]+4*c[k]-d[k])*u*u+(-a[k]+3*b[k]-3*c[k]+d[k])*u**3) for k in(0,1)))
    return o+[q[-1]]
GS=[(-85.5,23.4),(-83,24.1),(-81,24.3),(-79.8,25.4),(-79.6,27.4),(-79.8,29.5),(-78.5,31.6),(-75.5,34.6),(-71,37.4),(-64,39.2),(-55,41)]
def why(t):
    fr,p=AT.view(*key(t,[(T(109),-74,28,34),(T(109,'Gulf')-.3,-74,28,33),(T(109,'carry'),-73,30,30)]));g=T(109,'Gulf')
    k=ez(t,g-.1,g+1.6)
    if k>0:
        q=curve([p(*c) for c in GS]);n=max(2,int(len(q)*k));
        for w,al in((46,.18),(26,.3)):
            m=Image.new('L',(W//2,H//2));ImageDraw.Draw(m).line([(x/2,y/2) for x,y in q[:n]],fill=int(255*al),width=w//2,joint='curve');fr.paste((90,200,220),(0,0),m.filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BILINEAR))
        d=ImageDraw.Draw(fr)
        for i in range(0,n-1):
            if (i*1.0-t*9)%7<1 and i+2<n:a,b=q[i],q[i+2];d.line([a,b],fill=(210,244,250),width=5)
        lab(fr,p(-68,34.6),'Gulf Stream',48,(150,226,240),out(t,T(109,'Stream')+.05,T(109,'Stream')+.4),'lm')
        z=ez(t,T(109,'carry')-.1,T(109,'down')+.3)
        if z>0:
            i=min(len(q)-1,int(len(q)*(.3+.2*z)));x,y=q[i];d=ImageDraw.Draw(fr);d.polygon([(x-20,y-8),(x+14,y-14),(x+22,y+6),(x-10,y+12)],fill=INK);a=q[int(len(q)*.3)];ring(fr,a,20,RED,4);dash(fr,a,(x,y),RED,3)
    for i,(w,s) in enumerate((('heavy','Heavy traffic'),('sudden','Sudden storms'),('shallow','Shallow reefs'))):
        a=T(109,w);k=out(t,a+.05,a+.4);lab(fr,(1840+60*(1-k),650+i*100),s,62,INK,k,'rm') if k>.02 else 0
        if k>.02:dot(fr,(1870,650+i*100),9,AMB,k)
    return fr
SC6=[(T(94)-.1,saucer,.5),(T(95)-.05,inprint,.4),(T(96)-.15,news,.45),(T(97)-.05,mag,.4),(T(99)-.05,books,.4),(T(100)-.05,falseq,.35),(T(102)-.05,kusche,.45),(T(104)-.05,daytona,.4),(T(105)-.05,pacific,.4),(T(106)-.05,manu,.4),(T(107)-.05,lanes,.5),(T(109)-.05,why,.4)]
