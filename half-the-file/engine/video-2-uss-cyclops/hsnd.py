import re
src=open('/tmp/c2/lsnd.py').read()
head,rest=src.split("fd=lambda",1)
exec(head.replace('D=18.8','D=74.0'))
code="fd=lambda"+rest
exec(code.split("seg('sea',12")[0]);  # helpers
import subprocess
exec("def groan"+code.split("def groan")[1].split("\nput(")[0])
O=.5;u=np.arange(N)/SR
vo=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i','/tmp/c2/vo/p1.wav','-af','highpass=f=60','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
vo*=.11/np.sqrt((vo[abs(vo)>.02]**2).mean())
def boom(f=43,d=2.6,k=2.):v=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*v+3*(1-np.exp(-v*9))))*np.exp(-v*k)*np.minimum(1,v*300)
def tick(i):
    q=np.random.default_rng(i);n=int(.05*SR);v=np.arange(n)/SR;return bp(q.standard_normal(n)*np.exp(-v*140)+.5*np.sin(2*np.pi*(1900+q.integers(-150,150))*v)*np.exp(-v*90),500,6000)
def pencil(d,i):
    n=int(d*SR);q=np.random.default_rng(i);v=np.arange(n)/SR;return bp(q.standard_normal(n),1800,6500)*(.6+.4*np.sin(2*np.pi*9*v+q.random()*6))*np.minimum(1,v*30)*np.minimum(1,(d-v)*30)
def S(n,a,t0,t1,g,lo,hi,i=.3,o=.4):seg(n,a,max(0,t0+O),t1-t0,g,lo,hi,i,o)
S('sea',12,-.5,2.3,.07,50,5000,.05,.4);S('wind',0,2.0,12.4,.012,80,1500);S('sea',70,6.6,12.4,.022,60,1800,.8,.5)
S('wind',12,12.2,19.2,.010,80,1200,.6,.8);S('wind',4,21.4,35.0,.010,80,1300,.8,.3);S('sea',30,34.9,42.8,.055,50,4000,.1,.9)
S('morse',5,45.2,47.7,.014,500,2600,.1,.3);S('ambuzz',2,43.0,54.2,.007,450,3000,.4,.3);S('wind',20,54.2,66.0,.010,80,1300,.4,.5);S('sea',50,64.3,66.2,.05,50,4500,.8,.15);S('sea',44,69.65,73.5,.12,50,6000,.12,1.1)
# low drone, silent just before "He was right", gone again at the end
env=np.interp(u-O,[-.5,1,18.6,19.4,19.95,20.3,42,43,64,69.4,69.8,72.5,73.5],[0,1,1,0,0,1,1,.7,1,1.5,1.2,.8,0])
for f,g in((41,.030),(41.3,.026),(61.7,.013),(82.4,.007)):put(np.sin(2*np.pi*f*u)*env*(1+.3*np.sin(u*.7+f)),0,g)
for t,g in((1.12,.15),(5.88,.08),(20.0,.30),(25.45,.12),(35.3,.18),(36.95,.18),(38.35,.22),(55.35,.13),(56.62,.13),(58.1,.13),(59.62,.13),(66.1,.12),(70.0,.34)):put(boom(),t+O,g)
for d,f,sd,t,g in((2.3,72,1,6.85,.038),(1.8,58,3,9.5,.034),(1.7,66,5,11.2,.026),(2.4,60,7,66.3,.03),(1.8,54,9,68.2,.034)):put(groan(d,f,sd),t+O,g)
for c in range(30):
    if "I FEAR FATE WORSE THAN SINKING"[c]!=' ':put(tick(c),(51.22+c*(.85/11) if c<11 else 52.56+(c-11)*(1.15/19))+O,.10)
for d,t,i in((.35,53.72,1),(.36,57.75,2),(.36,58.12,3),(.36,58.5,4),(1.0,66.75,5)):put(pencil(d,i),t+O,.05)
x*=np.interp(u-O,[-.5,0,19.3,19.6,20.6,21.4,69.2,69.8],[.8,.38,.38,.8,.8,.38,.38,.9])[:,None];bed=x.copy();v2=np.zeros((N,2));i=int(O*SR);n=min(len(vo),N-i);v2[i:i+n]=vo[:n,None]
r=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9)
print('voice/bed dB apart per 6 s',[round(float(r(v2[k*SR:(k+6)*SR])-r(bed[k*SR:(k+6)*SR])),1) for k in range(0,69,6)])
y=v2+bed;y=.89*np.tanh(y/.89*1.55);w=wave.open('/tmp/c2/h.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('i2').tobytes())
