# one picture of the new look, from the game's own angle: python3 glosstest.py OUT SCALE SPP
import sys;from gloss import *
out,SC,spp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);W,H=int(780*SC)&~1,int(1688*SC)&~1;PP=90*SC;VX=780/90;VYp=1688/90/sin(PITCH)
s=view(W,H,PP,(0,0,0),spp);s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=.0;s.view_settings.gamma=1.
light(s,3.7,(1.,.88,.66),(.46,.66,1.),.62);bpy.data.objects['s'].rotation_euler=(Vector((.55,.42,-.95))).to_track_quat('-Z','Y').to_euler();bpy.data.lights['s'].angle=.10
# ---- land: shell plates, rounded like river stones, with the yolk running in the seams. screen place (px of 780x1688) to ground
G=lambda px,py,z=0:((px-390)/90,-(py-844-z*cos(PITCH)*90*-1*-1+0)/90/sin(PITCH)) if 0 else ((px-390)/90,-((py-844)+z*cos(PITCH)*90)/90/sin(PITCH))
PL=[(230,470,1.55,1.9,1.15,.1),(420,560,1.9,1.5,1.05,-.35),(560,540,1.35,1.9,1.0,.3),(700,430,1.5,2.5,1.45,0),(770,620,1.1,1.5,1.25,.2),(500,760,1.75,2.1,1.0,-.35),(740,830,1.0,1.7,.95,.1),(650,1000,2.0,1.8,1.0,-.2),(470,1040,1.25,1.5,.95,.2),(560,1250,2.1,2.4,1.2,-.15),(760,1230,1.4,2.4,1.25,0),(740,1480,1.3,2.0,.9,.2),(400,330,1.5,1.6,1.1,.1),(600,250,1.9,1.9,1.35,-.2),(770,200,1.3,1.6,1.1,0),(350,220,1.2,1.1,.9,.2),(480,905,1.1,1.1,.90,0),(650,1690,2.2,2.2,.95,0),(790,1640,1.4,2.6,1.1,0)]
RES=.020*(1 if SC>.7 else 1.6);x=np.arange(-VX/2-.8,VX/2+.8,RES);y=np.arange(-VYp/2-2.5,VYp/2+1.,RES*1.25);X,Y=np.meshgrid(x,y);r=np.random.default_rng(4);Z=np.full(X.shape,-1.6);S2=np.full(X.shape,-1.6)
wob=.10*np.sin(X*2.1+Y*.9)+.07*np.sin(X*3.7-Y*1.7+1)
for (px,py,a,b,h,rz) in PL:
    cx,cy=G(px,py,h);dx,dy=X-cx,Y-cy;u=(dx*cos(rz)+dy*sin(rz))/a;v=(-dx*sin(rz)+dy*cos(rz))/b;q=(np.abs(u)**2.7+np.abs(v)**2.7)**(1/2.7)+wob*.22;z=np.where(q<1,(h*1.18+.25+.10*u)*np.clip(1-np.clip(q,0,1)**5.,0,1)**.36-.25,-1.6);S2=np.maximum(S2,np.minimum(z,Z));Z=np.maximum(Z,z)
Z=GF(Z,1.0);Z0=Z.copy();YK=.62;inl=np.zeros(X.shape,bool)
# yolk fills the low ground that's walled in
from scipy.ndimage import label,binary_dilation
POOL=[(390,395,1.25,1.0),(600,1095,.1,.1)]
for px,py,a,b in POOL:cx,cy=G(px,py,YK);q=np.hypot((X-cx)/a,(Y-cy)/b);Z=np.where(q<1.15,np.minimum(Z,YK-.35+1.1*np.clip(q-.80,0,1)),Z)
STR=[[(430,470),(470,560),(455,640),(500,690),(480,760),(430,850),(415,930)],[(470,560),(560,640),(690,660),(790,640)],[(480,760),(600,905),(700,920),(790,900)],[(430,1120),(520,1095),(620,1085),(700,1040),(790,1030)],[(540,330),(640,360),(790,330)]]
for st in STR:
    c_=smooth([(*G(a,b,YK),0) for a,b in st],90)[:,:2];from scipy.spatial import cKDTree;dd,_=cKDTree(c_).query(np.stack([X.ravel(),Y.ravel()],1),distance_upper_bound=1.2);dd=np.where(np.isfinite(dd),dd,9).reshape(X.shape);w_=.21+.07*np.sin(X*3.1+Y*2.3);cut_=YK-.22+ (np.clip((dd-w_)/.30,0,1)**.55)*1.6;Z=np.where(dd<w_+.34,np.minimum(Z,cut_),Z)
Z=GF(Z,.8);low=Z<YK;poly=[(300,330),(330,520),(450,640),(480,690),(420,800),(330,900),(420,985),(560,940),(640,900),(560,1060),(420,1090),(430,1130),(600,1090),(700,1000),(800,960),(800,200),(300,220)]
from matplotlib.path import Path;pg=Path([G(a,b,YK) for a,b in poly]);ins=pg.contains_points(np.stack([X.ravel(),Y.ravel()],1)).reshape(X.shape);near_=binary_dilation(Z0>YK+.05,iterations=3)|True;wd=Z<.02;er=EDT(wd)*RES>.24;lb,_=label(er);side=np.unique(lb[:,0]);seed_=np.isin(lb,side[side>0]);SEA=(EDT(~seed_)*RES<.27)&wd;dry=wd&~SEA;Z=np.where(~SEA,np.maximum(Z,.28),Z);Z=np.where(SEA,Z,GF(Z,.6));low=Z<YK;yk=low&(EDT(~SEA)*RES>.60)&(ins|dry|(Z0>YK-.05))&near_
Z=np.where(low&~ins&(Z>-.4)&False,Z,Z)
me=grid('land',np.stack([X,Y,Z],-1),None,False,0);a=me.data.attributes.new('sea','FLOAT','POINT')
m=NT('shell');P=m.n('NewGeometry').outputs['Position'];n=m.noise(.9,4,.6,P);n2=m.noise(6.,6,.65,P);v1=m.vor(1.35,P);v2=m.vor(3.6,P);sz=m.noise(2.3,2,.5,P);c=m.mix(m.ramp(n,.3,.7),(.80,.56,.31),(.92,.72,.46));c=m.mix(m.math('MULTIPLY',m.ramp(n2,.35,.75),.25),c,(.95,.83,.64));sp=m.math('MAXIMUM',m.ramp(m.math('ADD',v1,m.math('MULTIPLY',sz,.16)),.265,.235),m.math('MULTIPLY',m.ramp(m.math('ADD',v2,m.math('MULTIPLY',sz,.20)),.265,.225),.8));c=m.mix(m.math('MULTIPLY',sp,.62),c,(.86,.34,.15))
sxyz=m.n('SeparateXYZ');m.l(P,sxyz.inputs[0]);wet=m.ramp(sxyz.outputs[2],.34,.02);c=m.mix(m.math('MULTIPLY',wet,.55),c,(.42,.55,.50));geo=m.n('NewGeometry').outputs['Pointiness'];c=m.mix(m.math('MULTIPLY',m.ramp(geo,.495,.44),.75),c,(.50,.25,.09));m.set(Base_Color=c,Roughness=.30,Coat_Weight=.45,Coat_Roughness=.18,Subsurface_Weight=.22,Subsurface_Scale=.08,Normal=m.bump(m.noise(9.,7,.65,P),.018,.5));me.data.materials.append(m.m)
# yolk
iy=np.where(yk|binary_dilation(yk,iterations=6));mk=binary_dilation(yk,iterations=5);ed=EDT(~(Z>YK))*RES;Zy=YK+.045*np.exp(-ed/.07)*0+.018*np.sin(X*5+Y*2)*np.sin(Y*4)+.012*np.sin(X*11-Y*7);idx=-np.ones(X.shape,int);idx[mk]=np.arange(mk.sum());f=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4);f=f[(f>=0).all(1)];yo=mesh('yolk',np.stack([X[mk],Y[mk],Zy[mk]],1).tolist(),f.tolist(),None,True)
m=NT('yolk');P=m.n('NewGeometry').outputs['Position'];n=m.noise(1.3,4,.6,P,.6);n2=m.noise(4.5,5,.6,P,1.2);c=m.mix(m.ramp(n,.3,.7),(.93,.34,.004),(1.,.60,.012));c=m.mix(m.math('MULTIPLY',m.ramp(n2,.55,.72),.6),c,(1.,.80,.10));m.set(Base_Color=c,Roughness=.06,Coat_Weight=1.,Coat_Roughness=.02,Subsurface_Weight=.35,Subsurface_Scale=.12,Emission_Color=(1.,.45,.01),Emission_Strength=.16,Normal=m.bump(m.noise(3.2,4,.6,P,.8),.05,.55));yo.data.materials.append(m.m)
gl=NT('bub');fr=gl.n('LayerWeight');gl.set(Base_Color=(1.,.62,.05),Roughness=.03,Coat_Weight=1.,Emission_Color=(1.,.60,.10),Emission_Strength=.25,Alpha=gl.ramp(fr.outputs[1],.05,.75));cx,cy=G(465,420,YK);orb((cx,cy,YK-.06),.62,gl.m,(1,1,.62),48);[orb((*G(px,py,YK),YK-.01),q,gl.m,(1,1,.6),20) for px,py,q in((370,440,.13),(540,395,.10),(560,620,.10),(420,1115,.08),(520,870,.09))]
# ---- sea
d=EDT(SEA)*RES;cen=mesh('sea',np.stack([X,Y,np.zeros_like(X)],-1).reshape(-1,3)[::1].tolist() if 0 else [(-9,-30,0),(9,-30,0),(9,30,0),(-9,30,0)],[[0,1,2,3]],None,False)
im=bpy.data.images.new('dist',X.shape[1],X.shape[0],float_buffer=True);im.colorspace_settings.name='Non-Color';px_=np.ones((*X.shape,4),'f4');px_[...,0]=np.clip(d/3.,0,1);im.pixels.foreach_set(px_.ravel());im.update()
m=NT('sea');P=m.n('NewGeometry').outputs['Position'];mp=m.n('Mapping');mp.inputs['Location'].default_value=(-x[0]/(x[-1]-x[0]),-y[0]/(y[-1]-y[0]),0);mp.inputs['Scale'].default_value=(1/(x[-1]-x[0]),1/(y[-1]-y[0]),1);m.l(P,mp.inputs[0]);t=m.n('TexImage');t.image=im;t.extension='EXTEND';m.l(mp.outputs[0],t.inputs[0]);ss=m.n('SeparateColor');m.l(t.outputs[0],ss.inputs[0]);ds=ss.outputs[0]
w1=m.noise(.8,3,.5,P);pv=m.n('VectorMath',operation='ADD');m.l(P,pv.inputs[0]);nn=m.n('TexNoise');nn.inputs['Scale'].default_value=1.1;nn.inputs['Detail'].default_value=3;m.l(P,nn.inputs['Vector']);sv=m.n('VectorMath',operation='SCALE');m.l(nn.outputs['Color'],sv.inputs[0]);sv.inputs['Scale'].default_value=.9;m.l(sv.outputs[0],pv.inputs[1]);ca=m.ramp(m.vor(.85,pv.outputs[0],'DISTANCE_TO_EDGE'),.085,.0);ca2=m.ramp(m.vor(2.3,pv.outputs[0],'DISTANCE_TO_EDGE'),.06,.0)
c=m.mix(m.ramp(ds,0,.75),(.040,.66,.62),(.002,.27,.46));c=m.mix(m.math('MULTIPLY',m.ramp(w1,.35,.7),.5),c,(.010,.42,.55));c=m.mix(m.math('MULTIPLY',m.math('MULTIPLY',ca,m.ramp(w1,.40,.62)),.30),c,(.35,.90,.88));c=m.mix(m.math('MULTIPLY',ca2,.05),c,(.55,.98,.95));fo=m.noise(5.5,6,.7,P,.5);ring_=m.ramp(m.math('ADD',ds,m.math('MULTIPLY',m.math('SUBTRACT',fo,.5),.16)),.075,.035);r2=m.math('MULTIPLY',m.ramp(m.math('ABSOLUTE',m.math('SUBTRACT',m.math('ADD',ds,m.math('MULTIPLY',m.math('SUBTRACT',fo,.5),.13)),.15)),.016,.002),.7);r2=m.math('MULTIPLY',r2,m.ramp(m.noise(1.7,3,.6,P),.44,.60));fm=m.math('MAXIMUM',ring_,r2);c=m.mix(fm,c,(.95,.99,.98));m.set(Base_Color=c,Roughness=m.math('ADD',.07,m.math('MULTIPLY',fm,.5)),Coat_Weight=.6,Emission_Color=c,Emission_Strength=.16,Normal=m.bump(m.noise(2.6,4,.6,P,.4),.05,.35));cen.data.materials.append(m.m)
# ---- jetty
tm=lambda a=(.12,.052,.022),b=(.44,.225,.100):K.timber(a,b,.0);L=K.Lot(1);r=np.random.default_rng(2);p0,p1=V(*G(60,1010,.55)),V(*G(440,905,.55));dv=(p1-p0);n_=np.linalg.norm(dv);dv/=n_;nv=V(-dv[1],dv[0]);ang=math.atan2(dv[1],dv[0]);nb=int(n_/.36)
for i in range(nb):c=p0+dv*(i+.5)*.36;L.box((c[0]+nv[0]*r.normal(0,.05),c[1]+nv[1]*r.normal(0,.05),.55+r.normal(0,.008)),(.165,1.02+r.normal(0,.05),.045),K.eul(r.normal(0,.01),r.normal(0,.015),ang+r.normal(0,.012)),.1)
for q in(-.8,.8):c=(p0+p1)/2+nv*q;L.box((c[0],c[1],.44),(n_/2,.07,.06),K.eul(0,0,ang))
L.done('deck',tm(),.022);ro=mt((.34,.21,.085),(.74,.54,.28),30.,.75,bump=.03)
def post(px,py,h=1.15,rad=.19):
    x_,y_=G(px,py,h);o=cylm('post',(x_,y_,-1.2),(x_+.02,y_,h),rad,tm((.10,.045,.022),(.36,.19,.09)),22,rad*.95);cylm('top',(x_+.02,y_,h-.01),(x_+.02,y_,h+.022),rad*.86,mt((.42,.24,.11),(.70,.46,.24),14.,.6),22);[tube('rp',np.array([(x_+(rad+.03)*cos(a),y_+(rad+.03)*sin(a),h*.66+k*.065+.02*sin(a*2+k)) for a in lin(0,2*pi,30)[:-1]]),.036,ro,True) for k in range(4)];return x_,y_
P_=[post(283,935),post(345,958,1.2,.21),post(172,1008,1.1),post(270,735,1.15),post(75,905,1.0)]
def lantern(x_,y_,z):
    g=metal('lan',(.10,.085,.07),.4);cylm('c',(x_,y_,z-.05),(x_,y_,z),.115,g,8);cylm('t',(x_,y_,z+.25),(x_,y_,z+.37),.135,g,8,.04);[cylm('b',(x_+.09*cos(a),y_+.09*sin(a),z),(x_+.09*cos(a),y_+.09*sin(a),z+.25),.012,g,6) for a in lin(0,2*pi,7)[:-1]];orb((x_,y_,z+.12),.065,mt((1.,.45,.08),emit=9.),(1,1,1.4));K.bulb((x_,y_-.25,z+.15),14,(1.,.55,.18),.1)
lantern(P_[1][0]-.03,P_[1][1]-.27,.34)
# ---- a mast with a flag, and two boats
def hull(px,py,rz,S,a,b,inside,z=.02):
    """a small boat, clinker built"""
    cx,cy=G(px,py,.25);q=link(bpy.data.objects.new('boat',None));X=[]
    sec=lambda u,v:(1.55*u,(.58*(1-abs(u)**2.6)**.62)*(abs(v)**.55)*np.sign(v)+0,-.20+.62*abs(v)**2.2+.30*abs(u)**3)
    o=[grid('h',np.array([[sec(u,v) for v in lin(-1,1,25)] for u in lin(-1,1,40)]),mt(a,b,6.,.28,coat=.8),False,1,.05)];[o.append(tube('st',np.array([V(*sec(u,v))+V(0,np.sign(v)*.02,0) for u in lin(-.99,.99,40)]),.014,mt(tuple(c*.5 for c in a),rough=.4))) for v in(-.55,-.78,.55,.78)];[o.append(tube('gw',np.array([V(*sec(u,v)) for u in lin(-1,1,40)]),.042,mt(*inside,6.,.4,coat=.5))) for v in(-1,1)];[o.append(box('seat',(u*1.55,0,.16),(.13,.55*(1-abs(u)**2.6)**.62,.025),mt(*inside,6.,.4,coat=.4))) for u in(-.45,.1,.6)];o.append(grid('fl',np.array([[(1.45*u,.50*(1-abs(u)**2.6)**.62*v,.0) for v in lin(-1,1,9)] for u in lin(-.97,.97,30)]),mt(*inside,7.,.55,st=(1,9,1)),False));bpy.context.view_layer.update()
    for e in o:e.parent=q
    q.location=(cx,cy,z);q.rotation_euler=(0,0,rz);q.scale=(S,)*3
hull(175,1245,.50,1.0,(.36,.020,.016),(.70,.070,.045),((.30,.12,.05),(.55,.27,.12)),.16);hull(75,770,-.35,1.35,(.11,.045,.020),(.36,.18,.080),((.16,.07,.03),(.42,.22,.10)),.22)
mx,my=G(155,800,0);cylm('mast',(mx,my,0),(mx+.05,my,4.0),.15,tm((.10,.045,.022),(.36,.19,.09)),20,.12);[tube('rp',np.array([(mx+.17*cos(a)+.02,my+.17*sin(a),z+.02*sin(a*3)) for a in lin(0,2*pi,26)[:-1]]),.033,ro,True) for z in(1.3,1.37,1.44,2.5,2.57,3.5,3.57,3.64,3.71)]
fl=NT('flag');fl.set(Base_Color=(.018,.017,.022),Roughness=.6);F_=lambda u,v:V(mx+.16+1.45*u,my-.10*sin(u*6)*u-.05,3.35-.25*u-1.05*v*(1-.10*u)+.07*sin(u*7+v*2)-.10*u*(v>.9)*abs(sin(u*17)));grid('fl',np.array([[F_(u,v) for v in lin(0,1,16)] for u in lin(0,1,30)]),fl.m,False,1,.012);bn=mt((.90,.86,.76),rough=.45);dk=mt((.02,.018,.022))
on=lambda u,v,d=.03:tuple(F_(u,v)+V(0,-d,0));orb(on(.47,.34,.02),.21,bn,(1,.18,.92));orb(on(.47,.50,.02),.12,bn,(1,.2,.8));[orb(on(.47+s*.055,.36,.06),.055,dk,(1,.3,1.1)) for s in(-1,1)];orb(on(.47,.45,.06),.022,dk,(1,.3,1));[tube('bone',np.array([on(.47-s*.17,.62),on(.47,.72),on(.47+s*.17,.84)]),.030,bn) for s in(-1,1)];[orb(on(.47-s*.17*q,.62 if q>0 else .84),.045,bn,(1,.4,1)) for s in(-1,1) for q in(-1,1)]
# ---- growing things
def hgt(X0,Y0):return float(Z[np.abs(y-Y0).argmin(),np.abs(x-X0).argmin()])
for px,py,S,sd in((252,460,1.15,1),(655,478,.95,2),(470,250,.9,3),(745,255,.85,4),(705,1085,.95,6),(770,985,1.15,8),(690,420,.55,9)):
    X0,Y0=G(px,py,1.0);z0=hgt(X0,Y0);X0,Y0=G(px,py,z0);z0=max(.45,hgt(X0,Y0));mound(X0,Y0,z0-.02,.62*S);plant(X0,Y0,z0+.04,S,sd)
X0,Y0=G(675,785,1.0);shrub(X0,Y0,max(.70,hgt(X0,Y0)-.12),1.08)
# ---- people
D=.60;stand(axolotl,*G(207,930,D),.16,D,1.22);stand(octopus,*G(312,885,D),.0,D,1.26);stand(boy,*G(405,930,D),-.22,D,1.16)
crab=mt((.62,.045,.018),(.92,.16,.05),7.,.2,coat=.9);cx,cy=G(8,605,.1);orb((cx,cy,.10),.24,crab,(1,.8,.62));[limb('l',np.array([(cx+.15*s_,cy,.10),(cx+s_*(.34+.02*j),cy-.18+.11*j,.20),(cx+s_*(.46),cy-.28+.16*j,.0)]),[.04,.03,.012],crab,10) for s_ in(-1,1) for j in range(4)];[orb((cx+s_*.34,cy-.30,.24),.10,crab,(.8,1.2,.8)) for s_ in(-1,1)];[orb((cx+s_*.08,cy-.16,.28),.035,mt((.01,.01,.01),rough=.05,coat=1.)) for s_ in(-1,1)]
s.cycles.use_denoising=True;shoot(out);print('done')
