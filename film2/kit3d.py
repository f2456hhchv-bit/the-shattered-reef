# everything that stands on the land, built board by board and stone by stone. Local axes: x right, y AWAY from the front (so the front faces -y), z up
import sys;from world2d import *;from scipy.spatial.transform import Rotation as SR
def rz(a):return np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1.]])
def eul(x=0,y=0,z=0):return SR.from_euler('xyz',[x,y,z]).as_matrix()
def along(d):
    d=np.asarray(d,float);d=d/np.linalg.norm(d);u=np.array([0,0,1.]) if abs(d[2])<.95 else np.array([1.,0,0]);x=np.cross(u,d);x/=np.linalg.norm(x);return np.stack([x,np.cross(d,x),d],1)
CUBE=np.array([(a,b,c) for a in(-1,1) for b in(-1,1) for c in(-1,1)],float);CF=np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]])
class Lot:
    """a heap of boards, blocks or poles of one material, kept as a single mesh. every piece has its own shade and its own grain"""
    def __init__(s,seed=1):s.V=[];s.F=[];s.U=[];s.n=0;s.r=np.random.default_rng(seed)
    def add(s,P,F,U):s.V.append(P);s.F+=[tuple(int(i)+s.n for i in f) for f in F];s.U.append(U+s.r.uniform(-40,40,3));s.n+=len(P);return s
    def box(s,c,h,R=None,jit=0.,long_=None):
        h=np.asarray(h,float);L=CUBE*h
        if jit:L=L*(1+s.r.normal(0,jit,(8,3)))
        ax=int(np.argmax(h)) if long_ is None else long_;U=np.roll(CUBE*h,2-ax,axis=1);P=L if R is None else L@np.asarray(R).T;return s.add(P+np.asarray(c,float),CF,U)
    def beam(s,a,b,t,t2=None):a,b=np.asarray(a,float),np.asarray(b,float);return s.box((a+b)/2,(t,t2 or t,np.linalg.norm(b-a)/2),along(b-a),0,2)
    def pole(s,a,b,r0,r1=None,k=10,rings=1):
        a,b=np.asarray(a,float),np.asarray(b,float);R=along(b-a);l=np.linalg.norm(b-a);r1=r0 if r1 is None else r1;th=np.arange(k)/k*2*math.pi;P=[];U=[]
        for i in range(rings+1):q=i/rings;rr=r0+(r1-r0)*q;X=np.stack([np.cos(th)*rr,np.sin(th)*rr,0*th+q*l],1);P.append(X);U.append(X)
        P=np.concatenate(P)@R.T+a;F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(rings) for j in range(k)]+[tuple(range(k))[::-1],tuple(range(rings*k,rings*k+k))];return s.add(P,F,np.concatenate(U))
    def grid(s,X,closed=False):
        n,k=X.shape[:2];F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k if closed else k-1)];u=np.stack([np.broadcast_to(np.linspace(0,.6,k)[None],(n,k)),0*X[...,0],np.broadcast_to(np.linspace(0,1,n)[:,None],(n,k))],-1);return s.add(X.reshape(-1,3),F,u.reshape(-1,3))
    def done(s,name,m,bev=.012,smooth=False,sub=0,thick=0):
        if not s.n:return None
        V=np.concatenate(s.V);o=mesh(name,V.tolist(),s.F,m,smooth,sub);at=o.data.attributes.new('uvw','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',np.concatenate(s.U).astype('f4').ravel())
        if thick:t=o.modifiers.new('t','SOLIDIFY');t.thickness=thick
        if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE'
        return o
# ---------- materials that know which piece they are on
_M={}
def once(f):
    def g(*a):
        k=(f.__name__,)+a
        try:_M[k].name;return _M[k]
        except(KeyError,ReferenceError):_M[k]=f(*a);return _M[k]
    return g
def piece(m):g=m.n('NewGeometry').outputs['Random Per Island'];a=m.n('Attribute');a.attribute_name='uvw';return g,a.outputs['Vector']
def grime(m,c,amt=.5,col=(.075,.095,.035)):   # moss and dirt, more of it low down and in the corners
    g=m.n('NewGeometry');z=m.n('SeparateXYZ');m.l(g.outputs['Position'],z.inputs[0]);n=m.noise(1.7,9,.68,g.outputs['Position']);return m.mix(m.math('MULTIPLY',m.ramp(n,.50,.70),amt),c,col)
@once
def timber(a=(.030,.017,.010),b=(.115,.066,.038),moss=.25,sc=7.):
    m=NT('timber');g,u=piece(m);mp=m.n('Mapping');mp.inputs['Scale'].default_value=(sc*2.6,sc*2.6,sc*.26);m.l(u,mp.inputs[0]);n=m.noise(1.,10,.68,mp.outputs[0]);c=m.mix(m.ramp(n,.30,.68),a,b);c=m.mix(m.math('MULTIPLY',g,.60),c,tuple(x*.45 for x in a));c=grime(m,c,moss);m.set(Base_Color=c,Roughness=.82,Normal=m.bump(n,.010,.8));return m.m
@once
def rockm(a=(.085,.090,.098),b=(.290,.295,.285),moss=.55,sc=2.6):
    m=NT('rockm');g=m.n('NewGeometry');P=g.outputs['Position'];n=m.noise(sc,12,.70,P);f=m.noise(sc*8,8,.72,P);c=m.mix(m.ramp(n,.30,.70),a,b);c=m.mix(m.math('MULTIPLY',g.outputs['Random Per Island'],.45),c,tuple(x*1.3 for x in a));c=m.mix(m.math('MULTIPLY',m.ramp(f,.55,.75),.45),c,tuple(x*.5 for x in a));nz_=m.n('SeparateXYZ');m.l(g.outputs['Normal'],nz_.inputs[0]);c=m.mix(m.math('MULTIPLY',m.math('MULTIPLY',m.ramp(nz_.outputs[2],.25,.85),m.ramp(m.noise(1.3,8,.7,P),.42,.60)),moss),c,(.075,.105,.030));m.set(Base_Color=c,Roughness=.93,Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',f,.35)),.05,1.));return m.m
@once
def daub(t=(.60,.45,.36)):
    m=NT('daub');P=m.n('NewGeometry').outputs['Position'];n=m.noise(2.4,11,.66,P);f=m.noise(24,7,.7,P);z=m.n('SeparateXYZ');m.l(P,z.inputs[0]);c=m.mix(m.ramp(n,.32,.66),tuple(x*.58 for x in t),t);c=m.mix(m.math('MULTIPLY',m.ramp(m.noise(.9,7,.7,P),.50,.68),.45),c,tuple(x*.38 for x in t));m.set(Base_Color=c,Roughness=.95,Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',f,.5)),.03,.8));return m.m
@once
def tile(a=(.17,.052,.030),b=(.33,.115,.062)):
    m=NT('tile');g,u=piece(m);P=m.n('NewGeometry').outputs['Position'];n=m.noise(7,9,.68,P);c=m.mix(g,tuple(x*.62 for x in a),tuple(x*.80 for x in b));c=m.mix(m.math('MULTIPLY',m.ramp(n,.48,.72),.55),c,tuple(x*.35 for x in a));c=m.mix(m.math('MULTIPLY',m.ramp(m.noise(1.1,7,.7,P),.55,.68),.60),c,(.075,.095,.032));m.set(Base_Color=c,Roughness=.85,Normal=m.bump(n,.02,.7));return m.m
@once
def iron(c=(.10,.10,.11),r=.55):return metal('iron3',c,r)
@once
def light_(c=(1,.44,.12),e=3.2):return glow('glow3',c,e)
@once
def clothy(a,b):return cloth('clothy',a,b,420,.9,.3)
@once
def flat(c,r=.7):m=NT('flat');m.set(Base_Color=c,Roughness=r);return m.m
OAKW=((.055,.030,.016),(.21,.125,.070));PALE=((.095,.060,.034),(.31,.200,.115))
def bulb(c,e,col=(1,.52,.18),r=.1):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=col;l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=c;return o
ROOF={36:((.050,.085,.125),(.115,.175,.245)),58:((.17,.052,.030),(.33,.115,.062)),59:((.19,.125,.045),(.37,.265,.105)),60:((.045,.070,.040),(.115,.165,.080)),2:((.15,.030,.022),(.30,.075,.045))}
WALL={37:(.54,.47,.36),61:(.50,.31,.235),43:(.27,.165,.095),62:(.36,.42,.44)}
THEME='little'
def theme(nm):
    """each island has its own colours. Big End is whitewash under blue slate and red tile, and the fort is tarred"""
    global THEME;THEME=nm
    if nm=='big':ROOF.update({45:((.040,.070,.115),(.105,.165,.240)),37:((.16,.045,.026),(.34,.110,.058)),35:((.030,.036,.046),(.085,.098,.120))});WALL.update({61:(.62,.59,.51),62:(.57,.56,.52),36:(.50,.41,.27)})
# ---------- houses, in many shapes
def house(p):
    """p as the game has it: size, roof, wall, width step, storeys, turn, seed, which way the ridge runs"""
    _,rc,wc,ws,st,_,sd,rd=p;r=np.random.default_rng(sd+ws*7+rc);ha=1.05+ws*.35;hb=1.2+(sd%3)*.12;h=1.45+st*.95+(sd%2)*.15;rA=rd%2==0;wood_=wc==43;tb,bd,stn,wl,tl,gl,ir,dr=Lot(1),Lot(2),Lot(3),Lot(4),Lot(5),Lot(6),Lot(7),Lot(8)
    # ridge along x when rA: then the long eave faces the front. otherwise a gable faces it
    hr,hl=(hb,ha) if rA else (ha,hb);rise=hr*1.0;top=h+rise;W=lambda l,c,z:np.array([l,c,z]) if rA else np.array([c,l,z])
    # walls: a body, with gables
    ea=[W(-hl,-hr,.3),W(hl,-hr,.3),W(hl,hr,.3),W(-hl,hr,.3),W(-hl,-hr,h),W(hl,-hr,h),W(hl,hr,h),W(-hl,hr,h),W(-hl,0,top-.05),W(hl,0,top-.05)];wl.add(np.array(ea),[(0,1,5,4),(1,2,6,9,5),(2,3,7,6),(3,0,4,8,7)],np.array(ea))
    for a,b in(((-ha,-hb),(ha,-hb)),((ha,-hb),(ha,hb)),((ha,hb),(-ha,hb)),((-ha,hb),(-ha,-hb))):
        a,b=np.array(a),np.array(b);L=np.linalg.norm(b-a);d=(b-a)/L;an=math.atan2(d[1],d[0])
        for row in range(3):
            q=-.06-.11*(row%2)
            while q<L+.02:l=r.uniform(.20,.42);c=a+d*(q+l/2);stn.box((c[0]+r.normal(0,.007),c[1]+r.normal(0,.007),.065+row*.145),(l/2-.007,.115-.012*row,.070),rz(an+r.normal(0,.03)),.05);q+=l
    if wood_:   # boarded all over
        for sgn in(-1,1):
            for L_,ax in((ha,0),(hb,1)):
                n=int(L_*2/.17)
                for i in range(n):
                    q=-L_+(i+.5)*2*L_/n;hh=h if (ax==0)==rA else h+max(0,rise*(1-abs(q)/hr))-.04;c=(q,sgn*(hb+.018),(.45+hh)/2) if ax==0 else (sgn*(ha+.018),q,(.45+hh)/2);bd.box((c[0]+r.normal(0,.002),c[1]+r.normal(0,.002),c[2]),((L_/n*.96,.020,(hh-.45)/2+r.uniform(-.02,.02)) if ax==0 else (.020,L_/n*.96,(hh-.45)/2+r.uniform(-.02,.02))))
    o=.03
    for X in(-ha,ha):
        for Y in(-hb,hb):tb.beam((X,Y,.42),(X,Y,h+.04),.072)
    def rail(z,t=.05):
        for Y in(-hb-o,hb+o):tb.beam((-ha,Y,z),(ha,Y,z),t,t*.8)
        for X in(-ha-o,ha+o):tb.beam((X,-hb,z),(X,hb,z),t,t*.8)
    rail(.47,.055);rail(h-.05,.060);[rail(1.48+f*.95,.065) for f in range(st)]
    dx=-.55 if ha>1.4 else 0.
    if not wood_:
        for f in range(st+1):
            z0=.47 if f==0 else 1.48+(f-1)*.95;z1=1.48+f*.95 if f<st else h-.05
            for X in np.linspace(-ha,ha,2+int(ha*1.5))[1:-1]:
                if f==0 and abs(X-dx)<.50:continue
                tb.beam((X,-hb-o,z0),(X,-hb-o,z1),.042,.035)
            for Y in np.linspace(-hb,hb,4)[1:-1]:[tb.beam((X,Y,z0),(X,Y,z1),.042,.035) for X in(-ha-o,ha+o)]
            tb.beam((-ha+.02,-hb-o,z0),(-ha+.42,-hb-o,z1),.036,.030);tb.beam((ha-.02,-hb-o,z0),(ha-.42,-hb-o,z1),.036,.030);tb.beam((ha+o,hb,z0),(ha+o,hb-.45,z1),.036,.030)
        for s in(-1,1):   # the gable frame
            tb.beam(W(s*(hl+o),0,h),W(s*(hl+o),0,top-.1),.045,.035);tb.beam(W(s*(hl+o),-hr*.5,h+.0),W(s*(hl+o),-hr*.5,h+rise*.5),.036,.03);tb.beam(W(s*(hl+o),hr*.5,h),W(s*(hl+o),hr*.5,h+rise*.5),.036,.03);tb.beam(W(s*(hl+o),-hr*.5,h+rise*.48),W(s*(hl+o),hr*.5,h+rise*.48),.036,.03)
    # the door, its step, and the windows
    y=-hb-.03
    for i in range(5):dr.box((dx-.26+i*.13,y-.035,.86),(.061,.026,.48))
    tb.box((dx,y-.03,1.39),(.43,.065,.052));[tb.box((dx+k*.37,y-.03,.85),(.048,.065,.50)) for k in(-1,1)];[ir.box((dx,y-.068,z),(.27,.008,.020)) for z in(.60,1.16)];ir.box((dx+.21,y-.075,.84),(.018,.030,.045));stn.box((dx,y-.26,.075),(.48,.24,.075),None,.04);stn.box((dx,y-.48,.03),(.40,.16,.045),None,.05)
    def win(c,side):
        R=rz({0:0,1:math.pi/2,2:-math.pi/2,3:math.pi}[side]);f=lambda x,yy,z:np.array(c)+R@np.array([x,yy,z]);g=lambda L,x,yy,z,h_:L.box(f(x,yy,z),h_,R)
        g(gl,0,.0,0,(.225,.012,.215));[g(tb,k*.245,-.02,0,(.034,.042,.27)) for k in(-1,1)];[g(tb,0,-.02,k*.245,(.30,.050,.034)) for k in(-1,1)];g(tb,0,-.025,0,(.013,.016,.21));[g(tb,0,-.025,k*.075,(.22,.013,.010)) for k in(-1,1)]
        if r.random()<.75:[g(dr,k*.40,-.035,0,(.115,.018,.255)) for k in(-1,1)]
    for f in range(st+1):
        z=1.06+f*1.0
        if f==0:
            if ha>1.4:win((dx+1.2,y,z),0)
        else:win((-.5 if ha>1.4 else -.42,y,z),0);win((.62 if ha>1.4 else .42,y,z),0)
        win((ha+.03,-.05,z),1);win((-ha-.03,.1,z),2)
    if not rA:win((0,y,h+rise*.36),0)
    # roof: every slate laid, sagging a little in the middle
    ov=.30;sl=math.hypot(hr+ov,(hr+ov)*rise/hr);an=math.atan2(rise,hr);t0=top+.05;ra=hl+ov
    for sg in(-1,1):
        R0=eul(-sg*an+sg*.09);rows=int(sl/.165)
        for i in range(rows+1):
            t=(i+.5)/rows*sl;n=int(2*ra/.185)
            for j in range(n+1):
                l=-ra+(j+(.5 if i%2 else 0))*.185
                if l>ra+.02:continue
                sag=-.055*math.cos(l/ra*1.4)*math.sin(t/sl*3.1);c=W(l+r.normal(0,.006),sg*math.cos(an)*t,t0-math.sin(an)*t+sag+r.normal(0,.005));R=eul(-sg*an+sg*.09+r.normal(0,.05),r.normal(0,.03),r.normal(0,.05));R=R if rA else rz(-math.pi/2)@R
                if not(r.random()<.012):tl.box(c,(.088,.118,.014),R,.05,1)
    for j in range(int(2*ra/.24)+1):l=-ra+j*.24;tl.pole(W(l,0,t0+.015),W(min(l+.26,ra+.04),0,t0+.030),.075,.072,10)
    und=[W(-ra,-(hr+ov),t0-math.sin(an)*sl-.095),W(ra,-(hr+ov),t0-math.sin(an)*sl-.095),W(ra,0,t0-.11),W(-ra,0,t0-.11),W(ra,hr+ov,t0-math.sin(an)*sl-.095),W(-ra,hr+ov,t0-math.sin(an)*sl-.095)];bd.add(np.array(und),[(0,1,2,3),(3,2,4,5)],np.array(und))
    for l in(-ra,ra):[tb.beam(W(l,0,t0-.07),W(l,sg*(hr+ov),t0-math.sin(an)*sl-.09),.034,.07) for sg in(-1,1)]
    for l in np.arange(-ra+.15,ra,.34):[tb.beam(W(l,sg*hr*.98,h-.02),W(l,sg*(hr+ov),t0-math.sin(an)*sl-.08),.024) for sg in(-1,1)]
    # chimney
    cx,cy=(ha*.55,hb*.30) if rA else (ha*.30,hb*.45);z0=top-max(.15,(cy if rA else cx)*1.)-.25
    for i in range(int((top+.75-z0)/.125)):
        for k in range(4):q=k*math.pi/2;stn.box((cx+math.cos(q)*.155+r.normal(0,.006),cy+math.sin(q)*.155+r.normal(0,.006),z0+i*.125),(.078,.155+.06*((i+k)%2),.056),rz(q+r.normal(0,.03)),.05)
    stn.box((cx,cy,top+.78),(.29,.29,.045),rz(.03),.03)
    for k in(-1,1):tl.pole((cx+k*.10,cy,top+.80),(cx+k*.10,cy,top+1.0),.065,.055,10)
    if ws==4:tb.beam((dx+.75,-hb,1.78),(dx+.75,-hb-.58,1.78),.032);ir.pole((dx+.75,-hb-.22,1.77),(dx+.75,-hb-.22,1.64),.008,k=6);ir.pole((dx+.75,-hb-.46,1.77),(dx+.75,-hb-.46,1.64),.008,k=6);dr.box((dx+.75,-hb-.34,1.44),(.022,.21,.19))
    wl.done('walls',daub(WALL[wc]),0);bd.done('boards',timber((.050,.028,.015),(.190,.110,.060),.3),.006);tb.done('frame',timber(),.012);stn.done('foot',rockm(),.022);tl.done('roof',tile(*ROOF[rc]),.006);gl.done('panes',light_(),0);ir.done('irons',iron(),.004);dr.done('door',timber((.055,.060,.050),(.16,.19,.16),.1) if sd%3==0 else timber((.07,.028,.014),(.25,.115,.055),.1) if sd%3==1 else timber((.030,.045,.060),(.10,.145,.185),.1),.008)
    for s_ in(0,):
        b=bulb((dx+1.2 if ha>1.4 else 0,-hb-.45,1.0),9,(1,.50,.18),.2)
def lighthouse(p):
    hh=2.6+p[4]*1.0;n=Lot(3);w=Lot(4);b_=Lot(5);t=Lot(1);r=np.random.default_rng(4);rows=int(hh/.17);N_=26
    for i in range(rows):
        y=i*.17+.085;rr=1.02-.3*y/hh;bd=(y/hh*(p[3]+1)+.08)%1;band=.42<bd<.72;L=n if y<.5 else b_ if band else w
        for j in range(N_):
            a=(j+.5*(i%2))/N_*2*math.pi
            if y<1.35 and abs(((a+math.pi/2+math.pi)%(2*math.pi))-math.pi)<.36/rr:continue
            L.box((math.cos(a)*(rr-.06)+r.normal(0,.004),math.sin(a)*(rr-.06)+r.normal(0,.004),y),(.075+.02*(y<.5),rr*math.pi/N_*.985,.083),rz(a+r.normal(0,.012)),.03)
    cylm('core',(0,0,0),(0,0,hh),.90,flat((.05,.045,.04)),32,.60);y=-1.0
    for i in range(4):t.box((-.20+i*.133,y+.07,.65),(.062,.030,.62))
    t.box((0,y+.06,1.34),(.36,.09,.06));[t.box((k*.33,y+.06,.66),(.05,.09,.66)) for k in(-1,1)];n.box((0,y-.16,.06),(.45,.22,.07),None,.04)
    for j in range(20):a=j/20*2*math.pi;t.box((math.cos(a)*.66,math.sin(a)*.66,hh+.05),(.30,.100,.028),rz(a));t.pole((math.cos(a)*.90,math.sin(a)*.90,hh+.07),(math.cos(a)*.90,math.sin(a)*.90,hh+.42),.018,k=6) if j%2==0 else None
    ir=Lot(7);th=np.linspace(0,2*math.pi,41)
    for z in(.28,.43):[ir.beam((math.cos(a)*.90,math.sin(a)*.90,hh+z),(math.cos(b)*.90,math.sin(b)*.90,hh+z),.014) for a,b in zip(th[:-1],th[1:])]
    cylm('lamproom',(0,0,hh+.10),(0,0,hh+.80),.40,flat((.05,.06,.06),.12) if THEME=='big' else light_((1,.62,.22),9.),24)
    for j in range(8):a=j/8*2*math.pi;ir.pole((math.cos(a)*.44,math.sin(a)*.44,hh+.08),(math.cos(a)*.44,math.sin(a)*.44,hh+.82),.022,k=6)
    for z in(.10,.45,.80):[ir.beam((math.cos(a)*.44,math.sin(a)*.44,hh+z),(math.cos(b)*.44,math.sin(b)*.44,hh+z),.018) for a,b in zip(th[:-1],th[1:])]
    cap=Lot(6)
    for i in range(5):
        k=16;r0=.64-i*.125;z=hh+.86+i*.135
        for j in range(k):a=(j+.5*(i%2))/k*2*math.pi;cap.box((math.cos(a)*(r0-.05),math.sin(a)*(r0-.05),z),(.10,r0*math.pi/k*1.02,.014),rz(a)@eul(0,.80,0),.03)
    ir.pole((0,0,hh+1.45),(0,0,hh+1.85),.022,.012);bpy.ops.mesh.primitive_uv_sphere_add(radius=.075,location=(0,0,hh+1.60));bpy.context.object.data.materials.append(iron((.55,.36,.12),.35));bulb((0,-.1,hh+.45),0 if THEME=='big' else 160,(1,.62,.25),.35)
    n.done('foot',rockm(),.025);w.done('white',daub_brick((.62,.60,.53)),.014);b_.done('band',daub_brick((.055,.105,.20) if THEME=='big' else (.42,.085,.055)),.014);t.done('wood',timber(),.008);ir.done('ir',iron(),0);cap.done('cap',tile(*(((.040,.070,.115),(.105,.165,.240)) if THEME=='big' else ((.15,.030,.022),(.34,.085,.050)))),.005)
@once
def daub_brick(t):m=NT('pbrick');g,u=piece(m);P=m.n('NewGeometry').outputs['Position'];n=m.noise(5,10,.7,P);c=m.mix(m.ramp(n,.35,.62),tuple(x*.55 for x in t),t);c=m.mix(m.math('MULTIPLY',g,.35),c,tuple(x*.55 for x in t));c=m.mix(m.math('MULTIPLY',m.ramp(m.noise(1.4,8,.72,P),.56,.66),.8),c,(.20,.18,.155));m.set(Base_Color=c,Roughness=.9,Normal=m.bump(n,.03,.9));return m.m
def crate(p,hh=.33):
    l=Lot(3);d=Lot(4);r=np.random.default_rng(p[6]+3)
    def one(c,h,a):
        R=rz(a);f=lambda x,y,z:np.array(c)+R@np.array([x,y,z]);n=4
        for i in range(n):
            z=(i+.5)/n*2*h
            for s in(-1,1):l.box(f(0,s*(h-.018),z),(h*.97,.018,h/n*.93),R);l.box(f(s*(h-.018),0,z),(.018,h*.94,h/n*.93),R)
            l.box(f((-1+(i+.5)/n*2)*h*.97,0,2*h-.004),(h/n*.92,h*.97,.016),R)
        for a_ in(-1,1):
            for b_ in(-1,1):d.box(f(a_*(h+.004),b_*(h+.004),h),(.045*h/.33,.045*h/.33,h*1.03),R)
        for s in(-1,1):
            for z in(.07,2*h-.07):d.box(f(0,s*(h+.012),z),(h*.95,.014,.045*h/.33),R);d.box(f(s*(h+.012),0,z),(.014,h*.95,.045*h/.33),R)
            d.beam(f(-h*.82,s*(h+.010),.14),f(h*.82,s*(h+.010),2*h-.14),.012,.036) if s<0 else None
    one((0,0,0),hh,0.)
    if p[3]:one((.05,0,hh*2+.01),.25,.4)
    l.done('boards',timber(*PALE,.15),.006);d.done('battens',timber((.060,.036,.020),(.20,.125,.070),.15),.006)
def barrel_(p):
    s=Lot(5);h=Lot(6);l=Lot(7);n=16
    for i in range(n):
        a=i/n*2*math.pi;u=np.linspace(0,1,10);rr=.265+.060*np.sin(u*math.pi);w=math.pi/n*.97;s.grid(np.array([[(math.cos(a+k*w)*(q+t),math.sin(a+k*w)*(q+t),uu*.74) for k,t in((-1,-.004),(-.5,.004),(.5,.004),(1,-.004),(1,-.035),(-1,-.035))] for uu,q in zip(u,rr)]),True)
    th=np.linspace(0,2*math.pi,37)
    for z,q in((.09,.290),(.22,.311),(.52,.311),(.65,.290)):h.grid(np.array([[(math.cos(a)*(q+d),math.sin(a)*(q+d),z+e) for d,e in((.0,-.024),(.013,-.022),(.013,.022),(0,.024))] for a in th]))
    for i in range(5):x=-.208+i*.104;l.box((x,0,.70),(.050,math.sqrt(max(.01,.25**2-x*x)),.013))
    s.done('staves',timber(*OAKW,.25),0,False);h.done('hoops',iron((.15,.14,.13),.5),0);l.done('lid',timber(*PALE,.1),.004)
def lamp_(p):
    t=Lot(1);ir=Lot(7);t.pole((0,0,-.05),(0,0,2.05),.062,.048,9,4);t.beam((-.08,0,1.97),(.44,0,1.97),.030);t.beam((.02,0,1.62),(.24,0,1.94),.020);x=.36
    for a in(-1,1):
        for b in(-1,1):ir.pole((x+a*.088,b*.088,1.56),(x+a*.088,b*.088,1.82),.010,k=5)
    ir.box((x,0,1.555),(.105,.105,.014));ir.pole((x,0,1.83),(x,0,1.93),.155,.02,4);ir.pole((x,0,1.92),(x,0,1.97),.008,k=5);ir.box((x,0,1.83),(.12,.12,.010));t.done('post',timber((.040,.022,.012),(.15,.085,.045),.2),.006);ir.done('ir',iron(),0);box('fl',(x,0,1.69),(.070,.070,.095),light_((1,.42,.10),8.),0,.01);bulb((x,-.02,1.50),70)
def well_(p):
    s=Lot(3);t=Lot(1);r=np.random.default_rng(2)
    for row in range(5):
        for i in range(14):a=(i+.5*(row%2))/14*6.283;s.box((math.cos(a)*.48+r.normal(0,.005),math.sin(a)*.48+r.normal(0,.005),.065+row*.13),(.085,.100,.060),rz(a+r.normal(0,.04)),.05)
    cylm('water',(0,0,.28),(0,0,.30),.42,flat((.006,.012,.016),.05),24)
    for k in(-1,1):t.beam((k*.50,0,0),(k*.50,0,1.80),.045);t.beam((k*.50,0,1.45),(k*.50,-.40,1.66),.024);t.beam((k*.50,0,1.45),(k*.50,.40,1.66),.024)
    t.pole((-.58,0,1.26),(.58,0,1.26),.055,k=10);t.beam((.58,0,1.26),(.58,-.16,1.14),.016);rp=Lot(8);rp.pole((0,0,1.26),(0,0,.86),.014,k=6);[rp.pole((-.16+i*.04,0,1.26),(-.125+i*.04,0,1.26),.072,k=12) for i in range(8)];b=Lot(9)
    for i in range(10):a=i/10*6.283;b.box((math.cos(a)*.105,math.sin(a)*.105,.74),(.010,.034,.10),rz(a))
    tl=Lot(5)
    for sg in(-1,1):
        for i in range(5):
            for j in range(8):tl.box((-.70+j*.185+(i%2)*.09,sg*(.07+i*.135),2.06-i*.118+r.normal(0,.004)),(.088,.100,.013),eul(-sg*.64+r.normal(0,.04),r.normal(0,.03),r.normal(0,.04)),.04)
    tl.pole((-.80,0,2.10),(.84,0,2.10),.05,k=8);t.beam((-.72,0,2.0),(.72,0,2.0),.03)
    for a,b_ in((-.72,-1),(.72,-1),(-.72,1),(.72,1)):t.beam((a,0,2.04),(a,b_*.68,1.50),.022,.035)
    s.done('ring',rockm(),.022);t.done('frame',timber(),.008);rp.done('rope',clothy((.20,.15,.09),(.42,.33,.20)),0,True);b.done('pail',timber(*OAKW,.1),.004);tl.done('roof',tile(*ROOF[p[1]] if p[1] in ROOF else ROOF[36]),.005)
def stall(p):
    t=Lot(1);b=Lot(2);r=np.random.default_rng(6)
    for i in(-1,1):t.beam((i*.9,.5,0),(i*.9,.5,1.84),.045);t.beam((i*.9,-.5,0),(i*.9,-.5,1.50),.045);t.beam((i*.9,.5,1.84),(i*.9,-.5,1.50),.030)
    t.beam((-.95,.5,1.84),(.95,.5,1.84),.03);t.beam((-.95,-.5,1.50),(.95,-.5,1.50),.03)
    for i in range(4):b.box((0,-.44+i*.17,.62),(.96,.080,.022))
    for i in range(11):b.box((-.85+i*.17,-.52,.31),(.080,.016,.29))
    for i in range(8):   # the awning, in stripes, hanging a little between its poles and scalloped along the front
        u=np.linspace(0,1,14);v=np.linspace(0,1,5);X=np.array([[(-1.06+(i+q)*.265,.72-1.50*w,1.99-.47*w-.05*math.sin(w*3.14)-.025*math.sin((i+q)/8*3.14)) for q in v] for w in u]);c=clothy((.20,.030,.022),(.42,.080,.055)) if i%2 else clothy((.48,.43,.33),(.74,.68,.54));grid('awn',X,c,False,1,.006);f=np.array([[(-1.06+(i+q)*.265,-.785-.012*k,1.520-.17*k*(1-.55*(2*q-1)**4)) for q in v] for k in np.linspace(0,1,5)]);grid('fr',f,c,False,1,.006)
    cols=[(.42,.045,.025),(.60,.33,.05),(.14,.22,.035),(.50,.16,.03)]
    for j in range(4):
        x=-.68+j*.45;tr=Lot(4);[tr.box((x+a*.19,-.14,.69),(.014,.25,.055)) for a in(-1,1)];[tr.box((x,-.14+a*.24,.69),(.19,.014,.055)) for a in(-1,1)];tr.done('tray',timber(*PALE,.1),.004)
        for k in range(16):bpy.ops.mesh.primitive_uv_sphere_add(radius=.052*r.uniform(.85,1.1),segments=14,ring_count=9,location=(x-.13+.087*(k%4)+r.normal(0,.006),-.30+.105*(k//4)+r.normal(0,.006),.715+.02*r.random()));o=bpy.context.object;bpy.ops.object.shade_smooth();m=NT('fruit');c=cols[j];n=m.noise(8,5);m.set(Base_Color=m.mix(m.ramp(n,.4,.65),c,tuple(z*.6 for z in c)),Roughness=.35);o.data.materials.append(m.m)
    t.done('frame',timber(),.008);b.done('boards',timber(*OAKW,.2),.006)
def tent(p):
    b=1.0;c1=clothy((.20,.13,.055),(.40,.29,.14));c2=clothy((.36,.31,.23),(.58,.52,.40));n=9
    for i in range(n):
        y0,y1=-b+2*b*i/n,-b+2*b*(i+1)/n
        for s in(-1,1):X=np.array([[(s*1.16*w+s*.03*math.sin(w*7),y0+(y1-y0)*q,1.46*(1-w)-.07*math.sin(w*3.14)-.03*math.sin((i+q)/n*3.14)) for q in(0,.33,.66,1)] for w in np.linspace(0,1,14)]);grid('tent',X,c1 if i%2 else c2,False,1,.008)
    t=Lot(1);t.pole((0,-b-.12,1.47),(0,b+.12,1.47),.035);[t.pole((0,y,0),(0,y,1.47),.035) for y in(-b*.96,b*.96)];mesh('back',[(-1.1,b*.97,0),(1.1,b*.97,0),(0,b*.97,1.42)],[[0,1,2]],c2,False);mesh('in',[(-1.1,-b*.2,0),(1.1,-b*.2,0),(0,-b*.2,1.40)],[[0,1,2]],flat((.02,.016,.012)),False)
    for s in(-1,1):X=np.array([[(s*(.34+.78*w*(1-.35*q)),-b-.02-.10*math.sin(q*3.1),(1.0-q)*1.0*(1-w*.8)) for q in np.linspace(0,1,10)] for w in np.linspace(0,1,8)]);grid('flap',X,c1,False,1,.008)
    rp=Lot(2)
    for s in(-1,1):
        for y in(-.9,0,.9):rp.pole((s*1.12,y,.06),(s*1.55,y*1.15,.0),.010,k=5);t.pole((s*1.55,y*1.15,-.05),(s*1.60,y*1.15,.14),.022,.016,6)
    t.done('poles',timber(),0);rp.done('rope',clothy((.20,.15,.09),(.42,.33,.20)),0)
def belfry(p):
    t=Lot(1);s=Lot(3);r=np.random.default_rng(9);H_=2.9
    for a in(-1,1):
        for b in(-1,1):t.beam((a*.80,b*.80,.15),(a*.62,b*.62,H_),.085);s.box((a*.80,b*.80,.10),(.20,.20,.13),rz(r.normal(0,.05)),.05)
    for z,q in((.55,.775),(1.75,.69),(H_,.62)):
        for a in(-1,1):t.beam((-q-.06,a*q,z),(q+.06,a*q,z),.055);t.beam((a*q,-q-.06,z),(a*q,q+.06,z),.055)
    for a in(-1,1):
        t.beam((-.775,a*.775,.55),(.69,a*.69,1.75),.040);t.beam((a*.775,.775,.55),(a*.69,-.69,1.75),.040)
    for i in range(7):t.box((-.62+i*.207,0,1.82),(.098,.72,.022))
    t.beam((-.66,0,2.72),(.66,0,2.72),.075);tl=Lot(5)
    for k in range(4):
        R=rz(k*math.pi/2)
        for i in range(8):
            w=.98*(1-(i+.3)/8.6);n=max(1,int(2*w/.19))
            for j in range(n):tl.box(R@np.array([-w+(j+.5)*2*w/n,-w*.98,H_+.05+i*.155+r.normal(0,.004)]),(w/n*.96,.115,.014),R@eul(.92+r.normal(0,.04),0,r.normal(0,.03)),.04)
    ir=Lot(7);ir.pole((0,0,H_+1.28),(0,0,H_+1.72),.020,.010);ir.box((.07,0,H_+1.58),(.13,.006,.035));ir.box((-.11,0,H_+1.58),(.03,.006,.060));ir.pole((0,0,2.72),(0,0,2.55),.03)
    if p[3]:belfry_bell()
    t.done('frame',timber(),.012);s.done('pads',rockm(),.025);tl.done('roof',tile(*ROOF[58]),.005);ir.done('ir',iron(),0)
def belfry_bell():
    u=np.linspace(0,1,20);rr=np.interp(u,[0,.10,.35,.70,.90,1],[.03,.17,.22,.27,.33,.37]);th=np.linspace(0,2*math.pi,48,endpoint=False);grid('bell',np.array([[(math.cos(a)*q,math.sin(a)*q,2.22-.56*k) for a in th] for k,q in zip(u,rr)])+[0,-1.18,.16],iron((.60,.37,.13),.30),True,1,.02);cylm('clap',(0,-1.18,2.52),(0,-1.18,1.82),.02,iron(),8);bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,location=(0,-1.18,1.80));bpy.context.object.data.materials.append(iron());t=Lot(5);t.beam((0,-.60,2.52),(0,-1.42,2.52),.050);t.beam((0,-.66,2.05),(0,-1.10,2.50),.034);t.done('arm',timber(),.01)
def forge(p):
    t=Lot(1);s=Lot(3);r=np.random.default_rng(12);tl=Lot(5);ir=Lot(7)
    for x in(-1.15,1.15):
        for y,h in((-.80,1.65),(.80,2.25)):t.beam((x,y,0),(x,y,h),.060)
    t.beam((-1.25,-.80,1.65),(1.25,-.80,1.65),.05);t.beam((-1.25,.80,2.25),(1.25,.80,2.25),.05);[t.beam((x,-.98,1.60),(x,1.0,2.33),.045) for x in(-1.15,0,1.15)]
    for i in range(13):
        w=(i+.5)/13
        for j in range(15):tl.box((-1.36+j*.195+(i%2)*.095,-1.08+2.16*w,1.66+.79*w+r.normal(0,.005)),(.092,.108,.013),eul(.35+.07+r.normal(0,.04),r.normal(0,.03),r.normal(0,.04)),.04)
    for i in range(5):
        for j in range(7):
            x=-.95+j*.155+(i%2)*.07
            if 1<=i<=2 and 2<=j<=4:continue
            s.box((x,.50,.09+i*.15),(.078,.30,.072),rz(r.normal(0,.02)),.05)
    for i in range(12):
        for k in range(4):q=k*math.pi/2;s.box((-.48+math.cos(q)*.17,.66+math.sin(q)*.17,.82+i*.155),(.085,.17+.06*((i+k)%2),.070),rz(q+r.normal(0,.03)),.05)
    box('coals',(-.46,.28,.36),(.24,.14,.12),light_((1,.24,.04),16.),0,.03);bulb((-.46,-.02,.50),120,(1,.36,.09),.15)
    t.pole((.45,-.1,0),(.45,-.1,.46),.20,.18,12);ir.box((.45,-.1,.56),(.26,.095,.075));ir.box((.45,-.1,.49),(.13,.08,.05));ir.pole((.70,-.1,.57),(.95,-.1,.59),.065,.008,10);t.beam((.40,-.12,.66),(.66,-.30,.70),.014);ir.box((.38,-.10,.68),(.05,.085,.04))
    b=Lot(5)
    for i in range(10):a=i/10*6.283;b.box((1.0+math.cos(a)*.20,.35+math.sin(a)*.20,.22),(.014,.066,.22),rz(a))
    cylm('wat',(1.0,.35,.36),(1.0,.35,.38),.19,flat((.01,.02,.025),.05),16)
    for i in range(3):ir.pole((-.9+i*.16,.78,1.25),(-.9+i*.16,.78,1.72),.012,k=5)
    t.done('frame',timber(),.01);s.done('stone',rockm((.065,.062,.060),(.22,.21,.20)),.02);tl.done('roof',tile(*ROOF[36]),.005);ir.done('ir',iron((.16,.16,.17),.42),.010);b.done('tub',timber(*OAKW,.1),.004)
def fire(p):
    s=Lot(3);t=Lot(1);r=np.random.default_rng(3)
    for i in range(10):a=i/10*6.283;s.box((math.cos(a)*.45,math.sin(a)*.45,.06),(.10,.12,.085),rz(a+r.normal(0,.2)),.16)
    for i in range(5):a=i*1.257+.3;t.pole((math.cos(a)*.36,math.sin(a)*.36,.06),(-math.cos(a)*.08,-math.sin(a)*.08,.34),.050,.040,8,3)
    s.done('ring',rockm((.045,.043,.042),(.18,.17,.16)),.03);t.done('logs',timber((.014,.009,.006),(.075,.042,.024),0),.006);cylm('em',(0,0,.0),(0,0,.07),.30,light_((1,.16,.02),9.),20,.24)
    for i in range(7):a=i*.9;u=np.linspace(0,1,12);hh=r.uniform(.32,.62);x,y=math.cos(a)*.11*(i>0),math.sin(a)*.11*(i>0);rr=.085*np.sin((u*.92+.08)*math.pi)**.8*(1-u*.35);grid('flame',np.array([[(x*(1-k)+math.cos(q)*w+.05*math.sin(k*5+i),y*(1-k)+math.sin(q)*w,.10+k*hh) for q in np.linspace(0,6.283,10,endpoint=False)] for k,w in zip(u,rr)]),light_((1,.42,.06),14.) if i%2 else light_((1,.62,.16),18.),True,1)
    bulb((0,-.1,.55),150,(1,.42,.12),.2)
def fence(p):
    t=Lot(1);r=np.random.default_rng(p[5]+5)
    for i in(-1,0,1):t.pole((i*.74+r.normal(0,.01),0,-.1),(i*.74+r.normal(0,.015),r.normal(0,.015),.76),.060,.050,8)
    for z in(.28,.55):t.beam((-.84,-.055,z+r.normal(0,.012)),(.84,-.055,z+r.normal(0,.012)),.022,.052)
    t.done('fence',timber((.050,.036,.024),(.185,.135,.090),.35),.008)
def sign(p):
    t=Lot(1);b=Lot(2);t.pole((0,0,-.05),(0,0,1.30),.050,.045,8);b.box((.10,-.065,1.06),(.44,.018,.085),eul(0,.05,0));b.box((.06,-.065,.86),(.38,.018,.080),eul(0,-.06,0));b.add(np.array([(.54,-.083,1.125),(.54,-.083,.955),(.64,-.083,1.03),(.54,-.047,1.125),(.54,-.047,.955),(.64,-.047,1.03)]),[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],np.zeros((6,3)));ir=Lot(3)
    for z,a,w in((1.085,.05,.30),(1.035,.05,.22),(.88,-.06,.26),(.835,-.06,.16)):ir.box((.02,-.086,z),(w,.003,.011),eul(0,a,0))
    t.done('post',timber(),.006);b.done('boards',timber(*PALE,.2),.006);ir.done('ink',flat((.03,.02,.014)),0)
def anchor(p):
    ir=iron((.085,.070,.062),.75);f=lambda *P:tube('an',np.array(P,float),.055,ir);f((0,0,.12),(0,.12,.75),(0,.26,1.42));a=np.linspace(-1,1,17);tube('arm',np.array([(x*.56,.02,.12+.44*x*x) for x in a]),.060,ir);wd=Lot(1);wd.pole((-.42,.22,1.18),(.42,.22,1.18),.050,.035,8);wd.done('stock',timber(),0)
    for s in(-1,1):mesh('fl',[(s*.60,-.06,.60),(s*.44,-.10,.40),(s*.38,.02,.50),(s*.44,.14,.40),(s*.60,.10,.60),(s*.47,.02,.58)],[[0,1,5],[1,2,5],[2,3,5],[3,4,5],[4,0,5],[0,4,3,2,1]],ir,False)
    q=np.linspace(0,6.283,24,endpoint=False);tube('ring',np.array([(math.cos(x)*.12,.28+.02*math.sin(x),1.53+math.sin(x)*.12) for x in q]),.022,ir,True);rp=clothy((.20,.15,.09),(.42,.33,.20));q=np.linspace(0,25,160);tube('coil',np.array([(.5+math.cos(x)*(.28-.004*x),-.25+math.sin(x)*(.28-.004*x),.03+.0035*x) for x in q]),.026,rp)
def post(p):
    if p[0]==185:   # the fort's stakes: split trunks, sharpened
        r=np.random.default_rng(int(p[6]));t=Lot(int(r.integers(1,99)));z=100/p[0]
        for k in range(6):x=-.59+.236*k;h=1.55+r.uniform(-.12,.14);R=.118+r.uniform(-.01,.012);a=np.array([x+r.normal(0,.01),r.normal(0,.02),-.1]);b=a+[r.normal(0,.03),r.normal(0,.03),h];t.pole(a*z*1.0,b*z,R*z,R*.95*z,9);t.pole(b*z,(b+[0,0,.24])*z,R*.95*z,.008*z,9)
        L_=Lot(3);[L_.beam((-.72*z,-.12*z,q*z),(.72*z,-.12*z,q*z),.035*z) for q in(.55,1.1)];t.done('stake',timber((.050,.030,.017),(.185,.118,.068),.25),.006);L_.done('rail',timber(),.004);return
    t=Lot(1);t.pole((0,0,-1.5),(0,0,.46),.135,.125,12,4);t.done('post',timber((.035,.027,.020),(.135,.105,.078),.35),.012);rp=clothy((.24,.18,.11),(.50,.40,.25))
    for i in range(4):q=np.linspace(0,6.283,24,endpoint=False);tube('rope',np.array([(math.cos(x)*.150,math.sin(x)*.150,.12+i*.045+.01*math.sin(x+i)) for x in q]),.024,rp,True)
    cylm('cap',(0,0,.45),(0,0,.49),.145,iron((.14,.13,.12),.6),14,.12)
def menhir(p):
    sd=p[5]+p[3]*3;r=np.random.default_rng(sd);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1);o=bpy.context.object;me=o.data;P=np.array([v.co[:] for v in me.vertices])
    for _ in range(9):n=r.normal(0,1,3)*[1,1,.45];n/=np.linalg.norm(n);P-=np.maximum(0,P@n-r.uniform(.55,.8))[:,None]*n*.93
    P*=(1+.06*np.array([MN.fractal(Vector(q*2.4+sd),.9,2.1,6) for q in P]))[:,None];P*=[.40,.28,1.02];P[:,2]+=.80;P[:,0]+=.05*P[:,2];me.vertices.foreach_set('co',P.astype('f4').ravel());o.data.materials.append(rockm((.095,.10,.105),(.33,.33,.31),.75))
    if p[3]:
        q=np.linspace(0,1,40);g=light_((.25,.85,1.),2.4)
        from mathutils.bvhtree import BVHTree
        bt=BVHTree.FromPolygons(P.tolist(),[f.vertices[:] for f in me.polygons]);L=[]
        for k in q:
            a=k*10.5;rr=.15*(1-k*.85);h=bt.ray_cast(Vector((.05*1.0+math.cos(a)*rr,-2,1.05+math.sin(a)*rr)),Vector((0,1,0)))
            if h[0]:L.append(h[0]+h[1]*.004)
        if len(L)>6:tube('carve',np.array(L),.011,g)
def deadtree(p):
    """what the Raw leaves standing"""
    r=np.random.default_rng(int(p[0])*3+int(p[6]));m=timber((.060,.050,.042),(.235,.205,.175),.12)
    def limb(a,d,L,R,lv):
        k=9;P=[a]
        for i in range(k):d=d+r.normal(0,.17,3)+np.array([0,0,.05]);d/=np.linalg.norm(d);P.append(P[-1]+d*L/k)
        P=np.array(P);cu=bpy.data.curves.new('limb','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');sp.points.add(k);cu.bevel_depth=1.;cu.bevel_resolution=3
        for i,(a_,q) in enumerate(zip(sp.points,P)):a_.co=(*q,1);a_.radius=R*(1-.80*i/k)*(1+.7*max(0,1-i/1.3)*(lv==0))
        link(bpy.data.objects.new('limb',cu));cu.materials.append(m)
        if lv<3:
            for j in range([6,4,3][lv]):t=r.uniform(.38,1);i=min(k,int(t*k));a_=r.uniform(0,6.28);dd=d*.45+np.array([math.cos(a_),math.sin(a_),r.uniform(-.1,.5)]);limb(P[i],dd/np.linalg.norm(dd),L*r.uniform(.36,.58),R*.40,lv+1)
    limb(np.array([0,0,-.06]),np.array([.12,.05,1.]),1.75,.145,0)
def gun(p):
    """a fort gun on its truck carriage, run out over the sea"""
    w=Lot(3);i=Lot(5);t=Lot(7)
    for s in(-1,1):
        for k,(y,h) in enumerate(((-.30,.20),(0,.16),(.30,.11))):w.box((s*.17,y,.20+h/2+.04),(.045,.16,h/2+.06),None,.02)
        for y in(-.30,.34):t.pole((s*.20,y,.12),(s*.30,y,.12),.12,.12,16);i.pole((s*.29,y,.12),(s*.33,y,.12),.035,.035,8)
    for y in(-.30,.34):w.beam((-.22,y,.12),(.22,y,.12),.035)
    w.box((0,.05,.20),(.15,.44,.03));a=np.array([0,.46,.50]);d=np.array([0,-1.,.06])
    for q0,q1,r0,r1 in((0,.10,.125,.145),(.10,.55,.135,.115),(.55,1.18,.105,.082),(1.18,1.30,.088,.112),(1.30,1.34,.112,.098)):i.pole(a+d*q0,a+d*q1,r0,r1,20)
    for q in(.12,.54,.62):i.pole(a+d*q,a+d*(q+.035),.140-.03*q,.140-.03*q,20)
    i.pole(a-d*.10,a,.045,.06,12);i.pole((-.24,.0,.53),(.24,.0,.53),.035,.035,10);S=[(x*.13+.62,y*.13-.1,.07+z*.11) for z,n in((0,3),(1,2),(2,1)) for x in range(n) for y in range(n)]
    for c in S:bpy.ops.mesh.primitive_uv_sphere_add(radius=.068,location=c,segments=14,ring_count=9);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(iron((.05,.055,.06),.45))
    w.done('car',timber((.10,.030,.018),(.30,.095,.055),.15),.010);t.done('truck',timber(),.008);i.done('barrel',iron((.05,.055,.06),.45),.006)
    st=Lot(9);r=np.random.default_rng(2);[st.box((x*.36+r.normal(0,.02),y*.34+r.normal(0,.02),.005),(.17,.16,.04),rz(r.normal(0,.05)),.05) for x in(-1,0,1) for y in(-1,0,1)];st.done('pad',rockm(),.02)
def crag(x,y,R,seed,m):   # a broken block: flat faces and sharp corners
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1);o=bpy.context.object;me=o.data;P=np.array([v.co[:] for v in me.vertices]);r=np.random.default_rng(seed)
    for _ in range(13):n=r.normal(0,1,3);n/=np.linalg.norm(n);P-=np.maximum(0,P@n-r.uniform(.50,.72))[:,None]*n*.99
    P*=(1+.035*np.array([MN.fractal(Vector(p*3.+seed),.9,2.1,5) for p in P]))[:,None];P*=[1.25,1.05,.95];me.vertices.foreach_set('co',(P*R).astype('f4').ravel());o.location=(x,y,0);o.rotation_euler=(0,0,r.uniform(0,6));o.data.materials.append(m);return o
def rocks(p):
    n=1+p[3];sd=p[6]*1.7+.3;f=lambda a,b:(math.sin(a*12.9898+b*78.233)*43758.5453)%1;m=rockm((.040,.043,.049),(.185,.187,.182),.15) if p[4] else rockm((.060,.064,.070),(.235,.238,.230),.6)
    for i in range(n):
        an=i*2.2+sd;r_=.3+f(i,sd)*.16 if i else .54;x,y=(math.cos(an)*.62,-math.sin(an)*.62) if i else (0,0);q=crag(x,y,r_*1.22,int(p[6]*31+i*7+p[3]),m);q.location[2]=r_*.40-(.62 if p[4] else 0)
def boat(p):
    wet=not p[3];z0=-.62 if wet else .22;c=(.28,.07,.045) if p[1]==2 else (.22,.13,.07);u=np.linspace(-1,1,25);b=Lot(1);t=Lot(2)
    hw=lambda a:.60*max(0,1-abs(a)**2.6)**.62;kl=lambda a:-.40+.16*abs(a)**3;sh=lambda a:.14+.13*abs(a)**2.4
    for s in(-1,1):
        for k in range(6):
            q0,q1=k/6,(k+1.12)/6;X=[]
            for a in u:
                def pt(q):w=hw(a)*math.sin(min(1,q)*1.45)**.75;return (s*(w+.004),a*1.52,kl(a)+(sh(a)-kl(a))*q**1.25)
                A,B=pt(q0),pt(q1);X.append([A,B,(B[0]-s*.020,B[1],B[2]),(A[0]-s*.020,A[1],A[2])])
            (t if k==5 else b).grid(np.array(X),True)
    for y in(-.55,.25,.85):t.box((0,y,-.02),(hw(y/1.52)*.93,.10,.018),None,0,0)
    for y in np.linspace(-1.2,1.2,9):
        for s in(-1,1):w=hw(y/1.52);b.beam((0,y,kl(y/1.52)+.03),(s*w*.86,y,-.05),.014)
    for s in(-1,1):t.beam((s*.12,-1.0,.08),(s*.28,1.05,.10),.018);t.box((s*.115,-1.10,.08),(.055,.15,.010),eul(.0,0,s*.08))
    L=[b.done('hull',timber(tuple(x*.35 for x in c),c,.1),0),t.done('trim',timber(*PALE,.1),.006)]
    for o in L:o.location=(0,0,z0+.1 if wet else z0+.14);o.rotation_euler=(0,0 if wet else .18,0)
def ship(p):
    """a little sloop, or the wreck that never got off the beach"""
    sz=p[3];wreck=p[4];L_=2.5+sz*.0;u=np.linspace(-1,1,33);b=Lot(1);t=Lot(2);d=Lot(3);trim={2:(.34,.085,.055),6:(.55,.50,.40),7:(.13,.12,.10)}.get(p[2],(.3,.1,.06));r=np.random.default_rng(2)
    hw=lambda a:1.02*max(0,1-max(0,-a)**2.3)**.75*(1-.22*max(0,a)**2);kl=lambda a:-1.05+.55*max(0,-a)**3.2+.18*max(0,a)**4;sh=lambda a:.55+.42*max(0,-a)**2+.40*max(0,a)**2.2
    for s in(-1,1):
        for k in range(12):
            if wreck and s>0 and k in(5,6,7):rng=[(0,10),(20,33)]
            elif wreck and k==11:rng=[(0,7),(15,24)]
            else:rng=[(0,33)]
            for i0,i1 in rng:
                X=[]
                for a in u[i0:i1]:
                    def pt(q):w=hw(a)*math.sin(min(1.,q)*1.38)**.62;return (s*w,a*L_,kl(a)+(sh(a)-kl(a))*q**1.15)
                    A,B=pt(k/12),pt((k+1.1)/12);o_=.018 if k in(8,11) else 0;X.append([(A[0]+s*o_,)+A[1:],(B[0]+s*o_,)+B[1:],(B[0]-s*.035,)+B[1:],(A[0]-s*.035,)+A[1:]])
                if len(X)>1:(t if k in(8,11) else b).grid(np.array(X),True)
    for a in np.linspace(-.9,.95,24):w=hw(a)*.96*math.sin(min(1.,max(.02,(.17+.05*a*a-kl(a))/(sh(a)-kl(a)))**(1/1.15))*1.38)**.62-.05;d.box((0,a*L_,.20+.05*a*a),(w,.100,.022),None,0,0) if not(wreck and r.random()<.35) else None
    w=hw(1.)*.95;[t.box((0,L_*1.0,z),(w*(.6+.4*min(1,(z+.9)/1.3)),.04,.085)) for z in np.arange(-.7,1.0,.17)];b.beam((0,-L_*.99,.9),(0,-L_*1.38,1.30),.050);wd=Lot(4);wd.pole((0,-.35,.1),(0,-.35,2.2 if wreck else 5.2),.095,.055 if not wreck else .09,12,5)
    if not wreck:
        wd.pole((-1.5,-.40,4.25),(1.5,-.40,4.25),.045,.045,8);wd.pole((-1.3,-.42,1.95),(1.3,-.42,1.95),.040,.040,8)
        sl=clothy((.50,.45,.35),(.78,.72,.58));rd=clothy((.24,.040,.030),(.46,.095,.065))
        for i in range(7):
            X=np.array([[((-1.38+.02*0)*(1-2*(i+q)/7)*(1-.10*w),-.44-.42*math.sin(w*3.14)**.9*math.sin(max(.001,(i+q)/7)*3.14)**.5,4.20-2.22*w) for q in np.linspace(0,1,6)] for w in np.linspace(0,1,20)]);grid('sail',X,rd if p[7] and i%2 else sl,False,1,.008)
        q=np.linspace(0,1,12);X=np.array([[(.02+.10*math.sin(a*6),-.35+.0+a*.62,5.22-.20*k+.05*math.sin(a*7)) for k in(0,.5,1)] for a in q]);grid('flag',X,rd,False,1,.006)
        rp=Lot(5)
        for s in(-1,1):
            for y in(-.9,-.45,.1,.5):rp.pole((s*hw(y/L_)*1.0,y,sh(y/L_)),(0,-.35,4.35),.012,k=5)
            for k in range(1,9):z=.55+k*.30;q=(z-.55)/3.8;rp.pole((s*1.02*(1-q),-.9+.55*q,z),(s*1.0*(1-q),.5-.85*q,z),.008,k=4)
        rp.pole((0,-L_*1.36,1.28),(0,-.35,5.0),.012,k=5);rp.pole((0,L_*.95,.95),(0,-.35,4.9),.012,k=5);rp.done('ropes',clothy((.10,.075,.045),(.24,.18,.11)),0)
        d.box((0,1.65,.52),(.62,.52,.33));d.box((0,1.65,.88),(.72,.62,.035));box('win',(0,1.11,.56),(.30,.02,.14),light_(),0,0);bulb((0,2.4,1.5),25);box('ln',(0,2.55,1.30),(.07,.07,.10),light_((1,.42,.10),8.),0,.01);d.pole((0,2.0,.9),(0,2.0,1.25),.03)
    else:
        for y in(-1.4,-.9,-.3,.35,.9):s=1;w=hw(y/L_);tube('rib',np.array([(w*math.sin(k*1.4)**.7*.98,y,kl(y/L_)+(sh(y/L_)-kl(y/L_)+.15*((y*7)%1))*k**1.15) for k in np.linspace(.05,1,10)]),.045,timber())
        wd.pole((.2,-.4,2.2),(1.9,.6,.55),.075,.05,10,3);X=np.array([[(.5+1.1*w+.1*math.sin(q*9),-.3+.7*w-.5*q,1.95-1.15*w-.75*q*(1-.3*math.sin(w*9))) for q in np.linspace(0,1,8)] for w in np.linspace(0,1,14)]);grid('rag',X,clothy((.26,.24,.19),(.46,.43,.35)),False,1,.008)
    H_=[b.done('hull',timber((.040,.023,.013),(.155,.088,.048),.3 if not wreck else .6),0),t.done('trim',timber(tuple(x*.4 for x in trim),trim,.1),.006),d.done('deck',timber(*PALE,.15),.006),wd.done('mast',timber(*OAKW,.1),0)]
def kit_(t,p):
    F={0:house,1:lighthouse,5:deadtree,20:gun,7:rocks,8:barrel_,9:crate,11:lamp_,12:post,13:boat,14:fence,15:sign,16:well_,17:stall,18:tent,19:anchor,21:fire,22:menhir,23:ship,25:belfry,27:forge};F[t](p)
