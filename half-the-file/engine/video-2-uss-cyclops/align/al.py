import numpy as np,wave,subprocess,json,re,sys
SR=16000;HOP=160
def rd(cmd):
    return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error']+cmd+['-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,'i2')/32768.
def synth(txt,v):
    open('t.txt','w').write(txt);x=rd(['-f','lavfi','-i',f'flite=textfile=t.txt:voice={v}'])
    e=np.where(abs(x)>.01)[0];return x[max(0,e[0]-160):e[-1]+160]
M=26
def mel(f):return 1127*np.log(1+f/700)
F=np.linspace(0,8000,257);c=np.linspace(mel(80),mel(7000),M+2);FB=np.array([np.clip(np.minimum((mel(F)-c[i])/(c[i+1]-c[i]),(c[i+2]-mel(F))/(c[i+2]-c[i+1])),0,None) for i in range(M)])
DCT=np.array([[np.cos(np.pi*k*(j+.5)/M) for j in range(M)] for k in range(1,14)])
def feat(x):
    x=np.append(x[0],x[1:]-.95*x[:-1]);n=max(1,(len(x)-400)//HOP+1);X=np.stack([x[i*HOP:i*HOP+400]*np.hamming(400) for i in range(n)])
    P=np.log(np.abs(np.fft.rfft(X,512))**2@FB.T+1e-6);C=P@DCT.T;C=(C-C.mean(0))/(C.std(0)+1e-6)
    d=np.gradient(C,axis=0);E=P.mean(1);E=(E-E.mean())/E.std();return np.c_[C,1.5*d,2*E]
def dtw(A,B,openend=False):
    D=np.sqrt(((A[:,None]-B[None])**2).sum(2));n,m=D.shape;T=np.full((n+1,m+1),1e9);T[0,0]=0;W=np.zeros((n,m),'i1')
    for i in range(n):
        for j in range(m):
            o=(T[i,j]+D[i,j],T[i,j+1]+D[i,j]*.8+.6,T[i+1,j]+D[i,j]*.8+.6);k=int(np.argmin(o));T[i+1,j+1]=o[k];W[i,j]=k
    j=int(np.argmin(T[n,1:]/(1))) if openend else m-1;i=n-1;p=[]
    while i>=0 and j>=0:
        p.append((i,j));k=W[i,j];i-=k!=2;j-=k!=1
    return p[::-1]
VO=None
PH=[(.72,2.48,'At ten past two in the afternoon'),(2.80,3.64,'on December fifth'),(3.96,5.38,'nineteen forty five'),(5.94,9.52,'five Navy bombers took off from Fort Lauderdale Florida'),(10.32,11.96,'Fourteen men were on board'),(12.80,13.86,'It was a training flight'),(14.40,16.54,'and it should have lasted about three hours'),(17.74,19.0,'None of them came back'),(20.44,21.04,'That evening'),(21.64,24.16,'the Navy sent a flying boat to look for them'),(24.46,26.16,'with thirteen more men'),(27.06,28.56,'Within half an hour of takeoff'),(29.24,30.06,'it was gone too'),(31.28,32.48,'Six aircraft and twenty seven men'),(32.82,34.0,'lost in one night'),(34.48,35.88,'The search went on for five days'),(36.82,41.30,'with more than two hundred planes a day and nobody found a single confirmed piece of any of them'),(42.40,43.52,'People have blamed'),(43.88,44.56,'aliens'),(44.72,45.70,'Atlantis'),(46.08,47.0,'and holes in time'),(47.66,51.64,'But the men in those bombers were on the radio for hours before they disappeared'),(52.38,54.74,'and other people were listening'),(57.58,58.68,'So let us follow what they said'),(59.52,64.10,'and see how much of this mystery survives')]
if __name__=='__main__':
  for a,b,s in PH:
    x=VO[int((a-.05)*SR):int((b+.08)*SR)];A=feat(x);W=s.split();R=[]
    for v in('rms','kal16','awb'):
        f=synth(s,v);B=feat(f);p=dtw(B,A);mp={}
        for i,j in p:mp.setdefault(i,j)
        r=[a-.05]
        for k in range(1,len(W)):
            q=dtw(feat(synth(' '.join(W[:k]),v)),B[:],True);r.append(a-.05+mp.get(q[-1][1],0)*.01)
        R.append(r)
    R=np.array(R);print(f'{a:.2f}-{b:.2f}',' '.join(f'{w}@{np.median(R[:,k]):.2f}±{np.ptp(R[:,k])/2:.2f}' for k,w in enumerate(W)),flush=True)
