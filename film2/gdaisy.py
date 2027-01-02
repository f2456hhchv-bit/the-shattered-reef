# Daisy, a miniature dachshund, chocolate and tan, from three photographs.  python3 gdaisy.py look F F ... | OUT F F ...
# 0-7 trot, 8-13 run, 14-15 stand, 16-17 sit, 18 bark, 19-20 asleep, 21-22 dig
import sys,os,time;ARG=sys.argv[:];sys.argv=['x'];from gbeasts import *;from gland import *;from glossmove import gstage;from gbeasts import limb;import creatures as CR
from mathutils import Euler
CH=(.150,.042,.014);CD=(.120,.033,.012);TN=(.74,.29,.055);PK=(.50,.20,.14);LV=(.190,.062,.042)
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mt0=mt
def mt(*a,**k):k.setdefault('bump',.0012);return mt0(*a,**k)
def grp(f,loc,rot):
    b=set(bpy.data.objects);f();n=[o for o in bpy.data.objects if o not in b and o.parent is None];e=link(bpy.data.objects.new('g',None));bpy.context.view_layer.update()
    for o in n:o.parent=e
    e.location=tuple(loc);e.scale=(1.20,)*3;e.rotation_euler=Euler(rot,'XYZ');return e
def head(ear=0.,mouth=0.,shut=False,look=0.):
    coat=shiny('coat',.34,.38,.10,(40,.0012));tan=mt(tuple(.8*x for x in TN),tuple(min(1,1.15*x) for x in TN),6.,.3,coat=.6)
    def paint(v,n,c):
        x,y,z=np.abs(v[:,0]),v[:,1],v[:,2];c=np.array(c,float).copy();mix=lambda k,q:c*(1-k[:,None])+np.array(q)*k[:,None]
        c=mix(ss(-y,.10,.27)*.55*ss(z,-.06,.0),(.34,.125,.060))                                       # the bridge of the nose, redder
        c=mix(ss(x+.35*ss(-z,.035,.09),.030,.060)*ss(-y,.105,.145)*ss(-z,-.005,.030),TN);c=mix(ss(-z,.075,.10)*ss(-y,-.02,.08),TN)
        for (X,Y,Z),r,q in(((.048,-.120,.122),.030,TN),):d=np.sqrt((x-X)**2+((y-Y)*.8)**2+(z-Z)**2);c=mix(1-ss(d,r*.72,r*1.05),q)
        d=np.sqrt((x-.080)**2+(y+.118)**2+(z-.040)**2);c=mix((1-ss(d,.058,.076))*.75,(.36,.135,.085));return c
    clay([(ell((0,.025,.035),(.132,.145,.122)),CH,.01),(ell((0,-.075,.015),(.108,.085,.088)),CH,.05),(cap((0,-.10,-.028),(0,-.245,-.046),.086,.064),CH,.045)]+[(ell((s*.045,-.150,-.060),(.050,.085,.040)),CH,.03) for s in(-1,1)]+[(ell((s*.060,-.082,.090),(.060,.058,.030)),CH,.03) for s in(-1,1)],coat,paint,k=2.8,res=.0062,name='skull')
    a=.10+.75*mouth;j0=V(0,-.075,-.088);d=V(0,-cos(a),-sin(a)*.8);limb('jaw',np.array([j0,j0+d*.09,j0+d*.165]),[.050,.043,.032],tan,20,.8)
    if mouth>.2:limb('tg',np.array([j0+V(0,-.05,.030),j0+d*.10+V(0,0,.040),j0+d*.170+V(0,0,.030)]),[.022,.030,.022],mt((.85,.22,.26),(1.,.42,.44),4.,.15,coat=1.),16,.5);orb(tuple(j0+V(0,-.10,.030)),.040,mt((.20,.02,.03),rough=.3),(1,1.3,.6))
    nm=mt(tuple(.8*x for x in LV),tuple(1.4*x for x in LV),8.,.16,coat=1.);orb((0,-.306,-.022),.049,nm,(1.16,.80,.86));[orb((s*.024,-.338,-.028),.0115,mt((.030,.010,.010),rough=.5),(1,.7,.9),12) for s in(-1,1)]
    for s in(-1,1):
        # the ear: stands out from the head, folds, and hangs
        q=[V(s*.100,.040,.088),V(s*(.150+.02*ear),.022,.098+.03*ear),V(s*(.192+.055*ear),.006,.050+.060*ear),V(s*(.206+.095*ear),-.006,-.020+.090*ear),V(s*(.206+.135*ear),-.014,-.094+.120*ear),V(s*(.200+.165*ear),-.018,-.152+.155*ear)];R=[(.044,.046,.038),(.040,.070,.034),(.032,.090,.046),(.028,.106,.056),(.027,.104,.056),(.026,.078,.042)]
        q=smooth(q,13);R=np.stack([np.interp(lin(0,5,13),range(6),[r_[k] for r_ in R]) for k in range(3)],1)
        clay([(ell(tuple(a_),tuple(b_)),CH,.030) for i,(a_,b_) in enumerate(zip(q,R[:]))],coat,None,k=3.2,res=.0066,name='ear');orb(tuple(q[2]+V(s*.004,-.046,-.022)),.027,mt(tuple(.8*x for x in PK),PK,6.,.4,coat=.3),(.95,.55,.8))
        p=V(s*.060,-.103,.040)
        if shut:tube('lid',np.array([p+V(s*.0+.044*cos(t),-.040-.012*sin(t),-.006-.022*sin(t)) for t in lin(0,pi,14)]),.0085,mt((.045,.014,.010),rough=.4));continue
        r=.054;u=V(s*.44,-1,.30);u/=np.linalg.norm(u);e=V(look*.012,0,0);a_=mt((.36,.120,.016),(.43,.150,.020),3.,.08,coat=1.,bump=0.)
        orb(tuple(p+V(0,.012,0)),1.10*r,mt((.24,.080,.048),(.27,.095,.058),3.,.4,coat=.3),(1,.92,1));orb(tuple(p+V(s*.006,.001,-.004)),r,mt((.95,.92,.86),rough=.1,coat=1.),(1,.90,1));orb(tuple(p+u*r*.13+e),.985*r,a_,(1,.96,1));orb(tuple(p+u*r*.56+e),.645*r,mt((.020,.008,.004),rough=.06,coat=1.),(1,.80,1));orb(tuple(p+u*r*.98+e+V(.011,0,.014)),.13*r,HI(),(1,.8,1),12)
def leg(a,k,b,tan_,coat,s,front):
    """shoulder, knee, paw"""
    P=smooth([a,k,b],12);limb('l1',P[:7],lin(.062,.047,7),coat,16);limb('l2',P[5:],lin(.0480,.041,7),tan_,16);orb(tuple(b+V(0,-.022,.002)),.053,tan_,(1,1.30,.72));[orb(tuple(b+V(x,-.078,-.014)),.0115,mt((.030,.018,.016),rough=.25,coat=1.),(.8,1.3,.8),10) for x in(-.026,0,.026)]
def daisy(f):
    tan=mt(tuple(.8*x for x in TN),tuple(min(1,1.12*x) for x in TN),6.,.3,coat=.6);cm=mt(tuple(.95*x for x in CH),tuple(1.05*x for x in CH),5.,.34,coat=.4);coat=shiny('coat',.34,.38,.10,(40,.0012))
    z=.275;hp=V(0,.300,z);ch=V(0,-.235,z+.012);hd=V(0,-.395,z+.300);rot=V(-.07,0.,0.);ear=.0;mo=0.;shut=False;tail=(.0,.55);mid=V(0,.03,z+.004);look=0.
    F=[V(s*.082,-.245,.030) for s in(-1,1)];B_=[V(s*.088,.325,.030) for s in(-1,1)];lift=0
    if f<8:
        ph=f/8*2*pi;z+=.012*cos(ph*2);hp[2]=z+.006*sin(ph*2);ch[2]=z+.016;hd+=V(0,.012*sin(ph*2),.016*cos(ph*2+.5));ear=.16+.13*cos(ph*2+1.6);tail=(.28*sin(ph),.75);rot=V(-.06+.03*sin(ph*2),.03*sin(ph),0)
        for i,s in enumerate((-1,1)):
            for L,o in((F,0 if s<0 else pi),(B_,pi if s<0 else 0)):q=ph+o;L[i]+=V(0,-.085*cos(q),max(0,sin(q))*.070)
    elif f<14:
        ph=(f-8)/6*2*pi;k=sin(ph);lift=max(0,cos(ph))*.055;st=cos(ph);hp=V(0,.300-.035*(1-st)*.9,z+lift+.030*sin(ph+.6));ch=V(0,-.235-.050*st,z+.02+lift-.030*sin(ph+.3));mid=(hp+ch)/2+V(0,0,-.045*st+.025);hd=ch+V(0,-.215-.02*st,.215+.02*k);rot=V(-.10+.08*k,0,0);ear=.62+.34*sin(ph+.8);tail=(.0,.35+.25*k);mo=.25
        for i,s in enumerate((-1,1)):F[i]+=V(0,-.20*st+.02*s,lift+max(0,-sin(ph+.25*s))*.075+.02*max(0,st));B_[i]+=V(0,.19*st-.03*s-.02,lift+max(0,sin(ph+.25*s))*.075+.03*max(0,st))
    elif f<16:k=f-14;tail=((-.30,.30)[k],.85);ear=.03*k;hd[2]+=.004*k;look=.0
    elif f<18:
        k=f-16;hp=V(0,.155,.145);ch=V(0,-.130,.345);mid=V(0,.045,.235);hd=V(0,-.255,.640);tail=((-.36,.36)[k],.10);rot=V(-.12,(.10,.06)[k],0);F=[V(s*.072,-.175,.030) for s in(-1,1)];B_=[V(s*.150,-.030,.030) for s in(-1,1)]
    elif f==18:hd+=V(0,-.01,.035);rot=V(-.34,0,0);mo=1.;ear=.30;tail=(.15,1.05);F=[q+V(0,-.02,.012) for q in F];ch[2]+=.022
    elif f<21:k=f-19;shut=True
    else:k=f-21;hp=V(0,.290,.325);ch=V(0,-.190,.190);mid=V(0,.06,.275);hd=V(0,-.400,.250);rot=V(.55,0,(.07,-.07)[k]);ear=.20;tail=((-.34,.34)[k],1.15);F=[V(-.070,(-.42,-.20)[k],(.075,.020)[k]),V(.070,(-.20,-.42)[k],(.020,.075)[k])]
    if f in(19,20):      # curled up tight, nose to tail
        n=13;A=lin(-1.55,2.95,n);br=1+.035*k;P=np.stack([.178*np.cos(A),.165*np.sin(A)+.06,0*A+.120*br],1);R=np.interp(lin(0,1,n),[0,.2,.5,.8,1],[.112,.132,.138,.140,.118])*br;o=V(0,0,.12)
        pt=lambda v,nn,c:np.array(c,float)*(1+.55*ss(nn[:,2],.25,.95))[:,None]
        clay([(cap(tuple(P[i]-o),tuple(P[i+1]-o),R[i],R[i+1]),CH,.03) for i in range(n-1)]+[(ell((-.005,.055,-.010),(.150,.140,.108)),CH,.05),(ell((-.172,.020,.072),(.085,.118,.105)),CH,.018),(ell((.138,-.050,.066),(.080,.098,.098)),CH,.018),(ell((.02,.215,.01),(.150,.070,.100)),CH,.05)],coat,pt,at=(0,0,.12),k=2.6,res=.0072)
        N0=V(.055,-.150,.165);hp_=V(-.035,-.225,.205);rd=mt((.60,.025,.018),(.96,.12,.06),4.,.18,coat=1.);d=hp_-N0;d/=np.linalg.norm(d);c0=N0+d*.012;e1=np.cross(d,V(0,0,1));e1/=np.linalg.norm(e1);e2=np.cross(e1,d);tube('col',np.array([c0+e1*.116*cos(t)+e2*.116*sin(t) for t in lin(0,2*pi,41)[:-1]]),.022,rd,True)
        grp(lambda:head(.06,0,True),hp_,(.16,-.10,-.78))
        for q,y_ in((V(-.005,-.372,.034),.45),(V(-.255,-.135,.034),.35)):      # a front paw under the chin, a back paw beside the nose
            w_=V(sin(y_)*-1,-cos(y_),0)*.5;limb('pw',np.array([q-w_*.20+V(0,0,.035),q-w_*.08+V(0,0,.008),q]),[.050,.046,.044],tan,16);orb(tuple(q+w_*.05),.054,tan,(1,1.1,.74));[orb(tuple(q+w_*.150+V(w_[1]*x*2,-w_[0]*x*2,-.012)),.0115,mt((.030,.018,.016),rough=.25,coat=1.),(.9,1.1,.8),10) for x in(-.022,0,.022)]
        limb('tl',smooth([P[-1]+V(0,0,-.03),P[-1]+V(-.10,-.10,-.06),V(-.290,-.17,.040),V(-.20,-.345,.034),V(-.04,-.395,.030)],18),lin(.042,.0115,18),cm,14);return
    at=V(0,0,z);nk=ch+V(0,-.045,.055);Q=smooth([hp+V(0,.055,-.005),hp,mid,ch,ch+V(0,-.060,.015)],13);R=np.interp(lin(0,1,13),[0,.22,.5,.78,1],[.088,.128,.116,.146,.108])
    def paint(v,nn,c):
        p=v+at;x=np.abs(p[:,0]);c=np.array(c,float).copy();q=ch+V(0,-.120,-.040);d=np.sqrt((x-.048)**2+(p[:,1]-q[1])**2*.5+(p[:,2]-q[2])**2);k_=(1-ss(d,.026,.040))*(p[:,1]<ch[1]-.04);c=c*(1-k_[:,None])+np.array(TN)*k_[:,None];u=hp+V(0,.16,-.045);d=np.sqrt(x**2+(p[:,1]-u[1])**2+(p[:,2]-u[2])**2);k_=1-ss(d,.050,.072);c=c*(1-k_[:,None])+np.array(TN)*k_[:,None];return c*(1+.55*ss(nn[:,2],.25,.95))[:,None]
    N=[nk+(hd+V(0,.045,-.035)-nk)*t for t in(0,.5,1.)];sh=[(ell(tuple(b+V(s*.078,.0,-.030)),(.062,.085,.098)),CH,.035) for b in(ch,) for s in(-1,1)]+[(ell(tuple(hp+V(s*.082,.005,-.020)),(.070,.105,.110)),CH,.035) for s in(-1,1)]
    clay_([(cap(tuple(Q[i]),tuple(Q[i+1]),R[i],R[i+1]),CH,.03) for i in range(12)]+[(cap(tuple(N[i]),tuple(N[i+1]),(.108,.092,.086)[i],(.108,.092,.086)[i+1]),CH,.05) for i in range(2)]+sh,coat,paint,at=at,res=.0066)
    for i,s in enumerate((-1,1)):
        a=ch+V(s*.082,.0,-.070);leg(a,(a+F[i])/2+V(s*.008,.016,0),F[i],tan,cm,s,True);a=hp+V(s*.088,.010,-.070);kn=(a+B_[i])/2+V(s*.012,-.040,.0)
        if f in(16,17):orb((s*.128,.085,.120),.098,cm,(.75,1.15,1.05),28);a=V(s*.140,.120,.070);kn=V(s*.155,.05,.045)
        leg(a,kn,B_[i],tan,cm,s,False)
    b=hp+V(0,.125,.040);w,u=tail;limb('tl',smooth([b-V(0,.05,.0),b+V(w*.10,.085,.030+.05*u),b+V(w*.30,.165*(1-.2*u),.060+.14*u),b+V(w*.62,.240*(1-.35*u),.070+.27*u)],16),lin(.044,.0115,16),cm,14)
    d=(N[2]-N[0]);d/=np.linalg.norm(d);c0=N[0]+d*.095;e1=V(1,0,0);e2=np.cross(d,e1);rd=mt((.60,.025,.018),(.96,.12,.06),4.,.18,coat=1.);tube('col',np.array([c0+e1*.112*cos(t)+e2*.118*sin(t) for t in lin(0,2*pi,41)[:-1]]),.021,rd,True);g=mt((.86,.46,.03),(1.,.78,.16),4.,.14,coat=1.,met=.3);fr=c0+V(0,-.135,-.062);orb(tuple(fr),.034,g,(1,.35,1))
    grp(lambda:head(ear,mo,shut,look),hd,tuple(rot))
W_,H_,OX,OY=88,80,44,58;N_=23;CR.JOB['daisy']=(daisy,N_,1.0,1.,(W_,H_,OX,OY))
def one(f,path,half=False):
    """eight headings a sheet. half=True gives the eight in between"""
    w=W_;h=H_;P_=w*2+8;s=gstage(4,2,28,65,P_);s.render.resolution_percentage=int(os.environ.get('BIG','100'));s.cycles.samples=int(os.environ.get('SPP','28'));b0=set(bpy.data.objects);daisy(f);L=[o for o in bpy.data.objects if o not in b0 and o.parent is None];root=link(bpy.data.objects.new('cr',None));bpy.context.view_layer.update()
    for o in L:o.parent=root
    root.rotation_euler=(0,0,pi/8 if half else 0);spin(root,0,8,4,2,1.0,pad=P_,cell=w*2,oxy=(OX*2,OY*2+(w-h)));(FACE_:=os.environ.get('FACE')) and [setattr(s.render,k,v) for k,v in dict(use_border=True,use_crop_to_border=True,border_min_x=.55/4+.25*0 if 0 else 0.,border_max_x=.5,border_min_y=.5,border_max_y=1.).items()];shoot(path+'.png')
    if FACE_:return
    pd=int(w*1.5)+20;shade(path+'_s.png',8,4,pd,(int(pd*.36),int(pd*.62)))
from sprites import spin,shoot;shade=CR.shade
if __name__=='__main__':
    from PIL import Image;a=ARG;lk=a[1]=='look';FC=os.environ.get('FACE');d='/tmp/dz' if lk else a[1];os.makedirs(d,exist_ok=True);R=[]
    for f in map(int,a[2:]):
        for hf in((False,) if lk else (False,True)):t=time.time();one(f,f'{d}/daisy_{f}'+('b' if hf else ''),hf);print('did',f,hf,round(time.time()-t,1),flush=True)
        if lk:q=np.asarray(Image.open(f'{d}/daisy_{f}.png').convert('RGBA')).astype(float);R.append(q[...,:3]*(q[...,3:]/255)+np.array((226,186,140))*(1-q[...,3:]/255))
    if lk:Image.fromarray(np.concatenate(R).astype('u1')).save('/tmp/dz.png')
