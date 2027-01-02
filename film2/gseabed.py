# the floor of the harbour with the sea gone, and everything standing on it.  python3 seabed3d.py floor OUT.png | props OUTDIR [names]
import sys,json,os;ARG=sys.argv[:];sys.argv=['x'];from gland import *;import kit3d as K;from sprites import *;from gland import SUN,paint_up
from creatures import limb,smooth
from PIL import Image
from scipy import ndimage as nd
M='/home/claude/reef/maker/';PX=32.5;VY=PX*math.sin(PITCH);COT=math.cos(PITCH)/math.sin(PITCH);PC=PX*math.cos(PITCH)
T=json.load(open(M+'tide_old.json' if os.path.exists(M+'tide_old.json') else M+'tide.json'))
def lite(s):
    light(s,3.55,(1.,.86,.62),(.42,.60,1.),.50);o=bpy.data.objects['s'];o.rotation_euler=Vector(SUN).to_track_quat('-Z','Y').to_euler();o.data.angle=.10;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0
def maps():
    """everything the first painting worked out about the place: where the land is, how high its foot stands, pools, weed"""
    src=open(M+'seabed.py').read();src=src[:src.index('# small things dropped by the sea')].replace("f'tiles/a","f'tiles_old/a");c=os.getcwd();os.chdir(M);D={};exec(src,D);os.chdir(c);return D
def coral(k):
    r=np.random.default_rng(k+3);col=[(.62,.20,.055),(.80,.74,.62),(.70,.30,.34),(.30,.12,.34),(.72,.42,.08),(.60,.09,.08),(.16,.34,.30),(.78,.72,.66),(.68,.24,.12),(.36,.28,.55)][k%10];m=NT('coral');n=m.noise(26,7,.7);p=m.vor(70.);m.set(Base_Color=m.mix(m.ramp(n,.3,.7),tuple(x*.62 for x in col),tuple(min(.98,x*1.35+.04) for x in col)),Roughness=.3,Coat_Weight=.6,Subsurface_Weight=.2,Subsurface_Scale=.02,Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',p,.6)),.02,1.))
    if k%3==0:   # a fan
        def br(p,a,L,R,lv):
            q=p+np.array([math.sin(a)*L,r.normal(0,.02),math.cos(a)*L]);limb('c',smooth([p,(p+q)/2+r.normal(0,.012,3),q],6),np.linspace(R,R*.72,6),m.m,7,1.,0)
            if lv<5:[br(q,a+s*r.uniform(.22,.55),L*r.uniform(.68,.88),R*.72,lv+1) for s in(-1,1)]
        br(np.array([0,0,-.02]),0,.17,.034,0)
    elif k%3==1:   # fat fingers
        for i in range(13):a=i*2.4;q=.20*math.sqrt(i/13);b=np.array([math.cos(a)*q,math.sin(a)*q,-.03]);h=r.uniform(.28,.52)*(1-q*1.4);limb('c',smooth([b,b+[math.cos(a)*q*.5,math.sin(a)*q*.5,h*.55],b+[math.cos(a)*q*1.1,math.sin(a)*q*1.1,h]],12),np.interp(np.linspace(0,1,12),[0,.5,.9,1],[.050,.046,.050,.018]),m.m,11)
    else:   # a bush of twigs
        for i in range(9):
            a=i*.7+r.normal(0,.2);b=np.array([0,0,-.02]);d=np.array([math.cos(a)*.34,math.sin(a)*.34,.46])*r.uniform(.8,1.1);limb('c',smooth([b,b+d*.5+[0,0,.05],b+d],9),np.linspace(.034,.014,9),m.m,8)
            for j in range(4):t=r.uniform(.4,.95);e=d*.32*r.uniform(.6,1.1)+r.normal(0,.09,3);limb('c',smooth([b+d*t,b+d*t+e*.5+[0,0,.02],b+d*t+e],6),np.linspace(.019,.008,6),m.m,7)
def deadtree(k):
    r=np.random.default_rng(k+20);m=mt((.28,.16,.09),(.60,.40,.24),5.,.4,coat=.3);W_=NT('weedt');W_.set(Base_Color=(.16,.38,.03),Roughness=.2,Coat_Weight=.6);s=1.2+.3*k;E=[]
    def br(p,d,L,R,lv):
        P=[p]
        for _ in range(5):d=d+r.normal(0,.13,3)+[0,0,.02];d/=np.linalg.norm(d);P.append(P[-1]+d*L/5)
        limb('b',smooth(P,12),np.linspace(R,R*.45,12),m,9);E.append(P[-1]);E.append(P[3])
        if lv<3:
            for _ in range(4 if lv==0 else 3):i=r.integers(2,6);a=r.uniform(0,6.28);e=d*.5+[math.cos(a)*.8,math.sin(a)*.8,r.uniform(.1,.6)];br(P[i],e/np.linalg.norm(e),L*r.uniform(.42,.6),R*.5,lv+1)
    br(np.array([0,0,-.1]),np.array([.08,.02,1.]),1.35*s,.115*s,0);C=[]
    for e in E:
        for _ in range(7):L=r.uniform(.12,.42);q=np.linspace(0,1,8);C.append(np.stack([e[0]+r.normal(0,.03)+.02*np.sin(q*7),e[1]+r.normal(0,.03)+0*q,e[2]-L*q],1))
    strands('hang',np.array(C),.010,.004,W_.m)
def rib(i,s):
    h,ln,th=[66,84,92,82,60][i]/PC,[24,30,34,30,22][i]/PX,[5.5,6.5,7,6.4,5.2][i]/PX;u=np.linspace(0,1,40);m=NT('bone');n=m.noise(5,10,.7);z=m.n('SeparateXYZ');m.l(m.obj(),z.inputs[0]);c=m.mix(m.ramp(n,.3,.7),(.82,.70,.52),(.98,.93,.82));c=m.mix(m.ramp(z.outputs[2],.5,.0),c,(.42,.50,.18));m.set(Base_Color=c,Roughness=.6,Normal=m.bump(n,.03,.9));P=np.stack([s*ln*1.15*np.sin(u*math.pi*.62)**1.5,0*u,h*np.sin(u*math.pi*.56)-.06*(1-u)],1);limb('rib',P,th*(1-u*.80)*(.94+.06*np.cos(u*9)),m.m,16,.8)
def build(n):
    if n=='wreck':K.ship([150,7,2,2,1,9,0,0]);return 1.5*.80,-9/32*2*math.pi-math.pi/4
    if n=='anchor':K.anchor([0]*8);return 1.3,-math.pi/4-.9
    if n[:4]=='rock':i=int(n[4:]);K.rocks([0,35,0,1+i%3,0,0,2+i,0]);return .9+i*.25,i*.9
    if n[:4]=='tree':deadtree(int(n[4:]));return 1.,0
    if n[:5]=='coral':coral(int(n[5:]));return .95+.04*int(n[5:]),int(n[5:])*.5
    if n=='chest':import wild;wild.chest(0);return 1.15,-math.pi/4-.4
    if n=='barrel':K.barrel_([0,43,0,0,0,0,0,0]);return 1.,0
    if n=='crate':K.crate([0,43,0,1,0,0,0,0]);return 1.,-math.pi/4
    i,s=int(n[3]),1 if n[4]=='a' else -1;rib(i,s);return 1.,0
def group(n):
    b=set(bpy.data.objects);hm=set(bpy.data.materials);z,a=build(n);n in('wreck','anchor','chest','barrel','crate') and paint_up(set(bpy.data.materials)-hm);L=[o for o in bpy.data.objects if o not in b and o.parent is None];q=link(bpy.data.objects.new('r',None));bpy.context.view_layer.update()
    for o in L:o.parent=q
    q.scale=(z,)*3;q.rotation_euler=(0,0,a);return q
def props(out,names):
    os.makedirs(out,exist_ok=True)
    for n in names or T['spr']:
        t0=time.time();W,H=(520,460) if n=='wreck' else (300,300);ox,oy=(230,280) if n=='wreck' else (150,225);s=view(W,H,65,((W/2-ox)/65,-(H/2-oy)/65/math.sin(PITCH),0),24,True);lite(s);s.render.image_settings.color_mode='RGBA'
        m=NT('bounce');m.set(Base_Color=(.74,.56,.32),Roughness=1.);f=mesh('bounce',[(-99,-99,0),(99,-99,0),(99,99,0),(-99,99,0)],[[0,1,2,3]],m.m,False);f.visible_camera=False;q=group(n)
        if n in('wreck','barrel','crate'):q.location[2]=-.35 if n=='wreck' else -.14;h=bpy.data.materials.new('hold');h.use_nodes=True;nt=h.node_tree;nt.nodes.clear();o_=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(nt.nodes.new('ShaderNodeHoldout').outputs[0],o_.inputs[0]);g=mesh('cut',[(-99,-99,0),(99,-99,0),(99,99,0),(-99,99,0)],[[0,1,2,3]],h,False)
        shoot('/tmp/pr.png');a=np.asarray(Image.open('/tmp/pr.png').convert('RGBA')).copy();a[a[...,3]<8]=0;y,x=np.nonzero(a[...,3]);x0,y0=x.min()&~1,y.min()&~1;a=a[y0:(y.max()+2)&~1,x0:(x.max()+2)&~1];Image.fromarray(a).save(f'{out}/{n}.png');json.dump([a.shape[1]/2,a.shape[0]/2,(ox-x0)/2,(oy-y0)/2],open(f'{out}/{n}.json','w'));print(n,a.shape,round(time.time()-t0,1),flush=True)
def floor(out,only=None):
    D=maps();Q=D['Q'];X0,Y0,X1,Y1=D['X0'],D['Y0'],D['X1'],D['Y1'];W,H=D['W'],D['H'];s=view(W,H,PX*Q,((X0+X1)/2/PX,-(Y0+Y1)/2/VY,0),12,False);lite(s);s.cycles.max_bounces=4
    res=.085;x=np.arange(X0/PX-1,X1/PX+1,res);yb=np.arange(-Y1/VY-1,-Y0/VY+9,res);X,Y=np.meshgrid(x,yb,indexing='ij');at=lambda A,v,o=1:nd.map_coordinates(np.asarray(A,'f4'),[(v*VY-Y0)*Q-.5,(X*PX-X0)*Q-.5],order=o,mode='nearest')
    dep=nd.gaussian_filter(D['wallH'].astype('f4'),14)/PC;v=-Y.copy()
    for _ in range(25):v=-Y+at(dep,v)*COT
    zf=-at(dep,v);r=np.random.default_rng(3);from land import fast;hi=fast(X,Y,2.2,5,5);lo=fast(X,Y,.35,3,8)
    pool=np.clip(at(nd.gaussian_filter(np.asarray(D['pl'],'f4'),1.5),v),0,1);rp=at(D['n2'],v);d_=at(D['d'],v);ph=at(D['dep'],v)/4.6*1.0+rp*7+hi*1.6;rip=np.sin(ph)*np.clip((rp-.42)*6,0,1)
    Z=zf+lo*.22+hi*.010+nd.gaussian_filter(rip,2.)*.050-pool*.17+.07*np.clip(1-np.abs(pool-.22)/.22,0,1)
    lsd=nd.distance_transform_edt(D['land'])-nd.distance_transform_edt(~D['land']);L=nd.map_coordinates(lsd.astype('f4'),[((-Y)*VY-Y0)*Q-.5,(X*PX-X0)*Q-.5],order=1,mode='nearest')/Q/PX;hh=-zf;k=np.clip((L+.55+hi*.10)/.55,0,1);wal=(hh>.25)*(k>0);top=-.45;Zw=zf+(top-zf)*np.sin(k*math.pi/2)**.7;Z=np.where((k>0)&(hh>.05),np.maximum(Z,Zw),Z);wm=np.clip((Z-zf-.15)/.3,0,1)*(k>0)
    m=NT('bed');P=m.n('NewGeometry').outputs['Position'];a=m.attr;n=m.noise(2.6,12,.68,P);g=m.noise(30,8,.72,P);c=m.mix(m.ramp(n,.32,.68),(.90,.64,.34),(1.,.80,.50));c=m.mix(m.math('MULTIPLY',m.ramp(g,.52,.70),.10),c,(.70,.46,.24));c=m.mix(m.math('MULTIPLY',a('wet'),.20),c,(.55,.40,.22));w1=m.noise(1.1,10,.7,P);sh=m.mix(m.ramp(w1,.30,.68),(.84,.66,.48),(.97,.86,.70));sh=m.mix(m.math('MULTIPLY',m.ramp(m.noise(7,9,.74,P),.54,.66),.6),sh,(.88,.56,.40));sh=m.mix(a('foot'),sh,(.30,.52,.34));c=m.mix(a('wall'),c,sh);c=m.mix(m.math('MULTIPLY',m.ramp(a('pool'),.02,.30),.75),c,(.70,.46,.22));c=m.mix(m.ramp(a('pool'),.25,.5),c,m.mix(m.ramp(a('pool'),.35,1.),(.20,.86,.80),(.01,.42,.62)));rg=m.mix(a('pool'),m.mix(a('wall'),(.48,.48,.48),(.30,.30,.30)),(.05,.05,.05))
    m.set(Base_Color=c,Roughness=rg,Coat_Weight=m.ramp(a('pool'),.2,.6),Coat_Roughness=.04,Normal=m.bump(m.math('ADD',m.math('MULTIPLY',m.math('ADD',n,m.math('MULTIPLY',g,.4)),m.math('SUBTRACT',1.,a('pool'))),m.math('MULTIPLY',m.math('MULTIPLY',m.noise(9,3,.5,P),a('pool')),.30)),.022,.7))
    o=grid('bed',np.stack([X,Y,Z],-1),m.m)
    for nm,A in dict(pool=np.clip(pool*1.6-.3,0,1)*(1-wm),wall=wm,wet=np.clip(1-(rip*.5+.5)*.5+at(D['dep'],v)/700-.35,0,1),foot=wm*np.clip(1-(Z-zf)/1.1,0,1)).items():q=o.data.attributes.new(nm,'FLOAT','POINT');q.data.foreach_set('value',A.astype('f4').ravel())
    fi=lambda A:(lambda a_,b_:nd.map_coordinates(A,[(a_-x[0])/res,(b_-yb[0])/res],order=1,mode='nearest'));fz,fw,fp,fwall=fi(Z),fi(at(nd.gaussian_filter(np.asarray(D['wd'],'f4'),2),v)),fi(pool),fi(wm);ar=(x[-1]-x[0])*(yb[-1]-yb[0])
    n_=int(ar*34);bx,by=r.uniform(x[0],x[-1],n_),r.uniform(yb[0],yb[-1],n_);q=(r.random(n_)<fw(bx,by)*1.1)&(fwall(bx,by)<.1);bx,by=bx[q],by[q];nn=len(bx);a_=r.uniform(0,6.28,nn);L_=r.uniform(.35,.85,nn);t=np.linspace(0,1,7)[None];C_=np.stack([bx[:,None]+np.cos(a_)[:,None]*L_[:,None]*t+.02*np.sin(t*9+a_[:,None]*9),by[:,None]+np.sin(a_)[:,None]*L_[:,None]*t,0*t+fz(bx,by)[:,None]+.03+.16*np.sin(t*2.6)],-1);g_=NT('weed');hi_=g_.n('HairInfo');g_.set(Base_Color=g_.mix(hi_.outputs['Random'],(.06,.26,.03),(.34,.62,.08)),Roughness=.16,Coat_Weight=.8);strands('weed',C_,.075,.022,g_.m)
    S=K.Lot(4);SH=K.Lot(5);n_=int(ar*.9);bx,by=r.uniform(x[0],x[-1],n_),r.uniform(yb[0],yb[-1],n_);q=(fwall(bx,by)<.05)&(fp(bx,by)<.3);zz=fz(bx,by)
    for i in np.flatnonzero(q):z=r.uniform(.05,.12)*(1 if r.random()<.9 else 1.8);(S if i%4 else SH).box((bx[i],by[i],zz[i]+z*.2),(z,z*.8,z*.55),K.eul(*r.uniform(-.5,.5,2),r.uniform(0,6)),.2)
    S.done('peb',mt((.70,.48,.32),(.95,.78,.58),3.,.3,coat=.5),.014);SH.done('shl',mt((.98,.92,.84),rough=.25,coat=.8),.014);n_=int(ar*.06)
    for i in range(n_):   # starfish
        a0,b0=r.uniform(x[0],x[-1]),r.uniform(yb[0],yb[-1])
        if fwall(np.array([a0]),np.array([b0]))[0]>.03 or fp(np.array([a0]),np.array([b0]))[0]>.3:continue
        z0=fz(np.array([a0]),np.array([b0]))[0];R=r.uniform(.20,.32);c_=[(.96,.24,.06),(.92,.16,.30),(1.,.62,.08)][i%3];sm=NT('star');sm.set(Base_Color=sm.mix(sm.noise(60,4),tuple(u*.6 for u in c_),c_),Roughness=.25,Coat_Weight=.8)
        for j in range(5):a=j*1.2566+i;e=np.array([math.cos(a),math.sin(a),0]);limb('arm',[np.array([a0,b0,z0+.030]),np.array([a0,b0,z0+.032])+e*R*.5,np.array([a0,b0,z0+.008])+e*R],[.085,.065,.022],sm.m,8,.55)
    for nm,px,py,_,_ in T['props']:   # what stands here throws its shadow, but is drawn on its own
        q=group(nm);vv=py/VY;dd=float(nd.map_coordinates(dep,[[(py-Y0)*Q],[(px-X0)*Q]],order=1)[0]);q.location=(px/PX,-vv+dd*COT,-dd-(.35 if nm=='wreck' else 0))
        for o in q.children_recursive:o.visible_camera=False
        for o in q.children_recursive:
            if o.type=='LIGHT':o.data.energy=0
    print('built',flush=True);s.render.image_settings.file_format='PNG';r_=s.render;r_.use_border=True;r_.use_crop_to_border=True;n=4;I=[]
    for i in range(n):
        y1=1-i/n;y0=1-(i+1)/n;r_.border_min_x,r_.border_max_x=0,1;r_.border_min_y,r_.border_max_y=max(0,y0-.01),min(1,y1+.01);shoot(f'{out}.{i}.png');q=Image.open(f'{out}.{i}.png').convert('RGB');I.append((q,round((1-min(1,y1+.01))*H)));print('band',i,q.size,flush=True)
    o=Image.new('RGB',(W,H))
    for i,(q,y) in enumerate(I):c=round(i/n*H)-y;o.paste(q.crop((0,c,q.width,q.height)),(0,y+c))
    o.save(out);print('floor done',o.size,flush=True)
if __name__=='__main__':floor(ARG[2]) if ARG[1]=='floor' else props(ARG[2],ARG[3:])
