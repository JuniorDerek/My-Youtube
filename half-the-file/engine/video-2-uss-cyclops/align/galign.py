import ctypes,sys
from al import *
L=ctypes.CDLL('./d.so');L.dtw.restype=ctypes.c_double
def cd(A,B,oe=0,pen=.6):
    A=np.ascontiguousarray(A,'f4');B=np.ascontiguousarray(B,'f4');o=np.zeros(len(A),'i4');fp=ctypes.POINTER(ctypes.c_float)
    r=L.dtw(A.ctypes.data_as(fp),len(A),B.ctypes.data_as(fp),len(B),A.shape[1],oe,ctypes.c_double(pen),o.ctypes.data_as(ctypes.POINTER(ctypes.c_int)));return r,o
def rawf(x):
    x=np.append(x[0],x[1:]-.95*x[:-1]);n=max(1,(len(x)-400)//HOP+1);X=np.lib.stride_tricks.sliding_window_view(x,400)[::HOP][:n]*np.hamming(400);P=np.log(np.abs(np.fft.rfft(X,512))**2@FB.T+1e-6);return np.c_[P@DCT.T,P.mean(1)]
def fin(C):
    C=(C-C.mean(0))/C.std(0);C[:,-1]*=1.5;return np.c_[C,1.5*np.gradient(C,axis=0)]
def align(vo,off,clauses,pen=.6,voices=('rms','kal16','awb','slt')):
    n=len(vo)//160;e=np.array([np.sqrt((vo[i*160:i*160+160]**2).mean()) for i in range(n)]);sm=np.convolve(e,np.ones(5)/5,'same')>.006
    C=rawf(vo);sm=sm[:len(C)];idx=np.where(sm)[0];V=fin(C[idx]);res=[];words=[w for c in clauses for w in c.split()]
    for v in voices:
        parts=[];wb=[];o=0
        for c in clauses:
            x=synth(c,v);B=rawf(x);W=c.split();fb=fin(B.copy());wb.append(o)
            for k in range(1,len(W)):
                q=fin(rawf(synth(' '.join(W[:k]),v)));_,p=cd(fb,q);m=int(cd(q,fb,1)[1][-1]);wb.append(o+m)
            ee=B[:,-1]>B[:,-1].max()-9;keep=np.where(ee)[0];mp=np.searchsorted(keep,np.arange(len(B)))
            for z in range(len(wb)-len(W),len(wb)):wb[z]=o+int(min(mp[min(wb[z]-o,len(B)-1)],len(keep)-1))
            parts.append(B[keep]);o+=len(keep)
        R=fin(np.concatenate(parts));c,p=cd(R,V,0,pen);res.append([off+idx[p[b]]*.01 for b in wb]);print(v,round(c/len(R),3),len(R),len(V),flush=True)
    return words,np.array(res)
S="At ten past two in the afternoon|on December fifth|nineteen forty five|five Navy bombers took off from Fort Lauderdale Florida|Fourteen men were on board|It was a training flight|and it should have lasted about three hours|None of them came back|That evening|the Navy sent a flying boat to look for them|with thirteen more men|Within half an hour of takeoff|it was gone too|Six aircraft|and twenty seven men|lost in one night|The search went on for five days|with more than two hundred planes a day|and nobody found a single confirmed piece of any of them|People have blamed aliens|Atlantis|and holes in time|But the men in those bombers|were on the radio for hours|before they disappeared|and other people were listening|So let us follow what they said|and see how much of this mystery survives".split('|')
if __name__=='__main__':
    for pen in(.6,1.5):
        w,R=align(VO[int(.6*SR):int(64.2*SR)],.6,S,pen)
        print(' '.join(f'{a}@{np.median(R[:,k]):.2f}±{np.ptp(R[:,k])/2:.2f}' for k,a in enumerate(w)))
