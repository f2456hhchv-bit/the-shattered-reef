# the buildings of Sunnyside. fronts face -y.   python3 gsunhomes.py look OUT.png name ...  |  one OUT name ...
import sys,os,time;from gsunkit import *
B={}
def bld(f):B[f.__name__]=f;return f
RED=((.74,.08,.06),(.95,.20,.14));CRM=((.92,.88,.78),(1.,.98,.92));BLU=((.05,.26,.64),(.16,.48,.88))
def walls(hx,hy,z1,m,z0=.10,at=None):(at or At((0,0,0))).box((0,0,(z0+z1)/2),(hx,hy,(z1-z0)/2),m,b=.07)
def bow(at,r,z0,z1,wm,roof,n=5,fm=None,panes=True,sill=.55):
    """a window that leans out to look at the sea"""
    fm=fm or WHITE();A=lin(pi+.12,2*pi-.12,n+1);P=[(r*cos(a),r*.80*sin(a)) for a in A]
    for z,h,e in((z0,sill,.0),(z1-.16,.16,.0)):grid('bw',np.array([[at(x*1.,y,z+h*q) for x,y in P] for q in(0,1)]),wm,False,0,.05)
    for (x0,y0),(x1,y1) in zip(P[:-1],P[1:]):
        c=V((x0+x1)/2,(y0+y1)/2,0);w=math.hypot(x1-x0,y1-y0)/2;a=math.atan2(y1-y0,x1-x0);q=at.go(c[0],c[1],(z0+sill+z1-.16)/2,a=a);window(q,w*.86,(z1-.16-z0-sill)/2-.04,fm,None,None,bars=(0,1),sill=False,curt=False)
    for x,y in P:rl('mu',np.array([at(x,y,z0),at(x,y,z1)]),[.045]*2,fm,10)
    for z in(z0+sill,z1,z0+.04):tube('bb',np.array([at(x*1.04,y*1.04-.01,z) for x,y in P]),.052,fm)
    if roof:
        c=at(0,0,z1+.03);L=K.Lot(6)
        for i in range(2):
            t=i/3;q=(r+.14)*(1-t*.80);k=max(4,round(pi*q/.24))
            for j in range(k):a=pi+(j+.5)/k*pi;d=at.R@V(cos(a),sin(a)*.84,0);ex=at.R@V(-sin(a),cos(a),0);ey=nz(-nz(d)*.34+V(0,0,.26));R_=np.stack([ex,ey,np.cross(ex,ey)],1);tongue(L,c+d*q+V(0,0,.065+.125*i),R_@rot((1,0,0),-.22),pi*q/k*.52*1.9,.22)
        L.done('br',roof,.012);grid('bu',np.array([[at((r+.10)*q*cos(a),(r+.10)*.84*q*sin(a),z1+.02+(1-q)*.36) for a in lin(pi,2*pi,16)] for q in(1,.5,.02)]),roof,False,0,.01)
@bld
def welcome():
    """The Welcome. Miss Fairweather's: the register on the left, buns on the right"""
    W=STUC((.56,.82,.98));w=WHITE();tm=TILE(*CORAL);hx,hy=1.75,1.20;walls(hx,hy,3.15,W);plinth(hx,hy);corner(hx,hy,.28,3.15,w);band(hx,hy,1.66,w);band(hx,hy,3.12,w,.07);F=At((0,-hy,0));S=At((hx,0,0),pi/2);S2=At((-hx,0,0),-pi/2);Bk=At((0,hy,0),pi)
    door(F.go(0,-.02,.10),.36,1.34,((.62,.06,.05),(.90,.17,.12)),w)
    for s in(-1,1):bow(F.go(s*1.08,.02,0),.50,.12,1.58,w,tm)
    pk=[(1.,.32,.46),(1.,.84,.20),(.99,.96,.96)]
    for x in(-1.08,1.08):window(F.go(x,-.0,2.38),.25,.34,w,BLU,pk)
    window(F.go(0,0,2.42),.24,.30,w,None,None,arch=True);board(F.go(0,-.06,1.84),'WELCOME',.56,.14)
    for A in(S,S2):window(A.go(-.48,0,.98),.25,.34,w,BLU);window(A.go(.48,0,.98),.25,.34,w,BLU);window(A.go(0,0,2.38),.27,.34,w,BLU,pk)
    [window(Bk.go(x,0,z),.24,.34,w,BLU) for x in(-.95,.95) for z in(.98,2.38)];zr=hip(At((0,0,0)),hx,hy,3.22,1.15,tm,bm=w);chimney((1.15,.45,3.45),.95);chimney((-1.15,.45,3.45),.95);p=At((0,0,0));rl('fp',np.array([(0,0,zr),(0,0,zr+1.0)]),[.035,.028],w,12);orb((0,0,zr+1.04),.06,GOLD())
    grid('fl',np.array([[(.04+.62*u,-.02-.05*sin(u*7),zr+.95-.36*v-.05*u+.03*sin(u*6)) for v in lin(0,1,8)] for u in lin(0,1,16)]),mt((1.,.72,.10),(1.,.86,.28),8.,.4,coat=.3),False,1,.016);o=orb((.34,-.075,zr+.76),.095,mt((.98,.98,.96),rough=.3),(1,.3,1))
    bunting((-1.72,-hy-.10,3.05),(0,-hy-.16,2.95),[(.95,.20,.14),(1.,.84,.24),(.16,.48,.88),(.98,.97,.94)],8,.16,.085);bunting((0,-hy-.16,2.95),(1.72,-hy-.10,3.05),[(.95,.20,.14),(1.,.84,.24),(.16,.48,.88),(.98,.97,.94)],8,.16,.085)
@bld
def sallows():
    """Mrs Sallow's: a shop with a striped awning, and a black smokehouse built on the side"""
    W=STUC((.99,.84,.52));w=WHITE();tm=TILE(*PLUM);hx,hy=1.35,1.15;O=At((-.45,0,0));walls(hx,hy,2.95,W,at=O);plinth(hx,hy,at=O);corner(hx,hy,.28,2.95,w,at=O);band(hx,hy,1.72,w,at=O);F=At((-.45,-hy,0))
    door(F.go(.82,-.02,.10),.33,1.30,((.30,.07,.28),(.52,.18,.46)),w,arch=False);window(F.go(-.38,0,.98),.68,.40,w,None,None,bars=(3,0),curt=False);at=F.go(-.38,-.20,.50);at.box((0,0,0),(.78,.20,.035),WOOD(),b=.02)
    for i in range(5):fishy(at.go(-.56+.28*i,-.02,.075),.14,((.20,.44,.62),(.58,.80,.90)) if i%2 else ((.66,.30,.06),(.98,.64,.18)))
    awning(F.go(-.05,0,0),1.38,.78,1.80,((.74,.08,.06),(.95,.20,.14)),CRM,.32,9);board(F.go(0,-.05,1.98),'SALLOW',.72,.15,((.20,.04,.18),(.36,.10,.32)));[window(F.go(x,0,2.50),.24,.26,w,PLUM) for x in(-.72,.72)]
    Q=At((-.45-hx,0,0),-pi/2);window(Q.go(0,0,.98),.27,.36,w,PLUM,[(1.,.84,.2),(.95,.3,.5)]);window(Q.go(0,0,2.42),.25,.30,w,PLUM);BK=At((-.45,hy,0),pi);[window(BK.go(x,0,z),.25,.33,w,PLUM) for x in(-.6,.6) for z in(.98,2.42)];gable(O,hx,hy,2.95,1.05,tm,W,bm=w);chimney((-1.25,.35,3.35),.95)
    # the smokehouse: tarred boards, slatted top, and a good smell
    S=At((1.52,.10,0));T_=WOOD((.035,.030,.040),(.17,.13,.14),(5,5,.6));sx,sy=.60,.85;S.box((0,0,1.18),(sx,sy,1.10),T_,b=.04);L=K.Lot(3)
    for c,a,hw in(((0,-sy,0),0,sx),((sx,0,0),pi/2,sy),((0,sy,0),pi,sx)):
        q=S.go(*c,a=a);n=round(hw*2/.17);[q.lb(L,(-hw+(i+.5)*2*hw/n,-.03,1.18),(hw/n*.94,.030,1.08)) for i in range(n)]
    L.done('tb',T_,.014);plinth(sx,sy,.24,at=S);gable(S,sx,sy,2.28,.62,TILE((.16,.14,.18),(.34,.30,.36)),T_,ov=.16,bm=T_,side=False);door(S.go(0,-sy-.05,.10),.28,1.20,((.55,.24,.08),(.86,.48,.20)),T_,arch=False,lite=False);V_=S.go(0,0,2.90);V_.box((0,0,.12),(.22,.42,.22),T_,b=.03);L=K.Lot(4);[V_.lb(L,(s*.235,0,.02+.10*i),(.02,.38,.030),rot((0,1,0),s*.5)) for i in range(3) for s in(-1,1)];L.done('lv',WOOD((.55,.24,.08),(.86,.48,.20)),.008);gable(V_,.24,.46,.34,.18,TILE((.16,.14,.18),(.34,.30,.36)),T_,ov=.08,bm=T_,side=False,seed=4);puff((1.52,-.05,3.62),.9)
    L=At((1.52+sx+.10,0,0),pi/2);rl('ln',np.array([L(-.72,-.18,1.62),L(.72,-.18,1.62)]),[.022]*2,WOOD(),8);[rl('br',np.array([L(s*.66,0,1.62),L(s*.66,-.2,1.62)]),[.022]*2,WOOD(),8) for s in(-1,1)];[fishy(L.go(-.50+.25*i,-.18,1.36),.17,((.60,.26,.04),(.98,.60,.16)),hang=True) for i in range(5)]
def fishy(at,s,c,hang=False):
    """a small fat fish, lying down or hung by its tail"""
    m=mt(*c,7.,.12,coat=1.);f=(lambda x,y,z:at(z*s*.9,y*s-.0,-x*s)) if hang else (lambda x,y,z:at(x*s*.35+z*s*.0+y*s*.9*0,-x*s*.95,z*s*.55+y*0)) ;u=lin(0,1,12)
    if hang:rl('fh',np.array([at(0,0,s*(1-2*t)) for t in u]),s*(.06+.42*np.sin(np.clip(u*1.05,0,1)*pi)**.8),m,14,.55);grid('ft',np.array([[at(s*(.10+.5*q)*v,0,s*(1.0+.55*q-.12*(1-abs(v))*q)) for v in lin(-1,1,5)] for q in lin(0,1,4)]),m,False,1,.018);orb(tuple(at(-.10*s,-.22*s,-.68*s)),.09*s,mt((.01,.01,.01),rough=.1,coat=1.),seg=8)
    else:rl('fh',np.array([at(0,s*(1-2*t),0) for t in u]),s*(.06+.42*np.sin(np.clip(u*1.05,0,1)*pi)**.8),m,14,.62);grid('ft',np.array([[at(s*(.10+.5*q)*v,s*(1.0+.45*q),.01) for v in lin(-1,1,5)] for q in lin(0,1,4)]),m,False,1,.018);orb(tuple(at(.16*s,-.66*s,.20*s)),.10*s,mt((.01,.01,.01),rough=.1,coat=1.),seg=8)
@bld
def bandstand():
    w=WHITE();R=1.55;A=[(i+.5)*pi/4 for i in range(8)];s=STONE();Z=.44;pg=lambda r,z0,z1,m,b=.04:put(poly([(r*cos(a),r*sin(a)) for a in A],z0,z1,m,b),At((0,0,0)))
    pg(R+.14,0,.16,s);pg(R,.12,Z,BRICK());pg(R+.06,Z-.02,Z+.06,WOOD((.55,.27,.10),(.90,.58,.28)))
    F=At((0,-R*cos(pi/8),0));[F.box((0,-.16-.24*i,.36-.13*i-.06),(.46,.16,.07),s,b=.03) for i in range(3)]
    P=[V(R*.93*cos(a),R*.93*sin(a),0) for a in A];tm=TILE(*TEAL);cr=TILE((.88,.80,.62),(1.,.95,.80))
    for p in P:rl('po',np.array([p+V(0,0,Z),p+V(0,0,Z+.20),p+V(0,0,2.25)]),[.068,.046,.046],w,14);orb(tuple(p+V(0,0,Z+.14)),.085,GOLD(),(1,1,.6),16);orb(tuple(p+V(0,0,2.18)),.085,GOLD(),(1,1,.6),16)
    for i in range(8):
        a,b=P[i],P[(i+1)%8];m_=(a+b)/2;d=b-a;an=math.atan2(d[1],d[0]);q=At(m_+V(0,0,Z+.04),an);l=np.linalg.norm(d)/2
        if not(m_[1]<-1. and abs(m_[0])<.3):railing(q,l-.05,.44,w,6,.022)
        tube('ac',np.array([q(l*.94*cos(t),0,1.52+.24*sin(t)) for t in lin(0,pi,14)]),.024,w);rl('bm',np.array([a+V(0,0,2.24),b+V(0,0,2.24)]),[.055]*2,w,10);[orb(tuple(q(x,0,1.72)),.035,GOLD(),seg=10) for x in(0,)]
    u=lin(0,1,22);r_=lambda t:(R+.30)*(1-t)**.62*(1-.20*sin(t*pi))+.05;h_=lambda t:2.28+1.15*t+.10*sin(t*2*pi)      # eight gores, two colours
    for i in range(8):a0,a1=A[i],A[i]+pi/4;grid('go',np.array([[(lambda c:(c[0],c[1],h_(t)+.05*sin(v*pi)*(1-t)))(r_(t)*((1-v)*V(cos(a0),sin(a0))+v*V(cos(a1),sin(a1)))*(1+.02*sin(v*pi))) for v in lin(0,1,9)] for t in u]),tm if i%2 else cr,False,1,.05);rl('sm',np.array([(r_(t)*cos(a0),r_(t)*sin(a0),h_(t)+.02) for t in u]),lin(.050,.026,22),GOLD(),10)
    for i in range(8):a=(V(cos(A[i]),sin(A[i]),0)*(R+.33)+V(0,0,2.27));b=(V(cos(A[i]+pi/4),sin(A[i]+pi/4),0)*(R+.33)+V(0,0,2.27));d=b-a;n=5;m=w;[grid('sc',np.array([[a+d*((j+v)/n)-V(0,0,.17*q*(1-abs(2*v-1)**2.2)) for v in lin(0,1,9)] for q in lin(0,1,4)]),m,False,1,.03) for j in range(n)];rl('ed',np.array([a,b]),[.05]*2,m,10)
    mesh('ce',[(r_(0)*.97*cos(a),r_(0)*.97*sin(a),2.30) for a in A],[list(range(8))],cr,False);finial((0,0,3.42),None,1.5);g=GOLD();rl('hn',np.array([(.30,.10,Z+.06),(.30,.10,Z+.85)]),[.022]*2,IRON(),8);o=rbox((.30,.06,Z+.92),(.20,.02,.14),WOOD(),rot((1,0,0),-.5),.012);tuba(At((-.45,.25,Z+.06),.3))
def poly(p,z0,z1,m,b=.04):
    n=len(p);o=mesh('pg',[(x,y,z0) for x,y in p]+[(x,y,z1) for x,y in p],[list(range(n))[::-1],list(range(n,2*n))]+[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)],m,False);q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=3;q.limit_method='ANGLE';return o
def tuba(at):
    g=GOLD();P=smooth([at(.0,0,.10),at(.16,0,.16),at(.17,0,.46),at(.0,0,.58),at(-.13,0,.46),at(-.10,0,.20),at(.02,0,.24),at(.05,0,.60),at(.05,0,.78)],60);rl('tu',P,lin(.022,.075,60),g,16);grid('be',np.array([[at(.05+q*cos(a),q*sin(a),z) for a in lin(0,2*pi,29)[:-1]] for z,q in((.74,.078),(.84,.10),(.92,.17),(.95,.24),(.955,.235),(.90,.14),(.78,.05))]),g,True,1);rl('ft',np.array([at(0,0,0),at(0,0,.1)]),[.09,.03],g,14)
@bld
def pinkhouse():
    """a tall thin lodging house on the front, with a balcony"""
    W=STUC((1.,.60,.66));w=WHITE();tm=TILE(*SLATE);hx,hy=1.12,1.25;walls(hx,hy,3.75,W);plinth(hx,hy);corner(hx,hy,.28,3.75,w);[band(hx,hy,z,w) for z in(1.66,2.95)];F=At((0,-hy,0));door(F.go(-.48,-.02,.10),.33,1.34,TEALD,w);window(F.go(.48,0,.98),.29,.38,w,None,[(1.,.84,.2),(.98,.96,.94),(.96,.24,.22)])
    G=F.go(0,-.30,1.74);G.box((0,0,0),(1.02,.34,.055),w,b=.03);railing(G.go(0,-.30,.05),.98,.42,w,11,.022);[railing(G.go(s*.97,-.0,.05,a=pi/2),.29,.42,w,3,.022) for s in(-1,1)];[rl('bk',np.array([F(s*.82,-.02,1.36),F(s*.82,-.20,1.44),F(s*.82,-.50,1.68)]),[.05]*3,w,10) for s in(-1,1)]
    window(F.go(-.48,0,2.36),.24,.38,w,SEA_,None,arch=True);window(F.go(.48,0,2.36),.24,.38,w,SEA_,None,arch=True);awning(F.go(0,0,0),.98,.52,2.98,((.98,.52,.58),(1.,.66,.70)),CRM,.16,8,posts=False);window(F.go(0,0,3.48),.22,.24,w,None,None,arch=False)
    for a,c in((pi/2,(hx,0,0)),(-pi/2,(-hx,0,0))):[window(At(c,a).go(x,0,z),.23,.33,w,SEA_) for x in(-.58,.58) for z in(.98,2.34)]
    [window(At((0,hy,0),pi).go(x,0,z),.23,.33,w,SEA_) for x in(-.48,.48) for z in(.98,2.34)];gable(At((0,0,0)),hx,hy,3.75,1.15,tm,W,bm=w,side=False);o=F.go(0,-.02,4.30);orb(tuple(o(0,0,0)),.20,GL_(),(1,.25,1));tube('ro',np.array([o(.21*cos(a),-.03,.21*sin(a)) for a in lin(0,2*pi,30)[:-1]]),.050,w,True);chimney((.55,.70,3.95),1.05);finial((0,-hy-.26,4.98),None,1.1)
TEALD=((.02,.30,.30),(.08,.52,.50));SEA_=((.03,.34,.36),(.10,.56,.54))
@bld
def minthouse():
    """round tower on one corner, for the view"""
    W=STUC((.60,.93,.74));w=WHITE();tm=TILE(*CORAL);hx,hy=1.40,1.15;walls(hx,hy,2.95,W);plinth(hx,hy);corner(hx,hy,.28,2.95,w);band(hx,hy,1.66,w);F=At((0,-hy,0));door(F.go(.10,-.02,.10),.33,1.34,((.80,.42,.04),(1.,.66,.14)),w,canopy=tm);window(F.go(.92,0,.98),.25,.36,w,RED,[(1.,.5,.6),(.98,.96,.94)]);[window(F.go(x,0,2.32),.24,.32,w,RED) for x in(.10,.92)]
    for a,c in((pi/2,(hx,0,0)),(-pi/2,(-hx,0,0))):[window(At(c,a).go(x,0,z),.24,.33,w,RED) for x in((-.42,.42) if a>0 else (.5,)) for z in(.98,2.32)]
    [window(At((0,hy,0),pi).go(x,0,z),.24,.33,w,RED) for x in(-.7,.7) for z in(.98,2.32)];hip(At((0,0,0)),hx,hy,2.98,1.0,tm,bm=w);chimney((.85,.45,3.15),.95);c=(-hx+.12,-hy+.10);R=.66;cylm('tw',(c[0],c[1],.1),(c[0],c[1],3.75),R,W,48);[tube('tb',np.array([(c[0]+(R+.02)*cos(a),c[1]+(R+.02)*sin(a),z) for a in lin(0,2*pi,49)[:-1]]),.058,w,True) for z in(1.66,2.90,3.74)]
    L=K.Lot(7);[[L.box((c[0]+(R+.02)*cos(a),c[1]+(R+.02)*sin(a),.08+.155*i),(.085,.155,.070),K.rz(a),.03) for a in lin(0,2*pi,14)[:-1]+.24*(i%2)] for i in range(2)];L.done('tp',STONE(),.03)
    for z,h in((1.0,.36),(2.28,.36),(3.27,.13)):[window(At((c[0]+(R+.0)*cos(a),c[1]+(R+.0)*sin(a),z),a+pi/2),.20,h,w,None,None,curt=False,sill=z<3) for a in(-pi/2-.85,-pi/2,-pi/2+.75,-pi/2-1.7)]
    t=cone((c[0],c[1],3.76),R+.26,1.35,tm,.22);finial(tuple(t),None,1.2)
@bld
def pargeters():
    """the cleanest house in Bloom. it has had eleven thousand coats"""
    WET=mt((.95,.95,.96),(1.,1.,1.),2.,.07,coat=1.,bump=.004);w=WHITE();tm=TILE((.86,.86,.88),(1.,1.,.99));hx,hy=1.30,1.10;walls(hx,hy,2.0,WET);plinth(hx,hy,m=STONE((.82,.82,.82),(1.,1.,.98)));F=At((0,-hy,0));door(F.go(-.35,-.02,.10),.34,1.34,((.05,.05,.06),(.16,.15,.17)),w);window(F.go(.60,0,1.02),.29,.36,w,((.05,.05,.06),(.16,.15,.17)));Q=At((hx,0,0),pi/2);[window(Q.go(x,0,1.02),.25,.34,w,((.05,.05,.06),(.16,.15,.17))) for x in(-.45,.45)];window(At((-hx,0,0),-pi/2).go(0,0,1.02),.25,.34,w);window(At((0,hy,0),pi).go(0,0,1.02),.25,.34,w);gable(At((0,0,0)),hx,hy,2.0,1.15,tm,WET,bm=w);chimney((.80,.30,2.45),.95,pm((.84,.84,.85),(1.,1.,1.),.3,.6))
    r=np.random.default_rng(6)          # drips along the eaves, and where the wall meets the ground
    for i in range(20):x=-1.42+2.84*i/19;l=r.uniform(.05,.20);p=V(x,-hy-.215,1.765);rl('dr',np.array([p,p-V(0,0,l)]),[.026,.036],WET,10)
    for x,y,q in((-1.15,-1.38,.30),(1.05,-1.42,.36),(1.62,-.3,.30)):orb((x,y,.0),q,WET,(1.4,.9,.06),30)
    ld=WOOD();a,b=V(1.02,-hy-.62,0),V(1.02,-hy-.16,2.05);[rl('ld',np.array([a+V(s*.17,0,0),b+V(s*.17,0,0)]),[.034]*2,ld,10) for s in(-1,1)];[rl('rg',np.array([a+(b-a)*t-V(.17,0,0),a+(b-a)*t+V(.17,0,0)]),[.024]*2,ld,8) for t in lin(.10,.92,7)]
    [paintpot(At(p),c,k) for p,c,k in(((-1.28,-1.45,0),(.99,.99,.98),1.15),((-.98,-1.62,0),(.99,.99,.98),.95),((.55,-1.60,0),(.55,.80,.98),.95))]
def paintpot(at,c,s=1.,lid=False):
    z=lambda r,h:np.array([at(r*cos(a)*s,r*sin(a)*s,h*s) for a in lin(0,2*pi,33)[:-1]]);w=mt(tuple(x*.95 for x in c),c,4.,.05,coat=1.,bump=.002);g=mt((.44,.52,.62),(.74,.82,.90),5.,.18,coat=1.);grid('pp',np.stack([z(.002,.01),z(.150,.0),z(.150,.30),z(.165,.31),z(.165,.335),z(.145,.335),z(.140,.27)]),g,True,1);grid('pw',np.stack([z(.146,.285),z(.07,.292),z(.002,.295)]),w,True);tube('pl',np.array(z(.154,.16)),.012*s,w,True);[rl('pd',np.array([at(.160*cos(a)*s,.160*sin(a)*s,.325*s),at(.158*cos(a)*s,.158*sin(a)*s,(.325-l)*s)]),[.022*s,.027*s],w,10) for a,l in((-2.3,.20),(-1.8,.12),(-1.25,.24),(-.6,.10),(.4,.16))];tube('ph',np.array([at(.160*cos(a)*s,-.02*s,(.30+.20*sin(a))*s) for a in lin(.1,pi-.1,16)]),.010*s,IRON())
@bld
def stump_():pass
@bld
def church():
    """St Runwald's"""
    W=STONE((.82,.78,.70),(1.,.97,.90));w=WHITE();tm=TILE(*SLATE);hx,hy=1.05,1.75;O=At((0,.55,0));S_=STUC((.98,.95,.86));walls(hx,hy,2.2,S_,at=O);plinth(hx,hy,.34,W,at=O);gm=mt((1.,.62,.06),(.20,.56,.92),3.2,.06,coat=1.,emit=.30,lo=.44,hi=.56)
    for s in(-1,1):
        Q=O.go(s*hx,0,0,a=s*pi/2)
        for x in(-1.15,0,1.15):window(Q.go(x,0,1.15),.20,.42,W,None,None,arch=True,gm=gm,bars=(1,2),curt=False)
        for x in(-1.72,-.575,.575,1.72):Q.box((x,-.10,.80),(.13,.15,.80),W,b=.04);Q.box((x,-.05,1.66),(.12,.11,.20),W,rot((1,0,0),.5),.04)
    gable(O,hx,hy,2.2,1.55,tm,S_,bm=W,side=False,ov=.18);T=At((0,-1.55,0));tx=.80;walls(tx,tx,4.05,S_,at=T);plinth(tx,tx,.38,W,at=T);L=K.Lot(6)
    for sx in(-1,1):
        for sy in(-1,1):[L.box(T(sx*tx,sy*tx,.20+.27*i),(.15+.05*(i%2),.20-.05*(i%2),.125),None,.03) for i in range(15)]
    L.done('qn',W,.03);[band(tx,tx,z,W,at=T) for z in(1.85,2.85)];F=T.go(0,-tx,0);door(F.go(0,-.02,.10),.38,1.40,((.34,.13,.05),(.62,.30,.13)),W,lite=False)
    for a,c in((0,(0,-tx,0)),(pi/2,(tx,0,0)),(-pi/2,(-tx,0,0)),(pi,(0,tx,0))):
        q=T.go(*c,a=a);o=q.go(0,0,3.42);put(solid([(-.27,-.36),(.27,-.36),(.27,.12)]+[(.27*cos(t),.12+.27*sin(t)) for t in lin(0,pi,11)[1:-1]]+[(-.27,.12)],.05,mt((.05,.04,.07),rough=.7),.01),o,-.02);tube('bo',np.array([o(x,-.04,z) for x,z in [(-.29,-.36),(-.29,.12)]+[(-.29*cos(t),.12+.29*sin(t)) for t in lin(0,pi,11)[1:-1]]+[(.29,.12),(.29,-.36)]]),.058,W);rl('si',np.array([o(-.34,-.06,-.38),o(.34,-.06,-.38)]),[.05]*2,W,10)
        g=GOLD();b=o.go(0,-.02,-.10);grid('bl',np.array([[b(r*cos(t),r*sin(t)*.6,z) for t in lin(0,2*pi,25)[:-1]] for z,r in((.26,.01),(.25,.07),(.16,.10),(.0,.13),(-.10,.19),(-.13,.19))]),g,True,1)
        if a!=pi:  # a clock with no hands: nobody has dared
            k=q.go(0,0,2.35);orb(tuple(k(0,-.02,0)),.30,w,(1 if a==0 else .18,.18 if a==0 else 1,1),36);tube('ck',np.array([k(.30*cos(t),-.05,.30*sin(t)) for t in lin(0,2*pi,37)[:-1]]),.040,g,True);[orb(tuple(k(.22*cos(t),-.065,.22*sin(t))),.022,mt((.08,.10,.24),rough=.3,coat=.7),seg=8) for t in lin(0,2*pi,13)[:-1]]
    band(tx,tx,4.08,W,.075,at=T,d=.12);z=hip(T,tx,tx,4.14,1.75,tm,ov=.12,bm=W);finial((0,-1.55,z-.02),None,1.5)
@bld
def farmhouse():
    """Nettlefold's. thatched, low, and as yellow as the hill"""
    W=STUC((1.,.93,.74));w=WHITE();hx,hy=1.95,1.10;walls(hx,hy,1.75,W);plinth(hx,hy,.34);F=At((0,-hy,0));door(F.go(-.20,-.02,.10),.36,1.34,((.07,.28,.06),(.20,.50,.14)),w,arch=False,lite=False,half=True);G=((.07,.28,.06),(.20,.50,.14));window(F.go(-1.18,0,.98),.28,.32,w,G,[(1.,.84,.2),(.98,.3,.2)]);window(F.go(1.0,0,.98),.28,.32,w,G,[(1.,.84,.2),(.98,.3,.2)]);[window(At((s*hx,0,0),s*pi/2).go(0,0,z),.25,.30,w,G) for s in(-1,1) for z in(.98,2.15)];[window(At((0,hy,0),pi).go(x,0,.98),.26,.32,w,G) for x in(-1.,1.)]
    thatch(hx,hy,1.72,1.45,W);chimney((1.35,.0,2.75),.95,STONE((.60,.50,.44),(.90,.78,.66)),1,smoke=True);g=mt((.05,.26,.025),(.20,.50,.05),9.,.3,coat=.6);r=np.random.default_rng(3);ro=mt((.90,.10,.14),(1.,.34,.36),5.,.25,coat=.7)
    for i in range(54):t=i/53;x=.36+.06*sin(t*9)+.55*max(0,t-.6);z=.15+1.62*t;orb((x+r.normal(0,.05),-hy-.06,z),r.uniform(.055,.085),g,(1,.7,1),10);i%3 or orb((x+r.normal(0,.08),-hy-.13,z+.02),.052,ro,seg=12)
def thatch(hx,hy,z,rise,wm,ov=.34):
    """a thick rounded straw roof with a pattern cut along the ridge"""
    m=NT('thatch');P=m.obj();mp=m.n('Mapping');mp.inputs['Scale'].default_value=(16,2.2,2.2);m.l(P,mp.inputs[0]);n=m.noise(1.,7,.6,mp.outputs[0]);m.set(Base_Color=m.mix(m.ramp(n,.32,.68),(.62,.33,.055),(1.,.76,.30)),Roughness=.50,Coat_Weight=.25,Normal=m.bump(n,.030,.9));X=hx+ov;u=lin(0,1,30);k=.17
    def prof(x,d):
        """the roof seen from its end, d: how deep into the straw"""
        e=abs(x)/X;sw=.10*e**6;O=[]
        for t in lin(-1,1,41):y=t*(hy+ov-d*.6);q=abs(t);O.append((x,y,z-.22+(rise+.34)*(1-q**1.35)-d+.06*sin(q*pi)-sw))
        return O
    xs=[-X,-X+.03,-X+.10]+list(lin(-X+.3,X-.3,24))+[X-.10,X-.03,X];T=np.array([[p for p in prof(x,.11*(1-min(1,min(x+X,X-x)/.10))**2)] for x in xs]);Bt=np.array([[(a,b*.97,c-.22) for a,b,c in prof(x,.0)] for x in xs]);a=np.concatenate([T,Bt[:,::-1]],1);grid('th',a,m.m,True,1)
    for i in(0,-1):mesh('te',a[i].tolist(),[list(range(a.shape[1]))[::(1 if i else -1)]],m.m,False)
    put(solid([(-hy,z-.05),(hy,z-.05),(hy*.5,z+rise*.60),(0,z+rise*.88),(-hy*.5,z+rise*.60)],2*hx-.01,wm,.01),At((hx,0,0),pi/2));s=mt((.48,.24,.05),(.84,.52,.14),12.,.5,coat=.2)
    zr=z-.22+rise+.34;rl('rd',np.array([(x,0,zr+.02) for x in lin(-X+.02,X-.02,8)]),[.13]*8,m.m,14)
    for sg in(-1,1):
        Y=lambda q:(sg*q*(hy+ov),z-.22+(rise+.34)*(1-q**1.35)+.06*sin(q*pi)+.035);n=12;rl('sp',np.array([(x,*Y(.34)) for x in lin(-X+.04,X-.04,6)]),[.022]*6,s,8)
        for i in range(n):x0=-X+.06+(2*X-.12)*i/n;d=(2*X-.12)/n;[rl('sx',np.array([(x0+d*(.5+.5*e),*Y(.10)),(x0+d*(.5-.5*e),*Y(.34))]),[.018]*2,s,8) for e in(-1,1)]
@bld
def barn():
    R_=WOOD((.50,.070,.040),(.86,.20,.11),(5,5,.6));w=WHITE();tm=TILE((.28,.24,.28),(.50,.44,.48));hx,hy=1.35,1.65;walls(hx,hy,2.05,R_);plinth(hx,hy,.28);L=K.Lot(3)
    for c,a,hw in(((0,-hy,0),0,hx),((hx,0,0),pi/2,hy),((0,hy,0),pi,hx),((-hx,0,0),-pi/2,hy)):q=At(c,a);n=round(hw*2/.22);[q.lb(L,(-hw+(i+.5)*2*hw/n,-.03,1.14),(hw/n*.94,.035,.92)) for i in range(n)]
    L.done('bb',R_,.014);corner(hx,hy,.26,2.05,w);gable(At((0,0,0)),hx,hy,2.05,1.35,tm,R_,bm=w,side=False);F=At((0,-hy-.03,0));D=WOOD((.58,.090,.050),(.92,.26,.15),(5,5,.6))
    for s in(-1,1):
        q=F.go(s*.40,-.06,.88);q.box((0,0,0),(.375,.035,.76),D,b=.02)
        for a,b in(((-.33,-.70),(.33,-.70)),((-.33,.70),(.33,.70)),((-.33,0),(.33,0)),((-.34,-.72),(-.34,.72)),((.34,-.72),(.34,.72)),((-.33,-.68),(.33,-.02)),((-.33,.68),(.33,.02))):rl('dx',np.array([q(a[0],-.05,a[1]),q(b[0],-.05,b[1])]),[.040]*2,w,8)
    rl('rl',np.array([F(-.95,-.08,1.72),F(.95,-.08,1.72)]),[.036]*2,IRON(),10);h=F.go(0,-.01,2.55);h.box((0,0,0),(.30,.03,.27),mt((.16,.07,.05),rough=.7),b=.01);tube('hd',np.array([h(x,-.04,z) for x,z in((-.30,-.27),(.30,-.27),(.30,.27),(-.30,.27))]),.046,w,True);hy_(h.go(0,-.04,-.16),.22);rl('hk',np.array([F(0,.05,3.02),F(0,-.52,3.02)]),[.045]*2,w,10);tube('ro',np.array([F(0,-.46,3.0),F(0,-.46,2.25)]),.014,mt((.80,.62,.34),rough=.6));[bale(At(p,a)) for p,a in(((1.0,-2.12,0),.2),((1.05,-2.10,.40),-.15),((1.72,-1.75,0),1.2))]
def hy_(at,s):
    m=mt((.84,.52,.10),(1.,.80,.32),16.,.5,coat=.2);r=np.random.default_rng(3);orb(tuple(at(0,.02,.02)),s,m,(1.1,.5,.7),20);[rl('hs',np.array([at(r.uniform(-s,s),-.02,r.uniform(-.02,.12)),at(r.uniform(-s,s)*1.2,-.13,r.uniform(-.16,.14))]),[.012,.006],m,6) for _ in range(34)]
def bale(at):
    m=NT('bale');P=m.obj();n=m.noise(26,5,.6,P);m.set(Base_Color=m.mix(m.ramp(n,.32,.68),(.72,.42,.08),(1.,.80,.34)),Roughness=.5,Coat_Weight=.2,Normal=m.bump(n,.03,.9));at.box((0,0,.20),(.34,.22,.19),m.m,b=.05);s=mt((.70,.08,.06),rough=.4)
    for x in(-.16,.16):tube('st',np.array([at(x,y,z) for y,z in((-.225,.02),(-.228,.38),(.228,.38),(.225,.02))]),.014,s)
@bld
def pumphouse():
    """on top of the hill, where the paint is made"""
    br=BRICK((.60,.20,.11),(.90,.42,.26));w=WHITE();R=1.45;L=K.Lot(3);W_=mt((.95,.95,.96),(1.,1.,1.),2.,.06,coat=1.,bump=.003);cylm('co',(0,0,.0),(0,0,2.55),R-.06,br,56)
    for i in range(16):[L.box((R*cos(a)*1.0,R*sin(a),.09+.158*i),(.055,pi*R/26*.96,.070),K.rz(a),.02) for a in(lin(0,2*pi,27)[:-1]+.12*(i%2))]
    L.done('bk',br,.016);s=STONE();[grid('bd',np.array([[(q*cos(a),q*sin(a),z+h) for a in lin(0,2*pi,61)[:-1]] for q,h in((R,-.08),(R+.13,-.07),(R+.15,0),(R+.13,.07),(R-.1,.09))]),s,True,1) for z in(.08,2.58)];cu=mt((.06,.42,.36),(.30,.74,.62),2.5,.20,coat=.9);N=16;u=lin(0,1,16)
    grid('do',np.array([[((R+.02)*cos(t*pi/2)**.9*cos(a)*(1+.012*cos(a*N)),(R+.02)*cos(t*pi/2)**.9*sin(a)*(1+.012*cos(a*N)),2.66+1.22*sin(t*pi/2)) for a in lin(0,2*pi,N*6+1)[:-1]] for t in u[:-1]]),cu,True,1);[rl('rb',np.array([((R+.04)*cos(t*pi/2)**.9*cos(a),(R+.04)*cos(t*pi/2)**.9*sin(a),2.66+1.23*sin(t*pi/2)) for t in u[:-1]]),[.034]*15,cu,8) for a in lin(0,2*pi,N+1)[:-1]]
    c=(0,0,3.84);cylm('la',c,(0,0,4.25),.27,w,24);[window(At((.27*cos(a),.27*sin(a),4.05),a+pi/2),.065,.10,w,None,None,sill=False,curt=False,bars=(0,0)) for a in lin(-pi/2,3*pi/2,7)[:-1]];grid('lc',np.array([[(q*cos(a),q*sin(a),4.24+h) for a in lin(0,2*pi,33)[:-1]] for q,h in((.27,-.01),(.40,.0),(.41,.05),(.25,.20),(.10,.40),(.01,.50))]),cu,True,1);finial((0,0,4.68),None,1.1)
    door(At((0,-R-.02,.08)),.42,1.46,((.03,.10,.26),(.10,.24,.50)),w);[window(At((R*cos(a),R*sin(a),1.55),a+pi/2),.20,.34,w,None,None,arch=True,curt=False) for a in(-pi/2+.95,-pi/2-.95,.35,pi-.35,pi/2)]
    i_=mt((.16,.22,.32),(.34,.44,.58),5.,.2,coat=.9);g=GOLD()          # the pump: a fat pipe, a wheel, and what comes out of it
    def pipe(P,r):P=smooth(P,40);rl('pi',P,[r]*40,i_,20);return P
    pipe([(1.05,-1.00,1.95),(1.62,-1.42,1.95),(1.98,-1.62,1.55),(1.98,-1.62,.80)],.17);[tube('fl',np.array([(1.98+.20*cos(a),-1.62+.20*sin(a),z) for a in lin(0,2*pi,25)[:-1]]),.055,g,True) for z in(1.42,.84)];rl('ou',np.array([(1.98,-1.62,.82),(1.98,-1.62,.30)]),[.115,.135],W_,18)
    z=lambda r,h:np.array([(1.98+r*cos(a),-1.62+r*sin(a),h) for a in lin(0,2*pi,41)[:-1]]);grid('tb',np.stack([z(.002,.02),z(.50,.0),z(.58,.46),z(.52,.46),z(.50,.36)]),WOOD(),True,0);[tube('hp',z(.53+.05*h/.4,h),.030,IRON(),True) for h in(.10,.36)];grid('tp',np.stack([z(.53,.40),z(.002,.43)]),W_,True);orb((1.98,-1.62,.42),.19,W_,(1,1,.35));orb((1.35,-2.05,.0),.30,W_,(1.5,.9,.06),28)
    q=V(-1.36,-.98,1.05);e=nz(V(-.80,-.62,0));e1=V(-e[1],e[0],0);rl('ax',np.array([q,q+e*.32]),[.07,.07],i_,12);c=q+e*.30;tube('wh',np.array([c+(e1*cos(a)+V(0,0,1)*sin(a))*.42 for a in lin(0,2*pi,41)[:-1]]),.055,mt((.70,.07,.05),(.95,.18,.12),5.,.18,coat=1.),True);[rl('sp',np.array([c,c+(e1*cos(a)+V(0,0,1)*sin(a))*.42]),[.036,.030],mt((.70,.07,.05),(.95,.18,.12),5.,.18,coat=1.),10) for a in lin(0,2*pi,7)[:-1]];orb(tuple(c),.10,g)
@bld
def limeworks():
    """two bottle kilns, a store with a blue door, and the Admiralty's mark over it"""
    wh=pm((.80,.76,.70),(1.,.98,.93),.4,.4,5.,.01);so=pm((.42,.34,.32),(.66,.56,.52),.4,.4);em=mt((1.,.42,.05),(1.,.72,.20),3.,.3,emit=3.);w=WHITE()
    for cx,cy,S,sd in((-1.20,.35,1.,3),(.25,.75,1.16,5)):
        f=lambda z:(.98*(1-.10*(z/1.0)) if z<1.0 else .88-.50*((z-1.0)/1.35)**1.25 if z<2.35 else .38-.03*(z-2.35)/.5)*S;r=np.random.default_rng(sd);L=K.Lot(sd);M=K.Lot(sd+1);H_=2.9;n=18
        grid('kc',np.array([[(cx+(f(z)-.05)*cos(a),cy+(f(z)-.05)*sin(a),z*S) for a in lin(0,2*pi,49)[:-1]] for z in lin(0,H_,20)]),so,True,1)
        for i in range(n):
            z=(i+.5)*H_/n;q=f(z);k=max(7,round(2*pi*q/.34));sl=math.atan2(f(z-.05)-f(z+.05),.1*S)
            for j in range(k):
                a=(j+.5*(i%2))/k*2*pi;x,y=q*cos(a),q*sin(a)
                if y<0 and abs(x)<.36*S and z<.86:continue
                (M if z>2.45 or r.random()<.10 else L).box((cx+x,cy+y,z*S),(.070,pi*q/k*.95,H_/n/2*S*.93),K.rz(a)@K.eul(0,-sl,0),.03)
        L.done('kb',wh,.022);M.done('ks',so,.022);q=cy-.93*S;A=At((cx,q,0));orb((cx,q+.10,.34*S),.36*S,em,(1,.35,1.15),28);[A.box(((.40*cos(t))*S,-.02,(.42+.44*sin(t))*S),(.085*S,.12,.085*S),so,rot((0,1,0),-t),.03) for t in lin(0,pi,8)];[A.box((s*.40*S,-.02,.20*S),(.085*S,.12,.17*S),so,b=.03) for s in(-1,1)];tube('kt',np.array([(cx+.40*S*cos(a),cy+.40*S*sin(a),2.88*S) for a in lin(0,2*pi,33)[:-1]]),.075*S,so,True);K.bulb((cx,q-.35,.45),14,(1,.5,.15),.1)
    puff((-1.20,.35,3.15),1.1);O=At((1.75,-.20,0));W=STUC((.98,.97,.92));walls(.95,.80,1.65,W,at=O);plinth(.95,.80,.26,at=O);corner(.95,.80,.24,1.65,STONE(),.085,at=O);N_=((.02,.07,.24),(.06,.17,.46));gable(O,.95,.80,1.65,.72,TILE(*SLATE),W,bm=w);F=O.go(0,-.80,0);door(F.go(-.32,-.02,.08),.34,1.22,N_,w,arch=False,lite=False);window(F.go(.48,0,.95),.22,.22,w,None,None,bars=(3,0),curt=False);anchor_(F.go(.10,-.06,1.47) if 0 else F.go(-.32,-.10,.80),.20)
    [keg(At(p)) for p in((.62,-1.45,0),(1.02,-1.62,0),(.80,-1.50,.47))];orb((-.45,-1.05,.0),.42,mt((.94,.94,.92),(1.,1.,1.),8.,.6),(1.2,.8,.45),30);orb((-.12,-1.25,.0),.25,mt((.94,.94,.92),(1.,1.,1.),8.,.6),(1.2,.8,.42),24)
def anchor_(at,s,m=None):
    m=m or GOLD();rl('as',np.array([at(0,0,-s),at(0,0,s*.75)]),[.16*s]*2,m,10);rl('ak',np.array([at(-.42*s,0,.45*s),at(.42*s,0,.45*s)]),[.11*s]*2,m,8);rl('ac',np.array([at(.78*s*sin(a),0,-.25*s-.78*s*cos(a)) for a in lin(-1.25,1.25,14)]),.15*s*np.sin(lin(.35,pi-.35,14))**.6,m,10);tube('ar',np.array([at(.18*s*cos(a),0,.95*s+.18*s*sin(a)) for a in lin(0,2*pi,17)[:-1]]),.08*s,m,True)
def keg(at,c=((.88,.88,.86),(1.,1.,.98)),s=1.):
    """a keg of the Admiralty's paint"""
    m=mt(*c,5.,.12,coat=1.);z=lambda r,h:np.array([at(r*cos(a)*s,r*sin(a)*s,h*s) for a in lin(0,2*pi,33)[:-1]]);grid('kg',np.stack([z(.002,.0),z(.165,.0),z(.205,.12),z(.215,.23),z(.205,.34),z(.165,.46),z(.140,.46),z(.135,.435),z(.002,.435)]),m,True,1);n=mt((.02,.07,.24),(.06,.17,.46),5.,.2,coat=.9);[tube('kh',z(r,h),.020*s,n,True) for h,r in((.045,.182),(.145,.214),(.325,.214),(.425,.180))];anchor_(at.go(0,-.222*s,.235*s),.055*s);rl('bu',np.array([at(0,0,.43*s),at(0,0,.48*s)]),[.035*s]*2,GOLD(),12)
@bld
def seaview():
    """where Barty lives: a house like a shell, with a hammock on the porch"""
    W=STUC((.98,.90,.70));w=WHITE();R=1.42;cylm('wl',(0,0,.06),(0,0,1.50),R,W,64);L=K.Lot(5);[[L.box(((R+.03)*cos(a),(R+.03)*sin(a),.07+.155*i),(.085,pi*R/17*.96,.070),K.rz(a),.03) for a in lin(0,2*pi,18)[:-1]+.18*(i%2)] for i in range(2)];L.done('ft',STONE(),.03)
    sh=pm((.10,.36,.20),(.26,.60,.32),.16,1.,4.,.004);sc=mt((.84,.62,.28),(1.,.84,.50),5.,.25,coat=.8);rg=mt((.05,.20,.12),(.10,.32,.18),5.,.3,coat=.6);Q=R+.34;H_=1.30;z0=1.42       # the roof, in great scutes
    D=lambda a,e,k=1.:V(Q*k*cos(a)*cos(e),Q*k*sin(a)*cos(e),z0+H_*k*sin(e)+.12*(1-k));grid('sd',np.array([[D(a,e,.985) for a in lin(0,2*pi,73)[:-1]] for e in lin(0,pi/2-.01,16)]),rg,True,1)
    def scute(a,e,ra,re,n):
        c=D(a,e);ea=V(-sin(a),cos(a),0);ee=nz(D(a,min(pi/2,e+.05))-D(a,e-.05)) if e<1.5 else V(0,1,0);ea=ea if e<1.5 else V(1,0,0)
        pts=[(cos(t),sin(t)) for t in lin(0,2*pi,n+1)[:-1]+(pi/6 if n==6 else pi/4 if n==4 else 0)];X=[]
        for q,h in((1.0,-.02),(.97,.035),(.88,.060),(.45,.105),(.01,.115)):
            row=[]
            for i in range(n*4):
                j=i//4;u=(i%4)/4;p,r_=pts[j],pts[(j+1)%n];x,y=(p[0]*(1-u)+r_[0]*u)*q*ra,(p[1]*(1-u)+r_[1]*u)*q*re;P=c+ea*x+ee*y;v=(P-V(0,0,z0))/V(Q,Q,H_);P=V(0,0,z0)+V(Q,Q,H_)*v/np.linalg.norm(v)*(1+h/Q);row.append(P)
            X.append(row)
        grid('sc',np.array(X),sh,True,1)
    scute(-pi/2,pi/2,.66,.66,6);[scute(a,.86,.80,.56,6) for a in lin(-pi/2,3*pi/2,7)[:-1]];[scute(a,.27,.56,.47,6) for a in lin(-pi/2,3*pi/2,12)[:-1]];grid('rm',np.array([[((Q+d)*cos(a)*(1+.014*cos(a*22)),(Q+d)*sin(a)*(1+.014*cos(a*22)),z0+h) for a in lin(0,2*pi,133)[:-1]] for d,h in((-.20,-.03),(.03,-.06),(.11,-.02),(.10,.07),(.0,.11),(-.1,.10))]),sc,True,1)
    door(At((-.25,-R+.0,.06)),.34,1.24,((.05,.24,.60),(.14,.46,.84)),w);[window(At((R*cos(a),R*sin(a),.86),a+pi/2),.22,.24,w,None,[(1.,.5,.2),(1.,.84,.2)] if a<0 else None,arch=True) for a in(-pi/2+.82,-pi/2-.95,.25,pi-.1)];chimney((.35,.85,2.25),.85,STONE(),1)
    for p in((1.05,-2.15),(2.35,-1.15)):rl('hp',np.array([(*p,0),(*p,1.20)]),[.065,.055],WOOD(),12);orb((*p,1.22),.085,GOLD())
    hammock((1.05,-2.15,1.0),(2.35,-1.15,1.0));board(At((-.25,-R-.10,1.56)),'SEAVIEW',.46,.10)
def hammock(a,b,c1=((.05,.26,.64),(.16,.48,.88)),c2=CRM):
    a,b=V(*a),V(*b);d=b-a;e=nz(V(-d[1],d[0],0));t=lin(0,1,30);ms=(mt(*c1,16.,.5,coat=.3),mt(*c2,16.,.5,coat=.3));ce=lambda u:a+d*(.14+.72*u)-V(0,0,.10+.48*4*u*(1-u)*.9);n=7;hw=lambda u:.30*sin(.35+u*(pi-.7))**.5
    for i in range(n):grid('hm',np.array([[ce(u)+e*hw(u)*v+V(0,0,.17*v*v*sin(.2+u*(pi-.4))) for v in lin(-1+2*i/n,-1+2*(i+1)/n,5)] for u in t]),ms[i%2],False,1,.02)
    r=mt((.78,.60,.34),(.96,.80,.52),14.,.5);[[tube('hr',np.array([p,ce(u)+e*hw(u)*v+V(0,0,.17*v*v*.2)]),.011,r) for v in lin(-1,1,6)] for p,u in((a,0.),(b,1.))];o=rbox(tuple(ce(.80)+V(0,0,.12)),(.17,.13,.055),mt((.94,.92,.88),(1.,1.,.97),6.,.5,coat=.2),K.rz(math.atan2(d[1],d[0]))@rot((0,1,0),-.30),.05)
@bld
def hall():
    """Back Street: the hall the town forgot. its roof is a ship, keel up, and nobody has painted it for three hundred years"""
    W=STONE((.34,.33,.40),(.60,.58,.64));tb=pm((.22,.125,.085),(.46,.29,.20),.34,.7,3.,.006,(3,.5,3));hx,hy=1.20,1.75;walls(hx,hy,1.95,STUC((.58,.57,.62)));plinth(hx,hy,.36,W);L=K.Lot(3);[courses(L,At(c,a),-w,w,.34,1.95,.42,.20,.05,int(abs(a)*7)+9) for c,a,w in(((0,-hy,0),0,hx),((hx,0,0),pi/2,hy),((0,hy,0),pi,hx),((-hx,0,0),-pi/2,hy))];L.done('wl',W,.025)
    Yl=hy+.55;sh=lambda y:max(.03,1-abs(y/Yl)**2.8)**.55;Z=lambda y:1.90+.24*abs(y/Yl)**2.2;Kz=lambda y:3.45+.30*abs(y/Yl)**2.4;m=9;U=lin(-Yl,Yl,44)          # planks, lapped like a boat's
    for s in(-1,1):
        L=K.Lot(20+s)
        for k in range(m):
            q0,q1=k/m,(k+1.12)/m;pt=lambda y,q:V(s*(hx+.34)*sh(y)*cos(min(1,q)*pi/2)**.75,y,Z(y)+(Kz(y)-Z(y))*sin(min(1,q)*pi/2)**.95)
            for a,b in((0,15),(15,30),(30,44)):X=np.array([[pt(y,q0)+V(s*.05,0,.02),pt(y,q1),pt(y,q1)-V(s*.05,0,.05),pt(y,q0)-V(s*.02,0,.05)] for y in U[a:b+1]]);L.grid(X if s<0 else X[:,::-1],True)
        L.done('pk',tb,.008)
    rl('ke',np.array([(0,y,Kz(y)+.05) for y in U]),[.085]*44,tb,12);rl('st',np.array([(0,-Yl-.02,1.75),(0,-Yl-.06,2.6),(0,-Yl+.02,3.85)]),[.10,.10,.08],tb,12);F=At((0,-hy,0));door(F.go(0,-.03,.10),.46,1.42,((.09,.13,.17),(.24,.31,.36)),tb,lite=False);[window(At((s*hx,0,0),s*pi/2).go(x,-.04,1.12),.20,.34,tb,None,None,arch=True,curt=False,gm=mt((1.,.60,.16),(1.,.76,.30),2.,.1,coat=1.,emit=.8)) for s in(-1,1) for x in(-1.05,0,1.05)]
    for s in(-1,1):lantern_(F.go(s*.78,-.12,1.45))
    orb((0,-hy-.02,1.80) if 0 else (0,-Yl-.10,3.30),.001,tb,seg=8)
def lantern_(at,s=1.):
    i_=IRON();at.box((0,0,0),(.065*s,.065*s,.10*s),mt((1.,.66,.18),(1.,.82,.36),3.,.2,emit=2.4),b=.02);[at.box((0,0,z*s),(.09*s,.09*s,.022*s),i_,b=.012) for z in(-.12,.12)];orb(tuple(at(0,0,.155*s)),.05*s,i_,seg=12);tube('lh',np.array([at(0,0,.17*s),at(0,.02,.26*s),at(0,.12*s,.26*s)]),.016*s,i_)
@bld
def backhouse():
    """Back Street: a leaning old house made from somebody's ship"""
    tb=WOOD((.15,.10,.085),(.40,.28,.22),(5,5,.7));tb2=pm((.10,.15,.22),(.24,.33,.42),.34,.6,3.);W=STUC((.62,.60,.64));hx,hy=1.0,1.05;walls(hx,hy,1.60,W);plinth(hx,hy,.34,STONE((.34,.33,.40),(.60,.58,.64)));U=At((0,-.10,0));U.box((0,0,2.30),(hx+.16,hy+.14,.70),tb2,b=.04);L=K.Lot(5)
    for c,a,w in(((0,-hy-.14,0),0,hx+.16),((hx+.16,0,0),pi/2,hy+.14),((-hx-.16,0,0),-pi/2,hy+.14),((0,hy+.14,0),pi,hx+.16)):q=U.go(*c,a=a);[q.lb(L,(0,-.035,1.70+.20*i),(w,.030,.105),rot((1,0,0),-.16)) for i in range(7)]
    L.done('cl',tb2,.012);corner(hx+.16,hy+.14,1.58,3.0,tb,.075,at=U);band(hx+.16,hy+.14,1.60,tb,.075,at=U);[U.box((x,-hy-.05,1.48),(.06,.22,.08),tb,b=.02) for x in lin(-hx,hx,5)];F=At((0,-hy,0));door(F.go(-.38,-.02,.10),.32,1.26,((.30,.10,.07),(.52,.22,.15)),tb,arch=False);g=mt((1.,.60,.16),(1.,.76,.30),2.,.1,coat=1.,emit=.7);window(F.go(.48,0,.95),.24,.28,tb,None,None,gm=g,curt=False,bars=(2,2));G=U.go(0,-hy-.18,2.34)
    for x in(-.48,.48):orb(tuple(G(x,-.0,0)),.23,g,(1,.25,1),24);tube('po',np.array([G(x+.24*cos(a),-.04,.24*sin(a)) for a in lin(0,2*pi,29)[:-1]]),.055,GOLD(),True)
    [window(U.go(s*(hx+.18),0,2.34,a=s*pi/2),.22,.26,tb,None,None,gm=g,curt=False) for s in(-1,1)];gable(U,hx+.16,hy+.14,3.0,1.05,TILE((.20,.20,.28),(.40,.40,.50)),tb2,bm=tb,side=False);chimney((.55,.45,3.2),.95,STONE((.34,.33,.40),(.60,.58,.64)),1);rl('fh',np.array([U(0,-hy-.3,4.0),U(0,-hy-.52,4.15),U(0,-hy-.60,4.42)]),[.09,.08,.05],tb,12);lantern_(F.go(-.92,-.16,1.30))
@bld
def huts():
    """three bathing huts, in a row"""
    for i,(c,s_) in enumerate((((.20,.58,.94),'1'),((1.,.80,.24),'2'),((.98,.42,.46),'3'))):
        O=At((-1.32+1.32*i,0,0));A=WOOD(tuple(x*.80 for x in c),c,(5,5,.6));w=WHITE();hx,hy=.52,.62
        for sx in(-1,1):
            for sy in(-1,1):O.box((sx*.42,sy*.50,.14),(.07,.07,.16),WOOD(),b=.02)
        O.box((0,-.10,.29),(.58,.80,.040),WOOD((.55,.27,.10),(.90,.58,.28)),b=.02);O.box((0,0,.98),(hx,hy,.66),A,b=.03);L=K.Lot(i)
        for c_,a,hw in(((0,-hy,0),0,hx),((hx,0,0),pi/2,hy),((-hx,0,0),-pi/2,hy)):q=O.go(*c_,a=a);n=round(hw*2/.15);[q.lb(L,(-hw+(k+.5)*2*hw/n,-.02,.98),(hw/n*.92,.030,.65)) for k in range(n)]
        L.done('hb',A,.012);corner(hx,hy,.32,1.64,w,.05,at=O);gable(O,hx,hy,1.64,.60,TILE(*[tuple(min(1,x*k) for x in c) for k in(.62,.86)]),A,ov=.14,bm=w,side=False,seed=i);F=O.go(0,-hy-.03,.32);door(F,.25,1.02,((.86,.85,.80),(1.,.99,.95)),w,arch=True,lite=False,step=False);orb(tuple(F(0,-.02,1.42)),.13,w,(1,.3,1),22);letters(F,s_,(0,-.065,1.42),.20,mt((.03,.12,.34),rough=.3,coat=.6));O.box((0,-1.02,.16),(.30,.14,.035),WOOD((.55,.27,.10),(.90,.58,.28)),b=.02);O.box((0,-1.22,.05),(.30,.12,.035),WOOD((.55,.27,.10),(.90,.58,.28)),b=.02)
del B['stump_']
# ---------------------------------------------------------------- pictures
def scene_(w,h,ppu,spp,at=(0,0,0)):
    from glossmove import SUN;from gland import light as _l;from world2d import view
    s=view(w,h,ppu,at,spp,True);light(s,3.55,(1.,.86,.62),(.42,.60,1.),.50);o=bpy.data.objects['s'];o.rotation_euler=Vector(SUN).to_track_quat('-Z','Y').to_euler();o.data.angle=.10;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG'
    m=NT('bounce');m.set(Base_Color=(.80,.56,.32),Roughness=1.);f=mesh('bounce',[(-99,-99,0),(99,-99,0),(99,99,0),(-99,99,0)],[[0,1,2,3]],m.m,False);return s
def gather(had,rz,loc=(0,0,0),sc=1.):
    q=link(bpy.data.objects.new('r',None));bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-had-{q}:
        if o.parent is None:o.parent=q
    q.rotation_euler=(0,0,rz);q.location=loc;q.scale=(sc,)*3;return q
def one(f,nm,out,rz=-pi/4,tag='',size=None,spp=40):
    """the picture the game wants: the thing, its shadow beside it, and where its foot is. twice the game's size"""
    import json;from PIL import Image;from sprites import shoot
    from world2d import PITCH
    W,H=size or (900,900);ox,oy=int(W*.42),int(H*.70);s=scene_(W,H,65,spp,((W/2-ox)/65,(oy-H/2)/65/math.sin(PITCH),0));b=bpy.data.objects['bounce'];b.visible_camera=True;b.is_holdout=True;b.location=(0,0,-.003);had=set(bpy.data.objects);z=f();gather(had,rz,sc=z if isinstance(z,float) else 1.);shoot('/tmp/s_a.png');b.is_holdout=False;b.is_shadow_catcher=True
    for o in bpy.data.objects:
        if o is not b and o.type in('MESH','CURVE','CURVES','LIGHT'):
            o.visible_camera=False
            if o.type=='LIGHT' and o.data.type!='SUN':o.data.energy=0
    s.cycles.samples=14;shoot('/tmp/s_b.png');a=np.asarray(Image.open('/tmp/s_a.png').convert('RGBA')).copy();c=np.asarray(Image.open('/tmp/s_b.png').convert('RGBA'))[...,3].astype(float);a[a[...,3]<8]=0;sh=np.clip(c-10,0,120)*(1-a[...,3]/255.);yy,xx=np.nonzero((a[...,3]>0)|(sh>0));x0,y0,x1,y1=xx.min()&~1,yy.min()&~1,(xx.max()+2)&~1,(yy.max()+2)&~1
    if x0<=0 or y0<=0 or x1>=W-1 or y1>=H-1:print('CUT OFF',nm,x0,y0,x1,y1,flush=True)
    Image.fromarray(a[y0:y1,x0:x1]).save(f'{out}/{nm}{tag}.png');q=np.zeros((y1-y0,x1-x0,4),'u1');q[...,3]=sh[y0:y1,x0:x1];Image.fromarray(q).save(f'{out}/{nm}{tag}_s.png');json.dump(dict(w=int(x1-x0)//2,h=int(y1-y0)//2,ox=int(ox-x0)//2,oy=int(oy-y0)//2),open(f'{out}/{nm}{tag}.json','w'))
def look(path,T,N,ppu=70,cell=(470,520),rz=-pi/4,cols=99):
    from PIL import Image
    n=len(N);c=min(cols,n);w,h=cell;s=scene_(c*w,h,ppu,int(os.environ.get('SPP','24')));b=bpy.data.objects['bounce'];b.is_shadow_catcher=True
    for i,k in enumerate(N):had=set(bpy.data.objects);z=T[k]();gather(had,rz,((i-(c-1)/2)*w/ppu,-h*.20/ppu/math.sin(.66),0),z if isinstance(z,float) else 1.)
    s.render.filepath=path;bpy.ops.render.render(write_still=True);q=Image.open(path).convert('RGBA');g=Image.new('RGBA',q.size,(228,196,148,255));g.alpha_composite(q);g.convert('RGB').save(path)
def main(T,size=None,rots=((-pi/4,''),(pi/4,'b'))):
    a=sys.argv
    if a[1]=='look':look(a[2],T,a[3:],*( (float(os.environ['PPU']),) if 'PPU' in os.environ else ()))
    else:
        os.makedirs(a[2],exist_ok=True)
        for n in a[3:]:
            for rz,tg in rots:t=time.time();one(T[n],n,a[2],rz,tg,size);print(n,tg,round(time.time()-t,1),flush=True)

if __name__=="__main__":main(B)
