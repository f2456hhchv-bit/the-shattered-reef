# python3 wild.py OUTDIR [names]   trees, bushes, ore, chests and the rest: one picture each, with its shadow kept apart as the game wants
import sys,json;from sprites import *;import kit3d as K
from PIL import Image
def pine(s,sd,n=4):
    r=np.random.default_rng(sd);H_=2.75*s;bk=K.timber((.030,.020,.013),(.110,.070,.045),.3);t=K.Lot(1);t.pole((0,0,-.1),(.03,0,H_*.96),.105*s,.012,9,8);t.done('trunk',bk,0);P=[];N_=[];D=[]
    lv=17
    for i in range(lv):
        q=i/(lv-1);z=.42*s+(H_-.50*s)*q;R=(1.02-.94*q**.85)*s*.92;k=int(15-7*q)
        for j in range(k):
            a=j/k*6.283+i*1.1+r.normal(0,.12);L=R*r.uniform(.78,1.08);u=np.linspace(.08,1,int(6+20*L));drop=-.30*L*u**1.5+.06*u;bx=np.stack([np.cos(a)*u*L,np.sin(a)*u*L,z+drop],1)
            for b,uu in zip(bx,u):
                m=5;w=.20*s*(1.10-uu*.72)*min(1,.5+L);th=r.uniform(-1.25,1.25,m)+a;P.append(np.repeat(b[None],m,0));D.append(np.stack([np.cos(th)*w,np.sin(th)*w,r.normal(-.03,.035,m)*s-.03*s],1))
    P=np.concatenate(P);D=np.concatenate(D);n=len(P);l=np.linalg.norm(D,axis=1)[:,None];d=D/l;sd_=np.cross(d,[0,0,1.]);sd_/=np.linalg.norm(sd_,axis=1)[:,None];w=.026*s;V=np.stack([P,P+D*.55+sd_*w,P+D,P+D*.55-sd_*w],1).reshape(-1,3);mesh('needles',V.tolist(),np.arange(n*4).reshape(n,4).tolist(),leafmat((.012,.034,.018),(.045,.098,.042),'pine'),False)
def tree(s,sd,kind):
    if kind=='oak':
        oak(0,0,s*1.03,sd,((.032,.066,.012),(.125,.180,.038)),15000);r=np.random.default_rng(sd+1);E=[]   # and a full round crown over the limbs it grew
        for i in range(34):a=i*2.4;q=(i+.5)/34;z=1-2*q*.80;w=math.sqrt(max(0,1-z*z));E.append((math.cos(a)*w*.72*s+r.normal(0,.05),math.sin(a)*w*.72*s+r.normal(0,.05),(1.62+z*.52)*s,.30*s))
        leaves(np.array(E),26000,.050*s,leafmat((.032,.066,.012),(.125,.180,.038)),r)
    else:
        r=np.random.default_rng(sd);m=NT('birch');P=m.obj();mp=m.n('Mapping');mp.inputs['Scale'].default_value=(5,5,26);m.l(P,mp.inputs[0]);q=m.noise(1.,6,.6,mp.outputs[0]);c=m.mix(m.ramp(q,.56,.64),(.60,.57,.50),(.035,.030,.028));m.set(Base_Color=c,Roughness=.7);E=[]
        def limb(p,d,L,R,lv):
            k=8;pts=[p]
            for i in range(k):d=d+r.normal(0,.08,3)+np.array([0,0,.05 if lv==0 else -.05]);d/=np.linalg.norm(d);pts.append(pts[-1]+d*L/k)
            pts=np.array(pts);cu=bpy.data.curves.new('limb','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');sp.points.add(k);cu.bevel_depth=1.;cu.bevel_resolution=3
            for i,(a,pp) in enumerate(zip(sp.points,pts)):a.co=(*pp,1);a.radius=R*(1-.75*i/k)
            link(bpy.data.objects.new('limb',cu));cu.materials.append(m.m)
            if lv<2:
                for j in range([11,4][lv]):t=r.uniform(.34 if lv==0 else .3,1);i=min(k,int(t*k));a=r.uniform(0,6.28);dd=d*.5+np.array([math.cos(a),math.sin(a),.35]);limb(pts[i],dd/np.linalg.norm(dd),L*r.uniform(.24,.40)*(1.35-t*.6),R*.34,lv+1)
            if lv>=1:E.append((*pts[-1],.27*s));E.append((*pts[k//2],.22*s))
        limb(np.array([0,0,-.05]),np.array([.03,.02,1.]),2.45*s,.085*s,0);leaves(np.array(E),22000,.036*s,leafmat((.085,.105,.018),(.26,.265,.055),'birchleaf'),r,.1)
def ore(kind,p,rich):
    K.rocks(p);r=np.random.default_rng(p[6]);from mathutils.bvhtree import BVHTree
    if rich:
        c={'copper':(.62,.235,.080),'iron':(.36,.050,.022),'coal':(.012,.012,.015)}[kind];m=metal('ore',c,.28 if kind=='copper' else .5)
        if kind=='coal':q=NT('coal');q.set(Base_Color=c,Roughness=.16,Coat_Weight=.6,Coat_Roughness=.1);m=q.m
        L=K.Lot(4);bpy.context.view_layer.update()
        for o in [o for o in bpy.data.objects if o.type=='MESH' and len(o.data.vertices)>2000]:
            M=o.matrix_world;bt=BVHTree.FromPolygons([tuple(M@v.co) for v in o.data.vertices],[f.vertices[:] for f in o.data.polygons]);c0=M.translation;R=max((M@v.co-c0).length for v in o.data.vertices)
            for _ in range(5):   # seams of it, lumpy, running across the faces
                a=r.uniform(0,6.28);e=r.uniform(.1,1.2);d=np.array([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e)-.25,math.sin(e)]);t=np.cross(d,r.normal(0,1,3));t/=np.linalg.norm(t)
                for q in np.linspace(-.42,.42,11):
                    dd=d+t*q+r.normal(0,.05,3);h=bt.ray_cast(Vector(c0+Vector(dd.tolist())*3*R),Vector((-dd).tolist()))
                    if h[0]:s=r.uniform(.028,.060);L.box(h[0],(s,s*.8,s*.7),K.eul(*r.uniform(0,6,3)),.25)
        L.done('ore',m,.012)
def myrtle(n,kind):
    r=np.random.default_rng(n+5);E=np.array([(math.cos(a)*.13*k,math.sin(a)*.13*k,.10+.10*q+.08*n,.13) for a,k,q in r.uniform(0,1,(9,3))*[6.28,1,1]]);col={'kelp':((.030,.045,.012),(.12,.13,.035)),'myrtle':((.045,.075,.045),(.16,.21,.135)),'holly':((.010,.035,.014),(.040,.095,.040))}[kind]
    if kind=='kelp':
        C_=[]
        for _ in range(26):a=r.uniform(0,6.28);h=r.uniform(.22,.45)*(1+.3*n);q=np.linspace(0,1,9);C_.append(np.stack([np.cos(a)*.05+np.cos(a)*q*.16+.03*np.sin(q*9+a),np.sin(a)*.05+np.sin(a)*q*.14,q*h],1))
        g=NT('kelp');hi=g.n('HairInfo');g.set(Base_Color=g.mix(hi.outputs['Random'],*col),Roughness=.25);strands('kelp',np.array(C_),.020,.008,g.m)
    else:
        leaves(E,1500+900*n,.034,leafmat(*col,kind),r,.9);m=K.flat({'myrtle':(.66,.62,.55),'holly':(.50,.020,.018)}[kind],.3)
        for _ in range(16):e=E[r.integers(9)];bpy.ops.mesh.primitive_uv_sphere_add(radius=.020,location=(e[0]+r.normal(0,.08),e[1]+r.normal(-.03,.06),e[2]+abs(r.normal(.06,.05))),segments=8,ring_count=6);bpy.context.object.data.materials.append(m)
def shroom(n):
    r=np.random.default_rng(n+2);a=NT('cap');q=a.vor(38.);a.set(Base_Color=a.mix(a.ramp(q,.28,.20),(.34,.065,.030),(.72,.64,.50)),Roughness=.35);b=K.flat((.62,.54,.40),.8)
    for i in range(4+2*n):
        x,y=r.normal(0,.11),r.normal(0,.09);h=r.uniform(.10,.20)*(1+.2*n);R=r.uniform(.065,.115);cylm('st',(x,y,0),(x+.01,y,h),.024,b,10,.018);u=np.linspace(0,1,10);th=np.linspace(0,6.283,26,endpoint=False);grid('cap',np.array([[(x+.01+math.cos(t)*R*math.sin(w*1.62),y+math.sin(t)*R*math.sin(w*1.62),h+.055*math.cos(w*1.62)-.006) for t in th] for w in u]),a.m,True)
def stump():
    t=K.Lot(1);r=np.random.default_rng(1);th=np.linspace(0,6.283,26,endpoint=False);t.grid(np.array([[(math.cos(a)*q*(1+.10*math.sin(a*5)*(1-k)),math.sin(a)*q*(1+.10*math.sin(a*5+1)*(1-k)),k*.30) for a in th] for k,q in((0,.27),(.25,.205),(.6,.175),(1,.170))]),True);t.done('bark',K.timber((.030,.020,.013),(.12,.080,.050),.4),0);m=NT('rings');w=m.n('TexWave',wave_type='RINGS',rings_direction='Z');w.inputs['Scale'].default_value=16;w.inputs['Distortion'].default_value=2;m.l(m.obj(),w.inputs['Vector']);m.set(Base_Color=m.mix(w.outputs[1],(.42,.28,.15),(.24,.145,.070)),Roughness=.8);cylm('top',(0,0,.285),(0,0,.305),.168,m.m,26)
def chest(op,strong=False):
    b=K.Lot(1);m=K.Lot(2);w,d,h=.40,.26,.17
    for i in range(3):
        for s in(-1,1):b.box((0,s*(d-.02),(i+.5)/3*h*2),(w,.02,h/3*.95));b.box((s*(w-.02),0,(i+.5)/3*h*2),(.02,d-.04,h/3*.95))
    b.box((0,0,.02),(w*.95,d*.9,.02));R=K.eul(1.75,0,0) if op else np.eye(3);pv=np.array([0,d-.01,2*h+.005]);n=7
    for i in range(n):
        a=math.pi*(i+.5)/n;c=np.array([0,-math.cos(a)*(d-.02)-(d-.01)+0,math.sin(a)*(d-.02)]);b.box(pv+R@c,(w,.014,(d)*math.pi/n/2*1.03),R@K.eul(math.pi/2-a+0 if 0 else -(a-math.pi/2)+math.pi/2*0,0,0)@K.eul(math.pi/2,0,0),0,0)
    for x in(-.27,.27):
        for s in(-1,1):m.box((x,s*(d+.004),h),(.030,.008,h))
        for i in range(n):a=math.pi*(i+.5)/n;c=np.array([x,-math.cos(a)*(d-.004)-(d-.01),math.sin(a)*(d-.004)]);m.box(pv+R@c,(.030,.008,d*math.pi/n/2*1.05),R@K.eul(-(a-math.pi/2),0,0)@K.eul(math.pi/2,0,0),0)
    if not op:m.box((0,-d-.018,2*h-.01),(.055,.018,.065))
    else:
        g=metal('gold',(.85,.58,.17),.25);r=np.random.default_rng(3)
        for _ in range(90):x,y=r.uniform(-.34,.34),r.uniform(-.20,.20);z=2*h-.06+.10*(1-(x/.36)**2)*(1-(y/.24)**2)+r.normal(0,.008);o=cylm('coin',(x,y,z),(x+r.normal(0,.008),y+r.normal(0,.008),z+.010),.034,g,12)
    b.done('boards',K.timber(*((.075,.030,.014),(.27,.125,.055)) if not strong else ((.035,.040,.045),(.12,.14,.155)),.1),.006);m.done('bands',K.iron((.62,.42,.15),.35) if not strong else K.iron((.20,.20,.21),.4),.006)
def gem(c):m=NT('gem');fr=m.n('LayerWeight');m.set(Base_Color=c[1],Roughness=.10,Emission_Color=m.mix(fr.outputs[1],tuple(min(1,x+.35) for x in c[1]),c[0]),Emission_Strength=1.7);return m.m
def gas(kind,n,live):
    K.rocks([100,35,0,1,0,0,2+2*n,0]);
    c={'gstorm':((.10,.45,1.),(.25,.70,1.)),'gfire':((1.,.16,.02),(1.,.45,.08)),'glight':((1.,.80,.42),(1.,.93,.70)),'gblood':((.85,.010,.035),(.95,.06,.09))}[kind];r=np.random.default_rng(n);g=gem(c) if live else K.flat((.05,.05,.055),.3);L=K.Lot(2)
    for i in range(11 if live else 6):   # what grows out of the rock: crystals, for the storm and for the fire
        a=r.uniform(0,6.28);q=r.uniform(.05,.40);x,y=math.cos(a)*q,math.sin(a)*q-.22;h=r.uniform(.45,.95)*(1-q*.9)*(1 if live else .30);d=np.array([x*.8,(y+.22)*.8-.10,1.]);b0=np.array([x,y,.42-q*.35]);L.pole(b0,b0+d*h*.72,.050+.03*(i%3==0),.056+.03*(i%3==0),6);L.pole(b0+d*h*.72,b0+d*h,.056+.03*(i%3==0),.004,6)
    L.done('crystal',g,.004)
    if live:bulb_=K.bulb((0,-.35,.7),45,c[0],.2)
def berries(s,sd):
    bush(0,0,s,sd,False);r=np.random.default_rng(sd);m=NT('berry');m.set(Base_Color=(.42,.018,.060),Roughness=.16,Subsurface_Weight=.3,Subsurface_Scale=.01)
    for i in range(30):
        a=-math.pi/2+r.normal(0,1.25);e=r.uniform(.25,1.35);R=.45*s
        for _ in range(3):bpy.ops.mesh.primitive_uv_sphere_add(radius=.030,location=(math.cos(a)*R*math.cos(e)+r.normal(0,.022),math.sin(a)*R*math.cos(e)+r.normal(0,.022),.20*s+.44*s*math.sin(e)+r.normal(0,.018)),segments=10,ring_count=7);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(m.m)
def yew(s,sd):
    """old, dark and low, on a trunk like twisted rope"""
    r=np.random.default_rng(sd);bk=K.timber((.050,.020,.014),(.165,.072,.048),.2);E=[]
    def limb(p,d,L,R,lv):
        k=8;P=[p]
        for i in range(k):d=d+r.normal(0,.16,3)+np.array([0,0,.03]);d/=np.linalg.norm(d);P.append(P[-1]+d*L/k)
        P=np.array(P);cu=bpy.data.curves.new('limb','CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');sp.points.add(k);cu.bevel_depth=1.;cu.bevel_resolution=3
        for i,(a,q) in enumerate(zip(sp.points,P)):a.co=(*q,1);a.radius=R*(1-.65*i/k)*(1+.5*max(0,1-i/1.5)*(lv==0))
        link(bpy.data.objects.new('limb',cu));cu.materials.append(bk)
        if lv<2:
            for j in range([6,4][lv]):t=r.uniform(.5,1);i=min(k,int(t*k));a=r.uniform(0,6.28);dd=d*.4+np.array([math.cos(a),math.sin(a),.30]);limb(P[i],dd/np.linalg.norm(dd),L*r.uniform(.5,.75),R*.45,lv+1)
        else:E.append((*P[-1],.34*s))
    for j in range(4):a=j*1.57+.4;limb(np.array([math.cos(a)*.07*s,math.sin(a)*.07*s,-.05]),np.array([math.cos(a)*.35,math.sin(a)*.35,1.]),1.05*s,.105*s,0)
    for i in range(38):a=i*2.4;q=(i+.5)/38;z=1-2*q*.85;w=math.sqrt(max(0,1-z*z));E.append((math.cos(a)*w*.92*s+r.normal(0,.07),math.sin(a)*w*.92*s+r.normal(0,.07),(1.30+z*.46)*s,.30*s))
    leaves(np.array(E),42000,.034*s,leafmat((.008,.022,.012),(.036,.066,.026),'yew'),r);m=K.flat((.60,.030,.022),.3)
    for _ in range(40):a=r.uniform(-3.0,.2);z=r.uniform(-.5,.8);w=math.sqrt(1-z*z)*1.02;bpy.ops.mesh.primitive_uv_sphere_add(radius=.024*s,location=(math.cos(a)*w*1.02*s,math.sin(a)*w*1.02*s,(1.30+z*.55)*s),segments=8,ring_count=6);bpy.context.object.data.materials.append(m)
def flower(kind,n):
    r=np.random.default_rng(n+9);g=K.Lot(1);P=NT('petal');i_=P.n('NewGeometry').outputs['Random Per Island'];P.set(Base_Color=P.mix(i_,*(((.50,.018,.012),(.80,.070,.030)) if kind=='poppy' else ((.26,.006,.018),(.52,.020,.045)))),Roughness=.6);pt=K.Lot(2);dk=K.Lot(3)
    for k in range(7+4*n):
        x,y=r.normal(0,.15),r.normal(0,.12);h=r.uniform(.22,.40)*(1+.15*n);t=np.array([x+r.normal(0,.05),y-.03,h]);g.pole((x,y,0),t,.009,.006,6)
        for _ in range(3):a=r.uniform(0,6.28);L=r.uniform(.10,.17);d=np.array([math.cos(a),math.sin(a)]);X=np.array([[(x+d[0]*L*u-d[1]*w*.030*math.sin(u*3+.1),y+d[1]*L*u+d[0]*w*.030*math.sin(u*3+.1),.02+.15*math.sin(u*1.7)) for w in(-1,0,1)] for u in np.linspace(0,1,6)]);g.grid(X)
        if kind=='poppy':
            for j in range(5):a=j*1.257+r.uniform(0,.5);d=np.array([math.cos(a),math.sin(a)]);R=r.uniform(.060,.080);pt.grid(np.array([[t+np.array([d[0]*R*u-d[1]*w*R*.62*math.sin(u*2.3),d[1]*R*u+d[0]*w*R*.62*math.sin(u*2.3),.055*u**1.6]) for w in(-1,-.5,0,.5,1)] for u in np.linspace(.05,1,6)]))
            dk.pole(t,t+[0,0,.030],.018,.022,10)
        else:
            for j in range(13):q=j/12;a=j*2.4;c=t+np.array([math.cos(a)*.026*(1.2-q),math.sin(a)*.026*(1.2-q),-.02+q*.13]);s=.020*(1.25-q*.7);pt.box(c,(s,s,s*1.2),K.eul(*r.uniform(0,3,3)),.2)
    g.done('stem',K.flat((.045,.085,.028) if kind=='poppy' else (.085,.022,.022),.7),0);pt.done('petals',P.m,0,True);dk.done('eye',K.flat((.015,.012,.014),.6),0)
JOB={}
for i,(s,sd) in enumerate(((1.12,4),(1.28,9))):JOB[f'yew{i}']=lambda s=s,sd=sd:yew(s,sd)
for k in('poppy','bloodw'):
    for n in(0,1):JOB[f'{k}{n}']=lambda k=k,n=n:(flower(k,n),1.25)[1]
for i,(s,sd) in enumerate(((1.,3),(1.22,11),(.88,23))):JOB[f'pine{i}']=lambda s=s,sd=sd:pine(s,sd)
for i,(s,sd) in enumerate(((1.,3),(1.14,8))):JOB[f'oak{i}']=lambda s=s,sd=sd:tree(s,sd,'oak');JOB[f'birch{i}']=lambda s=s,sd=sd:tree(s,sd+2,'birch');JOB[f'bush{i}']=lambda s=s,sd=sd:berries(s*1.25,sd);JOB[f'bush{i}x']=lambda s=s,sd=sd:bush(0,0,s*1.25,sd,False)
for k,c in(('coal',((120,1,7),(110,2,9))),('copper',((120,1,2),(110,2,4))),('iron',((120,1,3),(110,2,5)))):
    for i,(z,a,sd) in enumerate(c):
        for x in('','x'):JOB[f'{k}{i}{x}']=lambda k=k,a=a,sd=sd,x=x,z=z:(ore(k,[z,0,0,a,0,0,sd,0],not x),z/100)[1]
for i,(z,a,sd) in enumerate(((90,1,2),(110,2,4))):JOB[f'stone{i}']=lambda a=a,sd=sd,z=z:(K.rocks([z,0,0,a,0,0,sd+10,0]),z/100)[1]
JOB|=dict(stump=stump,chest=lambda:(chest(0),1.15)[1],chestx=lambda:(chest(1),1.15)[1],strong=lambda:(chest(0,True),1.3)[1],strongx=lambda:(chest(1,True),1.3)[1],tent=lambda:K.tent([100]),crate=lambda:K.crate([100,43,0,1,0,0,0]),barrel=lambda:K.barrel_([100,43]))
for k in('kelp','myrtle','holly'):
    for n in(0,1):JOB[f'{k}{n}']=lambda k=k,n=n:(myrtle(n,k),1.25)[1]
for n in(0,1):JOB[f'shroom{n}']=lambda n=n:(shroom(n),1.25)[1]
for k in('gstorm','gfire','glight','gblood'):
    for n in(0,1):
        for x in('','x'):JOB[f'{k}{n}{x}']=lambda k=k,n=n,x=x:gas(k,n,not x)
def one(nm,out,spp=48):
    W,H=420,420;ox,oy=150,300;s=view(W,H,65,((W/2-ox)/65,-(H/2-oy)/65/math.sin(PITCH)*-1*-1,0),spp,True);light(s,3.9,(1.,.85,.66),(.36,.47,.62),.78);s.view_settings.exposure=.72;s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG'
    z=JOB[nm]();z=z if isinstance(z,(int,float)) else 1.
    L=[o for o in bpy.data.objects if o.parent is None and o.type not in('CAMERA',) and o.name not in('s',) and not(o.type=='LIGHT' and o.data.type=='SUN')];q=link(bpy.data.objects.new('r',None));bpy.context.view_layer.update()
    for o in L:o.parent=q
    q.scale=(z,)*3;q.rotation_euler=(0,0,-math.pi/4 if nm[:5] in('chest','stron','tent','crate') else 0);shoot('/tmp/w_a.png')
    f=mesh('fl',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[[0,1,2,3]],K.flat((.3,.3,.3),1.),False);f.is_shadow_catcher=True
    for o in bpy.data.objects:
        if o is not f and o.type in('MESH','CURVE','CURVES','LIGHT'):
            o.visible_camera=False
            if o.type=='LIGHT' and o.data.type!='SUN':o.data.energy=0
    s.view_settings.exposure=0;shoot('/tmp/w_b.png');a=np.asarray(Image.open('/tmp/w_a.png').convert('RGBA')).copy();b=np.asarray(Image.open('/tmp/w_b.png').convert('RGBA'))[...,3].astype(float);a[a[...,3]<8]=0;sh=np.clip(b*1.0-10,0,120);yy,xx=np.nonzero((a[...,3]>0)|(sh>0));x0,y0=xx.min()&~1,yy.min()&~1;w,h=(xx.max()-x0+2)&~1,(yy.max()-y0+2)&~1;o=np.zeros((h,w*2,4),'u1');c=a[y0:y0+h,x0:x0+w];o[:c.shape[0],:c.shape[1]]=c;c=sh[y0:y0+h,x0:x0+w];o[:c.shape[0],w:w+c.shape[1],3]=c;o.tofile(f'{out}/h_{nm}.raw');json.dump(dict(w=int(w//2),h=int(h//2),ox=int(ox-x0)//2,oy=int(oy-y0)//2),open(f'{out}/h_{nm}.json','w'))
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    for nm in sys.argv[2:] or JOB:
        t=time.time();one(nm,out);print(nm,round(time.time()-t,1),flush=True)
