# the people of Sunnyside, island three. Every one of them designed by hand.
# python3 gsunpeople.py all OUT who n  (everything for one person, n walk frames)  |  front OUT who...  |  sprites OUT who...  |  walker OUT who frame...  |  faces OUT who...
from gsunfig import *;from gbeasts import limb as rl,pincer;import gcast as GC
rot=rig.rot
def lids(x,y,z,s,c,e0=.25,tilt=0.,turn_=0.):
    """a heavy upper eyelid. tilt: outer corner lower (kind, tired) or higher (cross)"""
    if BL[0]:return
    m=mt(tuple(q*.85 for q in c),c,5.,.3,coat=.5)
    for g in(-1,1):
        R=rot((0,1,0),g*tilt);G=np.array([[V(g*x,y,z)+R@(V(.072*cos(a)*cos(e),.060*sin(a)*cos(e)-.0,.086*sin(e))*s) for a in lin(-pi-.25,.25,22)] for e in lin(e0,pi/2,9)]);grid('lid',G,m,False,0,.007*s)
def lashes(x,y,z,s=1.,c=(.02,.015,.03)):
    if BL[0]:return
    m=mt(c,rough=.3)
    for g in(-1,1):[rl('ls',np.array([V(g*x,y,z)+V(g*.060*cos(a)*s,-.028*s,.074*sin(a)*s),V(g*x,y,z)+V(g*(.100*cos(a)+.010)*s,-.045*s,(.108*sin(a)+.006)*s)]),[.006*s,.002*s],m,8) for a in(.30,.72)]
def blush(cs,r=.055,c=(.95,.25,.22),a=.45):
    def f(v,n,col):b=np.clip(sum(np.exp(-((v-V(*p))**2).sum(1)/r**2) for p in cs),0,1)*a;return col*(1-b[:,None])+np.array(c)*b[:,None]
    return f
def whisk(x,y,z,c=(.95,.92,.86),L=.16,n=3,r=.0045):
    w=mt(c,rough=.4);[tube('wh',np.array([(g*x,y,z-.018*i),(g*(x+L*.55),y+.01,z+.004-.034*i),(g*(x+L),y+.06,z-.005-.050*i)]),r,w) for g in(-1,1) for i in range(n)]
CANE=lambda:mt((.30,.12,.04),(.66,.34,.13),6.,.22,coat=.9)
def hand_(b,sd):Sh,E,W_,f=b.A[sd];return W_+f*.055,f
def staff(b,sd,top,m,r=.020,low=0.,lean=.10,out=0.):
    """something long held upright in a fist"""
    h,f=hand_(b,sd);h=h+V(0,-.02,0);z0=b.base[2]*0+low;d=V(out,-lean,1.);a=h+d*(z0-h[2]);e=h+d*(top-h[2]);cylm('st',tuple(a),tuple(e),r,m,14);return a,e,h
def book(b,sd,c,w=.11,h=.15):
    """a fat book tucked in the crook of an arm"""
    Sh,E,W_,f=b.A[sd];g=1 if sd=='L' else -1;p=W_+V(-g*.050,-.045,.035);R=rot((0,0,1),g*.25)@rot((1,0,0),-.25);L=K.Lot(3);L.box(p,(w*.92,.030,h*.92),R);L.done('pg',mt((.88,.80,.62),(.98,.94,.82),30.,.5),.006);L=K.Lot(4)
    for s in(-1,1):L.box(p+R@V(0,s*.036,0),(w,.010,h),R)
    L.box(p+R@V(g*w,0,0),(.012,.040,h),R);L.done('cv',mt(tuple(x*.6 for x in c),c,6.,.25,coat=.8),.008);return p,R
# ------------------------------------------------------------------ Miss Fairweather, a swan. Keeps the register, and everybody's sorrow
def fairweather():
    W_=(.97,.965,.95);P=[(cap((0,.030,-.27),(0,.065,-.10),.098,.090),W_,.01),(cap((0,.065,-.10),(0,.035,.09),.090,.084),W_,.03),(cap((0,.035,.09),(0,-.03,.22),.084,.10),W_,.03),(ell((0,-.045,.285),(.178,.180,.158)),W_,.04)]
    clay(P,shiny('swan',.30,.55,.30),blush([(s*.135,-.15,.245) for s in(-1,1)],.055,a=.50));k=mt((.030,.022,.030),(.09,.07,.08),8.,.15,coat=1.);o=mt((.96,.36,.03),(1.,.56,.08),4.,.14,coat=1.)
    rl('bk',np.array([(0,-.165,.270),(0,-.245,.262),(0,-.330,.240),(0,-.395,.222)]),[.064,.058,.050,.034],o,22,.62);rl('tip',np.array([(0,-.400,.222),(0,-.418,.212)]),[.026,.018],k,14,.7);orb((0,-.208,.322),.036,k,(1.05,.9,.95));[rl('ms',np.array([(s*.022,-.205,.305),(s*.058,-.185,.312)]),[.018,.008],k,12) for s in(-1,1)]
    tube('mo',np.array([(s*.056,-.215-.16*t,.246-.026*t+.018*(1-t)**3) for s in(1,) for t in lin(0,1,10)]),.0045,mt((.50,.10,.02)));tube('mo',np.array([(-.056,-.215-.16*t,.246-.026*t+.018*(1-t)**3) for t in lin(0,1,10)]),.0045,mt((.50,.10,.02)))
    eyes(.105,-.182,.330,.86,(.10,.34,.62),W_);lids(.105,-.182,.330,.86,(.70,.80,.94),.88,.18);lashes(.105,-.190,.330,.86)
    s=mt((.90,.66,.28),(1.,.84,.46),22.,.45,coat=.35);T=lambda P:.92*P@rot((1,0,0),-.46).T@rot((0,1,0),.16).T+V(.012,.060,.392);hat_([(.110,.008),(.275,-.004),(.282,.006),(.275,.018),(.152,.020),(.150,.095),(.142,.106),(.002,.108)],s,T);hat_([(.153,.022),(.160,.028),(.159,.066),(.151,.071)],mt((.10,.34,.72),(.22,.52,.92),6.,.3,coat=.6),T)
    rb=mt((.10,.34,.72),(.22,.52,.92),6.,.3,coat=.6);q=V(.150,.010,.452);[orb(tuple(q+V(.02,0,z)),.036,rb,(.75,.7,1.1),14) for z in(-.034,.034)];orb(tuple(q+V(.026,-.01,0)),.020,rb,seg=12);[orb((.090*cos(a),.045+.096*sin(a),-.195),.019,mt((.94,.92,.90),(1.,.98,.94),3.,.1,coat=1.),seg=12) for a in lin(0,2*pi,18)[:-1]]
def stripes(c,n=18,w=.0,top=.555,hem=None):
    def f(q,col):
        k=q['z'];a=np.arctan2(q['w'][:,1],q['w'][:,0]);s=(np.sin(a*n)>w)&(k<top)&(k>.145);arm=np.zeros(len(k),bool)
        r_=np.abs(q['w'][:,0]);arm|=(r_>.235)&(k>.42);s&=~arm;col=np.where(s[:,None],np.array(c),col)
        if hem:col=np.where(((k<hem[0])&(k>.10)&~arm&(np.hypot(q['w'][:,0],q['w'][:,1])>.16))[:,None],np.array(hem[1]),col)
        return col
    return f
def fair_x(b):
    p,R=book(b,'L',(.70,.09,.07),.105,.140);tube('rb',np.array([p+R@V(-.02,-.05,z) for z in(-.14,0,.14)]),.008,mt((.98,.80,.20),rough=.3));f=mt((.95,.95,.97),(1.,1.,1.),6.,.35,coat=.5)
    for s in(-1,1):     # folded wings, where a bustle would be
        for i in range(4):q=b.Wp(np.array([(s*(.12-.01*i),.10+.01*i,.60-.02*i),(s*(.16-.02*i),.20+.02*i,.50-.02*i),(s*(.07-.015*i),.30+.025*i,.47+.01*i)]));rl('wg',smooth(q,10),np.sin(lin(.5,pi-.3,10))*.062,f,12)
# ------------------------------------------------------------------ Tilly Larkin, eight, a harvest mouse with ink on her arm
MF=(.86,.50,.19);MC=(.98,.88,.70)
def tilly():
    P=[(ell((0,0,0),(.265,.240,.232)),MF,.01),(ell((-.070,-.185,-.085),(.115,.105,.085)),MC,.05),(ell((.070,-.185,-.085),(.115,.105,.085)),MC,.05),(ell((0,-.10,-.14),(.16,.15,.08)),MC,.05),(ell((0,-.255,-.050),(.050,.045,.042)),MC,.03)]
    clay(P,shiny('mouse',.34,.4,.28),blush([(s*.175,-.17,-.085) for s in(-1,1)],.055,a=.5));f=mt(tuple(c*.8 for c in MF),MF,6.,.35,coat=.4);pk=mt((.90,.46,.42),(1.,.66,.58),5.,.35,coat=.5)
    for s in(-1,1):o=orb((s*.235,.045,.205),.158,f,(1,.32,1.05),32);o.rotation_euler=(0,0,-s*.30);o=orb((s*.237,.010,.205),.118,pk,(1,.22,1.05),28);o.rotation_euler=(0,0,-s*.30)
    orb((0,-.300,-.035),.030,mt((.86,.25,.28),(.98,.42,.42),6.,.12,coat=1.),(1.25,.8,.9));eyes(.108,-.205,.030,1.20,(.20,.09,.03),MF);[rl('bw',np.array([(s*.060,-.222,.176),(s*.108,-.218,.186),(s*.158,-.185,.160)]),[.008,.013,.006],mt((.50,.24,.08),(.66,.34,.12),9.,.4,coat=.4),10) for s in(-1,1)];whisk(.10,-.262,-.060,L=.17)
    smile(.040,-.290,-.118,8.,2.);[orb((x,-.288,-.132),.014,mt((.99,.97,.90),rough=.15,coat=1.),(.8,.5,1.15),10) for x in(-.0125,.0125)]
    h=mt((.50,.22,.07),(.72,.36,.12),7.,.3,coat=.6);[rl('ft',smooth([(x,-.06,.215),(x*1.5,-.15,.240),(x*2.3+.02,-.215,.165)],8),[.040,.046,.048,.045,.038,.030,.018,.006],h,12,.7) for x in(-.050,-.012,.028)]
    r_=mt((.78,.04,.05),(.96,.13,.10),5.,.2,coat=.8);q=V(-.155,-.07,.215);[orb(tuple(q+V(d*.060,0,.012)),.052,r_,(1.15,.55,.85),16) for d in(-1,1)];orb(tuple(q+V(0,-.015,.010)),.026,r_,seg=12)
def ink_x(b):
    """ASK ABOUT THE BOATS, and a bit more further up"""
    Sh,E,W_,f=b.A['L'];d=nz(W_-E);n=nz(V(.10,-.35,1.)-d*(V(.10,-.35,1.)@d));e=np.cross(d,n);m=mt((.015,.03,.22),rough=.35);rg=np.random.default_rng(5)
    for j,u in enumerate((-.62,-.05,.52)):
        x=.030
        while x<.128:
            l=rg.uniform(.020,.036);r0=lambda t:.060-.008*(t/.15);P=[E+d*(x+l*k)+(n*cos(u+.10*sin(k*9+j))+e*sin(u+.10*sin(k*9+j)))*r0(x) for k in lin(0,1,7)];tube('ink',np.array(P),.0068,m);x+=l+.013
    h,f=hand_(b,'R');a=nz(V(-.30,-.25,1.));w=mt((.42,.20,.08),(.90,.66,.36),22.,.35,coat=.4);rl('ql',np.array([h-a*.07+a*.40*t+V(-.05*t*t,0,0)+V(0,-.05,0) for t in lin(0,1,12)]),np.array([.006,.009,.010,.014,.030,.040,.043,.041,.035,.026,.015,.004]),w,12,.35);rl('nb',np.array([h-a*.115+V(0,-.05,0),h-a*.065+V(0,-.05,0)]),[.003,.009],mt((.02,.04,.24),rough=.15,coat=1.),8)
    q=lin(0,1,26);pk=mt((.86,.42,.36),(.96,.60,.50),6.,.3,coat=.6);P=np.stack([.07*np.sin(q*5)+.10*q,.13+.26*q+.03*np.sin(q*4),.50-.34*np.sin(q*2.4)+.40*q**2.2],1);rl('tl',b.Wp(P),lin(.026,.009,26),pk,10)
# ------------------------------------------------------------------ Mr Pargeter, a badger. Paints the town white every night
def pargeter():
    K_=(.045,.040,.050);W_=(.96,.94,.90)
    def paint(v,n,c):
        x,y,z=np.abs(v[:,0]),v[:,1],v[:,2];w0=.040+.020*np.clip(z+.1,0,1);w1=.150+.06*np.clip(y+.05,0,.3)+.02*(y<-.2);k=1/(1+np.exp(-(x-w0)*260))*1/(1+np.exp((x-w1)*200));k=k*(z>-.13);back=np.clip((y-.03)*14,0,1)*np.clip((.235-x*0-np.hypot(x-.0,z-.25)*0),0,1)*0
        g=np.clip((y-.08)*10,0,1);c=c*(1-k[:,None])+np.array(K_)*k[:,None];return c*(1-g[:,None])+np.array((.30,.29,.30))*g[:,None]
    clay([(ell((0,0,.0),(.255,.245,.235)),W_,.01),(ell((0,-.175,-.075),(.120,.140,.100)),W_,.06),(ell((0,-.12,-.13),(.17,.15,.08)),W_,.05)],shiny('badg',.36,.35,.2),paint)
    for s in(-1,1):orb((s*.205,.035,.175),.070,mt(K_,(.10,.09,.11),6.,.35,coat=.4),(1,.55,1));orb((s*.210,.005,.185),.046,mt((.90,.86,.80),rough=.4),(1,.4,1))
    orb((0,-.315,-.055),.046,mt((.015,.012,.016),(.07,.05,.06),8.,.1,coat=1.),(1.25,.75,.85));eyes(.102,-.205,.040,.98,(.72,.36,.05),K_);lids(.102,-.205,.040,.98,(.20,.18,.21),.70,.22);[rl('bw',np.array([(s*.055,-.240,.150),(s*.108,-.236,.143),(s*.160,-.205,.110)]),[.012,.018,.008],mt((.70,.68,.66),(.92,.90,.86),9.,.4,coat=.4),10) for s in(-1,1)];tube('mo',np.array([(x,-.290+1.1*x*x,-.140+1.5*x*x) for x in lin(-.055,.055,12)]),.0065,mt((.16,.08,.07)))
    for s in(-1,1):rl('mu',smooth([(s*.012,-.305,-.100),(s*.070,-.300,-.118),(s*.125,-.245,-.165)],10),.026*np.sin(lin(.9,pi-.1,10))+.003,mt((.80,.78,.74),(.98,.96,.92),9.,.4,coat=.3),12)
    p=mt((.84,.80,.68),(.98,.95,.84),18.,.5,coat=.25);A=lin(0,2*pi,49)[:-1]       # a hat folded out of old newspaper, the way painters do
    T=lambda P:.94*P@rot((1,0,0),-.34).T+V(0,.050,.190);grid('hat',np.array([[T(V(.245*q*cos(a)*(1+.10*h),(.215*(1-.80*h))*q*sin(a),h*(.115+.120*(1-min(1,abs(cos(a)))**1.5)))) for a in A] for q,h in((1.0,-.05),(1.03,.3),(1.0,.62),(.92,.98),(.70,1.0),(.01,1.0))]),p,True,1,.010);grid('br',np.array([[T(V(.262*q*cos(a),.232*q*sin(a),h+.055*abs(cos(a))**3)) for a in A] for q,h in((.98,-.015),(1.05,.03),(1.02,.072))]),p,True,1,.014)
    i_=mt((.25,.25,.30));[tube('nw',np.array([T(V(.268*cos(a),.238*sin(a),z+.05*abs(cos(a))**3)) for a in lin(-1.95+j*.1,-1.20,10)]),.0045,i_) for j,z in enumerate((.008,.028,.048))];[orb(tuple(T(V(*q))),r,mt((.99,.99,.97),rough=.1,coat=1.),(1,.5,1),12) for q,r in(((.16,-.19,.09),.022),((-.10,-.215,.10),.016))]
SPL=np.random.default_rng(11).uniform((-.30,-.25,.05),(.30,.25,.95),(46,3));SPR=np.random.default_rng(12).uniform(.018,.044,46)
def splat(q,col):
    w=q['w']+V(0,0,.49);d=np.full(len(w),9.)
    for p,r in zip(SPL,SPR):pp=p.copy();pp[1]=-.16 if p[1]<0 else .15;s=(w-pp)*V(1,.55,.8);d=np.minimum(d,np.linalg.norm(s,axis=1)-r)
    k=np.clip(-d*130+.5,0,1)[:,None];return col*(1-k)+np.array((.99,.985,.96))*k
def parg_x(b):
    h,f=hand_(b,'R');m=CANE();w=mt((.97,.97,.95),(1.,1.,.98),5.,.07,coat=1.);g=metal('fer',(.80,.82,.88),.2);d=nz(V(-.16,-.45,.95));cylm('hd',tuple(h-d*.16),tuple(h+d*.16),.020,m,14);e=np.cross(d,V(0,1,.2));e/=np.linalg.norm(e);n=np.cross(e,d);R=np.stack([e,n,d],1)
    L=K.Lot(2);L.box(h+d*.185,(.085,.030,.035),R);L.done('fe',g,.010);L=K.Lot(3);L.box(h+d*.245,(.083,.028,.050),R);L.done('bz',mt((.50,.30,.12),(.80,.56,.28),20.,.5),.012);L=K.Lot(4);L.box(h+d*.300,(.086,.034,.040),R);L.done('pt',w,.020);[rl('dr',np.array([h+d*.29+e*x+V(0,-.03,0),h+d*.27+e*x+V(0,-.035,-l)]),[.011,.015],w,10) for x,l in((-.05,.06),(.03,.10))]
    h,f=hand_(b,'L');c=h+V(.02,-.01,-.20);z=lambda r,y:np.array([c+V(r*cos(a),r*sin(a),y) for a in lin(0,2*pi,33)[:-1]]);grid('pl',np.stack([z(.002,-.10),z(.080,-.10),z(.098,.06),z(.090,.06),z(.086,.040)]),mt((.07,.20,.42),(.16,.40,.70),5.,.18,coat=1.),True,1,0);grid('wp',np.stack([z(.092,.046),z(.002,.050)]),w,True);tube('hp',np.array([c+V(0,.096*cos(a),.055+.135*sin(a)) for a in lin(0,pi,16)]),.007,g);[rl('dp',np.array([c+V(.098*cos(a),.098*sin(a),.055),c+V(.094*cos(a),.094*sin(a),.055-l)]),[.014,.017],w,10) for a,l in((-1.9,.09),(-1.4,.05),(-.9,.11),(-.2,.06))]
# ------------------------------------------------------------------ Mrs Nettlefold, a red and white cow. Farms the yellow hill, and keeps hitting a boat
def nettlefold():
    B_=(.56,.20,.065);W_=(.97,.94,.88);PK=(.95,.60,.52)
    def paint(v,n,c):x,z=v[:,0],v[:,2];k=np.clip((.050+.045*np.sin(z*11+1.)-np.abs(x-.01))*60,0,1)*(v[:,1]<.1)*(z>-.10)*(c[:,1]<.35);return c*(1-k[:,None])+np.array(W_)*k[:,None]
    clay([(ell((0,0,.01),(.250,.240,.240)),B_,.01),(ell((0,-.185,-.105),(.172,.130,.112)),PK,.05),(cap((0,-.04,.18),(0,-.10,.20),.09,.07),B_,.05)],shiny('cow',.34,.45,.25),paint)
    for s in(-1,1):orb((s*.065,-.300,-.078),.024,mt((.40,.10,.10),rough=.3),(.8,.45,1.1),12);o=orb((s*.315,.02,.060),.105,mt((.42,.14,.045),(.60,.24,.08),6.,.4,coat=.4),(1.15,.35,.62),22);o.rotation_euler=(0,s*.38,0);o=orb((s*.318,-.014,.055),.074,mt(PK,rough=.4),(1.15,.28,.58),18);o.rotation_euler=(0,s*.38,0)
    iv=mt((.80,.68,.46),(.99,.94,.80),4.,.15,coat=1.);[rl('hn',smooth([(s*.190,.01,.165),(s*.335,.0,.215),(s*.385,-.02,.345)],14),lin(.050,.010,14),iv,16) for s in(-1,1)];eyes(.112,-.205,.050,1.06,(.22,.10,.04),B_);lashes(.112,-.212,.050,1.0);brows(.112,-.235,.160,1.0,((.30,.09,.03),(.44,.15,.05)),.002);tube('mo',np.array([(x,-.308+.9*x*x,-.158+1.6*x*x) for x in lin(-.085,.085,16)]),.0070,mt((.45,.12,.12)))
    s=mt((.84,.58,.20),(1.,.80,.38),26.,.5,coat=.3);T=lambda P:.95*P@rot((1,0,0),-.36).T+V(0,.065,.212);A=lin(0,2*pi,49)[:-1];hat_([(.10,.010),(.250,-.006),(.315,-.030),(.322,-.022),(.312,-.012),(.165,.022),(.158,.100),(.115,.140),(.002,.148)],s,T);hat_([(.167,.022),(.174,.028),(.170,.062),(.160,.068)],mt((.10,.36,.10),(.22,.56,.16),6.,.3,coat=.6),T)
    gd=mt((.90,.56,.08),(1.,.78,.22),7.,.25,coat=.7)
    for k,(x,l) in enumerate(((.10,.20),(.135,.17),(.07,.16))):
        a,e=T(V(x,-.155,.04)),T(V(x+.07+.02*k,-.20,.04+l));rl('wh',np.array([a,e]),[.006,.005],gd,8);[orb(tuple(a+(e-a)*(.50+.11*j)+V(.013*(-1)**j,0,0)),.018,gd,(.8,.8,1.4),10) for j in range(5)]
def nettle_x(b):
    r_=mt((.72,.05,.04),(.95,.15,.10),9.,.35,coat=.4);a=lin(0,2*pi,40)[:-1];tube('nk',b.W([(.112*cos(t),-.005+.108*sin(t),.865+.014*sin(t)) for t in a]),.034,r_,True);[rl('kt',b.W([(0,-.115,.855),(s*.045,-.160,.825),(s*.070,-.172,.770)]),[.022,.027,.010],r_,10,.6) for s in(-1,1)]
    a_,e_,h=staff(b,'R',1.02,CANE(),.019,lean=.02,out=-.24);st=mt((.50,.58,.70),(.86,.92,.98),4.,.14,coat=1.);d=nz(e_-a_);rl('nk',np.array([e_-d*.02,e_+d*.05,e_+d*.06+V(0,-.07,-.01)]),[.022,.020,.018],st,12);L=K.Lot(2);L.box(e_+V(0,-.115,-.03),(.095,.012,.062),rot((1,0,0),-.35));L.done('ho',st,.010)
def apron(c,c2=None,x0=.125,z0=.16,bib=True,n=9):
    def f(q,col):
        w=q['w'];z=q['z'];k=(w[:,1]<-.05)&(np.abs(w[:,0])<x0+.12*np.clip(.55-z,0,1))&(z<.60)&(z>z0);k|=bib*(w[:,1]<-.05)&(np.abs(w[:,0])<.085)&(z>=.55)&(z<.74);cc=np.broadcast_to(np.array(c),col.shape).copy()
        if c2:s=np.sin(w[:,0]*n*2*pi/.30)>0;cc[s]=c2
        return np.where(k[:,None],cc,col)
    return f
# ------------------------------------------------------------------ Barty Quill, a tortoise. The oldest person here, and he sleeps in a hammock
BQ=(.52,.56,.25)
def barty():
    L_=(.78,.76,.46);clay([(cap((0,.02,-.26),(0,.0,-.10),.115,.125),(.60,.60,.32),.01),(ell((0,0,.02),(.215,.225,.215)),BQ,.05),(ell((0,-.150,-.060),(.145,.120,.100)),L_,.06),(ell((0,-.255,-.035),(.060,.040,.040)),L_,.04)],shiny('tort',.40,.35,.2),lambda v,n,c:(lambda s:c*(1-.20*s[:,None]))(np.clip(np.sin(v[:,2]*88)*2-.9,0,1)*(v[:,2]<-.14)+np.clip(np.sin(v[:,2]*75+np.sin(v[:,0]*13))*2-1.2,0,1)*(v[:,2]>.10)*(v[:,1]<0)),[(ell((0,-.290,-.100),(.095,.060,.010)),(.42,.28,.14),.012)])
    [orb((s*.022,-.292,-.015),.008,mt((.22,.18,.08)),seg=8) for s in(-1,1)];eyes(.098,-.180,.050,1.08,(.26,.42,.20),BQ);lids(.098,-.180,.050,1.08,(.62,.64,.32),.66,.26);w=mt((.86,.85,.82),(1.,.99,.96),9.,.4,coat=.3)
    for s in(-1,1):rl('bw',smooth([(s*.040,-.222,.158),(s*.105,-.220,.185),(s*.190,-.170,.132)],9),[.014,.022,.028,.032,.032,.029,.024,.017,.007],w,12);rl('tu',smooth([(s*.02,-.235,-.145),(s*.05,-.235,-.200),(s*.03,-.225,-.245)],8),[.020,.027,.031,.032,.029,.022,.014,.005],w,12)
    g=metal('wire',(.95,.66,.22),.2)
    for s in(-1,1):tube('gl',np.array([(s*.092+.062*cos(t),-.268-.006*sin(t),-.022+.060*sin(t)) for t in lin(pi-.0,2*pi,18)]+[(s*.092+.062,-.268,-.022)][:0]),.0060,g);tube('gt',np.array([(s*.092-.062,-.268,-.022),(s*.092+.062,-.268,-.022)]),.0060,g);tube('ar',np.array([(s*.154,-.266,-.022),(s*.208,-.13,.02),(s*.212,-.02,.04)]),.005,g)
    tube('br',np.array([(-.030,-.268,-.022),(0,-.300,-.012),(.030,-.268,-.022)]),.006,g)
    A=lin(0,2*pi,41)[:-1];c1,c2=mt((.10,.28,.56),(.18,.42,.74),8.,.5,coat=.2),mt((.92,.88,.78),(1.,.97,.90),8.,.5,coat=.2);C_=smooth([(0,.02,.120),(0,.03,.225),(.05,.05,.335),(.175,.05,.375),(.285,.03,.290),(.320,.01,.165)],31);R=np.interp(lin(0,1,31),[0,.2,.45,.7,1],[.224,.205,.135,.080,.036])     # a nightcap
    X=[]
    for i in range(31):t=C_[min(30,i+1)]-C_[max(0,i-1)];t/=np.linalg.norm(t);e1=np.cross(V(0,1,0),t);e1/=np.linalg.norm(e1);e2=np.cross(t,e1);X.append([C_[i]+(e1*cos(a)+e2*sin(a))*R[i] for a in A])
    X=np.array(X);[grid('nc',(X+V(0,.030,.030))[5*j:5*j+6],c1 if j%2==0 else c2,True,1,.006) for j in range(6)];tube('rm',np.array([(.226*cos(a),.045+.226*sin(a),.158-.030*sin(a)) for a in A]),.036,c2,True);orb(tuple(C_[-1]+V(.005,.03,-.015)),.058,c2)
HEX=[V(x,0,z) for x,z in((0,.0),(0,.20),(0,-.20),(.17,.10),(-.17,.10),(.17,-.11),(-.17,-.11),(.30,0),(-.30,0),(.16,.28),(-.16,.28),(.16,-.29),(-.16,-.29),(.30,.2),(-.30,.2),(.30,-.2),(-.30,-.2),(0,.38),(0,-.38))]
def barty_x(b):
    def paint(v,n,c):
        D=np.stack([np.hypot(v[:,0]-h[0],(v[:,2]-h[2])) for h in HEX],1);S=np.sort(D,1);e=np.clip((S[:,1]-S[:,0])/.030,0,1);k=np.clip((.085-S[:,0])*18,0,1)*.45;rim=v[:,1]<-.005;q=np.array((.30,.12,.040))*(1-e[:,None])+np.array((.66,.34,.10))*e[:,None];q=q*(1-k[:,None])+np.array((.90,.60,.22))*k[:,None];return np.where(rim[:,None],np.array((.86,.66,.32)),q)
    def dome(p):
        d=np.stack([np.hypot(p[...,0]-h[0],p[...,2]-h[2]) for h in HEX],-1);d.sort(-1);return np.maximum(ell((0,0,0),(.300,.215,.345))(p)+.012*np.clip(1-(d[...,1]-d[...,0])/.035,0,1),-p[...,1]-.02)
    o=clay([(lambda p:np.maximum(ell((0,-.01,0),(.315,.05,.360))(p),-9),(.8,.6,.3),.01),(dome,(.6,.3,.1),.01)],shiny('shell',.18,.95,.1),paint);M=np.eye(4);M[:3,:3]=b.Rc;M[:3,3]=b.W([(0,.125,.640)])[0];o.matrix_world=Matrix(M.tolist())@Matrix.Diagonal((2.6,2.6,2.6,1))
    a_,e_,h=staff(b,'R',.56,CANE(),.020,lean=.05);rl('ck',np.array([e_,e_+V(0,-.005,.05),e_+V(0,-.05,.075),e_+V(0,-.095,.045)]),[.021]*4,CANE(),12)
# ------------------------------------------------------------------ Mr Coyle, the curate, a hare. Please don't ask about the stones
CH=(.62,.42,.25);CC=(.95,.87,.74)
def coyle():
    clay([(ell((0,0,.0),(.222,.235,.235)),CH,.01),(ell((-.050,-.190,-.090),(.088,.095,.075)),CC,.04),(ell((.050,-.190,-.090),(.088,.095,.075)),CC,.04),(ell((0,-.11,-.14),(.13,.13,.07)),CC,.05)]+[(ell((s*.195,-.03,-.09),(.065,.09,.085)),(.74,.56,.38),.05) for s in(-1,1)]+[(ell((s*.112,-.180,.045),(.080,.050,.092)),(.90,.78,.60),.03) for s in(-1,1)],shiny('hare',.42,.3,.25))
    f=mt((.48,.30,.17),CH,7.,.42,coat=.3);pk=mt((.88,.52,.44),(.98,.70,.60),5.,.4,coat=.4);k=mt((.05,.035,.04),(.13,.09,.09),7.,.4,coat=.3)
    def ear(s,pts):
        P=smooth(pts,22);w=np.interp(lin(0,1,22),[0,.15,.5,.8,.94,1],[.050,.066,.086,.066,.036,.006]);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];F=V(s*.25,-1,0);F/=np.linalg.norm(F);X=[];Y=[]
        for p,d,ww in zip(P,t,w):e=np.cross(d,F);e/=np.linalg.norm(e);n=np.cross(e,d);X.append([p+e*ww*cos(a)+n*ww*.36*sin(a) for a in lin(0,2*pi,21)[:-1]]);Y.append([p+e*ww*.66*u-n*ww*(.10+.30*(1-u*u))*1. for u in lin(-1,1,9)])
        sg=-1 if np.cross(np.cross(t[3],F),t[3])@F>0 else 1;X=np.array(X);grid('er',X[:18],f,True,1);grid('et',X[17:],k,True,1);Y=np.array([[q for q in row] for row in Y]);d_=F;Y=np.array([[P[i]+np.cross(t[i],F)/np.linalg.norm(np.cross(t[i],F))*w[i]*.62*u+F*w[i]*(.30+.14*(1-u*u)) for u in lin(-1,1,9)] for i in range(2,19)]);grid('ei',Y,pk,False,1,.004)
    ear(1,[(.085,.03,.19),(.120,.045,.36),(.155,.05,.53),(.165,.045,.66)]);ear(-1,[(-.085,.03,.19),(-.125,.045,.35),(-.185,.02,.475),(-.300,-.05,.455)])
    orb((0,-.285,-.052),.030,mt((.70,.24,.24),(.88,.40,.38),7.,.2,coat=.9),(1.2,.75,.85));eyes(.112,-.205,.045,1.12,(.90,.50,.06),CH,turn_=.012);m=mt((.32,.18,.09),(.46,.28,.15),8.,.4,coat=.3);[rl('bw',np.array([(s*.045,-.236,.185),(s*.110,-.232,.170),(s*.165,-.195,.128)]),[.013,.018,.007],m,10) for s in(-1,1)];whisk(.095,-.262,-.072,L=.17);tube('mo',np.array([(x,-.276+1.2*x*x,-.135-2.6*x*x+.006*sin(x*120)) for x in lin(-.042,.042,18)]),.0062,mt((.34,.12,.10)));[orb((x,-.274,-.150),.0135,mt((.99,.97,.90),rough=.15,coat=1.),(.8,.5,1.2),10) for x in(-.012,.012)]
    h=mt((.66,.62,.58),(.86,.83,.78),8.,.4,coat=.3);[rl('tf',np.array([(x*.5,-.04,.215),(x,-.09,.275),(x*1.9,-.14,.262)]),[.026,.026,.006],h,10) for x in(-.045,0,.04)]
def coyle_x(b):
    w=mt((.94,.94,.93),(1.,1.,1.),8.,.3,coat=.5);a=lin(0,2*pi,40)[:-1];[tube('cl',b.W([(.094*cos(t),.0+.092*sin(t),z+.010*sin(t)) for t in a]),.020,w,True) for z in(.850,.878)]
    for s in(-1,1):grid('bd',b.W(np.array([[(s*(.026+.012*u)+.022*(1+.4*u)*v,-.150-.040*u-.012*abs(v),.845-.135*u) for v in lin(-1,1,5)] for u in lin(0,1,8)]).reshape(-1,3)).reshape(8,5,3),w,False,1,.012)
    [orb(tuple(b.W([(0,-.172-.004*i-.02*(z<.56)-.06*max(0,.5-z),z)])[0]),.014,mt((.10,.09,.13),(.30,.28,.36),4.,.1,coat=1.),(1,.6,1),12) for i,z in enumerate((.665,.60))];p,R=book(b,'L',(.05,.16,.14),.075,.105);g=metal('gold',(1.,.66,.16),.16);L=K.Lot(7);L.box(p+R@V(-.0,-.050,.01),(.010,.006,.055),R);L.box(p+R@V(0,-.050,.030),(.032,.006,.010),R);L.done('x',g,.003)
# ------------------------------------------------------------------ Sergeant Lovage, a lobster in the Admiralty's blue. Would like to go home
LR=(.84,.12,.040)
def lovage():
    LT=(1.,.46,.22);clay([(ell((0,.02,.0),(.232,.250,.235)),LR,.01),(ell((0,-.115,-.085),(.190,.160,.120)),LT,.05),(cap((0,-.17,.075),(0,-.305,.085),.060,.012),LR,.04)],shiny('lob',.16,1.,.15),spots(30.,.45,(.50,.03,.02),.55,.0))
    m=mt((.58,.045,.018),(.95,.20,.06),6.,.16,coat=1.);c=mt((.98,.60,.30),(1.,.76,.44),5.,.2,coat=.9)
    for s in(-1,1):rl('sk',np.array([(s*.10,-.15,.03),(s*.120,-.205,.055)]),[.055,.052],m,14)
    eyes(.122,-.222,.060,1.04,(.10,.36,.50),LR);lids(.122,-.222,.060,1.04,(.96,.34,.16),.74,.28)
    for s in(-1,1):         # antennae, which have given up
        P=smooth([(s*.075,-.235,-.015),(s*.19,-.330,.040),(s*.33,-.28,.030),(s*.42,-.17,-.13),(s*.43,-.09,-.36)],36);rl('an',P,lin(.026,.006,36)*(1+.10*np.sin(lin(0,90,36))),m,12);[rl('a2',smooth([(s*.040,-.265,.0),(s*(.055+.03*j),-.345,.050),(s*(.10+.05*j),-.385,.028)],10),lin(.012,.004,10),m,8) for j in(0,1)]
        for j in range(3):rl('mu',smooth([(s*.018,-.262,-.080-.008*j),(s*(.080+.02*j),-.290,-.085-.030*j),(s*(.145-.01*j),-.255,-.135-.040*j)],10),.021*np.sin(lin(.9,pi-.12,10))+.003,c,10)
    tube('mo',np.array([(x,-.258+.8*x*x,-.158-1.3*x*x) for x in lin(-.050,.050,12)]),.0070,mt((.36,.03,.02)))
    n=mt((.020,.045,.150),(.050,.105,.290),12.,.35,coat=.5);g=metal('gold',(1.,.66,.16),.16);T=lambda P:P*V(.92,.92,.80)@rot((1,0,0),-.34).T+V(0,.055,.178);hat_([(.190,-.01),(.205,.005),(.200,.03),(.178,.14),(.208,.235),(.205,.250),(.002,.245)],n,T);a=lin(0,2*pi,49)[:-1];[tube('tr',np.array([T(V(r*cos(t),r*sin(t),z)) for t in a]),q,g,True) for r,z,q in((.206,.012,.013),(.209,.240,.014))]
    k=mt((.012,.012,.018),(.05,.05,.06),6.,.1,coat=1.);grid('pk',np.array([[T(V((.198+.095*u*sin(t)**.6)*cos(t),-(.198+.095*u*sin(t)**.6)*sin(t),.010-.045*u)) for t in lin(.25,pi-.25,24)] for u in lin(0,1,6)]),k,False,1,.014);o=orb(tuple(T(V(0,-.205,.13))),.056,g,(1,.35,1.15));[orb(tuple(T(V(.030*cos(t),-.228,.13+.034*sin(t)))),.010,g,seg=8) for t in lin(0,2*pi,9)[:-1]];w=mt((.90,.90,.92),(1.,1.,1.),9.,.5,coat=.2);rl('pm',np.array([T(V(0,-.222,z)) for z in(.20,.27,.36,.44)]),[.022,.046,.050,.026],w,16);rl('pr',np.array([T(V(0,-.222,z)) for z in(.195,.235)]),[.026,.040],mt((.75,.05,.04),(.92,.14,.10),rough=.3,coat=.6),14)
def lovage_x(b):
    m=mt((.58,.045,.018),(.95,.20,.06),6.,.16,coat=1.);be=mt((1.,.62,.32),(1.,.80,.52),4.,.2,coat=.9);g=metal('gold',(1.,.66,.16),.16);w=mt((.92,.91,.88),(1.,.99,.96),8.,.35,coat=.4)
    for sd in 'LR':
        s=1 if sd=='L' else -1;h,f=hand_(b,sd);orb(tuple(h),.072,m,(1,1,.9),20);pincer(h-f*.03,tuple(f*1.+V(-s*.10,-.55,.05)),.33 if sd=='R' else .28,.34,m,be);q=b.W([(s*.205,.0,.835)])[0];orb(tuple(q),.078,g,(1.15,1.0,.42),20)
        for i in range(9):a=-1.5+i*.375+(0 if s>0 else pi);e=V(cos(a)*.082,sin(a)*.075,0)@b.Rc.T;rl('fr',np.array([q+e,q+e*1.06-V(0,0,.060)]),[.012,.012],g,8)
    for s in(-1,1):P=smooth([(s*.150,-.100,.800),(s*.045,-.178,.700),(-s*.120,-.172,.560)],14);grid('cb',b.W(np.array([[P[i]+V(.0,-.006,.030*u) for u in(-1,0,1)] for i in range(14)]).reshape(-1,3)).reshape(14,3,3),w,False,1,.012)
    L=K.Lot(6);L.box(b.W([(0,-.196,.655)])[0],(.034,.010,.034),b.Rc);L.done('pl',g,.008);Sh,E,W_,f=b.A['R'];d=nz(E-Sh);n=nz(V(-1,-.55,0)-d*(V(-1,-.55,0)@d));e=np.cross(d,n)
    for i in range(3):c=Sh+d*(.070+.036*i);tube('cv',np.array([c+(n*cos(t)+e*sin(t))*.082+d*.032*(1-abs(t)/.7) for t in lin(-.7,.7,13)]),.0095,g)
# ------------------------------------------------------------------ Mrs Sallow, a cormorant. The shop, the smokehouse, and your custom
def sallow():
    K_=(.022,.075,.070);Y_=(1.,.66,.10);W_=(.93,.92,.88)
    def paint(v,n,c):q=np.sin(v[:,0]*34+1)*np.sin(v[:,2]*36)*np.sin(v[:,1]*30);k=np.clip(q*2.2,0,1)*(c.sum(1)<.4);return c*(1-k[:,None]*.6)+np.array((.05,.20,.24))*(k[:,None]*.6)
    clay([(cap((0,.03,-.27),(0,.035,-.02),.098,.100),K_,.01),(ell((0,.0,.085),(.205,.215,.185)),K_,.05),(ell((0,-.140,.005),(.115,.100,.080)),W_,.035),(ell((0,-.195,.030),(.068,.085,.055)),Y_,.025)],shiny('corm',.14,1.,.10),paint)
    bm=mt((.52,.46,.38),(.86,.78,.60),6.,.16,coat=1.);P=smooth([(0,-.185,.072),(0,-.290,.066),(0,-.385,.058),(0,-.455,.048),(0,-.482,.010)],16);rl('bk',P,np.interp(lin(0,1,16),[0,.3,.8,.92,1],[.052,.038,.026,.024,.007]),bm,18,.85);rl('bl',smooth([(0,-.185,.030),(0,-.300,.034),(0,-.420,.036)],10),lin(.040,.014,10),mt((.96,.58,.10),(1.,.76,.24),5.,.16,coat=1.),14,.7)
    eyes(.108,-.176,.118,1.05,(.03,.62,.42),K_);lashes(.112,-.180,.118,.92,(.01,.02,.03));tube('sm',np.array([(.055+.02*t,-.235+.06*t,.040+.022*t*t) for t in lin(0,1,8)]),.005,mt((.45,.22,.02)))
    k=mt((.015,.05,.05),(.05,.16,.17),6.,.2,coat=.9);[rl('cr',smooth([(x*.6,.12+.03*i,.235-.05*i),(x*1.1,.23+.04*i,.300-.06*i),(x*1.5,.33+.03*i,.300-.09*i)],9),lin(.038,.005,9),k,10) for i in range(3) for x in(-.045,.045)]
    c=mt((.90,.88,.84),(1.,.99,.96),9.,.5,coat=.2);A=lin(0,2*pi,61)[:-1];T=lambda P:.90*P@rot((1,0,0),-.50).T+V(0,.050,.212);hat_([(.168,-.02),(.172,.02),(.150,.085),(.085,.128),(.002,.138)],c,T);grid('fl',np.array([[T(V((.160+.060*u)*cos(a),(.165+.055*u)*sin(a),-.010-.030*u+.016*u*sin(a*13))) for a in A] for u in lin(0,1,6)]),c,True,1,.010);tube('rb',np.array([T(V(.172*cos(a),.177*sin(a),.004)) for a in A]),.014,mt((.62,.05,.16),(.84,.12,.26),6.,.3,coat=.6),True)
    for s in(-1,1):tube('eh',np.array([(s*.205,-.03,.075),(s*.215,-.035,.055)]),.004,metal('gold',(1.,.66,.16),.16));orb((s*.216,-.036,.032),.024,mt((.92,.90,.90),(1.,.97,.94),3.,.08,coat=1.),seg=14)
def sallow_x(b):
    h,f=hand_(b,'R');p=h+V(-.07,-.06,-.02);tube('sg',np.array([h+V(0,-.02,.05),p+V(0,0,-.03)]),.007,mt((.80,.64,.36),rough=.5));g=mt((.66,.28,.04),(.98,.62,.16),9.,.12,coat=1.)
    for s,a in((-1,.18),(1,-.16)):        # a pair of kippers on a string
        R=rot((0,1,0),a);q=lambda *v:p+V(s*.035,-.012*s,-.03)+R@V(*v);u=lin(0,1,14);grid('kp',np.array([[q(w*(.008+.060*sin(min(1,t*1.12)*pi)**.8),-.018*(1-w*w),-.02-.24*t) for w in lin(-1,1,9)] for t in u]),g,False,1,.020);grid('kt',np.array([[q(w*(.012+.055*t),0,-.235-.075*t+.022*(1-abs(w))*t) for w in lin(-1,1,7)] for t in lin(0,1,5)]),g,False,1,.012);orb(tuple(q(.012,-.028,-.055)),.011,DK(),seg=8)
# ------------------------------------------------------------------ the neighbours who aren't real: painted people, still wet
WET=lambda c,nm='wet':mt(tuple(x*.93 for x in c),c,3.,.05,coat=1.,bump=.003)
def drips(c,pts,r=.018):m=WET(c);[rl('dp',np.array([V(*p),V(*p)+V(0,-.004,-l*.6),V(*p)+V(0,-.004,-l)]),[r*.75,r*.70,r*1.15],m,12) for p,l in pts]
def flatface(skin,iris,mouth,cheek):
    """a face somebody painted in a hurry: no depth to it at all"""
    w=WET((.99,.99,.99));k=WET((.03,.03,.05));i_=WET(iris);E=lambda x,z,d=0.:-.250*math.sqrt(max(0,1-(x/.262)**2-(z/.262)**2))-d
    def disc(x,z,rx,rz_,m,d):
        o=orb((x,E(x,z)+.010-d,z),1.,m,(rx,.016,rz_),26);o.rotation_euler=(z*-1.2,0,x*3.2)
    for s in(-1,1):disc(s*.098,.030,.050,.066,w,.004);disc(s*.098,.022,.027,.044,i_,.014);disc(s*.098,.022,.015,.028,k,.022);disc(s*.155,-.080,.046,.032,WET(cheek),.004);tube('bw',np.array([(s*(.055+.085*t),E(s*(.055+.085*t),.128)-.004,.118+.030*sin(t*pi)) for t in lin(0,1,10)]),.009,k)
    tube('mo',np.array([(x,E(x,-.10)-.002,-.140+5.2*x*x) for x in lin(-.095,.095,24)]),.0115,WET(mouth));tube('ns',np.array([(.0,E(0,0)-.0,.010),(.016,E(0,-.03)-.006,-.040),(-.006,E(0,-.05)-.002,-.050)]),.006,WET(tuple(c*.72 for c in skin)))
PS=(.99,.80,.66)
def paintman():
    """Good morning! (he has been saying it since Tuesday)"""
    clay([(ell((0,0,0),(.262,.250,.262)),PS,.01)],shiny('wet',.05,1.,.1,(5,.0005)));flatface(PS,(.12,.42,.85),(.85,.10,.10),(.98,.50,.46));h=WET((.60,.30,.10));grid('hr',np.array([[(.272*cos(a)*cos(e),.262*sin(a)*cos(e)+.005,.272*sin(e)) for a in lin(0,2*pi,49)[:-1]] for e in lin(.72,pi/2,8)]),h,True,1,.02);[rl('sd',np.array([(s*.262,-.02,.07),(s*.264,-.03,-.03)]),[.030,.022],h,12) for s in(-1,1)]
    s=WET((1.,.88,.52));T=lambda P:(P-V(0,0,.215))@rot((1,0,0),-.34).T+V(0,.055,.205);hat_([(.15,.215),(.310,.205),(.317,.216),(.310,.228),(.190,.230),(.188,.325),(.180,.335),(.002,.335)],s,T);hat_([(.191,.232),(.199,.238),(.198,.285),(.190,.290)],WET((.90,.16,.14)),T);drips((1.,.88,.52),[((.300*cos(a),.055+.285*sin(a),.205-.100*sin(a)),l) for a,l in((-.25,.09),(.5,.10),(3.4,.07))]);pass
def paintlady():
    clay([(ell((0,0,0),(.262,.250,.262)),PS,.01)],shiny('wet',.05,1.,.1,(5,.0005)));flatface(PS,(.14,.58,.34),(.90,.12,.24),(.99,.50,.52));y=(1.,.80,.22);h=WET(y);grid('hr',np.array([[(.276*cos(a)*cos(e),.268*sin(a)*cos(e)+.006,.276*sin(e)) for a in lin(0,2*pi,49)[:-1]] for e in lin(.62,pi/2,8)]),h,True,1,.02)
    for s in(-1,1):[orb((s*(.262+.018*(j%2)),.02,.12-.085*j),.058-.004*j,h,(1,1,.9),16) for j in range(4)]
    b=WET((.98,.48,.62));hat_([(.20,.045),(.345,.020),(.352,.032),(.345,.045),(.225,.060),(.215,.130),(.150,.195),(.002,.215)],b,lambda P:P@rot((1,0,0),-.42).T+V(0,.075,.150));hat_([(.226,.060),(.234,.066),(.231,.105),(.222,.110)],WET((.55,.86,.70)),lambda P:P@rot((1,0,0),-.42).T+V(0,.075,.150));drips((.98,.48,.62),[((.335*cos(a),.075+.30*sin(a),.170-.14*sin(a)),l) for a,l in((-.35,.09),(.3,.11),(3.5,.07),(2.8,.10))]);drips(y,[((.27,.02,-.17),.06),((-.27,.02,-.16),.09)],.016)
def puddle(cols):
    def f(b):
        w=WET(cols[0]);r=np.random.default_rng(4);orb((0,.0,.006),.27,w,(1.15,.85,.055),40);[orb((cos(a)*.29,sin(a)*.20,.005),q,w,(1.2,.9,.14),16) for a,q in((.4,.10),(2.2,.085),(-1.2,.11),(-2.4,.07))]
        for i,c in enumerate(cols[1:]):a=i*2.1-.9;orb((cos(a)*.17,sin(a)*.15,.014),.075,WET(c),(1.3,.8,.10),18)
        for i in range(10):a=i*.66+.2;p=b.Wp([(.215*cos(a),.170*sin(a),.37-.03*(i%2))])[0];rl('dh',np.array([p,p-V(0,0,.05+.05*((i*7)%3)/2)]),[.016,.021],WET(cols[1+i%(len(cols)-1)]),10)
    return f
# ------------------------------------------------------------------ the Likeness: you, as somebody painted you from memory
def likeness(look):
    """any look the player has, gone over in wet paint: milk in the colours, drips, and nothing behind the eyes"""
    o=dict(LOOKS[look]);h0=o['head'];mk=lambda c:tuple(.70*min(1,x*1.25)+.30*y for x,y in zip(c,(1.,.98,.95)))
    def wash(had,eyes_=False):
        for m in set(bpy.data.materials)-had:
            if m.get('keep'):continue
            t=m.node_tree
            for p in [n for n in t.nodes if n.type=='BSDF_PRINCIPLED']:
                b=p.inputs['Base Color'];x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs['Factor'].default_value=.15;x.inputs['B'].default_value=(1.,.98,.95,1)
                if b.is_linked:t.links.new(b.links[0].from_socket,x.inputs['A'])
                else:x.inputs['A'].default_value=b.default_value
                t.links.new(x.outputs['Result'],b);p.inputs['Coat Weight'].default_value=1.;p.inputs['Coat Roughness'].default_value=.04;r=p.inputs['Roughness'];[t.links.remove(l) for l in list(r.links)];r.default_value=.07
    def head():
        e0=GL.eyes;had=set(bpy.data.materials)
        def blank(x,y,z,s=1.,*a,**k):
            w=WET((.99,1.,1.));d=WET((.035,.06,.16));w['keep']=d['keep']=1;[(orb((g*x,y-.004,z),.074*s,w,(.90,.52,1.10)),tube('ri',np.array([(g*x+.058*s*cos(t),y-.024*s,z+.071*s*sin(t)) for t in lin(0,2*pi,30)[:-1]]),.010*s,d,True),orb((g*x-g*.004,y-.038*s,z),.011*s,d,(1,.5,1),10),rl('tr',np.array([(g*x+g*.012,y-.040*s,z-.060*s),(g*x+g*.014,y-.045*s,z-.13*s)]),[.007*s,.011*s],d,8)) for g in(-1,1)]
        GL.eyes=blank;GC.eyes=blank;h0();look=='axolotl' and blank(.150,-.226,.030,1.0);GL.eyes=e0;GC.eyes=e0;wash(had);drips((.66,.46,.38),[((.262,-.06,.08),.13),((-.262,.0,.06),.14)],.019)
    o.update(head=head,vest=mk(o['vest']),trou=mk(o['trou']),sash=mk(o['sash']),skin=mk(o['skin']),boot=mk((.30,.16,.09)),shirt=(.96,.98,1.),cuff=(.80,.86,.94),extra=puddle([(.90,.95,1.),mk(o['vest']),mk(o['trou']),mk(o['sash'])]));return o
CHK=lambda c,n=14:(lambda q,col:np.where((((np.sin(q['w'][:,0]*n*2*pi/.45)>0)^(np.sin(q['z']*n*2*pi/.45)>0))&(q['z']<.56)&(np.abs(q['w'][:,0])<.24))[:,None]&(col[:,0:1]>.5),np.array(c),col))
LOOKS.update(fairweather=dict(vest=(.20,.52,.90),trou=(.20,.52,.90),sash=(.99,.97,.92),skin=(.97,.965,.95),head=fairweather,skirt=((.20,.52,.90),.150,.285,.255),dye=stripes((.93,.96,1.),14,.15,.545,(.215,(.99,.98,.95))),shirt=(.97,.97,.96),cuff=(.20,.52,.90),boot=(.55,.10,.06),extra=fair_x,tails=0),
 tilly=dict(vest=(.03,.46,.44),trou=MF,sash=(.98,.74,.16),skin=MC,head=tilly,skirt=((.03,.46,.44),.300,.255,.220),shirt=(.99,.96,.88),cuff=(.98,.74,.16),bare=1,boot=(.60,.12,.05),extra=ink_x,tails=0,buttons=0),
 pargeter=dict(vest=(.58,.50,.38),trou=(.58,.50,.38),sash=(.40,.34,.26),skin=(.10,.09,.11),head=pargeter,dye=splat,shirt=(.16,.34,.54),cuff=(.10,.22,.38),boot=(.16,.10,.07),extra=parg_x,tails=0),
 nettlefold=dict(vest=(.16,.40,.10),trou=(.16,.40,.10),sash=(.55,.30,.10),skin=(.70,.32,.14),head=nettlefold,skirt=((.16,.40,.10),.220,.285,.250),dye=apron((.99,.90,.66)),shirt=(.97,.90,.76),cuff=(.99,.92,.74),bare=1,boot=(.22,.10,.05),extra=nettle_x,tails=0,buttons=0),
 barty=dict(vest=(.56,.07,.09),trou=(.34,.24,.15),sash=(.90,.70,.26),skin=(.60,.62,.32),head=barty,shirt=(.93,.88,.74),boot=(.14,.26,.44),extra=barty_x,tails=0),
 coyle=dict(vest=(.050,.045,.085),trou=(.050,.045,.085),sash=(.20,.10,.32),skin=CH,head=coyle,skirt=((.050,.045,.085),.115,.245,.215),shirt=(.060,.055,.100),cuff=(.95,.95,.95),boot=(.08,.06,.07),extra=coyle_x,tails=0,buttons=0),
 lovage=dict(vest=(.030,.085,.280),trou=(.90,.88,.82),sash=(.78,.08,.05),skin=LR,head=lovage,long=1,shirt=(.030,.085,.280),cuff=(.95,.75,.20),boot=(.05,.045,.055),extra=lovage_x,tails=0),
 sallow=dict(vest=(.36,.07,.32),trou=(.36,.07,.32),sash=(.98,.95,.90),skin=(.03,.10,.10),head=sallow,skirt=((.36,.07,.32),.150,.270,.240),dye=apron((.98,.96,.92),(.86,.13,.11),.13,.20),shirt=(.44,.10,.40),cuff=(.97,.95,.92),boot=(.10,.06,.05),extra=sallow_x,tails=0,buttons=0),
 paintman=dict(vest=(.30,.66,.96),trou=(.98,.93,.78),sash=(.95,.25,.20),skin=PS,head=paintman,shirt=(.99,.99,.97),cuff=(.99,.99,.97),boot=(.98,.93,.78),extra=puddle([(.98,.94,.82),(.30,.66,.96),(.95,.25,.20)]),tails=0),
 paintlady=dict(vest=(.99,.56,.68),trou=(.99,.56,.68),sash=(.55,.86,.70),skin=PS,head=paintlady,skirt=((.99,.56,.68),.06,.265,.235),dye=stripes((1.,.88,.90),11,.3,.545),shirt=(.99,.97,.95),cuff=(.55,.86,.70),boot=(.99,.56,.68),extra=puddle([(.99,.62,.72),(1.,.88,.90),(.55,.86,.70)]),tails=0,buttons=0))
for l in('boy','axolotl','octopus'):LOOKS['like_'+l]=likeness(l)
SIZE.update(fairweather=1.0,tilly=.80,pargeter=1.02,nettlefold=1.12,barty=.92,coyle=1.0,lovage=1.08,sallow=.99,paintman=1.02,paintlady=.98,like_boy=1.0,like_axolotl=1.0,like_octopus=1.05)
TOWN=['fairweather','tilly','pargeter','nettlefold','barty','coyle','lovage','sallow']
GC.figure=figure
WAVE=lambda k=0:(lambda p:(setattr(p,'R',('free',MV.V3(-.36+.05*sin(k*1.6),-.10,.70),(-.15+.25*sin(k*1.6),-.1,1.),(0,-1.,0),(.1,.1,.1))),p)[1])(MV.stand(0))
def ARM(k=0):
    p=MV.stand(k);p.L=('free',MV.V3(.17,-.33,.27),(-.15,-1.,.18),(0,0,1.),(.3,.4,.4));return p
POSE=dict(paintman=WAVE,tilly=ARM)
def front(who,path,w=300,h=440,rz=.32,spp=32):
    s=gstage(1,1,spp,200,400);s.render.resolution_x,s.render.resolution_y=w,h;s.camera.data.ortho_scale=max(w,h)/200;r,l=figure(POSE.get(who,MV.stand)(0),who);sc=1.15*SIZE.get(who,1.)/SIZE.get('lovage',1.)*1.05;r.scale=(sc,)*3;r.location=(0,-1.02,l*sc);r.rotation_euler=(0,0,rz);f=bpy.data.objects['bounce'];f.visible_camera=True;f.is_shadow_catcher=True;s.render.filepath=path;bpy.ops.render.render(write_still=True)
FACE=dict(fairweather=(1.16,1.22),tilly=(1.05,1.08),pargeter=(1.06,1.06),nettlefold=(1.10,1.24),barty=(1.10,1.14),coyle=(1.20,1.34),lovage=(1.10,1.34),sallow=(1.08,1.06),paintman=(1.08,1.06),paintlady=(1.08,1.06))
def bust_(who,path,px=300):
    """gcast.bust, framed by hand for each of them"""
    z,w=FACE.get(who,(1.06,1.0));s=view(px,px,px/w,(0,0,0),40,True);light(s,3.5,(1.,.88,.68),(.46,.64,1.),.60);o=bpy.data.objects['s'];o.rotation_euler=Vector((.55,.62,-.60)).to_track_quat('-Z','Y').to_euler();o.data.angle=.12;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG';r,l=figure(MV.stand(0),who);r.rotation_euler=(0,0,.26);d=Vector((0,-cos(.16),sin(.16)));s.camera.location=Vector((0,0,z))+d*60;s.camera.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.camera.data.ortho_scale=w;s.render.filepath=path;s.cycles.samples=int(os.environ.get('SPP','40'));bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    a=sys.argv;from sprites import spin,shade;os.makedirs(a[2],exist_ok=True)
    if a[1]=='front':
        for w in a[3:]:t=time.time();front(w,f'{a[2]}/{w}_front.png',spp=int(os.environ.get('SPP','32')));print(w,round(time.time()-t,1),flush=True)
    elif a[1]=='faces':
        for w in a[3:]:
            for k in(0,1):BL[0]=bool(k);bust_(w,f'{a[2]}/{w}_face{k}.png')
            print(w,'face',flush=True)
    elif a[1]=='sprites':
        for w in a[3:]:
            for k in range(8):t=time.time();s=gstage(8,1,24);r,l=figure(POSE.get(w,MV.stand)(k*.5),w);spin(r,l,8,8,1,1.34*SIZE.get(w,1.));s.render.filepath=f'{a[2]}/{w}_{k}.png';bpy.ops.render.render(write_still=True);shade(f'{a[2]}/{w}_{k}_s.png',8,8,150,(54,92));print(w,k,round(time.time()-t,1),flush=True)
    elif a[1]=='walker':
        w=a[3]
        for f in map(int,a[4:]):t=time.time();s=gstage(8,2,20,pad=256);p=MV.walk(f/8) if f<8 else MV.slash(min(9,int((f-8)*1.29)));r,l=figure(p,w);spin(r,l,16,8,2,1.34*SIZE.get(w,1.),oxy=(120,164),cell=240,pad=256);s.render.filepath=f'{a[2]}/{w}_w{f}.png';bpy.ops.render.render(write_still=True);shade(f'{a[2]}/{w}_w{f}_s.png',16,8,150,(54,92));print(w,f,round(time.time()-t,1),flush=True)
    elif a[1]=='all':
        import subprocess
        for m,x in(('front',[]),('faces',[]),('sprites',[]),('walker',[str(i) for i in range(int(a[4]))])):subprocess.run([sys.executable,a[0],m,a[2],a[3],*x],check=True)
