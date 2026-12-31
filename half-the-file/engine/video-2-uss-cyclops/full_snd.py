import json,subprocess,sys,wave,numpy as np
src=open('/tmp/c2/lsnd.py').read();head,rest=src.split("fd=lambda",1);D=0.
LEN={2:89.0,3:80.6,4:91.6,5:86.2,6:111.4,7:103.0};O=.6
n=int(sys.argv[1]);NF=round((LEN[n]+O)*24);DUR=NF/24
exec(head.replace('D=18.8',f'D={DUR!r}'));N=x.shape[0]
code="fd=lambda"+rest;exec(code.split("seg('sea',0")[0].split("seg('sea',12")[0]);exec("def groan"+code.split("def groan")[1].split("\nput(")[0])
def load(nm,a,d):
    w=wave.open('/tmp/v/sfx/w/'+nm+'.wav');L=w.getnframes()/SR;a=a%max(.1,L-1);y=np.frombuffer(w.readframes(w.getnframes()),'i2').reshape(-1,2)/32768
    y=np.concatenate([y[int(a*SR):]]+[y]*int(d/L+1))[:int(d*SR)];return y/np.sqrt((y**2).mean()+1e-9)
u=np.arange(N)/SR
def boom(f=43,d=2.6,k=2.):v=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*v+3*(1-np.exp(-v*9))))*np.exp(-v*k)*np.minimum(1,v*300)
def thud(i):q=np.random.default_rng(i);m=int(.35*SR);v=np.arange(m)/SR;return bp(q.standard_normal(m)*np.exp(-v*26)+1.6*np.sin(2*np.pi*(95*v+2*(1-np.exp(-v*30))))*np.exp(-v*16),50,2600)*np.minimum(1,v*600)
def tick(i):
    q=np.random.default_rng(i);m=int(.05*SR);v=np.arange(m)/SR;return bp(q.standard_normal(m)*np.exp(-v*140)+.5*np.sin(2*np.pi*(1900+q.integers(-150,150))*v)*np.exp(-v*90),500,6000)
def pencil(d,i):
    m=int(d*SR);q=np.random.default_rng(i);v=np.arange(m)/SR;return bp(q.standard_normal(m),1800,6500)*(.6+.4*np.sin(2*np.pi*9*v+q.random()*6))*np.minimum(1,v*30)*np.minimum(1,(d-v)*30)
def crack():
    m=int(1.6*SR);q=np.random.default_rng(3);v=np.arange(m)/SR;y=q.standard_normal(m)*(np.exp(-v*18)+.5*np.exp(-abs(v-.17)*30)+.35*np.exp(-abs(v-.42)*22));return bp(y,70,3200)*np.minimum(1,v*900)
def S(nm,a,t0,t1,g,lo,hi,i=.3,o=.4):
    if t1-t0>i+o:seg(nm,a,max(0,t0+O),min(t1,DUR-O-.01)-max(t0,-O),g,lo,hi,i,o)
E=json.load(open(f'/tmp/c2/ev{n}.json'));k=0
SEA={'destr','small','horiz','rough','smoke','rcoast','rwater'}
for d in E:
    a,b=d['a'],d['b'];k+=1;B=' '.join(d['bed'])
    if 'deep' in B:S('sea',k*7,a-.1,b+.2,.05,35,260,.4,.4)
    elif 'seaf' in B or any('F_:'+q in B for q in SEA):S('sea',12+k*9,a-.1,b+.25,.036 if 'seaf' in B else .027,50,4200,.2,.45)
    elif 'waves' in B:S('sea',30,a+1.,b+.2,.03,50,2600,.8,.4)
    elif 'black' in B:pass
    else:S('wind',k*5,a-.1,b+.2,.010,80,1300,.4,.5)
    for j,e in enumerate(d['ev']):
        q=k*31+j
        if e[0]=='big':put(boom(43+(j%3)*3,1.8,2.8),e[2]+.06+O,.085)
        elif e[0]=='mid':put(boom(),e[2]+.06+O,.24)
        elif e[0]=='stamp':put(thud(q),e[2]+.06+O,.24);put(boom(),e[2]+.06+O,.11)
        elif e[0]=='type' and e[2]>0:
            L=[i for i,c in enumerate(e[1]) if c!=' ']
            for i in L:put(tick(q*50+i),e[2]+.06+i*e[3]/len(e[1])+O,.085)
        elif e[0] in('strike','mark'):put(pencil(.45,q),e[1][0]+.05+O,.05)
        elif e[0]=='ring':put(pencil(.75,q),e[2]+O,.05)
        elif e[0]=='tri':put(pencil(1.4,q),e[2]+O,.04)
sys.path.insert(0,'/tmp/c2');from tm import T;t=lambda s,k=0:T(n,s,k)
root={2:43.65,3:38.9,4:41.2,5:46.2,6:36.7,7:41.2}[n];env=np.clip((u)/1.2,0,1)*np.clip((DUR-u)/.9,0,1)
G=lambda t0,d,f,sd,g:put(groan(d,f,sd),t0+O,g)
if n==2:G(11.4,1.8,62,3,.022);S('morse',5,18.3,21.8,.008,500,2600)
if n==4:
    S('morse',5,12.4,16.6,.008,500,2600);S('ambuzz',2,63.0,80.0,.006,450,3000);S('morse',9,63.2,66.0,.009,500,2600)
    env*=np.interp(u-O,[80,80.3,82,82.6],[1,.2,.2,1]);S('sea',44,88.9,91.7,.06,50,5000,.5,.6)
if n==5:S('morse',5,19.6,23.6,.007,500,2600)
if n==6:
    w0=t('watched');G(w0,2.4,72,1,.040);G(w0+2.3,2.0,60,7,.034);b0=t('broke in');G(t('And the open'),2.4,56,5,.034);G(b0-1.9,2.0,64,9,.05);put(crack(),b0+.06+O,.30);put(boom(36,3.4,1.4),b0+.06+O,.32);S('sea',44,b0+.3,98.2,.055,50,5200,.3,1.0)
    G(t('eat away'),1.8,84,11,.016);env*=np.interp(u-O,[107.4,107.7,111],[1,.15,.5])
if n==7:
    G(13.5,2.2,50,3,.020);G(18.3,2.4,44,7,.020);G(54,2.2,42,5,.02);env*=np.interp(u-O,[68,68.3,70.6,71,92,95,99,102.6],[1,.25,.25,1,1,1.7,1.4,0]);S('sea',50,93.2,103.,.06,50,4500,2.,4.)
    put(thud(5),t("But that's" if 0 else 'the half')+O,.12)
for r_,g in((1,.030),(1.007,.026),(1.5,.012),(2.002,.008),(2.38,.0035),(3.0,.0025)):put(np.sin(2*np.pi*root*r_*u+r_)*env*(1+.35*np.sin(u*.45*r_+r_*3)),0,g)
vo=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i',f'/tmp/c2/vo/p{n}.wav','-af','highpass=f=60','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
vo*=.11/np.sqrt((vo[abs(vo)>.02]**2).mean());i=int(O*SR);m=min(len(vo),N-i);v2=np.zeros((N,2));v2[i:i+m]=vo[:m,None]
# duck: bed sits lower while the voice is speaking and breathes up in the gaps
e=np.convolve(np.abs(vo[::480]),np.ones(40)/40,'same');duck=np.ones(N);z=np.interp(np.arange(m),np.arange(len(e))*480,np.clip(e/.03,0,1));duck[i:i+m]=1-.62*z;x*=.72*duck[:,None]
r=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9)
act=np.zeros(N,bool);act[i:i+m]=z>.7;hb=bp(x[:,0],200,6000);hv=bp(v2[:,0],200,6000);P=[]
for k in range(0,int(DUR)-3,4):
    q=slice(k*SR,(k+4)*SR);A=act[q]
    if A.sum()>SR:P.append((k,round(float(r(hv[q][A])-r(hb[q][A])),1),round(float(r(v2[q][A])-r(x[q][A])),1)))
y=v2+x;y=.89*np.tanh(y/.89*1.55);w=wave.open(f'/tmp/c2/s{n}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('i2').tobytes())
print(n,NF,'speech band min',min(p[1] for p in P),'full band min',min(p[2] for p in P),'below 14/9:',[p for p in P if p[1]<14 or p[2]<9])
