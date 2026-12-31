from kit import *
import p2
# ===== PART 3: lost
HOME=FTL;BOMB=(-79.1,25.95);E1=(-77.87,26.0);N1=(-78.2,27.2)
BAH=[(-79.4,24.9,-76.9,27.3)];KEYS=[(-82.4,24.3),(-80.9,24.35),(-79.9,25.3),(-80.22,25.5),(-80.42,25.17),(-80.62,25.02),(-81.0,24.86),(-82.4,24.85)];MAIN=(-83.2,25.2,-79.9,31.2)
def labels(fr,p,al=1.,which='FBA'):
    for c,(lo,la),s,z in(('F',(-81.5,27.9),'FLORIDA',36),('B',(-77.0,25.4),'THE BAHAMAS',32),('A',(-75.0,28.9),'ATLANTIC OCEAN',30)):
        if c in which:lab(fr,p(lo,la),s,z,(170,184,196) if c!='A' else (92,116,138),al,'mm','m',10)
def route(t):
    fr,p=RG.view(*key(t,[(148.6,-79.0,26.6,8.6),(161,-78.9,26.55,7.0)]));labels(fr,p,.8)
    a=[T(32),T(32,'drop'),T(32,'practice')+.6,T(32,'turn')-.1,T(32,'then')+.1,T(32,'home')+.35];pts=[HOME,BOMB,BOMB,E1,N1,HOME]
    say(fr,t,ws(31),140,78,al=1-ez(t,T(32)-.1,T(32)+.25))
    def leg(i):return ez(t,a[i],a[i+1])
    o=[p(*HOME)];pos=o[0];ang=90
    for u,v,i in((HOME,BOMB,0),(BOMB,E1,2),(E1,N1,3),(N1,HOME,4)):
        a0,a1=(a[0],a[1]) if i==0 else (a[2],a[3]) if i==2 else (a[3]+.15,a[4]) if i==3 else (a[4],a[5]);q=ez(t,a0,a1)
        if q<=0:break
        s,e=p(*u),p(*v);pos=(s[0]+(e[0]-s[0])*q,s[1]+(e[1]-s[1])*q);o.append(pos);ang=math.degrees(math.atan2(e[0]-s[0],-(e[1]-s[1])))
    if t>a[0]:glowline(fr,o,AMB,5)
    k=ez(t,T(33,'triangle')-.05,T(33,'triangle')+.35)
    if k>0:m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon([p(*HOME),p(*E1),p(*N1)],fill=int(70*k));fr.paste(AMB,(0,0),m)
    dot(fr,p(*HOME),12,INK);lab(fr,(p(*HOME)[0]-24,p(*HOME)[1]+30),'Fort Lauderdale',36,INK,1,'rm')
    if t<a[5]+.2:plane(fr,pos,ang,80)
    b=p(*BOMB);z=out(t,a[1]+.05,a[1]+.4)
    if z>.02:ring(fr,b,26*z,RED,4,1);dot(fr,b,7,RED);lab(fr,(b[0],b[1]+58),'Practice bombs',32,INK,z)
    for w,q,s,d in((T(32,'keep'),((BOMB[0]+E1[0])/2,BOMB[1]),'Keep east',(30,-44)),(T(32,'north'),((E1[0]+N1[0])/2,(E1[1]+N1[1])/2),'North',(105,0)),(T(32,'southwest'),((N1[0]+HOME[0])/2,(N1[1]+HOME[1])/2),'Southwest, home',(-190,-40)),(T(32,'east'),((HOME[0]+BOMB[0])/2,26),'East',(0,-50))):
        x,y=p(*q);lab(fr,(x+d[0],y+d[1]),s,34,AMB,out(t,w+.05,w+.4))
    botgrad(fr)
    say(fr,t,ws(33),950,76,al=1-ez(t,T(34)-.3,T(34)-.05));say(fr,t,ws(34),950,76)
    return fr
def clock340(t):
    a=T(35,'twenty');fr=dark(ocean(t,NIGHT),.6);m=130+90*ez(t,T(35)-.2,T(35,'four')+.25);aclock(fr,(W/2,470),700,m);lab(fr,(W/2,930),hm(m),92,AMB,1,'mm','mono');return fr
COX=(-80.0,26.55)
def cox(t):
    b=T(35,'another');fr,p=RG.view(*key(t,[(b,-79.6,26.5,5.2),(T(36),-79.4,26.5,4.4)]));labels(fr,p,.7,'F')
    s=p(*FTL);dot(fr,s,11,INK);lab(fr,(s[0]-22,s[1]+34),'Fort Lauderdale',36,INK,1,'rm')
    u=t-b;q=(p(*COX)[0]+u*12,p(*COX)[1]-u*7);w=T(35,'picked')
    if t>w:pulse(fr,q,t,AMB)
    plane(fr,q,60,96,INK);k=out(t,T(35,'instructor'),T(35,'instructor')+.35);lab(fr,(q[0]+70,q[1]-54),'Another instructor',40,INK,k,'lm')
    if t>w:lab(fr,(W/2,950),'A strange conversation on the radio',62,INK,out(t,T(35,'strange')+.05,T(35,'strange')+.4))
    return fr
def powers(t):
    fr=radio(t);x=T(36,'compass');e=T(37)
    al=1-ez(t,T(38)-.25,T(38)-.02);say(fr,t,ws(36),330,70,al=al)
    if t>T(37):lab(fr,(W/2,170),'POWERS',44,AMB,out(t,T(37,'Powers')+.05,T(37,'Powers')+.35),'mm','mono',8)
    q=1
    if t>T(38)-.05:say(fr,t,[('“'+ws(38)[0][0],ws(38)[0][1])]+ws(38,1),350,84);l=ws(39);l=l[:-1]+[(l[-1][0]+'”',l[-1][1])];say(fr,t,l,520,84)
    return fr
def taylorq(t):
    fr=radio(t);say(fr,t,ws(40),380,80,al=1-ez(t,T(41)-.2,T(41)))
    lab(fr,(W/2,170),'TAYLOR',44,AMB,out(t,T(41)+.05,T(41)+.4),'mm','mono',8)
    l=ws(42);l=[('“'+l[0][0],l[0][1])]+l[1:-1]+[(l[-1][0]+'”',l[-1][1])];say(fr,t,l,430,84,hot=('compasses','out'),hotcol=RED);return fr
def something(t):
    fr=dark(hook.s_men(t-T(43)+53),.45);say(fr,t,ws(43),540,84);return fr
def keys_(t):
    a=T(44);fr,p=RG.view(*key(t,[(a,-79.5,26.3,9.5),(T(44,'Florida')+.4,-81.0,25.4,5.2),(T(48),-81.0,25.45,5.2),(T(48,'route')+.7,-79.7,25.95,7.4),(T(49,'It')+.2,-79.3,25.9,7.4),(T(49,'Bahamas')+.5,-78.2,26.0,5.6),(T(50),-78.2,26.0,5.6),(T(50,'Florida')+.2,-79.4,26.2,6.8)]))
    kk=ez(t,T(44,'Florida')-.05,T(44,'Keys')+.25);x=ez(t,T(49),T(49,'Bahamas'));RG.glowland(fr,KEYS,AMB,kk*(1-.55*x),p)
    b=ez(t,T(49,'Bahamas')-.05,T(49,'Bahamas')+.4);RG.glowland(fr,(-79.5,23.8,-74.2,27.4),AMB,b,p)
    q=p(-81.35,24.45);lab(fr,(q[0],q[1]+18),'Florida Keys',44,INK,kk);labels(fr,p,.6,'F')
    lab(fr,p(-77.0,25.45),'The Bahamas',44,INK,b)
    if T(44)<t<T(45)+.3:
        z=out(t,T(44,'Keys')+.2,T(44,'Keys')+.5)*(1-ez(t,T(45),T(45)+.3));c=p(-80.7,24.75);lab(fr,(c[0],c[1]-90),'?',190,AMB,z)
    k=ez(t,T(47,'north')-.05,T(47,'mainland')-.1)
    if t<T(48)+.4:
        z=1-ez(t,T(48),T(48)+.4)
        if z>.5:
            plane(fr,p(-80.9,24.78),0,70) if t>T(47,'lost') else 0
            arrow(fr,p(-80.9,24.95),p(-80.9,25.62),k)
        RG.glowland(fr,MAIN,(120,170,150),ez(t,T(47,'hit'),T(47,'mainland')+.3)*z*.7,p);lab(fr,p(-81.1,26.2),'Mainland',52,INK,out(t,T(47,'mainland')+.05,T(47,'mainland')+.35)*z)
    r=ez(t,T(48,'planned')-.05,T(48,'near')+.3)
    if r>0:
        o,h,g=path(p,[FTL,E1,N1,FTL],r);glowline(fr,o,INK,4);lab(fr,(p(*FTL)[0]+30,p(*FTL)[1]-110),'Planned route',40,INK,out(t,T(48,'route')+.05,T(48,'route')+.4)*(1-ez(t,T(49),T(49)+.4)),'lm')
    w=ez(t,T(50,'Florida')-.1,T(50,'west')+.3)
    if w>0:arrow(fr,p(-78.6,26.75),p(-79.85,26.75),w);lab(fr,(p(-79.2,26.95)[0],p(-79.2,26.95)[1]-22),'West',44,AMB,out(t,T(50,'west')+.05,T(50,'west')+.35))
    say(fr,t,ws(45),930,66,al=1-ez(t,T(46)-.3,T(46)));return fr
def half(cx,cy,wd,boxes,p0):
    fr,p=RG.view(cx,cy,wd);RG.glowland(fr,boxes,AMB,1,p);return fr,p
def split(t,ca=None,cb=None):
    """Keys on the left, Bahamas on the right: the same islands, the same turn, a different result"""
    L,p=half(-81.0,25.45,4.6,KEYS,0);RR,q=half(-77.6,26.7,4.6,(-79.5,23.8,-74.2,27.4),0)
    fr=Image.new('RGB',(W,H));x=W//4;fr.paste(L.crop((x,0,x+W//2,H)),(0,0));fr.paste(RR.crop((x,0,x+W//2,H)),(W//2,0));ImageDraw.Draw(fr).rectangle([W//2-3,0,W//2+3,H],fill=INK)
    return fr,(lambda *a:(p(*a)[0]-x,p(*a)[1])),(lambda *a:(q(*a)[0]+W//2-x,q(*a)[1]))
def keyshot(t):
    fr,p,q=split(t);g=ez(t,T(51,'fly')-.05,T(51,'from')+.1)
    lab(fr,(W/4,110),'Over the Keys',60);lab(fr,(W*3/4,110),'Over the Bahamas',60)
    plane(fr,p(-80.95,24.8),0,74);arrow(fr,p(-80.95,24.95),p(-80.95,25.75),g);lab(fr,(W/4,p(0,26.05)[1]),'Land',56,(150,214,180),out(t,T(51,'there'),T(51,'there')+.4))
    b=(-77.6,26.2);plane(fr,q(*b),0,74);arrow(fr,q(-77.6,26.35),q(-77.6,27.1),g);e=ez(t,T(51,'east')-.05,T(51,'from')+.3);arrow(fr,q(-77.35,26.2),q(-76.55,26.2),e)
    lab(fr,(W*3/4,215),'Only ocean',56,RED,out(t,T(51,'nothing')+.05,T(51,'nothing')+.4));return fr
# cockpit
def cockpit():
    k=2;m=Image.new('L',(W*k,H*k),255);d=ImageDraw.Draw(m)
    P_=lambda *a:[(x*k,y*k) for x,y in a]
    d.polygon(P_((250,720),(330,130),(700,70),(690,730)),fill=0);d.polygon(P_((735,730),(742,66),(1178,66),(1185,730)),fill=0);d.polygon(P_((1230,730),(1220,70),(1590,130),(1670,720)),fill=0)
    m=m.resize((W,H),Image.LANCZOS);c=Image.composite(Image.new('RGB',(W,H),(9,13,20)),Image.new('RGB',(W,H),(17,23,32)),Image.linear_gradient('L').resize((W,H)));c=c.convert('RGBA');c.putalpha(m)
    e=ImageChops.subtract(m,ImageChops.offset(m,0,-4));r=Image.new('RGBA',(W,H),(110,132,150,0));r.putalpha(e.point(lambda v:int(v*.5)));c.alpha_composite(r)
    d=ImageDraw.Draw(c);d.polygon([(120,H),(230,770),(1690,770),(1800,H)],fill=(20,26,35,255));d.line([(230,770),(1690,770)],fill=(70,84,98,255),width=4)
    return c
CK=cockpit();_sm={}
def sdial(fr,c,s,kind,a):
    im=_sm.setdefault((kind,s),(CMP if kind=='compass' else CLKD).resize((s,s),Image.LANCZOS));fr.paste(im,(int(c[0]-s/2),int(c[1]-s/2)),im);hand(fr,c,a,s*.05,s*.33,s*.018,RED if kind=='compass' else INK)
ISL=None
def isles():
    n=fnoise(700,1400,lambda k,a:np.exp(-(k/60)**2)/k**1.5,41);y,x=np.mgrid[0:700,0:1400];band=np.exp(-((y-330-90*np.sin(x/330))/95)**2);v=n*.7+band*1.9-1.95
    a=np.clip(v*6,0,1);sh=np.clip((v+.55)*2.2,0,1);return im8(a*255),im8(sh*255)
IS=isles()
def cock(t):
    u=t-T(52);fr=ocean(t,DAY,6,20)
    x=(150-u*18);y=(-60+u*26);A=lambda m:m.transform((W,H),Image.AFFINE,(.72,0,x+150,0,.72,120-y),Image.BICUBIC)
    k=1 if t>T(53)-.3 else 0;k=ez(t,T(53)-.35,T(53,'islands')+.3)
    fr.paste((58,142,140),(0,0),A(IS[1]).point(lambda v:int(v*.75*k)));fr.paste((112,128,92),(0,0),A(IS[0]).point(lambda v:int(v*k)))
    clouds(fr,t,1,120,(178,196,204),.4);bob=2.5*math.sin(t*1.1);fr.paste(CK,(0,int(bob)),CK)
    for c,s,kd,a in(((420,925),210,'alt',40+t*3),((690,925),230,'compass',30+20*math.sin(t*1.7)),((960,925),240,'alt',220+4*math.sin(t)),((1230,925),230,'compass',118+26*math.sin(t*1.3+1)),((1500,925),210,'alt',300-t*2)):sdial(fr,(c[0],c[1]+bob),s,kd,a)
    al=1-ez(t,T(53)-.3,T(53)-.05);say(fr,t,ws(52),400,76,al=al);say(fr,t,ws(53),400,72,width=1300);return fr
STB=stamp('BROKEN?',RED,120)
def disagree(t):
    fr=dark(ocean(t,NIGHT),.65);compass(fr,(580,430),620,40+6*math.sin(t*2));compass(fr,(1340,430),620,205+7*math.sin(t*1.6+1));say(fr,t,ws(54),915,66,hot=('broken',),hotcol=RED)
    a=T(54,'broken');hit(fr,STB,(580,430),t,a+.05,-9);hit(fr,STB,(1340,430),t,a+.2,7);return fr
def drift(t):
    a=T(55);fr,p=RG.view(*key(t,[(a,-78.6,26.7,7.5),(T(56),-77.4,26.9,10.2)]));labels(fr,p,.75)
    q=ez(t,a,T(56)-.2);o,h,g=path(p,[(-78.0,26.6),(-78.0,27.4),(-77.2,28.3),(-75.6,28.7)],.08+.92*q);glowline(fr,o,AMB,4);s=p(*FTL);dot(fr,s,11,INK);lab(fr,(s[0]-22,s[1]+34),'Home',40,INK,1,'rm')
    k=ez(t,T(55,'further')-.1,T(55,'home'));
    if k>0:dash(fr,s,(s[0]+(h[0]-s[0])*k,s[1]+(h[1]-s[1])*k),RED,4)
    five(fr,h,g);botgrad(fr);say(fr,t,ws(55),930,64,width=1600);return fr
SC3=[(T(31)-.15,route,.5),(T(35)-.05,clock340,.35),(T(35,'another')-.05,cox,.4),(T(36)-.05,powers,.35),(T(40)-.05,taylorq,.2),(T(43)-.05,something,.4),(T(44)-.05,keys_,.4),(T(51)-.05,keyshot,.4),(T(52)-.1,cock,.4),(T(54)-.05,disagree,.35),(T(55)-.05,drift,.4)]
