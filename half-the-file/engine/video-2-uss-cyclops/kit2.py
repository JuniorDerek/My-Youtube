# shared drawing kit for parts 2 to 7
from hook2 import *
import hook2 as H2
from tm import T,C,load
import functools
D_=.06
_ph={}
def G(n,box=(0,0,1,1),d='ph',ac=1):
    k=(n,box,d)
    if k not in _ph:
        m=Image.open(f'/tmp/c2/{d}/{n}.jpg').convert('L');w,h=m.size;_ph[k]=ImageOps.autocontrast(m.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h))),ac)
    return _ph[k]
def pic(m,u,d,a,b,sh='b',k=.6,br=1.):
    e_=u/d;p=[a[i]+(b[i]-a[i])*e_ for i in range(3)];g=full(m,*p)
    if br!=1:g=ImageEnhance.Brightness(g).enhance(br)
    return shade(tone(g),sh,k) if sh else tone(g)
RNG=dict(offs=(1,36),offs2=(39,91),pace=(1,140),pace2=(1,109),away=(1,88),rough=(71,212),small=(1,241),horiz=(1,115),destr=(1,77),smoke=(50,216),boat=(45,138),rstreet=(25,122),rwater=(73,182),rship=(1,187),rcoast=(31,192),rcafe=(1,80),torp=(1,113),crowd=(1,216),box=(3,64),box2=(66,132),city=(1,112),line=(1,192))
_br={}
def F_(n,u,d,br=.95,bl=.6,sh='b',k=.55,z=0.,at=0):
    a,b=RNG[n];a+=at;dr=n.rstrip('2') if n in('offs2','box2') else n;i=min(b,a+int(u*24*min(1,(b-a)/(24*d+1))));g=Image.open(f'/tmp/c2/fm/{dr}/{i:03d}.jpg').convert('L')
    if n not in _br:
        q=np.asarray(Image.open(f'/tmp/c2/fm/{dr}/{a:03d}.jpg').convert('L').resize((96,54)));_br[n]=(float(np.percentile(q,1)),float(np.percentile(q,99)))
    lo,hi=_br[n];g=g.point([int(max(0,min(255,(v-lo)*255/max(40,hi-lo)))) for v in range(256)]).filter(ImageFilter.GaussianBlur(bl))
    if z:q=1-z*u/d;g=cam(g,W/2,H/2,W*q)
    im=ImageEnhance.Brightness(tone(g)).enhance(br);return shade(im,sh,k) if sh else im
def seaf(u,a=1,br=.6):return film('sea',a+u*24,br)
def tag(im,s,col=(224,215,196)):
    if sum(col)<450:txt(im,(W-60,H-46),s,F('CaslonI',32),col,1,'rs');return
    m=Image.new('L',(W//4,H//4));ImageDraw.Draw(m).text(((W-60)//4,(H-46)//4),s,font=F('CaslonI',8),fill=255,anchor='rs',stroke_width=2);im.paste((0,0,0),(0,0),m.filter(ImageFilter.GaussianBlur(4)).point(lambda q:min(170,q*2)).resize((W,H),Image.BICUBIC));txt(im,(W-60,H-46),s,F('CaslonI',32),col,1,'rs')
def tagl(im,s,x=134):txt(im,(x,H-46),s,F('CaslonI',32),(190,180,160),1)
def big(im,s,t,v,x=110,y=930,sz=170,col=BONE,sp=5,tr=5,anchor='ls'):
    if v>=t:txt(im,(x,y),s,F('LeagueGothic',sz),col,A(v,t+D_,sp),tr=tr if anchor=='ls' else 0,anchor=anchor)
def small(im,s,t,v,x=114,y=990,sz=46,col=BONE,f='CaslonI',w=400,anchor='ls'):
    if v>=t:txt(im,(x,y),s,F(f,sz,w),col,A(v,t+D_,4),anchor=anchor)
def mid(im,s,t,v,y,sz=300,col=BONE,tr=8):
    if v>=t:ctext(im,y,s,F('LeagueGothic',sz),col,A(v,t+D_,6),tr)
def stamp(im,s,t,v,c,sz=150,an=-7,col=RED):
    if v<t:return
    k=e((v-t-D_)/.14);f=F('LeagueGothic',sz);w=int(f.getlength(s)+8*len(s))+90;m=Image.new('L',(w,int(sz*1.35)));d=ImageDraw.Draw(m);x=45
    for ch in s:d.text((x,sz*1.06),ch,font=f,fill=255,anchor='ls');x+=f.getlength(ch)+8
    d.rectangle([6,6,w-7,m.height-7],outline=255,width=9);r=np.random.default_rng(5).random((m.height//5+1,w//5+1));r=Image.fromarray((np.clip(r*2.6,0,1)*255).astype('u1')).resize(m.size,Image.BICUBIC);m=ImageChops.multiply(m,r)
    z=1.25-.25*k;m=m.resize((int(w*z),int(m.height*z)),Image.BICUBIC).rotate(an,Image.BICUBIC,expand=True).point(lambda q:int(q*.92*k));im.paste(col,(int(c[0]-m.width/2),int(c[1]-m.height/2)),m)
# typed page: lines=[(row,text,start time,seconds)]
_pg={}
def page(v,lines,cx=1130,cy=600,w=2130,rot=-3.2,sz=92,adv=62,row=150,marks=(),strikes=()):
    if 'p' not in _pg:
        p=Image.new('RGB',(2500,1900),PAPER);r=np.random.default_rng(1);n=Image.fromarray((r.standard_normal((118,156))*9+128).clip(0,255).astype('u1')).resize(p.size,Image.BICUBIC);_pg['p']=ImageChops.overlay(p,Image.merge('RGB',[n]*3))
    p=_pg['p'].copy();d=ImageDraw.Draw(p);f=F('Courier',sz);r=np.random.default_rng(8)
    for ro,s,t,du in lines:
        for c,ch in enumerate(s):
            q=int(r.integers(0,34));dx,dy=r.normal(0,1),r.normal(0,2.2)
            if v>=t+du*c/max(1,len(s)):d.text((190+c*adv+dx,240+ro*row+dy),ch,font=f,fill=(36+q,31+q,29+q))
    for t,x0,x1,ro,du in marks:
        z=e((v-t-D_)/du)
        if z>0:d.line([(190+x0*adv-4,240+ro*row+104),(190+(x0+(x1-x0)*z)*adv,240+ro*row+100)],fill=RED,width=11)
    for t,x0,x1,ro,du in strikes:
        z=e((v-t-D_)/du)
        if z>0:d.line([(190+x0*adv-14,240+ro*row+66),(190+(x0+(x1-x0)*z)*adv+10,240+ro*row+46)],fill=RED,width=13)
    return cam(p.rotate(rot,Image.BICUBIC,fillcolor=PAPER),cx,cy,w)
# wide Atlantic chart
def chart2():
    f='/tmp/c2/a/chart2.png'
    if not os.path.exists(f):
        o=(H2.MW,H2.MH,H2.LO0,H2.LA1,H2.S_);H2.MW,H2.MH,H2.LO0,H2.LA1,H2.S_=6600,4700,-128,54.,44.;g=Image.open
        c=H2.__dict__['chart'];src='/tmp/c2/a/chart.png';os.rename(src,src+'.k');
        try:c();os.rename(src,f)
        finally:os.rename(src+'.k',src);H2.MW,H2.MH,H2.LO0,H2.LA1,H2.S_=o
    return Image.open(f).convert('RGB')
_c2=[]
def map2(lo,la,w):
    if not _c2:_c2.append(chart2())
    xy2=lambda a,b:((a+128)*44.,(mer(54.)-mer(b))*44.);cx,cy=xy2(lo,la);h=w*H/W;return cam(_c2[0],cx,cy,w),lambda a,b:((xy2(a,b)[0]-cx+w/2)*W/w,(xy2(a,b)[1]-cy+h/2)*H/h)
def curve(P,n=200):
    p=np.array(P,float);o=[]
    for z in np.linspace(0,len(p)-1,n):
        i=min(int(z),len(p)-2);f=z-i;a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,len(p)-1)];o.append(tuple(.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)))
    return o
def part(pts,k):return pts[:max(2,int(len(pts)*max(0,min(1,k))))]
def lab(im,p,s,t,v,side='r',sz=50,col=INK,dotc=RED,r=12):
    dot(im,p,r,dotc,A(v,t));txt(im,(p[0]+(28 if side=='r' else -28),p[1]+16),s,F('Caslon',sz,700),col,A(v,t+D_),'ls' if side=='r' else 'rs')
SOUTH=curve([(-76.1,36.9),(-70,30),(-55,14),(-38,0),(-33.5,-8),(-37.5,-18),(-41.5,-23.4),(-43.1,-23)])
NORTH=curve([(-43.1,-23),(-41.5,-23.4),(-37.5,-18),(-33.5,-8),(-38,0),(-50,8),(-59.55,13.1)])
DIRECT=curve([(-43.1,-23),(-41.5,-23.4),(-37.5,-18),(-33.5,-8),(-38,0),(-55,14),(-70,30),(-75.6,36.9),(-76.5,39.2)])
TRI=[(-80.2,25.8),(-64.8,32.3),(-66.1,18.45)]
def tri(im,p,k,a=1.,w=8):
    q=[p(*z) for z in TRI];m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
    for i in range(3):
        z=max(0,min(1,k*3-i));A_,B_=q[i],q[(i+1)%3]
        if z>0:d.line([A_,(A_[0]+(B_[0]-A_[0])*z,A_[1]+(B_[1]-A_[1])*z)],fill=int(255*a),width=w)
    im.paste(RED,(0,0),m)
def ring(im,c,rx,ry,k,w=11):
    m=Image.new('L',(W,H));q=[]
    for i in range(int(150*max(0,min(1,k)))):
        t=-2.2+i/150*6.9;g=1+.035*math.sin(t*1.7+1)+.012*i/150;q.append((c[0]+rx*g*math.cos(t),c[1]+ry*g*math.sin(t)))
    if len(q)>2:ImageDraw.Draw(m).line(q,fill=235,width=w,joint='curve')
    im.paste(RED,(0,0),m)
_ore=[]
def orep(k):
    # the plan with ore in the holds, k = 0..1
    if k<=0:return PLAN
    o=PLAN.copy();l=Image.new('L',o.size);d=ImageDraw.Draw(l);r=np.random.default_rng(3);X=[1462,1745,2036,2322,2612,2893]
    for a,b in zip(X,X[1:]):
        y1=698-int(112*k);top=[(x,y1+int(r.integers(-7,8))) for x in range(a+22,b-20,16)];d.polygon([(a+22,698)]+top+[(b-22,698)],fill=235)
    o.paste((58,44,38),(0,0),l);return o
def ship2(amp,w,cx,cy,ore=0,brk=0,sea_=None):
    """side plan, bent by amp, optionally broken in the middle by brk (0..1)"""
    canvas=Image.new('RGB',(3890,2700),PC);canvas.paste(orep(ore),(0,960),PA);h=w*H/W;x0,y0=cx-w/2,cy-h/2;n=48
    f=lambda x:amp*(1-((x-1960)/1800)**2*1.9)
    if not brk:
        M=[]
        for i in range(n):
            a,b=i*W//n,(i+1)*W//n;xa,xb=x0+a*w/W,x0+b*w/W;ya,yb=f(xa),f(xb);M.append(((a,0,b,H),(xa,960+y0-ya,xa,960+y0+h-ya,xb,960+y0+h-yb,xb,960+y0-yb)))
        im=canvas.transform((W,H),Image.MESH,M,Image.BICUBIC)
    else:
        im=Image.new('RGB',(W,H),PC);cxp=(2036-x0)*W/w;r=np.random.default_rng(6);J=[(2036+int(r.integers(-26,26)),y) for y in range(960,1760,38)]
        for side in(0,1):
            m=Image.new('L',canvas.size);d=ImageDraw.Draw(m);d.polygon(([(0,900)]+[(J[0][0],900)]+J+[(J[-1][0],1800),(0,1800)]) if side==0 else ([(3890,900),(J[0][0],900)]+J+[(J[-1][0],1800),(3890,1800)]),fill=255)
            ang=(-1 if side==0 else 1)*-7.5*brk;s=W/w;pv=(2036,1690);dx=(-46 if side==0 else 46)*brk;dy=120*brk
            q=math.radians(ang);co,si=math.cos(q),math.sin(q);tx,ty=(pv[0]+dx-x0)*s,(pv[1]-960+dy-y0)*s
            k=1/s;aff=(co*k,si*k,pv[0]-(co*tx+si*ty)*k,-si*k,co*k,pv[1]-(-si*tx+co*ty)*k)
            im.paste(canvas.transform((W,H),Image.AFFINE,aff,Image.BICUBIC),(0,0),m.transform((W,H),Image.AFFINE,aff,Image.BICUBIC))
    im=ImageChops.multiply(im,Image.new('RGB',(W,H),(236,222,196)));im=ImageEnhance.Contrast(im).enhance(1.25);return im,lambda x,y:((x-x0)*W/w,(y+f(x)-y0)*H/h)
def waves(im,v,y=830,a=1.,s=46,sp=2.25):
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m);L=[(x,y-s*math.sin(v*sp)*math.cos((x-960)/960*2.4)+7*math.sin(x/61+v*2.2)) for x in range(-10,W+20,10)]
    for k in range(5):d.line([(x,q+k*(22+6*k)) for x,q in L],fill=int(a*(210-38*k)),width=5-k//2,joint='curve')
    im.paste((44,66,78),(0,0),m)
def paperbg(v,cx=1130,cy=600,w=2130):return page(v,[],cx,cy,w,0)
def inkdraw(im,fn,col=INK):
    m=Image.new('L',(W,H));fn(ImageDraw.Draw(m));im.paste(col,(0,0),m)
def pick(S,v):
    """S = [(start, function(v, seconds since start, length))]"""
    for i,(t,f) in enumerate(S):
        if i+1==len(S) or v<S[i+1][0]:
            nx=S[i+1][0] if i+1<len(S) else t+12;return f(v,max(0,v-t),nx-t)
def render(n,scene,length,argv):
    # argv: 's' stills, or 'r k m' chunk k of m
    O=.6
    if argv[1]=='s':
        from multiprocessing import Pool
        os.makedirs(f'/tmp/c2/st{n}',exist_ok=True)
        S=scene.shots;q=[]
        for i,(t,f) in enumerate(S):
            nx=S[i+1][0] if i+1<len(S) else length;q.append(nx-.12)
            if nx-max(t,0)>4.5:q.append(max(t,0)+(nx-max(t,0))*.55)
        q=sorted(q)
        global _st
        def _st(a):finish(scene(a[1]),int(a[1]*24)).resize((480,270),Image.LANCZOS).save(f'/tmp/c2/st{n}/{a[0]:02d}.png')
        import multiprocessing as mp
        with mp.get_context('fork').Pool(4) as p:p.map(_st,list(enumerate(q)))
        o=Image.new('RGB',(1920,270*((len(q)+3)//4)))
        for i in range(len(q)):
            m=Image.open(f'/tmp/c2/st{n}/{i:02d}.png');ImageDraw.Draw(m).text((4,4),f'{q[i]:.1f}',fill=(255,255,0));o.paste(m,(i%4*480,i//4*270))
        o.save(f'/tmp/c2/st{n}.png');print(len(q),'stills')
    else:
        k,m=int(argv[2]),int(argv[3]);N=round((length+O)*24);a,b=N*k//m,N*(k+1)//m
        p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-threads','1',f'/tmp/c2/seg/{n}_{k:02d}.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(finish(scene(i/24-O),i).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename(f'/tmp/c2/seg/{n}_{k:02d}.tmp.mp4',f'/tmp/c2/seg/{n}_{k:02d}.mp4')
import functools
def other(g,ns,s='Film of another ship, 1919'):
    for q in ns.split():
        def mk(f):
            @functools.wraps(f)
            def w(v,u,d):im=f(v,u,d);tag(im,s);return im
            return w
        g[q]=mk(g[q])
