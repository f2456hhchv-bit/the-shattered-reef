# the art generator. Every kind has a recipe; every number gives one new thing, and always the same one.
#   python3 forge.py OUT KIND FIRST COUNT     python3 forge.py look KIND:N KIND:N ...
import sys,os,time,zlib,math
A=sys.argv[1:];sys.argv=['x']
import icons3d as I;from icons3d import *;import icons3d_b as IB,icons3d_c as IC,beast as BT,wild as WD
PAL=dict(navy=((.018,.030,.085),(.065,.110,.250)),red=((.16,.024,.018),(.42,.075,.050)),green=((.022,.060,.022),(.080,.175,.060)),teal=((.012,.075,.085),(.045,.215,.230)),mustard=((.34,.19,.02),(.68,.43,.08)),plum=((.060,.018,.075),(.185,.065,.205)),brown=((.085,.034,.014),(.250,.105,.048)),grey=((.045,.050,.058),(.150,.165,.180)),cream=((.42,.39,.31),(.72,.68,.57)),rust=((.17,.050,.018),(.43,.145,.055)),black=((.010,.010,.012),(.042,.042,.047)),sky=((.055,.100,.150),(.180,.290,.380)),olive=((.055,.060,.018),(.165,.170,.062)),rose=((.20,.055,.065),(.46,.170,.185)))
class Rn:
    def __init__(s,k,n):s.g=np.random.default_rng([zlib.crc32(k.encode()),n])
    def u(s,a=0.,b=1.):return float(s.g.uniform(a,b))
    def p(s,l,w=None):l=list(l);return l[int(s.g.choice(len(l),p=None if w is None else np.array(w)/sum(w)))]
    def i(s,a,b):return int(s.g.integers(a,b+1))
    def y(s,q):return s.u()<q
    def pal(s):return PAL[s.p(PAL)]
    def hue(s,v=(.15,.6),sat=(.45,.95)):import colorsys;return colorsys.hsv_to_rgb(s.u(),s.u(*sat),s.u(*v))
KINDS={}
def kind(studio_):
    def d(f):KINDS[f.__name__]=(f,studio_);return f
    return d
# ---------- seen the way the game sees things: same light, same slant, standing on its own shadow
def field():s=stage(1,1,28);s.render.resolution_x=s.render.resolution_y=384;f=bpy.data.objects['bounce'];f.visible_camera=True;f.is_shadow_catcher=True;return s
def fit3(fill=.90):
    sc=bpy.context.scene;c=sc.camera;bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();Mi=np.array(c.matrix_world.inverted());lo,hi=V(1e9,1e9),V(-1e9,-1e9)
    for o in sc.objects:
        if o.type not in('MESH','CURVE','CURVES') or o.name.startswith('bounce') or o.hide_render:continue
        if o.type=='CURVES':P=np.array([tuple(p.position) for p in o.data.points])[::7]
        else:
            e=o.evaluated_get(dg);me=e.to_mesh();P=np.zeros(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',P);P=P.reshape(-1,3);e.to_mesh_clear()
        if not len(P):continue
        P=np.column_stack([P,np.ones(len(P))])@np.array(o.matrix_world).T@Mi.T;lo=np.minimum(lo,P[:,:2].min(0));hi=np.maximum(hi,P[:,:2].max(0))
    hi=hi+V(.10,.0)*(hi-lo).max();mid=(lo+hi)/2;R=np.array(c.matrix_world)[:3,:3];c.location=Vector(np.array(c.location)+R[:,0]*mid[0]+R[:,1]*mid[1]);c.data.ortho_scale=float((hi-lo).max()/fill)
def turnall(a):
    r=link(bpy.data.objects.new('turn',None))
    for o in list(bpy.data.objects):
        if o.parent is None and o is not r and o.type in('MESH','CURVE','CURVES','EMPTY') and not o.name.startswith('bounce'):o.parent=r
    r.rotation_euler=(0,0,a)
# ---------- scenery
@kind('field')
def house(r):
    roofs=[PAL['navy'],PAL['rust'],PAL['grey'],PAL['green'],PAL['plum'],((.19,.125,.045),(.37,.265,.105)),PAL['teal'],PAL['rose']];walls=[(.60,.55,.45),(.50,.31,.235),(.36,.42,.44),(.62,.47,.22),(.34,.42,.30),(.55,.40,.42)];K.ROOF[99]=r.p(roofs);K.WALL[99]=r.p(walls);K.house([100,99,43 if r.y(.25) else 99,r.i(1,5),r.i(0,2),0,r.i(1,400),r.i(0,1)]);turnall(-pi/4+r.p((0,pi/2)))
@kind('field')
def tree(r):
    K_=r.p(('oak','birch','pine','yew','dead','blossom'));n=r.i(1,9999);s=r.u(.8,1.3)
    if K_=='pine':WD.pine(s,n,r.i(3,5))
    elif K_=='yew':WD.yew(s,n)
    elif K_=='dead':K.deadtree([100,0,0,0,0,0,n,0])
    elif K_=='blossom':
        import world2d as W2;c=r.p((((.55,.20,.26),(.88,.55,.60)),((.50,.16,.03),(.85,.38,.07)),((.55,.34,.04),(.88,.66,.14)),((.28,.05,.03),(.62,.13,.06)),((.58,.55,.50),(.90,.87,.82))));W2.oak(0,0,s,n,c)
    else:WD.tree(s,n,K_)
@kind('field')
def rocks(r):
    m=K.rockm(*r.p((((.085,.090,.098),(.290,.295,.285)),((.12,.060,.040),(.36,.20,.13)),((.30,.28,.24),(.62,.60,.54)),((.020,.022,.028),(.085,.090,.105)),((.10,.11,.075),(.33,.34,.24)))),r.u(0,.9));mode=r.p(('heap','spires','arch','stack'))
    if mode=='heap':[K.crag(r.u(-.9,.9),r.u(-.6,.6),r.u(.2,.75),r.i(0,9999),m) for _ in range(r.i(3,7))]
    elif mode=='spires':
        for _ in range(r.i(3,6)):x,y,h,w=r.u(-.8,.8),r.u(-.5,.5),r.u(.8,2.3),r.u(.18,.34);o=IB.rocky(r.i(0,9999),(x,y,h*.4),w,(1,1,h/w*.62),m,40)
    elif mode=='stack':
        z=0.;
        for k in range(r.i(3,6)):q=r.u(.55,.7)*(1-.11*k);h=r.u(.22,.36);IB.rocky(r.i(0,9999),(r.u(-.08,.08),r.u(-.08,.08),z+h*.8),q,(1,1,h/q),m,34);z+=h*1.5
    else:
        for a in lin(0,pi,9):IB.rocky(r.i(0,9999),(1.05*cos(a),r.u(-.05,.05),1.45*sin(a)+.1),r.u(.34,.46),(1,.9,1),m,26)
@kind('field')
def plant(r):
    n=r.i(0,9999);m=r.p(('flower','flower','shroom','fern','reed','bush'));g=mt(*r.p((((.020,.075,.022),(.090,.24,.055)),((.060,.080,.015),(.24,.27,.060)),((.030,.085,.075),(.12,.27,.22)),((.13,.045,.022),(.34,.15,.060)))),8.,.5,coat=.15);q=np.random.default_rng(n)
    if m=='fern':
        for i in range(r.i(7,14)):
            a=i*2.4;L=r.u(.5,.95);d=V(cos(a),sin(a),0);P=smooth([(0,0,0),d*L*.4+V(0,0,L*.55),d*L+V(0,0,L*.35)],16);tube('s',P,.010,g)
            for k in range(3,16):
                for s in(-1,1):w=(1-k/17)*.30*L;e=V(-d[1],d[0],0)*s;grid('l',np.array([[P[k]+e*w*t+d*.03*u*(1-t)+V(0,0,-.06*t*t) for u in(-1,1)] for t in lin(0,1,4)]),g,False,0,.006)
    elif m=='reed':
        for i in range(r.i(12,26)):
            x,y=q.normal(0,.22),q.normal(0,.16);h=q.uniform(.7,1.5);b=q.normal(0,.16);P=smooth([(x,y,0),(x+b*.3,y,h*.6),(x+b,y,h)],10);limb('r',P,lin(.016,.006,10),g,6)
            if i%3==0:limb('t',P[6:9],[.035,.045,.03],mt((.10,.04,.015),(.24,.11,.04),20.,.9),10)
    elif m=='bush':
        c=mt(r.hue((.5,.9)),rough=.25,coat=1.);P=np.array([(q.normal(0,.34),q.normal(0,.26),q.uniform(.22,.62)) for _ in range(30)]);WD.leaves(np.column_stack([P,np.full(30,.20)]),9000,.040,WD.leafmat(*r.p((((.020,.050,.010),(.085,.135,.028)),((.10,.035,.02),(.30,.11,.04)),((.03,.06,.05),(.12,.20,.16)))),'bl'),q);[ball((x*1.3,y*1.3-.06,z+.10),.032,c) for x,y,z in P[:r.i(0,24)]]
    elif m=='shroom':
        a_,b_=r.hue((.3,.6)),r.hue((.6,.95));c=mt(a_,tuple(min(1,x*1.5) for x in a_),4.,.35,coat=.6);w=mt((.55,.47,.34),(.82,.74,.58),6.,.7);sp=mt((.85,.82,.72),emit=r.p((0.,0.,1.5)));sh=r.u(.5,1.5)
        for i in range(r.i(2,6)):
            x,y=q.normal(0,.3),q.normal(0,.2);h=q.uniform(.25,.8);R=q.uniform(.14,.34);T=lambda P,x=x,y=y:np.asarray(P)+V(x,y,0);turned(T,[(R*.34,0),(R*.22,h*.5),(R*.24,h)],w);turned(T,[(R*.24,h),(R*.9,h-.02),(R,h+.02),(R*.86,h+R*.35*sh),(R*.5,h+R*.66*sh),(.001,h+R*.76*sh)],c)
            for _ in range(9):t,u=q.uniform(0,6.28),q.uniform(.2,.85);ball(T(V(cos(t)*R*u,sin(t)*R*u,h+R*.76*sh*math.sqrt(max(0,1-u*u))*.96)),R*q.uniform(.05,.11),sp,(1,1,.5))
    else:
        c=r.hue((.5,.95));pm=mt(tuple(x*.6 for x in c),c,5.,.5,sheen=.2);np_,L,W_=r.i(4,9),r.u(.09,.20),r.u(.03,.08);ct=mt(r.p(((.75,.50,.06),(.04,.03,.02),(.85,.82,.70))),rough=.8);bell_=r.u(-.4,.8)
        for i in range(r.i(4,11)):
            x,y=q.normal(0,.24),q.normal(0,.18);h=q.uniform(.35,.95);t=V(x+q.normal(0,.07),y-.04,h);limb('s',smooth([(x,y,0),(x,y,h*.5),t],8),np.full(8,.012),g,6);ball(t,.030,ct)
            for k in range(np_):
                a=k*2*pi/np_;d=V(cos(a),sin(a)*.9,.35+bell_);d/=np.linalg.norm(d);e=V(-sin(a),cos(a),0);grid('p',np.array([[t+d*L*u+e*W_*w*sin(u**.8*pi*.85+.12)+V(0,0,-.05*u*u) for w in(-1,0,1)] for u in lin(0,1,6)]),pm,False,1,.006)
            for k in range(3):a=q.uniform(0,6.28);d=V(cos(a),sin(a),.5);e=V(-sin(a),cos(a),0);grid('l',np.array([[V(x,y,.02)+d*.26*u+e*.035*w*sin(u*pi)+V(0,0,-.10*u*u) for w in(-1,0,1)] for u in lin(0,1,6)]),g,False,0,.006)
# ---------- things to carry, in the icon studio
def metal_r(r):return r.p(((lambda:steel()),bronze,storm,dull,brass,lambda:metal_((.55,.14,.10),.25,.4),lambda:metal_((.16,.30,.20),.25,.4),lambda:metal_((.50,.44,.62),.2,.3)))
@kind('studio')
def weapon(r):
    T=turn(r.u(36,46));m,f=metal_r(r)(),r.p((brass,dull,bronze,steel))();gr=r.pal();g=cloth_(*gr) if r.y(.6) else hide();w=wood_(*r.p((((.075,.036,.016),(.31,.165,.075)),((.05,.020,.012),(.20,.085,.045)),((.20,.095,.040),(.52,.30,.14)))));jw=mt(r.hue((.6,1.)),emit=1.4,coat=1.);k=r.p(('sword','sword','sabre','axe','hammer','spear','dagger','trident'))
    if k in('sword','dagger'):
        L=r.u(.95,1.25) if k=='sword' else r.u(.45,.7);W=r.u(.07,.16);tp=r.u(.15,.5);wv=r.u(0,.35) if r.y(.25) else 0;R=[(z,a*(1+wv*sin(z*16)),0,c*(1+wv*sin(z*16+.9)),h) for z,a,_,c,h in strB(L,W,.05,-.02,tp)];blade(T,R,m);hilt(T,f,g,0,r.u(.14,.30),r.u(-.10,.12),r.u(.045,.06))
        if r.y(.5):ball(T(V(0,-.07,-.06)),r.u(.04,.065),jw)
        if r.y(.3):tube('fl',T(np.array([(0,-.055,.02+L*.7*t) for t in lin(0,1,8)])),.012,f)
    elif k=='sabre':
        R=[];cv,W=r.u(.15,.5),r.u(.08,.15);L=r.u(1.,1.25)
        for t in lin(0,1,24):b_=-.03-cv*t**2;e=1 if t<.76 else max(.03,1-((t-.76)/.24)**1.6);R.append((-.02+L*t,b_,b_+.03*e,b_+W*(1+.35*sin(t*3))*e*1.3,1-.3*t))
        blade(T,[(z,-c,-b_,-a,h) for z,a,b_,c,h in R],m);hilt(T,f,g,0,r.u(.12,.2),.02)
    else:
        helve(T,-.98,.72 if k in('axe','hammer') else .62,r.u(.045,.07),w,r.u(0,.05),True,g)
        if k=='axe':axehead(T,.44,m,r.y(.45),r.u(.75,1.1),r.u(.02,.2))
        elif k=='hammer':s=r.u(.26,.40);h=r.u(.14,.2);slab(T,[(-s,.46-h),(s,.46-h),(s,.46+h),(-s,.46+h)],h*1.8,m,.04);[slab(T,[(x-.03,.45-h),(x+.03,.45-h),(x+.03,.47+h),(x-.03,.47+h)],h*1.95,f,.01) for x in(-s*.62,s*.62)]
        elif k=='spear':W=r.u(.10,.2);blade(T,[(.60+.62*t,-W*q,0,W*q,1) for t in lin(0,1,16) for q in [sin(min(1,t*2.2+.12)*pi/2)*(1-max(0,(t-.35)/.65)**1.5)+.02]],m);turned(T,[(.07,.48),(.09,.54),(.07,.62)],f);[rope([T(V(0,-.06,.52)),T(V(s*.12,-.08,.34)),T(V(s*.10,-.08,.10))],.022,cloth_(*gr),tw=4) for s in(-1,1)]
        else:
            for s in(-1,0,1):P=smooth([(0,0,.56),(s*.20,0,.66),(s*.22,0,.90),(s*.20,0,1.1)],12);limb('t',T(P),lin(.045,.026,12),m,12);blade(T,[(1.06+.16*t,s*.20-.07*(1-t),s*.20,s*.20+.07*(1-t),1-t*.8) for t in(0,.5,1)],m)
            turned(T,[(.07,.46),(.095,.52),(.07,.58)],f)
        if r.y(.4) and k!='trident':ball(T(V(0,-.17,.45)),.05,jw)
@kind('studio')
def potion(r):
    c=tuple(x*.8 for x in r.hue((.5,.9),(.7,1.)));k=r.p(('ball','cone','tall','gourd','square'));n=r.u(.10,.17);top=r.u(.55,.85)
    if k=='ball':pr=IC.rnd(r.u(.48,.64),-.30,n,top)
    elif k=='cone':w=r.u(.45,.66);pr=[(.001,-.84),(w*.95,-.84),(w,-.77),(w*.94,-.66),(n,.20),(n,top-.06),(n*1.4,top-.03),(n*1.4,top)]
    elif k=='tall':w=r.u(.24,.38);pr=[(.001,-.86),(w,-.86),(w*1.05,-.80),(w*1.05,.20),(w*.8,.36),(n,.46),(n,top-.06),(n*1.4,top-.03),(n*1.4,top)]
    elif k=='gourd':w=r.u(.42,.56);pr=[(.001,-.86)]+[(w*sin(a),-.42-w*.9*cos(a)) for a in lin(.3,2.3,12)]+[(w*.55*sin(a)+.02,.16-w*.55*cos(a)) for a in lin(.9,2.6,9)]+[(n,.46),(n,top-.03),(n*1.4,top)]
    else:w=r.u(.36,.5);pr=[(.001,-.84),(w,-.84),(w*1.03,-.78),(w*1.03,-.02),(w*.9,.14),(n,.30),(n,top-.06),(n*1.4,top-.03),(n*1.4,top)]
    IC.flask(pr,c,r.u(-.35,.05),cr=n*.95,tint=r.p(((.86,.94,.95),(.80,.92,.80),(.95,.88,.74),(.82,.84,.96))))
    R=max(x for x,_ in pr)
    if r.y(.5):ring(IC.T0,(0,0,top-.10),n*1.15,.022,mt((.24,.155,.07),(.60,.44,.24),30.),'z')
    if r.y(.45):
        z=-.42;rr=float(np.interp(z,[b for a,b in pr],[a for a,b in pr]));IC.label(IC.T0,rr*.5,.16,-rr*.90-.03,z);s=r.p(('heart','dot','x','star'));mm=mt(r.hue((.3,.6)));y=-rr*.90-.05
        if s=='heart':IC.heart(IC.T0,(0,z),.10,y,mm)
        elif s=='star':IC.spark((0,y,z),.13,mm,5)
        elif s=='x':[slab(turn(d,1.,0,z),[(-.022,-.11),(.022,-.11),(.022,.11),(-.022,.11)],.02,mm,.004,y) for d in(45,-45)]
        else:ball((0,y,z),.08,mm,(1,.3,1))
@kind('studio')
def fish(r):
    h=r.u(.10,.34);hp=r.u(.25,.5);P=[(0,.02,-.03),(.05,h*.5,-h*.5),(.18,h*.86,-h*.88),(hp,h,-h*r.u(.8,1.2)),(.66,h*.55,-h*.6),(.86,.05,-.05),(1,r.u(.03,.06),-.045)];b=tuple(x*r.u(.3,.9) for x in r.hue((.2,.7)));be=r.p(((.74,.73,.68),(.80,.66,.36),(.78,.50,.34),tuple(min(1,x*1.6+.2) for x in b)));q=np.random.default_rng(r.i(0,9999));S=q.uniform([.12,-.5],[.95,1.],(r.i(20,90),2));z=r.u(.003,.014);fr=r.u(18,62);pt=r.p(('none','spot','bar','line','mask'));f=dict(none=None,spot=lambda u,v:float(min((S[:,0]-u)**2*8+(S[:,1]-v)**2)<z),bar=lambda u,v:float(sin(u*fr+sin(v*6))>.45)*(v>-.4),line=lambda u,v:float(abs(v-.2+.1*sin(u*9))<.11),mask=lambda u,v:float(u<.20+.05*v))[pt];c2=r.p((tuple(x*.2 for x in b),r.hue((.5,.9)),(.85,.82,.74)))
    fi=[(r.u(.16,.32),r.u(.6,.8),1,r.u(.1,.34),r.u(0,.2)),(.55,.74,-1,r.u(.08,.26),.1)]
    if r.y(.4):fi.append((.28,.44,-1,r.u(.1,.3),.12))
    IB.fish(turn(r.u(-28,-4)),P,b,be,f,fi,col2=c2,bend=r.u(0,.16),tail=(r.u(.18,.42),r.u(.16,.44)),finc=r.p((None,c2,r.hue((.4,.8)))),eye_=r.p((True,(.80,.10,.05),(.10,.50,.40),(.85,.82,.70))),thick=r.u(.4,.75))
    if r.y(.12):p=smooth([(.78,-.05,.10),(.95,-.1,.45),(1.15,-.1,.30)],14);limb('lu',turn(-12)(p),lin(.022,.010,14),mt(b),8);ball(turn(-12)(p[-1]),.07,mt((.5,.95,.9),emit=4.))
@kind('studio')
def relic(r):
    T=turn(r.u(10,50));a=r.p(((.66,.62,.52),(.60,.46,.34),(.50,.55,.58),(.62,.40,.42),(.30,.36,.34)));b=tuple(x*.5 for x in r.hue((.2,.7)));g=mt(r.hue((.7,1.),(.5,.9)),emit=r.u(1.5,3.5));k=r.p(('whelk','nautilus','urchin','scallop','tusk','pearl'))
    if k=='whelk':F=lambda P:T(np.asarray(P)+V(0,0,-.35));E,c=IC.spiral(F,r.u(3.5,6),.34,r.u(.11,.19),r.u(.9,1.5),IC.shellmat(a,b,r.u(1,8)),1.0,180,sq=r.u(1.,1.4),rib=r.u(0,.05));grid('lip',np.array([c+(E-c)*q for q in(1.06,.85,.02)]),g if r.y(.5) else mt((.70,.30,.26),(.88,.50,.42),5.,.2,coat=1.),True,1);limb('t',T(np.array([(.10,-.02,-.60),(.08,-.02,-.92),(.0,-.02,-1.15)])),[.22,.11,.03],IC.shellmat(a,b),18)
    elif k=='nautilus':F=lambda P:(lambda Q:np.stack([Q[...,0],-Q[...,2],Q[...,1]],-1))(np.asarray(P));m=IC.shellmat(a,b,r.u(4,20));E,c=IC.spiral(F,r.u(2.5,4),.58,r.u(.14,.22),0,m,.55,170);grid('e',np.array([c+(E-c)*q for q in(1.,.8,.02)]),g,True,1)
    elif k=='urchin':
        m=mt(tuple(x*.5 for x in a),a,6.,.4,coat=.5);ball((0,0,0),.52,m,(1,.9,.85));q=np.random.default_rng(r.i(0,999));L=r.u(.15,.5);sm=mt(tuple(x*.4 for x in b),b,5.,.4,coat=.4)
        for i in range(150):z=1-2*(i+.5)/150;t=i*2.4;w=math.sqrt(1-z*z);d=V(cos(t)*w,sin(t)*w,z);limb('s',np.array([d*.48*V(1,.9,.85),d*(.5+L)*V(1,.9,.9)]),[.030,.004],sm,6)
        ball((0,-.46,.05),.10,g)
    elif k=='scallop':
        n=r.i(7,13);X=np.array([[(.9*t*sin(u),-.34*(1-t**2)*cos(u*.8)-.03*cos(u*n*2.2)*t,-.62+1.45*t*cos(u)*(1-.1*abs(u))) for u in lin(-1.05,1.05,90)] for t in lin(.03,1,20)]);grid('s',X,IC.shellmat(a,b),False,1,.04);slab(turn(0),[(-.34,-.70),(.34,-.70),(.22,-.50),(-.22,-.50)],.10,IC.shellmat(a,b),.03);ball((0,-.42,.06),.13,g)
    elif k=='tusk':q=lin(0,1,30);cv=r.u(.3,1.1);P=np.stack([cv*(q**2)-.4*cv,0*q,-.9+1.75*q],1);limb('t',T(P),.20*(1-q)**.7+.006,bone(),24);f=r.p((brass,storm,bronze))();[limb('b',T(P[i:i+3]),np.full(3,(.20*(1-q[i+1])**.7)*1.13),f,24) for i in(2,9,15)];[ball(T(P[i]+V(0,-.20*(1-q[i])**.7-.01,0)),.05,g) for i in(6,)]
    else:f=r.p((brass,storm,dull))();ball((0,0,0),.55,mt(tuple(x*.7 for x in r.hue((.5,1.),(.1,.5))),(.92,.90,.86),2.,.08,coat=1.,emit=r.u(0,.6)));[ring(turn(d),(0,0,0),.60,.035,f) for d in(0,)];[ring(turn(0),(0,0,0),.60,.035,f,x) for x in('x','z')];turned(turn(0),[(.08,.58),(.13,.64),(.13,.74),(.07,.78)],f);ring(turn(0),(0,0,.88),.10,.03,f)
# ---------- monsters: a body, a number of legs, a hide and a temper
@kind('field')
def monster(r):
    plan=r.p(('beast','beast','beast','crawler','serpent','blob','bird'));c1=tuple(x*r.u(.3,.8) for x in r.hue((.15,.55),(.25,.85)));c2=tuple(min(1,x*1.7+.10) for x in c1) if r.y(.6) else r.p(((.60,.52,.38),(.50,.20,.14),(.20,.34,.34)));dk=tuple(x*.35 for x in c1);skin=r.p(('fur','scale','slime','hide','hide'));K_=3.2
    parts=[];L=r.u(.45,.85);H_=r.u(.35,.8);B=r.u(.24,.40);hd=r.u(.16,.30);legs={'beast':4,'crawler':r.p((6,8)),'serpent':0,'blob':0,'bird':2}[plan];add=lambda f,c=c1,b_=.10:parts.append((f,c,b_))
    if plan in('beast','crawler','bird'):
        if plan=='crawler':H_=r.u(.22,.36)
        if plan=='bird':L*=.6;H_=r.u(.5,.9)
        add(ell((0,0,H_+.02),(B,L*.62,B*r.u(.8,1.1))),b_=.02);add(ell((0,L*.30,H_+.04),(B*r.u(.8,1.1),L*.34,B*.95)));add(ell((0,-.02,H_-B*.5),(B*.7,L*.5,B*.5)),c2,.10);nk=r.u(.05,.45) if plan!='crawler' else .05;hc=V(0,-L*.62-hd*.5-nk*.35,H_+nk+.06);add(cap((0,-L*.40,H_+.05),tuple(hc),B*.62,hd*.72),c1,.10)
    elif plan=='serpent':
        H_=.2;q=smooth([(.15,1.15,.12),(.55,.75,.13),(-.10,.35,.16),(-.45,-.05,.17),(.05,-.25,.24),(0,-.38,.62)],12);hc=q[-1]+V(0,-.16,.10)
        for i in range(11):a_=.06+.13*min(1,i/5);add(cap(tuple(q[i]),tuple(q[i+1]),a_,.06+.13*min(1,(i+1)/5)),c1,.03)
        add(cap(tuple(q[-1]),tuple(hc),.17,hd*.7),c1,.08)
    else:H_=.35;hc=V(0,-.30,.50);add(ell((0,0,.34),(.62,.56,.36)),b_=.02);add(ell((0,-.05,.55),(.42,.40,.34)),c1,.22);add(ell((0,0,.08),(.80,.72,.12)),c2,.16)
    if plan!='blob':add(ell(tuple(hc),(hd*r.u(.8,1.1),hd,hd*.85)),c1,.06);sn=r.u(.05,.40);add(cap(tuple(hc+V(0,-hd*.5,-.03)),tuple(hc+V(0,-hd*.7-sn,-.07)),hd*.62,hd*r.u(.28,.5)),c1,.06);mz=hc+V(0,-hd*.7-sn,-.07)
    else:sn=.1;mz=hc+V(0,-.16,-.10);hd=.34
    fee=[]
    for i in range(legs//2):
        y=lin(-L*.42,L*.45,max(2,legs//2))[i] if legs>2 else .04;sp=r.u(.0,.08) if plan=='beast' else r.u(.30,.5) if plan=='crawler' else .04;th=r.u(.07,.13) if plan!='crawler' else r.u(.035,.06)
        for s in(-1,1):
            k=(s*(B*.72+sp*.8),y+(.06 if i else -.04),H_*(.55 if plan!='crawler' else 1.5));f=(s*(B*.74+sp*1.5),y-.02,.05);add(cap((s*B*.55,y,H_-.02),k,th*1.5,th*1.05),c1,.08);add(cap(k,f,th,th*.72),c1,.03)
            if plan!='crawler':add(ell((f[0],f[1]-.06,.055),(th*1.1,th*1.6,.055)),dk,.04);fee+=[V(f[0]+t*th*.6,f[1]-.06-th*1.5,.045) for t in(-1,0,1)]
    if plan in('beast','bird') and r.y(.85):q=smooth([(0,L*.55,H_+.04),(0,L*.85,H_+r.u(-.1,.3)),(r.u(-.3,.3),L*1.05+.2,H_+r.u(-.25,.7))],7);[add(cap(tuple(q[i]),tuple(q[i+1]),.11-.014*i,.096-.014*i),c1,.04) for i in range(6)]
    mo=r.u(.3,1.);w=hd*.52;cut=[(ell(tuple(mz+V(0,.02,-.02)),(w*1.05,hd*.55+sn*.4,.018+.045*mo)),(.16,.014,.018),.015)];a=r.p(((.03,.012),(.022,.010)));st=r.u(8,24);md=r.p(('plain','stripe','spot'));S=np.random.default_rng(r.i(0,9999)).uniform(-1.2,1.2,(70,3))
    def paint(v,n,c):
        v=v*K_;k=np.zeros(len(v))
        if md=='stripe':k=(np.sin(v[:,1]*st+np.sin(v[:,2]*7)*1.2)>.45)*(v[:,2]>H_*.6)
        if md=='spot':
            for p in S:k=np.maximum(k,(((v-p*V(.8,1,.8)-V(0,0,H_))**2).sum(1)<.006))
        return c*(1-.60*k[:,None])
    mat=BT.skinmat('mn',dict(fur=.85,scale=.35,slime=.10,hide=.6)[skin],(-70,.010) if skin=='scale' else (30,.008),coat=dict(fur=0.,scale=.4,slime=1.,hide=.1)[skin]);o,v,n,c=clay_(parts,mat,paint,K_,cut)
    if skin=='fur':ln=r.u(.05,.14);BT.fur('mf',v*K_,n,c,26000,ln,lambda p,q:np.stack([0*p[:,0],1+0*p[:,0],-.5+0*p[:,0]],1),.0045,.10,3,lambda p:(p[:,2]>.10)&(np.linalg.norm(p-mz,axis=1)>hd*.45))
    ne=r.p((1,2,2,2,3,4,6));ic=r.p(((.85,.60,.05),(.80,.06,.03),(.15,.75,.45),(.55,.80,.95),(.95,.90,.80)));er=hd*(.34 if ne==1 else r.u(.15,.28) if ne<3 else .13)
    eb=hc+V(0,-hd*.72,hd*.40) if plan!='blob' else hc+V(0,-.24,.22)
    for i in range(ne):x=0 if ne==1 else (i-(ne-1)/2)*(hd*1.15/(ne-1)) if ne!=4 else (-1,1,-1,1)[i]*hd*.42;z=.0 if ne!=4 else (0,0,.1,.1)[i];eye(tuple(eb+V(x,abs(x)*.55,z)),er,ic,pupil=r.p(('round','bar')) if 0 else 'round',look=(x*.6,-1,-.1),white=ic if r.y(.5) else (.80,.77,.68),pr=.35,ir=.85)
    t=K.Lot(2);nt=r.i(5,11)
    for s in(-1,1):
        for i in range(nt):u=(i-(nt-1)/2)/(nt/2)*1.25;p=mz+V(sin(u)*w*.92,-cos(u)*(hd*.30)-.0,-.02+s*(.018+.040*mo));l_=hd*r.u(.14,.34)*(1.4 if abs(abs(u)-.7)<.25 and s>0 else 1);t.pole(p,p+V(0,-.01,-s*l_),hd*.050,.002,7)
    t.done('teeth',Kflat((.80,.75,.60),.3),0,True);hn=mt((.05,.035,.025),(.24,.17,.11),8.,.4,coat=.3) if r.y(.6) else bone()
    ht=r.p(('none','horn','ram','antler','ears','spike'))
    for s in(-1,1):
        p=hc+V(s*hd*.50,hd*.10,hd*.60)
        if ht=='horn':limb('h',smooth([p,p+V(s*.14,0,.14),p+V(s*.12,-.10,.36*r.u(.7,1.3))],12),lin(.055,.006,12),hn,12)
        elif ht=='ram':limb('h',np.array([p+V(s*(.05+.10*u),.13*sin(u*5.5)+.05,.13*cos(u*5.5)-.10) for u in lin(0,1,20)]),lin(.065,.010,20),hn,12)
        elif ht=='antler':
            q=smooth([p,p+V(s*.20,.05,.20),p+V(s*.28,0,.50)],10);limb('h',q,lin(.035,.012,10),hn,10);[limb('h2',np.array([q[i],q[i]+V(s*.12,-.08,.12)]),[.022,.006],hn,8) for i in(4,7)]
        elif ht=='ears':grid('e',np.array([[p+V(s*(.06+.24*u),.02*x,.10*u+x*.075*sin(u*pi*.9+.2)+.05) for x in(-1,0,1)] for u in lin(0,1,7)]),mt(dk,c1,8.,.8),False,1,.02)
    if ht=='spike' or r.y(.35):
        for i in range(r.i(4,9)):
            if plan=='serpent' or plan=='blob':break
            y=lin(-L*.45,L*.75,9)[i];zz=H_+B*.92*math.sqrt(max(.05,1-(y/(L*.85))**2));limb('sp',np.array([(0,y,zz-.05),(0,y+.06,zz+.24*sin((i+1)/10*pi))]),[.045,.004],hn,8)
    [limb('cl',np.array([p,p+V(0,-.055,-.03)]),[.018,.002],hn,8) for p in fee]
    if plan=='bird' or r.y(.08):
        fm=mt(dk,c2,9.,.7,st=(1,1,5.));Ls=r.u(.5,1.0)
        for s in(-1,1):
            for i in range(9):a_=-.5+.24*i;b_=V(s*B*.85,-.05+.035*i,H_+.10);d=V(s*cos(a_*.5),.25+.08*i,.75-.16*i);d/=np.linalg.norm(d);e=np.cross(d,V(s,0,0));e/=np.linalg.norm(e)+1e-6;grid('w',np.array([[b_+d*Ls*(1-.03*i)*u+e*.085*x*sin(u**.6*pi*.85+.25)+V(0,0,-.18*u*u) for x in(-1,0,1)] for u in lin(0,1,8)]),fm,False,1,.012)
    turnall(r.p((-.55,.55,-.75)))
def clay_(parts,m,paint,k,cut):
    q=[(lambda P,f=f:f(P*k+V(0,0,CZ))/k,c,b/k) for f,c,b in parts];u=[(lambda P,f=f:f(P*k+V(0,0,CZ))/k,c,b/k) for f,c,b in cut];o,v,n,c=BT.sculpt('mons',q,m,lambda v,n,c:paint(v+V(0,0,CZ/k),n,c),.0062,.40,u);o.scale=(k,k,k);o.location=(0,0,CZ);return o,v+V(0,0,CZ/k),n,c
CZ=.62
# ---------- people
@kind('field')
def person(r):
    import folk as F,bigfolk as G;W,H,M=F.W,F.H,F.M;sex=r.p(('male','female'));age=r.u(0,1);race=r.p(('caucasian','african','asian'),(4,3,3));fat=r.u(-.5,1) if r.y(.6) else 0.
    f=F.old(sex,race,age,fat);f=H.add(f,{'head/head-scale-horiz-incr':r.u(.2,.55),'head/head-scale-vert-incr':r.u(.15,.45),r.p(('head/head-round','head/head-oval')):r.u(0,.6),'nose/nose-scale-horiz-incr':r.u(0,.7),'nose/nose-volume-incr':r.u(0,.6)},F.LADY if sex=='female' else {'chin/chin-prominent-incr':r.u(0,.6)},F.b(r.p(('cheek/#-cheek-bones-incr','cheek/#-cheek-volume-incr')),r.u(.1,.7)))
    tone=dict(caucasian=[(1.06,.90,.84),(1.02,.80,.70),(.90,.70,.58)],african=[(.44,.30,.23),(.34,.22,.17),(.58,.40,.30)],asian=[(.98,.82,.66),(.84,.66,.50),(1.0,.86,.72)])[race];hc,gr=r.p((((.10,.055,.028),.1),((.020,.014,.010),.05),((.28,.12,.04),.1),((.42,.26,.09),.1),((.62,.60,.56),.95),((.24,.20,.17),.6)),(3,4,2,2,5*age+.1,3*age+.1))
    hats=dict(bare=W.bare,wrap=W.wrapcloth,bob=F.bobble,wide=F.bighat,knit=F.greyknit,tar=G.tarhat,cowl=G.cowl(*r.pal()));hk=r.p(hats,(5,2,2,2,2,1,1));hair=hk in('bare','wrap') and r.y(.5);ex=[]
    if not hair and hk!='cowl' and (sex=='female' or r.y(.5)):ex.append(F.swept(hc,L=.085));r.y(.6) and hk=='bare' and ex.append(F.bun(hc,.090,.070,r.u(.035,.055)))
    if sex=='male' and r.y(.55):l=r.u(.02,.07);ex.append(F.growth(9000,lambda x,y,z:F.lipz(x,y,z),F.tash,lambda x,y,z:l+0*x,r.i(1,99),150,r=.00013,name='tt',col=hc,grey=gr,curl=.3))
    if sex=='male' and r.y(.3):ex.append(F.growth(7000,F.jaw,F.down,lambda x,y,z:.02+0*x,r.i(1,99),0,r=.00011,name='bb',col=hc,grey=gr,curl=.5))
    dr=r.y(.45) if sex=='female' else r.y(.12);lk=dict(skirt=.84 if dr else r.u(.16,.45),gap=r.p((.015,.03,.10,.20)),leg=r.pal(),boot=r.p((PAL['brown'],PAL['black'],PAL['grey'])))
    if dr:lk|=dict(flare=r.u(1.4,1.9),dress=True)
    if r.y(.3):lk['apron']=r.p((PAL['cream'],PAL['brown'],PAL['sky']))
    w=dict(face=f,hat=hats[hk],tone=tuple(x*r.u(.96,1.03) for x in r.p(tone)),haircol=(hc,gr),browcol=tuple(x*.7 for x in hc),hair=hair,cloth=dict(coat=r.pal(),scarf=r.pal(),windm=r.pal()),cut=dict(open=-1.) if r.y(.3) else {},look=lk,sc=1.2,wide=1+.16*max(0,fat),hold=r.p((None,None,'lantern','cutlass','hammer')),mood=r.p(({},{'mouth-corner-puller':.5},{'mouth-compression':.3},{'mouth-depression':.3})))
    if not w['hold']:w.pop('hold')
    if ex:w['extra']=F.both_(*ex) if len(ex)>1 else ex[0]
    if r.y(.28):   # one of the animal people, in somebody else's clothes
        be=r.p(('skerry','cupping','clinker','bassett','herdwick','pike','tuppence'));o=W.CREW[be];w|=dict(beast=be,hz=o.get('hz',1.2),hat=W.bare,tone=o['tone'],hair=False);w.pop('extra',None)
        if 'tail' in o:w['tail']=o['tail']
    W.CREW['new']=w;p=F.standing('new',0);root,l=F.dress_up('new',p);root.scale=(w['wide']*1.,w['wide'],1.);root.rotation_euler=(0,0,r.p((.30,-.30,.0)));root.location=(0,0,l)
def make(k,n,path,fr=True):
    f,st=KINDS[k];K._M.clear();r=Rn(k,n);(studio(384,40) if st=='studio' else field());f(r);fit() if st=='studio' else fit3();bpy.context.scene.render.filepath=path;bpy.ops.render.render(write_still=True)
    q=Image.open(path).convert('RGBA');q=frame(q,256) if st=='studio' else q.resize((256,256),Image.LANCZOS);q.save(path[:-4]+'.webp',quality=86);os.remove(path)
if __name__=='__main__':
    import traceback
    jobs=[(x.split(':')[0],int(x.split(':')[1])) for x in A[1:]] if A[0]=='look' else [(A[1],int(A[2])+i) for i in range(int(A[3]))];out='/tmp/forge' if A[0]=='look' else A[0];os.makedirs(out,exist_ok=True)
    for k,n in jobs:
        t=time.time()
        try:make(k,n,f'{out}/{k}-{n}.png');print('made',k,n,f'{time.time()-t:.1f}',flush=True)
        except Exception:print('BAD',k,n,flush=True);traceback.print_exc(limit=-2)
    if A[0]=='look':
        C=8;o=Image.new('RGB',(C*220,-(-len(jobs)//C)*220),(74,84,46))
        for i,(k,n) in enumerate(jobs):
            if os.path.exists(f'{out}/{k}-{n}.webp'):q=Image.open(f'{out}/{k}-{n}.webp').resize((216,216));o.paste(q,(i%C*220,i//C*220),q)
        o.save('/tmp/fg.png')
