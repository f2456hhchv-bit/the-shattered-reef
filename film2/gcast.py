# the people of the islands in the new look. Tolleys are people; nearly everybody else is something from the sea or the farm
# python3 gcast.py sprites OUT who...   |  faces OUT who...  |  look OUT.png who...  |  walker OUT who frame...
import sys,os;from glossmove import *;import gloss as GL
BL=[False];DK=lambda:mt((.010,.007,.010),rough=.05,coat=1.);HI=lambda:mt((1.,1.,1.),emit=4.)
def eyes(x,y,z,s=1.,iris=(.16,.07,.025),lid=SKIN,white=(.94,.93,.90),turn_=0.):
    if BL[0]:
        m=mt(tuple(c*.8 for c in lid),lid,5.,.3,coat=.5,bump=.0015);k=mt(tuple(c*.25 for c in lid))
        for g in(-1,1):orb((g*x,y,z),.072*s,m,(.92,.55,1.08));tube('ld',np.array([(g*x+.058*s*sin(t),y-.041*s-.002,z-.020*s-.018*s*cos(t)) for t in lin(-1.3,1.3,12)]),.0055*s,k)
        return
    w=mt(white,rough=.12,coat=1.);i_=mt(tuple(c*.4 for c in iris),iris,4.,.10,coat=1.);k=DK();h=HI()
    for g in(-1,1):
        orb((g*x,y,z),.070*s,w,(.90,.52,1.10));c=g*x-g*.008+g*turn_;orb((c,y-.022*s,z-.002),.046*s,i_,(1,.45,1.12));orb((c,y-.031*s,z-.002),.029*s,k,(1,.45,1.15));orb((c+.016*s,y-.046*s,z+.024*s),.0115*s,h,(1,.5,1),10);orb((c-.014*s,y-.044*s,z-.020*s),.006*s,h,(1,.5,1),8)
def beads(x,y,z,s=1.,lid=(.5,.3,.3)):
    """round black eyes"""
    if BL[0]:
        k=mt(tuple(c*.3 for c in lid))
        for g in(-1,1):tube('ld',np.array([(g*x+.045*s*sin(t),y-.018*s,z+.020*s*cos(t)) for t in lin(-1.3,1.3,12)]),.0070*s,k)
        return
    k=DK();h=HI()
    for g in(-1,1):orb((g*x,y,z),.050*s,k,(.95,.55,1.15));orb((g*x+.016*s,y-.028*s,z+.023*s),.015*s,h,(1,.5,1),10);orb((g*x-.014*s,y-.028*s,z-.022*s),.008*s,h,(1,.5,1),8)
GL.eyes=eyes
def smile(w=.05,y=-.25,z=-.13,k=6.,bow=.9,c=(.28,.045,.035),r=.0075):tube('mo',np.array([(x,y+bow*x*x,z+k*x*x) for x in lin(-w,w,16)]),r,mt(c,rough=.4))
def brows(x,y,z,s=1.,c=((.20,.08,.028),(.34,.145,.055)),lift=.012):
    m=mt(*c,9.,.4,coat=.4)
    for g in(-1,1):limb('bw',np.array([(g*(x-.045*s),y-.010,z),(g*x,y,z+lift),(g*(x+.048*s),y+.030,z-.002)]),[.010*s,.017*s,.007*s],m,10)
def spots(k=41.,t=.42,c=(.5,.3,.2),a=.5,top=-9.):
    def f(v,n,col):q=np.sin(v[:,0]*k+1)*np.sin(v[:,2]*k*.9)*np.sin(v[:,1]*k*.95+2);b=np.clip((q-t)*5,0,1)*(v[:,2]>top);return col*(1-a*b[:,None])+np.array(c)*(a*b[:,None])
    return f
def head(P,nm='hd',rough=.28,coat=.6,sss=.28,paint=None,cut=(),bump=(26,.0015)):return clay(P,shiny(nm,rough,coat,sss,bump),paint,cut)
def hat_(pr,m,T=lambda P:P,n=48):grid('hat',np.array([[T(np.array((r*cos(a),r*sin(a),z))) for a in lin(0,2*pi,n+1)[:-1]] for r,z in pr]),m,True,1)
def nan():
    h=(.66,.64,.62);head([(ell((0,0,0),(.262,.245,.240)),SKIN,.01),(ell((0,-.05,-.100),(.205,.190,.140)),SKIN,.07),(ell((0,-.262,-.055),(.034,.036,.030)),(.86,.38,.24),.02)]+[(ell((s*.262,.005,-.035),(.040,.045,.060)),SKIN,.02) for s in(-1,1)],'skin',.36,.3,.3,lambda v,n,c:c*(1-.38*(b:=sum(np.exp(-(((v[:,0]-s*.145)/.06)**2+((v[:,2]+.095)/.042)**2))*(v[:,1]<-.1) for s in(-1,1)))[:,None])+np.array((.92,.22,.16))*(.38*b[:,None]))
    eyes(.098,-.208,-.012,1.,(.10,.22,.34));smile(.055,-.262,-.138,7.);brows(.10,-.248,.118,1.,((.5,.48,.46),(.75,.73,.70)))
    Q=[(ell((0,.05,.085),(.285,.262,.215)),h,.01),(ell((0,.125,.315),(.130,.120,.115)),h,.02)]
    for i in range(15):a=i/15*2*pi;e0=1.2;pt=[V(.285*cos(a)*cos(e),.045+.262*sin(a)*cos(e),.085+.215*sin(e)) for e in lin(1.25,.45 if sin(a)<-.5 else -.1,5)];Q.append((lambda P,pt=pt:np.minimum.reduce([cap(tuple(pt[j]),tuple(pt[j+1]),.040,.040)(P) for j in range(4)]),tuple(np.array(h)*(1.08 if i%2 else .88)),.014))
    head(Q,'hair',.34,.5,.05);g=metal('wire',(.95,.66,.22),.2)
    for s in(-1,1):tube('gl',np.array([(s*.100+.080*cos(t),-.268,-.016+.080*sin(t)) for t in lin(0,2*pi,36)[:-1]]),.0065,g,True);tube('ar',np.array([(s*.178,-.262,-.005),(s*.255,-.13,.01),(s*.262,.0,.0)]),.005,g)
    tube('br',np.array([(-.022,-.270,-.005),(0,-.276,.006),(.022,-.270,-.005)]),.006,g);tube('pin',np.array([(-.20,.11,.36),(.20,.14,.30)]),.012,g);orb((-.20,.11,.36),.026,mt((.6,.03,.05),rough=.15,coat=1.))
def crump():
    """a walrus. whiskers, tusks, and a cook's hat"""
    C_=(.52,.30,.20);L=(.80,.58,.42);head([(ell((0,0,.01),(.275,.250,.250)),C_,.01),(ell((-.095,-.215,-.085),(.130,.110,.100)),L,.03),(ell((.095,-.215,-.085),(.130,.110,.100)),L,.03),(ell((0,-.14,-.17),(.16,.13,.08)),(.60,.36,.26),.04)],'wal',.32,.5,.25,lambda v,n,c:c*(1-.25*(np.sin(v[:,2]*70+np.sin(v[:,0]*9)*2)>.75)[:,None]*(v[:,2]>-.02)[:,None]*(v[:,2]<.09)[:,None]))
    orb((0,-.318,-.030),.048,mt((.10,.035,.035),(.20,.07,.06),8.,.15,coat=1.),(1.25,.7,.8));beads(.120,-.215,.055,.92,C_);iv=mt((.86,.80,.66),(.98,.95,.86),5.,.18,coat=.9)
    for s in(-1,1):limb('tk',np.array([(s*.070,-.285,-.150),(s*.080,-.305,-.225),(s*.070,-.295,-.310)]),[.030,.026,.006],iv,16);[tube('wh',np.array([(s*(.07+.03*j),-.315+.012*j,-.07-.022*i),(s*(.15+.05*j),-.335+.02*j,-.085-.03*i),(s*(.21+.05*j),-.30+.03*j,-.115-.038*i)]),.0060,mt((.90,.86,.78),rough=.5)) for i in range(3) for j in range(2)]
    brows(.125,-.222,.140,1.2,((.30,.16,.10),(.46,.27,.18)));w=mt((.86,.84,.78),(.99,.98,.95),7.,.55,coat=.15);hat_([(.215,.17),(.222,.20),(.222,.275),(.215,.285)],w);head([(ell((.155*cos(a),.02+.15*sin(a),.37),(.115,.115,.105)),(.97,.96,.93),.03) for a in lin(0,2*pi,7)[:-1]]+[(ell((0,.02,.42),(.15,.15,.11)),(.97,.96,.93),.03)],'toque',.5,.2,.1)
def gudgeon():
    """a fish, naturally. barbels, big worried eyes, a shopkeeper's cap"""
    C_=(.36,.47,.32);B_=(.88,.80,.56);P=[(ell((0,0,.02),(.230,.265,.250)),C_,.01),(ell((0,-.06,-.095),(.205,.225,.140)),B_,.07),(ell((0,-.262,-.085),(.115,.060,.050)),(.90,.55,.45),.03)]
    head(P,'fish',.16,.95,.25,lambda v,n,c:c*(1-.28*np.clip(np.sin(v[:,2]*62+np.sin(v[:,1]*58)*1.2)-.2,0,1)*(v[:,1]>-.10))[:,None],[(ell((0,-.330,-.085),(.075,.055,.020)),(.30,.05,.05),.012)])
    for g in(-1,1):orb((g*.165,-.155,.075),.092,mt(C_,rough=.2,coat=.9),(.85,.9,1))
    eyes(.172,-.212,.078,1.12,(.95,.55,.06),C_,turn_=-.012);f=mt((.80,.30,.07),(.98,.52,.15),5.,.25,coat=.8)
    for g in(-1,1):grid('gf',np.array([[(g*(.205+.185*u*cos(v*1.05)),.03+.06*u,-.03+.19*u*sin(v*1.05)+.05*v*(1-u)+.012*sin(v*16)*u) for v in lin(-1,1,40)] for u in lin(0,1,8)]),f,False,1,.014);limb('ba',np.array([(g*.085,-.290,-.125),(g*.120,-.315,-.190),(g*.155,-.290,-.245)]),[.013,.010,.003],mt((.80,.60,.36),rough=.3,coat=.5),10)
    grid('df',np.array([[(0,-.06+.28*u,.24+.17*v*sin(.35+u*2.5)) for v in lin(0,1,6)] for u in lin(0,1,14)]),f,False,1,.018)
    c_=mt((.07,.13,.24),(.16,.27,.44),10.,.5,coat=.2);T=lambda P:P@rig.rot((1,0,0),-.30).T+V(0,.075,.045);hat_([(.180,.155),(.188,.175),(.188,.205),(.175,.225),(.190,.255),(.155,.295),(.002,.305)],c_,T)
def herdwick():
    """a Herdwick ram: grey fleece, white face, great curled horns"""
    W_=(.90,.87,.80);head([(ell((0,0,0),(.215,.225,.235)),W_,.01),(ell((0,-.175,-.095),(.125,.120,.115)),(.96,.93,.87),.07)]+[(lambda P,s=s:ell((0,0,0),(.115,.045,.052))((P-V(s*.262,-.005,.015))@rig.rot((0,1,0),s*.45)),(.88,.78,.70),.02) for s in(-1,1)],'ram',.5,.2,.25)
    nz_=mt((.14,.06,.06),(.24,.11,.10),8.,.25,coat=.8);orb((0,-.285,-.055),.040,nz_,(1.1,.55,.75));smile(.045,-.292,-.128,6.,3.);eyes(.092,-.205,.030,.92,(.72,.45,.06),W_);r=np.random.default_rng(3);G_=(.46,.45,.47);Q=[]
    for i in range(62):
        q=(i+.5)/62;a=i*2.4;z=1-1.45*q;w=math.sqrt(max(0,1-z*z));d=V(cos(a)*w,sin(a)*w,z)
        if d[1]<-.35 and d[2]<.62:continue
        Q.append((ell(tuple(V(0,.030,.045)+d*V(.225,.225,.225)),(r.uniform(.058,.078),)*3),tuple(np.array(G_)*r.uniform(.80,1.30)),.014))
    head(Q,'wool',.75,.05,.15,bump=(90,.006));h=mt((.42,.30,.17),(.74,.58,.38),5.,.35,coat=.5)
    for s in(-1,1):t=lin(0,.93,60);a=-.5+t*5.4;R=.165*(1-.50*t);P=np.stack([s*(.225+.115*t),.06-.16*np.sin(a)*(1-.35*t)*-1*-1,.09+R*np.cos(a)*1.05],1);limb('hn',P,(.068*(1-t)**.65+.008)*(1+.10*np.sin(t*70)),h,18)
def dot():GL.SHUT[0]=BL[0];axohead();GL.SHUT[0]=False
def bassett():
    """a basset hound with a doctor's mirror on his brow"""
    T_=(.70,.37,.16);W_=(.95,.91,.84);P=[(ell((0,0,.02),(.240,.235,.240)),T_,.01),(ell((0,-.185,-.090),(.120,.150,.100)),W_,.05),(ell((-.055,-.235,-.130),(.070,.075,.075)),W_,.03),(ell((.055,-.235,-.130),(.070,.075,.075)),W_,.03),(ell((0,-.19,.07),(.032,.08,.16)),W_,.03)]
    head(P,'dog',.42,.30,.25);orb((0,-.335,-.045),.050,mt((.02,.015,.02),(.07,.05,.055),9.,.12,coat=1.),(1.2,.7,.85));eyes(.105,-.196,.030,1.02,(.30,.14,.04),T_);m=mt((.55,.26,.10),(.72,.38,.17),5.,.38,coat=.4)
    for s in(-1,1):
        grid('lid',np.array([[(s*.105+.074*cos(a),-.215-.030*sin(b)-.012,.030-.030-.045*sin(a)*cos(b)) for a in lin(.15,pi-.15,12)] for b in lin(0,1.2,5)]),mt((.72,.30,.22),rough=.3,coat=.5),False,1,.006) if not BL[0] else None
        t=lin(0,1,16);grid('ear',np.array([[(s*(.225+.070*sin(u*2.3)+.022*abs(v)),-.07+.120*v*sin(.45+u*2.2)-.05*u,.12-.42*u) for v in lin(-1,1,11)] for u in t]),m,False,1,.034)
    g=metal('mir',(.86,.90,.96),.07);b_=mt((.05,.03,.02),(.13,.07,.04),5.,.3,coat=.6);tube('bd',np.array([(.222*cos(a),.214*sin(a),.118-.030*sin(a)) for a in lin(0,2*pi,60)[:-1]]),.016,b_,True);orb((0,-.232,.185),.066,g,(1,.25,1),30);tube('mr',np.array([(.066*cos(a),-.238,.185+.066*sin(a)) for a in lin(0,2*pi,30)[:-1]]),.009,metal('gold',(1.,.66,.16),.16),True);orb((0,-.252,.185),.015,DK(),(1,.4,1))
def hollis():
    """a seal pup, drowned a long while ago, and pale with it"""
    C_=(.62,.80,.82);head([(ell((0,0,.01),(.262,.240,.235)),C_,.01),(ell((-.062,-.215,-.070),(.085,.080,.068)),(.82,.93,.92),.03),(ell((.062,-.215,-.070),(.085,.080,.068)),(.82,.93,.92),.03)],'seal',.16,.95,.45,spots(33.,.45,(.35,.55,.62),.4,.02));orb((0,-.290,-.035),.034,mt((.06,.10,.14),rough=.1,coat=1.),(1.2,.7,.8));beads(.118,-.208,.035,1.25,C_);smile(.030,-.283,-.118,9.,2.,(.20,.32,.38))
    for s in(-1,1):[tube('wh',np.array([(s*.10,-.275,-.065-.018*i),(s*.19,-.27,-.065-.035*i),(s*.26,-.22,-.075-.05*i)]),.0042,mt((.92,.97,.97))) for i in range(3)]
    w=mt((.10,.26,.10),(.26,.46,.16),9.,.22,coat=.8)
    for i,(a,l) in enumerate(((-2.0,.30),(-1.2,.20),(.3,.36),(2.9,.34),(-.5,.26),(1.6,.40))):t=lin(0,1,14);e=1.5-l*4.2*t;limb('wd',np.stack([.268*np.cos(e)*np.cos(a+.10*np.sin(t*7)),.247*np.cos(e)*np.sin(a+.10*np.sin(t*7)),.010+.241*np.sin(e)],1),lin(.032,.012,14),w,10,.5)
def tuppence():
    """a hermit crab, being a rock. officially"""
    C_=(.95,.34,.14);sh=(.66,.58,.50);m=mt(C_,(1.,.52,.26),5.,.2,coat=.9);head([(ell((0,-.05,-.065),(.215,.205,.150)),C_,.01),(ell((0,-.11,-.115),(.17,.15,.09)),(1.,.66,.42),.05)],'herm',.20,.9,.3,spots(34.,.45,(1.,.80,.55),.6))
    for s in(-1,1):limb('sk',np.array([(s*.075,-.16,.02),(s*.100,-.235,.06),(s*.112,-.275,.105)]),[.034,.030,.030],m,14)
    eyes(.112,-.290,.140,1.02,(.10,.45,.22),C_);smile(.055,-.270,-.115,6.,1.1)
    for s in(-1,1):limb('pc',np.array([(s*.13,-.215,-.150),(s*.19,-.275,-.150),(s*.175,-.325,-.120),(s*.150,-.350,-.095)]),[.045,.060,.040,.003],m,12)
    # her shell: a great curl, grey as a stone, with moss and a weed on so nobody looks twice
    t=lin(0,1,60);a=t*4.1*pi+.6;R=.190*(1-t)**1.05;r_=.185*(1-t)**.95+.012;P=np.stack([R*np.cos(a)*1.0,.095+R*np.sin(a)*.85,.075+.34*t**.9],1)
    g=NT('curl');q=g.obj();n=g.noise(4.,6,.6,q);g.set(Base_Color=g.mix(g.ramp(n,.30,.70),(.42,.34,.29),(.86,.76,.64)),Roughness=.35,Coat_Weight=.4,Normal=g.bump(n,.02,.7));limb('curl',P,r_,g.m,26);orb((0,.10,.11),.200,g.m,(1.05,.95,.8));mo=mt((.10,.24,.015),(.36,.54,.05),11.,.6);[orb(p,z,mo,(1.15,1.,.42),16) for p,z in(((-.150,.0,.235),.085),((.13,.10,.290),.075),((.02,-.09,.215),.050))];plant(.10,.06,.315,.20,4,7)
def clinker():
    """a hammerhead. of course he's the shipwright"""
    C_=(.26,.46,.66);B_=(.93,.95,.94);head([(ell((0,0,-.01),(.215,.245,.225)),C_,.01),(ell((0,-.07,-.095),(.190,.205,.130)),B_,.06),(cap((-.285,-.120,.085),(.285,-.120,.085),.105,.105),C_,.06)],'shark',.20,.85,.2,None,[(ell((0,-.290,-.100),(.120,.060,.036)),(.50,.06,.08),.012)]);t_=mt((.98,.97,.93),rough=.15,coat=.9)
    for s in(-1,1):[mesh('th',[(x-.019,-.255+abs(x)*.25,-.074),(x+.019,-.255+abs(x)*.25,-.074),(x,-.268+abs(x)*.25,-.120),(x,-.236+abs(x)*.25,-.078)],[[0,1,2],[1,3,2],[3,0,2]],t_,False) for x in(s*.022,s*.062,s*.098)];[limb('g',np.array([(s*(.205-.004*i),-.04+.045*i,-.03),(s*(.219-.004*i),-.03+.045*i,-.075),(s*(.197-.004*i),-.02+.045*i,-.12)]),[.004,.010,.004],mt((.07,.14,.24)),8) for i in range(3)]
    eyes(.290,-.205,.130,1.22,(.98,.72,.08),C_,turn_=-.014);brows(.290,-.215,.238,1.25,((.05,.10,.18),(.10,.18,.30)));grid('fin',np.array([[(0,.02+.20*u+.09*v,.18+.24*v*(1-u)**.5) for v in lin(0,1,8)] for u in lin(0,1,14)]),mt(C_,(.34,.56,.76),5.,.22,coat=.8),False,1,.050)
    r_=mt((.62,.05,.035),(.86,.13,.07),12.,.45);tube('bn',np.array([(.118*cos(a),.01+.118*sin(a),-.222+.020*sin(a)) for a in lin(0,2*pi,50)[:-1]]),.036,r_,True);[limb('kt',np.array([(0,-.125,-.225),(s*.050,-.165,-.255),(s*.085,-.172,-.315)]),[.020,.026,.010],r_,10,.6) for s in(-1,1)];P=mt((.60,.36,.06),(.96,.70,.18),9.,.4,coat=.5);rodp=lambda a,b,r:limb('pc',np.array([a,b]),[r,r],P,8);rodp((.20,-.03,.02),(.235,-.20,.05),.012)
def hattersley():
    """a puffin in three hats"""
    K_=(.045,.045,.060);W_=(.96,.95,.92);head([(ell((0,0,.01),(.245,.235,.245)),K_,.01),(ell((-.100,-.110,-.020),(.140,.135,.160)),W_,.02),(ell((.100,-.110,-.020),(.140,.135,.160)),W_,.02)],'puf',.38,.35,.2);X=lambda c:mt(tuple(q*.8 for q in c),c,5.,.16,coat=1.)
    for a,b,h0,h1,c in((-.185,-.250,.118,.112,(.16,.24,.42)),(-.250,-.268,.112,.108,(.99,.84,.30)),(-.268,-.365,.108,.060,(.98,.40,.04)),(-.365,-.420,.060,.010,(.96,.28,.03))):grid('bk',np.array([[(.055*(1+.0*y)*cos(t)*(1-(y+.185)/-.235*.75),y,-.050+(h0+(h1-h0)*(y-a)/(b-a))*sin(t)-.10*((y+.185)/-.235)**2*.45) for t in lin(0,2*pi,30)[:-1]] for y in lin(a,b,6)]),X(c),True,1)
    eyes(.118,-.222,.045,.88,(.55,.12,.05),W_);[grid('tr',np.array([[(s*.118+(.030+.05*u)*sin(t),-.236-.006*u+.03*u*u,.045+(.085+.030*u)*(1 if cos(t)>0 else .8)*cos(t)*.0+0) for t in lin(0,1,2)] for u in lin(0,1,2)]),X((.9,.3,.1)),False) for s in(-1,1) if 0]
    g=metal('gold',(1.,.66,.16),.16);tube('mn',np.array([(.118+.088*cos(a),-.262,.045+.088*sin(a)) for a in lin(0,2*pi,40)[:-1]]),.008,g,True);tube('ch',smooth([(.20,-.255,.02),(.23,-.20,-.10),(.20,-.14,-.20)],14),.004,g)
    def top(z,r,h,c,b,tl):T=lambda P:np.array(P)@rig.rot((0,1,0),tl).T+V(tl*.25,0,z);m=mt(*c,14.,.4,coat=.3);hat_([(r*1.45,.012),(r*1.5,.0),(r*1.42,-.008),(r*.98,.004),(r*.96,h*.3),(r*1.02,h),(r*.98,h+.012),(.002,h+.014)],m,T);hat_([(r*.985,.018),(r*1.01,.025),(r*1.01,.060),(r*.975,.066)],mt(b,rough=.35,coat=.5),T)
    top(.205,.190,.145,((.12,.025,.04),(.30,.07,.10)),(.95,.70,.18),.05);top(.355,.135,.115,((.04,.14,.11),(.09,.30,.24)),(.88,.20,.10),-.10);top(.475,.090,.085,((.05,.07,.20),(.13,.18,.42)),(.95,.90,.80),.14)
def guard():
    """an Admiralty gull"""
    W_=(.95,.95,.94);head([(ell((0,0,0),(.225,.230,.240)),W_,.01),(ell((0,.05,.03),(.215,.200,.215)),(.80,.83,.87),.05)],'gull',.40,.3,.25);y_=mt((.90,.50,.02),(1.,.76,.10),4.,.16,coat=1.);limb('bk',np.array([(0,-.17,-.02),(0,-.28,-.030),(0,-.37,-.050),(0,-.425,-.095),(0,-.420,-.130)]),[.066,.055,.042,.024,.006],y_,20,.72);orb((0,-.375,-.082),.024,mt((.85,.06,.03),rough=.2,coat=1.),(.8,1,.9));eyes(.105,-.185,.050,.92,(.98,.80,.15),W_);brows(.105,-.212,.130,1.1,((.55,.57,.62),(.75,.77,.82)),-.008)
    tricorn(.175,.70,((.012,.022,.065),(.040,.070,.170)));orb((-.13,-.205,.265),.040,mt((.9,.9,.88),rough=.3),(1,.4,1))
def drowned():
    """somebody the sea kept: pale, barnacled, and lit from behind the eyes"""
    C_=(.44,.66,.56);head([(ell((0,0,0),(.250,.235,.240)),C_,.01),(ell((0,-.06,-.110),(.185,.180,.120)),(.40,.60,.52),.06),(ell((0,-.255,-.050),(.026,.030,.030)),(.36,.55,.48),.02)],'dr',.20,.85,.4,spots(29.,.5,(.22,.42,.38),.5),[(ell((s*.098,-.245,.005),(.064,.050,.058)),(.08,.16,.16),.02) for s in(-1,1)]+[(ell((0,-.255,-.130),(.070,.035,.026)),(.10,.06,.08),.01)]);e=mt((.25,1.,.45),emit=2.6)
    if not BL[0]:[orb((s*.098,-.212,.005),.030,e) for s in(-1,1)]
    t_=mt((.90,.90,.74),rough=.3,coat=.6);[orb((x,-.243,-.116 if i%2 else -.143),.013,t_,(1,.7,1.3),10) for i,x in enumerate((-.045,-.020,.008,.034,.052))];w=mt((.07,.20,.07),(.22,.42,.12),9.,.2,coat=.9);r=np.random.default_rng(8)
    for i in range(15):a=i*2.4+.3;l=.20+.26*r.random() if sin(a)>-.5 else .13;t=lin(0,1,14);e=1.52-l*4.4*t;u=np.clip(-e,0,9);limb('wd',np.stack([.257*np.cos(np.maximum(e,0))*np.cos(a+.10*np.sin(t*7+i)),.242*np.cos(np.maximum(e,0))*np.sin(a+.10*np.sin(t*7+i)),.246*np.sin(np.maximum(e,0))-.25*u],1),lin(.036,.012,14),w,10,.5)
    b=mt((.66,.62,.52),(.90,.86,.76),12.,.6)
    for x,y,z,s in((.19,-.13,.07,.035),(.225,-.07,.02,.028),(-.17,-.165,-.10,.030),(-.21,-.10,-.06,.022)):orb((x,y,z),s,b,(1,1,1));orb((x*1.10,y*1.14,z),s*.55,DK(),(.9,.9,.9),10)

def skerry():
    """an otter pup who knows everybody"""
    C_=(.50,.28,.13);L=(.92,.80,.62);head([(ell((0,0,.01),(.262,.240,.232)),C_,.01),(ell((-.058,-.205,-.075),(.095,.090,.075)),L,.03),(ell((.058,-.205,-.075),(.095,.090,.075)),L,.03),(ell((0,-.12,-.135),(.15,.13,.08)),L,.05)]+[(ell((s*.205,.0,.165),(.058,.045,.058)),C_,.02) for s in(-1,1)],'ott',.38,.4,.25)
    for s in(-1,1):orb((s*.205,-.030,.165),.034,mt((.80,.48,.36),rough=.4),(1,.6,1))
    orb((0,-.290,-.035),.046,mt((.05,.025,.02),(.13,.07,.06),8.,.12,coat=1.),(1.25,.7,.85));beads(.112,-.208,.045,1.15,C_);smile(.040,-.292,-.122,7.,2.);w=mt((.95,.92,.86),rough=.4)
    for s in(-1,1):[tube('wh',np.array([(s*.11,-.265,-.070-.018*i),(s*.20,-.255,-.068-.034*i),(s*.275,-.20,-.075-.05*i)]),.0045,w) for i in range(3)]
    for i,x in enumerate((-.05,.0,.05)):limb('tf',np.array([(x,-.02,.225),(x*1.3,-.05,.285),(x*2.2,-.085,.325)]),[.030,.022,.004],mt(C_,(.64,.38,.19),6.,.35,coat=.4),10)
def suet():
    """a pufferfish. he's the mayor as well, and puffs up when he says so"""
    C_=(.93,.66,.16);B_=(.98,.95,.86);head([(ell((0,.0,.0),(.315,.290,.275)),C_,.01),(ell((0,-.065,-.095),(.285,.255,.180)),B_,.06),(ell((0,-.285,-.055),(.085,.055,.050)),(.95,.52,.42),.03)],'puff',.20,.9,.3,spots(27.,.45,(.50,.24,.05),.8,.03),[(ell((0,-.345,-.055),(.052,.045,.020)),(.30,.05,.05),.01)]);eyes(.170,-.232,.070,1.15,(.10,.42,.40),C_);r=np.random.default_rng(3);k=mt((.96,.90,.72),rough=.3,coat=.6)
    for i in range(46):
        q=(i+.5)/46;a=i*2.4;z=.55-1.35*q;w=math.sqrt(max(0,1-z*z));d=V(cos(a)*w,sin(a)*w,z)
        if d[1]<-.70 and abs(d[0])<.62:continue
        p=d*V(.312,.287,.272);limb('sp',np.array([p,p+d*.055]),[.016,.001],k,8)
    f=mt((.90,.36,.06),(1.,.58,.14),6.,.25,coat=.8)
    for g in(-1,1):grid('pf',np.array([[(g*(.295+.13*u*cos(v)),.03+.05*u,-.04+.14*u*sin(v)) for v in lin(-1.1,1.1,24)] for u in lin(0,1,7)]),f,False,1,.016)
    m=mt((.020,.018,.024),(.075,.068,.080),14.,.3,coat=.6);hat_([(.235,.235),(.240,.222),(.225,.216),(.150,.228),(.148,.30),(.160,.420),(.155,.432),(.002,.436)],m);hat_([(.152,.245),(.157,.252),(.156,.290),(.150,.296)],mt((.70,.05,.05),rough=.3,coat=.6));brows(.168,-.262,.168,1.15,((.45,.20,.04),(.66,.34,.08)))
def wick():
    """an anglerfish, who brought her own lamp"""
    C_=(.27,.18,.40);B_=(.52,.40,.62);head([(ell((0,0,.0),(.282,.262,.245)),C_,.01),(ell((0,-.10,-.115),(.240,.200,.125)),B_,.06)],'ang',.20,.9,.3,spots(31.,.5,(.55,.45,.75),.5,.0),[(ell((0,-.300,-.100),(.165,.080,.026)),(.16,.03,.08),.012)]);t_=mt((.97,.95,.84),rough=.15,coat=.9)
    for i,x in enumerate(lin(-.14,.14,8)):y=-.275+.9*x*x;u=-1 if i%2 else 1;limb('th',np.array([(x,y,-.100-.022*u),(x,y-.006,-.100+.028*u)]),[.014,.001],t_,8)
    eyes(.125,-.205,.050,1.10,(.95,.72,.10),C_);t=lin(0,1,30);P=np.stack([0*t,.0-.34*np.sin(t*1.75),.235+.27*np.sin(t*2.05)-.02*t],1);limb('rod',P,lin(.030,.012,30),mt(C_,(.42,.30,.58),6.,.25,coat=.8),14);e=P[-1]+V(0,-.02,-.045);orb(tuple(e),.060,mt((1.,.80,.30),emit=3.2));[orb(tuple(e+V(.085*cos(a),0,.085*sin(a))),.008,mt((1.,.9,.5),emit=4.),seg=8) for a in lin(.3,6.6,7)[:-1]]
    f=mt((.44,.28,.62),(.66,.48,.82),6.,.25,coat=.8)
    for g in(-1,1):grid('pf',np.array([[(g*(.262+.13*u*cos(v)),.03+.05*u,-.03+.15*u*sin(v)) for v in lin(-1.1,1.1,24)] for u in lin(0,1,7)]),f,False,1,.016)
    w=mt((.90,.90,.94),(.99,.99,1.),8.,.5,coat=.2);head([(ell((.20*cos(a),.05+.17*sin(a),.185+.02*sin(a*3)),(.075,.070,.050)),(.95,.95,.98),.02) for a in lin(.0,pi,7)],'cap',.5,.2,.1)
def cupping():
    """a frog. barber, surgeon, leeches"""
    C_=(.26,.56,.12);B_=(.86,.90,.52);P=[(ell((0,0,-.02),(.300,.250,.205)),C_,.01),(ell((0,-.055,-.105),(.270,.215,.125)),B_,.06)]+[(ell((s*.135,-.075,.150),(.092,.088,.092)),C_,.04) for s in(-1,1)];head(P,'frog',.14,1.,.35,spots(24.,.5,(.10,.32,.05),.7,.02))
    eyes(.137,-.132,.165,1.10,(.98,.72,.06),C_);tube('mo',np.array([(x,-.262+1.05*x*x,-.088+.9*x*x) for x in lin(-.215,.215,30)]),.0085,mt((.10,.20,.04),rough=.3));[orb((s*.025,-.262,-.010),.008,DK(),seg=8) for s in(-1,1)];m=mt((.10,.045,.02),(.24,.12,.06),9.,.35,coat=.5)
    for s in(-1,1):t=lin(0,1,18);limb('ms',np.stack([s*(.010+.150*t),-.285+.25*(.15*t)**2+.03*t,-.052-.030*np.sin(t*2.6)+.055*t**3],1),.018*np.sin(lin(.5,pi-.06,18))+.003,m,10)
    w=mt((.90,.90,.90),rough=.1,coat=1.);r_=mt((.72,.04,.04),rough=.1,coat=1.);T=lambda P:P@rig.rot((0,1,0),.35).T+V(.03,.03,.17);hat_([(.085,.0),(.088,.02),(.080,.15),(.075,.155),(.002,.158)],w,T);[tube('rb',np.array([T(np.array((.087*cos(a),.087*sin(a),.03+.10*((a/6.283+j/3)%1)))) for a in lin(j*2.094,j*2.094+2.0,16)]),.011,r_) for j in range(3)]
def monk_(hood,hood2,specs):
    def f():
        K_=(.030,.034,.050);W_=(.97,.96,.93);head([(ell((0,0,0),(.235,.230,.240)),K_,.01),(ell((-.088,-.115,-.02),(.125,.130,.150)),W_,.02),(ell((.088,-.115,-.02),(.125,.130,.150)),W_,.02)],'pen',.30,.55,.2);y_=mt((.92,.40,.03),(1.,.64,.10),4.,.15,coat=1.);limb('bk',np.array([(0,-.20,-.045),(0,-.285,-.055),(0,-.345,-.085)]),[.050,.036,.004],y_,18,.8);eyes(.098,-.196,.040,.95,(.20,.12,.06),W_)
        m=mt(hood,hood2,16.,.6,coat=.12,sheen=.5);A=lin(-.62,pi+.62,50);grid('hood',np.array([[(x*(.285-.02*sin(q*3)),.03+.0*q+(.27*sin(a))*(1.05-.1*q),.0) for a in A for x in(cos(a),)] for q in(0,)]) if 0 else np.array([[((.262+.030*sin(q*pi))*cos(a),-.165+.40*q*(.35+.65*max(0,sin(a*.5+.0)))+.0,.02+(.275+.030*sin(q*pi))*sin(a)*(1-.10*q)) for a in lin(-.75,pi+.75,50)] for q in lin(0,1,14)]),m,False,1,.045);orb((0,.10,.03),.262,m,(1,.95,1.04))
        if specs:
            g=metal('wire',(.95,.66,.22),.2);[tube('gl',np.array([(s*.100+.076*cos(t),-.262,.036+.076*sin(t)) for t in lin(0,2*pi,36)[:-1]]),.0065,g,True) for s in(-1,1)];tube('b',np.array([(-.025,-.265,.045),(0,-.272,.055),(.025,-.265,.045)]),.006,g)
        else:brows(.100,-.225,.140,1.1,((.55,.54,.52),(.80,.79,.77)))
    return f
MV.TOOLS['cutlass']=MV.sword
def fightpose(f,who):
    V3=MV.V3
    if f<8 or f>17:
        ph=f/8 if f<8 else (f-17.5)/8;p=MV.walk(ph);S=math.sin(ph*6.283);p.R=('carry',.95);p.tool='cutlass'
        if who=='drowned':p.lean=.16;p.head=(.10*S,.16,.10*S)
        else:p.lean=.06;p.head=(.10*S,.02,0)
        return p
    if f<10:p=MV.stand((f-8)*2);p.R=('grip',V3(-.285,-.12,.03),(-.10,-.60,-.80));p.tool='cutlass';p.lean=.14 if who=='drowned' else .06;p.head=(.06*(f-8.5),.18 if who=='drowned' else .02,.10 if who=='drowned' else 0);return p
    return MV.slash(min(9,int((f-10)*1.29)))
B3=dict
CAST=dict(nan=B3(vest=(.30,.10,.34),trou=(.20,.12,.22),sash=(.88,.82,.70),skin=SKIN,head=nan,long=1),crump=B3(vest=(.86,.84,.78),trou=(.30,.34,.44),sash=(.80,.12,.08),skin=(.52,.30,.20),head=crump,long=1),pike=B3(vest=(.62,.30,.05),trou=(.20,.16,.12),sash=(.10,.22,.34),skin=(.50,.58,.38),head=gudgeon),herdwick=B3(vest=(.20,.34,.12),trou=(.34,.22,.12),sash=(.55,.32,.14),skin=(.90,.87,.80),head=herdwick),dot=B3(vest=(.060,.125,.255),trou=(.085,.115,.165),sash=(.60,.035,.035),skin=Pk,head=dot,strap=True),bassett=B3(vest=(.05,.24,.26),trou=(.14,.13,.16),sash=(.90,.88,.82),skin=(.70,.37,.16),head=bassett,long=1),hollis=B3(vest=(.30,.44,.52),trou=(.20,.30,.38),sash=(.55,.66,.66),skin=(.62,.80,.82),head=hollis),tuppence=B3(vest=(.45,.42,.40),trou=(.30,.28,.28),sash=(.85,.62,.20),skin=(.90,.36,.20),head=tuppence),clinker=B3(vest=(.48,.25,.08),trou=(.12,.17,.26),sash=(.72,.09,.05),skin=(.34,.44,.54),head=clinker,strap=True),hattersley=B3(vest=(.34,.06,.10),trou=(.10,.10,.14),sash=(.90,.66,.18),skin=(.06,.06,.08),head=hattersley,long=1),captain=LOOKS['boy'],guard=B3(vest=(.030,.070,.230),trou=(.82,.80,.74),sash=(.75,.07,.05),skin=(.95,.95,.94),head=guard,long=1),drowned=B3(vest=(.16,.24,.24),trou=(.10,.16,.18),sash=(.30,.14,.10),skin=(.44,.66,.56),head=drowned),loveday=LOOKS['octopus'],skerry=B3(vest=(.92,.62,.08),trou=(.10,.16,.28),sash=(.62,.08,.06),skin=(.50,.28,.13),head=skerry),suet=B3(vest=(.60,.06,.05),trou=(.10,.10,.13),sash=(.93,.90,.82),skin=(.93,.66,.16),head=suet,long=1),wick=B3(vest=(.10,.12,.22),trou=(.08,.09,.14),sash=(.96,.72,.22),skin=(.27,.18,.40),head=wick,long=1),cupping=B3(vest=(.05,.32,.36),trou=(.20,.16,.12),sash=(.90,.90,.88),skin=(.26,.56,.12),head=cupping,long=1),broad1=B3(vest=(.07,.14,.36),trou=(.05,.09,.22),sash=(.80,.68,.42),skin=(.03,.035,.05),head=monk_((.05,.10,.28),(.12,.22,.50),True),long=1),broad2=B3(vest=(.42,.10,.05),trou=(.26,.06,.03),sash=(.80,.68,.42),skin=(.03,.035,.05),head=monk_((.30,.07,.03),(.56,.16,.08),False),long=1))
LOOKS.update(CAST);SIZE=dict(nan=.95,crump=1.08,pike=.98,herdwick=1.06,dot=.96,bassett=.98,hollis=.90,tuppence=.86,clinker=1.10,hattersley=1.0,guard=1.06,drowned=1.03,loveday=1.05,skerry=.84,suet=1.12,wick=1.0,cupping=1.0,broad1=.98,broad2=1.04)
def bust(who,path,px=300):
    """a portrait: head and shoulders, turned a little"""
    s=view(px,px,px/.98,(0,0,0),40,True);light(s,3.5,(1.,.88,.68),(.46,.64,1.),.60);o=bpy.data.objects['s'];o.rotation_euler=Vector((.55,.62,-.60)).to_track_quat('-Z','Y').to_euler();o.data.angle=.12;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG';p=MV.stand(0);r,l=figure(p,who);r.rotation_euler=(0,0,.26);d=Vector((0,-cos(.16),sin(.16)));hz=1.06 if who not in('hattersley','crump','suet','wick','loveday') else 1.12;s.camera.location=Vector((.0,0,hz))+d*60;s.camera.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s.camera.data.ortho_scale=.98 if who not in('hattersley','clinker','dot','captain','crump','suet','wick','skerry','cupping','loveday') else 1.10;s.render.filepath=path;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    a=sys.argv;from sprites import spin,shade
    if a[1]=='look':
        N=a[3:];s=gstage(len(N),1,24,230,400)
        for i,n in enumerate(N):r,l=figure(MV.stand(0),n);r.location=((i-(len(N)-1)/2)*400/230,-1.0,0);r.rotation_euler=(0,0,.35)
        s.render.filepath=a[2];bpy.ops.render.render(write_still=True);from PIL import Image;q=Image.open(a[2]).convert('RGBA');b=Image.new('RGBA',q.size,(225,190,140,255));b.alpha_composite(q);b.convert('RGB').save(a[2])
    elif a[1]=='sprites':
        os.makedirs(a[2],exist_ok=True)
        for w in a[3:]:
            for k in range(8):t=time.time();s=gstage(8,1,24);r,l=figure(MV.stand(k*.5),w);spin(r,l,8,8,1,1.34*SIZE.get(w,1.));s.render.filepath=f'{a[2]}/{w}_{k}.png';bpy.ops.render.render(write_still=True);shade(f'{a[2]}/{w}_{k}_s.png',8,8,150,(54,92));print(w,k,round(time.time()-t,1),flush=True)
    elif a[1]=='walker':
        os.makedirs(a[2],exist_ok=True);w=a[3]
        for f in map(int,a[4:]):t=time.time();s=gstage(8,2,20,pad=256);r,l=figure(fightpose(f,w),w);spin(r,l,16,8,2,1.34*SIZE.get(w,1.),oxy=(120,164),cell=240,pad=256);s.render.filepath=f'{a[2]}/{w}_{f}.png';bpy.ops.render.render(write_still=True);shade(f'{a[2]}/{w}_{f}_s.png',16,8,150,(54,92));print(w,f,round(time.time()-t,1),flush=True)
    elif a[1]=='faces':
        os.makedirs(a[2],exist_ok=True)
        for w in a[3:]:
            for k in(0,1):BL[0]=bool(k);bust(w,f'{a[2]}/{w}_{k}.png');print(w,'face',flush=True)
