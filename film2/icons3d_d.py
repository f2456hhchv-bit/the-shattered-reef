# loot: what falls out of things, what hides in trees and rocks, and the weapons you have to win
from icons3d import *;from icons3d_b import T0,fish,leaf,green,plate,cooked,rocky,orem,lemon,bowl,DK,CB,CY,board,away
from icons3d_c import clay,dots,flask,rnd,g_,slab,spark,petal
rng=np.random.default_rng
def gem(T,c,tab=.40,gir=.66,top=.30,bot=-.78,k=8,rough=.04,emit=.35,sq=1.):
    """a cut stone. flat faces, a table on top, and light inside it"""
    a=lin(0,2*pi,k+1)[:-1]+pi/k;m=NT('gem');n=m.noise(2.2,4,.6);m.set(Base_Color=m.mix(m.ramp(n,.3,.7),tuple(x*.55 for x in c),c),Roughness=rough,Metallic=0.,Coat_Weight=1.,Coat_Roughness=.03,Emission_Color=c,Emission_Strength=emit,Specular_IOR_Level=1.)
    R=[(tab,top,0),(tab*1.0+.5*(gir-tab),top-.10,pi/k),(gir,top-.26,0),(gir*.99,top-.33,0),(gir*.52,(top+bot)*.5-.02,pi/k),(.005,bot,0)];X=np.array([[(r*cos(t+o),r*sin(t+o)*sq,z) for t in a] for r,z,o in R]);V_=X.reshape(-1,3);F=[]
    for i in range(len(R)-1):
        for j in range(k):F+=[[i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k],[i*k+j,(i+1)*k+(j+1)%k,(i+1)*k+j]]
    F.append(list(range(k))[::-1]);return mesh('gem',T(away_(V_)).tolist(),F,m.m,False)
def away_(P,e=.62):      # tipped toward us, so the table shows
    c,s=cos(e),sin(e);P=np.asarray(P,float);return np.stack([P[:,0],P[:,1]*c-P[:,2]*s,P[:,1]*s+P[:,2]*c],1)
def folds(T,out,m,amp=.05,n=26,seed=1):
    """a limp piece of cloth lying on itself"""
    r=rng(seed);ph=r.uniform(0,6,4);X=np.array([[(x,-.10-amp*sin(x*9+ph[0]+z*3)-amp*.8*sin(z*11+ph[1]+x*4)-.10*exp(-((x-.1)**2+(z)**2)*3),z+amp*.5*sin(x*6+ph[2])) for x in lin(out(z)[0],out(z)[1],n)] for z in lin(-.62,.66,n)]);return grid('cl',T(X),m,True,1,.03)
from math import exp
@icon
def rag():
    """a strip of striped shirt, wrung out and knotted"""
    m=NT('str');P=m.obj();sp=m.n('SeparateXYZ');m.l(P,sp.inputs[0]);w=m.math('SINE',m.math('MULTIPLY',sp.outputs[2],30.));n=m.noise(40,5,.7);c=m.mix(m.ramp(w,-.15,.15),(.66,.64,.56),(.075,.14,.25));c=m.mix(m.math('MULTIPLY',m.ramp(m.noise(3,6,.7),.5,.7),.45),c,(.12,.16,.12));m.set(Base_Color=c,Roughness=.9,Normal=m.bump(n,.01,.8))
    def tail(d,x,z,sd,y):
        T=turn(d,1.,x,z,y);X=[]
        for v in lin(0,1,30):w_=.10+.34*v**.8;X.append([(w_*u+.05*sin(v*7+sd),-.09*sin(u*5.5+v*5+sd)*v**.5-.05*(1-u*u),-.95*v-(.07*sin(u*13+sd)+.05*sin(u*29)) *(v>.97)) for u in lin(-1,1,26)])
        grid('rg',T(np.array(X)),m.m,True,1,.025)
    tail(38,-.08,.34,0,.05);tail(-24,.10,.34,2,-.05);tail(152,.02,.26,4,.10)
    k=lin(0,2*pi,30)[:-1];tube('kn',smooth(np.array([(.26*cos(t)+.02,-.20-.12*sin(t*2),.34+.17*sin(t)) for t in k]),60),.115,m.m,True);ball((.02,-.20,.34),.17,m.m)
    [ball((x,-.36,z),.030,mt((.35,.60,.62),(.6,.8,.82),rough=.08,coat=1.),(1,.7,1.3)) for x,z in((-.50,-.40),(.42,-.30),(.36,.02))]
@icon
def buckle():
    g=brass();d=hide();T=turn(-14);slab(T,[(-1.0,-.17),(.9,-.17),(.99,0),(.9,.17),(-1.0,.17)],.07,d,.02,.10)
    P=[(-.50,-.44),(.42,-.44),(.50,-.36),(.50,.36),(.42,.44),(-.50,.44),(-.58,.36),(-.58,-.36)];q=np.array([(x,-.06,z) for x,z in P]);tube('fr',T(smooth(np.concatenate([q,q[:1]]),80)[:-1]),.085,g,True);rodd(T,(-.06,-.02,-.44),(-.06,-.02,.44),.05,g);rodd(T,(-.06,-.08,0),(.56,-.17,0),.045,g,.03);[ball(T(V(x,.05,0)),.035,mt((.02,.01,.006))) for x in(.72,-.80)]
@icon
def purse():
    a=(.17,.065,.030);b=(.42,.19,.085);clay('pu',[(ell((0,0,-.24),(.60,.44,.52)),b,.05),(ell((0,0,.20),(.30,.25,.22)),b,.16),(ell((0,0,.56),(.36,.28,.13)),b,.10)],hide(a,b));rope(np.array([(.31*sin(t),-.27*cos(t),.34+.02*sin(t*3)) for t in lin(0,2*pi,30)]),.045);rope(np.array([(.05,-.30,.34),(.16,-.42,.14),(.12,-.50,-.08)]),.035);rope(np.array([(.0,-.30,.34),(-.12,-.42,.12),(-.06,-.50,-.10)]),.035)
    g=g_();F=lambda c,s,t:(lambda P:turn(t,s,*c[:1],c[2],c[1])(np.asarray(P)[...,[0,2,1]]*[1,-1,1]))
    for c,s,t in(((.52,-.50,-.66),.26,10),((.72,-.35,-.48),.22,-30),((-.50,-.52,-.70),.22,25)):turned(F(c,s,t),[(.001,.16),(.78,.16),(.84,.24),(.96,.24),(1.,.14),(1.,-.14)],g)
@icon
def band():
    T=turn(0);a=lin(0,2*pi,90)[:-1];g=metal_((.95,.64,.22),.16,.15);e=.95;X=np.array([[(r*cos(t),r*sin(t)*cos(e)-z*sin(e),r*sin(t)*sin(e)+z*cos(e)) for t in a] for r,z in((.62,-.20),(.70,-.20),(.74,-.10),(.755,0),(.74,.10),(.70,.20),(.62,.20),(.60,.10),(.60,-.10),(.62,-.20))]);grid('bd',X,g,True);[spark((x,-1.,z),s,mt((1.,.95,.75),emit=2.5)) for x,z,s in((-.50,.60,.20),(.62,-.10,.11))]
def drum(T,m,raw=True):
    """a leg of something, bone and all"""
    b=bone();limb('bn',T(np.array([(0,0,-.90),(0,0,-.30)])),[.085,.075],b,20);ball(T(V(-.075,0,-.90)),.105,b);ball(T(V(.075,0,-.92)),.10,b);q=lin(0,1,24);limb('mt',T(np.stack([.10*np.sin(q*2.6),0*q,-.48+1.20*q],1)),.085+.40*np.sin(np.clip(q,0,1)**.80*pi)**.75*(.55+.55*q),m,32)
@icon
def gooseleg():drum(turn(36),mt((.62,.24,.20),(.86,.56,.47),6.,.30,coat=.5,sub=.2));drum(turn(-30,.74,-.22,-.06,-.50),mt((.60,.22,.19),(.84,.52,.44),6.,.30,coat=.5,sub=.2))
@icon
def groast():
    plate(T0);m=mt((.17,.050,.012),(.56,.23,.060),5.,.24,coat=.8);drum(turn(52,.78,.06,.06,-.42),m);[ball((x,-.55,z),.085,mt((.60,.42,.16),(.82,.66,.34),6.,.5,coat=.4)) for x,z in((-.50,-.20),(-.34,-.34),(-.56,-.02))];[leaf(T0,(.36,-.62,-.28),d,.34,.085,green()) for d in((.8,0,-.3),(.5,0,.5))]
CR=lambda:mt((.50,.065,.018),(.90,.25,.080),4.,.26,coat=.8)
TIP=lambda:mt((.86,.78,.62))
@icon
def crabmeat():
    """a bowl of cracked claws, with the white showing"""
    bowl(T0,(.045,.09,.27),(.72,.70,.65),.84,.46,-.80,(.16,.20,.24));r=rng(6);w=mt((.82,.72,.62),(.98,.93,.86),16.,.5,coat=.2,sub=.2)
    for d,x,z,y,sz in((-34,-.36,-.10,-.10,.56),(36,.38,-.13,-.14,.54),(4,.02,.06,.10,.62)):nipper(turn(d,sz,x,z,y),CR(),TIP())
    for i in range(16):
        a=r.uniform(-pi,pi);x,z=r.uniform(-.56,.56),-.42+r.uniform(-.04,.10);P=np.array([(x+(t-.5)*.30,-.52-.06*sin(t*pi),z+(t-.5)*.12*sin(a)) for t in lin(0,1,7)]);limb('cm',P,.075*np.sin(lin(.25,pi-.25,7))+.015,w,12)
@icon
def dcrab():
    """served in its own shell, claws and all"""
    plate(T0);m=CR();X=[]
    for v in lin(-1,1,40):
        for_=.60*(1-abs(v)**2.3)**.5+.004;X.append([(for_*sin(a),-.34-.20*(1-abs(v)**2.)**.5*cos(a)**.7,.10+.36*v+.05*(abs(sin(a))**2)) for a in lin(-pi/2,pi/2,40)])
    grid('sh',np.array(X),m,True);w=mt((.84,.66,.44),(.98,.90,.74),12.,.5,coat=.2);r=rng(2)
    for _ in range(40):a=r.uniform(0,2*pi);q=r.uniform(0,1)**.5;ball((.40*q*cos(a),-.58-.05*(1-q),.10+.20*q*sin(a)),r.uniform(.05,.085),w)
    for s_ in(-1,1):
        T=lambda P,s_=s_:turn(s_*38,.50,s_*.60,.30,-.48)(np.asarray(P,float)*V(s_*-1,1,1));nipper(T,m,TIP())
        for k in range(3):q=lin(0,1,10);limb('lg',np.stack([s_*(.46+.34*q),-.50+.06*q,-.02-.13*k-.16*q*q+.10*np.sin(q*pi)],1),.050*(1-q)**.5+.008,m,12)
    [leaf(T0,(.0,-.72,.12),d,.20,.06,green()) for d in((.8,0,.5),(-.7,0,.5),(.1,0,1.))];lemon(T0,(.48,-.62,-.34),.15)
def nipper(T,m,tip):
    q=lin(0,1,26);limb('pl',T(np.stack([-.20+.34*np.sin(q*2.3),0*q,-.72+1.16*q],1)),.13+.31*np.sin(np.clip(q,0,1)*pi)**.8*(1-.15*q),m,30)
    t=lin(0,1,22);limb('a1',T(np.stack([.30*np.cos(t*1.5)-.02-.34*t*t,-.02+0*t,.22+.78*t],1)+[.0,0,0]),.20*(1-t)**.75+.014,m,22);limb('a2',T(np.stack([-.30-.16*np.sin(t*pi)+.22*t*t,-.02+0*t,.18+.66*t],1)),.155*(1-t)**.75+.012,m,22)
    for k in range(6):u=.18+.11*k;ball(T(V(.30*cos(u*1.5)-.02-.34*u*u-.17*(1-u)**.75,-.03,.22+.78*u)),.038*(1-u*.5),tip)
@icon
def claw():nipper(turn(30,.98,-.02,-.06),mt((.45,.060,.020),(.86,.24,.085),4.,.26,coat=.8),mt((.86,.78,.62)))
@icon
def mothdust():
    flask([(.001,-.80),(.46,-.80),(.50,-.74),(.50,.10),(.40,.24),(.26,.30),(.26,.44),(.32,.47),(.32,.53)],(.74,.62,.34),-.16,cr=.25);r=rng(3);m=mt((1.,.86,.46),emit=2.);[ball((r.uniform(-.40,.40),-.44-r.uniform(0,.08),r.uniform(-.70,.12)),r.uniform(.012,.026),m) for _ in range(60)];[spark((x,-1.,z),s,m) for x,z,s in((.62,.28,.17),(-.62,.02,.12),(.54,-.36,.09))]
@icon
def silk():
    """a bobbin, wound so that you can see the thread"""
    T=turn(20);w=wood_();m=mt((.93,.60,.16),(1.,.86,.46),40.,.16,met=.35,coat=1.);rodd(T,(0,0,-.90),(0,0,.90),.10,w);[turned(T,[(.001,z-.07),(.44,z-.07),(.50,z),(.44,z+.07),(.001,z+.07)],w) for z in(-.72,.72)]
    for k,(a0,sg) in enumerate(((0,1),(1.3,-1),(2.6,1),(3.9,-1))):
        t=lin(0,1,1500);z=-.60+1.20*np.abs(((t*4+a0)%2)-1);R=.30+.055*k+.05*np.cos(z*2.4);a=sg*t*2*pi*42;tube('sk',T(np.stack([R*np.cos(a),R*np.sin(a),z],1)),.017,m)
    t=lin(0,1,60);tube('e',smooth(np.stack([.28+.62*t-.18*np.sin(t*5.5)*t,-.46+0*t,-.30-.46*t+.16*np.sin(t*7.5)],1),60),.024,m);[spark((x,-1.,z),q,mt((1.,.97,.80),emit=3.)) for x,z,q in((-.44,.44,.18),(.52,.30,.10))]
@icon
def leechoil():
    flask(rnd(.50,-.34,.13,.50),(.20,.022,.070),.0,cr=.125);d=mt((.045,.012,.030),(.13,.030,.060),6.,.14,coat=1.);q=lin(0,1,26);limb('le',np.stack([-.40+.86*q,-.56-.03*np.sin(q*pi),-.30+.13*np.sin(q*6.5)],1),.045+.060*np.sin(q*pi)**.7,d,18)
@icon
def powder():
    w=mt((.10,.045,.020),(.33,.165,.075),5.,.55,0,.02,.12,(5,5,.5),0.);turned(T0,[(.001,-.72),(.44,-.72),(.52,-.40),(.56,0),(.52,.40),(.44,.72),(.001,.72)],w);[turned(T0,[(r+.02,z-.05),(r+.035,z),(r+.02,z+.05)],dull()) for z,r in((-.56,.475),(-.22,.548),(.22,.548),(.56,.475))];r=rng(5);k=mt((.018,.018,.020),(.07,.07,.075),20.,.9);[ball((.46+r.normal(0,.16),-.55+r.uniform(-.1,.1),-.78+abs(r.normal(0,.07))),r.uniform(.03,.055),k,(1,1,.8)) for _ in range(46)]
    s=slab(T0,[(-.20,-.22),(.20,-.22),(.0,.16)],.02,mt((.62,.10,.05)),.006,-.575)
@icon
def braid():
    g=metal_((.95,.64,.20),.28,.25);t=lin(0,1,140)
    for k in range(3):a=t*2*pi*4+k*2*pi/3;tube('br',np.stack([.10+.46*np.sin(t*5.2)*(1-.3*t)+.10*np.cos(a),-.05-.07*np.sin(a*2),.84-1.34*t+.0*a],1),.062,g)
    c=V(.10+.46*sin(5.2)*.7,-.05,-.56);ball(c,.16,g);r=rng(1)
    for i in range(34):a=i/34*2*pi;tube('ts',np.array([c+V(.11*cos(a),.11*sin(a),-.06),c+V(.17*cos(a),.15*sin(a),-.26),c+V(.19*cos(a)+r.normal(0,.01),.16*sin(a),-.47)]),.020,g)
@icon
def bottle():
    T=turn(28);g=(.50,.74,.60);P=[(.001,-.86),(.34,-.86),(.38,-.80),(.38,.12),(.32,.30),(.13,.46),(.125,.72),(.165,.74),(.165,.80),(.125,.82)];turned(T,P,glass((.66,.90,.78),.02),64);p=mt((.74,.60,.36),(.96,.86,.62),5.,.85,emit=1.5);turned(T,[(.001,-.62),(.20,-.62),(.20,.14),(.001,.14)],p);turned(T,[(.215,-.30),(.225,-.25),(.215,-.20)],mt((.60,.04,.03)));limb('ck',T(np.array([(0,0,.70),(0,0,.96)])),[.11,.13],mt((.34,.20,.09),(.62,.42,.22),16.,.9),20);r=rng(3);[ball(T(V(.38*cos(a),-.38*abs(sin(a)),z)),s,mt((.62,.60,.54),(.84,.82,.74))) for a,z,s in((.9,-.60,.06),(1.1,-.72,.045),(.7,-.74,.05),(2.3,.0,.04))]
@icon
def nest():
    r=rng(7)
    for i in range(300):
        a=r.uniform(0,2*pi);R=r.uniform(.50,.78);h=-.34+.26*((R-.5)/.28)+r.normal(0,.07);L=r.uniform(.3,.8);q=lin(-.5,.5,7)*L;P=np.stack([(R+r.normal(0,.02))*np.cos(a+q),-(R)*.46*np.sin(a+q)*1.-.05,h+.34*np.sin(a+q)*.55+r.normal(0,.25)*q*.4],1);tube('tw',P,r.uniform(.010,.020),mt(*(((.10,.055,.025),(.30,.18,.085)) if i%3 else ((.34,.24,.11),(.62,.48,.25))),5.,.9))
    quill=mt((.60,.50,.34),(.86,.78,.60))
    def plume(T,c,c2,bend):
        q=lin(0,1,40);S=lambda u:V(bend*u*u,-.05-.05*sin(u*pi),-.62+1.42*u);f=mt(c,c2,9.,.75,sheen=.5)
        for sg in(-1,1):
            X=[]
            for u in q:w=.25*sin(min(1,u*1.12)*pi)**.55*(1-.25*u)*(u>.12);X.append([tuple(S(u)+V(sg*w*v,-.03*v*v+.012*sin(u*60),-.16*v*w*2.2+.10*v*w+.035*v*(sin(u*48)>.86))) for v in lin(0,1,8)])
            grid('pl',T(np.array(X)),f,True,1,.014)
        limb('qu',T(np.array([S(u) for u in lin(-.12,1,20)])),lin(.026,.006,20),quill,10)
    plume(turn(-26,.70,-.20,.22,-.30),(.66,.66,.66),(.96,.95,.92),-.16);plume(turn(20,.74,.16,.24,-.36),(.20,.30,.42),(.48,.62,.74),.18);plume(turn(74,.56,.40,-.02,-.62),(.50,.26,.12),(.80,.52,.28),.20)
@icon
def geode():
    m=orem((.30,.25,.20),.8,0.);rocky(3,(0,.20,0),.84,(1,.7,.92),mt((.10,.09,.085),(.34,.31,.28),5.,.85));turned(lambda P:np.asarray(P)[...,[0,2,1]]*[1,-1,1]+[0,-.20,0],[(.70,.20),(.66,.30),(.56,.26),(.40,.10),(.001,.02)],mt((.55,.48,.62),(.86,.82,.92),9.,.3,coat=.6));r=rng(2);ms=[mt((.30,.10,.52),(.62,.34,.88),5.,.10,coat=1.,emit=.7),mt((.50,.28,.74),(.84,.66,.98),5.,.10,coat=1.,emit=.7)]
    for i in range(64):a=r.uniform(0,2*pi);q=.60*r.uniform(0,1)**.5;c=V(q*cos(a),-.30,q*sin(a));d=V(-cos(a)*q*.9+r.normal(0,.12),-1.,-sin(a)*q*.9+r.normal(0,.12));d/=np.linalg.norm(d);L=r.uniform(.18,.38);u=np.cross(d,[0,0,1.]);u/=np.linalg.norm(u);v=np.cross(d,u);w=r.uniform(.05,.085);grid('cr',np.array([[c+d*L*t+(u*cos(b)+v*sin(b))*w*k for b in lin(0,2*pi,7)[:-1]] for t,k in((-.2,1),(.68,1),(1.,.02))]),ms[i%2],True).data.polygons.foreach_set('use_smooth',[False]*12)
@icon
def oysters():
    from icons3d_c import shellmat
    r=rng(4)
    def half(T,m,cup,y):
        X=[]
        for v in lin(0,1,18):X.append([(v*(.64+.05*sin(a*5)+.03*sin(a*11))*cos(a),y-cup*(1-v*v)+.03*sin(v*26),v*(.78+.06*sin(a*3))*sin(a)) for a in lin(0,2*pi,48)[:-1]])
        grid('oy',T(np.array(X)),m,True,1,.03)
    o=mt((.16,.15,.14),(.46,.43,.38),9.,.8,bump=.03);p=mt((.62,.60,.62),(.92,.90,.90),3.,.14,coat=1.);half(turn(18,.92,-.16,-.10,.10),o,.30,.0);half(turn(18,.84,-.16,-.10,-.12),p,-.12,.0);ball((-.02,-.42,-.16),.17,mt((.86,.82,.80),(.99,.96,.94),3.,.08,coat=1.,emit=.15));half(turn(-28,.62,.50,.36,-.05),o,.30,.0)
@icon
def pearl():
    m=mt((.84,.78,.78),(.99,.96,.93),2.4,.09,coat=1.,emit=.14,sub=.2);ball((-.02,0,-.02),.66,m,(1,1,1),64);spark((-.50,-1.,.58),.24,mt((1.,1.,.96),emit=3.));spark((.66,-1.,-.24),.13,mt((1.,1.,.96),emit=3.))
@icon
def amber():
    m=NT('am');n=m.noise(3,6,.6);m.set(Base_Color=m.mix(m.ramp(n,.3,.7),(.66,.20,.010),(.98,.56,.060)),Roughness=.07,Coat_Weight=1.,Emission_Color=(.95,.42,.03),Emission_Strength=.45);r=rng(9);clay('am',[(ell((0,0,-.04),(.62,.38,.66)),(1,1,1),.05),(ell((.24,-.05,.34),(.34,.28,.34)),(1,1,1),.10),(ell((-.28,0,-.34),(.34,.30,.32)),(1,1,1),.10)],m.m);k=mt((.05,.02,.01));[limb('lg',np.array([(.02,-.40,.02),(.02+dx*.5,-.44,.02+dz*.7),(.02+dx,-.42,.02+dz)]),[.014,.011,.008],k,8) for dx,dz in((.20,.12),(.22,-.04),(.16,-.18),(-.20,.12),(-.22,-.04),(-.16,-.18))];[ball((.02,-.42,z),s,k,(1,.6,1.2)) for z,s in((.10,.055),(.0,.065),(-.13,.085))];[ball((r.uniform(-.4,.4),-.36,r.uniform(-.5,.5)),.018,mt((1.,.85,.45),emit=1.)) for _ in range(14)]
@icon
def honey():
    m=NT('hn');n=m.noise(3,5,.6);m.set(Base_Color=m.mix(m.ramp(n,.3,.7),(.80,.32,.012),(.99,.66,.10)),Roughness=.06,Coat_Weight=1.,Emission_Color=(.95,.50,.05),Emission_Strength=.35);wx=mt((.62,.32,.05),(.90,.62,.18),8.,.45,coat=.3);T=turn(-12);R=.155
    for i in range(-4,5):
        for j in range(-4,5):
            x=(i+.5*(j%2))*R*1.74;z=j*R*1.50
            if abs(x)+abs(z)*.5>.84 or abs(z)>.64:continue
            a=[(x+R*.98*cos(t),z+R*.98*sin(t)) for t in np.arange(6)*pi/3+pi/6];b=[(x+R*.74*cos(t),z+R*.74*sin(t)) for t in np.arange(6)*pi/3+pi/6];X=np.array([[(p[0],-.16,p[1]) for p in a],[(p[0],-.18,p[1]) for p in b],[(p[0],.10,p[1]) for p in b]]);o=grid('cell',T(X),wx,True);o.data.polygons.foreach_set('use_smooth',[False]*12);slab(T,b[::-1],.03,m.m,.005,-.06 if (i+j)%3 else -.13)
    slab(T,[(-.86,-.72),(.86,-.72),(.90,0),(.86,.72),(-.86,.72),(-.90,0)][::-1],.10,wx,.02,.14);q=lin(0,1,14);[limb('dr',np.stack([x+0*q,-.24+0*q,z-L*q],1),.050+.045*q**3,m.m,16) for x,z,L in((.34,-.50,.42),(-.10,-.60,.26))]
@icon
def seaglass():
    for d,x,z,y,s,c in((20,-.26,.20,0,.56,((.10,.42,.34),(.34,.72,.60))),(-34,.34,.02,-.20,.48,((.10,.28,.50),(.36,.62,.80))),(70,-.10,-.44,-.34,.42,((.58,.60,.54),(.86,.90,.84)))):
        m=NT('sg');n=m.noise(5,6,.6);m.set(Base_Color=m.mix(m.ramp(n,.3,.7),*c),Roughness=.42,Coat_Weight=.15,Emission_Color=c[1],Emission_Strength=.16,Subsurface_Weight=.3,Subsurface_Scale=.1);r=rng(int(d)+50);a=lin(0,2*pi,9)[:-1];R=r.uniform(.72,1.05,8);P=smooth(np.array([(R[i%8]*cos(a[i%8]),0,R[i%8]*sin(a[i%8])) for i in range(9)]),40)[:-1];slab(turn(d,s,x,z,y),[(p[0],p[2]) for p in P][::1],.34,m.m,.14)
@icon
def garnet():gem(T0,(.52,.010,.035),.40,.70,.34,-.74,8);spark((-.40,-1.,.52),.19,mt((1.,.85,.85),emit=3.))
@icon
def sunstone():gem(T0,(.98,.26,.012),.36,.72,.36,-.72,10,emit=.30);[spark((x,-1.,z),s,mt((1.,.95,.70),emit=3.)) for x,z,s in((-.44,.54,.24),(.64,.18,.14),(.30,-.60,.11))]
@icon
def moonstone():
    m=NT('ms');P=m.obj();n=m.noise(1.6,5,.6);m.set(Base_Color=m.mix(m.ramp(n,.3,.7),(.40,.56,.80),(.88,.94,.99)),Roughness=.06,Coat_Weight=1.,Emission_Color=(.45,.70,1.),Emission_Strength=.55);ball((0,0,-.02),.62,m.m,(.86,.62,1.12),64);g=metal_((.80,.84,.90),.2,.2);a=lin(0,2*pi,60)[:-1];tube('st',np.array([(.56*cos(t),-.10,-.02+.72*sin(t)) for t in a]),.045,g,True);[spark((x,-1.,z),s,mt((.85,.95,1.),emit=3.5)) for x,z,s in((-.50,.62,.26),(.62,-.30,.15),(.44,.66,.10))]
# ---- weapons you have to win
@icon
def hook():
    T=turn(38);helve(T,-1.02,.30,.062,wood_(),g=hide());m=dull();q=lin(0,1,30);P=np.stack([.36-.36*np.cos(q*4.1),0*q,.44+.42*np.sin(q*4.1)],1);limb('hk',T(P),.072*(1-q*.90)+.008,steel(),20);limb('so',T(np.array([(0,0,.16),(0,0,.46)])),[.10,.075],m,20);limb('pt',T(np.array([(0,0,.44),(-.02,0,.74),(-.03,0,.99)])),[.065,.045,.006],steel(),16);ring(T,(0,0,.20),.098,.026,brass(),'z')
@icon
def claws():
    m=mt((.45,.060,.020),(.86,.24,.085),4.,.26,coat=.8);b=mt((.86,.78,.62));h=hide()
    for d,x,z,y in((-22,-.36,.06,0),(24,.38,-.08,-.25)):T=turn(d,.74,x,z,y);nipper(T,m,b);limb('cf',T(np.array([(-.18,0,-1.12),(-.19,0,-.72)])),[.25,.20],h,24);[ring(T,(-.185,0,zz),.245-.06*k,.028,brass(),'z') for k,zz in enumerate((-1.04,-.82))]
@icon
def fan():
    T=turn(0,1.02,0,-.12);n=9;r=rng(1)
    for i in range(n):
        a=(-62+i*124/(n-1))*pi/180;t=mt((.50,.34,.11),(.93,.76,.36),6.,.45,sheen=.5) if i%2 else mt((.34,.19,.06),(.74,.50,.18),6.,.45,sheen=.5);Q=lambda u,w:((.05+1.34*u)*sin(a)+w*.155*(u**.7)*cos(a),-.04*i/n-.03*(1-w*w)+.0,-.72+(.05+1.34*u)*cos(a)-w*.155*(u**.7)*sin(a));grid('bl',T(np.array([[Q(u*(1-.05*w*w),w) for w in lin(-1,1,9)] for u in lin(.10,1,14)])),t,True,0,.012);rodd(T,(0,-.06,-.72),Q(.94,0),.016,steel());c=V(*Q(.72,0));ball(T(c-V(0,.02,0)),.062,mt((.05,.02,.01)),(1,.3,1));ball(T(c-V(0,.035,0)),.030,mt((.95,.85,.45),emit=1.5),(1,.4,1));limb('tp',T(np.array([Q(.93,0),Q(1.09,0)])),[.030,.003],steel(),10)
    ball(T(V(0,-.10,-.72)),.09,brass());rope(T(np.array([(0,-.1,-.76),(.06,-.1,-.90),(-.03,-.1,-1.02)])),.022)
@icon
def lash():
    T=turn(34);helve(T,-1.02,-.28,.075,wood_((.05,.02,.012),(.18,.07,.03)),g=cloth_((.10,.012,.02),(.30,.04,.05)));turned(T,[(.07,-.32),(.11,-.27),(.11,-.20),(.07,-.15)],brass());d=mt((.060,.012,.030),(.22,.035,.070),6.,.16,coat=1.);q=lin(0,1,90);a=q*2*pi*1.55;R=.16+.50*q;P=np.stack([-.02+R*np.sin(a)*(q>.0)*np.minimum(1,q*6),-.05-.20*q,-.18+.50*np.minimum(1,q*4)+R*(1-np.cos(a))*.62-.20*q],1);limb('ls',T(smooth(P,90)),.085*(1-q)**.55+.016,d,18);[ball(T(P[i]-V(0,.03,0)),.022,mt((.75,.20,.20),rough=.1)) for i in range(14,86,9)]
@icon
def sabre():
    T=turn(42,1.02,-.03,-.06);R=[]
    for t in lin(0,1,26):c=.20*t*t-.02;w=.082*(1-t**5)*(1+.1*t);R.append((-.06+1.10*t,c-w*.55,c,c+w*.6,1.))
    blade(T,[(z,-b_,-c,-a,w) for z,a,c,b_,w in R],steel(.14),.05);g=metal_((.95,.64,.20),.18,.2);rodd(T,(0,0,-.50),(0,0,-.08),.052,mt((.03,.05,.14),(.08,.13,.30)));wrap(T,-.48,-.12,.055,g,6,.012);q=lin(0,1,22);tube('gd',T(np.stack([.06+.27*np.sin(q*pi)**.8,0*q,-.56+.50*q],1)),.030,g);slab(T,[(-.20,-.11),(.20,-.11),(.24,-.06),(.20,-.01),(-.20,-.01),(-.24,-.06)],.14,g,.03);ball(T(V(0,0,-.56)),.085,g);rope(T(np.array([(.02,-.05,-.58),(.16,-.1,-.70),(.20,-.1,-.86)])),.024,mt((.45,.02,.02),(.75,.08,.06)))
@icon
def clapper():
    T=turn(36);helve(T,-1.04,.36,.070,wood_((.05,.020,.012),(.24,.10,.05)),g=hide());b=metal_((.72,.44,.16),.24,.5);turned(T,[(.001,.22),(.12,.24),(.20,.34),(.34,.48),(.43,.66),(.42,.82),(.30,.96),(.12,1.02),(.001,1.03)],b);ring(T,(0,0,.60),.415,.035,metal_((.40,.62,.50),.5,.5),'z');[tube('wv',np.array([(x+R*cos(t),-.3,z+R*sin(t)) for t in lin(*rn,16)]),.018,mt((.98,.86,.45),emit=1.6)) for x,z,R,rn in((.42,.56,.52,(2.2,3.0)),(.42,.56,.64,(2.25,2.95)),(.42,.56,.52,(-.9,-.1)),(.42,.56,.64,(-.85,-.15)))]
@icon
def catline():
    w=wood_();T=turn(30);helve(T,-1.02,-.30,.078,w,g=cloth_((.02,.05,.13),(.05,.12,.28)));turned(T,[(.07,-.34),(.13,-.28),(.13,-.18),(.07,-.12)],dull());r=rng(8)
    for k in range(6):
        a=(-50+k*21)*pi/180;q=lin(0,1,8);P=np.stack([np.sin(a)*q*(1.0)+.06*np.sin(q*9+k),-.05*k+0*q,-.16+np.cos(a*.8)*q*.95-.10*q*q],1);rope(T(P),.030,mt((.06,.055,.05),(.28,.26,.22),30.,.8) if k%2 else None,3,5.);e=V(*P[-1]);d=V(*P[-1])-V(*P[-2]);d/=np.linalg.norm(d);t=lin(0,1,14);n=V(d[2],0,-d[0]);limb('hk',T(np.array([e+d*.16*sin(u*3.6)+n*.11*(1-cos(u*3.6))*.9 for u in t])),.030*(1-t*.8)+.004,steel(),10)
