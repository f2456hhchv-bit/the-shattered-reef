# the close scenes: inside the moon, the taking, the bundle, the eye, what moves below, and Clive
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import captain as C,nell as N,human as H;from nell import *;import scenes as S;from scenes import vn,sky,sunlamp,mist,expo,skyramp,MN;from crew import become;from shots import backdrop
from captain import n1,ease
BT=1.12 # seconds between heartbeats
def beat(t,lo=0.):
    a=t%BT;return lo+(1-lo)*(math.exp(-((a-.10)/.085)**2)+.62*math.exp(-((a-.36)/.11)**2)+.25*math.exp(-((a-.5)/.25)**2))
def point(loc,e,c,r):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=loc;return o
def ember(loc,r,e,t,seed=0):
    # fire inside a skin: dark threads over something very bright
    m=NT('ember');n=m.noise(2.4/r,8,.66);v=m.vor(1.15/r,feature='DISTANCE_TO_EDGE');c=m.mix(m.ramp(n,.32,.66),(1.,.24,.035),(1.,.66,.26));c=m.mix(m.math('MULTIPLY',m.ramp(v,.10,.01),.75),c,(.30,.022,.006));m.set(Base_Color=(0,0,0),Emission_Color=c,Emission_Strength=e)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=64,ring_count=40);o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(m.m);P=np.array([q.co[:] for q in o.data.vertices]);k=1+.05*vn(P/r,1.5,3,seed)+.035*beat(t);o.data.vertices.foreach_set('co',(P*k[:,None]*[1,1,1.16]).astype('f4').reshape(-1));o.visible_shadow=False;return o
def cloak(x,y,h,yaw,seed,m,t,hatm=None):
    q=np.random.default_rng(seed);th=np.linspace(0,2*np.pi,90,endpoint=False);rows=[]
    for k in np.linspace(0,1,36):
        z=h*(.83-.83*k);r=np.interp(k,[0,.05,.13,.3,.7,1],[.055,.095,.215,.25,.30,.40])*h/1.75;f=1+.085*np.sin(th*7+seed+k*2)*k+.05*np.sin(th*13+seed*2)*k+.05*np.sin(th*3+t*1.1+seed+k*3)*k;rows.append(np.stack([np.sin(th)*r*f*(1.08-.10*k),-np.cos(th)*r*f*(.72+.25*k),0*th+z],1))
    o=grid('cloak',np.array(rows),m,True,1);o.location=(x,y,0);o.rotation_euler=(0,0,yaw);hs=bpy.ops.mesh.primitive_uv_sphere_add(radius=.105*h/1.75,location=(x,y,h*.90),segments=32,ring_count=20);p=bpy.context.object;p.scale=(.88,1.,1.18);p.data.materials.append(m);bpy.ops.object.shade_smooth()
    if hatm=='tri':ht=N.hat(h*.90);ht.location=(x,y,h*.935);ht.rotation_euler=(0,0,yaw+3.14)
    elif hatm:
        rw=[np.stack([np.sin(th)*a,-np.cos(th)*a*1.08,0*th+b+.012*np.sin(th*2+seed)*(a>.13)],1) for a,b in((.001,.13),(.07,.125),(.095,.09),(.105,.02),(hatm,-.005),(hatm+.002,-.012))];g=grid('hat',np.array(rw)*h/1.75,m,True,1);g.location=(x,y,h*.93)
# 8. inside the moon
def heart(t,s):
    b=beat(t,.25);c=np.array([0,26.,3.1]);R=70
    w=NT('wall');ve=w.n('TexWave');ve.inputs['Scale'].default_value=.020;ve.inputs['Distortion'].default_value=18;ve.inputs['Detail'].default_value=7;w.l(w.obj(),ve.inputs['Vector']);vein=w.ramp(ve.outputs[1],.80,1.);n=w.noise(.06,9,.62);co=w.mix(w.ramp(n,.3,.7),(.20,.125,.085),(.46,.34,.25));co=w.mix(w.math('MULTIPLY',vein,.85),co,(.16,.020,.012));w.set(Base_Color=co,Roughness=.72,Emission_Color=w.mix(vein,(0,0,0),(.60,.060,.015)),Emission_Strength=.05+.16*b,Normal=w.bump(w.math('ADD',n,w.math('MULTIPLY',vein,.9)),1.6,.8))
    u=np.linspace(0,np.pi,180)[:,None];v=np.linspace(0,2*np.pi,360,endpoint=False)[None];D=np.stack([np.sin(u)*np.cos(v),np.sin(u)*np.sin(v),-np.cos(u)*np.ones_like(v)],-1);d=vn(D.reshape(-1,3),2.3,5,3).reshape(180,360);P=D*(R*(1+.045*d))[...,None]*[1,1,1.25]+[0,34,R*1.25-33];grid('wall',P,w.m,True)
    # the floor: a skin of still water over pale shell
    X,Y=np.meshgrid(np.linspace(-60,60,200),np.linspace(-14,90,200),indexing='ij');wt=NT('floor');nn=wt.noise(.35,8,.6);rr=wt.n('TexWave',wave_type='RINGS',rings_direction='SPHERICAL');rr.inputs['Scale'].default_value=.22;rr.inputs['Phase Offset'].default_value=-t*5.6;rr.inputs['Distortion'].default_value=.5;mp=wt.n('Mapping');mp.inputs['Location'].default_value=(0,-26,0);wt.l(wt.obj(),mp.inputs[0]);wt.l(mp.outputs[0],rr.inputs['Vector']);wt.set(Base_Color=wt.mix(wt.ramp(nn,.35,.65),(.050,.030,.020),(.16,.11,.08)),Roughness=wt.math('ADD',.05,wt.math('MULTIPLY',wt.ramp(nn,.5,.7),.35)),Normal=wt.bump(wt.math('ADD',wt.math('MULTIPLY',rr.outputs[1],.5),wt.math('MULTIPLY',wt.noise(1.1,5),.35)),.06,.35));grid('floor',np.stack([X,Y,0*X],-1),wt.m)
    ember(c,1.35,(5+19*b),t);point(c,5200*(.30+.9*b),(1,.48,.17),1.3)
    # what holds it: pale cords, grown round it and up into the dark
    cm=NT('cord');cm.set(Base_Color=cm.mix(cm.noise(3,6),(.34,.22,.16),(.62,.48,.38)),Roughness=.45,Subsurface_Weight=.4,Subsurface_Scale=.08,Normal=cm.bump(cm.noise(6,7),.04,.7));q=np.random.default_rng(4)
    for i in range(34):
        a=q.uniform(0,6.28);up=i%3>0;k=np.linspace(0,1,40);r0=1.42+.1*q.random();tw=q.uniform(-2.2,2.2);z=(k**1.7*48 if up else -k**1.3*3.6);r=r0*np.interp(k,[0,.06,.2,1],[.3,1.03,.55 if up else 1.35,.9+q.random()*9 if up else 3.2+2*q.random()]);A=a+tw*k**.6*2+.08*np.sin(t*.7+i)*k;X=np.stack([np.cos(A)*r,np.sin(A)*r,(1.45 if up else -1.1)*np.minimum(1,k*8)+z],1)+c;X[:,2]=np.maximum(X[:,2],.02);tube('cord',X,.055+.07*q.random(),cm.m)
    m=NT('cloakm');m.set(Base_Color=(.018,.015,.018),Roughness=.9,Sheen_Weight=.25,Normal=m.bump(m.noise(14,7),.02,.5));T=[(-.55,8.2,1.72,.0,'tri'),(-2.3,9.6,1.84,.2,None),(1.35,9.3,1.66,-.1,.20),(3.0,10.6,1.90,-.25,None),(-3.9,11.2,1.70,.3,.24),(2.2,13.,1.78,-.1,None),(-1.5,13.4,1.62,.05,.17),(4.9,12.8,1.75,-.4,.21),(-5.5,13.6,1.82,.4,None),(.55,14.6,1.69,0,.19)]
    for i,(x,y,h,a,hh) in enumerate(T):
        wk=.55*ease(.2,5.5,t)*(1.6 if i==0 else .4);yy=y+wk;cloak(x+.012*math.sin(t*2.6+i),yy,h+.010*abs(math.sin(t*2.6+i))*(t<5),a,i+1,m.m,t,hh)
        if i in(1,4,7,8,3):
            l=(x+(.42 if x<0 else -.42),yy-.10,.86+.015*math.sin(t*2+i));bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,location=l,segments=16,ring_count=10);bpy.context.object.data.materials.append(glow('lan',(1,.55,.20),60));tube('handle',[(l[0],l[1],l[2]+.05),(l[0],l[1],l[2]+.30)],.008,m.m);point(l,6,(1,.5,.2),.06)
    sky((0,0,0));mist(.0105,(1,.80,.62),60,.35,(0,34),(110,100));z=ease(-1,9,t);camera((.55-.5*z,-1.5+4.2*z,1.15+.75*z),(0,26,4.6-.2*z),27,5.6,16);expo(.55-7*(1-ease(-.4,1.2,t)))
# 9. the taking: from the front, so the glove shuts over the light and her face goes with it
def take(t,s):
    become('nell');ez=C.ez;U=H.U;E=np.array([-.020,-.440,ez-.215]);gr=ease(1.55,2.20,t);b=beat(t+.2,.3);fw=np.array([.36,-.20,.91]);pa=np.array([.10,-.97,-.20])
    PN=pa-fw/np.linalg.norm(fw)*(pa@fw/np.linalg.norm(fw));PN=PN/np.linalg.norm(PN)
    def grip(tt):
        k=ease(-.35,1.45,tt);to=E-fw/np.linalg.norm(fw)*.066-PN*.045;g=(E+np.array([-.235,.13,-.235]))*(1-k)+to*k;p=ease(2.30,3.9,tt);return g+np.array([-.012,.115,-.055])*p+np.array([.0020*n1(tt*1.9,1),.0018*n1(tt*1.6,2),.0020*n1(tt*1.7,3)])
    cu=lambda tt:.10+.18*(1-ease(.2,1.3,tt))+.50*ease(1.50,2.20,tt)
    bl=ease(2.55,2.68,t)*(1-ease(2.74,3.0,t))
    A=dict(head=lambda tt:(.03+.010*n1(tt*.5,4),.17-.03*ease(2.3,3.6,tt)+.010*n1(tt*.6,5),.03),lean=lambda tt:.11-.05*ease(2.3,3.9,tt),grip=lambda tt:(grip(tt),tuple(fw),tuple(pa)),curl=(.04+.87*gr,.06+.06*gr,.06+.36*gr),thumb=.10+.45*gr,pole=(-.55,.02,ez-.62),gaze=lambda tt:(-.03,-.20),wind=lambda tt:.14,
        face=lambda tt:H.add({U+'eye-left-closure':.16+.84*bl,U+'eye-right-closure':.24+.76*bl,U+'mouth-open':.13*ease(.5,1.5,tt)*(1-ease(2.2,2.7,tt))},H.lr('eyebrows-#-down',.10+.45*ease(1.9,2.5,tt))))
    C.captain(t,A);e=E+(grip(t)-grip(2.25))*(t>2.25);dim=1-.90*ease(1.75,2.75,t);ember(e,.030,(2.0+3.6*b)*dim+.6,t);point(e,(2.6+4.6*b)*dim+.16,(1,.46,.15),.026)
    # light that gets past the glove still finds her, until it doesn't
    l=area((E[0],E[1]-.03,E[2]+.05),(0,-.11,ez-.03),(.50+.55*b)*dim,.10,(1,.45,.15))
    q=np.random.default_rng(8);cm=NT('cord2');cm.set(Base_Color=(.46,.31,.23),Roughness=.4,Subsurface_Weight=.5,Subsurface_Scale=.006)
    for i in range(18): # threads that held it, and snap
        a=i/18*6.283+q.uniform(-.1,.1);k=np.linspace(0,1,30);an=E+np.array([math.cos(a)*.027,math.sin(a)*.027,-.020]);d_=.045*(i%6);br=ease(2.22+d_,2.66+d_,t);tp=an*(1-br)+(E+np.array([math.cos(a)*.085,math.sin(a)*.075,-.15]))*br;ft=E+np.array([math.cos(a+.6)*(.10+.1*q.random()),math.sin(a+.6)*.12,-.36]);X=tp[None]*(1-k[:,None])+ft[None]*k[:,None]+np.stack([np.sin(k*6+i)*.012,np.cos(k*5+i)*.010,0*k],1)*np.sin(k*np.pi)[:,None];tube('th',X,.0016+.0015*q.random(),cm.m)
    area((.85,.8,ez+.5),(0,-.04,ez),9,.5,(.42,.60,.95));area((-.9,.6,ez+.3),(0,-.04,ez),4,.4,(.42,.64,1.));sky((.006,.004,.004))
    for i in range(14):
        p=(q.uniform(-2.2,2.2),q.uniform(5,8),ez+q.uniform(-.9,1.2));bpy.ops.mesh.primitive_uv_sphere_add(radius=.04,location=p,segments=12,ring_count=8);bpy.context.object.data.materials.append(glow('g',(1,.40,.12),q.uniform(1,5)*(.25+.75*dim)))
    z=ease(-.5,4.5,t);camera((.115-.03*z,-1.36+.07*z,ez-.205+.02*z),(-.008,-.20,ez-.105+.006*z),60,4.0,1.00-.10*z+.14*ease(2.3,3.2,t));expo(.20)
# 10. what it is like to hold it
def bundle(c,t,br):
    o=C.clothm('sack',(.10,.075,.045),(.27,.21,.13),1500,.2,.2);u=np.linspace(0,np.pi,60)[:,None];v=np.linspace(0,2*np.pi,90,endpoint=False)[None];D=np.stack([np.sin(u)*np.cos(v),np.sin(u)*np.sin(v),np.cos(u)*np.ones_like(v)],-1);f=vn(D.reshape(-1,3),1.9,5,7).reshape(60,90);fo=np.abs(vn(D.reshape(-1,3)*[1,1,.35],4.5,3,2).reshape(60,90));r=.062*(1+.10*f-.14*fo*np.sin(u)+.030*br);P=D*r[...,None]*[1,.92,1.05];P[:,:,2]+=.030*np.exp(-(u/.30)**2);g=grid('sack',P+c,None,True,2);g.visible_shadow=False;N_=NT('sackm');a=N_.attr('thin');n=N_.noise(95,6,.7);cl=N_.mix(N_.ramp(N_.noise(30,8),.3,.7),(.10,.072,.042),(.28,.215,.135));N_.set(Base_Color=cl,Roughness=.9,Normal=N_.bump(n,.0012,.8),Emission_Color=(1,.36,.085),Emission_Strength=N_.math('MULTIPLY',N_.math('ADD',a,.035),.9+7.*br));g.data.materials.append(N_.m);x=g.data.attributes.new('thin','FLOAT','POINT');x.data.foreach_set('value',(np.clip(.95-fo*4.2,0,1)**3*np.exp(-((u-1.3)/.9)**2)).astype('f4').reshape(-1))
def hold(t,s):
    become('nell');ez=C.ez;U=H.U;up=lambda tt:ease(1.9,3.3,tt);b=beat(t+.3,.12);g=lambda tt:np.array([-.085+.0015*n1(tt*1.2,1),-.300,ez-.335+.006*math.sin(tt*1.55)])
    bl=lambda tt:max(ease(a-.15,a,tt)*(1-ease(a+.04,a+.34,tt)) for a in(1.0,3.9))
    A=dict(head=lambda tt:(.06-.13*up(tt)+.010*n1(tt*.4,5),.27-.28*up(tt)+.010*n1(tt*.5,6),.05-.03*up(tt)),lean=lambda tt:.06-.03*up(tt),grip=lambda tt:(g(tt),(.93,-.30,-.10),(-.05,-.22,.97)),curl=(.42,.55,.5),thumb=.35,pole=(-.48,.02,ez-.55),gaze=lambda tt:(-.02*up(tt),-.24*(1-up(tt))+.02),wind=lambda tt:.45+.2*n1(tt*.8,9),face=lambda tt:H.add({U+'eye-left-closure':min(1,.30*(1-up(tt))+bl(tt)),U+'eye-right-closure':min(1,.32*(1-up(tt))+.1+bl(tt)),U+'mouth-open':.07*ease(2.4,3.1,tt),U+'mouth-depression':.25*ease(2.2,3.4,tt)},H.lr('eyebrows-#-inner-up',.55*ease(2.,3.2,tt)) if (U+'eyebrows-left-inner-up') in KEYS else {},H.lr('eyebrows-#-down',.35*(1-up(tt)))))
    C.captain(t,A);c=g(t)+np.array([.082,-.040,.062]);bundle(c,t,b);point(c+np.array([0,-.005,.0]),1.5+5.5*b,(1,.42,.13),.03)
    area((.75,.85,ez+.55),(0,-.04,ez),13,.5,(.46,.68,1.));area((-.9,.6,ez+.3),(0,-.04,ez),3.,.4,(.42,.64,1.));area((.55,-1.,ez+.35),(0,-.1,ez),1.5,.6,(.40,.60,.95));backdrop(s,moon=(-2.6,25,ez+1.9),seed=9,t=t);z=ease(-.5,5.5,t);camera((.06-.04*z,-1.34+.16*z,ez-.09+.03*z),(-.005,-.12,ez-.115+.035*z),58,2.8,1.16-.14*z);expo(.05)
KEYS={k[8:-6] for k in H._t.files if k.startswith('targets/') and k.endswith('.index')}
# 12. the eye
def eye(t,s):
    become('nell');ez=C.ez;U=H.U;fl=ease(1.35,1.75,t);w=ease(1.0,1.6,t);e=C.EYE[0];bl=ease(.28,.40,t)*(1-ease(.44,.70,t))
    A=dict(head=lambda tt:(-.06+.004*n1(tt*.6,5),-.02,0.),lean=lambda tt:.03,grip=lambda tt:(None,None,None),gaze=lambda tt:(-.05,.05),wind=lambda tt:.5,face=lambda tt:H.add({U+'eye-left-closure':min(1,.06+bl-.12*w),U+'eye-right-closure':.15+bl*.8},H.lr('eyebrows-#-down',.35*(1-w))))
    C.captain(t,A);b=beat(t*1.9,.2);area((.10,-1.5,ez+.10),(.03,-.1,ez),.4+4.5+5.*b*(1-fl)+75*fl**2,.55,(1,.50+.25*fl,.20+.35*fl));area((.9,.3,ez+.4),(0,-.05,ez),9,.4,(.45,.66,1.));area((-.6,-.9,ez+.3),(0,-.1,ez),3.2,.5,(.42,.6,.95));backdrop(s,moon=(-9,25,ez),seed=2,t=t);p=C.R0;c=np.array([e[0]+.004,-.112,ez-.004+.0015]);d=.40-.030*t;camera((c[0]+.02,c[1]-d,c[2]+.004),tuple(c),92,5.6,d-.004);expo(.35+1.3*fl)
# 17. what moves below
def under(t,s):
    sky((.001,.007,.010));g=NT('belly');n=g.noise(.07,10,.64);g.set(Base_Color=g.mix(g.ramp(n,.35,.65),(.20,.20,.17),(.62,.60,.52)),Roughness=.9,Normal=g.bump(g.noise(.22,9,.68),1.4,.9))
    for i,(x,y,r,dp) in enumerate([(-34,95,30,17),(38,120,38,22),(-70,190,52,30),(30,235,48,28),(95,260,55,34),(-10,330,70,36)]):
        u=np.linspace(0,1,70)[:,None];v=np.linspace(0,2*np.pi,160,endpoint=False)[None];lob=1+.18*np.sin(v*2+i)+.08*np.sin(v*5+i*2);rr=r*lob*np.sin(u*np.pi/2)**.75;P=np.stack([x+np.cos(v)*rr,y+np.sin(v)*rr,58-dp*np.cos(u*np.pi/2)**.8*np.ones_like(v)],-1);d=vn(P.reshape(-1,3),.06,6,i*7).reshape(70,160);P[...,2]+=d*4.5;P[...,0]+=d*3;grid('belly',P,g.m,True,1)
    # the ceiling of the sea
    sf=NT('ceil');a=sf.noise(.05,6,.6);ca=sf.vor(.10);sf.set(Base_Color=(0,0,0),Emission_Color=sf.mix(sf.ramp(a,.38,.62),(.05,.22,.22),(.40,.72,.60)),Emission_Strength=.62);o=mesh('ceil',[(-400,-60,60),(400,-60,60),(400,620,60),(-400,620,60)],[[0,1,2,3]],sf.m,False);o.location=(t*.6,0,0);o.visible_shadow=False;sunlamp((60,260,300),(0,120,0),9,(.62,.95,.85),.06)
    # the back of something: a spine, folded plumage, no end to it in sight
    L=330;x0=-128+24*t+1.5*t*t;u=np.linspace(0,1,420)[:,None];v=np.linspace(0,2*np.pi,220,endpoint=False)[None];rad=np.interp(u,[0,.10,.30,.55,.8,1],[1.,10,25,27,15,1.]);rad=rad*(1+.0*u);cx=x0+L*(u-.62);bend=9*np.sin(u*4.2-t*.8)*(.3+.7*(1-u));cy=118+26*np.sin(u*2.4+.5)+bend*.6;cz=-9+8*np.sin(u*3.1)+.55*bend;row=np.floor(u*95);fr=u*95-row;sc=np.abs(((v/(2*np.pi)*46+.5*(row%2))%1)*2-1);lip=(1-fr)*.9*(1-.75*sc**2);P=np.stack([cx*np.ones_like(v),cy+np.cos(v)*(rad*.95+lip),cz+np.sin(v)*(rad*.80+lip)+2.6*np.exp(-((v-np.pi/2)/.16)**2)*np.abs(np.sin(u*64))**.5*(rad/25)],-1)
    f=NT('hide');n=f.noise(.10,9,.66);f.set(Base_Color=f.mix(f.ramp(n,.3,.7),(.030,.042,.044),(.15,.18,.165)),Roughness=.55,Normal=f.bump(f.noise(.7,8,.7),.5,.7));P[...,0]-=lip*.9;grid('back',P,f.m,True)
    # motes
    q=np.random.default_rng(3);mm=glow('mote',(.5,.9,.8),.8)
    for i in range(70):
        p=np.array([q.uniform(-16,16),q.uniform(10,45),q.uniform(2,34)])+np.array([.5*math.sin(t*.5+i)+.35*t,0,.25*math.cos(t*.4+i)]);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=q.uniform(.02,.06),location=p);bpy.context.object.data.materials.append(mm)
    cu=mist;mist(.0085,(.07,.34,.36),62,.60,(0,270),(900,700));sk=1.3*ease(1.2,3.,t)*(1-ease(4.,6.,t));camera((1.5-.3*t+.03*sk*n1(t*5,1),-4+.9*t,12+.35*t+.03*sk*n1(t*5,2)),(0,110,26-1.2*t),25,8,90,.03*math.sin(t*.5));expo(.75-7*ease(4.5,5.2,t)-6*(1-ease(-.5,.7,t)))
# 18. Clive
def skull(m):
    nu,nv=170,150;u=np.linspace(0,1,nu);v=np.linspace(0,2*np.pi,nv,endpoint=False);x=np.interp(u,[0,1],[-.5,.62]);w=np.interp(u,[0,.03,.10,.24,.38,.47,.52,.62,.80,.93,1],[.02,.15,.245,.285,.255,.17,.125,.110,.080,.045,.006]);hu=np.interp(u,[0,.03,.10,.24,.38,.47,.54,.66,.82,.93,1],[.02,.15,.26,.305,.265,.185,.155,.140,.105,.05,.004]);hl=np.interp(u,[0,.03,.10,.24,.38,.47,.56,.80,.93,1],[.02,.12,.17,.165,.12,.085,.060,.045,.03,.004]);from scipy.ndimage import gaussian_filter1d as gf;w,hu,hl=[gf(a,3.5,mode='nearest') for a in(w,hu,hl)];zc=np.interp(u,[0,.25,.5,.75,.9,1],[.0,.02,-.005,-.03,-.085,-.185]);zc=gf(zc,6,mode='nearest')
    X=np.zeros((nu,nv,3))
    for j,a in enumerate(v):s_,c_=math.sin(a),math.cos(a);X[:,j]=np.stack([w*np.sign(c_)*abs(c_)**.9,-x,zc+np.where(s_>0,hu,hl)*s_],1)
    for sd in(-1,1):
        for c,r,d,sq in(((sd*.225,.005,.050),.118,.17,1.),((sd*.115,-.155,.055),.036,.055,1.8)): # the eye, the nostril
            q=(X-np.array(c))/np.array([1,sq,1]);k=np.linalg.norm(q,axis=-1)/r;f=np.clip(1-k**2.6,0,1)**.6;rim=np.exp(-((k-1.08)/.14)**2)*.011;dr=np.array([-sd,0,-.05]);X=X+f[...,None]*d*dr-rim[...,None]*dr
    X=X+(vn(X.reshape(-1,3),5,5,2).reshape(nu,nv)*.006)[...,None]*np.array([1,1,1]);o=grid('skull',X,m,True,1);return o
def clive(t,s):
    bo=NT('bone');n=bo.noise(7,9,.66);cr=bo.vor(5.,feature='DISTANCE_TO_EDGE');c=bo.mix(bo.ramp(n,.32,.68),(.36,.27,.17),(.78,.70,.56));c=bo.mix(bo.math('MULTIPLY',bo.ramp(cr,.022,.0),.75),c,(.10,.065,.04));c=bo.mix(bo.math('MULTIPLY',bo.ramp(bo.noise(2.2,7,.7),.52,.68),.6),c,(.13,.12,.055));bo.set(Base_Color=c,Roughness=.55,Subsurface_Weight=.25,Subsurface_Scale=.02,Normal=bo.bump(bo.math('ADD',n,bo.math('MULTIPLY',bo.ramp(cr,0,.05),.5)),.022,.9))
    wk=ease(1.35,1.75,t)*(1-.75*(ease(1.85,1.95,t)*(1-ease(2.0,2.12,t))));tn=ease(2.35,2.95,t);tl=ease(2.9,3.3,t);tw=.02*math.exp(-abs(t-1.45)*9)*math.sin(t*60)
    root=bpy.data.objects.new('r',None);link(root);o=skull(bo.m);o.parent=root;root.location=(0,0,.155+.012*tn);root.rotation_euler=(.10-.20*tn+tw,.17-.30*tl+.06*tn,.95-.90*tn+tw)
    for sd in(-1,1):
        e=ember((sd*.135,.005,.050),.030,.02+16*wk,t,sd);e.data.materials.clear();e.data.materials.append(glow('soul',(.25,.85,1.),.01+9*wk));e.parent=root
    bpy.context.view_layer.update()
    if wk>.02:
        for sd in(-1,1):p=root.matrix_world@Vector((sd*.185,.0,.052));point(p,1.5*wk,(.25,.80,1.),.03)
    sa=NT('sand');q=sa.noise(2.2,9,.65);g=sa.noise(160,4,.8);wet=sa.ramp(sa.noise(.9,6,.6),.40,.62);sa.set(Base_Color=sa.mix(wet,sa.mix(q,(.40,.33,.23),(.62,.54,.41)),(.15,.115,.075)),Roughness=sa.math('SUBTRACT',.85,sa.math('MULTIPLY',wet,.62)),Normal=sa.bump(sa.math('ADD',sa.math('MULTIPLY',q,1.),sa.math('MULTIPLY',g,.10)),.05,.8));a=np.linspace(-1,1,260);a=np.sign(a)*np.abs(a)**1.8*14;X,Y=np.meshgrid(a,a+3.5,indexing='ij');P=np.stack([X,Y,0*X],-1);h=vn(P.reshape(-1,3),.9,6).reshape(X.shape)*.075+vn(P.reshape(-1,3),.16,3,4).reshape(X.shape)*.22;r=np.hypot(X,Y);h=h*np.clip(r/1.2,.15,1)+.055*np.exp(-((r-.46)/.16)**2)-.05*np.exp(-(r/.33)**2)-.035*np.clip(Y-2,0,9);P[...,2]=h;grid('sand',P,sa.m)
    rg=np.random.default_rng(12);sh=NT('bits');sh.set(Base_Color=sh.mix(sh.noise(9,6),(.66,.60,.50),(.90,.86,.78)),Roughness=.6)
    for i in range(46): # broken white shell, half sunk
        x,y=rg.uniform(-1.7,1.7),rg.uniform(-.9,2.8)
        if math.hypot(x,y)<.52:continue
        R=rg.uniform(.03,.15);k=rg.integers(5,8);an=np.sort(rg.uniform(0,6.28,k));top=[(math.cos(b)*R*rg.uniform(.6,1),math.sin(b)*R*rg.uniform(.6,1),0) for b in an];V=[(a_[0],a_[1],.10*R*2-(a_[0]**2+a_[1]**2)*1.6) for a_ in top];V2=[(a_[0],a_[1],a_[2]-.014) for a_ in V];f=[list(range(k)),list(range(2*k-1,k-1,-1))]+[[j,k+j,k+(j+1)%k,(j+1)%k] for j in range(k)];b=mesh('bit',V+V2,f,sh.m,False);b.location=(x,y,float(h[np.abs(a-x).argmin(),np.abs(a+3.5-y).argmin()])+.012);b.rotation_euler=(rg.normal(0,.35),rg.normal(0,.35),rg.random()*6)
    wm=NT('weed');wm.set(Base_Color=(.030,.050,.014),Roughness=.25)
    for i in range(16):
        k=np.linspace(0,1,24);A=rg.uniform(0,6.28);b0=np.array([math.cos(A)*.40,math.sin(A)*.36]);X=np.stack([b0[0]+np.cos(A+k*2*rg.normal(0,.8))*k*.5,b0[1]+np.sin(A+k*1.5)*k*.45,.055+.02*np.sin(k*9+i)-.03*k],1);tube('weed',X,.008+.006*rg.random(),wm.m)
    S_=S.NT('sea2');S_.set(Base_Color=(.010,.040,.045),Roughness=.10,Normal=S_.bump(S_.noise(1.6,8,.6),.06,.6));P=np.stack([*np.meshgrid(np.linspace(-90,90,240),np.linspace(5.5,190,240),indexing='ij'),np.zeros((240,240))],-1);P[...,2]=-.16+.06*np.sin(P[...,1]*.9-t*1.3+np.sin(P[...,0]*.25))+.05*vn(P.reshape(-1,3)+[0,0,t*.5],.5,4).reshape(240,240);grid('sea2',P,S_.m)
    skyramp((.72,.40,.20),(.045,.11,.20),.9,(.36,.30,.28),(.85,.50,.31),t);sx=(-48,190,34);bpy.ops.mesh.primitive_uv_sphere_add(radius=5.5,location=sx,segments=32,ring_count=16);bpy.context.object.data.materials.append(glow('sun',(1,.72,.40),14));sunlamp(sx,(0,0,0),4.2,(1,.62,.34),.05);sunlamp((.7,-.8,.9),(0,0,0),.75,(.60,.75,1.),.5)
    z=ease(-.5,4,t);camera((.40-.12*z,-2.45+.42*z,.36+.03*z),(0,0,.215),52,3.2,2.25-.42*z);expo(.05-8*ease(3.85,4.2,t))
SHOTS=dict(heart=(heart,120),take=(take,60),hold=(hold,75),eye=(eye,38),under=(under,75),clive=(clive,64))
if __name__=='__main__':
    from PIL import Image
    a=sys.argv;I=[]
    for i,q in enumerate(a[1].split()):
        n,t=q.split(':');t0=time.time();w=int(a[2]);s=scene(w,w*16//9,int(a[3]));SHOTS[n][0](float(t),s);b0=time.time()-t0;s.render.filepath=f'/tmp/cl{i}.png';bpy.ops.render.render(write_still=True);print('LOOK',n,t,'build',round(b0,1),'draw',round(time.time()-t0-b0,1),flush=True);os.system(f'python3 finish.py /tmp/cl{i}.png /tmp/clf{i}.png .35 .15');I.append(Image.open(f'/tmp/clf{i}.png'))
    W=Image.new('RGB',(sum(x.width for x in I),I[0].height));x=0
    for im in I:W.paste(im,(x,0));x+=im.width
    W.save(a[4])
