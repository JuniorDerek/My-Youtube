import subprocess,sys
from multiprocessing.pool import ThreadPool
from PIL import Image,ImageDraw
f,a,b,n,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
def g(i):
    t=a+(b-a)*i/n;p=subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-ss',str(t),'-i',f,'-frames:v','1','-vf','scale=240:180','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    m=Image.frombytes('RGB',(240,180),p) if len(p)==129600 else Image.new('RGB',(240,180));ImageDraw.Draw(m).text((4,4),str(int(t)),fill=(255,255,0));return m
o=Image.new('RGB',(1920,180*((n+7)//8)))
for i,m in enumerate(ThreadPool(4).map(g,range(n))):o.paste(m,(i%8*240,i//8*180))
o.save(out)
