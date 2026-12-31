from kit import *
from p3 import labels,BAH,KEYS,p2
# ===== PART 4: the wrong way
# approximate path, reconstructed from the calls the narration describes
P0=(-77.9,27.0);P1=(-77.45,27.65);P2_=(-77.4,28.45);P3=(-76.2,28.5);P4=(-78.2,28.75);P5=(-76.7,29.1)
TK=[(T(57,'northeast'),P0),(T(57,'north'),P1),(T(58,'turned')-.1,P2_),(T(60)+3,P3),(T(61,'turn'),P3),(T(66),P4),(T(69,'turn'),P4),(T(72),P5),(T(80),(-76.2,29.2))]
def where(t):
    if t<=TK[0][0]:return P0,40
    for (a,p),(b,q) in zip(TK,TK[1:]):
        if t<b:
            u=cl((t-a)/(b-a));
            if p==q:break
            return (p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u),(p,q)
    return (p if t<b else TK[-1][1]),(TK[2][1],TK[3][1]) if t<T(61,'turn')+.1 else (P4,P5)
CLK_=[(T(56),220),(T(57,'five')+.2,285),(T(58),290),(T(58,'east'),295),(T(61),300),(T(61,'five')+.2,320),(T(66),335),(T(68),345),(T(68,'oclock'),362),(T(72),375),(T(76),385),(T(80),400),(T(80,'seven')+.3,424)]
def mins(t):return key(t,[(a,b) for a,b in CLK_])[0]
def fuel(t):return key(t,[(T(56),.62),(T(66),.36),(T(72),.24),(T(79),.16),(T(79,'gallons')+.3,.05)])[0]
def hud(fr,t,al=1.):
    if al<.02:return
    m=mins(t);f=fuel(t);b=fr.copy();d=ImageDraw.Draw(b);d.rounded_rectangle([W-470,50,W-60,232],14,fill=(8,13,21),outline=(60,74,90),width=2);fr.paste(Image.blend(fr,b,.86*al))
    lab(fr,(W-440,104),hm(m),58,AMB,al,'lm','mono');lab(fr,(W-440,186),'FUEL',28,(170,182,194),al,'lm','b',3)
    d=ImageDraw.Draw(fr);x0,x1=W-340,W-92;c=RED if f<.18 else INK
    d.rectangle([x0,174,x1,198],outline=mix(BG,(110,124,138),al),width=2);d.rectangle([x0+4,178,x0+4+(x1-x0-8)*f,194],fill=mix(BG,c,al))
def rain(fr,t,k,ang=.18):
    if k<.02:return
    m=Image.new('L',(W//2,H//2));d=ImageDraw.Draw(m);q=random.Random(7)
    for i in range(300):
        z=q.uniform(.5,1);x=(q.random()*W*.6+t*-260*z*ang*2)%(W*.6)-40;y=(q.random()*H*.7+t*900*z)%(H*.7)-60;l=34*z;d.line([(x,y),(x-l*ang,y+l)],fill=int(70+80*z),width=1)
    fr.paste((150,170,188),(0,0),m.resize((W,H),Image.BILINEAR).point(lambda v:int(v*.5*k)))
def track(t):
    a=T(57);fr,p=RG.view(*key(t,[(a-3.4,-78.6,26.9,8.6),(T(57,'Mexico')-1.0,-79.6,27.2,11.4),(T(58),-78.6,28.0,8.8),(T(61),-78.0,28.6,8.4),(T(66),-78.9,28.6,7.6),(T(68),-78.2,28.6,8.4),(T(70),-77.8,28.6,8.0)]))
    fl=ez(t,T(64)-.05,T(64,'ahead')+.4)*(1-.93*ez(t,T(65,'minutes')-.2,T(66)));RG.glowland(fr,(-83.2,25.0,-79.85,30.6),(236,196,120),fl,p)
    labels(fr,p,.65)
    pos,g=where(t);h=p(*pos);hist=[p(*P0)]
    for (u,pp),(v,q) in zip(TK,TK[1:]):
        if t>=v:hist.append(p(*q))
    hist.append(h);glowline(fr,hist,AMB,4)
    ang=40 if not isinstance(g,tuple) else math.degrees(math.atan2(p(*g[1])[0]-p(*g[0])[0],-(p(*g[1])[1]-p(*g[0])[1])))
    dk=.38*ez(t,T(66),T(66,'down')+.6)+.16*ez(t,T(67),T(67,'worse'));fr=dark(fr,dk)
    five(fr,h,ang,40,34);lab(fr,(60,H-44),'Approximate path, based on the radio calls',26,(150,162,174),.8*ez(t,a,a+1)*(1-ez(t,T(64)-.4,T(64))),'lm','m')
    botgrad(fr) if t>T(61) else 0
    def cap(s,w,e,y=950,c=INK,z=64):lab(fr,(W/2,y),s,z,c,out(t,w+.05,w+.4)*(1-ez(t,e-.3,e)))
    x,y=h
    for s,w,e,d in(('Northeast',T(57,'northeast'),T(57,'north'),(120,-20)),('North',T(57,'north'),T(57,'Gulf'),(110,-10)),('East',T(58,'east'),T(59),(30,84))):lab(fr,(x+d[0],y+d[1]),s,46,AMB,out(t,w+.05,w+.35)*(1-ez(t,e-.2,e)))
    z=out(t,T(57,'Gulf')+.05,T(57,'Gulf')+.4)*(1-ez(t,T(58)-.3,T(58)));lab(fr,(max(200,p(-83.4,26.6)[0]),p(0,26.6)[1]),'Gulf of Mexico?',44,RED,z)
    if t>T(61):
        lab(fr,(x-20,y-86),'West',50,AMB,out(t,T(61,'west')+.05,T(61,'west')+.35)*(1-ez(t,T(62),T(62)+.4)))
        say(fr,t,ws(62,3),900,60,al=1-ez(t,T(63)-.3,T(63)),hot=('land','fuel'),width=1400)
        say(fr,t,ws(63,6),920,70,(150,214,180),al=1-ez(t,T(65)-.35,T(65)-.05))
        lab(fr,(h[0]-230,h[1]+90),'Florida ahead',44,INK,out(t,T(64,'ahead')+.05,T(64,'ahead')+.4)*(1-ez(t,T(65)-.3,T(65))))
        say(fr,t,ws(65),930,66,al=1-ez(t,T(66)-.3,T(66)));say(fr,t,ws(68,5),930,70,al=1-ez(t,T(69)-.3,T(69)));lab(fr,(x+10,y+112),'East again',50,RED,out(t,T(69,'turn')+.05,T(69,'turn')+.4))
        say(fr,t,ws(69),930,60,al=1-ez(t,T(70)-.3,T(70)),width=1500)
    rain(fr,t,ez(t,T(67),T(67,'worse'))*(1-ez(t,T(70),T(70)+.6)));hud(fr,t,ez(t,a-.3,a+.2));return fr
def logs(t):
    fr=radio(t);say(fr,t,ws(56),420,96,hot=('radio','log'));return fr
def crewsee(t):
    fr=dark(ocean(t,NIGHT),.6)
    for i in range(5):
        L=i==2;x=300+330*i;im=icon(AVI,210 if L else 180,0);w=T(59,'others')+.1*(i if i<2 else i-1);c=AMB if L else mix(INK,(150,214,180),out(t,w,w+.3));fr.paste(c,(int(x-im.width/2),int(430-im.height/2)),im)
        if L:lab(fr,(x,620),'TAYLOR',36,AMB,1,'mm','b',4)
        else:lab(fr,(x,310),'?!',70,(150,214,180),out(t,T(59,'realised')+.05*i,T(59,'realised')+.05*i+.3))
    say(fr,t,ws(59),850,72);hud(fr,t);return fr
def flywest(t):
    fr=radio(t);b=T(60,'if');say(fr,t,ws(60,0,-10),330,62,al=1-ez(t,b-.3,b-.02),width=1300)
    q=ws(60,-10)
    if t>b-.1:
        say(fr,t,q,400,98,al=1,hot=('fly','west','home'),width=1250)
    hud(fr,t);return fr
SKY0,SKY1=(16,22,44),(196,98,54)
def sunset(t):
    a=T(66);k=ez(t,a-.1,T(66,'down')+.7);top=(16,22,44);fr=horizon2(t,k);return fr
def horizon2(t,k):
    n=int(k*24)/24;fr=p2.horizon(t,mix((22,30,56),(6,10,20),n),mix((214,112,58),(44,40,58),n),mix((94,62,56),(18,24,36),n),(6,10,18))
    y=440+230*k;m=Image.new('L',(W//2,300));d=ImageDraw.Draw(m);d.ellipse([W/4-52,y/2-52,W/4+52,y/2+52],fill=255);g=m.filter(ImageFilter.GaussianBlur(26));fr.paste((255,150,80),(0,0),g.resize((W,600)).point(lambda v:int(v*.9)));fr.paste((255,206,140),(0,0),m.resize((W,600),Image.BILINEAR))
    b=Image.new('L',(W//4,120));ImageDraw.Draw(b).polygon([(W/8-20,0),(W/8+20,0),(W/8+60,119),(W/8-60,119)],fill=int(130*(1-k)));fr.paste((255,160,90),(0,600),b.filter(ImageFilter.GaussianBlur(12)).resize((W,480)).point(lambda v:v))
    u=t-T(66)
    for i,(x,yy) in enumerate([(0,0),(-46,18),(46,16),(-92,38),(92,34)]):
        X,Y=1180+x+u*16,250+yy;d=ImageDraw.Draw(fr);c=(14,16,26);d.line([(X-17,Y),(X+17,Y)],fill=c,width=4);d.ellipse([X-5,Y-6,X+5,Y+5],fill=c)
    return fr
def hard(t):
    fr=ocean(t+40,NIGHT,6,16);fr=dark(fr,.55);u=t-T(70)
    for i,(x,y) in enumerate(FORM):
        X,Y=960+(x-960)*.42+u*9,430+(y-590)*.42-u*5;disc(fr,(X,Y),34,(150,110,50),.18);dot(fr,(X,Y),6,(255,214,140),.75+.25*math.sin(t*5+i))
    say(fr,t,ws(70),860,74,al=1-ez(t,T(71)-.3,T(71)));say(fr,t,ws(71),870,64);return fr
STA=[(-80.6,28.3),(-81.35,30.25),(-79.9,26.1),(-81.7,24.6)];FIX=(-78.75,29.25)
def fixmap(t):
    a=T(72);fr,p=RG.view(*key(t,[(a,-79.0,27.7,11.0),(T(74),-78.7,28.75,8.8)]));labels(fr,p,.7);c=p(*FIX)
    for i,s in enumerate(STA):
        q=p(*s);w=T(72)+.12*i;k=out(t,w,w+.3);dot(fr,q,10*k+.1,(150,214,180))
        if t<T(72,'combined'):pulse(fr,q,t+i*.4,(150,214,180),2,70)
        z=ez(t,T(72,'combined')-.1+.12*i,T(72,'signals')+.1*i)
        if z>0:e=(q[0]+(c[0]-q[0])*z*1.12,q[1]+(c[1]-q[1])*z*1.12);glowline(fr,[q,e],(150,214,180),3)
    r=100/69*p.__call__(0,28)[1]-100/69*p(0,29)[1];k=ez(t,T(72,'flight')-.1,T(72,'north')+.3)
    if k>0:disc(fr,c,r*k,AMB,.2*k);ring(fr,c,r*k,AMB,5,k)
    b=T(73,'hundred');z=ez(t,T(73,'about')-.1,b+.3)
    if z>0:dash(fr,c,(c[0]+r*z,c[1]),INK,4);lab(fr,(c[0]+r*.5,c[1]-34),'~100 miles',40,INK,out(t,b+.05,b+.4))
    al=1-ez(t,T(73)-.3,T(73));lab(fr,(W/2,950),'North of the Bahamas, east of Florida',60,INK,out(t,T(72,'north')+.05,T(72,'north')+.4)*al);lab(fr,(q0(p)[0],q0(p)[1]),'Coastal radio stations',38,(150,214,180),out(t,T(72)+.2,T(72)+.6)*(1-ez(t,T(72,'placed'),T(72,'placed')+.4)),'rm')
    hud(fr,t);return fr
def q0(p):x,y=p(-80.6,28.3);return x-28,y-40
STU=stamp('NOT DELIVERED',RED,130)
def gowest(t):
    fr=black();d=ImageDraw.Draw(fr);a=T(74);k=ez(t,a-.4,a)
    d.rounded_rectangle([360,300,1560,760],20,outline=mix((4,7,12),(70,84,98),k),width=4);lab(fr,(420,360),'TO: FLIGHT 19',36,(170,182,194),k,'lm','mono',2);s='GO WEST'
    for i,(w,b,e) in enumerate((('GO',T(74,'go'),0),('WEST',T(74,'west'),0))):lab(fr,(600 if i==0 else 960,560),w,210,AMB,out(t,b+.05,b+.25),'lm','mono') if i==0 else lab(fr,(905,560),w,210,AMB,out(t,b+.05,b+.25),'lm','mono')
    hit(fr,STU,(W/2,560),t,T(75,'never')+.08,-7);say(fr,t,ws(75),900,72);return fr
def ditch(t):
    fr=radio(t);al=1-ez(t,T(77)-.25,T(77)-.03);say(fr,t,ws(76),370,76,al=al,width=1300)
    if t>T(77)-.1:
        z=1-.35*ez(t,T(78),T(78)+.3);z2=1-ez(t,T(78)-.2,T(78))
        lab(fr,(W/2,170),'TAYLOR',44,AMB,out(t,T(77),T(77)+.35),'mm','mono',8);l=ws(77);l=[('“'+l[0][0],l[0][1])]+l[1:-1]+[(l[-1][0]+'”',l[-1][1])];say(fr,t,l,370,112,al=z,width=1700);say(fr,t,ws(78),580,72,(210,216,220),hot=('ditch',),hotcol=RED)
    hud(fr,t);return fr
def gauge(fr,c,r,v):
    k=2;n=int(r*2+40);m=Image.new('RGBA',(n*k,n*k));d=ImageDraw.Draw(m);C=n*k/2;R_=r*k;d.ellipse([C-R_,C-R_,C+R_,C+R_],fill=(10,15,24,255),outline=(96,108,122,255),width=int(R_*.05))
    d.arc([C-R_*.8,C-R_*.8,C+R_*.8,C+R_*.8],150,176,fill=RED,width=int(R_*.07))
    for i in range(11):
        a=math.radians(-120+24*i);l=.66 if i%5==0 else .73;d.line([C+R_*l*math.sin(a),C-R_*l*math.cos(a),C+R_*.82*math.sin(a),C-R_*.82*math.cos(a)],fill=(226,220,204,255),width=int(R_*.02))
    for s,a in(('E',-120),('F',120)):d.text((C+R_*.5*math.sin(math.radians(a)),C-R_*.5*math.cos(math.radians(a))),s,font=F('b',int(R_*.17)),fill=(226,220,204,255),anchor='mm')
    d.text((C,C+R_*.42),'FUEL',font=F('b',int(R_*.11)),fill=(150,162,174,255),anchor='mm');m=m.resize((n,n),Image.LANCZOS);fr.paste(m,(int(c[0]-n/2),int(c[1]-n/2)),m);hand(fr,c,-120+240*v,r*.12,r*.74,r*.022,RED);dot(fr,c,r*.06,(150,156,164))
def tengal(t):
    fr=dark(ocean(t,NIGHT,8,26),.5);b=T(79,'ten');g=T(79,'they');v=.22-.17*ez(t,T(79,'dropped')-.1,T(79,'gallons')+.2)
    z=ez(t,g-.15,g+.35);u=ez(t,g,T(80)+.1)
    if z<.98:
        gauge(fr,(W/2,430),300,v);lab(fr,(W/2,850),'10 gallons',92,RED,out(t,b+.05,b+.35)*(1-z));fr=Image.blend(fr,dark(ocean(t,NIGHT,8,26),.4),z)
    if z>.02:
        for i,(x,y) in enumerate(FORM):
            hook.put(fr,hook.AV,960+(x-960)*(1-.2*u),500+(y-590)*(1-.2*u),int(70*(1-.75*u)+6),int(95*(1-.75*u)+8),z)
        say(fr,t,ws(79,T_i(79,'they')),930,72)
    rain(fr,t,.7);return fr
def T_i(i,w):return [k for _,k,_ in WT[i]].index(w)
def last(t):
    a=T(80,'call');dead=T(81);fr=black();b=T(80,'seven')
    pts=[]
    for x in range(0,W+1,6):
        tt=t-(W-x)/W*2.6;e=math.exp(-((tt-a-.5)/.42)**2)*.55+math.exp(-((tt-a-1.25)/.2)**2)*.22;pts.append((x,540+120*e*(math.sin(x*.12-t*24)+.5*math.sin(x*.27))*(1 if tt<dead else 0)+(2*math.sin(x*1.7+t*50) if t<dead else 0)))
    k=1-ez(t,T(81,'nothing')+.5,T(81,'nothing')+1.6);glowline(fr,pts,mix((4,7,12),mix(AMB,(120,120,120),ez(t,dead,dead+.6)),k),4)
    al=1-ez(t,dead-.25,dead);lab(fr,(W/2,250),'7:04 PM',120,AMB,out(t,T(80,'four')+.05,T(80,'four')+.4)*al,'mm','mono');say(fr,t,ws(80),840,68,al=al);say(fr,t,ws(81),840,90,al=k);return fr
SC4=[(T(56)-.05,logs,.35),(T(57)-.15,track,.4),(T(59)-.05,crewsee,.35),(T(60)-.05,flywest,.3),(T(61)-.1,track,.4),(T(66)-.05,sunset,.5),(T(67)-.05,track,.5),(T(70)-.05,hard,.6),(T(72)-.1,fixmap,.4),(T(74)-.35,gowest,.3),(T(76)-.05,ditch,.35),(T(79)-.05,tengal,.4),(T(80)-.05,last,.4)]
