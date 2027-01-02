# every item picture, modelled.   python3 icons3d.py look|OUT NAME...   the frame runs from -1 to 1; x right, z up, y away from you
import sys,os,time
_a=sys.argv
from sprites import *;from beast import ell,cap,sculpt,eye,Kflat;from creatures import limb,smooth;import kit3d as K
from PIL import Image,ImageFilter
V=lambda *a:np.array(a,float);sin,cos,pi=math.sin,math.cos,math.pi;lin=np.linspace
# ---------- the studio
def studio(px=320,spp=48):
    s=view(px,px,px/2.,(0,0,0),spp,True);s.render.resolution_x=s.render.resolution_y=px;c=s.camera;c.location=(0,-12,0);c.rotation_euler=(pi/2,0,0);c.data.ortho_scale=2.;c.data.clip_end=60
    s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG';s.cycles.max_bounces=10;s.cycles.transmission_bounces=8;s.view_settings.exposure=-.22
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes['Background'];n.inputs[0].default_value=(.34,.40,.50,1);n.inputs[1].default_value=.42
    def ar(p,e,sz,col,sy=None):
        l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=sz;l.color=col
        if sy:l.shape='RECTANGLE';l.size_y=sy
        o=link(bpy.data.objects.new('a',l));o.location=p;o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler()
    ar((-4.,-5.,5.),620,2.2,(1.,.90,.76));ar((4.5,-4.,-.5),110,4.,(.60,.76,1.));ar((3.,4.,4.),520,2.,(.75,.86,1.));ar((-3.5,3.5,-2.),180,2.,(1.,.70,.45));ar((0,-7,1.),60,3.,(1.,.96,.9));return s
# ---------- stuff things are made of
def mt(a,b=None,sc=5.,rough=.6,met=0.,bump=.012,coat=0.,st=None,rot=0.,lo=.34,hi=.66,d=8,emit=0.,sheen=0.,sub=0.):
    m=NT('mt');b=b or a;P=m.obj()
    if st:mp=m.n('Mapping');mp.vector_type='TEXTURE';mp.inputs['Scale'].default_value=tuple(1/x for x in st);mp.inputs['Rotation'].default_value=(0,rot,0);m.l(P,mp.inputs[0]);P=mp.outputs[0]
    n=m.noise(sc,d,.66,P);c=m.mix(m.ramp(n,lo,hi),a,b);k=dict(Base_Color=c,Roughness=rough,Metallic=met,Normal=m.bump(n,bump,.8))
    if coat:k|=dict(Coat_Weight=coat,Coat_Roughness=.08)
    if sheen:k|=dict(Sheen_Weight=sheen)
    if sub:k|=dict(Subsurface_Weight=sub,Subsurface_Scale=.08)
    if emit:k|=dict(Emission_Color=c,Emission_Strength=emit*(.42 if max(a)-min(a)>.25 else .6))
    m.set(**k);return m.m
def metal_(c,r=.24,dirt=.35,sc=5.):
    m=NT('met');P=m.obj();n=m.noise(sc,9,.7,P);t=m.ramp(n,.50,.74);f=m.noise(sc*9,5,.7,P);m.set(Base_Color=m.mix(m.math('MULTIPLY',t,dirt),c,tuple(x*.22 for x in c)),Metallic=1.,Roughness=m.math('ADD',r,m.math('MULTIPLY',t,.28)),Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',f,.3)),.008,.7));return m.m
steel=lambda r=.22:metal_((.66,.68,.71),r);dull=lambda:metal_((.20,.21,.24),.42,.6);bronze=lambda:metal_((.78,.36,.15),.27,.45);brass=lambda:metal_((.86,.58,.19),.24,.35);storm=lambda:metal_((.30,.58,.68),.20,.30)
wood_=lambda a=(.075,.036,.016),b=(.31,.165,.075),rot=pi*.23,sc=5.:mt(a,b,sc,.55,0,.02,.12,(3.2,3.2,.35),rot)
hide=lambda a=(.090,.035,.014),b=(.27,.115,.045):mt(a,b,9.,.55,0,.02,.15)
cloth_=lambda a,b:mt(a,b,26.,.95,0,.012,sheen=.4)
bone=lambda:mt((.50,.42,.29),(.82,.76,.62),5.,.45,0,.015,.15,sub=.1)
def glass(c,r=.03):m=NT('gl');m.set(Base_Color=c,Roughness=r,Transmission_Weight=1.,IOR=1.35);return m.m
# ---------- shapes
def turn(deg=0,s=1.,x=0.,z=0.,y=0.):
    a=deg*pi/180;c,d=cos(a),sin(a)
    def T(P):P=np.asarray(P,float)*s;return np.stack([P[...,0]*c+P[...,2]*d+x,P[...,1]+y,-P[...,0]*d+P[...,2]*c+z],-1)
    return T
def rodd(T,a,b,r,m,r1=None,k=20):return limb('rod',T(np.stack([V(*a)+(V(*b)-V(*a))*t for t in lin(0,1,6)])),lin(r,r if r1 is None else r1,6),m,k) and [ball(T(p),q,m,(1,.999,1)) for p,q in((V(*a),r),(V(*b),r if r1 is None else r1))]
def ball(c,r,m,sq=(1,1,1),seg=28):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=tuple(map(float,c)),segments=seg,ring_count=seg//2);o=bpy.context.object;o.scale=sq;bpy.ops.object.shade_smooth();o.data.materials.append(m);return o
def slab(T,out,th,m,bev=.02,y=0.):
    """a flat shape with thickness and a worn edge"""
    n=len(out);p=[(x,y-th/2,z) for x,z in out]+[(x,y+th/2,z) for x,z in out];o=mesh('slab',T(np.array(p)).tolist(),[list(range(n))[::-1],list(range(n,2*n))]+[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)],m,False);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE';return o
def blade(T,rows,m,th=.05,fl=True):
    """rows: (z, back edge, ridge, cutting edge). ground to a ridge on both sides"""
    X=np.array([[(a,0,z),(r,-th*w,z),(r+(b_-r)*.45,-th*.62*w,z),(b_,0,z),(r+(b_-r)*.45,th*.62*w,z),(r,th*w,z)] for z,a,r,b_,w in rows]);o=grid('blade',T(X),m,True);o.data.polygons.foreach_set('use_smooth',[not fl]*len(o.data.polygons));return o
def wrap(T,z0,z1,r,m,n=7,th=.018):
    t=lin(0,1,n*16);return tube('wrap',T(np.stack([r*np.cos(t*n*2*pi),r*np.sin(t*n*2*pi),z0+(z1-z0)*t],1)),th,m)
def rope(P,r,m=None,k=3,tw=9.):
    """three strands laid round each other"""
    m=m or mt((.22,.14,.065),(.56,.41,.22),30.,.9,0,.01);P=smooth(P,int(60*max(1,tw/9)));T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=np.cross(T[0],[.13,1.,.2]);U=[];W=[]
    for t in T:u=u-t*(u@t);u/=np.linalg.norm(u);U.append(u);W.append(np.cross(t,u))
    U,W=np.array(U),np.array(W);q=lin(0,1,len(P))[:,None]*tw*2*pi
    for j in range(k):a=q+j*2*pi/k;tube('strand',P+(U*np.cos(a)+W*np.sin(a))*r*.52,r*.60,m)
def turned(T,pr,m,k=48):
    """spun on a lathe. pr: (radius, height)"""
    a=np.linspace(0,2*pi,k,endpoint=False);return grid('turned',T(np.array([[(r*sin(t),-r*cos(t),z) for t in a] for r,z in pr])),m,True,1)
def ring(T,c,R,r,m,ax='y',n=48,sq=1.):a=np.linspace(0,2*pi,n,endpoint=False);return tube('ring',T(np.array([(c[0]+R*cos(t),c[1],c[2]+R*sq*sin(t)) if ax=='y' else ((c[0]+R*cos(t),c[1]+R*sin(t),c[2]) if ax=='z' else (c[0],c[1]+R*cos(t),c[2]+R*sin(t))) for t in a])),r,m,True)
def helve(T,z0,z1,r=.065,a=None,bend=.05,grip=True,g=None):
    """a tool's handle, swollen at the foot"""
    q=lin(0,1,18);P=np.stack([bend*np.sin(q*5.2),0*q,z0+(z1-z0)*q],1);limb('helve',T(P),r*(1.0+.38*np.exp(-(q/.06)**2)-.10*np.sin(q*3)),a or wood_(),20,1.);ball(T(P[0]),r*1.36,a or wood_());ball(T(P[-1]),r*.9,a or wood_())
    if grip:wrap(T,z0+.16,z0+.60,r*1.10,g or hide(),8,.026)
J={}
def icon(f):J[f.__name__.rstrip('_')]=f;return f
def axehead(T,z,m,two=False,s=1.,big=.0):
    for sg in((1,-1) if two else (1,)):
        R=[]
        for t in lin(0,1,12):x=.06+.50*s*t;h=.13+(.26+big)*t**1.7;R.append((x,h*1.02+.03*t,-h*1.0-(.10+big*.6)*t**2,.085*(1-t)+.006))
        X=np.array([[(sg*x,-w,z+u),(sg*x,-w,z+(u+d)/2),(sg*x,-w,z+d),(sg*x,w,z+d),(sg*x,w,z+(u+d)/2),(sg*x,w,z+u)] for x,u,d,w in R]+[[(sg*(.06+.50*s+.07*(1-((k-1)/1.)**2)),y,z+zz) for k,(y,zz) in enumerate(((0,R[-1][1]+.02),(0,(R[-1][1]+R[-1][2])/2),(0,R[-1][2]-.02)))]+[(sg*(.06+.50*s+.07*(1-((k-1)/1.)**2)),y,z+zz) for k,(y,zz) in enumerate(((0,R[-1][2]-.02),(0,(R[-1][1]+R[-1][2])/2),(0,R[-1][1]+.02)))]]);grid('axe',T(X),m,True,1)
    slab(T,[(-.13,z-.14),(.13,z-.14),(.13,z+.14),(-.13,z+.14)],.24,m,.03)
def pickhead(T,z,m,c):
    for s in(-1,1):q=lin(0,1,16);limb('pk',T(np.stack([s*.74*q,0*q,z+.06-.34*q**2],1)),.088*(1-.90*q**1.4)+.004,m,10,1.);
    slab(T,[(-.14,z-.13),(.14,z-.13),(.12,z+.17),(-.12,z+.17)],.26,c,.035)
A45=45
@icon
def axe():T=turn(40);helve(T,-.98,.78,.072,grip=False);axehead(turn(40,1.,.05,.02),.46,metal_((.42,.27,.17),.40,.5),False,1.05,.06);rope([T(V(-.12,-.13,.30)),T(V(.13,-.15,.42)),T(V(-.02,-.17,.52)),T(V(-.13,-.14,.62)),T(V(.12,-.13,.60))],.034,tw=8)
@icon
def iaxe():T=turn(40);helve(T,-.98,.80,.070);axehead(T,.46,steel(),False,1.1,.10);ring(T,(0,0,.28),.085,.022,brass(),'z')
@icon
def saxe():T=turn(40);helve(T,-.98,.80,.070,wood_((.05,.020,.012),(.24,.10,.05)),g=cloth_((.02,.05,.13),(.06,.13,.30)));axehead(T,.44,storm(),True,.98,.14);ball(T(V(0,-.15,.44)),.055,mt((.10,.75,.95),emit=1.2,coat=1.));turned(T,[(.001,1.04),(.05,.92),(.075,.80)],storm())
@icon
def pick():T=turn(40);helve(T,-.98,.68,.072,grip=False);pickhead(T,.55,metal_((.42,.27,.17),.40,.5),metal_((.42,.27,.17),.40,.5));rope([T(V(-.13,-.16,.36)),T(V(.13,-.17,.44)),T(V(-.13,-.16,.50)),T(V(.13,-.16,.38))],.030,tw=8)
@icon
def ipick():T=turn(40);helve(T,-.98,.68,.070);pickhead(T,.55,steel(),brass())
@icon
def spick():T=turn(40);helve(T,-.98,.68,.070,wood_((.05,.020,.012),(.24,.10,.05)),g=cloth_((.02,.05,.13),(.06,.13,.30)));pickhead(T,.55,storm(),metal_((.16,.30,.40),.3));ball(T(V(0,-.16,.56)),.055,mt((.10,.75,.95),emit=1.2,coat=1.))
@icon
def spade():T=turn(40);helve(T,-.80,.30,.062,grip=False);limb('t',T(np.array([(-.24,0,-.86),(0,0,-.84),(.24,0,-.86)])),[.062,.07,.062],wood_(),16);[ball(T(V(s*.24,0,-.86)),.064,wood_()) for s in(-1,1)];turned(T,[(.082,.12),(.085,.36),(.07,.40)],dull());X=np.array([[(x*w*(.27 if t<.55 else .27*math.sqrt(max(0,1-((t-.55)/.45)**2))+.004),-.10*(1-x*x)*(1-t*.5)+.05,.34+.64*t) for x,w in zip(lin(-1,1,13),[1]*13)] for t in lin(0,1,20)]);grid('spade',T(X),steel(),False,1,.03)
@icon
def rod():
    T=turn(34,1.,-.10,-.02);q=lin(0,1,24);P=np.stack([.02+.44*q**3.2,0*q,-.92+1.86*q-.16*q**4],1);limb('rod',T(P),.050*(1-.80*q),wood_((.07,.030,.012),(.30,.14,.055),-.6),14);limb('grip',T(P[:6]*[1,1,1]),np.full(6,.066),mt((.28,.16,.07),(.52,.34,.17),22.,.9),16);ball(T(P[0]),.072,brass())
    for i in(8,13,18,22):ring(T,P[i],.05*(1-.02*i)+.02,.010,brass())
    c=V(.14,-.06,-.40);ring(T,c,.135,.030,brass());ring(T,c,.085,.055,mt((.62,.55,.40),(.85,.80,.66),40.,.8));ball(T(c),.05,brass());tube('h',T(np.array([c+V(0,-.08,0),c+V(.15,-.10,.09)])),.018,brass());ball(T(c+V(.15,-.12,.09)),.036,wood_())
    e=T(P[-1]);ln=mt((.80,.82,.84),rough=.3);b=V(e[0]+.03,-.03,e[2]-.80);tube('line',np.array([e,(e+b)/2+V(.02,0,0),b+V(0,0,.12)]),.0075,ln);ball(b,.105,mt((.70,.06,.035),rough=.25,coat=1.),(1,1,1.12));ball(b+V(0,-.012,-.030),.106,mt((.85,.83,.77),rough=.25,coat=1.),(1,1,.85));hk=b+V(0,0,-.12);tube('hook',np.array([hk,hk+V(0,0,-.20)]+[hk+V(.075-.075*cos(a),0,-.20-.085*sin(a)) for a in lin(0,pi*.95,14)]),.014,steel());tube('barb',np.array([hk+V(.15,0,-.19),hk+V(.115,0,-.23)]),.012,steel())
def hilt(T,m,gr,z=0.,w=.24,drop=0.,r=.052):q=lin(0,1,12);rodd(T,(0,0,-.44+z),(0,0,-.08+z),r,gr);wrap(T,-.42+z,-.10+z,r*1.05,gr,8,.020);limb('guard',T(np.stack([lin(-w,w,15),0*lin(0,1,15),z-.06-drop*lin(-1,1,15)**2],1)),.044+.022*np.abs(lin(-1,1,15))**3,m,16);ball(T(V(0,0,-.50+z)),.078,m,(1,1,.9))
def strB(L=1.15,w=.105,th=.050,z0=-.04,tip=.24):return [(z0+L*t,-w*k,0,w*k,1) for t in lin(0,1,18) for k in [(1-.06*sin(t*3)) if t<1-tip else max(.02,(1-((t-1+tip)/tip)**1.7))]]
@icon
def sword():T=turn(42,1.02,-.05,-.05);blade(T,strB(1.0,.135,.05,-.02,.36),bronze());hilt(T,bronze(),hide(),0,.21,.03,.056)
@icon
def ssword():T=turn(42,1.02,-.05,-.05);blade(T,strB(1.14,.105,.05),storm());hilt(T,brass(),cloth_((.02,.05,.13),(.06,.13,.30)),0,.25,-.06);ball(T(V(0,-.06,-.06)),.055,mt((.10,.75,.95),emit=1.2,coat=1.));tube('fl',T(np.array([(0,-.056,.02+.9*t) for t in lin(0,1,8)])),.012,storm())
@icon
def isword():
    T=turn(40,1.04,-.02,-.08);R=[]
    for t in lin(0,1,24):b_=-.05-.30*t**2.1;w=.125+.045*sin(t*2.9);k=1 if t<.78 else max(.03,1-((t-.78)/.22)**1.6);R.append((-.02+1.16*t,b_*1.,b_+.035*k,b_+w*1.45*k,1-.3*t))
    blade(T,[(z,-c,-b_,-a,w) for z,a,b_,c,w in R],steel(),.05);m=brass();rodd(T,(0,0,-.40),(0,0,-.06),.052,hide((.03,.020,.016),(.10,.06,.045)));wrap(T,-.38,-.10,.055,brass(),7,.010);ball(T(V(0,0,-.46)),.072,m);X=np.array([[((.075+.13*sin(a))*(1),.18*cos(b_)*-1*sin(a*.5+.6)*.9,-.04-.40*(a/pi)+.02) for b_ in lin(-.9,.9,9)] for a in lin(.05,pi*.97,18)]);grid('bowl',T(X),m,False,1,.022);limb('q',T(np.stack([lin(-.19,.16,10),0*lin(0,1,10),-.05+.03*lin(-1,1,10)],1)),.030+.016*np.abs(lin(-1,1,10))**2,m,14);ball(T(V(-.20,0,-.08)),.045,m)
@icon
def knife():
    for i,(d,x,z,y) in enumerate(((-24,-.50,.04,.10),(24,.50,.04,.10),(0,0,0,-.08))):
        T=turn(d,.92,x,z,y);blade(T,[(.02+.86*t,-.13*k,0,.13*k,1) for t in lin(0,1,16) for k in [(.78+.5*sin(t*1.9)*1.) if t<.45 else max(.02,1.16*(1-((t-.45)/.55)**1.25))]],steel(),.05);rodd(T,(0,0,-.56),(0,0,-.02),.055,cloth_((.20,.020,.018),(.50,.060,.045)));wrap(T,-.54,-.06,.058,cloth_((.20,.020,.018),(.50,.060,.045)),9,.020);ring(T,(0,0,-.70),.095,.030,dull());turned(T,[(.07,-.04),(.085,0),(.07,.05)],brass())
def bowstave(T,R,m,g,s=1.,horn=None,recurve=.10):
    a=lin(-1,1,41);x=.44*(1-np.abs(a)**2)*s-recurve*np.exp(-((np.abs(a)-1)/.13)**2)*-1;P=np.stack([x-.18,0*a,a*.94],1);limb('stave',T(P),R*(1-.58*np.abs(a)**2),m,18,.8);n=mt((.80,.78,.70),rough=.5);tube('str',T(np.array([P[0]+V(-.01,0,.02),P[-1]+V(-.01,0,-.02)])),.0085,n);wrap(turn(0),0,.0,.0,g,1) if 0 else None;Q=P[16:25];limb('gp',T(Q),np.full(9,R*1.18),g,18,.8)
    for i in(0,-1):limb('nock',T(np.array([P[i]*.97,P[i]*1.0+V(.02,0,.03*np.sign(P[i][2]))])),[R*.52,R*.34],horn or bone(),12)
    for k in(9,31):limb('bd',T(P[k-1:k+2]),np.full(3,R*.98),g,16,.8)
    return P
def arrow1(T,z0=-.95,z1=.95,hd=None,fl=((.72,.68,.58),(.55,.07,.05)),r=.022):
    rodd(T,(0,0,z0),(0,0,z1-.12),r,wood_(*K.PALE));blade(T,[(z1-.26+.30*t,-.085*k,0,.085*k,1) for t,k in zip(lin(0,1,8),(.35,1.05,1.0,.85,.65,.45,.22,.02))],hd or steel(),.030)
    for i,a in enumerate((0,2.1,-2.1)):
        c,d=cos(a),sin(a);m=mt(tuple(x*.72 for x in fl[i>0]),fl[i>0],20.,.8,st=(1,1,9));X=np.array([[(c*(r+.105*w*sin(min(1,t*1.5)*1.57)*(1-max(0,t-.82)*3.)),d*(r+.105*w*sin(min(1,t*1.5)*1.57)*(1-max(0,t-.82)*3.)),z0+.36-.34*t-.05*w) for w in(0,.5,1)] for t in lin(0,1,10)]);grid('fletch',T(X),m,False,1,.008)
@icon
def bow():T=turn(38,1.,.10,-.10);bowstave(T,.062,wood_((.085,.030,.014),(.34,.125,.055),-.7),hide());arrow1(turn(52,.98,.02,.0,-.09))
@icon
def ybow():T=turn(38,1.,.10,-.10);bowstave(T,.070,wood_((.13,.030,.016),(.46,.145,.065),-.7),cloth_((.02,.05,.13),(.06,.13,.30)),1.12,brass(),.16)
@icon
def arrow():
    for d,x,y in((28,-.03,.10),(56,.03,.06),(42,0,-.05)):arrow1(turn(d,.98,x,0,y))
    T=turn(42);rope([T(V(-.16,-.10,-.02)),T(V(.16,-.14,.03)),T(V(-.16,-.13,.06)),T(V(.16,-.10,.10))],.030,tw=7)
@icon
def bolt():
    for i in range(4):T=turn((i-1.5)*4,.95,(i-1.5)*.38,0,.05*(i%2));arrow1(T,-.90,.98,dull(),((.62,.36,.11),(.62,.36,.11)),.034)
    X=turn(0);slab(X,[(-.86,-.10),(.86,-.10),(.88,.16),(-.88,.16)],.20,hide(),.04,-.03);[tube('st',X(np.array([(x,-.145,z) for x in lin(-.82,.82,30)])),.008,mt((.66,.52,.30))) for z in(-.055,.115)];slab(X,[(-.13,-.06),(.13,-.06),(.13,.12),(-.13,.12)],.05,brass(),.02,-.15)
@icon
def xbow():
    T=turn(42,1.,0,0);w=wood_();slab(T,[(-.10,-.98),(.10,-.98),(.14,-.72),(.085,-.42),(.075,.62),(-.075,.62),(-.085,-.42),(-.14,-.72)],.19,w,.035);a=lin(-1,1,31);P=np.stack([a*.80,0*a-.03,.62-.34*np.abs(a)**1.9],1);limb('prod',T(P),.060*(1-.45*np.abs(a)),steel(),14,.7);n=mt((.80,.78,.70));tube('s',T(np.array([P[0],(0,-.14,-.02),P[-1]])),.012,n);arrow1(turn(42,.80,.02,.02,-.14),-.10,1.05,dull(),((.62,.36,.11),)*2,.03);slab(T,[(-.10,-.10),(.10,-.10),(.10,.06),(-.10,.06)],.27,brass(),.03);ring(T,(0,0,.80),.12,.028,dull());rope([T(V(-.10,-.10,.54)),T(V(.11,-.14,.64)),T(V(-.11,-.14,.64)),T(V(.10,-.10,.54))],.028,tw=7);tube('tr',T(np.array([(.08,0,-.20),(.17,0,-.28),(.14,0,-.42)])),.022,dull())
@icon
def pistol():
    T=turn(0);f=lambda P:turn(-32,1.04,.02,.05)(P);w=wood_((.10,.030,.014),(.36,.125,.055),.55);st=steel(.28);b_=brass();P=smooth([(-.86,0,-.70),(-.70,0,-.42),(-.50,0,-.14),(-.24,0,.0),(.20,0,.03),(.66,0,.03)],26);q=lin(0,1,26);limb('stock',f(P),np.interp(q,[0,.1,.3,.5,.7,1],[.135,.12,.115,.115,.085,.065]),w,20,.85);ball(f(P[0]+V(-.02,0,-.03)),.155,b_)
    limb('barrel',f(np.stack([lin(-.22,.98,14),0*q[:14],0*q[:14]+.135],1)),np.interp(lin(0,1,14),[0,.1,.9,.93,1],[.090,.082,.066,.082,.082]),st,22);ball(f(V(.985,0,.135)),.052,Kflat((.01,.01,.01)));tube('ram',f(np.array([(.0,0,-.045),(.86,0,-.02)])),.018,w);[ring(f,(x,0,.05),.10,.020,b_,'x') for x in(.28,.62)];slab(f,[(-.46,-.05),(-.10,-.05),(-.08,.11),(-.42,.13)],.25,st,.03);limb('cock',f(np.array([(-.36,-.14,.04),(-.47,-.14,.20),(-.38,-.14,.33),(-.27,-.14,.32)])),[.040,.036,.034,.05],st,12);slab(f,[(-.17,.10),(-.11,.10),(-.13,.33),(-.19,.31)],.10,st,.01,-.13);tube('gd',f(np.array([(-.44+.17*(1-cos(a)),0,-.16-.17*sin(a)) for a in lin(0,pi,16)])),.022,b_);tube('tg',f(np.array([(-.27,0,-.12),(-.29,0,-.20),(-.25,0,-.26)])),.018,st)
@icon
def shot():
    h=hide((.10,.040,.016),(.32,.14,.055));T=turn(-14,1.02,-.26,.10);a=np.linspace(0,2*pi,64,endpoint=False);pr=[(.001,-.66),(.30,-.64),(.47,-.46),(.52,-.18),(.42,.12),(.24,.30),(.17,.36),(.20,.44),(.31,.58),(.33,.62),(.26,.60)];grid('pouch',T(np.array([[(r*sin(t)*(1+.035*sin(t*9+z*4)*(z>-.3)),-r*cos(t)*.72*(1+.035*sin(t*9+z*4)),z+.02*sin(t*5)*(z>.4)) for t in a] for r,z in pr])),h,True,1);[ring(T,(0,0,z),.19,.028,mt((.35,.22,.10),(.60,.44,.24),30.),'z') for z in(.34,.39)];rope([T(V(.16,-.15,.36)),T(V(.26,-.22,.18)),T(V(.20,-.36,.02))],.022,tw=5);m=metal_((.30,.31,.34),.30,.4);r=.155
    for x,y,z in((.16,-.55,-.78),(.46,-.55,-.78),(.77,-.50,-.78),(.30,-.30,-.78),(.62,-.28,-.78),(.31,-.46,-.53),(.61,-.44,-.53),(.46,-.42,-.28)):ball((x,y,z),r,m)
@icon
def quiver():
    T=turn(16,.98,-.02,-.10);h=hide();a=np.linspace(0,2*pi,48,endpoint=False);turned(T,[(.001,-.92),(.22,-.92),(.25,-.84),(.30,.0),(.34,.44),(.345,.50),(.30,.50),(.28,.2)],h);b_=hide((.045,.018,.008),(.14,.055,.022));[turned(T,[(r,z-.07),(r+.03,z-.05),(r+.03,z+.05),(r,z+.07)],b_) for r,z in((.243,-.80),(.30,-.02),(.338,.44))];slab(T,[(-.09,-.11),(.09,-.11),(.09,.07),(-.09,.07)],.05,brass(),.02,-.345)
    for i,(x,y,d) in enumerate(((-.19,.02,-7),(-.06,-.12,-2),(.09,.0,3),(.19,-.08,9),(.02,.14,1))):
        t=turn(16+d*.7,.98,.14+x*.8,.34+.05*sin(i*2),y);arrow1(lambda P,t=t:t(np.asarray(P)*[1.3,1.3,-.74]),-.95,.2,fl=(((.72,.68,.58),(.55,.07,.05)) if i%2 else ((.55,.07,.05),(.75,.71,.60))),r=.026)
    limb('strap',T(smooth([(-.33,0,.36),(-.66,-.05,.10),(-.66,-.05,-.50),(-.25,0,-.74)],24)),np.full(24,.045),b_,12,.5)
@icon
def key():
    T=turn(40,1.02,0,0);m=steel(.25);b_=brass();rodd(T,(0,0,-.30),(0,0,.90),.060,m);slab(T,[(.04,.50),(.36,.50),(.36,.60),(.25,.60),(.25,.67),(.36,.67),(.36,.84),(.04,.84)],.09,m,.015);turned(T,[(.06,-.34),(.11,-.32),(.11,-.24),(.075,-.20),(.09,-.15),(.06,-.12)],b_);[ring(T,(x,0,z),.145,.050,b_) for x,z in((0,-.80),(-.17,-.53),(.17,-.53))];tube('rb',T(smooth([(0,-.06,-.80),(.10,-.12,-1.0),(.34,-.10,-.98),(.50,-.06,-.80)],24)),.030,cloth_((.28,.02,.02),(.58,.06,.045)))
@icon
def nails():
    for d,x,y in((-20,-.44,.06),(20,.46,.06),(2,0,-.08)):T=turn(d,.98,x,.02,y);m=dull();X=np.array([[(a*w,b_*w,z) for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))] for z,w in((-.92,.006),(-.5,.055),(.2,.085),(.62,.095))]);grid('nail',T(X),m,True).data.polygons.foreach_set('use_smooth',[False]*12);X=np.array([[(a*w,b_*w,z) for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))] for z,w in((.60,.10),(.64,.21),(.72,.21),(.84,.09),(.86,.001))]);grid('hd',T(X),m,True).data.polygons.foreach_set('use_smooth',[False]*16)
@icon
def anchor():
    T=turn(-12,1.0,0,-.02);m=metal_((.17,.19,.23),.40,.5);rodd(T,(0,0,-.78),(0,0,.58),.075,m);ring(T,(0,0,.74),.15,.045,m);limb('stock',T(np.stack([lin(-.46,.46,9),0*lin(0,1,9),0*lin(0,1,9)+.44],1)),.06+.02*np.abs(lin(-1,1,9)),wood_(rot=pi/2),14);a=lin(pi*1.06,pi*1.94,30);limb('arms',T(np.stack([.70*np.cos(a),0*a,-.20+.66*np.sin(a)],1)),.085-.035*np.abs(lin(-1,1,30)),m,16)
    for s in(-1,1):slab(T,[(s*.46,-.44),(s*.80,-.02),(s*.90,-.48),(s*.70,-.62)][::s],.08,m,.02)
    rope([T(V(.0,-.06,.90)),T(V(.22,-.16,.62)),T(V(-.10,-.18,.30)),T(V(-.16,.10,.10)),T(V(.14,-.16,-.06)),T(V(.16,.08,-.30)),T(V(-.16,-.16,-.44)),T(V(-.34,-.14,-.86))],.055,tw=24)
@icon
def wheel():
    T=turn(8);w=wood_((.09,.032,.014),(.34,.14,.06),0);b_=brass()
    for R,r in((.60,.085),(.44,.030)):ring(T,(0,0,0),R,r,w if r>.05 else b_,n=72)
    for i in range(8):
        a=i*pi/4;d=V(cos(a),0,sin(a));t=lin(0,1,16);limb('sp',T(np.array([d*(.10+.84*q) for q in t])),np.interp(t,[0,.25,.5,.66,.74,.86,1],[.05,.06,.045,.055,.040,.062,.030]),w,14);ball(T(d*.94),.036,w);ball(T(d*.60+V(0,-.085,0)),.028,b_)
    turned(lambda P:T(np.asarray(P)[...,[0,2,1]]*[1,-1,1]),[(.001,.16),(.09,.15),(.16,.09),(.19,.02),(.19,-.06)],b_)
@icon
def compass():
    b_=brass();F=lambda P:np.asarray(P)[...,[0,2,1]]*[1,-1,1]+V(0,0,-.10);turned(F,[(.001,-.12),(.76,-.12),(.84,-.05),(.84,.08),(.78,.13),(.70,.11),(.69,.02),(.68,.0),(.001,.0)],b_,72);f=mt((.66,.57,.40),(.86,.80,.65),7.,.8);turned(F,[(.001,.015),(.68,.012)],f,64);N=Kflat((.045,.032,.025))
    for i in range(32):a=i*pi/16;r=.55 if i%4 else .50;tube('tk',np.array([(cos(a)*q,-.022,sin(a)*q-.10) for q in(r,.63)]),.009 if i%4 else .016,N)
    for i in range(8):
        a=i*pi/4+pi/2;L=.46 if i%2==0 else .28;d=V(cos(a),0,sin(a));e=V(-sin(a),0,cos(a))
        for s,m in((1,N),(-1,mt((.50,.32,.13),(.70,.48,.22)))):o=mesh('rose',[V(0,-.022,-.10)+x for x in(V(0,0,0),d*L,(d+e*s)*.085)],[[0,1,2]],m,False)
    T=turn(32,1.,0,-.10,-.06)
    for s,m in((1,mt((.62,.045,.03),rough=.3,coat=1.)),(-1,steel())):blade(T,[(s*q*.56,-.075*(1-q)-.002,0,.075*(1-q)+.002,1-.7*q) for q in lin(0,1,8)],m,.03)
    ball((0,-.10,-.10),.05,b_);turned(turn(0),[(.07,.72),(.10,.76),(.10,.84),(.06,.88)],b_);ring(turn(0),(0,0,.90),.085,.026,b_)
@icon
def round_():
    m=metal_((.085,.09,.10),.33,.5,3.);r=.40;[ball((x,y,z),r,m,seg=48) for x,y,z in((-.42,-.05,-.42),(.42,-.05,-.42),(0,-.15,.27),(0,.5,-.42))];w=wood_(rot=pi/2);[slab(turn(0),[(-.94,z-.06),(.94,z-.06),(.94,z+.06),(-.94,z+.06)],.16,w,.02,y) for z,y in((-.88,-.30),(-.88,.10),(-.76,-.12))]
# ---------- take the picture
def frame(im,px=160):
    """down to size, a hair of dark round the edge so it reads on any board, and a soft shadow"""
    im=im.resize((px,px),Image.LANCZOS);a=np.asarray(im).astype(float)/255;al=a[...,3];from scipy.ndimage import maximum_filter,gaussian_filter as G,shift;o=np.clip(G(maximum_filter(al,3),.7),0,1)*.85;sh=G(shift(al,(4,3)),3.0)*.45;ba=1-(1-o)*(1-sh);A=al+ba*(1-al);rgb=np.where(A[...,None]>0,(a[...,:3]*al[...,None]+np.array((.055,.040,.032))*(ba*(1-al))[...,None])/np.maximum(A,1e-4)[...,None],0);return Image.fromarray((np.clip(np.dstack([rgb,A]),0,1)*255).astype('u1'))
def fit(fill=.935):
    """move the camera so the thing fills its frame"""
    dg=bpy.context.evaluated_depsgraph_get();lo,hi=V(9,9),V(-9,-9)
    for o in bpy.context.scene.objects:
        if o.type not in('MESH','CURVE','CURVES') or o.name.startswith('_'):continue
        e=o.evaluated_get(dg)
        if o.type=='CURVES':P=np.array([tuple(p.position) for p in e.data.points])
        else:
            me=e.to_mesh();P=np.zeros(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',P);P=P.reshape(-1,3);e.to_mesh_clear()
        if not len(P):continue
        M=np.array(o.matrix_world);P=P@M[:3,:3].T+M[:3,3];lo=np.minimum(lo,P[:,[0,2]].min(0));hi=np.maximum(hi,P[:,[0,2]].max(0))
    c=bpy.context.scene.camera;c.location.x,c.location.z=(lo+hi)/2;c.data.ortho_scale=max(hi-lo)/fill
def take(n,path):K._M.clear();studio();J[n]();fit();bpy.context.scene.render.filepath=path;bpy.ops.render.render(write_still=True)
