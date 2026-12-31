import sys;from kit2 import *
t=lambda s,k=0:T(6,s,k)
def a0(v,u,d):
    im=seaf(u,250,.55);mid(im,'23 YEARS LATER',t('twenty three'),v,640,290);return im
JU=(0,.09,1,1)
def a1(v,u,d):im=pic(G('h81339',(0,.05,1,.88)),u,d,(.62,.55,.95),(.62,.45,.72),'b',.5);tag(im,'Sister ship USS Jupiter being finished, 1912');return im
def a2(v,u,d):im=pic(G('h52366',(0,.05,1,.72)),u,d,(.5,.5,1),(.55,.45,.76),'b',.55);tag(im,'Sister ship USS Jupiter, 1914');return im
def lostship(m,nm,t1,t2,u,d,v,a,b,ex=()):
    im=pic(m,u,d,a,b,'b',.75);im=Image.blend(im,seaf(u,300,.55),e((v-t2)/1.5));big(im,nm,t1,v,sz=220,y=900);return im
def a3(v,u,d):
    im=lostship(G('proteus',(0,.12,1,1),'wm'),'PROTEUS',t('the Proteus'),t('She disappeared'),u,d,v,(.5,.55,1),(.48,.55,.74));big(im,'NOVEMBER 1941',t('November'),v,118,240,110);small(im,'58 people on board',t('fifty eight'),v,118,975,60);return im
def a4(v,u,d):
    im=lostship(G('nereus',(0,.05,.99,1),'wm'),'NEREUS',t('the Nereus'),t('She disappeared',1),u,d,v,(.5,.45,1),(.56,.42,.76));small(im,'The same kind of cargo',t('same kind'),v,118,975,60);small(im,'Everyone lost',t('everyone'),v,118,1040,54,(214,96,78));return im
def a5(v,u,d):
    im=Image.new('RGB',(W,H),(17,15,13));t0=t('Three sister')
    for i,(m,nm,an) in enumerate(((SHIP.resize((950,515)).crop((40,30,910,480)),'CYCLOPS',1.6),(G('proteus',(.05,.30,.98,.92),'wm'),'PROTEUS',-1.2),(G('nereus',(0,.08,.99,.80),'wm'),'NEREUS',1.4))):
        k=A(v,t0+i*.42,3);g=e((v-t('All gone')-i*.4)/.6);x=345+i*615
        if k>0:
            o=im.copy();card(o,m,x,480+40*(1-k),500,an,20);im=Image.blend(im,o,k*(1-.86*g));txt(im,(x,760),nm,F('LeagueGothic',100),BONE,k*(1-.7*g),'ms')
    if v>t('All carrying'):ctext(im,930,'ALL CARRYING HEAVY ORE',F('LeagueGothic',120),(214,70,50),A(v,t('heavy ore'),4)*(1-e((v-t('All gone'))/.4)),5)
    if v>t('without'):ctext(im,930,'No confirmed trace',F('CaslonI',84),BONE,A(v,t('confirmed'),4))
    return im
def a6(v,u,d):im=F_('destr',u,d,.8);im=shade(im,'b',.5);big(im,'SUBMARINES?',t('submarines'),v);tag(im,'Film of another ship, 1919');return im
def a7(v,u,d):
    q=e((v-t('inside the'))/1.4);im,p=ship2(0,3600-1300*q,1960+100*q,390+20*q);big(im,'ADMIRAL VAN DEURS',t('admiral'),v,110,200,150,INK);return im
_r=[]
def RUST():
    if not _r:
        r=np.random.default_rng(11);a=sum(np.asarray(Image.fromarray((r.random((H//q+1,W//q+1))*255).astype('u1')).resize((W,H),Image.BICUBIC),float)*w for q,w in((90,.42),(34,.28),(11,.18),(4,.12)));a=(a-a.min())/(a.max()-a.min());a*=.72+.28*np.exp(-((np.arange(W)-960)/430)**2)[None];_r.append(Image.fromarray((a/a.max()*255).astype('u1')))
    return _r[0]
def beam(im,k,crack=0,y=640,x0=150,x1=1770):
    r=np.random.default_rng(4);n=90;X=np.linspace(x0,x1,n);bt=np.convolve(r.random(n+8),np.ones(5)/5,'same')[4:-4];pit=np.convolve(r.random(n+8)**4,np.ones(3)/3,'same')[4:-4];pr=np.exp(-((X-960)/330)**2);w_=1-k*(.30+.42*bt+.5*pit)*(.45+.55*pr)
    def sh(g,f):
        for s in(-1,1):
            yy0=y+s*150;th=46*np.clip(w_,.12,1);g.polygon([(x,yy0-s*z/1+0) for x,z in zip(X,th)]+[(x,yy0+s*20) for x in X[::-1]],fill=f)
        web=[(x,y-108) for x in X]+[(x,y+108) for x in X[::-1]];
    m=Image.new('L',(W,H));g=ImageDraw.Draw(m);g.rectangle([x0,y-112,x1,y+112],fill=70);sh(g,235)
    for x in range(x0+40,x1,78):
        for s in(-1,1):g.ellipse([x-9,y+s*162-9,x+9,y+s*162+9],fill=60)
    im.paste(INK,(0,0),m);b=np.random.default_rng(11);rm=RUST()
    rm=rm.point(lambda z:int(max(0,min(205,(z-255*(1-.62*min(1,k)))*4.2))))
    im.paste((142,70,36),(0,0),ImageChops.multiply(rm,Image.eval(m,lambda z:255 if z>30 else 0)))
def a8(v,u,d):
    im=paperbg(v,1130,600,2130-8*u);beam(im,.95*e((v-t('eat away')+.2)/4.2));
    if v>t('long steel'):small(im,'The long steel beams that held her together',t('long steel'),v,150,900,62,INK)
    small(im,'Years of coal',t('years of'),v,150,330,84,RED);tag(im,'Illustration',(86,74,62));return im
def a9(v,u,d):im=pic(G('h99778',(0,.05,1,1)),u,d,(.5,.55,.95),(.5,.52,.72),'b',.5);big(im,'OUTSIDE: FINE',t('looks fine'),v);tag(im,'Similar ship, USS Orion');return im
def a10(v,u,d):im=paperbg(v,1130,600,2130-26*u);beam(im,.95+.3*e((v-t('getting'))/2));big(im,'INSIDE: THINNER',t('thinner'),v,150,960,160,RED);tag(im,'Illustration',(86,74,62));return im
def a11(v,u,d):im=F_('offs2',u,d,.6,z=.1) if 0 else pic(P['bow'],u,d,(.60,.55,.70),(.66,.56,.50),'b',.55,.8);return im
def sw(v,t0,f=2.25):return e((v-t0)/.7)*math.sin((v-t0)*f)
def a12(v,u,d):
    t0=t('watched');im,p=ship2(62*sw(v,t0),3620-26*u,1960,430);waves(im,v,840,e((v-t0)/.7),46);return im
def a13(v,u,d):im=F_('offs',u,d,1.,k=.7);big(im,'CONRAD NERVIG',t('Conrad'),v);tag(im,'Film of other officers, 1919');return im
def a14(v,u,d):im=F_('pace2',u,d,.8,sh='l',k=.8);big(im,'WORLEY',t('was Worley')+.15,v,y=560,sz=220);tag(im,'Film of a different officer, 1919');return im
def a15(v,u,d):im=F_('rcoast',u,d,.85);tag(im,'Near Rio, filmed about 1921');return im
def a16(v,u,d):
    im=Image.new('RGB',(W,H),(17,15,13));card(im,P['cra'],620-8*u,540,560,2.2-.2*u);card(im,P['mer'],1310+8*u,540,540,-2+.2*u);tag(im,'Earnest Crammer and Roy Merriam, lost on the Cyclops');return im
def a17(v,u,d):
    k=e((v-t('A cargo'))/1.2);o=e((v-t('And the open'))/.8);bk=e((v-t('broke in')-D_)/1.5)**1.4;am=(8+26*k)*(1+.5*math.sin(v*1.7))+40*o*math.sin((v-t('And the open'))*2.3)
    im,p=ship2(am if bk<=0 else 0,3650-9*u,1960,350+(30*math.sin(v*1.5)*o if bk<=0 else 0),k,bk)
    if o>0:waves(im,v,905,o,52,2.3)
    for i,(s,t0) in enumerate((('WORN STEEL',t('wearing')),('HEAVY CARGO',t('cargo',1)),('ONE ENGINE',t('One working')),('OPEN SEA',t('And the open')+.3))):
        if v>t0:txt(im,((110,540,1010,1420)[i],180),s,F('LeagueGothic',104),INK if i<3 else RED,A(v,t0+D_,5),tr=2)
    return im
def a18(v,u,d):
    im=F_('rough',u,d,.55);big(im,'NO TIME FOR A MESSAGE',t('No time'),v,150,520,170,sp=9);big(im,'NO TIME FOR THE BOATS',t('No time',1),v,150,710,170,sp=9);return im
def a19(v,u,d):
    im=seaf(u,60,.62)
    for s,t0,y in(('WEAK STEEL',t('weak steel'),400),('HEAVY ORE',t('heavy ore',1),600),('ROUGH SEAS',t('rough seas'),800)):big(im,s,t0,v,200,y,195,sp=8)
    small(im,'The most likely cause, say the Navy\u2019s historians',t('most likely'),v,208,890,58);return im
def a20(v,u,d):
    im=black();mid(im,'MOST LIKELY.',t('Most likely',1),v,500,230);mid(im,'NOT PROVEN.',t('Not proven'),v,790,230,(206,52,36));return im
other(globals(),'a18')
S=[(-9,a0),(t('The Cyclops')-.05,a1),(t('built to a')-.05,a2),(t('In November')-.05,a3),(t('A few')-.05,a4),(t('Three sister')-.05,a5),(t('There was')-.05,a6),(t('But an')-.05,a7),(t('He said')-.05,a8),(t('From the')-.05,a9),(t('On the inside')-.05,a10),(t('And someone')-.05,a11),(t('Remember')-.05,a12),(t('That was')-.05,a13),(t('The captain')-.05,a14),(t('Nervig got')-.05,a15),(t('The others')-.05,a16),(t('Now put')-.05,a17),(t('No time')-.05,a18),(t("The Navy's")-.05,a19),(t('Most likely',1)-.05,a20)]
scene=lambda v:pick(S,v)
scene.shots=S;LEN=111.4
if __name__=='__main__':render(6,scene,LEN,sys.argv)
