from kit import *
import p2
from p3 import labels
from p4 import rain
# ===== PART 5: the rescue plane
MPH=hook.MPH
def m1(t):
    u=t-T(82);fr=botgrad(pan(MPH,1.05+.012*u,.485,.5),1.8);say(fr,t,ws(82),900,84,al=1-ez(t,T(83)-.3,T(83)));tag(fr,t,T(82)+.6)
    b=T(83,'because');say(fr,t,ws(83,8 if WT[83][8][1]=='because' else [k for _,k,_ in WT[83]].index('because')),900,72);return fr
PLAN=mariner(1500);PA=PLAN.getchannel('A')
def blueprint(t,fumes=0.,fuel=0.,spark=0.):
    fr=Image.new('RGB',(W,H),(8,17,30));d=ImageDraw.Draw(fr)
    for x in range(0,W,60):d.line([(x,0),(x,H)],fill=(14,28,46))
    for y in range(0,H,60):d.line([(0,y),(W,y)],fill=(14,28,46))
    ox,oy=W//2-PLAN.width//2,-70;fr.paste((18,38,60),(ox,oy),PA);e=ImageChops.subtract(PA.filter(ImageFilter.MaxFilter(5)),PA.filter(ImageFilter.MinFilter(3)));fr.paste((150,180,204),(ox,oy),e)
    k=PLAN.width/124
    def box(x0,y0,x1,y1,f):
        a=[ox+(62+x0)*k,oy+y0*k,ox+(62+x1)*k,oy+y1*k]
        if f>0:
            m=Image.new('L',(W,H));ImageDraw.Draw(m).rounded_rectangle([a[0],a[3]-(a[3]-a[1])*f,a[2],a[3]],10,fill=215);fr.paste(AMB,(0,0),m)
        ImageDraw.Draw(fr).rounded_rectangle(a,10,outline=(236,200,140),width=3)
    for i,b in enumerate([(-3.4,20,3.4,30),(-3.4,32,3.4,43),(-13,26,-6,35),(6,26,13,35)]):box(*b,cl(fuel*1.5-i*.16))
    if fumes>0:
        n=scroll(CLD[0],(t*60)%2880,(t*22)%1800,.8).point(lambda v:int(min(255,v*1.25+50)));m=Image.new('L',(W,H));m.paste(PA,(ox,oy));q=Image.new('L',(W//4,H//4));c=(ox+62*k,oy+34*k);r=430*fumes;ImageDraw.Draw(q).ellipse([(c[0]-r)/4,(c[1]-r)/4,(c[0]+r)/4,(c[1]+r)/4],fill=235);q=q.filter(ImageFilter.GaussianBlur(16)).resize((W,H),Image.BILINEAR)
        fr.paste((214,150,60),(0,0),ImageChops.multiply(ImageChops.multiply(m,n),q))
    if spark>0:
        c=(ox+62*k,oy+37*k);q=Image.new('L',(W//4,H//4));r=60+500*spark;ImageDraw.Draw(q).ellipse([(c[0]-r)/4,(c[1]-r)/4,(c[0]+r)/4,(c[1]+r)/4],fill=255);q=q.filter(ImageFilter.GaussianBlur(r/14));glow(fr,q,(255,226,170),min(1.,1.3*(1-spark)+.15));dot(fr,c,10,(255,255,240),1-spark*.8)
    return fr
def bp1(t):
    fr=blueprint(t,fuel=ez(t,T(84,'carried'),T(84,'fuel')+.3));lower(fr,t,T(84,'Mariner')+.05,T(85),'PBM Mariner','A big flying boat',a2=T(84,'big'))
    lab(fr,(W-120,892),'A huge load of fuel',62,AMB,out(t,T(84,'huge')+.05,T(84,'huge')+.4),'rm');return fr
BAN=(-80.6,28.22)
def takeoff(t):
    a=T(85);fr,p=RG.view(*key(t,[(a,-80.2,28.2,5.0),(T(86),-79.9,28.4,6.6)]));fr=dark(fr,.22);labels(fr,p,.6,'F');s=p(*BAN);dot(fr,s,10,INK)
    q=ez(t,T(85,'took'),T(86)+1);o,h,g=path(p,[BAN,(-80.0,28.5),(-79.0,28.95)],q);glowline(fr,o,AMB,4);disc(fr,h,44,(236,168,64),.16);plane(fr,h,g,96,INK,1,True)
    m=447+3*ez(t,T(85,'three')-.2,T(85,'three')+.4);k=out(t,T(85,'seven'),T(85,'seven')+.35);lab(fr,(120,150),hm(m),110,AMB,k,'lm','mono')
    lab(fr,(124,250),'Takeoff',50,INK,k*(1-ez(t,T(85,'routine')-.2,T(85,'routine')+.05)),'lm');z=out(t,T(85,'routine')+.05,T(85,'routine')+.4);lab(fr,(124,250),'Routine radio call',50,INK,z,'lm')
    if t>T(85,'routine'):pulse(fr,h,t)
    return fr
def fire(t,size,sm=0.):
    """distant fire on a night horizon"""
    fr=p2.horizon(t,(4,8,15),(15,24,36),(12,20,30),(4,8,13));fr=fr.copy();c=1180;y=600
    if size<.01:return fr
    f=.88+.08*math.sin(t*11)+.05*math.sin(t*23.7);q=Image.new('L',(W//4,H//4));R_=430*size*f;ImageDraw.Draw(q).ellipse([(c-R_)/4,(y-R_*.8)/4,(c+R_)/4,(y+R_*.5)/4],fill=int(150*size));q=q.filter(ImageFilter.GaussianBlur(34)).resize((W,H),Image.BICUBIC);fr.paste((226,104,36),(0,0),q)
    m=Image.new('L',(400,560));d=ImageDraw.Draw(m)
    for i in range(16):
        z=random.Random(i);x=200+z.uniform(-62,62);h=(150+130*(1-abs(x-200)/70))*size*(.75+.25*math.sin(t*(7+i%5)+i*2));w=20+z.random()*16;xx=x+10*math.sin(t*5+i)
        d.polygon([(x-w,560),(xx,560-h),(x+w,560)],fill=255)
    for r,col in((9,(230,96,30)),(4,(255,168,62))):g=m.filter(ImageFilter.GaussianBlur(r));fr.paste(col,(c-200,y-556),g.point(lambda v:int(v*.95)))
    s=m.resize((240,336)).filter(ImageFilter.GaussianBlur(3));fr.paste((255,236,180),(c-120,y-333),s)
    b=Image.new('L',(W//4,120));e=ImageDraw.Draw(b)
    for i in range(24):yy=i*5;w=(26+i*1.6)*size*(.7+.4*math.sin(t*4+i*1.7));e.line([(c/4-w/2,yy),(c/4+w/2,yy)],fill=int(max(0,190-i*8)*size),width=3)
    fr.paste((236,120,46),(0,y),b.filter(ImageFilter.GaussianBlur(2)).resize((W,480),Image.BILINEAR));return fr
def flames(t):
    a=T(86,'flames');s=out(t,a-.05,a+.9)*(.9+.1*math.sin(t*3));fr=fire(t,s);d=ImageDraw.Draw(fr)
    d.polygon([(0,H),(0,860),(300,820),(W,900),(W,H)],fill=(5,8,13));d.line([(0,790),(W,842)],fill=(5,8,13),width=9)
    for x in range(60,W,210):d.line([(x,790+x*.027),(x,900)],fill=(5,8,13),width=7)
    lab(fr,(120,150),'7:50 PM',110,AMB,out(t,T(86,'ten')+.05,T(86,'ten')+.4),'lm','mono');lab(fr,(124,250),'Seen from the tanker Gaines Mills',50,INK,out(t,T(86,'tanker')+.05,T(86,'tanker')+.4),'lm')
    k=out(t,T(86,'hundred'),T(86,'hundred')+.4)
    if k>.02:ImageDraw.Draw(fr).line([(1330,600),(1330,600-270*k)],fill=INK,width=4);[ImageDraw.Draw(fr).line([(1312,yy),(1348,yy)],fill=INK,width=4) for yy in(600,600-270*k)];lab(fr,(1365,465),'~100 feet',56,INK,k,'lm')
    return fr
def slick(t):
    fr=ocean(t,NIGHT,10,14);fr=dark(fr,.5);n=scroll(CLD[1],(t*20+400)%2880,(300)%1800,.7).point(lambda v:int(min(255,v*1.5)));k=ez(t,T(87,'oil')-.2,T(87,'slick')+.4)
    fr.paste((70,54,84),(0,0),n.point(lambda v:int(v*.5*k)));fr.paste((36,92,92),(0,0),ImageChops.offset(n,40,26).point(lambda v:int(v*.32*k)))
    x=960+560*math.sin((t-T(87))*.8);q=Image.new('L',(W//4,H//4));ImageDraw.Draw(q).polygon([(W/8-6,H/4+20),(W/8+6,H/4+20),(x/4+75,90),(x/4-75,90)],fill=70);ImageDraw.Draw(q).ellipse([x/4-78,62,x/4+78,118],fill=150);q=q.filter(ImageFilter.GaussianBlur(5)).resize((W,H),Image.BILINEAR);lit=Image.blend(ocean(t,DAY,10,14),Image.new('RGB',(W,H),(220,226,210)),.25);fr=Image.composite(lit,fr,q)
    say(fr,t,ws(87),880,68);return fr
def rad(t):
    fr=black();c=(W/2,470);a0=T(88)
    d=ImageDraw.Draw(fr);d.ellipse([c[0]-440,c[1]-440,c[0]+440,c[1]+440],fill=(5,22,20),outline=(70,130,112),width=6)
    for r in(110,220,330):d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],outline=(24,70,60),width=2)
    d.line([(c[0]-440,c[1]),(c[0]+440,c[1])],fill=(24,70,60),width=2);d.line([(c[0],c[1]-440),(c[0],c[1]+440)],fill=(24,70,60),width=2)
    sw=(t*150)%360;m=Image.new('L',(480,480));e=ImageDraw.Draw(m)
    for i in range(40):e.pieslice([20,20,460,460],sw-90-i*1.6-1.8,sw-90-i*1.6,fill=int(120*(1-i/40)))
    fr.paste((90,220,170),(int(c[0]-480),int(c[1]-480)),m.resize((960,960),Image.BILINEAR));fr.paste((4,7,12),(0,0),Image.new('L',(W,H)))
    v=T(88,'vanished');u=t-a0;b=(c[0]+90+u*22,c[1]-60-u*24);ba=math.degrees(math.atan2(b[0]-c[0],-(b[1]-c[1])));age=((sw-ba)%360)/150
    lit=math.exp(-age*.6)
    if t>v:lit*=max(0,1-(t-v)/.5)
    if t>T(88,'aircraft')-.1 and lit>.03:disc(fr,b,26,(120,255,200),.35*lit);dot(fr,b,11,(200,255,230),lit)
    if t>v+.3:ring(fr,(c[0]+90+(v-a0)*22,c[1]-60-(v-a0)*24),44,RED,4,out(t,v+.3,v+.7));lab(fr,(c[0]+170+(v-a0)*22,c[1]-60-(v-a0)*24),'Gone',52,RED,out(t,v+.35,v+.75),'lm')
    say(fr,t,ws(88),985,46,width=1800);return fr
def fumes(t):
    f=T(90,'spark');fr=blueprint(t,fumes=ez(t,T(89,'fuel')-.1,T(90)),fuel=1,spark=cl((t-f)/1.3) if t>f else 0)
    say(fr,t,ws(89),930,66,al=1-ez(t,T(90)-.25,T(90)));say(fr,t,ws(90),930,80,hot=('spark',));return fr
def noproof(t):
    fr=dark(ocean(t,NIGHT,8,16),.5);say(fr,t,ws(91),540,84);return fr
def embers(t):
    fr=fire(t,.8*(1-ez(t,T(93,'burn')+.4,T(94)-.1)));say(fr,t,ws(92),860,76,al=1-ez(t,T(93)-.3,T(93)));say(fr,t,ws(93),860,92,hot=('burn',));return fr
SC5=[(T(82)-.15,m1,.6),(T(84)-.05,bp1,.4),(T(85)-.05,takeoff,.4),(T(86)-.05,flames,.45),(T(87)-.05,slick,.45),(T(88)-.05,rad,.35),(T(89)-.05,fumes,.4),(T(91)-.05,noproof,.45),(T(92)-.05,embers,.5)]
