import sys;from kit2 import *
t=lambda s,k=0:T(2,s,k)
def a0(v,u,d):
    im=pic(SHIP,u+.6,d+.6,(.52,.5,.98),(.5,.5,.80),'b',.85);big(im,'U.S.S. CYCLOPS',t('U S S'),v);return im
def a1(v,u,d):return F_('smoke',u,d,1.0)
def a2(v,u,d):
    im=pic(G('h76012',(0,.08,1,1)),u,d,(.5,.6,.98),(.62,.42,.72),'l',.8);big(im,'A COLLIER',t('collier'),v,y=520);small(im,'A floating coal station',t('a floating'),v,y=585);tag(im,'USS Cyclops refuelling a battleship at sea, 1914');return im
def a3(v,u,d):im=pic(G('i05827',(0,.07,1,.9),'wm'),u,d,(.5,.45,.95),(.42,.35,.72),'b',.35);tag(im,'A Navy collier unloading coal, 1910s');return im
def a4(v,u,d):
    im,p=ship2(0,3990-30*u,1945,470);k=e((v-t('five hundred'))/1.1);l,r=p(75,700)[0],p(3820,700)[0];y=p(0,740)[1]+60;c=(l+r)/2;q=(r-l)/2*k
    if k>.01:inkdraw(im,lambda g:(g.line([(c-q,y),(c+q,y)],fill=230,width=4),g.line([(c-q,y-26),(c-q,y+26)],fill=230,width=4),g.line([(c+q,y-26),(c+q,y+26)],fill=230,width=4)),RED)
    if v>t('forty feet'):ctext(im,y+190,'540 FEET',F('LeagueGothic',170),INK,A(v,t('forty feet'),5),5)
    return im
def a5(v,u,d):return pic(G('proteus',(0,.2,1,1),'wm') if 0 else P['stern'],u,d,(.70,.40,.62),(.52,.40,.70),'b',.4)
def a6(v,u,d):im=F_('line',u,d,.95);big(im,'JANUARY 1918',t('January'),v);tag(im,'American sailors, about 1917');return im
def a7(v,u,d):im=pic(G('h90445',(0,.08,1,.78)),u,d,(.5,.5,1),(.52,.5,.86),'b',.4);tag(im,'The coal pier at Norfolk, with a similar ship, USS Orion');return im
def a8(v,u,d):
    im,p=map2(-54,9.4,6420-20*u);k=e((v-t('and carried'))/2.0);dash(im,[p(*q) for q in part(SOUTH,k)],RED,7);lab(im,p(-76.1,36.9),'Norfolk',t('Virginia'),v,'l');lab(im,p(-43.1,-22.9),'Brazil',t('Brazil'),v,'l');return im
def a9(v,u,d):return F_('horiz',u,d,.8,z=.08)
def a10(v,u,d):im=F_('rwater',u,d,.95);big(im,'RIO DE JANEIRO',t('Rio'),v);tag(im,'Rio de Janeiro, filmed about 1921');return im
def a11(v,u,d):
    k=e((v-t('filled'))/2.2);im,p=ship2(6*k,3000-110*u,2150,430,k);txt(im,(110,190),'MANGANESE ORE',F('LeagueGothic',150),INK,A(v,t('manganese'),4),tr=5);small(im,'Used to make steel',t('used to make'),v,114,252,46,INK);return im
def hold(g,x,y,w,h):g.line([(x,y),(x,y+h),(x+w,y+h),(x+w,y)],fill=245,width=9)
def a12(v,u,d):
    im=paperbg(v,1130,600,2130-14*u);y,h,w=300,430,520
    def f(g):hold(g,300,y,w,h);hold(g,1100,y,w,h)
    inkdraw(im,f);r=np.random.default_rng(2)
    for x,nm,t0,lev in((300,'COAL',t('coal',2),1.),(1100,'ORE',t('ore',1),.38)):
        k=e((v-t0-D_)/.9)
        if k>0:
            hh=(h-14)*lev*k;top=[(x+6+i*(w-12)/20,y+h-6-hh+r.integers(-9,10)) for i in range(21)];inkdraw(im,lambda g:g.polygon([(x+6,y+h-6)]+top+[(x+w-6,y+h-6)],fill=235),(74,66,60) if nm=='COAL' else (96,44,30))
            txt(im,(x+w/2,y+h+150),nm,F('LeagueGothic',130),INK,A(v,t0,5),'ms')
    if v>t('much heavier'):ctext(im,985,'The same weight',F('CaslonI',56),RED,A(v,t('much heavier'),4))
    return im
def a13(v,u,d):
    im=paperbg(v,1130,600,2130-9*u);X,Y,w,h=560,250,800,470;over=v>=t('too heavy');cl=v<t('Fill',1)
    r=np.random.default_rng(7);k=e((v-t('clothes'))/1.2) if cl else e((v-t('rocks'))/.9)
    if cl and k>0:
        n=7;C_=[(120,96,80),(168,150,122),(88,94,98),(150,120,96),(110,104,92),(178,162,136),(96,82,74)]
        for i in range(n):
            q=max(0,min(1,k*n-i));yy1=Y+h-14-(i+1)*64;m=Image.new('L',(W,H))
            for j in range(3):ImageDraw.Draw(m).rounded_rectangle([X+22+j*254,yy1,X+22+j*254+244,yy1+58],20,fill=int(255*q))
            im.paste(C_[i],(0,0),m);inkdraw(im,lambda g:[g.line([(X+22+j*254+20,yy1+30),(X+22+j*254+224,yy1+30)],fill=int(120*q),width=3) for j in range(3)])
    if not cl and k>0:
        for i in range(15):
            q=max(0,min(1,k*3-i/7));cx=X+75+(i%8)*92+(46 if i>7 else 0);cy=Y+h-62-(88 if i>7 else 0)-(1-q)*260;ang=np.sort(r.random(8)*6.28);pts=[(cx+(50+r.integers(-8,8))*math.cos(z),cy+(44+r.integers(-7,7))*math.sin(z)) for z in ang]
            m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon(pts,fill=int(255*min(1,q*3)));im.paste((96-i%3*10,90-i%3*10,84-i%3*9),(0,0),m);inkdraw(im,lambda g:g.line(pts+[pts[0]],fill=int(230*min(1,q*3)),width=5))
    a=A(v,t('suitcase')-.25,4)
    inkdraw(im,lambda g:(g.rounded_rectangle([X,Y,X+w,Y+h],34,outline=int(245*a),width=11),g.rounded_rectangle([X+300,Y-78,X+500,Y+10],26,outline=int(245*a),width=13)))
    # the scale
    sy=Y+h+22;c=(960,sy+215);ld=.28*k if cl else .28+.72*e((v-t('too heavy'))/.6);inkdraw(im,lambda g:(g.rounded_rectangle([X-40,sy,X+w+40,sy+26],10,fill=int(235*a)),g.arc([c[0]-170,c[1]-170,c[0]+170,c[1]+170],180,360,fill=int(235*a),width=7)))
    inkdraw(im,lambda g:g.arc([c[0]-150,c[1]-150,c[0]+150,c[1]+150],312,358,fill=int(235*a),width=22),RED);q=math.radians(188+164*ld);inkdraw(im,lambda g:(g.line([c,(c[0]+138*math.cos(q),c[1]+138*math.sin(q))],fill=int(245*a),width=9),g.ellipse([c[0]-13,c[1]-13,c[0]+13,c[1]+13],fill=int(245*a))),RED if over else INK)
    if cl:small(im,'Full',t('full'),v,1480,480,84,INK,'CaslonI')
    if cl:small(im,'Not heavy yet',t('heavy',1),v,1480,570,60,INK,'CaslonI')
    if over:txt(im,(1480,480),'TOO HEAVY',F('LeagueGothic',120),RED,A(v,t('too heavy'),5),tr=3)
    if not cl:small(im,'Not even full',t('full',1),v,1480,570,60,INK,'CaslonI')
    return im
def a14(v,u,d):
    k=e(u/1.6);bad=e((v-t('far more'))/1.0);im,p=ship2(10+30*bad,3500-40*u,1960,410,k);txt(im,(110,200),'10,800 TONS',F('LeagueGothic',190),INK,A(v,t('ten thousand'),4),tr=5);small(im,'Naval Historical Foundation figure',t('hundred tons'),v,116,268,42,INK)
    if v>t('far more'):txt(im,(110,960),'Far more than she should have carried?',F('CaslonI',62),RED,A(v,t('far more'),3))
    return im
def a15(v,u,d):im=F_('rstreet',u,d,.85,z=.05);stamp(im,'LOADED PROPERLY',t('loaded properly'),v,(960,560),190);tag(im,'Rio de Janeiro, filmed about 1921');return im
def a16(v,u,d):
    t1,t2=t("So that's"),t("Then there's");im=page(v,[(0,'1. THE LOAD',t1+.5,.6),(1,'   TOO HEAVY?  OR FINE?',t('in the file'),1.0),(3,'2. ',t('second')-.02,.1)],1040,640,2000-14*u,-2.4,marks=((t("doesn't agree"),3,23,1,.6),));return im
def a17(v,u,d):
    q=e((v-t('one of her two'))/1.2);im,p=ship2(0,3300-1900*q,1700-560*q,440+150*q);ring(im,p(1130,585),330*(3300/(3300-1900*q))*.62,150*(3300/(3300-1900*q))*.62,e((v-t('two engines'))/.8))
    txt(im,(110,950),'ONE ENGINE BROKEN',F('LeagueGothic',160),RED,A(v,t('broken'),5),tr=5)
    if v>t('cracked'):
        kk=e((v-t('cracked')-D_)/.35);c=p(1130,585);r=np.random.default_rng(12);pts=[(c[0]-150+i*22,c[1]-90+i*13+r.integers(-24,25)) for i in range(15)];inkdraw(im,lambda g:g.line(part(pts,kk),fill=250,width=10,joint='curve'),RED)
    small(im,'A cracked cylinder',t('cylinder'),v,114,1020,52,INK);return im
def a18(v,u,d):im=F_('pace',u,d,.95);tag(im,'Navy officers, 1919');return im
def a19(v,u,d):
    im,p=map2(-54,9.4,6420-20*u);dash(im,[p(*q) for q in DIRECT],INK,5,.75);dot(im,p(-43.1,-22.9),13,RED);txt(im,(p(-43.1,-22.9)[0]-30,p(-43.1,-22.9)[1]+16),'Rio de Janeiro',F('Caslon',50,700),INK,1,'rs');lab(im,p(-76.5,39.2),'Baltimore',t('to America'),v,'l');return im
def a20(v,u,d):
    im=F_('small',u,d,.8)
    for s,t0,y in(('HEAVY',t('Heavy',2),420),('SLOW',t('slow'),620),('ONE ENGINE',t('one engine'),820)):big(im,s,t0,v,150,y,190,sp=8)
    return im
other(globals(),'a1 a9 a20')
S=[(-9,a0),(t("She wasn't")-.05,a1),(t('She was a')-.05,a2),(t('built to carry')-.05,a3),(t('She was about')-.05,a4),(t('with rows')-.05,a5),(t('In January')-.05,a6),(t('she left')-.05,a7),(t('Virginia')-.05,a8),(t('The trip')-.05,a9),(t('In Rio')-.05,a10),(t('they filled')-.05,a11),(t('She was built')-.05,a12),(t('Think of')-.05,a13),(t('One record')-.05,a14),(t('But officials')-.05,a15),(t("So that's")-.05,a16),(t('Before she left')-.05,a17),(t('Inspectors')-.05,a18),(t('she go back')-.05,a19),(t('So she sailed')-.05,a20)]
scene=lambda v:pick(S,v)
scene.shots=S;LEN=89.0
if __name__=='__main__':render(2,scene,LEN,sys.argv)
