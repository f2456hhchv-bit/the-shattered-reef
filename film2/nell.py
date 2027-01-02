# young Captain Tolley, for the path-traced film
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import bpy,bmesh,numpy as np,time,math
from mathutils import Vector,Matrix;from mathutils.bvhtree import BVHTree
import human as H
rng=np.random.default_rng(5)
# ---------- shader helpers
class NT:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.out=next(n for n in s.t.nodes if n.type=='OUTPUT_MATERIAL');s.p=next((n for n in s.t.nodes if n.type=='BSDF_PRINCIPLED'),None)
    def n(s,t,**k):
        x=s.t.nodes.new('ShaderNode'+t)
        for a,b in k.items():
            if a.startswith('i_'):x.inputs[a[2:].replace('_',' ')].default_value=b
            else:setattr(x,a,b)
        return x
    def l(s,a,b):s.t.links.new(a,b);return b
    def val(s,x):return x
    def math(s,op,a,b=None,c=None,clamp=False):
        x=s.n('Math',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)):
            if v is None:continue
            if isinstance(v,(int,float)):x.inputs[i].default_value=v
            else:s.l(v,x.inputs[i])
        return x.outputs[0]
    def ramp(s,f,a,b):x=s.n('MapRange',clamp=True);x.interpolation_type='SMOOTHSTEP';s.l(f,x.inputs[0]);x.inputs[1].default_value=a;x.inputs[2].default_value=b;return x.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('Mix',data_type='RGBA',blend_type=mode);fi,ai,bi=x.inputs[0],x.inputs[6],x.inputs[7]
        for v,i in((f,fi),(a,ai),(b,bi)):
            if isinstance(v,(int,float)):i.default_value=v
            elif isinstance(v,tuple):i.default_value=(*v,1)
            else:s.l(v,i)
        return x.outputs[2]
    def noise(s,scale,detail=4,rough=.55,vec=None,dist=0):
        x=s.n('TexNoise');x.inputs['Scale'].default_value=scale;x.inputs['Detail'].default_value=detail;x.inputs['Roughness'].default_value=rough;x.inputs['Distortion'].default_value=dist;s.l(vec or s.obj(),x.inputs['Vector']);return x.outputs[0]
    def vor(s,scale,vec=None,feature='F1',out='Distance',rand=1):
        x=s.n('TexVoronoi',feature=feature);x.inputs['Scale'].default_value=scale;x.inputs['Randomness'].default_value=rand;s.l(vec or s.obj(),x.inputs['Vector']);return x.outputs[out]
    def obj(s):
        if not hasattr(s,'_o'):s._o=s.n('TexCoord').outputs['Object']
        return s._o
    def attr(s,n):x=s.n('Attribute');x.attribute_name=n;return x.outputs['Fac']
    def set(s,**k):
        for a,v in k.items():
            i=s.p.inputs[a.replace('_',' ')]
            if isinstance(v,tuple):i.default_value=(*v,1) if len(v)==3 and i.type=='RGBA' else v
            elif isinstance(v,(int,float)):i.default_value=v
            else:s.l(v,i)
    def bump(s,h,dist,strength=1,normal=None):
        x=s.n('Bump');x.inputs['Distance'].default_value=dist;x.inputs['Strength'].default_value=strength;s.l(h,x.inputs['Height'])
        if normal:s.l(normal,x.inputs['Normal'])
        return x.outputs[0]
def link(o,m=None):
    if o.name not in bpy.context.scene.collection.all_objects:bpy.context.scene.collection.objects.link(o)
    if m:o.data.materials.append(m)
    return o
def mesh(name,v,f,m=None,smooth=True,sub=0):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(map(float,x)) for x in v],[],f);me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons));o=link(bpy.data.objects.new(name,me),m)
    if sub:x=o.modifiers.new('s','SUBSURF');x.levels=0;x.render_levels=sub
    return o
def grid(name,P,m=None,close_u=False,sub=0,thick=0):
    a,b=P.shape[:2];F=[[i*b+j,i*b+(j+1)%b,(i+1)*b+(j+1)%b,(i+1)*b+j] for i in range(a-1) for j in range(b if close_u else b-1)];o=mesh(name,P.reshape(-1,3),F,m)
    if thick:x=o.modifiers.new('t','SOLIDIFY');x.thickness=thick;x.offset=0
    if sub:x=o.modifiers.new('s','SUBSURF');x.levels=0;x.render_levels=sub
    return o
def tube(name,P,r,m,closed=False):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;sp=c.splines.new('POLY');sp.points.add(len(P)-1)
    for p,q in zip(sp.points,P):p.co=(*map(float,q),1)
    sp.use_cyclic_u=closed;return link(bpy.data.objects.new(name,c),m)
def strands(name,C,r0,r1,m):
    # C: n x k x 3
    n,k=C.shape[:2];h=bpy.data.hair_curves.new(name);h.add_curves([k]*n);h.position_data.foreach_set('vector',C.reshape(-1).astype('f4'));R=np.tile(np.interp(np.linspace(0,1,k),[0,.6,1],[r0,r0*.9,r1]),n).astype('f4')
    a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',R);return link(bpy.data.objects.new(name,h),m)
# ---------- materials
import os as _os
SOFT=lambda:_os.environ.get('REEF_SOFT')=='1'   # the game's people: clean skin and cloth. The film keeps its grime
def skin():
    s=NT('skin');sf=SOFT();lip=s.attr('lip');blush=s.attr('blush');eye=s.attr('eye')
    m1=s.noise(38,5);m2=s.noise(140,4);base=s.mix(s.ramp(m1,.35,.68),*(((.70,.43,.32),(.75,.48,.365)) if sf else ((.60,.335,.235),(.74,.475,.36))));base=s.mix(s.math('MULTIPLY',s.ramp(m2,.45,.7),.06 if sf else .35),base,(.52,.235,.17))
    base=s.mix(s.math('MULTIPLY',blush,.30 if sf else .55),base,(.76,.33,.25) if sf else (.66,.215,.15));base=s.mix(s.math('MULTIPLY',eye,.18 if sf else .55),base,(.40,.185,.15))
    # freckles, two sizes
    w=s.n('VectorMath',operation='ADD');s.l(s.obj(),w.inputs[0]);nn=s.n('TexNoise');nn.inputs['Scale'].default_value=90;s.l(s.obj(),nn.inputs['Vector']);sc=s.n('VectorMath',operation='SCALE');s.l(nn.outputs[1],sc.inputs[0]);sc.inputs['Scale'].default_value=.006;s.l(sc.outputs[0],w.inputs[1]);wv=w.outputs[0]
    fr=s.math('MULTIPLY',s.attr('freckle'),.12 if sf else 1.)
    for scl,sz,amt in((210,.30,.62),(390,.30,.45)):
        v=s.vor(scl,wv);cid=s.n('TexVoronoi');cid.inputs['Scale'].default_value=scl;s.l(wv,cid.inputs['Vector']);sep=s.n('SeparateColor');s.l(cid.outputs['Color'],sep.inputs[0]);on=s.ramp(sep.outputs[0],.52,.60);d=s.math('MULTIPLY',s.ramp(v,sz,sz*.45),on);base=s.mix(s.math('MULTIPLY',s.math('MULTIPLY',d,fr),amt),base,(.27,.095,.042))
    lipc=s.mix(s.ramp(s.noise(260,3),.35,.7),(.42,.105,.085),(.56,.185,.145));base=s.mix(s.math('MULTIPLY',lip,.85),base,lipc)
    # the scar on her cheek
    sp=s.n('SeparateXYZ');s.l(s.obj(),sp.inputs[0]);x,z=sp.outputs[0],sp.outputs[2];ax,az,bx,bz=SC;L2=(bx-ax)**2+(bz-az)**2
    t=s.math('ADD',s.math('MULTIPLY',s.math('SUBTRACT',x,ax),(bx-ax)/L2),s.math('MULTIPLY',s.math('SUBTRACT',z,az),(bz-az)/L2),clamp=True);dx=s.math('SUBTRACT',x,s.math('ADD',s.math('MULTIPLY',t,bx-ax),ax));dz=s.math('SUBTRACT',z,s.math('ADD',s.math('MULTIPLY',t,bz-az),az));wob=s.math('MULTIPLY',s.math('SUBTRACT',s.noise(300,2),.5),.0016)
    dist=s.math('SQRT',s.math('ADD',s.math('POWER',s.math('ADD',dx,wob),2),s.math('MULTIPLY',dz,dz)));front=s.ramp(sp.outputs[1],-.05,-.07);scar=s.math('MULTIPLY',s.ramp(dist,.0019,.0005),front);base=s.mix(s.math('MULTIPLY',scar,.75),base,(.80,.50,.42))
    # dirt and salt
    g=s.math('MULTIPLY',s.ramp(s.noise(24,7,.65),.56,.74),.0 if sf else .30);base=s.mix(g,base,(.17,.095,.065))
    pore=s.vor(1150,feature='F1');fine=s.noise(700,3);crease=s.vor(520,feature='DISTANCE_TO_EDGE');h=s.math('ADD',s.math('MULTIPLY',s.ramp(pore,.05,.45),.8),s.math('MULTIPLY',fine,.55));h=s.math('ADD',h,s.math('MULTIPLY',s.ramp(crease,0,.12),.45));b=s.bump(h,.00022,.12 if sf else .55)
    lw=s.n('TexWave');lw.inputs['Scale'].default_value=210;lw.inputs['Distortion'].default_value=3.5;lw.inputs['Detail'].default_value=3;s.l(s.obj(),lw.inputs['Vector']);b=s.bump(s.math('MULTIPLY',lw.outputs[1],lip),.00035,.7,b);b=s.bump(scar,.0009,.9,b)
    oil=s.attr('oil');ro=s.math('SUBTRACT',s.math('ADD',.50,s.math('MULTIPLY',s.math('SUBTRACT',m2,.5),.25)),s.math('MULTIPLY',oil,.13));ro=s.math('SUBTRACT',ro,s.math('MULTIPLY',lip,.14))
    s.set(Base_Color=base,Roughness=ro,Subsurface_Weight=.9,Subsurface_Radius=(1.,.34,.17),Subsurface_Scale=.0042,Specular_IOR_Level=.46,Normal=b,Coat_Weight=.05,Coat_Roughness=.28);return s.m
def eyemat():
    s=NT('eye');a=s.attr('ang');sp=s.n('SeparateXYZ');s.l(s.obj(),sp.inputs[0]);th=s.n('Math',operation='ARCTAN2');s.l(sp.outputs[0],th.inputs[0]);s.l(sp.outputs[2],th.inputs[1]);cb=s.n('CombineXYZ');s.l(s.math('MULTIPLY',th.outputs[0],7.5),cb.inputs[0]);s.l(s.math('MULTIPLY',a,5),cb.inputs[1]);f=s.noise(2.2,7,.7,cb.outputs[0]);f2=s.noise(6,5,.7,cb.outputs[0])
    ir=s.mix(s.ramp(f,.32,.68),(.008,.040,.024),(.075,.170,.070));ir=s.mix(s.math('MULTIPLY',s.ramp(f2,.52,.72),.7),ir,(.33,.36,.17));ir=s.mix(s.math('MULTIPLY',s.ramp(a,.34,.20),.75),ir,(.30,.17,.045));ir=s.mix(s.ramp(a,.34,.425),ir,(.010,.016,.013))
    ve=s.n('TexWave');ve.inputs['Scale'].default_value=130;ve.inputs['Distortion'].default_value=22;ve.inputs['Detail'].default_value=6;s.l(s.obj(),ve.inputs['Vector']);wh=s.mix(s.math('MULTIPLY',s.ramp(ve.outputs[1],.93,1),s.ramp(a,.5,1.2)),(.50,.45,.41),(.46,.10,.07));wh=s.mix(s.ramp(a,.7,1.5),wh,(.50,.30,.25))
    c=s.mix(s.ramp(a,.405,.462),ir,wh);c=s.mix(s.ramp(a,.172,.150),c,(.001,.001,.001));s.set(Base_Color=c,Roughness=.38,Specular_IOR_Level=.3,Coat_Weight=1,Coat_Roughness=.015,Coat_IOR=1.38,Subsurface_Weight=.12,Subsurface_Scale=.002);return s.m
def hairmat(name,col,rough=.28,rr=.35):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();h=t.nodes.new('ShaderNodeBsdfHairPrincipled');o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(h.outputs[0],o.inputs[0]);h.parametrization='COLOR'
    info=t.nodes.new('ShaderNodeHairInfo');r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*[c*.45 for c in col],1);r.color_ramp.elements[1].color=(min(1,col[0]*1.5),min(1,col[1]*1.75),min(1,col[2]*1.9),1);t.links.new(info.outputs['Random'],r.inputs[0]);t.links.new(r.outputs[0],h.inputs['Color'])
    for k,v in(('Roughness',rough),('Radial Roughness',rr),('Coat',.15),('Random Roughness',.2)):
        if k in h.inputs:h.inputs[k].default_value=v
    return m
def felt():
    s=NT('hat');n=s.noise(30,8,.65);f=s.noise(900,4,.8);c=s.mix(s.ramp(n,.35,.7),(.010,.010,.014),(.040,.034,.034));wear=s.math('MULTIPLY',s.attr('edge'),s.ramp(s.noise(70,6,.7),.38,.62));c=s.mix(wear,c,(.15,.105,.070));salt=s.ramp(s.noise(16,9,.72),.60,.70);c=s.mix(s.math('MULTIPLY',salt,.35),c,(.16,.15,.135))
    b=s.bump(n,.004,.5);b=s.bump(f,.0008,.55,b);s.set(Base_Color=c,Roughness=.82,Sheen_Weight=.35,Sheen_Roughness=.4,Normal=b);return s.m
def cloth(name,a,b,weave=1500,rough=.85,sheen=.5):
    s=NT(name);n=s.noise(26,8,.62);c=s.mix(s.ramp(n,.32,.72),tuple(x*.28+y*.72 for x,y in zip(a,b)) if SOFT() else a,b);sp=s.n('SeparateXYZ');s.l(s.obj(),sp.inputs[0]);u=s.n('UVMap').outputs[0];w1=s.n('TexWave',bands_direction='X');w2=s.n('TexWave',bands_direction='Z')
    for w in(w1,w2):w.inputs['Scale'].default_value=weave/6.28;w.inputs['Distortion'].default_value=1.5;s.l(s.obj(),w.inputs['Vector'])
    h=s.math('MAXIMUM',w1.outputs[1],w2.outputs[1]);fz=s.noise(1400,3,.8);c=s.mix(s.math('MULTIPLY',h,.25),c,tuple(x*1.5 for x in b));g=s.ramp(s.noise(13,8,.7),.55,.75);c=s.mix(s.math('MULTIPLY',g,.06 if SOFT() else .5),c,tuple(x*.35 for x in a))
    bb=s.bump(n,.006,.35);bb=s.bump(s.math('ADD',h,s.math('MULTIPLY',fz,.8)),.0007,.6,bb);s.set(Base_Color=c,Roughness=rough,Sheen_Weight=sheen,Sheen_Roughness=.35,Normal=bb);return s.m
def metal(name,c,rough=.32,scale=1):
    s=NT(name);n=s.noise(60*scale,8,.7);t=s.ramp(n,.42,.68);s.set(Base_Color=s.mix(t,c,tuple(x*.25 for x in c)),Metallic=1,Roughness=s.math('ADD',rough,s.math('MULTIPLY',t,.35)),Normal=s.bump(s.noise(240*scale,5,.7),.0006,.5));return s.m
def braid():
    s=NT('braid');w=s.n('TexWave',bands_direction='DIAGONAL');w.inputs['Scale'].default_value=95;s.l(s.obj(),w.inputs['Vector']);n=s.noise(90,6,.7);s.set(Base_Color=s.mix(s.ramp(n,.4,.7),(.72,.43,.12),(.26,.13,.035)),Metallic=.85,Roughness=.42,Normal=s.bump(w.outputs[1],.0016,.9));return s.m
def glow(name,c,e):
    s=NT(name);s.set(Emission_Color=c,Emission_Strength=e,Base_Color=(0,0,0));return s.m
# ---------- her
SC=(0,0,0,0)
def weight(keys,ids):
    w=np.zeros(len(H.V0))
    for k in keys:
        i=H._t['targets/'+k+'.index'].astype(int);x=H._t['targets/'+k+'.vector'].reshape(-1,3).astype(float);l=np.linalg.norm(x,axis=1);w[i]=np.maximum(w[i],l/l.max())
    return w[ids]
def build(ex={},gaze=(0,0),wind=.5,closeup=True):
    global SC
    v=H.shape(H.add(H.NELL,ex));P=H.toz(v);E=[P[[c[0]-1 for f in H.G[g] for c in f]].mean(0) for g in('helper-l-eye','helper-r-eye')];ez=E[0][2];SC=(-.046,ez-.018,-.060,ez-.050)
    b=H.part('nell',v,['body'],2);ids=np.array(b['ids']);p=P[ids];me=b.data
    def attr(n,a):x=me.attributes.new(n,'FLOAT','POINT');x.data.foreach_set('value',np.clip(a,0,1).astype('f4'))
    g=lambda c,r:np.exp(-((p-np.array(c))**2/np.array(r)**2).sum(1));ax=np.abs(p[:,0]);q=p.copy();q[:,0]=ax;gs=lambda c,r:np.exp(-((q-np.array(c))**2/np.array(r)**2).sum(1))
    lip=weight(['mouth/mouth-upperlip-volume-incr','mouth/mouth-lowerlip-volume-incr'],ids);attr('lip',np.clip((lip-.16)*2.6,0,1));fy=p[:,1].min()
    attr('blush',gs((.040,-.115,ez-.030),(.022,.03,.018))*.9+g((0,fy,ez-.036),(.014,.02,.013))*.85+g((0,-.13,ez-.105),(.02,.03,.014))*.35+gs((.085,-.04,ez-.02),(.014,.02,.03))*.8)
    attr('eye',gs((.030,-.125,ez-.004),(.020,.03,.014)));attr('freckle',np.clip(gs((.030,-.12,ez-.026),(.034,.05,.022))*1.25+g((0,fy,ez-.02),(.03,.04,.024))+g((0,-.12,ez+.045),(.05,.05,.02))*.45,0,1));attr('oil',g((0,-.13,ez+.03),(.035,.05,.03))+g((0,fy,ez-.02),(.012,.03,.03))+gs((.045,-.11,ez-.018),(.016,.03,.010)))
    me.materials.append(skin())
    dg=bpy.context.evaluated_depsgraph_get();bm=bmesh.new();bm.from_mesh(me);bvh=BVHTree.FromBMesh(bm)
    # eyes
    em=eyemat()
    for c in E:
        n,k=48,64;R=.0146;al=np.linspace(0,math.pi,n)[:,None];an=np.linspace(0,2*math.pi,k,endpoint=False)[None];rr=R*(1+.055*np.exp(-(al/.36)**4));X=np.stack([rr*np.sin(al)*np.cos(an),-rr*np.cos(al)*np.ones_like(an),rr*np.sin(al)*np.sin(an)],-1);o=grid('eye',X,em,True);a=o.data.attributes.new('ang','FLOAT','POINT');a.data.foreach_set('value',np.broadcast_to(al,(n,k)).reshape(-1).astype('f4'));o.location=c;o.rotation_euler=(gaze[1],0,gaze[0]+(-.035 if c[0]>0 else .035)*-1)
    t=H.part('teeth',v,['helper-upper-teeth','helper-lower-teeth'],1);s=NT('teeth');s.set(Base_Color=(.62,.54,.42),Roughness=.22,Subsurface_Weight=.4,Subsurface_Scale=.002);t.data.materials.append(s.m);t=H.part('tongue',v,['helper-tongue'],1);s=NT('tongue');s.set(Base_Color=(.36,.08,.07),Roughness=.3);t.data.materials.append(s.m)
    # lashes: the helper strips say where they start and end
    dark=hairmat('lash',(.030,.014,.008));L=[]
    for side,c in(('l',E[0]),('r',E[1])):
        for w,(dn,n,ln) in enumerate(((0,230,.0100),(1,110,.0055))):
            i=sorted({c2[0]-1 for f in H.G[f'helper-{side}-eyelashes-{2-w if 0 else w+1}'] for c2 in f});q=P[i];dd=np.linalg.norm(q-c,axis=1);root=q[dd<np.percentile(dd,45)];root=root[np.argsort(root[:,0])];up=np.sign(root[:,2].mean()-ez) or 1
            pts=np.stack([np.interp(rng.random(n),np.linspace(0,1,len(root)),root[:,j]) for j in range(3)],1) if 0 else None;u=np.sort(rng.random(n));pts=np.stack([np.interp(u,np.linspace(0,1,len(root)),sg(root[:,j])) for j in range(3)],1);out=(pts-c);out/=np.linalg.norm(out,axis=1)[:,None];out[:,0]+=np.sign(c[0])*(.25+.5*(np.abs(pts[:,0])-abs(c[0]))/.014)+rng.normal(0,.10,n);ln_=(ln if up>0 else ln*.6)*(.7+.5*rng.random(n));s_=np.linspace(0,1,7)[None,:,None]
            L.append(pts[:,None]+out[:,None]*ln_[:,None,None]*s_+np.array([0,0,up])[None,None]*ln_[:,None,None]*(s_**2.2)*.62)
    strands('lashes',np.concatenate(L),.000062,.000014,dark)
    # brows
    red=hairmat('brow',(.075,.018,.006));C=[]
    for sd in(-1,1):
        for _ in range(760):
            t=rng.random()**.9;x=.0095+.0425*t;z=ez+.0155+.0078*math.sin(min(1,t*1.35)*math.pi*.52)-.0085*max(0,t-.62)/.38+rng.normal()*.0021*(1-.55*t);h=bvh.ray_cast(Vector((sd*x,-.3,z)),Vector((0,1,0)))
            if h[0] is None:continue
            d=np.array([sd*(.35+.85*t),-.22,.85*(1-t)**1.4-.25*t]);d/=np.linalg.norm(d);n=np.array(h[1]);l=.0062*(.6+.6*rng.random())*(1-.25*t);s_=np.linspace(0,1,6)[:,None];C.append(np.array(h[0])+d*l*s_+n*(.0012*np.sin(s_*2.4))+np.array([sd*.0008,0,-.0011])*s_**2)
    strands('brows',np.array(C),.000062,.000014,red)
    hair(b,bvh,p,ez,wind);return b,bvh,P,E,ez
def sg(a):return a
def hair(b,bvh,p,ez,wind,N=52000):
    tri=[];me=b.data;me.calc_loop_triangles();T=np.array([t.vertices[:] for t in me.loop_triangles]);c=p[T].mean(1);line=np.interp(c[:,1],[-.145,-.105,-.075,-.045,-.01,.04],[.064,.058,.030,.006,-.020,-.055]);ok=(c[:,2]-ez>line)&(c[:,2]>.60)&~((np.abs(c[:,0])>.079)&(c[:,2]<ez+.014)&(c[:,1]<-.005));T=T[ok];A=np.linalg.norm(np.cross(p[T[:,1]]-p[T[:,0]],p[T[:,2]]-p[T[:,0]]),axis=1)
    def roots(n):i=rng.choice(len(T),n,p=A/A.sum());u=rng.random((n,2));m=u.sum(1)>1;u[m]=1-u[m];return p[T[i,0]]+(p[T[i,1]]-p[T[i,0]])*u[:,:1]+(p[T[i,2]]-p[T[i,0]])*u[:,1:]
    K=34;ng=520;R=roots(ng);ctr=np.array([0,-.045,ez+.03]);Gd=np.zeros((ng,K,3));pos=R.copy();sd=np.where(R[:,0]+rng.normal(0,.006,ng)>.008,1,-1);vel=(R-ctr);vel/=np.linalg.norm(vel,axis=1)[:,None];ln=(.30+.16*rng.random(ng));st=ln/K;ph=rng.random(ng)*6.28;wf=rng.uniform(26,40,ng)
    lay=.002+.0115*rng.random(ng)**1.4
    for k in range(K):
        Gd[:,k]=pos;s_=k*st;f=np.zeros((ng,3));f[:,2]=-1.0;f[:,0]=sd*np.interp(k,[0,6,14],[1.05,.34,.0]);f[:,1]=np.interp(k,[0,5,14],[.15,.45,.10]);g=np.clip((s_-.13)/.2,0,1);f[:,0]+=wind*g*1.15+.22*np.sin(wf*s_+ph);f[:,1]+=wind*g*.25+.20*np.cos(wf*.9*s_+ph*1.7);f[:,2]+=wind*g*.42
        f/=np.linalg.norm(f,axis=1)[:,None];vel=vel*.62+f*.38;vel/=np.linalg.norm(vel,axis=1)[:,None];pos=pos+vel*st[:,None]
        for i in range(ng):
            h=bvh.find_nearest(Vector(pos[i]),.05)
            if h[0] is not None:
                n=np.array(h[1]);dd=(pos[i]-np.array(h[0]))@n;w=lay[i]*min(1,k/4)+.0015
                if dd<w:pos[i]+=n*(w-dd);vel[i]-=n*min(0,vel[i]@n)
        # leave the face clear
        m=(pos[:,1]<-.088)&(np.abs(pos[:,0])<np.where(np.arange(ng)%11==0,.040,.064))&(pos[:,2]<ez+.055);pos[m,0]+=sd[m]*.0045;pos[m,1]+=.0035
    R2=roots(N);from scipy.spatial import cKDTree;t=cKDTree(R);d,i=t.query(R2,3);w=1/(d+.002);w/=w.sum(1)[:,None];own=i[:,0];mixw=np.where(rng.random(N)<.8,1,0)[:,None];w=w*(1-mixw)*1.+np.eye(3)[np.zeros(N,int)]*mixw;B=(Gd[i]*w[:,:,None,None]).sum(1);off=R2-(R[i]*w[:,:,None]).sum(1);u=np.linspace(0,1,K)[None,:,None]
    cl=1-.80*np.clip(u*1.7,0,1)**1.0+.32*np.clip(u-.72,0,1);C=B+off[:,None]*cl+0;pa=rng.normal(0,1,(N,2,3));fz=rng.random(N)**3;C+=(np.sin(u*9+pa[:,:1]*3)*pa[:,1:]*.0016+np.sin(u*31+pa[:,1:]*3)*pa[:,:1]*.0007)*np.clip(u*3,0,1)*(.45+2.6*fz[:,None,None]);keep=np.where(rng.random(N)<.5,1.,rng.uniform(.6,1,N));uu=np.linspace(0,1,K)
    idx=keep[:,None]*(K-1)*uu[None];lo=np.floor(idx).astype(int);hi=np.minimum(lo+1,K-1);fr=(idx-lo)[...,None];C=np.take_along_axis(C,lo[...,None],1)*(1-fr)+np.take_along_axis(C,hi[...,None],1)*fr
    strands('hair',C,.000062,.00002,hairmat('red',(.235,.036,.007),.30,.40))
def hat(ez,tilt=(-.10,.05,.06)):
    fm=felt();n=14;k=192;th=np.linspace(0,2*np.pi,k,endpoint=False);a,bb=.0985,.113   # th=0 is the front
    def ring(r):return np.stack([np.sin(th)*a*r,-np.cos(th)*bb*r],-1)
    rows=[];edge=[]
    for i,t in enumerate(np.linspace(0,1,9)): # crown, from the top
        r=np.sin(t*np.pi/2)**.62;z=.092*(np.cos(t*np.pi/2))**.55;rr=r*(1.0+.035*np.sin(t*3.1)+.012*np.sin(th*2+1));rows.append(np.concatenate([ring(1)*rr[:,None],(z+.004*np.sin(th*3+t*4)*t)[:,None]],1));edge.append(np.full(k,.15 if t<.9 else .5))
    c3=np.cos(3*th);W=.088+.024*c3;up=(1-c3)/2
    for t in np.linspace(.08,1,12):
        out=1+t*W/.105*(1-.50*up*t);lift=.014*t**2+up*(.070*t**1.45)+(1-up)*(.014*t**2.6);wob=.003*np.sin(th*5+2)*t+.002*np.sin(th*11)*t;rows.append(np.concatenate([ring(1)*out[:,None],(lift+wob)[:,None]],1));edge.append(np.full(k,max(0,t-.62)/.38))
    X=np.array(rows);o=grid('hat',X,fm,True,2,.0042);e=o.data.attributes.new('edge','FLOAT','POINT');e.data.foreach_set('value',np.array(edge).reshape(-1).astype('f4'));br=braid();rim=X[-1]
    obs=[o,tube('rim',rim,.0031,br,True)]
    band=np.concatenate([ring(1.045),np.full((k,1),.010)],1);band[:,2]+=.002*np.sin(th*3);B=np.array([band*[1,1,0]+[0,0,z] for z in(.004,.008,.014,.020,.024)])
    s=NT('band');s.set(Base_Color=s.mix(s.ramp(s.noise(50,6),.4,.7),(.055,.022,.012),(.12,.055,.03)),Roughness=.45,Normal=s.bump(s.noise(400,5),.0006,.6));obs.append(grid('band',B,s.m,True,1,.002))
    # cord and a tarnished pin that holds the brim up
    pin=metal('pin',(.80,.56,.22));pos=X[-5][int(k*.16)];bpy.ops.mesh.primitive_uv_sphere_add(radius=.0085,location=pos+np.array([.003,-.002,.002]));q=bpy.context.object;q.scale=(.5,1,1);q.data.materials.append(pin);obs.append(q)
    root=bpy.data.objects.new('hatroot',None);link(root)
    for q in obs:q.parent=root
    root.location=(0,-.046,ez+.052);root.rotation_euler=tilt;return root
def wrap(name,cz,cy,rx,ry,h,turns,m,seed,folds=7,amp=.010,tiltf=.03):
    r=np.random.default_rng(seed);k=260;th=np.linspace(0,2*np.pi,k,endpoint=False);rows=[]
    for j,v in enumerate(np.linspace(0,1,26)):
        prof=np.sin(v*np.pi)**.6;rr=1+.34*prof*(h/.05)*.5;f=sum(np.sin(th*n+ph+v*9*s)*a for n,ph,a,s in PH[seed]);rr=rr+f*prof;rows.append(np.stack([np.sin(th)*rx*rr,cy-np.cos(th)*ry*rr,cz+(v-.5)*h-tiltf*np.cos(th)+.006*np.sin(th*2+v*5)+f*.10*h/.05],-1))
    return grid(name,np.array(rows),m,True,1,.003)
PH={s:[(n,rngp.random()*6.28,a,rngp.choice([-1,1])*rngp.uniform(.6,1.4)) for n,a in((2,.05),(3,.055),(5,.050),(7,.040),(11,.026),(17,.014))] for s in(1,2,3) for rngp in(np.random.default_rng(s*7),)}
def clothes(v,P,ez):
    wool=cloth('coat',(.040,.014,.048),(.105,.040,.110),1300);linen=cloth('shirt',(.34,.28,.20),(.58,.50,.38),2000,.8,.2);must=cloth('scarf',(.26,.115,.018),(.50,.26,.050),1700,.85,.4);br=braid()
    # coat: her own shoulders, pushed out
    o=H.part('coat',v,['body']);ids=np.array(o['ids']);bm=bmesh.new();bm.from_mesh(o.data);bm.normal_update()
    nz=ez-.168
    for w in bm.verts:
        c=w.co;w.co=c+w.normal*.016
    dele=[w for w in bm.verts if w.co.z>nz+.075*(0) +.9*max(0,abs(w.co.x)-.05)*.0+ .018 or w.co.z<.15 or (abs(w.co.x)<.040+.16*max(0,nz-.01-w.co.z)*.55 and w.co.y<-.03)];bmesh.ops.delete(bm,geom=dele,context='VERTS');bm.to_mesh(o.data);bm.free();o.data.materials.append(wool)
    for n,t,a in(('SUBSURF',0,0),):x=o.modifiers.new('s','SUBSURF');x.render_levels=3;x.levels=0
    tx=bpy.data.textures.new('fold','CLOUDS');tx.noise_scale=.085;tx.noise_depth=3;d=o.modifiers.new('d','DISPLACE');d.texture=tx;d.strength=.030;d.mid_level=.5;d.texture_coords='LOCAL';x=o.modifiers.new('t','SOLIDIFY');x.thickness=.005
    # shirt under it
    q=H.part('shirt',v,['body']);bm=bmesh.new();bm.from_mesh(q.data);bm.normal_update()
    for w in bm.verts:w.co=w.co+w.normal*.006
    bmesh.ops.delete(bm,geom=[w for w in bm.verts if w.co.z>nz+.004 or w.co.z<.2],context='VERTS');bm.to_mesh(q.data);bm.free();q.data.materials.append(linen);x=q.modifiers.new('s','SUBSURF');x.render_levels=2;x.levels=0;d=q.modifiers.new('d','DISPLACE');d.texture=tx;d.strength=.014;d.texture_coords='LOCAL'
    # the collar stands up, open at the throat, braid on its edge
    th=np.linspace(.50,2*np.pi-.50,90);rows=[]
    for t in np.linspace(0,1,12):
        r=1+.16*t+.34*t**3;op=np.exp(-((np.abs(th-np.pi)-2.64)/.35)**2);h=.074*t-.040*max(0,t-.62)/.38*1.0;rows.append(np.stack([np.sin(th)*(.083*r+.020*op*t),-.018-np.cos(th)*(.088*r)-.010*op*t,nz-.012+h+.020*(1+np.cos(th-np.pi))*.5*1.1+.004*np.sin(th*6)*t-.024*op],-1))
    X=np.array(rows);grid('collar',X,wool,False,2,.006);edge=np.concatenate([X[:,0],X[-1,1:-1],X[::-1,-1]]);tube('cbraid',edge,.0026,br)
    wrap('scarf1',nz+.030,-.030,.062,.066,.052,1,must,1,tiltf=.016);wrap('scarf2',nz+.004,-.032,.070,.076,.050,1,must,2,tiltf=.024)
    # knot and two ends
    for a,bx,l in((1,.018,.15),(-1,-.014,.115)):
        u=np.linspace(0,1,18);X=np.array([[(bx+a*.020*t+(s_-.5)*(.020+.030*t)+.004*math.sin(t*9+a),-.118-.020*math.sin(t*2.2)+.007*math.sin(s_*9+t*4),nz-.004-l*t) for s_ in np.linspace(0,1,12)] for t in u]);grid('end',X,must,False,2,.003)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.019,location=(.002,-.114,nz+.004),segments=48,ring_count=32);k=bpy.context.object;k.scale=(1.15,.72,.85);k.data.materials.append(must);d=k.modifiers.new('d','DISPLACE');t2=bpy.data.textures.new('kn','CLOUDS');t2.noise_scale=.011;d.texture=t2;d.strength=.009;bpy.ops.object.shade_smooth()
def lantern(loc,power=1.,scale=1.):
    root=bpy.data.objects.new('lant',None);link(root);br=metal('brass',(.78,.50,.17),.24);O=[]
    def lathe(pr,m):
        k=64;th=np.linspace(0,2*np.pi,k,endpoint=False);X=np.array([[(r*math.cos(t),r*math.sin(t),z) for t in th] for r,z in pr]);o=grid('l',X,m,True,1);O.append(o)
    lathe([(0,-.062),(.040,-.062),(.043,-.058),(.043,-.050),(.037,-.047),(.036,-.040),(.012,-.038),(.011,-.026),(.004,-.025),(0,-.025)],br);lathe([(.006,.088),(.010,.082),(.012,.074),(.026,.070),(.040,.056),(.045,.050),(.045,.045),(.036,.044),(0,.046)],br)
    for i in range(6):a=i*math.pi/3+.3;O.append(tube('b',[(.040*math.cos(a),.040*math.sin(a),-.050),(.041*math.cos(a),.041*math.sin(a),.048)],.0017,br))
    for z in(-.02,.02):t=np.linspace(0,2*np.pi,60,endpoint=False);O.append(tube('r',np.stack([.041*np.cos(t),.041*np.sin(t),t*0+z],1),.0011,br,True))
    t=np.linspace(0,2*np.pi,50,endpoint=False);O.append(tube('h',np.stack([.024*np.cos(t),t*0,.110+.024*np.sin(t)],1),.0022,metal('iron',(.10,.10,.11),.4),True))
    fl=NT('flame');sp=fl.n('SeparateXYZ');fl.l(fl.obj(),sp.inputs[0]);h=fl.ramp(sp.outputs[2],-.022,.022);fl.set(Base_Color=(0,0,0),Emission_Color=fl.mix(h,(1,.62,.22),(1,.34,.06)),Emission_Strength=28.);X=[];
    for z_ in np.linspace(0,1,14):r=.0058*(max(0,1-z_)**.9)*min(1,(z_/.16+.02)**.6);X.append((max(r,.0001),-.026+.046*z_))
    lathe(X,fl.m)
    gl=NT('glass');tr=gl.n('BsdfTransparent');tr.inputs[0].default_value=(1,.95,.86,1);gs=gl.n('BsdfGlossy');gs.inputs['Roughness'].default_value=.08;lw=gl.n('LayerWeight');lw.inputs[0].default_value=.25;mx=gl.n('MixShader');so=gl.ramp(gl.noise(40,6,.7),.5,.8);dk=gl.n('BsdfTranslucent');dk.inputs[0].default_value=(.35,.20,.08,1);m2=gl.n('MixShader');gl.l(gl.math('MULTIPLY',lw.outputs['Facing'],.35),mx.inputs[0]);gl.l(tr.outputs[0],mx.inputs[1]);gl.l(gs.outputs[0],mx.inputs[2]);gl.l(gl.math('MULTIPLY',so,.22),m2.inputs[0]);gl.l(mx.outputs[0],m2.inputs[1]);gl.l(dk.outputs[0],m2.inputs[2]);gl.l(m2.outputs[0],gl.out.inputs[0]);lathe([(.034,-.046),(.0355,0),(.034,.044)],gl.m)
    for o in O:o.parent=root
    root.location=loc;root.scale=(scale,)*3;l=bpy.data.lights.new('fl','POINT');l.energy=power;l.color=(1,.50,.19);l.shadow_soft_size=.012;lo=link(bpy.data.objects.new('fl',l));lo.parent=root;lo.location=(0,0,.0);return root
def area(loc,at,e,size,c,spread=3.1):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=c;l.spread=spread;o=link(bpy.data.objects.new('a',l));o.location=loc;o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def scene(w,h,spp):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=8;c.transparent_max_bounces=12;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;s.render.resolution_x=w;s.render.resolution_y=h;s.render.hair_type='STRIP' if hasattr(s.render,'hair_type') else None
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.use_persistent_data=True;return s
def camera(loc,at,lens,f,focus,roll=0):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=focus;c.dof.aperture_blades=7;c.clip_start=.01;c.clip_end=4000;o=link(bpy.data.objects.new('c',c));o.location=loc;o.rotation_euler=((Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler();bpy.context.scene.camera=o;return o
