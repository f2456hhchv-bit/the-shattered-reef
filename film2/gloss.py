# the new look: bright, glossy, chunky. shell land, yolk, turquoise sea, big-headed people.
from wild import *
from icons3d import mt,lin,smooth
from icons3d_c import ell,cap
import beast;from creatures import limb
from scipy.ndimage import gaussian_filter as GF,distance_transform_edt as EDT
pi,cos,sin=math.pi,math.cos,math.sin;V=lambda *a:np.array(a,float)
def clay(parts,m,paint=None,cut=(),k=2.6,at=(0,0,0),res=.0052,name='clay'):
    q=[(lambda P,f=f:f(P*k)/k,c,b/k) for f,c,b in parts];u=[(lambda P,f=f:f(P*k)/k,c,b/k) for f,c,b in cut];o=beast.sculpt(name,q,m,(lambda v,n,c:paint(v*k,n,c)) if paint else None,res,.36,u)[0];o.scale=(k,)*3;o.location=at;return o
def shiny(name,rough=.30,coat=.55,sss=.18,bump=(26,.0015)):
    """painted vinyl: the colour stays clean, the light does the work"""
    m=NT(name);a=m.n('Attribute');a.attribute_name='col';c=a.outputs['Color'];n=m.noise(5,4,.6);c=m.mix(m.ramp(n,.30,.75),m.mix(.16,c,(.0,.0,.0)),c);m.set(Base_Color=c,Roughness=rough,Coat_Weight=coat,Coat_Roughness=.10,Subsurface_Weight=sss,Subsurface_Scale=.03,Normal=m.bump(m.noise(bump[0],5,.6),bump[1],.6));return m.m
def orb(c,r,m,sq=(1,1,1),seg=24):bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=c,segments=seg,ring_count=seg//2);o=bpy.context.object;o.scale=(r*sq[0],r*sq[1],r*sq[2]);bpy.ops.object.shade_smooth();o.data.materials.append(m);return o
SKIN=(.80,.43,.25);SHIRT=(.86,.80,.68)
def body(H_,vest,trou,sash,hand,long=0,strap=False,skin=SKIN,hip=0):
    """boots to neck. H_ is where the head sits"""
    zc=.50;CR=(.70,.62,.48);L=lambda f:(lambda P:f(P+V(0,0,zc)));B=(.155,.070,.032);P=[]
    for s in(-1,1):P+=[(L(cap((s*.100,.012,.09),(s*.100,.012,.20),.070,.080)),B,.01),(L(ell((s*.108,-.055,.060),(.082,.135,.064))),B,.04),(L(lambda p,s=s:np.maximum(cap((s*.100,.012,.16),(s*.100,.012,.26),.096,.100)(p),np.abs(p[...,2]-.215)-.022)),(.27,.13,.060),.006),(L(cap((s*.100,.01,.26),(s*.078,0,.45),.078,.096)),trou,.008)]
    P+=[(L(ell((0,0,.49),(.168,.128,.100))),trou,.03),(L(ell((0,0,.67),(.185,.135,.185))),SHIRT,.012),(L(cap((0,0,.80),(0,0,.90),.075,.075)),skin,.02)]
    vs=lambda p:np.maximum(ell((0,.012,.665),(.212,.158,.205))(p),(.50-.16*long)-p[...,2])
    P+=[(L(vs),vest,.006)]
    if long:P+=[(L(lambda p:np.maximum(np.maximum(ell((0,.02,.44),(.235,.185,.30))(p),p[...,2]-.56),.26-p[...,2])),vest,.02)]
    for s in(-1,1):
        h=hip and s<0;el=(s*.34,.03,.60) if h else (s*.305,-.01,.60);hd=(s*.215,-.13,.53) if h else (s*.315,-.07,.45)
        P+=[(L(cap((s*.175,0,.775),el,.078,.070)),SHIRT,.018),(L(cap(el,(np.array(el)*.45+np.array(hd)*.55),.070,.080)),SHIRT,.02),(L(ell(tuple(np.array(el)*.30+np.array(hd)*.70),(.062,.062,.045))),(.70,.62,.48),.01),(L(ell(hd,(.055,.055,.062))),hand,.012),(L(cap(hd,(hd[0]-s*.045,hd[1]-.035,hd[2]+.015),.024,.020)),hand,.012)]
    cut=[(L(lambda p:np.maximum(np.maximum(np.abs(p[...,0])-(.030+.33*np.clip(p[...,2]-.60,0,1)),p[...,1]+.118),.30-p[...,2])),SHIRT,.006)]
    def paint(v,n,c):   # a fold or two, darker where cloth tucks in
        z=v[:,2]+zc;f=1-.22*np.clip(np.sin(z*52+np.abs(v[:,0])*26+v[:,1]*9)-.35,0,1)*((z>.26)&(z<.88));t=np.exp(-((z-.60)/.05)**2)*.10;return c*(f-t)[:,None]
    clay(P,shiny('cloth',.42,.25,.05),paint,cut,at=(0,0,zc));br=mt((.11,.045,.018),(.28,.125,.055),8.,.35,coat=.5);g=metal('gold',(.95,.62,.16),.18)
    a=lin(0,2*pi,50)[:-1];E=-.004 if not long else .022;sa=mt(tuple(x*.55 for x in sash),sash,7.,.45,coat=.2)
    for z,r,m in((.515,.021,sa),(.538,.021,sa),(.562,.019,sa),(.540,.017,br)):tube('belt',np.array([((.190+E+.010*(m is br))*cos(t),(.143+E+.012*(m is br))*sin(t),z+.010*sin(t)*(m is br)) for t in a]),r,m,True)
    q=.040;y=-.178-E;tube('bk',np.array([(-q,y,.540-q),(q,y,.540-q),(q,y,.540+q),(-q,y,.540+q)]),.011,g,True)
    for s in((1,) if not long else (1,-1)):grid('tail',np.array([[(s*(.125+.05*u)+.035*v,-.135-E-.02*sin(u*3),.535-.20*u-.02*v) for v in lin(-1,1,6)] for u in lin(0,1,10)]),sa,False,1,.014)
    for s in(-1,1):[orb((s*.085,-.140-.012*(z<.7),z),.014,g,(1,.6,1),12) for z in(.64,.71,.78)]
    for s in(-1,1):tube('st',np.array([(s*.104+.082*cos(t),-.02+.092*sin(t),.125+.01*sin(t)) for t in a]),.011,br,True);tube('b2',np.array([(s*.108-.024,-.122,.105),(s*.108+.024,-.122,.105),(s*.108+.024,-.118,.147),(s*.108-.024,-.118,.147)]),.007,g,True)
    if strap:tube('sp',smooth([(-.16,-.085,.82),(-.05,-.170,.70),(.09,-.178,.58)],20),.020,br)
def eyes(x,y,z,s=1.,iris=(.16,.07,.025),tilt=0,lid=None):
    w=mt((.94,.93,.90),rough=.12,coat=1.);k=mt((.006,.005,.006),rough=.06,coat=1.);i_=mt(tuple(c*.4 for c in iris),iris,4.,.10,coat=1.);h=mt((1.,1.,1.),emit=4.)
    for sg in(-1,1):
        orb((sg*x,y,z),.070*s,w,(.90,.52,1.10));orb((sg*x-sg*.008,y-.022*s,z-.002),.046*s,i_,(1,.45,1.12));orb((sg*x-sg*.008,y-.031*s,z-.002),.029*s,k,(1,.45,1.15));orb((sg*x-sg*.008+.016*s,y-.046*s,z+.024*s),.0115*s,h,(1,.5,1),10);orb((sg*x-sg*.008-.014*s,y-.044*s,z-.020*s),.006*s,h,(1,.5,1),8)
def boyhead(z=0.):
    P=[(ell((0,0,0),(.262,.245,.245)),SKIN,.01),(ell((0,-.05,-.095),(.195,.185,.145)),SKIN,.07)]+[(ell((s*.262,.005,-.035),(.045,.050,.068)),SKIN,.02) for s in(-1,1)]+[(ell((0,-.262,-.062),(.030,.034,.026)),(.84,.40,.24),.022)]
    def paint(v,n,c):b=sum(np.exp(-(((v[:,0]-s*.145)/.060)**2+((v[:,2]+.095)/.042)**2))*(v[:,1]<-.1) for s in(-1,1));return c*(1-.38*b[:,None])+np.array((.90,.20,.13))*(.38*b[:,None])
    clay(P,shiny('skin',.34,.35,.30),paint,at=(0,0,z));eyes(.100,-.188,z-.012,1.06);br=mt((.10,.035,.012),(.28,.115,.045),9.,.4,coat=.5)
    for s in(-1,1):limb('bw',np.array([(s*.062,-.226,z+.140),(s*.110,-.217,z+.156),(s*.158,-.190,z+.138)]),[.008,.014,.006],mt((.20,.080,.028),(.34,.145,.055),9.,.4,coat=.4),10)
    tube('mo',np.array([(x+.006,-.2335+1.1*x*x,z-.136+7.*x*x) for x in lin(-.044,.050,16)]),.0070,mt((.30,.045,.035),rough=.4));r=np.random.default_rng(7);h=(.27,.110,.038);Q=[(ell((0,.045,.075),(.270,.255,.205)),h,.01)];C0=V(0,.03,.045);RR=V(.262,.250,.232)
    def lock(a,e0,e1,w,fl,tw):
        nonlocal Q;c=tuple(np.array(h)*r.uniform(.80,1.45));n=6;pt=[]
        for t in lin(0,1,n):e=e0+(e1-e0)*t;az=a+tw*t*t;pt.append(C0+V(cos(az)*cos(e),sin(az)*cos(e),sin(e))*RR*(1.02+fl*t**2.6)+V(0,0,.05*fl*t**3))
        W_=[w*.75,w,w,w*.82,w*.52,w*.12];f=[cap(tuple(pt[i]),tuple(pt[i+1]),W_[i],W_[i+1]) for i in range(n-1)];Q.append((lambda P,f=f:np.minimum.reduce([g(P) for g in f]),c,.010))
    for i in range(13):a=i/13*2*pi+.2;fr=-sin(a);lock(a,.95,.42 if fr>.55 else -.18+r.uniform(-.1,.1),.078,.20,.45*(1 if i%2 else -.6))
    for i in range(11):a=i/11*2*pi+.5;fr=-sin(a);lock(a,1.35,.66 if fr>.55 else .30+r.uniform(-.1,.1),.080,.26,.6*(1 if i%2 else -.5))
    for i in range(5):lock(i*1.257+.3,1.50,.95,.072,.34,.8)
    clay(Q,shiny('hair',.32,.55,.05,(50,.003)),at=(0,0,z))
def frill(p,d,L,m,m2):
    """one gill: a stalk with soft fringe either side"""
    d=V(*d)/np.linalg.norm(d);t=lin(0,1,16);P=np.stack([np.array(p)+d*L*u+V(0,0,.10*L*sin(u*2.6)) for u in t]);limb('gl',P,lin(.042,.016,16),m,12);e=np.cross(d,[0,1,0]);e/=np.linalg.norm(e)
    for i in range(3,16):
        for s in(-1,1):b=P[i];k=.085*(1-.35*(i/15));q=lin(0,1,5);limb('fr',np.stack([b+(e*s*.8+d*.55)*k*u+V(0,-.012,0)*u for u in q]),lin(.015,.006,5),m2,7)
Pk=(.93,.36,.42);O=(.90,.225,.030)
SHUT=[False]
def axohead(z=0.):
    if SHUT[0]:[tube('ld',np.array([(s*.150+.045*sin(t),-.232,z+.040-.022*cos(t)) for t in lin(-1.3,1.3,12)]),.0075,mt((.45,.05,.09))) for s in(-1,1)]
    P=[(ell((0,0,.02),(.298,.240,.225)),Pk,.01),(ell((0,-.060,-.070),(.262,.205,.150)),(.97,.50,.54),.08)]
    def paint(v,n,c):b=sum(np.exp(-(((v[:,0]-s*.205)/.055)**2+((v[:,2]+.050)/.040)**2))*(v[:,1]<-.05) for s in(-1,1));return c*(1-.55*b[:,None])+np.array((.95,.13,.20))*(.55*b[:,None])
    clay(P,shiny('axo',.22,.8,.35),paint,at=(0,0,z));k=mt((.010,.006,.010),rough=.04,coat=1.);h=mt((1.,1.,1.),emit=4.)
    for s in((-1,1) if not SHUT[0] else ()):orb((s*.150,-.212,z+.030),.050,k,(.95,.55,1.15));orb((s*.150+.016,-.240,z+.053),.015,h,(1,.5,1),10);orb((s*.150-.014,-.240,z+.008),.008,h,(1,.5,1),8)
    tube('mo',np.array([(x,-.262+.9*x*x,z-.092+1.6*x*x) for x in lin(-.095,.095,18)]),.0075,mt((.45,.05,.09)));[orb((s*.020,-.268,z-.032),.006,mt((.5,.1,.14)),seg=8) for s in(-1,1)]
    m=mt((.80,.20,.28),(.95,.38,.45),6.,.25,coat=.7);m2=mt((.72,.045,.12),(.95,.14,.24),8.,.3,coat=.6)
    for s in(-1,1):
        for (x,zz),d,L in(((.225,.135),(.62,.10,.78),.245),((.285,.045),(1.,.10,.22),.265),((.265,-.055),(.92,.10,-.32),.215)):frill((s*x,.02,z+zz),(s*d[0],d[1],d[2]),L,m,m2)
def tricorn(z,s=1.,c=((.022,.018,.022),(.075,.060,.062))):
    """a black felt hat: three sides rolled up, gold along the edge"""
    f=mt(*c,16.,.55,coat=.2,sheen=.4);g=metal('trim',(.95,.64,.18),.22);A=lin(0,2*pi,97)[:-1];R=lambda a:.400-.040*cos(3*(a-pi/2));up=lambda a:.155*(.5-.5*cos(3*(a+pi/2)))**1.0;X=[]
    for q in lin(0,1,16):X.append([((.205+(R(a)-.205)*q*(1-.30*q*up(a)/.155))*cos(a)*s,(.195+(R(a)-.195)*q*(1-.30*q*up(a)/.155))*sin(a)*s,z+(q**1.8)*up(a)*s-.030*sin(q*pi)*s) for a in A])
    X=np.array(X);grid('brim',X,f,True,1,.022);tube('tr',X[-1],.014*s,g,True);grid('cr',np.array([[(r_*cos(a)*s,r_*.95*sin(a)*s,z+h*s) for a in A] for r_,h in((.208,-.02),(.212,.06),(.200,.13),(.160,.185),(.08,.205),(.002,.21))]),f,True,1)
    tube('bn',np.array([(.216*cos(a)*s,.206*sin(a)*s,z+.030*s) for a in A]),.016*s,g,True)
def octohead(z=0.):
    P=[(ell((0,.01,.06),(.242,.232,.262)),O,.01),(ell((0,-.04,-.09),(.215,.195,.120)),O,.06)]+[(ell((s*.104,-.186,.012),(.094,.070,.100)),(.95,.34,.06),.03) for s in(-1,1)]
    def paint(v,n,c):q=np.sin(v[:,0]*41+1)*np.sin(v[:,2]*37)*np.sin(v[:,1]*39+2);b=np.clip((q-.42)*5,0,1)*(v[:,2]>.02);return c*(1-.45*b[:,None])+np.array((.60,.06,.010))*(.45*b[:,None])
    clay(P,shiny('octo',.20,.8,.30),paint,at=(0,0,z));eyes(.104,-.236,z+.012,1.10,(.62,.30,.03));m=mt((.78,.145,.016),(.96,.32,.055),7.,.2,coat=.8);sk=mt((.98,.60,.34),rough=.3,coat=.5)
    for i in range(9):
        u=(i-4)/4;x0=u*.185;y0=-.200+.11*u*u;t=lin(0,1,26);L=.34-.06*abs(u)+.03*(i%2);cu=(1 if u>0 else -1 if u<0 else .4)*(1+.3*(i%3));P=np.stack([x0*(1+.5*t)+.075*np.sin(t*3.2)*cu*t+.055*cu*np.clip(t-.72,0,1)*3.2*np.cos((t-.72)*9),y0-.055*np.sin(t*2.6)+.01*t,z-.118-L*t+.20*np.clip(t-.70,0,1)**1.3],1);limb('tt',P,.050*(1-t)**.75+.010,m,16)
        [orb(tuple(P[j]+V(.0,-.045*(1-t[j])**.75-.008,0)),.014*(1-.5*t[j]),sk,(1,.5,1),10) for j in range(6,24,4)]
    for s in(-1,1):t=lin(0,1,26);P=np.stack([s*(.20+.26*t-.10*t**3+.05*np.sin(t*7)),.02-.05*t,z-.08-.17*np.sin(t*2.6)+.17*t**2],1);limb('tt',P,.046*(1-t)**.7+.010,m,16)
    tricorn(z+.205,.84)
def stand(f,x,y,rz=0,z=0,s=1.):
    """put a figure down"""
    had=set(bpy.data.objects);f();q=link(bpy.data.objects.new('fig',None));bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-had-{q}:
        if o.parent is None:o.parent=q
    q.location=(x,y,z);q.rotation_euler=(0,0,rz);q.scale=(s,)*3;return q
def plant(x,y,z,s,sd,n=11):
    """fat glossy leaves with a pale rib"""
    r=np.random.default_rng(sd);m=NT('leafy');a=m.n('Attribute');a.attribute_name='uvl';i_=m.n('NewGeometry').outputs['Random Per Island'];c=m.mix(i_,(.055,.26,.020),(.19,.50,.035));m.set(Base_Color=c,Roughness=.20,Coat_Weight=.8,Subsurface_Weight=.25,Subsurface_Scale=.04);rb=mt((.42,.68,.12),rough=.25,coat=.6)
    for i in range(n):
        q=i/n;a=i*2.4+r.normal(0,.2);up=1.25-.95*q;L=s*(1.0-.35*q)*r.uniform(.85,1.1);d=V(cos(a)*cos(up),sin(a)*cos(up),sin(up));e=V(-sin(a),cos(a),0);n_=np.cross(d,e);b=V(x,y,z)+V(cos(a),sin(a),0)*.06*s;X=[]
        for u in lin(0,1,18):w=.20*s*(sin(min(1,u*1.02)**.72*pi))**.85+.006;p=b+d*L*u-V(0,0,1)*(.34*L*q+.12*L)*u**2.4;X.append([p+e*w*v-n_*(.35*w*(1-v*v))*-1+n_*.02*sin(u*26)*abs(v)*s for v in lin(-1,1,9)])
        X=np.array(X);grid('lf',X,m.m,False,1,.016*s);tube('rb',X[:,4]+n_*-.006+V(0,0,.008*s),.0085*s,rb)
def mound(x,y,z,s):orb((x,y,z),s,mt((.16,.30,.020),(.42,.58,.050),9.,.55,bump=.05,coat=.2),(1,.9,.22),40)
def shrub(x,y,z,s,sd=3):
    r=np.random.default_rng(sd);n=1500;i=np.arange(n)+.5;ph=np.arccos(1-i/n*1.04);th=i*2.39996;P=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)*.82],1)*s*.93;orb((x,y,z),s*.90,mt((.020,.10,.010),rough=.8),(1,1,.82));m=NT('sl');g=m.n('NewGeometry').outputs['Random Per Island'];m.set(Base_Color=m.mix(g,(.050,.25,.016),(.17,.46,.030)),Roughness=.22,Coat_Weight=.7,Subsurface_Weight=.2,Subsurface_Scale=.03);L=K.Lot(1)
    for p in P:
        N_=p/np.linalg.norm(p);dn=V(0,0,-1)-N_*(-N_[2]);dn=dn/(np.linalg.norm(dn)+1e-6);dn=dn+r.normal(0,.35,3);d=dn*.75+N_*.55;d/=np.linalg.norm(d);e=np.cross(d,N_);e/=np.linalg.norm(e)+1e-6;l=.19*s*r.uniform(.8,1.15);L.grid(np.array([[p+V(x,y,z)+d*l*u+e*v*.060*s*sin(min(1,u+.03)**.8*pi)+N_*.022*s*(1-abs(v))*sin(u*pi) for v in(-1,0,1)] for u in lin(0,1,6)]))
    L.done('sl',m.m,0,True);w=mt((.95,.94,.88),rough=.3,coat=.5);y_=mt((1.,.62,.03),rough=.25,coat=.6)
    for a,e in((-1.9,.95),(-1.2,.55),(-2.5,.45),(-.7,1.05)):
        N_=V(cos(a)*cos(e),sin(a)*cos(e),sin(e));c=V(x,y,z)+N_*s*V(1.02,1.02,.90);e1=np.cross(N_,[0,0,1]);e1/=np.linalg.norm(e1);e2=np.cross(N_,e1);[grid('pt',np.array([[c+(e1*cos(t)+e2*sin(t))*.16*s*u+(-e1*sin(t)+e2*cos(t))*.060*s*v*sin(min(1,u+.05)*2.7)+N_*.025*s for v in(-1,-.5,0,.5,1)] for u in lin(0,1,7)]),w,False,1,.012*s) for t in lin(0,2*pi,6)[:-1]];orb(tuple(c+N_*.035*s),.042*s,y_)

def boy():body(.9,(.46,.045,.028),(.075,.130,.235),(.62,.040,.030),SKIN);boyhead(1.155)
def axolotl():body(.9,(.060,.125,.255),(.085,.115,.165),(.60,.035,.035),Pk,strap=True,skin=Pk,hip=1);axohead(1.145)
def octopus():body(.9,(.030,.130,.115),(.065,.060,.065),(.24,.050,.030),O,long=1,skin=O);octohead(1.15)
