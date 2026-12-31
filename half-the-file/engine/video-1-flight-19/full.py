import sys,os,subprocess,time,importlib
from kit import *
SCN=[(x[0],x[1],x[2]) for x in hook.SC[:-1]]+[(hook.SC[-1][0],hook.s_title,.6)]
for m in('p2','p3','p4','p5','p6','p7'):
    if os.path.exists(f'/tmp/v/src/{m}.py'):SCN+=getattr(importlib.import_module(m),'SC'+m[1])
SCN.sort(key=lambda s:s[0])
def frame(n):
    t=n/FPS;i=max(j for j,s in enumerate(SCN) if s[0]<=t);s0,fn,fd=SCN[i];fr=fn(t)
    if i and t-s0<fd:fr=Image.blend(SCN[i-1][1](t),fr,ez(t,s0,s0+fd))
    fr=ImageChops.multiply(fr,VIG);fr=ImageChops.add(fr,GR[n*3%5 if n%2 else (n*7+2)%5],1,-128)
    k=1-ez(t,TOTAL-1.4,TOTAL-.1)
    if t<.3:k=t/.3
    return fr if k>=1 else Image.blend(Image.new('RGB',(W,H)),fr,k)
NF=int(TOTAL*FPS);CH_=96
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[3:]];c=4;sh=Image.new('RGB',(c*480,((len(ts)+c-1)//c)*270));tm=[]
        for i,t in enumerate(ts):
            a=time.time();f=frame(int(t*FPS));tm.append((t,round(time.time()-a,2)));sh.paste(f.resize((480,270),Image.LANCZOS),(i%c*480,i//c*270));ImageDraw.Draw(sh).text((i%c*480+5,i//c*270+3),str(t),fill='yellow')
        sh.save(sys.argv[2],quality=88);print('slow',[x for x in tm if x[1]>.45])
    else:
        od='/tmp/v/full';os.makedirs(od,exist_ok=True);todo=[int(x) for x in sys.argv[2:]] or range((NF+CH_-1)//CH_);n=4;ps=[]
        q=os.pipe();os.write(q[1],b''.join(int(c).to_bytes(2,'big') for c in todo));os.close(q[1])
        for w in range(n):
            pid=os.fork()
            if pid==0:
                while True:
                    b=os.read(q[0],2)
                    if len(b)<2:break
                    c=int.from_bytes(b,'big');o=f'{od}/c{c:03d}.mp4'
                    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-threads','1','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-g','48',o+'.part.mp4'],stdin=subprocess.PIPE)
                    for k in range(c*CH_,min(NF,(c+1)*CH_)):p.stdin.write(frame(k).tobytes())
                    p.stdin.close()
                    if p.wait()==0:os.rename(o+'.part.mp4',o)
                os._exit(0)
            ps.append(pid)
        print('failed',[p for p in ps if os.waitpid(p,0)[1]],flush=True)
