import sys;sys.path.insert(0,'/tmp/c2')
src=open('/tmp/c2/thumb.py').read().split("for i,t in enumerate((t1")[0];exec(src)
def bend(g,amp,cx,sharp=.16):
    """bend a photo: columns move up near cx, down at the ends"""
    w,h=g.size;a=np.asarray(g,float);x=(np.arange(w)-cx)/w;c=amp*(np.sqrt(sharp**2+0)-np.sqrt(x*x+sharp**2))*2.4;s=-c
    Y=np.arange(h)[:,None]-s[None];y0=np.clip(np.floor(Y).astype(int),0,h-1);y1=np.clip(y0+1,0,h-1);f=np.clip(Y-np.floor(Y),0,1);X=np.arange(w)[None].repeat(h,0);return Image.fromarray((a[y0,X]*(1-f)+a[y1,X]*f).astype('u1'))
def a1(amp=260,oy=-95,t1_="\u201cSHE\u2019LL LAST.\u201d",crackk=1):
    s=2.72;PH=Image.open('/tmp/c2/ph/n13451.jpg').convert('L');g=ImageOps.autocontrast(PH.crop((4,60,736,480)),1)
    hp=[(9,287),(60,292),(104,299),(174,290),(179,263),(269,263),(273,318),(330,322),(560,322),(611,322),(680,320),(731,322),(716,352),(700,362),(655,369),(300,377),(11,384)]
    hm=Image.new('L',g.size);ImageDraw.Draw(hm).polygon([(x-4,y-60) for x,y in hp],fill=255)
    wl=Image.new('L',g.size);ImageDraw.Draw(wl).polygon([(-5,324),(7,324),(296,317),(651,309),(740,300),(740,420),(-5,420)],fill=255)
    Z=(int(732*s),int(420*s));g=g.resize(Z,Image.LANCZOS).filter(ImageFilter.UnsharpMask(4,70,2));hm=hm.resize(Z,Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.5));wl=wl.resize(Z,Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))
    r=[]
    for m,bg in((g,255),(hm,0),(wl,0)):
        m=bend(m,amp,Z[0]*.5);L=Image.new('L',(W,H),bg);L.paste(m,((W-Z[0])//2,oy));r.append(np.asarray(L,float)/255)
    G,M,S=r;yy2,xx2=np.mgrid[0:H,0:W];S=np.maximum(S,np.clip((yy2-(oy+Z[1]-40))/20,0,1))
    M=M*(1-np.clip((G-.84)/.06,0,1))
    q=np.clip(np.hypot((xx2-960)/1250,(yy2-560)/760),0,1)[...,None]**1.1;sky=np.array([255,92,36])*(1-q)+np.array([150,12,8])*q
    rig=np.clip((.80-G)/.30,0,1)*(1-S);al=np.maximum(M,rig)[...,None];ink=np.clip((G[...,None]-.12)*1.35,0,1)**1.1*np.array([225,205,184])*M[...,None]+np.array([14,9,9])
    im=sky*(1-al)+ink*al
    d=np.clip((yy2-720)/360,0,1)[...,None];sea=(np.clip(G,0,1)**2.0)[...,None]*np.array([255,110,60])*(.75-.5*d)+np.array([14,6,8]);S=(S*(1-M))[...,None];im=im*(1-S)+sea*S;B=np.clip((yy2-(oy+Z[1]-190))/150,0,1)[...,None]**.8;im=im*(1-B)+np.array([10,5,7])*B
    o=Image.fromarray(im.clip(0,255).astype('u1'));f=F('LeagueGothic',350);w_=sum(f.getlength(c)+6 for c in t1_);head(o,t1_,(W-w_)/2-10,312,350,(255,247,228),6);return o
def a2():
    im=Image.blend(page(0,[],1130,600,2130,0),Image.new('RGB',(W,H),(240,229,196)),.45);f=F('Courier',262);A=f.getlength('M')+2
    for i,s in enumerate(('I FEAR FATE','WORSE THAN')):
        for j,c in enumerate(s):
            r=np.random.default_rng(i*40+j);x=95+j*A+int(r.integers(-3,4));y=300+i*290+int(r.integers(-5,6))
            for dx in(0,3,6,9):txt(im,(x+dx,y),c,f,(24,19,16),.95)
    d=ImageDraw.Draw(im);d.polygon([(100,700),(1300,684),(1312,926),(92,938)],fill=(14,12,12));q=[]
    for i in range(1600):t=-2.5+i/1600*6.8;k=1+.02*math.sin(t*1.7)+.03*i/1600;q.append((735+690*k*math.cos(t),815+200*k*math.sin(t)))
    for p in q:d.ellipse([p[0]-14,p[1]-14,p[0]+14,p[1]+14],fill=(222,36,24))
    return shade(im,'b',.2)
if __name__=='__main__':
    from hook2 import *
    try:from kit2 import page
    except Exception as x:print(x)
    A_=[a1(330,-95),t1(),a2()]
    o=Image.new('RGB',(1960,1300),(30,30,30))
    for i,m in enumerate(A_):
        m=grainy(m,7).resize((1280,720),Image.LANCZOS);m.save(f'th/b{i+1}.png');o.paste(m.resize((960,540),Image.LANCZOS),(i%2*980,i//2*560));o.paste(m.resize((168,94),Image.LANCZOS),(1000+i*190,700))
    o.save('mat.png')
