# Part 1 of the Cyclops video. Times are seconds in the Part 1 recording; the film starts OFF earlier.
import sys,json,math,subprocess,os
from look import *
OFF=.5;END=74.;PAPER=(214,204,178);INK=(40,33,28)
def ph(n,box,ac=1):
    m=Image.open(f'/tmp/c2/ph/{n}.jpg').convert('L');w,h=m.size;return ImageOps.autocontrast(m.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h))),ac)
P={'stern':ph('i01063',(0,.06,1,.93)),'bow':ph('h55549',(.0,0,1,.92)),'crew':ph('h44371',(0,.06,1,.98)),'mer':ph('h92095',(.02,.0,.98,.92)),'cra':CR,'oct':ImageOps.autocontrast(Image.open('/tmp/c2/oct/o.jpg').convert('L'),2)}
def full(m,cx,cy,k):  # k = share of the photo width in frame
    w=m.width*k;h=w*H/W;cx=min(max(cx*m.width,w/2),m.width-w/2);cy=min(max(cy*m.height,h/2),m.height-h/2);return cam(m,cx,cy,w)
def film(d,n,br=1.,blur=1.6):
    n=max(1,int(n));g=Image.open(f'/tmp/c2/fm/{d}/{n:03d}.jpg').convert('L').filter(ImageFilter.GaussianBlur(blur));g=ImageOps.autocontrast(g,1);return tone(ImageEnhance.Brightness(g).enhance(br))
def black():return Image.new('RGB',(W,H),(13,12,11))
def card(im,m,cx,cy,w,an,bord=30):
    h=int(w*m.height/m.width);p=tone(m,(16,14,12),(120,108,92),(236,226,204)).resize((int(w),h),Image.LANCZOS);c=Image.new('RGB',(int(w)+2*bord,h+2*bord),(222,212,190));c.paste(p,(bord,bord))
    a=Image.new('L',c.size,255).rotate(an,Image.BICUBIC,expand=True);c=c.rotate(an,Image.BICUBIC,expand=True);x,y=int(cx-c.width/2),int(cy-c.height/2);s=Image.new('L',(W//4,H//4));s.paste(a.resize((a.width//4,a.height//4)),((x+16)//4,(y+24)//4))
    im.paste((2,2,2),(0,0),s.filter(ImageFilter.GaussianBlur(5)).point(lambda v:int(v*.8)).resize((W,H),Image.BICUBIC));im.paste(c,(x,y),a)
def ctext(im,y,s,f,col=BONE,a=1.,tr=0):
    w=sum(f.getlength(c)+tr for c in s)-tr if tr else f.getlength(s);txt(im,((W-w)/2,y),s,f,col,a,tr=tr)
# chart
MW,MH=5460,3900;LO0,LA0,LA1=-104,5.,48.;S_=78.
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
def xy(lo,la):return((lo-LO0)*S_,(mer(LA1)-mer(la))*S_)
def chart():
    f='/tmp/c2/a/chart.png'
    if not os.path.exists(f):
        m=Image.new('L',(MW,MH));d=ImageDraw.Draw(m)
        for g in('ne_10m_land','ne_10m_minor_islands'):
            for q in json.load(open(f'/tmp/v/data/{g}.geojson'))['features']:
                G=q['geometry'];
                for pol in(G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]):
                    r=[xy(a,max(-70,min(80,b))) for a,b,*_ in pol[0]]
                    if max(p[0] for p in r)<0 or min(p[0] for p in r)>MW or max(p[1] for p in r)<0 or min(p[1] for p in r)>MH:continue
                    d.polygon(r,fill=255)
        im=Image.new('RGB',(MW,MH),PAPER);n=np.random.default_rng(4).standard_normal((MH//24,MW//24))*8+128;n=Image.fromarray(n.clip(0,255).astype('u1')).resize((MW,MH),Image.BICUBIC);im=ImageChops.overlay(im,Image.merge('RGB',[n]*3))
        for r,al in((22,26),(12,40),(5,70)):  # engraved shoreline tint
            b=m.filter(ImageFilter.GaussianBlur(r)).point(lambda v:min(255,v*2));b=ImageChops.subtract(b,m).point(lambda v:v*al//255);im.paste((70,86,92),(0,0),b)
        im.paste((178,160,126),(0,0),m);h=Image.new('L',(MW,MH));hd=ImageDraw.Draw(h)
        for k in range(-MH,MW,9):hd.line([(k,0),(k+MH,MH)],fill=46,width=1)
        im.paste(INK,(0,0),ImageChops.multiply(h,m));e_=ImageChops.subtract(m.filter(ImageFilter.MaxFilter(5)),m);im.paste(INK,(0,0),e_.point(lambda v:v*200//255));d=ImageDraw.Draw(im)
        for lo in range(-85,-48,5):x,_=xy(lo,10);d.line([(x,0),(x,MH)],fill=(170,158,132),width=2)
        for la in range(10,45,5):_,y=xy(-60,la);d.line([(0,y),(MW,y)],fill=(170,158,132),width=2)
        im.save(f)
    return Image.open(f).convert('RGB')
CH=None
def mapv(lo,la,w):
    global CH
    CH=CH or chart();cx,cy=xy(lo,la);im=cam(CH,cx,cy,w);h=w*H/W;return im,lambda a,b:((xy(a,b)[0]-cx+w/2)*W/w,(xy(a,b)[1]-cy+h/2)*H/h)
R0=[(-59.62,13.1),(-60.6,15.6),(-63.3,20),(-67.6,26),(-72.2,32),(-75.1,35.9),(-75.8,37),(-76.25,38),(-76.5,39.25)]
def route():
    p=np.array(R0);t=np.arange(len(p));u=np.linspace(0,len(p)-1,240);o=[]
    for v in u:
        i=min(int(v),len(p)-2);f=v-i;a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,len(p)-1)];o.append(.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    return o
RT=route()
def dash(im,pts,col,w=6,a=1.,on=16,off=12):
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m);s=0
    for p,q in zip(pts,pts[1:]):
        L=math.dist(p,q);n=max(1,int(L/3))
        for k in range(n):
            if (s+L*k/n)%(on+off)<on:x,y=p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n;d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=int(255*a))
        s+=L
    im.paste(col,(0,0),m)
def dot(im,p,r,col,a=1.):
    m=Image.new('L',(W,H));ImageDraw.Draw(m).ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=int(255*a));im.paste(col,(0,0),m)
def hull(amp,w,cx,cy,circ=0):
    canvas=Image.new('RGB',(3890,2300),PC);canvas.paste(PLAN,(0,760),PA);h=w*H/W;x0,y0=cx-w/2,cy-h/2;M=[];n=48;f=lambda x:amp*(1-((x-1960)/1800)**2*1.9)
    for i in range(n):
        a,b=i*W//n,(i+1)*W//n;xa,xb=x0+a*w/W,x0+b*w/W;ya,yb=f(xa),f(xb);M.append(((a,0,b,H),(xa,760+y0-ya,xa,760+y0+h-ya,xb,760+y0+h-yb,xb,760+y0-yb)))
    im=canvas.transform((W,H),Image.MESH,M,Image.BICUBIC);im=ImageChops.multiply(im,Image.new('RGB',(W,H),(236,222,196)));im=ImageEnhance.Contrast(im).enhance(1.25)
    return im,lambda x,y:((x-x0)*W/w,(y+f(x)-y0)*H/h)
A=lambda v,t0,sp=3.:e((v-t0)*sp)
def swell(v):return e((v-6.75)/.7)*math.sin((v-6.75)*2.25)
def scene(v):
    if v<2.05:
        im=film('sea',1+(v+OFF)*24,.62)
        ctext(im,650,'1918',F('LeagueGothic',330),a=A(v,1.12,4),tr=14);return im
    if v<5.88:
        u=v-2.05;return shade(tone(full(P['stern'],.60-.035*u,.52,.74-.045*u)),'b',.5)
    if v<12.2:
        u=v-5.88;im,p=hull(64*swell(v),3650-70*u,1960,440);y=[(x,p(x,700)[1]) for x in range(0)]
        # the wave that lifts and drops her
        m=Image.new('L',(W,H));d=ImageDraw.Draw(m);a=e((v-6.75)/.7);L=[(x,830-46*swell(v)*math.cos((x-960)/960*2.4)+7*math.sin(x/61+v*2.2)) for x in range(-10,W+20,10)]
        for k in range(5):d.line([(x,yy_+k*(22+6*k)) for x,yy_ in L],fill=int(a*(210-38*k)),width=5-k//2,joint='curve')
        im.paste((44,66,78),(0,0),m);return im
    if v<16.05:
        u=v-12.2;return shade(tone(full(P['bow'],.50,.52,.66-.055*u)),'b',.55)
    if v<19.85:
        im=black();f=F('CaslonI',128)
        txt(im,(300,430),'\u201cSon,',f,a=A(v,16.2,4));txt(im,(300,600),'she\u2019ll last',f,a=A(v,17.78,4));txt(im,(300,770),'as long as we do.\u201d',f,a=A(v,18.45,4));return im
    if v<21.35:
        im=black()
        if v>19.98:ctext(im,640,'HE WAS RIGHT.',F('LeagueGothic',300),tr=10)
        return im
    if v<24.95:
        u=v-21.35;im,p=mapv(-61.5+.25*u,15.2+.2*u,1450-55*u);b=p(-59.55,13.17);dot(im,b,13,RED,A(v,22.6))
        if v>22.6:n=int(46*e((v-22.75)/2.6));dash(im,[p(*q) for q in RT[:max(2,n)]],RED,7)
        txt(im,(b[0]+44,b[1]+38),'BARBADOS',F('LeagueGothic',110),INK,A(v,23.75));return im
    if v<27.45:
        u=v-24.95;im=Image.new('RGB',(W,H),(17,15,13));card(im,P['cra'],420-6*u,540,470,2.4-.2*u);card(im,P['mer'],1500+6*u,540,440,-2.2+.2*u)
        ctext(im,600,'306',F('LeagueGothic',330),a=A(v,25.45,4));ctext(im,690,'people on board',F('CaslonI',56),a=A(v,26.1,4));return im
    if v<30.0:
        u=v-27.45;w=3790-30*u;im=tone(cam(SHIP,1900,1030,w));shade(im,'b',.8);k=e((v-28.45)/.8);x=lambda q:(q-1900+w/2)*W/w;y=800;a,b=x(205),x(205+2230*k)
        m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
        if k>.01:
            d.rectangle([a,y,b,y+64],outline=255,width=4);n=12
            for i in range(1,n):
                xx_=x(205+2230*i/n)
                if xx_<b:d.line([(xx_,y),(xx_,y+64)],fill=170,width=2)
            d.line([(x(205),y-92),(x(205),y-12)],fill=int(200*k),width=3);d.line([(x(3552),y-92),(x(3552),y-12)],fill=int(200*k),width=3);d.line([(x(205),y-52),(x(3552),y-52)],fill=int(200*k),width=3)
        im.paste(BONE,(0,0),m);txt(im,(x(205),y+140),'A football field',F('CaslonI',54),a=A(v,28.75));return im
    if v<35.05:
        u=v-30.;im,p=mapv(-66.5,27.3,4900-40*u);b=p(*R0[0]);g=p(*R0[-1]);gone=e((v-33.5)/.9);k=e((v-30.45)/1.7);N=max(2,int(240*k));dash(im,[p(*q) for q in RT[:N]],RED,6,1-gone)
        dot(im,b,12,RED);dot(im,g,12,INK,A(v,31.0));txt(im,(b[0]+26,b[1]+14),'Barbados',F('Caslon',46,700),INK)
        txt(im,(g[0]-28,g[1]+14),'Baltimore',F('Caslon',46,700),INK,A(v,31.0),'rs');txt(im,(1240,560),'NINE DAYS',F('LeagueGothic',170),INK,A(v,31.68,4)*(1-gone),tr=4)
        if v>33.45:
            r=30+16*(v-33.45);m=Image.new('L',(W,H));ImageDraw.Draw(m).ellipse([g[0]-r,g[1]-r,g[0]+r,g[1]+r],outline=int(255*max(0,1-(v-33.45)/1.5)),width=4);im.paste(INK,(0,0),m)
        return im
    if v<39.3:
        im=film('sea',250+(v-35.05)*24,.5);f=F('LeagueGothic',190)
        for s,t0,y in(('NO CALL FOR HELP',35.3,420),('NO LIFEBOAT',36.95,620),('NO BODY',38.35,820)):
            if v>=t0:txt(im,(200,y),s,f,a=min(1,(v-t0)*12+.3),tr=5)
        return im
    if v<42.85:
        u=v-39.3
        if v<40.75:return shade(film('pan',1+u*24,.95,.3),'b',.35)
        im=film('sea',420+(v-40.75)*24,.62);return Image.blend(im,black(),e((v-41.7)/1.0)*.85)
    if v<47.85:
        u=v-42.85;z=e((v-45.0)/1.7);im,p=mapv(-60.6-6.4*z,14.6+12.7*z,1300+3600*z);b=p(-59.55,13.17);g=p(-77.04,38.9);dot(im,b,14-3*z,RED)
        txt(im,(b[0]+34,b[1]+16),'Barbados',F('Caslon',50,700),INK,A(v,44.4))
        k=e((v-45.25)/1.2)
        if k>.02:
            pts=[p(-59.55+(-77.04+59.55)*q-2.8*math.sin(math.pi*q)*-1,13.17+(38.9-13.17)*q) for q in np.linspace(0,k,60)];dash(im,pts,RED,5,on=5,off=9)
        dot(im,g,12,INK,A(v,45.5));txt(im,(g[0]-28,g[1]+14),'Washington',F('Caslon',50,700),INK,A(v,45.45),'rs');return im
    if v<54.2:return tele(v)
    if v<56.4:
        u=v-54.2;im=shade(tone(full(P['crew'],.52,.42,.98-.05*u)),'b',.9)
        txt(im,(110,930),'THE GERMANS?',F('LeagueGothic',170),a=A(v,55.35,5),tr=5);return im
    if v<57.5:
        im=film('men',1+(v-56.4)*24,1.05,1.2);shade(im,'b',.9);txt(im,(110,930),'A MUTINY?',F('LeagueGothic',170),a=A(v,56.62,6),tr=5);return im
    if v<59.3:
        u=v-57.5;im,p=mapv(-68.6,25.6,2850-60*u);T=[p(-80.2,25.8),p(-64.8,32.3),p(-66.1,18.45)];k=e((v-57.75)/1.1)*3;m=Image.new('L',(W,H));d=ImageDraw.Draw(m);ImageDraw.Draw(m)
        for i in range(3):
            q=max(0,min(1,k-i));a,b=T[i],T[(i+1)%3]
            if q>0:d.line([a,(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q)],fill=255,width=8)
        im.paste(RED,(0,0),m);txt(im,(1230,560),'THE TRIANGLE?',F('LeagueGothic',130),INK,A(v,58.1,5),tr=5);return im
    if v<61.75:
        u=v-59.3;im=Image.new('RGB',(W,H),(17,15,13));card(im,P['oct'].crop((0,0,225,325)),1380,540+8*u,610+14*u,2.5-.3*u);txt(im,(130,560),'A GIANT',F('LeagueGothic',190),a=A(v,59.62,5),tr=5);txt(im,(130,750),'OCTOPUS?',F('LeagueGothic',190),a=A(v,60.2,5),tr=5);return im
    if v<66.1:
        u=v-61.75;im=tone(cam(SHIP,1900+20*u,1010,3300-130*u));return Image.blend(im,film('sea',470+u*24,.6),e((v-64.45)/1.1))
    if v<69.75:
        im,p=hull(26*math.sin((v-66.1)*1.6),3300-90*(v-66.1),1960,440);k=e((v-66.75)/1.0);c=p(2180,560);m=Image.new('L',(W,H));d=ImageDraw.Draw(m);q=[]
        for i in range(int(150*k)):
            t=-2.2+i/150*6.9;g=1+.035*math.sin(t*1.7+1)+.012*i/150;q.append((c[0]+470*g*math.cos(t),c[1]+235*g*math.sin(t)))
        if len(q)>2:d.line(q,fill=235,width=11,joint='curve')
        im.paste(RED,(0,0),m);return im
    im=film('sea',90+(v-69.75)*24,.6);ctext(im,H//2+155,'CYCLOPS',F('LeagueGothic',430),a=A(v,70.0,3));im=Image.blend(im,Image.new('RGB',(W,H)),e((v-72.7)/.8));return im
TL=[]
def paper():
    L=[(0,'MANY GERMANIC NAMES APPEAR'),(2,'I FEAR FATE WORSE THAN SINKING')];p=Image.new('RGB',(2300,1500),PAPER);r=np.random.default_rng(1);n=Image.fromarray((r.standard_normal((94,144))*9+128).clip(0,255).astype('u1')).resize(p.size,Image.BICUBIC);p=ImageChops.overlay(p,Image.merge('RGB',[n]*3));f=F('Courier',92);bl=p.copy();o=[]
    for k,s in L:
        for c,ch in enumerate(s):q=int(r.integers(0,34));o.append((k,c,ch,(190+c*62+r.normal(0,1),240+k*150+r.normal(0,2.2)),(36+q,31+q,29+q)))
    return p,o,f
def tele(v):
    if not TL:TL.extend(paper())
    p,o,f=TL;p=p.copy();d=ImageDraw.Draw(p)
    for k,s in enumerate(('XXXXXXXX XX XXX XXXXXXXX','XXXXX XXXX XXXXXXXX XXXX','XXXXXXX XXXXXX')):pass
    # letters of the quote are struck as the words are spoken: I fear fate / worse than sinking
    for k,c,ch,at,col in o:
        if k==0:continue
        t0=51.22+c*(.85/11) if c<11 else 52.56+(c-11)*(1.15/19)
        if v>=t0:d.text(at,ch,font=f,fill=col)
    z=e((v-53.72)/.35)
    if z>0:d.line([(186,644),(186+int(1870*z),638)],fill=RED,width=11)
    u=v-47.85;p=p.rotate(-3.2+.2*u,Image.BICUBIC,fillcolor=PAPER);im=cam(p,1130,560,2130-24*u)
    txt(im,(W-70,H-50),'Recreation of the consul\u2019s message, 1918',F('CaslonI',28),(70,58,46),1,'rs');return im
def fr(i):return finish(scene(i/24-OFF),i)
def chunk(k):
    n=int((END+OFF-.5)*24);a,b=n*k//4,n*(k+1)//4
    p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-threads','1',f'/tmp/c2/hk{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(fr(i).tobytes())
    p.stdin.close();p.wait()
def still(a):fr(int((a[1]+OFF)*24)).resize((640,360),Image.LANCZOS).save(f'/tmp/c2/hs/{a[0]:02d}.png')
if __name__=='__main__':
    if sys.argv[1]=='s':
        os.makedirs('/tmp/c2/hs',exist_ok=True);chart();T=[1.8,3.5,6.5,7.5,10.2,14,19.5,20.5,24.6,27,29.8,32.8,34.8,39,40.2,42.2,47.4,52,54,56,57.2,59.1,61.3,64,65.3,68.5,71.5]
        with Pool(4) as p:p.map(still,list(enumerate(T)))
        o=Image.new('RGB',(1920,360*9))
        for i in range(len(T)):o.paste(Image.open(f'/tmp/c2/hs/{i:02d}.png'),(i%3*640,i//3*360))
        o.crop((0,0,1920,1800)).save('/tmp/c2/h1.png');o.crop((0,1800,1920,3240)).save('/tmp/c2/h2.png')
    else:chunk(int(sys.argv[1]))
