# the game's own view, drawn by the film's renderer: same camera angle, same scale, so the pictures drop straight into the game
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from nell import *;import nell as N,captain as C,rig,human as H;from captain import n1,ease
from mathutils import noise as MN
PITCH=.66
def view(w,h,ppu,at=(0,0,0),spp=32,clear=False):
    """ppu: pixels to one pace across the screen. x is right, y is away, z is up"""
    s=scene(w,h,spp);c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(w,h)/ppu;c.clip_end=400;o=link(bpy.data.objects.new('c',c));d=Vector((0,-math.cos(PITCH),math.sin(PITCH)));o.location=Vector(at)+d*120;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.camera=o;s.render.film_transparent=clear;s.cycles.max_bounces=6;s.cycles.transparent_max_bounces=16;return s
def light(s,key=3.6,warm=(1.,.83,.62),sky_=(.30,.42,.60),k=.62):
    l=bpy.data.lights.new('s','SUN');l.energy=key;l.color=warm;l.angle=.06;link(bpy.data.objects.new('s',l)).rotation_euler=(Vector((.62,.34,-.80))).to_track_quat('-Z','Y').to_euler();wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;n=wd.node_tree.nodes['Background'];n.inputs[0].default_value=(*sky_,1);n.inputs[1].default_value=k
def box(name,c,half,m,rz=0,bev=.02,parent=None):
    X,Y,Z_=half;me=bpy.data.meshes.new(name);me.from_pydata([(a*X,b*Y,c_*Z_) for a in(-1,1) for b in(-1,1) for c_ in(-1,1)],[],[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]]);o=link(bpy.data.objects.new(name,me),m);o.location=c;o.rotation_euler=(0,0,rz) if not isinstance(rz,tuple) else rz
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    if parent:o.parent=parent
    return o
def cylm(name,a,b,r,m,n=20,r2=None):
    a,b=Vector(a),Vector(b);bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=(b-a).length,location=(a+b)/2);o=bpy.context.object;o.name=name;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();o.data.materials.append(m);bpy.ops.object.shade_smooth();b_=o.modifiers.new('b','BEVEL');b_.width=min(.02,r*.2);b_.segments=2;b_.limit_method='ANGLE';return o
def wood(name='wood',a=(.055,.030,.016),b=(.21,.125,.070),axis=2,sc=5.):
    m=NT(name);mp=m.n('Mapping');v=[sc*2.4]*3;v[axis]=sc*.28;mp.inputs['Scale'].default_value=v;m.l(m.obj(),mp.inputs[0]);n=m.n('TexNoise');n.inputs['Scale'].default_value=1.;n.inputs['Detail'].default_value=10;n.inputs['Roughness'].default_value=.68;m.l(mp.outputs[0],n.inputs['Vector']);oi=m.n('ObjectInfo').outputs['Random'];c=m.mix(m.ramp(n.outputs[0],.32,.70),a,b);c=m.mix(m.math('MULTIPLY',oi,.45),c,tuple(x*.45 for x in a));m.set(Base_Color=c,Roughness=.78,Normal=m.bump(n.outputs[0],.03,.9));return m.m
def stone(name='stone',a=(.11,.115,.12),b=(.33,.33,.31),sc=3.):
    m=NT(name);n=m.noise(sc,11,.68);oi=m.n('ObjectInfo').outputs['Random'];c=m.mix(m.ramp(n,.32,.70),a,b);c=m.mix(m.math('MULTIPLY',oi,.55),c,tuple(x*1.25 for x in a));c=m.mix(m.math('MULTIPLY',m.ramp(m.noise(sc*.7,6,.7),.56,.70),.55),c,(.075,.095,.035));m.set(Base_Color=c,Roughness=.92,Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',m.noise(sc*6,7,.7),.4)),.05,.9));return m.m
def plaster(tint=(.62,.55,.43)):
    m=NT('plaster');n=m.noise(2.2,11,.66);f=m.noise(26,6,.7);z=m.n('SeparateXYZ');m.l(m.obj(),z.inputs[0]);c=m.mix(m.ramp(n,.34,.66),tuple(x*.62 for x in tint),tint);c=m.mix(m.math('MULTIPLY',m.ramp(z.outputs[2],.9,.1),m.math('MULTIPLY',m.ramp(n,.3,.6),.75)),c,(.13,.105,.065));m.set(Base_Color=c,Roughness=.95,Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',f,.35)),.03,.8));return m.m
def tiles(name,a,b):
    m=NT(name);oi=m.n('ObjectInfo').outputs['Random'];n=m.noise(7,9,.68);c=m.mix(oi,tuple(x*.55 for x in a),tuple(x*.62 for x in b));c=m.mix(m.math('MULTIPLY',m.ramp(n,.50,.72),.6),c,tuple(x*.35 for x in a));c=m.mix(m.math('MULTIPLY',m.ramp(m.noise(1.3,7,.7),.54,.68),.7),c,(.085,.10,.035));m.set(Base_Color=c,Roughness=.85,Normal=m.bump(n,.02,.7));return m.m
def inst(me,loc,rot,sc=1.):
    o=link(bpy.data.objects.new('i',me));o.location=loc;o.rotation_euler=rot;o.scale=(sc,)*3 if isinstance(sc,(int,float)) else sc;return o
# ---------- the ground: soil, a worn path, and real grass
def ground(w,h,path,seed=1,blades=90000,cx=0,cy=0,res=.05,gcol=((.030,.060,.012),(.115,.165,.040))):
    nx,ny=int(w/res),int(h/res);X,Y=np.meshgrid(np.linspace(-w/2,w/2,nx)+cx,np.linspace(-h/2,h/2,ny)+cy,indexing='ij');D=path(X,Y);f=lambda sc,o,sd:np.array([MN.fractal(Vector((a*sc+sd,b*sc,0)),.9,2.1,o) for a,b in zip(X.ravel()[::1],Y.ravel()[::1])]).reshape(X.shape)
    lo=f(.5,3,seed);hi=f(3.2,5,seed+9);pd=D+hi*.16;Z=lo*.10+hi*.028-.085*np.clip(1-pd/.25,0,1)*(pd<.25);m=NT('soil');a=m.attr('path');n=m.noise(3.2,12,.70);g=m.noise(28,8,.72);peb=m.vor(9.,feature='F1');c=m.mix(m.ramp(n,.32,.68),(.105,.070,.040),(.265,.190,.115));c=m.mix(m.math('MULTIPLY',m.ramp(g,.50,.70),.5),c,(.060,.038,.022));c=m.mix(m.math('MULTIPLY',m.ramp(peb,.20,.10),m.ramp(m.noise(4,3),.50,.62)),c,(.30,.28,.24));turf=m.mix(m.ramp(n,.3,.7),(.022,.036,.010),(.055,.075,.022));m.set(Base_Color=m.mix(a,turf,c),Roughness=.95,Normal=m.bump(m.math('ADD',m.math('ADD',n,m.math('MULTIPLY',g,.5)),m.math('MULTIPLY',m.ramp(peb,.22,.05),.5)),.05,.9))
    o=grid('ground',np.stack([X,Y,Z],-1),m.m);at=o.data.attributes.new('path','FLOAT','POINT');at.data.foreach_set('value',np.clip(1-(pd-.02)/.14,0,1).astype('f4').ravel())
    r=np.random.default_rng(seed);P=np.stack([r.uniform(-w/2,w/2,blades)+cx,r.uniform(-h/2,h/2,blades)+cy],1);ix=np.clip(((P[:,0]-cx+w/2)/w*(nx-1)).astype(int),0,nx-1);iy=np.clip(((P[:,1]-cy+h/2)/h*(ny-1)).astype(int),0,ny-1);d=pd[ix,iy];cl=lo[ix,iy];keep=r.random(blades)<np.clip((d-.03)/.45,0,1)*np.clip(.72+1.0*cl,.25,1);P,ix,iy,d,cl=P[keep],ix[keep],iy[keep],d[keep],cl[keep];k=7;L=(.075+.085*r.random(len(P)))*np.clip(.55+d*.9,.5,1.15)*(1+.7*np.clip(cl,-.5,1));an=r.uniform(0,6.28,len(P));be=r.uniform(.15,.75,len(P))*L;t=np.linspace(0,1,k)[None,:];B=np.stack([P[:,:1]+np.cos(an)[:,None]*be[:,None]*t**2,P[:,1:]+np.sin(an)[:,None]*be[:,None]*t**2,Z[ix,iy][:,None]-.005+L[:,None]*t*(1-.25*t)],-1)
    gm=NT('grass');hi_=gm.n('HairInfo');rd=gm.n('ObjectInfo');ro=hi_.outputs['Random'];c=gm.mix(ro,*gcol);c=gm.mix(gm.math('MULTIPLY',gm.ramp(gm.noise(.55,5,.6),.42,.64),.75),c,(.135,.135,.045));c=gm.mix(gm.math('MULTIPLY',hi_.outputs['Intercept'],.35),c,(.22,.24,.09));gm.set(Base_Color=c,Roughness=.6);tl=gm.n('BsdfTranslucent');gm.l(c,tl.inputs[0]);mx=gm.n('MixShader');mx.inputs[0].default_value=.35;gm.l(gm.p.outputs[0],mx.inputs[1]);gm.l(tl.outputs[0],mx.inputs[2]);gm.l(mx.outputs[0],gm.out.inputs[0]);strands('grass',B,.0075,.0018,gm.m);return o
# ---------- a timber-framed house
def house(x,y,rz,w=2.9,d=2.3,h=1.75,roof=((.17,.052,.030),(.33,.115,.062)),wall=(.60,.45,.36),seed=1):
    r=np.random.default_rng(seed);root=link(bpy.data.objects.new('house',None));before=set(bpy.data.objects);pl=plaster(wall);tb=wood('timber',(.030,.017,.010),(.115,.066,.038));st=stone();tl=tiles('tiles',*roof);gl=glow('win',(1,.44,.12),3.2)
    a,b=w/2,d/2;rise=b*1.02;V=[(-a,-b,.3),(a,-b,.3),(a,b,.3),(-a,b,.3),(-a,-b,h),(a,-b,h),(a,b,h),(-a,b,h),(-a,0,h+rise),(a,0,h+rise)];mesh('wall',V,[[0,1,5,4],[1,2,6,9,5],[2,3,7,6],[3,0,4,8,7]],pl,False)
    # footing of laid stones
    for k,(p0,p1) in enumerate((((-a,-b),(a,-b)),((a,-b),(a,b)),((a,b),(-a,b)),((-a,b),(-a,-b)))):
        L=math.hypot(p1[0]-p0[0],p1[1]-p0[1]);an=math.atan2(p1[1]-p0[1],p1[0]-p0[0])
        for row in range(2):
            q=-.05-.1*row
            while q<L:
                l=r.uniform(.20,.38);c=(p0[0]+math.cos(an)*(q+l/2)+r.normal(0,.008),p0[1]+math.sin(an)*(q+l/2)+r.normal(0,.008),.09+row*.17);box('st',c,(l/2-.008,.115,.080),st,an+r.normal(0,.03),.03);q+=l
    bm=lambda p,q_,t=.065:box('beam',tuple((np.array(p)+np.array(q_))/2),(t,t,np.linalg.norm(np.array(q_)-np.array(p))/2+t*.5),tb,tuple((Vector(q_)-Vector(p)).to_track_quat('Z','Y').to_euler()),.012)
    for X in(-a,a):
        for Y in(-b,b):bm((X,Y,.3),(X,Y,h+.05),.075)
    for Y in(-b,b):bm((-a,Y,h-.06),(a,Y,h-.06));bm((-a,Y,.34),(a,Y,.34));bm((-a,Y,1.05),(a,Y,1.05),.045)
    for X in(-a,a):bm((X,-b,h),(X,b,h));bm((X,-b,.34),(X,b,.34));bm((X,-b,h-.10),(X,0,h+rise-.12),.06);bm((X,b,h-.10),(X,0,h+rise-.12),.06);bm((X,0,h),(X,0,h+rise),.05);bm((X,-b*.55,.34),(X,-b*.55,h),.045);bm((X,b*.5,.34),(X,b*.5,h),.045)
    for X in(-a*.42,a*.30,a*.72):bm((X,-b,.34),(X,-b,h),.045)
    bm((-a,-b,.4),(-a*.46,-b,1.0),.04);bm((a,-b,.4),(a*.74,-b,1.0),.04)
    # door and windows
    dx=-a*.06
    for i in range(5):box('dr',(dx-.24+i*.12,-b-.035,.80),(.056,.028,.50),wood('door',(.07,.030,.014),(.24,.12,.058)),0,.01)
    ir=metal('iron',(.10,.10,.11),.55);box('hinge',(dx,-b-.07,1.1),(.27,.010,.022),ir,0,.004);box('hinge',(dx,-b-.07,.52),(.27,.010,.022),ir,0,.004);box('fr',(dx,-b-.03,1.34),(.36,.06,.05),tb,0,.012);box('fr',(dx-.33,-b-.03,.82),(.045,.06,.52),tb,0,.012);box('fr',(dx+.33,-b-.03,.82),(.045,.06,.52),tb,0,.012);box('step',(dx,-b-.25,.07),(.42,.20,.07),st,.02,.03)
    def win(x0,y0,z0,side):
        ux=(0,1) if side else (1,0);o=(.03,0) if side else (0,-.03);box('pane',(x0+o[0]*.3,y0+o[1]*.3,z0),(.20,.012,.19) if not side else (.012,.20,.19),gl,0,0)
        for k in(-1,1):box('wf',(x0+ux[0]*.21*k+o[0],y0+ux[1]*.21*k+o[1],z0),(.030,.035,.23),tb,0,.008);box('wf',(x0+o[0],y0+o[1],z0+.21*k),(.24 if not side else .035,.035 if not side else .24,.028),tb,0,.008)
        box('wf',(x0+o[0],y0+o[1],z0),(.012,.02,.20),tb,0,.003);box('wf',(x0+o[0],y0+o[1],z0),(.20 if not side else .02,.02 if not side else .20,.012),tb,0,.003)
    win(-a*.70,-b,1.28,0);win(a*.52,-b,1.28,0);win(a,-b*.02,1.28,1);win(a,0,h+rise*.42,1)
    # roof: every tile its own
    me=bpy.data.meshes.new('tile');bm_=bmesh.new();bmesh.ops.create_cube(bm_,size=1);bm_.to_mesh(me);me.materials.append(tl);ov=.30;sl=math.hypot(b+ov,(b+ov)*rise/b);an=math.atan2(rise,b);top=h+rise+.05
    for sg in(-1,1):
        rows=int(sl/.165)
        for i in range(rows+1):
            t=(i+.5)/rows*sl;yy=sg*math.cos(an)*t;zz=top-math.sin(an)*t;n=int((w+2*ov)/.185)
            for j in range(n+1):
                xx=-w/2-ov+(j+(.5 if i%2 else 0))*.185
                if xx>w/2+ov:continue
                sag=-.05*math.cos(xx/w*2.6)*math.sin(t/sl*3.1);o=inst(me,(xx+r.normal(0,.006),yy+r.normal(0,.008),zz+sag+r.normal(0,.005)),(-sg*an+r.normal(0,.05)+sg*.09,r.normal(0,.035),r.normal(0,.05)),(.176,.235,.030))
    for j in range(int((w+2*ov)/.24)+1):o=cylm('ridge',(-w/2-ov+j*.24,0,top+.03-.05*math.cos((-w/2-ov+j*.24)/w*2.6)*0),(-w/2-ov+j*.24+.25,0,top+.03),.075,tl,12)
    under=mesh('under',[(-w/2-ov,-(b+ov),top-math.sin(an)*sl-.05),(w/2+ov,-(b+ov),top-math.sin(an)*sl-.05),(w/2+ov,0,top-.06),(-w/2-ov,0,top-.06),(w/2+ov,b+ov,top-math.sin(an)*sl-.05),(-w/2-ov,b+ov,top-math.sin(an)*sl-.05)],[[0,1,2,3],[3,2,4,5]],tb,False)
    for X in(-w/2-ov,w/2+ov):
        for sg in(-1,1):bm((X,0,top-.10),(X,sg*(b+ov),top-math.sin(an)*sl-.10),.035)
    # chimney
    cx,cy=-a*.45,b*.38
    for i in range(9):
        for k in range(4):q=k*math.pi/2+i*.0;box('ch',(cx+math.cos(q)*.15+r.normal(0,.006),cy+math.sin(q)*.15+r.normal(0,.006),h+rise*.35+i*.125),(.085 if k%2==0 else .20,.20 if k%2==0 else .085,.058),st,r.normal(0,.03),.018)
    box('cap',(cx,cy,h+rise*.35+9*.125+.01),(.29,.29,.045),st,.03,.02)
    for o in set(bpy.data.objects)-before:
        if o is not root and o.parent is None:o.parent=root
    root.location=(x,y,0);root.rotation_euler=(0,0,rz);return root
# ---------- small things
def barrel(x,y,s=1.,lid=True):
    m=wood('stave',(.060,.032,.016),(.235,.135,.070));ir=metal('hoop',(.16,.15,.145),.5)
    for i in range(14):
        a=i/14*6.283;u=np.linspace(0,1,12);rr=.255+.060*np.sin(u*math.pi);w=.122;P=[]
        for uu,q in zip(u,rr):P.append([(math.cos(a+k*w/.3/2)*(q+t),math.sin(a+k*w/.3/2)*(q+t),uu*.72) for k,t in((-1,0),(1,0),(1,-.03),(-1,-.03))])
        o=grid('stave',np.array(P)*s+[x,y,0],m,True)
    for z,q in((.10,.283),(.22,.306),(.50,.306),(.62,.283)):tube('hoop',[(x+math.cos(a)*q*s,y+math.sin(a)*q*s,z*s) for a in np.linspace(0,6.283,40,endpoint=False)],.016*s,ir,True)
    for i in range(4):box('lid',(x+(-.19+i*.127)*s,y,.675*s),(.060*s,(.235-.07*abs(i-1.5)**1.5*.6)*s,.015*s),m,0,.006)
def crate(x,y,z,h,rz):
    m=wood('crate',(.085,.050,.026),(.30,.185,.100),0);r=link(bpy.data.objects.new('crate',None));n=4
    for f in range(4):
        q=f*math.pi/2
        for i in range(n):o=box('cb',(math.cos(q)*h,math.sin(q)*h,(i+.5)/n*2*h),(.020,h*.96,h/n*.93),m,q,.004);o.parent=r
        for k in(-1,1):o=box('cc',(math.cos(q)*(h+.016)-math.sin(q)*k*h*.88,math.sin(q)*(h+.016)+math.cos(q)*k*h*.88,h),(.014,h*.13,h*1.02),m,q,.006);o.parent=r
    for i in range(n):o=box('ct',((-1+(i+.5)/n*2)*h,0,2*h),(h/n*.93,h*1.02,.014),m,0,.006);o.parent=r
    r.location=(x,y,z);r.rotation_euler=(0,0,rz);return r
def rock(x,y,R,seed,m):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1);o=bpy.context.object;me=o.data;P=np.array([v.co[:] for v in me.vertices]);r=np.random.default_rng(seed)
    for _ in range(11):n=r.normal(0,1,3);n/=np.linalg.norm(n);d=P@n;c=r.uniform(.55,.85);P-=np.maximum(0,d-c)[:,None]*n*.92
    P*=(1+.05*np.array([MN.fractal(Vector(p*2.2+seed),.9,2.1,6) for p in P]))[:,None];P*=[1.15,1,.78];me.vertices.foreach_set('co',(P*R).astype('f4').ravel());o.location=(x,y,R*.32);o.rotation_euler=(0,0,r.uniform(0,6));o.data.materials.append(m);return o
def lamp(x,y):
    m=wood('post',(.040,.022,.012),(.15,.085,.045));ir=metal('iron',(.10,.10,.11),.55);cylm('p',(x,y,0),(x,y,2.05),.060,m,10,.048);box('arm',(x+.17,y,1.97),(.24,.032,.032),m,0,.008);tube('br',[(x+.03,y,1.70),(x+.12,y,1.84),(x+.26,y,1.95)],.016,ir);box('lt',(x+.36,y,1.70),(.072,.072,.095),glow('lg',(1,.42,.10),7.),0,.01)
    for a,b in((-1,-1),(-1,1),(1,-1),(1,1)):cylm('b',(x+.36+a*.08,y+b*.08,1.58),(x+.36+a*.08,y+b*.08,1.82),.010,ir,6)
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.155,radius2=.02,depth=.10,location=(x+.36,y,1.87),rotation=(0,0,.785));bpy.context.object.data.materials.append(ir);box('bs',(x+.36,y,1.575),(.095,.095,.014),ir,0,.004);l=bpy.data.lights.new('p','POINT');l.energy=60;l.color=(1,.52,.18);l.shadow_soft_size=.1;link(bpy.data.objects.new('p',l)).location=(x+.36,y-.02,1.52)
# ---------- an oak with leaves on it
def leafmat(a,b,name='leaf'):
    m=NT(name);oi=m.n('ObjectInfo').outputs['Random'];ge=m.n('NewGeometry').outputs['Random Per Island'];c=m.mix(ge,a,b);c=m.mix(m.math('MULTIPLY',m.ramp(m.noise(1.1,4),.45,.65),.45),c,(.16,.15,.035));m.set(Base_Color=c,Roughness=.5);tl=m.n('BsdfTranslucent');m.l(c,tl.inputs[0]);mx=m.n('MixShader');mx.inputs[0].default_value=.40;m.l(m.p.outputs[0],mx.inputs[1]);m.l(tl.outputs[0],mx.inputs[2]);m.l(mx.outputs[0],m.out.inputs[0]);return m.m
def leaves(C_,n,size,m,r,up=.35):
    # many small folded leaves as one mesh
    c=C_[r.integers(0,len(C_),n)];P=c[:,:3]+r.normal(0,1,(n,3))*c[:,3:4]*.50;N_=P-c[:,:3];N_[:,2]+=up*c[:,3];N_+=r.normal(0,.35,(n,3))*c[:,3:4];N_/=np.linalg.norm(N_,axis=1)[:,None];t=np.cross(N_,r.normal(0,1,(n,3)));t/=np.linalg.norm(t,axis=1)[:,None];b=np.cross(N_,t);s=(size*r.uniform(.6,1.25,n))[:,None];V=np.stack([P-t*s,P-b*s*.48+N_*s*.10,P+t*s*1.05-N_*s*.12,P+b*s*.48+N_*s*.10],1).reshape(-1,3);F=np.arange(n*4).reshape(n,4);o=mesh('leaves',V.tolist(),F.tolist(),m,False);return o
def oak(x,y,s=1.,seed=3,col=((.020,.050,.010),(.085,.135,.028)),n=26000):
    r=np.random.default_rng(seed);bk=NT('bark');q=bk.noise(9,11,.7);w=bk.n('TexWave',bands_direction='X');w.inputs['Scale'].default_value=3;w.inputs['Distortion'].default_value=9;w.inputs['Detail'].default_value=6;bk.l(bk.obj(),w.inputs['Vector']);bk.set(Base_Color=bk.mix(bk.ramp(q,.3,.7),(.045,.030,.020),(.165,.120,.080)),Roughness=.95,Normal=bk.bump(bk.math('ADD',q,w.outputs[1]),.06,1.));ends=[]
    def limb(p,d,L,R,lv):
        pts=[p];k=7
        for i in range(k):d=d+r.normal(0,.13,3)+np.array([0,0,.05*(lv>0)]);d/=np.linalg.norm(d);pts.append(pts[-1]+d*L/k)
        pts=np.array(pts);cu=bpy.data.curves.new('limb','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');sp.points.add(len(pts)-1);cu.bevel_depth=1.;cu.bevel_resolution=4
        for i,(a,pp) in enumerate(zip(sp.points,pts)):a.co=(*pp,1);a.radius=R*(1-.62*i/k)*(1+.55*max(0,1-i/1.4)*(lv==0))
        o=link(bpy.data.objects.new('limb',cu));cu.materials.append(bk.m)
        if lv<3:
            for j in range([5,4,3][lv]):t=r.uniform(.45,1);i=min(k,int(t*k));a=r.uniform(0,6.28);dd=d*.55+np.array([math.cos(a),math.sin(a),r.uniform(.05,.75)])*.85;limb(pts[i],dd/np.linalg.norm(dd),L*r.uniform(.52,.72),R*.42,lv+1)
        if lv>=2:ends.append((*pts[-1],L*.55))
    limb(np.array([x,y,-.05]),np.array([.04,.02,1.]),1.35*s,.155*s,0);E=np.array(ends);E[:,3]=np.clip(E[:,3],.20*s,.36*s);leaves(E,int(n),.052*s,leafmat(*col),r)
def bush(x,y,s=1.,seed=5,berry=True):
    r=np.random.default_rng(seed);E=np.array([(x+math.cos(a)*.24*s*k,y+math.sin(a)*.24*s*k,(.24+.10*(1-k))*s,.27*s) for a,k in zip(r.uniform(0,6.28,16),r.random(16)**.5)]);leaves(E,int(5200*s),.040,leafmat((.018,.045,.012),(.075,.125,.030)),r,.5)
    if berry:
        m=NT('berry');m.set(Base_Color=(.16,.010,.050),Roughness=.18,Subsurface_Weight=.3,Subsurface_Scale=.01)
        for _ in range(26):a=r.uniform(0,6.28);e=r.uniform(.15,1.35);bpy.ops.mesh.primitive_uv_sphere_add(radius=.021,location=(x+math.cos(a)*.37*s*math.cos(e),y+math.sin(a)*.37*s*math.cos(e),.22*s+.34*s*math.sin(e)),segments=10,ring_count=7);bpy.context.object.data.materials.append(m.m)
def well(x,y):
    st=stone('wst');r=np.random.default_rng(2);tb=wood('wtb')
    for row in range(5):
        for i in range(13):a=(i+.5*(row%2))/13*6.283;box('ws',(x+math.cos(a)*.44+r.normal(0,.006),y+math.sin(a)*.44+r.normal(0,.006),.075+row*.135),(.078,.100,.060),st,a+r.normal(0,.04),.024)
    bpy.ops.mesh.primitive_cylinder_add(radius=.38,depth=.02,location=(x,y,.45));bpy.context.object.data.materials.append(glow('dark',(.01,.02,.025),.3))
    for k in(-1,1):cylm('wp',(x+k*.46,y,.0),(x+k*.46,y,1.62),.045,tb,8)
    cylm('wr',(x-.5,y,1.20),(x+.5,y,1.20),.060,tb,12);cylm('wrope',(x,y,1.2),(x,y,.5),.014,wood('rp',(.2,.15,.09),(.42,.33,.2)),6);tl=tiles('wt',(.050,.085,.115),(.12,.18,.22))
    for sg in(-1,1):
        for i in range(4):
            for j in range(7):box('wt',(x-.60+j*.20+(i%2)*.1*0+r.normal(0,.005),y+sg*(.07+i*.125),1.86-i*.085+r.normal(0,.004)),(.095,.085,.013),tl,(-sg*.60+r.normal(0,.04),r.normal(0,.03),r.normal(0,.04)),.006)
if __name__=='__main__':pass
