import sys;from kit2 import *
t=lambda s,k=0:T(4,s,k)
BB=(-59.55,13.17)
TO=curve([(-59.55,13.17),(-60.6,15.6),(-66,25),(-72.2,32),(-75.6,36.9),(-76.5,39.2)])
def a0(v,u,d):
    im,p=map2(-54,9.4,6420-20*u);dash(im,[p(*q) for q in part(DIRECT,e((v-t('supposed'))/2.6))],INK,6);dot(im,p(-43.1,-22.9),13,RED);txt(im,(p(-43.1,-22.9)[0]-30,p(-43.1,-22.9)[1]+16),'Rio de Janeiro',F('Caslon',50,700),INK,1,'rs');lab(im,p(-76.5,39.2),'Baltimore',t('Baltimore'),v,'l',dotc=INK);return im
def a1(v,u,d):
    z=e(u/2.6);im,p=map2(-54-4*z,9.4+3.1*z,6400-3200*z);dash(im,[p(*q) for q in DIRECT],INK,6,.35);dash(im,[p(*q) for q in part(NORTH,e((v-t("She didn't"))/2.6))],RED,8);lab(im,p(*BB),'Barbados',t('Barbados'),v,'r',60);big(im,'MARCH 3',t('March third'),v,1180,300,190,INK);return im
def a2(v,u,d):im=F_('small',u,d,.8,z=.08);return im
def a3(v,u,d):
    im=page(v,[(0,'AMERICAN CONSULATE',-1,.1),(1,'BARBADOS',-1,.1)],1010,620,1960-14*u,-2.2);big(im,'LIVINGSTON',t('Livingston'),v,150,860,230,INK);small(im,'The American consul',t('Livingston')+.55,v,158,940,60,INK);tag(im,'Recreation',(86,74,62));return im
def a4(v,u,d):im=pic(G('h90434',(0,.05,1,1)),u,d,(.45,.5,.95),(.5,.55,.70),'b',.6);tag(im,'Similar ship, USS Orion, at the Virgin Islands, 1918');return im
def a5(v,u,d):im=F_('pace2',u,d,.62,z=.22,k=.8);tag(im,'Film of a different officer, 1919');return im
def a6(v,u,d):return F_('horiz',u,d,.85)
def a7(v,u,d):
    im=seaf(u,250,.55)
    for s,t0,y in(('LATE',t('late'),420),('A DAY',t('A day'),620),('A WEEK',t('A week'),820)):big(im,s,t0,v,200,y,190,sp=10)
    return im
def a8(v,u,d):
    im,p=mapv(-70.5+.2*u,32,3000-40*u);w=p(-77.04,38.9);lab(im,w,'Washington',t('Washington'),v,'l',60)
    for i in range(3):
        q=(v-t('asking')-i*.45)
        if 0<q<1.6:
            m=Image.new('L',(W,H));r=20+q*170;ImageDraw.Draw(m).ellipse([w[0]-r,w[1]-r,w[0]+r,w[1]+r],outline=int(230*(1-q/1.6)),width=5);im.paste(RED,(0,0),m)
    return im
def a9(v,u,d):
    im,p=mapv(-67+.1*u,27.3,4900-40*u);b=p(*BB);w=p(-77.04,38.9);lab(im,b,'Barbados',-9,v,'r');lab(im,w,'Washington',-9,v,'l',dotc=INK);k=e((v-t('sent his'))/1.3)
    if k>.02:dash(im,[p(BB[0]+(-77.04-BB[0])*q+2.8*math.sin(math.pi*q),BB[1]+(38.9-BB[1])*q) for q in np.linspace(0,k,60)],RED,6,on=5,off=9)
    return im
def L1():return [(0,'600 TONS OF COAL',t('six hundred'),.9),(1,'PROBABLY HAD PLENTY',t('he probably'),1.0)]
def a10(v,u,d):im=page(v,L1(),1010,560,1960-10*u,-2.8);tag(im,'What the consul reported, shortened. Recreation',(86,74,62));return im
def a11(v,u,d):
    im=F_('box',0,9,.5) if 0 else film('men',1+min(62,u*12),.75,1.2);im=shade(im,'l',.85);f=F('CaslonI',120);txt(im,(150,500),'\u201cMen confined,',f,a=A(v,t('men confined')+D_,4));txt(im,(150,660),'and one executed.\u201d',f,a=A(v,t('and one')+D_,4));small(im,'Only a rumour. It was never confirmed.',t('executed')+.55,v,156,760,50,(214,96,78));tag(im,'American sailors, about 1917');return im
def a12(v,u,d):im=page(v,[(r_,s,-1,.1) for r_,s,_,_ in L1()]+[(2,'PRISONERS ON BOARD',t('prisoners'),.9),(3,'MANY GERMAN NAMES',t('names on'),1.4)],1010,640,1960-10*u,-2.8);tag(im,'What the consul reported, shortened. Recreation',(86,74,62));return im
def a13(v,u,d):im=F_('rstreet',u,d,.62,z=.06);big(im,'GOTTSCHALK',t('Gottschalk'),v,sz=200,y=900);small(im,'American consul general, Rio de Janeiro',t('the American',1),v,y=970,sz=54);tag(im,'Rio de Janeiro, filmed about 1921');return im
Q=lambda:[(0,'I FEAR FATE WORSE THAN SINKING',t('I fear'),t('though')-t('I fear')-.5),(2,'THOUGH POSSIBLY BASED ON',t('though'),t('instinctive')-t('though')-.2),(3,'INSTINCTIVE DISLIKE FELT',t('instinctive'),t('towards')-t('instinctive')-.1),(4,'TOWARDS MASTER',t('towards'),.9)]
def a14(v,u,d):im=page(v,Q(),1130,620,2140-8*u,-2.6);tag(im,'Recreation of the consul\u2019s message, 1918',(86,74,62));return im
def a15(v,u,d):
    z=e(u/1.6);im=page(v,[(r_,s,-1,.1) for r_,s,_,_ in Q()],1130-120*z,620+60*z,2090-420*z,-2.6,marks=((t('second half'),0,24,2,.5),(t('second half')+.5,0,24,3,.5),(t('second half')+1.,0,14,4,.35)));tag(im,'Recreation of the consul\u2019s message, 1918',(86,74,62));return im
def a16(v,u,d):im=black();mid(im,'NO PROOF',t('no proof'),v,640);return im
def a17(v,u,d):im=F_('pace2',u,d,.72,z=.1,sh='l',k=.75);tag(im,'Film of a different officer, 1919');return im
def a18(v,u,d):im=F_('smoke',u,d,.85,at=20);tag(im,'Wartime ship in camouflage paint, 1919');return im
def a19(v,u,d):return Image.blend(tone(cam(SHIP,1900,1010,3300-60*u)),seaf(u,330,.6),e((v-t('missing'))/1.3))
def a20(v,u,d):
    im=page(v,[(0,'I FEAR FATE WORSE THAN SINKING',-1,.1)],1130,560,2130-14*u,-2.6,marks=((t('which half'),0,30,0,.6),));o=page(v,[(r_,s,-1,.1) for r_,s,_,_ in Q()],1130,560,2130-14*u,-2.6);return Image.blend(o,im,e((v-t('which half'))/1.2))
other(globals(),'a2 a6')
S=[(-9,a0),(t("She didn't")-.05,a1),(t('where nobody')-.05,a2),(t('The American')-.05,a3),(t('The captain')-.05,a4),(t('and something')-.05,a5),(t('The next')-.05,a6),(t('Then she')-.05,a7),(t('Washington')-.05,a8),(t('And Livingston')-.05,a9),(t('He said')-.05,a10),(t('He said',1)-.05,a11),(t('He said',2)-.05,a12),(t('One passenger')-.05,a13),(t('And then')-.05,a14),(t('Look at')-.05,a15),(t('that he has')-.05,a16),(t('He just')-.05,a17),(t('But in')-.05,a18),(t('about a missing')-.05,a19),(t('you can guess')-.05,a20)]
scene=lambda v:pick(S,v)
scene.shots=S;LEN=91.6
if __name__=='__main__':render(4,scene,LEN,sys.argv)
