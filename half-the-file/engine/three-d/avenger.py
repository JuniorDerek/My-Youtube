# five TBM Avengers in 3D (planes only, clear background). python av.py SHOT start end step scale samples
import bpy,sys,math,random
from mathutils import Vector,Matrix,Euler
import bmesh
shot,a,b,stp,scale,smp=sys.argv[1],*map(int,sys.argv[2:7])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,c,r=.45,m=0.,al=1.,em=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;p=M.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m;p.inputs['Alpha'].default_value=al
    if em:p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=em
    return M
BL=mat('b',(.075,.10,.135),.5);UN=mat('u',(.34,.36,.38),.6);GL=mat('g',(.02,.025,.03),.08);WH=mat('w',(.85,.85,.82),.5);DK=mat('d',(.02,.02,.02),.6);NV=mat('n',(.02,.03,.07),.5);PR=mat('p',(.5,.5,.5),.5,0,.10);FR=mat('f',(.13,.16,.2),.5)
col=bpy.data.collections.new('tbm')
def ob(n,me,m):
    o=bpy.data.objects.new(n,me);col.objects.link(o)
    for q in(m if isinstance(m,list) else [m]):me.materials.append(q)
    return o
def loft(n,secs,m,N=32,pw=2.2,cap=True,under=None):   # secs: x(back), z centre, half width, half height (feet)
    V=[];Fc=[]
    for x,z,w,h in secs:
        for i in range(N):
            t=2*math.pi*i/N;c,s=math.cos(t),math.sin(t);V.append((w*math.copysign(abs(c)**(2/pw),c),-x,z+h*math.copysign(abs(s)**(2/pw),s)))
    for j in range(len(secs)-1):
        for i in range(N):Fc.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    if cap:Fc.append(tuple(range(N))[::-1]);Fc.append(tuple(range((len(secs)-1)*N,len(secs)*N)))
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],Fc);
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    o=ob(n,me,m if under is None else [m,under])
    if under is not None:
        for p in me.polygons:
            if p.normal.z<-.45:p.material_index=1
    return o
# fuselage 40 ft, deep belly
loft('fus',[(1.6,0,2.05,2.05),(2.2,0,2.35,2.4),(3.4,-.05,2.5,2.6),(5.2,-.15,2.5,2.75),(8,-.35,2.45,3.0),(12,-.5,2.4,3.15),(18,-.45,2.3,3.05),(22,-.2,2.05,2.7),(25.5,.25,1.7,2.1),(30,.6,1.2,1.45),(35,.9,.7,.95),(39.6,1.1,.18,.5)],BL,under=UN)
loft('cowl',[(1.55,0,1.95,1.95),(1.9,0,1.75,1.75),(3,0,1.6,1.6)],DK);loft('spin',[(.2,0,.12,.12),(.6,0,.42,.42),(1.7,0,.55,.55)],DK)
loft('can',[(8.6,2.2,.6,.3),(10.2,2.5,1.1,1.5),(12.5,2.6,1.2,1.75),(16,2.6,1.2,1.75),(19.5,2.5,1.15,1.7),(21,2.4,1.0,1.4)],GL)
for x,h in((10.2,1.52),(11.8,1.75),(13.4,1.8),(15,1.8),(16.6,1.8),(18.2,1.77),(19.6,1.72)):loft('fr',[(x-.07,2.58,1.25,h+.03),(x+.07,2.58,1.25,h+.03)],FR)
bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=1.75,location=(0,-22.6,3.0));t=bpy.context.object;t.data.materials.append(GL);bpy.ops.object.shade_smooth();S.collection.objects.unlink(t);col.objects.link(t)
loft('gun',[(23.6,3.5,.09,.09),(27.2,4.1,.09,.09)],DK,12)
def foil(n,st,m,thk=.12,under=None,vert=False):  # st: span pos, leading x, chord, height
    V=[];Fc=[];pr=[(0,0),(.05,.55),(.15,.85),(.3,1),(.5,.88),(.75,.5),(1,.03)];ring=[(u,v) for u,v in pr]+[(u,-v*.75) for u,v in pr[-2:0:-1]];N=len(ring)
    for y,x,c,z in st:
        for u,v in ring:
            q=v*c*thk/2;V.append((z+q,-(x+u*c),y) if vert else (y,-(x+u*c),z+q))
    for j in range(len(st)-1):
        for i in range(N):Fc.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    Fc+= [tuple(range(N)),tuple(range((len(st)-1)*N,len(st)*N))]
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],Fc);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    o=ob(n,me,[m,under] if under else m)
    if under:
        for p in me.polygons:
            if p.normal.z<-.3:p.material_index=1
for q in(-1,1):
    foil('wing',[(q*0,9.4,10.2,-1.3),(q*8,9.7,9.6,-1.25),(q*18,11.6,7.0,-.2),(q*25,13.0,5.0,.55),(q*26.7,13.9,3.2,.72),(q*27.1,14.8,1.6,.76)],BL,.15,UN)
    foil('tail',[(0,32.4,6.0,1.6),(q*6,33.3,4.6,1.65),(q*9.6,34.4,3.2,1.7),(q*10.5,35.3,1.5,1.7)],BL,.10,UN)
    # aileron and flap gaps
    for y0,y1,x0,x1,z0,z1 in((9,18,17.35,16.75,-.82,.15),(18.5,25,16.7,16.1,.2,.78)):
        me=bpy.data.meshes.new('g');me.from_pydata([(q*y0,-x0,z0+.12),(q*y1,-x1,z1+.02),(q*y1,-x1-.13,z1+.02),(q*y0,-x0-.13,z0+.12)],[],[(0,1,2,3)]);ob('g',me,DK)
foil('fin',[(1.2,29.5,9.6,0),(3,32.0,7.2,0),(7,33.6,5.6,0),(9.6,34.8,3.9,0),(10.2,35.6,2.2,0)],BL,.09,None,True)
def disc(p,r,m,nz,pts=None,k=1):
    n=pts or [(r*math.cos(2*math.pi*i/40),r*math.sin(2*math.pi*i/40)) for i in range(40)];me=bpy.data.meshes.new('d');me.from_pydata([(x,y,0) for x,y in n],[],[tuple(range(len(n)))]);o=ob('d',me,m);o.location=p;o.rotation_euler=nz;return o
star=lambda r:[((r if i%2==0 else r*.382)*math.sin(i*math.pi/5),(r if i%2==0 else r*.382)*math.cos(i*math.pi/5)) for i in range(10)]
def insignia(p,rot,r):
    E=Euler(rot).to_matrix();n=E@Vector((0,0,1));w=r*1.95;h=r*.5
    disc(Vector(p),1,WH,rot,[(-w,-h),(w,-h),(w,h),(-w,h)]);disc(Vector(p)+n*.03,r,NV,rot);disc(Vector(p)+n*.06,1,WH,rot,star(r*.96))
def wz(y,x,top):
    T=[(0,9.4,10.2,-1.3),(8,9.7,9.6,-1.25),(18,11.6,7.0,-.2),(25,13.0,5.0,.55),(26.7,13.9,3.2,.72)];y=abs(y)
    for p,q in zip(T,T[1:]):
        if y<=q[0]:k=(y-p[0])/(q[0]-p[0]);l,c,z=[p[i]+(q[i]-p[i])*k for i in(1,2,3)];break
    u=min(max((x-l)/c,0),1);P=[(0,0),(.05,.55),(.15,.85),(.3,1),(.5,.88),(.75,.5),(1,.03)]
    for p,q in zip(P,P[1:]):
        if u<=q[0]:v=p[1]+(q[1]-p[1])*(u-p[0])/(q[0]-p[0]);break
    return z+(v if top else -v*.75)*c*.075+(.05 if top else -.05)
def instar(x,y):
    r=math.hypot(x,y);a=(math.atan2(x,y))%(2*math.pi/5);a=min(a,2*math.pi/5-a);A=(0,1.);B=(.382*math.sin(math.pi/5),.382*math.cos(math.pi/5));px,py=r*math.sin(a),r*math.cos(a);return (B[0]-A[0])*(py-A[1])-(B[1]-A[1])*(px-A[0])<0
def wstar(yc,xc,r,top):
    nx,ny=110,56;V=[];Fc=[];Mi=[]
    for j in range(ny+1):
        for i in range(nx+1):Y=yc+(i/nx*2-1)*2*r;X=xc-(j/ny*2-1)*r;V.append((Y,-X,wz(Y,X,top)))
    for j in range(ny):
        for i in range(nx):
            x=((i+.5)/nx*2-1)*2;y=(j+.5)/ny*2-1;k=None
            if math.hypot(x,y)<1:k=0 if instar(x/.96,y/.96) else 1
            elif abs(y)<.5 and abs(x)<1.95:k=0
            if k is not None:q=j*(nx+1)+i;Fc.append((q,q+1,q+nx+2,q+nx+1));Mi.append(k)
    me=bpy.data.meshes.new('ws');me.from_pydata(V,[],Fc);ob('ws',me,[WH,NV])
    for p,k in zip(me.polygons,Mi):p.material_index=k;p.use_smooth=True
wstar(-18.2,14.6,2.0,True);wstar(18.2,14.6,2.0,False)
for q in(-1,1):insignia((q*1.86,-27.2,.45),(math.pi/2,0,q*(math.pi/2-.09)),1.35)
def torus(p,r):
    pass
prop=disc((0,-.9,0),6.5,PR,(math.pi/2,0,0))
for i in range(3):
    me=bpy.data.meshes.new('bl');an=i*2*math.pi/3+.4;c,s=math.cos(an),math.sin(an);L=[(.3,-.25),(3,-.45),(6,-.3),(6.4,0),(6,.3),(3,.45),(.3,.25)];me.from_pydata([(x*c-y*s,-.85,x*s+y*c) for x,y in L],[],[tuple(range(7))]);ob('bl',me,mat('q%d'%i,(.05,.05,.05),.5,0,.32))
R=random.Random(5);PL=[]
SP=[(0,0,0),(-36,-48,5),(36,-48,-4),(-72,-96,9),(72,-96,-8)]
if shot in('solo','night'):SP=SP[:1]
for i,p in enumerate(SP):
    o=bpy.data.objects.new('P%d'%i,None);o.instance_type='COLLECTION';o.instance_collection=col;S.collection.objects.link(o);PL.append((o,Vector(p),R.uniform(0,6),R.uniform(0,6)))
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));S.collection.objects.link(cam);S.camera=cam;cam.data.clip_end=5000
sun=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN'));S.collection.objects.link(sun);sun.data.angle=.02
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background']
def look(p,q,roll=0):
    d=Vector(q)-Vector(p);cam.location=p;cam.rotation_euler=(d.to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler()
CF={'chase':(3.1,(.9,.9,1.,),.75,(-.55,.95,-.42)),'over':(3.,(.9,.95,1),.6,(.5,.75,-.5)),'solo':(3.2,(.9,.95,1),.55,(-.75,.5,-.38)),'night':(1.3,(.5,.6,.8),.10,(.6,.7,-.5))}[shot]
sun.data.energy=CF[0];bg.inputs[0].default_value=(*CF[1],1);bg.inputs[1].default_value=CF[2];sun.rotation_euler=Vector(CF[3]).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';C=S.cycles;C.samples=smp;C.use_denoising=True;C.max_bounces=3;C.transparent_max_bounces=6;S.render.film_transparent=True;S.render.threads_mode='FIXED';S.render.threads=1;S.render.use_persistent_data=True
S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=scale;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.view_settings.view_transform='Standard'
for f in range(a,b,stp):
    t=f/24
    for i,(o,p,x,y) in enumerate(PL):
        o.location=p+Vector((1.6*math.sin(t*.8+x),2.2*math.sin(t*.5+y),1.8*math.sin(t*.95+y)));o.rotation_euler=(.012*math.sin(t*.9+x),.035*math.sin(t*.8+x+1),0)
    if shot=='chase':cam.data.angle_y=math.radians(58);look((-78+8*t,-330+13*t,190-6*t),(2-1.5*t,-62,-32))   # behind, left, a little above
    if shot=='over':cam.data.angle_y=math.radians(54);look((84-9*t,196-8*t,-74+4*t),(0,-46,-2))      # ahead of them, low, looking back up
    if shot=='solo':cam.data.angle_y=math.radians(44);look((-74+3.5*t,34-9*t,13),(0,-17+1.2*t,-7))
    S.render.filepath=f'/tmp/sh19/r/{shot}{f:04d}.png';bpy.ops.render.render(write_still=True)
