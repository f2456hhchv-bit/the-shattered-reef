# the big-headed people, moving: every pose the old figures had, read off limb by limb and given to shorter, rounder limbs
import sys,functools;from gloss import *;import moves as MV,rig,captain as C,gprops as GP
J_=MV.J_;nz=MV.nz
TH,SH,UA,FA=.175,.170,.165,.150      # thigh, shin, upper arm, forearm
def chunk(r=1.7):
    """tools with some weight to them"""
    st=lambda:mt((.46,.54,.66),(.80,.87,.96),2.5,.24,met=.45,bump=.0,coat=.9);ash=lambda:mt((.26,.12,.045),(.58,.33,.14),7.,.35,coat=.5,st=(7,7,.7));dk=lambda:mt((.09,.035,.015),(.24,.11,.05),8.,.35,coat=.5)
    if not hasattr(MV,'_rod'):MV._rod,MV._pl=MV.rod_,MV.plate
    MV.ash,MV.steel,MV.dark=ash,st,dk;MV.rod_=lambda T,a,b,r0,m,r2=None,n=18:MV._rod(T,a,b,r0*r,m,None if r2 is None else r2*r,n);MV.plate=lambda T,out,th,m,nm='blade':MV._pl(T,[(x*1.15,z) for x,z in out] if 0 else out,th*2.2,m,nm)
def ik(S,T_,a,b,pole):
    d=T_-S;D=np.linalg.norm(d);d=d/D;D=min(D,(a+b)*.995);c=(a*a+D*D-b*b)/(2*a*D);pl=pole-S;pl=pl-d*(pl@d);pl=pl/(np.linalg.norm(pl)+1e-9);return S+d*a*c+pl*a*math.sqrt(max(0,1-c*c)),S+d*D
LOOKS=dict(boy=dict(vest=(.46,.045,.028),trou=(.075,.130,.235),sash=(.62,.040,.030),skin=SKIN,head=boyhead),axolotl=dict(vest=(.060,.125,.255),trou=(.085,.115,.165),sash=(.60,.035,.035),skin=Pk,head=axohead,strap=True),octopus=dict(vest=(.030,.130,.115),trou=(.065,.060,.065),sash=(.24,.050,.030),skin=O,head=octohead,long=1))
STRIDE=dict(run=1.55,walk=1.32)
def legs_(pose):
    q=rig.Rig.__new__(rig.Rig);q.__dict__.update(C.R0.__dict__);q.L={};pose(q,0.);q.solve();at=lambda b:J_(q,b);Rp=q.G['spine05'][0];o={}
    for sd in 'LR':g=1 if sd=='L' else -1;h,k,a=at('upperleg01.'+sd),at('lowerleg01.'+sd),at('foot.'+sd);H_=Rp@V(g*.085,0,-.02);o[sd]=[H_,H_+nz(k-h)*TH+nz(a-k)*SH,q.G['foot.'+sd][0]]
    return o
@functools.lru_cache(None)
def cycle(kind):
    """the recorded steps, refitted to short legs: longer strides, feet that stay on the ground while they're down, and a body that rises and falls smoothly"""
    from scipy.ndimage import gaussian_filter1d as gf;chunk();F=[legs_((MV.run if kind=='run' else MV.walk)(k/16)) for k in range(16)];kx=STRIDE[kind];LL=(TH+SH)*.995;A={};Hh={};RF={};lo={}
    for sd in 'LR':
        Hh[sd]=np.array([f[sd][0] for f in F]);a=np.array([f[sd][1] for f in F]);a[:,1]=Hh[sd][:,1].mean()+(a[:,1]-Hh[sd][:,1].mean())*kx;A[sd]=gf(a,.6,axis=0,mode='wrap');RF[sd]=[f[sd][2] for f in F];lo[sd]=np.array([min((A[sd][i]+RF[sd][i]@V(0,y,-.085))[2] for y in(-.17,.05)) for i in range(16)])
    need=-np.minimum(lo['L'],lo['R']);sm=gf(need,2.,mode='wrap');bz=sm.mean()+(sm-sm.mean())*.75-(.012 if kind=='run' else .008);out=[]
    for i in range(16):
        L={}
        for sd in 'LR':
            f=lo[sd][i]+bz[i];down=-lo[sd][i]>need[i]-.035;a=A[sd][i].copy();h=Hh[sd][i]
            if f<0 or down and f<.05:a[2]-=f
            d=a-h;n=np.linalg.norm(d)
            if n>LL:a=h+d*LL/n
            Kn,An=ik(h,a,TH,SH,h+V(0,-2.,-.2));L[sd]=(h,Kn,An,RF[sd][i])
        out.append((L,bz[i]))
    return out
def figure(pose,look='boy'):
    """returns the root and how far to lift it, as hero.hero does"""
    K_=LOOKS[look];skin=K_['skin'];chunk();before=set(bpy.data.objects);q=rig.Rig.__new__(rig.Rig);q.__dict__.update(C.R0.__dict__);q.L={};pose(q,0.);q.solve();at=lambda b:J_(q,b)
    Rc=q.G['spine02'][0];Rp=q.G['spine05'][0];yw=math.atan2(Rc[1,0],Rc[0,0]);hy,hpit,hr=pose.head;Rh=rig.rot((0,0,1),yw*.55+hy)@rig.rot((1,0,0),hpit*.6+pose.lean*.35)@rig.rot((0,1,0),hr)
    lo={};L={}
    for sd in 'LR':
        g=1 if sd=='L' else -1;h,k,a=at('upperleg01.'+sd),at('lowerleg01.'+sd),at('foot.'+sd);t=at('toe1-1.'+sd);H_=Rp@V(g*.085,0,-.02);Kn=H_+nz(k-h)*TH;An=Kn+nz(a-k)*SH;ft=nz(t-a);f0=nz(q.h['toe1-1.'+sd]-q.h['foot.'+sd]);RF=q.G['foot.'+sd][0];L[sd]=(H_,Kn,An,RF)
        lo[sd]=min((An+RF@V(0,y,-.085))[2] for y in(-.17,.05))
    base=V(0,0,-min(lo.values()));S_={};A_={}
    if getattr(pose,'cyc',None):c_=cycle(pose.cyc[0])[pose.cyc[1]];L=c_[0];base=V(0,0,c_[1]);pose.lift=0.
    for sd in 'LR':
        g=1 if sd=='L' else -1;s0,e0,w0=at('upperarm01.'+sd),at('lowerarm01.'+sd),at('wrist.'+sd);Sh=Rc@V(g*.172,0,.285);E=Sh+nz(e0-s0)*UA;W_=E+nz(w0-e0)*FA;S_[sd]=Sh;kn=q.at('wrist.'+sd,(q.h['finger2-1.'+sd]+q.h['finger5-1.'+sd])/2);A_[sd]=[Sh,E,W_,nz(kn-w0)]
    tool=None;TS=1.22
    if isinstance(pose,MV.Bow):
        Sh,E,W_,f=A_['L'];off=W_+f*.055-pose.bow;nk=pose.nock+off;E2,W2=ik(S_['R'],nk+V(-.01,.085,.01),UA,FA,V(-.55,.35,.50));A_['R'][1:]=[E2,W2,nz(nk-W2)];tool=('bow',off)
    elif pose.held is not None:
        gp,M=pose.held;Sh,E,W_,f=A_['R'];gh=W_+f*.055;tool=(pose.tool,gh,M)
        if pose.L is not None and pose.L[0]=='on':T_=gh+M@(V(*pose.L[1])*TS*.78);E2,W2=ik(S_['L'],T_+V(0,.05,0),UA,FA,S_['L']+V(.5,.3,-.4));A_['L'][1:]=[E2,W2,nz(T_-W2+V(0,-1e-3,0))]
    # ---- one skin for the body
    zc=.50;OFF=base-V(0,0,zc);loc=lambda f,R,o:(lambda P:f((P-(o+OFF))@R));cp=lambda a,b,r0,r1:cap(tuple(a+OFF),tuple(b+OFF),r0,r1);el=lambda f,o,R=np.eye(3):loc(f,R,o);B=(.155,.070,.032);CF=(.70,.62,.48);P=[];Z0=V(0,0,0)
    for sd in 'LR':
        H_,Kn,An,RF=L[sd];d=nz(Kn-An);P+=[(cp(An,An+d*.10,.070,.080),B,.01),(el(ell((0,-.060,-.030),(.080,.132,.060)),An,RF),B,.04),(el(lambda p:np.maximum(ell((0,-.055,-.075),(.086,.138,.022))(p),-9),An,RF),(.055,.025,.014),.006),(cp(An+d*.105,An+d*.125,.096,.098),(.27,.13,.060),.006),(cp(An+d*.15,Kn,.078,.088),K_['trou'],.003),(cp(Kn,H_,.088,.098),K_['trou'],.02)]
    up=lambda f:loc(f,Rc,Z0);U=.49;T_=lambda c,r:up(ell((c[0],c[1],c[2]-U),r));lg=K_.get('long',0)
    P+=[(loc(ell((0,0,0),(.168,.128,.100)),Rp,Z0),K_['trou'],.03),(T_((0,0,.67),(.185,.135,.185)),SHIRT,.012),(up(cap((0,0,.80-U),(0,0,.92-U),.075,.075)),skin,.02),(up(lambda p:np.maximum(ell((0,.012,.665-U),(.212,.158,.205))(p),(.50-.16*lg-U)-p[...,2])),K_['vest'],.006)]
    if lg:P+=[(loc(lambda p:np.maximum(np.maximum(ell((0,.02,.42-U),(.240,.195,.30))(p),p[...,2]-.07),.24-U-p[...,2]),Rp,Z0),K_['vest'],.02)]
    for sd in 'LR':
        g=1 if sd=='L' else -1;Sh,E,W_,f=A_[sd];P+=[(cp(Sh,E,.078,.070),SHIRT,.018),(cp(E,E*.35+W_*.65,.070,.080),SHIRT,.02),(cp(E*.22+W_*.78,E*.12+W_*.88,.062,.062),CF,.008),(cp(W_,W_+f*.055,.050,.058),skin,.012)]
        th=nz(np.cross(f,V(g,0,0))+V(-g*.5,-.5,.3));P+=[(cp(W_+f*.02,W_+f*.045+th*.055,.024,.021),skin,.012)]
    cut=[(up(lambda p:np.maximum(np.maximum(np.abs(p[...,0])-(.030+.33*np.clip(p[...,2]+U-.60,0,1)),p[...,1]+.118),.585-U-p[...,2])),SHIRT,.006)]
    def paint(v,n,c):w=(v-OFF)@Rc;z=w[:,2]+U;f=1-.20*np.clip(np.sin(z*52+np.abs(w[:,0])*26+w[:,1]*9)-.35,0,1);return c*f[:,None]
    clay(P,shiny('cloth',.40,.30,.05),paint,cut,at=(0,0,zc))
    # ---- what's fastened on to it
    br=mt((.11,.045,.018),(.28,.125,.055),8.,.35,coat=.5);g_=metal('gold',(1.,.66,.16),.16);a=lin(0,2*pi,50)[:-1];E_=-.004 if not lg else .022;sa=mt(tuple(x*.55 for x in K_['sash']),K_['sash'],7.,.45,coat=.2);Rb=Rp;W=lambda P,R=Rb:(np.asarray(P,float)-V(0,0,U))@R.T+base
    for z,r,m in((.515,.021,sa),(.538,.021,sa),(.562,.019,sa),(.540,.017,br)):tube('belt',W([((.190+E_+.010*(m is br))*cos(t),(.143+E_+.012*(m is br))*sin(t),z+.010*sin(t)*(m is br)) for t in a]),r,m,True)
    u=.040;y=-.178-E_;tube('bk',W([(-u,y,.540-u),(u,y,.540-u),(u,y,.540+u),(-u,y,.540+u)]),.011,g_,True);sw=pose.wind*.10
    for s in((1,) if not lg else (1,-1)):grid('tail',W(np.array([[(s*(.125+.05*k)+.035*v,-.135-E_-.02*sin(k*3)+sw*k*k,.535-.20*k-.02*v) for v in lin(-1,1,6)] for k in lin(0,1,10)]).reshape(-1,3)).reshape(10,6,3),sa,False,1,.014)
    for s in(-1,1):[orb(tuple(W([(s*.085,-.140-.012*(z<.7),z)],Rc)[0]),.014,g_,(1,.6,1),12) for z in(.64,.71,.78)]
    for sd in 'LR':H_,Kn,An,RF=L[sd];F=lambda P:np.asarray(P,float)@RF.T+An+base;tube('st',F([(.082*cos(t),-.02+.092*sin(t),.030) for t in a]),.011,br,True);tube('b2',F([(-.024,-.118,.010),(.024,-.118,.010),(.024,-.114,.052),(-.024,-.114,.052)]),.007,g_,True)
    if K_.get('strap'):tube('sp',W(smooth([(-.16,-.085,.82),(-.05,-.170,.70),(.09,-.178,.58)],20),Rc),.020,br)
    if tool:
        if tool[0]=='bow':pose.bow=pose.bow+tool[1]+base;pose.nock=pose.nock+tool[1]+base;pose.kit(q)
        elif tool[0]:_,gh,M=tool;MV.TOOLS[tool[0]](lambda P:np.asarray(P,float)*TS@M.T+gh+base)
    bpy.context.view_layer.update();mid=set(bpy.data.objects);K_['head']();hd=link(bpy.data.objects.new('hd',None));bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-mid-{hd}:
        if o.parent is None:o.parent=hd
    nk=Rc@V(0,0,.90-U)+base;hc=nk+Rh@V(0,0,.232);M4=np.eye(4);M4[:3,:3]=Rh;M4[:3,3]=hc;hd.matrix_world=Matrix(M4.tolist());root=link(bpy.data.objects.new('hero',None));bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-before-{root}:
        if o.parent is None:o.parent=root
    return root,getattr(pose,'lift',0.)*.8
SUN=(.55,.42,-.95)
def bowkit(s,r):
    g=s.bow;m=mt((.34,.145,.050),(.78,.42,.17),5.,.3,coat=.7);b=s.dr;a=np.linspace(-1,1,21);ca,sa=cos(.72),sin(.72);X=lambda y,z:g+V(z*sa,-y,z*ca);limb('bow',np.array([X(.03-(.15+.10*b)*x*x+.05*x**4,.46*x*(1-.06*b)) for x in a]),.030-.013*np.abs(a),m,12);e=(.03-(.15+.10*b)+.05,.46*(1-.06*b));nk=s.nock;tube('string',np.array([X(e[0],e[1]),nk if b>.05 else X(e[0],0),X(e[0],-e[1])]),.008,mt((1.,.95,.80),rough=.5));gd=GP.GOLD();[orb(tuple(X(e[0],t*e[1])),.026,gd,seg=12) for t in(-1,1)];tube('wr',np.array([X(.03,z) for z in lin(-.07,.07,8)]),.036,mt((.55,.05,.035),(.86,.13,.07),6.,.3,coat=.6))
    if s.arrow:cylm('ar',nk,g+V(0,-.10,0),.012,mt((.90,.62,.32),rough=.4));cylm('tip',g+V(0,-.10,0),g+V(0,-.19,0),.028,GP.ST(),12,.001);orb(tuple(nk),.026,mt((.95,.20,.10),rough=.4),(.5,1.6,1.),10)
MV.Bow.kit=bowkit
def gather(k):
    """down on her haunches, hand to the ground, and up again with whatever it was"""
    d=[0.,.45,.85,1.,1.,1.,.85,.5,.2,0.][k];g=[0,0,0,0,.5,1.,1.,.6,.2,0][k];l,r=MV.ST;V3=MV.V3;u=V3(-.14+.08*d,-.30-.22*d,.24-.98*d+.10*g)
    return MV.Pose((l[0]-1.25*d,l[1]+1.95*d,l[2]+.05*d),(r[0]-.55*d,r[1]+1.85*d,r[2]+.05*d),.04+.62*d,-.25*d,('free',u,(.1,-.4*(1-d)-.25,-1.*d+.6*(1-d)),(.4,-.9,.1),(.9,1.1,.8)),('free',V3(.20,-.26-.05*d,.14-.34*d),(.0,-.9,-.2),(-.4,-.6,.3),(.4,.5,.4)),(0.,.05+.10*d,0.),.3,None)
_fr=MV.frames
def _tag(p,k):p.cyc=k;return p
def frames_():o=_fr();[o.update({('h',k+b):(lambda k=k,f=o[('h',k+b)],n=n:_tag(f(),(n,k)))}) for n,b in(('run',0),('walk',20)) for k in range(16)];o.update({('a',9,k):(lambda k=k:gather(k)) for k in range(10)});return o
MV.frames=frames_
def gstage(cols,rows,spp=24,ppu=65,pad=196,bounce=(.62,.44,.26)):
    """the same sun and sky as the new land"""
    from sprites import stage;s=stage(cols,rows,spp,ppu,pad,bounce)
    for o in list(bpy.data.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    light(s,3.7,(1.,.88,.66),(.46,.66,1.),.62);o=bpy.data.objects['s'];o.rotation_euler=Vector(SUN).to_track_quat('-Z','Y').to_euler();o.data.angle=.10;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0.;s.view_settings.gamma=1.;return s
if __name__=='__main__':      # python3 glossmove.py OUT LOOK name name ...   a row of poses, big
    from sprites import spin;F=MV.frames();N=sys.argv[3:];s=gstage(len(N),1,24,200,420)
    for i,n in enumerate(N):
        k=(n[0],int(n[1:])) if n[0]=='h' else ('a',*map(int,n[1:].split('.')));r,l=figure(F[k](),sys.argv[2]);r.location=((i-(len(N)-1)/2)*2.1,-.95,l);r.rotation_euler=(0,0,.5)
    s.render.filepath=sys.argv[1];bpy.ops.render.render(write_still=True)
    from PIL import Image;a=Image.open(sys.argv[1]).convert('RGBA');b=Image.new('RGBA',a.size,(225,190,140,255));b.alpha_composite(a);b.convert('RGB').save(sys.argv[1])
