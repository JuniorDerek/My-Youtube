# vertical Short cut from the Cyclops opening. Times v = seconds in the Part 1 recording.
import sys;sys.path.insert(0,'/tmp/sh')
from hook2v import *
import hook2v as H2
SEG=[(2.02,26.80),(30.22,42.30),(42.95,53.95),(61.75,70.90)];TOT=sum(b-a for a,b in SEG)
SIL=[(1.562,2.143),(6.037,6.617),(7.773,8.669),(11.446,12.388),(13.645,14.552),(15.488,16.212),(17.078,17.778),(19.266,19.99),(20.525,21.501),(22.166,22.525),(26.643,27.762),(29.489,30.361),(31.21,31.64),(32.347,33.387),(34.475,35.309),(36.294,36.926),(37.691,38.324),(38.858,39.497),(40.585,40.772),(42.053,43.056),(47.581,48.031),(49.142,49.578),(50.302,51.247),(52.118,52.596),(53.764,54.517),(60.991,61.887),(63.903,64.233),(64.685,64.882),(65.581,66.248),(67.645,68.266)]
w_,s_=json.load(open('/mnt/project-files/mystery/video-2-uss-cyclops/source/align/p1.json'))[:2]
def st(s,p):
    for a,b in SIL:
        if (a-.45 if p[-1] in '.,:' else a-.02)<=s<b:return b
    return s
WD=[({'shell':'she\u2019ll','isnt':'isn\u2019t','Its':'It\u2019s','sinking.':'sinking.'}.get(w,w),st(s,p)) for w,s,p in zip(w_,s_,['x']+w_[:-1])]
HIDE=[(16.1,21.4),(24.1,26.9),(35.2,39.45),(51.1,54.0)]
# phrase captions, words land as they are spoken
GR=[];cur=[]
for i,(w,t) in enumerate(WD):
    if not any(a<=t<b for a,b in SEG) or any(a<=t<b for a,b in HIDE):
        if cur:GR.append(cur);cur=[]
        continue
    if cur and (t-cur[-1][1]>1.2 or sum(len(x[0])+1 for x in cur)+len(w)>19 or cur[-1][0][-1] in '.,:'):GR.append(cur);cur=[]
    cur.append((w,t))
if cur:GR.append(cur)
def caption(im,v):
    g=None
    for i,q in enumerate(GR):
        if q[0][1]<=v:g=(i,q)
    if not g:return
    i,q=g;end=q[-1][1]+1.05
    if i+1<len(GR):end=min(end,GR[i+1][0][1])
    if v>=end:return
    f=F('LeagueGothic',118);sp=26;ws=[w.upper().rstrip(',') for w,_ in q];L=sum(f.getlength(x) for x in ws)+sp*(len(ws)-1);x=525-L/2;y=1395
    n=sum(1 for _,t in q if v>=t-.02)
    m=Image.new('L',(W//4,H//4));d=ImageDraw.Draw(m);xx_=x
    for s in ws[:n]:d.text((xx_/4,y/4),s,font=F('LeagueGothic',30),fill=255,anchor='ls',stroke_width=3);xx_+=f.getlength(s)+sp
    im.paste((0,0,0),(0,0),m.filter(ImageFilter.GaussianBlur(3)).point(lambda q:min(225,q*2)).resize((W,H),Image.BICUBIC));xx_=x
    for s in ws[:n]:txt(im,(xx_,y),s,f,BONE);xx_+=f.getlength(s)+sp
def mid(im,y,s,sz,v,t,col=BONE,sp=5,tr=6,fn='LeagueGothic'):
    f=F(fn,sz);L=f.getlength(s)+(tr*(len(s)-1) if tr else 0);txt(im,(525-L/2,y),s,f,col,A(v,t,sp),tr=tr)
def fit(m,cx,k,cy=.5):   # k = share of the photo height in the frame
    h=m.height*k;w=h*W/H;return cam(m,min(max(cx*m.width,w/2),m.width-w/2),min(max(cy*m.height,h/2),m.height-h/2),w)
CV=[]
def hull(amp,w,cx,cy):
    if not CV:c=Image.new('RGB',(3890,5400),PC);c.paste(PLAN,(0,2300),PA);CV.append(c)
    h=w*H/W;x0,y0=cx-w/2,cy-h/2;M=[];n=48;f=lambda x:amp*(1-((x-1960)/1800)**2*1.9)
    for i in range(n):
        a,b=i*W//n,(i+1)*W//n;xa,xb=x0+a*w/W,x0+b*w/W;ya,yb=f(xa),f(xb);M.append(((a,0,b,H),(xa,2300+y0-ya,xa,2300+y0+h-ya,xb,2300+y0+h-yb,xb,2300+y0-yb)))
    im=CV[0].transform((W,H),Image.MESH,M,Image.BICUBIC);im=ImageChops.multiply(im,Image.new('RGB',(W,H),(236,222,196)));return ImageEnhance.Contrast(im).enhance(1.25),lambda x,y:((x-x0)*W/w,(y+f(x)-y0)*H/h)
def sea(n,br):return tone(ImageEnhance.Brightness(ImageOps.autocontrast(cam(Image.open(f'/tmp/c2/fm/sea/{max(1,int(n)):03d}.jpg').convert('L'),960,540,607).filter(ImageFilter.GaussianBlur(2)),1)).enhance(br))
def waves(im,v,a,y=1165,s=60):
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m);L=[(x,y-s*swell(v)*math.cos((x-540)/540*1.7)+7*math.sin(x/47+v*2.2)) for x in range(-10,W+20,10)]
    for k in range(6):d.line([(x,q+k*(24+6*k)) for x,q in L],fill=int(a*(210-34*k)),width=6-k//2,joint='curve')
    im.paste((44,66,78),(0,0),m)
def scene(v):
    if v<5.95:
        u=v-2.02;im=shade(tone(fit(P['stern'],.36+.075*u,.98-.03*u,.5)),'b',.6);mid(im,470,'1918',330,v,2.05,RED,sp=9);return im
    if v<12.35:
        u=v-5.95;im,p=hull(110*swell(v)*1.15,2100-60*u,1960,330);waves(im,v,e((v-6.75)/.7));return im
    if v<16.15:
        u=v-12.35;return shade(tone(fit(P['bow'],.34+.05*u,.97-.03*u,.5)),'b',.6)
    if v<19.93:
        im=black();f=F('CaslonI',128);txt(im,(170,760),'\u201cSon,',f,a=A(v,16.2,5));txt(im,(170,930),'she\u2019ll last',f,a=A(v,17.78,5));txt(im,(170,1100),'as long as',f,a=A(v,18.36,5));txt(im,(170,1270),'we do.\u201d',f,a=A(v,18.84,5));return im
    if v<21.42:im=black();mid(im,900,'HE WAS',330,v,19.99,sp=12);mid(im,1230,'RIGHT.',330,v,20.18,sp=12);return im
    if v<24.42:
        u=v-21.42;im,p=mapv(-61.0+.2*u,16.9+.1*u,1000-35*u);b=p(-59.55,13.17);dot(im,b,16,RED,A(v,22.55))
        if v>22.6:dash(im,[p(*q) for q in RT[:max(2,int(60*e((v-22.75)/2.6)))]],RED,9)
        f=F('LeagueGothic',130);txt(im,(b[0]-f.getlength('BARBADOS')-34,b[1]+46),'BARBADOS',f,INK,A(v,23.69,5));return im
    if v<26.9:
        u=v-24.42;im=Image.new('RGB',(W,H),(17,15,13));card(im,P['cra'],330-4*u,560,440,3-.3*u);card(im,P['mer'],740+4*u,640,400,-3+.3*u);mid(im,1330,'306',400,v,25.44,sp=6,tr=10);mid(im,1430,'people on board',76,v,25.8,tr=0,fn='CaslonI');return im
    if v<35.2:
        u=v-30.22;im,p=mapv(-67.0,27.6,2120-22*u);b=p(*R0[0]);g=p(*R0[-1]);gone=e((v-33.5)/.9);dash(im,[p(*q) for q in RT[:max(2,int(240*e((v-30.45)/1.7)))]],RED,8,1-gone);dot(im,b,15,RED);dot(im,g,15,INK,A(v,31.0))
        f=F('Caslon',56,700);txt(im,(b[0]-24,b[1]+66),'Barbados',f,INK,1,'ms');txt(im,(g[0]+26,g[1]-22),'Baltimore',f,INK,A(v,31.0));txt(im,(560,800),'NINE DAYS',F('LeagueGothic',150),INK,A(v,31.7,6)*(1-gone),tr=4);return im
    if v<39.45:
        im=sea(250+(v-35.2)*24,.5)
        for s,t0,y in(('NO CALL FOR HELP',35.31,760),('NO LIFEBOAT',36.93,980),('NO BODY',38.32,1200)):
            if v>=t0:txt(im,(120,y),s,F('LeagueGothic',172),a=min(1,(v-t0)*12+.3),tr=3)
        return im
    if v<42.6:
        im=sea(420+(v-39.45)*24,.62);return Image.blend(im,black(),e((v-41.5)/1.0)*.85)
    if v<49.5:
        u=v-42.95;z=e((v-45.0)/1.7);im,p=mapv(-60.2-8.0*z,16.0+12.0*z,900+1180*z);b=p(-59.55,13.17);g=p(-77.04,38.9);dot(im,b,16-2*z,RED);f=F('Caslon',58,700);txt(im,(b[0]-20,b[1]+70),'Barbados',f,INK,A(v,44.48),'ms')
        k=e((v-45.25)/1.2)
        if k>.02:dash(im,[p(-59.55-17.49*q+2.8*math.sin(math.pi*q),13.17+25.73*q) for q in np.linspace(0,k,60)],RED,7,on=6,off=11)
        dot(im,g,15,INK,A(v,45.4));txt(im,(g[0]+28,g[1]-22),'Washington',f,INK,A(v,45.4));return im
    if v<54.2:return tel(v)
    if v<66.15:
        u=v-61.75;im=tone(cam(SHIP,1500+170*u,1010,1160));return Image.blend(im,sea(150+u*24,.55),e((v-64.6)/1.3))
    if v<69.3:
        im,p=hull(60*math.sin((v-66.1)*1.9),2000-60*(v-66.1),2080,330);k=e((v-66.6)/1.0);c=p(2080,520);m=Image.new('L',(W,H));q=[]
        for i in range(int(150*k)):
            t=-2.2+i/150*6.9;g=1+.035*math.sin(t*1.7+1)+.012*i/150;q.append((c[0]+400*g*math.cos(t),c[1]+230*g*math.sin(t)))
        if len(q)>2:ImageDraw.Draw(m).line(q,fill=235,width=13,joint='curve')
        im.paste(RED,(0,0),m);return im
    im=sea(90+(v-69.3)*24,.55);mid(im,950,'USS CYCLOPS',215,v,69.35,sp=8,tr=8);mid(im,1060,'The full story is on Half The File',54,v,69.6,sp=6,tr=0,fn='CaslonI');return im
PG=[]
def tel(v):
    if not PG:
        p=Image.new('RGB',(1500,2400),PAPER);r=np.random.default_rng(1);n=Image.fromarray((r.standard_normal((150,94))*9+128).clip(0,255).astype('u1')).resize(p.size,Image.BICUBIC);PG.append(ImageChops.overlay(p,Image.merge('RGB',[n]*3)))
    p=PG[0].copy();d=ImageDraw.Draw(p);f=F('Courier',140);r=np.random.default_rng(3)
    for row,s,t,du in((0,'I FEAR',51.25,.35),(1,'FATE',51.64,.3),(2,'WORSE THAN',52.6,.5),(3,'SINKING',53.24,.4)):
        for c,ch in enumerate(s):
            q=int(r.integers(0,34));a,b=r.normal(0,1.5),r.normal(0,3)
            if v>=t+du*c/len(s):d.text((270+c*92+a,760+row*230+b),ch,font=f,fill=(36+q,31+q,29+q))
    u=v-49.5;im=cam(p.rotate(-2.6+.2*u,Image.BICUBIC,fillcolor=PAPER),760,1180,1240-12*u)
    txt(im,(525,1560),'Recreation of the consul\u2019s message, 1918',F('CaslonI',38),(70,58,46),1,'ms');return im
def vt(t):
    for a,b in SEG:
        if t<b-a:return a+t
        t-=b-a
    return SEG[-1][1]
def fr2(i):
    v=vt(i/24);im=scene(v);caption(im,v);return finish(im,i)
N=int(TOT*24)
def still(a):fr2(int(a[1])).resize((270,480),Image.LANCZOS).save(f'/tmp/sh/s{a[0]:02d}.png')
def chunk(k,m):
    a,b=N*k//m,N*(k+1)//m;p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-threads','1',f'/tmp/sh/c{k:02d}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b):p.stdin.write(fr2(i).tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__':
    if sys.argv[1]=='s':
        q=[int(N*(i+.5)/28) for i in range(27)]+[N-6]
        with Pool(4) as p:p.map(still,list(enumerate(q)))
        o=Image.new('RGB',(270*14//1,960))
        for i in range(28):o.paste(Image.open(f'/tmp/sh/s{i:02d}.png'),(i%14*270,i//14*480))
        o.save('/tmp/sh/sheet.png');print(TOT,N,[[w for w,_ in g] for g in GR])
    else:chunk(int(sys.argv[1]),int(sys.argv[2]))
