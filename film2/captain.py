import os
# Captain Tolley, older and rougher, as a moving character. Everything is rebuilt for each frame from its time, so any machine can draw any frame
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import nell as N;from nell import *;import rig
OLD=H.add({'macrodetails/caucasian-female-young':.50,'macrodetails/caucasian-female-old':.50,'macrodetails/universal-female-young-averagemuscle-averageweight':.50,'macrodetails/universal-female-old-averagemuscle-averageweight':.50},{'head/head-oval':.30,'head/head-age-incr':.28,'chin/chin-prominent-incr':.25,'chin/chin-bones-incr':.15,'chin/chin-width-decr':.18,'nose/nose-hump-incr':.60,'nose/nose-trans-in':.25,'nose/nose-width2-incr':.15,'nose/nose-point-down':.12,'mouth/mouth-upperlip-volume-incr':.22,'mouth/mouth-lowerlip-volume-incr':.35,'mouth/mouth-cupidsbow-incr':.25,'mouth/mouth-scale-horiz-incr':.25,'mouth/mouth-angles-down':.15,'mouth/mouth-laugh-lines-in':.5,'neck/neck-scale-horiz-decr':.1,'eyebrows/eyebrows-trans-down':.12,'forehead/forehead-temple-decr':.3},H.both('cheek/#-cheek-bones-incr',.75),H.both('cheek/#-cheek-volume-decr',.75),H.both('cheek/#-cheek-inner-decr',.4),H.both('eyes/#-eye-scale-incr',.30),H.both('eyes/#-eye-corner2-up',.2),H.both('eyes/#-eye-bag-incr',.40),H.both('eyes/#-eye-eyefold-down',.35),H.both('eyes/#-eye-push2-in',.2),{'eyes/r-eye-height2-decr':.25})
P0=H.toz(H.shape(OLD));EYE=[P0[sorted({c[0]-1 for f in H.G[g] for c in f})].mean(0) for g in('helper-l-eye','helper-r-eye')];ez=EYE[0][2];NZ=ez-.168
R0=rig.Rig(P0);BODY=sorted({c[0]-1 for f in H.G['body'] for c in f});BP=P0[BODY]
fl=lambda x:np.floor(x)
def n1(t,s=0):
    i=math.floor(t);f=t-i;f=f*f*(3-2*f);h=lambda k:(math.sin((k+s*57.3)*127.1)*43758.5453)%1;return (h(i)*(1-f)+h(i+1)*f)*2-1
ease=lambda a,b,t:(lambda k:k*k*k*(k*(k*6-15)+10))(min(1,max(0,(t-a)/(b-a))))
# ---------- materials that stick to a moving body: patterns read the resting shape
def sticky(s):
    a=s.n('Attribute');a.attribute_name='rest';s._o=a.outputs['Vector'];return s
def skin():
    sf=os.environ.get('REEF_SOFT')=='1';K_=lambda soft,film:soft if sf else film
    s=sticky(NT('skin'));lip=s.attr('lip');blush=s.attr('blush');eye=s.attr('eye');m1=s.noise(34,6,.6);m2=s.noise(150,5,.65);sp=s.n('SeparateXYZ');s.l(s.obj(),sp.inputs[0]);x,y,z=sp.outputs
    base=s.mix(s.ramp(m1,.34,.68),K_((.52,.320,.235),(.37,.205,.145)),(.56,.355,.265));base=s.mix(s.math('MULTIPLY',s.ramp(m2,.50,.70),K_(.03,.55)),base,(.33,.115,.070));base=s.mix(s.math('MULTIPLY',blush,K_(.30,.55)),base,(.44,.165,.125));base=s.mix(s.math('MULTIPLY',eye,K_(.25,.75)),base,(.235,.085,.070))
    fr=s.math('MULTIPLY',s.attr('freckle'),K_(.10,1.))
    for scl,sz,amt,th in((190,.34,.62,.45),(360,.32,.5,.5),(95,.22,.5,.72)):
        v=s.vor(scl);cid=s.n('TexVoronoi');cid.inputs['Scale'].default_value=scl;s.l(s.obj(),cid.inputs['Vector']);se=s.n('SeparateColor');s.l(cid.outputs['Color'],se.inputs[0]);base=s.mix(s.math('MULTIPLY',s.math('MULTIPLY',s.math('MULTIPLY',s.ramp(v,sz,sz*.4),s.ramp(se.outputs[0],th,th+.08)),fr),amt),base,(.155,.052,.026))
    # broken veins
    ve=s.n('TexWave');ve.inputs['Scale'].default_value=95;ve.inputs['Distortion'].default_value=26;ve.inputs['Detail'].default_value=7;s.l(s.obj(),ve.inputs['Vector']);base=s.mix(s.math('MULTIPLY',s.math('MULTIPLY',s.ramp(ve.outputs[1],.95,1),blush),K_(.0,.6)),base,(.42,.045,.040))
    base=s.mix(s.math('MULTIPLY',lip,.72),base,s.mix(s.ramp(s.noise(260,4),.35,.7),(.245,.070,.055),(.40,.155,.120)))
    # scars: capsules in the plane of the face, with a raised, puckered edge
    fa=s.ramp(y,-.05,-.075);tot=None;H_=None
    for ax,az,bx,bz,w in(SCARS):
        L2=(bx-ax)**2+(bz-az)**2;t=s.math('ADD',s.math('MULTIPLY',s.math('SUBTRACT',x,ax),(bx-ax)/L2),s.math('MULTIPLY',s.math('SUBTRACT',z,az),(bz-az)/L2),clamp=True);wob=s.math('MULTIPLY',s.math('SUBTRACT',s.noise(120,3),.5),.0060);dx=s.math('ADD',s.math('SUBTRACT',x,s.math('ADD',s.math('MULTIPLY',t,bx-ax),ax)),wob);dz=s.math('SUBTRACT',z,s.math('ADD',s.math('MULTIPLY',t,bz-az),az));d=s.math('SQRT',s.math('ADD',s.math('MULTIPLY',dx,dx),s.math('MULTIPLY',dz,dz)));thin=s.math('MULTIPLY',w,s.math('ADD',.45,s.math('MULTIPLY',s.math('SINE',s.math('MULTIPLY',t,3.14)),.75)));q=s.math('DIVIDE',d,thin);core=s.math('MULTIPLY',s.ramp(q,1.,.35),fa);edge=s.math('MULTIPLY',s.math('MULTIPLY',s.ramp(q,2.6,1.2),s.ramp(q,.6,1.2)),fa)
        base=s.mix(s.math('MULTIPLY',edge,.55),base,(.42,.110,.080));base=s.mix(s.math('MULTIPLY',core,.85),base,(.68,.40,.32));h=s.math('SUBTRACT',s.math('MULTIPLY',edge,.55),core);H_=h if H_ is None else s.math('ADD',H_,h);tot=core if tot is None else s.math('MAXIMUM',tot,core)
    grime=s.math('MULTIPLY',s.ramp(s.noise(20,8,.68),.50,.70),K_(0.,.55));base=s.mix(grime,base,(.095,.048,.030));base=s.mix(s.math('MULTIPLY',s.math('MULTIPLY',s.attr('soot'),K_(.1,1.)),s.ramp(s.noise(60,7,.7),.35,.6)),base,(.050,.030,.022))
    # lines: brow, crow's feet, round the mouth
    fw=s.n('TexWave',bands_direction='Z');fw.inputs['Scale'].default_value=27;fw.inputs['Distortion'].default_value=5.5;fw.inputs['Detail'].default_value=4;fw.inputs['Detail Scale'].default_value=1.1;s.l(s.obj(),fw.inputs['Vector']);ln=s.math('MULTIPLY',s.math('MULTIPLY',s.ramp(fw.outputs[1],.34,.0),s.attr('brow')),s.ramp(s.noise(48,3),.42,.66))
    axx=s.math('ABSOLUTE',x);cx,cz=s.math('SUBTRACT',axx,EYE[0][0]+.010),s.math('SUBTRACT',z,ez-.001);an=s.math('ARCTAN2',cz,cx);cw=s.math('SINE',s.math('ADD',s.math('MULTIPLY',an,19),s.math('MULTIPLY',s.noise(90,3),9)));ln=s.math('ADD',ln,s.math('MULTIPLY',s.ramp(cw,-.35,-1.),s.math('MULTIPLY',s.attr('crow'),.7)))
    vw=s.n('TexWave',bands_direction='X');vw.inputs['Scale'].default_value=70;vw.inputs['Distortion'].default_value=3;vw.inputs['Detail'].default_value=3;s.l(s.obj(),vw.inputs['Vector']);ln=s.math('ADD',ln,s.math('MULTIPLY',s.math('MULTIPLY',s.ramp(vw.outputs[1],.22,0),s.attr('mth')),.28));base=s.mix(s.math('MULTIPLY',ln,.10),base,(.26,.11,.075))
    pore=s.vor(900);big=s.vor(430);fine=s.noise(620,4,.7);cr=s.vor(380,feature='DISTANCE_TO_EDGE');h=s.math('ADD',s.math('MULTIPLY',s.ramp(pore,.05,.5),.7),s.math('MULTIPLY',fine,.8));h=s.math('ADD',h,s.math('MULTIPLY',s.ramp(cr,0,.16),.75));h=s.math('ADD',h,s.math('MULTIPLY',s.ramp(big,.04,.30),.6));b=s.bump(h,.00040,K_(.25,.75));b=s.bump(s.noise(70,6,.6),.0016,K_(.10,.55),b);b=s.bump(s.math('MULTIPLY',ln,-1.),.0009,K_(.45,.7),b);b=s.bump(s.math('MULTIPLY',s.ramp(vw.outputs[1],.3,0),lip),.0011,.9,b);b=s.bump(H_,.0026,1.,b)
    ro=s.math('SUBTRACT',s.math('ADD',.50,s.math('MULTIPLY',s.math('SUBTRACT',m2,.5),.35)),s.math('MULTIPLY',s.attr('oil'),.17));ro=s.math('SUBTRACT',ro,s.math('MULTIPLY',tot,.12))
    s.set(Base_Color=base,Roughness=ro,Subsurface_Weight=.75,Subsurface_Radius=(1.,.32,.15),Subsurface_Scale=.0022,Specular_IOR_Level=.50,Normal=b,Coat_Weight=.10,Coat_Roughness=.24);return s.m
CUT=dict(heavy=26,fold=(.060,.020),collar=True,ends=True,strap=True,buttons=True,open=1.,off=0.);HAIR_='nellhair3.npz';ARMR=.62;PLAIT=True;EXTRA=None
SCARS=[(-.0335,ez+.046,-.0420,ez+.010,.0021),(-.0420,ez-.008,-.0520,ez-.060,.0025),(-.0520,ez-.060,-.0400,ez-.078,.0016)]
def eyemat(blind):
    N.eyemat.__globals__['rng']=rng;m=N.eyemat()
    if blind:
        t=m.node_tree;p=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');src=p.inputs['Base Color'].links[0].from_socket;x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[0].default_value=.80;x.inputs[7].default_value=(.40,.43,.42,1);t.links.new(src,x.inputs[6]);t.links.new(x.outputs[2],p.inputs['Base Color']);p.inputs['Subsurface Weight'].default_value=.5
    return m
def setattr_(me,n,a):x=me.attributes.new(n,'FLOAT','POINT');x.data.foreach_set('value',np.clip(a,0,1).astype('f4'))
def rest(o,p):x=o.data.attributes.new('rest','FLOAT_VECTOR','POINT');x.data.foreach_set('vector',np.asarray(p,'f4').reshape(-1))
back=lambda q:np.stack([q[:,0],q[:,2],-q[:,1]],1)*10      # to the loader's axes
# ---------- hair, worked out once on the resting head, then moved
def resthair():
    c=os.path.join('/tmp',HAIR_)
    if os.path.exists(c):z=np.load(c);return [z[k] for k in z.files]
    rng=np.random.default_rng(8);o=H.part('tmp',H.shape(OLD),['body']);me=o.data;p=P0[np.array(o['ids'])];bm=bmesh.new();bm.from_mesh(me);bvh=BVHTree.FromBMesh(bm);me.calc_loop_triangles();T=np.array([t.vertices[:] for t in me.loop_triangles]);c_=p[T].mean(1);line=np.interp(c_[:,1],[-.145,-.105,-.075,-.045,-.01,.04],[.066,.060,.034,.006,-.020,-.055]);ok=(c_[:,2]-ez>line)&(c_[:,2]>.60)&~((np.abs(c_[:,0])>.079)&(c_[:,2]<ez+.014)&(c_[:,1]<-.005));T=T[ok];A=np.linalg.norm(np.cross(p[T[:,1]]-p[T[:,0]],p[T[:,2]]-p[T[:,0]]),axis=1)
    def roots(n):i=rng.choice(len(T),n,p=A/A.sum());u=rng.random((n,2));m=u.sum(1)>1;u[m]=1-u[m];return p[T[i,0]]+(p[T[i,1]]-p[T[i,0]])*u[:,:1]+(p[T[i,2]]-p[T[i,0]])*u[:,1:]
    K=40;ng=430;R=roots(ng);ctr=np.array([0,-.045,ez+.03]);G=np.zeros((ng,K,3));pos=R.copy();sd=np.where(R[:,0]+rng.normal(0,.008,ng)>.004,1,-1);vel=R-ctr;vel/=np.linalg.norm(vel,axis=1)[:,None];ln=.25+.24*rng.random(ng)**.8;st=ln/K;ph=rng.random((ng,2))*6.28;wf=rng.uniform(22,48,ng);wa=rng.uniform(.25,.75,ng);lay=.002+.016*rng.random(ng)**1.5
    for k in range(K):
        G[:,k]=pos;s_=k*st;f=np.zeros((ng,3));f[:,2]=-1;f[:,0]=sd*np.interp(k,[0,6,14],[1.05,.36,.02])+wa*np.sin(wf*s_+ph[:,0]);f[:,1]=np.interp(k,[0,5,14],[.15,.45,.12])+wa*np.cos(wf*.87*s_+ph[:,1]);f/=np.linalg.norm(f,axis=1)[:,None];vel=vel*.55+f*.45;vel/=np.linalg.norm(vel,axis=1)[:,None];pos=pos+vel*st[:,None]
        for i in range(ng):
            h=bvh.find_nearest(Vector(pos[i]),.05)
            if h[0] is not None:
                n=np.array(h[1]);dd=(pos[i]-np.array(h[0]))@n;w=lay[i]*min(1,k/4)+.0018+.012*(pos[i,2]<NZ+.03)
                if dd<w:pos[i]+=n*(w-dd);vel[i]-=n*min(0,vel[i]@n)
        lim=np.where(np.arange(ng)%13==0,.036,.066);m=(pos[:,1]<-.088)&(np.abs(pos[:,0])<lim)&(pos[:,2]<ez+.055);pos[m,0]+=sd[m]*.005;pos[m,1]+=.0035
    from scipy.spatial import cKDTree;NH=46000;R2=roots(NH);d,i=cKDTree(R).query(R2,1);B=G[i];off=R2-R[i];u=np.linspace(0,1,K)[None,:,None]
    # matted: strands gather into ropes, with loose ones flying
    loose=rng.random(NH)<.16;tight=rng.uniform(.10,.30,NH)[:,None,None];cl=1-(1-tight)*np.clip(u*2.3,0,1)**.8;cl=np.where(loose[:,None,None],1-.35*u,cl);pa=rng.normal(0,1,(NH,3,3));C=B+off[:,None]*cl;amp=np.where(loose,3.2,.75)[:,None,None];tw=u*ln[i][:,None,None]*95+pa[:,:1,:1];C=C+(np.sin(u*7+pa[:,:1]*3)*pa[:,1:2]*.0017+np.sin(u*23+pa[:,1:2]*3)*pa[:,2:]*.0008+np.concatenate([np.cos(tw),np.sin(tw),0*tw],2)*.0011)*np.clip(u*4,0,1)*amp
    keep=np.where(rng.random(NH)<.45,1.,rng.uniform(.35,1,NH));uu=np.linspace(0,1,K);ix=keep[:,None]*(K-1)*uu[None];lo=np.floor(ix).astype(int);hi=np.minimum(lo+1,K-1);fr=(ix-lo)[...,None];C=np.take_along_axis(C,lo[...,None],1)*(1-fr)+np.take_along_axis(C,hi[...,None],1)*fr
    # two thin plaits with brass beads, hanging in front of her left shoulder and behind the right ear
    br=[];bd=[]
    for (x0,y0,z0),l,s in(((.071,-.088,ez+.040),.27,1),((-.079,-.070,ez+.030),.235,2)):
        t=np.linspace(0,1,K);g=np.stack([x0+np.sign(x0)*(.014*np.sin(t*2.2)+.006*np.sin(t*7+s)),y0-.022*np.sin(t*2.6)-.004*np.sin(t*9),z0-l*t],1);g[:,1]-=.030*np.clip((NZ+.05-g[:,2])/.08,0,1)
        for j in range(3):
            a=t*l*210+j*2.094;c0=g+np.stack([np.cos(a)*.0042,np.sin(2*a)*.0026,0*a],1)*(1-.35*t)[:,None];q=rng.normal(0,1,(420,2));q/=np.maximum(1,np.linalg.norm(q,axis=1))[:,None];br.append(c0[None]+np.concatenate([q*.0024,0*q[:,:1]],1)[:,None]*(1-.3*t)[None,:,None])
        bd.append(g[int(K*.86)]);bd.append(g[int(K*.62)])
    br=np.concatenate(br);b3=np.concatenate([np.array(bd),np.zeros((len(bd),0))],1);C=C.astype('f4');br=br.astype('f4');np.savez(c,a=C,b=br,c=b3);bpy.data.objects.remove(o);z=np.load(c);return [z[k] for k in z.files]
def rotated(C,root_t,HF,t,wind,lag=.16,soft=.55):
    # each point follows where the head was a moment ago, then the wind has it
    K=C.shape[1];out=np.empty_like(C)
    for k in range(K):
        s_=k/(K-1);f=min(1,s_*1.15);R,T=HF(t-lag*f*f);R2,T2=HF(t);fall=soft*f*f;y=C[:,k]@R.T+T;y0=C[:,k]-C[:,0]+(C[:,0]@R2.T+T2);y=y*(1-fall)+y0*fall;ph=C[:,0]@np.array([14.,11,9]);a=f*f;sw=np.stack([np.sin(t*1.5+ph-s_*1.7)*.42+np.sin(t*2.5+ph*1.3-s_*2.4)*.13+wind*1.15+.40*n1(t*.5,3)*wind,np.cos(t*1.3+ph-s_*1.6)*.26+.25*wind,np.sin(t*1.9+ph-s_*2)*.12+.30*wind],1)*.030*a;out[:,k]=y+sw
    return out
def hairmat2(name,col,grey):
    m=N.hairmat(name,col,.36,.42);t=m.node_tree;r=next(n for n in t.nodes if n.type=='VALTORGB');e=r.color_ramp.elements
    if grey:
        r.color_ramp.interpolation='LINEAR';e[1].position=1-grey;x=e.new(min(1,1-grey+.02));x.color=(.30,.24,.19,1);x=e.new(1.);x.color=(.52,.48,.43,1)
    return m
# ---------- the whole captain at time t.  A: shapes, head, gaze, blink, hand
def captain(t,A):
    r=rig.Rig(P0);HFc={}
    def HF(tt):
        if A.get('still'):return r.G['head']
        k=round(tt,4)
        if k not in HFc:
            q=rig.Rig.__new__(rig.Rig);q.__dict__.update(R0.__dict__);q.L={};spine(q,tt,A);q.solve();HFc[k]=q.G['head']
        return HFc[k]
    def spine(q,tt,A):
        br=math.sin(tt*1.55)*.008;y,p,ro=A['head'](tt);q.turn('spine03',rig.rot((1,0,0),br+A['lean'](tt)));q.turn('neck02',rig.rot((0,0,1),y*.4)@rig.rot((1,0,0),p*.4));q.turn('head',rig.rot((0,0,1),y*.6)@rig.rot((1,0,0),p*.6)@rig.rot((0,1,0),ro))
    spine(r,t,A)
    for sd in 'LR':r.turn('clavicle.'+sd,rig.rot((0,1,0),(.04+.014*math.sin(t*1.55))*(1 if sd=='L' else -1)))
    r.turn('upperarm01.L',rig.rot((0,1,0),.62));grip,fwd,palm=A['grip'](t)
    if grip is not None:r.arm('R',grip,A.get('pole',(-.42,-.02,.10)));r.hand('R',fwd,palm,A.get('curl',(1.05,1.45,.95)),A.get('thumb',1.))
    else:r.turn('upperarm01.R',rig.rot((0,1,0),-ARMR))
    if 'body' in A:A['body'](r,t)
    r.solve();ex=H.add(OLD,A['face'](t));Pn=H.toz(H.shape(ex));Q=r.skin(Pn);hR,hT=r.G['head'];Hm=Matrix([[*map(float,hR[i]),float(hT[i])] for i in range(3)]+[[0,0,0,1]])
    v=back(Q);b=H.part('nell',v,['body'],2);ids=np.array(b['ids']);p=P0[ids];me=b.data;rest(b,p)
    g=lambda c,r_:np.exp(-((p-np.array(c))**2/np.array(r_)**2).sum(1));q=p.copy();q[:,0]=np.abs(q[:,0]);gs=lambda c,r_:np.exp(-((q-np.array(c))**2/np.array(r_)**2).sum(1));face=p[:,2]>ez-.13;fy=p[face][:,1].min()
    lip=N.weight(['mouth/mouth-upperlip-volume-incr','mouth/mouth-lowerlip-volume-incr'],ids);ex_=EYE[0]
    for n,a in dict(lip=(lip-.16)*2.6,blush=gs((.042,-.115,ez-.032),(.024,.03,.020))*.95+g((0,fy,ez-.038),(.014,.02,.014))*.55+gs((.085,-.04,ez-.02),(.014,.02,.03))*.8+g((0,-.10,ez-.19),(.05,.05,.04))*.5,eye=gs((.030,-.125,ez-.006),(.021,.03,.016)),freckle=gs((.030,-.12,ez-.026),(.046,.06,.034))*1.2+g((0,fy,ez-.02),(.03,.04,.024))+g((0,-.12,ez+.045),(.06,.06,.03))*.9+g((0,-.08,ez-.19),(.10,.08,.06))*.8,oil=g((0,-.13,ez+.03),(.035,.05,.03))+g((0,fy,ez-.02),(.012,.03,.03))+gs((.045,-.11,ez-.018),(.018,.03,.012)),brow=g((0,-.13,ez+.044),(.050,.05,.019))*1.2,crow=gs((ex_[0]+.026,-.105,ez-.003),(.013,.03,.020))*1.3,mth=g((0,-.13,ez-.060),(.022,.03,.007))*1.1,soot=g((.045,-.10,ez-.06),(.03,.04,.025))*.7+g((-.03,-.13,ez+.05),(.03,.03,.014))*.55).items():setattr_(me,n,a)
    me.materials.append(skin())
    bm=bmesh.new();bm.from_mesh(me);bvh=BVHTree.FromBMesh(bm);rb=H.part('r0',H.shape(OLD),['body']);b0=bmesh.new();b0.from_mesh(rb.data);bv0=BVHTree.FromBMesh(b0);bpy.data.objects.remove(rb)
    # eyes: right one (screen left) is the blind one
    gx,gz=A['gaze'](t)
    for c,bl in zip(EYE,(0,1)):
        n,k=48,64;R=.0146;al=np.linspace(0,math.pi,n)[:,None];an=np.linspace(0,2*math.pi,k,endpoint=False)[None];rr=R*(1+.055*np.exp(-(al/.36)**4));X=np.stack([rr*np.sin(al)*np.cos(an),-rr*np.cos(al)*np.ones_like(an),rr*np.sin(al)*np.sin(an)],-1);o=grid('eye',X,eyemat(bl),True);a=o.data.attributes.new('ang','FLOAT','POINT');a.data.foreach_set('value',np.broadcast_to(al,(n,k)).reshape(-1).astype('f4'));o.matrix_world=Hm@Matrix.Translation(Vector(c))@(Matrix.Rotation(gx+(.03 if c[0]>0 else -.03)*-1,4,'Z')@Matrix.Rotation(gz,4,'X'))
    for g_,col,ro in((['helper-upper-teeth','helper-lower-teeth'],(.38,.29,.17),.3),(['helper-tongue'],(.30,.07,.06),.3)):o=H.part('m',v,g_,1);s=NT('m');s.set(Base_Color=col,Roughness=ro);o.data.materials.append(s.m)
    rg=np.random.default_rng(21);L=[]
    for side,c in(('l',EYE[0]),('r',EYE[1])):
        cw=hR@c+hT
        for w,(n,ln) in enumerate(((170,.0072),(70,.0040))):
            i=np.array(sorted({c2[0]-1 for f in H.G[f'helper-{side}-eyelashes-{w+1}'] for c2 in f}));d0=np.linalg.norm(P0[i]-c,axis=1);i=i[d0<np.percentile(d0,45)];i=i[np.argsort(P0[i][:,0])];root=Q[i];up=1 if P0[i][:,2].mean()>ez else -1;u=np.sort(rg.random(n));e1,e2,e3=rg.normal(0,.13,n),rg.random(n),0;pts=np.stack([np.interp(u,np.linspace(0,1,len(root)),root[:,j]) for j in range(3)],1);out=pts-cw;out/=np.linalg.norm(out,axis=1)[:,None];out[:,0]+=np.sign(c[0])*(.25+.5*(u-.5)*(1 if c[0]>0 else -1))+e1;l=(ln if up>0 else ln*.6)*(.55+.65*e2);s_=np.linspace(0,1,7)[None,:,None];L.append(pts[:,None]+out[:,None]*l[:,None,None]*s_+np.array([0,0,up])[None,None]*l[:,None,None]*(s_**2.2)*.5)
    strands('lashes',np.concatenate(L),.000055,.000012,N.hairmat('lash',(.045,.020,.011)))
    # brows: rooted on the resting face, carried by the nearest skin
    import mathutils;fa_=[(pl.index,[*pl.vertices]) for pl in me.polygons];C=[]
    for sd in(-1,1):
        for _ in range(470):
            e=rg.random(5);en=rg.normal(0,1,3);tt=e[0]**.85;x=.0085+.0455*tt;z=ez+.0125+.0070*math.sin(min(1,tt*1.3)*math.pi*.52)-.0105*max(0,tt-.60)/.40+en[0]*.0027*(1-.45*tt)
            if sd<0 and abs(x-.0385+.10*(z-ez-.012))<.0032:continue
            h=bv0.ray_cast(Vector((sd*x,-.3,z)),Vector((0,1,0)))
            if h[0] is None:continue
            vi=fa_[h[2]][1];wg=np.array(mathutils.interpolate.poly_3d_calc([Vector(p[j]) for j in vi],h[0]));base=wg@np.array([Q[ids[j]] for j in vi]);d=np.array([sd*(.40+.8*tt)+en[1]*.22,-.30,.75*(1-tt)**1.3-.30*tt+en[2]*.22]);d/=np.linalg.norm(d);n=np.array(h[1]);l=.0078*(.5+.8*e[1])*(1-.2*tt);s_=np.linspace(0,1,6)[:,None];C.append(base+(d*l*s_+n*(.0016*np.sin(s_*2.4))+np.array([sd*.0008,0,-.0015])*s_**2)@hR.T)
    strands('brows',np.array(C),.000062,.000014,hairmat2('brow',(.060,.016,.007),.22))
    hc,bc,beads=resthair() if HAIR_ else (None,None,[]);red=hairmat2('red',(.150,.026,.008),.17);HAIR_ and strands('hair',rotated(hc,0,HF,t,A['wind'](t)),.000064,.00002,red);PLAIT and strands('plait',rotated(bc,0,HF,t,A['wind'](t)*.3,.20,.35),.00007,.00003,red);EXTRA and EXTRA(t,A,HF,hR,hT,rotated);bm_=metal('bead',(.70,.45,.16),.34)
    for j,c in enumerate(beads if PLAIT else []):
        q_=rotated(bc[:1]*0+c[None,None]+np.zeros((1,bc.shape[1],3)),0,HF,t,A['wind'](t)*.3,.20,.35)[0,34 if j%2==0 else 25];th=np.linspace(0,2*np.pi,24,endpoint=False);X=np.array([[(rr*math.cos(a),rr*math.sin(a),zz) for a in th] for rr,zz in((.0048,-.0055),(.0068,-.0045),(.0074,0),(.0068,.0045),(.0048,.0055))]);o=grid('bead',X,bm_,True,1);o.location=q_
    ht=hat2(ez);ht.matrix_world=Hm@Matrix.Translation(Vector((0,-.046,ez+.050)))@(mathutils.Euler((-.07,.07,.09)).to_matrix().to_4x4())
    dress(r,Q,Hm);return r,Q,Hm
def hat2(ez):
    root=N.hat(ez)
    for o in root.children:
        if o.name.startswith('hat') and o.type=='MESH':
            # years of weather: nicks in the brim, a slump on one side
            me=o.data;n=len(me.vertices);c=np.zeros(n*3,'f4');me.vertices.foreach_get('co',c);c=c.reshape(-1,3);k=192;rw=n//k;c=c.reshape(rw,k,3);th=np.linspace(0,2*np.pi,k,endpoint=False)
            for a0,w,d in((.95,.045,.020),(2.5,.030,.013),(5.35,.060,.024),(4.1,.028,.010)):
                f=np.exp(-((th-a0)/w)**2)[None,:,None];rr=np.linspace(0,1,rw)[:,None,None]**5;c[:,:,:2]*=1-(f*rr*d/.18)[:,:,:1]
            c[:,:,2]-=.016*np.clip(np.linspace(-.9,1,rw),0,1)[:,None]**2*np.exp(-((th-1.9)/.8)**2)[None];c[:,:,2]+=.004*np.sin(th*7+np.linspace(0,5,rw)[:,None]);me.vertices.foreach_set('co',c.reshape(-1));rim=c[-1]
    for o in root.children:
        if o.name.startswith('rim'):
            for p_,q in zip(o.data.splines[0].points,rim):p_.co=(*map(float,q),1)
    return root
def leather():
    s=sticky(NT('glove'));n=s.noise(60,7,.65);c=s.mix(s.ramp(n,.35,.7),(.030,.014,.008),(.105,.052,.026));cr=s.vor(260,feature='DISTANCE_TO_EDGE');h=s.math('ADD',s.ramp(cr,0,.14),s.math('MULTIPLY',s.noise(300,5,.7),.7));s.set(Base_Color=c,Roughness=s.math('ADD',.42,s.math('MULTIPLY',n,.25)),Normal=s.bump(h,.0012,.8));return s.m
def clothm(name,a,b,weave=1300,sheen=.3,salt=.5):
    sf=os.environ.get('REEF_SOFT')=='1';salt=.03 if sf else salt;s=sticky(NT(name));n=s.noise(24,8,.65);c=s.mix(s.ramp(n,.32,.72),tuple(p*.25+q*.75 for p,q in zip(a,b)) if sf else a,b);w1=s.n('TexWave',bands_direction='X');w2=s.n('TexWave',bands_direction='Z')
    for w in(w1,w2):w.inputs['Scale'].default_value=weave/6.28;w.inputs['Distortion'].default_value=1.5;s.l(s.obj(),w.inputs['Vector'])
    h=s.math('MAXIMUM',w1.outputs[1],w2.outputs[1]);c=s.mix(s.math('MULTIPLY',h,.25),c,tuple(x*1.5 for x in b));c=s.mix(s.math('MULTIPLY',s.ramp(s.noise(11,9,.72),.52,.72),.07 if sf else .7),c,tuple(x*.3 for x in a));c=s.mix(s.math('MULTIPLY',s.ramp(s.noise(17,10,.75),.60,.72),salt),c,(.21,.19,.165));bb=s.bump(n,.0035 if sf else .008,.45);bb=s.bump(s.math('ADD',h,s.math('MULTIPLY',s.noise(1200,3,.8),.9)),.0008,.7,bb);s.set(Base_Color=c,Roughness=.88,Sheen_Weight=sheen,Sheen_Roughness=.35,Normal=bb);return s.m
def dress(r,Q,Hm):
    wool=clothm('coat',(.026,.011,.031),(.072,.030,.074));linen=clothm('shirt',(.20,.155,.10),(.40,.33,.235),1900,.1,.2);must=clothm('scarf',(.17,.070,.012),(.36,.17,.034),1600,.3,.35);br=braid();v=back(Q);J=rig.ORDER;hand=np.zeros(len(P0));
    for b in J:
        if b.startswith(('wrist.R','finger','metacarpal')) and b.endswith('.R'):hand+=rig.WT[:,J.index(b)]
    handL=np.zeros(len(P0))
    for b in J:
        if b.startswith(('wrist.L','finger','metacarpal')) and b.endswith('.L'):handL+=rig.WT[:,J.index(b)]
    lowR=rig.WT[:,J.index('lowerarm01.R')]+rig.WT[:,J.index('lowerarm02.R')]
    def shell(name,off,keep,m,sub,fold=None,seed=0,thick=0,heavy=0):
        o=H.part(name,v,['body']);ids=np.array(o['ids']);rest(o,P0[ids]);bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();k=keep(ids,P0[ids])
        if heavy: # thick cloth hangs over the body, it doesn't cling to it
            tv=[w for w in bm.verts if abs(P0[ids[w.index]][0])<.175 and P0[ids[w.index]][2]<NZ+.03]
            for _ in range(heavy):bmesh.ops.smooth_vert(bm,verts=tv,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        bm.normal_update()
        for w in bm.verts:w.co=w.co+w.normal*(off(ids[w.index],P0[ids[w.index]]) if callable(off) else off)
        bmesh.ops.delete(bm,geom=[w for w in bm.verts if not k[w.index]],context='VERTS');bm.to_mesh(o.data);bm.free();o.data.materials.append(m);x=o.modifiers.new('s','SUBSURF');x.levels=0;x.render_levels=sub
        if fold:
            tx=bpy.data.textures.new('f','CLOUDS');tx.noise_scale=fold[0];tx.noise_depth=3;d=o.modifiers.new('d','DISPLACE');d.texture=tx;d.strength=fold[1];d.mid_level=.45;d.texture_coords='UV'
        if thick:x=o.modifiers.new('t','SOLIDIFY');x.thickness=thick
        return o
    ax=lambda p:np.abs(p[:,0])
    shell('coat',lambda i,p:CUT['off']+.016+.010*max(0,1-abs(p[2]-.30)/.12)*(abs(p[0])>.2)+.004+.022*max(0,1-abs(abs(p[0])-.05)/.13)*(p[1]<0)*min(1,max(0,NZ+.01-p[2])/.05),lambda i,p:(p[:,2]<NZ+.018)&(p[:,2]>.02)&~((ax(p)<(.040+.012*np.maximum(0,NZ-.01-p[:,2]))*CUT['open'])&(p[:,1]<-.03))&(hand[i]<.25)&(handL[i]<.25),wool,3,CUT['fold'],thick=.005,heavy=CUT['heavy'])
    shell('shirt',.006,lambda i,p:(p[:,2]<NZ+.004)&(p[:,2]>.10)&(ax(p)<.16),linen,2,(.05,.012))
    shell('glove',.0024,lambda i,p:(hand[i]>.02)|((lowR[i]>.3)&(p[:,0]<-.36)),leather(),2,(.02,.003))
    # the turned-back cuff, round the forearm
    W_,E_=r.at('wrist.R',r.h['wrist.R']),r.at('lowerarm01.R',r.h['lowerarm01.R']);d=(E_-W_);d/=np.linalg.norm(d);e1=np.cross(d,[0,0,1.]);e1/=np.linalg.norm(e1);e2=np.cross(d,e1);th=np.linspace(0,2*np.pi,72,endpoint=False);rows=[]
    for s_,rr in((.030,.034),(.028,.048),(.034,.054),(.060,.057),(.090,.062),(.094,.064),(.092,.050)):rows.append(W_+d*s_+(np.cos(th)[:,None]*e1+np.sin(th)[:,None]*e2)*(rr*(1+.06*np.sin(th*3+s_*30)+.03*np.sin(th*7))[:,None]))
    X=np.array(rows);o=grid('cuff',X,wool,True,2,.004);rest(o,X.reshape(-1,3)-W_);tube('cb',X[2],.0024,br,True);tube('cb',X[5],.0024,br,True)
    # collar, scarf and lapels ride on the chest
    cR,cT=r.G['spine01'];nR,nT=r.G['neck01'];mv=lambda X:(X.reshape(-1,3)@nR.T+nT).reshape(X.shape)
    th=np.linspace(.50,2*np.pi-.50,90);rows=[]
    for t in np.linspace(0,1,12):
        q=1+.16*t+.34*t**3;op=np.exp(-((np.abs(th-np.pi)-2.64)/.35)**2);h=.084*t-.040*max(0,t-.62)/.38;rows.append(np.stack([np.sin(th)*(.085*q+.022*op*t),-.018-np.cos(th)*(.090*q)-.010*op*t,NZ-.012+h+.011*(1+np.cos(th-np.pi))+.005*np.sin(th*6)*t+.003*np.sin(th*17)*t-.024*op],-1))
    X=np.array(rows);o=grid('collar',mv(X),wool,False,2,.006);rest(o,X.reshape(-1,3));tube('cbraid',mv(np.concatenate([X[:,0],X[-1,1:-1],X[::-1,-1]])),.0026,br);n0=len(bpy.data.objects)
    for nm,args in(('s1',(NZ+.030,-.030,.062,.066,.054,1,must,1,7,.01,.016)),('s2',(NZ+.002,-.032,.071,.078,.054,1,must,3,7,.01,.026))):o=N.wrap(nm,*args);X=np.zeros(len(o.data.vertices)*3,'f4');o.data.vertices.foreach_get('co',X);X=X.reshape(-1,3);rest(o,X);o.data.vertices.foreach_set('co',mv(X).astype('f4').reshape(-1))
    for a,bx,l in((1,.026,.155),(-1,-.022,.120)):
        ss,tt=np.meshgrid(np.linspace(0,1,40),np.linspace(0,1,30));wd=.020+.046*np.clip(tt*1.9,0,1)**.8;X=np.stack([bx+a*.012*tt+(ss-.5)*wd+.004*np.sin(tt*6+a),-.121-.018*np.sin(tt*2.2)+(.0048*np.sin(ss*8.5+tt*2.5+a)+.0022*np.sin(ss*19-tt*3))*(1.25-.5*tt),NZ-.004-l*tt+(.0035*np.sin(ss*23+a)+.003*np.sin(ss*57))*(tt>.97)],-1);o=grid('end',mv(X),must,False,1,.0016);rest(o,X.reshape(-1,3))
    # a strap across the chest, with a buckle
    o=H.part('rb',H.shape(OLD),['body']);bm=bmesh.new();bm.from_mesh(o.data);bt=BVHTree.FromBMesh(bm);bpy.data.objects.remove(o);sR,sT=r.G['spine02'];A_,B_=np.array([.105,NZ-.010]),np.array([-.135,.17]);d=(B_-A_)/np.linalg.norm(B_-A_);nn=np.array([-d[1],d[0]]);rows=[];yy=[]
    for t in np.linspace(0,1,46):
        row=[]
        for w in np.linspace(-1,1,7):
            c=A_+(B_-A_)*t+nn*w*.0215;h=bt.ray_cast(Vector((c[0],-.6,c[1])),Vector((0,1,0)));row.append((c[0],(h[0].y if h[0] else -.02)-.034,c[1]))
        rows.append(row)
    X=np.array(rows);from scipy.ndimage import gaussian_filter;X[:,:,1]=gaussian_filter(X[:,:,1],(3,1.5))-.004;ms=lambda X:(X.reshape(-1,3)@sR.T+sT).reshape(X.shape);o=grid('strap',ms(X),leather(),False,2,.005);rest(o,X.reshape(-1,3));bk=metal('buckle',(.62,.42,.17),.36);c=X[17,3]+[0,-.006,0];dd=np.array([d[0],0,d[1]]);n3=np.array([nn[0],0,nn[1]])
    tube('bk',ms(np.array([c+dd*a*.024+n3*b*.030 for a,b in((-1,-1),(-1,1),(1,1),(1,-1))])),.0034,bk,True);tube('bk2',ms(np.array([c-dd*.024,c+dd*.027+[0,-.003,0]])),.0024,bk)
    for z_ in(NZ-.055,NZ-.095,NZ-.135,NZ-.175):
        x_=.064+.012*max(0,NZ-.01-z_);h=bt.ray_cast(Vector((x_,-.6,z_)),Vector((0,1,0)));q_=ms(np.array([[x_+.012,h[0].y-.043,z_]]))[0];bpy.ops.mesh.primitive_uv_sphere_add(radius=.0088,location=q_,segments=24,ring_count=12);k=bpy.context.object;k.scale=(1,.5,1);k.data.materials.append(bk);bpy.ops.object.shade_smooth()
    u,w_=np.meshgrid(np.linspace(0,np.pi,24),np.linspace(0,2*np.pi,40,endpoint=False),indexing='ij');q=1+.10*np.sin(w_*3+u*4)+.06*np.sin(w_*7-u*3);X=np.stack([.002+.022*np.sin(u)*np.cos(w_)*q,-.117+.014*np.cos(u)*q,NZ+.002+.017*np.sin(u)*np.sin(w_)*q],-1);o=grid('knot',mv(X),must,True,2);rest(o,X.reshape(-1,3))
def sway(t,g):
    # the lantern hangs from the hand and swings a little behind it
    a=np.array([0.,0.]);v=a*0;dt=1/48;x0=g(max(0,t-2.5))
    n=int(min(t,2.5)/dt);p=[g(t-(n-i)*dt) for i in range(n+1)]
    for i in range(1,n):ac=(p[i+1]-2*p[i]+p[i-1])[:2]/dt**2;v=v+(-a*62-v*2.6-ac*5.5)*dt;a=a+v*dt
    return a
