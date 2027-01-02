# the second lot of wild things: python3 wild_b.py OUTDIR [names]
from wild import *;import wild as W_
JOB={}
def limb_(pts,R0,R1,m):
    cu=bpy.data.curves.new('limb','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');sp.points.add(len(pts)-1);cu.bevel_depth=1.;cu.bevel_resolution=3
    for i,(a,q) in enumerate(zip(sp.points,pts)):a.co=(*q,1);a.radius=R0+(R1-R0)*i/(len(pts)-1)
    link(bpy.data.objects.new('limb',cu));cu.materials.append(m)
def grow(r,p,d,L,k,wob,up):
    P=[np.array(p,float)];d=np.array(d,float)
    for i in range(k):d=d+r.normal(0,wob,3)+np.array([0,0,up]);d/=np.linalg.norm(d);P.append(P[-1]+d*L/k)
    return np.array(P),d
def willow(s,sd):
    """leaning trunk, a round head, and long hair to the ground"""
    r=np.random.default_rng(sd);bk=K.timber((.045,.038,.026),(.170,.140,.095),.5);P,d=grow(r,(0,0,-.05),(.10*(-1)**sd,0,1),1.25*s,8,.06,.05);limb_(P,.17*s,.10*s,bk);tips=[]
    for j in range(9):
        a=j*.698+r.normal(0,.2);q,_=grow(r,P[-1-(j%3)],(math.cos(a),math.sin(a),1.1),.95*s*r.uniform(.8,1.15),7,.10,-.05);limb_(q,.070*s,.018*s,bk);tips+=[q[-1],q[-2],q[-4]]
    C_=[];G=[]
    for t in tips:
        for _ in range(34):
            a=r.uniform(0,6.28);o=np.array([math.cos(a),math.sin(a)])*r.uniform(.05,.42)*s;z0=t[2]+r.uniform(-.05,.22)*s;L=min(z0-.10,r.uniform(.8,1.75)*s);u=np.linspace(0,1,12);C_.append(np.stack([t[0]+o[0]*np.minimum(1,u*2.5)*1.0+.05*np.sin(u*5+a),t[1]+o[1]*np.minimum(1,u*2.5)+.05*np.cos(u*4+a),z0+.10*s*np.sin(np.minimum(1,u*3)*math.pi)-L*u**1.25],1))
    C_=np.array(C_);hm=NT('wh');hi=hm.n('HairInfo');hm.set(Base_Color=hm.mix(hi.outputs['Random'],(.085,.115,.030),(.24,.28,.085)),Roughness=.6);strands('wh',C_,.010*s,.005*s,hm.m)
    E=C_[:,1:,:].reshape(-1,3);n=32000;i=r.integers(0,len(E),n);B=E[i]+r.normal(0,.018,(n,3));dn=np.stack([r.normal(0,.45,n),r.normal(0,.45,n),-np.ones(n)],1);dn/=np.linalg.norm(dn,axis=1)[:,None];L=.085*s;sd_=np.cross(dn,r.normal(0,1,(n,3)));sd_/=np.linalg.norm(sd_,axis=1)[:,None];w=.014*s
    V=np.stack([B,B+dn*L*.5+sd_*w,B+dn*L,B+dn*L*.5-sd_*w],1).reshape(-1,3);mesh('wl',V.tolist(),np.arange(n*4).reshape(n,4).tolist(),leafmat((.070,.105,.022),(.235,.285,.080),'willow'),False)
def thorn(s,sd):
    """black, crooked, all elbows, white with blossom, with blue sloes"""
    r=np.random.default_rng(sd);bk=K.timber((.012,.010,.010),(.050,.040,.038),.4);E=[];C_=[]
    def go(p,d,L,R,lv):
        P,q=grow(r,p,d,L,5,.30,.05);limb_(P,R,R*.45,bk)
        for _ in range(3):t=P[r.integers(1,6)];a=r.normal(0,1,3);a/=np.linalg.norm(a);C_.append(np.stack([t+a*.13*s*u for u in np.linspace(0,1,4)]))
        if lv<3:
            for j in range([4,4,3][lv]):i=r.integers(2,6);dd=q*.35+r.normal(0,.75,3)+np.array([0,0,.25]);go(P[i],dd/np.linalg.norm(dd),L*r.uniform(.55,.8),R*.55,lv+1)
        else:E.append((*P[-1],.15*s));E.append((*P[3],.12*s))
    for j in range(3):a=j*2.1+sd;go((.05*math.cos(a),.05*math.sin(a),-.04),(math.cos(a)*.6,math.sin(a)*.6,1),.85*s,.085*s,0)
    strands('th',np.array(C_),.010*s,.001,bk);E=np.array(E);leaves(E,9000,.030*s,leafmat((.030,.050,.018),(.085,.125,.045),'tl'),r,.8);leaves(E,15000,.026*s,leafmat((.70,.66,.62),(.95,.92,.88),'blossom'),r,.95);m=NT('sloe');m.set(Base_Color=(.020,.030,.120),Roughness=.30,Coat_Weight=.5)
    for _ in range(46):e=E[r.integers(len(E))];bpy.ops.mesh.primitive_uv_sphere_add(radius=.034*s,location=(e[0]+r.normal(0,.09),e[1]-abs(r.normal(.08,.07)),e[2]+r.normal(0,.09)),segments=10,ring_count=7);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(m.m)
def ironw(s,sd):
    """straight as a mast, grey as a gun, on fins like a ship's knees"""
    r=np.random.default_rng(sd);m=NT('iron');P=m.obj();mp=m.n('Mapping');mp.inputs['Scale'].default_value=(9,9,1.2);m.l(P,mp.inputs[0]);q=m.noise(1.,6,.6,mp.outputs[0]);k=m.noise(6.,5,.6);c=m.mix(m.ramp(q,.35,.65),(.070,.080,.095),(.25,.275,.30));c=m.mix(m.ramp(k,.60,.72),c,(.30,.12,.045));m.set(Base_Color=c,Roughness=.42,Metallic=.55);bk=m.m;H_=3.0*s;limb_(np.array([(0,0,-.05+H_*t) for t in np.linspace(0,1,12)]),.155*s,.055*s,bk);L=K.Lot(1)
    for j in range(6):
        a=j*1.047+.3;d=np.array([math.cos(a),math.sin(a)]);R=r.uniform(.38,.50)*s;h=r.uniform(.55,.75)*s;L.grid(np.array([[(d[0]*u*R-d[1]*w,d[1]*u*R+d[0]*w,-.03+(h*(1-u)**2.2)*v) for v in np.linspace(0,1,6)] for w in(.030*s,) for u in np.linspace(.10,1,12)]));L.grid(np.array([[(d[0]*u*R+d[1]*.030*s,d[1]*u*R-d[0]*.030*s,-.03+(h*(1-u)**2.2)*v) for v in np.linspace(0,1,6)] for u in np.linspace(.10,1,12)][::-1]))
    L.done('fin',bk,.0);E=[]
    for lv,(z,n,R) in enumerate(((.60,5,.95),(.74,5,.78),(.87,4,.55),(.98,3,.30))):
        for j in range(n):a=j/n*6.28+lv*.7;q,_=grow(r,(0,0,H_*z*.97),(math.cos(a),math.sin(a),.30),R*s,5,.07,.03);limb_(q,.038*s,.012*s,bk);E+=[(*q[-1],.25*s),(*(q[-1]+[0,0,.10*s]),.22*s),(*q[3],.20*s)]
    leaves(np.array(E),21000,.046*s,leafmat((.010,.036,.040),(.050,.120,.115),'ironleaf'),r,.45)
def vein(kind,p,rich):
    c={'silver':(.80,.84,.90),'nacre':(.90,.80,.86)}[kind];W_.metal0=W_.metal0 if hasattr(W_,'metal0') else W_.metal
    if kind=='nacre':
        def met(n,col,ro):m=NT('nac');fr=m.n('LayerWeight');q=m.noise(9.,4,.6);m.set(Base_Color=m.mix(m.ramp(q,.40,.60),(.16,.42,.46),(.62,.26,.44)),Roughness=.16,Coat_Weight=1.,Emission_Color=m.mix(fr.outputs[1],(.3,.8,.9),(1.,.4,.7)),Emission_Strength=.10);return m.m
        W_.metal=met
    else:W_.metal=W_.metal0
    o0=W_.ore.__globals__;src=dict(copper=c);import types
    code=W_.ore;K.rocks(p);r=np.random.default_rng(p[6]);from mathutils.bvhtree import BVHTree
    if not rich:return
    m=W_.metal('ore',c,.16);L=K.Lot(4);bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o.type=='MESH' and len(o.data.vertices)>2000]:
        M=o.matrix_world;bt=BVHTree.FromPolygons([tuple(M@v.co) for v in o.data.vertices],[f.vertices[:] for f in o.data.polygons]);c0=M.translation;R=max((M@v.co-c0).length for v in o.data.vertices)
        for _ in range(7):
            a=r.uniform(-2.9,-.2);e=r.uniform(.2,1.2);d=np.array([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)]);t=np.cross(d,r.normal(0,1,3));t/=np.linalg.norm(t)
            for q in np.linspace(-.45,.45,15):
                dd=d+t*q+r.normal(0,.04,3);h=bt.ray_cast(Vector(c0+Vector(dd.tolist())*3*R),Vector((-dd).tolist()))
                if h[0]:
                    s=r.uniform(.030,.062)*(1 if kind=='silver' else .95);n=np.array(h[1]);L.box(h[0],(s,s*.8,s*(.7 if kind=='silver' else .30)),K.eul(*r.uniform(0,6,3)),.25)
    L.done('ore',m,.012)
def star(live):
    """a piece of the Low Moon, come down hard: a scorched ring, thrown earth, and a splinter still hot"""
    r=np.random.default_rng(4);e=NT('scorch');P=e.obj();q=e.noise(7.,6,.65);e.set(Base_Color=e.mix(e.ramp(q,.35,.65),(.018,.014,.012),(.105,.070,.045)),Roughness=.95);X=[]
    for u in np.linspace(.02,1,26):X.append([(.95*u*math.cos(a)*(1+.07*math.sin(a*7+u*3)),.95*u*math.sin(a)*(1+.07*math.sin(a*5)),-.02+.30*math.exp(-((u-.68)/.15)**2)*(1+.25*math.sin(a*9)+.15*math.sin(a*17))-.02*(u<.5)) for a in np.linspace(0,6.283,70)])
    grid('pit',np.array(X),e.m,True);L=K.Lot(2)
    for _ in range(46):a=r.uniform(0,6.28);d=r.uniform(.55,1.12);s=r.uniform(.03,.09);L.box((math.cos(a)*d,math.sin(a)*d,.10*(d<.85)+s*.4),(s,s*.8,s*.7),K.eul(*r.uniform(0,6,3)),.3)
    L.done('clod',e.m,.012)
    if live:
        m=NT('moonbit');fr=m.n('LayerWeight');q=m.noise(5.,6,.6);m.set(Base_Color=m.mix(m.ramp(q,.42,.58),(.34,.42,.56),(.86,.92,1.)),Roughness=.22,Emission_Color=m.mix(m.ramp(q,.50,.58),(.10,.22,.55),(.55,.80,1.)),Emission_Strength=1.5);C=K.Lot(3)
        for (x,y,h,w,tx,ty) in((0,0,1.15,.20,.16,-.10),(-.22,-.05,.66,.14,-.30,-.12),(.24,-.08,.52,.13,.34,-.18),(.03,-.25,.40,.12,.02,-.42),(.02,.22,.72,.13,-.05,.28)):
            b=np.array([x,y,-.05]);d=np.array([tx,ty,1.]);C.pole(b,b+d*h*.66,w*.95,w*1.0,6);C.pole(b+d*h*.66,b+d*h,w*1.0,.01,6)
        C.done('shard',m.m,.008);K.bulb((0,-.45,.6),60,(.45,.70,1.),.25)
def soil():m=NT('soil');q=m.noise(16.,6,.7);m.set(Base_Color=m.mix(m.ramp(q,.35,.65),(.045,.026,.016),(.145,.090,.055)),Roughness=.95);return m.m
def bed():
    """a small garden bed: four boards, and dug earth in rows"""
    r=np.random.default_rng(6);b=K.Lot(1)
    for s in(-1,1):b.box((0,s*.46,.07),(.80,.035,.10),K.eul(0,0,r.normal(0,.01)));b.box((s*.80,0,.07),(.035,.50,.10))
    for x in(-.80,.80):
        for y in(-.46,.46):b.box((x,y,.11),(.045,.045,.16))
    b.done('boards',K.timber((.060,.036,.020),(.24,.155,.085),.4),.008);X=np.array([[(x,y,.055+.045*math.cos(x*16)+.012*math.sin(y*31+x*9)) for y in np.linspace(-.44,.44,40)] for x in np.linspace(-.78,.78,90)]);grid('so',X,soil(),True);L=K.Lot(2)
    for _ in range(40):s=r.uniform(.012,.030);L.box((r.uniform(-.72,.72),r.uniform(-.40,.40),.09),(s,s,s),K.eul(*r.uniform(0,6,3)),.3)
    L.done('clod',soil(),.004)
def sprouts(n):
    r=np.random.default_rng(3+n);g=K.Lot(1)
    for x in np.linspace(-.60,.60,5):
        for y in(-.24,.02,.26):
            x0,y0=x+r.normal(0,.03),y+r.normal(0,.03);h=(.09,.20)[n]*r.uniform(.8,1.2)
            for j in range((2,6)[n]):a=j*(3.14 if n==0 else 1.05)+r.uniform(0,.6);L=h*.9;d=np.array([math.cos(a),math.sin(a)]);g.grid(np.array([[(x0+d[0]*L*u-d[1]*w*L*.30*math.sin(u*3+.05),y0+d[1]*L*u+d[0]*w*L*.30*math.sin(u*3+.05),.06+h*math.sin(u*1.9)) for w in(-1,0,1)] for u in np.linspace(0,1,7)]))
    g.done('sp',leafmat((.050,.110,.022),(.14,.26,.060),'sprout'),0,True)
def crop(kind):
    """what comes up in a bed: fifteen of them, in three rows"""
    r=np.random.default_rng(12);g=K.Lot(1);pt=K.Lot(2);dk=K.Lot(3);P=NT('pt');i_=P.n('NewGeometry').outputs['Random Per Island'];C={'moonw':((.55,.68,.90),(.88,.95,1.)),'kingc':((.85,.48,.02),(1.,.76,.08)),'nshade':((.20,.04,.34),(.42,.12,.62))}[kind];P.set(Base_Color=P.mix(i_,*C),Roughness=.45,**(dict(Emission_Color=(.55,.75,1.),Emission_Strength=.45) if kind=='moonw' else {}))
    for x in np.linspace(-.58,.58,5):
        for y in(-.24,.02,.26):
            x0,y0=x+r.normal(0,.03),y+r.normal(0,.03);h={'moonw':.40,'kingc':.26,'nshade':.34}[kind]*r.uniform(.85,1.15)
            for j in range(7):
                a=j*.9+r.uniform(0,.5);L=r.uniform(.13,.19)*(1.25 if kind=='kingc' else 1);d=np.array([math.cos(a),math.sin(a)]);w_=.62 if kind=='kingc' else .30;z=.06+(0 if kind!='nshade' else r.uniform(0,.20));g.grid(np.array([[(x0+d[0]*L*u-d[1]*w*L*w_*math.sin(u*3+.05),y0+d[1]*L*u+d[0]*w*L*w_*math.sin(u*3+.05),z+.13*math.sin(u*1.8)) for w in(-1,0,1)] for u in np.linspace(0,1,7)]))
            t=np.array([x0+r.normal(0,.03),y0-.02,.06+h]);g.pole((x0,y0,.05),t,.010,.007,6)
            if kind=='moonw':
                for j in range(9):q=j/8;a=j*2.4;c=t+[math.cos(a)*.035*(1.2-q),math.sin(a)*.035*(1.2-q),-.13+q*.16];s=.030*(1.2-q*.6);pt.box(c,(s,s,s),K.eul(*r.uniform(0,3,3)),.3)
            elif kind=='kingc':
                for j in range(6):a=j*1.047;d=np.array([math.cos(a),math.sin(a)]);R=.085;pt.grid(np.array([[t+np.array([d[0]*R*u-d[1]*w*R*.6*math.sin(u*2.4),d[1]*R*u+d[0]*w*R*.6*math.sin(u*2.4),.050*u**1.5]) for w in(-1,-.5,0,.5,1)] for u in np.linspace(.05,1,6)]))
                dk.pole(t,t+[0,0,.030],.022,.016,8)
            else:
                for j in range(3):a=j*2.1+r.uniform(0,1);c=t+[math.cos(a)*.07,math.sin(a)*.07-.03,-.06-.03*j];pt.pole(c+[0,0,.06],c,.012,.045,7);dk.box(c+[.02,-.02,-.02],(.022,.022,.022),K.eul(0,0,.5),.3)
    g.done('lf',leafmat(*(((.035,.080,.050),(.13,.22,.14)) if kind!='nshade' else ((.018,.040,.030),(.060,.095,.065))),'cl'),0,True);pt.done('pt',P.m,0,True);dk.done('dk',K.flat({'moonw':(.6,.7,.9),'kingc':(.55,.25,.02),'nshade':(.012,.008,.020)}[kind],.2),.004)
def buoy():
    """a lobsterman's float, with a flag on a cane, sitting in the water"""
    m=NT('fl');P=m.obj();sp=m.n('SeparateXYZ');m.l(P,sp.inputs[0]);m.set(Base_Color=m.mix(m.ramp(m.math('SINE',m.math('MULTIPLY',sp.outputs[2],17.)),-.1,.1),(.72,.66,.54),(.60,.050,.028)),Roughness=.35,Coat_Weight=.5);th=np.linspace(0,6.283,30,endpoint=False);grid('b',np.array([[(R*math.cos(a),R*math.sin(a),z) for a in th] for R,z in((.01,-.05),(.17,-.02),(.215,.10),(.20,.24),(.12,.36),(.04,.42))]),m.m,True);L=K.Lot(1);L.pole((0,0,.3),(.10,0,1.15),.016,.011,8);L.done('cane',K.timber((.10,.06,.03),(.36,.24,.12),.3),0);f=NT('flag');f.set(Base_Color=(.95,.50,.05),Roughness=.8);grid('fg',np.array([[(.10-.01*(1-v)+.40*u,-.05*math.sin(u*6),.86+.27*v*(1-.35*u)+.04*u) for v in np.linspace(0,1,6)] for u in np.linspace(0,1,14)]),f.m,True,1)if 0 else grid('fg',np.array([[(.095+.40*u,-.05*math.sin(u*6),.84+.28*v*(1-.35*u)+.04*u) for v in np.linspace(0,1,6)] for u in np.linspace(0,1,14)]),f.m,True)
for i,(s,sd) in enumerate(((1.10,4),(1.25,9))):JOB[f'willow{i}']=lambda s=s,sd=sd:willow(s,sd)
for i,(s,sd) in enumerate(((1.,2),(1.15,7))):JOB[f'thorn{i}']=lambda s=s,sd=sd:thorn(s,sd)
for i,(s,sd) in enumerate(((1.,5),(1.12,6))):JOB[f'ironw{i}']=lambda s=s,sd=sd:ironw(s,sd)
for k,c in(('silver',((118,1,12),(112,2,15))),('nacre',((122,1,18),(112,2,21)))):
    for i,(z,a,sd) in enumerate(c):
        for x in('','x'):JOB[f'{k}{i}{x}']=lambda k=k,a=a,sd=sd,x=x,z=z:(vein(k,[z,0,0,a,0,0,sd,0],not x),z/100)[1]
JOB|=dict(star0=lambda:star(1),star0x=lambda:star(0),bed0=bed,sprout0=lambda:sprouts(0),sprout1=lambda:sprouts(1),moonw0=lambda:crop('moonw'),kingc0=lambda:crop('kingc'),nshade0=lambda:crop('nshade'),buoy0=buoy)
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    for nm in sys.argv[2:] or JOB:
        t=time.time()
        try:W_.JOB=JOB;one(nm,out);print(nm,round(time.time()-t,1),flush=True)
        except Exception as e:
            import traceback;print('BAD',nm);traceback.print_exc(limit=-2)
