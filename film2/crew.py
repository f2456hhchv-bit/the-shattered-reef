# the other captains. become() turns the one worked-out character into somebody else
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import captain as C,nell as N,human as H,rig;from nell import *;from shots import backdrop
from captain import n1,ease
M='macrodetails/';b=H.both
NELLG={k:getattr(C,k) for k in('OLD','P0','EYE','ez','NZ','R0','BODY','BP','SCARS','HAIR_','PLAIT','EXTRA','hat2','skin','eyemat','hairmat2','clothm','CUT')}
def become(who):
    C.__dict__.update(NELLG)
    if who=='nell':return
    w=CREW[who];C.OLD=w['face'];C.P0=H.toz(H.shape(C.OLD));C.EYE=[C.P0[sorted({c[0]-1 for f in H.G[g] for c in f})].mean(0) for g in('helper-l-eye','helper-r-eye')];C.ez=C.EYE[0][2];C.NZ=C.ez-.168;C.R0=rig.Rig(C.P0);C.BP=C.P0[C.BODY];C.SCARS=w.get('scars',lambda ez:[(.3,ez,.31,ez,.0005)])(C.ez);C.HAIR_=w.get('hair') and f"hair_{who}.npz";C.PLAIT=False;C.CUT=dict(NELLG['CUT'],**w.get('cut',{}))
    C.eyemat=lambda bl:NELLG['eyemat'](False);hc=w.get('haircol',((.1,.06,.03),.2));C.hairmat2=lambda n,col,g:NELLG['hairmat2'](n,hc[0],hc[1]) if n!='brow' else NELLG['hairmat2'](n,w.get('browcol',hc[0]),hc[1]*.6)
    cl=w.get('cloth',{});C.clothm=lambda n,a,b_,*k:NELLG['clothm'](n,*cl.get(n,(a,b_)),*k);C.hat2=w['hat'];C.EXTRA=w.get('extra')
    def skin():
        m=NELLG['skin']();t=m.node_tree;p=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');src=p.inputs['Base Color'].links[0].from_socket;x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[7].default_value=(*w.get('tone',(1,1,1)),1);t.links.new(src,x.inputs[6]);t.links.new(x.outputs[2],p.inputs['Base Color']);return m
    C.skin=skin
# ---------- beards and short hair: rooted on the resting face, carried by the head
def growth(n,where,flow,ln,seed,clump=0,r=.00006,name='beard',col=None,grey=.5,curl=.0):
    def go(t,A,HF,hR,hT,rotated):
        import hashlib;key=f'/tmp/gr_{name}_{seed}_{hashlib.md5(C.P0.tobytes()).hexdigest()[:10]}.npz'   # hair belongs to one head
        if os.path.exists(key):X=np.load(key)['a']
        else:
            g=np.random.default_rng(seed);o=H.part('tmp',H.shape(C.OLD),['body']);me=o.data;p=C.P0[np.array(o['ids'])];bm=bmesh.new();bm.from_mesh(me);bv=BVHTree.FromBMesh(bm);me.calc_loop_triangles();T_=np.array([q.vertices[:] for q in me.loop_triangles]);c=p[T_].mean(1);d=where(c[:,0],c[:,1],c[:,2]-C.ez);ar=np.linalg.norm(np.cross(p[T_[:,1]]-p[T_[:,0]],p[T_[:,2]]-p[T_[:,0]]),axis=1)*d;i=g.choice(len(T_),n,p=ar/ar.sum());u=g.random((n,2));m=u.sum(1)>1;u[m]=1-u[m];R=p[T_[i,0]]+(p[T_[i,1]]-p[T_[i,0]])*u[:,:1]+(p[T_[i,2]]-p[T_[i,0]])*u[:,1:];nm=np.cross(p[T_[i,1]]-p[T_[i,0]],p[T_[i,2]]-p[T_[i,0]]);nm/=np.linalg.norm(nm,axis=1)[:,None]+1e-12
            K=24;L=ln(R[:,0],R[:,1],R[:,2]-C.ez)*g.uniform(.55,1.1,n);F=flow(R,nm);F/=np.linalg.norm(F,axis=1)[:,None];X=np.zeros((n,K,3));pos=R.copy();v=nm*.8+F*.5;v/=np.linalg.norm(v,axis=1)[:,None];ph=g.random((n,3))*6.28;fr=g.uniform(90,170,n)
            for k in range(K):
                X[:,k]=pos;s_=k/K*L;w=np.stack([np.sin(fr*s_+ph[:,0]),np.cos(fr*s_+ph[:,1]),np.sin(fr*1.3*s_+ph[:,2])],1)*curl;v=v*.72+(F+w)*.28;v/=np.linalg.norm(v,axis=1)[:,None];pos=pos+v*(L/K)[:,None]
            if clump:
                from scipy.spatial import cKDTree;G_=g.choice(n,clump);j=cKDTree(R[G_]).query(R)[1];u=np.linspace(0,1,K)[None,:,None];X=X+(X[G_][j]-X)*.72*u**1.1*(g.random(n)<.85)[:,None,None]
            for k in range(1,K): # stay off the skin
                for a in range(0,n):
                    h=bv.find_nearest(Vector(X[a,k]),.006)
                    if h[0] is not None:
                        dd=(X[a,k]-np.array(h[0]))@np.array(h[1])
                        if dd<.0008:X[a,k]+=np.array(h[1])*(.0008-dd)
            X=X.astype('f4');np.savez(key,a=X);bpy.data.objects.remove(o)
        strands(name,rotated(X,0,HF,t,A['wind'](t)*.35,.10,.25),r,r*.35,NELLG['hairmat2'](name,col,grey))
    return go
both_=lambda *f:(lambda *a:[g(*a) for g in f])
jaw=lambda x,y,z:((z<-.071)&(z>-.155)&(y<-.02-.25*np.maximum(0,-z-.10))&(np.abs(x)<.085)&~((np.abs(x)<.023)&(z>-.082))|((np.abs(x)>.030+.55*np.maximum(0,z+.071))&(np.abs(x)<.09)&(z>=-.071)&(z<-.035)&(y<-.02)&(np.abs(x)>.055)))*1.
lipz=lambda x,y,z:((np.abs(x)<.031)&(z>-.0565-.25*np.maximum(0,np.abs(x)-.016))&(z<-.043)&(y<-.11))*1.
scalp=lambda x,y,z:((z>np.interp(y,[-.145,-.105,-.075,-.045,-.01,.04],[.066,.058,.030,.004,-.020,-.055]))&~((np.abs(x)>.079)&(z<.014)&(y<-.005)))*1.
down=lambda R,n:np.stack([R[:,0]*3.,-.45+0*n[:,1],-1+0*n[:,2]],1)
tash=lambda R,n:np.stack([np.sign(R[:,0])*1.,-.35+0*n[:,1],-.75+0*n[:,2]],1)
# ---------- clothes of their own
def strip(*names):
    for o in list(bpy.context.scene.collection.all_objects):
        n=o.name.split('.')[0]
        if n in names or ('buttons' in names and n=='Sphere' and o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('buckle')):bpy.data.objects.remove(o)
def coat_():return next(o for o in bpy.context.scene.collection.all_objects if o.name.split('.')[0]=='coat')
def chest(r):R,t=r.G['spine01'];return lambda X:(np.asarray(X).reshape(-1,3)@R.T+t).reshape(np.shape(X))
def roll(r,m,z0,rx,ry,h,fat,seed=1):
    # a knitted neck, folded over on itself
    nR,nT=r.G['neck01'];th=np.linspace(0,2*np.pi,160,endpoint=False);rows=[]
    for a in np.linspace(-.5*np.pi,1.5*np.pi,26):
        o_=fat*np.cos(a);rows.append(np.stack([np.sin(th)*(rx+o_),-.030-np.cos(th)*(ry+o_),C.NZ+z0+h*(.5+.5*np.sin(a))+.004*np.sin(th*3+seed)+.0035*np.sin(th*7+seed*2)-.012*np.cos(th)],1))
    X=np.array(rows);o=grid('roll',(X.reshape(-1,3)@nR.T+nT).reshape(X.shape),m,True,2,.003);rest_(o,X);return o
def ribbed(a,b,ribs=150):
    m=NT('rib');at=m.n('Attribute');at.attribute_name='rest';sp=m.n('SeparateXYZ');m.l(at.outputs['Vector'],sp.inputs[0]);an=m.math('ARCTAN2',sp.outputs[0],m.math('ADD',sp.outputs[1],.03));ri=m.math('SINE',m.math('MULTIPLY',an,ribs));st=m.math('SINE',m.math('MULTIPLY',sp.outputs[2],1500));nn=m.n('TexNoise');nn.inputs['Scale'].default_value=70;nn.inputs['Detail'].default_value=7;m.l(at.outputs['Vector'],nn.inputs['Vector']);m.set(Base_Color=m.mix(m.ramp(nn.outputs[0],.3,.7),a,b),Roughness=.95,Sheen_Weight=.4,Normal=m.bump(m.math('ADD',ri,m.math('ADD',m.math('MULTIPLY',st,.25),m.math('MULTIPLY',nn.outputs[0],.9))),.0020,1.));return m.m
def drape(m,reach,drop,seed,open_=0.,lift=.012,fringe=None,nk=.068):
    # cloth laid over the shoulders: dropped on to the coat, then hanging
    dg=bpy.context.evaluated_depsgraph_get();e=coat_().evaluated_get(dg);me=e.to_mesh();bm=bmesh.new();bm.from_mesh(me);bv=BVHTree.FromBMesh(bm);e.to_mesh_clear();th=np.linspace(0,2*np.pi,220,endpoint=False);nr=44;P=np.zeros((nr,220,3));from scipy.ndimage import gaussian_filter as gf
    for j,a in enumerate(th):
        zp=C.NZ+.030
        for i in range(nr):
            k=i/(nr-1);p=min(1,k/.62);x=math.sin(a)*(nk+(reach[0]-nk)*p);y=-.030-math.cos(a)*(nk+.008+(reach[1]-nk)*p);h=bv.ray_cast(Vector((x,y,C.NZ+.25)),Vector((0,0,-1)));z=h[0].z if h[0] else -9
            if k>.62:z=zp-drop/(nr*.38)
            z=min(zp,max(z,zp-.034));P[i,j]=x,y,z;zp=z
    for c in range(3):P[:,:,c]=gf(P[:,:,c],(1.6,2.),mode=('nearest','wrap'))
    k=np.linspace(0,1,nr)[:,None];f=np.sin(th*11+seed+3*k)*.5+np.sin(th*19+seed*2-4*k)*.3+np.sin(th*31+seed)*.2;P[:,:,2]+=lift+.006*f*(.4+k);P[:,:,0]+=np.sin(th)*f*.010*k;P[:,:,1]-=np.cos(th)*(f*.012*k+.006);P[0]=P[1]+[0,0,.006];P[:,:,1]-=.055*np.clip(np.cos(th),0,1)**2*np.clip(k*1.6,0,1)
    o=grid('drape',P,m,True,2,.004);rest_(o,np.stack([th[None]*.16+0*k,0*k+.0*th[None],k*.45+0*th[None]],-1))
    if fringe:
        g=np.random.default_rng(seed);b=P[-1];n=520;u=np.sort(g.random(n))*219;i=u.astype(int);w=(u-i)[:,None];R0=b[i]*(1-w)+b[(i+1)%220]*w;s_=np.linspace(0,1,10)[None,:,None];L=g.uniform(.045,.065,n)[:,None,None];strands('fringe',R0[:,None]+np.array([0,0,-1.])*L*s_+(g.normal(0,1,(n,1,3))*[.008,.008,0])*s_**2,.0011,.0007,fringe)
    return P
def wear_bram(t,r):
    strip('cbraid','end','s1','s2','knot','strap','bk','bk2','buttons','cb');m=NT('oil');at=m.n('Attribute');at.attribute_name='rest';m._o=at.outputs['Vector'];n=m.noise(9,9,.66);m.set(Base_Color=m.mix(m.ramp(n,.35,.68),(.040,.022,.006),(.20,.115,.024)),Roughness=m.math('ADD',.24,m.math('MULTIPLY',n,.32)),Coat_Weight=.35,Coat_Roughness=.2,Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',m.noise(38,7,.7),.5)),.007,.7))
    for o in bpy.context.scene.collection.all_objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('coat'):o.data.materials[0]=m.m
    roll(r,ribbed((.030,.036,.045),(.11,.125,.14)),.004,.070,.076,.060,.013)
def wear_sefa(t,r):
    strip('strap','bk','bk2','end','knot');q=np.random.default_rng(6);mv=chest(r);sh=NT('shellb');sh.set(Base_Color=sh.mix(sh.noise(60,5),(.62,.52,.40),(.92,.88,.80)),Roughness=.30,Subsurface_Weight=.3,Subsurface_Scale=.004);rd=NT('redb');rd.set(Base_Color=(.20,.018,.010),Roughness=.25);dk=NT('dkb');dk.set(Base_Color=(.018,.014,.012),Roughness=.2)
    for L,(dz,w,n,sz) in enumerate(((.050,.060,30,.0046),(.090,.072,36,.0056),(.140,.082,40,.0068))):
        for i in range(n):
            a=(i/(n-1)-.5)*2;x=w*math.sin(a*1.45);z=C.NZ+.020-dz*math.cos(a*1.5)**1.3;y=-.118-.020*math.cos(a*1.5)-.010*L*math.cos(a*1.5)+.055*a*a;k=(i+L)%5;p=mv([[x,y,z]])[0];bpy.ops.mesh.primitive_uv_sphere_add(radius=sz*q.uniform(.85,1.1),location=p,segments=14,ring_count=10);b=bpy.context.object;b.scale=(1.,.8,1.15 if k else 1.5);b.rotation_euler=(0,a*.9,0);bpy.ops.object.shade_smooth();b.data.materials.append(rd.m if k==2 else dk.m if k==4 else sh.m)
        if L==2:
            for i,a in enumerate(np.linspace(-.42,.42,7)): # teeth, along the longest string
                x=w*math.sin(a*1.45);z=C.NZ+.020-dz*math.cos(a*1.5)**1.3;y=-.150;k=np.linspace(0,1,12);ln=.034-.012*abs(a);X=np.stack([x+a*.02*k,y-.004*np.sin(k*3),z-.006-ln*k],1);tube('tooth',mv(X),.0036-.0004*(i%2),sh.m)
def recoat(m):
    for o in bpy.context.scene.collection.all_objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('coat'):o.data.materials[0]=m
def wear_ode(t,r):
    # a striped wool wrap, closed at the front
    strip('cbraid','collar','strap','bk','bk2','buttons','end','knot','cb');m=NT('wrap');at=m.n('Attribute');at.attribute_name='rest';m._o=at.outputs['Vector'];sp=m.n('SeparateXYZ');m.l(m._o,sp.inputs[0]);z=m.math('ADD',sp.outputs[2],m.math('ADD',m.math('MULTIPLY',m.math('ABSOLUTE',sp.outputs[0]),.22),m.math('MULTIPLY',m.noise(7,4),.018)));w=lambda f,o,a,b:m.ramp(m.math('SINE',m.math('ADD',m.math('MULTIPLY',z,f),o)),a,b);n=m.noise(30,8,.68);c=m.mix(m.ramp(n,.3,.7),(.075,.080,.070),(.21,.215,.18));c=m.mix(m.math('MULTIPLY',w(125,0,.55,.70),.9),c,(.15,.026,.014));c=m.mix(m.math('MULTIPLY',w(125,2.2,.86,.93),.9),c,(.016,.024,.034));h=m.math('ADD',m.math('SINE',m.math('MULTIPLY',sp.outputs[0],900)),m.math('SINE',m.math('MULTIPLY',sp.outputs[2],900)));m.set(Base_Color=c,Roughness=.95,Sheen_Weight=.55,Sheen_Roughness=.4,Normal=m.bump(m.math('ADD',m.math('MULTIPLY',h,.16),m.math('MULTIPLY',m.noise(420,5,.8),1.2)),.0016,1.));recoat(m.m);o=coat_();me=o.data;c=np.zeros(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',c);c=c.reshape(-1,3);w=np.where((c[:,1]<-.02)&(np.abs(c[:,0])<.21)&(c[:,2]<C.NZ-.015))[0];F=c[w];y=F[:,1].copy()
    for k in range(len(w)):q=(np.abs(F[:,0]-F[k,0])<.085)&(F[:,2]>=F[k,2]-.004);y[k]=(F[q,1]+.9*(F[q,0]-F[k,0])**2*6).min()
    fade=np.clip((.21-np.abs(F[:,0]))/.06,0,1);F[:,1]=F[:,1]*(1-fade)+y*fade-.006*fade*np.sin(F[:,0]*60+F[:,2]*9)*np.clip((C.NZ-F[:,2])/.15,0,1);c[w]=F;me.vertices.foreach_set('co',c.reshape(-1));bm=bmesh.new();bm.from_mesh(me);bm.verts.ensure_lookup_table();vs=[bm.verts[int(k)] for k in w]
    for _ in range(10):bmesh.ops.smooth_vert(bm,verts=vs,factor=.5,use_axis_x=False,use_axis_y=True,use_axis_z=False)
    bm.to_mesh(me);bm.free()
def wear_tam(t,r):
    # a laced leather jerkin
    strip('cbraid','strap','bk','bk2','buttons','cb','end');m=NT('hide');at=m.n('Attribute');at.attribute_name='rest';m._o=at.outputs['Vector'];n=m.noise(11,9,.68);cr=m.vor(210,feature='DISTANCE_TO_EDGE');c=m.mix(m.ramp(n,.32,.68),(.040,.020,.010),(.17,.085,.040));c=m.mix(m.math('MULTIPLY',m.ramp(m.noise(26,9,.75),.58,.72),.6),c,(.30,.20,.12));m.set(Base_Color=c,Roughness=m.math('ADD',.42,m.math('MULTIPLY',n,.3)),Normal=m.bump(m.math('ADD',m.math('MULTIPLY',m.ramp(cr,0,.10),.35),n),.003,.8));recoat(m.m)
WEAR=dict(bram=wear_bram,sefa=wear_sefa,ode=wear_ode,tam=wear_tam)
# ---------- things on heads
def knit(ez):
    m=NT('knit');a=m.n('TexWave',bands_direction='X');a.inputs['Scale'].default_value=17;a.inputs['Distortion'].default_value=.25;m.l(m.n('UVMap').outputs[0],a.inputs['Vector']);n=m.noise(60,7,.7);uv=m.n('SeparateXYZ');m.l(m.n('UVMap').outputs[0],uv.inputs[0]);zz=m.math('SINE',m.math('MULTIPLY',uv.outputs[1],420));h=m.math('ADD',a.outputs[1],m.math('MULTIPLY',zz,.10));m.set(Base_Color=m.mix(m.ramp(n,.3,.7),(.045,.020,.012),(.16,.060,.030)),Roughness=.95,Sheen_Weight=.5,Normal=m.bump(m.math('ADD',h,m.math('MULTIPLY',m.noise(900,4,.8),.9)),.0022,1.))
    th=np.linspace(0,2*np.pi,160,endpoint=False);rows=[]
    for t in np.linspace(0,1,26):
        r=np.sin(min(1,t/.74)*np.pi/2)**.72;z=.098*np.cos(min(1,t/.74)*np.pi/2)**.85+.030*(t>.74)*np.sin((t-.74)/.26*np.pi)**2*.35-.036*(t>.74)*(t-.74)/.26;roll=.0095*(t>.72)*np.sin(min(1,(t-.72)/.28)*np.pi);rows.append(np.stack([np.sin(th)*(.0905*r+roll),.010*(1-r)*6-np.cos(th)*(.108*r+roll),z+.006*np.sin(th*2+.5)*t+.010*(1-np.cos(th))*-t*.9],1))
    X=np.array(rows);o=grid('knit',X,m.m,True,2,.005);ul=o.data.uv_layers.new(name='UVMap')
    for l in o.data.loops:i=l.vertex_index;ul.data[l.index].uv=((i%160)/160,(i//160)/26)
    root=bpy.data.objects.new('hatroot',None);link(root);o.parent=root;o.location=(0,0,.006);return root
def hood(ez):
    m=NELLG['clothm']('hoodm',(.020,.026,.022),(.060,.075,.058),1200,.3,.5);root=bpy.data.objects.new('hatroot',None);link(root);th=np.linspace(.62,2*np.pi-.62,120);rows=[]
    for t in np.linspace(0,1,34): # from the brim, over the head and down the back
        a=t*2.15;f=np.linspace(-1,1,120);ang=f*2.02;wd=.112+.016*np.sin(t*3);hi=.128-.02*t;x=np.sin(ang)*wd*(1-.12*np.cos(ang));z=np.cos(ang)*hi;y=-.118+.235*t+.020*(1-np.cos(ang))*(1-t)-.012*np.cos(ang)*(t<.15);z=z-.03-.055*t**2*np.maximum(0,np.cos(ang))-.07*(np.abs(f)>.72)*(np.abs(f)-.72);sh=1-.55*max(0,t-.55)**1.4*2;rows.append(np.stack([x*sh+.004*np.sin(f*23+t*9)*t,y+.005*np.sin(f*9+t*4),z*(1-.15*max(0,t-.6))+.005*np.sin(f*17-t*7)*(t+.2)],1))
    X=np.array(rows);o=grid('hood',X,m,False,2,.006);rest_(o,X);o.parent=root;e=tube('hem',X[0],.0042,m);rest_(e,np.array([v.co[:] for v in e.data.vertices])) if e.type=='MESH' else None;e.parent=root;return root
def rest_(o,p):
    x=o.data.attributes.new('rest','FLOAT_VECTOR','POINT');x.data.foreach_set('vector',np.asarray(p,'f4').reshape(-1))
def bare(ez):root=bpy.data.objects.new('hatroot',None);return link(root)
def wrapcloth(ez):
    # a cloth wound tight round the head
    m=NELLG['clothm']('windm',(.12,.022,.012),(.30,.075,.035),1500,.3,.35);root=bpy.data.objects.new('hatroot',None);link(root);th=np.linspace(0,2*np.pi,150,endpoint=False)
    for j in range(6):
        rows=[];q=j*.9;r0=1.06-.10*(j/5)**2;z0=-.006+.017*j
        for v in np.linspace(0,2*np.pi,22,endpoint=False):rows.append(np.stack([np.sin(th)*(.094*r0+.012*np.cos(v)),-np.cos(th)*(.113*r0+.012*np.cos(v)),z0+.015*np.sin(v)+.012*np.sin(th+q)*(1 if j%2 else -1)+.0016*np.sin(th*9+q*5+v*2)],1))
        rows.append(rows[0]);X=np.array(rows);o=grid('w',X,m,True,1);rest_(o,X+j);o.parent=root
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=48,ring_count=24,location=(0,0,.030));o=bpy.context.object;o.scale=(.090,.108,.075);bpy.ops.object.shade_smooth();o.data.materials.append(m);rest_(o,np.array([v.co[:] for v in o.data.vertices])*.1);o.parent=root;root.location.z+=.01;return root
def rings(t,A,HF,hR,hT,rotated):
    gm=metal('ring',(.85,.58,.20),.22)
    for sd in(-1,1):   # each goes through the lobe itself, which is the lowest part of the ear
        e=C.P0[C.BODY];k=e[(e[:,0]*sd>.074)&(e[:,2]<C.ez-.030)&(e[:,2]>C.ez-.060)];c=k[np.argmin(k[:,2])];c=np.array([c[0]-sd*.0015,c[1],c[2]+.0045]);a=np.linspace(0,2*np.pi,40,endpoint=False);X=np.stack([c[0]+.0035*np.sin(a),c[1]+.0095*np.sin(a),c[2]-.0100+.0100*np.cos(a)],1);tube('ring',X@hR.T+hT,.0012,gm,True)
CREW=dict(
 bram=dict(face=H.add({M+'caucasian-male-old':.85,M+'caucasian-male-young':.15,M+'universal-male-old-averagemuscle-maxweight':.35,M+'universal-male-old-averagemuscle-averageweight':.65},{'head/head-square':.35,'nose/nose-scale-horiz-incr':.45,'nose/nose-volume-incr':.45,'forehead/forehead-scale-vert-decr':.2},b('eyes/#-eye-bag-incr',.55),b('eyes/#-eye-eyefold-down',.5),b('cheek/#-cheek-volume-incr',.2)),
   hat=knit,tone=(1.02,.86,.82),haircol=((.20,.15,.11),.75),hair=False,cloth=dict(coat=((.016,.022,.028),(.050,.062,.070)),scarf=((.05,.055,.05),(.14,.15,.13))),
   extra=both_(growth(30000,jaw,down,lambda x,y,z:.050+.085*np.clip(1-np.abs(x)/.07,0,1),31,520,name='beard',col=(.26,.20,.15),grey=.8,curl=.55),growth(4200,lipz,tash,lambda x,y,z:.026+0*x,32,120,name='tash',col=(.26,.18,.12),grey=.75,curl=.25))),
 sefa=dict(face=H.add({M+'african-female-young':.55,M+'african-female-old':.45,M+'universal-female-young-maxmuscle-averageweight':.55,M+'universal-female-old-averagemuscle-averageweight':.45},{'head/head-oval':.3,'chin/chin-prominent-incr':.15},b('cheek/#-cheek-bones-incr',.7),b('cheek/#-cheek-volume-decr',.35),b('eyes/#-eye-scale-incr',.2)),
   hat=bare,tone=(.36,.255,.205),haircol=((.020,.014,.011),.12),browcol=(.012,.008,.006),hair=False,cloth=dict(coat=((.060,.018,.012),(.17,.050,.028)),scarf=((.16,.13,.08),(.36,.30,.19))),scars=lambda ez:[(.030,ez-.022,.052,ez-.058,.0018),(.3,ez,.31,ez,.0005)],
   extra=both_(growth(26000,scalp,lambda R,n:n*1.+np.array([0,.25,.1]),lambda x,y,z:.0055+0*x,41,0,r=.00007,name='crop',col=(.020,.014,.011),grey=.14,curl=1.6),rings)),
 ode=dict(face=H.add({M+'asian-female-old':1.,M+'universal-female-old-minmuscle-minweight':.55,M+'universal-female-old-averagemuscle-averageweight':.45},{'breast/female-old-minmuscle-minweight-mincup-averagefirmness':.55,'breast/female-old-averagemuscle-averageweight-mincup-averagefirmness':.45,'head/head-age-incr':.5,'head/head-round':.2,'mouth/mouth-angles-down':.25},b('cheek/#-cheek-bones-incr',.55),b('cheek/#-cheek-volume-decr',.55),b('eyes/#-eye-bag-incr',.4)),
   cut=dict(open=-1.,heavy=60,off=.012,fold=(.075,.030)),hat=wrapcloth,tone=(.92,.84,.72),haircol=((.42,.40,.37),.9),hair=True,cloth=dict(coat=((.012,.022,.030),(.040,.066,.078)),scarf=((.14,.030,.016),(.30,.080,.040)))),
 tam=dict(face=H.add({M+'caucasian-male-young':.45,M+'african-male-young':.30,M+'asian-male-young':.25,M+'universal-male-young-averagemuscle-minweight':.6,M+'universal-male-young-averagemuscle-averageweight':.4},{'head/head-oval':.35,'nose/nose-hump-incr':.45,'chin/chin-prominent-incr':.25},b('cheek/#-cheek-bones-incr',.7),b('cheek/#-cheek-volume-decr',.9),b('cheek/#-cheek-inner-decr',.5)),
   cut=dict(open=.62,off=.002,fold=(.05,.010)),hat=bare,tone=(.70,.56,.46),haircol=((.030,.018,.011),.08),hair=False,cloth=dict(coat=((.018,.024,.020),(.055,.068,.052)),scarf=((.10,.095,.08),(.24,.22,.18))),
   extra=both_(growth(9000,lambda x,y,z:jaw(x,y,z)+lipz(x,y,z),down,lambda x,y,z:.005+0*x,51,0,r=.00005,name='stub',col=(.025,.015,.010),grey=.08,curl=.4),growth(38000,scalp,lambda R,n:n*.9+np.array([.35,.30,-.25]),lambda x,y,z:.050+.030*(z>.06),52,900,r=.00006,name='curls',col=(.020,.012,.008),grey=.06,curl=1.5))))
def crew(who,side=1,warm=0,seed=3):
    def f(t,s):
        become(who);U=H.U;up=lambda tt:ease(-.2,1.5,tt);ez=C.ez
        A=dict(head=lambda tt:(side*(.34-.16*up(tt))+.012*n1(tt*.6,seed),.06-.15*up(tt)+.010*n1(tt*.5,seed+2),side*.03),lean=lambda tt:.03-.02*up(tt),grip=lambda tt:(None,None,None),gaze=lambda tt:(-side*.10*(1-up(tt))+.003*n1(tt*1.1,8),.05*up(tt)),wind=lambda tt:.6+.25*n1(tt*.8,seed),
            face=lambda tt:H.add({U+'eye-left-closure':.10+.9*max(0,ease(.18,.30,tt)*(1-ease(.34,.56,tt))),U+'eye-right-closure':.10+.9*max(0,ease(.18,.30,tt)*(1-ease(.34,.56,tt)))},H.lr('eyebrows-#-down',.35-.25*up(tt)),H.lr('eye-#-slit',.12),{U+'mouth-compression':.22,U+'mouth-depression':.12}))
        rg_,_,_=C.captain(t,A);WEAR[who](t,rg_)
        area((side*.85,.75,ez+.55),(0,-.04,ez),13,.5,(.46,.68,1.));area((side*.7,-1.25,ez+.45),(0,-.08,ez-.02),11,.8,(.56,.74,1.));area((-side*.75,-.55,ez-.45),(0,-.08,ez-.03),3.6+.25*n1(t*1.3,seed),.10,(1,.50,.17));area((-side*.5,-1.2,ez+.1),(0,-.1,ez),.9,.6,(.5,.62,.95))
        backdrop(s,moon=(-side*2.2,26,ez+1.1),seed=seed,t=t+seed*7);d=(1.04 if who=='ode' else 1.22)-.05*t;h_=.022 if who=='ode' else 0.;camera((side*.10+.02*side*t,-.10-d,ez-.045+h_),(side*.010,-.10,ez-.052+h_),66,2.8,d-.03)
    return f
SHOTS={k:(crew(k,sd,seed=sdd),36) for k,sd,sdd in(('bram',1,3),('sefa',-1,5),('ode',1,8),('tam',-1,11))}
if __name__=='__main__':
    from PIL import Image
    a=sys.argv;I=[]
    for i,q in enumerate(a[1].split()):
        n,t=q.split(':');t0=time.time();w=int(a[2]);s=scene(w,w*16//9,int(a[3]));SHOTS[n][0](float(t),s);b0=time.time()-t0;s.render.filepath=f'/tmp/crew{i}.png';bpy.ops.render.render(write_still=True);print('LOOK',n,t,'build',round(b0,1),'draw',round(time.time()-t0-b0,1),flush=True);os.system(f'python3 finish.py /tmp/crew{i}.png /tmp/crewf{i}.png .3 .25');I.append(Image.open(f'/tmp/crewf{i}.png'))
    W=Image.new('RGB',(sum(x.width for x in I),I[0].height));x=0
    for im in I:W.paste(im,(x,0));x+=im.width
    W.save(a[4])
