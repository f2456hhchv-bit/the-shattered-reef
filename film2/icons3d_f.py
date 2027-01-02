# what the new trees, rocks, gardens, pots and fish give, and what is made of it
from icons3d_e import *
from icons3d_b import logs,ingot,orem,rocky,fish,cooked,SL,DK,plate,board,leaf,green,away,lemon,bowl
import icons3d_b as B_
rng=np.random.default_rng
ST=lambda:mt((.30,.42,.62),(.80,.90,1.),7.,.16,met=.55,coat=.8,emit=.10)       # skyiron
@icon
def withy():
    """a bundle of cut willow, tied"""
    T=turn(38);r=rng(4);b=mt((.22,.26,.07),(.48,.52,.18),6.,.6,st=(8,8,.8))
    for i in range(34):a=r.uniform(0,6.28);q=.17*r.uniform(0,1)**.5;k=1.+.9*abs(1);p=[(q*cos(a)*(1+1.5*abs(t)**2.2)+.02*sin(t*6+a),q*sin(a)*(1+1.2*abs(t)**2)-.05,(.94+r.uniform(-.06,.06)*0)*t) for t in lin(-1,1,14)];limb('w',T(np.array(p)),lin(.030,.016,14),b,8)
    [wrap(T,z-.05,z+.05,.215+.03*abs(z),None or cloth_((.30,.20,.10),(.62,.46,.26)),4,.026) for z in(-.28,.30)]
    gl=mt((.16,.30,.06),(.36,.52,.14),9.,.5);[leaf(T0,tuple(T(V(.25*(-1)**i,-.15,.50+.09*i))),((-1)**i*.7+.5,0,.7),.24,.030,gl) for i in range(5)]
@icon
def thornl():
    """blackthorn, still wearing its thorns"""
    b=mt((.010,.008,.009),(.070,.050,.045),5.,.8,bump=.08,st=(3.4,3.4,.4));co=mt((.34,.12,.06),(.62,.32,.17),5.,.7)
    for x,z,y in((-.16,-.30,0),(.20,.14,-.25)):
        T=away(66,.72,x,z,y);logs(T,b,co,.235,.74);r=rng(int(50+z*10))
        for _ in range(13):a=r.uniform(2.6,6.0);z_=r.uniform(-.6,.6);p=V(.23*cos(a),.23*sin(a),z_);d=V(cos(a),sin(a),.25);limb('t',T(np.array([p,p+d*.10,p+d*.25])),[.035,.020,.002],b,8)
@icon
def sloes():
    """a sprig of sloes, dusty blue"""
    b=mt((.012,.010,.010),(.06,.045,.04),5.,.8);P=smooth([(-.85,0,-.70),(-.2,0,-.20),(.30,0,.35),(.85,0,.75)],30);limb('s',P,lin(.060,.025,30),b,12);[limb('t',np.array([p,p+V(dx,-.05,dz)*.5,p+V(dx,-.05,dz)]),[.030,.016,.002],b,8) for p,dx,dz in((P[6],-.20,.22),(P[15],-.20,.24),(P[24],-.16,.22),(P[19],.24,-.14))]
    m=NT('sl');q=m.noise(3.,5,.6);m.set(Base_Color=m.mix(m.ramp(q,.35,.65),(.020,.022,.085),(.22,.28,.50)),Roughness=.45,Coat_Weight=.25)
    for x,z,r_,y in((-.34,-.62,.23,-.1),(.06,-.42,.25,-.28),(-.14,.10,.21,-.25),(.44,-.14,.24,-.18),(.30,.66,.20,-.1),(-.50,-.12,.20,-.05)):ball((x,y,z),r_,m.m);tube('k',np.array([(x,y,z+r_*.9),(x+.04,y*.5,z+r_+.14)]),.014,green());ball((x+.02,y-r_*.6,z-r_*.62),.030,mt((.02,.015,.02)))
    [leaf(T0,p,d,.40,.10,green()) for p,d in(((.50,-.05,.45),(.9,0,-.1)),((.10,-.05,.16),(-.5,0,.9)))]
@icon
def ironl():
    """ironwood: grey as a gun, and a rust-red heart"""
    b=mt((.055,.065,.080),(.26,.29,.33),5.,.38,met=.6,bump=.05,st=(3.4,3.4,.4));co=mt((.30,.070,.030),(.60,.20,.090),5.,.45,coat=.3);[logs(away(74,.80,x,z,y),b,co,.27,.68) for x,z,y in((-.24,-.34,0),(.28,-.38,-.28),(.04,.18,-.12))]
@icon
def silver():
    m=orem((.86,.90,.98),.16,1.,w=(.48,.54));rocky(5,(0,0,.05),.72,m=m);rocky(16,(.58,-.3,-.52),.26,m=m);rocky(19,(-.56,-.35,-.50),.30,m=m);[spark((x,-1.,z),s,mt((1.,1.,1.),emit=3.)) for x,z,s in((-.22,.34,.20),(.34,-.02,.13))]
@icon
def nacre():
    """mother of pearl, in curved flakes off the inside of a shell"""
    m=NT('nc');P=m.obj();q=m.noise(2.2,4,.6);k=m.noise(9.,3,.5);m.set(Base_Color=m.mix(m.ramp(q,.30,.70),(.42,.80,.84),(.96,.58,.78)),Roughness=.12,Coat_Weight=1.,Sheen_Weight=.3,Emission_Color=(.8,.9,1.),Emission_Strength=.10,Normal=m.bump(k,.01,.5))
    for d,s,x,z,y in((-18,1.,-.18,.14,0),(46,.78,.34,-.20,-.3),(160,.62,-.30,-.46,-.5)):
        T=turn(d,s,x,z,y);X=[]
        for v in lin(0,1,26):X.append([(u*.62*sin(.35+v*2.5),.24*(u*u)+.20*(v-.5)**2+.02*sin(v*30),-.60+1.25*v+.10*u*u+.03*sin(u*9)) for u in lin(-1,1,26)])
        grid('n',T(np.array(X)),m.m,True,1,.06);[tube('g',T(np.array([(u*.60*sin(.35+v*2.5),.24*(u*u)+.20*(v-.5)**2-.035,-.60+1.25*v+.10*u*u) for u in lin(-.9,.9,20)])),.008,mt((.50,.46,.50))) for v in(.25,.45,.65,.82)]
    spark((-.30,-1.,.42),.19,mt((1.,1.,1.),emit=3.))
@icon
def sibar():m=metal_((.84,.87,.94),.14,.12);ingot((-.24,0,-.28),.86,m);ingot((.30,-.25,-.36),.86,m);ingot((.02,-.1,.18),.86,m,metal_((.5,.52,.58),.3));spark((-.20,-1.,.42),.17,mt((1.,1.,1.),emit=3.))
@icon
def sdust():
    """star dust: a heap of glittering grit, blue-white"""
    r=rng(8);d=mt((.16,.24,.44),(.62,.76,.98),16.,.35,emit=.25);X=[[(.80*u*cos(a),.60*u*sin(a),-.62+.92*(1-u)**1.3*(1+.06*sin(a*5+u*7))+.02*sin(a*23+u*40)) for a in lin(0,2*pi,70)] for u in lin(.01,1,40)];grid('h',np.array(X),d,True)
    for _ in range(120):a=r.uniform(pi,2*pi);u=r.uniform(.05,1.05);ball((.80*u*cos(a),.60*u*sin(a)-.02,-.62+.92*max(0,1-u)**1.3+.01),r.uniform(.012,.038),mt((.75,.88,1.),emit=2.2) if r.uniform()<.4 else d,seg=8)
    [spark((x,-1.,z),s,mt((.85,.94,1.),emit=4.)) for x,z,s in((-.04,.34,.22),(-.42,-.18,.13),(.44,-.26,.15),(.18,-.02,.09))]
@icon
def skyl():
    """skyiron: a pitted lump that fell a long way"""
    m=NT('sk');q=m.vor(5.);k=m.noise(7.,7,.7);m.set(Base_Color=m.mix(m.ramp(k,.35,.65),(.035,.045,.070),(.26,.32,.44)),Roughness=.30,Metallic=.85,Coat_Weight=.4,Normal=m.bump(q,.10,1.));rocky(21,(0,0,.02),.80,(1.1,.9,.88),m.m,40);g=mt((.45,.70,1.),emit=3.);r=rng(3)
    for p in([(-.50,-.66,.10),(-.20,-.74,.20),(.02,-.76,-.02),(.30,-.72,.12),(.56,-.58,-.06)],[(.02,-.76,-.02),(.04,-.74,-.30),(-.16,-.66,-.50)]):tube('cr',np.array(p),.022,g)
    spark((-.34,-1.2,.48),.18,mt((.8,.92,1.),emit=3.5))
@icon
def stbar():m=ST();ingot((-.24,0,-.28),.86,m);ingot((.30,-.25,-.36),.86,m);ingot((.02,-.1,.18),.86,m,mt((.45,.75,1.),emit=4.));[spark((x,-1.,z),s,mt((.8,.92,1.),emit=3.5)) for x,z,s in((-.22,.44,.20),(.50,-.18,.12))]
IRW=lambda:wood_((.050,.058,.070),(.24,.27,.31))
@icon
def kaxe():T=turn(40);helve(T,-.98,.80,.070,IRW(),g=cloth_((.03,.04,.12),(.10,.16,.42)));axehead(T,.44,ST(),True,1.1,.10);ring(T,(0,0,.24),.085,.024,metal_((.84,.87,.94),.14,.12),'z');spark((.30,-1.,.62),.17,mt((.8,.92,1.),emit=3.5))
@icon
def kpick():T=turn(40);helve(T,-.98,.68,.070,IRW(),g=cloth_((.03,.04,.12),(.10,.16,.42)));pickhead(T,.55,ST(),metal_((.84,.87,.94),.14,.12));spark((.20,-1.,.66),.17,mt((.8,.92,1.),emit=3.5))
@icon
def srod():
    J['rod']();g=metal_((.84,.87,.94),.10,.1);T=turn(40)
    spark((.34,-1.,.50),.20,mt((1.,1.,1.),emit=3.5));spark((-.10,-1.,-.02),.12,mt((1.,1.,1.),emit=3.5))
@icon
def pot():
    """a lobster pot: a willow hoop-basket with a hole to climb in by"""
    w=mt((.26,.17,.07),(.58,.42,.20),9.,.7);R=lambda q:.66*(1-.30*q**2.5);T=turn(-6)
    for z in lin(-.66,.50,9):q=(z+.66)/1.3;a=lin(0,2*pi,70)[:-1];tube('h',T(np.array([(R(q)*cos(t),R(q)*.72*sin(t),z+.03*sin(t*14+z*9)) for t in a])),.026,w,True)
    for a in lin(0,2*pi,23)[:-1]:tube('r',T(np.array([(R((z+.66)/1.3)*cos(a)*1.0,R((z+.66)/1.3)*.72*sin(a),z) for z in lin(-.70,.52,12)]+[(.22*cos(a),.16*sin(a),.68)])),.022,w)
    a=lin(0,2*pi,40)[:-1];tube('m',T(np.array([(.24*cos(t),.17*sin(t),.68) for t in a])),.055,w,True);rope(T(smooth([(.2,-.1,.70),(.50,-.1,.92),(.72,-.2,.60),(.80,-.3,.0)],30)),.035);grid('fl',T(np.array([[(q*.64*cos(t),q*.46*sin(t),-.68) for t in lin(0,2*pi,40)] for q in lin(.01,1,4)])),mt((.16,.10,.05),(.36,.25,.13)),True)
def lob(T,c,c2,cook=False):
    m=mt(c,c2,5.,.24,coat=.9);d=mt(tuple(x*.25 for x in c),rough=.3)
    limb('bd',T(np.array([(0,0,.42),(0,-.02,.22),(0,-.03,0),(0,-.02,-.12)])),[.05,.155,.185,.165],m,24)
    for i in range(6):z=-.18-.105*i;ball(T(V(0,-.02,z)),.160-.014*i,m,(1.,.8,.50));tube('e',T(np.array([((.155-.014*i)*cos(a),-.02-(.135-.012*i)*sin(a),z-.045) for a in lin(-.1,pi+.1,16)])),.010,d)
    for a in(-.75,-.38,0,.38,.75):v=V(sin(a),0,-cos(a));e=V(v[2],0,-v[0]);grid('f',T(np.array([[V(0,-.02,-.76)+v*.30*u+e*w*.085*sin(.3+u*2.3) for w in lin(-1,1,7)] for u in lin(0,1,9)])),m,True,1,.03)
    for s in(-1,1):
        limb('ar',T(np.array([(s*.12,-.03,.22),(s*.34,-.05,.30),(s*.42,-.05,.50)])),[.050,.050,.060],m,14);q=lin(0,1,20);k=1.1 if s>0 else .92
        limb('cl',T(np.stack([s*(.42+.04*np.sin(q*3)),0*q-.06,.48+.44*k*q],1)),k*(.05+.115*np.sin(np.clip(q*1.05,0,1)*pi)**.8*(1-.3*q)),m,20);limb('tb',T(np.stack([s*(.42-.20*np.sin(q*pi*.6)),0*q-.09,.58+.32*k*q],1)),k*.060*(1-q)**.6+.006,m,14)
        for j in range(4):t=lin(0,1,10);tube('lg',T(np.stack([s*(.14+.30*t),0*t-.02,.12-.09*j+.08*np.sin(t*pi)-.10*t],1)),.020,m)
        t=lin(0,1,16);tube('an',T(np.stack([s*(.05+.26*t*t),0*t-.05,.44+.44*t],1)),.010,m);ball(T(V(s*.055,-.13,.38)),.030,mt((.01,.01,.01),rough=.05,coat=1.))
@icon
def lobster():lob(turn(24,1.02,-.02,-.04),(.020,.045,.095),(.075,.145,.235))
@icon
def clobster():plate(T0);lob(turn(66,.86,-.05,.06,-.50),(.55,.060,.015),(.92,.22,.060));lemon(T0,(.50,-.62,-.34),.15);[leaf(T0,(-.46,-.62,-.28),d,.22,.07,green()) for d in((.8,0,.2),(.1,0,-.9))]
PK=[(0,.03,-.05),(.07,.07,-.09),(.16,.10,-.13),(.35,.16,-.19),(.66,.14,-.16),(.86,.06,-.07),(1,.05,-.05)]
@icon
def pikef():fish(turn(-26),PK,(.070,.110,.040),(.66,.62,.38),lambda u,v:.75*(sin(u*40+v*5)>.55)*(v>-.35)*(v<.75),fins=[(.66,.82,1,.15,.10),(.66,.80,-1,.13,.09)],col2=(.62,.60,.26),finc=(.48,.20,.06),eo=(.125,.45),thick=.6)
@icon
def cpikef():board(T0);cooked(turn(-8,.94,.0,.02,-.35),PK,thick=.6);lemon(T0,(.62,-.72,-.40),.14);[leaf(T0,(-.55,-.72,-.36),d,.24,.07,green()) for d in((-.8,0,.3),(-.3,0,-.9))]
CO=[(0,.05,-.06),(.05,.10,-.11),(.16,.13,-.15),(.5,.12,-.14),(.85,.07,-.08),(1,.02,-.02)]
def eelish(T,c,b,fc,ck=False):
    t=lin(0,1,90);P=np.stack([.66*np.sin(t*7.2+.5)*(1-.25*t),-.25+.25*t,.78-1.50*t],1);R=.150*(1-t**3)*np.minimum(1,.62+t*7)+.012;m=NT('ce');n=m.noise(6.,6,.6);m.set(Base_Color=m.mix(m.ramp(n,.35,.65),c,b),Roughness=.24,Coat_Weight=.8);limb('cg',T(P),R,m.m,24);f=mt(tuple(x*.5 for x in fc),fc,9.,.4);X=[]
    for i in range(8,90):d=P[min(89,i+1)]-P[i-1];d/=np.linalg.norm(d);e=np.cross(d,[0,1,0]);X.append([P[i]+e*(R[i]*.9+.075*q*min(1,(i-8)/10)) for q in lin(0,1,5)])
    grid('fn',T(np.array(X)),f,True,1,.02);h=P[0]+V(-.05,-.10,.02);ball(T(h),.155,m.m,(1.15,.9,.82));tube('mt',T(np.array([h+V(-.19,-.02,-.03),h+V(-.08,-.14,-.05),h+V(.08,-.15,-.05)])),.011,mt((.02,.01,.01)));eye(tuple(T(h+V(-.06,-.12,.05))),.045,(.80,.66,.20),look=(0,-1,0),pr=.5,ir=.85)
@icon
def conger():eelish(turn(8),(.030,.038,.050),(.19,.21,.24),(.36,.40,.44))
@icon
def cconger():
    plate(T0);r=rng(5);m=mt((.42,.15,.04),(.86,.48,.15),9.,.4,coat=.5);w=mt((.80,.72,.58),(.97,.93,.84),9.,.6)
    for x,z,y in((-.34,.12,-.30),(.02,.22,-.28),(.36,.10,-.30),(-.18,-.14,-.58),(.20,-.15,-.58)):T=turn(r.uniform(-14,14),1.,x,z,y);turned(lambda P:T(away_(np.asarray(P).reshape(-1,3),.55).reshape(np.shape(P))),[(.001,-.09),(.185,-.09),(.200,-.05),(.200,.05),(.185,.09)],m,32);turned(lambda P:T(away_(np.asarray(P).reshape(-1,3),.55).reshape(np.shape(P))),[(.185,.088),(.001,.096)],w,32);ball(T(V(0,-.06,.07)),.035,mt((.55,.40,.25)))
    [leaf(T0,(.50,-.70,-.30),d,.22,.07,green()) for d in((.8,0,.2),(.0,0,1.))]
@icon
def moonf():
    """a moonfish: round as a plate, silver, spotted white, red fins"""
    T=turn(-12);m=NT('mf');P=m.obj();sp=m.n('SeparateXYZ');m.l(P,sp.inputs[0]);v=m.vor(7.,feature='F1');z=m.ramp(sp.outputs[2],-.5,.5);b=m.mix(z,(.72,.34,.34),(.10,.20,.42));m.set(Base_Color=m.mix(m.ramp(v,.24,.20),b,(.92,.94,.97)),Roughness=.18,Metallic=.3,Coat_Weight=.8);ball(T(V(.10,0,0)),.62,m.m,(1.,.34,.94));f=mt((.45,.02,.01),(.86,.10,.04),7.,.35,coat=.5)
    for P0,P1 in(([(.0,0,.55),(-.16,0,.55),(-.34,0,.44)],[(-.16,0,.98),(-.34,0,.80),(-.56,0,.52)]),([(.0,0,-.55),(-.16,0,-.55),(-.34,0,-.44)],[(-.10,0,-.96),(-.30,0,-.80),(-.54,0,-.52)]),([(-.48,0,.12),(-.52,0,0),(-.48,0,-.12)],[(-.92,0,.42),(-.74,0,0),(-.92,0,-.42)])):grid('f',T(np.array([[V(*a)*(1-w)+V(*b)*w for w in lin(0,1,8)] for a,b in zip(smooth(P0,16),smooth(P1,16))])),f,True,1,.03)
    grid('pf',T(np.array([[(.18-.36*u,-.235-.06*u,-.06+.16*v*u-.10*u) for v in lin(-1,1,8)] for u in lin(.05,1,10)])),f,True,1,.02);eye(tuple(T(V(.48,-.155,.16))),.085,(.92,.70,.20),look=(0,-1,0),pr=.52,ir=.82);tube('mo',T(np.array([(.70,-.05,-.04),(.62,-.12,-.07),(.56,-.155,-.06)])),.014,mt((.15,.02,.02)))
@icon
def cmoonf():
    plate(T0);m=mt((.46,.13,.05),(.90,.44,.24),8.,.35,coat=.6);r=rng(1);T=turn(-16,.98,0,.04,-.38);X=[[((-.62+1.22*u),-.17*sin(pi*min(1,max(0,v)))-.02,(.34*sin(.35+u*2.5))*(v*2-1)) for v in lin(0,1,20)] for u in lin(0,1,34)];grid('st',T(np.array(X)),m,True,1,.10);[tube('g',T(np.array([(x+.10*v,-.18*sin(pi*(v+1)/2)-.08,.28*v) for v in lin(-.9,.9,12)])),.020,mt((.10,.030,.012),rough=.6)) for x in(-.34,-.10,.14,.36)];lemon(T0,(-.54,-.62,-.30),.15);[leaf(T0,(.54,-.64,-.28),d,.24,.07,green()) for d in((.7,0,-.3),(.2,0,.9))]
def packet(c,draw):
    """a twist of paper with a picture on it, and seeds spilling out"""
    p=mt((.62,.52,.34),(.86,.77,.57),9.,.85);T=turn(8,1.,-.08,.06);slab(T,[(-.48,-.56),(.48,-.56),(.46,.56),(-.46,.56)],.16,p,.03);slab(T,[(-.47,.50),(.47,.50),(.34,.74),(-.34,.74)],.13,p,.03,-.03);slab(T,[(-.39,-.47),(.39,-.47),(.38,.40),(-.38,.40)],.02,mt(tuple(.62+.38*x for x in c)),.01,-.10);draw(lambda P:T(np.asarray(P,float)*V(.40,.40,.40)+V(0,-.14,-.03)));r=rng(2);s=mt((.09,.045,.020),(.30,.17,.08),9.,.5)
    [ball((.40+r.uniform(-.30,.38),-.45+r.uniform(-.2,.1),-.72+r.uniform(-.08,.12)),.050,s,(1.2,.8,.8)) for _ in range(15)]
def bloom(c,n=6,w=.5,L=.9,eye_=(.9,.7,.1),glow=0):
    def f(T):
        m=mt(tuple(x*.6 for x in c),c,6.,.5,emit=glow);[grid('p',T(np.array([[(cos(a)*L*u-sin(a)*w*v*sin(.25+u*2.5),-.12*u,sin(a)*L*u+cos(a)*w*v*sin(.25+u*2.5)) for v in lin(-1,1,7)] for u in lin(0,1,10)])),m,True,1,.04) for a in lin(0,2*pi,n+1)[:-1]];ball(T(V(0,-.25,0)),.10,mt(eye_))
    return f
@icon
def sberry():packet((.6,.05,.2),lambda T:[ball(T(V(x,-.1,z)),.115,mt((.35,.01,.05),(.62,.04,.14),5.,.2,coat=1.)) for x,z in((-.42,.1),(.42,.1),(0,.5),(0,-.25),(-.4,-.55),(.4,-.55))])
@icon
def spoppy():packet((.9,.3,.2),bloom((.86,.06,.03),5,.55,.95,(.02,.02,.02)))
@icon
def sholly():packet((.3,.5,.7),bloom((.28,.42,.72),9,.20,1.,(.35,.45,.8)))
@icon
def sbloodw():packet((.6,.1,.2),lambda T:[ball(T(V(.9*q*(.35*cos(a)),-.1,-.8+1.7*h)),.060,mt((.45,.01,.05),(.80,.08,.16),5.,.4)) for h in lin(0,1,8) for q in(0,1) for a in(0,pi) if q or a==0])
@icon
def smoonw():packet((.45,.6,.95),bloom((.60,.78,1.),7,.26,.95,(.95,.97,1.),.5))
@icon
def skingc():packet((.95,.8,.2),bloom((1.,.72,.04),6,.52,.90,(.60,.25,.02)))
@icon
def snshade():packet((.5,.3,.7),bloom((.36,.08,.56),5,.34,1.,(.95,.80,.10)))
@icon
def moonw():
    """moonwort: pale bells up a stem, lit from inside"""
    g=mt((.05,.12,.08),(.16,.30,.20),6.,.5);P=smooth([(.12,0,-.95),(-.02,0,-.2),(.10,0,.80)],40);limb('s',P,lin(.035,.014,40),g,10);f=mt((.42,.58,.92),(.88,.95,1.),5.,.35,emit=.55)
    for i in range(11):p=P[12+int(i*2.4)];s=(-1)**i;k=1.1-.055*i;c=p+V(s*.24*k,-.10,-.02);tube('k',np.array([p,p+V(s*.14*k,-.05,.08),c+V(0,0,.10*k)]),.014,g);turned(turn(s*-16,k,c[0],c[2],c[1]),[(.015,.12),(.07,.08),(.10,-.02),(.14,-.13),(.12,-.13),(.001,.0)],f,20);ball((c[0]+s*.02,c[1]-.02,c[2]-.14*k),.022,mt((1.,.9,.5),emit=1.))
    [leaf(T0,p,d,.62,.10,g) for p,d in(((.06,-.02,-.62),(-1,0,.55)),((.07,-.02,-.72),(1,0,.50)))];[spark((x,-1.,z),s,mt((.85,.94,1.),emit=3.)) for x,z,s in((-.42,.56,.14),(.50,.20,.11))]
@icon
def kingc():
    """kingcup: fat gold flowers and round leaves"""
    g=mt((.03,.11,.03),(.10,.26,.07),6.,.35,coat=.5);f=mt((.90,.50,.01),(1.,.80,.06),5.,.22,coat=.9)
    for x,z,s in((-.38,-.36,.44),(.42,-.44,.40),(.02,-.66,.34)):grid('l',np.array([[(x+s*u*cos(a)*(1-.25*(abs(a-pi/2)<.3)),-.02-.10*u*u,z+s*.85*u*sin(a)) for a in lin(0,2*pi,40)] for u in lin(.01,1,8)]),g,True,1,.03)
    for x,z,y,s in((-.30,.30,-.25,1.),(.36,.16,-.35,.92),(.02,.66,-.15,.72)):
        limb('s',smooth([(x*.3,0,-.9),(x*.8,y*.5,-.3),(x,y+.05,z)],16),np.full(16,.032),g,10)
        for j in range(5):a=j*2*pi/5+.3*x;d=V(cos(a),0,sin(a));e=V(-sin(a),0,cos(a));grid('p',np.array([[V(x,y,z)+d*.34*s*u+e*.19*s*w*sin(.3+u*2.3)+V(0,-.16*u*u,0) for w in lin(-1,1,9)] for u in lin(0,1,10)]),f,True,1,.03)
        [ball((x+.07*s*cos(a),y-.10,z+.07*s*sin(a)),.026,mt((.75,.36,.01))) for a in lin(0,2*pi,11)[:-1]];ball((x,y-.10,z),.055*s,mt((.35,.45,.05)))
@icon
def nshade():
    """nightshade: purple stars, black berries"""
    g=mt((.015,.040,.030),(.060,.120,.070),6.,.45,coat=.3);P=smooth([(-.10,0,-.95),(.05,0,-.1),(-.05,0,.85)],30);limb('s',P,lin(.040,.016,30),mt((.10,.04,.12),(.24,.12,.26)),10);[leaf(T0,tuple(P[i]),(s*1.,0,.35),.66,.20,g) for i,s in((7,-1),(11,1),(18,-1),(23,1))]
    f=mt((.16,.03,.32),(.48,.16,.72),5.,.35)
    for x,z in((-.28,.02),(.34,.42)):[grid('p',np.array([[V(x,-.28,z)+V(cos(a),0,sin(a))*.27*u+V(-sin(a),0,cos(a))*.085*w*sin(.4+u*2.4)+V(0,.10*u*u,0) for w in lin(-1,1,7)] for u in lin(0,1,9)]),f,True,1,.02) for a in lin(.3,.3+2*pi,6)[:-1]];limb('y',np.array([(x,-.28,z),(x,-.44,z-.01)]),[.060,.022],mt((.95,.72,.06),rough=.35),12)
    k=mt((.008,.006,.014),(.030,.020,.050),5.,.06,coat=1.);[ball((x,-.36,z),.135,k) for x,z in((.30,-.16),(.10,-.42),(.44,-.46),(-.34,-.52))]
@icon
def steady():
    """moonwort tea: a round pot-bellied flask, silver-blue, with a crescent on it"""
    flask([(.001,-.84),(.40,-.84),(.58,-.66),(.62,-.36),(.50,-.06),(.20,.16),(.15,.28),(.15,.52),(.20,.55),(.20,.60)],(.34,.52,.90),-.12,cr=.14);t=lin(-2.1,2.1,40);limb('cr',np.stack([.10-.24*np.cos(t),0*t-.66,-.40+.24*np.sin(t)],1),.008+.050*np.cos(t/2.1*pi/2)**.8,metal_((.84,.87,.94),.14,.12),12);ring(T0,(0,0,.24),.17,.030,metal_((.84,.87,.94),.14,.12),'z')
@icon
def lucky():
    """kingcup cordial: a squat gold bottle with a flower stopper"""
    flask([(.001,-.84),(.60,-.84),(.66,-.76),(.66,-.14),(.56,.02),(.22,.12),(.17,.22),(.17,.44),(.22,.47),(.22,.52)],(.95,.56,.02),.0,cr=.16,cork=False);g=GOLD();limb('st',np.array([(0,0,.44),(0,0,.64)]),[.15,.16],g,24);[grid('p',np.array([[V(0,-.05,.74)+V(cos(a),0,sin(a))*.24*u+V(-sin(a),0,cos(a))*.11*w*sin(.4+u*2.4)+V(0,-.06*u,0) for w in lin(-1,1,7)] for u in lin(0,1,9)]),g,True,1,.03) for a in lin(0,2*pi,7)[:-1]];ball((0,-.12,.74),.065,mt((.70,.10,.02),rough=.15,coat=1.))
@icon
def unseen():
    """nightshade draught: a tall violet bottle, draped, half not there"""
    flask([(.001,-.88),(.34,-.88),(.40,-.80),(.40,.02),(.30,.24),(.13,.36),(.13,.62),(.18,.65),(.18,.70)],(.16,.02,.34),-.02,cr=.12);m=mt((.10,.07,.16),(.24,.18,.34),9.,.9,sheen=.6);grid('dr',np.array([[((.43+.05*v)*cos(a),-(.43+.05*v)*sin(a),-.50-.10*v+.34*sin(a*.5+.2)*v*0+.28*(1-v)+.05*sin(a*7)*v) for a in lin(-.4,pi+.4,50)] for v in lin(0,1,10)]),m,True,1,.02);[ball((s*.15,-.50,-.36),.055,mt((.95,.85,.25),emit=2.),(1.2,.5,.7)) for s in(-1,1)];[spark((x,-1.,z),s,mt((.75,.55,1.),emit=3.)) for x,z,s in((.52,.30,.13),(-.50,.10,.10))]
@icon
def sgin():
    """sloe gin, in a stone bottle"""
    m=mt((.42,.28,.15),(.74,.58,.38),6.,.4,coat=.6);turned(T0,[(.001,-.86),(.44,-.86),(.48,-.80),(.48,.10),(.40,.32),(.17,.44),(.15,.62),(.20,.64),(.20,.72),(.15,.74),(.001,.74)],m,48);turned(T0,[(.485,-.02),(.49,.06),(.43,.26),(.40,.30)],mt((.20,.10,.05),(.40,.22,.10),6.,.35,coat=.6),48);limb('ck',np.array([(0,0,.70),(0,0,.86)]),[.13,.15],mt((.34,.20,.09),(.62,.42,.22),16.,.9),20);a=lin(-1.1,1.1,24);tube('hd',np.stack([.44+.20*np.cos(a),0*a,.36+.20*np.sin(a)],1),.045,m);k=mt((.030,.035,.13),(.20,.25,.46),4.,.4);[ball((x,-.50,z),.085,k) for x,z in((-.10,-.34),(.10,-.36),(0,-.50))];leaf(T0,(0,-.50,-.26),(.6,0,.6),.26,.07,green())
