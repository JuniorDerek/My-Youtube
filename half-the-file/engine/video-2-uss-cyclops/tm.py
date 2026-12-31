# word times per part; sentence starts are moved to the real onset after a pause
import json,re,wave,numpy as np
A='/tmp/c2/al/'
def load(n):
    w=wave.open(f'/tmp/c2/vo/p{n}.wav');x=np.frombuffer(w.readframes(w.getnframes()),'i2')/32768.;N=len(x)//240;E=np.sqrt((x[:N*240].reshape(-1,240)**2).mean(1));v=np.convolve(E,np.ones(3)/3,'same')>.007
    seg=[];i=0
    while i<N:
        if v[i]:
            j=k=i;g=0
            while k<N and g<16:
                if v[k]:j=k;g=0
                else:g+=1
                k+=1
            if j-i>4:seg.append((i*.01,(j+1)*.01))
            i=k
        else:i+=1
    ws,t,e=json.load(open(A+f'p{n}.json'));t=list(t);txt=open(A+f'p{n}.txt').read().split() if n>1 else ws
    on=[(s0,s0-p1) for (p0,p1),(s0,s1) in zip([(0,0)]+seg,seg)]
    # sentence starts: best increasing match to onsets, longer pauses preferred
    st=[i for i in range(len(txt)) if i==0 or re.search(r'[.?!]"?$',txt[i-1])];M=len(on);D=np.full((len(st),M),1e9);B=np.zeros((len(st),M),int)
    for a,i in enumerate(st):
        c=np.array([abs(o-t[i])-min(g,.9)*1.1 for o,g in on])
        if a==0:D[0]=np.where(np.arange(M)==0,0,1e9);continue
        r=1e9;b=0
        for m in range(M):
            if m and D[a-1,m-1]<r:r=D[a-1,m-1];b=m-1
            D[a,m]=c[m]+r;B[a,m]=b
    m=int(np.argmin(D[-1]));out=[]
    for a in range(len(st)-1,-1,-1):out.append((st[a],m));m=B[a,m]
    new=list(t);fix=[(i,on[m][0]) for i,m in out[::-1]]
    for (i,o),nx in zip(fix,fix[1:]+[(len(t),seg[-1][1])]):
        # stretch the words of the sentence between its two real edges
        end=max(s1 for s0,s1 in seg if s0<nx[1]-.01) if nx[0]<len(t) else seg[-1][1];a=t[i];b=max(t[nx[0]-1]+.35,a+.3)
        for q in range(i,nx[0]):
            z=o+(t[q]-a)*(end-o)/(b-a) if abs((end-o)/(b-a)-1)<.6 else o+(t[q]-a)
            new[q]=min(z,end-.1)
        for q in range(i+1,nx[0]):
            if re.search(r'[,;:]$',txt[q-1]):
                c=[s0 for s0,_ in seg if abs(s0-new[q])<.55 and s0>o+.2]
                if c:new[q]=min(c,key=lambda s:abs(s-new[q]))
        for q in range(i+1,nx[0]):new[q]=max(new[q],new[q-1])
    return txt,new,seg
C={}
def T(n,ph,k=0):
    if n not in C:C[n]=load(n)
    txt,t,_=C[n];cl=lambda s:re.sub(r'[^a-z0-9]','',s.lower());p=[cl(x) for x in ph.split()];w=[cl(x) for x in txt];h=[i for i in range(len(w)) if w[i:i+len(p)]==p]
    assert h,(n,ph);return round(t[h[k]],2)
if __name__=='__main__':
    for n in range(2,8):
        txt,t,seg=load(n);ws,t0,e=json.load(open(A+f'p{n}.json'));print(f'--{n} speech ends {seg[-1][1]:.2f}');i=0;L=[]
        for j in range(len(txt)):
            if re.search(r'[.?!]"?$',txt[j]):
                on=min((abs(s0-t[i]),s0) for s0,_ in seg);L.append(f'{t[i]:.2f}({t[i]-t0[i]:+.1f}) {" ".join(txt[i:i+3])} {(t[j+1] if j+1<len(t) else seg[-1][1])-t[i]:.1f}s/{j+1-i}w');i=j+1
        print(' | '.join(L))
