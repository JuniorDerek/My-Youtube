import sys;from kit2 import *
t=lambda s,k=0:T(7,s,k)
def a0(v,u,d):
    im=Image.new('RGB',(W,H),(17,15,13));k=1+.03*(v/5)
    for i,(m,x,y,w,an) in enumerate(((P['cra'],330,520,360,-3),(PLAN.convert('L').crop((1200,60,2800,780)),930,350,620,1.5),(G('h44371',(0,.06,1,.98)),930,800,470,-2),)):card(im,m,960+(x-960)*k,540+(y-540)*k,w*k,an,20)
    a=e((v-t('missing'))/.6);m=Image.new('L',(W,H));q=ImageDraw.Draw(m);x0,y0=960+(1320-960)*k,540+(300-540)*k
    for i in range(0,460,30):
        q.line([(x0+i,y0),(x0+i+16,y0)],fill=int(230*a),width=6);q.line([(x0+i,y0+470),(x0+i+16,y0+470)],fill=int(230*a),width=6)
    for i in range(0,470,30):q.line([(x0,y0+i),(x0,y0+i+16)],fill=int(230*a),width=6);q.line([(x0+460,y0+i),(x0+460,y0+i+16)],fill=int(230*a),width=6)
    im.paste(RED,(0,0),m);
    if v>t('The ship'):txt(im,(x0+230,y0+280),'THE SHIP',F('LeagueGothic',130),RED,A(v,t('The ship'),5),'ms')
    return im
# a wreck in torch light, made from a real photo of the Cyclops
def deep(v,u,d,m,a,b,g=1.,spot=(960,520),R=430):
    im=pic(m,u,d,a,b,None).convert('L').filter(ImageFilter.GaussianBlur(5));im=Image.eval(im,lambda z:255-z);im=im.point(lambda z:int(max(0,min(255,(z-78)*1.75))))
    x,y=spot;l=np.clip(1-np.hypot((xx*4-x)/R/1.5,(yy*4-y)/R),0,1)**1.1;l=l*.95*g+.05*g;l=Image.fromarray((l*255).astype('u1')).resize((W,H),Image.BICUBIC);im=ImageChops.multiply(im,l);o=Image.merge('RGB',[im.point(lambda z,k=k:int(z*k)) for k in(.68,.88,.88)]);bg=Image.new('RGB',(W,H),(3,8,10));o=ImageChops.add(o,bg)
    p=Image.new('L',(W,H));q=ImageDraw.Draw(p);r=np.random.default_rng(6)
    for i in range(130):
        px,py,s=r.random()*W,r.random()*H,r.random();X=(px+v*(14+20*s))%W;Y=(py+v*(9+12*s)+14*math.sin(v+px))%H;z=1.5+3*s;q.ellipse([X-z,Y-z,X+z,Y+z],fill=int(60+120*s))
    o.paste((150,176,172),(0,0),ImageChops.multiply(p.filter(ImageFilter.GaussianBlur(1.5)),l));return o
def a1(v,u,d):
    im=seaf(u,520 if 0 else 380,.55);big(im,'1968',t('In nineteen'),v,sz=330,y=620,x=150);return im
def a2(v,u,d):
    im=deep(v,u,d,P['bow'],(.5,.55,.95),(.48,.52,.80),.95,(500+190*u,560),380);big(im,'DEAN HAWES',t('Dean'),v);small(im,'U.S. Navy diver',t('Dean')+.5,v,y=1000,sz=54);tag(im,'Illustration');return im
def a3(v,u,d):im=deep(v,u,d,P['bow'],(.52,.50,.60),(.46,.42,.48),1.1,(760+90*u,470),430);tag(im,'Illustration');return im
def a4(v,u,d):im=deep(v,u,d,G('n13451',(0,0,1,.92)),(.36,.45,.62),(.55,.42,.58),1.15,(500+230*u,480),420);tag(im,'Illustration');return im
def a5(v,u,d):return F_('rough',u,d,.8)
def a6(v,u,d):
    im=Image.new('RGB',(W,H),(17,15,13));card(im,G('n13451',(0,0,1,.92)),960,520,int(1080+22*u),1.4-.2*u,34);small(im,'USS Cyclops, 1911',t('Cyclops'),v,960,1010,56,anchor='ms');return im
def a7(v,u,d):return F_('destr',u,d,.85)
def a8(v,u,d):im=deep(v,u,d,G('h42510',(0,.05,1,1)),(.5,.3,.7),(.5,.3,.6),.9,(960,450),430);big(im,'A DIFFERENT WRECK',t('a different'),v);tag(im,'Illustration');return im
def a9(v,u,d):return deep(v,u,d,P['bow'],(.48,.5,.8),(.48,.5,.95),1-.92*e((u)/(d-.3)),(960,520),420)
def a10(v,u,d):im=pic(SHIP,u,d,(.48,.5,.72),(.55,.5,.66),'b',.85,.85);big(im,'MARVIN BARRASH',t('Marvin'),v);small(im,'Researcher. His relative was on board.' if 0 else 'A relative was on board',t('a relative'),v,y=1000,sz=54);return im
def a11(v,u,d):
    z=e(u/3.4);im,p=mapv(-66.5,27.3-6.2*z,4860-2500*z);dash(im,[p(*q) for q in RT],INK,5,.45);c=p(-66.4,19.75);k=e((v-t('Puerto'))/.8);inkdraw(im,lambda g:g.line(part([p(-68.6+i*.22,19.55+.35*math.sin(i/20*3.1)) for i in range(21)],k),fill=235,width=26,joint='curve'),(40,62,76));txt(im,(c[0],c[1]-50),'PUERTO RICO TRENCH',F('LeagueGothic',96),INK,A(v,t('Rico'),4),'ms');return im
def a12(v,u,d):
    k=e((v-t('more than'))/2.4);im=Image.new('RGB',(W,H));g=np.linspace(0,1,H)[:,None]*np.ones((1,8));off=k*1.0;a=np.clip(1-(g*.55+off*.62),0,1)[...,None]*np.array([84,112,118])+np.array([4,8,10]);im=Image.fromarray(a.clip(0,255).astype('u1')).resize((W,H),Image.BICUBIC)
    m=Image.new('L',(W,H));q=ImageDraw.Draw(m)
    for i in range(0,29):
        y=180+i*150-k*27*150+k*560
        if -40<y<H+40:q.line([(150,y),(150+(110 if i%5==0 else 60),y)],fill=220,width=5 if i%5==0 else 3);(i%5==0) and q.text((285,y+16),f'{i*1000:,} ft',font=F('LeagueGothic',54),fill=200,anchor='ls')
    im.paste(BONE,(0,0),m);p=Image.new('L',(W,H));q=ImageDraw.Draw(p);r=np.random.default_rng(6)
    for i in range(110):px,py,s=r.random()*W,r.random()*H,r.random();Y=(py-k*2600*(.4+s))%H;z=1.5+2.5*s;q.ellipse([px-z,Y-z,px+z,Y+z],fill=int(40+80*s))
    im.paste((150,176,172),(0,0),p);big(im,'27,000 FEET',t('seven thousand'),v,700,600,260);small(im,'More than five miles down',t('feet deep'),v,710,690,64);return im
def a13(v,u,d):return deep(v,u,d,P['stern'],(.5,.5,.9),(.5,.5,.98),.75-.45*u/d,(960,500),400)
def a14(v,u,d):return pic(SHIP,u,d,(.5,.5,.86),(.5,.5,.80),'b',.6)
def a15(v,u,d):im=F_('pace2',u,d,.7,sh='l',k=.8);big(im,'NOT TREASON',t('sold his'),v,y=560);tag(im,'Film of a different officer, 1919');return im
def a16(v,u,d):im,p=mapv(-70.4,25.6,2950-22*u);tri(im,p,1,1-.8*e((v-t('is cursed'))/.8));big(im,'NOT A CURSE',t('cursed'),v,1180,560,150,INK);return im
def a17(v,u,d):
    q=e((v-t('and sent'))/1.1);im,p=ship2(14,3600-900*q,1960-420*q,400+40*q,e((v-t('the wrong'))/1.2));ring(im,p(1130,585),250,120,e((v-t('one engine'))/.6),10)
    for s,t0,x in(('DAMAGED SHIP',t('damaged'),110),('WRONG CARGO',t('wrong cargo'),720),('ONE ENGINE',t('one engine'),1290)):txt(im,(x,200),s,F('LeagueGothic',116),INK,A(v,t0+D_,5),tr=3)
    return im
def a18(v,u,d):
    im=black();f=F('CaslonI',104);txt(im,(260,480),'\u201cSon, she\u2019ll last',f,a=A(v,t('The warnings')+.1,3));txt(im,(260,620),'as long as we do.\u201d',f,a=A(v,t('were there'),3));return im
def half(v,k,right=None,u=0,blank=0):
    # a file page torn down the middle, right half gone
    im=right or Image.new('RGB',(W,H),(10,9,8));pg=page(v,[],1130,620,2130,-1);o,p=ship2(0,3800,1900,400,1);pl=ImageChops.multiply(pg,o).resize((W,H)) if 0 else o;pl=pg if blank else pl;r=np.random.default_rng(21);J=[(960+int(26*math.sin(i*.9)+r.integers(-20,21)),i*36-20) for i in range(33)];m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon([(0,-20)]+J+[(0,H+20)],fill=255);e2=Image.new('L',(W,H));ImageDraw.Draw(e2).polygon([(0,-20)]+[(x+16+int(r.integers(0,9)),y) for x,y in J]+[(0,H+20)],fill=255);s=e2.filter(ImageFilter.GaussianBlur(22));im.paste((0,0,0),(14,6),s);im.paste((238,230,210),(0,0),e2);im.paste(pl,(0,0),m);return im
def a19(v,u,d):
    k=e((v-t('the half'))/.7);o,p=ship2(0,3800,1900,400,1);im=half(v,1);return Image.blend(o,im,k)
def a20(v,u,d):im=half(v,1,seaf(u,300,.55*e(u/1.5)+.02));return im
def a21(v,u,d):
    im=seaf(u,120,.5);z=u/d;o=im.copy();card(o,P['cra'],650,520+46*z,520,2-.6*z);card(o,P['mer'],1290,540+60*z,500,-2+.7*z);k=e(u/.6)*(1-.75*e((v-t('trying'))/1.6));return Image.blend(im,o,k)
def a22(v,u,d):im=pic(SHIP,u,d,(.5,.5,.80),(.5,.5,.92),'b',.8,.9);return im
def a23(v,u,d):
    im=seaf(u,470,.55)
    for s,t0,y in(('THE SHIP?',t('the ship',2),400),('THE STORM?',t('the storm'),610),('THE CAPTAIN?',t('or the captain'),820)):big(im,s,t0,v,200,y,205,sp=8)
    return im
def a24(v,u,d):
    # closing card. The right side stays free for YouTube's end screen
    im2=half(v,1,Image.new('RGB',(W,H),(17,15,13)),blank=1)
    s=t('subscribe');txt(im2,(110,400),'HALF',F('LeagueGothic',260),INK,A(v,t('half of',1),4),tr=6);txt(im2,(110,650),'THE FILE',F('LeagueGothic',260),INK,A(v,t('half of',1)+.2,4),tr=6)
    if v>s:txt(im2,(120,775),'Subscribe',F('CaslonI',92),RED,A(v,s+D_,5))
    small(im2,'More files to open',t('more files'),v,120,868,60,INK);return im2
other(globals(),'a5 a7')
S=[(-9,a0),(t('In nineteen')-.05,a1),(t('a Navy diver')-.05,a2),(t('He said')-.05,a3),(t('The bridge')-.05,a4),(t('Then the')-.05,a5),(t('Years later')-.05,a6),(t('The Navy went')-.05,a7),(t('They found')-.05,a8),(t('Hawes died')-.05,a9),(t('Another')-.05,a10),(t('He has')-.05,a11),(t('where the sea')-.05,a12),(t("If he's")-.05,a13),(t("So here's")-.05,a14),(t("I don't")-.05,a15),(t("and I don't")-.05,a16),(t('I think a')-.05,a17),(t('The warnings')-.05,a18),(t('But that')-.05 if 0 else t("But that's")-.05,a19),(t('The other half')-.05,a20),(t('with three')-.05,a21),(t('What do')-.05,a22),(t('Was it')-.05,a23),(t('Tell me')-.05,a22),(t('And if')-.05,a24)]
scene=lambda v:pick(S,v)
scene.shots=S;LEN=103.0
if __name__=='__main__':render(7,scene,LEN,sys.argv)
