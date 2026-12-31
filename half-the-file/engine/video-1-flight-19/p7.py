from kit import *
import p2
from p3 import labels,split,KEYS
from p6 import folder
# ===== PART 7: what we still don't know
FF=folder(1240,860,(190,152,98),'FLIGHT 19');_d=ImageDraw.Draw(FF);_d.text((620,430),'FLIGHT 19',font=F('mono',110),fill=(70,52,32,255),anchor='mm');_d.text((620,540),'5 DECEMBER 1945',font=F('mono',46),fill=(90,68,42,255),anchor='mm')
STO=stamp('OPEN',RED,170);STU=stamp('CAUSE UNKNOWN',(36,96,120),104)
def case(t):
    u=t-T(110);fr=DESK.copy();lay(fr,rot(FF,1.6-.12*u),(W/2,560));hit(fr,STO,(1290,800),t,T(110,'isnt')+.08,-11);botgrad(fr);say(fr,t,ws(110),985,54,width=1800);return fr
def rpage(blame):
    p=paper(1100,1300);d=ImageDraw.Draw(p);d.text((550,100),'BOARD OF INVESTIGATION',font=SF(58,'Bold'),fill=(40,38,34),anchor='mm');d.text((550,165),'Illustration of the report',font=SF(32,'Italic'),fill=(90,86,78),anchor='mm');d.line([(90,215),(1010,215)],fill=(60,56,50),width=3);fill(d,100,265,900,5,44,5);d.text((100,560),'CAUSE:',font=SF(76,'Bold'),fill=(30,28,26));fill(d,100,860,900,9,44,8)
    if blame:d.text((400,560),'Flight leader',font=SF(76,'Bold'),fill=(30,28,26))
    return p
RA,RB=rpage(0),rpage(1)
def blame(t):
    u=t-T(111);z=1+.01*u;p=RB if t>T(111,'blame') else RA;fr=DESK.copy();lay(fr,rot(p.resize((int(1100*z),int(1300*z)),Image.BILINEAR),-1.6),(W/2,590-u*6))
    botgrad(fr,1.9);say(fr,t,ws(111),930,70);return fr
LET=paper(1150,1500)
def letter(t):
    a=T(112);fr=DESK.copy();p=LET.copy();d=ImageDraw.Draw(p);f=SF(66,'Italic');L=[('To the United States Navy,',T(112,'His'),T(112,'refused')+.3),('There were no bodies',T(113,'there'),T(113,'bodies')+.4),('and no planes.',T(113,'and'),T(113,'planes')+.4),('How can you be certain',T(113,'so'),T(113,'certain')+.3),('it was my son’s fault?',T(113,'it'),T(113,'fault')+.35)]
    px,py=880,160
    for i,(s,b,e) in enumerate(L):
        k=cl((t-b)/(e-b));y=160+i*125;w=f.getlength(s)
        if k>0:
            m=Image.new('L',(int(w)+20,110));ImageDraw.Draw(m).text((6,8),s,font=f,fill=255);m.paste(0,(int((w+20)*k),0,m.width,110));p.paste((28,36,70),(120,y),m);px,py=120+w*k,y+62+7*math.sin(t*17)
    an=-2.;c,s_=math.cos(math.radians(-an)),math.sin(math.radians(-an));cx,cy=W/2,660;lay(fr,rot(p,an),(cx,cy));x,y=px-575,py-750;tip=(cx+x*c-y*s_,cy+x*s_+y*c)
    # fountain pen
    a_=math.radians(-52);dx,dy=math.cos(a_),math.sin(a_);nx,ny=-dy,dx;m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
    def q(l0,l1,w0,w1,col):
        ImageDraw.Draw(fr).polygon([(tip[0]+dx*l0+nx*w0,tip[1]+dy*l0+ny*w0),(tip[0]+dx*l1+nx*w1,tip[1]+dy*l1+ny*w1),(tip[0]+dx*l1-nx*w1,tip[1]+dy*l1-ny*w1),(tip[0]+dx*l0-nx*w0,tip[1]+dy*l0-ny*w0)],fill=col)
    d.line([(tip[0]+14,tip[1]+10),(tip[0]+dx*460+60,tip[1]+dy*460+50)],fill=130,width=34);fr.paste((0,0,0),(0,0),m.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BILINEAR))
    q(0,62,1,15,(206,172,92));q(62,150,17,21,(22,24,30));q(150,162,22,22,(206,172,92));q(162,520,22,20,(28,34,52));q(165,515,7,6,(58,70,98))
    lab(fr,(W-60,H-44),'Illustration, not the real letter',26,(190,196,202),.8,'rm','m')
    k=ez(t,T(114)-.1,T(114)+.3)
    if k>0:fr=dark(fr,.62*k);say(fr,t,ws(114),540,104,hot=('won',))
    return fr
def unknown(t):
    fr=DESK.copy();lay(fr,rot(RB,-1.6),(W/2,590));b=T(115,'changed');k=ez(t,b,b+.35);c=(W/2,590)
    if k>0:ImageDraw.Draw(fr).line([(W/2-150,618),(W/2-150+470*k,606)],fill=(200,44,36),width=14)
    hit(fr,STU,(W/2+20,740),t,T(115,'unknown')+.05,-4);botgrad(fr,1.9);say(fr,t,ws(115),935,60,width=1650);return fr
# sea floor
_y,_x=np.mgrid[0:H//2,0:W//2]
def floor(seed,lo,mid,hi):
    n=fnoise(H//2,W//2,lambda k,a:np.exp(-(k/200)**2)/k**1.2*(.3+np.abs(np.cos(a-.4))**2),seed);return lut(im8(104+(np.gradient(n,axis=1)/np.gradient(n,axis=1).std())*20+n*10),lo,mid,hi).resize((W,H),Image.BICUBIC)
SON=floor(61,(30,16,6),(120,72,26),(236,176,92));BED=floor(62,(3,12,18),(12,44,56),(60,120,126))
SPOT=[(520,330,20),(960,250,-35),(1380,380,70),(760,640,150),(1230,700,-110)]
def sonar(t):
    a=T(117);sc=ez(t,a+.3,T(117,'found')+.1);fr=Image.new('RGB',(W,H),(10,7,4));n=int(H*sc);fr.paste(SON.crop((0,0,W,n)),(0,0)) if n else 0
    for i,(x,y,r) in enumerate(SPOT):
        w=T(117,'found')+.12*i;k=out(t,w,w+.3)
        if k<.02 or y>n:continue
        m=icon(AVI,230,0).rotate(r,Image.BICUBIC,expand=True);fr.paste((18,9,3),(x-m.width//2+34,y-m.height//2+22),m.filter(ImageFilter.GaussianBlur(6)).point(lambda v:int(v*.85*k)));fr.paste((255,214,140),(x-m.width//2,y-m.height//2),m.filter(ImageFilter.GaussianBlur(1.5)).point(lambda v:int(v*.85*k)))
        z=out(t,T(118)+.1*i,T(118)+.1*i+.3)
        if z>.02:ring(fr,(x,y),150,INK,4,z)
    if 0<sc<1:ImageDraw.Draw(fr).rectangle([0,n-5,W,n],fill=(255,230,170))
    fr=botgrad(fr,1.7);text(fr,(90,60),'1991',F('b',150),AMB,out(t,T(117,'nineteen')+.05,T(117,'ninetyone')+.3))
    lab(fr,(W/2,960),'Five Avengers, same type of bomber',62,INK,out(t,T(117,'Avengers')+.05,T(117,'Avengers')+.4)*(1-ez(t,T(118)-.3,T(118))));say(fr,t,ws(118),950,100,al=1-ez(t,T(119)-.3,T(119)));say(fr,t,ws(119),950,76);return fr
def tail(t):
    u=t-T(120);fr=dark(BED.copy(),.25);k=1+.012*u;m=Image.new('L',(W,H));d=ImageDraw.Draw(m);P_=[(520,1000),(610,420),(700,250),(930,190),(1150,220),(1290,420),(1370,1000)];q=[(W/2+(x-W/2)*k,H/2+(y-H/2)*k) for x,y in P_];d.polygon(q,fill=255);m=m.filter(ImageFilter.GaussianBlur(1.2))
    s=lut(SON.convert('L'),(22,40,50),(52,80,92),(120,146,150));fr.paste(s,(0,0),m);d=ImageDraw.Draw(fr);X=W/2+(1090-W/2)*k;d.line([(X,H/2+(230-H/2)*k),(X+50,1000)],fill=(18,32,42),width=7)
    for yy in range(330,1000,46):d.ellipse([X-34+(yy-230)*.06,yy-3,X-28+(yy-230)*.06,yy+3],fill=(24,40,50))
    b=T(120,'numbers');z=out(t,b-.1,b+.4);lab(fr,(840,600),'Tail number',44,(196,214,218),z);f=F('x',150)
    for i in range(5):ImageDraw.Draw(fr).rounded_rectangle([592+i*100,660,680+i*100,790],8,fill=mix((40,66,78),(210,222,222),.55*z)) if z>.02 else 0
    e=T(120,'wasnt')+.05;kk=ez(t,e,e+.18);k2=ez(t,e+.15,e+.35)
    if kk>0:glowline(fr,[(640,440),(640+440*kk,440+440*kk)],RED,20)
    if k2>0:glowline(fr,[(1080,440),(1080-440*k2,440+440*k2)],RED,20)
    fr=botgrad(fr,1.8);say(fr,t,ws(120),950,64,width=1750);return fr
def land(t):
    fr=hook.s_men(t-T(121)+53);fr=dark(fr,.32);al=1-ez(t,T(122)-.3,T(122)-.02);say(fr,t,ws(121),540,100,al=al);say(fr,t,ws(122),540,84,hot=('supernatural',));return fr
def wrong(t):
    fr,p,q=split(t);k=ez(t,T(123,'wrong')-.1,T(123,'wrong')+.3);lab(fr,(W/4,110),'What he believed',58,INK,out(t,T(123,'believed')+.05,T(123,'believed')+.4));lab(fr,(W*3/4,110),'What was below him',58,INK,out(t,T(123,'islands')+.05,T(123,'islands')+.4))
    pl=q(-77.6,26.2);plane(fr,pl,20,90);
    if t<T(123,'believed'):
        z=1-ez(t,T(123,'believed')-.3,T(123,'believed')+.3);m=fr.copy();ImageDraw.Draw(m).rectangle([0,0,W//2-4,H],fill=(5,9,15));fr=Image.blend(fr,m,z)
    fr=botgrad(fr,1.8);say(fr,t,ws(123),930,58,width=1700);return fr
def voices(t):
    fr=radio(t);say(fr,t,ws(124),400,86,hot=('voices',));return fr
def five_(t):
    fr=dark(ocean(t,NIGHT,8,18),.3);k=ez(t,T(125,'never')-.1,T(125,'found')+.4)
    for i,(x,y) in enumerate(FORM):hook.put(fr,hook.AV,960+(x-960)*.85,430+(y-590)*.8,70,95,1-k) if k<.98 else 0
    if k>.02:
        for i,(x,y) in enumerate(FORM):
            m=hook.AV[0].getchannel('A');e=ImageChops.subtract(m.filter(ImageFilter.MaxFilter(3)),m.filter(ImageFilter.MinFilter(3)));fr.paste((150,176,196),(int(960+(x-960)*.85-m.width/2),int(430+(y-590)*.8-m.height/2)),e.point(lambda v:int(v*.7*k)))
    say(fr,t,ws(125),930,70);return fr
def seabed(t):
    a=T(126);u=t-a;g=1-ez(t,T(126,'told')+.1,T(127)-.1);fr=scroll(BED.resize((2112,1188)),60+u*5,50-u*2);sh=Image.new('L',(W//4,H//4));d=ImageDraw.Draw(sh)
    for i in range(4):x=150+i*62+10*math.sin(t*.35+i);d.polygon([(x,-20),(x+16,-20),(x+74,H//4),(x-26,H//4)],fill=62)
    fr=dark(fr,.42);glow(fr,sh,(120,200,204),.75)
    q=ez(t,T(126,'theyre')-.2,T(126,'bottom')+.2);z=ez(t,T(126,'close')-.2,T(126,'together')+.3)
    for i,(x,y) in enumerate(FORM):
        s=.92-.2*z;X,Y=960+(x-960)*s-u*3,440+(y-590)*s*.9;m=icon(AVI,300,0).rotate(24+[0,9,-7,14,-12][i],Image.BICUBIC,expand=True);fr.paste((2,8,12),(int(X-m.width/2+16),int(Y-m.height/2+20)),m.filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*.8*q)));fr.paste((40,92,104),(int(X-m.width/2),int(Y-m.height/2)),m.point(lambda v:int(v*q)))
    r=random.Random(3)
    for i in range(60):
        x=(r.random()*W+t*(6+r.random()*8))%W;y=(r.random()*H-t*(5+r.random()*9))%H;R_=r.choice((1,2,2,3));ImageDraw.Draw(fr).ellipse([x-R_,y-R_,x+R_,y+R_],fill=(96,150,154))
    fr=dark(fr,1-g,(3,7,11));say(fr,t,ws(126),930,62,width=1650,al=max(.0,1-ez(t,T(127)-.4,T(127)-.05)));return fr
def ask(t):
    fr,p=RG.view(-79.2,26.3,9.6);fr=dark(fr,.35);RG.glowland(fr,KEYS,AMB,.75,p);RG.glowland(fr,(-79.5,23.8,-74.2,27.4),AMB,ez(t,T(127,'Bahamas')-.1,T(127,'Bahamas')+.4),p);labels(fr,p,.5,'F')
    al=1-ez(t,T(128)-.3,T(128));fr=dark(fr,.55*(1-al));say(fr,t,ws(127),500,80,width=1500,al=al);say(fr,t,ws(128),500,110);return fr
CYP=p2.CYP
def end(t):
    u=t-T(129);fr=pan(CYP,max(1.03,1.16-.0085*u),.52,.5);fr=dark(fr,.5);fr=botgrad(fr,1.2);b=T(129,'because');al=1-ez(t,b-.25,b)
    say(fr,t,ws(129,0,[k for _,k,_ in WT[129]].index('because')),330,84,al=al,hot=('subscribe',),width=1500)
    lab(fr,(W/2,170),'Next case',56,AMB,out(t,b+.05,b+.4));lab(fr,(W/2,290),'USS CYCLOPS',150,INK,out(t,T(129,'Cyclops')+.05,T(129,'Cyclops')+.4));tag(fr,t,T(129)+.4,'Photo: U.S. Navy (NH 55549)')
    k=out(t,T(129,'subscribe')+.05,T(129,'subscribe')+.4)
    if k>.02:
        d=ImageDraw.Draw(fr);x,y=W/2,820;d.rounded_rectangle([x-250*k,y-62,x+250*k,y+62],62,fill=(204,40,36));lab(fr,(x,y),'SUBSCRIBE',56,(255,255,255),ez(t,T(129,'subscribe')+.2,T(129,'subscribe')+.45),'mm','b',3)
    return fr
SC7=[(T(110)-.15,case,.5),(T(111)-.05,blame,.4),(T(112)-.05,letter,.45),(T(115)-.05,unknown,.45),(T(116)-.05,lambda t:p7sea(t),.5),(T(117)-.05,sonar,.4),(T(120)-.05,tail,.45),(T(121)-.05,land,.5),(T(123)-.05,wrong,.45),(T(124)-.05,voices,.4),(T(125)-.05,five_,.45),(T(126)-.05,seabed,.6),(T(127)-.05,ask,.5),(T(129)-.05,end,.5)]
def p7sea(t):
    fr=dark(ocean(t,DAY,10,20),.35);say(fr,t,ws(116),540,92);return fr
