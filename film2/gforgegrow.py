# trees, rocks and plants: each one composed by hand, with a few sets of colours
from gsunprops import *
def leaves_as(a,b,f):
    """one of gtrees' trees, in other leaves"""
    def go(s,sd):
        o=GT.leafm;GT.leafm=lambda *x,**k:o(a,b);f(s,sd);GT.leafm=o
    return go
def crown(C,s,r,a,b,dk,size=.19,hang=.75,w=.42,flat=.9,n=560):
    L=K.Lot(1)
    for c,q in C:c=tuple(V(*c)*s);orb(c,q*.88*s,mt(dk,rough=.8),(1,1,flat));ball(L,c,q*s,int(n*(q/.5)**2),size*s,r,flat,hang,w,-.55)
    L.done('lf',leafm(a,b).m,0,True)
BK=((.16,.075,.032),(.42,.23,.115))
def apple(s,sd,fr=((.72,.03,.03),(.98,.16,.10)),lf=((.06,.27,.02),(.24,.56,.05))):
    r=np.random.default_rng(sd);GT.trunk([(0,0,-.05),(.05,.02,.35*s),(-.03,0,.85*s)],.16*s,.11*s);GT.roots(s,.15*s,mt(*BK,6.,.4,coat=.35));C=[((0,.02,1.42),.58)]+[((cos(a)*.48,sin(a)*.44,1.18+.10*(i%2)),.40) for i,a in enumerate(lin(.4,.4+2*pi,6)[:-1])];crown(C,s,r,*lf,(.02,.09,.01),.19);m=mt(*fr,5.,.12,coat=1.);g=mt((.20,.40,.05),rough=.4)
    for i in range(24):a=-pi/2+r.normal(0,1.2);z=r.uniform(.92,1.66);w=(1.0 if z<1.35 else .80)*(1-.3*abs(z-1.25));p=V(cos(a)*w,sin(a)*w*.92,z)*s;orb(tuple(p),.072*s,m,(1,1,.94),16);rl('st',np.array([p+V(0,0,.06*s),p+V(.01,0,.10*s)]),[.010*s]*2,g,6)
    return 1.
def blossom(s,sd,c=((.96,.56,.70),(1.,.84,.90))):
    r=np.random.default_rng(sd);B=mt((.10,.045,.045),(.30,.15,.14),6.,.35,coat=.5,st=(5,5,.7),bump=.03);GT.trunk([(0,0,-.05),(.10*s,0,.45*s),(-.02*s,0,1.0*s)],.15*s,.10*s,(.10,.045,.045),(.30,.15,.14));GT.roots(s,.14*s,B);[rl('br',smooth([(0,0,.85*s),(x*.5*s,y*.5*s,1.15*s),(x*s,y*s,1.45*s)],9),lin(.07*s,.035*s,9),B,10) for x,y in((.55,-.1),(-.55,.0),(.05,-.45),(.0,.4))];crown([((0,0,1.72),.50),((.58,-.08,1.46),.38),((-.58,.04,1.50),.38),((.06,-.46,1.38),.34),((.0,.42,1.48),.36)],s,r,*c,(.62,.28,.38),.13,.5,.60,.88,760);m=mt(tuple(x*.95 for x in c[1]),c[1],5.,.4)
    for i in range(16):a=i*2.4;q=s*(.35+.55*r.random());orb((q*cos(a),q*sin(a)*.9,.012),.040*s,m,(1.3,.9,.2),8)
    return 1.
def palm(s,sd,c=((.05,.32,.05),(.24,.60,.10))):
    r=np.random.default_rng(sd);T_=smooth([(0,0,-.05),(.16*s,0,.7*s),(.20*s,0,1.5*s),(.08*s,0,2.25*s)],44);rl('tk',T_,lin(.16*s,.095*s,44)*(1+.10*(np.arange(44)%4==0)),mt((.34,.19,.09),(.64,.42,.22),8.,.4,coat=.35),18);t=T_[-1];L=K.Lot(1);st=mt((.40,.50,.08),(.64,.70,.18),rough=.35,coat=.5)
    for i in range(13):
        a=i*2.39996;up=.95-.10*i;d=V(cos(a),sin(a),0);e=V(-sin(a),cos(a),0);l=s*(1.20-.02*i);P=np.array([t+d*l*u*cos(up*(1-u*.4))+V(0,0,l*(sin(up)*u-.95*u*u*(.55+.04*i))) for u in lin(0,1,22)]);rl('rb',P,lin(.030*s,.008*s,22),st,6)
        for j in range(2,22):
            u=j/21;q=.34*s*sin(min(1,u*.9+.12)*pi)**.6*(1-.35*u);D=nz(P[j]-P[j-1])
            for k in(-1,1):dr=nz(e*k+D*.65-V(0,0,.55));L.grid(np.array([[P[j]+dr*q*v+D*w*.034*s*(1-v)**.5+V(0,0,-.10*q*v*v) for w in(-1,0,1)] for v in lin(0,1,4)]))
    L.done('pf',leafm(*c).m,0,True);n=mt((.26,.12,.05),(.52,.28,.12),7.,.3,coat=.7);[orb(tuple(t+V(.13*cos(a),.13*sin(a)-.02,-.10)*s),.100*s,n,(1,1,1.08),16) for a in(-2.2,-1.,.3,1.9)];return 1.
TREES=[(lambda s,sd,c:leaves_as(*c,GT.oak)(s,sd),(((.045,.23,.014),(.17,.47,.028)),((.66,.16,.02),(1.,.46,.08)),((.10,.32,.03),(.42,.66,.07)))),
 (lambda s,sd,c:leaves_as(*c,GT.pine)(s,sd),(((.018,.160,.050),(.070,.370,.105)),((.03,.22,.20),(.14,.48,.42)),((.10,.24,.03),(.28,.50,.08)))),
 (lambda s,sd,c:leaves_as(*c,GT.birch)(s,sd),(((.24,.40,.020),(.62,.70,.050)),((.90,.50,.04),(1.,.78,.16)),((.10,.38,.06),(.36,.66,.14)))),
 (lambda s,sd,c:apple(s,sd,*c),((((.72,.03,.03),(.98,.16,.10)),((.06,.27,.02),(.24,.56,.05))),(((.92,.46,.02),(1.,.68,.10)),((.04,.25,.05),(.16,.50,.10))),(((.62,.70,.06),(.86,.90,.22)),((.05,.24,.03),(.20,.50,.06))))),
 (lambda s,sd,c:blossom(s,sd,c),(((.96,.56,.70),(1.,.84,.90)),((.94,.90,.84),(1.,1.,.97)),((.70,.50,.94),(.90,.78,1.)))),
 (lambda s,sd,c:palm(s,sd,c),(((.05,.32,.05),(.24,.60,.10)),((.16,.38,.04),(.46,.66,.10)),((.03,.30,.18),(.16,.56,.34)))),
 (lambda s,sd,c:leaves_as(*c,GT.willow)(s*.9,sd),(((.20,.38,.030),(.50,.66,.070)),((.08,.34,.10),(.30,.60,.22)),((.72,.50,.05),(.98,.78,.18)))),
 (lambda s,sd,c:leaves_as(*c,GT.ironwood)(s*.85,sd),(((.46,.13,.030),(.88,.36,.085)),((.46,.05,.10),(.86,.16,.22)),((.08,.28,.30),(.26,.56,.54)))),
 (lambda s,sd,c:(tamarisk(s,sd),1)[1],(0,)),(lambda s,sd,c:GT.thorn(s,sd),(0,)),(lambda s,sd,c:GT.yew_(s,sd),(0,)),
 (lambda s,sd,c:leaves_as(*c,lambda a,b:GT.bush_(a*1.35,b))(s,sd),(((.05,.25,.016),(.18,.48,.030)),((.03,.20,.10),(.14,.42,.22)),((.30,.30,.03),(.58,.56,.08))))]
RC=(((.31,.27,.33),(.66,.58,.60)),((.52,.28,.15),(.92,.60,.36)),((.62,.60,.60),(.98,.94,.88)),((.14,.15,.22),(.36,.38,.50)))
def r_pile(c,m):rk((0,.14,0),(1.15,1.0,1.10),18,m,c);rk((.62,-.22,0),.60,25,m-.1,c,.4);rk((-.60,-.18,0),(.58,.50,.70),7,m-.1,c,1.1);rk((.14,-.52,0),.34,18,0.,c,2.)
def r_spires(c,m):
    for x,y,w,h,sd,a in((0,.15,.80,2.5,18,.3),(.56,.0,.62,1.75,25,1.2),(-.52,-.02,.60,1.45,7,.2),(.20,-.44,.44,.85,18,2.),(-.28,-.46,.36,.55,25,.9)):rk((x,y,0),(w,w*.92,h),sd,m-.05,c,a)
def r_arch(c,m):
    for s,sd in((-1,18),(1,25)):rk((s*.86,0,0),(.80,.85,1.9),sd,m-.2,c,.5*s);rk((s*.62,-.02,.80),(.66,.72,1.0),sd+7 if s<0 else 18,m-.2,c,.9)
    o=rk((0,0,1.15),(1.75,.85,.86),18,m+.05,c);rk((1.35,-.35,0),.42,7,0.,c)
def r_stack(c,m):
    for x,y,z,w,h,sd,a in((0,0,0,1.30,1.1,25,.2),(.06,.02,.42,1.02,.95,18,1.3),(-.05,.0,.78,.78,.85,7,.4),(.04,-.02,1.10,.55,.75,18,2.2)):rk((x,y,z),(w,w*.92,h),sd,m if z>1 else m-.25,c,a)
def r_ledge(c,m):rk((-.35,.25,0),(1.5,.95,1.75),25,m,c,.15);rk((.55,.05,0),(1.1,.9,1.05),18,m,c,.8);rk((.15,-.48,0),(.95,.6,.55),7,m,c,.1);tuft(V(.75,-.42,0),.22,3);tuft(V(-.62,-.40,0),.24,5)
def r_lone(c,m):rk((0,0,0),(.78,.60,2.35),18,m-.1,c,.25);rk((.40,-.22,0),.30,25,m-.2,c);tuft(V(-.36,-.24,0),.24,4);tuft(V(.10,-.36,0),.18,8)
ROCKS=(r_pile,r_spires,r_arch,r_stack,r_ledge,r_lone)
ST_=lambda:mt((.10,.36,.05),(.26,.56,.10),6.,.3,coat=.6)
def blade_(L,b,a,l,w,lean=.5):d=V(cos(a),sin(a),0);e=V(-sin(a),cos(a),0);L.grid(np.array([[V(*b)+d*l*lean*u**1.7+e*v*w*sin(min(1,u*.9+.12)*2.95)+V(0,0,l*(1.05*u-.40*u**2.6))+V(0,0,.02*(1-abs(v))) for v in(-1,0,1)] for u in lin(0,1,8)]))
def daisies(c):
    L=K.Lot(1);s=ST_();m=mt(tuple(x*.9 for x in c),c,5.,.25,coat=.7);y=mt((1.,.62,.05),(1.,.80,.20),9.,.3,coat=.5);[blade_(L,(.10*cos(i*2.4),.08*sin(i*2.4),0),i*2.4,.34,.045,.8) for i in range(18)]
    for i in range(9):a=i*2.4;q=.30*math.sqrt(i/9);h=.34+.26*((i*5)%7)/7;t=V(q*1.3*cos(a),q*1.1*sin(a)-.03,h);rl('s',smooth([(q*.5*cos(a),q*.5*sin(a),0),(q*.9*cos(a),q*.8*sin(a),h*.6),t],6),[.014]*6,s,6);daisy(t,.125,m,y,V(.25*cos(a),.3*sin(a)-.55,.8),8)
    L.done('l',leafm((.06,.28,.03),(.26,.56,.07)).m,0,True)
def tulips(c):
    L=K.Lot(1);s=ST_();m=mt(tuple(x*.72 for x in c),c,4.,.16,coat=1.)
    for i in range(8):
        a=i*2.4;q=.30*math.sqrt((i+.3)/8);b=V(q*cos(a),q*.8*sin(a),0);h=.52+.16*((i*3)%5)/5;t=b+V(.05*cos(a),-.03,h);rl('s',np.array([b,t]),[.018]*2,s,8);[blade_(L,b,a+k*2.6,.42,.050,.45) for k in(0,1)]
        for k in range(6):
            p=k*pi/3;d=V(cos(p),sin(p),0);e=V(-sin(p),cos(p),0);rr=.085 if k%2 else .070;grid('tp',np.array([[t+d*rr*(sin(.35+u*2.15))+e*v*.075*sin(min(1,u*.92+.10)*2.9)**.7+V(0,0,.24*u)-d*.022*v*v for v in lin(-1,1,7)] for u in lin(0,1,8)]),m,False,1,.014)
    L.done('l',leafm((.05,.30,.12),(.22,.56,.26)).m,0,True)
def poppies(c):
    L=K.Lot(1);s=ST_();m=mt(tuple(x*.80 for x in c),c,4.,.26,coat=.8);k_=mt((.03,.02,.05),(.10,.07,.12),8.,.3,coat=.6);[blade_(L,(.08*cos(i*2.4),.07*sin(i*2.4),0),i*2.4,.36,.05,.7) for i in range(16)]
    for i in range(8):
        a=i*2.4;q=.30*math.sqrt((i+.2)/8);h=.44+.24*((i*3)%5)/5;t=V(q*1.35*cos(a),q*1.1*sin(a)-.03,h);rl('s',smooth([(q*.4*cos(a),q*.4*sin(a),0),(q*cos(a),q*.8*sin(a),h*.6),t],6),[.013]*6,s,6);n=nz(V(.22*cos(a),.25*sin(a)-.50,.9));e=nz(np.cross(n,V(1,0,.1)));f=np.cross(n,e)
        for j in range(5):p=j*2*pi/5;d=e*cos(p)+f*sin(p);g=-e*sin(p)+f*cos(p);grid('pp',np.array([[t+d*.155*u+g*v*.105*sin(min(1,u*.85+.1)*2.6)+n*(.085*u**1.6+.012*sin(v*7)*u+.004*j) for v in lin(-1,1,7)] for u in lin(0,1,7)]),m,False,1,.010)
        orb(tuple(t+n*.030),.036,mt((.24,.40,.10),rough=.4),seg=12);[orb(tuple(t+n*.040+(e*cos(p)+f*sin(p))*.050),.011,k_,seg=6) for p in lin(0,2*pi,9)[:-1]]
    L.done('l',leafm((.06,.28,.03),(.26,.56,.07)).m,0,True)
def fern(c):
    L=K.Lot(1);s=mt((.24,.36,.06),(.44,.56,.14),rough=.4,coat=.4)
    for i in range(11):
        a=i*2.39996;d=V(cos(a),sin(a),0);e=V(-sin(a),cos(a),0);l=.80-.02*i;P=np.array([d*l*(.10+.85*u**1.1)+V(0,0,l*(1.25*u-.85*u**2.3)) for u in lin(0,1,18)]);rl('r',P,lin(.018,.005,18),s,6)
        for j in range(2,18):
            u=j/17;q=.24*l*(1-u)**.75*min(1,u*5);D=nz(P[j]-P[j-1])
            for k in(-1,1):dr=nz(e*k+D*.45);L.grid(np.array([[P[j]+dr*q*v+D*w*.034*sin(min(1,v*.85+.15)*2.95)-V(0,0,.25*q*v*v)+V(0,0,.01*(1-abs(w))) for w in(-1,0,1)] for v in lin(0,1,5)]))
    L.done('fn',leafm(c[0],c[1]).m,0,True)
def bulrush(c):
    L=K.Lot(1);s=ST_();m=mt(c[0],c[1],12.,.5,coat=.3);[blade_(L,(.16*cos(i*2.4)*(i/20),.12*sin(i*2.4)*(i/20),0),i*2.4,.85+.25*((i*3)%5)/5,.034,.28) for i in range(22)]
    for i in range(7):a=i*2.4;q=.20*math.sqrt(i/7);h=.95+.28*((i*3)%5)/5;b=V(q*cos(a),q*.8*sin(a),0);t=b*V(1.4,1.4,1)+V(0,0,h);rl('s',np.array([b,t]),[.014,.010],s,6);d=nz(t-b);rl('h',np.array([t-d*.26,t-d*.06]),[.046,.044],m,14);rl('t',np.array([t-d*.05,t+d*.05]),[.010,.003],s,6)
    L.done('l',leafm((.12,.34,.05),(.36,.60,.12)).m,0,True)
def toadstools(c):
    w=mt((.86,.80,.68),(1.,.96,.88),5.,.3,coat=.6);m=mt(tuple(x*.75 for x in c),c,4.,.12,coat=1.);sp=mt((.96,.94,.88),(1.,1.,.97),5.,.3,coat=.6);gl=mt((.90,.80,.66),(1.,.94,.84),rough=.5);r=np.random.default_rng(4)
    for x,y,h,R,t in((0,.06,.58,.30,.06),(.36,-.10,.36,.21,.18),(-.33,-.06,.30,.19,-.2),(.10,-.28,.20,.13,.1),(-.14,-.30,.13,.09,-.1)):
        T_=V(x,y,0);rl('st',smooth([T_,T_+V(t*.10,0,h*.5),T_+V(t*.3,0,h)],8),np.interp(lin(0,1,8),[0,.25,1],[R*.42,R*.27,R*.24]),w,16);c0=T_+V(t*.3,0,h-.01);M=rot((0,1,0),t);A=lin(0,2*pi,41)[:-1];grid('cp',np.array([[c0+M@V(q*R*cos(a),q*R*sin(a),z*R) for a in A] for q,z in((.01,-.02),(.60,-.06),(.96,-.06),(1.02,.02),(.96,.22),(.74,.46),(.40,.62),(.01,.68))]),m,True,1);grid('gi',np.array([[c0+M@V(q*R*cos(a),q*R*sin(a),z*R-.012) for a in A] for q,z in((.20,-.03),(.90,-.065))]),gl,True,1);tube('ri',np.array([T_+V(t*.2+R*.30*cos(a),R*.30*sin(a),h*.66) for a in A]),R*.055,w,True)
        for i in range(9):a=i*2.4+.4;e=.42+.95*((i*4)%9)/9;u=V(cos(a)*cos(e)*.99,sin(a)*cos(e)*.99,.05+.64*sin(e));orb(tuple(c0+M@(u*R)),R*(.085+.05*((i*5)%3)/3),sp,(1,1,.55),12)
    tuft(V(.24,.12,0),.20,3);tuft(V(-.42,-.20,0),.16,6)
def foxglove(c):
    L=K.Lot(1);s=ST_();m=mt(tuple(x*.75 for x in c),c,5.,.2,coat=.9);i_=mt(tuple(min(1,x*.4+.6) for x in c),rough=.3);[blade_(L,(0,0,0),i*2.4,.38,.085,.85) for i in range(12)]
    for x,y,h in((0,.03,1.15),(.24,-.08,.88),(-.22,-.05,.96)):
        b=V(x*.4,y,0);t=V(x,y,h);rl('s',np.array([b,t]),[.022,.008],s,8);n=14
        for j in range(n):
            u=.34+.62*j/n;p=b+(t-b)*u;a=-pi/2+((j*2.4)%5.-2.5)*.55;k=1-.62*(j/n);d=nz(V(cos(a),sin(a),-.55));rl('bl',np.array([p,p+d*.05*k,p+d*.13*k,p+d*.16*k]),[.016*k,.038*k,.048*k,.062*k],m,12);orb(tuple(p+d*.168*k),.040*k,i_,(1,1,.8),10)
    L.done('l',leafm((.08,.30,.08),(.30,.56,.16)).m,0,True)
PLANTS=[(daisies,((1.,.99,.96),(1.,.60,.74),(.62,.66,1.))),(tulips,((.96,.10,.12),(1.,.74,.10),(.74,.30,.86))),(poppies,((.98,.14,.06),(1.,.56,.14),(.96,.44,.66))),(fern,(((.04,.28,.04),(.20,.56,.10)),((.02,.26,.18),(.14,.52,.36)),((.48,.30,.04),(.82,.58,.12)))),(bulrush,(((.26,.11,.04),(.52,.27,.12)),)),(toadstools,((.94,.10,.06),(.30,.50,.94),(1.,.62,.10))),(foxglove,((.86,.28,.62),(.98,.92,.84),(.54,.36,.90))),
 (lambda c:thrift(1.15,3),(0,)),(lambda c:seaholly(1.,3),(0,)),(lambda c:gorse(.9,3),(0,)),(lambda c:wheat(1.,3),(0,)),(lambda c:samphire(1.1,3),(0,))]
T={}
for i,(f,c) in enumerate(TREES):T[f'tree{i}']=lambda f=f,c=c:f(1.,3+2*i,c[0]) and None
for i,f in enumerate(ROCKS):T[f'rocks{i}']=lambda f=f,i=i:f(RC[i%4],.28)
for i,(f,c) in enumerate(PLANTS):T[f'plant{i}']=lambda f=f,c=c:f(c[0]) and None
if __name__=='__main__':main(T)
