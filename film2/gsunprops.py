# what stands about in Sunnyside: seaside things, farm things, salt, and things that have been painted out. fronts face -y
# python3 gsunprops.py look OUT.png name ...  |  one OUT name ...
from gsunhomes import *;import gsunbeasts as SB,gtrees as GT;from gtrees import leafm,ball
P_={}
def prop(f):P_[f.__name__]=f;return f
BW=lambda:WOOD((.50,.25,.085),(.92,.60,.28));INKM=lambda c=(.05,.10,.26):mt(c,rough=.3,coat=.6)
for n,c1,c2 in(('deckchair',((.05,.24,.62),(.14,.46,.86)),CRM),('deckchair2',((.74,.08,.06),(.95,.20,.14)),CRM),('deckchair3',((.03,.40,.38),(.10,.62,.58)),((.98,.74,.20),(1.,.86,.36)))):P_[n]=lambda c1=c1,c2=c2:SB.chair(c1,c2) is None
@prop
def parasol():
    w=WHITE();rl('po',np.array([(0,0,0),(.05,.02,2.30)]),[.045,.038],BW(),12);ms=[mt(*c,14.,.45,coat=.35) for c in(((.98,.68,.08),(1.,.82,.24)),CRM)];n=12;R=1.25;c=V(.05,.02,2.30);tl=rot((0,1,0),.12)@rot((1,0,0),.10);f=lambda a,t:c+tl@V(R*sin(t*1.25)/sin(1.25)*cos(a),R*sin(t*1.25)/sin(1.25)*sin(a),.10-.62*(1-cos(t*1.25)))
    for i in range(n):
        A=lin(i/n*2*pi,(i+1)/n*2*pi,7);grid('pa',np.array([[f(a,t)-V(0,0,.05*t*sin((j/6)*pi)) for j,a in enumerate(A)] for t in lin(.02,1,10)]),ms[i%2],False,1,.022);grid('pv',np.array([[f(a,1.)-V(0,0,.05*sin((j/6)*pi))-V(0,0,.17*q*(1-.65*abs(2*j/6-1)**2.4)) for j,a in enumerate(A)] for q in lin(0,1,4)]),ms[i%2],False,1,.022);rl('rb',np.array([f(A[0],t)-V(0,0,.035) for t in lin(.05,1,8)]),[.018]*8,BW(),8)
    finial(tuple(f(0,0)-V(0,0,.05)),None,.9);orb((0,0,.0),.20,mt(*[tuple(x for x in c) for c in SAND],9.,.5),(1.2,1.,.45),24)
@prop
def bench():
    m=WOOD((.03,.30,.34),(.10,.54,.56),(.7,6,6));i_=IRON();L=K.Lot(3);[L.box((0,-.30+.15*i,.50),(.92,.062,.030)) for i in range(4)];[L.box((0,.27+.05*i,.68+.17*i),(.92,.030,.065),rot((1,0,0),-.28)) for i in range(3)];L.done('be',m,.018)
    for s in(-.72,.72):P=smooth([(s,-.36,.02),(s,-.30,.30),(s,-.36,.46),(s,.0,.455),(s,.20,.47),(s,.32,.75),(s,.42,1.16)],30);rl('bf',P,[.036]*30,i_,12);rl('bl',smooth([(s,.20,.46),(s,.30,.25),(s,.40,.02)],12),[.036]*12,i_,12);rl('ba',smooth([(s,-.34,.46),(s,-.36,.72),(s,-.05,.74),(s,.28,.72)],16),[.030]*16,i_,12);orb((s,-.345,.735),.055,GOLD(),seg=14)
@prop
def lamppost():
    m=mt((.03,.20,.30),(.08,.40,.50),5.,.2,coat=.9);g=GOLD();rl('lp',np.array([(0,0,0),(0,0,.12),(0,0,.30),(0,0,.42),(0,0,2.35)]),[.17,.15,.075,.065,.045],m,18);[tube('lr',np.array([(r*cos(a),r*sin(a),z) for a in lin(0,2*pi,21)[:-1]]),.026,g,True) for z,r in((.34,.070),(2.02,.058))]
    for s in(-1,1):P=smooth([(0,0,2.05),(s*.20,0,2.02),(s*.42,0,2.16),(s*.44,0,2.36)],18);rl('la',P,[.030]*18,m,12);orb((s*.44,0,2.56),.165,mt((1.,.90,.66),(1.,.96,.82),2.,.08,coat=1.,emit=.55),seg=26);grid('lc',np.array([[(s*.44+q*cos(a),q*sin(a),z) for a in lin(0,2*pi,25)[:-1]] for q,z in((.05,2.34),(.10,2.40),(.115,2.44))]),g,True,1,.012);finial((s*.44,0,2.68),g,.6)
    orb((0,0,2.66),.19,mt((1.,.90,.66),(1.,.96,.82),2.,.08,coat=1.,emit=.55),seg=26);grid('lc',np.array([[(q*cos(a),q*sin(a),z) for a in lin(0,2*pi,25)[:-1]] for q,z in((.05,2.36),(.12,2.46),(.14,2.52))]),g,True,1,.012);finial((0,0,2.80),g,.7)
@prop
def townsign():
    """Bloom. Always here"""
    w=WHITE();[rl('tp',np.array([(s*.92,0,0),(s*.92,0,1.95)]),[.075,.070],w,14) for s in(-1,1)];[finial((s*.92,0,1.93),None,1.1) for s in(-1,1)];A=At((0,-.02,1.28));pts=[(-.86,-.38),(.86,-.38),(.86,.20)]+[(.86*cos(t),.20+.34*sin(t)) for t in lin(0,pi,15)[1:-1]]+[(-.86,.20)];put(solid(pts,.09,mt((.30,.66,.94),(.48,.80,1.),2.,.2,coat=.9),.03),A,-.05);tube('te',np.array([A(x*.96,-.075,z*.95) for x,z in pts]),.030,w,True);letters(A,'BLOOM',(0,-.065,.14),.42,mt((1.,.99,.95),rough=.25,coat=.7),1.4);letters(A,'Always here',(0,-.065,-.20),.20,mt((1.,.86,.22),(1.,.92,.40),5.,.25,coat=.7),1.3)
    [flowers(At((s*.40,-.18,.13)),.36,[(1.,.32,.46),(1.,.84,.20),(.99,.96,.96)],BRICK(),.15,.12) for s in(-1,1)]
@prop
def rail():
    """a length of the promenade rail"""
    w=WHITE();A=At((0,0,0));railing(A,1.0,.78,w,10,.026);[(rl('rp',np.array([(s*1.0,0,0),(s*1.0,0,.88)]),[.062,.055],w,14),orb((s*1.0,0,.95),.085,mt((.05,.26,.64),(.16,.48,.88),4.,.15,coat=1.))) for s in(-1,1)];[tube('rc',np.array([A(-.8+.4*i+.13*cos(t),0,.42+.13*sin(t)) for t in lin(0,2*pi,25)[:-1]]),.018,w,True) for i in range(5)]
@prop
def planter():
    s=STONE((.80,.76,.70),(1.,.96,.90));grid('pl',np.array([[(q*cos(a),q*sin(a),z) for a in lin(0,2*pi,49)[:-1]] for q,z in((.26,.0),(.28,.06),(.16,.14),(.20,.22),(.42,.42),(.50,.56),(.53,.62),(.47,.63),(.42,.55))]),s,True,1);r=np.random.default_rng(4);g=mt((.05,.26,.025),(.20,.50,.05),9.,.3,coat=.6);ms=[mt(tuple(x*.8 for x in c),c,5.,.25,coat=.6) for c in((1.,.26,.20),(1.,.80,.16),(.99,.97,.95),(1.,.48,.66))]
    for i in range(90):a=i*2.4;q=.46*math.sqrt(i/90);orb((q*cos(a),q*sin(a),.60+.20*(1-(q/.5)**2)+r.normal(0,.02)),.070,g,(1,1,.8),10)
    for i in range(46):a=i*2.4+1;q=.48*math.sqrt(i/46);daisy(V(q*cos(a),q*sin(a),.70+.20*(1-(q/.5)**2)),.075,ms[i%4],ms[1] if i%4!=1 else ms[0],V(q*cos(a)*1.2,q*sin(a)*1.2-.3,.8))
def daisy(p,s,m,c,n,k=5):
    n=nz(n);e=np.cross(n,V(.3,.2,1));e=nz(e);f=np.cross(n,e);[orb(tuple(p+(e*cos(t)+f*sin(t))*s*.55),s*.42,m,(1,1,.75),10) for t in lin(0,2*pi,k+1)[:-1]];orb(tuple(p+n*s*.25),s*.30,c,seg=10)
@prop
def kegs():[keg(At(p,a)) for p,a in(((-.24,0,0),.1),((.24,.02,0),-.2),((.0,-.0,.47),.3))] and None
P_['keg']=lambda:keg(At((0,0,0)))
P_['paintpot']=lambda:paintpot(At((0,0,0)),(.99,.99,.98),1.3)
@prop
def strongbox(op=False):
    """the Admiralty's. blue iron, gold bands"""
    m=mt((.03,.08,.26),(.08,.19,.48),4.,.2,coat=1.);g=GOLD();rbox((0,0,.26),(.44,.30,.24),m,None,.05);rbox((0,0,.56),(.46,.32,.09),m,None,.05);[rbox((x,0,.33),(.045,.335,.33),g,None,.02) for x in(-.28,.28)];rbox((0,0,.47),(.47,.33,.022),g,None,.015);rbox((0,-.335,.42),(.095,.030,.12),g,None,.03);orb((0,-.37,.44),.030,mt((.03,.02,.03),rough=.3),(1,.5,1));rbox((0,-.37,.395),(.011,.010,.035),mt((.03,.02,.03),rough=.3),None,.004)
    for s in(-1,1):tube('hd',np.array([(s*(.45+.07*sin(a)),.12*cos(a),.28-.05*sin(a)) for a in lin(0,pi,12)]),.022,g)
    [orb((sx*.40,sy*.27,.02),.07,g,seg=12) for sx in(-1,1) for sy in(-1,1)];anchor_(At((0,0,.655)).go(0,0,0),.001)
def stone_(top,sd,crack=False):
    s=STONE((.60,.60,.66),(.84,.84,.88));m=mt((.56,.56,.62),(.82,.82,.87),3.,.42,coat=.35,bump=.014);w=.36;H_=1.02
    pts=dict(round=[(-w,0),(w,0),(w,H_-w)]+[(w*cos(t),H_-w+w*sin(t)) for t in lin(0,pi,13)[1:-1]]+[(-w,H_-w)],point=[(-w,0),(w,0),(w,.70),(.0,1.08),(-w,.70)],ears=[(-w,0),(w,0),(w,.82),(.24,.82)]+[(.24*cos(t),.82+.24*sin(t)) for t in lin(0,pi,11)[1:-1]]+[(-.24,.82),(-w,.82)])[top]
    A=At((0,.10,0)).go(0,0,0);T=rot((1,0,0),-.05)@rot((0,1,0),[.04,-.05,.02][sd%3]);o=solid(pts,.17,m,.045);M=np.eye(4);M[:3,:3]=T;M[:3,3]=(0,-.08,.02);o.matrix_world=Matrix(M.tolist());B=At((0,-.08,.02));B.R=T
    g=mt((.90,.89,.90),(1.,1.,1.),14.,.6);[rl('sc',np.array([B(-.23+.02*((i*3)%4),-.010,.68-.105*i+.01*(j%3)+(j-3)*.011),B(.20+.02*((i*5)%3),-.010,.69-.105*i+(j-3)*.011)]),[.0075,.0075],g,6) for i in range(4) for j in range(6)]      # scraped: you can see where the words were
    GT_=GT.boulders;r=np.random.default_rng(sd);gr=mt((.06,.28,.02),(.24,.54,.05),9.,.35,coat=.4);rbox((0,.02,.04),(.46,.17,.07),s,None,.05);tuft(V(-.42,-.16,0),.22,sd);tuft(V(.44,-.10,0),.18,sd+1)
    if sd%2:[daisy(V(x,-.26,.10+.02*i),.05,mt((.96,.95,.92),rough=.3,coat=.5),mt((1.,.72,.10),rough=.3),V(0,-.5,1)) for i,x in enumerate((-.20,-.08,.10))]
for i,t in enumerate(('round','point','ears')):P_[f'grave{i}']=lambda i=i,t=t:stone_(t,i)
def tuft(c,h,sd=1,n=14,cs=((.06,.28,.02),(.28,.58,.06))):
    r=np.random.default_rng(sd+60);L=K.Lot(1)
    for i in range(n):a=i*2.4;d=V(cos(a),sin(a),0);e=V(-sin(a),cos(a),0);l=h*r.uniform(.7,1.15);q=r.uniform(.25,.75);L.grid(np.array([[V(*c)+d*(.02+l*q*u**1.6)+e*v*.030*(1-u)**.7*(h/.2)**.5+V(0,0,l*(u-.18*u*u*q*2)+.012*(1-abs(v))) for v in(-1,0,1)] for u in lin(0,1,6)]))
    L.done('tu',leafm(*cs).m,0,True)
@prop
def hammocks():
    w=BW();[(rl('hp',np.array([(s*1.15,0,0),(s*1.15,0,1.25)]),[.075,.062],w,14),orb((s*1.15,0,1.28),.095,GOLD())) for s in(-1,1)];hammock((-1.15,0,1.05),(1.15,0,1.05))
@prop
def oldboat():
    """the boat Mrs Nettlefold keeps ploughing up: bow and one side, coming out of the furrows"""
    o=mt((.30,.13,.05),(.56,.29,.13),7.,.7,bump=.05);r=np.random.default_rng(3)
    X,Y=lin(-1.9,1.9,90),lin(-1.25,1.25,60);hs=lambda x,y:.13*abs(sin(y*pi/.42))**.8*min(1,(1.9-abs(x))*3)*min(1,(1.25-abs(y))*3)+.16*math.exp(-((x/1.5)**2+((y)/.75)**2)**2);grid('so',np.array([[(x+.04*sin(y*9),y,hs(x,y)+.012*sin(x*31+y*17)) for y in Y] for x in X]),o,False,1);[orb((r.uniform(-1.6,1.6),s*r.uniform(.72,1.1),.08),r.uniform(.05,.10),o,(1.2,1,.7),10) for _ in range(14) for s in(-1,1)]
    tb=WOOD((.06,.20,.26),(.17,.42,.50),(.6,6,6));tr=WOOD((.50,.26,.10),(.86,.56,.28),(.6,6,6));rb=WOOD((.24,.12,.055),(.50,.28,.14));T=rot((0,1,0),-.20)@rot((1,0,0),.24);c=V(-.05,.02,.10);f=lambda u,s,q:c+T@V(1.45*u+.10*q*(u>.9),s*.62*max(.001,1-abs(u)**2.6)**.7*(.35+.65*sin(q*pi/2)),-.10+.62*q+.24*abs(u)**2.5*q)
    for s in(-1,1):
        L=K.Lot(4+s);[L.grid(np.array([[f(u,s,q0)*1.,f(u,s,q1),f(u,s,q1)-T@V(0,s*.045,0),f(u,s,q0)-T@V(0,s*.045,0)] for u in lin(-1,1,40)])[:,::(1 if s<0 else -1)],True) for q0,q1 in((.05,.36),(.32,.62),(.58,.84))];L.done('bp',tb,.006);rl('bg',np.array([f(u,s,.90) for u in lin(-1,1,30)]),[.050]*30,tr,10)
    rl('bs',smooth([f(1,1,.0),f(1,1,.55),f(1,1,1.12)],8),[.065]*8,tr,12);[rl('ri',np.array([f(u,s,q)-T@V(0,s*.06,0) for q in lin(.1,.95,8)]),[.034]*8,rb,8) for u in(-.6,-.3,0,.3,.6) for s in(-1,1)];[rl('th',np.array([f(u,-1,.66),f(u,1,.66)]),[.055]*2,tr,10) for u in(-.35,.25)]
    b=GT.smooth;q=f(.0,0,.45)+T@V(-.72,0,.10);cm=WOOD((.56,.28,.09),(.92,.60,.28));grid('cr',np.array([[q+T@V(.26*cos(a)*k,.17*sin(a)*k,z) for a in lin(0,2*pi,25)[:-1]] for k,z in((.7,.0),(.95,.10),(1.05,.26),(.95,.26),(.85,.12),(.02,.10))]),cm,True,1);orb(tuple(q+T@V(0,0,.17)),.19,mt((.90,.86,.78),(1.,.98,.92),8.,.6),(1.1,.75,.45))
@prop
def plough():
    w=BW();i_=mt((.30,.38,.50),(.66,.74,.84),5.,.16,coat=1.);rd=mt((.66,.07,.05),(.92,.18,.11),5.,.2,coat=.9);rl('pb',smooth([(-1.0,0,.46),(-.3,0,.56),(.35,0,.42)],14),[.060]*14,rd,12);[rl('ph',smooth([(.25,s*.05,.40),(.75,s*.20,.70),(1.22,s*.27,.98)],12),[.036]*12,w,10) for s in(-1,1)];rl('pr',np.array([(.80,-.20,.72),(.80,.20,.72)]),[.028]*2,w,8)
    grid('pm',np.array([[(-.20+.62*u,-.04-.26*u*(.3+v),.02+.46*v*(1-.35*u)+.03*sin(u*3)) for v in lin(0,1,9)] for u in lin(0,1,14)]),i_,False,1,.035);mesh('ps',[(-.52,-.02,.0),(-.12,-.24,.0),(-.02,.04,.0),(-.16,-.02,.20)],[[0,2,1],[0,1,3],[1,2,3],[2,0,3]],i_,False);rl('pc',np.array([(-.42,0,.50),(-.46,0,.06)]),[.030,.014],i_,8);c=V(-.92,0,.24);[tube('pw',np.array([c+V(.24*cos(a),y,.24*sin(a)) for a in lin(0,2*pi,33)[:-1]]),.036,i_,True) for y in(-.10,)];[rl('sp',np.array([c+V(0,-.10,0),c+V(.24*cos(a),-.10,.24*sin(a))]),[.018]*2,w,8) for a in lin(0,2*pi,7)[:-1]];rl('ax',np.array([c+V(0,-.14,0),c+V(0,.02,0),c+V(0,.0,.26)]),[.030]*3,i_,8)
@prop
def saltheap():
    s=mt((.86,.88,.94),(1.,1.,1.),16.,.28,coat=.6,bump=.02);x=lin(0,1,18);grid('sh',np.array([[(.62*q*cos(a)*(1+.05*sin(a*5)),.54*q*sin(a)*(1+.05*cos(a*4)),.66*(1-q**1.15)+.018*sin(a*7+q*9)) for a in lin(0,2*pi,61)[:-1]] for q in x[::-1]]),s,True,1);r=np.random.default_rng(3);L=K.Lot(2)
    for i in range(34):a=r.uniform(0,6.28);q=r.uniform(.15,1.12);u=r.uniform(.030,.062);L.box((.62*q*cos(a),.54*q*sin(a),max(u*.6,.66*(1-min(1,q)**1.15)+.01)),(u,u,u),K.eul(*r.uniform(0,1,3)),.08)
    L.done('sc',mt((.90,.94,1.),(1.,1.,1.),4.,.06,coat=1.),.008);w=BW();b=GP.IRON;a_,e_=V(.60,-.42,.02),V(-.02,.10,1.15);rl('rk',np.array([a_,e_]),[.028,.026],w,10);d=nz(a_-e_);L=K.Lot(5);L.box(a_,(.24,.030,.09),K.rz(.1));L.done('rb',w,.012)
@prop
def saltpan():
    """a shallow pool, half dried: still water, a crust, and glimmering grit"""
    s=STONE((.90,.86,.80),(1.,.98,.94));r=np.random.default_rng(5);R=lambda a:1.05+.10*sin(a*3+1)+.06*sin(a*5);L=K.Lot(3)
    for i in range(24):a=i/24*2*pi;q=R(a);L.box((q*cos(a),q*.78*sin(a),.035),(.11,.145,.075),K.rz(a+r.normal(0,.1)),.08)
    L.done('pr',s,.035);A=lin(0,2*pi,73)[:-1];grid('pw',np.array([[(R(a)*.95*q*cos(a),R(a)*.95*.78*q*sin(a),.045+.006*(1-q)) for a in A] for q in(1,.6,.01)]),mt((.18,.66,.74),(.48,.88,.90),1.3,.04,coat=1.),True);grid('pc',np.array([[((R(a)*.98-.34*q*(1+.16*sin(a*6)+.12*sin(a*11)))*cos(a),(R(a)*.98-.34*q*(1+.16*sin(a*6)+.12*sin(a*11)))*.78*sin(a),.070-.018*q) for a in A] for q in lin(0,1,4)]),mt((.88,.90,.95),(1.,1.,1.),14.,.25,coat=.7),True,1,.01)
    c=mt((.50,.30,.95),(.80,.62,1.),3.,.06,coat=1.,emit=.45);L=K.Lot(6)
    for i in range(13):a=i*2.4;q=.62*math.sqrt(i/13);b=V(q*cos(a),q*.75*sin(a),.03);h=r.uniform(.08,.20);d=V(r.normal(0,.3),r.normal(0,.3)-.15,1.);L.pole(b,b+d*h*.65,.030,.038,6);L.pole(b+d*h*.65,b+d*h,.038,.003,6)
    L.done('pg',c,.004)
def namewall(seen):
    """the wall Mr Pargeter paints every night. seen: as it is through the eyeglass"""
    w=mt((.94,.94,.95),(1.,1.,1.),2.,.10,coat=1.,bump=.004);s=STONE((.50,.46,.46),(.78,.72,.68));A=At((0,0,0));m=STUC((.72,.66,.58)) if seen else w;A.box((0,0,.90),(1.60,.17,.84),m,b=.05);L=K.Lot(3);[L.box((-1.5+.375*i,0,1.80),(.18,.25,.07),None,.03) for i in range(9)];L.done('cp',s if seen else w,.03);plinth(1.60,.17,.22,s if seen else pm((.86,.86,.87),(1.,1.,1.),.12,1.))
    if not seen:
        r=np.random.default_rng(2);[rl('dr',np.array([(x,-.185,z),(x,-.19,z-l)]),[.018,.026],w,8) for x,z,l in zip(r.uniform(-1.5,1.5,16),r.uniform(.5,1.6,16),r.uniform(.08,.3,16))];paintpot(At((1.25,-.50,0)),(.99,.99,.98),1.1);[orb((x,-.42,.0),q,w,(1.5,.8,.06),24) for x,q in((-.8,.26),(.5,.20))]
    else:
        ink=mt((.10,.055,.05),rough=.5);N=[['FAIRWEATHER','PARGETER','LARKIN','QUILL'],['NETTLEFOLD','COYLE','SALLOW','HOLLIS'],['BRAM','SEFA','ODE','TAM','ASHBY'],['WREN','MARLOW','THORNE','PELL'],['HARKER','JUDD','AMES','CORRIE'],['FENN','TOLLEY','ROOK','DANE','ISBEL']]
        for j,row in enumerate(N):
            x=-1.5
            for t in row:wd=3.0/len(row);letters(At((0,0,0)),t,(x+wd/2,-.180,1.62-.235*j),.165,ink,wd*.88);x+=wd
        [rl('fl',np.array([(x,-.20-.02*i,.05+.06*i),(x+.12,-.34,.03)]),[.03,.03],mt((.90,.20,.30),(1.,.5,.6),rough=.3,coat=.5),8) for i,x in enumerate(())];[daisy(V(x,-.34,.10),.07,mt(tuple(q*.85 for q in c),c,rough=.3,coat=.5),mt((1.,.75,.1),rough=.3),V(0,-.6,1)) for x,c in((-.9,(1.,.4,.5)),(-.75,(1.,.95,.9)),(-.62,(.5,.6,1.)),(.95,(1.,.8,.3)))]
P_['namewall']=lambda:namewall(False);P_['namewall2']=lambda:namewall(True)
@prop
def register():
    """Miss Fairweather's desk, and the book everybody signs"""
    w=WOOD((.34,.13,.05),(.68,.34,.14));L=K.Lot(2);[L.box((sx*.44,sy*.24,.42),(.052,.052,.42)) for sx in(-1,1) for sy in(-1,1)];L.box((0,0,.72),(.50,.29,.12));L.done('dl',w,.016);rbox((0,0,.87),(.58,.36,.040),w,None,.025);orb((0,-.30,.72),.030,GOLD());T=rot((1,0,0),.20);c=V(-.04,-.02,.965);pg=mt((.90,.84,.68),(1.,.97,.88),20.,.5);rbox(tuple(c),(.36,.24,.018),mt((.50,.05,.05),(.80,.12,.10),6.,.25,coat=.8),T,.012)
    for s in(-1,1):grid('pg',np.array([[c+T@V(s*(.012+.325*u),v*.22,.030+.050*sin(min(1,u*1.3)*pi*.62+.25)) for v in lin(-1,1,5)] for u in lin(0,1,12)])[::s],pg,False,1,.02);[rl('li',np.array([c+T@V(s*(.07+.23*u),.15-.055*i,.046+.050*sin(min(1,(.18+.72*u)*1.3)*pi*.62+.25)) for u in lin(0,1,6)]),[.0065]*6,INKM(),6) for i in range(6) if not(s>0 and i>2)]
    rl('wp',np.array([c+T@V(.07+.23*u,-.015,.050+.050*sin(min(1,(.18+.72*u)*1.3)*pi*.62+.25)) for u in lin(0,1,6)]),[.019]*6,mt((1.,1.,1.),rough=.06,coat=1.),8);orb((.46,.14,.95),.062,mt((.03,.06,.22),(.08,.16,.42),4.,.06,coat=1.),(1,1,.9));rl('qu',smooth([(.46,.14,.98),(.50,.17,1.18),(.60,.18,1.40)],12),np.array([.007,.009,.011,.020,.030,.036,.037,.034,.028,.021,.012,.004]),mt((.20,.52,.92),(.60,.82,1.),18.,.3,coat=.6),12,.35)
    b=V(-.46,.16,.915);orb(tuple(b),.11,mt((.90,.90,.92),(1.,1.,1.),4.,.1,coat=1.),(1,1,.12));orb(tuple(b+V(0,0,.050)),.080,mt((.72,.36,.10),(.96,.62,.26),6.,.3,coat=.6),(1,1,.75));[orb(tuple(b+V(.03*cos(a),.03*sin(a),.108)),.010,mt((1.,.96,.9),rough=.3),seg=6) for a in lin(0,6.28,6)[:-1]]
@prop
def bathingcart():
    """a changing room on wheels"""
    A=WOOD((.10,.36,.64),(.28,.62,.92),(5,5,.6));w=WHITE();hx,hy,Z=.62,.80,.62;O=At((0,0,0));O.box((0,0,Z+.72),(hx,hy,.70),A,b=.03);L=K.Lot(2)
    for c_,a,hw in(((0,-hy,0),0,hx),((hx,0,0),pi/2,hy),((-hx,0,0),-pi/2,hy)):q=O.go(*c_,a=a);n=round(hw*2/.16);[q.lb(L,(-hw+(k+.5)*2*hw/n,-.02,Z+.72),(hw/n*.92,.030,.69),None) for k in range(n)]
    L.done('bb',A,.012);corner(hx,hy,Z,Z+1.42,w,.05);gable(O,hx,hy,Z+1.42,.50,TILE(*RED),A,ov=.14,bm=w,side=False);F=O.go(0,-hy-.03,Z+.04);door(F,.27,1.06,((.86,.85,.80),(1.,.99,.95)),w,lite=False,step=False);O.box((0,-hy-.18,Z-.02),(hx,.20,.045),BW(),b=.02);[O.box((0,-hy-.36-.16*i,Z-.20-.20*i),(.30,.10,.030),BW(),b=.015) for i in range(2)];window(At((hx,0,Z+.82),pi/2),.17,.20,w,None,None,sill=False)
    for sx in(-1,1):
        for y in(-.48,.48):c=V(sx*(hx+.12),y,.34);tube('wh',np.array([c+V(0,.32*cos(a),.32*sin(a)) for a in lin(0,2*pi,33)[:-1]]),.050,mt((.74,.08,.06),(.95,.20,.14),5.,.18,coat=1.),True);[rl('sp',np.array([c,c+V(0,.32*cos(a),.32*sin(a))]),[.026]*2,w,8) for a in lin(0,2*pi,9)[:-1]];orb(tuple(c),.075,GOLD())
    [rl('ax',np.array([(-hx-.1,y,.34),(hx+.1,y,.34)]),[.045]*2,IRON(),10) for y in(-.48,.48)];[O.box((sx*.45,0,.50),(.05,.72,.07),BW(),b=.02) for sx in(-1,1)]
@prop
def icecart():
    """buns and lemonade, off a barrow"""
    w=WHITE();c=mt((.96,.50,.60),(1.,.70,.76),3.,.2,coat=.9);rbox((0,0,.66),(.62,.36,.26),c,None,.06);rbox((0,0,.94),(.68,.42,.040),BW(),None,.02);[rl('po',np.array([(sx*.58,sy*.32,.94),(sx*.58,sy*.32,1.86)]),[.030]*2,w,10) for sx in(-1,1) for sy in(-1,1)];A=At((0,.40,0));awning(A,.74,.84,1.95,((.74,.08,.06),(.95,.20,.14)),CRM,.10,8,posts=False);letters(At((0,-.365,0)),'BUNS',(0,0,.68),.28,mt((1.,.99,.95),rough=.25,coat=.7),1.);b=mt((.72,.36,.10),(.96,.62,.26),6.,.3,coat=.6);[orb((-.42+.17*(i%4),-.18+.17*(i//4),1.02+.0),.085,b,(1,1,.8),14) for i in range(8)];[orb((-.335+.17*(i%3),-.10,1.12),.085,b,(1,1,.8),14) for i in range(3)]
    gl=mt((.95,.80,.20),(1.,.92,.46),2.,.04,coat=1.,emit=.1);orb((.40,-.02,1.11),.14,gl,(1,1,1.1));rl('nk',np.array([(.40,-.02,1.22),(.40,-.02,1.32)]),[.055,.060],w,12)
    for s in(-1,1):q=V(s*.66,.02,.34);tube('wh',np.array([q+V(0,.32*cos(a),.32*sin(a)) for a in lin(0,2*pi,33)[:-1]]),.046,mt((1.,.74,.14),(1.,.86,.30),5.,.18,coat=1.),True);[rl('sp',np.array([q,q+V(0,.32*cos(a),.32*sin(a))]),[.024]*2,w,8) for a in lin(0,2*pi,9)[:-1]];orb(tuple(q),.07,GOLD());rl('hd',smooth([(s*.50,.34,.62),(s*.50,.70,.70),(s*.50,1.0,.78)],8),[.034]*8,BW(),10)
# ------------------------------------------------------------------ things that grow
def gorse(s,sd):
    """spines of dark green, smothered in yellow"""
    r=np.random.default_rng(sd);L=K.Lot(1);C=[((0,0,.34),.46),((.36,-.10,.22),.32),((-.34,.02,.24),.34),((.08,.28,.26),.34)];y=mt((1.,.62,.02),(1.,.82,.14),5.,.25,coat=.7)
    for c,q in C:
        c=V(*c)*s;q*=s;orb(tuple(c),q*.84,mt((.015,.09,.012),rough=.8),(1,1,.9),20);n=int(230*(q/.4)**2);i=np.arange(n)+.5;ph=np.arccos(1-i/n*1.45);th=i*2.39996
        for a,b in zip(th,ph):d=V(cos(a)*sin(b),sin(a)*sin(b),cos(b));p=c+d*q*.80*V(1,1,.92);e=nz(np.cross(d,V(.1,.2,1.)));L.grid(np.array([[p+d*q*.42*u+e*v*.032*s*(1-u)**.8 for v in(-1,0,1)] for u in lin(0,1,4)]))
        for k in range(int(60*(q/.4)**2)):a=k*2.4+r.normal(0,.2);b=math.acos(1-(k+.5)/int(60*(q/.4)**2)*1.25);d=V(cos(a)*sin(b),sin(a)*sin(b),cos(b));p=c+d*q*1.10*V(1,1,.92);orb(tuple(p),.052*s,y,(1,1,.8),10);orb(tuple(p+V(.030,-.02,.030)*s),.036*s,y,seg=8)
    L.done('gs',leafm((.02,.17,.02),(.11,.38,.045)).m,0,True);return 1.
def wheat(s,sd,n=46):
    """a standing clump of wheat"""
    r=np.random.default_rng(sd);g=mt((.82,.50,.08),(1.,.76,.24),7.,.28,coat=.6);st=mt((.70,.52,.12),(.96,.80,.32),9.,.4,coat=.3);L=K.Lot(1)
    for i in range(n):
        a=i*2.4;q=.52*s*math.sqrt((i+.5)/n);b=V(q*cos(a),q*.80*sin(a),0);h=s*r.uniform(.80,1.02);ln=V(.10*cos(a)+.06,.08*sin(a)-.05,0)*s;t=b+ln+V(0,0,h);rl('st',np.array([b,(b+t)/2-V(0,0,-.02),t]),[.014*s]*3,st,6);d=nz(ln*1.6+V(0,0,.34*s))
        for j in range(6):
            p=t+d*(.040*j)*s*1.15
            for k in(-1,1):orb(tuple(p+V(k*.026*(1-.08*j),0,0)*s),.027*s,g,(.85,.85,1.5),8)
        orb(tuple(t+d*.285*s),.025*s,g,(.8,.8,1.6),8);[rl('aw',np.array([t+d*.14*s,t+d*.30*s+V(k*.05,0,.08)*s]),[.005,.002],g,5) for k in(-1,1)]
        if i%2:e=V(-sin(a),cos(a),0);o=V(cos(a),sin(a),0);L.grid(np.array([[b+o*.24*s*u+e*v*.022*s*(1-u)+V(0,0,(.55*u-.34*u**2.4)*s) for v in(-1,0,1)] for u in lin(0,1,6)]))
    L.done('wl',leafm((.44,.46,.06),(.84,.74,.18)).m,0,True);return 1.
def thrift(s,sd):
    """sea pinks: a cushion of green with round pink heads"""
    r=np.random.default_rng(sd);tuft(V(0,0,0),.20*s,sd,44,((.05,.27,.10),(.22,.52,.20)));tuft(V(.18*s,-.05,0),.15*s,sd+1,26,((.05,.27,.10),(.22,.52,.20)));tuft(V(-.19*s,.02,0),.16*s,sd+2,26,((.05,.27,.10),(.22,.52,.20)));m=mt((.92,.26,.50),(1.,.56,.74),5.,.3,coat=.6);st=mt((.24,.46,.12),(.46,.64,.22),rough=.4)
    for i in range(15):
        a=i*2.4;q=.30*s*math.sqrt((i+.5)/15);h=s*r.uniform(.26,.44);b=V(q*.6*cos(a),q*.5*sin(a),.03);t=V(q*1.15*cos(a),q*.95*sin(a),h);rl('s',np.array([b,t]),[.011*s]*2,st,6);orb(tuple(t),.050*s,m,(1,1,.85),12);[orb(tuple(t+V(.040*cos(b_),.040*sin(b_),.018)*s),.026*s,m,seg=8) for b_ in lin(0,2*pi,7)[:-1]];orb(tuple(t+V(0,0,.045*s)),.026*s,m,seg=8)
    return 1.
def seaholly(s,sd):
    """blue-silver leaves with points on, and blue heads"""
    r=np.random.default_rng(sd);L=K.Lot(1);b=mt((.16,.28,.72),(.42,.58,.98),5.,.2,coat=.8);st=mt((.22,.40,.58),(.42,.60,.76),rough=.3,coat=.5)
    def leaf(p,d,l,w):
        d=nz(d);e=nz(np.cross(d,V(0,0,1.)+d*.01));n=np.cross(e,d);u=lin(0,1,13);L.grid(np.array([[p+d*l*t+e*v*w*(sin(min(1,t+.10)*pi*.93)*(1 if k%2 else .58))+n*(.10*l*(1-abs(v))*1.-.0)-V(0,0,.25*l*t*t) for v in(-1,-.45,0,.45,1)] for k,t in enumerate(u)]))
    for i in range(16):a=i*2.4;leaf(V(0,0,.05),V(cos(a),sin(a),.30+.55*(i/16)),.40*s*(1-.3*i/16),.15*s)
    for i in range(7):
        a=i*2.4+.4;q=.20*s*math.sqrt((i+.3)/7);h=s*r.uniform(.42,.64);t=V(q*1.5*cos(a),q*1.3*sin(a)-.02,h);rl('s',np.array([(0,0,.05),t*V(.6,.6,.55),t]),[.016*s]*3,st,8);[leaf(t-V(0,0,.02),V(cos(c),sin(c),.38),.15*s,.045*s) for c in lin(0,2*pi,8)[:-1]];orb(tuple(t+V(0,0,.055*s)),.070*s,b,(1,1,1.2),14);[orb(tuple(t+V(.060*cos(c)*cos(e),.060*sin(c)*cos(e),.055+.075*sin(e))*s),.014*s,mt((.70,.80,1.),rough=.2,coat=.8),seg=6) for e in(.2,.8) for c in lin(e,e+2*pi,8)[:-1]]
    L.done('hl',leafm((.24,.46,.54),(.56,.76,.80)).m,0,True);return 1.
def tamarisk(s,sd):
    """leans away from the sea, all pink feathers"""
    r=np.random.default_rng(sd);B=mt((.24,.085,.045),(.52,.24,.13),6.,.38,coat=.4,st=(5,5,.7),bump=.03);T_=smooth([(0,0,-.05),(.10*s,0,.50*s),(.36*s,.02,1.00*s),(.52*s,.02,1.42*s)],20);rl('tk',T_,lin(.15*s,.085*s,20),B,16);[rl('br',smooth([T_[10+k],T_[10+k]+V(*d)*.5*s+V(0,0,.12),T_[10+k]+V(*d)*s],10),lin(.075*s,.035*s,10),B,10) for k,d in((0,(-.42,-.10,.46)),(4,(.50,-.22,.20)),(6,(.10,.34,.40)))]
    L=K.Lot(1);M=K.Lot(2)
    for c,q in(((.50,0,1.80),.50),((-.02,-.10,1.66),.38),((.98,-.14,1.50),.38),((.48,-.40,1.50),.36),((.50,.38,1.62),.36)):c=tuple(V(*c)*s);orb(c,q*.84*s,mt((.30,.10,.14),rough=.8),(1,1,.82));ball(L,c,q*s,int(330*(q/.4)**2),.17*s,r,.84,.95,.20,-.45);ball(M,c,q*1.03*s,int(90*(q/.4)**2),.17*s,r,.84,.95,.18,-.45)
    L.done('tp',leafm((.86,.28,.46),(1.,.62,.72)).m,0,True);M.done('tg',leafm((.18,.44,.20),(.44,.66,.36)).m,0,True);return 1.
def samphire(s,sd):
    """salt-marsh samphire: fat jointed green fingers, red at the tips"""
    r=np.random.default_rng(sd);g=mt((.08,.40,.10),(.28,.66,.22),6.,.10,coat=1.);rd=mt((.76,.10,.10),(.98,.32,.20),6.,.10,coat=1.)
    for i in range(13):
        a=i*2.4;q=.24*s*math.sqrt(i/13);p=V(q*cos(a),q*.8*sin(a),0);d=nz(V(.35*cos(a),.3*sin(a)-.05,1.));h=int(4+2*(1-q/.3))
        for j in range(h):
            orb(tuple(p+d*.072*j*s+V(0,0,.03)),.041*s*(1-.05*j),g if j<h-1 else rd,(1,1,1.25),12)
            if j in(1,2,3) and (i+j)%2:
                e=nz(d*.7+V(cos(a+j*2),sin(a+j*2),0)*.9);[orb(tuple(p+d*.072*j*s+e*.060*(k+1)*s+V(0,0,.03)),.032*s,g if k<2 else rd,(1,1,1.15),10) for k in range(3)]
    return 1.
CHALK=((.72,.72,.74),(.99,.97,.93));Q_={}
for i,(s,sd) in enumerate(((1.,3),(1.2,9))):
    Q_[f'gorse{i}']=lambda s=s,sd=sd:gorse(s,sd);Q_[f'wheat{i}']=lambda s=s,sd=sd:wheat(s*1.05,sd);Q_[f'thrift{i}']=lambda s=s,sd=sd:thrift(s*1.15,sd);Q_[f'seaholly{i}']=lambda s=s,sd=sd:seaholly(s,sd);Q_[f'tamarisk{i}']=lambda s=s,sd=sd:tamarisk(s,sd);Q_[f'samphire{i}']=lambda s=s,sd=sd:samphire(s*1.1,sd)
Q_['chalk0']=lambda:(rk((0,.10,0),(1.05,1.,1.15),18,.20,CHALK),rk((.52,-.34,0),.55,25,.05,CHALK,.5),rk((-.50,-.30,0),.42,18,.05,CHALK,2.2),1.)[3]
Q_['chalk1']=lambda:(rk((0,0,0),(.80,.75,1.9),18,.16,CHALK,.7),rk((.44,-.20,0),(.55,.5,.8),7,.05,CHALK),1.)[2]
Q_['chalk2']=lambda:(rk((0,0,0),(1.2,1.,.80),25,.22,CHALK,.3),1.)[1]
T=dict(P_)|Q_
if __name__=='__main__':main(T,(560,560),((-pi/4,''),) if sys.argv[1]!='one' else ((-pi/4,''),(pi/4,'b')) if 'two' in os.environ.get('ROT','') else ((-pi/4,''),))
