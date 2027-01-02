# things to carry, in the icon studio: weapons, bottles, fish and relics, each drawn by hand, in a few sets of colours
import sys,os,time;_a=sys.argv;sys.argv=['x','x'];_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gicons.py')).read();exec(compile(_s[:_s.index("look=A[0]=='look'")],'gicons','exec'));sys.argv=_a
from gloss import orb,cap,ell,clay,shiny;from gbeasts import limb as rl
import icons3d_c as I_C
toy=lambda a,b,sc=5.,r=.18,e=0.:mt(a,b,sc,r,coat=1.,emit=e)
GD=lambda:toy((.88,.47,.035),(1.,.74,.12),4.,.15);nz=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def R2(deg):c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg));return lambda P:(lambda P:np.stack([P[...,0]*c+P[...,2]*s,P[...,1],-P[...,0]*s+P[...,2]*c],-1))(np.asarray(P,float))
def flatsh(T,o,th,m,y=0.,bev=.05):
    """an outline in x,z made into a fat flat thing"""
    n=len(o);c=np.mean(o,0);X=[];sh=lambda k:[(c[0]+(x-c[0])*k,c[1]+(z-c[1])*k) for x,z in o];v=[T((x,y-th,z)) for x,z in sh(1-bev)]+[T((x,y-th*.4,z)) for x,z in sh(1.)]+[T((x,y+th*.4,z)) for x,z in sh(1.)]+[T((x,y+th,z)) for x,z in sh(1-bev)];f=[list(range(n)),list(range(3*n,4*n))[::-1]]+[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(3) for i in range(n)];o_=mesh('fs',v,f,m,True);b=o_.modifiers.new('b','BEVEL');b.width=.022;b.segments=3;b.limit_method='ANGLE';b.angle_limit=.5;o_.modifiers.new('w','WEIGHTED_NORMAL');return o_
def grip(T,z0,z1,r,c,n=6):m=toy(*c,7.,.3);rl('gr',T([(0,0,z0),(0,0,z1)]),[r,r],m,18);[tube('gw',T([(r*1.03*cos(a),r*1.03*sin(a),z0+(z1-z0)*(i+.5+a/12.6)/n) for a in lin(0,2*pi,17)]),r*.16,toy(tuple(x*.45 for x in c[0]),tuple(x*.55 for x in c[1]))) for i in range(n)]
def shaft(T,z0,z1,r=.055,c=((.34,.145,.050),(.78,.42,.17))):rl('sh',T([(0,0,z0+(z1-z0)*t) for t in lin(0,1,10)]),[r]*10,GP.wd(*c,(6,6,.8)),18)
def jew(T,p,r,c):orb(tuple(T(p)),r,toy(tuple(x*.6 for x in c),c,2.,.05,.25),(1,.8,1),20)
# ---- weapons. c: blade, grip, jewel
ME=(((.50,.60,.74),(.88,.94,1.)),((.74,.20,.04),(.98,.44,.16)),((.16,.52,.66),(.56,.90,.96)),((.30,.30,.42),(.60,.62,.76)))
GR_=(((.46,.05,.05),(.80,.14,.10)),((.04,.20,.46),(.12,.42,.78)),((.05,.30,.20),(.14,.56,.36)),((.26,.10,.36),(.50,.24,.62)))
JW=((.10,.60,1.),(1.,.20,.20),(1.,.75,.10),(.20,.90,.45))
def broadsword(c):T=R2(40);m=toy(*ME[c],4.,.10);flatsh(T,[(-.135,-.28),(.135,-.28),(.155,.10),(.145,.62),(0,.98),(-.145,.62),(-.155,.10)],.055,m);flatsh(T,[(-.035,-.26),(.035,-.26),(.030,.60),(0,.72),(-.030,.60)],.070,toy(tuple(x*.62 for x in ME[c][0]),tuple(x*.74 for x in ME[c][1]),4.,.14));g=GD();rl('gd',T([(-.34,0,-.25),(-.20,0,-.315),(0,0,-.32),(.20,0,-.315),(.34,0,-.25)]),[.075,.060,.072,.060,.075],g,16);grip(T,-.74,-.36,.066,GR_[c]);orb(tuple(T((0,0,-.84))),.115,g);jew(T,(0,-.085,-.84),.055,JW[c]);jew(T,(0,-.085,-.315),.052,JW[c])
def sabre(c):
    T=R2(36);u=lin(0,1,16);f=lambda t,w:(.30*t**2-.10+w,-.26+1.22*t);o=[f(t,-.095*(1-max(0,(t-.72)/.28)**1.6)) for t in u]+[f(t,.095*(1+.35*sin(t*3))*(1-max(0,(t-.72)/.28)**1.4)) for t in u[::-1]][1:];flatsh(T,o,.050,toy(*ME[c],4.,.10));g=GD();rl('gd',T([(-.24,0,-.28),(0,0,-.31),(.16,0,-.30)]),[.055,.060,.055],g,14);rl('gk',T(smooth([(-.24,0,-.28),(-.33,0,-.50),(-.22,0,-.74),(-.02,0,-.80)],14)),[.045]*14,g,14);grip(T,-.74,-.34,.064,GR_[c]);orb(tuple(T((0,0,-.82))),.085,g)
def battleaxe(c):
    T=R2(38);shaft(T,-.98,.80);m=toy(*ME[c],4.,.10);u=lin(-1,1,13)
    for s in(-1,1):flatsh(T,[(s*.05,.22),(s*.05,.62)][::s]+([] if s<0 else [])+[(s*(.36+.10*(1-x*x)),.42+.36*x) for x in (u[::-1] if s>0 else u)][::1] if s>0 else [(s*(.36+.10*(1-x*x)),.42+.36*x) for x in u]+[(-.05,.62),(-.05,.22)],.065,m,bev=.06)
    g=GD();[rl('bd',T([(0,0,z),(0,0,z+.05)]),[.082]*2,g,18) for z in(.14,.64,-.92)];rl('sp',T([(0,0,.80),(0,0,1.0)]),[.050,.006],g,14);grip(T,-.80,-.42,.064,GR_[c]);jew(T,(0,-.09,.42),.065,JW[c])
def warhammer(c):
    T=R2(36);shaft(T,-.98,.70,.058);m=toy(*ME[c],4.,.12);rl('hh',T([(-.20,0,.50),(.20,0,.50)]),[.215,.215],m,8);g=GD();[rl('hr',T([(s*.30,0,.50),(s*.37,0,.50)]),[.265,.265],m,8) for s in(-1,1)];[rl('hg',T([(s*.19,0,.50),(s*.23,0,.50)]),[.240,.240],g,8) for s in(-1,1)];orb(tuple(T((0,0,.78))),.075,g);grip(T,-.82,-.40,.068,GR_[c]);orb(tuple(T((0,0,-.95))),.085,g);jew(T,(0,-.215,.50),.085,JW[c])
def spear(c):
    T=R2(42);shaft(T,-1.05,.50,.050);m=toy(*ME[c],4.,.10);flatsh(T,[(-.05,.46),(.05,.46),(.175,.68),(.10,.92),(0,1.16),(-.10,.92),(-.175,.68)],.060,m);flatsh(T,[(-.022,.52),(.022,.52),(.02,.94),(0,1.0),(-.02,.94)],.072,toy(tuple(x*.62 for x in ME[c][0]),tuple(x*.74 for x in ME[c][1]),4.,.14));g=GD();[rl('bd',T([(0,0,z),(0,0,z+.04)]),[.078]*2,g,16) for z in(.40,-.98)];r_=toy(*GR_[c],9.,.35);[rl('rb',T(smooth([(s*.03,-.05,.38),(s*.17,-.08,.28),(s*.13,-.08,.06),(s*.22,-.06,-.10)],12)),np.interp(lin(0,1,12),[0,.3,.9,1],[.02,.045,.04,.01]),r_,12,.4) for s in(-1,1)];rl('rk',T([(0,0,.32),(0,0,.40)]),[.075]*2,r_,14)
def trident(c):
    T=R2(40);shaft(T,-1.05,.42,.052,((.05,.20,.30),(.12,.42,.52)));m=GD() if c%2==0 else toy(*ME[c],4.,.10);rl('tb',T(smooth([(-.30,0,.66),(-.25,0,.47),(0,0,.43),(.25,0,.47),(.30,0,.66)],18)),[.058]*18,m,14)
    for x in(-.30,0,.30):b=.66 if x else .44;rl('tp',T([(x,0,b-.04),(x,0,.90 if x else 1.0)]),[.055,.045],m,14);flatsh(T,[(x-.045,(.86 if x else .96)),(x-.115,(.84 if x else .94)),(x,(1.08 if x else 1.20)),(x+.115,(.84 if x else .94)),(x+.045,(.86 if x else .96))][::-1],.045,m)
    rl('tk',T([(0,0,.34),(0,0,.42)]),[.090]*2,m,16);jew(T,(0,-.10,.44),.075,JW[c]);orb(tuple(T((0,0,-1.05))),.075,m);grip(T,-.45,-.10,.062,GR_[c])
def dagger(c):
    T=R2(38);flatsh(T,[(-.15,-.02),(.15,-.02),(.17,.28),(.08,.66),(0,.92),(-.08,.66),(-.17,.28)],.060,toy(*ME[c],4.,.10));[flatsh(T,[(s*.045-.02,.02),(s*.045+.02,.02),(s*.03+.015,.55),(s*.03-.015,.55)],.070,toy(tuple(x*.62 for x in ME[c][0]),tuple(x*.74 for x in ME[c][1]),4.,.14)) for s in(-1,1)];g=GD();rl('gd',T(smooth([(-.32,0,.10),(-.24,0,-.06),(0,0,-.07),(.24,0,-.06),(.32,0,.10)],16)),np.interp(lin(0,1,16),[0,.5,1],[.045,.075,.045]),g,14);grip(T,-.62,-.13,.078,GR_[c],5);orb(tuple(T((0,0,-.72))),.12,g);jew(T,(0,-.085,-.72),.062,JW[c]);jew(T,(0,-.09,-.07),.06,JW[c])
def longbow(c):
    T=R2(38);w=toy(*(((.34,.145,.050),(.78,.42,.17)),((.05,.20,.30),(.12,.42,.52)),((.40,.06,.05),(.74,.16,.12)),((.10,.24,.10),(.26,.48,.20)))[c],5.,.25);u=lin(-1,1,41);X=.34-.62*u*u+.30*u**6;P=T(np.stack([X-.10,0*u,.98*u],1));rl('bw',P,.085-.050*np.abs(u)**1.4,w,16);g=GD();[orb(tuple(P[i]),.055,g) for i in(0,-1)];tube('st',np.array([P[0],P[-1]]),.014,toy((.94,.90,.80),(1.,.98,.92)));rl('wr',P[16:25],[.098]*9,toy(*GR_[c],9.,.35),16);[rl('bn',P[i:i+2],[.082]*2,g,16) for i in(10,29)];Q=lambda z,x=0.:T((x-.05+z,-.12,0));rl('ar',np.array([Q(-.62),Q(.66)]),[.026]*2,toy((.80,.54,.28),(.98,.80,.52)),10);flatsh(lambda p:T(np.asarray(p,float)*V(1,1,1)+V(.60,-.12,0)),[(0,-.10),(.26,0),(0,.10),(.05,0)],.035,toy(*ME[c],4.,.10));[flatsh(lambda p:T(np.asarray(p,float)+V(-.66,-.12,0)),[(0,0),(.24,0),(.16,s*.10),(-.08,s*.10)][::s],.018,toy(*GR_[c],9.,.35)) for s in(-1,1)]
def mace(c):
    T=R2(38);shaft(T,-.95,.30,.060,((.12,.14,.22),(.28,.32,.44)));m=toy(*ME[c],4.,.10);o=T((0,0,.56));orb(tuple(o),.25,m,(1,1,1),28);r=np.random.default_rng(1)
    for i in range(26):q=(i+.5)/26;a=i*2.4;z=1-2*q;w=math.sqrt(1-z*z);d=V(cos(a)*w,sin(a)*w,z);rl('sp',np.array([o+d*.22,o+d*.40]),[.066,.006],m,10)
    g=GD();[rl('bd',T([(0,0,z),(0,0,z+.05)]),[.095]*2,g,16) for z in(.24,-.90)];grip(T,-.80,-.38,.070,GR_[c]);orb(tuple(T((0,0,-.98))),.085,g)
def staff_(c):
    T=R2(34);w=GP.wd((.28,.12,.045),(.62,.33,.14),(6,6,.8));rl('sf',T(smooth([(0,0,-1.05),(.03,0,-.4),(-.02,0,.1),(.0,0,.42)],26)),lin(.050,.070,26),w,14);e=JW[c];[rl('cl',T(smooth([(0,0,.38),(s*.20,y,.50),(s*.25,y*1.4,.76),(s*.10,y*.6,1.02)],16)),lin(.060,.018,16),w,12) for s,y in((-1,.0),(1,.0),(.35,.20),(-.35,-.20))];orb(tuple(T((0,0,.72))),.175,toy(tuple(x*.7 for x in e),tuple(min(1,x+.25) for x in e),2.,.04,.7),seg=32);g=GD();[rl('bd',T([(0,0,z),(0,0,z+.045)]),[.090]*2,g,16) for z in(.28,-.16)];I_C.spark(tuple(T((-.05,0,.80))+V(0,-.3,0)),.11,mt((1.,1.,.95),emit=3.))
WEAPONS=[broadsword,sabre,battleaxe,warhammer,spear,trident,dagger,longbow,mace,staff_]
# ---- bottles: glass drawn as coloured toy glass, liquid below, air above, a bright window of light on it
LQ=((.96,.14,.18),(.14,.50,.98),(.20,.78,.22),(.66,.24,.92),(1.,.66,.08),(.06,.78,.74))
def lathe(pr,m,y=1.,k=56,nm='lt',T=R2(0)):return grid(nm,np.array([[T((r*cos(a),r*y*sin(a),z)) for a in lin(0,2*pi,k+1)[:-1]] for r,z in pr]),m,True,1)
def bottle(pr,c,level,neck,top,y=1.,T=R2(0),bub=1):
    """pr: half outline from the bottom up, (radius, height)"""
    c=LQ[c];P=np.array(pr,float);zs=lin(P[0,1],P[-1,1],70);rr=np.interp(zs,P[:,1],P[:,0]);lm=toy(tuple(x*.70 for x in c),tuple(min(1,x*1.05+.03) for x in c),2.2,.05,.16);gm=toy((.58,.76,.82),(.84,.95,.97),1.6,.05,.06);k=zs<=level;lo=[(.001,zs[0])]+[(r,z) for r,z in zip(rr[k],zs[k])];hi=[(r,z) for r,z in zip(rr[~k],zs[~k])];lathe(lo+hi[:1],lm,y,T=T);lathe(lo[-1:]+hi,gm,y,T=T);rl_=float(np.interp(level,P[:,1],P[:,0]));tube('sf',T([(rl_*1.012*cos(a),rl_*1.012*y*sin(a),level) for a in lin(0,2*pi,57)[:-1]]),.020,toy(tuple(min(1,x*.5+.5) for x in c),tuple(min(1,x*.4+.6) for x in c)),True)
    tube('lp',T([(neck*1.18*cos(a),neck*1.18*sin(a),top) for a in lin(0,2*pi,41)[:-1]]),.048,gm,True);rl('ck',T([(0,0,top-.02),(0,0,top+.20)]),[neck*.94,neck*1.10],toy((.50,.28,.12),(.84,.60,.34),14.,.5),22);hw=mt((1.,1.,1.),emit=1.1);z0=level-.10
    for z_a,z_b,w in((P[0,1]+.30*(level-P[0,1]),level-.08*(level-P[0,1]),.050),):Z=lin(z_a,z_b,9);a=-pi/2-.62;rl('hl',T([((np.interp(z,P[:,1],P[:,0])*1.005)*cos(a),(np.interp(z,P[:,1],P[:,0])*1.005)*y*sin(a),z) for z in Z]),w*np.sin(lin(.35,pi-.35,9)),hw,12,.35)
    if bub:
        bm=toy(tuple(min(1,x*.5+.5) for x in c),tuple(min(1,x*.4+.6) for x in c));[orb(tuple(T((R*cos(a),R*y*sin(a),z))),s,bm,seg=14) for a,z,s in((-1.1,level-.16,.050),(-.8,level-.34,.034),(-1.35,level-.44,.026)) for R in(float(np.interp(z,P[:,1],P[:,0])),)]
ROUND=lambda r,z,n=12,a0=.35,a1=2.72:[(r*sin(a),z-r*cos(a)) for a in lin(a0,a1,n)]
def p_round(c):bottle(ROUND(.62,-.24)+[(.16,.42),(.16,.64)],c,.0,.16,.66);rl('rp',R2(0)([(.19*cos(a),.19*sin(a),.44) for a in lin(0,2*pi,30)]),[.030]*30,toy((.70,.50,.24),(.94,.76,.46)),10)
def p_cone(c):bottle([(.50,-.86),(.64,-.80),(.66,-.70),(.60,-.56),(.17,.30),(.16,.62)],c,-.18,.16,.64);tube('b',R2(0)([(.645*cos(a),.645*sin(a),-.72) for a in lin(0,2*pi,49)[:-1]]),.030,GD(),True)
def p_tall(c):bottle([(.28,-.90),(.34,-.84),(.34,.20),(.30,.34),(.15,.46),(.15,.68)],c,.06,.15,.70);S=V(0,-.365,-.38);flatsh(R2(0),[(-.20,-.58),(.20,-.58),(.20,-.20),(-.20,-.20)],.018,toy((.90,.82,.62),(1.,.95,.80)),-.345,.02);star_(R2(0),(0,-.375,-.39),.13,toy(tuple(x*.6 for x in LQ[c]),LQ[c]))
def star_(T,p,r,m,n=5):flatsh(lambda q:T(np.asarray(q,float)+V(*p)),[(r*(1 if i%2==0 else .45)*sin(i*pi/n),r*(1 if i%2==0 else .45)*cos(i*pi/n)) for i in range(2*n)][::-1],.018,m,0,.02)
def p_heart(c):
    q=LQ[c];m=toy(tuple(x*.70 for x in q),tuple(min(1,x*1.05+.03) for x in q),2.2,.05,.16);clay([(ell((s*.30,0,.10),(.40,.27,.38)),q,.02) for s in(-1,1)]+[(cap((s*.26,0,.02),(0,0,-.66),.30,.07),q,.10) for s in(-1,1)],shiny('ht',.05,1.,.25,(5,.0005)),lambda v,n,col:np.where((v[:,2]>.20)[:,None],np.array((.80,.93,.96)),col),k=3.0,res=.0062);lathe([(.20,.28),(.16,.40),(.15,.60)],toy((.58,.76,.82),(.84,.95,.97)));tube('lp',np.array([(.18*cos(a),.18*sin(a),.62) for a in lin(0,2*pi,41)[:-1]]),.050,toy((.58,.76,.82),(.84,.95,.97)),True);rl('ck',np.array([(0,0,.60),(0,0,.84)]),[.14,.17],toy((.50,.28,.12),(.84,.60,.34),14.,.5),22);rl('hl',smooth([(-.52,-.22,.08),(-.50,-.26,-.10),(-.38,-.28,-.28)],9),.055*np.sin(lin(.35,pi-.35,9)),mt((1.,1.,1.),emit=1.1),12,.4)
def p_gourd(c):bottle(ROUND(.52,-.38,12,.35,2.55)+[(.27,.10)]+[(.32*sin(a),.30-.32*cos(a)) for a in lin(.95,2.55,8)]+[(.15,.64),(.15,.72)],c,.20,.15,.74);tube('b',R2(0)([(.30*cos(a),.30*sin(a),.085) for a in lin(0,2*pi,41)[:-1]]),.050,GD(),True)
def p_jug(c):bottle([(.40,-.84),(.52,-.74),(.56,-.40),(.50,-.02),(.30,.26),(.17,.38),(.17,.58)],c,-.06,.17,.60);g=toy((.58,.76,.82),(.84,.95,.97));rl('hd',smooth([(.17,0,.50),(.46,0,.56),(.62,0,.30),(.50,0,.04)],20),[.060]*20,g,14);[tube('b',np.array([(r*cos(a),r*sin(a),z) for a in lin(0,2*pi,49)[:-1]]),.026,GD(),True) for r,z in((.560,-.42),)]
def p_shell(c):
    bottle(ROUND(.52,-.28)+[(.15,.36),(.15,.60)],c,.0,.15,.62);m=toy((.90,.72,.50),(1.,.92,.76));n=9          # held in a scallop
    for s in(-1,):grid('sc',np.array([[(.74*t*sin(u)*(1+.02*cos(u*n*2)),-.42*t**.5*cos(u*.85)*(.55+.45*t)-.16*(1-t)-.022*cos(u*n*2.)*t,-.90+.74*t*cos(u*.72)) for u in lin(-1.35,1.35,80)] for t in lin(.04,1,16)]),m,False,1,.05)
    orb((0,-.28,-.90),.10,GD(),(1.3,.8,.7))
def p_star(c):bottle([(.34,-.84),(.46,-.78),(.50,-.60),(.50,-.10),(.44,.10),(.18,.34),(.16,.60)],c,-.02,.16,.62,.62);star_(R2(0),(0,-.345,-.36),.27,GD());tube('b',R2(0)([(.505*cos(a),.315*sin(a),-.70) for a in lin(0,2*pi,49)[:-1]]),.026,GD(),True)
POTIONS=[p_round,p_cone,p_tall,p_heart,p_gourd,p_jug,p_shell,p_star]
# ---- fish. side on, nose to the left
def fishy3(body,pat,fins,c,eye_=(-.50,.10,.135),tail=('fork',.34,.36),th=.40,mouth=None,T=R2(-8)):
    """body: (x, up, down) along its length. pat(x,v) gives 0..1, the second colour. fins: (kind, x0, x1, height, lean)"""
    B=np.array(body,float);a_,b_,d_,f_=c;n=54;x=lin(B[0,0],B[-1,0],n);from scipy.interpolate import PchipInterpolator as PI;up,dn=PI(B[:,0],B[:,1])(x),PI(B[:,0],B[:,2])(x);k=40;X=[];C=[]
    for xx,u,d in zip(x,up,dn):
        m_,h=(u-d)/2,(u+d)/2
        for a in lin(0,2*pi,k+1)[:-1]:z=sin(a);X.append((xx,-cos(a)*h*th*1.05,m_+h*z));t=np.clip((z+.62)*3.2,0,1);q=pat(xx,z);base=np.array(d_)*(1-t)+np.array(a_)*t;C.append(base*(1-q)+np.array(b_)*q)
    m=NT('fsh');at=m.n('Attribute');at.attribute_name='col';nn=m.noise(5.,4,.6);m.set(Base_Color=at.outputs['Color'],Roughness=.14,Coat_Weight=1.,Coat_Roughness=.05,Subsurface_Weight=.12,Subsurface_Scale=.05);o=grid('fb',T(np.array(X)).reshape(n,k,3),m.m,True,1);q=o.data.attributes.new('col','FLOAT_COLOR','POINT');q.data.foreach_set('color',np.column_stack([np.array(C),np.ones(len(C))]).astype('f4').ravel());fm=toy(tuple(v*.72 for v in f_),f_,6.,.16);ry=toy(tuple(v*.50 for v in f_),tuple(v*.66 for v in f_),6.,.2)
    for z in(0,-1):orb(tuple(T(((B[z,0]),0,(B[z,1]-B[z,2])/2))),(B[z,1]+B[z,2])/2*.98,toy(tuple(v*.9 for v in a_),a_),(.8,th*1.05,1))
    def fin(P,Q,th_=.035):
        P,Q=np.array(P,float),np.array(Q,float);N_=len(P);grid('fn',np.array([[T(p+(q_-p)*t+V(0,-.016*sin(i*1.9),0)) for i,(p,q_) in enumerate(zip(P,Q))] for t in lin(0,1,6)]),fm,False,1,th_);[tube('fr',T([P[i]+(Q[i]-P[i])*t+V(0,-.028,0) for t in(.05,.5,.94)]),.010,ry) for i in range(2,N_-1,3)]
    for kd,x0,x1,h,l in fins:
        u=lin(0,1,19);xs=x0+(x1-x0)*u;f=dict(sail=np.sin(.35+u*2.7)**.8,spike=(1-u)**.8*(1+.10*np.cos(u*40)),low=np.sin(.25+u*2.7)*.6+.25*u)[kd];s=1 if h>0 else -1;e=PI(B[:,0],B[:,1] if s>0 else B[:,2])(xs);fin(np.stack([xs,0*xs,s*(e-.03)],1),np.stack([xs+l*f,0*xs,s*(e-.03)+h*f],1))
    kd,tl,tw=tail;x1=B[-1,0]-.03;z1=(B[-1,1]-B[-1,2])/2;v=lin(-1,1,21);L=dict(fork=tl*(.50+.50*np.abs(v)**1.3),round=tl*np.cos(v*1.05)**.5,cres=tl*(.30+.85*np.abs(v)**1.6),none=0*v)[kd]
    if tl:fin(np.stack([x1+0*v,0*v,z1+v*(B[-1,1]+B[-1,2])*.42],1),np.stack([x1+L,0*v,z1+tw*v],1))
    px=-.16+.0*x1;u=lin(-1,1,13);h_=float(PI(B[:,0],(B[:,1]+B[:,2])/2)(px));b0=V(px,-h_*th*1.02,-.06);grid('pc',np.array([[T(b0+V(.24*t*cos(w_*.75+.35),-.07*t-.015*sin(w_*9),-.24*t*sin(w_*.75+.35)+.03*w_*(1-t))) for w_ in u] for t in lin(0,1,7)]),fm,False,1,.030)
    ex,ez,er=eye_;h_=float(PI(B[:,0],(B[:,1]+B[:,2])/2)(ex));y_=-h_*th*math.sqrt(max(.05,1-((ez)/h_)**2));p=T((ex,y_-.01,ez));orb(tuple(p),er,mt((.97,.96,.92),rough=.1,coat=1.),(1,.55,1));orb(tuple(p+V(-.01,-er*.38,0)),er*.66,toy((.90,.48,.03),(1.,.76,.14)),(1,.45,1));orb(tuple(p+V(-.01,-er*.56,0)),er*.44,mt((.008,.006,.01),rough=.05,coat=1.),(1,.45,1));orb(tuple(p+V(er*.14,-er*.78,er*.26)),er*.15,mt((1.,1.,1.),emit=3.),seg=10)
    mx,mz=mouth or (B[0,0]+.02,(B[0,1]-B[0,2])/2-.05);h_=max(.05,float(PI(B[:,0],(B[:,1]+B[:,2])/2)(mx+.09)));tube('mo',T([(mx+.14*t,-h_*th*(.55+.55*t)-.02,mz-.05*sin(t*pi*.8)) for t in lin(0,1,9)]),.014,mt((.20,.04,.05),rough=.4));gx=ex+.24;h_=float(PI(B[:,0],(B[:,1]+B[:,2])/2)(gx));tube('gl',T([(gx+.07*cos(a),-h_*th*1.06*math.sqrt(max(.1,1-(.62*sin(a))**2)),.62*h_*sin(a)) for a in lin(-1.1,1.1,12)]),.013,toy(tuple(v*.45 for v in a_),tuple(v*.55 for v in a_)))
sg=lambda t:1/(1+math.exp(-max(-30,min(30,t))))
def f_reef(c):fishy3([(-.80,.10,.10),(-.60,.28,.26),(-.25,.44,.42),(.15,.38,.36),(.46,.16,.15),(.56,.13,.12)],lambda x,v:max(sg((.055-abs(x+.34-.05*v*v))*90),sg((.060-abs(x-.06-.06*v*v))*90),sg((.045-abs(x-.43))*90)),[('sail',-.36,.34,.24,.10),('low',.02,.36,-.18,.12)],c,tail=('round',.34,.30))
def f_mackerel(c):fishy3([(-.92,.06,.06),(-.66,.19,.18),(-.20,.26,.25),(.30,.18,.17),(.66,.06,.06)],lambda x,v:sg((math.sin(x*26+math.sin(v*5)*1.2)-.1)*6)*sg((v-.05)*14),[('spike',-.30,.05,.20,.06),('low',.22,.44,.10,.08),('low',.20,.42,-.11,.08)],c,(-.66,.05,.085),('cres',.36,.34),.55)
def f_angel(c):fishy3([(-.66,.08,.08),(-.46,.30,.30),(-.10,.52,.52),(.26,.34,.34),(.42,.13,.13)],lambda x,v:max(sg((.05-abs(x+.38))*80),sg((.07-abs(x-.02))*80)),[('spike',-.22,.34,.52,.34),('spike',-.22,.34,-.52,.34)],c,(-.40,.10,.105),('round',.30,.26),.24)
def f_moon(c):r=[(-.22,.16),(.20,.06),(-.02,-.22),(.28,-.20),(-.30,-.20),(.10,.30)];fishy3([(-.72,.12,.12),(-.54,.42,.42),(-.10,.58,.58),(.30,.44,.44),(.50,.16,.16)],lambda x,v:max(sg((.070-math.hypot(x-a,v*.56-b))*90) for a,b in r),[('sail',.0,.34,.34,.16),('sail',.0,.34,-.34,.16)],c,(-.44,.14,.125),('round',.18,.30),.30)
def f_cat(c):
    fishy3([(-.84,.10,.10),(-.66,.24,.22),(-.30,.28,.28),(.20,.20,.20),(.66,.07,.07)],lambda x,v:sg((math.sin(x*19+1)*math.sin(v*6+x*7)-.25)*9)*sg((v+.1)*8),[('spike',-.34,-.05,.28,.10),('low',.05,.50,-.16,.10)],c,(-.60,.12,.085),('fork',.30,.28),.62);T=R2(-8);m=toy(tuple(x*.6 for x in c[0]),tuple(x*.8 for x in c[0]));[rl('ba',T(smooth([(-.80,-.12,-.05),(-.90-.04*i,-.20,-.16-.05*i),(-.80-.08*i,-.24,-.34-.05*i)],10)),lin(.020,.006,10),m,8) for i in range(3)]
def f_sword(c):fishy3([(-.62,.07,.07),(-.44,.17,.16),(-.05,.24,.23),(.38,.14,.13),(.68,.05,.05)],lambda x,v:sg((v-.10)*16),[('spike',-.28,.10,.36,.14),('low',.16,.40,-.16,.10)],c,(-.44,.04,.080),('cres',.32,.40),.55);rl('bl',R2(-8)([(-.58,0,.01),(-.85,0,.03),(-1.18,0,.05)]),[.060,.036,.006],toy((.56,.66,.80),(.88,.94,1.)),14,.6)
def f_flat(c):r=[(-.30,.10),(.05,.20),(.26,-.05),(-.10,-.16),(.10,-.02),(-.12,.28)];fishy3([(-.80,.08,.08),(-.52,.34,.32),(-.05,.44,.44),(.36,.24,.24),(.56,.09,.09)],lambda x,v:max(sg((.055-math.hypot(x-a,v*.42-b))*100) for a,b in r),[('low',-.48,.50,.17,.04),('low',-.48,.50,-.17,.04)],c,(-.56,.08,.085),('round',.26,.22),.20);p=R2(-8)((-.42,-.10,.20));orb(tuple(p),.080,mt((.97,.96,.92),rough=.1,coat=1.),(1,.55,1));orb(tuple(p+V(-.01,-.040,0)),.040,mt((.008,.006,.01),rough=.05,coat=1.),(1,.45,1))
def f_koi(c):r=[(-.52,.10,.17),(-.08,.12,.20),(.34,.04,.15)];fishy3([(-.84,.10,.10),(-.60,.24,.22),(-.18,.31,.30),(.26,.20,.19),(.56,.09,.09)],lambda x,v:max(sg((q+.03*math.sin(v*6+x*20)-math.hypot(x-a,(v*.3-b)*.8))*60) for a,b,q in r),[('sail',-.26,.20,.20,.14),('low',.12,.36,-.16,.12)],c,(-.62,.05,.085),('fork',.48,.36),.60)
def f_gurnard(c):
    fishy3([(-.80,.10,.12),(-.60,.28,.20),(-.24,.25,.21),(.24,.14,.13),(.62,.06,.06)],lambda x,v:sg((math.sin(x*30)-.5)*8)*sg((v-.2)*10),[('spike',-.30,.0,.26,.06),('low',.06,.44,.13,.08),('low',.0,.44,-.12,.08)],c,(-.56,.13,.105),('round',.24,.20),.66);T=R2(-8);m=toy(tuple(x*.7 for x in c[1]),c[1]);e=toy((.03,.12,.50),(.10,.36,.90));u=lin(-.5,1.5,24);grid('wg',T(np.array([[(-.24+.52*t*cos(a),-.20-.10*t,-.10-.50*t*sin(a)+.02*sin(a*22)*t) for a in u] for t in lin(.05,1,8)])),m,False,1,.032);tube('we',T([(-.24+.52*cos(a),-.31,-.10-.50*sin(a)+.02*sin(a*22)) for a in u]),.022,e)
def f_eel(c):
    T=R2(0);t=lin(0,1,70);P=T(np.stack([-.62+1.25*t+.10*np.sin(t*5),0*t,.42*np.sin(t*7.2+1.5)*(1-.15*t)-.02],1));R=np.interp(t,[0,.05,.30,.8,1],[.13,.165,.155,.095,.012]);m=toy(tuple(x*.7 for x in c[0]),c[0]);rl('el',P,R,m,24,.9);b=toy(tuple(x*.8 for x in c[1]),c[1]);[tube('bn',np.array([P[i]+(nz(np.cross(P[i+1]-P[i],V(0,1,0)))*cos(a)+V(0,1,0)*sin(a)*.9)*R[i]*1.01 for a in lin(0,2*pi,25)[:-1]]),.026,b,True) for i in range(9,64,6)];H=P[0];d=nz(P[0]-P[3]);n=nz(np.cross(d,V(0,1,0)));n=n if n[2]>0 else -n;rl('sn',np.array([H,H+d*.12]),[.13,.085],m,20,.9);p=H+n*.07+V(0,-.135,0);orb(tuple(p),.075,mt((.97,.96,.92),rough=.1,coat=1.),(1,.55,1));orb(tuple(p+V(0,-.034,0)),.038,mt((.008,.006,.01),rough=.05,coat=1.),(1,.45,1));orb(tuple(p+V(.012,-.055,.02)),.012,mt((1.,1.,1.),emit=3.),seg=8);f=toy(tuple(x*.72 for x in c[3]),c[3],6.,.16);S=lambda i:(lambda q:q if q[2]>-9 else -q)(nz(np.cross(P[i+1]-P[i],V(0,1,0))));grid('df',np.array([[P[i]-S(i)*(R[i]*.92+.13*k*math.sin(.3+(i-8)/60*2.7)*(1+.10*math.sin(i*1.9))) for i in range(8,67)] for k in lin(0,1,5)]),f,False,1,.028)
CO=dict(o=(1.,.42,.06),w=(1.,.97,.92),k=(.05,.05,.08),b=(.10,.38,.90),y=(1.,.76,.10),t=(.05,.66,.66),p=(.96,.40,.58),s=(.62,.76,.90),g=(.34,.60,.18),r=(.92,.14,.10),v=(.50,.24,.80),n=(.08,.16,.36),m=(.56,.36,.18))
FISH=[(f_reef,('owoo','bytb','pwvp')),(f_mackerel,('tnws','gnwy','snws')),(f_angel,('ykwy','sbwb','vywo')),(f_moon,('bywo','owyr','pvwv')),(f_cat,('mnwm','gkyg','snwn')),(f_sword,('snwb','tnwt','vnwp')),(f_flat,('moyo','gywg','tywo')),(f_koi,('wowo','wrwr','ykwy')),(f_gurnard,('rtwr','otwo','pbwp')),(f_eel,('gyww','vtww','nyww'))]
# ---- relics
def mirroroyster(c):
    """the mirror oyster: a shell that shows you a room you aren't in"""
    m=toy(*(((.34,.30,.42),(.66,.60,.72)),((.20,.34,.44),(.48,.64,.72)),((.46,.28,.30),(.78,.56,.54)))[c],3.,.22);pl=NT('nc');l=pl.n('LayerWeight');l.inputs['Blend'].default_value=.45;n_=pl.noise(2.2,3,.5,pl.obj());pl.set(Base_Color=pl.mix(l.outputs[1],pl.mix(pl.ramp(n_,.35,.55),(.78,.90,.94),(.94,.80,.90)),(.98,.96,.99)),Roughness=.08,Coat_Weight=1.,Metallic=.2)
    R=lambda a:.90*(1+.05*sin(a*3+1)+.035*sin(a*7)+.02*sin(a*13));A=lin(0,2*pi,97)[:-1];q=lambda r,y,s=1.:[(R(a)*r*cos(a)*.92,y,R(a)*r*sin(a)*s+.0) for a in A]
    grid('os',np.array([q(.02,.36),q(.5,.34),q(.85,.22),q(1.02,.05),q(1.03,-.02),q(.97,-.05),q(.90,.0)]),m,True,1);[tube('og',np.array(q(r,y)),.022,toy((.24,.20,.30),(.46,.40,.52)),True) for r,y in((1.0,.06),)];grid('on',np.array([q(.985,-.045),q(.92,-.03),q(.80,.06),q(.62,.10),q(.02,.11)]),pl.m,True,1)
    mi=NT('mir');mi.set(Base_Color=(.10,.26,.50),Roughness=.06,Coat_Weight=1.);grid('mr',np.array([[(.60*k*cos(a),.045-.03*(1-k*k),.58*k*sin(a)) for a in A] for k in(1,.7,.35,.01)]),mi.m,True,1);tube('mg',np.array([(.61*cos(a),.03,.59*sin(a)) for a in A]),.050,GD(),True)
    wm=toy((.90,.50,.10),(1.,.74,.26),3.,.2,.5);dk=toy((.62,.36,.16),(.86,.58,.30));flatsh(R2(0),[(-.44,-.30),(.44,-.30),(.30,-.50),(-.30,-.50)][::-1][::-1],.008,toy((.40,.22,.12),(.64,.40,.22)),.0,.0);flatsh(R2(0),[(-.17,-.28),(.17,-.28),(.17,.16)]+[(.17*cos(t),.16+.17*sin(t)) for t in lin(0,pi,9)[1:-1]]+[(-.17,.16)],.012,wm,-.005,.02);tube('dr',np.array([(-.19,-.03,-.29),(-.19,-.03,.16)]+[(-.19*cos(t),-.03,.16+.19*sin(t)) for t in lin(0,pi,11)[1:-1]]+[(.19,-.03,.16),(.19,-.03,-.29)]),.028,dk);orb((.10,-.05,-.06),.026,GD());rl('hl',np.array([(-.44,-.03,.22),(-.30,-.03,.40)]),[.030,.022],mt((1.,1.,1.),emit=1.2),10)
    orb((.66,-.16,-.56),.15,toy((.90,.84,.88),(1.,.97,.98),3.,.06));I_C.spark((-.50,-.5,.62),.16,mt((1.,.98,.92),emit=3.))
def wishbone(c):
    """the wishbone: points at whatever you haven't been told"""
    b=toy(*(((.86,.76,.56),(1.,.95,.82)),((.60,.72,.80),(.90,.97,1.)),((.84,.60,.48),(1.,.84,.72)))[c],5.,.16);T=R2(24)
    for s in(-1,1):rl('wb',T(smooth([(0,0,.46),(s*.17,0,.30),(s*.40,-.02,-.16),(s*.46,-.04,-.56),(s*.34,-.04,-.84)],30)),np.interp(lin(0,1,30),[0,.12,.6,.9,1],[.125,.090,.075,.088,.105]),b,18);orb(tuple(T((s*.335,-.04,-.88))),.118,b,seg=20)
    flatsh(T,[(-.13,.36),(.13,.36),(.155,.64),(.06,.86),(-.06,.86),(-.155,.64)],.085,b,0,.12);g=GD();rl('bd',T([(0,0,.40),(0,0,.48)]),[.165,.165],g,20);e=JW[(2,0,3)[c]];orb(tuple(T((0,-.17,.44))),.085,toy(tuple(x*.6 for x in e),e,2.,.05,.5),(1,.8,1));tube('rg',T([(.09*cos(a),0,.96+.09*sin(a)) for a in lin(0,2*pi,25)[:-1]]),.030,g,True)
def conch(c):
    a=lin(0,1,170);th=a*4.2*2*pi;R=.02+.34*a**1.5;X=np.stack([R*.9*np.cos(th),-R*.7*np.sin(th),.92-1.25*a**1.0],1);r=.035+.30*a**1.45;C=(((1.,.72,.56),(.98,.92,.80)),((.50,.78,.84),(.96,.96,.92)),((.78,.56,.84),(1.,.92,.86)))[c];T=R2(28);m=NT('cn');q=m.n('Attribute');q.attribute_name='st';m.set(Base_Color=m.mix(m.ramp(q.outputs['Fac'],.42,.58),C[0],C[1]),Roughness=.16,Coat_Weight=1.,Coat_Roughness=.05);o=limb('cn',T(X),r*(1+.06*np.sin(th*6)),m.m,34);at=o.data.attributes.new('st','FLOAT','POINT');at.data.foreach_set('value',np.repeat(np.sin(th*3)*.5+.5,34).astype('f4')) if len(o.data.vertices)==170*34 else None;[rl('kn',T([X[i]+V(cos(th[i])*.9,-.7*sin(th[i]),.15)*r[i]*.85,X[i]+V(cos(th[i])*.9,-.7*sin(th[i]),.45)*r[i]*1.35]),[.075*a[i]+.01,.008],toy(tuple(x*.9 for x in C[1]),C[1]),10) for i in range(70,168,9)];E=X[-1];lip=toy((.96,.40,.40),(1.,.66,.58),3.,.1);grid('lp',T(np.array([[E+V(.10+.30*k*cos(u)*(1+.3*(cos(u)>0)*abs(cos(u))),-.02-.30*min(1,k*1.15),-.06+.48*k*sin(u)) for u in lin(0,2*pi,41)[:-1]] for k in(1.06,1.,.7,.3,.02)])*1.),lip,True,1,.05);rl('sp',T([E+V(-.02,-.05,-.28),E+V(-.06,-.05,-.62)]),[.17,.03],m.m,16)
def coralcrown(c):
    C=(((.90,.16,.12),(1.,.42,.32)),((.96,.44,.60),(1.,.72,.78)),((.10,.56,.58),(.36,.84,.82)))[c];m=toy(*C,6.,.2);T=lambda P:(lambda P:np.stack([P[...,0],P[...,1]*cos(.35)-P[...,2]*sin(.35),P[...,1]*sin(.35)+P[...,2]*cos(.35)],-1))(np.asarray(P,float));g=GD();A=lin(0,2*pi,65)[:-1];grid('cb',T(np.array([[(r*cos(a),r*.78*sin(a),z) for a in A] for r,z in((.72,-.56),(.78,-.50),(.76,-.30),(.72,-.26),(.68,-.30),(.69,-.52),(.72,-.56))])),g,True,1)
    for i in range(9):
        a=i/9*2*pi+.17-pi/2;b=V(.73*cos(a),.57*sin(a),-.32);h=.95 if i==0 else .72 if i%2==0 else .52;d=V(cos(a)*.14,sin(a)*.12,1.);t=b+d*h;rl('cs',T(smooth([b,b+d*h*.5+V(.03*(-1)**i,0,0),t],9)),lin(.085,.050,9),m,12);[(rl('ct',T(np.array([b+d*h*q,b+d*h*(q+.24)+V(-sin(a),cos(a)*.8,0)*s*.17])),[.055,.042],m,10),orb(tuple(T(b+d*h*(q+.24)+V(-sin(a),cos(a)*.8,0)*s*.17)),.050,m,seg=12)) for q,s in((.42,1),(.62,-1))];orb(tuple(T(t)),.062,m,seg=12)
    [orb(tuple(T((.775*cos(a),.605*sin(a),-.41))),.066 if i%2 else .085,toy((.90,.84,.88),(1.,.97,.98),3.,.06) if i%2 else toy(tuple(x*.6 for x in JW[c]),JW[c],2.,.05,.3),seg=18) for i,a in enumerate(lin(-pi,0,8))]
def pearlclam(c):
    C=(((.44,.20,.52),(.80,.52,.84)),((.06,.34,.52),(.28,.66,.82)),((.80,.36,.24),(1.,.66,.46)))[c];m=toy(*C,4.,.16);n=8;il=toy((.80,.34,.46),(.96,.56,.62),3.,.1)
    for s in(-1,1):
        f=lambda t,u,k=1.:V(.92*t*sin(u)*k,(-.30 if s<0 else .22)*1.-(.0),0)
        X=np.array([[((.92*t*sin(u)),(-.52*t*cos(u*.9) if s<0 else .30-.34*t*cos(u*.9)),(-.30-.34*(1-t**2)**.5*1.-.030*cos(u*n*2)*t if s<0 else -.26+1.05*t*cos(u*.8)+.0)) for u in lin(-1.5,1.5,90)] for t in lin(.03,1,18)])
        if s>0:X[...,1]=.34+.20*(np.linspace(.03,1,18)[:,None]**2-1)*-1*-1-.030*np.cos(lin(-1.5,1.5,90)*n*2)[None]*np.linspace(.03,1,18)[:,None]
        grid('cl',X,m,False,1,.060);Y=X.copy();Y[...,1]-=.045;Y[...,2]+=.045 if s<0 else -.0;c0=Y.mean((0,1));grid('ci',Y*V(.95,1,.97)+V(0,0,-.005),il,False,1,.02)
    orb((0,-.24,-.10),.26,toy((.66,.74,.94),(.98,.90,.96),1.2,.05),seg=40);I_C.spark((.12,-.7,.06),.13,mt((1.,1.,.98),emit=3.));tg=toy((.96,.50,.54),(1.,.70,.70),4.,.14);grid('tg',np.array([[(.44*k*cos(a),-.24+.24*k*sin(a),-.34+.03*sin(a*9)*k) for a in lin(0,2*pi,61)[:-1]] for k in(1.15,1.,.6,.01)]),tg,True,1,.03)
def bellrelic(c):
    T=R2(14);b=(GD(),toy(*ME[2],4.,.12),toy(*ME[1],4.,.12))[c];lathe([(.01,.56),(.16,.55),(.26,.46),(.31,.26),(.36,-.02),(.45,-.28),(.60,-.46),(.63,-.56),(.58,-.60),(.50,-.52),(.38,-.30),(.01,.30)],b,1.,T=T);[tube('br',T([(r*cos(a),r*sin(a),z) for a in lin(0,2*pi,49)[:-1]]),.026,toy(tuple(x*.9 for x in GR_[c][0]),GR_[c][1]),True) for r,z in((.345,.10),(.50,-.34))];orb(tuple(T((0,-.05,-.66))),.135,toy((.20,.22,.32),(.42,.46,.60)));rl('hd',T(smooth([(-.16,0,.54),(-.20,0,.76),(0,0,.90),(.20,0,.76),(.16,0,.54)],22)),[.062]*22,b,14);star_(T,(0,-.47,-.12),.16,toy(tuple(x*.6 for x in JW[c]),JW[c],2.,.05,.3))
def starfish(c):
    C=(((.96,.34,.08),(1.,.60,.24)),((.20,.36,.86),(.48,.66,1.)),((.86,.18,.40),(1.,.48,.60)))[c];C=(tuple(x*.9 for x in C[0]),C[0]);P=[(ell((0,0,0),(.34,.20,.34)),C[1],.01)]
    for i in range(5):a=i*2*pi/5+.12;d=V(sin(a),0,cos(a));e=V(cos(a),0,-sin(a));P+=[(cap(tuple(d*.15),tuple(d*.55+e*.03),.22,.15),C[1],.10),(cap(tuple(d*.55+e*.03),tuple(d*.88+e*.10),.15,.065),C[1],.05)]
    clay(P,shiny('sf',.16,1.,.15),lambda v,n,q:q*(.75+.25*np.clip(1-np.hypot(v[:,0],v[:,2]),0,1))[:,None],k=3.0,res=.0062);d_=toy((.96,.86,.62),(1.,.97,.84))
    for i in range(5):a=i*2*pi/5+.12;d=V(sin(a),0,cos(a));e=V(cos(a),0,-sin(a));[orb(tuple(d*q+e*(.03*max(0,(q-.3)/.3))+V(0,-(.215-.155*q),0)),.046-.026*q,d_,seg=12) for q in lin(.24,.84,6)];[orb(tuple(d*q+e*s*(.13-.08*q)+V(0,-(.185-.13*q),0)),.026-.010*q,d_,seg=8) for q in(.32,.48,.64) for s in(-1,1)]
    orb((0,-.19,0),.125,toy(tuple(x*.6 for x in JW[c]),tuple(min(1,x+.15) for x in JW[c]),2.,.04,.6),(1,.8,1),28);tube('sg',np.array([(.135*cos(a),-.185,.135*sin(a)) for a in lin(0,2*pi,33)[:-1]]),.030,GD(),True)
def compass_(c):
    T=R2(0);g=GD();C=GR_[c];lathe_=lambda pr,m:grid('cc',np.array([[(r*cos(a),y,r*sin(a)) for a in lin(0,2*pi,65)[:-1]] for r,y in pr]),m,True,1);lathe_([(.01,.16),(.66,.16),(.80,.08),(.82,-.02),(.78,-.12),(.68,-.13),(.66,-.06)],g);lathe_([(.66,-.06),(.01,-.07)],toy((.86,.78,.58),(1.,.95,.80),8.,.3));flatsh(lambda p:R2(-32)(np.asarray(p,float)),[(-.085,0),(0,.54),(.085,0)][::-1],.022,toy(*GR_[0]),-.115,.0);flatsh(lambda p:R2(-32)(np.asarray(p,float)),[(-.085,0),(.085,0),(0,-.54)],.022,toy(*ME[0]),-.115,.0);orb((0,-.14,0),.075,g);[rl('tk',np.array([(.52*cos(a),-.085,.52*sin(a)),(.61*cos(a),-.085,.61*sin(a))]),[.020 if i%2 else .034]*2,toy(*C),8) for i,a in enumerate(lin(0,2*pi,9)[:-1]+pi/8*0)];[orb((.775*cos(a),-.10,.775*sin(a)),.048,toy(tuple(x*.6 for x in JW[c]),JW[c],2.,.05,.3),seg=14) for a in lin(pi/4,pi/4+2*pi,5)[:-1]];tube('rg',np.array([(.15*cos(a),0,.96+.15*sin(a)) for a in lin(0,2*pi,29)[:-1]]),.042,g,True);rl('hl',smooth([(-.50,-.16,.20),(-.40,-.16,.38),(-.24,-.16,.50)],9),.035*np.sin(lin(.35,pi-.35,9)),mt((1.,1.,1.),emit=1.1),12,.4)
RELICS=[mirroroyster,wishbone,conch,coralcrown,pearlclam,bellrelic,starfish,compass_]
def salt():
    """a heap of sea salt in a blue bowl"""
    lathe([(.01,-.72),(.34,-.72),(.36,-.62),(.62,-.40),(.80,-.10),(.83,-.02),(.77,.0),(.70,-.10),(.01,-.30)],toy((.05,.24,.60),(.14,.46,.86)));tube('b',np.array([(.805*cos(a),.805*sin(a),-.03) for a in lin(0,2*pi,57)[:-1]]),.035,toy((.92,.90,.84),(1.,.99,.96)),True);r=np.random.default_rng(3);s=mt((.88,.91,.97),(1.,1.,1.),16.,.25,coat=.7,bump=.02);grid('sh',np.array([[(.74*q*cos(a)*(1+.04*sin(a*5)),.74*q*sin(a),-.08+.62*(1-q**1.5)) for a in lin(0,2*pi,49)[:-1]] for q in lin(1,.01,12)]),s,True,1);L=K.Lot(2)
    for i in range(44):a=i*2.4;q=.70*math.sqrt(i/44);u=r.uniform(.045,.095);L.box((q*cos(a),q*sin(a),-.06+.62*(1-(q/.74)**1.5)),(u,u,u),K.eul(*r.uniform(0,2,3)),.05)
    L.done('sc',toy((.88,.94,1.),(1.,1.,1.),4.,.05),.010);I_C.spark((.20,-.9,.42),.14,mt((1.,1.,.98),emit=3.))
def pic(f,path):
    """one icon, lit as gicons lights them"""
    def go():
        f()
        for m in bpy.data.materials:m['own']=1
    J['_f']=go;take_('_f',path)
def four(s):return tuple(CO[k] for k in s)
if __name__=='__main__':      # python3 gforgekit.py look OUT.png name:c ...   |  one OUT name:c ...
    a=sys.argv;N={f.__name__.rstrip('_'):(f,0) for f in WEAPONS+POTIONS+RELICS}|{f.__name__:(f,c) for f,c in FISH};L=[]
    os.makedirs(a[2] if a[1]=='one' else '/tmp/gk',exist_ok=True)
    for x in a[3:]:
        n,_,c=x.partition(':');c=int(c or 0);p=(a[2] if a[1]=='one' else '/tmp/gk')+f'/{n}{c}.png'
        try:
            if n=='salt':pic(salt,p)
            else:f,cs=N[n];pic((lambda f=f,c=c:f(c)) if not cs else (lambda f=f,cs=cs,c=c:f(four(cs[c]))),p)
            L.append(p);print('did',x,flush=True)
        except Exception:print('BAD',x);traceback.print_exc(limit=-3)
    if a[1]=='look':
        C=8;o=Image.new('RGB',(C*200,-(-len(L)//C)*200),(228,196,148))
        for i,p in enumerate(L):q=frame(Image.open(p)).resize((196,196),Image.LANCZOS);o.paste(q,(i%C*200,i//C*200),q)
        o.save(a[2])
