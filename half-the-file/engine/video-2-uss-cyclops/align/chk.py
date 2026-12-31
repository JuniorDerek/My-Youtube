import re,json,sys,numpy as np,os
sys.path.insert(0,'/tmp/c2/al');n=int(sys.argv[1]);os.makedirs(f'/tmp/c2/al/w{n}',exist_ok=True);os.system(f'cp /tmp/c2/al/d.so /tmp/c2/al/w{n}/');os.chdir(f'/tmp/c2/al/w{n}')
import galign as g
T=open(f'/tmp/c2/al/p{n}.txt').read().replace('"','');cl=[c.replace("'","").strip() for c in re.split(r'(?<=[,:.?!])\s+',T) if c.strip()]
vo=g.rd(['-i',f'/tmp/c2/vo/p{n}.wav']);w,R=g.align(vo,0,cl,.6,('rms','kal16','awb'));t=np.median(R,0);e=np.ptp(R,0)/2
N=len(vo)//160;E=np.sqrt((vo[:N*160].reshape(-1,160)**2).mean(1));q=np.convolve(E,np.ones(3)/3,'same')<.007;on=[i*.01 for i in range(20,N) if not q[i] and q[i-18:i].all()]
k=0
for c in cl:
    m=len(c.split());d=min(on,key=lambda o:abs(o-t[k])) if on else 0;print(f'{t[k]:6.2f} pause@{d:6.2f} ±{max(e[k:k+m]):.2f} {t[min(k+m,len(t)-1)]-t[k]:.1f}s/{m}w',c);k+=m
json.dump([w,t.tolist(),e.tolist()],open(f'/tmp/c2/al/p{n}.json','w'))
