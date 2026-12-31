import numpy as np,wave
SR=48000;D=65.25;N=int(SR*D);t=np.arange(N)/SR;r=np.random.default_rng(4)
def bp(x,lo,hi,o=3):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR)+1e-3;return np.fft.irfft(X/np.sqrt((1+(lo/f)**(2*o))*(1+(f/hi)**(2*o))),len(x))
def env(*p):return np.interp(t,[a for a,_ in p],[b for _,b in p])
nz=lambda:r.standard_normal(N)
norm=lambda x:x/np.sqrt((x**2).mean())
L=np.zeros(N);Rr=np.zeros(N)
def add(x,g,pan=0):
    global L,Rr;L+=x*g*(1-max(0,pan));Rr+=x*g*(1+min(0,pan))
for i,(f,a) in enumerate([(55,1),(55.23,.9),(82.4,.55),(110.3,.4),(130.8,.22),(164.8,.14),(220.2,.07)]):
    add(np.sin(2*np.pi*f*t+i)*(1+.4*np.sin(2*np.pi*(.05+.017*i)*t+i))*env((0,0),(3,1),(17.3,1.25),(17.68,0),(20.3,0),(22,1),(31,1.1),(42.6,1.3),(48,1.2),(54,.8),(59.5,.9),(61.9,1.3),(64,1),(65.2,0)),.011*a,(-1)**i*.35)
def at(x,s,g,pan=0):
    i=int(s*SR);b=np.zeros(N);n=min(len(x),N-i);b[i:i+n]=x[:n];add(b,g,pan)
def click(k):
    n=int(.045*SR);u=np.arange(n)/SR;q=np.random.default_rng(k);return(q.standard_normal(n)*np.exp(-u*190)+.7*np.sin(2*np.pi*(1500+60*(k%5))*u)*np.exp(-u*130))
# real recordings (CC0 / public domain, archive.org), ducked while the narrator speaks
import os
SFX=os.environ.get('SFX','/tmp/v/sfx/w')+'/'
def load(n,a=0,b=None):
    w=wave.open(SFX+n+'.wav');x=np.frombuffer(w.readframes(w.getnframes()),'i2').reshape(-1,2)/32768.
    return x[int(a*SR):None if b is None else int(b*SR)].copy()
def band(x,lo,hi):return np.stack([bp(x[:,0],lo,hi,2),bp(x[:,1],lo,hi,2)],1)
VO=os.environ.get('VO','/mnt/project-files/mystery/video-1-flight-19/voiceover/full-voiceover-algenib.wav')
w=wave.open(VO);ch=w.getnchannels();v=np.frombuffer(w.readframes(N),'i2').reshape(-1,ch)[:,0]/32768.;v=np.pad(v,(0,N-len(v)))
h=480;e=np.sqrt((v[:N//h*h].reshape(-1,h)**2).mean(1));e=(np.convolve(e,np.ones(9)/9,'same')>.012).astype(float)
q=np.ones(57);q/=57;e=np.convolve(np.pad(e,28,'edge'),q,'valid');duck=1-.5*np.interp(np.arange(N),np.arange(len(e))*h+h/2,e)
def real(x,s,db,*en,d=True):
    """clip x at second s, loudest second at db dBFS rms, volume curve en in clip time"""
    k=[np.sqrt((x[i:i+SR]**2).mean()) for i in range(0,max(1,len(x)-SR//2),SR//2)];x=x*10**(db/20)/max(k)
    u=np.arange(len(x))/SR;x=x*np.interp(u,[a for a,_ in en],[b for _,b in en])[:,None]
    i=int(s*SR);n=min(len(x),N-i);g=duck[i:i+n] if d else 1.;L[i:i+n]+=x[:n,0]*g;Rr[i:i+n]+=x[:n,1]*g
real(band(load('avenger',1.5,11.5),60,6000),5.2,-19,(0,0),(1.2,.8),(2.5,1),(6.8,1),(8.4,0))   # Avenger pass on "five Navy bombers"
real(band(load('squadron'),70,6000),12.4,-27,(0,0),(1,1),(4.0,.7),(5.2,0))
real(band(load('sea',12,29),60,5000),19.9,-22,(0,0),(1.0,1),(9,.8),(10.4,1.2),(11.4,0))
real(band(load('cargo',.5,12),50,5000),21.9,-19.5,(0,0),(1,.8),(4.5,1),(7.0,.8),(8.7,0))      # flying boat, dies away at "gone too"
real(band(load('wind',46,60),90,3000),28.3,-26,(0,0),(1.3,1),(2.5,1),(3.1,0))
real(band(load('avenger',2,12),60,4000),36.6,-25,(0,0),(1.2,1),(5.0,.8),(6.2,0))              # search planes
real(band(load('sea',44,60),60,5000),42.8,-24,(0,0),(1,.8),(4.6,1),(5.6,1),(5.8,0))
real(band(load('sea',10,14),40,420),49.45,-25,(0,0),(.12,1),(.9,1),(1.05,0))                  # Atlantis: muffled sea
real(band(load('stopwatch',20,24),1800,9000),50.45,-29,(0,0),(.05,1),(1.8,1),(2.05,0))        # holes in time: stopwatch
real(band(load('squadron',.3,4),70,6000),52.2,-21,(0,0),(.35,1),(1.7,1),(2.1,0))
real(band(load('ambuzz',2,12),450,3200),53.95,-24,(0,0),(.15,1.5),(.8,1),(4.9,1),(5.7,0))     # radio static
real(band(load('morse',3,12),500,2600),54.5,-37,(0,0),(.3,1),(4.4,1),(5.0,0))
real(band(load('sea',60,70),60,5000),59.0,-23,(0,0),(1,1),(4.5,1),(6.2,0))
real(band(load('wind',46,56),90,3000),59.2,-28,(0,0),(1.2,1),(4.5,.8),(6.0,0))
real(band(load('avenger',9,17),60,5000),59.1,-23,(0,0),(.8,1),(2.8,.35),(3.4,0))
for i in range(7):at(click(i+30),.8+.7*(i+.5)/7,.028)
for i in range(10):at(click(i),3.0+.6*(i+.5)/10,.028,.1*(-1)**i)
for i in range(6):at(click(i+50),4.05+.9*(i+.5)/6,.028)
def boom(f=44,d=2.4):
    u=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*u+26*(1-np.exp(-u*9))/9))*np.exp(-u*2.1)*np.minimum(1,u*400)
for s,g in((17.72,.20),(31.38,.10),(33.05,.10),(42.7,.15),(61.95,.20)):at(boom(),s,g)
def whoosh(d=.8):
    n=int(d*SR);u=np.linspace(0,1,n);x=np.random.default_rng(9).standard_normal(N);return norm(bp(x,300,2600,2))[:n]*u**2.5*np.minimum(1,(1-u)*18)
for s in(5.8,12.95,36.85,48.58,49.50,50.48,59.5):at(whoosh(),s-.72,.017,.2)
cr=(r.random(N)<9/SR)*r.standard_normal(N)*22;add(bp(cr,900,5000)*env((0,0),(54.0,0),(54.2,1),(58.9,1),(59.6,0),(D,0)),.04)
add(np.sin(2*np.pi*np.cumsum(900+420*np.sin(2*np.pi*.23*t))/SR)*env((0,0),(54.0,0),(54.2,1),(55.3,0),(D,0)),.005)
for i,s in enumerate((54.65,54.95,55.3,55.65,56.05)):
    u=np.arange(int(.12*SR))/SR;at(np.sin(2*np.pi*(880 if i<4 else 440)*u)*np.exp(-u*28),s,.03)
x=np.stack([L,Rr],1);x=.32*np.tanh(x/.32);print('peak',abs(x).max())
w=wave.open('/tmp/v/out/bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('i2').tobytes())
