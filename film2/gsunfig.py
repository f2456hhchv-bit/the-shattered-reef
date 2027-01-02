# the walking figure from glossmove.py, copied so Sunnyside's people can have skirts, bare arms, claws and things to carry
from gcast import *;import glossmove as GM,types;from creatures import limb
GL_SHIRT=SHIRT;Body=types.SimpleNamespace
def figure(pose,look='boy'):   # glossmove's, with room for a skirt, bare arms, other sleeves, claws and anything worn or carried
    """returns the root and how far to lift it, as hero.hero does"""
    K_=LOOKS[look];skin=K_['skin'];SHIRT=K_.get('shirt',GL_SHIRT);bt=K_.get('boot',(.155,.070,.032));CUF=K_.get('cuff');bare=K_.get('bare');chunk();before=set(bpy.data.objects);q=rig.Rig.__new__(rig.Rig);q.__dict__.update(C.R0.__dict__);q.L={};pose(q,0.);q.solve();at=lambda b:J_(q,b)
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
    zc=.50;OFF=base-V(0,0,zc);loc=lambda f,R,o:(lambda P:f((P-(o+OFF))@R));cp=lambda a,b,r0,r1:cap(tuple(a+OFF),tuple(b+OFF),r0,r1);el=lambda f,o,R=np.eye(3):loc(f,R,o);B=bt;CF=CUF or (.70,.62,.48);P=[];Z0=V(0,0,0)
    for sd in 'LR':
        H_,Kn,An,RF=L[sd];d=nz(Kn-An);P+=[(cp(An,An+d*.10,.070,.080),B,.01),(el(ell((0,-.060,-.030),(.080,.132,.060)),An,RF),B,.04),(el(lambda p:np.maximum(ell((0,-.055,-.075),(.086,.138,.022))(p),-9),An,RF),tuple(x*.36 for x in B),.006),(cp(An+d*.105,An+d*.125,.096,.098),tuple(min(1,x*1.8) for x in B),.006),(cp(An+d*.15,Kn,.078,.088),K_['trou'],.003),(cp(Kn,H_,.088,.098),K_['trou'],.02)]
    up=lambda f:loc(f,Rc,Z0);U=.49;T_=lambda c,r:up(ell((c[0],c[1],c[2]-U),r));lg=K_.get('long',0)
    P+=[(loc(ell((0,0,0),(.168,.128,.100)),Rp,Z0),K_['trou'],.03),(T_((0,0,.67),(.185,.135,.185)),SHIRT,.012),(up(cap((0,0,.80-U),(0,0,.92-U),.075,.075)),skin,.02),(up(lambda p:np.maximum(ell((0,.012,.665-U),(.212,.158,.205))(p),(.50-.16*lg-U)-p[...,2])),K_['vest'],.006)]
    if lg:P+=[(loc(lambda p:np.maximum(np.maximum(ell((0,.02,.42-U),(.240,.195,.30))(p),p[...,2]-.07),.24-U-p[...,2]),Rp,Z0),K_['vest'],.02)]
    sk=K_.get('skirt')
    if sk:
        c_,z1,rx,ry=sk;fw=max(abs(L[s_][2][1]) for s_ in 'LR')*.55;P+=[(loc(lambda p:np.maximum(np.maximum((np.hypot(p[...,0]/(.175+(rx-.175)*(k_:=np.clip((.55-U-p[...,2])/(.55-z1),0,1)**.8)),p[...,1]/(.140+(ry+fw-.140)*k_))-1)*.16,p[...,2]-(.56-U)),z1-U-p[...,2]),np.eye(3),Z0),c_,.02)]
    for sd in 'LR':
        g=1 if sd=='L' else -1;Sh,E,W_,f=A_[sd];P+=[(cp(Sh,E,.078,.070),SHIRT,.018),*(((cp(E,E*.35+W_*.65,.070,.080),SHIRT,.02),(cp(E*.22+W_*.78,E*.12+W_*.88,.062,.062),CF,.008)) if not bare else ((cp(Sh*.25+E*.75,Sh*.10+E*.90,.082,.082),CF,.008),(cp(E,W_,.058,.050),skin,.01))),(cp(W_,W_+f*.055,.050,.058),skin,.012)]
        th=nz(np.cross(f,V(g,0,0))+V(-g*.5,-.5,.3));P+=[(cp(W_+f*.02,W_+f*.045+th*.055,.024,.021),skin,.012)]
    cut=[(up(lambda p:np.maximum(np.maximum(np.abs(p[...,0])-(.030+.33*np.clip(p[...,2]+U-.60,0,1)),p[...,1]+.118),.585-U-p[...,2])),SHIRT,.006)]
    def paint(v,n,c):
        w=(v-OFF)@Rc;z=w[:,2]+U
        if K_.get('dye'):c=K_['dye'](dict(w=w,z=z,v=v-OFF,A=A_,L=L,n=n),c)
        f=1-.20*np.clip(np.sin(z*52+np.abs(w[:,0])*26+w[:,1]*9)-.35,0,1);return c*f[:,None]
    clay(P,shiny('cloth',.40,.30,.05),paint,cut,at=(0,0,zc))
    # ---- what's fastened on to it
    br=mt((.11,.045,.018),(.28,.125,.055),8.,.35,coat=.5);g_=metal('gold',(1.,.66,.16),.16);a=lin(0,2*pi,50)[:-1];E_=-.004 if not lg else .022;sa=mt(tuple(x*.55 for x in K_['sash']),K_['sash'],7.,.45,coat=.2);Rb=Rp;W=lambda P,R=Rb:(np.asarray(P,float)-V(0,0,U))@R.T+base
    for z,r,m in((.515,.021,sa),(.538,.021,sa),(.562,.019,sa),(.540,.017,br)):tube('belt',W([((.190+E_+.010*(m is br))*cos(t),(.143+E_+.012*(m is br))*sin(t),z+.010*sin(t)*(m is br)) for t in a]),r,m,True)
    u=.040;y=-.178-E_;tube('bk',W([(-u,y,.540-u),(u,y,.540-u),(u,y,.540+u),(-u,y,.540+u)]),.011,g_,True);sw=pose.wind*.10
    for s in((1,) if not lg else (1,-1)) if K_.get('tails',1) else ():grid('tail',W(np.array([[(s*(.125+.05*k)+.035*v,-.135-E_-.02*sin(k*3)+sw*k*k,.535-.20*k-.02*v) for v in lin(-1,1,6)] for k in lin(0,1,10)]).reshape(-1,3)).reshape(10,6,3),sa,False,1,.014)
    for s in((-1,1) if K_.get('buttons',1) else ()):[orb(tuple(W([(s*.085,-.140-.012*(z<.7),z)],Rc)[0]),.014,g_,(1,.6,1),12) for z in(.64,.71,.78)]
    for sd in 'LR':H_,Kn,An,RF=L[sd];F=lambda P:np.asarray(P,float)@RF.T+An+base;tube('st',F([(.082*cos(t),-.02+.092*sin(t),.030) for t in a]),.011,br,True);tube('b2',F([(-.024,-.118,.010),(.024,-.118,.010),(.024,-.114,.052),(-.024,-.114,.052)]),.007,g_,True)
    if K_.get('strap'):tube('sp',W(smooth([(-.16,-.085,.82),(-.05,-.170,.70),(.09,-.178,.58)],20),Rc),.020,br)
    if tool:
        if tool[0]=='bow':pose.bow=pose.bow+tool[1]+base;pose.nock=pose.nock+tool[1]+base;pose.kit(q)
        elif tool[0]:_,gh,M=tool;MV.TOOLS[tool[0]](lambda P:np.asarray(P,float)*TS@M.T+gh+base)
    if K_.get('extra'):K_['extra'](Body(W=lambda P:W(P,Rc),Wp=lambda P:W(P,Rp),Rc=Rc,Rp=Rp,base=base,A={k:[x+base if j<3 else x for j,x in enumerate(v)] for k,v in A_.items()},L=L,wind=pose.wind,U=U))
    bpy.context.view_layer.update();mid=set(bpy.data.objects);K_['head']();hd=link(bpy.data.objects.new('hd',None));bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-mid-{hd}:
        if o.parent is None:o.parent=hd
    nk=Rc@V(0,0,.90-U)+base;hc=nk+Rh@V(0,0,.232);M4=np.eye(4);M4[:3,:3]=Rh;M4[:3,3]=hc;hd.matrix_world=Matrix(M4.tolist());root=link(bpy.data.objects.new('hero',None));bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-before-{root}:
        if o.parent is None:o.parent=root
    return root,getattr(pose,'lift',0.)*.8
