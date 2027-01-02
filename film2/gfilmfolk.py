# the captains of the film, chest up. everything that moves keeps its shape from one picture to the next
from gfilmkit import *
SKN=(.84,.47,.28)
def eye(p,r,iris,gaze=(0,0),shut=0.,lidc=SKN,lash=True,white=(.97,.95,.90),sg=1,sq=(.95,.70,1.12),big=1.):
    """white, iris, pupil, glint and an upper lid that really comes down. shut 0 to 1"""
    p=V(*p);p0=p;orb(tuple(p),r,mt(white,rough=.10,coat=1.),sq,56);g=V(gaze[0]*r*.34,-sq[1]*r*.56,gaze[1]*r*.34);g=g*V(1,1-.45*max(0,shut-.6)/.4,1);a=mt(tuple(.45*c for c in iris),iris,7.,.08,coat=1.)
    orb(tuple(p+g),r*.66*big,a,(1,.50,1.08),56);orb(tuple(p+g+V(0,-r*.155*big,0)),r*.42*big,mt((.010,.006,.010),rough=.05,coat=1.),(1,.50,1.08),48);h=mt((1.,1.,1.),emit=3.);op=max(.01,min(1.,(.72-shut)/.25));gz=min(.25,sin(.62-1.02*shut)*1.08-.20-gaze[1]*.34);orb(tuple(p+g+V(r*.20,-r*.34*big,r*gz)),r*.16*op,h,(1,.6,1),14);orb(tuple(p+g+V(-r*.19,-r*.33*big,-r*.20)),r*.075*op,h,(1,.6,1),10)
    lo=.62-1.02*shut;E=lin(1.56,lo,12);az=lin(-pi*.62,pi*.62,26);k=1.085;X=np.array([[(lambda e,k=.95+.145*min(1,(1.56-e)/.45):p+V(r*k*sq[0]*sin(b)*cos(e),-r*k*sq[1]*cos(b)*cos(e)*1.06,r*k*sq[2]*sin(e)))(e+(.30*max(0,cos(b*.8))-.20)*(1-abs(2*shut-1)*.5)*(1.56-e)/(1.56-lo)) for b in az] for e in E]);grid('lid',X,mt(tuple(.93*c for c in lidc),lidc,5.,.34,coat=.35),False,1,r*.05)
    lb=-1.02+.60*shut;Y=np.array([[p+V(r*1.085*sq[0]*sin(b)*cos(e),-r*1.085*sq[1]*cos(b)*cos(e)*1.06,r*1.085*sq[2]*sin(e)) for b in az] for e in lin(-1.56,lb,8)]);grid('lid',Y,mt(tuple(.93*c for c in lidc),lidc,5.,.34,coat=.35),False,1,r*.05)
    if lash:q=X[-1][4:-4];limb('lash',q+V(0,-r*.03,-r*.01),np.interp(lin(-1,1,len(q))*sg,[-1,0,.7,1],[.035,.095,.125,.07])*r,mt((.05,.018,.014),rough=.3,coat=.6),8);[limb('lash',np.array([q[j],q[j]+V(sg*r*(.06+.05*a_),-r*.13,-r*.02)*(1-.5*shut),q[j]+V(sg*r*(.16+.12*a_),-r*.17,r*(.10+.03*a_)*(1-1.6*shut))*(1-.5*shut)]),[r*.085,r*.065,r*.010],mt((.05,.018,.014),rough=.3,coat=.6),8) for a_,j in enumerate((len(q)//2+sg*(len(q)//4),len(q)//2+sg*(len(q)*3//8),(len(q)-2 if sg>0 else 1)))]
def hand(p,fwd,up,curl,m,s=1.,sg=1,thumb=.5):
    """a fat glove: a palm, three fingers and a thumb"""
    p=V(*p);f=V(*fwd);f/=np.linalg.norm(f);u=V(*up);u=u-f*(u@f);u/=np.linalg.norm(u);w=np.cross(f,u)*sg;M=Matrix([[*w,0],[*(-f),0],[*u,0],[0,0,0,1]]).transposed();o=orb((0,0,0),1.,m,(.082*s,.075*s,.052*s),24);o.matrix_world=Matrix.Translation(Vector(p))@M@Matrix.Diagonal((.082*s,.075*s,.052*s,1))
    for i,x in enumerate((-.050,0,.050)):
        q=[p+w*x*s+f*.050*s];a=.10
        for L in(.058,.052,.044):a+=curl*(1.15 if i!=1 else 1.05);q.append(q[-1]+(f*cos(a)-u*sin(a))*L*s*(1. if i==1 else .92))
        limb('fg',smooth(q,10),lin(.034,.028,10)*s,m,12)
    b=p+w*.070*s;limb('th',smooth([b-f*.01*s,b+(w*.8+f*.55-u*.25*thumb)*.050*s,b+(w*(.8-1.1*thumb)+f*1.05-u*(.3+.9*thumb))*.085*s],8),lin(.034,.027,8)*s,m,12)
def ring_(c,d,R_,r,m):
    d=V(*d);d/=np.linalg.norm(d);e=np.cross(d,V(.31,.2,.93));e/=np.linalg.norm(e);f=np.cross(d,e);tube('rg',np.array([V(*c)+(e*cos(t)+f*sin(t))*R_ for t in lin(0,2*pi,33)[:-1]]),r,m,True)
def arm(sh,el,ha,sl,cf,r=.088,cuff=True):
    P=smooth([sh,el,ha],16);limb('sl',P[:14],lin(r,r*.86,14),sl,18)
    if cuff:a=P[11];b=P[14];limb('cf',np.array([a,(a+b)/2,b]),[r*1.06,r*1.20,r*1.28],cf,20);ring_(b,b-a,r*1.27,.012,GOLD())
def coat(a,b,trim=True,scarf=None,T=0,H_=.92,strap=False,sash=None,neck=SKN,fat=1.):
    m=mt(a,b,6.,.42,coat=.35,sheen=.2)
    clay([(ell((0,.02,.50),(.265,.195,.40)),b,.01),(ell((0,.02,.02),(.335,.245,.50)),b,.12),(ell((-.185,.015,.74),(.120,.125,.105)),b,.06),(ell((.185,.015,.74),(.120,.125,.105)),b,.06)],shiny('coat',.40,.35,.06),lambda v,n,c:c*(1-.16*np.clip(np.sin(v[:,2]*38+np.abs(v[:,0])*20),0,1)*(v[:,2]<.70))[:,None],k=2.2,res=.0075)
    limb('nk',np.array([(0,.015,.70),(0,.01,.86),(0,.005,1.06)]),[.150*fat**1.3,.112*fat,.118*fat],mt(tuple(.9*c for c in neck),neck,4.,.3,coat=.5),24)
    sh=mt((.72,.64,.50),(.95,.88,.74),5.,.5,coat=.2);grid('sh',np.array([[((.020+.085*u)*x,-.184-.022*sin(u*2.6)+.10*max(0,u-.55)**1.4*1.2,.42+.385*u) for x in lin(-1,1,9)] for u in lin(0,1,14)]),sh,False,1,.02)
    for s in(-1,1):
        grid('lp',np.array([[(s*(.030+.085*u+.085*v*sin(.5+u*2.1)),-.205-.018*sin(u*2.6)+.10*max(0,u-.55)**1.4*1.2+.05*v*v,.40+.46*u) for v in lin(0,1,7)] for u in lin(0,1,14)]),mt(tuple(.8*c for c in a),tuple(min(1,1.15*c) for c in b),6.,.4,coat=.4),False,1,.022)
        if trim:limb('lt',np.array([(s*(.030+.085*u+.085*sin(.5+u*2.1)),-.212-.018*sin(u*2.6)+.10*max(0,u-.55)**1.4*1.2+.05,.40+.46*u) for u in lin(0,1,14)]),[.0095]*14,GOLD(),8);[orb((s*(.155+.01*i),-.170-.006*i+.03*(i==2),.46+.085*i),.021,GOLD(),(1,.55,1),16) for i in range(3)]
    if scarf:
        c=mt(tuple(.65*x for x in scarf),scarf,6.,.5,coat=.2,sheen=.3);th=lin(0,2*pi,41)[:-1]
        for z,R,r in((.855,.150,.052),(.905,.138,.048)):limb('sc',np.array([(R*cos(t),R*.92*sin(t)-.005,z+.014*sin(t*3)+.02*sin(t)) for t in lin(0,2*pi,40)]),[r]*40,c,14)
        orb((.015,-.170,.835),.052,c,(1,.8,1));[limb('se',smooth([(.0,-.175,.82),(s*.040,-.225,.72),(s*.055+.012*sin(T*2+s),-.222,.60)],12),np.array([.030]*4+list(lin(.040,.050,8))),c,12,.55) for s in(-1,1)]
    if strap:limb('sp',smooth([(-.215,-.100,.80),(-.07,-.222,.62),(.12,-.222,.42),(.20,-.15,.30)],20),[.026]*20,mt((.20,.08,.03),(.44,.20,.08),8.,.35,coat=.6),12,.6);ax,az=-.035,.583;tube('bk',np.array([(ax-.04,-.246,az-.035),(ax+.04,-.246,az-.035),(ax+.04,-.246,az+.035),(ax-.04,-.246,az+.035)]),.0105,GOLD(),True)
def nellhead(T=0,shut=0.,gaze=(0,0),mouth=0.,worry=0.,wind=.5,hat=True,frown=0.):
    """Nell Tolley, of the storm ship. it's her hair you remember"""
    def paint(v,n,c):
        b=sum(np.exp(-(((v[:,0]-s*.150)/.062)**2+((v[:,2]+.088)/.040)**2))*(v[:,1]<-.1) for s in(-1,1));c=c*(1-.36*b[:,None])+np.array((.95,.24,.15))*(.36*b[:,None]);
        return c
    hd_=clay([(ell((0,0,0),(.248,.240,.246)),SKN,.01),(ell((0,-.052,-.100),(.178,.180,.140)),SKN,.07),(ell((0,-.262,-.052),(.026,.034,.026)),(.90,.47,.30),.022)]+[(ell((s*.248,.005,-.035),(.040,.046,.064)),SKN,.02) for s in(-1,1)],shiny('skin',.34,.35,.30),paint);fk=flat((.74,.33,.17),.45,.3)
    for x,z in((-.085,-.060),(-.125,-.088),(-.165,-.056),(-.100,-.108),(-.148,-.106),(.085,-.062),(.126,-.090),(.168,-.058),(.100,-.108),(.146,-.104)):q=drape(hd_,[(x,z)],0,0)[0];nr=Vector((q[0]/.0615,q[1]/.0576,q[2]/.0605)).normalized();fo=orb((0,0,0),1.,fk,(1,1,1),16);fo.matrix_world=Matrix.Translation(Vector(q))@nr.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((.0072,.0066,.0014,1))
    for s in(-1,1):eye((s*.098,-.182,.004),.074,(.10,.62,.42),gaze,shut,SKN,sg=s,big=1.06);z=.122+.030*worry*1.;limb('bw',np.array([(s*.048,-.232,z+.022*worry-.030*frown),(s*.100,-.226,z+.020),(s*.158,-.192,z-.014*worry)]),[.011,.016,.007],mt((.55,.10,.02),(.85,.22,.05),9.,.4,coat=.4),10)
    lp=mt((.62,.09,.07),(.86,.20,.15),5.,.25,coat=.8);o=.004+.030*mouth;limb('mu',np.array([(x,-.2375+1.05*x*x,-.128+(3.2-5*worry)*x*x+o*(1-(x/.052)**2)) for x in lin(-.050,.050,14)]),np.sin(lin(.3,pi-.3,14))*.0095+.002,lp,8);limb('ml',np.array([(x,-.2355+1.05*x*x,-.134+(4.-5*worry)*x*x-o*(1-(x/.052)**2)) for x in lin(-.048,.048,14)]),np.sin(lin(.3,pi-.3,14))*.0115+.002,lp,8);orb((0,-.226,-.131),.040,mt((.16,.015,.02),rough=.4),(1,.35,max(.06,mouth*.8)),16)
    for s in(-1,1):orb((s*.262,-.012,-.112),.022,GOLD())
    hc=[mt(a,b,7.,.24,coat=.9) for a,b in(((.62,.085,.012),(.96,.25,.035)),((.74,.13,.015),(1.,.36,.06)),((.50,.055,.010),(.84,.17,.025)))];r=np.random.default_rng(5)
    orb((0,.055,.050),.272,hc[0],(1.,.96,.92),40)
    for i in range(30):
        a=-.50+(pi+1.0)*i/29;cx,cy=cos(a),sin(a);f=i/29;out=1+.10*r.random();L=r.uniform(.62,.86) if .12<f<.88 else r.uniform(.50,.62);w=.016*sin(T*1.5+i*1.3)*wind;b=V(.215*cx,.045+.205*cy,.11+.03*r.random());q=[b,V(.285*cx*out,.045+.265*cy*out,-.02),V(.335*cx*out+w,.05+.30*cy*out+.01,-.20),V(.300*cx*out+w*2+.03*sin(i*2.),.05+.30*cy*out,-.20-L*.34),V(.330*cx*out+w*3.+.04*sin(i*3.1),.05+.29*cy*out-.03,-.20-L*.62),V(.300*cx*out+w*4,.045+.27*cy*out-.02,-.20-L*.80)]
        limb('lk',smooth(q,26),np.array([.035,.050,.058,.060,.058,.054,.050,.048,.050,.054,.056,.054,.048,.042,.040,.043,.046,.046,.042,.036,.031,.028,.026,.021,.014,.006])*r.uniform(.85,1.12),hc[i%3],12)
    for s in(-1,1):
        for j in range(3):limb('fr',smooth([(s*(.02+.05*j),-.175,.205),(s*(.095+.055*j),-.252+.035*j,.150-.012*j),(s*(.200+.028*j),-.196+.05*j,.045-.03*j),(s*(.246+.012*j),-.130+.05*j,-.10-.05*j),(s*(.232+.01*j)+.01*wind*sin(T*1.8+j),-.125+.05*j,-.225-.05*j)],20),np.sin(lin(.35,pi-.12,20))*.040+.006,hc[(j+(s>0))%3],12)
    if hat:tricorn(.172,1.02,((.020,.022,.060),(.060,.075,.17)))
ss_=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
NELL=((.16,.045,.19),(.38,.12,.42))
def nell(T=0,head=(0,0,0),shut=0.,gaze=(0,0),mouth=0.,worry=0.,wind=.5,frown=0.,arms=None,lean=0.,glove=((.30,.13,.05),(.60,.30,.13)),z=0.):
    """the whole of her, chest up. head: pitch, yaw, roll"""
    def f():
        coat((.20,.035,.050),(.52,.075,.085),True,(.96,.62,.12),T,strap=True);group(lambda:nellhead(T,shut,gaze,mouth,worry,wind,True,frown),(0,-.015,1.155),head)
        sl=mt((.20,.035,.050),(.52,.075,.085),6.,.42,coat=.35);cf=mt((.10,.018,.03),(.28,.04,.05),6.,.4,coat=.4);gl=mt(*glove,6.,.34,coat=.6)
        for sh,el,ha,fw,up,cu,sg,th in(arms or []):
            d=V(*ha)-V(*el);d/=np.linalg.norm(d);arm(sh,el,V(*ha)-d*.085,sl,cf);hand(ha,fw,up,cu,gl,1.12,sg,th)
    return group(f,(0,0,z),(lean,0,0))
REST=[((-.235,.01,.74),(-.375,-.03,.50),(-.33,-.16,.28),(.2,-.6,-.8),(0,-1,.5),.5,1,.5),((.235,.01,.74),(.375,-.03,.50),(.33,-.16,.28),(-.2,-.6,-.8),(0,-1,.5),.5,-1,.5)]
# ---- the others, all of the sea
def whisk(x,y,z,c,n=3,L=.16):
    for s in(-1,1):[limb('wh',smooth([(s*(x+.02*j),y+.01*j,z-.024*i),(s*(x+L*.5+.03*j),y-.04,z-.02-.034*i),(s*(x+L+.03*j),y+.0,z-.07-.045*i)],10),lin(.0075,.002,10),c,8) for i in range(n) for j in range(2)]
def bram(T,shut):
    B_=(.50,.27,.17);L=(.84,.60,.42);clay([(ell((0,0,.01),(.290,.255,.255)),B_,.01),(ell((-.105,-.215,-.085),(.135,.112,.104)),L,.03),(ell((.105,-.215,-.085),(.135,.112,.104)),L,.03),(ell((0,-.13,-.18),(.17,.14,.09)),(.62,.36,.25),.04)],shiny('wal',.30,.55,.25),lambda v,n,c:c*(1-.28*(np.sin(v[:,2]*66+np.sin(v[:,0]*9)*2)>.72)[:,None]*((v[:,2]>-.02)&(v[:,2]<.10))[:,None]))
    orb((0,-.325,-.022),.054,mt((.12,.04,.04),(.24,.08,.07),8.,.14,coat=1.),(1.25,.7,.8));iv=mt((.88,.80,.62),(1.,.95,.82),4.,.16,coat=1.)
    for s in(-1,1):eye((s*.118,-.205,.062),.052,(.20,.42,.62),(0,-.1),shut,B_,False);limb('tk',smooth([(s*.078,-.282,-.145),(s*.094,-.318,-.245),(s*.080,-.300,-.365)],14),lin(.038,.008,14),iv,16);limb('bw',np.array([(s*.060,-.258,.138),(s*.118,-.258,.158),(s*.182,-.215,.128)]),[.020,.030,.012],mt((.72,.70,.66),(.96,.94,.90),9.,.5,coat=.3),12)
    wt=mt((.74,.72,.68),(.98,.96,.92),8.,.45,coat=.3)
    for i in range(15):   # a beard like a wave breaking
        u=(i-7)/7;limb('be',smooth([(.20*u,-.165+.09*u*u,-.19),(.235*u,-.205+.10*u*u,-.30),(.215*u+.012*sin(T*1.4+i),-.215+.10*u*u,-.40-.06*(1-u*u)),(.16*u+.016*sin(T*1.6+i),-.20+.08*u*u,-.48-.10*(1-u*u))],16),np.sin(lin(.5,pi-.1,16))*.046+.006,wt,12)
    whisk(.085,-.33,-.05,wt);k=mt((.62,.26,.02),(.98,.58,.08),5.,.55,coat=.2,sheen=.4);th=lin(0,2*pi,61)[:-1];grid('kn',np.array([[(r_*(1+.022*cos(t*20))*cos(t),.03+r_*.92*(1+.022*cos(t*20))*sin(t),z_) for t in th] for r_,z_ in((.285,.115),(.300,.15),(.300,.215),(.288,.235),(.280,.26),(.262,.33),(.205,.405),(.11,.445),(.01,.455))]),k,True,1,.02);orb((0,.03,.480),.066,mt((.80,.76,.66),(.98,.95,.86),30.,.7))
def sefa(T,shut):
    K_=(.022,.030,.050);W=(.95,.96,.95)
    def paint(v,n,c):
        x,y,z=np.abs(v[:,0]),v[:,1],v[:,2];k=1-ss_(z+.085+.34*np.clip(-y-.18,0,1)*0+.03*np.sin(x*14),-.012,.012);p=1-ss_(np.sqrt(((x-.215)/.060)**2+((z-.115)/.042)**2+((y+.085)/.17)**2),.86,1.06);k=np.maximum(k*(y<.10),p)[:,None];return c*(1-k)+np.array(W)*k
    clay([(ell((0,.02,.02),(.262,.262,.260)),K_,.01),(ell((0,-.155,-.055),(.198,.180,.135)),K_,.08),(lambda p:np.maximum(ell((0,.085,.27),(.046,.150,.215))(p),-p[...,2]+.16),K_,.05)],shiny('orca',.12,1.,.06),paint,[(lambda p:np.maximum(np.abs(p[...,2]+.120-.55*p[...,0]**2)-.0045,np.maximum(p[...,1]+.17,np.abs(p[...,0])-.165)),(.25,.04,.05),.008)])
    for s in(-1,1):eye((s*.150,-.228,.030),.060,(.95,.58,.08),(-.1*s,0),shut,(.07,.10,.16),False);limb('bw',np.array([(s*.092,-.288,.098),(s*.150,-.282,.118),(s*.204,-.240,.096)]),[.006,.011,.004],flat((.10,.13,.20)),8)
    g=GOLD();tube('hp',np.array([(.040,.085+.040*cos(t),.372+.040*sin(t)) for t in lin(0,2*pi,25)[:-1]]),.0095,g,True);iv=mt((.88,.80,.62),(1.,.95,.82),4.,.16,coat=1.)
    [limb('tt',np.array([(x,-.305+.9*x*x,-.118+.55*x*x),(x,-.312+.9*x*x,-.142+.55*x*x)]),[.0115,.003],iv,8) for x in(-.10,-.064,-.028,.028,.064,.10)]
def necklace(T):
    iv=mt((.86,.78,.60),(1.,.95,.82),4.,.18,coat=.9);rd=mt((.60,.04,.03),(.95,.14,.08),4.,.2,coat=1.)
    for R_,z0,n,d in((.185,.845,13,.085),(.225,.805,15,.150)):
        for i in range(n):a=-pi+pi*(i+.5)/n;p=V(R_*cos(a),-.02+R_*.98*sin(a)*.98,z0-d*(-sin(a))**1.5);orb(tuple(p),.019,rd if i%2 else g_gold());i%2==0 and limb('th',np.array([p+V(0,-.008,-.012),p+V(0,-.020,-.045),p+V(.004,-.018,-.082)]),[.019,.016,.003],iv,10)
g_gold=GOLD
def ode(T,shut):
    K_=(.020,.024,.040);W=(.96,.95,.92)
    def paint(v,n,c):x,y,z=np.abs(v[:,0]),v[:,1],v[:,2];k=(1-ss_(np.sqrt(((x-.125)/.130)**2+((z+.005)/.150)**2),.84,1.04))*(y<-.02);return c*(1-k[:,None])+np.array(W)*k[:,None]
    clay([(ell((0,.01,.02),(.258,.250,.258)),K_,.01),(ell((0,-.05,-.10),(.190,.180,.130)),K_,.07)],shiny('puf',.30,.55,.10),paint)
    # the beak: deep, striped, and proud of itself
    X=[];C=[];o_=[]
    for j,(c0,c1,a,b) in enumerate((((.10,.14,.24),(.22,.30,.46),0.,.30),((.90,.60,.10),(1.,.82,.28),.30,.40),((.84,.16,.03),(1.,.36,.07),.40,1.))):
        grid('bk',np.array([[(lambda u,t:(.072*(1-u)**.62*cos(t)*(1-.35*max(0,sin(t))),-.205-.235*u,-.055-.05*u*u*1.3+(.128 if sin(t)>0 else .098)*(1-u**1.9)**.8*sin(t)))(u,t) for t in lin(0,2*pi,33)[:-1]] for u in lin(a,b-.0005,9)]),mt(c0,c1,4.,.14,coat=1.),True,1,.012)
    [limb('mo',np.array([(s*(.073*(1-u)**.62+.004),-.205-.235*u,-.068-.055*u*u) for u in lin(0,.93,12)]),[.0055]*12,flat((.28,.05,.03)),8) for s in(-1,1)];[orb((s*.070,-.215,-.082),.026,mt((.95,.50,.04),(1.,.74,.16),4.,.2,coat=1.)) for s in(-1,1)]
    for s in(-1,1):
        eye((s*.128,-.205,.050),.052,(.45,.20,.05),(-.05*s,0),shut,(.70,.68,.66),False);limb('er',np.array([(s*.128+.062*cos(t),-.222+.012*abs(cos(t)),.050+.066*sin(t)) for t in lin(0,2*pi,22)]),[.0085]*22,mt((.80,.10,.03),(1.,.28,.08),4.,.2,coat=1.),8);y=mt((.90,.52,.06),(1.,.84,.34),6.,.35,coat=.7)
        for i in range(6):w=.02*sin(T*2.+i+s);limb('tf',smooth([(s*.130,-.170,.135+.012*i),(s*(.215+.01*i),-.130+.02*i,.245+.02*i),(s*(.335+.012*i)+w,-.02+.05*i,.290-.006*i),(s*(.420-.006*i)+w*2,.07+.06*i,.215-.045*i)],18),np.sin(lin(.35,pi-.05,18))*.032+.003,y,10)
    r=np.random.default_rng(3);m=mt(K_,(.06,.075,.13),8.,.3,coat=.7)
    for i in range(9):a=-.9+1.8*i/8;limb('cr',smooth([(.10*sin(a),.02,.235),(.19*sin(a),.03,.350+.05*cos(a*2)),(.24*sin(a)+.015*sin(T*1.7+i),.07,.420+.06*cos(a)*(1 if i%2 else .6))],12),np.sin(lin(.6,pi-.03,12))*.040+.003,m,10)
def tam(T,shut):
    G_=(.20,.36,.50);B_=(.84,.90,.90)
    def paint(v,n,c):k=(1-ss_(v[:,2]+.075,-.035,.03))[:,None];return c*(1-k)+np.array(B_)*k
    clay([(ell((0,.05,-.01),(.205,.240,.245)),G_,.01),(ell((0,-.150,-.085),(.170,.130,.110)),G_,.06),(cap((-.335,-.105,.075),(.335,-.105,.075),.072,.072),G_,.07),(ell((0,-.16,.070),(.25,.085,.060)),G_,.06)]+[(ell((s*.355,-.110,.072),(.062,.082,.092)),G_,.04) for s in(-1,1)],shiny('ham',.16,.95,.12),paint,[(lambda p:np.maximum(ell((0,-.290,-.138),(.120,.060,.030))(p),p[...,2]+.118-.9*p[...,0]**2),(.42,.06,.08),.01)])
    iv=mt((.94,.92,.86),(1.,1.,.97),4.,.14,coat=1.);[limb('tt',np.array([(x,-.258+1.1*x*x,-.118+.9*x*x),(x,-.266+1.1*x*x,-.146+.9*x*x)]),[.0125,.002],iv,8) for x in(-.082,-.049,-.016,.016,.049,.082)]
    for s in(-1,1):eye((s*.330,-.172,.085),.082,(1.,.62,.06),(-.30*s,-.05),shut,(.28,.46,.60),False,sq=(.80,.85,1.1));orb((s*.110,-.245,.052),.012,flat((.06,.12,.18)));0
    w=mt((.02,.34,.34),(.10,.70,.64),5.,.45,coat=.3,sheen=.3);[limb('wr',np.array([((.215-.022*j)*cos(t),.06+(.225-.020*j)*sin(t),.165+.045*j+.020*sin(t*2+j)-.03*sin(t)) for t in lin(0,2*pi,40)]),[.042]*40,w,14) for j in range(4)];orb((0,.06,.30),.135,w,(1,1,.55));orb((.0,-.172,.215),.036,mt((.70,.04,.20),(1.,.22,.42),4.,.08,coat=1.,emit=.2));tube('jr',np.array([(.042*cos(t),-.190,.215+.042*sin(t)) for t in lin(0,2*pi,21)[:-1]]),.009,GOLD(),True)
CAST=dict(bram=(bram,((.55,.32,.02),(.95,.66,.08)),None,None),sefa=(sefa,((.05,.20,.24),(.12,.44,.48)),None,necklace),ode=(ode,((.24,.10,.035),(.56,.28,.11)),(.80,.14,.08),None),tam=(tam,((.16,.08,.30),(.36,.22,.62)),None,None))
# ---- what's behind them
def behind(T,side=1,R=2.4,z=1.155,warm=0.,n=16,seed=3,far=24,moonz=1.5):
    skyramp((.045,.17,.42),(.010,.028,.13),1.,(.020,.085,.27),None,T);M=(side*2.3,far,z+moonz);moon(M,R,.74,warm);disc((M[0],M[1]+2.6,M[2]),R*2.4,(.30,.52,.86),.5,2.4);r=np.random.default_rng(seed)
    for i in range(n):bpy.ops.mesh.primitive_uv_sphere_add(radius=.075*r.uniform(.6,1.4),location=(r.uniform(-3.6,3.6),11+r.random()*6,z-1.7+r.random()*.8+.05*sin(T*1.1+i)),segments=12,ring_count=8);bpy.context.object.data.materials.append(glow('bok',(1.,.56,.18),r.uniform(3,9)))
    for i in range(60):a=r.uniform(-.5,.5);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.05*r.uniform(.5,1.2),location=(30*a,34,z+r.uniform(-.5,13)));bpy.context.object.data.materials.append(glow('st',(1,.95,.82),1.6))
def lights(z=1.155,key=(1.,.86,.66),k=40,side=-1,rim=70,fill=10):
    area((side*1.3,-1.7,z+.9),(0,-.05,z-.1),k,1.1,key);area((-side*1.5,-1.3,z+.1),(0,-.05,z-.15),fill,1.4,(.62,.78,1.));area((-side*1.1,1.3,z+.8),(0,0,z),rim,.8,(.55,.78,1.));area((side*1.2,1.2,z+.5),(0,0,z),rim*.5,.8,(.70,.86,1.))
