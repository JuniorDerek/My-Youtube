"""Soundtrack for parts 2 to 7. The first 65 s reuse bed.wav from the approved hook."""
import numpy as np,wave,json,re
SR=48000;D=620.7;N=int(SR*D);r=np.random.default_rng(4);L=np.zeros(N,'f4');R=np.zeros(N,'f4');SFX='/tmp/v/sfx/w/'
WT={int(k):v for k,v in json.load(open('/tmp/v/src/words.json')).items()}
def T(i,w=None,n=1):
    if w is None:return WT[i][0][2]
    c=0
    for d,k,x in WT[i]:
        if k==w.lower():
            c+=1
            if c==n:return x
    raise KeyError((i,w))
def bp(x,lo,hi,o=2):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR)+1e-3;return np.fft.irfft(X/np.sqrt((1+(lo/f)**(2*o))*(1+(f/hi)**(2*o))),len(x)).astype('f4')
def put(x,s,g=1.,pan=0.):
    i=int(s*SR);x=x if x.ndim==2 else np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1);n=min(len(x),N-i)
    if n>0:L[i:i+n]+=x[:n,0]*g;R[i:i+n]+=x[:n,1]*g
# narrator envelope -> ducking
w=wave.open('/mnt/project-files/mystery/video-1-flight-19/voiceover/full-voiceover-algenib.wav');v=np.frombuffer(w.readframes(w.getnframes()),'i2').reshape(-1,w.getnchannels())[:,0].astype('f4')/32768;v=np.pad(v,(0,max(0,N-len(v))))[:N]
h=480;e=np.sqrt((v[:N//h*h].reshape(-1,h)**2).mean(1));e=(np.convolve(e,np.ones(9)/9,'same')>.012).astype(float);e=np.convolve(np.pad(e,28,'edge'),np.ones(57)/57,'valid');DK=(1-.5*np.interp(np.arange(N),np.arange(len(e))*h+h/2,e)).astype('f4');del v
CA={}
def load(n):
    if n not in CA:
        w=wave.open(SFX+n+'.wav');CA[n]=np.frombuffer(w.readframes(w.getnframes()),'i2').reshape(-1,2).astype('f4')/32768
    return CA[n]
def real(n,s,e,db,lo=60,hi=5000,a=0,fi=.8,fo=1.,duck=True):
    """recording n from second a, between s and e in the video, loudest half second at db; loops with a crossfade when short"""
    src=load(n);x=src[int(a*SR):];need=int((e-s)*SR);xf=int(1.2*SR)
    while len(x)<need:
        y=src[int(1.0*SR):-int(1.0*SR)].copy();f=np.linspace(0,1,xf,dtype='f4')[:,None];x=np.concatenate([x[:-xf],x[-xf:]*(1-f)+y[:xf]*f,y[xf:]])
    x=x[:need].copy();x=np.stack([bp(x[:,0],lo,hi),bp(x[:,1],lo,hi)],1);k=max(np.sqrt((x[i:i+SR//2]**2).mean()) for i in range(0,max(1,len(x)-SR//4),SR//2));x*=10**(db/20)/k
    u=np.arange(need)/SR;x*=(np.clip(u/fi,0,1)*np.clip((u[-1]-u)/fo,0,1)).astype('f4')[:,None]
    if duck:i=int(s*SR);g=DK[i:i+need];x=x[:len(g)]*g[:,None]
    put(x,s)
# ---------- music bed (synthesized): slow minor pad, low drone, sparse notes
def pad(fs,d,g):
    n=int(d*SR);u=np.arange(n)/SR;o=np.zeros((n,2),'f4')
    for j,f in enumerate(fs):
        for c,dt in((0,.9985),(1,1.0015)):
            p=2*np.pi*f*dt*u+j;o[:,c]+=((np.sin(p)+.32*np.sin(2*p+1)+.12*np.sin(3*p))*(1+.25*np.sin(2*np.pi*(.07+.02*j)*u+j+c))/len(fs)).astype('f4')
    e=np.minimum(1,u/3.5)*np.minimum(1,(d-u)/3.5);return o*(e*g).astype('f4')[:,None]
def note(f,g,d=5.5):
    u=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*u)+.4*np.sin(2*np.pi*2.003*f*u)*np.exp(-u*1.5)+.15*np.sin(2*np.pi*3.01*f*u)*np.exp(-u*3))*np.exp(-u*.95)*np.minimum(1,u*160)*g;o=np.stack([x,x],1).astype('f4')
    for dl,q,c in((.31,.35,0),(.47,.28,1),(.83,.2,0),(1.1,.14,1)):k=int(dl*SR);o[k:,c]+=(x[:-k]*q).astype('f4')
    return o
A2,C3,D3,E3,F3,G3,Ab3,A3,C4,D4,E4=110,130.8,146.8,164.8,174.6,196,207.7,220,261.6,293.7,329.6
CH=[(A2,C3,E3),(F3/2,A2,C3),(D3/2,A2,F3),(E3/2,G3/2*2,E3)]
SIL=[(T(81)-.2,T(82)-.3),(T(126,'told')+.5,T(127)-.1),(T(30)+.0,T(31)-.3)]   # held silences
lev=[(64.5,0),(67,1),(T(20),.6),(T(23),1),(T(43),1.2),(T(52),1),(T(56),1.05),(T(70),1.25),(T(74),.7),(T(76),1.1),(T(80),.8),(T(81)-.3,.5),(T(81),0),(T(82)-.4,0),(T(82)+1,1),(T(91),.8),(T(94),.9),(T(102),1),(T(110),.9),(T(114),1.1),(T(117),1),(T(120,'wasnt'),1.1),(T(121),.8),(T(126),1.1),(T(126,'told'),.9),(T(127)-.5,.0),(T(127)+.6,.7),(T(129),1),(612,1.4),(616,1.4),(620.2,0)]
mus=np.zeros((N,2),'f4');s=64.5;i=0
while s<D-4:
    d=min(16.,D-s);x=pad([f for f in CH[i%4]],d+0,.030);k=int(s*SR);m=min(len(x),N-k);mus[k:k+m]+=x[:m];s+=12.5;i+=1
u=np.arange(N)/SR
for f,a in((55,.016),(55.21,.014),(82.4,.007)):mus+=(np.sin(2*np.pi*f*u)*a*(1+.35*np.sin(2*np.pi*.06*u+f))).astype('f4')[:,None]
q=random=np.random.default_rng(12);s=70.;SC=[A3,C4,E4,D4,G3,E3,C4,A3]
while s<D-6:
    x=note(q.choice(SC),.020);k=int(s*SR);mus[k:k+len(x)]+=x[:N-k];s+=q.uniform(4.5,8.5)
g=np.interp(u,[a for a,_ in lev],[b for _,b in lev]).astype('f4')*(u>64.4);mus*=(g*(.55+.45*DK))[:,None];L+=mus[:,0];R+=mus[:,1];del mus,u,g
# ---------- small synthetic effects
def boom(f=44,d=2.4):
    u=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*u+26*(1-np.exp(-u*9))/9))*np.exp(-u*2.1)*np.minimum(1,u*400)
def thud():
    u=np.arange(int(.35*SR))/SR;return np.sin(2*np.pi*(70*u+9*(1-np.exp(-u*30))))*np.exp(-u*16)+.35*bp(np.random.default_rng(2).standard_normal(len(u)),200,2600)*np.exp(-u*45)
_wn=bp(np.random.default_rng(9).standard_normal(SR*2),300,2600);_wn/=np.sqrt((_wn**2).mean())
def whoosh(d=.8):n=int(d*SR);z=np.linspace(0,1,n);return _wn[:n]*z**2.5*np.minimum(1,(1-z)*18)
def click(k):
    n=int(.045*SR);u=np.arange(n)/SR;z=np.random.default_rng(k);return z.standard_normal(n)*np.exp(-u*190)+.7*np.sin(2*np.pi*(1500+60*(k%5))*u)*np.exp(-u*130)
def beep(f,d=.14):u=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f*u)*np.exp(-u*20)*np.minimum(1,u*300)
def scratch(d,sd):
    n=int(d*SR);z=np.random.default_rng(sd).standard_normal(n);u=np.arange(n)/SR;return bp(z,1800,7000)*(.35+.65*np.abs(np.sin(2*np.pi*3.4*u+np.sin(u*5))))*np.minimum(1,u*20)*np.minimum(1,(d-u)*20)
for s,g in((T(13,'Triangle'),.13),(T(24,'Flight')+.05,.2),(T(38)-.05,.0),(T(51,'nothing'),.13),(T(70),.1),(T(80,'seven')+.3,.12),(T(82),.12),(T(94,'aliens'),.12),(T(114,'won'),.12),(T(118),.12),(T(125,'never'),.12),(T(129,'Cyclops')+.05,.2)):
    if g:put(boom(),s,g)
for s in(T(30)+.12,T(54,'broken')+.05,T(54,'broken')+.2,T(75,'never')+.08,T(101,'false')+.05,T(110,'isnt')+.08,T(115,'unknown')+.05):put(thud(),s+.02,.3)
for s in(T(15),T(16),T(17),T(19,'USS'),T(25),T(35),T(44),T(51),T(54),T(57),T(61),T(72),T(84),T(88),T(96),T(97),T(99),T(102),T(104),T(104,'crashed')+.4,T(105),T(105,'Pacific')+.1,T(110),T(112),T(117),T(120),T(123)):put(whoosh(),s-.74,.013,.2)
for a in(T(12,'Miami'),T(12,'Bermuda'),T(12,'Puerto'),T(12,'Miami',2)+.2):put(beep(660,.2),a+.05,.03)
for a,n in((T(26,'twentyeight'),3),(T(26,'around'),4),(T(26,'combat'),4),(T(28,'moved'),6),(T(28,'never'),6),(T(29,'reportedly'),7),(T(29,'someone'),7),(T(74,'go'),2),(T(74,'west'),4),(T(96,'grouped'),6),(T(96,'Flight'),6),(T(96,'complete'),4),(T(96,'radio'),5)):
    for i in range(n):put(click(i+n),a+.03+i*.055,.028,.1*(-1)**i)
for i in range(18):put(thud(),T(99,'bestseller')-.35+i*.13+.12,.07) if 1<=i<8 else 0
t=T(88)
while t<T(89)-.2:put(beep(1050 if t<T(88,'vanished') else 520,.2),t,.022 if t<T(88,'vanished') else .012);t+=2.4
for a,b,k in((T(112),T(112,'refused')+.3,1),(T(113),T(113,'bodies')+.4,2),(T(113,'and'),T(113,'planes')+.4,3),(T(113,'so'),T(113,'certain')+.3,4),(T(113,'it'),T(113,'fault')+.35,5)):put(scratch(b-a,k),a,.035)
def fire(d,sd):
    n=int(d*SR);z=np.random.default_rng(sd);x=bp(z.standard_normal(n),60,500);x/=np.sqrt((x**2).mean());c=(z.random(n)<14/SR)*z.standard_normal(n)*30;u=np.arange(n)/SR;return (x*.012*(1+.4*np.sin(2*np.pi*.9*u))+bp(c,900,6000)*.05)*np.minimum(1,u*1.2)*np.minimum(1,(d-u))
put(fire(T(87)-T(86,'flames')+.4,1),T(86,'flames'),1.1);put(fire(T(94)-T(92)+.3,2),T(92)-.2,.9)
u=np.arange(int(1.4*SR))/SR;put(bp(r.standard_normal(len(u)),50,900)*np.exp(-u*3)*np.minimum(1,u*60),T(90,'spark'),.35)
# ---------- real recordings
S=lambda i,w=None,n=1:T(i,w,n)
real('ambuzz',S(16)-.2,S(16,'die')+.35,-25,450,3200,2,.15,.3)
real('stopwatch',S(15)-.05,S(16)-.1,-31,1800,9000,20,.05,.1)
real('sea',S(17)-.4,S(19,'USS')+.4,-25,60,5000,12)
real('sea',S(19,'USS'),S(23),-28,60,4000,40);real('wind',S(20)-.3,S(23)+.3,-28,90,3000,46)
real('avenger',S(23)-.4,S(25)+.3,-21,60,6000,2.2,1.2,1.4)
real('avenger',S(32)-.3,S(34)+.4,-28,60,4000,1.5,1.2,1.5)
real('stopwatch',S(35)-.05,S(35,'another')-.05,-29,1800,9000,24,.1,.2)
real('squadron',S(35,'another')-.2,S(36)+.2,-27,70,6000,.3)
real('ambuzz',S(35,'picked')-.1,S(43)+.3,-26,450,3200,2,.4,.8);real('morse',S(36),S(42),-39,500,2600,5,.5,.8)
real('squadron',S(43)-.3,S(44)+.5,-24,70,6000,.3)
real('sea',S(46)-.2,S(51),-31,60,4000,60);real('avenger',S(47)-.2,S(48)+.5,-29,60,4000,3)
real('avenger',S(52)-.4,S(54)+.4,-22,50,3500,3,.8,.8);real('avenger',S(55)-.3,S(56)+.3,-28,60,4000,5)
real('ambuzz',S(56)-.2,S(57)+.2,-26,450,3200,8,.3,.5);real('avenger',S(57)-.2,S(59)+.4,-28,60,4000,2)
real('ambuzz',S(60)-.2,S(61)+.1,-25,450,3200,3,.3,.4);real('morse',S(60),S(61),-39,500,2600,20)
real('avenger',S(61)-.3,S(66)+.2,-28,60,4000,3);real('sea',S(66)-.3,S(67)+.8,-26,60,4000,12)
real('wind',S(67)-.3,S(72)+.3,-22,90,3500,0,1.,1.4);real('squadron',S(68)-.3,S(70)+.6,-29,70,5000,.3);real('sea',S(70)-.4,S(72)+.4,-26,60,5000,44)
real('morse',S(72),S(74)-.2,-37,500,2600,40);real('ambuzz',S(74)-.3,S(79)+.2,-26,450,3200,6,.3,.5)
real('cargo',S(79)-.4,S(80)-.1,-25,60,5000,3,1.,1.4);real('wind',S(79)-.4,S(80)+.2,-25,90,3500,46)
real('ambuzz',S(80)-.1,S(81)+.05,-27,450,3200,12,.3,.05);real('wind',S(81)-.2,S(82)-.4,-38,90,1500,60,.5,1.2)
real('cargo',S(82)-.3,S(84)+.5,-21,50,5000,.8,1.2,1.);real('cargo',S(85,'took')-.4,S(86)+.2,-21,50,5000,.5,1.,1.2)
real('sea',S(86)-.4,S(88)+.3,-24,60,5000,60);real('sea',S(91)-.4,S(94)+.2,-26,60,5000,80);real('wind',S(91)-.4,S(92)+.4,-28,90,3000,46)
real('ambuzz',S(94)-.1,S(94,'aliens'),-27,450,3200,2,.3,.4);real('ambuzz',S(100)-.1,S(101,'false'),-27,450,3200,9,.3,.1)
real('stopwatch',S(102),S(104)-.1,-33,1800,9000,40,.3,.4)
real('sea',S(107)-.2,S(110)-.1,-30,60,4000,20);real('wind',S(109,'sudden')-.1,S(109,'shallow'),-25,90,3500,0,.3,.5)
real('sea',S(116)-.4,S(117)+.4,-23,60,5000,12);real('sea',S(117)-.2,S(121)+.2,-27,40,420,10)
real('squadron',S(121)-.3,S(123)+.4,-25,70,6000,.3);real('avenger',S(123)-.2,S(124),-29,60,4000,4)
real('ambuzz',S(124)-.1,S(125)+.1,-27,450,3200,4,.3,.4);real('avenger',S(125)-.3,S(125,'found'),-24,60,5000,4,.8,1.2)
real('sea',S(126)-.4,S(127)-.1,-23,40,420,50,.8,1.6);real('sea',S(127),620.4,-26,60,5000,70,1.,2.5)
w=wave.open('/tmp/v/out/bed.wav');b=np.frombuffer(w.readframes(w.getnframes()),'i2').reshape(-1,2).astype('f4')/32768;L*=np.clip((np.arange(N)/SR-64.2)/.6,0,1).astype('f4');R*=np.clip((np.arange(N)/SR-64.2)/.6,0,1).astype('f4')
x=np.stack([L,R],1);x=.32*np.tanh(x/.32);x[:len(b)]+=b
w=wave.open('/tmp/v/out/bed_full.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('i2').tobytes())
f=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-6)
print('bed dB every 10 s',' '.join(f'{k*10}:{f(x[k*10*SR:(k+1)*10*SR]):.0f}' for k in range(62)),'peak',round(float(abs(x).max()),2))
