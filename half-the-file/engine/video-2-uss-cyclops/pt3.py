import sys;from kit2 import *
t=lambda s,k=0:T(3,s,k)
def a0(v,u,d):im=F_('pace2',u,d,.8,sh='l',k=.8);big(im,'GEORGE WORLEY',t('George'),v,y=540,sz=190);small(im,'The captain',t('George')+.5,v,y=610,sz=56);tag(im,'Film of a different officer, 1919');return im
def a1(v,u,d):
    im=pic(P['bow'],u,d,(.50,.50,.62),(.45,.47,.42),'b',.6,.8);return im
def a2(v,u,d):
    im=page(v,[(0,'COMMANDING OFFICER',-1,.1),(1,'GEORGE W. WORLEY',-1,.1),(3,'JOHANN WICHMANN',t('Johann'),1.1),(4,'BORN IN GERMANY',t('born in Germany'),.8)],960,600,1900-12*u,-2.6,strikes=((t('name he was'),0,16,1,.5),))
    tag(im,'Recreation',(86,74,62));return im
def a3(v,u,d):return F_('small',u,d,.75,z=.1)
def a4(v,u,d):im=F_('city',u,d,.95);tag(im,'New York, 1919');return im
def a5(v,u,d):im=pic(G('h41767',(0,.05,1,1)),u,d,(.52,.55,.95),(.53,.50,.55),'b',.6);big(im,'AT WAR',t('at war'),v);tag(im,'Crew of a German submarine, 1918');return im
def a6(v,u,d):im=pic(P['stern'],u,d,(.40,.5,.98),(.45,.5,.80),'b',.6);return im
def a7(v,u,d):return pic(P['bow'],u,d,(.46,.52,.50),(.45,.46,.36),'b',.7,.6)
def a8(v,u,d):im=F_('offs',u,d,1.0,sh='b',k=.7);big(im,'CONRAD NERVIG',t('Conrad'),v);small(im,'Officer on the Cyclops',t('served'),v,y=996,sz=50);tag(im,'Film of other officers, 1919');return im
def a9(v,u,d):im=F_('rcoast',u,d,.9);big(im,'NERVIG LEAVES IN RIO',t('in Rio'),v,sz=140);tag(im,'Near Rio, filmed about 1921');return im
def sil(v,u,d):
    # the captain on night watch, black against a low moon
    im=Image.new('RGB',(W,H),(8,8,9));X,Y=690,520;R=np.hypot(xx*4-X,yy*4-Y);g=np.clip(1-(R-330)/760,0,1)**2.2;im.paste((120,116,104),(0,0),Image.fromarray((g*150).astype('u1')).resize((W,H),Image.BICUBIC))
    m=Image.new('L',(W,H));ImageDraw.Draw(m).ellipse([X-330,Y-330,X+330,Y+330],fill=255);c=np.random.default_rng(9).standard_normal((34,60))*13+206;c=Image.fromarray(c.clip(120,240).astype('u1')).resize((W,H),Image.BICUBIC);im.paste(tone(c),(0,0),m.filter(ImageFilter.GaussianBlur(3)))
    b=Image.new('L',(W,H));q=ImageDraw.Draw(b);z=X-10
    q.ellipse([z-66,330,z+58,494],fill=255);q.polygon([(z+50,392),(z+72,424),(z+52,436)],fill=255);q.polygon([(z-40,470),(z+38,470),(z+46,560),(z-52,560)],fill=255)
    q.polygon([(z-50,512),(z+46,512),(z+84,548),(z+140,582),(z+168,640),(z+178,760),(z+176,1100),(z-186,1100),(z-188,760),(z-174,640),(z-146,582),(z-88,548)],fill=255)
    q.line([(z+118,630),(z+196,752),(z+262,846)],fill=255,width=80,joint='curve');q.ellipse([z+78,590,z+158,670],fill=255);q.ellipse([z+236,812,z+302,884],fill=255);q.line([(z-134,626),(z-182,800),(z-172,1100)],fill=255,width=84,joint='curve');q.ellipse([z-176,584,z-92,668],fill=255)
    hk=A(v,t('derby'),5)
    if hk>0:
        dy=-34*(1-hk);h=Image.new('L',(W,H));w=ImageDraw.Draw(h);w.pieslice([z-76,262+dy,z+66,470+dy],180,360,fill=255);w.rounded_rectangle([z-116,350+dy,z+110,376+dy],14,fill=255);b.paste(255,(0,0),h.point(lambda k:int(k*hk)))
    ck=A(v,t('a cane'),5)
    if ck>0:
        h=Image.new('L',(W,H));w=ImageDraw.Draw(h);w.line([(z+300,842),(z+352,1100)],fill=255,width=17);w.arc([z+218,790,z+308,884],180,365,fill=255,width=18);b.paste(255,(0,0),h.point(lambda k:int(k*ck)))
    b=b.filter(ImageFilter.GaussianBlur(9)).point(lambda k:max(0,min(255,(k-106)*6))).filter(ImageFilter.GaussianBlur(1.2));im.paste((6,6,7),(0,0),b)
    n=Image.new('L',(W//4,H//4));w=ImageDraw.Draw(n);r=np.random.default_rng(3)
    for i in range(7):x=(r.integers(-60,480)+v*(3+i%3))%600-80;y=150+i*13;w.ellipse([x,y,x+170,y+12],fill=70)
    im.paste((70,68,62),(0,0),n.filter(ImageFilter.GaussianBlur(8)).resize((W,H),Image.BICUBIC));im=cam(im,960,540-10*u/d,1900-60*u/d)
    for s_,t0,y in(('Long woollen underwear,',t('underwear')-.45,470),('a derby hat,',t('derby'),570),('and a cane.',t('a cane'),670)):txt(im,(1130,y),s_,F('CaslonI',62),a=A(v,t0+D_,4))
    tag(im,'Illustration of Nervig\u2019s story');return im
def a10(v,u,d):im=F_('small',u,d,.42);return im
def a11(v,u,d):im=F_('box',u,d,.95,z=.06);return im
def a12(v,u,d):im=F_('box2',u,d,1.);tag(im,'Sailors boxing, about 1917');return im
def a13(v,u,d):im=pic(G('i06702',(0,.12,1,.98)),u,d,(.55,.55,.95),(.66,.62,.55),'l',.8,.8);big(im,'WITH A PISTOL',t('pistol'),v);tag(im,'Deck of the sister ship USS Jupiter');return im
def a14(v,u,d):
    im=black();f=F('CaslonI',112)
    for s,t0,y in(('\u201cA very indifferent seaman,',t('a very'),400),('and a poor, overly cautious',t('and a poor'),550),('navigator.\u201d',t('navigator'),700)):txt(im,(220,y),s,f,a=A(v,t0+D_,4))
    small(im,'CONRAD NERVIG ON HIS CAPTAIN',t('called him'),v,226,250,58,(196,60,44),'LeagueGothic');return im
def a15(v,u,d):
    im=paperbg(v,1130,600,2130-16*u);txt(im,(700,630),'STRANGE',F('LeagueGothic',250),INK,A(v,t('strange',1),5),'rs');txt(im,(1220,630),'TRAITOR',F('LeagueGothic',250),INK,A(v,t('traitor'),5),'ls');k=e((v-t("isn't")-D_)/.4)
    if k>0:inkdraw(im,lambda g:(g.line([(860,510),(860+200*k,506)],fill=250,width=18),g.line([(860,590),(860+200*k,586)],fill=250,width=18),g.line([(1010,430),(1010-100*max(0,k*2-1),430+230*max(0,k*2-1))],fill=250*(k>.5),width=18)),RED)
    return im
def a16(v,u,d):
    im=page(v,[(0,'NAVY HISTORIANS ON WORLEY',-1,.1)],1130,640,2130-14*u,-2.4);stamp(im,'NO EVIDENCE',t('no evidence'),v,(960,560),260);small(im,'that he was disloyal',t('disloyal'),v,960,850,74,INK,anchor='ms');return im
def a17(v,u,d):
    z=e((u)/max(.1,d+.3));im,p=map2(-52-7.55*z,-4+17.1*z,3600-2100*z);dash(im,[p(*q) for q in part(NORTH,.62+.38*z)],RED,7);b=p(-59.55,13.17);dot(im,b,12,RED,z);return im
other(globals(),'a3 a10')
other(globals(),'a11','Sailors boxing, about 1917')
S=[(-9,a0),(t('And Worley')-.05,a1),(t("That wasn't")-.05,a2),(t("He'd jumped")-.05,a3),(t('started again')-.05,a4),(t('Now America')-.05,a5),(t('and he was commanding')-.05,a6),(t('The stories')-.05,a7),(t('An officer')-.05,a8),(t('and left the')-.05,a9),(t('Years later')-.05,sil),(t('Other stories')-.05,a10),(t('Some of')-.05,a11),(t('described a')+.2,a12),(t('One said')-.05,a13),(t('And Nervig')-.05,a14),(t('But being')-.05,a15),(t("The Navy's")-.05,a16),(t('Remember that')-.05,a17)]
scene=lambda v:pick(S,v)
scene.shots=S;LEN=80.6
if __name__=='__main__':render(3,scene,LEN,sys.argv)
