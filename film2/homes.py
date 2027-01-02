# houses that aren't boxes. each fits the plot of the house it replaces, with its door facing the same way.   python3 homes.py look [size]
import sys;from kit3d import *;import kit3d as K
TAU=2*math.pi
DOORS=(((.055,.060,.050),(.16,.19,.16)),((.07,.028,.014),(.25,.115,.055)),((.030,.045,.060),(.10,.145,.185)))
THATCH=((.17,.115,.045),(.44,.32,.14))
class Home:
    def __init__(s,p):
        s.p=p;_,s.rc,s.wc,s.ws,s.st,_,s.sd,s.rd=p;s.r=np.random.default_rng(s.sd*31+s.ws*7+s.rc);s.a=1.05+s.ws*.35;s.b=1.2+(s.sd%3)*.12;s.dx=0.
        for i,n in enumerate('tb bd stn wl tl gl ir dr br'.split()):setattr(s,n,Lot(i+1))
    def done(s,wall=None,roof=None,stone=None):
        wc=s.wc if s.wc in WALL and s.wc!=43 else 37
        s.wl.done('walls',wall or daub(WALL[wc]),0);s.bd.done('boards',timber((.050,.028,.015),(.190,.110,.060),.3),.006);s.tb.done('frame',timber(),.012);s.stn.done('foot',stone or rockm(),.022);s.tl.done('roof',roof or tile(*ROOF.get(s.rc,ROOF[36])),.006);s.gl.done('panes',light_(),0);s.ir.done('irons',iron(),.004);s.dr.done('door',timber(*DOORS[s.sd%3],.1),.008);s.br.done('brass',iron((.55,.36,.12),.35),.004)
    def blocks(s,R,z0,z1,L,bw=.34,bh=.16,dep=.10,gap=None,sx=1.,sy=1.,jit=.05,slope=0.):
        """a round wall laid in courses. R: radius or a function of height"""
        f=R if callable(R) else lambda z:R
        n=max(1,round((z1-z0)/bh));bh=(z1-z0)/n
        for i in range(n):
            z=z0+(i+.5)*bh;rr=f(z);k=max(8,int(TAU*rr*(sx+sy)/2/bw))
            for j in range(k):
                a=(j+.5*(i%2))/k*TAU;x,y=math.cos(a)*rr*sx,math.sin(a)*rr*sy
                if gap and gap(x,y,z):continue
                t=math.atan2(math.cos(a)*sy,-math.sin(a)*sx)-math.pi/2;L.box((x+s.r.normal(0,.006),y+s.r.normal(0,.006),z),(dep,math.hypot(math.sin(a)*sx,math.cos(a)*sy)*rr*math.pi/k*.975,bh/2*.955),rz(t+s.r.normal(0,.014))@eul(0,-slope,0),jit)
    def skin(s,R,z0,z1,sx=1.,sy=1.,n=14,k=72):
        f=R if callable(R) else lambda z:R;th=np.arange(k)/k*TAU;s.wl.grid(np.array([[(math.cos(a)*f(z)*sx,math.sin(a)*f(z)*sy,z) for a in th] for z in np.linspace(z0,z1,n)]),True)
    def cone(s,R,z0,rise,sx=1.,sy=1.,curve=0.,size=.17,steps=None,tip=.06):
        """a round roof, every tile laid. curve lifts the eaves like a witch's hat, or rounds it when negative"""
        sl=math.hypot(R,rise);n=int(sl/.150)
        for i in range(n+1):
            t=i/n;rr=R*(1-t)+tip*t;z=z0+rise*(t**(1+curve));k=max(5,int(TAU*rr/size));an=math.atan2(rise*(1+curve)*max(t,.04)**curve,R)
            for j in range(k):
                a=(j+.5*(i%2))/k*TAU
                if s.r.random()<.008:continue
                s.tl.box((math.cos(a)*rr*sx+s.r.normal(0,.004),math.sin(a)*rr*sy+s.r.normal(0,.004),z+s.r.normal(0,.006)),(.125,rr*math.pi/k*1.03,.016),rz(a)@eul(0,an-.10+s.r.normal(0,.03),s.r.normal(0,.03)),.05)
    def door(s,y,w=.34,h=1.28,z0=.10,round_=True):
        x=s.dx
        for i in range(5):
            q=(i+.5)/5*2-1;hh=h-(1-math.sqrt(max(0,1-q*q*.9)))*w if round_ else h;s.dr.box((x+q*w,y,z0+hh/2),(w/5*.94,.030,hh/2))
        if round_:
            for i in range(11):a=math.pi*i/10;s.stn.box((x+math.cos(a)*(w+.10),y-.03,z0+h-w+math.sin(a)*(w+.10)),(.075,.10,.095),eul(0,-a,0),.05)
            for k in(-1,1):
                for i in range(int((h-w)/.17)):s.stn.box((x+k*(w+.10+.02*(i%2)),y-.03,z0+.08+i*.17),(.095,.10,.080),None,.05)
        else:s.tb.box((x,y-.01,z0+h+.05),(w+.12,.075,.055));[s.tb.box((x+k*(w+.06),y-.01,z0+h/2),(.05,.075,h/2)) for k in(-1,1)]
        for z in(.30,.95):s.ir.box((x,y-.036,z0+z*h/1.28),(w*.86,.008,.020))
        s.br.pole((x+w*.6,y-.03,z0+.62),(x+w*.6,y-.075,z0+.62),.028,k=10);s.stn.box((x,y-.24,.05),(w+.20,.24,.075),None,.05);s.stn.box((x,y-.50,.01),(w+.10,.16,.045),None,.05)
    def port(s,c,a,r=.20,flower=False):
        """a round window in a brass or wooden ring. a: which way it looks"""
        R=rz(a+math.pi/2);c=np.array(c,float);f=lambda x,y,z:c+R@np.array([x,y,z]);k=20;s.gl.pole(f(0,.04,0),f(0,-.012,0),r,k=k)
        for i in range(14):q=i/14*TAU;s.tb.box(f(math.cos(q)*(r+.035),-.025,math.sin(q)*(r+.035)),((r+.035)*math.pi/14*1.1,.045,.038),R@eul(0,-q+math.pi/2,0),.03)
        s.tb.box(f(0,-.03,0),(.014,.016,r));s.tb.box(f(0,-.03,0),(r,.016,.014))
        if flower:
            s.tb.box(f(0,-.13,-r-.11),(r+.10,.085,.065),R);g=Lot(40+int(abs(c[2])*10));h=Lot(41+int(abs(c[2])*10))
            for i in range(26):q=f(s.r.uniform(-r-.06,r+.06),-.13+s.r.uniform(-.07,.07),-r-.02+s.r.uniform(0,.08));(g if i%3 else h).box(q,(.030,.030,.022),eul(*s.r.uniform(-1,1,3)),.2)
            g.done('leaf',flat((.06,.13,.03)),.004);h.done('petal',flat(((.75,.12,.10),(.85,.62,.10),(.62,.22,.62))[s.sd%3]),.004)
    def chimney(s,x,y,z0,z1):
        for i in range(int((z1-z0)/.125)):
            k=7
            for j in range(k):a=(j+.5*(i%2))/k*TAU;s.stn.box((x+math.cos(a)*.135,y+math.sin(a)*.135,z0+i*.125),(.065,.072,.057),rz(a),.06)
        s.stn.pole((x,y,z1-.02),(x,y,z1+.05),.25,k=12);s.br.pole((x,y,z1+.03),(x,y,z1+.24),.085,.070,12)
    def vane(s,z,x=0,y=0):
        s.ir.pole((x,y,z-.1),(x,y,z+.55),.018,.010,8);s.ir.box((x+.10,y,z+.42),(.16,.006,.022));s.ir.box((x-.10,y,z+.42),(.05,.006,.07));s.ir.box((x+.28,y,z+.42),(.045,.006,.045),eul(0,math.pi/4,0))
    def lamp(s,y):bulb((s.dx+.75,y-.40,1.1),9,(1,.50,.18),.2)
def rot(s):return min(s.a,1.75),s.b
def roundhouse(p):   # a fat round cottage with a witch's hat for a roof
    s=Home(p);R=min(1.60,(s.a+s.b)/2+.10);h=1.55+.95*min(s.st,1);f=lambda z:R*(1-.045*z/h);gap=lambda x,y,z:abs(x)<.40 and y<0 and z<1.40
    s.blocks(lambda z:R+.05,0,.46,s.stn,.36,.155,.13,gap);s.skin(f,.3,h);n=int(7+R*3)
    for j in range(n):
        a=(j+.5)/n*TAU-math.pi/2
        for z0,z1 in([(.46,1.50),(1.50,h)] if h>2 else [(.46,h)]):
            b=a+(.16 if j%2 else -.16)*0;q0,q1=f(z0)+.025,f(z1)+.025
            if not(z0<1. and abs(math.cos(a)*q0)<.52 and math.sin(a)<0):s.tb.beam((math.cos(a)*q0,math.sin(a)*q0,z0),(math.cos(b)*q1,math.sin(b)*q1,z1),.045,.04)
    for z in([.50,1.50,h-.04] if h>2 else [.50,h-.04]):
        th=np.linspace(0,TAU,37)
        for a,b in zip(th[:-1],th[1:]):
            q=f(z)+.03
            if z<1.4 and abs(math.cos((a+b)/2)*q)<.46 and math.sin(a)<0:continue
            s.tb.beam((math.cos(a)*q,math.sin(a)*q,z),(math.cos(b)*q,math.sin(b)*q,z),.050,.045)
    s.door(-R-.02)
    for a in(-math.pi/2+.95,-math.pi/2-.95,0.35,math.pi-.35):s.port((math.cos(a)*(f(1.05)+.02),math.sin(a)*(f(1.05)+.02),1.05),a,.185,a<0)
    if h>2:[s.port((math.cos(a)*(f(2.0)+.02),math.sin(a)*(f(2.0)+.02),2.0),a,.18,i==0) for i,a in enumerate((-math.pi/2,-math.pi/2+1.25,-math.pi/2-1.25))]
    s.cone(R+.38,h-.16,R*1.62,curve=.42);s.chimney(R*.50,R*.28,h+.1,h+R*1.10);s.vane(h+R*1.62-.05);s.lamp(-R);s.done()
def tower(p):   # two storeys too tall, and not quite straight
    s=Home(p);R=min(1.25,s.b);h=2.9+.55*s.st;q=lambda z:R*(1-.17*min(1,z/h));top=h;gap=lambda x,y,z:abs(x)<.40 and y<0 and z<1.40
    s.blocks(q,0,h-.85,s.stn,.33,.150,.12,gap);s.skin(lambda z:q(z)-.06,0,h-.8);o=q(h)+.24;s.skin(o,h-.85,h+.25);n=12
    for j in range(n):
        a=(j+.5)/n*TAU;c,d=math.cos(a),math.sin(a);s.tb.beam((c*q(h-1.2),d*q(h-1.2),h-1.25),(c*(o+.03),d*(o+.03),h-.84),.050);s.tb.beam((c*(o+.03),d*(o+.03),h-.85),(c*(o+.03),d*(o+.03),h+.25),.045,.04)
    th=np.linspace(0,TAU,33)
    for z in(h-.85,h+.22):[s.tb.beam((math.cos(a)*(o+.03),math.sin(a)*(o+.03),z),(math.cos(b)*(o+.03),math.sin(b)*(o+.03),z),.055) for a,b in zip(th[:-1],th[1:])]
    s.door(-R-.03)
    for i,(a,z) in enumerate(((-.55,1.15),(math.pi+.55,1.45),(-math.pi/2+.25,2.0))):s.port((math.cos(a)*(q(z)+.08),math.sin(a)*(q(z)+.08),z),a,.16,i==2)
    for a in(-math.pi/2,-math.pi/2+1.05,-math.pi/2-1.05,.5,math.pi-.5):s.port((math.cos(a)*(o+.02),math.sin(a)*(o+.02),h-.30),a,.19)
    s.cone(o+.30,h+.10,1.75,curve=.25);s.vane(h+1.82)
    # a lean-to, so it has somewhere to sit
    if s.a>1.3:
        x0=R*.72;w=.95
        for z in np.arange(.08,1.0,.155):[s.stn.box((x0+w,-.55+j*.36,z),(.10,.17,.072),None,.05) for j in range(4)];[s.stn.box((x0+.10+j*.32,sg*.70,z),(.15,.10,.072),None,.05) for j in range(3) for sg in(-1,1)]
        for i in range(8):
            for j in range(10):s.tl.box((x0+w+.20-i*.15,-.86+j*.19+(i%2)*.09,.98+i*.105),(.115,.088,.014),eul(0,.62+s.r.normal(0,.04),s.r.normal(0,.04)),.05)
        s.bd.box((x0+.5,0,.94),(.5,.68,.03))
    s.lamp(-R);s.done()
def boathouse(p):   # somebody's boat, upside down, with a house under it
    s=Home(p);L=max(1.75,min(2.3,s.a+.30));B=1.20;hw=1.02;gap=lambda x,y,z:abs(x)<.44 and y<0
    sh=lambda x:B*(1-abs(x/(L+.12))**2.6)**.62       # the plan: pointed bow, pointed stern
    u=np.linspace(-L*.93,L*.93,int(L*2/.30))
    for sg in(-1,1):
        for i in range(7):
            for x in u+.08*(i%2):
                y=sg*(sh(np.clip(x,-L,L))-.14)
                if sg<0 and abs(x)<.46:continue
                e=.02;an=math.atan2(sg*(sh(np.clip(x+e,-L,L))-sh(np.clip(x-e,-L,L))),2*e);s.stn.box((x,y,.07+i*.150),(.150/max(.4,math.cos(an)),.10,.072),rz(an),.05)
    U=np.linspace(-1,1,46);keel=lambda x:hw+1.28+.34*abs(x/L)**2.4;m=10      # the hull, plank over plank
    for sg in(-1,1):
        for k in range(m):
            q0,q1=k/m,(k+1.16)/m;P=[]
            for q,off in((q0,.0),(q1,.060)):
                row=[]
                for t in U:x=t*(L+.30);b=max(.02,B+.20)*(1-abs(t)**2.5)**.60;a=min(1,q)*math.pi/2;row.append((x*(1-.05*math.sin(a)),sg*b*math.cos(a)**.80,hw-.14+(keel(x)-hw+.14)*math.sin(a)**.92+off))
                P.append(row)
            s.bd.grid(np.array(P) if sg>0 else np.array(P)[:,::-1])
    # a stripe of old paint, the keel, and the rudder nobody took off
    for a,b in zip(U[:-1],U[1:]):s.tb.beam((a*(L+.30)*.95,0,keel(a*(L+.3))+.02),(b*(L+.30)*.95,0,keel(b*(L+.3))+.02),.050,.085)
    s.tb.beam((L*.98,0,keel(L)+.02),(L+.34,0,hw-.18),.06,.07);s.tb.beam((-L*.98,0,keel(L)+.02),(-L-.34,0,hw-.18),.06,.07);s.dr.box((-L-.44,0,hw+.62),(.14,.030,.46),eul(0,.10,0))
    y=-sh(0)+.10-.0;s.dx=0.;s.door(y-.10,.33,1.10,.05);s.tb.box((0,y-.16,1.20),(.62,.18,.05));s.stn.box((0,y+.1,.5),(.5,.03,.5))
    for x in(-L*.56,L*.56):s.port((x,-sh(x)+.02,.62),-math.pi/2+(.30 if x>0 else -.30),.17)
    for x in(-L*.36,L*.36):s.port((x,-1.27,1.62),-math.pi/2,.17)
    s.ir.pole((L*.40,.35,keel(0)-.5),(L*.40,.35,keel(0)+.62),.085,.085,12);s.ir.pole((L*.40,.35,keel(0)+.66),(L*.40,.35,keel(0)+.80),.17,.02,12);s.lamp(y-.2)
    c=((.060,.115,.165),(.16,.27,.34)) if s.sd%3==0 else ((.19,.045,.030),(.40,.125,.075)) if s.sd%3==1 else ((.035,.085,.065),(.115,.225,.165));s.bd.done('hull',timber(*c,.35),.0,False,0,.05);s.bd=Lot(9);s.done()
def limpet(p):   # a limpet the size of a cottage, still stuck to its rock
    s=Home(p);R=min(1.72,(s.a+s.b)/2+.28);H=R*1.28;k=168;ribs=21;th=np.arange(k)/k*TAU;rows=[]
    for q in np.linspace(0,1,34):
        rr=R*(1-q)**.86;z=.10+H*q**1.06;rb=1+.050*np.cos(th*ribs)*(1-q)**.35+.014*np.cos(th*ribs*2+1)+.012*math.sin(q*46);ox=.22*q*R*.5;rows.append(np.stack([np.cos(th)*rr*rb+ox,np.sin(th)*rr*rb*.96,z+.045*np.cos(th*ribs)*(q<.02)+0*th],1))
    X=np.array(rows);o=grid('shell',X,None,True,1) if 0 else None;s.wl.grid(X,True)
    m=NT('shellm');P=m.n('NewGeometry').outputs['Position'];z=m.n('SeparateXYZ');m.l(P,z.inputs[0]);w=m.n('TexWave',bands_direction='Z');w.inputs['Scale'].default_value=1.5;w.inputs['Distortion'].default_value=2.2;m.l(P,w.inputs['Vector']);n=m.noise(3,8,.65,P);tint=(((.62,.55,.46),(.33,.22,.17)),((.58,.46,.43),(.36,.17,.17)),((.52,.56,.54),(.17,.25,.28)))[s.sd%3];c=m.mix(m.ramp(w.outputs[1],.25,.75),tint[0],tuple(a*.55+b*.45 for a,b in zip(*tint)));c=m.mix(m.ramp(z.outputs[2],H*.72,H*1.05),c,tuple(x*.55 for x in tint[1]));c=m.mix(m.math('MULTIPLY',m.ramp(n,.52,.70),.45),c,tint[1]);c=m.mix(m.math('MULTIPLY',m.ramp(z.outputs[2],.75,.10),.55),c,(.085,.105,.045));m.set(Base_Color=c,Roughness=.50,Normal=m.bump(n,.03,.7))
    s.blocks(R+.06,0,.24,s.stn,.42,.15,.15,lambda x,y,z:abs(x)<.45 and y<0,1,.96)
    # a porch pushed out through the shell
    y=-R*.96-.10;s.door(y,.34,1.24,.08)
    for i in range(9):a=math.pi*i/8;s.tl.box((math.cos(a)*.50,y+.16,.98+math.sin(a)*.50),(.11,.30,.022),eul(0,-a+math.pi/2,0),.04)
    for k_ in(-1,1):[s.stn.box((k_*.50,y+.20,.09+i*.16),(.09,.26,.075),None,.05) for i in range(6)]
    at=lambda a,q:(math.cos(a)*R*(1-q)**.86*1.09+.11*q*R,math.sin(a)*R*(1-q)**.86*1.04,.10+H*q**1.06)
    for i,(a,q) in enumerate(((-math.pi/2+.88,.34),(-math.pi/2-.88,.34),(.25,.34),(math.pi-.25,.34),(-math.pi/2+.1,.60))):s.port(at(a,q),a,.18,i<2)
    s.ir.pole((.30*R,.25,H*.72),(.30*R,.25,H+.50),.075,.075,12);s.ir.pole((.30*R,.25,H+.54),(.30*R,.25,H+.68),.15,.02,12);s.lamp(y);s.done(wall=m.m)
def barrelhouse(p):   # the biggest barrel on the island. it held something once
    s=Home(p);R=1.18;L=max(1.45,s.a+.18);z0=R+.20;n=30;f=lambda t:R*(1-.17*t*t)   # lies along x, door through its side
    for j in range(n):
        a=(j+.5)/n*TAU;c,d=math.cos(a),math.sin(a)
        rows=[]
        for t in np.linspace(-1,1,13):
            rr=f(t);w=rr*math.pi/n*.975;rows.append([(t*L,c*rr-d*k*w+0,z0+d*rr+c*k*w) for k in(-1,1)])
        P=np.array(rows)
        if c<-.60 and d<.16:   # leave room for the door
            lo=P[(np.abs(P[:,0,0])>.42)];A=P[P[:,0,0]<-.40];B_=P[P[:,0,0]>.40]
            for Q in(A,B_):
                if len(Q)>1:s.bd.grid(Q)
        else:s.bd.grid(P)
    for t in(-.90,-.52,.52,.90):
        th=np.linspace(0,TAU,45)
        for a,b in zip(th[:-1],th[1:]):r_=f(t)+.030;s.ir.beam((t*L,math.cos(a)*r_,z0+math.sin(a)*r_),(t*L,math.cos(b)*r_,z0+math.sin(b)*r_),.018,.055)
    for sg in(-1,1):
        for i in range(9):y=-R*.80+(i+.5)*R*1.60/9;h=math.sqrt(max(0,(R*.82)**2-y*y));s.dr.box((sg*(L-.09),y,z0),(.03,R*.80/9*.96,h))
    for x in(-L*.66,0 if L>2.2 else L*.66,L*.66):
        for y in(-.62,.62):s.tb.box((x,y,.17),(.13,.34,.19),eul(-.62 if y>0 else .62,0,0));
        s.tb.box((x,0,.10),(.13,1.10,.11))
    s.door(-R-.06,.34,1.34,.10);s.stn.box((0,-R+.25,.76),(.46,.12,.74));[s.tb.box((0,-R-.12+.10*i,1.66+.03*i),(.60,.07,.035),eul(.25,0,0)) for i in range(4)]
    for x in(-L*.60,L*.60):s.port((x,-f(.6)*.985,z0+.10),-math.pi/2,.19,True)
    s.port((L-.03,0,z0+.15),0,.24);s.port((-L+.03,0,z0+.15),math.pi,.24)
    s.br.pole((L*.99,-.30,.62),(L+.26,-.30,.62),.055,k=12);s.br.pole((L+.19,-.30,.62),(L+.19,-.30,.42),.045,k=12);s.br.beam((L+.13,-.30,.78),(L+.13,-.10,.80),.018)   # the tap still works
    s.chimney(-L*.45,.30,z0+R*.80,z0+R+.75);s.lamp(-R-.1);s.bd.done('staves',timber((.085,.045,.022),(.30,.175,.090),.22),0,False,0,.05);s.bd=Lot(9);s.done()
def beehive(p):   # a thatched dome, low at the eaves, with its windows peering out
    s=Home(p);R=min(1.70,(s.a+s.b)/2+.20);h=1.18;s.skin(R*.90,.2,h+.2);s.blocks(R*.92,0,.44,s.stn,.36,.15,.12,lambda x,y,z:abs(x)<.40 and y<0)
    H=R*1.30+.35*min(s.st,1);R1=R+.26;dome=lambda q:(R1*math.cos(q*math.pi/2)**.82,h-.22+H*math.sin(q*math.pi/2)**.95)
    rng=s.r;C_=[]                          # the thatch itself: bundles of reed
    for i in range(30):
        q=i/30;r0,z=dome(q);n=max(10,int(TAU*r0/.036))
        for j in range(n):
            a=(j+rng.random())/n*TAU;q1=min(.995,q+.20+rng.uniform(0,.05));u=np.linspace(1,0,5);P=[]
            if q<.13 and math.sin(a)<0 and abs(math.cos(a)*R1)<.44:continue
            for v in u:qq=q+(q1-q)*v;rr,zz=dome(qq);ly=.045*(1-v)+rng.uniform(0,.012);aa=a+rng.normal(0,.006);P.append((math.cos(aa)*(rr+ly),math.sin(aa)*(rr+ly),zz+ly*.5-.02*(1-v)))
            C_.append(P)
    X=np.array(C_);m=NT('reed');hi=m.n('HairInfo');P_=m.n('NewGeometry').outputs['Position'];c=m.mix(hi.outputs['Random'],*THATCH);c=m.mix(m.math('MULTIPLY',m.ramp(m.noise(1.6,7,.68,P_),.50,.68),.55),c,(.075,.090,.035));m.set(Base_Color=c,Roughness=.85);strands('thatch',X,.014,.008,m.m)
    under=[];th=np.arange(64)/64*TAU
    for q in np.linspace(0,1,14):rr,zz=dome(q);under.append(np.stack([np.cos(th)*max(.02,rr-.03),np.sin(th)*max(.02,rr-.03),0*th+zz-.02],1))
    U_=Lot(21);U_.grid(np.array(under),True);U_.done('under',flat((.13,.090,.040),.95),0)
    for z,rr in((dome(.90)[1]+.02,dome(.90)[0]+.06),(dome(.72)[1]+.02,dome(.72)[0]+.07)):
        t_=np.linspace(0,TAU,41);[s.tb.beam((math.cos(a)*rr,math.sin(a)*rr,z+.05*math.cos(a*10)),(math.cos(b)*rr,math.sin(b)*rr,z+.05*math.cos(b*10)),.020) for a,b in zip(t_[:-1],t_[1:])]
    s.tb.pole((0,0,h+H-.45),(0,0,h+H+.16),.085,.035,10)
    y=-R*.92-.04;s.door(y-.10,.34,1.16,.08)
    for i in range(13):a=math.pi*i/12;s.tb.box((math.cos(a)*.56,y-.12,.86+math.sin(a)*.50),(.090,.30,.050),eul(0,-a+math.pi/2,0),.06)
    for i,a in enumerate((-math.pi/2+1.0,-math.pi/2-1.0,.2,math.pi-.2)):
        s.port((math.cos(a)*R*.915,math.sin(a)*R*.915,.78),a,.165)
    for a in(-math.pi/2+.55,-math.pi/2-.55):   # eyes in the thatch
        rr,zz=dome(.33);R_=rz(a+math.pi/2);c_=np.array((math.cos(a)*(rr+.10),math.sin(a)*(rr+.10),zz+.02));s.port(c_,a,.155)
        for i in range(9):q=math.pi*i/8;s.tb.box(c_+R_@np.array([math.cos(q)*.25,.06,math.sin(q)*.25]),(.050,.17,.030),R_@eul(0,-q+math.pi/2,0),.05)
    s.chimney(R*.42,R*.42,h+H*.55,h+H+.10);s.lamp(y);s.done()
ALL=dict(roundhouse=roundhouse,tower=tower,boathouse=boathouse,limpet=limpet,barrelhouse=barrelhouse,beehive=beehive)
if __name__=='__main__':
    from PIL import Image;ims=[]
    for i,(n,f) in enumerate(ALL.items()):
        if len(sys.argv)>2 and n not in sys.argv[2:]:continue
        import time;t=time.time();s=view(480,520,82,(0,0,1.35),20);light(s,3.6);s.view_settings.exposure=.70;mesh('g',[(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[[0,1,2,3]],flat((.055,.070,.022),1.),False)
        b0=set(bpy.data.objects);f([100,(36,58,59,60,2,58)[i],(37,61,62,37,61,37)[i],(3,2,3,2,2,3)[i],(1,1,0,0,0,0)[i],0,i+1,0]);r=link(bpy.data.objects.new('t',None))
        for o in set(bpy.data.objects)-b0-{r}:o.parent=r
        r.rotation_euler=(0,0,-.5);s.render.filepath='/tmp/h_.png';bpy.ops.render.render(write_still=True);ims.append(np.asarray(Image.open('/tmp/h_.png').convert('RGB')));print(n,round(time.time()-t,1),flush=True)
    w=3;ims+= [ims[0]*0]*(-len(ims)%w);Image.fromarray(np.concatenate([np.concatenate(ims[i:i+w],1) for i in range(0,len(ims),w)])).save('/tmp/homes.png')
