# worn gear: staffs, coats, boots and charms
from icons3d_d import *
from icons3d import *

from icons3d_c import *
from icons3d_d import gem,folds,spark
import icons3d_c as C_
GOLD=lambda:metal_((.95,.64,.22),.16,.15)
S_=lambda x=-.10,z=-.10,s=1.02:turn(40,s,x,z)
def pole(T,z0=-1.0,z1=.60,r=.062,m=None,bend=.05,sd=0,knot=0.):
    """a staff that grew rather than being turned"""
    t=lin(0,1,60);P=np.stack([bend*np.sin(t*5+sd)+.3*bend*np.sin(t*13+sd),0*t,z0+(z1-z0)*t],1);R=r*(1+.10*np.sin(t*17+sd)+knot*np.exp(-((t-.35)/.03)**2)+knot*np.exp(-((t-.72)/.03)**2));limb('pole',T(P),R,m or wood_((.10,.045,.018),(.40,.21,.09)),24);return P
@icon
def drift():
    """driftwood, forked at the top, with a lump of sea glass caught in the fork"""
    T=S_();w=mt((.30,.25,.20),(.66,.58,.48),5.,.85,st=(9,9,.8),bump=.03);pole(T,-1.,.34,.070,w,.07,1,.35)
    for s,h in((-1,.92),(1,.80)):t=lin(0,1,24);limb('fk',T(np.stack([s*(.26*np.sin(t*pi*.62))+.02,0*t,.28+(h-.28)*t],1)),lin(.060,.022,24),w,18)
    ball(T(V(.02,-.04,.66)),.185,mt((.02,.30,.26),(.10,.62,.50),3.,.10,coat=1.,emit=.12),(1.1,.8,.9));rope(T(np.array([(.20*cos(a)+.02,-.20*sin(a),.60+.05*sin(a*2)) for a in lin(0,2*pi,30)])),.018);wrap(T,-.25,.05,.075,hide(),7,.018)
@icon
def ferry():
    """a ferryman's pole: short, iron shod, a brass hook at the end"""
    T=S_();pole(T,-.96,.62,.066,wood_((.05,.020,.012),(.26,.11,.05)),.0);turned(T,[(.07,.40),(.095,.42),(.095,.60),(.07,.66),(.05,.68)],brass());t=lin(0,1,40);limb('hk',T(np.stack([.26*np.sin(t*pi*1.05),0*t,.66+.20-.20*np.cos(t*pi*1.05)+.04*t],1)),.045*(1-.75*t**3),brass(),18);blade(T,[(.66+.40*q,-.07*(1-q),0,.07*(1-q),1) for q in lin(0,.98,10)],steel(),.05);turned(T,[(.07,-.98),(.090,-.94),(.085,-.78),(.07,-.76)],steel(.3));wrap(T,-.35,.10,.070,cloth_((.02,.05,.13),(.06,.13,.30)),12,.016)
@icon
def lampst():
    """a lamplighter's pole with a moth-silk lamp hung on a crook"""
    T=S_(-.16,-.14);w=wood_((.07,.030,.015),(.32,.15,.06));pole(T,-1.,.52,.060,w,.03);t=lin(0,1,40);a=t*pi*1.10;limb('ck',T(np.stack([.20-.20*np.cos(a),0*t,.50+.24*np.sin(a)],1)),lin(.056,.030,40),w,18)
    c=T(V(.39,-.05,.36));L=turn(0,.62,c[0],c[2]-.345,c[1]);g_2=brass();[turned(L,p,g_2) for p in([(.001,.44),(.10,.42),(.30,.28),(.33,.24),(.001,.24)],[(.001,-.32),(.33,-.32),(.33,-.40),(.20,-.46),(.001,-.46)])];ring(L,(0,0,.52),.09,.024,g_2);[rodd(L,(.28*cos(a),.28*sin(a),-.33),(.28*cos(a),.28*sin(a),.25),.020,g_2) for a in lin(0,2*pi,7)[:-1]];ball(L(V(0,0,-.04)),.145,mt((1.,.62,.18),emit=7.),(1,1,1.25));[spark((c[0]+x,-1.,c[2]-.42+z),s,mt((1.,.85,.45),emit=3.)) for x,z,s in((-.34,.10,.11),(.27,-.22,.13))]
@icon
def bellst():
    """a pole with a ship's bell in an iron hoop, buckles nailed down it"""
    T=S_(-.10,-.10);pole(T,-1.,.22,.066,wood_((.05,.020,.012),(.24,.10,.05)),.0);ring(T,(0,0,.62),.40,.040,steel(.3));b=brass();c=T(V(0,0,.62));L=turn(6,.44,c[0],c[2]-.02,c[1]);turned(L,[(.001,.56),(.14,.54),(.24,.40),(.30,.10),(.38,-.26),(.56,-.50),(.60,-.58),(.52,-.58),(.001,-.40)],b);ball(L(V(0,-.05,-.62)),.13,steel(.3));rodd(L,(0,0,.52),(0,0,.84),.045,steel(.3))
    for z in(-.55,-.30,-.05):q=.09;tube('bu',T(np.array([(-q,-.085,z-q),(q,-.085,z-q),(q,-.085,z+q),(-q,-.085,z+q)])),.020,b,True);rodd(T,(-q,-.10,z),(q*.6,-.10,z),.014,b)
@icon
def mendst():
    """a surgeon's staff: white wood, a leech-glass phial bound into the head, red cord"""
    T=S_(-.08,-.08);w=mt((.62,.54,.42),(.88,.82,.70),5.,.5,st=(9,9,.8),coat=.3);pole(T,-1.,.20,.062,w,.03)
    for s in(-1,1):t=lin(0,1,30);limb('ar',T(np.stack([s*.235*np.sin(t*pi*.92),0*t,.16+.84*t],1)),lin(.050,.030,30),w,16)
    K=lambda P:T(np.asarray(P)*.62+V(0,-.02,.54));flask([(.001,-.48),(.16,-.46),(.25,-.30),(.25,.22),(.12,.38),(.10,.52)],(.62,.02,.03),.20,K,True,cr=.11);rope(T(np.array([(.10*cos(a),-.10*sin(a),.10-.44*a/(2*pi*6)) for a in lin(0,2*pi*6,160)])),.020,cloth_((.30,.01,.01),(.66,.05,.04)))
@icon
def anchorst():
    """a heavy iron staff with an anchor for a head and chain round it"""
    T=S_(-.06,-.10);m=metal_((.17,.19,.23),.36,.45);pole(T,-.98,.90,.070,m,.0);t=lin(-1,1,50);limb('am',T(np.stack([.46*t,0*t,.88-.34*(t*t)],1)),.072*(1-.45*np.abs(t)),m,20)
    for s in(-1,1):slab(T,[(s*.46,.34),(s*.66,.56),(s*.40,.66),(s*.36,.56)],.10,m,.02)
    ball(T(V(0,0,.90)),.10,m);rodd(T,(-.24,0,.36),(.24,0,.36),.045,brass());[ball(T(V(s*.25,0,.36)),.065,brass()) for s in(-1,1)]
    for k in range(13):a=k*.95;z=.20-.075*k;ring(lambda P,a=a,z=z:T(np.asarray(P)@np.array([[cos(a),-sin(a),0],[sin(a),cos(a),0],[0,0,1]])+V(.085*sin(a),-.085*cos(a),z)),(0,0,0),.065,.019,steel(.28),'y',20,.7)
@icon
def tiller():
    """a captain's tiller: dark wood, a wheel's rim and spokes for a head, a gem at the hub"""
    T=S_(-.10,-.10);w=wood_((.06,.018,.010),(.30,.09,.04));pole(T,-1.,.30,.066,w,.0);turned(T,[(.066,.14),(.10,.16),(.10,.26),(.066,.28)],brass());c=(0,0,.62)
    ring(T,c,.285,.045,w,n=60);ring(T,c,.285+.02,.014,brass(),n=60)
    for a in lin(0,2*pi,9)[:-1]:d=V(cos(a),0,sin(a));limb('sp',T(np.array([V(*c)+d*q for q in(.06,.20,.30,.36,.42,.45)])),[.022,.030,.026,.030,.040,.018],w,14)
    p=T(V(*c));ball((p[0],p[1]-.02,p[2]),.115,brass(),(1,.6,1));ball((p[0],p[1]-.09,p[2]),.075,mt((.05,.30,.75),(.12,.60,1.),3.,.05,coat=1.,emit=.8))
def stripe(a,b,k=30.,ph=0.):
    m=NT('str');P=m.obj();sp=m.n('SeparateXYZ');m.l(P,sp.inputs[0]);w=m.math('SINE',m.math('MULTIPLY',sp.outputs[2],k));n=m.noise(60,5,.7);c=m.mix(m.ramp(w,-.15,.15),a,b);c=m.mix(m.math('MULTIPLY',m.ramp(m.noise(3,6,.7),.5,.7),.35),c,(.10,.14,.12));m.set(Base_Color=c,Roughness=.95,Normal=m.bump(n,.01,.9));return m.m
@icon
def jersey():
    """a drowned man's jersey, striped, patched at the elbow"""
    C=(.5,.5,.5);P=[(ell((0,0,0),(.44,.21,.60)),C,.05),(ell((0,.02,.30),(.46,.20,.22)),C,.10)]+[x for s in(-1,1) for x in((cap((s*.36,0,.34),(s*.66,-.04,-.10),.155,.13),C,.05),(cap((s*.66,-.04,-.10),(s*.70,-.10,-.42),.13,.12),C,.04))]
    clay('js',P,stripe((.74,.72,.64),(.045,.10,.24),46.));r=cloth_((.02,.05,.14),(.07,.14,.32));turned(lambda p:np.asarray(p)*V(1,.78,1),[(.13,.44),(.19,.46),(.20,.56),(.17,.62),(.12,.58)],r)
    for s in(-1,1):rodd(T0,(s*.695,-.09,-.38),(s*.715,-.11,-.54),.128,r)
    turned(lambda p:np.asarray(p)*V(1,.5,1),[(.38,-.60),(.43,-.58),(.43,-.44),(.40,-.42)],r);slab(T0,[(-.30,-.30),(-.04,-.28),(-.06,-.05),(-.28,-.06)],.03,cloth_((.20,.13,.06),(.48,.34,.18)),.02,-.235);[rodd(T0,(x,-.262,z-.03),(x,-.262,z+.03),.010,mt((.85,.8,.7))) for x,z in((-.30,-.18),(-.045,-.16),(-.17,-.05),(-.17,-.29))]
@icon
def cloak():
    """a cloak hanging open, cut and marked like a moth's wings, dark inside"""
    def sl(a,b,sc=14.):m=NT('sl');n=m.noise(sc,6,.6);m.set(Base_Color=m.mix(m.ramp(n,.3,.7),a,b),Roughness=.38,Sheen_Weight=.8,Coat_Weight=.25);return m.m
    fr=sl((.42,.24,.09),(.86,.62,.30));ins=sl((.05,.015,.03),(.16,.05,.09),5.);ed=sl((.10,.045,.02),(.24,.11,.05))
    grid('bk',np.array([[((.16+.50*v**.8)*u,.16-.05*sin(u*14)*v,.56-1.30*v) for u in lin(-1,1,50)] for v in lin(0,1,30)]),ins,True,1,.02)
    for s in(-1,1):
        def P(u,v,d=0.):          # u from the open edge out to the side, v from the neck down
            i_=.05+.26*v**1.3;o=.24+.20*min(1,v*5)**.6+.44*v**1.2-.10*max(0,v-.72)*3.5*(u>.5)*(u-.5);x=i_+(o-i_)*u;return(s*x,-.13-.10*sin(u*pi)-.055*v*sin(u*16+.6)+.10*u*u-d,.60-1.34*v+.10*u*(1-v)*-1.+.16*v*(u-.45)**2*2.2-.05*v*abs(sin(u*7.5)))
        grid('fr',np.array([[P(u,v) for u in lin(0,1,44)] for v in lin(0,1,44)]),fr,True,1,.03)
        grid('hm',np.array([[P(u,v,.018) for u in lin(0,1,44)] for v in lin(.90,1.,6)]),ed,True,1,.03);grid('op',np.array([[P(u,v,.018) for u in lin(0,.09,5)] for v in lin(.02,.92,40)]),ed,True,1,.03)
        for k in range(3):z=.40+.10*k;tube('bd',np.array([P(u,z+.05*sin(u*pi),.022) for u in lin(.12,.97,26)]),.011,ed)
        def spot(r,c,d):grid('sp',np.array([[P(.56+r*q*cos(a),.735+r*.62*q*sin(a),d) for a in lin(0,2*pi,30)] for q in lin(.02,1,6)]),c,True,0,.006)
        spot(.27,ed,.026);spot(.20,mt((.72,.28,.06),(.95,.50,.14),9.,.5),.036);spot(.11,mt((.03,.06,.14),(.06,.14,.28),9.,.4),.046)
    grid('co',np.array([[((.25+.05*q)*cos(a),-.02-(.17+.05*q)*sin(a),.56+.16*q-.05*sin(a)) for a in lin(-.5,pi+.5,40)] for q in lin(0,1,8)]),ed,True,1,.05)
    g=GOLD();[ball((s*.13,-.245,.52),.060,g,(1,.6,1)) for s in(-1,1)];tube('cn',np.array([(.13*cos(a),-.265,.52-.07*sin(a)) for a in lin(0,pi,24)]),.018,g)
def boot(cx,y,s,m,sole,top=.60,w=.235,T_=None,toe=1.):
    from icons3d_c import beast
    f=lambda p:(p-V(cx,y,0))/s;G=lambda e:(lambda P:e(f(P))*s);L=(.5,.5,.5)
    P=[(G(cap((-.05,0,-.60),(-.08,0,top-.02),.215,w)),L,.03),(G(ell((.06,0,-.66),(.30,.20,.19))),L,.08),(G(ell((.34*toe,0,-.70),(.30,.19,.15))),L,.10)];clay('bt',P,m,cut=[(G(ell((-.085,0,top+.16),(w*.80,w*.80,.34))),(.16,.10,.06),.03)]);T=turn(0,s,cx,0,y)
    grid('sole',T(np.array([[(.14+.52*cos(t)*(1. if cos(t)>0 else .74),.215*sin(t),z) for t in np.linspace(0,2*pi,44,endpoint=False)] for z in(-.90,-.80)])),sole,True,0,.03);return T
@icon
def hobs():
    """hobnailed boots: brass toecaps, buckles, nails showing under the sole"""
    for cx,y,s in((-.26,.15,.92),(.20,-.35,1.)):
        T=boot(cx,y,s,hide((.030,.018,.012),(.10,.055,.035)),hide((.018,.012,.008),(.05,.03,.02)),.50);b=brass();ball(T(V(.47,0,-.70)),.185*s,b,(1.,1.05,.85));slab(T,[(-.27,-.98),(.02,-.98),(.02,-.88),(-.27,-.88)],.36,steel(.3),.02)
        for z in(-.34,-.06,.22):ring(T,(-.06,0,z),.245,.036,hide((.10,.040,.016),(.32,.14,.06)),'z');q=.075;tube('bk',T(np.array([(.06-q,-.262,z-q),(.06+q,-.245,z-q),(.06+q,-.245,z+q),(.06-q,-.262,z+q)])),.020,b,True)
        [ball(T(V(x,-.185,-.90)),.034*s,steel(.25)) for x in lin(-.15,.58,7)]
@icon
def waders():
    """tall oiled waders, turned over at the thigh, wet"""
    g1=mt((.030,.055,.030),(.085,.14,.070),5.,.22,coat=1.)
    for cx,y,s in((-.24,.15,.84),(.16,-.35,.90)):
        T=boot(cx,y,s,g1,mt((.02,.02,.02),rough=.8),.92,.25);turned(lambda P:T(np.asarray(P)+V(-.08,0,0)),[(.25,.66),(.295,.68),(.31,.98),(.28,1.03),(.25,1.01),(.23,.7)],mt((.34,.26,.14),(.62,.50,.30),7.,.5,coat=.3));ring(T,(-.06,0,-.30),.235,.022,hide(),'z')
    [ball((x,-.9,z),r,mt((.55,.80,.92),rough=.03,coat=1.,emit=.25),(1,.7,1.4)) for x,z,r in((.74,-.30,.045),(.62,.05,.035),(-.66,-.10,.04))]
@icon
def slips():
    """a pair of furry slippers, seen from above, with a moth sitting on each toe"""
    fu=mt((.30,.20,.13),(.70,.54,.38),30.,.95,bump=.05,sheen=1.);wl=mt((.80,.76,.66),(.97,.94,.88),34.,.95,bump=.07,sheen=1.);e=.62;C,S=cos(e),sin(e)
    for cx,y,s,z,yaw in((-.30,.25,.86,.16,.16),(.26,-.30,.94,-.10,-.10)):
        cw,sw=cos(yaw),sin(yaw)
        def T(P,cx=cx,y=y,s=s,z=z,cw=cw,sw=sw):P=np.asarray(P,float)*s;x0,y0=P[...,0]*cw-P[...,1]*sw,P[...,0]*sw+P[...,1]*cw;z0=P[...,2];return np.stack([x0+cx,y0*C-z0*S+y,y0*S+z0*C+z],-1)
        # the foot lies along y: toe toward us
        w=lambda t:.25+.07*sin(t*pi)+.03*t
        grid('so',T(np.array([[(w(.5)*1.05*cos(a)*(1+.10*sin(a)*-1),.66*sin(a)*-1,h) for a in lin(0,2*pi,50)] for h in(-.20,-.12)])),hide(),True,0,.03)
        grid('wa',T(np.array([[((.30-.05*v*v)*cos(a),-.64*sin(a)*(1-.06*v*v),-.12+.30*v) for a in lin(0,2*pi,60)] for v in lin(0,1,14)])),fu,True)
        grid('to',T(np.array([[(.315*sin(p)*cos(a),-.20-.47*sin(p)*sin(a),-.10+.42*cos(p)**.8) for a in lin(-.12,pi+.12,50)] for p in lin(.01,pi/2,26)])),fu,True,1,.03)
        grid('in',T(np.array([[(.24*q*cos(a),.06-.50*q*sin(a),.00) for a in lin(0,2*pi,40)] for q in lin(.01,1,6)])),mt((.06,.025,.02),(.14,.06,.05),9.,.95),True,0,.02)
        cu=np.array([(.265*cos(a),.22+.36*sin(a),.19+.02*sin(a)) for a in lin(-.12,pi+.12,40)]);limb('cu',T(cu),.085*np.ones(40),wl,18);limb('cu',T(np.array([(.27*cos(a),.17-.16*sin(a),.20+.14*sin(a)) for a in lin(0,pi,40)])),.085*np.ones(40),wl,18)
        b=mt((.12,.06,.03),(.28,.15,.07),20.,.9);limb('by',T(np.array([(0,-.30-.24*t,.345-.10*t*t) for t in lin(0,1,12)])),.050*np.sin(lin(.35,pi-.25,12)),b,14);wi=mt((.86,.34,.04),(1.,.66,.16),10.,.45,sheen=.8);dk=mt((.10,.04,.02),rough=.6)
        for q in(-1,1):
            for L,a0,a1 in((.36,-.05,.85),(.25,-1.05,-.15)):
                W_=lambda u,v:(q*L*u*cos(a0+(a1-a0)*v),-.42+L*u*sin(a0+(a1-a0)*v),.36+.16*u);grid('mw',T(np.array([[W_(u,v) for v in lin(0,1,16)] for u in lin(.05,1,12)])),wi,True,1,.016);tube('ed',T(np.array([V(*W_(1.,v))+V(0,0,.008) for v in lin(0,1,16)])),.014,dk)

def hoop(c=(0,0,-.12),R=.60,r=.07,m=None,tilt=.95):
    a=lin(0,2*pi,90)[:-1];g=m or GOLD();e=tilt;grid('hp',np.array([[(c[0]+(R+r*cos(b))*cos(t),c[1]+(R+r*cos(b))*sin(t)*cos(e)-r*1.5*sin(b)*sin(e),c[2]+(R+r*cos(b))*sin(t)*sin(e)+r*1.5*sin(b)*cos(e)) for t in a] for b in list(lin(0,2*pi,17))]),g,True);return lambda t:V(c[0]+R*cos(t),c[1]+R*sin(t)*cos(e),c[2]+R*sin(t)*sin(e))
@icon
def magpie():
    """a magpie's ring: a black and white bird's head holding a blue bead"""
    hoop((0,.1,-.22),.56,.065,metal_((.62,.64,.68),.18,.2));k=mt((.010,.012,.020),(.03,.04,.07),9.,.25,coat=.8);ball((0,-.30,.34),.33,k,(1.,.9,.95));ball((-.16,-.16,.06),.30,mt((.80,.80,.78),(.96,.96,.94),12.,.6),(1.2,.9,.7));limb('bk',np.array([(.24,-.36,.36),(.44,-.42,.33),(.66,-.46,.24)]),[.12,.075,.012],mt((.03,.03,.035),rough=.2,coat=1.),18);ball((.13,-.58,.44),.060,mt((.80,.55,.10),rough=.1,coat=1.));ball((.145,-.625,.445),.034,mt((.01,.01,.01),rough=.03,coat=1.));ball((.60,-.50,.10),.155,mt((.06,.36,.62),(.20,.66,.90),3.,.05,coat=1.,emit=.5));[slab(turn(-30-12*i,1.,-.34-.06*i,.16-.05*i,-.2+.03*i),[(-.055,-.30),(.055,-.30),(.05,.22),(-.05,.22)],.03,mt((.01,.06,.14),(.03,.20,.34),8.,.2,coat=1.)) for i in range(3)];spark((-.52,-1.,-.50),.13,mt((1.,1.,1.),emit=2.5))
@icon
def earring():
    """a pirate's earring: a gold hoop with three pearls"""
    g=GOLD();t=lin(-.35,2*pi-.75,80);tube('h',np.stack([.44*np.cos(t+pi/2),0*t,.30+.44*np.sin(t+pi/2)],1),.050,g);pe=mt((.82,.76,.72),(.98,.95,.93),2.,.12,coat=1.,sheen=.5,emit=.05)
    for x,z,r in((-.34,-.36,.155),(0,-.56,.215),(.34,-.36,.155)):rodd(T0,(x*.72,0,-.02-.12*(x==0)),(x,0,z+r),.020,g);turned(turn(0,1.,x,z,0),[(.001,r+.05),(.07,r+.04),(r*.62,r*.80),(r*.55,r*.72)],g);ball((x,0,z),r,pe)
    [spark((x,-1.,z),s,mt((1.,1.,.95),emit=2.5)) for x,z,s in((-.08,-.46,.13),(.36,.58,.12))]
@icon
def gpin():
    """a garnet pin: a red stone in a ring of gold teeth, on a long pin"""
    T=turn(40,1.);g=GOLD();rodd(T,(0,.08,-1.),(0,.08,.9),.030,steel(.2),.022);ball(T(V(0,.08,-1.)),.05,g);ring(T,(0,0,.18),.40,.055,g);[ball(T(V(.42*cos(a),-.05,.18+.42*sin(a))),.062,g) for a in lin(0,2*pi,11)[:-1]];c=T(V(0,-.16,.18));gem(lambda P:np.asarray(P)*.56+V(c[0],c[1]-.05,c[2]+.06),(.62,.012,.035),emit=.55);spark((c[0]-.12,-1.2,c[2]+.20),.16,mt((1.,.95,.92),emit=3.))
@icon
def locket():
    """amber locket, open, with an ant in it"""
    g=GOLD();t=lin(0,1,70);[tube('ch',np.stack([.16+sg*(.055*t+.44*np.sin(t*pi)*(1-.35*t)),.06-.04*t,.40+.66*t-.10*np.sin(t*pi)],1),.024,g) for sg in(-1,1)];ball((.16,.02,1.06),.045,g);ring(T0,(.16,0,.34),.075,.024,g);a=mt((.82,.30,.02),(1.,.60,.10),2.,.06,coat=1.,emit=.35);ball((.16,0,-.20),.50,g,(1.,.28,1.));ball((.16,-.09,-.20),.415,a,(1.,.35,1.))
    k=mt((.03,.012,.006),rough=.3);[ball((.16+x,-.255,-.20+z),r,k,(1.2,.5,1.)) for x,z,r in((-.14,-.02,.070),(-.01,.015,.045),(.10,.03,.055))];[tube('lg',np.array([(.15,-.25,-.19),(.15+dx,-.245,-.19+s*.10),(.15+dx*1.7,-.235,-.19+s*.17)]),.011,k) for s in(-1,1) for dx in(-.09,.0,.09)]
    L=turn(0,1.,-.52,-.22,.05);ball(L(V(0,0,0)),.44,g,(.52,.28,1.));ball(L(V(.05,-.07,0)),.35,metal_((.55,.35,.12),.3,.4),(.50,.25,1.));[ball((-.32,-.04,z),.045,g) for z in(-.06,-.20,-.34)]
@icon
def sunring():
    """a sun compass: a brass dial, a sunstone in the middle throwing a bright edge"""
    b=brass();T=lambda P:(lambda P:np.stack([P[...,0],P[...,1]*cos(.95)-P[...,2]*sin(.95),P[...,1]*sin(.95)+P[...,2]*cos(.95)-.05],-1))(np.asarray(P,float))
    turned(T,[(.001,-.10),(.80,-.10),(.84,-.06),(.84,.02),(.78,.05),(.74,.02),(.001,.02)],b,64);turned(T,[(.001,.026),(.70,.026),(.70,.035),(.001,.036)],mt((.78,.72,.58),(.93,.89,.78),6.,.7),64)
    for i in range(32):a=i*pi/16;r0=.56 if i%8==0 else .62;rodd(T,(r0*cos(a),r0*sin(a),.04),(.68*cos(a),.68*sin(a),.04),.012 if i%8 else .020,mt((.10,.05,.03)))
    for i in range(8):
        a=i*pi/4;L=.50 if i%2==0 else .34;d=V(cos(a),sin(a),0);e=V(-sin(a),cos(a),0);mesh('ray',[T(d*.16+e*.085+V(0,0,.05)).tolist(),T(d*.16-e*.085+V(0,0,.05)).tolist(),T(d*L+V(0,0,.045)).tolist(),T(d*.18+V(0,0,.09)).tolist()],[[0,2,3],[1,3,2],[0,3,1]],GOLD(),False)
    c=T(V(0,0,.13));ball((c[0],c[1],c[2]),.20,mt((1.,.50,.08),(1.,.78,.25),3.,.05,coat=1.,emit=1.6),(1,.9,.85));[spark((x,-1.5,z),s,mt((1.,.93,.65),emit=3.)) for x,z,s in((-.10,.16,.24),(.60,.36,.12))]
@icon
def moondrop():
    """moonstone on a silver crescent: pale, lit from inside"""
    s_=metal_((.70,.74,.82),.16,.15);t=lin(-2.35,2.35,70);limb('cr',np.stack([.56*np.sin(t)*-1,0*t,-.06-.56*np.cos(t)],1),.012+.115*np.cos(t/2.35*pi/2)**.8,s_,20);tube('ch',np.stack([.30*lin(-1,1,40),.08+0*lin(0,1,40),.96-.30*np.abs(lin(-1,1,40))**1.6],1),.018,s_);rodd(T0,(0,.02,.95),(0,-.03,.20),.018,s_);ring(T0,(0,.02,.97),.055,.018,s_)
    for x in(-.30,.30):rodd(T0,(x,.04,.66),(x*1.34,.02,.36),.016,s_)
    K=lambda P:np.asarray(P)*.80+V(0,-.05,-.03);gem(K,(.48,.66,.95),.18,.42,.34,-.52,6,.05,1.1);[spark((x,-1.,z),s,mt((.92,.97,1.),emit=3.)) for x,z,s in((-.12,.18,.17),(.52,-.44,.13),(-.60,.30,.10))]
