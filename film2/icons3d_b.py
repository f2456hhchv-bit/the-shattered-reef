# fish, food, and what you dig up or cut down
from icons3d import *
def fish(T,pr,back,belly,pat=None,fins=None,rough=.28,eye_=True,thick=.55,tail=(.30,.34),col2=None,bend=0.,finc=None,y=0.,eo=None,steam=False):
    """pr: (x 0..1 nose to tail, top, bottom). pat(u,v): 0..1 how much of the dark pattern"""
    n,k=70,40;xs=lin(0,1,n);tp=np.interp(xs,*zip(*[(a,b) for a,b,_ in pr]));bt=np.interp(xs,*zip(*[(a,c) for a,_,c in pr]));from scipy.ndimage import gaussian_filter1d as G;tp[1:-1]=G(tp,1.6)[1:-1];bt[1:-1]=G(bt,1.6)[1:-1];th=np.linspace(0,2*pi,k,endpoint=False);X=[];C=[];bd=lambda u:bend*sin(u*pi)
    for u,a,b in zip(xs,tp,bt):
        for t in th:
            v=cos(t);z=(a+b)/2+(a-b)/2*v;yy=-(a-b)/2*thick*sin(t);X.append((.85-1.55*u,yy+y,z+bd(u)));q=np.clip((v+.15)/.5,0,1);q=q*q*(3-2*q);c=np.array(belly)*(1-q)+np.array(back)*q
            if pat:p=pat(u,v);c=c*(1-p)+np.array(col2 or tuple(x*.25 for x in back))*p
            C.append(c)
    m=NT('fish');a=m.n('Attribute');a.attribute_name='col';sc=m.vor(34.,feature='F1');n_=m.noise(7,7,.6);cc=m.mix(m.math('MULTIPLY',m.ramp(sc,.25,.65),.30),a.outputs['Color'],(0.,0.,0.));cc=m.mix(m.math('MULTIPLY',m.ramp(n_,.5,.75),.25),cc,(.9,.85,.7));m.set(Base_Color=cc,Roughness=rough,Coat_Weight=.5,Coat_Roughness=.12,Metallic=.15,Normal=m.bump(sc,.010,.5))
    o=grid('fish',T(np.array(X).reshape(n,k,3)),m.m,True,1);at=o.data.attributes.new('col','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.column_stack([np.clip(np.array(C),0,1),np.ones(n*k)]).astype('f4').ravel())
    fc=finc or tuple(x*.9 for x in back);fm=mt(tuple(x*.35 for x in fc),fc,9.,.4,st=(1.2,1.2,9),coat=.3)
    def fin(P0,P1,y_=0.):   # from base line to outer line
        X=np.array([[np.array(a)*(1-w)+np.array(b)*w for w in lin(0,1,7)] for a,b in zip(P0,P1)]);grid('fin',T(X+V(0,y+y_,0)),fm,False,1,.018)
    z1=(tp[-1]+bt[-1])/2;tl,tw=tail;q=lin(-1,1,15);fin([(-.66,0,z1+.05*a) for a in q],[(-.70-tl*(.45+.55*abs(a)**1.3),0,z1+tw*a) for a in q])
    for u0,u1,side,h,lean in fins or [(.28,.66,1,.17,.10),(.55,.72,-1,.12,.08)]:
        us=lin(u0,u1,12);e=tp if side>0 else bt;fin([(.85-1.55*u,0,np.interp(u,xs,e)-.02*side+bd(u)) for u in us],[(.85-1.55*u-lean,0,np.interp(u,xs,e)+bd(u)+side*h*(1-((u-u0)/(u1-u0))*.75)*min(1,(u-u0)/(u1-u0)*5+.25)) for u in us])
    i=.27;ym=-(np.interp(i,xs,tp)-np.interp(i,xs,bt))/2*thick;zm=(np.interp(i,xs,tp)+np.interp(i,xs,bt))/2+bd(i);fin([(.85-1.55*i,ym,zm-.02+.05*a) for a in q],[(.85-1.55*i-.20,ym-.05,zm-.06+.08*a) for a in q])
    ex=eo or (.085,.30);u=ex[0];h=(np.interp(u,xs,tp)-np.interp(u,xs,bt))/2;zc=(np.interp(u,xs,tp)+np.interp(u,xs,bt))/2+bd(u)+h*ex[1]
    if eye_:p=T(V(.85-1.55*u,y-h*thick*.80,zc));eye(tuple(p),h*.30,(.70,.55,.16) if eye_ is True else eye_,look=(0,-1,0),pr=.52,ir=.80)
    t=lin(-1,1,14);uu=.185;P=[(.85-1.55*(uu+.030*(1-a*a)),y-(np.interp(uu,xs,tp)-np.interp(uu,xs,bt))/2*thick*math.sqrt(max(0,1-(a*.72)**2))-.006,(np.interp(uu,xs,tp)+np.interp(uu,xs,bt))/2+bd(uu)+(np.interp(uu,xs,tp)-np.interp(uu,xs,bt))/2*.72*a) for a in t];tube('gill',T(np.array(P)),.010,mt(tuple(x*.25 for x in back)))
    a=lin(0,1,8);tube('mouth',T(np.array([(.845-.11*q_,y-h*thick*(.28+.55*q_),(tp[0]+bt[0])/2-.015-.02*q_+bd(0)) for q_ in a])),.008,mt(tuple(x*.2 for x in back)))
SL=[(0,.02,-.02),(.05,.08,-.07),(.18,.15,-.15),(.38,.18,-.20),(.60,.13,-.15),(.85,.055,-.055),(1,.04,-.04)]
DK=[(0,.03,-.05),(.05,.12,-.12),(.18,.21,-.22),(.38,.25,-.29),(.60,.17,-.20),(.85,.06,-.07),(1,.045,-.045)]
CB,CY=(.42,.145,.035),(.80,.42,.12);grill=lambda u,v:float(sin((u*1.+v*.05)*46)>.78)*.85*(v>-.6)
def cooked(T,pr,**k):fish(T,pr,CB,CY,lambda u,v:max(grill(u,v),.35*(v>.7)),col2=(.05,.018,.008),rough=.35,eye_=(.75,.72,.62),finc=(.30,.10,.03),**k)
def plate(T,rim=(.06,.12,.34),c=(.78,.77,.72)):
    F=lambda P:T(np.asarray(P)*[1,.34*0+1,1]);tilt=turn(0);a=np.linspace(0,2*pi,80,endpoint=False);f=lambda R:np.array([[(r*cos(t),-.30*0+r*sin(t)*.90*-1*.62,r*sin(t)*.62+h) for t in a] for r,h in R]);m=mt(c,tuple(x*1.05 for x in c),3.,.18,coat=1.);grid('plate',T(f([(.001,-.05),(.55,-.05),(.64,-.02),(.92,.045),(.95,.045),(.93,.02),(.60,-.09),(.001,-.10)])),m,True,1);b=mt(rim,rough=.18,coat=1.)
    for r,w in((.86,.026),(.70,.010)):tube('rim',T(np.array([(r*cos(t),-.558*r*sin(t)-.012,r*.62*sin(t)+.03+(.012 if r>.8 else -.008)) for t in a])),w,b,True)
def leaf(T,p,d,L,w,m,up=.3):q=lin(0,1,10);d=V(*d);d/=np.linalg.norm(d);e=np.cross(d,[0,1.,0]);grid('leaf',T(np.array([[V(*p)+d*L*a+e*w*b_*sin(a**.8*pi)**.9+V(0,-up*L*sin(a*2.4)*.4+.04*abs(b_),0) for b_ in(-1,-.5,0,.5,1)] for a in q])),m,False,1,.010)
green=lambda a=(.035,.095,.020),b=(.12,.26,.055):mt(a,b,8.,.45,coat=.2)
def lemon(T,c,r=.16):
    t=lambda P:T(np.asarray(P)+V(*c));F=lambda P:t(np.asarray(P)[...,[0,2,1]]*[1,-1,1]);turned(F,[(.001,.05),(r*.86,.05),(r,.035),(r,-.03),(.001,-.04)],mt((.85,.60,.05),rough=.4));turned(F,[(.001,.056),(r*.80,.056)],mt((.95,.86,.48),rough=.35))
    for i in range(8):a=i*pi/4;blade(t,[(0,0,0,0,0)]*2,green()) if 0 else tube('seg',t(np.array([(cos(a)*.02,-.062,sin(a)*.02),(cos(a)*r*.78,-.062,sin(a)*r*.78)])),.007,mt((.95,.93,.75)))
def steam(x,z,h=.5,s=1.,c=(.75,.74,.70)):t=lin(0,1,20);limb('_st' if 0 else 'st',np.stack([x+.07*s*np.sin(t*7),0*t-.1,z+h*t],1),.028*np.sin(t*pi)**.6+.004,mt(c,rough=.9,emit=.25),10)
T0=turn(0)
@icon
def sprat():[fish(turn(d,.66,x,z,y),SL,(.075,.155,.215),(.72,.73,.70),lambda u,v:.5*(abs(v-.25)<.10),thick=.6) for d,x,z,y in((-6,-.05,.42,0),(5,.12,.0,-.1),(-4,-.06,-.42,0))]
@icon
def trout():r=np.random.default_rng(3);S=r.uniform([.18,-.35],[.92,1.],(70,2));fish(turn(-18),DK,(.145,.165,.045),(.74,.66,.42),lambda u,v:float(min((S[:,0]-u)**2*9+(S[:,1]-v)**2)<.006),col2=(.045,.03,.018),bend=.10)
@icon
def mackerel():fish(turn(-30),SL,(.02,.18,.24),(.76,.77,.73),lambda u,v:float(sin(u*62+sin(v*7)*1.4)>.25)*(v>.12),col2=(.008,.030,.045),bend=.14,tail=(.30,.30))
@icon
def cod():
    r=np.random.default_rng(5);S=r.uniform([.15,-.1],[.95,1.],(60,2));P=[(0,.03,-.07),(.05,.14,-.16),(.18,.23,-.27),(.38,.25,-.30),(.60,.15,-.17),(.85,.055,-.06),(1,.04,-.04)];T=turn(-10);fish(T,P,(.30,.19,.075),(.78,.72,.58),lambda u,v:.65*float(min((S[:,0]-u)**2*6+(S[:,1]-v)**2)<.010)+.0,col2=(.11,.06,.025),fins=[(.24,.42,1,.15,.08),(.44,.64,1,.13,.08),(.66,.86,1,.11,.07),(.48,.66,-1,.10,.08)],tail=(.20,.18));tube('bar',T(smooth([(.74,-.06,-.12),(.72,-.09,-.24),(.66,-.10,-.30)],8)),.016,mt((.6,.5,.35)))
@icon
def tunny():
    T=turn(-16);P=[(0,.02,-.03),(.05,.13,-.13),(.18,.25,-.25),(.38,.31,-.31),(.60,.22,-.22),(.85,.05,-.05),(1,.028,-.028)];fish(T,P,(.025,.10,.22),(.70,.73,.75),None,fins=[(.30,.44,1,.20,.16),(.50,.60,1,.26,.24),(.52,.62,-1,.24,.24)],tail=(.34,.44),finc=(.04,.16,.30));y=mt((.80,.55,.06),rough=.4)
    for i in range(6):
        for s in(1,-1):u=.66+.045*i;h=np.interp(u,[.6,.85,1],[.22,.05,.028]);x=.85-1.55*u;slab(T,[(x+.02,s*h),(x-.03,s*h),(x-.06,s*(h+.06))][::-s],.02,y,.003)
@icon
def sole():
    r=np.random.default_rng(8);S=r.uniform(-1,1,(60,2));T=turn(8);pts=[];g=np.linspace(0,2*pi,64,endpoint=False);X=[];C=[]
    for q in lin(0,1,20):
        for a in g:x=.72*q*cos(a);z=.50*q*sin(a)*(1+.10*cos(a));X.append((x,-.13*(1-q**2.2),z));d=np.min((S[:,0]*.75-x)**2+(S[:,1]*.5-z)**2);c=V(.34,.215,.085)*(.55+.45*(d>.0035)) if q<.84 else V(.16,.15,.08)*(.6+.5*(sin(a*64)>0));C.append(c)
    o=grid('sole',T(np.array(X).reshape(20,64,3)),__import__('beast').skinmat('solem',.35,(18,.02),coat=.4),True,1);at=o.data.attributes.new('col','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.column_stack([np.array(C),np.ones(len(C))]).astype('f4').ravel());fm=mt((.06,.05,.02),(.26,.20,.09),9.,.45,st=(1.2,1.2,9.),rot=pi/2);q=lin(-1,1,13);grid('tl',T(np.array([[V(-.66,0,.10*a)*(1-w)+V(-.96+.05*a*a,0,.25*a)*w for w in(0,.5,1)] for a in q])),fm,False,1,.02)
    [eye(tuple(T(V(x,-.13,z))),.070,(.72,.52,.14),look=(.3,-1,.3),pr=.5,ir=.8) for x,z in((.50,.13),(.47,-.07))];tube('m',T(smooth([(.70,-.04,-.10),(.60,-.09,-.14),(.54,-.10,-.20)],8)),.012,mt((.05,.03,.02)))
@icon
def eel():
    P=smooth([(.52,0,.10),(.20,-.12,-.02),(-.18,-.08,.20),(-.45,0,.58),(-.72,0,.42),(-.78,0,.02),(-.48,0,-.44),(.0,0,-.66),(.45,0,-.60),(.78,0,-.28)],60)[::-1];q=lin(0,1,60);m=mt((.018,.045,.040),(.075,.135,.110),7.,.14,coat=1.,bump=.01);limb('eel',P,np.interp(q,[0,.1,.5,.85,.94,1],[.01,.055,.115,.120,.125,.065]),m,24);limb('bel',P+V(0,-.02,-.035),np.interp(q,[0,.1,.5,.85,.94,1],[.005,.040,.095,.10,.105,.045]),mt((.55,.53,.36),rough=.2,coat=1.),20);T=np.gradient(P,axis=0);N=np.stack([-T[:,2],0*q,T[:,0]],1);N/=np.linalg.norm(N,axis=1)[:,None];grid('f',np.array([[P[i]+N[i]*(.07+w*.10*min(1,i/9)) for w in(0,.5,1)] for i in range(0,48)]),mt((.02,.05,.05),(.09,.18,.16),9.,.3,coat=.4),False,1,.014);eye((.44,-.115,.135),.042,(.72,.55,.12),look=(.1,-1,.1),pr=.5,ir=.85);tube('m',smooth([(.57,-.06,.08),(.46,-.13,.045),(.36,-.16,.05)],8),.010,mt((.01,.015,.015)))
@icon
def csprat():[cooked(turn(d,.72,x,z,y),SL,thick=.6) for d,x,z,y in((-4,.02,.30,0),(3,.0,-.30,0))];rodd(turn(4),(-.06,.0,-.96),(-.06,.0,.96),.030,wood_(*K.PALE,rot=0))
@icon
def ctrout():plate(T0);cooked(turn(-6,.80,.05,.10,-.42),DK);leaf(T0,(-.45,-.52,-.26),(-.8,0,-.35),.34,.085,green());leaf(T0,(-.45,-.52,-.26),(-.9,0,.10),.30,.075,green());lemon(T0,(.50,-.62,-.24),.17)
def board(T,w=.92,h=.44,z=-.1):
    sh=lambda P:T(np.stack([P[...,0]+P[...,2]*.22,P[...,1]-P[...,2]*.8,P[...,2]],-1));slab(sh,[(-w,z-h),(w,z-h),(w,z+h),(-w,z+h)],.13,wood_((.14,.065,.028),(.42,.235,.115),pi/2),.03)
@icon
def cmackerel():board(T0);[cooked(turn(-7,.82,x,z,y),SL,thick=.6) for x,z,y in((.07,.16,-.25),(-.02,-.24,-.55))];T=turn(38,.62,.72,.18,-.70);blade(T,[(.0+.95*t,-.10*k,0,.11*k,1) for t,k in zip(lin(0,1,8),(1,1,1,1,.95,.8,.5,.03))],steel(),.04);rodd(T,(0,0,-.55),(0,0,0),.07,wood_())
@icon
def burnt():m=(.020,.018,.017);fish(turn(-6,1.,0,-.20),DK,m,(.045,.040,.036),lambda u,v:float(sin(u*40+v*9)>.9),col2=(.50,.10,.01),rough=.85,eye_=(.55,.52,.46),finc=(.03,.026,.024));steam(-.15,.20,.62);steam(.18,.20,.50)
def bowl(T,c=(.045,.09,.27),c2=(.74,.73,.68),R=.84,h=.50,z=-.62,ins=(.28,.16,.06)):
    k=.40;a=np.linspace(0,2*pi,72,endpoint=False);f=lambda R_:T(np.array([[(r*cos(t),-r*sin(t),zz+k*r*-sin(t)*-1*-1) for t in a] for r,zz in R_]));m=mt(c,tuple(x*1.3 for x in c),4.,.2,coat=1.);m2=mt(c2,rough=.2,coat=1.);pr=[(.001,0),(.30,0),(.32,.05),(.34,.07),(.60,.20),(.76,.36),(R,h)];grid('bowl',f([(r,z+h_) for r,h_ in pr]),m2,True,1);grid('band',f([(.775,z+.345),(R+.016,z+h-.03),(R+.016,z+h+.02),(R-.03,z+h+.03),(R-.06,z+h-.03)]),m,True,1);grid('in',f([(R-.05,z+h-.02),(.66,z+h-.16),(.4,z+h-.19),(.001,z+h-.19)]),mt(ins,tuple(x*1.6 for x in ins),8.,.22,coat=.7),True,1);return f
@icon
def ccod():bowl(T0);cooked(turn(-14,.72,.04,.10,-.34),DK);r=np.random.default_rng(4);[ball((x,y,z),.085,mt(c,rough=.3,coat=.6)) for x,y,z,c in((-.48,-.45,-.16,(.75,.25,.03)),(-.30,-.62,-.22,(.72,.60,.34)),(.38,-.55,-.20,(.75,.25,.03)),(.54,-.40,-.14,(.20,.34,.07)),(.05,-.70,-.24,(.20,.34,.07)),(.24,-.72,-.24,(.72,.60,.34)))];[leaf(T0,(.3,-.5,-.1),d,.28,.07,green()) for d in((.6,0,.7),(1,0,.25))]
@icon
def ctunny():
    board(T0);R=mt((.42,.055,.050),(.62,.13,.105),9.,.35,coat=.4);S=mt((.09,.035,.016),(.30,.13,.055),8.,.55)
    for i in range(4):
        T=turn(-16,1.,-.50+.33*i,.05-.02*i,-.30-.06*i);a=np.linspace(0,2*pi,40,endpoint=False);sh=lambda q,y:np.array([(q*(.25+.03*cos(t*3))*cos(t),y+.0,q*(.36+.03*sin(t*2))*sin(t)) for t in a]);grid('e',T(np.array([sh(.01,-.10),sh(.84,-.10)])),R,True);grid('c',T(np.array([sh(.84,-.10),sh(.93,-.105),sh(1.,-.07),sh(1.,.08),sh(.8,.10)])),S,True,1);[tube('g',T(np.array([(-.17,-.108,z),(.17,-.108,z+.06)])),.014,mt((.035,.015,.008))) for z in(-.18,-.02,.14)]
    lemon(T0,(.66,-.75,-.38),.17);leaf(T0,(-.55,-.72,-.42),(-1,0,.2),.34,.08,green());leaf(T0,(-.55,-.72,-.42),(-.7,0,-.5),.28,.07,green())
@icon
def ceel():
    m=mt((.10,.028,.010),(.42,.145,.035),7.,.22,coat=.9);rodd(T0,(-.98,-.2,-.06),(.98,-.2,.08),.028,wood_(*K.PALE,rot=pi/2));[limb('e',np.array([(-.60+.40*i-.13,-.2,.0+.03*i),(-.60+.40*i+.13,-.2,.02+.03*i)]),[.19,.19],m,28) or 0 for i in range(4)];[ball((-.60+.40*i+s*.13,-.2,.01+.03*i+s*.01),.19,m,(.45,1,1)) for i in range(4) for s in(-1,1)];r=np.random.default_rng(2);[ball((r.uniform(-.75,.75),-.385,r.uniform(.0,.14)),.014,mt((.80,.70,.48))) for _ in range(26)];a=np.linspace(0,2*pi,50,endpoint=False);X=np.array([[(.92*q*cos(t),-.5*q*sin(t)-.1,-.44+.20*q*sin(t)+.03*q*sin(t*7)) for t in a] for q in lin(0.01,1,12)]);grid('lf',X,green(),True,1,.02);tube('v',np.array([(-.9,-.13,-.43),(.9,-.13,-.43)]),.014,mt((.20,.36,.10)));steam(-.2,.25,.45);steam(.15,.27,.40)
@icon
def csole():
    plate(T0,(.42,.04,.03));a=np.linspace(0,2*pi,64,endpoint=False);X=np.array([[(.60*q*cos(t),-.38-.12*(1-q**2)-.20*q*sin(t),.07+.34*q*sin(t)) for t in a] for q in lin(.01,1,16)]);m=NT('cs');P=m.obj();n=m.noise(7,8,.65,P);mp=m.n('Mapping');mp.inputs['Rotation'].default_value=(0,.7,0);m.l(P,mp.inputs[0]);w=m.n('TexWave');w.inputs['Scale'].default_value=2.6;m.l(mp.outputs[0],w.inputs['Vector']);m.set(Base_Color=m.mix(m.ramp(w.outputs[1],.80,.92),m.mix(m.ramp(n,.3,.7),(.42,.17,.04),(.80,.47,.15)),(.045,.016,.007)),Roughness=.35,Coat_Weight=.4);grid('s',X,m.m,True,1);q=lin(-1,1,11);grid('t',np.array([[V(-.56,-.36,.07+.07*b)*(1-w)+V(-.82,-.36,.07+.17*b)*w for w in(0,.5,1)] for b in q]),mt((.20,.07,.02),(.42,.18,.06),9.),False,1,.02);slab(turn(10,1.,.05,.13,-.54),[(-.10,-.07),(.10,-.07),(.10,.07),(-.10,.07)],.08,mt((.92,.74,.26),rough=.25,coat=.8),.025);lemon(T0,(.54,-.62,-.22),.16);leaf(T0,(-.5,-.52,-.28),(-.9,0,-.1),.28,.07,green())
@icon
def biscuit():
    m=mt((.42,.22,.075),(.72,.46,.20),6.,.8,bump=.03);a=np.linspace(0,2*pi,120,endpoint=False);R=lambda t:min(.86*(1+.018*sin(t*18)),*[1e9]) if not(.18<t<1.02) else .86-.30*abs(sin((t-.18)/.84*pi))**.5*(1+.12*sin(t*23));F=turn(0);prof=[(.001,-.13),(.80,-.13),(.95,-.11),(1.,-.05),(1.,.05),(.94,.10),(.001,.12)];grid('b',np.array([[(R(t)*q*cos(t),y+.012*sin(t*7+q*9)*(q<.9),R(t)*q*sin(t)) for t in a] for q,y in prof]),m,True,1)
    [ball((x*.27+.12*(z%2)-.06,-.135,z*.25),.030,mt((.14,.06,.02))) for x in range(-2,3) for z in range(-2,3) if math.hypot(x*.27+.08,z*.25)<.68 and not(x*.27>.25 and z*.25>.15)];[ball((x,-.05,z),r,m) for x,z,r in((.80,.62,.055),(.93,.42,.04),(.66,.84,.035),(.98,.66,.025))]
@icon
def pie():
    c=mt((.40,.165,.040),(.78,.45,.15),7.,.5,coat=.35,bump=.03);a=np.linspace(0,2*pi,72,endpoint=False);f=lambda R:np.array([[(r*cos(t)*w(t),-r*sin(t)*w(t),z+.34*r*-sin(t)*-1*-1) for t in a] for r,z,w in R]);o1=lambda t:1;wv=lambda t:1+.035*sin(t*20);grid('tin',f([(.001,-.52,o1),(.60,-.52,o1),(.80,-.08,o1)]),mt((.33,.15,.05),(.58,.31,.12),7.,.6),True,1);grid('crust',f([(.80,-.10,wv),(.90,-.08,wv),(.93,-.01,wv),(.86,.05,wv),(.78,.03,o1),(.62,.16,o1),(.36,.28,o1),(.001,.33,o1)]),c,True,1);[slab(turn(d,1.,x,z,y),[(-.018,-.11),(.018,-.11),(.018,.11),(-.018,.11)],.06,mt((.10,.02,.012)),.008) for d,x,z,y in((0,0,.20,-.34),(35,.24,.14,-.36),(-35,-.24,.14,-.36))];[steam(x,.42,.42) for x in(-.10,.12)]
@icon
def berries():
    m=mt((.030,.008,.060),(.115,.030,.190),4.,.16,coat=1.);r=np.random.default_rng(7);rows=[(.34,5),(.14,6),(-.06,5),(-.27,4),(-.47,3),(-.66,2),(-.82,1)]
    for z,n in rows:
        for i in range(n):ball(((i-(n-1)/2)*.225+r.normal(0,.014),-.12+r.normal(0,.05)-.05*(i%2),z+r.normal(0,.016)),.135,m)
        for i in range(max(0,n-1)):ball(((i-(n-2)/2)*.225,.12,z+.04),.13,m)
    st=mt((.10,.065,.02),(.26,.18,.07),9.);limb('st',smooth([(0,0,.40),(.02,-.05,.62),(.16,0,.90)],10),[.035]*10,st,10);[leaf(T0,(.02,-.08,.60),d,.56,.19,green()) for d in((-1,0,.35),(1,0,.20))]
@icon
def log():
    T=away(72,.80);b_=mt((.030,.017,.010),(.16,.090,.050),4.,.9,bump=.10,st=(3.4,3.4,.4),rot=62*pi/180);a=np.linspace(0,2*pi,64,endpoint=False);r=np.random.default_rng(3);j=r.normal(0,.014,64);f=lambda R:T(np.array([[((q+j[i]*(q>.3))*cos(t),(q+j[i]*(q>.3))*sin(t),z) for i,t in enumerate(a)] for q,z in R]));grid('bark',f([(.28,-.80),(.325,-.77),(.33,-.3),(.32,.2),(.335,.76),(.29,.80)]),b_,True);m=NT('rings');P=m.obj();w=m.n('TexWave',wave_type='RINGS',rings_direction='SPHERICAL');ob=T(V(0,0,-.80));mp=m.n('Mapping');mp.inputs['Location'].default_value=tuple(-ob);m.l(P,mp.inputs[0]);w.inputs['Scale'].default_value=7.;w.inputs['Distortion'].default_value=1.6;m.l(mp.outputs[0],w.inputs['Vector']);m.set(Base_Color=m.mix(w.outputs[1],(.30,.165,.07),(.62,.41,.21)),Roughness=.75);grid('end',f([(.29,-.80),(.001,-.805)]),m.m,True);grid('end2',f([(.29,.80),(.001,.805)]),m.m,True);t2=T(V(.30,-.12,.20));limb('stub',np.array([T(V(.15,-.1,.15)),T(V(.48,-.20,.34))]),[.12,.10],b_,18);ball(T(V(.48,-.20,.34)),.098,m.m,(1,1,1))
def away(deg,yaw,x=0.,z=0.,y=0.):
    """lying down, pointing off into the picture, so the near end shows"""
    a=turn(deg);c,d=cos(yaw),sin(yaw)
    def T(P):P=a(P);X=P[...,0]*c-P[...,1]*d;Y=P[...,0]*d+P[...,1]*c;e=.30;return np.stack([X+x,Y*cos(e)-P[...,2]*0+y,P[...,2]+Y*sin(e)+z],-1)
    return T
def logs(T,bark,core,R,L=.82):
    a=np.linspace(0,2*pi,48,endpoint=False);f=lambda R_:T(np.array([[(q*cos(t),q*sin(t),z) for t in a] for q,z in R_]));grid('bk',f([(R*.88,-L),(R,-L+.02),(R*1.0,0),(R,L-.02),(R*.88,L)]),bark,True,1);[grid('e',f([(R*.9,s*L),(.001,s*(L+.004))]),core,True) for s in(-1,1)];[ring(T,(0,0,-L-.003),R*q,.006,mt(tuple(x*.5 for x in (.50,.33,.16))),'z') for q in(.3,.55,.76)]
@icon
def birch():
    m=NT('bb');P=m.obj();mp=m.n('Mapping');mp.vector_type='TEXTURE';mp.inputs['Rotation'].default_value=(0,1.08,0);mp.inputs['Scale'].default_value=(1.,1.,.09);m.l(P,mp.inputs[0]);n=m.noise(2.6,5,.6,mp.outputs[0]);m.set(Base_Color=m.mix(m.ramp(n,.60,.66),(.74,.71,.63),(.035,.028,.024)),Roughness=.7,Normal=m.bump(n,.02,.7));co=mt((.45,.29,.14),(.70,.52,.31),5.,.8)
    for x,z,y in((-.20,-.36,0),(.28,-.40,-.28),(.02,.16,-.12)):logs(away(74,.80,x,z,y),m.m,co,.26,.66)
@icon
def yew():
    T=away(64,.72);b_=mt((.11,.028,.014),(.34,.105,.050),4.,.85,bump=.09,st=(3.4,3.4,.4),rot=52*pi/180);co=mt((.50,.10,.035),(.78,.34,.14),4.,.7);logs(T,b_,co,.33,.74);r=np.random.default_rng(4);g=green((.010,.040,.018),(.045,.12,.045))
    for s in range(4):
        p=T(V(.26-.10*s,-.22-.05*s,.30+.16*(s%2)));d=V(-.6+.45*s,-.2,1.);d/=np.linalg.norm(d);tube('tw',np.array([p,p+d*.52]),.014,b_);[leaf(T0,tuple(p+d*(.08+.046*i)),(d[0]+w*1.3,0,d[2]-w*.4*d[0]),.17,.016,g,.1) for i in range(10) for w in(-1,1)]
    [ball(T(V(.18-.16*i,-.40,.36+.10*(i%2))),.052,mt((.70,.045,.03),rough=.25,coat=1.)) for i in range(3)]
def rocky(seed,c,R,sq=(1,.9,.9),m=None,n=26):
    r=np.random.default_rng(seed);P=r.normal(0,1,(n,3));P/=np.linalg.norm(P,axis=1)[:,None];P=P*R*r.uniform(.86,1.06,(n,1))*np.array(sq)+np.array(c);import bmesh;b=bmesh.new();[b.verts.new(p) for p in P];bmesh.ops.convex_hull(b,input=b.verts);me=bpy.data.meshes.new('rk');b.to_mesh(me);b.free();o=link(bpy.data.objects.new('rk',me),m);q=o.modifiers.new('b','BEVEL');q.width=R*.05;q.segments=2;return o
def orem(v,rough,met,rock=((.085,.090,.100),(.30,.30,.29)),w=(.56,.62)):m=NT('ore');n=m.noise(3.1,7,.62);k=m.noise(9,9,.7);t=m.ramp(n,*w);c=m.mix(t,m.mix(m.ramp(k,.3,.7),*rock),m.mix(m.ramp(k,.35,.65),tuple(x*.5 for x in v),v));m.set(Base_Color=c,Roughness=m.math('SUBTRACT',.75,m.math('MULTIPLY',t,.75-rough)),Metallic=m.math('MULTIPLY',t,met),Normal=m.bump(m.math('ADD',k,t),.04,.9));return m.m
@icon
def copper():m=orem((.92,.36,.13),.25,1.,w=(.50,.56));rocky(3,(0,0,.05),.72,m=m);rocky(5,(.58,-.3,-.52),.26,m=m);rocky(8,(-.56,-.35,-.50),.30,m=m)
@icon
def iron():m=orem((.42,.085,.04),.5,.5,w=(.54,.62));rocky(14,(0,0,.05),.72,m=m);rocky(25,(-.60,-.3,-.50),.27,m=m);rocky(9,(.52,-.35,-.54),.25,m=m);[rocky(40+i,(x,-.60,z),.11,m=steel(.3),n=14) for i,(x,z) in enumerate(((-.22,.25),(.24,-.02),(-.05,-.30)))]
@icon
def coal():
    m=NT('coal');n=m.noise(5,10,.7);m.set(Base_Color=m.mix(m.ramp(n,.4,.7),(.008,.008,.010),(.040,.040,.046)),Roughness=m.ramp(n,.25,.85),Coat_Weight=.5,Coat_Roughness=.08,Normal=m.bump(n,.05,.9));rocky(3,(-.34,0,-.25),.52,m=m.m);rocky(11,(.40,-.05,-.32),.48,m=m.m);rocky(6,(.05,.1,.34),.46,m=m.m);rocky(7,(.06,-.55,-.52),.28,m=m.m)
def ingot(c,s,m,st=None):
    w,h,d=.56*s,.24*s,.30*s;T=lambda P:turn(0)(np.stack([P[...,0]+P[...,1]*.55,P[...,1]*.8,P[...,2]+P[...,1]*.42],-1))+np.array(c);v=np.array([(x*(w if z<0 else w*.84),y*(d if z<0 else d*.72),z*h) for z in(-1,1) for y in(-1,1) for x in(-1,1)]);o=mesh('ing',T(v),[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],m,False);b=o.modifiers.new('b','BEVEL');b.width=.045*s;b.segments=3
    if st:a=lin(0,2*pi,30);tube('stamp',T(np.array([(.20*s*cos(t),.10*s*sin(t),h*1.0+.005) for t in a])),.014*s,st)
@icon
def cbar():ingot((0,0,0),1.25,bronze(),metal_((.30,.12,.05),.5))
@icon
def ibar():m=metal_((.44,.46,.50),.30,.4);ingot((-.24,0,-.28),.86,m);ingot((.30,-.25,-.36),.86,m);ingot((.02,-.1,.18),.86,m,dull())
@icon
def sbar():m=storm();ingot((-.24,0,-.28),.86,m);ingot((.30,-.25,-.36),.86,m);ingot((.02,-.1,.18),.86,m,mt((.10,.75,.95),emit=2.));z=mt((.55,.92,1.),emit=5.);[tube('sp',np.array([(x,-.5,.52),(x+.08,-.5,.68),(x-.03,-.5,.72),(x+.07,-.5,.92)]),.016,z) for x in(-.34,.02,.40)]
@icon
def plank():
    for i,(d,z,y,x) in enumerate(((82,-.56,-.05,0),(74,-.18,-.20,.04),(66,.16,-.35,-.02),(56,.46,-.5,.02))):
        T=turn(d,.96,x,z,y);slab(T,[(-.125,-.90),(.125,-.90),(.125,.90),(-.125,.90)],.11,wood_((.20,.095,.040),(.52,.30,.14),d*pi/180,4.),.018);[ball(T(V(a,-.06,b_)),.022,dull()) for a in(-.06,.06) for b_ in(-.80,.80)]
@icon
def rope_():
    m=mt((.24,.155,.07),(.60,.44,.24),30.,.9,0,.01);f=lambda c,R,ry,ph:np.array([(c[0]+R*cos(a+ph),c[1]-ry*sin(a+ph),c[2]+R*.46*sin(a+ph)) for a in lin(0,2*pi,14)])
    for z,R in((-.60,.72),(-.42,.75),(-.24,.74),(-.06,.70),(.12,.66)):rope(f((0,0,z),R,.5,z),.105,m,3,9)
    rope(smooth([(-.10,-.5,.16),(-.16,-.72,-.2),(-.16,-.74,-.60),(.06,-.72,-.80),(.10,-.68,-.3),(.02,-.5,.20),(.2,-.1,.44)],26),.085,m,3,7);rope(smooth([(.45,-.4,-.7),(.72,-.5,-.80),(.92,-.45,-.66)],10),.085,m,3,2.5)
@icon
def cloth():
    for i,z in enumerate((-.55,-.22,.11,.42)):
        m=cloth_((.50,.47,.40),(.80,.77,.69));s=V(.03*(i%2),0,0);a=lin(-pi/2,pi/2,9);X=[[V(-.78,y,z-.13)+s,V(.66,y,z-.13)+s]+[V(.66+.15*cos(t),y,z+.13*sin(t)*1.)+s for t in a]+[V(.66,y,z+.13)+s,V(-.78,y,z+.13+.02*sin(y*9))+s] for y in lin(-.45,.45,8)];o=grid('cl',np.array(X)+0,m,False,0,.05);[grid('st',np.array([[V(x,-.478,z+h),V(x+.07,-.478,z+h)] for h in lin(-.15,.15,4)])+s,cloth_((.03,.06,.16),(.07,.13,.32)),False,0,.01) for x in(-.60,.42)];grid('fr',np.array([[V(x,-.45+.02*sin(x*5),z+h) for x in lin(-.78,.74,10)] for h in(-.13,-.04,.05,.13)])+s,m,False,1,.05)
    r=mt((.24,.155,.07),(.60,.44,.24),30.);rope(smooth([(0,-.53,-.72),(.0,-.54,0),(0,-.52,.58),(0,-.3,.64)],14),.045,r,tw=7);[rope(smooth([(0,-.45,.64),(s*.16,-.5,.84),(s*.34,-.5,.74),(s*.20,-.5,.62),(0,-.48,.64)],16),.040,r,tw=4) for s in(-1,1)]
@icon
def coins():
    g=metal_((.95,.62,.16),.20,.35);d=metal_((.55,.30,.06),.35);a=72
    def coin(T):F=lambda P:T(np.asarray(P));turned(F,[(.001,-.045),(.27,-.045),(.29,-.02),(.29,.02),(.27,.045),(.235,.045),(.225,.030),(.001,.030)],g,a)
    for x,y,n,z0 in((-.42,0,7,-.66),(.18,.15,10,-.62),(.02,-.55,4,-.88)):
        r=np.random.default_rng(n)
        for i in range(n):coin(lambda P,i=i:(lambda Q:np.stack([Q[...,0],Q[...,1]*.9,Q[...,2]+Q[...,1]*.42],-1))(np.asarray(P)+V(x+r.normal(0,.0)+.02*sin(i*2.3+n),y,z0+.094*i)))
    F=turn(0,1.25,.66,-.50,-.7);coin(lambda P:F(np.asarray(P)[...,[0,2,1]]*[1,-1,1]));T=turn(0,1.,.66,-.50,-.80);tube('an',T(np.array([(0,0,.18),(0,0,-.17)])),.022,d);tube('ab',T(np.array([(-.16*cos(t)*1.,0,-.05-.13*sin(t)) for t in lin(0,pi,14)])),.022,d);ring(T,(0,0,.20),.035,.014,d);tube('ac',T(np.array([(-.09,0,.10),(.09,0,.10)])),.018,d)
@icon
def button():g=metal_((.92,.60,.17),.22,.4);d=metal_((.60,.35,.08),.3);F=lambda P:np.asarray(P)[...,[0,2,1]]*[1,-1,1];turned(F,[(.001,-.12),(.84,-.12),(.92,-.04),(.90,.06),(.80,.10),(.74,.07),(.70,.03),(.35,.07),(.001,.09)],g,80);[tube('a',np.array(P),.050,g) for P in([(0,-.10,.44),(0,-.12,0),(0,-.10,-.50)],[(-.24,-.11,.20),(.24,-.11,.20)],[(-.42*cos(t),-.10,-.10-.40*sin(t)) for t in lin(0.1,pi-.1,20)])];ring(T0,(0,-.09,.52),.09,.035,g);[slab(turn(s*40,1.,s*.43,-.14,-.10),[(-.10,-.05),(.10,-.05),(0,.14)],.06,g,.01) for s in(-1,1)]
@icon
def feather():
    T=turn(38);r=np.random.default_rng(3);C_=[];q=lin(0,1,60);sp=lambda a:V(.12*sin(a*2.6),-.03*sin(a*3),-.90+1.82*a)
    for s in(-1,1):
        for a in np.sort(r.uniform(.20,1,1100)):w=(.30 if s>0 else .20)*sin(min(1,(a-.16)/.5)*1.57)*math.sqrt(max(0,1-max(0,(a-.62)/.38)**2))+.01;gap=(abs(a-.44)<.008)or(abs(a-.66)<.007 and s>0);b_=sp(a);C_.append([b_+V(s*w*t*(0.5 if gap else 1.),-.015*s*t,(.30*w*1.5)*t**1.4+.0) for t in lin(0,1,6)])
    strands('v',T(np.array(C_)),.0062,.0035,mt((.50,.49,.46),(.84,.82,.76),3.,.7));limb('sh',T(np.array([sp(a-.04) for a in q])),.024*(1-.82*q),mt((.55,.47,.32),(.80,.74,.60),8.,.35),10)
@icon
def shell():
    from creatures import shellm
    m=shellm((.30,.030,.016),(.66,.120,.050),.34,.03);X=[]
    for v in lin(-1,1,30):
        w=.94*(1-abs(v)**2.6)**.5*(1-.10*v)+.004;X.append([(w*sin(a),-.46*(1-abs(v)**2.2)**.5*cos(a)**.8*(1+.10*cos(a*6)*(abs(v)<.7)),-.02-.50*v+.10*sin(a)**2) for a in lin(-pi/2,pi/2,40)])
    grid('sh',np.array(X),m,False,1,.05)
    for s in(-1,1):
        [limb('sp',np.array([(s*(.86-.02*i),-.02,.30-.11*i),(s*(1.0-.04*i),-.04,.36-.12*i)]),[.05,.006],m,10) for i in range(5)];limb('st',np.array([(s*.22,-.10,.46),(s*.25,-.16,.66)]),[.045,.04],m,12);ball((s*.25,-.18,.72),.085,mt((.012,.010,.012),rough=.06,coat=1.));tube('g',smooth([(s*.16,-.44,.26),(s*.24,-.44,.02),(s*.12,-.44,-.16),(s*.20,-.38,-.34)],14),.020,mt((.13,.014,.010),rough=.5));[ball((s*x,-.42+x*.25,z),q,mt((.82,.34,.16),rough=.3,coat=.6)) for x,z,q in((.46,.20,.045),(.52,.0,.040),(.40,-.18,.035))]
    [limb('f',np.array([(x,-.10,.44),(x,-.14,.56)]),[.045,.006],m,10) for x in(-.08,.08)]
