# sea, clouds and light seen from the same camera as the 3D planes. Greyscale 0..255 at half size.
import numpy as np,math
from PIL import Image
W2,H2=540,960;rng=np.random.default_rng(7)
def fn(n,f,s):
    r=np.random.default_rng(s);a=np.fft.rfft2(r.standard_normal((n,n)).astype('f4'));ky=np.fft.fftfreq(n)[:,None]*n;kx=np.fft.rfftfreq(n)[None]*n;k=np.hypot(kx,ky)+1e-6
    x=np.fft.irfft2(a*f(k,np.arctan2(ky,kx)),s=(n,n));return ((x-x.mean())/x.std()).astype('f4')
def mips(x,m=7):
    o=[x]
    for _ in range(m-1):x=(x[::2,::2]+x[1::2,::2]+x[::2,1::2]+x[1::2,1::2])/4;o.append(x)
    return o
SW=mips(fn(2048,lambda k,a:np.exp(-(k/520)**2)*(k>14)/k**.95*(.18+np.abs(np.cos(a-1.2))**3),1))      # slope of the swell
_c=fn(1024,lambda k,a:np.exp(-(k/300)**2)*(k>2)/k**1.62,4);CL=mips(_c,5);LT=mips((_c-np.roll(_c,(14,-14),(0,1)))/.45,5)
def samp(M,x,y,lv):  # bilinear in the chosen mip
    lv=np.clip(lv,0,len(M)-1.001);o=np.zeros(x.shape,'f4');li=lv.astype(int);fr=lv-li
    for l in range(len(M)):
        w=np.where(li==l,1-fr,0)+np.where(li==l-1,fr,0);q=w>0
        if not q.any():continue
        T=M[l];n=T.shape[0];X=x[q]/2**l;Y=y[q]/2**l;xi=np.floor(X).astype(int);yi=np.floor(Y).astype(int);fx=X-xi;fy=Y-yi;a,b,c,d=T[yi%n,xi%n],T[yi%n,(xi+1)%n],T[(yi+1)%n,xi%n],T[(yi+1)%n,(xi+1)%n]
        o[q]+=w[q]*((a*(1-fx)+b*fx)*(1-fy)+(c*(1-fx)+d*fx)*fy)
    return o
uu,vv=np.meshgrid(np.arange(W2)-W2/2+.5,H2/2-np.arange(H2)-.5)
dit=rng.random((H2,W2)).astype('f4')*.5
def view(p,q,fov,t,alt=1500,v=230,lay=((-650,.55,.85),),sun=(-.5,.8),night=False,hz=None,sky=(150,215)):
    """lay: (height, cover threshold, opacity)"""
    f=np.array(q,float)-np.array(p,float);f/=np.linalg.norm(f);r=np.cross(f,(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,f);F=H2/2/math.tan(math.radians(fov/2))
    D=[f[i]*F+r[i]*uu+u[i]*vv for i in range(3)];n=np.sqrt(D[0]**2+D[1]**2+D[2]**2);D=[(d/n).astype('f4') for d in D];dz=D[2]
    el=np.clip(dz,0,1);g=sky[1]-(sky[1]-sky[0])*np.clip(el*2.6,0,1)**.7;hv=float(sky[1])
    down=dz<-.004;s=np.where(down,(alt+p[2])/np.maximum(-dz,.004),1);x=p[0]+D[0]*s;y=p[1]+v*t+D[1]*s
    px=s/F/np.maximum(-dz,.05)**.7;S=samp(SW,x[down]/2.6+9*t,y[down]/2.6,np.log2(np.maximum(px[down]/2.6,1))+dit[down])+.6*samp(SW,x[down]/7.-5*t+400,y[down]/7.,np.log2(np.maximum(px[down]/7,1))+dit[down])
    fz=np.exp(-s[down]/(14000 if not night else 9000));fre=np.clip(1+dz[down],0,1)**5
    a=np.arctan2(D[0][down],D[1][down])-math.atan2(*sun);a=(a+math.pi)%(2*math.pi)-math.pi;gl=np.exp(-(a/.32)**2)*np.clip(1+dz[down],0,1)**2.2
    sea=52+15*S+62*fre+gl*(26+np.maximum(S-.5,0)*58);G=g.astype('f4');G[down]=sea*fz+hv*.96*(1-fz)
    L=[]
    for h,th,op in lay:
        q_=(dz<-.004) if h<p[2] else (dz>.004);k=(h-p[2])/np.where(q_,dz,1);
        if not q_.any():continue
        x=p[0]+D[0][q_]*k[q_];y=p[1]+v*t+D[1][q_]*k[q_];pp=k[q_]/F/np.maximum(np.abs(dz[q_]),.05)**.7;sc=5.
        lv=np.log2(np.maximum(pp/sc,1))+dit[q_];c=samp(CL,x/sc+h,y/sc,lv);l=samp(LT,x/sc+h,y/sc,lv)
        m=np.clip((c-th)/.75,0,1);m=m*m*(3-2*m)*op*np.exp(-k[q_]/16000);L.append((q_,m,np.clip((196 if h<p[2] else 178)+26*l-20*m,60,250),k[q_]))
        if h<p[2]:   # soft shadow on the water
            pass
    for q_,m,b,k in sorted(L,key=lambda z:-abs(float(np.median(z[3])))):G[q_]=G[q_]*(1-m)+b*m
    return G
def img(G,g=1.,lo=0):return Image.fromarray(np.clip((G/255)**g*255+lo,0,255).astype('u1')).resize((1080,1920),Image.BICUBIC)
