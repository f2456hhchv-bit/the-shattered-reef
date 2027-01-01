# the other captains. become() turns the one worked-out character into somebody else
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import captain as C,nell as N,human as H,rig;from nell import *;from shots import backdrop
from captain import n1,ease
M='macrodetails/';b=H.both
NELLG={k:getattr(C,k) for k in('OLD','P0','EYE','ez','NZ','R0','BODY','BP','SCARS','HAIR_','PLAIT','EXTRA','hat2','skin','eyemat','hairmat2','clothm')}
def become(who):
    C.__dict__.update(NELLG)
    if who=='nell':return
    w=CREW[who];C.OLD=w['face'];C.P0=H.toz(H.shape(C.OLD));C.EYE=[C.P0[sorted({c[0]-1 for f in H.G[g] for c in f})].mean(0) for g in('helper-l-eye','helper-r-eye')];C.ez=C.EYE[0][2];C.NZ=C.ez-.168;C.R0=rig.Rig(C.P0);C.BP=C.P0[C.BODY];C.SCARS=w.get('scars',lambda ez:[(.3,ez,.31,ez,.0005)])(C.ez);C.HAIR_=w.get('hair') and f"hair_{who}.npz";C.PLAIT=False
    C.eyemat=lambda bl:NELLG['eyemat'](False);hc=w.get('haircol',((.1,.06,.03),.2));C.hairmat2=lambda n,col,g:NELLG['hairmat2'](n,hc[0],hc[1]) if n!='brow' else NELLG['hairmat2'](n,w.get('browcol',hc[0]),hc[1]*.6)
    cl=w.get('cloth',{});C.clothm=lambda n,a,b_,*k:NELLG['clothm'](n,*cl.get(n,(a,b_)),*k);C.hat2=w['hat'];C.EXTRA=w.get('extra')
    def skin():
        m=NELLG['skin']();t=m.node_tree;p=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');src=p.inputs['Base Color'].links[0].from_socket;x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[7].default_value=(*w.get('tone',(1,1,1)),1);t.links.new(src,x.inputs[6]);t.links.new(x.outputs[2],p.inputs['Base Color']);return m
    C.skin=skin
# ---------- beards and short hair: rooted on the resting face, carried by the head
def growth(n,where,flow,ln,seed,clump=0,r=.00006,name='beard',col=None,grey=.5,curl=.0):
    key=f'/tmp/gr_{name}_{seed}.npz'
    def go(t,A,HF,hR,hT,rotated):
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
    for sd in(-1,1):
        e=C.P0[C.BODY];k=e[(e[:,0]*sd>.060)&(np.abs(e[:,2]-C.ez+.030)<.014)];c=k[np.argmax(k[:,0]*sd)];c=c+np.array([sd*.001,-.002,-.004]);a=np.linspace(0,2*np.pi,40,endpoint=False);X=np.stack([c[0]+sd*.003+0*a,c[1]+.013*np.sin(a),c[2]-.013+.013*np.cos(a)],1);tube('ring',X@hR.T+hT,.0013,gm,True)
CREW=dict(
 bram=dict(face=H.add({M+'caucasian-male-old':.85,M+'caucasian-male-young':.15,M+'universal-male-old-averagemuscle-maxweight':.35,M+'universal-male-old-averagemuscle-averageweight':.65},{'head/head-square':.35,'nose/nose-scale-horiz-incr':.45,'nose/nose-volume-incr':.45,'forehead/forehead-scale-vert-decr':.2},b('eyes/#-eye-bag-incr',.55),b('eyes/#-eye-eyefold-down',.5),b('cheek/#-cheek-volume-incr',.2)),
   hat=knit,tone=(1.02,.86,.82),haircol=((.20,.15,.11),.75),hair=False,cloth=dict(coat=((.016,.022,.028),(.050,.062,.070)),scarf=((.05,.055,.05),(.14,.15,.13))),
   extra=both_(growth(30000,jaw,down,lambda x,y,z:.050+.085*np.clip(1-np.abs(x)/.07,0,1),31,520,name='beard',col=(.26,.20,.15),grey=.8,curl=.55),growth(4200,lipz,tash,lambda x,y,z:.026+0*x,32,120,name='tash',col=(.26,.18,.12),grey=.75,curl=.25))),
 sefa=dict(face=H.add({M+'african-female-young':.55,M+'african-female-old':.45,M+'universal-female-young-maxmuscle-averageweight':.55,M+'universal-female-old-averagemuscle-averageweight':.45},{'head/head-oval':.3,'chin/chin-prominent-incr':.15},b('cheek/#-cheek-bones-incr',.7),b('cheek/#-cheek-volume-decr',.35),b('eyes/#-eye-scale-incr',.2)),
   hat=bare,tone=(.36,.255,.205),haircol=((.020,.014,.011),.12),browcol=(.012,.008,.006),hair=False,cloth=dict(coat=((.060,.018,.012),(.17,.050,.028)),scarf=((.16,.13,.08),(.36,.30,.19))),scars=lambda ez:[(.030,ez-.022,.052,ez-.058,.0018),(.3,ez,.31,ez,.0005)],
   extra=both_(growth(26000,scalp,lambda R,n:n*1.+np.array([0,.25,.1]),lambda x,y,z:.0055+0*x,41,0,r=.00007,name='crop',col=(.020,.014,.011),grey=.14,curl=1.6),rings)),
 ode=dict(face=H.add({M+'asian-female-old':1.,M+'universal-female-old-minmuscle-minweight':.55,M+'universal-female-old-averagemuscle-averageweight':.45},{'head/head-age-incr':.5,'head/head-round':.2,'mouth/mouth-angles-down':.25},b('cheek/#-cheek-bones-incr',.55),b('cheek/#-cheek-volume-decr',.55),b('eyes/#-eye-bag-incr',.4)),
   hat=wrapcloth,tone=(.92,.84,.72),haircol=((.42,.40,.37),.9),hair=True,cloth=dict(coat=((.012,.022,.030),(.040,.066,.078)),scarf=((.14,.030,.016),(.30,.080,.040)))),
 tam=dict(face=H.add({M+'caucasian-male-young':.45,M+'african-male-young':.30,M+'asian-male-young':.25,M+'universal-male-young-averagemuscle-minweight':.6,M+'universal-male-young-averagemuscle-averageweight':.4},{'head/head-oval':.35,'nose/nose-hump-incr':.45,'chin/chin-prominent-incr':.25},b('cheek/#-cheek-bones-incr',.7),b('cheek/#-cheek-volume-decr',.9),b('cheek/#-cheek-inner-decr',.5)),
   hat=bare,tone=(.70,.56,.46),haircol=((.030,.018,.011),.08),hair=False,cloth=dict(coat=((.018,.024,.020),(.055,.068,.052)),scarf=((.10,.095,.08),(.24,.22,.18))),
   extra=both_(growth(9000,lambda x,y,z:jaw(x,y,z)+lipz(x,y,z),down,lambda x,y,z:.005+0*x,51,0,r=.00005,name='stub',col=(.025,.015,.010),grey=.08,curl=.4),growth(38000,scalp,lambda R,n:n*.9+np.array([.35,.30,-.25]),lambda x,y,z:.050+.030*(z>.06),52,900,r=.00006,name='curls',col=(.020,.012,.008),grey=.06,curl=1.5))))
def crew(who,side=1,warm=0,seed=3):
    def f(t,s):
        become(who);U=H.U;up=lambda tt:ease(-.2,1.5,tt);ez=C.ez
        A=dict(head=lambda tt:(side*(.34-.16*up(tt))+.012*n1(tt*.6,seed),.06-.15*up(tt)+.010*n1(tt*.5,seed+2),side*.03),lean=lambda tt:.03-.02*up(tt),grip=lambda tt:(None,None,None),gaze=lambda tt:(-side*.10*(1-up(tt))+.003*n1(tt*1.1,8),.05*up(tt)),wind=lambda tt:.6+.25*n1(tt*.8,seed),
            face=lambda tt:H.add({U+'eye-left-closure':.10+.9*max(0,ease(.18,.30,tt)*(1-ease(.34,.56,tt))),U+'eye-right-closure':.10+.9*max(0,ease(.18,.30,tt)*(1-ease(.34,.56,tt)))},H.lr('eyebrows-#-down',.35-.25*up(tt)),H.lr('eye-#-slit',.12),{U+'mouth-compression':.22,U+'mouth-depression':.12}))
        C.captain(t,A)
        area((side*.85,.75,ez+.55),(0,-.04,ez),13,.5,(.46,.68,1.));area((side*.7,-1.25,ez+.45),(0,-.08,ez-.02),11,.8,(.56,.74,1.));area((-side*.75,-.55,ez-.45),(0,-.08,ez-.03),3.6+.25*n1(t*1.3,seed),.10,(1,.50,.17));area((-side*.5,-1.2,ez+.1),(0,-.1,ez),.9,.6,(.5,.62,.95))
        backdrop(s,moon=(-side*2.2,26,ez+1.1),seed=seed,t=t+seed*7);d=1.22-.05*t;camera((side*.10+.02*side*t,-.10-d,ez-.045),(side*.010,-.10,ez-.052),66,2.8,d-.03)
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
