# 2D fluid solver (stable fluids, FFT pressure) giving a line of fire: heat + smoke, saved as RGBA frames
import numpy as np,sys,os,time
from scipy.ndimage import map_coordinates,gaussian_filter
from PIL import Image
seed=int(sys.argv[1]);N=int(sys.argv[2]);out=sys.argv[3];os.makedirs(out,exist_ok=True)
W,H=640,400;rng=np.random.default_rng(seed);Y,X=np.mgrid[0:H,0:W].astype(np.float32)
u=np.zeros((H,W),np.float32);v=u.copy();T=u.copy();S=u.copy()
kx=np.fft.rfftfreq(W)*2*np.pi;ky=np.fft.fftfreq(H)*2*np.pi;K=kx[None]**2+ky[:,None]**2;K[0,0]=1
src=np.zeros((H,W),np.float32)
base=np.interp(np.arange(W),np.arange(0,W+20,20),gaussian_filter(rng.random(W//20+1),.6));m=np.clip((np.abs(np.arange(W)-W/2)<W*.30)*(base-.25)*2.2,0,1)
def adv(f,bx,by,mode='constant'):return map_coordinates(f,[by,bx],order=1,mode=mode).astype(np.float32)
def flick(t):
    a=np.zeros(W)
    for k,(f,w) in enumerate(((.05,1.7),(.11,2.9),(.23,5.1))):a+=np.sin(np.arange(W)*f*1.3+t*w+k*2+seed)
    return np.clip(.62+.25*a,0,1.3)
damp=(.996*np.clip((np.arange(H))/50,0,1)**.3*np.clip((H-np.arange(H))/12,0.0,1))[:,None].astype(np.float32);t0=time.time();dt=1.0
for n in range(-150,N):
  for sub in range(2):
    t=(n*2+sub)/48
    row=m*flick(t)
    T[H-14:H-6]=np.maximum(T[H-14:H-6],row[None]*1.0);S[H-16:H-8]+=row[None]*.035
    v-=dt*(T*.21+S.clip(0,1)*.012);u+=dt*.003*S.clip(0,1)
    # vorticity confinement
    w=np.gradient(v,axis=1)-np.gradient(u,axis=0);a=np.abs(w);gy,gx=np.gradient(a);l=np.hypot(gx,gy)+1e-5
    u+=.22*gy/l*w;v-=.22*gx/l*w
    u+=gaussian_filter(rng.standard_normal((H,W)).astype(np.float32),5)*.5*(T>.05)
    U=np.fft.rfft2(u);V=np.fft.rfft2(v);div=1j*(kx[None]*U+ky[:,None]*V);p=-div/K
    u=np.fft.irfft2(U-1j*kx[None]*p,s=(H,W)).astype(np.float32);v=np.fft.irfft2(V-1j*ky[:,None]*p,s=(H,W)).astype(np.float32)
    u*=damp;v*=damp;v=np.clip(v-v.mean(),-10,10);u=np.clip(u-u.mean(),-5,5)
    bx=X-u*dt;by=Y-v*dt
    T=adv(T,bx,by);S=adv(S,bx,by);u,v=adv(u,bx,by,'nearest'),adv(v,bx,by,'nearest')
    T=np.maximum(T*.982-.0035,0);S=S*.9985
  if n>=0:
    h=np.clip(T,0,1);s=1-np.exp(-S*2.6)
    np.savez_compressed(f'{out}/{n+1:04d}.npz',h=(h*255).astype(np.uint8),s=(s*255).astype(np.uint8))
print('SEC',time.time()-t0)
