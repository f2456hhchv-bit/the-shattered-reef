# heads that aren't people's: blended shapes turned into one skin, painted, with fur, scales or spines
import sys;from world2d import *;from skimage.measure import marching_cubes
V=lambda *a:np.array(a,float)
def ell(c,r,rot=None):
    c,r=V(*c),V(*r)
    def f(P):Q=P-c;Q=Q if rot is None else Q@rot;k0=np.linalg.norm(Q/r,axis=-1);k1=np.linalg.norm(Q/(r*r),axis=-1)+1e-9;return k0*(k0-1)/k1
    return f
def cap(a,b,r0,r1):
    a,b=V(*a),V(*b)
    def f(P):d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(r0+(r1-r0)*t)
    return f
def skinmat(name,rough=.5,bumps=(60,.004),spots=None,coat=0.):
    m=NT(name);a=m.n('Attribute');a.attribute_name='col';c=a.outputs['Color'];n=m.noise(22,8,.65);c=m.mix(m.ramp(n,.35,.7),m.mix(.42,c,(.0,.0,.0)),c);h=m.noise(bumps[0],6,.65) if bumps[0]>0 else m.vor(-bumps[0],feature='F1');m.set(Base_Color=c,Roughness=rough,Coat_Weight=coat,Coat_Roughness=.15,Subsurface_Weight=.12,Subsurface_Scale=.01,Normal=m.bump(h,bumps[1],.8));return m.m
def sculpt(name,parts,mat,paint=None,res=.0045,box_=.34,cut=()):
    """parts: (shape, colour, blend). later ones sit on top of earlier ones. cut: shapes taken away"""
    g=np.arange(-box_,box_,res);P=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1).astype('f4');D=np.full(P.shape[:3],9.,'f4');C_=np.zeros(P.shape,'f4')
    for f,c,k in parts:
        d=f(P).astype('f4');h=np.clip(.5+.5*(D-d)/k,0,1);D=D*(1-h)+d*h-k*h*(1-h);C_=C_*(1-h[...,None])+np.array(c,'f4')*h[...,None]
    for f,c,k in cut:
        d=-f(P).astype('f4');h=np.clip(.5-.5*(D-d)/k,0,1);D=D*(1-h)+d*h+k*h*(1-h);C_=C_*(1-h[...,None])+np.array(c,'f4')*h[...,None]
    v,fc,nr,_=marching_cubes(D,0.);vc=np.stack([MC_(C_[...,i],v) for i in range(3)],1);v=v*res-box_;vc=vc if paint is None else paint(v,nr,vc);o=mesh(name,v.tolist(),fc[:,::-1].tolist(),mat,True);a=o.data.attributes.new('col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.column_stack([np.clip(vc,0,1),np.ones(len(v))]).astype('f4').ravel());return o,v,nr,vc
from scipy.ndimage import map_coordinates
MC_=lambda A,v:map_coordinates(A,v.T,order=1)
def fur(name,v,nr,vc,n,ln,flow,rad=.0011,curl=.0,seed=1,mask=None,K_=6):
    r=np.random.default_rng(seed);w=np.ones(len(v)) if mask is None else mask(v).astype(float);i=r.choice(len(v),n,p=w/w.sum());p,q,c=v[i],nr[i],vc[i];q=q/np.linalg.norm(q,axis=1)[:,None];f=flow(p,q);f=f/np.linalg.norm(f,axis=1)[:,None];L=(ln(p) if callable(ln) else ln)*r.uniform(.6,1.15,n);X=np.zeros((n,K_,3));X[:,0]=p-q*.002;d=q*.75+f*.55;ph=r.random((n,3))*6.28
    for k in range(1,K_):
        w_=np.sin(ph+k*1.9)*curl;d=d*.78+(f+w_)*.30;d/=np.linalg.norm(d,axis=1)[:,None];X[:,k]=X[:,k-1]+d*(L/(K_-1))[:,None]
    m=NT(name);a=m.n('Attribute');a.attribute_name='col';hi=m.attr('rnd');c_=m.mix(hi,m.mix(.45,a.outputs['Color'],(0,0,0)),a.outputs['Color']);m.set(Base_Color=c_,Roughness=.65,Sheen_Weight=.2);o=strands(name,X,rad,rad*.3,m.m);o.data.attributes.new('rnd','FLOAT','CURVE').data.foreach_set('value',r.random(n).astype('f4'));o.data.attributes.new('col','FLOAT_COLOR','CURVE').data.foreach_set('color',np.column_stack([c,np.ones(n)]).astype('f4').ravel());return o
def eye(c,r,iris,pupil='round',look=(0,-1,.05),shut=None,white=(.80,.77,.68),pr=.5,ir=.72):
    """a wet eye: white, a coloured ring and a dark middle, looking where it's told"""
    l=V(*look);l/=np.linalg.norm(l);th=np.linspace(0,math.pi,26);ph=np.linspace(0,6.283,36,endpoint=False);u=np.cross(l,[0,0,1.]);u/=np.linalg.norm(u);w=np.cross(u,l);X=np.array([[V(*c)+r*(l*math.cos(t)+(u*math.cos(p)+w*math.sin(p))*math.sin(t)) for p in ph] for t in th])
    if shut is not None:m=NT('lid');m.set(Base_Color=shut,Roughness=.55);grid('eyeb',X,m.m,True);t=np.linspace(-1,1,12);tube('lash',np.array([V(*c)+r*1.015*(l*math.cos(a*.9)*1.+u*math.sin(a*.9)-w*.10*(1-a*a)) for a in t]),r*.05,Kflat((.02,.015,.012)));return
    m=NT('eyeb');a=m.n('Attribute');a.attribute_name='col';m.set(Base_Color=a.outputs['Color'],Roughness=.06,Coat_Weight=1.);o=grid('eyeb',X,m.m,True);Cc=[]
    for t in th:
        for p in ph:
            q=math.sin(t) if t<1.57 else 9;x,y=q*math.cos(p),q*math.sin(p);pu=(q<pr*ir) if pupil=='round' else (abs(x)<ir*.80 and abs(y)<ir*.28);Cc.append((.006,.006,.008) if pu or ir*.93<q<ir*1.03 else iris if q<ir else white)
    at=o.data.attributes.new('col','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.column_stack([np.array(Cc),np.ones(len(Cc))]).astype('f4').ravel())
def Kflat(c,r=.6):m=NT('fl');m.set(Base_Color=c,Roughness=r);return m.m
def lathe(name,pr,m,k=56,wob=0.,c=(0,0,0),sub=1,ov=1.):
    th=np.linspace(0,6.283,k,endpoint=False);return grid(name,np.array([[(c[0]+math.sin(a)*r,c[1]-math.cos(a)*r*ov,c[2]+z+wob*r*math.sin(a*3+1)) for a in th] for r,z in pr]),m,True,sub,.004)
# ---------- who they are. each makes a head around the origin, face to -y, and returns anything that hangs off the body
def pike(shut):
    G,Y,P_=(.085,.145,.030),(.55,.36,.045),(.50,.50,.30)
    def paint(v,n,c):
        s=np.sin(v[:,1]*58+np.sin(v[:,0]*40)*.9+v[:,2]*22);k=np.clip((s-.35)*4,0,1)*(v[:,2]>-.055)*(v[:,1]<.07);c=c*(1-k[:,None])+np.array(Y)*k[:,None];return c*(1-.45*np.clip((v[:,2]-.04)/.06,0,1))[:,None]
    sculpt('fish',[(cap((0,.03,-.22),(0,.01,-.02),.075,.085),P_,.02),(ell((0,.0,.01),(.088,.115,.088)),G,.05),(cap((0,-.08,-.005),(0,-.235,-.032),.064,.036),G,.05),(cap((0,-.06,-.060),(0,-.225,-.072),.050,.030),P_,.018)],skinmat('scale',.28,(-95,.006),coat=.5),paint,cut=[(ell((0,-.20,-.050),(.060,.105,.0045)),(.16,.030,.025),.005)])
    for s in(-1,1):
        eye((s*.063,-.070,.062),.033,(.72,.50,.05),look=(s*.75,-1,.12),shut=(.085,.145,.030) if shut else None,white=(.72,.50,.05),ir=.9,pr=.55);t=Kflat((.85,.82,.70),.3)
        for i in range(8):y=-.135-.012*i;cylm('t',(s*(.046-.0022*i),y,-.043),(s*(.046-.0022*i),y-.002,-.066),.0042,t,6,.0006)
        # side fins for ears
        n=9;X=[]
        for i in range(n):a=-.75+i/(n-1)*1.9;X.append([(s*(.080+q*.150*math.cos(a*.35)),.015+.055*q,.0+q*.115*math.sin(a)) for q in np.linspace(0,1,8)])
        m=NT('fin');m.set(Base_Color=(.46,.25,.045),Roughness=.35,Transmission_Weight=.0,Subsurface_Weight=.4,Subsurface_Scale=.02);grid('fin',np.array(X),m.m,False,1,.004)
        for x in X:tube('ray',np.array(x),.0038,Kflat((.33,.16,.03)))
    beanie((.20,.035,.022),(.42,.085,.050),z=.040,r=.098,pom=False)
def beanie(a,b,z=.05,r=.1,pom=True,back=.01,ov=1.12):
    m=NT('knitb');w=m.n('TexWave',bands_direction='X');uv=m.n('Attribute');uv.attribute_name='uvw';w.inputs['Scale'].default_value=9;w.inputs['Distortion'].default_value=.3;m.l(uv.outputs['Vector'],w.inputs['Vector']);m.set(Base_Color=m.mix(w.outputs[1],a,b),Roughness=.95,Sheen_Weight=.4,Normal=m.bump(w.outputs[1],.008,1.));pr=[(r*1.06,-.012),(r*1.13,-.004),(r*1.13,.022),(r*1.06,.030)]+[(r*1.03*math.cos(t)**.72,.030+.088*math.sin(t)) for t in np.linspace(.05,1.55,12)];o=lathe('beanie',pr,m.m,72,0,(0,back,z),1,ov);at=o.data.attributes.new('uvw','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',np.array([(j/72*6.,0,i*.1) for i in range(len(pr)) for j in range(72)],'f4').ravel())
    if pom:
        q=np.random.default_rng(1);d=q.normal(0,1,(900,3));d/=np.linalg.norm(d,axis=1)[:,None];c=V(0,back,z+.140);strands('pom',np.stack([c+d*.006,c+d*.034*q.uniform(.8,1.1,(900,1))],1),.0022,.0016,Kflat(b,.9))
def straw(z=.07,r=.088,col=((.30,.18,.055),(.60,.42,.17)),brim=.200,h=.085,band=(.10,.035,.018)):
    m=NT('straw');a=m.n('TexWave',wave_type='RINGS',rings_direction='Z');a.inputs['Scale'].default_value=34;a.inputs['Distortion'].default_value=1.2;m.l(m.obj(),a.inputs['Vector']);n=m.noise(70,5);m.set(Base_Color=m.mix(m.math('ADD',m.math('MULTIPLY',a.outputs[1],.6),m.math('MULTIPLY',n,.4)),*col),Roughness=.8,Normal=m.bump(a.outputs[1],.004,1.));pr=[(.001,h+.004),(r*.55,h+.005),(r*.88,h-.002),(r*.97,h-.016),(r*1.02,.010),(r*1.08,.001),(brim*.75,.004),(brim,.012)];lathe('straw',pr,m.m,72,.05,(0,.005,z),1,1.08);lathe('band',[(r*1.035,.006),(r*1.045,.010),(r*1.03,.032),(r*1.01,.035)],Kflat(band,.8),60,0,(0,.005,z),0,1.08)
def herdwick(shut):
    F,M_,W_=(.105,.060,.036),(.060,.036,.025),(.72,.68,.60);r=np.random.default_rng(4);mt=skinmat('hide',.75,(90,.003));_,v,n,c=sculpt('ram',[(cap((0,.03,-.20),(0,.01,-.03),.080,.080),W_,.02),(ell((0,-.01,.01),(.078,.090,.095)),F,.03),(cap((0,-.06,-.005),(0,-.150,-.060),.058,.045),F,.04),(ell((0,-.172,-.066),(.045,.032,.038)),M_,.03)],mt,cut=[(ell((0,-.19,-.083),(.040,.035,.0035)),(.02,.01,.01),.006)])
    fur('ramf',v,n,c,9000,.014,lambda p,q:np.stack([0*p[:,0],.4+0*p[:,0],-1+0*p[:,0]],1),.0011,.1,2,lambda v:(v[:,1]>-.14)&(v[:,2]>-.12))
    # the fleece: round the back of the head, the cheeks and the neck
    P=[(ell((0,.045,.045),(.098,.075,.085)),W_,.02)]+[(ell((math.cos(a)*.092,.035+.05*q,-.055+.075*math.sin(a*.5+q)-.05*q),(.042,.045,.045)),W_,.02) for a in(0,3.14) for q in(0,.6,1.2)]+[(ell((x,-.02+.03*abs(x)*10,.100),(.035,.035,.025)),W_,.02) for x in(-.045,0,.045)]+[(ell((math.cos(a)*.085,-.015+math.sin(a)*.085,-.150),(.045,.045,.05)),W_,.02) for a in np.linspace(0,6.283,9)[:-1]]
    _,v,n,c=sculpt('fleece',P,skinmat('woolb',.95,(30,.012)));fur('fleecef',v,n,c,15000,.026,lambda p,q:q*.6,.0015,1.9,3,None,9)
    hm=NT('horn');w=hm.n('Attribute');w.attribute_name='uvw';wv=hm.n('TexWave',bands_direction='Z');wv.inputs['Scale'].default_value=7.;wv.inputs['Distortion'].default_value=1.;hm.l(w.outputs['Vector'],wv.inputs['Vector']);hm.set(Base_Color=hm.mix(wv.outputs[1],(.20,.125,.060),(.50,.37,.21)),Roughness=.45,Normal=hm.bump(wv.outputs[1],.012,1.))
    for s in(-1,1):
        N_=70;R=[];ce=[]
        for i in range(N_):
            q=i/(N_-1);a=1.9-q*6.1;rr=.098*(1-.42*q);ce.append(V(s*(.100+.085*q+.02*math.sin(q*3)),.030-math.cos(a)*rr*-.9,.035+math.sin(a)*rr))
        ce=np.array(ce);T=np.gradient(ce,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
        for i in range(N_):q=i/(N_-1);u=np.cross(T[i],[s*1.,0,0]);u/=np.linalg.norm(u);w_=np.cross(T[i],u);rd=.036*(1-q)**.75+.004+.0022*math.sin(i*1.5);R.append([ce[i]+rd*(u*math.cos(b)+w_*math.sin(b)*.8) for b in np.linspace(0,6.283,20,endpoint=False)])
        o=grid('horn',np.array(R),hm.m,True,1);at=o.data.attributes.new('uvw','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',np.array([(0,0,i*.05) for i in range(N_) for _ in range(20)],'f4').ravel())
        eye((s*.060,-.072,.028),.0225,(.62,.40,.05),'bar',(s*.85,-1,.05),(.105,.060,.036) if shut else None,(.62,.40,.05),ir=.9);sculpt('ear',[(ell((s*.125,.01,-.030),(.055,.014,.022),KR(0,s*.35,0)),F,.01)],mt,res=.004,box_=.20)
    straw(.095)
def KR(x,y,z):from scipy.spatial.transform import Rotation as R;return R.from_euler('xyz',[x,y,z]).as_matrix()
def bassett(shut):
    B,W_,N_=(.165,.080,.034),(.66,.60,.50),(.010,.009,.010);mt=skinmat('coatf',.8,(80,.003))
    def paint(v,n,c):b=np.clip((.024-np.abs(v[:,0]))/.008,0,1)*(v[:,1]<.03)*(v[:,2]>-.02);c=c*(1-b[:,None])+np.array(W_)*b[:,None];k=np.clip(1-np.hypot(np.abs(v[:,0])-.045,v[:,2]-.040)/.036,0,1)*(v[:,1]<-.03);return c*(1-.55*k[:,None])
    _,v,n,c=sculpt('hound',[(cap((0,.03,-.20),(0,.01,-.04),.070,.075),W_,.03),(ell((0,.005,.030),(.085,.092,.090)),B,.04),(cap((0,-.05,-.015),(0,-.145,-.035),.056,.050),W_,.035),(ell((-.028,-.150,-.060),(.034,.040,.040)),W_,.02),(ell((.028,-.150,-.060),(.034,.040,.040)),W_,.02),(cap((0,-.05,-.080),(0,-.130,-.095),.036,.026),W_,.02)],mt,paint)
    fur('houndf',v,n,c,24000,.011,lambda p,q:np.stack([p[:,0]*1.5,.9+0*p[:,0],-.5+0*p[:,0]],1),.0010,.1,2,lambda v:v[:,1]>-.172);nm=Kflat((.012,.010,.011),.22);sculpt('nose',[(ell((0,-.190,-.022),(.028,.020,.021)),N_,.01)],nm,res=.003,box_=.24)
    for s in(-1,1):
        eye((s*.042,-.070,.045),.021,(.19,.085,.025),look=(s*.25,-1,-.05),shut=(.11,.050,.022) if shut else None,ir=.80,pr=.55);tube('lid',np.array([(s*.042+.022*math.sin(a),-.090+.006*a*a,.042-.021*math.cos(a*.9)) for a in np.linspace(-1.2,1.2,12)]),.0035,Kflat((.30,.09,.065),.4))
        sculpt('brow',[(ell((s*.045,-.080,.070),(.028,.016,.009),KR(0,s*.35,0)),B,.01)],mt,res=.0035,box_=.14)
        _,v,n,c=sculpt('earb',[(cap((s*.082,.005,.070),(s*.118,-.005,.000),.022,.040),(.120,.056,.024),.03),(ell((s*.128,-.018,-.110),(.022,.055,.110),KR(0,-s*.10,0)),(.105,.048,.020),.05)],mt,None,.005,.30);fur('earf',v,n,c,9000,.014,lambda p,q:np.stack([0*p[:,0],.1+0*p[:,0],-1+0*p[:,0]],1),.0011,.1,5)
    f=NT('felth');f.set(Base_Color=f.mix(f.noise(40,6),(.012,.014,.018),(.045,.050,.060)),Roughness=.6,Sheen_Weight=.6);pr=[(.001,.172),(.078,.172),(.084,.166),(.079,.100),(.077,.020),(.080,.004),(.105,.0),(.130,.006),(.137,.014)];lathe('topper',pr,f.m,64,.03,(0,.005,.100),1,1.08);lathe('ribbon',[(.0795,.010),(.0815,.014),(.0815,.040),(.0800,.043)],Kflat((.20,.060,.025),.4),60,0,(0,.005,.100),0,1.08)
def tuppence(shut):
    P_=(.145,.045,.140);r=np.random.default_rng(5);_,v,n,c=sculpt('urchin',[(cap((0,.02,-.20),(0,.0,-.06),.050,.060),P_,.03),(ell((0,0,.02),(.132,.128,.125)),P_,.03)],skinmat('urch',.45,(-130,.010),coat=.25),lambda v,n,c:c*(1+.5*np.sin(v[:,2]*70)*.3)[:,None])
    m=NT('spine');g=m.n('NewGeometry').outputs['Random Per Island'];m.set(Base_Color=m.mix(g,(.11,.030,.115),(.30,.10,.26)),Roughness=.35);import kit3d as K;L=K.Lot(2);T=K.Lot(3)
    for i in range(420):
        z=1-2*(i+.5)/420;a=i*2.39996;w=math.sqrt(1-z*z);d=V(math.cos(a)*w,math.sin(a)*w,z)
        if d[2]<-.72 or(d[1]<-.45 and -.55<d[2]<.42 and abs(d[0])<.78):continue
        b=V(0,0,.02)+d*V(.130,.126,.123);h=r.uniform(.030,.055);L.pole(b,b+(d+r.normal(0,.12,3))*h,.0042,.0007,5)
    for i in range(11):a=i/11*6.283;q=.55 if i else 0;d=V(math.cos(a)*q,math.sin(a)*q,1.);b=V(math.cos(a)*.045*(i>0),math.sin(a)*.045*(i>0),.135);T.pole(b,b+d*r.uniform(.085,.140),.015,.004,8)
    L.done('spines',m.m,0);m2=NT('spt');m2.set(Base_Color=(.62,.17,.20),Roughness=.4,Subsurface_Weight=.4,Subsurface_Scale=.02);T.done('crown',m2.m,0,True)
    for s in(-1,1):eye((s*.050,-.108,.030),.026,(.02,.012,.025),look=(s*.25,-1,.0),shut=P_ if shut else None,white=(.02,.012,.025),ir=.9)
    q=np.linspace(-1,1,14);tube('smile',np.array([(x*.042,-.127+.016*x*x,-.030+.014*x*x) for x in q]),.0036,Kflat((.025,.006,.022)))
def clinker(shut):
    O,Y_,K_=(.56,.165,.030),(.72,.56,.36),(.30,.070,.018)
    def paint(v,n,c):
        s=np.array([MN.noise(Vector(p*26)) for p in v[::1]]);k=np.clip((s-.28)*6,0,1)*(v[:,2]>-.02);return c*(1-.62*k[:,None])
    sculpt('axo',[(cap((0,.03,-.20),(0,.01,-.05),.070,.080),O,.02),(ell((0,.0,.0),(.120,.112,.078)),O,.04),(ell((0,-.080,-.018),(.098,.078,.050)),O,.05),(ell((0,-.060,-.058),(.090,.080,.034)),Y_,.03)],skinmat('wet',.25,(70,.002),coat=.6),paint,cut=[(ell((0,-.135,-.040),(.085,.060,.0035)),(.10,.018,.012),.006)])
    m=NT('gill');m.set(Base_Color=(.58,.085,.045),Roughness=.35,Subsurface_Weight=.5,Subsurface_Scale=.01)
    for s in(-1,1):
        eye((s*.082,-.055,.050),.023,(.015,.010,.010),look=(s*.7,-1,.25),shut=O if shut else None,white=(.015,.010,.010),ir=.9)
        for k,(e,l) in enumerate(((.95,.150),(.30,.165),(-.35,.140))):
            q=np.linspace(0,1,14);P=np.stack([s*(.100+l*q*math.cos(e)),.030+.045*q,.010+(1-k)*.022+l*q*math.sin(e)+.020*np.sin(q*2.5)],1);tube('gill',P,.010,m.m);C_=[];g=np.random.default_rng(k)
            for i in range(90):t=g.uniform(.15,1);b=np.array([np.interp(t,q,P[:,j]) for j in range(3)]);d=V(s*.35,g.normal(0,.7),g.normal(0,1));d/=np.linalg.norm(d);C_.append(np.stack([b+d*.040*(1-t*.45)*w+V(s*.012,0,-.006)*w*w for w in np.linspace(0,1,5)]))
            strands('frond',np.array(C_),.0030,.0010,m.m)
HEAD=dict(pike=pike,herdwick=herdwick,bassett=bassett,tuppence=tuppence,clinker=clinker)
