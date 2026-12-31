"""Shared toolkit for parts 2 to 7: word-time lookup, maps, dials, paper, text locked to the voice."""
import json,re
import hook
from hook import *
VOD='/mnt/project-files/mystery/video-1-flight-19/voiceover/'
TOTAL=620.7  # the voice ends at 612.67; the rest is room for the end screen
_w=wave.open(SRC);_a=np.frombuffer(_w.readframes(_w.getnframes()),'i2').reshape(-1,_w.getnchannels())[:,0].astype('f4')/32768
_h=SR//120;ENV2=np.sqrt(np.add.reduceat(_a**2,np.arange(0,len(_a),_h))/_h);del _a
def env(t):
    i=int(t*120);return float(ENV2[max(0,i-1):i+2].mean()) if 0<=i<len(ENV2)-2 else 0.
hook.env=env
# ---------- spoken words: WT[sentence]=[(display word, clean word, time)]
WT={int(k):v for k,v in json.load(open(os.environ.get('WORDS','/tmp/v/src/words.json'))).items()}
def T(i,w=None,n=1):
    """time sentence i says its n-th word w (or starts)"""
    if w is None:return WT[i][0][2]
    c=0
    for d,k,x in WT[i]:
        if k==w.lower():
            c+=1
            if c==n:return x
    raise KeyError((i,w,n))
def ws(i,a=0,b=None):return [(d,x) for d,k,x in WT[i][a:b]]
def wrap(items,f,width):
    L=[[]];x=0;sp=f.getlength(' ')
    for d,a in items:
        l=f.getlength(d)
        if L[-1] and x+l>width:L.append([]);x=0
        L[-1].append((d,a));x+=l+sp
    return L
def say(fr,t,items,y,size=92,col=INK,width=1500,al=1.,hot=(),hotcol=AMB,x=None,font='b',lead=1.28,off=.06,shadow=True):
    """words appear one by one as they are spoken; centred block around y"""
    f=F(font,size);L=wrap(items,f,width);lh=size*lead;y0=y-(len(L)-1)*lh/2
    for j,l in enumerate(L):
        w=f.getlength(' '.join(d for d,_ in l));X=W/2-w/2 if x is None else x
        for d,a in l:
            q=out(t,a+off,a+off+.18)*al
            if q>.02:text(fr,(X,y0+j*lh),d,f,hotcol if re.sub(r'\W','',d.lower()) in hot else col,q,'lm',0,shadow)
            X+=f.getlength(d+' ')
def lab(fr,p,s,size=36,col=INK,al=1.,anchor='mm',font='b',track=0):text(fr,p,s,F(font,size),col,al,anchor,track)
def dark(fr,k,c=(4,7,12)):return Image.blend(fr,Image.new('RGB',(W,H),c),k) if k>.003 else fr
def botgrad(fr,k=1.5):
    g=Image.linear_gradient('L').resize((W,H)).point(lambda v:int(min(255,max(0,v-120)*k)));fr.paste((3,7,12),(0,0),g);return fr
def fade(t,a,b,d=.35):return out(t,a,a+d)*(1-ez(t,b-d,b))
def key(t,ks):
    """smooth interpolation through [(time,v1,v2..)]"""
    if t<=ks[0][0]:return ks[0][1:]
    for p,q in zip(ks,ks[1:]):
        if t<q[0]:
            u=ez(t,p[0],q[0]);return tuple(a+(b-a)*u for a,b in zip(p[1:],q[1:]))
    return ks[-1][1:]
# ---------- maps
def geo():
    for f in('ne_10m_land','ne_10m_minor_islands'):
        for g in json.load(open(f'/tmp/v/data/{f}.geojson'))['features']:
            g=g['geometry']
            for poly in([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):yield np.array(poly[0])[:,:2]
GEO=list(geo())
class Map:
    def __init__(s,lo0,lo1,la0,la1,px,step,aa=2):
        s.lo0,s.la1,s.px=lo0,la1,px;s.ky=px/math.cos(math.radians((la0+la1)/2));w,h=int((lo1-lo0)*px),int((la1-la0)*s.ky);s.size=(w,h)
        m=Image.new('L',(w*aa,h*aa));d=ImageDraw.Draw(m);o=Image.new('L',(w*aa,h*aa));e=ImageDraw.Draw(o)
        for a in GEO:
            if a[:,0].max()<lo0 or a[:,0].min()>lo1 or a[:,1].max()<la0 or a[:,1].min()>la1:continue
            q=np.c_[(a[:,0]-lo0)*px*aa,(la1-a[:,1])*s.ky*aa]
            if len(q)>4000 and px<120:q=q[::3]
            p=[tuple(v) for v in np.clip(q,-20000,30000)]
            if len(p)>2:d.polygon(p,fill=255);e.line(p+[p[0]],fill=255,width=aa*2)
        m=m.resize((w,h),Image.LANCZOS);o=o.resize((w,h),Image.LANCZOS);fr=Image.new('RGB',(w,h),(9,17,29));g=ImageDraw.Draw(fr)
        for lo in range(math.ceil(lo0/step)*step,int(lo1)+1,step):x=(lo-lo0)*px;g.line([(x,0),(x,h)],fill=(17,29,45),width=2)
        for la in range(math.ceil(la0/step)*step,int(la1)+1,step):y=(la1-la)*s.ky;g.line([(0,y),(w,y)],fill=(17,29,45),width=2)
        gl=m.resize((w//8,h//8)).filter(ImageFilter.GaussianBlur(9)).resize((w,h),Image.BICUBIC);fr.paste((26,52,74),(0,0),gl.point(lambda v:int(v*.6)))
        fr.paste((44,62,80),(0,0),m);fr.paste((104,126,144),(0,0),o);s.im=fr;s.land=m
    def view(s,cx,cy,wd):
        z=W/(wd*s.px);X,Y=(cx-s.lo0)*s.px,(s.la1-cy)*s.ky
        s.aff=(1/z,0,X-W/2/z,0,1/z,Y-H/2/z);s.z=z
        p=lambda lo,la:(((lo-s.lo0)*s.px-X)*z+W/2,((s.la1-la)*s.ky-Y)*z+H/2)
        src=s.im if z>.55 else s.half();a=s.aff if z>.55 else tuple(v/2 for v in s.aff)
        return src.transform((W,H),Image.AFFINE,a,Image.BICUBIC),p
    def half(s):
        if not hasattr(s,'_h'):s._h=s.im.resize((s.size[0]//2,s.size[1]//2),Image.BOX)
        return s._h
    def glowland(s,fr,box,col,k,p,blur=14):
        """light up the land inside a lon/lat box"""
        if k<.02:return
        if isinstance(box,list):
            a=s.aff;m=s.land.transform((W,H),Image.AFFINE,a,Image.BILINEAR);q=Image.new('L',(W,H));ImageDraw.Draw(q).polygon([p(*c) for c in box],fill=255);n=ImageChops.multiply(m,q)
            g=n.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(blur/2)).resize((W,H),Image.BILINEAR);fr.paste(col,(0,0),g.point(lambda v:int(min(255,v*1.6)*k*.8)));fr.paste(col,(0,0),n.point(lambda v:int(v*k*.9)));return
        x0,y0=p(box[0],box[3]);x1,y1=p(box[2],box[1]);x0,y0,x1,y1=int(max(0,x0)),int(max(0,y0)),int(min(W,x1)),int(min(H,y1))
        if x1<=x0 or y1<=y0:return
        a=s.aff;m=s.land.transform((W,H),Image.AFFINE,a,Image.BILINEAR);n=Image.new('L',(W,H));n.paste(m.crop((x0,y0,x1,y1)),(x0,y0))
        g=n.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(blur/2)).resize((W,H),Image.BILINEAR);fr.paste(col,(0,0),g.point(lambda v:int(min(255,v*1.3)*k*.7)));fr.paste(col,(0,0),n.point(lambda v:int(v*k*.8)))
RG=Map(-85.5,-71.5,22.6,31.4,330,1);AT=Map(-100,-50,6,44,96,5);WD=Map(-180,180,-58,76,16,30)
FTL=(-80.15,26.07)
def path(p,pts,q,smooth=False):
    """first fraction q of a lon/lat polyline -> screen points, head, heading"""
    s=[p(*a) for a in pts];L=[math.dist(a,b) for a,b in zip(s,s[1:])];go=cl(q)*sum(L);o=[s[0]];ang=0
    for (a,b),l in zip(zip(s,s[1:]),L):
        if go<=0 and len(o)>1:break
        k=cl(go/l) if l else 1;o.append((a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k));ang=math.degrees(math.atan2(b[0]-a[0],-(b[1]-a[1])));go-=l
        if go<=0:break
    return o,o[-1],ang
_ic={}
def plane(fr,pos,ang,px=62,col=INK,al=1.,big=False):
    k=(px,big)
    if k not in _ic:_ic[k]=icon(PBI if big else AVI,px,0)
    a=_ic[k].rotate(-ang,Image.BICUBIC,expand=True)
    if al<1:a=a.point(lambda v:int(v*al))
    fr.paste(col,(int(pos[0]-a.width/2),int(pos[1]-a.height/2)),a)
def five(fr,pos,ang,px=34,gap=30,col=INK,al=1.,lead=None):
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    for i,(x,y) in enumerate([(0,-gap),(-gap,0),(gap,0),(-2*gap,gap),(2*gap,gap)]):
        plane(fr,(pos[0]+x*c-y*s,pos[1]+x*s+y*c),ang,px,(lead if i==0 and lead else col),al)
def arrow(fr,a,b,k,col=AMB,w=9):
    if k<.03:return
    e=(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k);glowline(fr,[a,e],col,w);n=math.atan2(e[1]-a[1],e[0]-a[0]);r=w*3.6
    m=Image.new('L',(int(r*6),)*2);c=r*3;ImageDraw.Draw(m).polygon([(c+r*1.5*math.cos(n),c+r*1.5*math.sin(n))]+[(c+r*math.cos(n+s*2.3),c+r*math.sin(n+s*2.3)) for s in(1,-1)],fill=255)
    fr.paste(col,(int(e[0]-c),int(e[1]-c)),m.filter(ImageFilter.GaussianBlur(.8)))
def dash(fr,a,b,col,w=3,gap=16,al=1.):
    d=ImageDraw.Draw(fr);L=math.dist(a,b);n=int(L/gap);col=mix(BG,col,al)
    for i in range(0,n,2):
        u,v=i/n,min(1,(i+1)/n);d.line([(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u),(a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v)],fill=col,width=w)
def ring(fr,p,r,col,w=3,al=1.):
    if al<.02 or r<1:return
    n=int(r*2+w*2+4);k=2;m=Image.new('L',(n*k,n*k));ImageDraw.Draw(m).ellipse([w*k,w*k,(n-w)*k,(n-w)*k],outline=int(255*al),width=w*k);m=m.resize((n,n),Image.LANCZOS);fr.paste(col,(int(p[0]-n/2),int(p[1]-n/2)),m)
def disc(fr,p,r,col,al):
    n=int(r*2+4);m=Image.new('L',(n,n));ImageDraw.Draw(m).ellipse([2,2,n-2,n-2],fill=int(255*al));fr.paste(col,(int(p[0]-n/2),int(p[1]-n/2)),m)
def pulse(fr,p,t,col=AMB,n=3,R0=110,per=1.6):
    for i in range(n):
        u=((t/per)+i/n)%1;ring(fr,p,12+R0*u,col,3,(1-u)*.8)
# ---------- dials
def dial(n,kind):
    k=2;im=Image.new('RGBA',(n*k,n*k));d=ImageDraw.Draw(im);c=n*k/2;r=c-8
    d.ellipse([c-r,c-r,c+r,c+r],fill=(26,32,42,255),outline=(96,108,122,255),width=int(r*.05));r2=r*.9;d.ellipse([c-r2,c-r2,c+r2,c+r2],fill=(10,15,24,255))
    N=72 if kind=='compass' else 60
    for i in range(N):
        a=i*2*math.pi/N;big=i%(6 if kind=='compass' else 5)==0;l=.80 if big else .86
        d.line([c+r2*l*math.sin(a),c-r2*l*math.cos(a),c+r2*.95*math.sin(a),c-r2*.95*math.cos(a)],fill=(226,220,204,255) if big else (130,138,148,255),width=int(r*(.016 if big else .007)))
    if kind=='compass':
        f=F('b',int(r*.2));g=F('m',int(r*.11))
        for i in range(12):
            a=i*math.pi/6;s={0:'N',3:'E',6:'S',9:'W'}.get(i,str(i*3));d.text((c+r2*.63*math.sin(a),c-r2*.63*math.cos(a)),s,font=f if i%3==0 else g,fill=(236,168,64,255) if i==0 else (226,220,204,255),anchor='mm')
    else:
        f=F('b',int(r*.17))
        for i in range(12):a=i*math.pi/6;d.text((c+r2*.66*math.sin(a),c-r2*.66*math.cos(a)),str(i or 12),font=f,fill=(226,220,204,255),anchor='mm')
    return im.resize((n,n),Image.LANCZOS)
CMP=dial(760,'compass');CLKD=dial(760,'clock')
def hand(fr,c,ang,l0,l1,w,col):
    k=2;x0,y0=int(c[0]-l1-20),int(c[1]-l1-20);n=int(2*l1+40);m=Image.new('L',(n*k,n*k));a=math.radians(ang);C=n*k/2;s,co=math.sin(a),math.cos(a)
    ImageDraw.Draw(m).polygon([(C+s*l1*k,C-co*l1*k),(C+co*w*k,C+s*w*k),(C-s*l0*k,C+co*l0*k),(C-co*w*k,C-s*w*k)],fill=255);fr.paste(col,(x0,y0),m.resize((n,n),Image.LANCZOS))
def compass(fr,c,size,ang,col=RED):
    im=CMP if size==760 else CMP.resize((size,size),Image.LANCZOS);fr.paste(im,(int(c[0]-size/2),int(c[1]-size/2)),im);r=size*.37
    hand(fr,c,ang,r*.1,r,size*.022,col);hand(fr,c,ang+180,r*.1,r*.8,size*.022,(200,204,206));dot(fr,c,size*.035,(150,156,164))
def aclock(fr,c,size,mins,col=INK):
    im=CLKD if size==760 else CLKD.resize((size,size),Image.LANCZOS);fr.paste(im,(int(c[0]-size/2),int(c[1]-size/2)),im)
    hand(fr,c,mins/2,size*.05,size*.21,size*.014,col);hand(fr,c,mins*6,size*.05,size*.33,size*.010,AMB);dot(fr,c,size*.025,AMB)
def hm(m):h=int(m//60);return f'{(h-1)%12+1}:{int(m%60):02d} PM'
# ---------- paper
def rot(im,a):return im.rotate(a,Image.BICUBIC,expand=True)
_pn=Image.merge('RGB',[im8(238+fnoise(1000,1000,lambda k,a:1/k**1.1,77)*5-c*9) for c in range(3)])
def paper(w,h,col=1.):
    im=_pn.resize((w,h)).copy();im=im.point(lambda v:int(v*.86*col));d=ImageDraw.Draw(im);d.rectangle([0,0,w-1,h-1],outline=(150,144,130),width=3);return im.convert('RGBA')
def lay(fr,im,c,sh=30):
    """drop a sheet on the table with a soft shadow"""
    x,y=int(c[0]-im.width/2),int(c[1]-im.height/2);a=im.getchannel('A');b=Image.new('L',(im.width//4+40,im.height//4+40));b.paste(a.resize((im.width//4,im.height//4)),(20,20));b=b.filter(ImageFilter.GaussianBlur(7)).resize((b.width*4,b.height*4),Image.BILINEAR).point(lambda v:int(v*.65));fr.paste((0,0,0),(x-80+sh//2,y-80+sh),b);fr.paste(im,(x,y),im)
def desk():
    s=fnoise(270,480,lambda k,a:np.exp(-(k/150)**2)/k**1.1*(.05+np.abs(np.sin(a))**24),5);b=Image.merge('RGB',[im8(np.clip(c+s*c*.13,0,255)) for c in(30,24,22)]).resize((W,H),Image.BICUBIC)
    l=Image.new('L',(W//8,H//8));ImageDraw.Draw(l).ellipse([W//8*.15,-H//8*.35,W//8*.85,H//8*1.05],fill=150);l=l.filter(ImageFilter.GaussianBlur(26)).resize((W,H),Image.BICUBIC);b.paste((112,80,48),(0,0),l.point(lambda v:int(v*.55)));return b
DESK=desk()
def SF(s,st='Regular'):
    k=('serif'+st,s)
    if k not in hook._f:hook._f[k]=ImageFont.truetype(FD+f'truetype/liberation/LiberationSerif-{st}.ttf',s)
    return hook._f[k]
def fill(d,x,y,w,n,lh,seed=1,col=(150,146,136),h=9):
    q=random.Random(seed)
    for i in range(n):d.rectangle([x,y+i*lh,x+w*(1 if (i+1)%6 else q.uniform(.35,.8)),y+i*lh+h],fill=col)
def stamp(s,col,size=150):
    f=F('x',size);w=int(f.getlength(s))+90;h=int(size*1.45);im=Image.new('L',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle([6,6,w-7,h-7],18,outline=255,width=12);d.text((w/2,h/2),s,font=f,fill=255,anchor='mm')
    n=im8(150+fnoise(h//2+1,w//2+1,lambda k,a:np.exp(-(k/120)**2)/k**.6,3)*70).resize((w,h));im=ImageChops.multiply(im,n.point(lambda v:min(255,v+90)));o=Image.new('RGBA',(w,h),col+(0,));o.putalpha(im);return o
def hit(fr,st,c,t,a,ang=-9):
    """a stamp slams down at time a"""
    if t<a:return
    k=1+1.1*(1-out(t,a,a+.16));im=st if k<1.01 else st.resize((int(st.width*k),int(st.height*k)),Image.BILINEAR);im=rot(im,ang)
    if t<a+.16:im.putalpha(im.getchannel('A').point(lambda v:int(v*cl((t-a)/.12))))
    fr.paste(im,(int(c[0]-im.width/2),int(c[1]-im.height/2)),im)
def scr(t,seed=0):return (3*math.sin(t*.7+seed),2.4*math.sin(t*.53+seed*2))
# ---------- radio
def quote(fr,t,items,who=None,wa=None,size=78,col=INK,hot=(),end=None):
    al=1 if end is None else 1-ez(t,end-.3,end)
    if who:lab(fr,(W/2,170),who,40,AMB,out(t,wa,wa+.35)*al,'mm','mono',6)
    say(fr,t,items,430,size,col,1450,al,hot);return fr
def radio(t,flat=0.,amp=300,col=AMB,y=860):
    fr=black();q=Image.new('L',(W//4,H//4));ImageDraw.Draw(q).ellipse([W//8-190,H//4-90,W//8+190,H//4+70],fill=70);glow(fr,q,(92,58,20),.8);wavef(fr,t,y,amp,col,flat);return fr
