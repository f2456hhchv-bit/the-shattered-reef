# everything the player does, as poses: legs, spine, two hands and what is in them.   faces -y, left hand is +x, ground is z=-.82
import sys;from world2d import *;import crew as W
J_=lambda r,b:r.at(b,r.h[b])      # where a joint is now
V3=lambda *a:np.array(a,float)
def nz(a):a=np.asarray(a,float);return a/np.linalg.norm(a)
def keys(tab,x):
    xs=[k[0] for k in tab];return [np.array([np.interp(x,xs,[np.ravel(k[i])[j] for k in tab]) for j in range(len(np.ravel(tab[0][i])))]) for i in range(1,len(tab[0]))]
class Pose:
    def __init__(s,legL,legR,lean=.05,twist=0.,R=None,L=None,head=(0.,.06,0.),skirt=0.,tool=None,two=0.,curlR=(1.05,1.45,.95),curlL=(.45,.55,.40),wind=.1,roll=0.,low=0.):s.__dict__.update({k:v for k,v in locals().items() if k!='s'})
    def __call__(s,r,t):
        for sd,(hip,knee,sp) in(('L',s.legL),('R',s.legR)):
            g=1 if sd=='L' else -1;r.turn('upperleg01.'+sd,rig.rot((0,1,0),-sp*g)@rig.rot((1,0,0),hip));r.turn('lowerleg01.'+sd,rig.rot((1,0,0),knee));r.turn('foot.'+sd,rig.rot((1,0,0),-(hip+knee)*.9 if s.low==0 else s.low))
        r.turn('spine05',rig.rot((0,0,1),s.twist*.5)@rig.rot((1,0,0),s.lean*.6));r.turn('spine02',rig.rot((0,0,1),s.twist*.6)@rig.rot((0,1,0),s.roll))
        r.solve();s.held=None
        for sd,h in(('R',s.R),('L',s.L)):
            if h is None:continue
            g=1 if sd=='L' else -1
            if h[0]=='grip':s.grip(r,sd,h[1],nz(h[2]),h[3] if len(h)>3 else None)
            elif h[0]=='on':s.grip(r,sd,s.held[0]+s.held[1]@V3(*h[1]),s.held[1]@nz(h[2]),None)
            else:_,pos,fwd,palm=h[:4];r.arm(sd,pos,h[5] if len(h)>5 else (g*.62,.42,.20));r.hand(sd,fwd,palm,h[4] if len(h)>4 else s.curlL,.5)
    def grip(s,r,sd,g,u,pole):
        q=1 if sd=='L' else -1;w=np.asarray(g,float);tgt=w-V3(0,-.06,0)
        for _ in range(3):
            r.arm(sd,tgt,pole if pole is not None else (q*.60,.25,.02));E=J_(r,f'lowerarm01.{sd}');Wr=J_(r,f'wrist.{sd}');fd=nz(Wr-E);f=fd-u*(fd@u);f=nz(f) if np.linalg.norm(f)>.25 else nz(V3(0,-1,0)-u*(-u[1]));n=np.cross(u,f)*(1 if sd=='R' else -1);tgt=w-f*.085-n*.030
        r.hand(sd,f,n,s.curlR,1.)
        r.solve();wr=J_(r,f'wrist.{sd}')
        if sd=='R':s.held=(wr+f*.085+n*.030,np.stack([n,f,u],1))
    def kit(s,r):
        if not s.tool or s.held is None:return
        g,M=s.held;TOOLS[s.tool](lambda P:np.asarray(P,float)@M.T+g)
        s.grips=(g,M)
# ---------- what she holds. local axes: x across, y the way the knuckles point, z along the handle toward the thumb
def rod_(T,a,b,r,m,r2=None,n=14):a,b=T([a])[0],T([b])[0];return cylm('tool',a,b,r,m,n,r2)
def plate(T,out,th,m,nm='blade'):
    """a flat shape drawn in y,z, thick in the middle and thin at its edge"""
    c=np.mean(out,0);k=len(out);P=[(0,y,z) for y,z in out];I=[(c[0]+(y-c[0])*.55,c[1]+(z-c[1])*.55) for y,z in out];V=P+[(th,y,z) for y,z in I]+[(-th,y,z) for y,z in I];F=[[i,(i+1)%k,k+(i+1)%k,k+i] for i in range(k)]+[[(i+1)%k,i,2*k+i,2*k+(i+1)%k] for i in range(k)]+[[k+i for i in range(k)],[2*k+i for i in range(k)][::-1]];return mesh(nm,T(V).tolist(),F,m,False)
steel=lambda:metal('steel',(.62,.67,.72),.30);iron_=lambda:metal('iron',(.20,.21,.23),.5);brass_=lambda:metal('brass',(.70,.45,.16),.35);ash=lambda:wood('ash',(.10,.052,.022),(.30,.175,.085));dark=lambda:wood('dark',(.045,.020,.010),(.14,.070,.034))
def axe(T):rod_(T,(0,0,-.30),(0,0,.42),.019,ash());plate(T,[(-.045,.43),(.05,.43),(.17,.50),(.205,.38),(.17,.25),(.05,.33),(-.045,.33)],.022,steel())
def pick(T):
    rod_(T,(0,0,-.30),(0,0,.42),.019,ash());u=np.linspace(-1,1,15);top=[(.27*a,.43-.11*a*a) for a in u];bot=[(.27*a*.96,.375-.125*a*a) for a in u[::-1]];m=steel()
    for sg in(-1,1):mesh('pk',T([(sg*.020*(1-abs(a)*.7),y,z) for a,(y,z) in zip(u,top)]+[(sg*.020*(1-abs(a)*.7),y,z) for a,(y,z) in zip(u[::-1],bot)][::-1]).tolist(),[[i,i+1,16+i,15+i] for i in range(14)],m,False)
    L=[];k=15
    for a,(y,z) in zip(u,top):L+=[(-.02*(1-abs(a)*.7),y,z),(.02*(1-abs(a)*.7),y,z)]
    mesh('pk',T(L).tolist(),[[2*i,2*i+1,2*i+3,2*i+2] for i in range(k-1)],m,False);rod_(T,(0,-.005,.345),(0,-.005,.445),.034,iron_())
def fish(T):
    rod_(T,(0,0,-.24),(0,0,.16),.018,dark());rod_(T,(0,0,.16),(0,0,.68),.012,ash(),.005);rod_(T,(-.03,.035,-.08),(.03,.035,-.08),.035,brass_());[rod_(T,(0,0,z),(0,0,z+.012),.016,brass_()) for z in(.15,.34,.54)]
def sword(T):
    u=np.linspace(0,1,14);bk=[(-.012-.085*a**2,.055+.54*a) for a in u];ed=[(.030+.016*math.sin(a*2.6)-.105*a**2.2,.055+.52*a) for a in u[::-1]];plate(T,[(-y,z) for y,z in bk]+[(-y,z) for y,z in ed],.009,steel());m=brass_();rod_(T,(0,0,-.075),(0,0,.05),.016,dark());rod_(T,(0,-.055,.05),(0,.065,.05),.011,m);rod_(T,(0,0,-.092),(0,0,-.07),.022,m);a=np.linspace(0,3.14,14);tube('guard',T([(0,.03+.055*math.sin(x),.05-.13*(x/3.14)) for x in a]),.008,m)
def knife(T):plate(T,[(-.016,.04),(.020,.04),(.022,.16),(0,.27),(-.016,.17)],.008,steel());rod_(T,(0,0,-.06),(0,0,.045),.014,dark())
def pistol(T):
    d=dark();rod_(T,(0,-.01,-.06),(0,.02,.05),.021,d);rod_(T,(0,-.02,.055),(0,.20,.075),.020,d);rod_(T,(0,.02,.085),(0,.34,.095),.0165,iron_());rod_(T,(0,.325,.095),(0,.355,.096),.024,brass_(),.027);rod_(T,(0,-.03,.10),(0,-.055,.14),.009,iron_());rod_(T,(0,-.012,-.085),(0,-.008,-.06),.026,brass_())
def xbow(T,drawn=1.):
    d=dark();rod_(T,(0,-.01,-.06),(0,.01,.04),.018,d);box_=[(-.022,-.20,.03),(.022,-.20,.03),(.022,.40,.05),(-.022,.40,.05),(-.026,-.22,.10),(.026,-.22,.10),(.022,.40,.09),(-.022,.40,.09)];mesh('stock',T(box_).tolist(),[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],d,False);a=np.linspace(-1,1,17);tube('prod',T([(.30*x,.40-.10*x*x,.085) for x in a]),.012,iron_());tube('string',T([(-.30,.30,.088),(0,.30-.22*drawn,.10),(.30,.30,.088)]),.0045,cloth('str',(.5,.45,.3),(.7,.6,.45)))
    if drawn>.5:rod_(T,(0,.08,.105),(0,.46,.100),.007,ash());rod_(T,(0,.46,.10),(0,.51,.10),.012,steel(),.001)
TOOLS=dict(axe=axe,pick=pick,rod=fish,sword=sword,knife=knife,pistol=pistol,xbow=xbow,xbow0=lambda T:xbow(T,0.))
# ---------- the strips the game asks for
def run(ph):
    o=[]
    for p in(0.,.5):
        q=(ph+p)%1.*2*math.pi;s,c=math.sin(q),math.cos(q);lift=max(0,c)**1.2;o.append((-.16-.50*s-.30*lift,.22+1.35*max(0,math.cos(q+.45))**1.4+.10*max(0,s),.0))
    S=math.sin(ph*2*math.pi);a=lambda g,sw:('free',V3(g*(.235-.05*max(0,sw)),-.12-.26*sw,.17+.20*max(0,sw)+.05*max(0,-sw)),(-g*.25*max(0,sw),-.75-.2*sw,.35+.5*sw),(-g,-.1,.1),(1.0,1.3,.9),(g*.50,.75,-.05))
    return Pose(o[0],o[1],.20,.30*S,a(-1,S),a(1,-S),(0.,-.10,0.),S*1.05,wind=.6,roll=.04*S)
def walk(ph):
    o=[]
    for p in(0.,.5):q=(ph+p)%1.*2*math.pi;s,c=math.sin(q),math.cos(q);o.append((-.27*s-.10*max(0,c),.06+.55*max(0,math.cos(q+.3))**1.5,.02))
    S=math.sin(ph*2*math.pi);a=lambda g,sw:('free',V3(g*.265,-.035-.13*sw,.035+.03*max(0,sw)),(g*.05,-.30-.2*sw,-1.),(-g,-.12,0.))
    return Pose(o[0],o[1],.05,.14*S,a(-1,S),a(1,-S),(0.,.05,0.),S*.55,wind=.25,roll=.02*S)
def stand(k):
    b=math.sin(k*math.pi/2);a=lambda g:('free',V3(g*(.270+.004*b),-.04,.035+.008*b),(g*.05,-.25,-1.),(-g,-.12,0.));return Pose((-.06,.06,.07),(.05,.05,.07),.02+.012*b,0.,a(-1),a(1),(.05*b,.06,0.),.0,wind=.08+.06*b)
ST=((-.34,.34,.06),(.20,.24,.08))      # feet set, left foot forward
def chop(k,tool,two):
    u_,g_,tw,ln,hp=[x if len(x)>1 else float(x[0]) for x in keys([(0,(-.05,-.35,1.),(-.13,-.30,.34),-.15,.02,.06),(2,(-.25,.95,.60),(-.17,.00,.72),-.50,-.10,.02),(4,(.0,-.35,.95),(-.07,-.34,.66),.00,.06,.06),(5,(.12,-1.,.10),(.02,-.48,.26),.35,.24,.12),(7,(.16,-.80,-.55),(.06,-.44,.02),.48,.34,.16),(9,(.05,-.75,.60),(-.07,-.36,.18),.10,.12,.08)],k)[0:5]]
    L=('on',(0,0,-.20),(0,0,1)) if two else('free',V3(.30,-.12-.10*tw,.06+.05*abs(tw)),(.1,-.5,-.8),(-1,-.1,0.),(.9,1.1,.8));l,r=ST;return Pose((l[0]-hp,l[1]+hp*1.6,l[2]),(r[0]-hp,r[1]+hp*1.8,r[2]),ln,tw,('grip',g_,u_),L,(0.,.10+ln*.4,0.),.45,tool)
def slash(k):
    u_,g_,tw,ln=[x if len(x)>1 else float(x[0]) for x in keys([(0,(-.2,-.5,.9),(-.20,-.32,.30),-.25,.03),(2,(-.45,.75,.65),(-.28,-.02,.66),-.65,-.06),(4,(-.45,-.25,.9),(-.24,-.34,.60),-.20,.08),(5,(.35,-1.,.15),(.02,-.50,.36),.30,.18),(7,(.95,-.25,-.35),(.24,-.34,.08),.65,.20),(9,(.35,-.75,.5),(.02,-.36,.20),.15,.08)],k)];l,r=ST;return Pose((l[0]-.10,l[1]+.16,l[2]),(r[0]+.02,r[1]+.06,r[2]),ln,tw,('grip',g_,u_),('free',V3(.33,.02+.06*tw,.14),(.3,-.3,-.8),(-1,-.1,0.),(.7,.9,.6)),(-tw*.5,.06,0.),.5,'sword')
def cast(k):
    f=[0,.0,.0,.25,.8,1.,1.,.8,.5,.2][k];b=[.4,.8,1.,.6,.1,0,0,0,.1,.2][k];l,r=ST;return Pose((l[0]-.12*f,l[1]+.2*f,l[2]),(r[0],r[1]+.1*b,r[2]),.02+.18*f-.05*b,-.35*b+.35*f,('free',V3(-.16+.14*f,-.20+.10*b-.34*f,.30+.10*f),(-.1*(1-f),-.5,1.),(.35*(1-f),-1.,.15),(.15,.2,.15)),('free',V3(.17-.06*f,-.22+.02*b-.24*f,.26+.06*f),(.1*(1-f),-.5,1.),(-.35*(1-f),-1.,.10),(.2,.3,.2)),(0.,.0,0.),.45,wind=.2+.5*f)
def fishing(k):
    if k<6:return chop(k*.9,'rod',True)
    b=math.sin((k-6)*math.pi/2);return Pose((-.26,.18,.05),(.14,.10,.07),.0,.08,('grip',V3(-.06,-.36,.16+.012*b),(.04,-.88,.50+.03*b)),('on',(0,0,-.17),(0,0,1)),(0.,.14,0.),.35,'rod')
class Bow(Pose):
    dr=0.
    def kit(s,r):
        g=s.bow;m=dark();b=s.dr;a=np.linspace(-1,1,21);X=lambda y,z:g+V3(0,-y,z);tube('bow',np.array([X(.03-(.15+.10*b)*x*x+.05*x**4,.44*x*(1-.06*b)) for x in a]),.0135,m);e=(.03-(.15+.10*b)+.05,.44*(1-.06*b));nk=s.nock;tube('string',np.array([X(e[0],e[1]),nk if b>.05 else X(e[0],0),X(e[0],-e[1])]),.004,cloth('str',(.55,.5,.38),(.75,.68,.5)))
        if s.arrow:cylm('ar',nk,g+V3(0,-.10,.0),.0065,ash());cylm('tip',g+V3(0,-.10,0),g+V3(0,-.16,0),.013,steel(),10,.001)
def bow(k):
    dr=[.1,.45,.8,1.,1.,1.,0.,.15,.15,.1][k];l,r=ST;g=V3(-.02,-.53,.44);nk=V3(-.045,-.40+.27*dr,.445);p=Bow((-.30,.22,.14),(.24,.18,.14),.0,-.75,None,None,(.62,.0,0.),.4);p.dr=dr;p.bow=g;p.nock=nk;p.arrow=k not in(6,7)
    def go(r,t,base=Pose.__call__):
        base(p,r,t);p.grip(r,'L',g,V3(0,0,1),(.45,-.1,.25));p.held=None;r.arm('R',nk+V3(-.01,.095,.01),(-.55,.35,.50));r.hand('R',(.25,-1.,.0),(.6,.1,-.25),(.6,1.5,.9),.6)
    p.go=go;return p
Bow.__call__=lambda s,r,t:s.go(r,t)
def aim(k,tool):
    q=[0,1,2,2,2,3,4,1,1,0][k];up=.35 if q==0 else 1.;kick={3:1.,4:.5}.get(q,0.);two=tool=='xbow';g=V3(-.07 if two else -.08,(-.34 if two else -.56)+.10*kick,.16+.26*up+.07*kick) if two else V3(-.08,-.40-.16*up+.10*kick,.10+.35*up+.10*kick);el=-(1-up)*.7+kick*.45;u=(0,math.sin(el),math.cos(el));hold='xbow0' if two and q in(3,4) else tool
    L=('free',g+V3(.10,-.10,-.03),(-.8,-.5,.1),(.0,-.1,1.),(.5,.7,.5)) if two else('free',V3(.29,.03,.06),(.1,-.3,-1.),(-1,-.1,0.),(.9,1.1,.8));return Pose((-.26,.20,.10),(.20,.16,.12),.03-.10*kick,-.15 if two else .30,('grip',g,u),L,(0. if two else -.2,.06,0.),.4,hold)
def frames():
    o={('h',k):(lambda k=k:run(k/16)) for k in range(16)}|{('h',16+k):(lambda k=k:stand(k)) for k in range(4)}|{('h',20+k):(lambda k=k:walk(k/8)) for k in range(8)}
    A=[cast,lambda k:chop(k,'axe',True),lambda k:chop(k,'pick',True),fishing,slash,bow,lambda k:aim(k,'xbow'),lambda k:aim(k,'pistol'),lambda k:chop(k,'knife' if k<5 or k>8 else None,False)]
    for t,f in enumerate(A):
        for k in range(10):o[('a',t,k)]=lambda f=f,k=k:f(k)
    return o
