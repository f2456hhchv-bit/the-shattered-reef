# parts for toy-bright buildings: fat rounded walls, scalloped tiles, painted wood, flower boxes. fronts face -y
from gloss import *;import kit3d as K,gprops as GP;from gbeasts import limb as rl;from mathutils import Matrix
rot=rig.rot
def pm(a,b,rough=.35,coat=.5,sc=4.,bump=.006,st=None,emit=0.):
    """paint that differs a little from one piece to the next"""
    m=NT('pm');g=m.n('NewGeometry').outputs['Random Per Island'];P=m.obj()
    if st:mp=m.n('Mapping');mp.inputs['Scale'].default_value=st;m.l(P,mp.inputs[0]);P=mp.outputs[0]
    n=m.noise(sc,6,.6,P);c=m.mix(g,a,b);c=m.mix(m.math('MULTIPLY',m.ramp(n,.35,.70),.30),c,tuple(x*.62 for x in a));k=dict(Base_Color=c,Roughness=rough,Coat_Weight=coat,Coat_Roughness=.10,Normal=m.bump(n,bump,.7))
    if emit:k|=dict(Emission_Color=c,Emission_Strength=emit)
    m.set(**k);return m.m
STUC=lambda c,k=.84:mt(tuple(x*k for x in c),c,1.6,.38,coat=.45,bump=.008);WHITE=lambda:mt((.88,.88,.86),(1.,1.,.98),3.,.28,coat=.7,bump=.003);WOOD=GP.wd;GOLD=GP.GOLD;IRON=GP.IRON
STONE=lambda a=(.66,.58,.50),b=(.95,.88,.76):pm(a,b,.42,.35,5.,.012)
BRICK=lambda a=(.66,.22,.11),b=(.93,.44,.25):pm(a,b,.38,.45,6.,.010)
TILE=lambda a,b:pm(a,b,.24,.9,5.,.004)
CORAL=((.80,.17,.085),(1.,.36,.20));SLATE=((.10,.24,.44),(.24,.46,.70));TEAL=((.02,.34,.36),(.08,.58,.56));MOSS=((.16,.36,.08),(.36,.58,.15));PLUM=((.30,.08,.28),(.52,.20,.46));THATCH=((.80,.50,.11),(1.,.76,.30));SAND=((.84,.55,.26),(1.,.76,.44))
def rbox(c,h,m,R=None,b=.05,seg=4):
    """a box with soft corners"""
    b=min(b,min(h)*.85);v=K.CUBE*np.array(h);o=mesh('rb',v.tolist(),K.CF.tolist(),m,True);M=np.eye(4);M[:3,:3]=np.eye(3) if R is None else R;M[:3,3]=c;o.matrix_world=Matrix(M.tolist());q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=seg;q.limit_method='NONE';q.harden_normals=False;w=o.modifiers.new('w','WEIGHTED_NORMAL');w.keep_sharp=False;return o
class At:
    """a place on a wall: x along it, y in towards the room, z up"""
    def __init__(s,c,a=0.):s.c=V(*c);s.R=K.rz(a);s.a=a
    def __call__(s,*p):return s.c+s.R@V(*p)
    def go(s,*p,a=0.):return At(s(*p),s.a+a)
    def box(s,c,h,m,R=None,b=.03):return rbox(s(*c),h,m,s.R if R is None else s.R@R,b)
    def lb(s,L,c,h,R=None,j=0.):L.box(s(*c),h,s.R if R is None else s.R@R,j)
def solid(pts,d,m,b=.04,name='sol'):
    """an outline in x,z pushed back d in y, edges rounded. pts run anticlockwise seen from the front"""
    n=len(pts);v=[(x,0,z) for x,z in pts]+[(x,d,z) for x,z in pts];o=mesh(name,v,[list(range(n)),list(range(n,2*n))[::-1]]+[[i+n,(i+1)%n+n,(i+1)%n,i] for i in range(n)][::1],m,True);q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=3;q.limit_method='ANGLE';q.angle_limit=.6;o.modifiers.new('w','WEIGHTED_NORMAL');return o
def put(o,at,y=0.,x=0.,z=0.):
    M=np.eye(4);M[:3,:3]=at.R;M[:3,3]=at(x,y,z);o.matrix_world=Matrix(M.tolist());return o
def tongue(L,c,R,w,l,t=.030,n=5):
    """one roof tile, round at its lower end. local x across, y up the slope, z out of the roof"""
    o=[(w*cos(a),-l*.5+w*.75*sin(a)+w*.0) for a in lin(-pi,0,n+1)]+[(w,l*.5),(-w,l*.5)];k=len(o);P=np.array([(x,y,t) for x,y in o]+[(x*1.0,y,-t*.4) for x,y in o]);L.add(P@np.asarray(R).T+np.asarray(c,float),[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],P)
def slope(L,p0,ex,ey,W,H,tw=.135,rl_=.24,seed=1,keep=None,lift=.10):
    """tiles over a flat slope. p0: middle of the eave; ex along the eave, ey up the slope; W half width, H length. keep(x,y) says whether a tile belongs"""
    r=np.random.default_rng(seed);ex=nz(V(*ex));ey=nz(V(*ey));ez=np.cross(ex,ey);R=np.stack([ex,ey,ez],1)@rot((1,0,0),-lift);rows=max(1,round(H/rl_));rl_=H/rows;n=max(1,round(W/tw));tw=W/n
    for i in range(rows):
        for j in range(n+(i%2)):
            x=-W+(j*2+1-(i%2))*tw;ww=tw
            if i%2 and j in(0,n):ww=tw*.5;x+=tw*.5*(1 if j==0 else -1)
            y=(i+.5)*rl_
            if keep and not keep(x,y):continue
            tongue(L,V(*p0)+ex*x+ey*(y-.02)+ez*(.045+r.normal(0,.004)),R@K.rz(r.normal(0,.025)),ww*.97,rl_*1.35)
def nz(v):v=np.asarray(v,float);return v/(np.linalg.norm(v)+1e-9)
def ridge(a,b,m,r=.085):
    a,b=V(*a),V(*b);n=max(2,round(np.linalg.norm(b-a)/.28));[rl('rg',np.array([a+(b-a)*(i/n),a+(b-a)*((i+1.04)/n)]),[r,r*1.06],m,14) for i in range(n)]
def gable(at,hx,hy,z,rise,tm,wm,ov=.24,bm=None,side=True,seed=1):
    """a tiled roof with its ridge running back from the front (gable towards you) when side is False, else along x. walls under it get their points"""
    bm=bm or WHITE();A=at if not side else at.go(0,0,0,a=pi/2);W,D=(hx,hy) if not side else (hy,hx)      # in A: gable ends at y=-D and +D, eaves at x=+-W
    e=ov*.8;k=rise/W;zr=z+rise;sl=math.hypot(W+e,(W+e)*k);L=K.Lot(seed)
    put(solid([(-W,z-.02),(W,z-.02),(0,zr-.02)],2*D,wm,.02),A,-D)
    for s in(-1,1):p0=A(s*(W+e),0,z-e*k+.02);slope(L,p0,A.R@V(0,s,0),A.R@V(-s*1,0,k),D+ov,sl,seed=seed+s+1);rbox(A(s*(W+e)/2,0,(z-e*k+zr)/2-.015),(sl/2,D+ov-.02,.035),bm,A.R@rot((0,1,0),s*math.atan(k)),.02)
    L.done('roof',tm,.014);ridge(A(0,-D-ov-.02,zr+.075),A(0,D+ov+.02,zr+.075),tm)
    for y in(-D-ov-.01,D+ov+.01):
        for s in(-1,1):a,b=A(s*(W+e+.03),y,z-e*k-.01),A(0,y,zr+.03);rl('bg',np.array([a,a+(b-a)*.5,b]),[.062,.062,.062],bm,12)
    return zr
def hip(at,hx,hy,z,rise,tm,ov=.24,bm=None,seed=1,top=.0):
    """a roof sloping on all four sides, to a ridge along x"""
    bm=bm or WHITE();X,Y=hx+ov,hy+ov;L=K.Lot(seed);rx=max(top,X-Y);zr=z+rise
    for s,w0,w1,d,ex,ey0 in((-1,X,rx,Y,(1,0,0),0),(1,X,rx,Y,(-1,0,0),0)):sl=math.hypot(d,rise);p0=at(0,s*d,z);slope(L,p0,at.R@V(-s,0,0),at.R@V(0,-s*d,rise),w0,sl,seed=seed+s,keep=lambda x,y:abs(x)<w0+(w1-w0)*(y-.06)/sl+.02)
    for s in(-1,1):d=X-rx;sl=math.hypot(d,rise);slope(L,at(s*X,0,z),at.R@V(0,s,0),at.R@V(-s*d,0,rise),Y,sl,seed=seed+s+5,keep=lambda x,y:abs(x)<Y*(1-(y-.06)/sl)+.02)
    L.done('roof',tm,.014);P=[at(*p) for p in((-X+.03,-Y+.03,z),(X-.03,-Y+.03,z),(X-.03,Y-.03,z),(-X+.03,Y-.03,z),(-rx,0,zr),(rx,0,zr))];mesh('un',[tuple(p-V(0,0,.01)) for p in P],[[0,1,5,4],[1,2,5],[2,3,4,5],[3,0,4],[3,2,1,0]],tm,False)
    for i,j in((0,4),(1,5),(2,5),(3,4)):ridge(P[i]+V(0,0,.06),P[j]+V(0,0,.07),tm,.070)
    if rx>.05:ridge(P[4]+V(0,0,.085),P[5]+V(0,0,.085),tm)
    for i in range(4):rl('ev',np.array([P[i],P[(i+1)%4]])-V(0,0,.03),[.055,.055],bm,12)
    return zr
def cone(c,R,rise,tm,curve=.25,seed=1,tw=.27,n=None,k0=1.):
    """a round tiled roof, its edge lifted a little"""
    L=K.Lot(seed);r=np.random.default_rng(seed);f=lambda t:(R*(1-t)+.03*t,rise*t**(1+curve));sl=math.hypot(R,rise);rows=n or max(3,round(sl/.24));c=V(*c)
    grid('cu',np.array([[c+V(q*cos(a)*.98,q*sin(a)*.98,z-.02) for a in lin(0,2*pi,41)[:-1]] for q,z in map(f,lin(0,1,12))]),tm,True,1)
    for i in range(rows):
        t=(i+.45)/rows;q,z=f(t);q1,z1=f(min(1,t+.02));q0,z0=f(t-.02);up=nz(V(-(q0-q1),0,z1-z0));k=max(5,round(2*pi*q/tw))
        for j in range(k):a=(j+.5*(i%2))/k*2*pi;d=V(cos(a),sin(a),0);ex=V(-sin(a),cos(a),0);ey=nz(-d*(q0-q1)+V(0,0,z1-z0));R_=np.stack([ex,ey,np.cross(ex,ey)],1)@rot((1,0,0),-.10);tongue(L,c+d*q+V(0,0,z)+R_[:,2]*.04,R_@K.rz(r.normal(0,.02)),pi*q/k*.99,sl/rows*1.35)
    L.done('rc',tm,.014);return c+V(0,0,rise)
def finial(p,m=None,s=1.):m=m or GOLD();p=V(*p);orb(tuple(p+V(0,0,.06*s)),.085*s,m);rl('fi',np.array([p+V(0,0,.1*s),p+V(0,0,.34*s)]),[.034*s,.008],m,10);orb(tuple(p+V(0,0,.20*s)),.045*s,m,seg=14)
GL_=lambda:mt((.14,.40,.62),(.40,.70,.88),1.3,.05,coat=1.,bump=0.,emit=.10)
def window(at,w=.27,h=.36,fm=None,sh=None,box=None,arch=False,gm=None,bars=(1,1),sill=True,curt=True):
    """a fat-framed window; shutters and a flower box if given their colours"""
    fm=fm or WHITE();gm=gm or GL_();A=lin(0,pi,13)
    pts=[(-w,-h),(w,-h),(w,h)]+([(w*cos(a),h+w*sin(a)) for a in A[1:-1]] if arch else [])+[(-w,h)];put(solid(pts,.05,gm,.01),at,-.015)
    if curt:cm=mt((.90,.88,.84),(1.,.99,.96),8.,.6);[put(solid([(s*w*.98,-h),(s*w*(.62),-h)][::s]+[(s*w*.25,h*.98),(s*w*.98,h*.98)][::s] if s>0 else [(-w*.98,-h),(-w*.62,-h),(-w*.25,h*.98),(-w*.98,h*.98)],.012,cm,.004),at,-.026) for s in(-1,1)]
    P=[at(x,-.030,z) for x,z in pts];tube('wf',np.array(P),.050,fm,True);[orb(tuple(p),.050,fm,seg=12) for p in P[:3]+P[-1:]]
    nx,nz_=bars;[rl('wb',np.array([at(-w+2*w*(i+1)/(nx+1),-.036,-h),at(-w+2*w*(i+1)/(nx+1),-.036,h+(w*.95*sin(math.acos(-1+2*(i+1)/(nx+1))) if arch else 0))]),[.022]*2,fm,8) for i in range(nx)];[rl('wb',np.array([at(-w,-.036,-h+2*h*(i+1)/(nz_+1)),at(w,-.036,-h+2*h*(i+1)/(nz_+1))]),[.022]*2,fm,8) for i in range(nz_)]
    if sill:at.box((0,-.075,-h-.065),(w+.11,.085,.040),fm,b=.03)
    if sh:
        m=WOOD(*sh,(6,6,.8)) if isinstance(sh[0],tuple) else sh
        for s in(-1,1):
            x=s*(w+.05+w*.50);at.box((x,-.035,0),(w*.48,.022,h+.04),m,b=.02);L=K.Lot(5)
            for i in range(5):at.lb(L,(x,-.062,-h+.04+(i+.5)/5*(2*h-.08)),(w*.34,.014,h/5*.66),rot((1,0,0),.35))
            L.done('sl',m,.008)
    if box:flowers(at.go(0,-.16,-h-.11),w+.06,box)
def flowers(at,w,cols,m=None,d=.085,h=.075):
    """a trough of leaves and blossom"""
    m=m or WOOD((.62,.60,.54),(.98,.96,.90));at.box((0,0,0),(w,d,h),m,b=.025);r=np.random.default_rng(int(abs(at.c).sum()*97)%999);g=mt((.05,.26,.025),(.20,.50,.05),9.,.3,coat=.6);ms=[mt(tuple(x*.8 for x in c),c,5.,.25,coat=.6) for c in cols]
    for i in range(int(w*34)):orb(tuple(at(r.uniform(-w,w)*.95,r.uniform(-d,d)*1.1,h+.015+r.uniform(0,.05))),r.uniform(.040,.062),g,(1,1,.8),10)
    for i in range(int(w*30)):orb(tuple(at(r.uniform(-w,w)*.98,-d*.4+r.uniform(-d,d)*1.0,h+.055+r.uniform(0,.07))),r.uniform(.034,.050),ms[i%len(ms)],(1,1,.8),10)
def door(at,w=.36,h=1.42,c=((.02,.26,.42),(.08,.46,.66)),fm=None,arch=True,lite=True,step=True,canopy=None,half=False):
    fm=fm or WHITE();A=lin(0,pi,13);n=5;m=WOOD(*c,(6,6,.8));top=lambda x:h-w+math.sqrt(max(0,w*w-x*x)) if arch else h
    L=K.Lot(4)
    for i in range(n):x=-w+(i+.5)*2*w/n;t=top(abs(x)+.0);at.lb(L,(x,-.030,t/2+.03),(w/n*.93,.030,t/2-.03))
    L.done('dr',m,.018);pts=[(-w-.03,0),(-w-.03,h-w if arch else h)]+([((w+.03)*-cos(a),h-w+(w+.03)*sin(a)) for a in A[1:-1]] if arch else [])+[(w+.03,h-w if arch else h),(w+.03,0)];tube('df',np.array([at(x,-.045,z) for x,z in pts]),.066,fm);[orb(tuple(at(x,-.045,z)),.066,fm,seg=12) for x,z in(pts[0],pts[-1])+((pts[1],pts[-2]) if not arch else ())]
    i_=IRON();[at.box((-.0,-.066,z),(w*.84,.012,.030),i_,b=.01) for z in(h*.20,h*.62)]
    if lite:orb(tuple(at(0,-.055,h*.76)),.105,GL_(),(1,.28,1));tube('pl',np.array([at(.110*cos(a),-.075,h*.76+.110*sin(a)) for a in lin(0,2*pi,25)[:-1]]),.026,GOLD(),True)
    if half:at.box((0,-.066,h*.46),(w*.96,.014,.022),i_,b=.008)
    orb(tuple(at(w*.62,-.105,h*.42)),.045,GOLD(),seg=16)
    if step:s=STONE();at.box((0,-.26,.045),(w+.20,.24,.065),s,b=.04);at.box((0,-.50,.0),(w+.30,.26,.045),s,b=.035)
    if canopy:
        tm=canopy;z=h+.18;L=K.Lot(8);slope(L,at(0,-.52,z-.02),at.R@V(1,0,0),at.R@V(0,.50,.26),w+.24,.56);L.done('cn',tm,.012);at.box((0,-.27,z+.07),(w+.22,.28,.028),fm,rot((1,0,0),.48),.02)
        for s in(-1,1):rl('bk',np.array([at(s*(w+.12),-.03,h-.18),at(s*(w+.12),-.20,h-.02),at(s*(w+.12),-.44,h+.12)]),[.034]*3,fm,10)
def courses(L,at,x0,x1,z0,z1,bw=.34,bh=.17,d=.07,seed=1,jit=.03):
    """stone or brick laid along a wall"""
    r=np.random.default_rng(seed);n=max(1,round((z1-z0)/bh));bh=(z1-z0)/n
    for i in range(n):
        x=x0-(i%2)*bw*.45
        while x<x1-.03:
            l=bw*r.uniform(.8,1.25);a,b=max(x,x0),min(x+l,x1)
            if b-a>.06:at.lb(L,((a+b)/2,-.01+r.normal(0,.006),z0+(i+.5)*bh),((b-a)/2*.965,d,bh/2*.94),None,jit)
            x+=l
def plinth(hx,hy,h=.30,m=None,bw=.36,at=None,gap=None):
    at=at or At((0,0,0));L=K.Lot(2)
    for c,a,w in(((0,-hy,0),0,hx),((hx,0,0),pi/2,hy),((0,hy,0),pi,hx),((-hx,0,0),-pi/2,hy)):courses(L,at.go(*c,a=a),-w-.05,w+.05,0,h,bw,.155,.085,seed=int(abs(a)*9)+20)
    L.done('pl',m or STONE(),.030)
def corner(hx,hy,z0,z1,m,r=.075,at=None):at=at or At((0,0,0));[at.box((sx*hx,sy*hy,(z0+z1)/2),(r,r,(z1-z0)/2),m,b=.03) for sx in(-1,1) for sy in(-1,1)]
def band(hx,hy,z,m,t=.055,at=None,d=.05):
    at=at or At((0,0,0))
    for s in(-1,1):at.box((0,s*(hy+.0),z),(hx+d,d,t),m,b=.025);at.box((s*(hx+.0),0,z),(d,hy+d,t),m,b=.025)
def chimney(c,h,m=None,pots=2,r=.17,smoke=False):
    m=m or BRICK();L=K.Lot(11);c=V(*c);n=round(h/.115);rg=np.random.default_rng(5)
    for i in range(n):
        for k in range(4):q=k*pi/2;L.box(c+V(cos(q)*r,sin(q)*r,(i+.5)*.115),(.070,r*.58+.05*((i+k)%2),.050),K.rz(q+rg.normal(0,.02)),.03)
    L.done('ch',m,.016);rbox(c+V(0,0,h+.04),(r+.12,r+.12,.055),STONE(),None,.035);p=mt((.72,.28,.14),(.96,.48,.28),5.,.3,coat=.6)
    for i in range(pots):x=(i-(pots-1)/2)*.20;hat_p=c+V(x,0,h+.09);grid('pt',np.array([[hat_p+V(q*cos(a),q*sin(a),z) for a in lin(0,2*pi,21)[:-1]] for z,q in((0,.075),(.17,.062),(.19,.085),(.235,.085),(.235,.050),(.15,.045))]),p,True,1)
    if smoke:puff(c+V(0,0,h+.42))
def puff(c,s=1.,col=(.97,.97,.98)):
    m=mt(tuple(x*.9 for x in col),col,3.,.6,coat=.1);c=V(*c);[orb(tuple(c+V(.05+.16*i+.02*(i%2),0,.24*i)*s),(.13+.055*i)*s,m,(1.1,1,.9),18) for i in range(3)];[orb(tuple(c+V(.05+.16*i+(.15+.03*i)*cos(a),.10*sin(a),.24*i-.02)*s),(.085+.035*i)*s,m,(1,1,.9),14) for i in range(3) for a in(.4,2.6,4.2)]
def board(at,txt,w,h=.15,c=((.02,.20,.38),(.06,.34,.56)),tc=None,size=None,y=-.05):
    """a painted name board"""
    at.box((0,y,0),(w,.035,h),mt(*c,5.,.25,coat=.9),b=.03);P=[(-w,-h),(w,-h),(w,h),(-w,h)];tube('be',np.array([at(x*.97,y-.040,z*.90) for x,z in P]),.016,GOLD(),True);letters(at,txt,(0,y-.045,0),size or h*1.25,tc or mt((.98,.90,.62),(1.,.96,.78),5.,.3,coat=.5),w*1.80)
def letters(at,txt,c,size,m,maxw=9.,flat=0.):
    cu=bpy.data.curves.new('tx','FONT');cu.body=txt;cu.size=size;cu.extrude=.010;cu.bevel_depth=.007;cu.bevel_resolution=2;cu.offset=.006;cu.align_x='CENTER';cu.align_y='CENTER';o=link(bpy.data.objects.new('tx',cu));bpy.context.view_layer.update();k=min(1.,maxw/max(.01,o.dimensions.x));me=bpy.data.meshes.new_from_object(o);bpy.data.objects.remove(o);o=link(bpy.data.objects.new('txt',me),None);me.materials.clear();me.materials.append(m);M=np.eye(4);M[:3,:3]=at.R@rot((1,0,0),pi/2-flat)*k;M[:3,3]=at(*c);o.matrix_world=Matrix(M.tolist());return o
def awning(at,w,d,z,c1,c2,drop=.34,n=8,posts=True,pm_=None):
    """striped canvas hung off a wall"""
    t=lin(0,1,9);ms=(mt(*c1,16.,.5,coat=.3),mt(*c2,16.,.5,coat=.3))
    for i in range(n):
        x=lambda u:-w+(i+u)*2*w/n
        grid('aw',np.array([[at(x(u),-d*q,z-drop*q-.05*sin(q*pi)-.018*sin(u*pi)) for u in lin(0,1,5)] for q in t]),ms[i%2],False,1,.022);grid('av',np.array([[at(x(u),-d-.012,z-drop-.19*q*(1-.60*abs(2*u-1)**2.4)) for u in lin(0,1,9)] for q in lin(0,1,5)]),ms[i%2],False,1,.022)
    if posts:[rl('ps',np.array([at(s*(w-.05),-d+.03,0),at(s*(w-.05),-d+.03,z-drop+.02)]),[.040,.040],pm_ or WHITE(),12) for s in(-1,1)]
def railing(at,w,h=.42,m=None,n=None,r=.028):
    m=m or WHITE();n=n or max(2,round(w*2/.16));[rl('rl',np.array([at(-w,0,z),at(w,0,z)]),[r*1.25]*2,m,10) for z in(.07,h)];[rl('rb',np.array([at(-w+2*w*i/n,0,.05),at(-w+2*w*i/n,0,h)]),[r*(.8 if 0<i<n else 1.6)]*2,m,8) for i in range(n+1)]
def bunting(a,b,cols,n=9,sag=.22,s=.11):
    a,b=V(*a),V(*b);t=lin(0,1,30);f=lambda u:a+(b-a)*u-V(0,0,sag*4*u*(1-u));tube('bn',np.array([f(u) for u in t]),.010,mt((.90,.86,.76),rough=.5));d=nz((b-a)*V(1,1,0))
    for i in range(n):p=f((i+.5)/n);o=mesh('fg',[tuple(p-d*s*.85),tuple(p+d*s*.85),tuple(p-V(0,0,s*1.9))],[[0,1,2]],mt(tuple(x*.85 for x in cols[i%len(cols)]),cols[i%len(cols)],9.,.45,coat=.3),False);q=o.modifiers.new('t','SOLIDIFY');q.thickness=.014

def rk(p,sz,sd,mossy,col=((.34,.32,.38),(.70,.66,.68)),rz=0.):
    """one flat-faced rock, to size, standing on the ground at p. moss lies on top in one patch with a clear edge"""
    import gtrees as GT
    rg=np.random.default_rng(sd+40);o1=rg.uniform(0,9,6);c0,c1=(np.array(c) for c in col)
    def paint(v,nn,c):
        nn=nn*(1 if (nn[:,2]*(v[:,2]-v[:,2].mean())).sum()>0 else -1);x,y,z=v[:,0],v[:,1],v[:,2];q=.5+.25*np.sin(x*5.1+o1[0]+1.7*np.sin(z*4.3+o1[1]))+.25*np.sin(y*6.3+o1[2]+1.3*np.sin(x*3.7));b=np.clip(.25+.55*q+.35*nn[:,2],0,1)[:,None];k=c0*(1-b)+c1*b;st=np.clip(np.sin(z*26+1.6*np.sin(x*3.+o1[0]))*3-2.1,0,1)*(nn[:,2]<.55);k=k*(1-.16*st[:,None])
        e=.10*np.sin(x*11+o1[3]+1.4*np.sin(y*7+o1[4]))+.07*np.sin(y*19+x*8+o1[5])+.05*np.sin(x*27-y*13);top=z-np.percentile(z,99)+.55*mossy+.10*np.sin(x*4+o1[1]+y*3);m=np.clip((top+e*.8)*14,0,1)*np.clip((nn[:,2]-.28)*6,0,1)*(mossy>.02);g=np.array((.19,.40,.04))*(.80+.45*q[:,None]);k=k*(1-m[:,None])+g*m[:,None];w=np.clip((.10-z)/.12,0,1)[:,None]*.35;return np.clip(k*(1-w)+np.array((.24,.18,.15))*w,0,1)
    o=clay([(GT.slabby((0,.0,.20),.47,(1.12,.92,.98),sd),(1,1,1),.012)],shiny('rock',.44,.28,.04,(9,.014)),paint,[(lambda p:p[...,2]+.02,(.3,.25,.25),.01)],k=2.9,res=.0062,name='rock');o.scale=[2.9*x for x in (sz if isinstance(sz,tuple) else (sz,)*3)];o.location=p;o.rotation_euler=(0,0,rz);return o
