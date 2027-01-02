# the opening film, in the glossy look. the same nineteen shots, to the same sound.  python3 gfilm.py "water:3 deep:2" WIDTH SPP
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from gfilmkit import *;from gfilmfolk import *
SH={}
def shot(n,keys):
    def d(f):SH[f.__name__.rstrip('_')]=(f,n);return f
    return d
# 1. the long water
@shot(90,0)
def water(T,s):
    start(s);M=(0,1150,92);night(M,265,T,3.,.95);B_=[(-13,92,2.7,1),(12,128,3.5,0),(38,175,2.9,2),(-44,180,3.3,4),(-6,230,3.,5),(62,260,3.4,6),(-78,300,2.9,3),(25,330,3.2,7)]
    V_=lambda i:(.5*(-1)**i,1.0);hf=sea(T,1.15,holes=[hole((x,y),a,T,V_(i)) for i,(x,y,a,c) in enumerate(B_)]);[boat((x,y),a,c,T,hf,vel=V_(i),lamp=2.) for i,(x,y,a,c) in enumerate(B_)]
    z=ease(-1.5,7.,T);camera((-5+5*z,-8+30*z,2.2+8.5*z),(0,150,6+30*ease(-.3,4.2,T)),34,16,100,.006*math.sin(T*.7));fade(s,ease(-.5,1.2,T))
# 2 and 3. a village on a dead giant, and it goes under
def giant(T,sink=(0,0,0),dim=lambda x:1.):
    L_=39.;top=lambda u:15.*np.sqrt(np.clip(1-np.abs(u)**2.6,0,1));half=lambda u:17.*np.sqrt(np.clip(1-np.abs(u)**2.8,0,1));root=link(bpy.data.objects.new('giant',None));r=np.random.default_rng(11);nu,nv=150,110
    u=lin(-.999,.999,nu);a=lin(-.5,pi+.5,nv);U_,A=np.meshgrid(u,a,indexing='ij');sf=lambda U_,A:np.stack([U_*L_,-np.cos(A)*half(U_),np.sin(A)*top(U_)*(1+.05*np.sin(U_*6+1))],-1);P=sf(U_,A);X,Z=P[...,0],P[...,2];side=np.exp(-((X-3)/17)**6)*np.exp(-((Z-4.6)/5.2)**4)*(P[...,1]<0);P[...,1]+=6.5*side
    m=NT('hide');g=m.attr('s');n=m.noise(.16,3,.5);v=m.n('TexVoronoi');v.feature='SMOOTH_F1';v.inputs['Scale'].default_value=.42;m.l(m.obj(),v.inputs['Vector']);sp=m.ramp(v.outputs[0],.34,.27);c=m.mix(m.ramp(n,.4,.6),(.045,.145,.26),(.10,.27,.40));c=m.mix(m.math('MULTIPLY',sp,.6),c,(.30,.58,.66));c=m.mix(g,c,(.36,.075,.13));nm=m.n('NewGeometry');s_=m.n('SeparateXYZ');m.l(nm.outputs['Normal'],s_.inputs[0]);c=m.mix(m.ramp(s_.outputs[2],.72,.84),c,m.mix(m.ramp(m.noise(.4,4),.4,.6),(.10,.30,.06),(.24,.50,.10)));m.set(Base_Color=c,Roughness=.28,Coat_Weight=.9,Coat_Roughness=.1,Subsurface_Weight=.1,Subsurface_Scale=.6)
    o=grid('beast',P,m.m,False,1);at=o.data.attributes.new('s','FLOAT','POINT');at.data.foreach_set('value',np.clip(side*1.5,0,1).reshape(-1).astype('f4'));o.parent=root
    bo=mt((.80,.66,.44),(1.,.93,.74),.5,.26,coat=.9)
    for i,x in enumerate(lin(-11,17,8)):
        A_=lin(-.35,1.34,26);q=sf(np.full(26,x/L_),A_);q[:,1]-=.9;q[:,0]+=1.4*np.sin(A_*1.3);k=(1.,1.,1.,.78,1.,1.,.66,1.)[i];nn=int(26*k);w=limb('rib',q[:nn],np.interp(lin(0,1,nn),[0,.25,.8,1],[1.15,1.35,1.05,.85]),bo,14);w.parent=root
    # its head, and its eye shut
    hd=mt((.05,.16,.28),(.12,.31,.45),.5,.26,coat=.9);be=mt((.52,.66,.66),(.78,.90,.86),.4,.3,coat=.8)
    for c,rr,m_ in(((-40,-2,5.2),(12.5,11.5,9.2),hd),((-43,-5,1.6),(11.5,10.2,6.2),be)):orb(c,1.,m_,rr,40).parent=root
    tube('lid',np.array([(-38.5+2.6*sin(t),-12.9+.25*cos(t)*0,5.9-1.15*cos(t)) for t in lin(-1.35,1.35,16)]),.30,flat((.02,.05,.09))).parent=root
    for k in range(3):orb((-31+13*k,-15.4,.2),1.,be,(5,2.2,3.2),24).parent=root
    bpy.context.view_layer.update();bw=bmesh.new();bw.from_mesh(o.data);tr=BVHTree.FromBMesh(bw);done=[]
    for _ in range(3000):
        x,y=r.uniform(-30,33),r.uniform(-7.,12)
        if len(done)>=150:break
        if any((x-a)**2+(y-b)**2<5.2 for a,b in done):continue
        h=tr.ray_cast(Vector((x,y,60)),Vector((0,0,-1)))
        if h[0] is None or abs(h[1].z)<.5:continue
        done.append((x,y));fir(h[0],int(r.integers(0,3)),r.uniform(.50,1.05),r.uniform(0,6),root,(.03*sin(T*1.1+x*.3),.03*cos(T*.9+y*.4)))
    for i,(x,z) in enumerate(((-21,11.2),(-13.5,13.4),(-5.5,11.9),(2.5,13.6),(10,11.6),(17.5,13.2),(24.5,10.8),(-17.5,7.2),(21.5,7.4))):
        h=tr.ray_cast(Vector((x,-40,z)),Vector((0,1,0)));c=h[0];hut((c.x,c.y-.2,c.z-.5),.25*sin(i*3.),i,dim(x),(1.05,.92,1.1,1.,.95,1.08,.9,.85,.85)[i],root)
    for i in range(12):x=-26+4.6*i;h=tr.ray_cast(Vector((x,-9+3*sin(i*2.),60)),Vector((0,0,-1)));l=lantern((h[0].x,h[0].y-1.2,h[0].z+3+.25*sin(T+i)),1.6,22*dim(x),240*dim(x),root)
    root.location=(4,98,-.9-sink[0]);root.rotation_euler=(sink[1],.015+sink[2],-.16);return root
def deepsea(T,s,amp,sink,dim,B_,vels,M):
    night(M,265,T,3.4,.95);hf=sea(T,amp,holes=[hole((x,y),a,T,v) for (x,y,a,c),v in zip(B_,vels)]);giant(T,sink,dim);return hf
@shot(105,0)
def deep(T,s):
    start(s);B_=[(-13.5,50,.85,0),(15.5,58,-.9,2),(-31,80,.5,5)];V_=[(.0,.25),(0,0),(0,0)];hf=deepsea(T,s,.75,(0,0,0),lambda x:1.,B_,V_,(-215,1150,255));[boat((x,y),a,c,T,hf,vel=v,lamp=1.6) for (x,y,a,c),v in zip(B_,V_)]
    k=T/7.;k=k*k*(3-2*k)*.6+k*.4;camera((8.5-5.5*k,2+20*k,3.4+4.6*k+.10*math.sin(T*1.1)),(-3.0+1.5*k,92,15.0+2.0*k),28,16,60,.010*math.sin(T*.8));fade(s,ease(-.3,.5,T))
@shot(105,0)
def sink(T,s):
    a=max(0,T-.4);dn=.55*a+.30*a*a;tip=-.020*a-.0110*a*a
    def dim(x):h=abs(math.sin(x*91.7))*3.2+1.3+max(0,(x+40)/80)*1.5;return 1-ease(h,h+.12,T)
    start(s);B_=[(-10,52,.55,0),(13.5,61,-.5,2),(-31,76,.5,5)];V_=[(-.35,-.9),(.5,-.9),(0,0)];hf=deepsea(T,s,1.05+.10*min(a,3),(dn,.010*a,tip),dim,B_,V_,(-190,1150,255));[boat((x,y),c_,c,T,hf,vel=v,rock=1+.6*min(a,3),lamp=1.6) for (x,y,c_,c),v in zip(B_,V_)]
    fm=flat((.92,.98,1.),.5,.3);r=np.random.default_rng(6)
    for i in range(70):   # the sea closing over its back
        x=r.uniform(-44,40);ph=(T*.8+r.random())%1;R_=r.uniform(.5,1.5)*min(1,a*.8+.02)*sin(ph*pi)**.5;orb((x+4,98-17.5+r.uniform(-1.6,.6)-.1*x*.0,.25+1.6*ph*(1-ph)*4*min(1,a*.5)),max(R_,.02),fm,(1.2,1,.8),12)
    camera((3-.25*T,10+.5*T,4.6+.12*math.sin(T*1.5)),(-2.5,92,15.6-.9*T),29,16,62,.018*math.sin(T*.9));fade(s,1-ease(6.0,7.0,T))
# 4. her, with the lantern
@shot(75,0)
def lamp(T,s):
    start(s);up=ease(1.3,2.9,T);k=ease(.1,2.3,T);bl=max([0]+[ease(a-.13,a,T)*(1-ease(a+.03,a+.26,T)) for a in(.55,3.55)]);g=V(-.335+.02*k+.004*n1(T*1.3,1),-.285-.03*k,.70+.26*k+.005*sin(T*1.6))
    nell(T,(.20-.28*up+.012*sin(T*1.5),.10-.26*up,.05-.07*up),min(1.,.34*(1-up)+bl),(.35*up-.1,-.5+.95*up),0.,.25*up,.6,0.,[((-.235,.01,.74),(-.43,-.07,.60-.02*k),g,(.35,-.75,.25),(0,-.3,1.),.62,1,.8),REST[1]],.02)
    sw=.10*sin(T*1.7)+.05*sin(T*2.9);group(lambda:lantern((0,0,-.155),.42,16,0),tuple(g+V(.02,-.045,-.055)),(.05*sin(T*2.1),sw,0));limb('hd',np.array([g+V(.02,-.045,-.03),g+V(.02,-.045,-.06)]),[.012,.012],GOLD(),8);c=g+V(.02,-.06,-.20);point(c+V(.03,-.13,.0),5.5*(1+.05*n1(T*2.,4)),(1.,.60,.24),.07)
    behind(T,1);lights(k=26+14*up,fill=18,rim=75);z=ease(-.5,5.4,T);camera((.10-.08*z,-2.55+.28*z,1.02+.02*z),(-.055,0,1.045+.03*z),48,5.,2.4-.28*z);fade(s,ease(-.25,.45,T))
# 5. four of the other nine
def props(who,T):
    g_=GOLD();iv=mt((.88,.80,.62),(1.,.95,.82),4.,.16,coat=1.);w=WOODY();b=.008*sin(T*1.7)
    if who=='bram':   # a boathook as tall as he is, and a hand in his beard
        limb('pl',np.array([(-.33,-.30,-.3),(-.33,-.30,1.52+b)]),[.026,.026],w,16);limb('hk',smooth([(-.33,-.30,1.50+b),(-.33,-.30,1.62+b),(-.27,-.30,1.69+b),(-.20,-.30,1.64+b),(-.20,-.30,1.58+b)],14),lin(.030,.010,14),g_,14);ring_((-.33,-.30,1.49+b),(0,0,1),.030,.014,g_)
        return [((-.235,.01,.74),(-.44,-.06,.56),(-.415,-.245,.74),(1,-.25,.05),(.1,1,0),.78,1,.6),((.235,.01,.74),(.43,-.10,.50),(.20,-.355,.64),(-.9,-.1,.45),(0,-1,.1),.28,1,.3)],((.30,.15,.09),(.58,.34,.22))
    if who=='sefa':   # the fleet's compass, as big as a plate. she finds the way
        c=V(0,-.35,.615+b);nn=V(0,-.80,.60);uu=V(0,.60,.80);Q=Matrix([[1,0,0],[0,-uu[1],nn[1]],[0,-uu[2],nn[2]]]).to_4x4()
        def dsc(R_,t_,m_,o_):o=orb((0,0,0),1.,m_,(1,1,1),40);o.matrix_world=Matrix.Translation(Vector(c+nn*o_))@Q@Matrix.Diagonal((R_,R_,t_,1))
        dsc(.135,.050,g_,-.02);dsc(.112,.030,flat((.97,.93,.80),.25,.9),.012);ring_(c+nn*.022,nn,.118,.016,g_);a=.5*sin(T*2.3)*math.exp(-T*.6)+.5;d_=V(1,0,0)*sin(a)+uu*cos(a);p_=c+nn*.050;limb('nd',np.array([p_,p_+d_*.045,p_+d_*.088]),[.018,.014,.003],flat((.90,.06,.04)),8);limb('nd',np.array([p_,p_-d_*.045,p_-d_*.088]),[.018,.014,.003],flat((.05,.10,.30)),8);orb(tuple(p_),.017,g_)
        for i in range(8):q=i*pi/4;orb(tuple(c+nn*.040+V(1,0,0)*sin(q)*.092+uu*cos(q)*.092),.008 if i%2 else .012,flat((.10,.08,.10)),(1,1,1),10)
        return [((-.235,.01,.74),(-.42,-.12,.50),(-.155,-.335,.565+b),(.45,-.35,-.25),(-1.,-.1,-.2),.50,1,.7),((.235,.01,.74),(.42,-.12,.50),(.155,-.335,.565+b),(-.45,-.35,-.25),(1.,-.1,-.2),.50,-1,.7)],((.02,.03,.05),(.07,.09,.14))
    if who=='ode':   # a spyglass, just lowered
        d=V(.55,-.35,.62);d/=np.linalg.norm(d);o=V(-.40,-.27,.66+b)
        for a_,b_,r_ in((-.10,.10,.046),(.09,.25,.038),(.24,.38,.031)):limb('sg',np.array([o+d*a_*-1+V(0,0,0),o-d*b_]) if 0 else np.array([o+V(-d[0]*.35,d[1],d[2])*a_*1.15,o+V(-d[0]*.35,d[1],d[2])*b_*1.15]),[r_,r_],mt((.30,.06,.03),(.62,.16,.08),5.,.2,coat=1.) if r_>.04 else g_,20);ring_(o+V(-d[0]*.35,d[1],d[2])*b_*1.15,V(-d[0]*.35,d[1],d[2]),r_,.012,g_)
        return [((-.235,.01,.74),(-.45,-.05,.54),(-.465,-.215,.665+b),(1,-.3,.15),(.1,1,.3),.75,1,.6),((.235,.01,.74),(.46,.02,.55),(.27,-.17,.40),(-.9,-.35,-.1),(.35,-1,.1),.35,1,.3)],((.60,.22,.03),(.98,.50,.10))
    limb('ch',np.array([(-.30,-.35,.63+b),(.30,-.35,.63+b)]),[.060,.060],mt((.80,.62,.38),(.98,.86,.62),6.,.5,coat=.3),24);[orb((s*.305,-.35,.63+b),.034,w,(1,1,1)) for s in(-1,1)];ring_((0,-.35,.63+b),(1,0,0),.062,.013,mt((.60,.04,.05),(.92,.14,.10)))   # a rolled chart
    return [((-.235,.01,.74),(-.43,-.12,.50),(-.20,-.365,.560+b),(.15,-.25,1.),(0,1,.1),.80,-1,.6),((.235,.01,.74),(.43,-.12,.50),(.20,-.365,.560+b),(-.15,-.25,1.),(0,1,.1),.80,1,.6)],((.16,.30,.42),(.34,.54,.68))
def other(who,sd,yaw,keep=.25):
    def f(T,s):
        start(s);h,ct,sc,ex=CAST[who];sh=ease(.50,.60,T)*(1-ease(.63,.82,T));coat(*ct,True,sc,T,neck=dict(bram=(.50,.27,.17),sefa=(.030,.040,.065),ode=(.025,.03,.05),tam=(.24,.40,.54))[who],fat=dict(sefa=1.28,tam=1.3).get(who,1.));ex and ex(T);A,gl=props(who,T);sl=mt(*ct,6.,.42,coat=.35);cf=mt(tuple(.6*c for c in ct[0]),tuple(.6*c for c in ct[1]),6.,.4,coat=.4);gm=mt(*gl,6.,.30,coat=.7)
        for a,e,ha,fw,up,cu,sg,th in A:d=V(*ha)-V(*e);d/=np.linalg.norm(d);arm(a,e,V(*ha)-d*.085,sl,cf);hand(ha,fw,up,cu,gm,1.12,sg,th)
        group(lambda:h(T,sh),(0,-.015,1.155),(.05-.10*ease(.1,1.1,T)+.008*sin(T*2),yaw*(1-(1-keep)*ease(.05,1.2,T)),.03*sd));behind(T,sd,seed=int(5+abs(yaw)*10));lights(side=sd,k=34,rim=80);z=T/1.4;camera((.06*sd-.05*sd*z,-2.50+.12*z,1.03),(0,0,1.045),48,5.,2.35-.12*z)
    return f
for w_,sd_,y_ in(('bram',1,.35),('sefa',-1,-.62),('ode',1,.30),('tam',-1,-.25)):SH[w_]=(other(w_,sd_,y_,.75 if w_=='sefa' else .25),22)
# 7. ten crews
@shot(90,0)
def fleet(T,s):
    X=[(-4.4,27),(9,42),(-14,50),(3,70),(21,74),(-27,86),(-8,102),(13,116),(34,128),(-20,140)];start(s);night((0,1150,205),265,T,3.2,.95);V_=[(0,1.5+.12*(i%3)) for i in range(10)];Yw=[pi+.06*math.sin(i*2.) for i in range(10)];hf=sea(T,1.15,holes=[hole(p,a,T,v) for p,a,v in zip(X,Yw,V_)]);[boat(p,a,i,T,hf,vel=v,lamp=1.5) for i,(p,a,v) in enumerate(zip(X,Yw,V_))]
    z=ease(-2,8,T);camera((1.5-4*z,-4+9*z,3.6+8.5*z+.12*math.sin(T*1.2)),(0,110,21+2*z),32,16,44,.012*math.sin(T*.9))
# 8. inside the moon
BT=1.12
def beat(t,lo=0.):a=t%BT;return lo+(1-lo)*(math.exp(-((a-.10)/.085)**2)+.62*math.exp(-((a-.36)/.11)**2)+.25*math.exp(-((a-.5)/.25)**2))
def heartorb(c,r,b,t,e=1.,nm='heart'):
    """gold, and alive: a soft bright middle under a glossy skin with darker ropes across it"""
    m=NT(nm);v=m.n('TexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=1.5;m.l(m.obj(),v.inputs['Vector']);k=m.ramp(v.outputs[0],.0,.11);lw=m.n('LayerWeight');lw.inputs['Blend'].default_value=.45;c_=m.mix(m.ramp(m.noise(1.6,3),.35,.65),(1.,.40,.03),(1.,.70,.16));c_=m.mix(k,(.80,.13,.015),c_);c_=m.mix(m.math('MULTIPLY',lw.outputs[1],.7),c_,(.95,.20,.02));m.set(Base_Color=c_,Roughness=.12,Coat_Weight=1.,Emission_Color=c_,Emission_Strength=(.75+2.0*b)*e)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=tuple(c),segments=48,ring_count=32);o=bpy.context.object;bpy.ops.object.shade_smooth();k=r*(1+.050*b);o.scale=(k,k*.96,k*1.16);o.data.materials.append(m.m);o.visible_shadow=False;return o
@shot(120,0)
def heart(T,s):
    start(s);b=beat(T,.22);c=V(0,26.,4.3);R_=46
    w=NT('wall');ve=w.n('TexVoronoi');ve.feature='DISTANCE_TO_EDGE';ve.inputs['Scale'].default_value=.055;wn=w.n('TexNoise');wn.inputs['Scale'].default_value=.05;w.l(w.obj(),wn.inputs['Vector']);va=w.n('VectorMath');va.operation='SCALE';va.inputs['Scale'].default_value=26.;w.l(wn.outputs[1],va.inputs[0]);vb=w.n('VectorMath');vb.operation='ADD';w.l(w.obj(),vb.inputs[0]);w.l(va.outputs[0],vb.inputs[1]);w.l(vb.outputs[0],ve.inputs['Vector']);vn_=w.ramp(ve.outputs[0],.075,.02);co=w.mix(w.ramp(w.noise(.05,3),.35,.65),(.50,.26,.17),(.78,.46,.30));co=w.mix(vn_,co,(1.,.55,.06));w.set(Base_Color=co,Roughness=.35,Coat_Weight=.6,Emission_Color=w.mix(vn_,(.10,.03,.02),(1.,.50,.05)),Emission_Strength=.10+.75*b)
    u=lin(0,pi,70)[:,None];v=lin(0,2*pi,121)[None,:-1];grid('wall',np.stack([np.sin(u)*np.cos(v)*R_,np.sin(u)*np.sin(v)*R_+30,(-np.cos(u)*np.ones_like(v))*R_*1.25+12],-1),w.m,True)
    X,Y=np.meshgrid(lin(-44,44,120),lin(-12,74,120),indexing='ij');D=np.hypot(X,Y-26);Z=.055*np.sin(D*1.5-T*5.6)*np.exp(-D*.05)+.03*np.sin(X*.9+T)*np.cos(Y*.7);f=NT('floor');f.set(Base_Color=f.mix(f.ramp(f.noise(.14,3),.4,.6),(.26,.075,.035),(.46,.16,.06)),Roughness=.10,Coat_Weight=.8);grid('floor',np.stack([X,Y,Z],-1),f.m)
    heartorb(c,1.75,b,T);point(c,3600*(.35+.9*b),(1.,.56,.20),1.7);disc(c+V(0,.5,0),9+1.5*b,(1.,.42,.08),.55+.55*b,2.2)
    cm=mt((.86,.34,.10),(1.,.62,.28),2.,.2,coat=1.,emit=.10+.25*b);r=np.random.default_rng(4)
    for i in range(20):   # what holds it
        up=i%2==0;a=i/20*2*pi+.15;k=lin(0,1,26);tw=r.uniform(-1.3,1.3);z=(k**1.6*44 if up else -k**1.2*4.2);rr=1.75*np.interp(k,[0,.07,.2,1],[.45,1.04,.62 if up else 1.25,4.5+r.random()*3 if up else 2.6+r.random()]);A=a+tw*k**.6*1.4+.05*np.sin(T*.8+i)*k;q=np.stack([np.cos(A)*rr,np.sin(A)*rr,(1.85 if up else -1.55)*np.minimum(1,k*7)+z],1)+c;q[:,2]=np.maximum(q[:,2],.02);limb('cord',q,np.interp(k,[0,.1,.4,1],[.10,.19,.15,.34 if up else .30]),cm,12)
    point((0,14,9.5),900*(.6+.6*b),(1.,.60,.24),2.5);point((-7,-3,7),420,(.62,.50,.95),2.);TT_=[(-.75,8.6,1.28,0,0,'tri'),(-2.55,9.8,1.34,.15,1,'knit'),(1.55,9.5,1.22,-.1,2,'fin'),(3.3,10.8,1.36,-.2,3,'ham'),(-4.2,11.4,1.24,.25,4,'crest'),(2.5,13.2,1.3,-.1,5,'brim'),(-1.6,13.8,1.2,.05,6,'hood'),(5.1,13.,1.28,-.3,7,'bare'),(-5.9,13.8,1.32,.3,8,'brim'),(.6,15.,1.22,0,9,'knit')]
    for i,(x,y,h,a,ci,ht) in enumerate(TT_):
        wk=.55*ease(.2,5.5,T)*(1.6 if i==0 else .4);ca,cb,_=CREWS[ci]
        if i==0:ca,cb=(.20,.035,.05),(.52,.075,.085)
        def f(ht=ht,ca=ca,cb=cb,i=i):
            ct=mt(ca,cb,4.,.4,coat=.5);th=lin(0,2*pi,49)[:-1];grid('ck',np.array([[(rr*(1+.05*cos(t*7+i)*(z_<.5))*cos(t),rr*.82*(1+.05*cos(t*7+i)*(z_<.5))*sin(t),z_) for t in th] for rr,z_ in((.50,0),(.46,.25),(.37,.55),(.33,.80),(.35,.94),(.27,1.06),(.13,1.12))]),ct,True,1);[limb('ar',np.array([(s_*.32,0,.96),(s_*.47,-.05,.72),(s_*.44,-.14,.50)]),[.12,.115,.10],ct,12) for s_ in(-1,1)]
            hd={'tri':(.62,.12,.02),'knit':(.50,.27,.17),'fin':(.03,.04,.07),'ham':(.22,.38,.52),'crest':(.03,.035,.06)}.get(ht,((.84,.47,.28),(.30,.55,.50),(.66,.30,.20))[i%3]);hm=mt(hd,tuple(min(1,1.25*q) for q in hd),4.,.25,coat=.8);orb((0,0,1.38),.34,hm,(1,1,1),28)
            if ht=='tri':group(lambda:tricorn(0,1.28,((.020,.022,.060),(.060,.075,.17))),(0,0,1.60));[limb('lk',np.array([(.28*cos(q),.20*abs(sin(q))*-1+.02,1.42),(.36*cos(q),-.24*abs(sin(q)),1.12),(.33*cos(q)+.02*sin(T*2+k_),-.28*abs(sin(q)),.80)]),[.10,.10,.03],hm,10) for k_,q in enumerate(lin(0,pi,8))]
            elif ht=='knit':orb((0,0,1.50),.35,ct,(1,1,.85));orb((0,0,1.84),.10,flat((.96,.93,.86)))
            elif ht=='fin':clay([(lambda p:np.maximum(ell((0,-.08,.22),(.05,.17,.30))(p),-p[...,2]),hd,.01)],shiny('fn',.15,1.,.1),at=(0,0,1.60),k=1.6,res=.014)
            elif ht=='ham':limb('hm',np.array([(-.52,0,1.46),(0,0,1.48),(.52,0,1.46)]),[.13,.15,.13],hm,16);orb((0,0,1.70),.22,mt((.02,.34,.34),(.10,.70,.64)),(1,1,.6))
            elif ht=='crest':[limb('cr',np.array([(.06*k_,0,1.66),(.12*k_,0,1.92),(.16*k_,-.05,2.02)]),[.07,.06,.01],hm,8) for k_ in(-2,-1,0,1,2)]
            elif ht=='brim':orb((0,0,1.58),.27,flat((.86,.60,.22)),(1,1,.8));orb((0,0,1.54),.56,flat((.86,.60,.22)),(1,1,.09),32)
            elif ht=='hood':orb((0,-.06,1.40),.395,ct,(1,1,1.06))
        e=group(f,(x+.012*sin(T*2.6+i),y+wk,.02*abs(sin(T*2.6+i))*(T<5)),(0,0,pi+a),h)
        if i in(1,4,7,8,3):l=(x+(.62 if x<0 else -.62),y+wk-.05,.78+.02*sin(T*2+i));lantern(l,.62,18,10)
    for i in range(46):   # motes
        p=V(r.uniform(-9,9),r.uniform(7,34),(r.uniform(0,12)+T*.35*r.uniform(.5,1.5))%12);orb(tuple(p),.028+.03*r.random(),glow('mo',(1.,.66,.22),5),(1,1,1),8)
    skyramp((.05,.015,.01),(.03,.01,.01),1.);z=ease(-1,9,T);camera((.55-.5*z,-1.5+4.2*z,1.5+.75*z),(0,26,5.2-.2*z),27,8,20);fade(s,ease(-.4,1.0,T))
# 9. the taking
def ember_(p,r,b,T,e):heartorb(p,r,b,T,e,'hb')
@shot(60,0)
def take(T,s):
    start(s);E_=V(.0,-.47,.80);gr=ease(1.55,2.20,T);b=beat(T+.2,.3);dim=1-.93*ease(1.75,2.65,T);k=ease(-.35,1.45,T);pull=ease(2.30,3.9,T);bl=ease(2.55,2.68,T)*(1-ease(2.76,3.0,T));fw=V(.86,-.36,.22);fw/=np.linalg.norm(fw)
    h0=E_+V(-.40,.10,-.20);h1=E_+V(-.085,.0,-.118);ha=h0*(1-k)+h1*k+V(-.01,.09,-.05)*pull+V(.003*n1(T*1.9,1),0,.003*n1(T*1.7,3));e=E_+V(-.01,.09,-.05)*pull
    nell(T,(.16-.02*pull+.01*sin(T*1.3),.0,.03),min(1.,.10+.90*bl),(0,-.8),.55*ease(.5,1.5,T)*(1-ease(2.2,2.7,T)),.15,.2,.5*ease(1.9,2.5,T),[((-.235,.01,.74),(-.42,-.13,.50),ha,tuple(fw),(.22,-.10,-1.),.05+.44*gr,-1,.1+.35*gr),REST[1]],.05)
    ember_(e,.088,b,T,.25+.75*dim);point(e+V(0,-.02,.02),(1.3+2.6*b)*dim+.10,(1.,.55,.18),.07);area((E_[0],E_[1]-.10,E_[2]+.10),(0,-.12,1.10),(1.0+1.5*b)*dim,.22,(1.,.66,.36));disc(e+V(0,.10,0),.42,(1.,.42,.08),(.22+.3*b)*dim,2.)
    r=np.random.default_rng(8);cm=mt((.62,.12,.01),(.95,.32,.03),8.,.2,coat=1.,emit=.45*dim)
    for i in range(8):   # the ropes that held it, and they snap
        a=i/8*2*pi+r.uniform(-.1,.1);q=lin(0,1,16);d_=.045*(i%6);br=ease(2.22+d_,2.66+d_,T);an=e+V(cos(a)*.075,sin(a)*.07,-.055);tp=an*(1-br)+(E_+V(cos(a)*.20,sin(a)*.16,-.34))*br;ft=E_+V(cos(a+.5)*(.20+.16*r.random()),sin(a+.5)*.20,-.75);P=tp[None]*(1-q[:,None])+ft[None]*q[:,None]+np.stack([np.sin(q*6+i)*.03,np.cos(q*5+i)*.025,0*q],1)*np.sin(q*pi)[:,None];limb('th',P,lin(.017,.030,16)*(1-.0*br),cm,12)
    skyramp((.05,.016,.012),(.030,.010,.014),1.);w=NT('bk');w.set(Base_Color=(.30,.11,.06),Roughness=.5,Emission_Color=(.50,.14,.04),Emission_Strength=.10+.20*b*dim);orb((0,7,1.5),1.,w.m,(7,2,6),32)
    for i in range(16):p=(r.uniform(-2.4,2.4),r.uniform(3.4,4.8),1.1+r.uniform(-1.2,1.5));orb(p,.045,glow('g',(1.,.50,.14),r.uniform(1,6)*(.25+.75*dim)),(1,1,1),12)
    area((1.2,1.2,1.9),(0,0,1.1),46,.6,(.55,.74,1.));area((-1.2,1.1,1.6),(0,0,1.1),30,.6,(.60,.55,1.));area((.5,-1.8,1.9),(0,-.05,1.05),7+5*(1-dim),1.,(.70,.80,1.))
    z=ease(-.5,4.5,T);camera((.16-.05*z,-2.35+.16*z,1.12+.02*z),(-.01,-.1,.985+.01*z),48,4.,1.95-.10*z+.14*ease(2.3,3.2,T))
# 10. what it is like to hold it
@shot(75,0)
def hold(T,s):
    start(s);up=ease(1.9,3.3,T);b=beat(T+.3,.12);bl=max(ease(a-.13,a,T)*(1-ease(a+.03,a+.28,T)) for a in(1.0,3.9));c=V(0,-.41,.645+.012*sin(T*1.55))
    nell(T,(.26-.30*up+.01*sin(T),.03-.10*up,.05-.05*up),min(1.,.24*(1-up)+bl),(.05*up,-.42*(1-up)+.12*up),.10*ease(2.4,3.1,T),.95*ease(2.,3.2,T),.5,.0,[((-.235,.01,.74),(-.41,-.12,.50),tuple(c+V(-.150,-.02,-.070)),(.75,-.35,.25),(.45,-.2,.9),.62,1,.35),((.235,.01,.74),(.41,-.12,.50),tuple(c+V(.150,-.02,-.070)),(-.75,-.35,.25),(-.45,-.2,.9),.62,-1,.35)],.03)
    m=NT('sack');lw=m.n('LayerWeight');lw.inputs['Blend'].default_value=.5;q=m.noise(3.2,2,.5);hot=m.math('MULTIPLY',m.ramp(q,.52,.57),m.math('SUBTRACT',1.,lw.outputs[1]));m.set(Base_Color=m.mix(m.ramp(m.noise(5.,3),.4,.6),(.46,.25,.11),(.66,.40,.19)),Roughness=.5,Coat_Weight=.25,Emission_Color=(1.,.50,.10),Emission_Strength=m.math('MULTIPLY',hot,.35+2.6*b))
    u=lin(0,pi,40);v=lin(0,2*pi,73)[:-1];grid('sack',np.array([[c+(1+.03*b)*V(.150*sin(a)**.9*(1+.045*cos(t*9)*sin(a)*(a<1.1))*cos(t),.140*sin(a)**.9*(1+.045*cos(t*9)*(a<1.1))*sin(t),.150*cos(a)+.085*math.exp(-(a/.30)**2)) for t in v] for a in u]),m.m,True,1);ring_(c+V(0,0,.168),(0,0,1),.050,.014,mt((.70,.50,.22),(.95,.78,.44)));[limb('tu',smooth([c+V(0,0,.16),c+V(.05*cos(a),.05*sin(a),.215),c+V(.085*cos(a),.085*sin(a),.225)],8),[.03,.032,.034,.034,.032,.028,.022,.012],mt((.46,.25,.11),(.70,.44,.22),6.,.5),10) for a in lin(0,2*pi,7)[:-1]]
    point(c+V(0,-.22,.10),.6+3.2*b,(1.,.55,.18),.12);area(tuple(c+V(0,-.20,.17)),(0,-.12,1.12),.9+2.2*b,.25,(1.,.58,.24));disc(c+V(0,.16,0),.45,(1.,.45,.10),.10+.35*b,2.);behind(T,-1,seed=9);lights(k=18,fill=12,rim=85);z=ease(-.5,5.5,T);camera((.08-.05*z,-2.42+.20*z,1.04+.02*z),(0,-.05,.955+.05*z),48,4.5,2.18-.20*z)
# 12. the eye
@shot(38,0)
def eye_(T,s):
    start(s);fl=ease(1.35,1.75,T);w=ease(1.0,1.6,T);bl=ease(.28,.40,T)*(1-ease(.44,.70,T));b=beat(T*1.9,.2);nell(T,(-.03,.02,0),min(1.,.34*(1-w)+bl*.66),(.15,.10),0,.6*w,.5)
    behind(T,1,seed=2);area((.25,-1.7,1.35),(.1,-.2,1.16),8+13*b*(1-fl)+330*fl**2,.7,(1.,.62+.30*fl,.34+.52*fl));area((1.,.5,1.6),(0,0,1.16),50,.5,(.55,.76,1.));area((-.9,-1.1,1.5),(0,-.1,1.16),16,.7,(.60,.76,1.))
    c=V(.100,-.200,1.155);d=1.02-.07*T;camera((c[0]+.10,c[1]-d,c[2]+.03),tuple(c+V(-.005,0,-.006)),92,6,d-.01);s.view_settings.exposure=.9*fl;[setattr(q.data,'shape','DISK') for q in bpy.data.objects if q.type=='LIGHT' and q.data.type=='AREA']
# 11. something knocks back
KN=(.45,1.25,2.0,2.7,3.25,3.75,4.15)
def shellmat(e,warm):return moonmat(e,warm,'out')
def yolk(e,nm='yolk'):m=NT(nm);c=m.mix(m.ramp(m.noise(.02,3),.35,.65),(1.,.34,.004),(1.,.52,.02));m.set(Base_Color=c,Roughness=.32,Coat_Weight=.35,Coat_Roughness=.12,Emission_Color=c,Emission_Strength=e);return m.m
def shards(R):   # the same ten pieces, with smooth bitten edges and a fat yolk inside
    c='/tmp/gshards.npz'
    if not os.path.exists(c):
        s=open('scenes.py').read();s=s[s.index('def shards(R)'):s.index('def brokenmoon')].replace("'shards.npz'","'gshards_.npz'").replace('*.30+np','*.26+np').replace('*.045;own','*.0;own').replace('th=.085+.018*vn(v,6,3,2)','th=.10+.03*vn(v,2.2,2,2)');d=dict(vars(S));exec(s,d);d['shards'](1.);os.replace('/tmp/gshards_.npz',c)
    z=np.load(c);return [(z[f'v{i}']*R,z[f'f{i}'],z[f'c{i}']*R) for i in range(10)]
def pieces(C,R,mats,place):
    for i,(v,f,c) in enumerate(shards(R)):
        v=v*V(1,1,TALL);c=c*V(1,1,TALL);o=mesh('sh',v-c,f[:,:3].tolist(),None,True);[o.data.materials.append(m) for m in mats];o.data.polygons.foreach_set('material_index',f[:,3].tolist());p,ax,an=place(i,c);o.location=Vector(C)+Vector(p);o.rotation_mode='AXIS_ANGLE';o.rotation_axis_angle=(an,*ax)
def moonmat_big(e,warm,R,nm='out'):
    m=moonmat(e,warm,nm);t=m.node_tree
    for n in t.nodes:
        if n.type=='TEX_VORONOI':n.inputs['Scale'].default_value=4.2/R
        if n.type=='TEX_NOISE':n.inputs['Scale'].default_value=1.3/R
    return m
@shot(75,0)
def crack(T,s):
    p=0;pu=0
    for i,k in enumerate(KN):
        if T>=k:p=i+ease(0,.16,T-k);pu=math.exp(-(T-k)*4.)*ease(0,.07,T-k)
    p/=len(KN);w=ease(-.5,3.4,T);B_=[(-4.6,27),(11,43),(-16,54),(4,76),(25,82),(-30,94),(-9,114)];C=(0,1150,215);start(s);q=.55*w
    skyramp((.16+.50*w,.40-.12*w,.66-.42*w),(.012+.05*w,.035,.16-.05*w),1.,(.045+.26*w,.15-.02*w,.40-.18*w),None,T);stars(e=1-.7*w,twk=T);disc((0,1460,215),620,(.35+.65*w,.50-.05*w,.80-.66*w),.55+.5*w+.6*pu,2.3)
    def place(i,c):d=np.array(c)/np.linalg.norm(c);op=min(1,max(0,p*1.5-.06*i));return c+d*(9.*op+5*pu),(d[1],0.3,-d[0]),.020*op*math.sin(i*3.)
    ye=(.25+.45*p)*(1+.8*pu);pieces(C,265,[moonmat_big(.74+.15*pu,q,265),yolk(ye),yolk(ye)],place);bpy.ops.mesh.primitive_uv_sphere_add(radius=250,location=C,segments=64,ring_count=32);bpy.context.object.scale=(1,1,TALL);bpy.context.object.data.materials.append(yolk(ye,'core'))
    V_=[(0,.3)]*7;Yw=[pi+.06*math.sin(i*2.) for i in range(7)];hf=sea(T,1.1,lo=(.004+.03*w,.065-.01*w,.24-.10*w),hi=(.020+.20*w,.34-.06*w,.62-.28*w),holes=[hole(x,y_,T,v) for x,y_,v in zip(B_,Yw,V_)]);[boat(x,y_,i,T,hf,vel=v,lamp=1.3) for i,(x,y_,v) in enumerate(zip(B_,Yw,V_))]
    warm=(1.,.86-.30*w,.94-.64*w) if 0 else (.72+.28*w,.86-.24*w,1.-.68*w);sunlamp((0,1000,420),(0,0,0),3.0+2.5*p+4*pu,warm,.7);sunlamp((-.55,-.80,.55),(0,0,0),2.3,(.86,.88,1.),.8)
    z=T/5;sh=.06*pu;camera((.5+sh*wob(T*9,1),-3+5*z,3.9+.12*math.sin(T*1.2)+sh*wob(T*9,2)),(0,110,25),32,16,44,.012*math.sin(T*.9))
# 13 and 14. it breaks, and it comes down
LD=[(-95,330,3.3),(120,400,4.5),(-210,560,2.5),(235,620,5.4),(12,760,6.1),(-330,700,3.9),(350,820,3.0),(150,930,6.8),(-130,980,4.9),(40,1050,7.4)]
def splash(x,y,a,w,seed):
    """a crown of water, drops off its rim, and the foam it leaves. always the same pieces, so nothing pops"""
    on=1. if a>0 else 0.;a=min(max(a,0.),7.);r=np.random.default_rng(seed);m=flat((.50,.80,.94),.10,.9,.10);f=flat((.95,.99,1.),.5,.3,.08);n=97;A=lin(0,2*pi,n)[:-1];J=sum(r.uniform(.5,1)*np.sin(A*k+r.uniform(0,6)) for k in(5,9,14))/3
    up=w*.80*max(0.,(a*1.15)*math.exp(1-a*1.15))*on;ou=w*(.34+.20*a**.7);ks=lin(0,1.25,16);X=np.stack([np.stack([x+np.cos(A)*(ou*(1+.50*k**2+.35*max(0,k-.8))),y+np.sin(A)*(ou*(1+.50*k**2+.35*max(0,k-.8)))*.6,-w*.05*(1-k)+up*((1+.45*J*min(k,1))*sin(min(k,1)*pi/2)-1.3*max(0,k-1)**1.5)-.02*w],1) for k in ks])
    cw=NT('crown');at_=cw.attr('k');cf_=cw.ramp(cw.math('ADD',at_,cw.math('MULTIPLY',cw.math('SUBTRACT',cw.noise(.10,3,.6),.5),.75)),.66,.74);co=cw.mix(cf_,cw.mix(cw.ramp(at_,.0,.7),(.05,.24,.50),(.36,.70,.90)),(.97,.99,1.));cw.set(Base_Color=co,Roughness=cw.math('ADD',.08,cw.math('MULTIPLY',cf_,.4)),Coat_Weight=.9,Transmission_Weight=cw.math('MULTIPLY',cw.math('SUBTRACT',1.,cf_),.35),Emission_Color=co,Emission_Strength=.06);o=grid('crown',X,cw.m,True,1,max(w*.035,.01));aa=o.data.attributes.new('k','FLOAT','POINT');aa.data.foreach_set('value',np.repeat(np.minimum(ks,1.),n-1).astype('f4'))
    Lw=[];Lf=[(X[13][i],max(w*(.030+.045*abs(sin(i*2.7)))*min(1,up/(w*.25)+.01),.01),(1,1,.9)) for i in range(0,n-1,2)]
    for i in range(70):
        an=i/70*2*pi+r.uniform(-.1,.1);t0=r.uniform(.05,.9);b=max(0,a-t0);v0=r.uniform(.7,1.3)*w*1.15;z=w*.35+v0*b-.62*w*b*b;rr=w*(.5+r.uniform(.15,.55)*(b+.3));q=w*r.uniform(.009,.030)*(1 if b>0 and z>0 else .01);(Lw if i%3 else Lf).append(((x+cos(an)*rr,y+sin(an)*rr*.6,max(z,-5.)),max(q,.01),(1,1,1.15)))
    for i in range(30):an=i/30*2*pi;rr=w*(.45+.55*a**.6);Lf.append(((x+cos(an)*rr,y+sin(an)*rr*.5,.4),max(w*.10*on*math.exp(-a*.25)*(1+.4*sin(i*5.)),.01),(1.5,1,.45)))
    drops(Lw,m);drops(Lf,f)
@shot(135,0)
def fall(T,s):
    start(s);b=max(0,T-.55);C=(0,1150,215);R_=265;B_=[(-4.6,28),(11,44),(-16,55),(4,77),(25,83),(-30,95)];q=np.random.default_rng(5);ax=[(lambda v:tuple(v/np.linalg.norm(v)))(q.normal(0,1,3)) for _ in range(10)];sp=q.uniform(.10,.34,10)*q.choice([-1,1],10);hv=sum(math.sin(max(0,T-t-.9)*1.9)*math.exp(-max(0,T-t-.9)*.5)*min(1,max(0,T-t-.9)) for x,y,t in LD[:4]);fl=math.exp(-b*1.15) if b>0 else 0
    def place(i,c):
        x,y,t=LD[i];c=np.array(c);d=c/np.linalg.norm(c);u=min(1,b/t);zl=-R_*.10+np.array([26,34,20,30,55,20,24,40,30,50])[i]-C[2];out=c+d*(150*(1-math.exp(-b*2.2)));h=1-(1-u)**1.7;tx=np.array([x-C[0],y-C[1],0]);p=out*(1-h)+tx*h;zz=out[2]+70*b*(1-u)-(out[2]-zl)*u**2.4;af=max(0,b-t);p[2]=zz if b<t else zl-10*(1-math.exp(-af*2))+5*math.sin(af*2.2)*math.exp(-af*.8);return p,ax[i],sp[i]*(min(b,t)*3.0+.25*(1-math.exp(-af*2)))
    pl=place if b>0 else (lambda i,c:(np.array(c)*1.05,(1,0,0),0.));e_=.10+.7*fl if b>0 else .8;sm=moonmat_big(e_,.35,265);NT0=sm.node_tree
    pb=next(n for n in NT0.nodes if n.type=='BSDF_PRINCIPLED');l_=next((k for k in NT0.links if k.to_socket==pb.inputs['Emission Color']),None);NT0.links.new(l_.from_socket,pb.inputs['Base Color']);pb.inputs['Coat Weight'].default_value=.15;pb.inputs['Roughness'].default_value=.6
    skyramp((.80+.18*fl,.30+.5*fl,.16+.5*fl),(.045+.5*fl,.030+.42*fl,.15+.36*fl),1.,(.40+.5*fl,.11+.5*fl,.20+.42*fl),None,T);pieces(C,R_,[sm,yolk(.38+2.5*fl),yolk(.38+2.5*fl)],pl)
    for i,(x,y,t) in enumerate(LD):splash(x,y-40,b-t,120 if y<700 else 150,i)
    sr=30+48*math.exp(-b*1.8) if b>0 else 250;zc=C[2]+95*ease(0,6,b);bpy.ops.mesh.primitive_uv_sphere_add(radius=sr,location=(C[0],C[1]+120*(b>0),zc),segments=48,ring_count=24);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(glow('sun',(1.,.78,.30),2.2+18*fl));disc((0,1500,zc),330+700*fl,(1.,.50,.12),.50+2.5*fl,2.2)
    amp=1.1+.16*min(b,4);V_=[(0,-.4)]*6;Yw=[pi+.10*math.sin(i*2.) for i in range(6)];hf=sea(T,amp,lo=(.05+.3*fl,.10+.2*fl,.24+.1*fl),hi=(.36+.4*fl,.40+.3*fl,.50+.2*fl),foam=(1.,.95,.88),holes=[hole(x,y_,T,v) for x,y_,v in zip(B_,Yw,V_)]);[boat(x,y_,i,T,hf,vel=v,lamp=1.,rock=1+.6*min(3,b),tip=.07*hv,lift=.25*hv) for i,(x,y_,v) in enumerate(zip(B_,Yw,V_))]
    sunlamp((0,1150,zc+150),(0,0,0),3.2+14*fl,(1.,.74,.42),.5);sunlamp((-.85,-.50,.62),(0,0,0),2.5+2*fl,(1.,.84,.80),.5);sh=sum(math.exp(-(T-.55-t)*2.4)*(1 if y<650 else .5) for x,y,t in LD if T-.55>t)+2.2*(math.exp(-b*2.) if b>0 else 0);z=ease(0,9,T);camera((.5+.10*sh*wob(T*6,1),-1+3*z,4.1+.9*hv*.6+.10*sh*wob(T*6,2)),(0,110,36-8*z),27,16,46,.02*math.sin(T*.9)+.006*sh*wob(T*5,3));s.view_settings.exposure=1.1*fl
# 15. the wave
@shot(70,0)
def wave(T,s):
    start(s);yw=250-46*T;B_=[(-5.5,29,.45,0),(10,41,-.35,1),(-18,52,.6,2),(22,62,-.5,3)];V_=[(0,0)]*4;hv=lambda x,y:34*np.exp(-((y-yw+22)/30)**2);skyramp((1.,.52,.24),(.14,.09,.28),1.,(.78,.28,.26),None,T)
    HX=lambda x:62+34*np.exp(-((x-12)/80)**2)+6*np.sin(x*.021+T*.5)+4*np.sin(x*.055-T*.8);YX=lambda x:np.abs(x/190)**1.7*85
    nx,ny=190,130;X,Y=np.meshgrid(lin(-190,190,nx),lin(-66,90,ny),indexing='ij');H_=HX(X);f=np.where(Y<0,np.exp(-(Y/30)**2),np.exp(-(Y/60)**2));Z=H_*f;cr=np.clip((Z/H_-.66)/.34,0,1)**1.7;P=np.stack([X,yw+Y-cr*(46+6*np.sin(X*.05))-YX(X),Z-4-cr*15],-1)
    m=NT('wv');a=m.attr('fo');v=m.n('TexNoise');mp=m.n('Mapping');mp.inputs['Scale'].default_value=(.085,.018,.016);mp.inputs['Location'].default_value=(0,0,T*.35);m.l(m.obj(),mp.inputs[0]);m.l(mp.outputs[0],v.inputs['Vector']);v.inputs['Scale'].default_value=1.;v.inputs['Detail'].default_value=2;st=m.math('MULTIPLY',m.ramp(v.outputs[0],.56,.59),m.ramp(a,.10,.35));c=m.mix(m.ramp(a,.0,.85),(.010,.16,.30),(.10,.66,.68));c=m.mix(m.math('MULTIPLY',st,.75),c,(.72,.95,.92));c=m.mix(m.ramp(a,.90,.93),c,(1.,.99,.95));m.set(Base_Color=c,Roughness=.14,Coat_Weight=.9,Emission_Color=c,Emission_Strength=.14);o=grid('wave',P,m.m);at=o.data.attributes.new('fo','FLOAT','POINT');at.data.foreach_set('value',np.clip(Z/H_*(Y<22)+.0,0,1).reshape(-1).astype('f4'))
    fm=flat((.90,.95,.96),.5,.3,.06);r=np.random.default_rng(4)
    u=lin(-190,190,520);v=lin(0,2*pi,49)[:-1];hx=HX(u);pt=np.stack([(u[:,None]/5.5+0*v[None]),np.cos(v)[None]*1.25+0*u[:,None],np.sin(v)[None]*1.25+T*.5+0*u[:,None]],-1);q=np.random.default_rng(2).uniform(-.42,.42,(80,6,6,3));bi=np.floor(pt).astype(int);D2=np.full(pt.shape[:2],9.)
    for a_ in(-1,0,1):
        for b_ in(-1,0,1):
            for c_ in(-1,0,1):j=bi+np.array([a_,b_,c_]);D2=np.minimum(D2,((pt-j-.5-q[j[...,0]%80,j[...,1]%6,j[...,2]%6])**2).sum(-1))
    rr=(4.6+2.2*np.sin(u*.045+1)[:,None]**2)*(.72+.62*np.sqrt(np.clip(1-D2/1.05,0,1)));grid('foam',np.stack([u[:,None]+0*rr,(yw-46-6*np.sin(u*.05)-YX(u))[:,None]+np.cos(v)[None]*rr*1.15,(hx-19)[:,None]+np.sin(v)[None]*rr],-1),fm,True,1)
    for i in range(60):   # spray
        ph=(T*.55+r.random())%1;x=r.uniform(-170,170);orb((x,yw-44-26*ph-float(YX(x)),float(HX(x))-10+24*ph*(1-ph)*2.4+r.uniform(-5,5)-30*ph*ph),r.uniform(.4,1.15)*sin(ph*pi)**.5+.02,fm,(1,1,1),10)
    hf=sea(T,1.5,lo=(.02,.13,.27),hi=(.16,.46,.56),foam=(1.,.96,.90),heave=hv,holes=[hole((x,y),a_,T) for x,y,a_,_ in B_],y1=420.);[boat((x,y),a_,c_,T,hf,rock=1.5,lamp=1.) for x,y,a_,c_ in B_]
    sunlamp((150,1150,430),(0,0,0),2.0,(1.,.74,.46),.5);sunlamp((-.35,-.9,.55),(0,0,0),2.1,(1.,.90,.82),.8);disc((120,900,150),420,(1.,.66,.26),.9,2.2);camera((1.5+.05*wob(T*3,1),-5,3.8+3.2*ease(1.5,4.5,T)+.06*wob(T*3,2)),(0,110,30+20*ease(1.2,4.2,T)),25,16,40,.03*math.sin(T*1.1));fade(s,1-ease(4.1,4.6,T))
# 16. and then there was land: pieces of shell, and gold running down the cracks
IS=[(-37,108,29,15,.3),(36,92,24,21,1.9),(-95,225,50,26,2.2),(20,262,42,16,4.),(112,250,58,34,5.),(-30,390,60,30,1.),(75,470,90,38,3.)]
@shot(105,0)
def land(T,s):
    start(s);r=np.random.default_rng(9);sk=NT('isl');g=sk.attr('g');cr=sk.n('TexVoronoi');cr.feature='DISTANCE_TO_EDGE';cr.inputs['Scale'].default_value=.10;wn=sk.n('TexNoise');wn.inputs['Scale'].default_value=.09;sk.l(sk.obj(),wn.inputs['Vector']);va=sk.n('VectorMath');va.operation='SCALE';va.inputs['Scale'].default_value=9.;sk.l(wn.outputs[1],va.inputs[0]);vb=sk.n('VectorMath');vb.operation='ADD';sk.l(sk.obj(),vb.inputs[0]);sk.l(va.outputs[0],vb.inputs[1]);sk.l(vb.outputs[0],cr.inputs['Vector']);ed=sk.ramp(cr.outputs[0],.125,.085);gold=sk.math('MULTIPLY',sk.ramp(cr.outputs[0],.085,.070),sk.ramp(sk.noise(.045,2),.40,.45))
    c=sk.mix(sk.ramp(sk.noise(.07,3),.4,.6),(.90,.68,.48),(1.,.86,.66));c=sk.mix(sk.math('MULTIPLY',ed,.5),c,(.72,.44,.30));gr=sk.ramp(sk.math('ADD',g,sk.math('MULTIPLY',sk.math('SUBTRACT',sk.noise(.10,3),.5),1.1)),.66,.70);c=sk.mix(gr,c,sk.mix(sk.noise(.5,3),(.16,.38,.05),(.36,.62,.12)));c=sk.mix(gold,c,(1.,.44,.008));sk.set(Base_Color=c,Roughness=sk.math('SUBTRACT',.42,sk.math('MULTIPLY',gold,.3)),Coat_Weight=.5,Emission_Color=(1.,.40,.005),Emission_Strength=sk.math('MULTIPLY',gold,.55))
    for i,(x,y,R_,H_,a0) in enumerate(IS):
        na,nt=120,48;A=lin(0,2*pi,na+1)[:-1];lob=1+.16*np.sin(A*2+a0)+.08*np.sin(A*5+a0*2)+.035*np.abs(np.sin(A*6.5+a0));rows=[];G=[]
        for t in lin(0,1,nt):
            if t<.42:k=t/.42;rr=1.02-.05*k+.035*sin(k*pi)*1.;z=-4+(H_*.62+4)*k;gr_=-1.
            else:k=min(1.,(t-.42)/.58);rr=.97*(1-k)**.85;z=H_*.62+H_*.62*(1-(1-k)**2.2)+1.2*sin(min(1,k*6)*pi);gr_=min(1,k*3)
            rows.append(np.stack([x+np.sin(A)*R_*lob*rr,y-np.cos(A)*R_*lob*rr,0*A+z+(k*(1-k)*H_*.35*np.sin(A*3+a0) if t>=.42 else 0)],1));G.append(0*A+gr_)
        o=grid('isl',np.array(rows),sk.m,True,1);at=o.data.attributes.new('g','FLOAT','POINT');at.data.foreach_set('value',np.array(G).reshape(-1).astype('f4'));bw=bmesh.new();bw.from_mesh(o.data);tr=BVHTree.FromBMesh(bw);n_=0;dn=[]
        for _ in range(900):
            if n_>=(46 if i<2 else 60):break
            a=r.random()*6.283;k=math.sqrt(r.random())*.86;X,Y=x+sin(a)*R_*k,y-cos(a)*R_*k
            if any((X-p)**2+(Y-q)**2<9. for p,q in dn) or S.MN.noise(Vector((X*.05,Y*.05,i)))<-.02:continue
            h=tr.ray_cast(Vector((X,Y,140)),Vector((0,0,-1)))
            if h[0] is None or h[0].z<H_*.55:continue
            n_+=1;dn.append((X,Y));fir(h[0],int(r.integers(0,3)),r.uniform(.45,.85),r.uniform(0,6))
        for k in range(26):a=k/26*2*pi;orb((x+sin(a)*R_*1.06*float(np.interp(a,A,lob)),y-cos(a)*R_*1.06*float(np.interp(a,A,lob)),.15+.18*sin(T*1.6+k)),R_*.06,flat((.96,1.,1.),.5,.3,.1),(1.5,1.,.35),12)
    skyramp((1.,.66,.36),(.10,.40,.78),1.,(.72,.68,.70),None,T);sx=(35,1150,205);bpy.ops.mesh.primitive_uv_sphere_add(radius=44,location=sx,segments=48,ring_count=24);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(glow('sun',(1.,.84,.36),1.9));disc((35,1400,225),330,(1.,.72,.26),.85,2.2);sunlamp((35,1150,300),(0,0,0),.7,(1.,.78,.48),.9);sunlamp((-.6,-.75,.65),(0,0,0),2.7,(1.,.91,.78),.4)
    cm=flat((1.,.95,.90),.9,0,.10)
    for i in range(9):   # fat clouds
        x,y,z=-420+110*i+40*sin(i*3.)+2.*T,980,300+95*((i*7)%4)+20*sin(i*5.);[orb((x+k*26,y,z+10*cos(k*1.3)),(34,44,30,24)[(k+i)%4],cm,(1.15,.8,.85),24) for k in(-1,0,1,2)]
    B_=[(-2.,48),(9.5,94),(-4,150)];V_=[(.1,1.6),(-.1,1.4),(0,1.2)];Yw=[pi+.05,pi-.1,pi+.1];hf=sea(T,.55,lo=(.006,.25,.44),hi=(.05,.62,.74),foam=(1.,1.,.98),cap=.86,holes=[hole(p,a,T,v) for p,a,v in zip(B_,Yw,V_)]);[boat(p,a,i,T,hf,vel=v,lamp=.02) for i,(p,a,v) in enumerate(zip(B_,Yw,V_))]
    bw_=flat((1.,1.,.98),.4,.4,.1);bk_=flat((.10,.11,.14))
    for i in range(7):   # gulls
        c=V(-24+7*(i%4)+3*sin(i*5.)+2.2*T,84+9*(i%3),32+3.4*(i%4)+.5*sin(T+i));f=.55*sin(T*5+i*1.9);orb(tuple(c),.42,bw_,(1,.9,.7),12);[limb('gw',np.array([c+V(sd*.2,0,.1),c+V(sd*1.1,.1,.35+f*.55),c+V(sd*2.1,.25,.1+f)]),[.20,.15,.04],bw_,8,.4) for sd in(-1,1)]
    k=ease(-1,8,T);camera((1.5-2.*k,-6+9*k,4.2+6*k),(0,110,17+2*k),30,16,52,.006*math.sin(T*.8));fade(s,ease(-.6,.5,T))
# 17. what moves below
@shot(75,0)
def under(T,s):
    start(s);skyramp((.006,.15,.21),(.05,.62,.64),1.,(.012,.32,.38));bl=NT('belly');e=bl.n('TexVoronoi');e.feature='DISTANCE_TO_EDGE';e.inputs['Scale'].default_value=.055;bl.l(bl.obj(),e.inputs['Vector']);k=bl.ramp(e.outputs[0],.07,.02);c=bl.mix(bl.ramp(bl.noise(.05,3),.4,.6),(.50,.66,.60),(.82,.90,.78));c=bl.mix(bl.math('MULTIPLY',k,.55),c,(.20,.42,.42));bl.set(Base_Color=c,Roughness=.35,Coat_Weight=.5)
    for i,(x,y,r_,dp) in enumerate([(-34,95,30,18),(38,120,38,23),(-70,190,52,31),(30,235,48,29),(95,260,55,35),(-10,330,70,37)]):
        u=lin(0,1,40)[:,None];v=lin(0,2*pi,121)[None,:-1];lob=1+.13*np.sin(v*2+i)+.05*np.sin(v*5+i*2);rr=r_*lob*np.sin(u*pi/2)**.75;grid('belly',np.stack([x+np.cos(v)*rr,y+np.sin(v)*rr,58-dp*np.cos(u*pi/2)**.8*np.ones_like(v)],-1),bl.m,True,1)
    sf=NT('ceil');ve=sf.n('TexVoronoi');ve.feature='DISTANCE_TO_EDGE';ve.inputs['Scale'].default_value=.09;mp=sf.n('Mapping');mp.inputs['Location'].default_value=(T*1.2,0,T*.3);sf.l(sf.obj(),mp.inputs[0]);sf.l(mp.outputs[0],ve.inputs['Vector']);sf.set(Base_Color=(0,0,0),Emission_Color=sf.mix(sf.ramp(ve.outputs[0],.10,.02),(.06,.55,.58),(.85,1.,.92)),Emission_Strength=.95);o=mesh('ceil',[(-400,-60,60),(400,-60,60),(400,620,60),(-400,620,60)],[[0,1,2,3]],sf.m,False);o.visible_shadow=False
    # the back of something, with no end to it in sight
    L_=330;x0=-172+20*T;n=170;u=lin(0,1,n)[:,None];v=lin(0,2*pi,97)[None,:-1];rad=np.interp(u,[0,.10,.30,.55,.78,.90,.96,.99,1.],[1.,9,22,26,21,23,17,9,.5]);cx=x0+L_*(u-.62);bend=9*np.sin(u*4.2-T*.8)*(.3+.7*(1-u));cy=118+26*np.sin(u*2.4+.5)+bend*.6;cz=-11+8*np.sin(u*3.1)+.55*bend;P=np.stack([cx*np.ones_like(v),cy+np.cos(v)*rad*.95,cz+np.sin(v)*rad*.80],-1)
    f=NT('hide');uz=f.attr('s');ve=f.attr('w');c=f.mix(f.ramp(ve,.35,.75),(.60,.80,.74),(.02,.17,.27));c=f.mix(f.math('MULTIPLY',uz,1.),c,(.10,.42,.50));f.set(Base_Color=c,Roughness=.20,Coat_Weight=.9);o=grid('back',P,f.m,True,1);row=u*58;fr=np.abs((row%1)*2-1);at=o.data.attributes.new('s','FLOAT','POINT');at.data.foreach_set('value',(np.clip(1-fr*3.2,0,1)*np.ones_like(v)).reshape(-1).astype('f4'));at=o.data.attributes.new('w','FLOAT','POINT');at.data.foreach_set('value',(np.sin(v)*.5+.5+0*u).reshape(-1).astype('f4'))
    gl=glow('spot',(1.,.68,.18),2.4);fn=mt((.02,.22,.34),(.06,.38,.50),1.,.2,coat=.9)
    for i in range(26):q=.10+.80*i/25;R_=float(np.interp(q,[0,.10,.30,.55,.78,.90,.96,.99,1.],[1.,9,22,26,21,23,17,9,.5]));b_=9*sin(q*4.2-T*.8)*(.3+.7*(1-q));p=V(x0+L_*(q-.62),118+26*sin(q*2.4+.5)+b_*.6,-11+8*sin(q*3.1)+.55*b_);a=2.55;orb(tuple(p+V(0,cos(-a)*R_*.97,sin(a)*R_*.82)),R_*.055,gl,(1.2,.5,1),14);i%2==0 and limb('fin',np.array([p+V(-R_*.16,0,R_*.72),p+V(-R_*.26,0,R_*.95),p+V(-R_*.50,0,R_*1.10)]),[R_*.16,R_*.11,R_*.02],fn,12,.45)
    q=.925;b_=9*sin(q*4.2-T*.8)*(.3+.7*(1-q));R_=22.;hc=V(x0+L_*(q-.62),118+26*sin(q*2.4+.5)+b_*.6,-11+8*sin(q*3.1)+.55*b_);op=ease(1.3,2.1,T);ec=hc+V(3,-R_*.80,R_*.30);eg=glow('beye',(1.,.52,.06),1.5);orb(tuple(ec),4.6,eg,(1.25,.45,1),40);orb(tuple(ec+V(.8,-1.7,0)),2.2,flat((.01,.02,.03),.1,1.),(.42,.35,1.55),28);orb(tuple(ec+V(-1.2,-2.2,1.6)),.7,glow('bg',(1.,1.,.9),3.),(1,.5,1),14);lm=mt((.02,.14,.22),(.05,.28,.38),1.,.2,coat=.9)
    for sg in(-1,1):   # two heavy lids
        e0=.05+1.05*op;az=lin(-pi*.5,pi*.5,30);grid('bl',np.array([[ec+V(6.3*sin(a)*cos(e),-2.6*cos(a)*cos(e)-.3,sg*5.2*sin(e)) for a in az] for e in lin(1.5,e0-.06*(sg>0),10)]),lm,False,1,.5)
    limb('jaw',np.array([hc+V(x,-R_*.95*math.sqrt(max(0,1-((x-2)/29)**2)),-5.5-.010*(x-4)**2+.06*x) for x in lin(-10,22,24)]),lin(.55,.25,24),flat((.01,.07,.11)),8)
    fb=V(x0+L_*.11,118-16,-16);f_=sin(T*.9);grid('pf',np.array([[fb+V(-34*u_*(1+.2*v_)+16*v_*(1-u_*.7),-10-26*u_,(-10-9*f_)*u_**1.3-3*sin(u_*pi)) for v_ in lin(-.5,.5,9)] for u_ in lin(0,1,18)]),fn,False,1,2.2)
    r=np.random.default_rng(3);bm_=flat((.70,1.,.96),.06,1.,.35)
    for i in range(54):   # bubbles, and a shoal
        p=V(r.uniform(-16,16),r.uniform(10,45),(r.uniform(2,34)+T*r.uniform(.5,1.6)-2)%36);orb(tuple(p),r.uniform(.05,.20),bm_,(1,1,1),12)
    fs=mt((.90,.42,.03),(1.,.72,.14),2.,.2,coat=1.)
    for i in range(16):p=V(9-2.6*T+2.3*(i%5)+.8*sin(i*3.),34+2.2*(i%4),15.5+1.5*(i%4)+.5*sin(T*2+i)+.6*(i//4));orb(tuple(p),.52,fs,(1.35,.5,.8),14);limb('ft',np.array([p+V(.55,0,0),p+V(1.05,.22*sin(T*9+i),.25),p+V(1.15,.22*sin(T*9+i),.38)]),[.12,.20,.05],fs,8,.5)
    for i,(x,w) in enumerate(((-20,5),(3,7),(17,4),(34,6),(-44,6))):   # shafts of light
        m=NT('ray');uv=m.n('TexCoord').outputs['Object'];sp=m.n('SeparateXYZ');m.l(uv,sp.inputs[0]);k=m.math('MULTIPLY',m.ramp(m.math('ABSOLUTE',sp.outputs[0]),1.,.0),m.ramp(sp.outputs[2],-1.,.9));em=m.n('Emission');em.inputs[0].default_value=(.55,1.,.90,1);m.l(m.math('MULTIPLY',k,.20+.05*sin(T*1.1+i*2)),em.inputs[1]);tp=m.n('BsdfTransparent');ad=m.n('AddShader');m.l(em.outputs[0],ad.inputs[0]);m.l(tp.outputs[0],ad.inputs[1]);m.l(ad.outputs[0],m.out.inputs[0]);o=mesh('pl',[(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[[0,1,2,3]],m.m,False);o.location=(x+1.2*sin(T*.3+i),62+9*i,30);o.scale=(w,1,34);o.rotation_euler=(0,.22,0);o.visible_shadow=False
    sunlamp((60,120,300),(0,120,0),4.5,(.80,1.,.94),.4);sunlamp((-.3,-.9,.25),(0,0,0),1.5,(.45,.90,.95),.8);mist(.0042,(.10,.55,.60),62,.3,(0,270),(900,700));sh=1.3*ease(1.2,3.,T)*(1-ease(4.,6.,T));camera((1.5-.3*T+.03*sh*n1(T*5,1),-4+.9*T,12+.35*T+.03*sh*n1(T*5,2)),(0,110,25-1.2*T),25,16,90,.03*math.sin(T*.5));fade(s,(1-ease(4.3,5.,T))*ease(-.4,.6,T))
# 18. Clive
@shot(64,0)
def clive(T,s):
    start(s);wk=ease(1.35,1.75,T)*(1-.75*(ease(1.85,1.95,T)*(1-ease(2.0,2.12,T))));tn=ease(2.35,2.95,T);tl=ease(2.9,3.3,T);tw=.02*math.exp(-abs(T-1.45)*9)*math.sin(T*60);bo=mt((.84,.66,.42),(1.,.92,.74),3.,.20,coat=1.);be=mt((.50,.34,.20),(.80,.60,.38),3.,.24,coat=.9);dk=flat((.05,.035,.06),.5,.2);o_=.02+1.1*wk;so=glow('soul',(.02,.62,.80),o_)
    def f():
        sk_=clay([(ell((0,.16,.055),(.275,.300,.270)),(.98,.78,.48),.01),(ell((0,-.06,-.045),(.205,.200,.150)),(.95,.72,.42),.09),(cap((0,-.18,-.015),(0,-.52,-.065),.108,.062),(.98,.76,.44),.07),(cap((0,-.52,-.065),(0,-.665,-.150),.060,.020),(.80,.58,.36),.04)]+[(cap((s_*.10,-.10,.165),(s_*.245,.05,.150),.032,.028),(1.,.93,.76),.04) for s_ in(-1,1)],shiny('bone',.38,.30,.10),None,[(ell((s_*.215,-.020,.060),(.105,.135,.112)),(.10,.07,.10),.022) for s_ in(-1,1)]+[(cap((s_*.098,-.335,.022),(s_*.072,-.425,.004),.020,.014),(.10,.07,.10),.012) for s_ in(-1,1)],k=2.3,res=.0068)
        for s_ in(-1,1):
            orb((s_*.168,.015,.062),.095,dk,(1,1,1),24);orb((s_*.192,-.052,.064),.008+.021*wk,so,(1,1,1.05),20);orb((s_*.200,-.062,.064),.004+.009*wk,glow('soul2',(.85,1.,1.),.02+1.6*wk),(1,1,1),14);wk>.02 and point((s_*.285,-.13,.07),1.2*wk,(.10,.75,.95),.04)
        tube('sm',np.array([(.108*(1 if 1 else 0)*sin(a),-.17-.34*cos(a)*.98+0*a,-.072-.006*cos(a)) for a in lin(-1.45,1.45,24)]),.0065,flat((.45,.28,.16)))
        ck=flat((.20,.10,.06),.7,0)
        for q_ in([(.02,.300),(.045,.262),(.018,.235),(.050,.200),(.036,.172)],[(.045,.262),(.085,.255),(.112,.232)],[(-.16,.235),(-.125,.205),(-.135,.178),(-.100,.160)]):P=drape(sk_,q_,0,0,.0,12);limb('ck',P,np.sin(lin(.5,pi-.05,12))*.0075+.001,ck,8)
        [orb(tuple(drape(sk_,[(s_*.040,-.045)],0,0)[0]+V(0,.002,0)),.017,ck,(.6,.5,1.5),14) for s_ in(-1,1)]
    r=group(f,(0,0,.215+.012*tn),(.04-.14*tn+tw,.15-.28*tl+.06*tn,.95-.90*tn+tw),1.)
    sa=NT('sand');q=sa.noise(.9,4);wt=sa.ramp(sa.noise(.55,3),.46,.58);sa.set(Base_Color=sa.mix(wt,sa.mix(q,(.74,.48,.25),(.88,.64,.38)),(.46,.28,.15)),Roughness=sa.math('SUBTRACT',.75,sa.math('MULTIPLY',wt,.25)),Normal=sa.bump(sa.noise(60,3,.7),.006,.6));a=lin(-1,1,150);a=np.sign(a)*np.abs(a)**1.8*14;X,Y=np.meshgrid(a,a+3.5,indexing='ij');h=.05*np.sin(X*2.1+Y*.7)*np.cos(Y*1.3)+.13*np.sin(X*.5+1)*np.cos(Y*.4);d=np.hypot(X,Y-.05);h=h*np.clip(d/1.2,.1,1)+.060*np.exp(-((d-.50)/.15)**2)-.03*np.exp(-(d/.36)**2)-.045*np.clip(Y-2,0,9);grid('sand',np.stack([X,Y,h],-1),sa.m);hz=lambda x,y:float(h[np.abs(a-x).argmin(),np.abs(a+3.5-y).argmin()])
    rg=np.random.default_rng(12);sh=mt((.94,.78,.62),(1.,.93,.82),3.,.28,coat=.8)
    for i in range(30):   # bits of shell
        x,y=rg.uniform(-1.6,1.6),rg.uniform(-.85,2.8)
        if math.hypot(x,y)<.62:continue
        R_=rg.uniform(.05,.15);k=6;an=np.sort(rg.uniform(0,6.28,k));tp=[(cos(b)*R_*rg.uniform(.7,1),sin(b)*R_*rg.uniform(.7,1)) for b in an];V1=[(p,q_,.20*R_-(p*p+q_*q_)*1.6) for p,q_ in tp];V2=[(p,q_,z-.024) for p,q_,z in V1];F=[list(range(k)),list(range(2*k-1,k-1,-1))]+[[j,k+j,k+(j+1)%k,(j+1)%k] for j in range(k)];b=mesh('bit',V1+V2,F,sh,False);bv=b.modifiers.new('b','BEVEL');bv.width=.007;bv.segments=2;b.location=(x,y,hz(x,y)+.02);b.rotation_euler=(rg.normal(0,.3),rg.normal(0,.3),rg.random()*6)
    for x,y,R_,c in((-.72,-.42,.13,((.84,.20,.06),(1.,.44,.14))),(.86,.35,.11,((.70,.10,.30),(.98,.34,.52)))):[limb('sf',np.array([(x,y,hz(x,y)+.035),(x+cos(k)*R_*.6,y+sin(k)*R_*.6,hz(x,y)+.032),(x+cos(k)*R_,y+sin(k)*R_,hz(x,y)+.012)]),[R_*.30,R_*.22,R_*.08],mt(*c,8.,.35,coat=.7),12) for k in lin(0,2*pi,6)[:-1]+x]
    wd=mt((.05,.26,.04),(.20,.54,.10),5.,.2,coat=.9)
    for i in range(12):k=lin(0,1,12);A=rg.uniform(0,6.28);b0=V(cos(A)*.46,sin(A)*.42,0);limb('weed',np.stack([b0[0]+np.cos(A+k*1.4)*k*.42,b0[1]+np.sin(A+k*1.2)*k*.38,.075+.02*np.sin(k*7+i)-.03*k],1),np.sin(lin(.5,pi-.1,12))*.026+.003,wd,10,.45)
    Ys=5.2;n=150;Xs,Yy=np.meshgrid(lin(-90,90,n),Ys+lin(0,1,n)**2*185,indexing='ij');m=NT('sea2');v=m.n('TexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=.55;mp=m.n('Mapping');mp.inputs['Location'].default_value=(T*.2,-T*.25,0);m.l(m.obj(),mp.inputs[0]);m.l(mp.outputs[0],v.inputs['Vector']);c=m.mix(m.math('MULTIPLY',m.ramp(v.outputs[0],.08,.02),.6),(.02,.42,.60),(.70,.96,.98));m.set(Base_Color=c,Roughness=.14,Coat_Weight=.8,Emission_Color=c,Emission_Strength=.15);grid('sea2',np.stack([Xs,Yy,-.15+.05*np.sin(Yy*.9-T*1.3+np.sin(Xs*.25))],-1),m.m);[orb((-6+.5*i,Ys+.10+.22*sin(i*1.3+T*.9),-.11),.26,flat((.98,1.,1.),.5,.3,.1),(1.4,.8,.35),12) for i in range(25)]
    skyramp((1.,.62,.36),(.14,.42,.78),1.,(.86,.66,.60),None,T);sx=(-40,190,30);bpy.ops.mesh.primitive_uv_sphere_add(radius=6.5,location=sx,segments=32,ring_count=16);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(glow('sun',(1.,.84,.36),1.9));disc((-41,200,30),52,(1.,.70,.24),.8,2.2);sunlamp((-40,150,52),(0,0,0),2.2,(1.,.74,.46),.2);sunlamp((.7,-.8,.75),(0,0,0),1.5-.5*wk,(1.,.93,.84),.5);s.view_settings.exposure=-.35;cm=flat((1.,.92,.86),.9,0,.3)
    for i in range(6):x=-95+38*i+.4*T;[orb((x+k*7,185,42+14*((i*5)%3)+2.5*cos(k*1.3)),(8,11,8,6)[(k+i)%4],cm,(1.25,.6,.6),14) for k in(-1,0,1,2)]
    z=ease(-.5,4,T);camera((.46-.12*z,-2.75+.44*z,.50+.03*z),(0,0,.285),50,5,2.5-.42*z);fade(s,1-ease(3.85,4.2,T))
SHOTS={'g_'+k:v for k,v in SH.items()}
def run(name,t,w,spp,path):
    s=scene(w,w*16//9,spp);SH[name][0](t,s);print('firs',len([o for o in bpy.data.objects if o.name.split('.')[0]=='p']),[len(m.vertices) for m in bpy.data.meshes if m.name.startswith('fir')]);s.render.filepath=path;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    from PIL import Image
    a=sys.argv;I=[];w=int(a[2])
    for i,q in enumerate(a[1].split()):
        n,t=q.split(':');t0=time.time();run(n,float(t),w,int(a[3]),f'/tmp/gf{i}.png');print('LOOK',n,t,round(time.time()-t0,1),len(bpy.data.objects),flush=True);os.system(f'python3 finish.py /tmp/gf{i}.png /tmp/gff{i}.png .35 .0');I.append(Image.open(f'/tmp/gff{i}.png'))
    W=Image.new('RGB',(sum(x.width for x in I),I[0].height));x=0
    for q in I:W.paste(q,(x,0));x+=q.width
    W.save('/tmp/gfilm.png')
