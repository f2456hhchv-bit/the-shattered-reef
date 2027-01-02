# the people of Big End, made the same way as folk.py.   python3 bigfolk.py look NAME... | sprites OUT NAME... | faces OUT NAME... | guard OUT
import folk as F;from folk import *
ell,cap,skinmat,sculpt,fur,eye,Kflat,lathe,KR,V=B.ell,B.cap,B.skinmat,B.sculpt,B.fur,B.eye,B.Kflat,B.lathe,B.KR,B.V
def skerry(shut):
    """a young seal"""
    G_,L_,D_=(.175,.195,.215),(.44,.45,.44),(.050,.056,.066)
    def paint(v,n,c):
        s=np.array([MN.fractal(Vector(p*21),.9,2.1,3) for p in v]);k=np.clip((s-.18)*6,0,1)*(v[:,1]>-.10);return c*(1-.62*k[:,None])
    _,v,n,c=sculpt('seal',[(cap((0,.03,-.20),(0,.01,-.05),.072,.088),G_,.03),(ell((0,.012,.012),(.122,.124,.112)),G_,.05),(ell((-.036,-.112,-.036),(.046,.046,.038)),L_,.022),(ell((.036,-.112,-.036),(.046,.046,.038)),L_,.022),(ell((0,-.096,-.070),(.042,.040,.024)),L_,.022)],skinmat('sealm',.5,(70,.002),coat=.35),paint)
    fur('sealf',v,n,c,26000,.0065,lambda p,q:np.stack([p[:,0]*1.2,1+0*p[:,0],-.35+0*p[:,0]],1),.0010,.03,2,lambda v:v[:,1]>-.152);sculpt('nose',[(ell((-.010,-.156,-.012),(.015,.011,.011)),D_,.012),(ell((.010,-.156,-.012),(.015,.011,.011)),D_,.012)],Kflat((.012,.012,.014),.18),res=.003,box_=.2);C_=[]
    for s in(-1,1):
        eye((s*.060,-.086,.030),.034,(.030,.016,.010),look=(s*.30,-1,.06),shut=(.10,.11,.12) if shut else None,white=(.020,.012,.010),ir=.95,pr=.7)
        for i in range(8):a=-.45+.16*i;b_=V(s*(.040+.012*(i%3)),-.150,-.030-.011*(i//3));d=V(s*1.,-.20,math.sin(a)*.55);C_.append(np.array([b_+d*.115*q+V(0,0,-.022*q*q) for q in np.linspace(0,1,7)]))
        q=np.linspace(0,1,9);tube('mth',np.array([(s*.040*a,-.153+.022*a*a,-.058-.008*math.sin(a*3)) for a in q]),.0028,Kflat((.03,.02,.02)))
    strands('whisk',np.array(C_),.0016,.0005,Kflat((.62,.62,.58),.4))
def cupping(shut):
    """a frog in a doctor's hat"""
    G_,Y_=(.070,.155,.040),(.50,.47,.24)
    def paint(v,n,c):
        s=np.array([MN.fractal(Vector(p*17+Vector((3,1,2))),.9,2.1,3) for p in v]);k=np.clip((s-.10)*6,0,1)*(v[:,2]>-.035);return c*(1-.58*k[:,None])
    sculpt('frog',[(cap((0,.03,-.20),(0,.0,-.07),.082,.096),Y_,.03),(ell((0,.010,.002),(.142,.118,.074)),G_,.045),(ell((0,-.070,-.006),(.112,.078,.050)),G_,.05),(ell((0,-.040,-.060),(.118,.098,.046)),Y_,.03)]+[(ell((s*.078,-.040,.066),(.046,.046,.044)),G_,.022) for s in(-1,1)],skinmat('frogm',.28,(-95,.006),coat=.55),paint,cut=[(ell((0,-.118,-.030),(.118,.085,.0040)),(.060,.018,.012),.006)]+[(ell((s*.016,-.152,.014),(.005,.010,.004)),(.02,.03,.01),.004) for s in(-1,1)])
    for s in(-1,1):eye((s*.083,-.060,.074),.036,(.66,.40,.045),pupil='bar',look=(s*.45,-1,.02),shut=G_ if shut else None,white=(.66,.40,.045),ir=.92)
    f=NT('felth');f.set(Base_Color=f.mix(f.noise(40,6),(.014,.015,.018),(.050,.052,.060)),Roughness=.5,Sheen_Weight=.6);lathe('topper',[(.001,.205),(.092,.205),(.098,.198),(.090,.110),(.084,.022),(.087,.004),(.110,.0),(.136,.008),(.143,.018)],f.m,64,.03,(0,.035,.078),1,1.08);lathe('ribbon',[(.0865,.010),(.0890,.014),(.0890,.044),(.0875,.047)],Kflat((.075,.030,.016),.4),60,0,(0,.035,.078),0,1.08)
PK=(.46,.130,.125)
def octskin():
    m=skinmat('octo',.26,(60,.003),coat=.6);return m
def octpaint(v,n,c,f=18):
    s=np.array([MN.fractal(Vector(p*f),.9,2.1,4) for p in v]);k=np.clip((s-.05)*4,0,1);return c*(1-.50*k[:,None])+np.array((.10,.018,.030))*(.28*k[:,None])
def loveday(shut):
    """an octopus, one eye, one very good hat"""
    sculpt('octh',[(cap((0,.03,-.20),(0,.0,-.07),.070,.080),PK,.04),(ell((0,-.008,-.010),(.100,.096,.088)),PK,.05),(ell((0,.045,.062),(.122,.135,.110)),PK,.06),(ell((.050,-.078,.014),(.034,.032,.032)),PK,.02),(ell((-.050,-.078,.014),(.034,.032,.032)),PK,.02),(cap((0,-.095,-.052),(0,-.116,-.058),.020,.013),PK,.018)],octskin(),octpaint)
    eye((-.053,-.092,.016),.027,(.72,.47,.08),pupil='bar',look=(-.25,-1,.0),shut=PK if shut else None,white=(.72,.47,.08),ir=.92);d=Kflat((.012,.011,.012),.5);X=np.array([[(.054+q*.034*math.cos(a),-.116-.006*(1-q*q)+.030*(q*math.cos(a))**2,.016+q*.034*math.sin(a)) for a in np.linspace(0,6.283,26,endpoint=False)] for q in np.linspace(.02,1,6)]);grid('patch',X,d,True)
    P=lambda a:(math.sin(a)*.106,-math.cos(a)*.116+.012);tube('strapp',np.array([(*P(a),.055-.085*math.sin(a*.9)) for a in np.linspace(-1.35,.35,16)]),.0055,d)
    f=NT('trif');f.set(Base_Color=f.mix(f.noise(30,8),(.016,.018,.024),(.052,.056,.070)),Roughness=.75,Sheen_Weight=.5,Normal=f.bump(f.noise(160,4),.003,.7));go=metal('braid',(.72,.48,.15),.35);R=[];n=120;th=np.linspace(0,6.283,n,endpoint=False);tr=lambda a:np.cos((a+math.pi/2+math.pi/3)*3)*.5+.5   # brim turned up on three sides
    for t in np.linspace(0,1,14):
        r_=.108+.090*t;up=np.array([(1-tr(a))**1.3 for a in th]);R.append(np.stack([np.cos(th)*(r_-.060*t*up),np.sin(th)*(r_-.060*t*up)*1.04,.010+.088*t*up-.012*t*(1-up)],1))
    c0=(0,.040,.098);X=np.array(R)*(1.27,1.30,1.)+c0;grid('brim',X,f.m,True,1,.006);tube('bd',X[-1],.0062,go,True);lathe('crown',[(r_*1.27,z_) for r_,z_ in((.001,.108),(.055,.104),(.090,.080),(.106,.032),(.109,.005))],f.m,64,.06,c0,1,1.06)
B.HEAD|=dict(skerry=skerry,cupping=cupping,loveday=loveday)
def tentacle(P,R,tip,name='tent'):
    """an arm with its suckers on the inside. P is the line it follows, tip the way the suckers face at the end"""
    k=40;P=F_smooth(P,k);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=V(*tip);X=[];C=[];rr=R*(1-np.linspace(0,1,k)**1.15*.84);th=np.linspace(0,6.283,16,endpoint=False);U=[]
    for p,t,r in zip(P,T,rr):u=u-t*(u@t);u/=np.linalg.norm(u);w=np.cross(t,u);U.append(u);X.append([p+r*(u*math.cos(a)*.92+w*math.sin(a)) for a in th])
    o=grid(name,np.array(X),octskin(),True,1);v=np.array(X).reshape(-1,3);c=octpaint(v,v,np.tile(np.array(PK),(len(v),1)));a=o.data.attributes.new('col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.column_stack([np.clip(c,0,1),np.ones(len(v))]).astype('f4').ravel());L=K.Lot(1)
    for i in range(3,k-2):
        w=np.cross(T[i],U[i])
        for s in(-1,1):b_=P[i]+rr[i]*(U[i]*.80+w*s*.50);L.pole(b_,b_+(U[i]+w*s*.4)*rr[i]*.20,rr[i]*.25,rr[i]*.30,8)
    L.done('suck',Kflat((.66,.36,.30),.35),0,True);return P[-1],T[-1],U[-1]
def F_smooth(P,n):from scipy.interpolate import CubicSpline;P=np.array(P,float);return CubicSpline(np.linspace(0,1,len(P)),P)(np.linspace(0,1,n))
def spare_arms(t,r):
    R_,T_=r.G['spine01'];body=lambda X:np.asarray(X,float)@R_.T+T_;lo=min((min((o.matrix_world@Vector(c))[2] for c in o.bound_box) for o in bpy.data.objects if o.name.split('.')[0]=='boot' or o.name.startswith('boot')),default=T_[2]-1.25);q=F.PH
    for s in(-1,1):
        for i,(e,zz,out) in enumerate(((.62,.44,.47),(-.02,.30,.53))):
            w=.030*math.sin(q+i*1.7+s);E=V(s*out,-.20,zz+.10+w+(.16 if i==0 else -.06));P=[V(s*.10,.05,.36-.14*i),V(s*.26,.06,.40-.18*i),V(s*(out*.80),-.02,.26-.17*i+.5*w),V(s*(out+.05),-.14,zz-.10+w),E];P=body(P);p,d,u=tentacle(P,.058,(-s,-.3,.4));dz=V(s*.42,-.62,.18 if i==0 else .05);dz/=np.linalg.norm(dz);y=np.cross(dz,V(s,0,0));y/=np.linalg.norm(y);x=np.cross(y,dz);M_=np.stack([x,y,dz],1);MV.sword(lambda X,M_=M_,p=p:np.asarray(X,float)@M_.T*.66+p)
    for i in range(7):   # and she walks on the rest
        a=-math.pi/2+(i-3)*.80;c,d=math.cos(a),math.sin(a);w=.03*math.sin(q+i*2);tentacle([(c*.10,d*.08,lo+.34),(c*.20,d*.18,lo+.13),(c*.32,d*.30,lo+.040),(c*(.44+w),d*(.42+w),lo+.045),(c*(.50+w)-d*.07,d*(.48+w)+c*.07,lo+.075),(c*(.45+w)-d*.11,d*(.43+w)+c*.11,lo+.120)],.062,(0,0,-1),'leg')
F.PH=0.
def cowl(a,b_):
    """a monk's hood: close round the face, and spread over the shoulders"""
    def f(ez):
        root=link(bpy.data.objects.new('hatroot',None));m=C.clothm('hood2',a,b_,1200,.3,.5);zs=np.concatenate([np.linspace(.158,.10,9),np.linspace(.09,-.225,30)]);th=np.linspace(0,6.283,96,endpoint=False);X=[]
        for z in zs:
            r=np.interp(z,[-.225,-.19,-.155,-.12,-.06,.03,.09,.125,.145,.158],[.215,.190,.145,.124,.126,.124,.108,.080,.048,.002]);back=.035*np.exp(-((z-.05)/.09)**2);X.append(np.stack([np.sin(th)*r*(1+.018*np.sin(th*7+z*30)*(z<-.08)),-np.cos(th)*r*np.where(z<-.15,.86,1.06)+.012+back*np.clip(-np.cos(th),0,1)+.0,z+.004*np.sin(th*5)*(z<-.1)+0*th],1))
        X=np.array(X);n,k=X.shape[:2];t2=(th+math.pi)%(2*math.pi)-math.pi;hole=lambda i,j:(t2[j]/.74)**2+((zs[i]+.050)/.098)**2<1;Fc=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k) if not(hole(i,j) or hole(i,(j+1)%k) or hole(i+1,j))]
        o=mesh('cowl',X.reshape(-1,3).tolist(),Fc,m,True,1);W.rest_(o,X);q=o.modifiers.new('t','SOLIDIFY');q.thickness=.007;o.parent=root;A=np.linspace(0,6.283,60,endpoint=False);R=[]
        for q_ in A:
            ta=.77*math.sin(q_);z=-.050+.102*math.cos(q_);r=np.interp(z,[-.155,-.12,-.06,.03,.09],[.145,.124,.126,.124,.108])+.004;R.append((math.sin(ta)*r,-math.cos(ta)*r*1.06+.010,z))
        e=tube('hem',np.array(R),.0105,m,True);e.parent=root;return root
    return f
def tint(fn,a,b_):
    def f(ez):
        root=fn(ez);m=C.clothm('hood2',a,b_,1200,.3,.5)
        for o in root.children_recursive:
            if o.type in('MESH','CURVE'):o.data.materials.clear();o.data.materials.append(m)
        return root
    return f
def tarhat(ez):
    root=link(bpy.data.objects.new('hatroot',None));b0=set(bpy.data.objects);f=NT('tar');f.set(Base_Color=f.mix(f.noise(30,8),(.010,.011,.013),(.032,.034,.038)),Roughness=.32,Coat_Weight=.3,Normal=f.bump(f.noise(60,6),.003,.7));B.lathe('th',[(.001,.118),(.080,.116),(.090,.108),(.095,.050),(.100,.012),(.112,.004),(.145,.0),(.160,.010),(.158,.016),(.140,.008)],f.m,70,.05,(0,.0,.012),1,1.12);B.lathe('thb',[(.1005,.014),(.1035,.018),(.1010,.046),(.0980,.049)],Kflat((.055,.10,.22),.5),60,0,(0,0,.012),0,1.12);B.lathe('bdg',[(.001,.0),(.016,.0),(.018,-.004)],metal('bd',(.72,.48,.15),.3),20,0,(0,0,0),0);o=[o for o in bpy.data.objects if o.name.startswith('bdg')][-1];o.rotation_euler=(math.pi/2,0,0);o.location=(0,-.118,.052)
    for o in set(bpy.data.objects)-b0:o.parent=root
    return root
def tophat(ez):
    root=link(bpy.data.objects.new('hatroot',None));b0=set(bpy.data.objects);f=NT('felth');f.set(Base_Color=f.mix(f.noise(40,6),(.018,.018,.022),(.050,.052,.060)),Roughness=.5,Sheen_Weight=.6);B.lathe('topper',[(.001,.190),(.090,.190),(.097,.182),(.092,.100),(.096,.020),(.100,.004),(.128,.0),(.152,.010),(.158,.020)],f.m,64,.03,(0,.0,.012),1,1.12);B.lathe('ribbon',[(.0985,.010),(.1010,.014),(.0985,.046),(.0960,.049)],Kflat((.30,.035,.028),.5),60,0,(0,0,.012),0,1.12)
    for o in set(bpy.data.objects)-b0:o.parent=root
    return root
white=(.66,.64,.59);monk=lambda a,b_,sd,fat:dict(face=H.add(old('male','caucasian',1.,fat),{'head/head-age-incr':.15,'nose/nose-scale-horiz-incr':.3,'head/head-scale-horiz-incr':.4,'head/head-scale-vert-incr':.35},b('cheek/#-cheek-volume-incr',.3+.4*max(0,fat))),hat=cowl(a,b_),tone=(1.05,.88,.80),haircol=(white,.95),browcol=(.55,.53,.49),hair=False,cloth=dict(coat=(a,b_),scarf=(a,b_)),cut=dict(open=-1.),extra=growth(9000,lambda x,y,z:lipz(x,y,z),tash,lambda x,y,z:.040+0*x,sd,150,r=.00013,name='mtash',col=white,grey=.95,curl=.25),look=dict(skirt=.90,gap=.015,flare=1.5,dress=True),sc=1.16,wide=1.+.12*max(0,fat),hold='lantern')
W.CREW|=dict(
 skerry=dict(face=H.add(old('male','caucasian',.3,.2),{}),beast='skerry',hz=1.22,hat=W.bare,tone=(.28,.31,.34),hair=False,cloth=dict(coat=((.36,.21,.020),(.72,.47,.070)),scarf=((.20,.030,.020),(.46,.085,.055))),cut=dict(open=-1.),look=dict(skirt=.36,gap=.03,leg=((.022,.032,.055),(.070,.095,.150)),boot=((.030,.034,.030),(.085,.092,.080))),sc=.94),
 suet=dict(face=H.add(old('male','caucasian',.55,1.),{'head/head-fat-incr':.9,'head/head-round':.8,'nose/nose-scale-horiz-incr':.25,'nose/nose-volume-incr':.3,'chin/chin-width-incr':.5},b('cheek/#-cheek-volume-incr',1.)),hat=tophat,tone=(1.08,.84,.74),haircol=((.46,.20,.06),.15),browcol=(.36,.16,.05),hair=False,cloth=dict(coat=((.14,.026,.016),(.46,.080,.052)),scarf=((.45,.42,.34),(.80,.77,.66))),extra=growth(15000,jaw,down,lambda x,y,z:.034+0*x,84,0,r=.00013,name='whisk',col=(.46,.20,.06),grey=.1,curl=.6),look=dict(skirt=.30,gap=.20,leg=((.028,.028,.030),(.085,.085,.090)),boot=((.022,.013,.008),(.085,.050,.028)),apron=((.48,.45,.37),(.78,.74,.63))),sc=1.24,wide=1.26,mood={'mouth-corner-puller':.9}),
 wick=dict(face=H.add({M+'caucasian-female-old':1.,M+'universal-female-old-minmuscle-minweight':.8,M+'universal-female-old-minmuscle-averageweight':.2},LADY,{'head/head-age-incr':.3,'head/head-oval':.4},b('cheek/#-cheek-bones-incr',.7)),hat=W.bare,tone=(1.02,.91,.88),haircol=(white,.97),browcol=(.52,.50,.47),hair=False,cloth=dict(coat=((.020,.022,.030),(.080,.086,.108)),scarf=((.070,.022,.085),(.190,.075,.215))),cut=dict(open=-1.),extra=both_(swept(white,L=.085),bun(white,.090,.072,.052)),look=dict(skirt=.84,gap=.015,flare=1.7,dress=True),sc=1.20),
 cupping=dict(face=H.add(old('male','caucasian',.3,.5),{}),beast='cupping',hz=1.20,hat=W.bare,tone=(.16,.36,.10),hair=False,cloth=dict(coat=((.012,.080,.090),(.045,.220,.235)),scarf=((.40,.23,.03),(.74,.49,.10))),look=dict(skirt=.34,leg=((.040,.034,.026),(.120,.100,.075)),boot=((.025,.018,.013),(.090,.062,.042))),sc=1.10),
 loveday=dict(face=H.add(old('female','caucasian',.3,0.),{}),beast='loveday',hz=1.24,hat=W.bare,tone=(.78,.24,.24),hair=False,cloth=dict(coat=((.018,.030,.080),(.062,.100,.225)),scarf=((.45,.42,.34),(.72,.68,.58))),look=dict(skirt=.84,gap=.10,flare=1.7,dress=True),sc=1.22,hold='cutlass',extra2=spare_arms),
 broad1=monk((.030,.050,.110),(.100,.150,.290),86,.2),broad2=monk((.120,.034,.018),(.310,.100,.060),87,.9),
 guard=dict(face=H.add(old('male','caucasian',.3,0.),{'chin/chin-prominent-incr':.4,'head/head-scale-horiz-incr':.4,'head/head-scale-vert-incr':.3},b('cheek/#-cheek-bones-incr',.5)),hat=tarhat,tone=(1.0,.82,.72),haircol=((.10,.07,.045),.2),browcol=(.10,.07,.045),hair=False,cloth=dict(coat=((.016,.030,.085),(.058,.100,.230)),scarf=((.45,.43,.37),(.74,.71,.63))),look=dict(skirt=.30,leg=((.30,.29,.26),(.60,.58,.52)),boot=((.010,.010,.011),(.042,.040,.040))),sc=1.25,hold='cutlass',mood={'mouth-depression':.3}))
for b_ in('broad1','broad2'):W.CREW[b_]['seat']=(-.010,.96);W.CREW[b_]['sc']*=.96
W.CREW['loveday']['sc']*=.95
F.NAMES[:]='skerry suet wick cupping loveday broad1 broad2'.split();BIG=F.NAMES
if __name__=='__main__':
    a=sys.argv;from PIL import Image
    if a[1]=='guard':
        os.makedirs(a[2],exist_ok=True)
        for f in map(int,a[3:] or range(26)):
            pth=f'{a[2]}/guard_{f}.png'
            if os.path.exists(pth[:-4]+'_s.png') and not a[3:]:continue
            t=time.time();s=stage(8,2,14,pad=256);q=dpose(f)
            if f<10 or f>17:q.lean=.06;q.head=(q.head[0],.02,q.head[2])
            root,l=dress_up('guard',q);spin(root,l,16,8,2,1.25,oxy=(120,164),cell=240,pad=256);shoot(pth);shade(pth[:-4]+'_s.png',16,8,150,(54,92));print('guard',f,round(time.time()-t,1),flush=True)
    else:
        s0=F.sprite
        def sprite(who,k,path,n=8,cols=8):F.PH=k*math.pi/4;s0(who,k,path,n,cols)
        if a[1]=='look':
            R=[]
            for w in a[2:]:
                t=time.time();q=Image.new('RGB',(1084,300),(38,58,70));face(w,False,f'/tmp/f_{w}.png');x=Image.open(f'/tmp/f_{w}.png');q.paste(x,(0,0),x);x=None;s=stage(4,1,12);p=standing(w,0);r_,l=dress_up(w,p);spin(r_,l,4,4,1,W.CREW[w]['sc']);shoot(f'/tmp/s_{w}.png');x=Image.open(f'/tmp/s_{w}.png');q.paste((62,72,36),(300,0,1084,300));q.paste(x,(300,60),x);R.append(np.asarray(q));print(w,round(time.time()-t,1),flush=True)
            Image.fromarray(np.concatenate(R)).save('/tmp/folk.png')
        else:
            os.makedirs(a[2],exist_ok=True)
            for w in a[3:] or BIG:
                for k in range(8 if a[1]=='sprites' else 2):
                    f=f'{a[2]}/{w}_{k}.png'
                    if os.path.exists(f) and (a[1]!='sprites' or os.path.exists(f[:-4]+'_s.png')):continue
                    if a[1]=='sprites' and k in(3,4,7):
                        import shutil
                        for e in('.png','_s.png'):shutil.copy(f"{a[2]}/{w}_{ {3:1,4:0,7:5}[k]}{e}",f[:-4]+e)
                        continue
                    t=time.time();sprite(w,k,f) if a[1]=='sprites' else face(w,k==1,f);print(w,k,round(time.time()-t,1),flush=True)
