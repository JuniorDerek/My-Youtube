import numpy as np,wave
SR=48000;D=18.8;N=int(SR*D);x=np.zeros((N,2));r=np.random.default_rng(2)
def bp(y,lo,hi):
    Y=np.fft.rfft(y,axis=0);f=np.fft.rfftfreq(len(y),1/SR)+1e-3;g=1/np.sqrt((1+(lo/f)**4)*(1+(f/hi)**4));return np.fft.irfft(Y*(g[:,None] if y.ndim==2 else g),len(y),axis=0)
def load(n,a,d):
    w=wave.open('/tmp/v/sfx/w/'+n+'.wav');w.setpos(int(a*SR));y=np.frombuffer(w.readframes(int(d*SR)),'i2').reshape(-1,2)/32768;return y/np.sqrt((y**2).mean())
def put(y,s,g):
    y=np.stack([y,y],1) if y.ndim==1 else y;i=int(s*SR);y=y[:N-i];x[i:i+len(y)]+=y*g
fd=lambda n,a,b:np.minimum(1,np.arange(n)/SR/a)*np.minimum(1,(n-np.arange(n))/SR/b)
def seg(n,a,s,d,g,lo,hi,i=.4,o=.6):y=bp(load(n,a,d),lo,hi);put(y*fd(len(y),i,o)[:,None],s,g)
seg('sea',12,0,3.8,.05,60,3000);seg('sea',44,14.4,4.4,.13,50,6000,.15,1.2);seg('wind',0,3.2,11.4,.018,80,1800,1,1);seg('ambuzz',2,11.1,3.5,.022,450,3200,.1,.2);seg('morse',5,11.3,3.2,.012,500,2600,.2,.2)
u=np.arange(N)/SR
for f,g in((41,.05),(41.3,.045),(61.7,.022)):put(np.sin(2*np.pi*f*u)*fd(N,2,2)*(1+.3*np.sin(u*.8)),0,g)
def boom(f):v=np.arange(int(2.6*SR))/SR;return np.sin(2*np.pi*(f*v+3*(1-np.exp(-v*9))))*np.exp(-v*2)*np.minimum(1,v*300)
for s,g in((.0,.2),(3.4,.2),(6.6,.16),(11.2,.18),(14.6,.34)):put(boom(43),s,g)
def groan(d,f,sd):  # stressed steel, synthesized
    v=np.arange(int(d*SR))/SR;q=np.random.default_rng(sd);w=f*(1+.18*np.sin(2*np.pi*.33*v+sd))+6*np.sin(2*np.pi*7*v);p=2*np.pi*np.cumsum(w)/SR;y=sum(np.sin(k*p+k)/k**1.1 for k in range(1,14));am=.5+.5*np.sign(np.sin(2*np.pi*(17+9*np.sin(v*2))*v));return bp(y*(.45+.55*am),70,1500)*np.sin(np.pi*v/d)**1.5
put(groan(2.2,72,1),8.1,.07);put(groan(1.6,58,3),9.7,.08)
x=.7*np.tanh(x/.7)*2.0;x*=min(1,.8/abs(x).max());w=wave.open('l.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('i2').tobytes())
