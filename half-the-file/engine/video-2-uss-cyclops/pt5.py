import sys;from kit2 import *
t=lambda s,k=0:T(5,s,k)
def a0(v,u,d):return pic(G('h41767',(0,.05,1,1)),u,d,(.52,.55,.98),(.52,.50,.70),'b',.6)
def a1(v,u,d):im=pic(P['crew'],u,d,(.50,.45,.98),(.54,.40,.72),'b',.9);big(im,'TREASON?',t('the enemy'),v);tag(im,'Crew of German submarine U-152, 1918');return im
def a2(v,u,d):im=pic(G('h42510',(0,.05,1,1)),u,d,(.5,.45,.98),(.50,.36,.66),'b',.85);big(im,'A SUBMARINE?',t('submarine'),v);tag(im,'A different ship, sunk by U-152 in October 1918');return im
def a3(v,u,d):
    im=page(v,[(0,'GERMAN NAVY RECORDS',t('German records'),1.0),(1,'SHIP:  CYCLOPS',t('were checked'),.7)],1010,600,1960-10*u,-2.4);stamp(im,'NOTHING',t('nothing'),v,(620,720),230);stamp(im,'NEVER SEEN',t('never even'),v,(1400,800),190,6);tag(im,'Recreation',(86,74,62));return im
def a4(v,u,d):
    im=F_('destr',u,d,.75);im=shade(im,'b',.6);
    if v>t('utterly'):ctext(im,600,'\u201cUtterly futile.\u201d',F('CaslonI',170),BONE,A(v,t('utterly')+D_,4))
    small(im,'The Secretary of the Navy, on the search',t('futile')+.35,v,960,700,54,anchor='ms');return im
def a5(v,u,d):im=pic(SHIP,u,d,(.52,.5,.92),(.5,.5,.78),'b',.7,.8);big(im,'JUNE 1, 1918',t('June'),v,sz=190);stamp(im,'LOST',t('lost'),v,(1400,420),330,-8);return im
def a6(v,u,d):
    im=Image.new('RGB',(W,H),(17,15,13));m=G('fdr',(.12,.03,1,.80),'wm');card(im,m,1420,560,int(690+10*u),1.8-.18*u);big(im,'FRANKLIN',t('Franklin'),v,130,480,190);big(im,'ROOSEVELT',t('Roosevelt'),v,130,670,190);small(im,'Assistant Secretary of the Navy',t('Roosevelt')+.3,v,138,745,50)
    small(im,'Later President of the United States',t('become'),v,138,815,50,(214,96,78));tagl(im,'Photographed in 1913');return im
def a7(v,u,d):return seaf(u,400,.5)
def a8(v,u,d):im=shade(film('men',1+min(70,u*24),1.05,1.2),'b',.9);big(im,'A MUTINY?',t('mutiny'),v,sp=8);return im
def a9(v,u,d):im=F_('torp',u,d,.9,k=.8);big(im,'A BOMB?',t('bomb'),v,sp=8);tag(im,'American sailors with a torpedo, about 1917');return im
def a10(v,u,d):
    z=e((v-t('had reached'))/2.4);im=Image.new('RGB',(W,H),(17,15,13));m=P['oct'].crop((0,0,225,325)).resize((900,1300),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6));dy=70*z
    card(im,m,1380,560+dy*.4,int(620+150*z),2.2-.3*u);big(im,'A GIANT',t('giant'),v,130,540,200);big(im,'OCTOPUS',t('octopus'),v,130,735,200);tagl(im,'Engraving by Pierre Denys de Montfort, early 1800s');return im
def a11(v,u,d):
    im,p=mapv(-70.4,25.6,2950-22*u);tri(im,p,(v-t('drew')-D_)/1.5);
    if v>t('the Cyclops',1):
        c=p(-70.2,25.7);txt(im,(c[0],c[1]+30),'CYCLOPS',F('LeagueGothic',88),INK,A(v,t('was placed'),4),'ms',0)
    return im
def a12(v,u,d):
    im,p=mapv(-66.5,27.3,4860-20*u);dash(im,[p(*q) for q in RT],INK,5,.45);qs=((-61.0,16.8,t('Nobody')+.5),(-66,24.2,t('knows')+.5),(-71.4,31,t('where she')+.4))
    for lo,la,t0 in qs:c=p(lo,la);txt(im,(c[0]+26,c[1]+44),'?',F('LeagueGothic',150),RED,A(v,t0,5),'ls')
    lab(im,p(-59.55,13.17),'Barbados',t('Barbados'),v,'r');lab(im,p(-76.5,39.2),'Baltimore',t('almost home'),v,'l',dotc=INK);return im
def gale(im,c,k,v,R=330):
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
    for a in range(5):
        P_=[]
        for i in range(int(90*k)):
            q=i/90;r=R*(1-q)**.8+24;th=a*2*math.pi/5+q*4.2-v*1.1;P_.append((c[0]+r*math.cos(th),c[1]+r*.8*math.sin(th)))
        if len(P_)>2:d.line(P_,fill=225,width=9,joint='curve')
    im.paste((44,66,78),(0,0),m)
def a13(v,u,d):
    im,p=mapv(-73.2,35.6,2300-36*u);gale(im,p(-73.2,37.0),e((v-t('a gale'))/1.2),v,270);txt(im,(1130,700),'LARRY KUSCHE',F('LeagueGothic',150),INK,A(v,t('Larry'),4),tr=4);small(im,'He also studied Flight 19',t('Flight'),v,1136,768,54,INK)
    lab(im,p(-76.0,36.9),'Virginia',t('Virginia'),v,'l',56,dotc=INK);small(im,'March 9 and 10, 1918',t('March'),v,1136,900,76,INK);return im
def a14(v,u,d):im=F_('small',u,d,.9,at=60);big(im,'NO BIG STORM?',t('no storm'),v);return im
def a15(v,u,d):
    im,p=mapv(-70.4,28.4,3700-30*u);tri(im,p,1,.9);c=p(-73.8,36.3);k=e((v-t('was never')-D_)/.45)
    if v>t('is right'):gale(im,c,e((v-t('is right'))/.8),v,120)
    if k>0:inkdraw(im,lambda g:(g.line([(c[0]-46,c[1]-46),(c[0]-46+92*min(1,k*2),c[1]-46+92*min(1,k*2))],fill=250,width=17),g.line([(c[0]+46,c[1]-46),(c[0]+46-92*max(0,k*2-1),c[1]-46+92*max(0,k*2-1))],fill=250*(k>.5),width=17)),RED);txt(im,(c[0]+150,c[1]+38),'OUTSIDE THE TRIANGLE',F('LeagueGothic',110),RED,A(v,t('was never')+.3,4),tr=3)
    return im
other(globals(),'a4 a14')
other(globals(),'a8','American sailors, about 1917')
S=[(-9,a0),(t('Worley had')-.05,a1),(t('Or a')-.05,a2),(t('After the war')-.05,a3),(t('The Navy')-.05,a4),(t('On June')-.05,a5),(t('The man')-.05,a6),(t('Without')-.05,a7),(t('A mutiny')-.05,a8),(t('A bomb')-.05,a9),(t('And a magazine')-.05,a10),(t('Decades')-.05,a11),(t('But here')-.05 if 0 else t("But here's")-.05,a12),(t('The researcher')-.05,a13),(t('Others say')-.05,a14),(t('But if')-.05,a15)]
scene=lambda v:pick(S,v)
scene.shots=S;LEN=86.2
if __name__=='__main__':render(5,scene,LEN,sys.argv)
