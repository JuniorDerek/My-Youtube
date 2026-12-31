"""Half The File: profile picture and banner. Run: python3 brand.py <out dir>"""
import json,math,random,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
OUT=sys.argv[1]
BG=(7,12,21);INK=(236,231,219);AMB=(236,168,64);DIM=(128,140,156)
FD='/usr/share/fonts/'
LAND='/mnt/project-files/mystery/video-1-flight-19/video/source/ne_10m_land.geojson'
def F(n,s):return ImageFont.truetype(FD+{'x':'opentype/inter/Inter-ExtraBold.otf','m':'opentype/inter/InterDisplay-Medium.otf','mono':'truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'}[n],s)
def tear(x,y0,y1,n,amp,seed,lean=0):
    r=random.Random(seed);P=[]
    for i in range(n+1):
        u=i/n;P.append((x+lean*(.5-u)+(amp if i%2 else -amp)*r.uniform(.55,1),y0+(y1-y0)*u))
    return P
def page(w,h,seed,teeth=9,lines=9,simple=False,aa=3,lw=None):
    """a page torn down the middle: left half is paper, right half only a dashed amber outline"""
    W,H=w*aa,h*aa;pad=int(w*.12)*aa;im=Image.new('RGBA',(W+2*pad,H+2*pad),(0,0,0,0));d=ImageDraw.Draw(im)
    lw=(lw or max(2,w//70))*aa;ox=oy=pad;T=tear(ox+W*.52,oy,oy+H,teeth,W*.045,seed,W*.12)
    # missing half
    c=W*.2;pts=[T[0],(ox+W-c,oy),(ox+W,oy+c),(ox+W,oy+H),T[-1]];dash=lw*(3.2 if simple else 4)
    for a,b in zip(pts,pts[1:]):
        L=math.dist(a,b);n=max(1,round(L/(dash*1.75)));s=L/n
        for i in range(n):
            u,v=(i*s+s*.22)/L,min(1,(i*s+s*.22+dash)/L);p=[(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k) for k in(u,v)];d.line(p,fill=AMB+(255,),width=lw)
    # the half we have
    m=Image.new('L',im.size);ImageDraw.Draw(m).polygon([(ox,oy)]+T+[(ox,oy+H)],fill=255)
    half=Image.new('RGBA',im.size,INK+(255,));e=ImageDraw.Draw(half);r=random.Random(seed+5);y=oy+H*(.22 if simple else .13);st=H*(.56 if simple else .76)/(lines-1)
    for i in range(lines):
        t=H*(.07 if simple else .022);x=ox+W*.1
        if simple:e.rectangle([x,y-t/2,ox+W*(.72 if i else .34),y+t/2],fill=(20,28,42))
        else:
            while x<ox+W*.7:
                l=W*r.uniform(.05,.17);k=r.random()<.2
                e.rectangle([x,y-t*(1 if k else .5),x+l,y+t*(1 if k else .5)],fill=(16,22,34) if k else (150,146,138));x+=l+W*.025
        y+=st
    im.paste(half,(0,0),m);ImageDraw.Draw(im).line(T,fill=AMB+(255,),width=int(lw*1.25),joint='curve')
    return im.resize((im.width//aa,im.height//aa),Image.LANCZOS)
def glow(fr,c,r,col,k):
    w,h=fr.width//8,fr.height//8;g=Image.new('L',(w,h));x,y,q=c[0]/8,c[1]/8,r/8;ImageDraw.Draw(g).ellipse([x-q*.5,y-q*.5,x+q*.5,y+q*.5],fill=int(255*k));fr.paste(col,(0,0),g.filter(ImageFilter.GaussianBlur(q*.4)).resize(fr.size,Image.BICUBIC))
def icon():
    S=1600;fr=Image.new('RGB',(S,S),BG);glow(fr,(S*.5,S*.5),1300,(38,66,96),.95)
    p=page(880,1090,4,5,3,True,lw=46).rotate(5,Image.BICUBIC,expand=True)
    x,y=(S-p.width)//2,(S-p.height)//2
    s=Image.new('L',(S,S));s.paste(p.getchannel('A'),(x+16,y+30));fr.paste((2,5,10),(0,0),s.filter(ImageFilter.GaussianBlur(26)).point(lambda v:int(v*.7)))
    fr.paste(p,(x,y),p);return fr.resize((800,800),Image.LANCZOS)
def banner():
    W,H=2560,1440;fr=Image.new('RGB',(W,H),BG);k=W/300;ky=k*1.18
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
    for g in json.load(open(LAND))['features']:
        g=g['geometry']
        for poly in([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
            q=[((a[0]+20)*k+W/2,(22-a[1])*ky+H/2) for a in poly[0][::4]]
            if len(q)>3:d.polygon(q,fill=255)
    d=ImageDraw.Draw(fr)
    for i in range(0,W,160):d.line([(i,0),(i,H)],fill=(14,23,37),width=2)
    for i in range(80,H,160):d.line([(0,i),(W,i)],fill=(14,23,37),width=2)
    fr.paste((40,60,82),(0,0),m.point(lambda v:int(v*.42)))
    glow(fr,(W/2,H/2),1500,(5,9,16),.9)
    for cx,cy,w,a,s in((330,235,300,-9,11),(420,1215,310,7,23),(960,215,250,5,31),(1580,1235,260,-6,47),(2200,235,300,8,59),(2150,1215,300,-7,61),(205,735,240,4,71),(2370,725,235,-4,83)):
        p=page(w,int(w*1.3),s).rotate(a,Image.BICUBIC,expand=True);x,y=cx-p.width//2,cy-p.height//2
        q=Image.new('L',(W,H));q.paste(p.getchannel('A'),(x+10,y+18));fr.paste((2,5,10),(0,0),q.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.7)))
        p.putalpha(p.getchannel('A').point(lambda v:int(v*.8)));fr.paste(p,(x,y),p)
    d=ImageDraw.Draw(fr);f=F('x',186);a,b='HALF THE ','FILE';w=f.getlength(a+b);x=W/2-w/2;y=H/2-38
    d.text((x,y),a,font=f,fill=INK,anchor='lm');d.text((x+f.getlength(a),y),b,font=f,fill=AMB,anchor='lm')
    d.text((W/2,H/2+118),'Every famous mystery has a missing half.',font=F('m',62),fill=INK,anchor='mm')
    print('wordmark width',w,'(safe 1544)');return fr
if __name__=='__main__':
    i=icon();b=banner();i.save(OUT+'/profile-picture.png');b.save(OUT+'/banner.png')
    # check sheet: circle crops at real sizes, phone (safe) crop, desktop strip, TV
    o=Image.new('RGB',(1600,1500),(24,24,24));x=20
    for s in(400,176,98,48,32):
        c=Image.new('L',(s*4,s*4));ImageDraw.Draw(c).ellipse([0,0,s*4,s*4],fill=255);o.paste(i.resize((s,s),Image.LANCZOS),(x,20),c.resize((s,s)));x+=s+30
    o.paste(b.crop((508,508,2052,931)).resize((720,197),Image.LANCZOS),(860,200))
    o.paste(b.crop((0,508,2560,931)).resize((1560,258),Image.LANCZOS),(20,440))
    o.paste(b.resize((1360,765),Image.LANCZOS),(20,715));o.save('/tmp/b/check.png')
