# chunky things for the new look: chests, crates, barrels, a stump, a tent, and the tools in her hand
from gloss import *;import moves as MV,kit3d as K
def wd(a=(.34,.145,.050),b=(.74,.39,.16),al=(.8,6,6)):return mt(a,b,4.,.30,coat=.75,st=al,bump=.018)
GOLD=lambda:mt((.88,.47,.035),(1.,.74,.12),4.,.16,coat=1.);IRON=lambda:mt((.20,.24,.32),(.38,.44,.54),5.,.28,coat=.7)
def chest(op,strong=False):
    w,d,h=.43,.29,.34;W_=wd() if not strong else mt((.12,.20,.34),(.24,.36,.54),4.,.28,coat=.8);G=GOLD() if not strong else metal('sil',(.80,.86,.95),.18);L=K.Lot(1);M=K.Lot(2)
    for i in range(3):L.box((0,-d+.02,(i+.5)/3*h),(w,.035,h/6*.97));L.box((0,d-.02,(i+.5)/3*h),(w,.035,h/6*.97));[L.box((s*(w-.02),0,(i+.5)/3*h),(.035,d-.02,h/6*.97)) for s in(-1,1)]
    L.box((0,0,.03),(w*.95,d*.9,.03));R=K.eul(1.35,0,0) if op else np.eye(3);pv=V(0,d-.01,h);T=lambda P:(np.asarray(P,float)-V(0,d-.01,0))@R.T+pv;A=lin(0,pi,19)
    arc=lambda x,q,z=.0:[(x,-cos(a)*(d+q),sin(a)*(d+q)*.92+z) for a in A]
    for i in range(3):x0,x1=-w+i*2*w/3+.006,-w+(i+1)*2*w/3-.006;grid('lid',np.array([T(arc(x0,-.02)),T(arc(x0+.01,.004)),T(arc(x1-.01,.004)),T(arc(x1,-.02))]),W_,False,1,0)
    for s in(-1,1):P=T([(s*(w-.012),0,0)]+arc(s*(w-.012),-.006));mesh('cap',P.tolist(),[[0,i,i+1] for i in range(1,19)],W_,False)
    for x in(-.28,.28):
        grid('st',np.array([T(arc(x-.045,.006)),T(arc(x-.040,.026)),T(arc(x+.040,.026)),T(arc(x+.045,.006))]),G,False,1,0);[M.box((x,s*(d+.018),h/2),(.045,.014,h/2)) for s in(-1,1)]
    for s in(-1,1):[M.box((s*(w+.004),t*(d-.035),h/2),(.022,.045,h/2)) for t in(-1,1)]
    if not op:M.box((0,-d-.030,h-.01),(.085,.030,.085));orb((0,-d-.062,h+.0),.026,mt((.05,.025,.02),rough=.4),(1,.5,1));[orb((x,-d-.035,z),.018,G,seg=10) for x in(-.28,.28) for z in(.06,.27)]
    else:
        r=np.random.default_rng(3);orb((0,0,h-.10),.30,G,(1.25,.80,.55))
        for _ in range(70):x,y=r.uniform(-.34,.34),r.uniform(-.20,.20);z=h+.055*(1-(x/.36)**2)*(1-(y/.24)**2)+.02;t=r.normal(0,.35,2);o=cylm('coin',(x,y,z),(x+t[0]*.02,y+t[1]*.02,z+.02),.052,G,16)
        [orb((x,y,h+.10),.050,mt(c,rough=.06,coat=1.),seg=6) for x,y,c in((-.16,-.10,(.90,.04,.12)),(.18,-.06,(.05,.55,.90)),(.02,.06,(.10,.75,.30)))]
    L.done('b',W_,.018);M.done('m',G,.012);return 1.
def crate(p=None,hh=.33):
    two=p is not None and p[3]
    def one(c,h,a):
        R=K.rz(a);L=K.Lot(3);D=K.Lot(4);f=lambda x,y,z:V(*c)+R@V(x,y,z);L.box(f(0,0,h),(h*.94,)*3,R)
        for i in range(3):
            z=(i+.5)/3*2*h
            for s in(-1,1):L.box(f(0,s*h*.95,z),(h*.96,.025,h/3*.95),R);L.box(f(s*h*.95,0,z),(.025,h*.96,h/3*.95),R)
            L.box(f((-1+(i+.5)/3*2)*h*.97,0,2*h-.01),(h/3*.95,h*.96,.025),R)
        k=h/.33
        for a_ in(-1,1):
            for b_ in(-1,1):D.box(f(a_*h,b_*h,h),(.062*k,.062*k,h*1.05),R)
        for s in(-1,1):
            for z in(.06*k,2*h-.06*k):D.box(f(0,s*h*1.01,z),(h*.95,.032,.060*k),R);D.box(f(s*h*1.01,0,z),(.032,h*.95,.060*k),R)
            D.beam(f(-h*.82,s*h*1.0,.12),f(h*.82,s*h*1.0,2*h-.12),.026,.050)
        L.done('b',wd((.50,.26,.095),(.90,.58,.27)),.016);D.done('d',wd((.24,.095,.035),(.52,.24,.090)),.018)
    one((0,0,0),hh,0.);two and one((.05,0,hh*2+.03),.25,.4)
def barrel_(p=None):
    n=12;L=K.Lot(5)
    for i in range(n):
        a=i/n*2*pi;u=lin(0,1,10);rr=.255+.085*np.sin(u*pi);w=pi/n*.95;L.grid(np.array([[(cos(a+k*w)*(q+t),sin(a+k*w)*(q+t),z*.74) for k,t in((-1,-.016),(-.6,.004),(.6,.004),(1,-.016),(1,-.05),(-1,-.05))] for z,q in zip(u,rr)]),True)
    L.done('s',wd((.36,.14,.045),(.78,.38,.14),(6,6,.8)),.004,True);g=IRON();a=lin(0,2*pi,41)[:-1];[tube('h',np.array([(q*cos(t),q*sin(t),z) for t in a]),.030,g,True) for z,q in((.10,.300),(.64,.300))];[tube('h',np.array([(q*cos(t),q*sin(t),z) for t in a]),.024,g,True) for z,q in((.27,.337),(.47,.337))];cylm('lid',(0,0,.66),(0,0,.705),.245,wd((.50,.26,.095),(.88,.55,.25)),32);tube('rim',np.array([(.252*cos(t),.252*sin(t),.735) for t in a]),.024,wd(),True)
def stump():
    m=mt((.20,.085,.032),(.50,.25,.105),6.,.35,coat=.5,st=(5,5,.7),bump=.03);P=[(cap((0,0,0),(0,0,.24),.235,.205),(1,1,1),.01)]+[(cap((.16*cos(a),.16*sin(a),.10),(.37*cos(a),.37*sin(a),.0),.10,.045),(1,1,1),.05) for a in lin(.4,6.68,6)[:-1]]
    th=lin(0,2*pi,41)[:-1];grid('bark',np.array([[((q*(1+.09*max(0,cos(a*5+.4))*(1-k)**2*3.2))*cos(a),(q*(1+.09*max(0,cos(a*5+.4))*(1-k)**2*3.2))*sin(a),k*.34-.02) for a in th] for k,q in((0,.33),(.2,.285),(.5,.25),(.85,.245),(1,.235))]),m,True,1)
    cylm('top',(0,0,.28),(0,0,.335),.228,mt((.90,.62,.32),(.98,.76,.45),4.,.3,coat=.6),40);r_=mt((.62,.33,.12),rough=.4);[tube('ring',np.array([(q*cos(a)*1.02,q*sin(a),.337) for a in th]),.009,r_,True) for q in(.05,.105,.16)];tube('rim',np.array([(.232*cos(a),.232*sin(a),.325) for a in th]),.022,m,True);return 1.
def tent(p=None):
    b=1.0;c1=mt((.80,.40,.05),(1.,.64,.14),6.,.4,coat=.35);c2=mt((.90,.86,.76),(1.,.97,.90),6.,.4,coat=.35);n=7
    for i in range(n):
        y0,y1=-b+2*b*i/n,-b+2*b*(i+1)/n
        for s in(-1,1):grid('t',np.array([[(s*(1.12*w+.06*w*sin(w*3)),y0+(y1-y0)*q,1.48*(1-w)-.07*sin(w*pi)-.03*sin((i+q)/n*pi)) for q in(0,.33,.66,1)] for w in lin(0,1,14)]),c1 if i%2 else c2,False,1,.05)
    m=wd((.28,.11,.04),(.60,.29,.11));cylm('r',(0,-b-.16,1.49),(0,b+.16,1.49),.055,m,14);[orb((0,y,1.49),.085,GOLD()) for y in(-b-.17,b+.17)];[cylm('p',(0,y,0),(0,y,1.47),.055,m,14) for y in(-b-.03,b+.03)];mesh('back',[(-1.1,b*.97,0),(1.1,b*.97,0),(0,b*.97,1.42)],[[0,1,2]],c2,False);mesh('in',[(-1.08,-b*.80,0),(1.08,-b*.80,0),(0,-b*.80,1.42)],[[0,1,2]],mt((.10,.045,.05),rough=.9),False)
    for s in(-1,1):grid('f',np.array([[(s*(1.10-.62*q*(1-w)**.8)*(1-w),-b-.02-.05*sin(q*9)*(1-w),1.42*w) for q in lin(0,1,12)] for w in lin(0,.98,10)]),c1,False,1,.035)
    rp=mt((.62,.42,.20),(.90,.70,.40),12.,.5)
    for s in(-1,1):
        for y in(-.85,.85):P=V(s*1.50,y*1.12,0);cylm('pg',P-V(0,0,.05),P+V(s*.05,0,.20),.040,m,10);tube('rp',np.array([(s*.80,y,.46),tuple((V(s*.80,y,.46)+P)/2+V(0,0,-.01)),tuple(P+V(s*.03,0,.13))]),.022,rp)
def own(f):
    def g(*a,**k):      # already in the new paint
        had=set(bpy.data.materials);r=f(*a,**k)
        for m in set(bpy.data.materials)-had:m['up']=1
        return r
    return g
K.crate=own(crate);K.barrel_=own(barrel_);K.tent=own(tent)
T=dict(stump=stump,chest=lambda:chest(0),chestx=lambda:chest(1),strong=lambda:(chest(0,True),1.14)[1],strongx=lambda:(chest(1,True),1.14)[1],tent=lambda:tent(),crate=lambda:crate([100,43,0,1,0,0,0]),barrel=lambda:barrel_())
# ---- what's in her hand: thicker, brighter, and easy to tell apart from across a field
def rod_(T,a,b,r,m,r2=None,n=14):a,b=T([a])[0],T([b])[0];return cylm('tool',a,b,r,m,n,r2)
ball_=lambda T,c,r,m,sq=(1,1,1):orb(tuple(T([c])[0]),r,m,sq,16)
ST=lambda:mt((.62,.72,.84),(.90,.95,1.),4.,.12,coat=1.)
def hand():return wd((.34,.145,.050),(.78,.42,.17),(6,6,.8))
def axe(T):rod_(T,(0,0,-.32),(0,0,.46),.030,hand());ball_(T,(0,0,-.33),.040,GOLD());MV.plate(T,[(-.085,.455),(.05,.445),(.14,.475),(.235,.60),(.285,.50),(.30,.39),(.285,.28),(.235,.18),(.14,.315),(.05,.335),(-.085,.325)],.036,ST());[rod_(T,(0,0,z),(0,0,z+.035),.046,GOLD()) for z in(.265,.465)]
def pick(T):
    rod_(T,(0,0,-.32),(0,0,.42),.030,hand());ball_(T,(0,0,-.33),.040,GOLD());m=ST();u=lin(-1,1,15);P=T([(0,.34*a,.44-.15*a*a) for a in u]);limb('pk',P,.050*(1-np.abs(u)**2.2)+.006,m,12);rod_(T,(0,0,.37),(0,0,.49),.058,mt((.20,.24,.32),(.38,.44,.54),5.,.28,coat=.7))
def fish(T):
    m=hand();rod_(T,(0,0,-.26),(0,0,.12),.030,mt((.55,.05,.035),(.86,.13,.07),5.,.25,coat=.8));g=GOLD();rod_(T,(-.05,.055,-.02),(.05,.055,-.02),.058,g);rod_(T,(.05,.055,-.02),(.085,.055,-.02),.018,g);ball_(T,(.09,.085,-.02),.022,mt((.55,.05,.035),rough=.3));P=T([(0,.02*(z-.1)+.14*max(0,z-.3)**2,z) for z in lin(.10,.80,12)]);limb('rd',P,lin(.022,.010,12),m,10);[rod_(T,(0,0,z),(0,0,z+.022),.027,g) for z in(.11,.32,.52)]
    w=mt((1.,1.,1.),emit=.5);tube('ln',T([(0,.055,.0),(0,.065,.30),(0,.060,.78)]),.0045,w)
def sword(T):
    u=lin(0,1,14);bk=[(-.020-.090*a**2,.055+.56*a) for a in u];ed=[(.050+.030*sin(a*2.6)-.120*a**2.2,.055+.54*a) for a in u[::-1]];MV.plate(T,[(-y,z) for y,z in bk]+[(-y,z) for y,z in ed],.020,ST());m=GOLD();rod_(T,(0,0,-.08),(0,0,.05),.024,mt((.10,.05,.20),(.20,.10,.34),8.,.35));rod_(T,(0,-.075,.05),(0,.085,.05),.022,m);ball_(T,(0,0,-.10),.036,m);a=lin(0,pi,14);tube('guard',T([(0,.03+.065*sin(x),.05-.14*(x/pi)) for x in a]),.015,m)
def knife(T):MV.plate(T,[(-.026,.04),(.034,.04),(.038,.18),(0,.32),(-.026,.19)],.016,ST());rod_(T,(0,0,-.07),(0,0,.045),.024,hand());rod_(T,(0,0,.03),(0,0,.05),.034,GOLD())
def pistol(T):g=GOLD();h=hand();rod_(T,(0,-.01,-.07),(0,.02,.05),.032,h);ball_(T,(0,-.012,-.085),.040,g);rod_(T,(0,-.03,.060),(0,.20,.080),.034,h);rod_(T,(0,.02,.10),(0,.36,.108),.028,IRON());rod_(T,(0,.33,.108),(0,.385,.108),.036,g,.046);ball_(T,(0,-.04,.125),.024,g)
def xbow(T,drawn=1.):
    d=hand();rod_(T,(0,-.01,-.07),(0,.01,.04),.028,d);P=[(-.034,-.20,.02),(.034,-.20,.02),(.032,.40,.045),(-.032,.40,.045),(-.038,-.22,.11),(.038,-.22,.11),(.032,.40,.10),(-.032,.40,.10)];mesh('stock',T(P).tolist(),[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],d,False);a=lin(-1,1,17);limb('prod',T([(.33*x,.40-.11*x*x,.085) for x in a]),.026-.010*np.abs(a),mt((.55,.05,.035),(.86,.13,.07),5.,.25,coat=.8),12);[ball_(T,(s*.335,.285,.085),.024,GOLD()) for s in(-1,1)];tube('string',T([(-.33,.29,.088),(0,.29-.21*drawn,.11),(.33,.29,.088)]),.008,mt((1.,.95,.80),rough=.5))
    if drawn>.5:rod_(T,(0,.08,.12),(0,.46,.112),.012,d);rod_(T,(0,.46,.112),(0,.53,.112),.022,ST(),.001)
MV.TOOLS.update(axe=axe,pick=pick,rod=fish,sword=sword,knife=knife,pistol=pistol,xbow=xbow,xbow0=lambda T:xbow(T,0.),cutlass=sword)
