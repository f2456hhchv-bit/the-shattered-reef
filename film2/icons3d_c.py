# clothes, bottles, plants, grit and relics
from icons3d import *;from icons3d_b import leaf,green,grill,rocky,steam,T0,bowl,away
import beast
def clay(name,parts,m,paint=None,k=2.85,cut=(),res=.0055):
    """modelled in the round, small, then scaled up. everything in parts is given at full size"""
    q=[(lambda P,f=f:f(P*k)/k,c,b/k) for f,c,b in parts];u=[(lambda P,f=f:f(P*k)/k,c,b/k) for f,c,b in cut];o=sculpt(name,q,m,(lambda v,n,c:paint(v*k,n,c)) if paint else None,res,.36,u);o[0].scale=(k,k,k);return o
fab=lambda sc=60,r=.9:beast.skinmat('fab',r,(sc,.004));g_=lambda:metal_((.92,.60,.17),.22,.3)
def dots(P,r,m,sq=(1,.6,1)):[ball(p,r,m,sq) for p in P]
@icon
def coat():
    Y=(.72,.43,.055);D=(.52,.28,.030);P=[(ell((0,0,-.10),(.46,.20,.62)),Y,.05),(ell((0,.0,-.48),(.56,.21,.34)),Y,.12),(ell((0,.02,.34),(.42,.20,.20)),Y,.10)]+[x for s in(-1,1) for x in((cap((s*.36,0,.34),(s*.66,-.02,-.18),.17,.145),Y,.05),(cap((s*.66,-.02,-.18),(s*.68,-.05,-.50),.145,.15),Y,.03))]+[(ell((0,.03,.62),(.25,.20,.27)),Y,.07)]
    clay('coat',P,beast.skinmat('oil',.33,(30,.006),coat=.55),lambda v,n,c:c*(1-.35*np.clip(np.sin(v[:,2]*9+v[:,0]*12)*.5,0,1)*(v[:,2]<.3))[:,None],cut=[(ell((0,-.20,.60),(.155,.24,.17)),(.10,.055,.012),.03),(lambda p:np.maximum(-p[...,2]-.84,-9)*-1*0+(p[...,2]+.80),(.2,.1,.02),.01)])
    slab(T0,[(-.045,-.78),(.045,-.78),(.045,.36),(-.045,.36)],.04,mt(D,Y,rough=.35,coat=.5),.012,-.235)
    for z in(.22,-.04,-.30,-.56):[tube('tg',np.array([(s*.03,-.27,z),(s*.17,-.255,z)]),.016,mt((.35,.22,.10),(.6,.45,.25),30.)) for s in(-1,1)];limb('tog',np.array([(-.055,-.285,z),(.055,-.285,z)]),[.030,.030],wood_(rot=pi/2),12)
    [slab(turn(s*4,1.,s*.30,-.50,-.225),[(-.13,-.06),(.13,-.06),(.13,.05),(-.13,.05)],.05,mt(D,Y,rough=.35,coat=.5),.02) for s in(-1,1)]
def front(T,out,y=-.1,bul=.16):pass
@icon
def waist():
    a=(.055,.018,.035);b=(.18,.065,.110);m=NT('quilt');P=m.obj();sp=m.n('SeparateXYZ');m.l(P,sp.inputs[0]);u=m.math('ABSOLUTE',m.math('SINE',m.math('MULTIPLY',m.math('ADD',sp.outputs[0],sp.outputs[2]),13.)),0);w=m.math('ABSOLUTE',m.math('SINE',m.math('MULTIPLY',m.math('SUBTRACT',sp.outputs[0],sp.outputs[2]),13.)),0);h=m.math('MULTIPLY',m.ramp(u,.0,.5),m.ramp(w,.0,.5));m.set(Base_Color=m.mix(h,a,m.mix(m.noise(12,6),a,b)),Roughness=.7,Sheen_Weight=.5,Normal=m.bump(h,.05,1.));br=mt((.40,.22,.05),(.66,.42,.13),30.,.45,.5)
    for s in(-1,1):
        X=[]
        for z in lin(-.86,.84,34):
            xo=.56-.10*sin((z+.86)/1.7*pi)+(.06 if z<-.5 else 0) if z<.18 else .47-.20*sin(min(1,(z-.18)/.34)*pi/2)+.16*max(0,(z-.52)/.32);xi=.012 if z<.06 else .012+.27*((z-.06)/.78)**.9;zz=z-(.16*(1-0) if 0 else 0);X.append([(s*(xi+(xo-xi)*q),-.20*cos((xi+(xo-xi)*q)/.62*1.35)-.03,zz+(-.14*(1-abs(q-.35)*1.4) if z<-.80 else 0)) for q in lin(0,1,14)])
        X=np.array(X);grid('v',X,m.m,False,1,.06);tube('e',np.concatenate([X[::-1,0]+V(0,-.035,0),X[0]+V(0,-.03,0)]),.024,br);tube('e2',X[:,-1]+V(0,-.02,0),.022,br);slab(turn(s*-8,1.,s*.30,-.36,-.20),[(-.13,-.025),(.13,-.025),(.13,.03),(-.13,.03)],.05,br,.01)
    K_=np.array([[(x,.16,z) for x in lin(-.42,.42,8)] for z in(-.8,0,.78)]);grid('bk',K_,mt((.03,.012,.02),(.07,.03,.045)),False,0,.03);dots([(.055,-.27,z) for z in(-.06,-.24,-.42,-.60)],.035,g_())
@icon
def navy():
    N=(.020,.045,.145);R=(.50,.040,.030);P=[(ell((0,0,.04),(.42,.20,.52)),N,.05),(ell((0,.02,.34),(.44,.19,.18)),N,.10)]+[x for s in(-1,1) for x in((cap((s*.36,0,.34),(s*.64,-.02,-.12),.15,.125),N,.05),(cap((s*.64,-.02,-.12),(s*.68,-.05,-.34),.125,.13),N,.03),(cap((s*.685,-.05,-.37),(s*.70,-.06,-.52),.150,.155),R,.005),(cap((s*.26,.04,-.20),(s*.34,.05,-.72),.20,.13),N,.05),(ell((s*.13,-.02,.60),(.10,.13,.12)),N,.03))]
    clay('nv',P,fab(),cut=[(ell((0,-.10,-.70),(.17,.5,.42)),(.45,.43,.38),.02)]);w=cloth_((.50,.48,.42),(.80,.77,.69));X=np.array([[(x*(.17-.05*abs(z)),-.215+.05*x*x-.0*z,z) for x in lin(-1,1,9)] for z in lin(-.34,.50,16)]);grid('wc',X,w,False,1,.03);r=cloth_((.22,.018,.015),(.52,.05,.04))
    for s in(-1,1):
        mesh_=np.array([[(s*(.15+.14*q),-.235+.02*q,.50-.62*t*(1-.35*q)) for q in lin(0,1,5)] for t in lin(0,1,8)]);grid('lp',mesh_,r,False,1,.03);dots([(s*.25,-.265,.40-.15*i) for i in range(4)],.034,g_());e=V(s*.44,-.03,.52);slab(turn(s*18,1.,e[0],e[2],e[1]),[(-.20,-.03),(.20,-.03),(.18,.06),(-.18,.06)],.26,g_(),.03);o=V(s*.60,-.04,.44);[tube('fr',np.array([o+V(cos(a)*.085*s+.0,-.14*sin(a)*1.,0),o+V(cos(a)*.10*s,-.15*sin(a),-.16)]),.016,g_()) for a in lin(-.4,pi*.85,10)];dots([(s*.70,-.215,z) for z in(-.40,-.50)],.026,g_());[tube('br',np.array([(s*.70+.15*cos(t),-.06-.15*sin(t),z) for t in lin(0,pi,14)]),.014,g_()) for z in(-.365,)]
    dots([(0,-.255,z) for z in(.34,.18,.02,-.14,-.28)],.026,g_());ball((0,-.22,.58),.11,w,(1,.8,.9))
@icon
def pads():
    from creatures import shellm
    m=shellm((.030,.10,.13),(.12,.27,.31),.30,.02)
    for cx,cz,y,s in((-.26,.28,0,1.),(.36,-.10,-.35,1.)):
        T=turn(-20,s,cx,cz,y);f=lambda u,v:.62*(1+.10*abs(sin(v*9)));X=np.array([[(.60*sin(a)*(1-.15*t)*(1+.05*abs(sin(a*5.5))*t),-.34*cos(a)*(.5+.5*sin(t*pi*.8+.3))-.02*abs(sin(a*5.5)),.40-.80*t-.10*abs(sin(a*5.5))*t) for a in lin(-1.25,1.25,46)] for t in lin(0,1,18)]);grid('p',T(X),m,False,1,.05);[tube('rg',T(np.array([(.60*sin(a)*(1-.15*t)*1.02,-.36*cos(a)*(.5+.5*sin(t*pi*.8+.3))-.03,.40-.80*t) for a in lin(-1.2,1.2,24)])),.012,mt((.20,.42,.46),rough=.3,coat=.6)) for t in(.25,.5,.75)]
    b_=hide();limb('st',smooth([(-.66,-.1,.0),(-.72,-.35,-.40),(-.30,-.5,-.72),(.30,-.55,-.66)],26),np.full(26,.075),b_,12,.35);slab(turn(-62,1.,-.60,-.56,-.52),[(-.12,-.10),(.12,-.10),(.12,.10),(-.12,.10)],.05,brass(),.02);slab(turn(-62,1.,-.60,-.56,-.55),[(-.065,-.055),(.065,-.055),(.065,.055),(-.065,.055)],.05,b_,.01)
@icon
def bag():
    L=(.30,.135,.055);P=[(ell((0,0,-.22),(.70,.30,.50)),L,.02),(lambda p:np.maximum.reduce([np.abs(p[...,0])-.56,np.abs(p[...,1])-.19,np.abs(p[...,2]+.20)-.42])-.10,L,.06)];clay('bag',P,beast.skinmat('lth',.5,(26,.010),coat=.2),None);f=hide((.13,.045,.016),(.36,.145,.055));X=np.array([[(x*(.68-.02*t),-.10-.24*sin(min(1,t*1.6)*pi/2),.30-.44*t-.05*(1-x*x)*t) for x in lin(-1,1,20)] for t in lin(0,1,12)]);grid('fl',X,f,False,1,.06);grid('tp',np.array([[(x*.67,y,.32) for x in lin(-1,1,10)] for y in(.24,.05,-.12)]),f,False,0,.06);th=mt((.75,.60,.38));tube('sti',X[-2]*V(.94,1,1)+V(0,-.045,0),.010,th)
    for s in(-1,1):slab(T0,[(s*.34-.06,-.46),(s*.34+.06,-.46),(s*.34+.06,.20),(s*.34-.06,.20)],.05,hide((.06,.022,.009),(.17,.065,.026)),.015,-.385);slab(T0,[(s*.34-.10,-.28),(s*.34+.10,-.28),(s*.34+.10,-.12),(s*.34-.10,-.12)],.05,brass(),.02,-.41);rodd(T0,(s*.34,-.45,-.26),(s*.34,-.45,-.14),.014,hide())
    limb('han',smooth([(-.46,0,.34),(-.40,0,.72),(0,0,.90),(.40,0,.72),(.46,0,.34)],28),np.full(28,.065),f,14,.8);r=cloth_((.015,.04,.13),(.05,.11,.30));limb('roll',np.stack([lin(-.56,.56,12),0*lin(0,1,12)-.04,0*lin(0,1,12)+.44],1),np.full(12,.155),r,24);[tube('sp',np.array([(s*.565,-.04+q*.14*cos(q*19),.44+q*.14*sin(q*19)) for q in lin(.1,1,40)]),.012,mt((.10,.18,.40))) for s in(-1,1)];[ring(T0,(x,-.04,.44),.16,.022,hide(),'x') for x in(-.34,.34)]
@icon
def softboots():
    for cx,y,s in((-.26,.15,.92),(.20,-.35,1.)):
        L=(.29,.125,.050);f=lambda p:(p-V(cx,y,0))/s;G=lambda e:(lambda P:e(f(P))*s);P=[(G(cap((-.05,0,-.60),(-.08,0,.60),.215,.235)),L,.03),(G(ell((.06,0,-.66),(.30,.20,.19)),),L,.08),(G(ell((.34,0,-.70),(.30,.19,.15)),),L,.10)];clay('bt',P,beast.skinmat('lth',.55,(24,.012),coat=.15),lambda v,n,c:c*(1-.35*np.clip(np.sin(v[:,2]*17+v[:,0]*5)-.4,0,1)*(np.abs(v[:,2]+.28)<.30))[:,None]);T=turn(0,s,cx,0,y);u=hide((.10,.040,.016),(.32,.14,.06));turned(lambda P:T(np.asarray(P)+V(-.08,0,0)),[(.245,.42),(.285,.44),(.290,.74),(.262,.78),(.235,.76),(.22,.5)],u);d=hide((.045,.018,.008),(.13,.05,.02));grid('sole',T(np.array([[(.14+.52*cos(t)*(1. if cos(t)>0 else .74),.215*sin(t),z) for t in np.linspace(0,2*pi,44,endpoint=False)] for z in(-.88,-.80)])),d,True,0,.03);slab(T,[(-.27,-.92),(.0,-.92),(.0,-.80),(-.27,-.80)],.34,d,.03);ring(T,(-.05,0,-.42),.235,.034,d,'z');slab(T,[(.02,-.49),(.16,-.49),(.16,-.35),(.02,-.35)],.04,brass(),.02,-.245)
# ---------- glass
def flask(pr,c,lv,T=T0,cork=True,tint=(.86,.94,.95),cr=.10,cz=None,ov=1.):
    """a bottle, its drink up to lv, and its cork"""
    F=lambda P:T(np.asarray(P)*V(1,ov,1));turned(F,pr,glass(tint,.02),64);inn=[(max(.001,r-.045),z) for r,z in pr if z<=lv];inn=[(.001,inn[0][1]+.045)]+[(r,max(z,inn[0][1]+.045)) for r,z in inn]+[(max(.001,np.interp(lv,[z for r,z in pr],[r for r,z in pr])-.045),lv),(.001,lv)];m=NT('dr');m.set(Base_Color=c,Roughness=.06,Coat_Weight=1.,Emission_Color=c,Emission_Strength=.28);turned(F,inn,m.m,48)
    if cork:z=pr[-1][1] if cz is None else cz;limb('cork',T(np.array([(0,0,z-.10),(0,0,z+.12)])),[cr*.9,cr*1.08],mt((.34,.20,.09),(.62,.42,.22),16.,.9),20);grid('ct',T(np.array([[(q*sin(t),-q*cos(t),z+.12) for t in np.linspace(0,2*pi,24,endpoint=False)] for q in(cr*1.08,.001)])),mt((.34,.20,.09),(.62,.42,.22),16.,.9),True)
    for x,z,r in((-.16,lv-.22,.030),(.12,lv-.34,.022),(.02,lv-.14,.018)):ball(T(V(x,-.30,z)),r,mt((1.,1.,1.),rough=.1,emit=.5))
def rnd(R,z0,neck,top,n=22):return [(.001,z0-R)]+[(R*sin(a),z0-R*cos(a)) for a in lin(.18,pi-math.asin(neck/R),n)]+[(neck,z0+R*1.15),(neck,top-.06),(neck*1.5,top-.03),(neck*1.5,top)]
def label(T,w,h,y,z=0.,c=(.84,.77,.60)):o=slab(T,[(-w,z-h),(w*.9,z-h*1.05),(w,z+h),(-w*.96,z+h*.94)],.02,mt(tuple(x*.72 for x in c),c,5.,.9),.005,y);return o
def heart(T,c,s,y,m):t=lin(0,2*pi,40)[:-1];return slab(T,[(c[0]+s*.062*16*sin(a)**3/1.,c[1]+s*.062*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))) for a in t][::-1],.04,m,.008,y)
@icon
def tonic():flask(rnd(.60,-.30,.15,.72),(.72,.040,.050),-.02,cr=.145);X=np.array([[(.616*sin(a)*cos(b_),-.616*cos(a)*cos(b_),-.34+.616*sin(b_)) for a in lin(-.52,.52,12)] for b_ in lin(-.38,.34,8)]);grid('lb',X,mt((.62,.54,.38),(.86,.79,.62),5.,.9),False,0,.012);heart(T0,(0,-.34),.16,-.645,mt((.62,.05,.05)))
@icon
def quick():flask([(.001,-.84),(.58,-.84),(.62,-.78),(.58,-.68),(.155,.34),(.15,.50),(.19,.53),(.19,.58)],(.01,.46,.50),-.22,cr=.14);ring(T0,(0,0,-.79),.62,.035,g_(),'z');turned(T0,[(.16,.40),(.20,.42),(.20,.50),(.16,.52)],g_());ball((0,0,.78),.11,g_())
@icon
def venom():
    P=[(ell((0,0,.06),(.56,.50,.50)),(.17,.03,.30),.02),(ell((0,-.04,-.36),(.34,.34,.30)),(.17,.03,.30),.14),(cap((0,0,.46),(0,0,.74),.15,.13),(.17,.03,.30),.10)];m=NT('vn');m.set(Base_Color=(.20,.025,.42),Roughness=.06,Coat_Weight=1.,Emission_Color=(.30,.03,.65),Emission_Strength=.16);d=(.01,.0,.02);o=clay('vs',P,m.m,cut=[(ell((s*.20,-.44,.06),(.13,.14,.135)),d,.03) for s in(-1,1)]+[(ell((0,-.52,-.13),(.04,.12,.07)),d,.02)]+[(ell((x,-.42,-.42),(.018,.16,.11)),d,.01) for x in(-.15,-.05,.05,.15)]);[ball((s*.20,-.34,.06),.10,mt((.06,.01,.10),emit=.0)) for s in(-1,1)];[ball((s*.20,-.43,.06),.035,mt((.60,.95,.30),emit=3.)) for s in(-1,1)]
    w=mt((.36,.015,.02),(.62,.040,.045),6.,.25,coat=.7);limb('wx',np.array([(0,0,.68),(0,0,.96)]),[.17,.165],w,24);ball((0,0,.96),.165,w,(1,1,.4));[limb('dr',np.array([(.17*sin(a),-.17*cos(a),.72),(.165*sin(a),-.165*cos(a),.60-l)]),[.035,.045],w,10) for a,l in((-.6,.06),(.1,.12),(.8,.02))]
@icon
def tough():
    G=mt((.045,.105,.045),(.12,.25,.10),4.,.22,coat=1.);B_=mt((.40,.27,.14),(.66,.48,.28),5.,.5,coat=.4);turned(T0,[(.001,-.86),(.56,-.86),(.63,-.80),(.64,-.20),(.60,-.10)],B_,64);turned(T0,[(.60,-.10),(.64,-.12),(.62,.16),(.46,.38),(.24,.50),(.17,.56),(.17,.70),(.21,.72),(.21,.78),(.12,.78)],G,64);limb('h',smooth([(.18,0,.64),(.52,0,.70),(.84,0,.42),(.82,0,.06),(.58,0,-.10)],26),np.full(26,.062),G,14);w=mt((.36,.03,.02),(.62,.07,.045),7.,.6);limb('ck',np.array([(0,0,.74),(0,0,.95)]),[.15,.17],w,20);ball((0,0,.95),.17,w,(1,1,.3));d=mt((.05,.03,.02));[tube('a',np.array(P),.030,d) for P in([(-.20,-.64,-.70),(0,-.665,-.24)],[(0,-.665,-.24),(.20,-.64,-.70)],[(-.11,-.66,-.52),(.11,-.66,-.52)])]
@icon
def poppyt():
    a=np.linspace(0,2*pi,48,endpoint=False);se=lambda t,w,d:(w*np.sign(cos(t))*abs(cos(t))**.45,d*np.sign(sin(t))*abs(sin(t))**.45);f=lambda R:np.array([[(*se(t,w,d),z) for t in a] for w,d,z in R]);grid('g',f([(.001,.001,-.86),(.56,.26,-.86),(.60,.29,-.80),(.60,.29,.22),(.52,.25,.34),(.18,.18,.42),(.15,.15,.50),(.15,.15,.62),(.20,.20,.64),(.20,.20,.70)]),glass((.86,.94,.95)),True,1);m=NT('d');m.set(Base_Color=(.66,.030,.022),Roughness=.06,Coat_Weight=1.,Emission_Color=(.66,.03,.022),Emission_Strength=.3);grid('d',f([(.001,.001,-.80),(.52,.22,-.80),(.55,.24,-.74),(.55,.24,.12),(.001,.001,.12)]),m.m,True,1);limb('ck',np.array([(0,0,.56),(0,0,.86)]),[.13,.15],mt((.34,.20,.09),(.62,.42,.22),16.,.9),20);ball((0,0,.86),.15,mt((.62,.42,.22),rough=.9),(1,1,.15));label(T0,.34,.28,-.315,-.32);[ball((.13*cos(t),-.335,-.30+.13*sin(t)),.095,mt((.66,.05,.035)),(1,.15,1)) for t in lin(0,2*pi,6)[:-1]];ball((0,-.35,-.30),.055,Kflat((.02,.015,.015)),(1,.3,1))
@icon
def redt():
    t=lin(0,pi,26);hx=lambda a:.050*16*sin(a)**3;hz=lambda a:.050*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))-.10
    def ht(s,m,nm):
        A=np.linspace(0,2*pi,60,endpoint=False);X=[]
        for q in lin(0.01,1,14):X.append([(hx(a)*q*s,-.34*s*math.sqrt(max(0,1-q*q))**1.0,(hz(a)+.15)*q*s-.15) for a in A])
        for q in lin(1,.01,14)[1:]:X.append([(hx(a)*q*s,.34*s*math.sqrt(max(0,1-q*q)),(hz(a)+.15)*q*s-.15) for a in A])
        grid(nm,np.array(X),m,True,1)
    m=NT('d');m.set(Base_Color=(.66,.010,.030),Roughness=.05,Coat_Weight=1.,Emission_Color=(.75,.01,.035),Emission_Strength=.35);ht(1.,m.m,'hd');turned(T0,[(.13,.22),(.12,.34),(.12,.60),(.16,.62),(.16,.68)],mt((.62,.78,.80),rough=.05,coat=1.));limb('ck',np.array([(0,0,.60),(0,0,.82)]),[.11,.13],mt((.34,.20,.09),(.62,.42,.22),16.,.9),20);limb('hl',smooth([(-.52,-.24,.22),(-.60,-.20,.02),(-.52,-.24,-.18)],10),.032*np.sin(lin(.2,pi-.2,10)),mt((1.,.75,.75),emit=.7,rough=.1),10);rope(smooth([(-.12,-.06,.44),(.06,-.15,.42),(.14,0,.44),(.36,-.05,.60),(.60,-.05,.52),(.66,-.05,.30)],20),.028,mt((.80,.77,.69)),tw=6)
# ---------- plants
@icon
def kelp():
    m=mt((.040,.060,.012),(.20,.24,.060),6.,.30,coat=.6,bump=.05);r=np.random.default_rng(5)
    def br(p,d,L,R,lv):
        q=lin(0,1,12);P=np.array([p+d*L*a+V(.05*sin(a*7+lv+p[0]*9),-.03*lv,0) for a in q]);limb('k',P,R*(1+.22*np.sin(q*22))*(1-.25*q),m,14,.55);e=P[-1];ball(e,R*1.05,m,(1,.7,1.1))
        if lv<2:
            for s in(-1,1):a=s*r.uniform(.42,.62);n=V(d[0]*cos(a)+d[2]*sin(a),d[1]-.05,-d[0]*sin(a)+d[2]*cos(a));br(P[-1-int(r.integers(0,2))],n,L*.80,R*.88,lv+1)
    for x,a in((-.20,-.38),(.04,.02),(.24,.42)):br(V(x*.6,-.05,-.62),V(sin(a),0,cos(a)),.52,.088,0)
    rocky(8,(0,0,-.76),.30,(1.4,.9,.6),mt((.10,.11,.13),(.30,.31,.33),4.,.9,bump=.05))
@icon
def myrtle():
    st=mt((.10,.045,.02),(.26,.13,.055),9.);P=smooth([(-.34,0,-.95),(-.16,0,-.3),(.06,0,.35),(.34,0,.92)],30);limb('s',P,lin(.040,.014,30),st,12);g=green((.020,.075,.022),(.075,.22,.050))
    for i in range(3,29,3):
        for s in(-1,1):leaf(T0,tuple(P[i]+V(0,-.02,0)),(s*.9+.25,-.2,.55),.40-.004*i,.085,g,.2)
    leaf(T0,tuple(P[-1]),(.3,0,1),.24,.06,g);[ball(P[i]+V(s*.10,-.10,.07),.062,mt((.72,.22,.03),rough=.25,coat=1.)) for i,s in((20,1),(23,-1),(25,1),(27,-1),(17,-1))]
@icon
def shroom():
    c=mt((.62,.26,.040),(.88,.48,.11),5.,.55,coat=.2,bump=.03);w=mt((.52,.42,.27),(.78,.68,.49),6.,.7)
    for x,z,s,y in((0,-.10,1.,0),(-.56,-.42,.58,-.2),(.56,-.44,.58,-.2)):
        T=turn(x*8,s,x,z,y);a=np.linspace(0,2*pi,72,endpoint=False);f=lambda R:np.array([[(r*sin(t)*(1+wv*.06*sin(t*5+x*9)),-r*cos(t)*.8,zz+r*.34*cos(t)*-1*-.35+wv*.05*sin(t*5+1)) for t in a] for r,zz,wv in R]);grid('cap',T(f([(.001,.62,0),(.18,.60,0),(.36,.66,.5),(.60,.80,1),(.64,.79,1),(.62,.74,1),(.36,.50,.6),(.17,.28,0),(.14,.0,0)])),c,True,1);turned(T,[(.16,.30),(.13,.0),(.15,-.40),(.20,-.62),(.001,-.64)],w)
        for i in range(44):t=i*2*pi/44;e=V(sin(t),-cos(t)*.8,0);tube('gl',T(np.array([e*.15+V(0,0,.26),e*.34+V(0,-.0,.47+.34*.12*cos(t)),e*.56+V(0,0,.71+.56*.12*cos(t)+.05*sin(t*5+1))])),.009,mt((.50,.20,.03)))
    X=np.array([[(.86*q*cos(t),-.4*q*sin(t),-.74+.08*(1-q)+.10*q*-sin(t)*-1*-1) for t in np.linspace(0,2*pi,40,endpoint=False)] for q in lin(.01,1,6)]);grid('gr',X,mt((.03,.07,.015),(.10,.20,.04),9.,.9,bump=.06),True,1,.05);r=np.random.default_rng(3);C_=[[V(x+.04*q*k,-.35*abs(cos(x*1.5))-.02,-.78+h*q) for q in lin(0,1,5)] for x,h,k in zip(r.uniform(-.8,.8,260),r.uniform(.08,.22,260),r.normal(0,1,260))];strands('g',np.array(C_),.010,.002,mt((.05,.12,.02),(.15,.30,.06),5.))
@icon
def holly():
    g=mt((.030,.10,.12),(.16,.32,.33),7.,.35,coat=.5,st=(1,1,5.));pu=mt((.20,.04,.34),(.50,.16,.66),9.,.7);limb('s',np.array([(0,0,-.95),(.02,0,-.5),(0,0,.1)]),[.045,.04,.05],green(),12);q=lin(0,1,25)
    for d,L in(((-1,.1,.12),.92),((1,.1,.12),.92),((-.75,-.2,-.62),.82),((.75,-.2,-.62),.82),((0,-.3,-1),.62)):
        d=V(*d);d/=np.linalg.norm(d);e=V(-d[2],0,d[0]);X=[]
        for a in q:w=(.19*sin(a**.75*pi)**.8+.002)*(1+.75*max(0,sin(a*pi*6.+.5))**3);X.append([V(0,-.12,.06)+d*L*a+e*w*b_+V(0,-.06*abs(b_)+.02,.05*sin(a*3)) for b_ in(-1,-.5,0,.5,1)])
        grid('lf',np.array(X),g,False,1,.018);tube('v',np.array([V(0,-.15,.06)+d*L*a+V(0,0,.05*sin(a*3)) for a in q]),.010,mt((.45,.60,.56)))
    c=mt((.06,.13,.08),(.20,.33,.18),9.,.6);ball((0,-.18,.30),.26,c,(1,1,1.15));r=np.random.default_rng(2);C_=[];D_=[]
    for i in range(420):z=1-2*(i+.5)/420;a=i*2.4;w=math.sqrt(1-z*z);n=V(cos(a)*w,sin(a)*w,z);p=V(0,-.18,.30)+n*V(.26,.26,.30);(D_ if z>.45 else C_).append([p+n*(.30 if z>.45 else .09)*t+V(0,0,.10*t*t*(z>.45)) for t in lin(0,1,5)])
    strands('a',np.array(C_),.011,.002,mt((.30,.46,.28)));strands('b',np.array(D_),.016,.004,pu)
def petal(T,c,d,L,w,m,cup=.3):d=V(*d);d/=np.linalg.norm(d);e=np.cross(d,[0,1.,0]);e/=np.linalg.norm(e);grid('pt',T(np.array([[V(*c)+d*L*a+e*w*b_*sin(min(1,a*1.25+.08)*pi*.62)**.8+V(0,-cup*a*a*L*.9-.10*b_*b_*a+.02*sin(b_*9+a*7)*a,.02*sin(b_*8)*a) for b_ in lin(-1,1,11)] for a in lin(0,1,11)])),m,False,1,.014)
@icon
def poppy():
    g=green();P=smooth([(.10,0,-.95),(-.03,0,-.5),(0,0,.25)],14);limb('s',P,np.full(14,.028),g,10);[leaf(T0,p,d,.46,.13,g) for p,d in(((-.01,-.02,-.50),(-1,0,.45)),((.03,-.02,-.66),(1,0,.35)))];m=mt((.52,.018,.012),(.82,.075,.040),5.,.5,sheen=.3,bump=.02,st=(4,4,1));c=(0,-.05,.32)
    for y,off,L in((.06,.3,.62),(0,1.0,.58)):[petal(T0,(0,c[1]+y,c[2]),(cos(a+off),0,sin(a+off)),L,.40,m,.35) for a in lin(0,2*pi,5)[:-1]]
    d=mt((.012,.010,.014),rough=.5);ball((0,-.20,.32),.13,mt((.10,.20,.06),(.22,.36,.12),9.),(1,.8,1));[rodd(T0,(.10*cos(t),-.20,.32+.10*sin(t)),(.27*cos(t),-.28,.32+.27*sin(t)),.008,d) and ball((.27*cos(t),-.28,.32+.27*sin(t)),.024,d) for t in lin(0,2*pi,23)[:-1]]
@icon
def bloodw():
    g=mt((.12,.020,.022),(.30,.055,.045),8.,.5);f=mt((.52,.020,.060),(.84,.13,.20),7.,.35,coat=.4)
    for x0,x1,h in((-.05,-.58,.55),(0,.02,.95),(.05,.60,.60)):
        P=smooth([(x0,0,-.92),(x0+(x1-x0)*.35,0,-.2),(x1,-.03,h)],30);limb('s',P,lin(.030,.012,30),g,10)
        for i in range(17,30):
            for k in range(3):a=i*1.9+k*2.1;ball(P[i]+V(.085*cos(a)*(1.25-i/40),-.07*sin(a)-.02,.02),.052*(1.55-i/32),f,(1,1,1.25))
        for i,s in((6,1),(9,-1),(13,1)):leaf(T0,tuple(P[i]),(s,0,.75),.38,.10,mt((.05,.09,.03),(.26,.12,.05),6.,.45,coat=.3))
# ---------- grit: glowing splinters of shell, and what each sort is kept in
def grit(c,c2,seed,z=.0,R=.60,n=34,e=1.7):
    e*=.8
    r=np.random.default_rng(seed);ms=[mt(c,c2,4.,.2,coat=.8,emit=e),mt(c2,tuple(min(1,x*1.5+.15) for x in c2),4.,.2,coat=.8,emit=e*1.2),mt((.66,.62,.52),(.88,.85,.76),5.,.35,coat=.4)]
    for i in range(n):
        a=r.uniform(0,2*pi);q=math.sqrt(r.uniform(0,1));x,y=q*R*cos(a),-q*R*.38*sin(a)-.12;h=z+.30*(1-q*q)+r.uniform(-.03,.05);d=V(cos(a)*q*.9+r.normal(0,.3),-.25,1.+r.normal(0,.2));d/=np.linalg.norm(d);L=r.uniform(.16,.34)*(1.25-.4*q);e_=np.cross(d,[0,1,0]);w=r.uniform(.055,.10);P=V(x,y,h);X=np.array([[P+d*L*t+e_*(w*(1-t)**.7*cos(b_)+.10*t*t*((i%2)*2-1))+V(0,1,0)*w*.55*(1-t)**.7*sin(b_) for b_ in lin(0,2*pi,7)[:-1]] for t in(-.35,.0,.35,.7,1.)]);grid('sp',X,ms[i%3],True).data.polygons.foreach_set('use_smooth',[False]*24)
    bulb_=bpy.data.lights.new('p','POINT');bulb_.energy=5;bulb_.color=c2;bulb_.shadow_soft_size=.3;o=link(bpy.data.objects.new('p',bulb_));o.location=(0,-.5,z+.55)
def spark(p,s,m,k=4):
    X=[];n=k*2
    for i in range(n):a=i*pi/k+pi/2;q=s if i%2==0 else s*.22;X.append((p[0]+q*cos(a),p[2]+q*sin(a)))
    slab(T0,X,.03,m,.005,p[1])
@icon
def gstorm():bowl(T0,(.70,.50,.20),(.018,.050,.17),.72,.46,-.84,(.02,.10,.14));grit((.02,.34,.46),(.20,.85,.95),1,-.36,.56);slab(turn(8,1.,.44,.48,-.5),[(-.02,-.40),(.17,.05),(.05,.05),(.16,.40),(-.10,.02),(.02,.02)],.06,mt((.45,.95,1.),emit=4.),.008)
@icon
def gfire():
    m=metal_((.60,.24,.10),.36,.6);sh=lambda P:np.stack([P[...,0]+P[...,1]*.42,P[...,1],P[...,2]-P[...,1]*.36],-1)
    for c,h in(((0,-.34,-.50),(.62,.03,.30)),((-.60,0,-.50),(.03,.34,.30)),((.60,0,-.50),(.03,.34,.30)),((0,.34,-.50),(.62,.03,.30))):v=sh(K.CUBE*np.array(h)+np.array(c)*V(1,-1,1)*V(1,-1,1));o=mesh('bx',v,K.CF,m,False);o.modifiers.new('b','BEVEL').width=.012
    [ball(sh(V(x,-.39,z)),.030,brass()) for x in(-.55,-.28,0,.28,.55) for z in(-.74,-.26)];grit((.72,.10,.01),(1.,.52,.10),2,-.24,.50,32,2.);[limb('fl',smooth([(x,-.3,.05),(x-.07*s,-.3,.25),(x+.05*s,-.3,.42),(x-.02*s,-.3,h)],16),.085*np.sin(lin(.35,pi,16))**.9+.002,mt((1.,.30,.03),(1.,.72,.18),3.,.5,emit=3.5),12) for x,h,s in((-.24,.56,1),(.06,.90,-1),(.32,.62,1))]
@icon
def glight():
    turned(T0,[(.001,-.84),(.46,-.84),(.60,-.10),(.57,-.10),(.44,-.78),(.001,-.78)],glass((.80,.93,.96)),64);[ring(T0,(0,0,z),r,.030,g_(),'z') for z,r in((-.11,.60),(-.82,.465))];grit((1.,.74,.28),(1.,.94,.66),3,-.20,.50,34,2.6);f=mt((1.,.86,.50),emit=2.2);[ball((x,y,z),.10,f) for x,y,z in((-.22,-.1,-.5),(.16,-.15,-.58),(.02,-.2,-.38),(.28,0,-.34),(-.1,0,-.66))];[rodd(T0,(.50*sin(a),-.3,.28+.42*cos(a)),(.68*sin(a),-.3,.28+.60*cos(a)),.022,mt((1.,.86,.45),emit=4.)) for a in(-.8,-.27,.27,.8)]
@icon
def gblood():bowl(T0,(.55,.50,.42),(.80,.77,.70),.72,.44,-.70,(.30,.008,.018));grit((.50,.008,.025),(.95,.06,.10),4,-.24,.52,32,1.4);[clay('sk',[(ell((x,-.52,-.72),(.15,.14,.14)),(.78,.74,.64),.02),(ell((x,-.56,-.84),(.09,.10,.07)),(.78,.74,.64),.03)],beast.skinmat('bn',.5),cut=[(ell((x+s*.055,-.66,-.72),(.040,.06,.045)),(.04,.02,.02),.01) for s in(-1,1)],res=.0045) for x in(-.40,.40)];w=mt((.60,.01,.025),rough=.08,coat=1.);[limb('d',np.array([(x,y,-.26),(x,y-.02,-.34-l)]),[.03,.05],w,12) and ball((x,y-.02,-.34-l),.05,w) for x,y,l in((-.20,-.64,.14),(.06,-.69,.06),(.26,-.62,.18))]
@icon
def gillus():bowl(T0,(.72,.36,.36),(.84,.60,.58),.76,.46,-.84,(.30,.16,.30));grit((.55,.22,.62),(.45,.85,.80),6,-.38,.58,36,1.3);rodd(turn(38,1.,.50,.24,-.3),(0,0,-.40),(0,0,.48),.036,wood_(rot=.66));[spark((x,-.6,z),s,mt((1.,.88,.98),emit=3.)) for x,z,s in((-.42,.40,.14),(-.12,.62,.09),(.14,.40,.07))]
@icon
def gdivin():
    bowl(T0,(.40,.17,.05),(.38,.15,.055),.70,.46,-.84,(.10,.03,.14));m=mt((.18,.06,.025),(.42,.17,.07),5.,.3,coat=.6);limb('h',smooth([(.62,0,-.62),(.90,0,-.44),(.80,0,-.05),(.74,0,.26),(.90,0,.44),(1.0,0,.28)],30),lin(.075,.045,30),m,14);grit((.26,.06,.62),(.72,.45,1.),7,-.38,.52,34,1.5);w=mt((.92,.84,.55),emit=1.5);t=lin(-1,1,24);[tube('e',np.array([(.30*a-.10,-.6,.56+s*.15*(1-a*a)) for a in t]),.024,w) for s in(-1,1)];ball((-.10,-.6,.56),.085,mt((.55,.28,1.),emit=2.),(1,.5,1));ball((-.10,-.65,.56),.035,Kflat((.01,.0,.02)),(1,.5,1))
# ---------- relics
def spiral(T,turns,R0,grow,rise,m,tube_r=.9,n=150,end=None,rib=0.,sq=1.):
    """a shell, grown the way shells grow"""
    a=lin(0,turns*2*pi,n);s=np.exp(grow*(a-a[-1]));P=np.stack([R0*s*np.cos(a),R0*s*np.sin(a)*1.,rise*(1-s)],1);X=[];C=[];th=np.linspace(0,2*pi,30,endpoint=False)
    for i,(p,q) in enumerate(zip(P,s)):r=R0*tube_r*q*(1+rib*sin(a[i]*14));e=V(cos(a[i]),sin(a[i]),0);X.append([p+e*r*cos(t)+V(0,0,1)*r*sq*sin(t) for t in th]);C+=[a[i]]*30
    o=grid('shell',T(np.array(X)),m,True,1);q=o.data.attributes.new('a','FLOAT','POINT');q.data.foreach_set('value',np.array(C,'f4'));return T(np.array(X[-1])),T(P[-1])
def shellmat(a,b,bands=0,rough=.25):
    m=NT('sh');n=m.noise(6,8,.65);c=m.mix(m.ramp(n,.3,.7),a,tuple(min(1,x*1.35) for x in a));v=m.attr('a')
    if bands:P=m.obj();sp=m.n('SeparateXYZ');m.l(P,sp.inputs[0]);w=m.math('SINE',m.math('ADD',m.math('MULTIPLY',v,bands),m.math('MULTIPLY',n,1.5)));c=m.mix(m.ramp(w,.35,.6),c,b)
    m.set(Base_Color=c,Roughness=rough,Coat_Weight=.8,Coat_Roughness=.1,Normal=m.bump(m.math('ADD',n,m.math('SINE',m.math('MULTIPLY',v,26.))),.012,.7));return m.m
def whelk(T,a,b,bands,lip,s=1.,turns=5.,grow=.155):
    F=lambda P:T(np.asarray(P)[...,[0,1,2]]*V(s,s,s));E,c=spiral(F,turns,.34,grow,1.25,shellmat(a,b,bands),1.02,170,sq=1.25);return E,c
@icon
def sock():
    T=turn(28,1.,0,0);F=lambda P:T(np.asarray(P)*V(1,1,1)+V(0,0,-.35));E,c=spiral(F,5.2,.34,.135,1.25,shellmat((.66,.62,.52),(.035,.085,.16),5.),1.0,190,sq=1.25);limb('tail',T(np.array([(.10,-.02,-.60),(.08,-.02,-.92),(.0,-.02,-1.2)])),[.22,.11,.03],shellmat((.66,.62,.52),(.035,.085,.16)),18);X=np.array([c+(E-c)*q+V(0,-.02*(1-q),0) for q in(1.06,.9,.5,.02)]);grid('lip',X,mt((.70,.30,.26),(.88,.50,.42),5.,.2,coat=1.),True,1)
    b_=mt((1.,.80,.20),emit=3.5);[slab(turn(d,s,x,z,-.4),[(-.02,-.40),(.17,.05),(.05,.05),(.16,.40),(-.10,.02),(.02,.02)],.06,b_,.008) for d,s,x,z in((20,.62,.70,.52),(34,.46,.84,.06))]
def conch(T,a,b,lp,s=1.):
    F=lambda P:T(np.asarray(P));spiral(lambda P:F(np.asarray(P)+V(0,0,.0)),4.6,.30,.150,1.05,shellmat(a,b,4.),1.0,160,sq=1.2)
    X=[]
    for t in lin(0,1,24):
        w=.50*sin(min(1,t*1.15+.10)*pi*.86)**.75*(1+.06*sin(t*30))+.02;X.append([(.05+w*cos(u)*(1. if cos(u)>0 else .55),-.16-.42*w*sin(u)*(.9),.45-1.50*t) for u in lin(-.15,pi+.15,18)])
    grid('body',F(np.array(X)*V(1,-1,1)+V(0,-.30,0)*0),shellmat(a,b,0),False,1,.05);X=np.array([[(.05+(.40*q)*sin(min(1,t*1.15+.06)*pi*.86)**.8*cos(u)*(1.15 if cos(u)>0 else .50),-.20+.16*(1-q)*1.,.32-1.24*t) for t in lin(.02,.98,20) for u in(0,)][0:20] for q in lin(-1,1,2)]) if 0 else None
    L_=np.array([[(.05+.47*q*sin(min(1,t*1.1+.05)*pi*.88)**.8*(1.06 if q>0 else .52),-.235-.05*abs(q)**2*1.+.16*(1-abs(q)**1.5),.36-1.34*t) for q in lin(-1,1,15)] for t in lin(0,1,22)]);grid('lip',F(L_),mt(tuple(x*.75 for x in lp),lp,3.,.15,coat=1.),False,1,.03);tube('rim',F(np.concatenate([L_[:,0],L_[::-1,-1],L_[:1,0]])),.040,shellmat(a,b,0))
@icon
def gong():
    conch(turn(58,1.,-.04,.02),(.68,.52,.34),(.36,.11,.045),(.86,.36,.30));T=turn(58,1.,-.04,.02);rodd(T,(0,0,1.02),(0,0,1.28),.07,brass(),.10);w=mt((1.,.84,.35),emit=2.);[tube('w',np.array([(-.62-q*cos(a),-.3,-.46-q*sin(a)*.9) for a in lin(-.35,.95,14)]),.020,w) for q in(.30,.44,.58)]
@icon
def eye_():
    F=turn(28,1.1);X=[];C=[];n=90;th=np.linspace(0,2*pi,40,endpoint=False);b=NT('bnd');c=b.n('Attribute');c.attribute_name='col';b.set(Base_Color=c.outputs['Color'],Roughness=.18,Coat_Weight=1.,Coat_Roughness=.05,Emission_Color=c.outputs['Color'],Emission_Strength=.12);pal=[V(.82,.79,.72),V(.20,.05,.42),V(.82,.79,.72),V(.02,.42,.42),V(.82,.79,.72),V(.72,.20,.40)]
    for i,t in enumerate(lin(0,1,n)):
        for u in th:r=.38*math.sin(min(1,t*1.18)*pi*.93+.06)**.72*(1+.055*abs(sin(t*22+u*.5))-.03);X.append((r*sin(u),-r*cos(u),.92-1.84*t));C.append(pal[int(t*9+.25*sin(u*2))%6])
    o=grid('au',F(np.array(X).reshape(n,40,3)),b.m,True,0);q=o.data.attributes.new('col','FLOAT_COLOR','POINT');q.data.foreach_set('color',np.column_stack([np.array(C),np.ones(len(C))]).astype('f4').ravel());m=mt((1.,.86,.45),emit=3.5);spark((-.62,-.4,.56),.20,m);spark((.66,-.4,-.56),.15,m);spark((.60,-.4,.10),.08,m)
@icon
def bell():
    b_=bone();clay('tooth',[(ell((0,0,.20),(.50,.24,.24)),(.80,.73,.58),.05),(cap((0,0,.14),(0,-.02,-.94),.36,.02),(.80,.73,.58),.10)],beast.skinmat('bn',.38,(14,.02),coat=.4),lambda v,n,c:c*(1-.30*np.clip(np.sin(v[:,2]*26+np.sin(v[:,0]*7)),0,1))[:,None]*np.where(v[:,2]>.10,.72,1.)[:,None])
    for s in(-1,1):limb('hn',smooth([(s*.34,0,.30),(s*.72,0,.40),(s*.70,-.05,.74),(s*.42,-.05,.94)],22),lin(.125,.022,22),mt((.045,.018,.010),(.19,.085,.045),5.,.35,coat=.5,bump=.04),16)
    ball((0,-.26,.22),.075,mt((.03,.55,.50),rough=.05,coat=1.,emit=.7));ring(T0,(0,-.25,.22),.085,.018,brass());[ring(T0,(s*.20,-.24,.20),.045,.012,dull()) for s in(-1,1)];limb('bd',np.array([(.44*sin(a),-.27*cos(a),.33) for a in lin(-1.5,1.5,20)]),np.full(20,.035),hide(),12)
@icon
def clive():
    W=(.80,.75,.62);D=(.035,.028,.024);clay('sk',[(ell((-.18,0,.16),(.52,.40,.46)),W,.05),(ell((-.05,-.02,-.16),(.40,.28,.22)),W,.14),(cap((-.20,0,-.36),(.22,-.02,-.42),.11,.08),W,.08)],beast.skinmat('bn',.5,(20,.012),coat=.2),lambda v,n,c:c*(1-.18*np.clip(np.sin(v[:,0]*11+np.cos(v[:,2]*9)*2),0,1))[:,None],cut=[(ell((-.06,-.42,.12),(.20,.26,.20)),D,.04),(ell((.20,-.24,.28),(.045,.12,.035)),D,.02),(ell((-.44,-.34,-.06),(.07,.14,.10)),D,.03)]);k=mt((.020,.022,.030),(.085,.090,.11),6.,.28,coat=.7)
    P=smooth([(.18,-.02,.18),(.56,-.02,.18),(.78,-.02,-.10),(.70,-.02,-.50)],24);limb('bk',P,np.interp(lin(0,1,24),[0,.2,.55,.85,1],[.24,.27,.19,.08,.01]),k,24,.7);P=smooth([(.12,0,-.30),(.42,0,-.34),(.54,0,-.20)],14);limb('lb',P,np.interp(lin(0,1,14),[0,.3,1],[.10,.13,.02]),k,18,.7);ball((-.06,-.25,.12),.055,mt((.35,1.,.55),emit=6.));ring(T0,(-.06,-.335,.12),.205,.014,mt((.55,.48,.35)))
    for d,L,c in((-.95,.62,(.62,.05,.035)),(-.65,.70,(.05,.34,.12)),(-.35,.58,(.62,.05,.035))):leaf(T0,(-.42,.05,.46),(d,0,1.0+d*.5),L*.72,.085,mt(tuple(x*.45 for x in c),c,9.,.7,st=(1,1,6.)),.1)
@icon
def pudding():
    m=mt((.42,.012,.014),(.76,.055,.050),6.,.25,coat=.8,bump=.04);r=np.random.default_rng(12)
    def br(p,d,L,R,lv):
        q=lin(0,1,8);P=np.array([p+d*L*a+V(.03*sin(a*5+p[2]*9),-.02,0) for a in q]);limb('c',P,R*(1-.25*q),m,14);ball(P[-1],R*.84,m)
        if lv<3:
            for s in(-1,1):a=s*r.uniform(.35,.68);br(P[-1-int(r.integers(0,3))],V(d[0]*cos(a)+d[2]*sin(a),r.uniform(-.2,.15),-d[0]*sin(a)+d[2]*cos(a)),L*.78,R*.76,lv+1)
    br(V(0,0,-.66),V(0,0,1.),.44,.115,0);rocky(8,(0,0,-.78),.34,(1.6,1.,.55),mt((.10,.11,.13),(.30,.31,.33),4.,.9,bump=.05));w=mt((.66,.01,.02),rough=.05,coat=1.,emit=.3);limb('dp',np.array([(.52,-.3,-.16),(.52,-.3,-.34)]),[.004,.075],w,16);ball((.52,-.3,-.36),.080,w)
@icon
def pipe():
    m=NT('amb');n=m.noise(2.5,6,.6);m.set(Base_Color=m.mix(m.ramp(n,.3,.7),(.95,.36,.03),(1.,.64,.14)),Roughness=.03,Transmission_Weight=.92,IOR=1.25,Coat_Weight=1.);ball((0,0,-.05),.78,m.m,(.96,.8,1.05),64);f=mt((1.,.50,.06),(1.,.82,.32),3.,.5,emit=4.);limb('fl',smooth([(0,-.1,-.50),(-.12,-.1,-.22),(.10,-.1,.06),(-.05,-.1,.38)],22),.19*np.sin(lin(.45,pi,22))**.85+.002,f,18);limb('f2',smooth([(.14,-.15,-.46),(.20,-.15,-.24),(.10,-.15,-.04)],12),.09*np.sin(lin(.5,pi,12))+.002,f,12);l=bpy.data.lights.new('p','POINT');l.energy=16;l.color=(1,.5,.12);l.shadow_soft_size=.2;link(bpy.data.objects.new('p',l)).location=(0,-.45,-.1)
    [limb('sp',np.array([(x,-.2,z),(x+dx,-.2,z+.14)]),[.030,.006],f,10) for x,z,dx in((-.42,.78,-.04),(-.06,.86,0),(.34,.80,.04),(.66,.56,.08),(-.68,.52,-.08))]
@icon
def candle():
    b_=bone();P=smooth([(-.56,0,-.70),(-.60,0,-.10),(-.40,0,.52),(.02,0,.72),(.36,0,.44),(.38,0,.22)],44);q=lin(0,1,44);limb('rib',P,(.085-.030*q)*(1+.14*np.abs(np.sin(q*24))),b_,16);limb('ft',np.stack([lin(-.86,-.14,12),0*lin(0,1,12),-.80+.03*np.abs(lin(-1,1,12))],1),[.06,.09,.085,.08,.09,.10,.10,.09,.08,.085,.09,.06],b_,16);ball((-.56,0,-.76),.12,b_);ball((.38,-.02,.0),.18,mt((1.,.66,.18),emit=5.));[ring(turn(0),(.38,-.02,.0),.215,.016,brass(),a) for a in('y','x')];tube('hk',np.array([(.38,0,.24),(.38,0,.18)]),.02,brass());t=mt((.02,.34,.42),(.10,.66,.72),6.,.2,coat=.7,emit=.5)
    for i in range(5):x=.38+(i-2)*.085;tube('tl',smooth([(x,-.05,-.18),(x+.05,-.05,-.36),(x-.05,-.05,-.52),(x+.02*(i-2),-.05,-.72+.05*abs(i-2))],18),.017,t)
    [rodd(T0,(.38+.30*cos(a),-.05,.30*sin(a)),(.38+.42*cos(a),-.05,.42*sin(a)),.014,mt((1.,.80,.35),emit=4.)) for a in lin(-.9,1.1,5)];l=bpy.data.lights.new('p','POINT');l.energy=10;l.color=(1,.62,.2);link(bpy.data.objects.new('p',l)).location=(.38,-.5,0)
@icon
def dice():
    b_=bone();pu=mt((.16,.03,.32),(.42,.12,.66),4.,.4,emit=.5)
    for x,z,d,y in((-.40,.42,62,.0),(.44,.10,-40,-.05),(-.16,-.46,8,-.15)):
        T=turn(d,1.,x,z,y);limb('bn',T(np.array([(0,0,a) for a in lin(-.26,.26,9)])),.115+.05*np.abs(lin(-1,1,9))**2,b_,20);[ball(T(V(s*.115,0,t*.36)),.155,b_) for s in(-1,1) for t in(-1,1)];[slab(T,P,.05,pu,.006,-.120) for P in([(-.06,0),(0,-.09),(.06,0),(0,.09)],)]
@icon
def cup():
    a=np.linspace(0,2*pi,112,endpoint=False);f=lambda R:np.array([[(r*(1+w*.045*cos(t*16))*cos(t),.5*r*(1+w*.045*cos(t*16))*sin(t)-.0,z+r*.60*sin(t)*1.) for t in a] for r,z,w in R]);s=mt((.70,.66,.58),(.88,.85,.78),5.,.25,coat=.8);grid('o',f([(.001,-.40,0),(.40,-.40,0),(.72,-.14,1),(.90,.06,1),(.92,.08,1),(.88,.08,1),(.76,-.02,1)]),s,True,1);m=NT('w');n=m.noise(3,6,.6);m.set(Base_Color=m.mix(m.ramp(n,.4,.7),(.006,.030,.10),(.02,.13,.28)),Roughness=.04,Coat_Weight=1.,Normal=m.bump(n,.03,.6));grid('w',f([(.78,-.02,1),(.001,-.02,0)]),m.m,True,1);g=mt((1.,.76,.30),emit=3.);[tube('r',np.array([(q*cos(t),.5*q*sin(t)-.02,-.0+q*.60*sin(t)) for t in lin(0,2*pi,40)]),.012,mt((.35,.62,.80),rough=.1,coat=1.)) for q in(.22,.44)];[ball((x,.5*z/.6-.03,z+.0),r,g,(1,.5,1)) for x,z,r in((-.34,.10,.035),(.30,.14,.045),(.06,-.16,.055),(-.14,-.26,.030),(.42,-.10,.030),(-.02,.06,.07))]
@icon
def timer():
    F=lambda P:(lambda Q:np.stack([Q[...,0],-Q[...,2],Q[...,1]],-1))(np.asarray(P));m=NT('am');v=m.attr('a');n=m.noise(6,8,.65);w=m.math('SINE',m.math('MULTIPLY',v,15.));m.set(Base_Color=m.mix(m.ramp(w,.1,.9),(.17,.090,.045),m.mix(m.ramp(n,.3,.7),(.50,.36,.22),(.72,.58,.40))),Roughness=.35,Coat_Weight=.5,Normal=m.bump(m.math('ADD',w,n),.05,.9))
    T=lambda P:F(P)+V(-.10,0,0);E,c=spiral(T,4.,.58,.145,0,m.m,.52,170);X=np.array([c+(E-c)*q for q in(1.,.86,.5,.02)]);grid('e',X,mt((.86,.58,.24),(1.,.80,.46),3.,.15,coat=1.,emit=.5),True,1);ball((-.10,-.10,0),.055,mt((1.,.72,.25),emit=2.5))
@icon
def map():
    p=mt((.50,.38,.20),(.80,.69,.46),3.5,.9,bump=.02);X=np.array([[(x,-.08*sin(x*2.2)+.02,z+.03*sin(x*5+z*3)) for x in lin(-.76,.76,26)] for z in lin(-.56,.56,12)]);T=turn(-6);grid('pp',T(X),p,False,1,.02);[limb('rl',T(np.array([(s*.80,-.05,z) for z in lin(-.64,.64,12)])),.115+.006*np.sin(lin(0,9,12)),p,24) for s in(-1,1)];[tube('sp',T(np.array([(s*.80+q*.10*cos(q*17),-.05-q*.10*sin(q*17),t*.645) for q in lin(.1,1,40)])),.010,mt((.35,.24,.12))) for s in(-1,1) for t in(1,)]
    y=-.12;g=mt((.10,.22,.07),(.24,.40,.12),6.,.9);slab(T,[(.34*cos(a)*(1+.16*sin(a*3+1)+.07*sin(a*7)),.05+.28*sin(a)*(1+.10*sin(a*4))) for a in lin(0,2*pi,49)[:-1]],.03,g,.006,y);slab(T,[(.15*cos(a)+.03,.10+.10*sin(a)) for a in lin(0,2*pi,20)[:-1]],.03,mt((.56,.40,.12),(.75,.58,.24),8.),.005,y-.02);r=mt((.66,.03,.02));[tube('x',T(np.array([(.16-.06*s,y-.06,-.06),(.16+.06*s,y-.06,-.18)])),.018,r) for s in(-1,1)];[rodd(T,(x,y-.04+.06*abs(x),z),(x+.05,y-.04+.06*abs(x),z+.035),.011,r) for x,z in((-.54,-.34),(-.42,-.27),(-.30,-.22),(-.18,-.16),(-.06,-.14),(.05,-.13))]
@icon
def book():
    L=hide((.13,.035,.014),(.36,.115,.045));T=lambda P:turn(6)(np.stack([P[...,0]+P[...,1]*-.16,P[...,1],P[...,2]+P[...,1]*.20],-1));bx=lambda c,h,m,b=.02:(lambda o:setattr(o.modifiers.new('b','BEVEL'),'width',b))(mesh('bk',T(K.CUBE*np.array(h)+np.array(c)),K.CF,m,False));bx((0,.16,0),(.66,.035,.84),L);bx((.02,0,0),(.62,.14,.80),mt((.55,.45,.28),(.84,.76,.58),40.,.9,st=(1,9,.05)));bx((0,-.16,0),(.66,.035,.84),L);limb('spn',T(np.array([(-.66,0,z) for z in lin(-.84,.84,12)])),np.full(12,.18),L,24,.55);b_=brass()
    for s in(-1,1):
        for t in(-1,1):slab(T,[(s*.66,t*.84),(s*.40,t*.84),(s*.42,t*.68),(s*.52,t*.58),(s*.66,t*.56)][::s*t],.04,b_,.012,-.205);ball(T(V(s*.58,-.235,t*.76)),.030,b_)
    a=lin(0,2*pi,49)[:-1];slab(T,[(.24*cos(t),.32*sin(t)) for t in a],.04,b_,.015,-.205);slab(T,[(.17*cos(t),.24*sin(t)) for t in a],.05,mt((.02,.22,.26),(.05,.46,.46),4.,.1,coat=1.,emit=.3),.02,-.225);[limb('bd',T(np.array([(-.66+.0,-.0,z-.03),(-.66,0,z+.03)])),[.20,.20],b_,24,.6) for z in(-.5,0,.5)];limb('rb',T(smooth([(.30,-.02,-.78),(.32,-.1,-.95),(.26,-.1,-1.08)],8)),np.full(8,.045),cloth_((.28,.02,.02),(.58,.06,.045)),10,.3)
@icon
def boat():
    w=wood_((.10,.045,.018),(.36,.18,.08),pi/2,4.);X=np.array([[(-.84+1.68*u+(.10*v*v if u>.5 else -.04*v*v),-.34*sin(u*pi)**.55*(.55+.45*v**.6),-.74+.46*v+.16*(2*u-1)**2*v) for v in lin(0,1,9)] for u in lin(0,1,34)]);grid('h',X,w,False,1,.05);grid('h2',X*V(1,-1,1),w,False,1,.05);[tube('st',X[:,k]+V(0,-.03,0),.018,mt((.05,.02,.01))) for k in(3,5)];tube('gn',X[:,-1]+V(0,-.02,.01),.040,mt((.36,.045,.03),(.60,.10,.06),6.,.5));rodd(T0,(-.02,0,-.5),(-.02,0,.96),.040,wood_(rot=0));r=NT('sl');P=r.obj();s=r.n('SeparateXYZ');r.l(P,s.inputs[0]);q=r.math('SINE',r.math('MULTIPLY',s.outputs[2],17.));r.set(Base_Color=r.mix(r.ramp(q,.45,.55),(.80,.76,.66),(.58,.055,.040)),Roughness=.9);f=lambda A,B,C,b:np.array([[V(*A)*(1-u)+(V(*B)*(1-v)+V(*C)*v)*u+V(0,-b*sin(u*pi*.9+.2)*sin(v*pi)**.7*u,0) for v in lin(0,1,12)] for u in lin(0.02,1,14)]);grid('s1',f((-.06,-.02,.92),(-.06,-.02,-.16),(-.70,-.02,-.16),.26),r.m,False,1,.012);grid('s2',f((.03,-.02,.86),(.03,-.02,-.14),(.74,-.02,-.20),.26),cloth_((.55,.50,.40),(.82,.77,.65)),False,1,.012);s_=mt((.02,.16,.22),(.10,.42,.48),5.,.1,coat=1.,bump=.06);X=np.array([[(x,-.44+.1*v,-.84+.06*sin(x*11+v)+.16*v) for v in lin(0,1,5)] for x in lin(-.96,.96,50)]);grid('sea',X,s_,False,1,.10);tube('fm',X[:,-1]+V(0,-.03,.03),.024,mt((.85,.92,.92),rough=.8))
@icon
def specs():
    g=g_();ring(T0,(.16,0,.20),.56,.070,g,n=72);ring(T0,(.16,-.07,.20),.50,.018,metal_((.55,.30,.06),.35),n=72);m=NT('gl');m.set(Base_Color=(.72,.90,.94),Roughness=.03,Transmission_Weight=.75,IOR=1.1,Coat_Weight=1.);ball((.16,0,.20),.52,m.m,(1,.10,1),48);r=mt((.60,.03,.03),rough=.3,emit=.5);t=lin(-1,1,24);[tube('e',np.array([(.16+.30*a,-.10,.20+s*.15*(1-a*a)) for a in t]),.026,r) for s in(-1,1)];ball((.16,-.10,.20),.085,r,(1,.4,1));ball((.16,-.14,.20),.035,Kflat((.01,.005,.005)),(1,.4,1));b_=bone();T=turn(45,1.,-.24,-.20);limb('h',T(np.array([(0,0,a) for a in lin(-.70,.0,12)])),.075+.035*np.abs(lin(-1,.6,12))**2,b_,18);[ball(T(V(s*.10,0,-.78)),.125,b_) for s in(-1,1)];turned(T,[(.07,-.10),(.12,-.06),(.12,.02),(.08,.06)],g)
@icon
def maureen():
    m=mt((.030,.008,.014),(.16,.050,.060),6.,.14,coat=1.,bump=.06);a=np.linspace(0,2*pi,90,endpoint=False);X=np.array([[(r*cos(t)*(1+.03*sin(t*6+r*4)),y-.0+.02*sin(t*18)*(r>.5),r*sin(t)*(1+.03*sin(t*5))) for t in a] for r,y in((.93,.20),(.97,.0),(.88,-.22),(.72,-.30),(.60,-.22),(.52,-.05),(.42,.10),(.20,.30),(.001,.34))]);grid('mo',X,m,True,1);tt=mt((.66,.58,.40),(.88,.82,.66),7.,.25,coat=.5)
    for R,n,L,w,y in((.60,20,.32,.058,-.20),(.44,14,.24,.048,-.02)):
        for i in range(n):t=i*2*pi/n+(n<15)*.2;e=V(cos(t),0,sin(t));limb('t',np.array([e*R+V(0,y,0),e*(R-L*.5)+V(0,y-.10,0),e*(R-L)+V(0,y-.03,0)]),[w,w*.75,.004],tt,10)
    [tube('ri',np.array([(r*cos(t),y,r*sin(t)) for t in a]),.020,mt((.09,.020,.028),rough=.15,coat=1.),True) for r,y in((.80,-.285),(.90,-.18))];ball((0,.15,0),.13,mt((.70,.015,.02),rough=.06,coat=1.,emit=.8))
@icon
def gravy():
    from scipy.ndimage import gaussian_filter as G
    A=np.linspace(0,2*pi,72,endpoint=False);hx=lambda a:.054*16*sin(a)**3;hz=lambda a:.056*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a));X=[]
    for s in(-1,1):
        for q in (lin(.01,1,20) if s<0 else lin(1,.01,20)[1:]):X.append([(hx(a)*q*(1+.02*sin(a*22)*(q>.8)),s*.40*math.sqrt(max(0,1-q*q))*(1+.05*sin(hz(a)*q*26)),hz(a)*q+.06) for a in A])
    m=mt((.56,.49,.36),(.86,.80,.66),5.,.42,coat=.4,bump=.03);grid('h',np.array(X),m,True,1);r=mt((.52,.012,.018),(.85,.04,.05),6.,.2,coat=.8,emit=.5);tr=lambda P:tube('v',np.array([(x,-.415*math.sqrt(max(.02,1-((x/.86)**2+((z-.06)/.90)**2)))-.015,z) for x,_,z in smooth(P,22)]),.020,r)
    tr([(0,0,.42),(.02,0,0),(0,0,-.55)])
    for s in(-1,1):tr([(0,0,.26),(s*.20,0,.36),(s*.46,0,.42)]);tr([(0,0,.0),(s*.22,0,.06),(s*.52,0,.02)]);tr([(0,0,-.24),(s*.14,0,-.22),(s*.30,0,-.30)])
    [tube('b',np.array([(s*(.90+d),-.2,z) for z in(-.16+d,.24-d)]),.030,r) for s in(-1,1) for d in(0,.11)]
@icon
def match():
    import mathutils;R=mathutils.Euler((.5,.35,.6)).to_matrix();m=NT('bx');m.set(Base_Color=(.84,.95,.96),Roughness=.02,Transmission_Weight=.90,IOR=1.18,Coat_Weight=1.);h=.52;v=[np.array(R@Vector(tuple(p*h))) for p in K.CUBE];o=mesh('box',v,K.CF,m.m,False);b=o.modifiers.new('b','BEVEL');b.width=.03;b.segments=3;E=[(i,j) for i in range(8) for j in range(i+1,8) if abs(np.linalg.norm(v[i]-v[j])-2*h)<.01];w=mt((.90,.95,.93),rough=.1,coat=1.,emit=.5);[tube('e',np.array([v[i],v[j]]),.024,w) for i,j in E];g=mt((1.,.62,.10),(1.,.86,.36),3.,.5,emit=5.);ball((0,0,0),.20,g);[limb('p',np.array([(.16*cos(a),-.02,.16*sin(a)),(.34*cos(a),-.02,.34*sin(a))]),[.07,.004],g,10) for a in lin(0,2*pi,9)[:-1]];l=bpy.data.lights.new('p','POINT');l.energy=18;l.color=(1,.66,.2);link(bpy.data.objects.new('p',l)).location=(0,-.02,.30)
    [limb('r',np.array([(.80*cos(a),-.1,.80*sin(a)),(.95*cos(a),-.1,.95*sin(a))]),[.028,.006],mt((1.,.82,.40),emit=4.),10) for a in lin(.2,2*pi+.2,9)[:-1]]
@icon
def oyster():
    a=np.linspace(0,2*pi,90,endpoint=False);rr=lambda t:(1+.07*sin(t*3+1)+.035*sin(t*8)+.02*sin(t*17));o=mt((.16,.16,.15),(.48,.46,.41),7.,.75,bump=.08);X=np.array([[(r*rr(t)*cos(t)*.86,y+.02*sin(t*9+r*8),r*rr(t)*sin(t)) for t in a] for r,y in((.001,.30),(.6,.26),(.90,.10),(.94,-.04),(.88,-.07),(.80,-.04))]);grid('o',X,o,True,1);p=mt((.55,.58,.62),(.88,.84,.82),2.5,.12,coat=1.);grid('p',np.array([[(r*rr(t)*cos(t)*.86,y,r*rr(t)*sin(t)) for t in a] for r,y in((.81,-.045),(.70,.02),(.62,.05))]),p,True,1);m=NT('rm');P=m.obj();s=m.n('SeparateXYZ');m.l(P,s.inputs[0]);z=s.outputs[2];c=m.mix(m.ramp(z,-.16,-.12),(.022,.050,.10),(.015,.13,.26));m.set(Base_Color=c,Roughness=.03,Coat_Weight=1.,Emission_Color=c,Emission_Strength=.5);grid('m',np.array([[(r*rr(t)*cos(t)*.86,.04,r*rr(t)*sin(t)) for t in a] for r in(.64,.001)]),m.m,True);g=mt((1.,.80,.40),emit=2.5);ball((.22,-.02,.28),.10,g,(1,.3,1));d=mt((.004,.012,.03));slab(T0,[(-.34,-.14),(-.10,-.14),(-.10,.30),(-.16,.36),(-.28,.36),(-.34,.30)],.03,d,.01,.0);ball((-.14,-.03,.08),.018,g);[slab(T0,[(.0+.08*i,-.50+.085*i),(.26+.08*i,-.50+.085*i),(.26+.08*i,-.455+.085*i),(.0+.08*i,-.455+.085*i)],.03,mt((.55,.60,.62)),.004,.0) for i in range(4)];ball((.46,-.18,-.60),.15,mt((.80,.76,.72),(.95,.90,.88),3.,.08,coat=1.))
@icon
def wish():
    b_=bone()
    for s in(-1,1):q=lin(0,1,28);P=smooth([(0,0,.56),(s*.14,0,.34),(s*.38,-.02,-.20),(s*.46,0,-.62),(s*.40,0,-.90)],28);limb('w',P,np.interp(q,[0,.15,.6,.9,1],[.10,.085,.070,.085,.10])*(1+.05*np.sin(q*19)),b_,18);ball(P[-1],.105,b_)
    limb('t',np.array([(0,0,.50),(0,0,.66),(0,0,.84)]),[.115,.085,.075],b_,18);ball((0,0,.84),.082,b_);r=cloth_((.28,.015,.018),(.64,.05,.045));[ring(T0,(0,0,z),.118,.026,r,'z') for z in(.48,.53)];[limb('r',smooth([(.02,-.12,.50),(.12+.08*k,-.16,.24),(.03+.10*k,-.16,.02),(.14+.06*k,-.16,-.26)],16),np.full(16,.036),r,10,.3) for k in(0,1)];m=mt((1.,.84,.40),emit=4.);[rodd(T0,(.17*sin(a),-.05,.86+.17*cos(a)),(.28*sin(a),-.05,.86+.28*cos(a)),.014,m) for a in(-.9,-.3,.3,.9)]
