# the opening film in the glossy look: sky, moon, sea, boats, the dead giant, captains
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));A_=sys.argv;sys.argv=['x'];from gbeasts import *;from gbeasts import limb;import gloss as GL,gcast as GC,scenes as S,captain as C_;from scenes import skyramp,sunlamp,mist,glow,wob;from captain import ease,n1;from mathutils import Matrix,Euler;sys.argv=A_
mt0=mt
def mt(a,b=None,*r,**k):
    k.setdefault('bump',.0012)
    if b is not None:a=tuple(.45*x+.55*y for x,y in zip(a,b))
    return mt0(a,b,*r,**k)
GOLD=lambda:mt((.84,.44,.04),(1.,.74,.20),4.,.16,coat=1.,met=.35)
WOODY=lambda a=(.34,.145,.050),b=(.66,.33,.13):mt(a,b,3.,.32,coat=.7,st=(6,.7,6))
def flat(c,r=.3,coat=.6,e=0.,ec=None):
    m=NT('fl');m.set(Base_Color=c,Roughness=r,Coat_Weight=coat,Coat_Roughness=.12)
    if e:m.set(Emission_Color=ec or c,Emission_Strength=e)
    return m.m
def start(s,ev=0.):
    s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=ev;s.view_settings.gamma=1.;s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=16;s.cycles.volume_bounces=0;s.cycles.sample_clamp_indirect=4
def fade(s,x):s.view_settings.exposure+=-9*(1-x)
def group(f,loc=(0,0,0),rot=(0,0,0),sc=1.,par=None):
    b=set(bpy.data.objects);r=f();n=[o for o in bpy.data.objects if o not in b and o.parent is None];e=link(bpy.data.objects.new('g',None));bpy.context.view_layer.update()
    for o in n:o.parent=e
    e.location=tuple(loc);e.rotation_euler=Euler(tuple(rot),'XYZ');e.scale=(sc,)*3 if np.isscalar(sc) else tuple(sc);e.parent=par;return e
def point(loc,e,c,r):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=tuple(loc);return o
# ---- sky
def stars(seed=3,n=130,e=1.,y=1500,lo=.02,hi=.9,twk=0.):
    r=np.random.default_rng(seed);ms=[glow('star',c,e*k) for c,k in(((1.,.93,.74),1.6),((.72,.88,1.),1.3),((1.,1.,1.),.8))]
    for i in range(n):
        a=r.uniform(-.50,.50);h=r.uniform(lo,hi);R=r.choice([2.0,2.8,4.4],p=[.55,.33,.12])*(1+.22*sin(twk*2.1+i*1.7))
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=R,location=(y*sin(a),y*cos(a),y*h));o=bpy.context.object;o.data.materials.append(ms[i%3]);o.visible_shadow=False;o.visible_diffuse=False
def disc(loc,R,c,e,pw=2.,name='halo'):
    """a soft round glow, facing us"""
    m=NT(name);uv=m.n('TexCoord').outputs['Object'];v=m.n('VectorMath');v.operation='LENGTH';m.l(uv,v.inputs[0]);k=m.math('POWER',m.math('SUBTRACT',1.,m.math('MINIMUM',v.outputs['Value'],1.)),pw);em=m.n('Emission');em.inputs[0].default_value=(*c,1);m.l(m.math('MULTIPLY',k,e),em.inputs[1]);tr=m.n('BsdfTransparent');ad=m.n('AddShader');m.l(em.outputs[0],ad.inputs[0]);m.l(tr.outputs[0],ad.inputs[1]);m.l(ad.outputs[0],m.out.inputs[0])
    o=mesh('halo',[(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[[0,1,2,3]],m.m,False);o.location=tuple(loc);o.scale=(R,)*3;o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;return o
def moonmat(e=.9,warm=0.,name='moon'):
    m=NT(name);v=m.n('TexVoronoi');v.feature='SMOOTH_F1';v.inputs['Scale'].default_value=2.6;v.inputs['Smoothness'].default_value=.25;v.inputs['Randomness'].default_value=.9;m.l(m.obj(),v.inputs['Vector']);cr=m.ramp(v.outputs[0],.20,.27);n=m.ramp(m.noise(1.3,3,.5),.40,.60);lw=m.n('LayerWeight');lw.inputs['Blend'].default_value=.35
    a=(.95,.84-.22*warm,.60-.36*warm);b=(.84,.68-.24*warm,.45-.30*warm);d=(.60,.42-.16*warm,.30-.20*warm);c=m.mix(n,b,a);c=m.mix(m.math('MULTIPLY',m.math('SUBTRACT',1.,cr),.75),c,d);c=m.mix(m.math('MULTIPLY',lw.outputs[1],.85),c,(.30+.35*warm,.34-.10*warm,.58-.40*warm));m.set(Base_Color=(.05,.05,.05),Roughness=.5,Emission_Color=c,Emission_Strength=e);return m.m
TALL=1.07
def moon(C,R,e=.9,warm=0.):bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=C,segments=96,ring_count=64);o=bpy.context.object;o.scale=(R,R,R*TALL);bpy.ops.object.shade_smooth();o.data.materials.append(moonmat(e,warm));return o
def night(C,R,T=0,key=3.2,e=.92,st=1.,warm=0.):
    e*=.80
    skyramp((.16+.25*warm,.40,.66-.20*warm),(.012,.035,.16),1.,(.045+.05*warm,.15,.40),None,T);stars(e=st,twk=T);moon(C,R,e,warm);disc((C[0],C[1]+R*1.15,C[2]),R*2.5,(.30+.5*warm,.52,.86-.4*warm),.55,2.4)
    sunlamp((C[0],C[1]*.8,C[2]+160),(0,0,0),key,(.72,.86,1.) if warm<.5 else (1.,.72,.44),.7);sunlamp((-.55,-.80,.55),(0,0,0),2.5,(.86,.90,1.),.8)
# ---- sea
W8=[(.9,.35,.62,.0),(-.5,.86,.50,1.3),(.25,.97,.85,2.1),(.96,-.28,1.05,4.),(-.82,.57,1.35,.7),(.62,.78,1.7,5.2),(-.22,.97,2.3,3.3)]
AM=(.62,.55,.34,.24,.17,.11,.07)
def swell(amp,T,heave=None):
    def f(x,y):
        x,y=np.asarray(x,float),np.asarray(y,float);h=0
        for (a,b,k,p),A in zip(W8,AM):k2=k*.42;h=h+A*np.sin((a*x+b*y)*k2+p-T*math.sqrt(9.8*k2)*.62)
        h=h*amp*.55
        return h+(heave(x,y) if heave else 0)
    return f
def sea(T,amp=1.,lo=(.004,.065,.24),hi=(.020,.34,.62),foam=(.80,.94,1.),cap=.82,heave=None,y0=-26.,y1=1400.,n=300,rough=.17,holes=()):
    hf=swell(amp,T,heave);u=lin(-1,1,n);v=lin(0,1,n);Y=y0+(y1-y0)*(.10*v+.90*v**3.6);W_=34+(Y-y0)*.80;X=np.sign(u)[:,None]*np.abs(u)[:,None]**1.15*W_[None];Yg=np.repeat(Y[None],n,0);d=np.clip(1-(Yg-250)/500,0,1);Z=hf(X,Yg)*d
    e=.35;gx=(hf(X+e,Yg)-hf(X-e,Yg))/(2*e);gy=(hf(X,Yg+e)-hf(X,Yg-e))/(2*e);P=np.stack([X-gx*.55*d,Yg-gy*.55*d,Z],-1);c=np.clip((Z-(heave(X,Yg)*d if heave else 0))/(amp*.95)*.5+.5,0,1)
    for (x,y,yaw,L,B_) in holes:
        dx,dy=P[...,0]-x,P[...,1]-y;a=dx*cos(yaw)+dy*sin(yaw);b=-dx*sin(yaw)+dy*cos(yaw);k=((a/B_)**2+(b/L)**2)<1;P[...,2][k]-=1.5
    m=NT('water');a=m.attr('h');P_=m.obj();mp=m.n('Mapping');mp.inputs['Location'].default_value=(T*.16,-T*.10,T*.10);m.l(P_,mp.inputs[0]);wp=m.n('VectorMath');wp.operation='ADD';nz_=m.n('TexNoise');nz_.inputs['Scale'].default_value=.35;m.l(mp.outputs[0],nz_.inputs['Vector']);sc_=m.n('VectorMath');sc_.operation='SCALE';sc_.inputs['Scale'].default_value=2.4;m.l(nz_.outputs[1],sc_.inputs[0]);m.l(mp.outputs[0],wp.inputs[0]);m.l(sc_.outputs[0],wp.inputs[1])
    def web(k,w0,w1):v_=m.n('TexVoronoi');v_.feature='DISTANCE_TO_EDGE';v_.inputs['Scale'].default_value=k;m.l(wp.outputs[0],v_.inputs['Vector']);return m.ramp(v_.outputs[0],w1,w0)
    wb=m.math('MULTIPLY',web(.17,.015,.075),m.ramp(m.noise(.11,3,.5),.38,.60));fo=m.math('MULTIPLY',m.ramp(m.math('ADD',a,m.math('MULTIPLY',m.math('SUBTRACT',m.noise(.9,4,.6),.5),.30)),cap+.16,cap+.21),.95);lw=m.n('LayerWeight');lw.inputs['Blend'].default_value=.25;b=m.mix(m.ramp(a,.10,.85),lo,hi);b=m.mix(m.math('MULTIPLY',wb,.55),b,tuple(min(1.,c_*1.9+.10) for c_ in hi))
    m.set(Base_Color=m.mix(fo,b,foam),Roughness=m.math('ADD',rough,m.math('MULTIPLY',fo,.35)),Coat_Weight=.5,Coat_Roughness=.10,Specular_IOR_Level=.35,Emission_Color=m.mix(fo,b,foam),Emission_Strength=.30,Normal=m.bump(m.noise(1.1,3,.5),.035,.5))
    o=grid('sea',P,m.m);at=o.data.attributes.new('h','FLOAT','POINT');at.data.foreach_set('value',c.reshape(-1).astype('f4'));return hf
# ---- boats. ten crews, ten colours
CREWS=[((.62,.045,.030),(.97,.16,.08),(.98,.92,.78)),((.02,.22,.52),(.08,.50,.92),(.98,.95,.86)),((.80,.38,.02),(1.,.72,.10),(.96,.34,.14)),((.05,.34,.16),(.20,.66,.30),(.98,.94,.70)),((.30,.07,.46),(.62,.24,.86),(1.,.86,.94)),((.02,.34,.38),(.10,.70,.72),(1.,.93,.80)),((.66,.16,.28),(1.,.44,.56),(.99,.95,.92)),((.10,.12,.34),(.24,.30,.72),(1.,.80,.30)),((.50,.22,.08),(.90,.50,.20),(.86,.96,.98)),((.34,.36,.42),(.78,.82,.90),(.90,.22,.20))]
def lantern(loc,s=1.,e=26.,pl=0.,par=None):
    def f():
        orb((0,0,0),.20,glow('lamp',(1.,.58,.16),e),(1,1,1.15));g=GOLD();[tube('lr',np.array([(.215*cos(a),.215*sin(a),z) for a in lin(0,2*pi,20)[:-1]]),.030,g,True) for z in(-.16,.17)];[limb('lb',np.array([(.20*cos(a),.20*sin(a),-.17),(.225*cos(a),.225*sin(a),0),(.20*cos(a),.20*sin(a),.18)]),[.018]*3,g,8) for a in(.4,1.97,3.54,5.11)];orb((0,0,.26),.14,g,(1,1,.55))
        if pl:point((0,0,0),pl,(1.,.55,.20),.18)
    return group(f,loc,(0,0,0),s,par)
HATS='tri knit brim bare hood'.split()
def mate(loc,i,s=1.,yaw=0.,lean=0.):
    """one of the crew, far enough off to be a shape and a hat"""
    a,b,c=CREWS[(i*3+1)%10]
    def f():
        ct=mt(a,b,4.,.4,coat=.4);sk=mt(*((((.60,.32,.18),(.86,.52,.32))),((.10,.14,.20),(.24,.32,.42)),((.62,.24,.14),(.94,.46,.28)),((.40,.44,.48),(.70,.76,.80)))[i%4],5.,.3,coat=.5);orb((0,0,.62),.34,ct,(1,.86,1.35));orb((0,0,.26),.27,mt((.10,.07,.06),(.22,.15,.12)),(1,.9,.9));orb((0,-.02,1.22),.30,sk);[limb('ar',np.array([(s_*.30,0,.86),(s_*.46,-.08,.66),(s_*.40,-.24,.56)]),[.10,.095,.09],ct,10) for s_ in(-1,1)];h=HATS[i%5]
        if h=='tri':orb((0,0,1.42),.25,flat((.06,.04,.05)),(1,1,.75));orb((0,0,1.38),.44,flat((.06,.04,.05)),(1,.86,.16))
        elif h=='knit':orb((0,0,1.34),.305,ct,(1,1,.85));orb((0,0,1.64),.09,flat((.95,.92,.85)))
        elif h=='brim':orb((0,0,1.42),.22,flat((.86,.62,.24)),(1,1,.9));orb((0,0,1.38),.46,flat((.86,.62,.24)),(1,1,.10))
        elif h=='hood':orb((0,.05,1.24),.345,ct,(1,1,1.05))
        else:[orb((.16*cos(k),.05+.12*sin(k),1.44),.13,flat((.62,.16,.05))) for k in lin(0,2*pi,7)[:-1]]
    return group(f,loc,(lean,0,yaw),s)
_B={}
def boat(loc,yaw,i,T,hf,sz=1.,lamp=1.,rock=1.,wind=1.,crew=True,tip=0.,lift=0.,vel=(0,0)):
    """a fat clinker boat with a striped sail. bow towards -y at yaw 0 as we meet it, towards +y as it goes"""
    a,b,c=CREWS[i%10];x,y=loc[0]+vel[0]*T,loc[1]+vel[1]*T
    def f():
        hull=mt(a,b,3.,.26,coat=.9,st=(3,.4,3));tr=mt(tuple(.8*k for k in c),c,3.,.3,coat=.7);wd=WOODY();g=GOLD();ys=lin(-1,1,40)
        beam=lambda v:2.55*(1-abs(v)**2.5)**.62+.04;keel=lambda v:-1.2+2.0*abs(v)**3.;sheer=lambda v:1.45+1.75*abs(v)**2.3
        for s in(-1,1):
            for j in range(6):
                X=[]
                for e in lin(0,1,5):
                    q=(j+e)/6;an=q*1.46;bl=.085*(1-e)+.045*sin(e*pi);X.append([(s*(beam(v)*sin(an)**.80+bl),v*8.2*(1+.07*q),keel(v)+(sheer(v)-keel(v))*(1-cos(an))/(1-cos(1.46))) for v in ys])
                grid('h',np.array(X),hull if j not in(4,) else tr,False,1,.10)
            limb('gun',np.array([(s*(beam(v)+.05),v*8.2*1.07,sheer(v)+.06) for v in ys]),[.17]*40,wd,12);limb('gl',np.array([(s*(beam(v)*.965+.17),v*8.2*1.055,sheer(v)-.42) for v in ys]),[.06]*40,g,8)
        for e in(-1,1):limb('stem',smooth([(0,e*7.7,-.8),(0,e*8.7,1.4),(0,e*9.2,3.3),(0,e*8.9,4.5)],16),lin(.24,.17,16),wd,14);orb((0,e*8.82,4.72),.34,g)
        grid('deck',np.array([[(k*2.45*(1-abs(v)**2.5)**.62,v*7.5,.62+1.1*abs(v)**2.6) for k in lin(-1,1,7)] for v in lin(-.97,.97,24)]),mt((.50,.26,.10),(.82,.52,.24),3.,.4,coat=.5,st=(5,.4,5)))
        limb('mast',np.array([(0,.5,.2),(0,.5,6),(0,.5,12.2)]),[.25,.22,.16],wd,14);orb((0,.5,12.5),.30,g);limb('yard',np.array([(-4.1,.15,10.4),(0,.05,10.6),(4.1,.15,10.4)]),[.13,.17,.13],wd,12);[orb((s*4.2,.15,10.4),.20,g) for s in(-1,1)]
        q=lambda u,v:(u*(3.85+.35*sin(v*pi)),.05-1.9*wind*(sin(min(1,v*1.02)*pi)**.75)*(1-.42*u*u)-.06*sin(u*7+T*3)*v,10.35-6.9*v+.35*cos(u*pi)*v-.25*(1-u*u)*v)
        for j in range(7):u0,u1=-1+j*2/7,-1+(j+1)*2/7;grid('sail',np.array([[q(u,v) for u in lin(u0,u1,7)] for v in lin(0,1,22)]),flat(c if j%2 else b,.42,.35,.16),False,1,.07)
        rp=flat((.42,.27,.12),.6,0)
        for s in(-1,1):limb('rl',np.array([(s*4.1,.15,10.35),(s*3.9,.1,7),q(s,1.)]),[.045]*3,rp,8);[tube('r',np.array([(s*2.5,y_,1.7),(0,.5,11.7)]),.040,rp) for y_ in(-2.8,1.2,4.2)]
        [tube('r',np.array([(0,e*8.8,4.4),(0,.5,12.)]),.040,rp) for e in(-1,1)]
        if crew:[mate((x_,y_,.80),i*5+k,1.05,yw) for k,(x_,y_,yw) in enumerate(((.1,-6.,.1),(-1.1,-3.,-.4),(1.2,2.6,.5),(-.9,5.2,2.9)))]
        limb('hk',smooth([(0,-8.3,3.),(0,-8.4,5.2),(0,-7.6,5.6),(0,-7.3,5.2)],12),[.08]*12,wd,8);lantern((0,-7.3,4.65),1.5,24.*min(1.,lamp+.3),420*lamp)
    r=group(f);h=hf(x,y);L=5.;fx,fy=-sin(yaw),cos(yaw);pt=math.atan((hf(x+fx*L,y+fy*L)-hf(x-fx*L,y-fy*L))/(2*L));rl=math.atan((hf(x+fy*2,y-fx*2)-hf(x-fy*2,y+fx*2))/4)
    r.location=(x,y,float(h)*.85-.15+lift);r.rotation_euler=Euler((pt*.9*rock+.035*rock*sin(T*1.25+i)+tip,-rl*.6*rock+.055*rock*sin(T*.95+i*1.7),yaw),'XYZ');r.scale=(sz,)*3;r.name='ship';return r
def hole(loc,yaw,T=0,vel=(0,0),sz=1.):return (loc[0]+vel[0]*T,loc[1]+vel[1]*T,yaw,8.3*sz,2.35*sz)
# ---- trees and huts
def firmesh(k=0):
    n=f'fir{k}'
    if bpy.data.meshes.get(n):return bpy.data.meshes[n]
    H_=(9.,11.5,13.5)[k%3];A=((.012,.13,.095),(.05,.38,.22)),((.03,.20,.05),(.18,.50,.13)),((.01,.12,.14),(.04,.34,.33))
    Vv=[];F=[];mi=[];nt=32;th=lin(0,2*pi,nt+1)[:-1]
    def ringset(R,m):
        i0=len(Vv)
        for r_,z_,wv in R:Vv.extend([(r_*(1+wv*cos(t*8))*cos(t),r_*(1+wv*cos(t*8))*sin(t),z_-.9*wv*r_*(.5+.5*cos(t*8))) for t in th])
        for a in range(len(R)-1):
            for b in range(nt):F.append([i0+a*nt+b,i0+a*nt+(b+1)%nt,i0+(a+1)*nt+(b+1)%nt,i0+(a+1)*nt+b]);mi.append(m)
    ringset([(.50,-.6,0),(.40,.6,0),(.36,H_*.34,0)],1)
    for j in range(4):
        z0=H_*(.15+.195*j);R=H_*(.30-.055*j);h=H_*.37;ringset([(R*.18,z0+.06*h,0),(R*.70,z0-.03*h,.05),(R*.96,z0-.01*h,.12),(R*1.,z0+.06*h,.12),(R*.90,z0+.19*h,.07),(R*.62,z0+.48*h,.03),(R*.32,z0+.78*h,.01),(R*.10,z0+.96*h,0),(.01,z0+h,0)],0)
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,v)) for v in Vv],[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));me.materials.append(mt(*A[k%3],.6,.34,coat=.6));me.materials.append(mt((.22,.09,.03),(.50,.24,.10)));me.polygons.foreach_set('material_index',mi);me.update();return me
def fir(p,k,s,rz,par=None,tilt=(0,0)):o=link(bpy.data.objects.new('p',firmesh(k)));o.location=tuple(p);o.scale=(s,)*3;o.rotation_euler=(*tilt,rz);o.parent=par;return o
def hut(loc,rz,i,lit=1.,s=1.,par=None):
    a,b,c=CREWS[(i*7+2)%10]
    def f():
        w=mt((.72,.52,.34),(.96,.80,.58),3.,.5,coat=.3);r=mt(a,b,4.,.32,coat=.8);wd=WOODY();W=glow('win',(1.,.60,.16),7.*lit+.02);clay([(lambda p:np.linalg.norm(np.maximum(np.abs(p-V(0,0,1.5))-V(1.55,1.25,1.1),0),axis=-1)-.35,(.95,.80,.58),.02)],shiny('hw',.45,.3,.1),k=.24,res=.05)
        for s_ in(-1,1):grid('rf',np.array([[(x,s_*(u*2.35),4.85-2.25*u**1.25+.10*sin(x*3)*u) for x in lin(-2.45,2.45,12)] for u in lin(0,1,10)]),r,False,1,.24)
        limb('rd',np.array([(-2.5,0,4.95),(2.5,0,4.95)]),[.20,.20],wd,12);[orb((x,-1.62,1.75),.40,W,(1,.22,1.15)) for x in(-.95,.95)];[tube('wf',np.array([(x+.43*cos(t),-1.66,1.75+.49*sin(t)) for t in lin(0,2*pi,21)[:-1]]),.075,wd,True) for x in(-.95,.95)];orb((0,-1.60,1.0),.42,wd,(1,.25,1.9));limb('ch',np.array([(1.3,.4,3.6),(1.3,.4,5.9)]),[.30,.34],mt((.50,.22,.14),(.80,.44,.30)),12)
        grid('plat',np.array([[(x*3.2,y*2.5-.6,-.05) for x in lin(-1,1,8)] for y in lin(-1,1,6)]),wd,False,0,.22);[limb('leg',np.array([(x,-2.4,-.1),(x*.8,-.8,-4.5)]),[.18,.16],wd,10) for x in(-2.6,2.6)]
        if lit>.05:point((0,-2.6,2.1),260*lit,(1.,.58,.22),.4)
    return group(f,loc,(0,0,rz),s,par)
_sun=sunlamp
def sunlamp(frm,to,e,c,ang):
    """light from far behind must not burn a white patch in the water: the moon and sun we can see do the shining"""
    _sun(frm,to,e,c,ang);o=[q for q in bpy.data.objects if q.type=='LIGHT' and q.data.type=='SUN'][-1]
    if frm[1]>500:o.visible_glossy=False
_area=area
def area(*a,**k):
    """round lights, so what shines in an eye or on a nose is round too"""
    o=_area(*a,**k);o.data.shape='DISK';return o
def drape(o,Q,r,mat,lift=0.,n=10,name='dr'):
    """a line laid on a thing's surface, seen from in front. Q in the thing's own x,z"""
    bw=bmesh.new();bw.from_mesh(o.data);tr=BVHTree.FromBMesh(bw);s=o.scale[0];P=[]
    for x,z in smooth([V(x,0,z) for x,z in Q],n)[:,[0,2]] if len(Q)>1 else Q:
        h=tr.ray_cast(Vector((x/s,-3,z/s)),Vector((0,1,0)));P.append(V(*(h[0]*s))+V(0,-lift,0) if h[0] else V(x,0,z))
    bw.free();return np.array(P)
def drops(L,mat,n=12):
    """many little balls as one thing. L: (place, size, squash)"""
    u=lin(0,pi,n//2+2)[1:-1];v=lin(0,2*pi,n+1)[:-1];T_=np.array([(0,0,1.)]+[(sin(a)*cos(b),sin(a)*sin(b),cos(a)) for a in u for b in v]+[(0,0,-1.)]);k=len(u);F=[[0,1+j,1+(j+1)%n] for j in range(n)]+[[1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n] for i in range(k-1) for j in range(n)]+[[1+k*n,1+(k-1)*n+(j+1)%n,1+(k-1)*n+j] for j in range(n)]
    N=len(T_);P=np.concatenate([T_*np.array(s)*q+np.array(p) for p,q,s in L]);return mesh('drops',P.tolist(),[[a+i*N for a in f] for i in range(len(L)) for f in F],mat,True)
