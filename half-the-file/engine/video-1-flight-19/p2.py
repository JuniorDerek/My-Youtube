from kit import *
# ===== PART 2: the legend
MIA,BDA,SJU=(-80.19,25.77),(-64.75,32.31),(-66.1,18.46);TR=[MIA,BDA,SJU,MIA]
t_mia,t_bda,t_pr,t_back=T(12,'Miami'),T(12,'Bermuda'),T(12,'Puerto'),T(12,'Miami',2)
def atl(t,wd=40):return AT.view(*key(t,[(64,-73,26.5,46),(68.5,-72.5,25.6,36)]))
def tri(fr,p,t,al=1.):
    k=ez(t,T(12,'line'),t_bda)+ez(t,T(12,'down'),t_pr+.5)+ez(t,T(12,'back'),t_back+.25)
    s=[p(*q) for q in TR];o=[s[0]]
    for i in range(3):
        q=cl(k-i)
        if q>0:o.append((s[i][0]+(s[i+1][0]-s[i][0])*q,s[i][1]+(s[i+1][1]-s[i][1])*q))
    if al<.99:
        g=fr.copy();glowline(g,o,AMB,5);fr.paste(Image.blend(fr,g,al))
    else:glowline(fr,o,AMB,5)
    return s
def triscene(t):
    fr,p=atl(t);say(fr,t,ws(11),540,150,INK,al=1-ez(t,67.2,67.6))
    al=1-ez(t,T(14,'official')-.1,T(14,'map')+.7)
    if t>T(12,'line')-.2 and al>.01:
        s=tri(fr,p,t,al)
        k=ez(t,T(13,'Bermuda')-.1,T(13,'Triangle')+.3)*al
        if k>.01:
            m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon(s[:3],fill=int(62*k));fr.paste(AMB,(0,0),m)
            say(fr,t,ws(13,2),H/2-20,64,al=al,width=360)
        for q,a,n,d,an in((s[0],t_mia,'Miami',(-22,30),'rm'),(s[1],t_bda,'Bermuda',(24,-8),'lm'),(s[2],t_pr,'Puerto Rico',(26,34),'lm')):
            z=out(t,a+.05,a+.35)*al
            if z>.02:dot(fr,q,12*z,INK);lab(fr,(q[0]+d[0],q[1]+d[1]),n,40,INK,z,an)
    if t>T(14):say(fr,t,ws(14),900,66,al=1);
    return fr
def compass_s(t):
    fr=dark(ocean(t,NIGHT),.62);u=t-T(15);a=-20+ (900*u*u if u>0 else 0)*.35+14*math.sin(t*9)
    compass(fr,(W/2,500),760,a);say(fr,t,ws(15),975,84);return fr
def radiodie(t):
    k=1-ez(t,T(16,'die'),T(16,'die')+.45);fr=Image.blend(black(),DIAL,k*(.9+.08*math.sin(t*40)))
    wavef(fr,t,800,300,mix((60,60,66),AMB,k),1-k);say(fr,t,ws(16),200,84);return fr
def ship(px,col):
    """small freighter silhouette"""
    k=4;im=Image.new('L',(px*k,int(px*.34)*k));d=ImageDraw.Draw(im);s=px*k/100
    d.polygon([(2*s,22*s),(98*s,20*s),(93*s,31*s),(7*s,31*s)],fill=255);d.rectangle([40*s,14*s,56*s,23*s],fill=255);d.rectangle([44*s,10*s,52*s,15*s],fill=255);d.rectangle([58*s,8*s,62*s,22*s],fill=255)
    for x in(20,78):d.line([(x*s,3*s),(x*s,22*s)],fill=255,width=int(.8*s));d.line([(x*s,7*s),((x+8)*s,20*s)],fill=255,width=int(.4*s));d.line([(x*s,7*s),((x-8)*s,20*s)],fill=255,width=int(.4*s))
    return im.resize((px,int(px*.34)),Image.LANCZOS)
SHIP=ship(560,0)
_sky={}
def horizon(t,top,low,seaA,seaB,y=600):
    """calm sea to the horizon"""
    k=(top,low,seaA,seaB,y)
    if k not in _sky:
        g=Image.linear_gradient('L');im=Image.new('RGB',(W,H));im.paste(Image.composite(Image.new('RGB',(W,y),low),Image.new('RGB',(W,y),top),g.resize((W,y))),(0,0));im.paste(Image.composite(Image.new('RGB',(W,H-y),seaB),Image.new('RGB',(W,H-y),seaA),g.resize((W,H-y))),(0,y));_sky[k]=im
    fr=_sky[k].copy();a=t*26
    m=SEA[0].transform((W,H-y),Image.PERSPECTIVE,_persp(a),Image.BILINEAR).point(lambda v:int(max(0,v-104)*1.6))
    fr.paste(tuple(min(255,int(c*1.5+16)) for c in low),(0,y),m);return fr
def _persp(a):  # floor plane: x'=(ax+by+c)/(gx+hy+1)
    h=.0105;return(3.2,-W/2*0+9.6*0+0,(-W/2)*3.2+2300,0,4.0,900+a%900*0+a*.6%900,0,h,1.) if False else (2.9,12.5,-1500+2400,0,16.,300+(a*.5)%700,0,.0105,1.)
def shipgone(t):
    fr=horizon(t,(9,18,31),(38,58,76),(20,38,54),(5,12,20));a=1-ez(t,T(17,'never')-.1,T(17,'again')+.3);u=t-T(17)
    m=SHIP.point(lambda v:int(v*a));x=int(720+u*22);fr.paste((7,12,19),(x,600-178),m);r=SHIP.transpose(Image.FLIP_TOP_BOTTOM).resize((560,70)).filter(ImageFilter.GaussianBlur(3)).point(lambda v:int(v*.4*a));fr.paste((6,11,18),(x,606),r)
    say(fr,t,ws(17),900,72);return fr
CASES=[('USS Cyclops','1918'),('Flight 19','1945'),('Star Tiger','1948'),('Star Ariel','1949'),('Marine Sulphur Queen','1963')]
def cases(t):
    fr=dark(ocean(t,NIGHT),.7);a0=T(18,'long')
    say(fr,t,ws(18),170,70)
    for i,(n,y) in enumerate(CASES):
        k=out(t,a0+.28*i,a0+.28*i+.4);z=ez(t,T(19)-.1,T(19)+.4);c=mix(INK,AMB,z) if i==0 else mix(INK,(70,80,92),z)
        if k>.02:lab(fr,(520-40*(1-k),350+i*118),n,64,c,k,'lm');lab(fr,(1400,350+i*118),y,56,mix((150,160,170),c,.3),k,'rm','mono')
    return fr
CYP=photo('cyclops.jpg')
def cyc(t):
    a=T(19,'USS');u=t-a;fr=botgrad(pan(CYP,1.06+.012*u,.5+.004*u,.5),1.6)
    lower(fr,t,a+.1,T(19,'left')-.05,'USS Cyclops','Navy cargo ship',a2=T(19,'huge'))
    lower(fr,t,T(19,'left')+.05,T(19,'with')-.05,'Left Barbados','March 1918',a2=T(19,'March'))
    b=T(19,'three')
    if t>b:
        n=int(306*out(t,b,b+.8));k=out(t,b,b+.3);text(fr,(120,720),str(n),F('b',240),AMB,k);text(fr,(120+F('b',240).getlength('306')+34,880),'people on board',F('b',68),INK,out(t,T(19,'people'),T(19,'people')+.35))
    tag(fr,t,a+.5,'Photo: U.S. Navy (NH 55549)');return fr
def nowreck(t):
    fr=dark(ocean(t,NIGHT,8,18),.55);say(fr,t,ws(20),330,104);say(fr,t,ws(21),500,104);say(fr,t,ws(22),700,76,(200,208,214));return fr
def famous(t):
    fr=hook.flying(t-108);u=t-T(23)
    al=1-ez(t,T(24)-.3,T(24))
    fr=dark(fr,.15);a=T(24,'Flight')
    if t<T(24):say(fr,t,ws(23),900,66,al=al)
    if t>a-.1:fr=dark(fr,.45*ez(t,a-.1,a+.4))
    say(fr,t,[('FLIGHT',a),('19',T(24,'Nineteen'))],520,250);return fr
def pilot():
    """officer in a peaked cap, back-lit: a drawn figure, not a likeness"""
    k=2;im=Image.new('L',(900*k,1000*k));d=ImageDraw.Draw(im);p=lambda q:[(x*k,y*k) for x,y in q]
    d.polygon(p([(70,1000),(100,870),(170,795),(300,745),(390,700),(400,600),(520,600),(530,700),(620,745),(740,795),(810,870),(840,1000)]),fill=255)
    d.ellipse([345*k,300*k,565*k,665*k],fill=255);d.ellipse([328*k,440*k,368*k,535*k],fill=255);d.ellipse([542*k,440*k,582*k,535*k],fill=255)
    im=im.filter(ImageFilter.GaussianBlur(16)).point(lambda v:255 if v>127 else 0);d=ImageDraw.Draw(im)
    d.polygon(p([(330,385),(268,300),(290,255),(455,205),(620,255),(642,300),(580,385)]),fill=255);d.rectangle([330*k,370*k,580*k,425*k],fill=255);d.ellipse([325*k,385*k,585*k,470*k],fill=255)
    im=im.filter(ImageFilter.GaussianBlur(6)).point(lambda v:255 if v>127 else 0);m=im.resize((900,1000),Image.LANCZOS)
    o=Image.new('RGBA',(900,1000),(8,13,22,255));o.putalpha(m)
    e=ImageChops.subtract(m,ImageChops.offset(m.filter(ImageFilter.GaussianBlur(4)),-7,4));r=Image.new('RGBA',(900,1000),(236,168,64,0));r.putalpha(e.point(lambda v:int(v*.8)));o.alpha_composite(r)
    g=Image.new('L',(900,1000));q=ImageDraw.Draw(g);q.rectangle([330,372,580,398],fill=70);q.arc([325,385,585,470],10,170,fill=190,width=5);q.ellipse([433,300,477,350],fill=170);q.line([(405,322),(505,322)],fill=150,width=9)
    q.line([(400,735),(455,840),(510,735)],fill=110,width=5);q.line([(455,840),(455,1000)],fill=90,width=4)
    r=Image.new('RGBA',(900,1000),(206,164,100,0));r.putalpha(ImageChops.multiply(g.filter(ImageFilter.GaussianBlur(.8)),m));o.alpha_composite(r);return o
PIL_=pilot()
def taylor(t):
    fr=black();q=Image.new('L',(W//4,H//4));ImageDraw.Draw(q).ellipse([40,20,310,300],fill=120);glow(fr,q,(44,66,88),.9);u=t-T(25)
    im=PIL_;fr.paste(im,(int(170+u*3),110),im)
    a=T(25,'Lieutenant');lab(fr,(1040,300),'Lt. Charles Taylor',84,INK,out(t,a+.1,a+.5),'lm');lab(fr,(1042,378),'Flight leader',42,AMB,out(t,T(25,'leader')+.1,T(25,'leader')+.5),'lm','m')
    for y,b,n,s in((530,T(26,'twentyeight'),'28','years old'),(670,T(26,'around'),'2,500','flying hours'),(810,T(26,'combat'),'Combat','experience in the war')):
        k=out(t,b+.05,b+.4)
        if k>.02:ImageDraw.Draw(fr).line([(1040,y-70),(1040+700*k,y-70)],fill=(48,62,78),width=2);lab(fr,(1040,y),n,80,AMB,k,'lm');lab(fr,(1390,y+6),s,46,INK,k,'lm','m')
    return fr
def crew(t):
    fr=black();a=T(27,'other');b=T(28);k0=ez(t,b-.1,b+.6)
    for i in range(5):
        x=300+330*i;y=380;L=i==2;k=out(t,T(27)+.05*i-.2,T(27)+.05*i+.2);c=AMB if L else mix(INK,(84,96,110),k0)
        im=icon(AVI,220 if L else 180,0);fr.paste(mix((4,7,12),c,k),(int(x-im.width/2),int(y-im.height/2)),im)
        if L:lab(fr,(x,560),'TAYLOR',38,AMB,out(t,T(27),T(27)+.4),'mm','b',4)
        else:lab(fr,(x,540),'IN TRAINING',28,(180,190,200),out(t,T(27,'train'),T(27,'train')+.35)*(1-.6*k0),'mm','b',3)
    for y,w,s in((740,T(28,'moved'),'New to Fort Lauderdale'),(850,T(28,'never'),'Had never led this exercise')):
        lab(fr,(W/2,y),s,66,INK,out(t,w+.05,w+.4))
    return fr
def page(title,sub,seed=3):
    p=paper(1050,1300);d=ImageDraw.Draw(p);d.text((525,110),title,font=SF(54,'Bold'),fill=(40,38,34),anchor='mm');d.text((525,175),sub,font=SF(34,'Italic'),fill=(80,76,70),anchor='mm');d.line([(90,220),(960,220)],fill=(60,56,50),width=3);fill(d,100,270,850,6,44,seed);fill(d,100,900,850,8,44,seed+1);return p
def report():
    p=page('FLIGHT 19','Based on the Navy history of the flight');d=ImageDraw.Draw(p);d.text((100,600),'He reportedly asked for',font=SF(66,'Bold'),fill=(30,28,26));d.text((100,690),'someone else to take it.',font=SF(66,'Bold'),fill=(30,28,26));return p
REP=report();STN=stamp('NOBODY AVAILABLE',RED,110)
def asked(t):
    u=t-T(29);z=1+.012*u;fr=DESK.copy();p=REP.copy();d=ImageDraw.Draw(p)
    a=T(29,'reportedly');cover=1-ez(t,a,a+.25);c2=1-ez(t,T(29,'someone'),T(29,'someone')+.25)
    for c,y in((cover,600),(c2,690)):
        if c>.02:
            s=_pc.crop((90,y-6,960,y+84)).convert('RGBA');s.putalpha(int(255*c));p.alpha_composite(s,(90,y-6))
    k=ez(t,T(29,'else'),T(29,'day'));
    if k>0:d.line([(100,770),(100+680*k,770)],fill=(190,50,40),width=9)
    im=rot(p.resize((int(1050*z),int(1300*z)),Image.BILINEAR),-2.2);lay(fr,im,(W/2,640-u*7));hit(fr,STN,(W/2+60,900),t,T(30)+.12,-8);return fr
_pc=page('FLIGHT 19','x')
SC2=[(65.0,triscene,.5),(T(15)-.05,compass_s,.2),(T(16)-.02,radiodie,.15),(T(17)-.05,shipgone,.3),(T(18)-.05,cases,.35),(T(19,'USS')-.05,cyc,.4),(T(20)-.15,nowreck,.35),(T(23)-.15,famous,.6),(T(25)-.1,taylor,.4),(T(27)-.1,crew,.35),(T(29)-.1,asked,.45)]
