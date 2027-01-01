# the sea scenes of the film. world() builds what a shot asks for, then the shot places the camera
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from nell import *
from mathutils import noise as MN
def wob(t,s=0):
    i=math.floor(t);f=t-i;f=f*f*(3-2*f);h=lambda k:(math.sin((k+s*57.3)*127.1)*43758.5453)%1;return (h(i)*(1-f)+h(i+1)*f)*2-1
ease=lambda a,b,t:(lambda k:k*k*k*(k*(k*6-15)+10))(min(1,max(0,(t-a)/(b-a))))
def vn(P,sc,oct=5,seed=0):return np.array([MN.fractal(Vector((p[0]*sc+seed,p[1]*sc,p[2]*sc)),.9,2.1,oct) for p in P])
def world(T,o):
  G_=o.get;s=bpy.context.scene;r=np.random.default_rng(11);s.cycles.volume_bounces=0;s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=24;dim=G_('dim',lambda x:1.)
  me=bpy.data.meshes.new('sea');sea=link(bpy.data.objects.new('sea',me));oc=sea.modifiers.new('o','OCEAN');oc.geometry_mode='GENERATE';oc.resolution=oc.viewport_resolution=G_('res',20);oc.spatial_size=90;oc.size=1.;oc.repeat_x=5;oc.repeat_y=5;oc.wave_scale=G_('wave',2.3);oc.choppiness=1.15;oc.wind_velocity=11;oc.wave_scale_min=.02;oc.wave_alignment=.35;oc.wave_direction=1.2;oc.random_seed=4;oc.time=4+T*G_('speed',1.15);oc.use_foam=True;oc.foam_layer_name='foam';oc.foam_coverage=-.12;sea.location=(-225,-60,0)
  m=NT('water');f=m.n('Attribute');f.attribute_name='foam';fo=m.math('MULTIPLY',m.ramp(f.outputs['Fac'],.15,.9),m.ramp(m.noise(1.6,10,.72),.42,.62));n=m.bump(m.noise(3.2,8,.62),.055,.55);n=m.bump(m.noise(.7,5,.6),.16,.4,n);m.set(Base_Color=m.mix(fo,(.004,.014,.018),(.16,.20,.215)),Roughness=m.math('ADD',.045,m.math('MULTIPLY',fo,.6)),IOR=1.333,Specular_IOR_Level=.5,Normal=n);sea.data.materials.append(m.m)
  sea.data.materials.clear();m.set(Base_Color=m.mix(fo,G_('deep',(.004,.014,.018)),G_('foam',(.16,.20,.215))));sea.data.materials.append(m.m)
  hw=NT('hull');sp=hw.n('SeparateXYZ');hw.l(hw.obj(),sp.inputs[0]);pl=hw.attr('plank');gr=hw.n('TexNoise');mp=hw.n('Mapping');mp.inputs['Scale'].default_value=(1,.12,1);hw.l(hw.obj(),mp.inputs[0]);gr.inputs['Scale'].default_value=9;gr.inputs['Detail'].default_value=9;hw.l(mp.outputs[0],gr.inputs['Vector']);c=hw.mix(hw.ramp(gr.outputs[0],.35,.7),(.030,.017,.010),(.115,.066,.036));hw.set(Base_Color=c,Roughness=.55,Normal=hw.bump(gr.outputs[0],.03,.6))
  sc=NT('sail');sn=sc.noise(.9,8,.65);c=sc.mix(sc.ramp(sn,.35,.7),(.24,.17,.095),(.52,.42,.28));sw=sc.n('TexWave',bands_direction='X');sw.inputs['Scale'].default_value=.20;sc.l(sc.obj(),sw.inputs['Vector']);c=sc.mix(sc.ramp(sw.outputs[1],.035,.0),c,(.17,.115,.065));sc.set(Base_Color=c,Roughness=.9,Normal=sc.bump(sc.noise(3,8,.7),.05,.5),Transmission_Weight=0.);tl=sc.n('BsdfTranslucent');sc.l(c,tl.inputs[0]);mx=sc.n('MixShader');mx.inputs[0].default_value=.45;sc.l(sc.p.outputs[0],mx.inputs[1]);sc.l(tl.outputs[0],mx.inputs[2]);sc.l(mx.outputs[0],sc.out.inputs[0])
  ro=NT('rope');ro.set(Base_Color=(.10,.075,.045),Roughness=.9);lampm=glow('lamp',(1,.50,.16),420.)
  pm=NT('needle');pm.set(Base_Color=pm.mix(pm.noise(2.5,5),(.006,.015,.008),(.030,.052,.020)),Roughness=.7);bk=NT('bark');bk.set(Base_Color=(.030,.021,.015),Roughness=.9)
  def pine(seed,H_,bare=0):
      q=np.random.default_rng(seed);v=[];f=[];mi=[]
      def cone(a,b,r0,r1,n,mm):
          a,b=np.array(a),np.array(b);d=b-a;d=d/np.linalg.norm(d);e=np.cross(d,[.3,.9,.1]);e/=np.linalg.norm(e);g=np.cross(d,e);i0=len(v)
          for c,rr in((a,r0),(b,r1)):
              for j in range(n):t=j/n*6.283;v.append(c+rr*(e*math.cos(t)+g*math.sin(t)))
          for j in range(n):f.append([i0+j,i0+(j+1)%n,i0+n+(j+1)%n,i0+n+j]);mi.append(mm)
      bend=q.normal(0,.35,2);tr=lambda z:np.array([bend[0]*(z/H_)**2,bend[1]*(z/H_)**2,z])
      for j in range(7):cone(tr(H_*j/7),tr(H_*(j+1)/7),.24*(1-j/7.2)*H_/14,.24*(1-(j+1)/7.2)*H_/14,8,1)
      z=H_*(.16+.1*q.random())
      while z<H_*.985:
          fr=1-z/H_;ln=(H_*.235)*(fr**.75)*(.75+.4*q.random())+.15
          for a0 in np.linspace(0,6.283,int(5+3*fr)+1)[:-1]:
              if q.random()<(.72 if bare else .10):continue
              a=a0+q.normal()*.35;l=ln*(.7+.5*q.random());D=np.array([math.cos(a),math.sin(a),0]);S=np.array([-D[1],D[0],0]);b=tr(z);pts=[b+D*l*t+np.array([0,0,-.52*l*t**1.5+.24*l*max(0,t-.6)]) for t in np.linspace(0,1,6)]
              cone(pts[0],pts[3],.045,.02,4,1)
              if bare:cone(pts[3],pts[5],.02,.006,3,1);continue
              for k in range(1,6):
                  for sd in(-1,1):
                      for zz in(0,1):
                          t=k/5;wd=l*.34*(1.15-t*.75)*(.8+.4*q.random());c=pts[k];p0=c-D*l*.11;p1=c+D*l*.10;tip=c+S*sd*wd+D*l*.13*q.random()+np.array([0,0,-.30*wd-.16*zz*wd+q.normal()*.05]);i0=len(v);v.extend([p0,p1,tip]);f.append([i0,i0+1,i0+2]);mi.append(0)
          z+=.30+.50*fr*(.8+.4*q.random())
      o=mesh('pine',v,f,None,False);o.data.materials.append(pm.m);o.data.materials.append(bk.m);o.data.polygons.foreach_set('material_index',mi);s.collection.objects.unlink(o);return o.data
  kinds=[pine(i,13+i*1.3) for i in range(6)]+[pine(20+i,12+i*2,1) for i in range(2)] if G_('trees',G_('beast',False)) else []
  def ship(loc,yaw,roll,pitch,sz=1.,seed=0,vel=(0,0),lamp=1.,rock=1.):
      root=link(bpy.data.objects.new('ship',None));O=[];ny,nk=60,11;ys=np.linspace(-1,1,ny)
      for sd in(-1,1):
          rows=[];pk=[]
          for j in range(nk):
              for e in(0,1):
                  q=(j+e*.98)/nk;row=[]
                  for y in ys:
                      beam=2.5*(1-abs(y)**2.6)**.75+.05;keel=-1.1+2.5*abs(y)**3.2;sheer=1.35+1.55*abs(y)**2.4;ang=q*1.45;row.append((sd*(beam*math.sin(ang)**.85+(.05 if e==0 else 0)+(.02)),y*8.3*(1+.06*q),keel+(sheer-keel)*(1-math.cos(ang))/(1-math.cos(1.45))))
                  rows.append(row);pk.append(j)
          O.append(grid('h',np.array(rows),hw.m,thick=.07));O.append(tube('gun',np.array(rows[-1]),.085,hw.m))
      for e_ in(-1,1):O.append(tube('stem',np.array([(0,e_*8.3*(1+.06*q)+e_*.02,1.40+(2.90-1.40)*(1-math.cos(q*1.45))/(1-math.cos(1.45))) for q in np.linspace(-.02,1.06,12)]),.15,hw.m))
      dk=np.array([[(x*2.35*(1-abs(y)**2.6)**.75,y*7.4,.35+.9*abs(y)**2.6) for x in np.linspace(-1,1,9)] for y in np.linspace(-.97,.97,30)]);O.append(grid('deck',dk,hw.m))
      for y in(-4.6,-2,.8,3.6):O.append(tube('th',[(-2.2,y,.85),(2.2,y,.85)],.11,hw.m))
      mast=(0,.6,11.2);O.append(tube('mast',[(0,.5,0),(0,.55,6),mast],.13,hw.m));O.append(tube('yard',[(-3.5,.25,9.9),(0,.15,10.05),(3.5,.25,9.9)],.085,hw.m));O.append(tube('boom',[(-3.6,.2,3.2),(3.6,.2,3.2)],.07,hw.m))
      q=np.random.default_rng(seed);SV=np.array([[(x*(3.35+.15*v),.15-1.55*(math.sin(min(1,v*1.02)*math.pi)**.75)*(1-.45*x*x)-.10*math.sin(x*9+v*3+seed)*v,9.85-6.55*v+.18*math.cos(x*math.pi)*v) for x in np.linspace(-1,1,40)] for v in np.linspace(0,1,40)]);O.append(grid('sail',SV,sc.m,sub=1))
      for x,y,z in((2.4,-3.2,1.6),(-2.4,-3.2,1.6),(2.4,3.8,1.6),(-2.4,3.8,1.6),(0,-8.2,2.8),(0,8.2,2.8),(2.5,1.8,1.5),(-2.5,1.8,1.5)):O.append(tube('r',[(x,y,z),(0,.6,10.9)],.022,ro.m))
      for sx in(-1,1):O.append(tube('r',[(sx*3.5,.25,9.9),(sx*2.1,5.5,1.9)],.018,ro.m));O.append(tube('r',[(sx*3.6,.2,3.2),(sx*2.2,4.5,1.7)],.018,ro.m))
      bpy.ops.mesh.primitive_uv_sphere_add(radius=.15,location=(.0,6.6,3.1),segments=12,ring_count=8);lo=bpy.context.object;lo.data.materials.append(lampm);O.append(lo);O.append(tube('post',[(0,7.3,1.6),(0,7.1,3.7),(0,6.6,3.6),(0,6.6,3.25)],.04,hw.m))
      l=bpy.data.lights.new('l','POINT');l.energy=900*lamp*sz*sz;l.color=(1,.47,.17);l.shadow_soft_size=.12;lg=link(bpy.data.objects.new('l',l));lg.location=(0,6.3,2.9);O.append(lg)
      for i in range(5): # people, as shapes
          x,y=q.uniform(-1.2,1.2),[6.9,4.4,2.2,-2.6,-5][i]+q.normal()*.3;z=.5+.9*abs(y/7.4)**2.6;rs=np.array([[((.27-.10*t+.05*math.sin(t*3.1))*(1 if t<.80 else .46*(1 if t<.97 else .5))*math.cos(a)+x,(.20-.06*t)*(1 if t<.80 else .62)*math.sin(a)+y,z+1.75*t) for a in np.linspace(0,6.283,14)[:-1]] for t in(0,.15,.35,.55,.7,.79,.805,.86,.93,.975,1.)]);O.append(grid('man',rs,bk.m,True,1))
      for o_ in O:o_.parent=root
      hv=.34*math.sin(T*1.15+seed*2.1)*rock+G_('heave',lambda x,y:0)(loc[0],loc[1]);root.location=(loc[0]+vel[0]*T+.12*math.sin(T*.5+seed),loc[1]+vel[1]*T,loc[2]+hv);root.rotation_euler=(pitch+(.035*math.sin(T*1.3+seed))*rock+G_('tip',lambda x,y:0)(loc[0],loc[1]),roll+.055*math.sin(T*.95+seed*1.7)*rock,yaw);root.scale=(sz,)*3
  W_=dict(ship=ship,kinds=kinds,hull=hw.m,bark=bk.m,lampm=lampm)
  if G_('beast',False):
    Y0=98.;L_=62.
    def top(u):return 15.5*np.sqrt(np.clip(1-np.abs(u)**2.5,0,1))*(1+.07*np.sin(u*7+1))
    def half(u):return 17.*np.sqrt(np.clip(1-np.abs(u)**2.8,0,1))*(1-.18*u)
    nu,nv=420,260;u=np.linspace(-.998,.998,nu);a=np.linspace(-.55,math.pi+.55,nv);U_,A_=np.meshgrid(u,a,indexing='ij');X=np.stack([U_*L_,-np.cos(A_)*half(U_),np.sin(A_)*top(U_)],-1)
    P=X.reshape(-1,3);n1=vn(P,.05,6);n2=vn(P,.22,5,9);N=np.stack([np.zeros(len(P)),-np.cos(A_).reshape(-1),np.sin(A_).reshape(-1)],1);side=np.exp(-((P[:,0]+8)/27)**4)*np.exp(-((P[:,2]-5.0)/5.4)**4)*(P[:,1]<0);P=P+N*(n1*1.9+n2*.55)[:,None]+N*(-5.5*side)[:,None];P[:,2]+=.9*np.sin(P[:,0]*.11)*(P[:,2]>6)
    b=NT('hide');co=b.noise(.35,10,.68);c=b.mix(b.ramp(co,.35,.68),(.020,.024,.028),(.105,.108,.105));ba=b.vor(1.5,feature='F1');bn=b.noise(.28,4);bm_=b.math('MULTIPLY',b.ramp(ba,.34,.20),b.ramp(bn,.50,.60));c=b.mix(bm_,c,(.40,.38,.32));st=b.n('TexWave',bands_direction='X');st.inputs['Scale'].default_value=.32;st.inputs['Distortion'].default_value=6;st.inputs['Detail'].default_value=6;b.l(b.obj(),st.inputs['Vector']);c=b.mix(b.math('MULTIPLY',st.outputs[1],.4),c,(.012,.014,.016));g=b.n('NewGeometry');sp=b.n('SeparateXYZ');b.l(g.outputs['Normal'],sp.inputs[0]);mo=b.math('MULTIPLY',b.ramp(sp.outputs[2],.35,.75),b.ramp(b.noise(.5,8,.7),.30,.5));c=b.mix(mo,c,b.mix(b.noise(3,6),(.008,.016,.007),(.040,.060,.022)))
    pz=b.n('SeparateXYZ');b.l(b.obj(),pz.inputs[0]);wet=b.ramp(pz.outputs[2],2.6,.6);hh=b.math('ADD',b.noise(1.4,10,.7),b.math('MULTIPLY',bm_,.5));b.set(Base_Color=b.mix(b.math('MULTIPLY',wet,.55),c,(.006,.009,.011)),Roughness=b.math('SUBTRACT',.72,b.math('MULTIPLY',wet,.55)),Normal=b.bump(hh,.55,.8))
    beast=grid('beast',P.reshape(nu,nv,3),b.m);sk=G_('sink',(0,0,0));beast.location=(6,Y0,-.6-sk[0]);beast.rotation_euler=(sk[1],.015+sk[2],-.20);bpy.context.view_layer.update();MW=np.array(beast.matrix_world)
    W=lambda p:(MW[:3,:3]@np.asarray(p).T).T+MW[:3,3]
    # ribs, where the side has gone
    bo=NT('bone');q=bo.noise(.9,10,.7);cr=bo.n('TexWave',bands_direction='Z');cr.inputs['Scale'].default_value=.5;cr.inputs['Distortion'].default_value=14;cr.inputs['Detail'].default_value=8;bo.l(bo.obj(),cr.inputs['Vector']);c=bo.mix(bo.ramp(q,.35,.65),(.30,.25,.18),(.68,.62,.50));c=bo.mix(bo.math('MULTIPLY',bo.ramp(cr.outputs[1],.80,.98),.22),c,(.09,.07,.05));pz=bo.n('SeparateXYZ');bo.l(bo.obj(),pz.inputs[0]);c=bo.mix(bo.math('MULTIPLY',bo.ramp(pz.outputs[2],3.5,.4),.8),c,(.030,.040,.026));bo.set(Base_Color=c,Roughness=.62,Normal=bo.bump(bo.math('ADD',q,bo.math('MULTIPLY',cr.outputs[1],.22)),.16,.8),Subsurface_Weight=.15,Subsurface_Scale=.4)
    for i,x in enumerate(np.arange(-34,22,5.1)):
        k=70;A=np.linspace(-.35,1.50+.06*math.sin(i*2.1),k);x0=x+r.normal()*.5;uu=x0/L_;H_,Z_=half(uu)*1.00,top(uu)*1.02;C=np.stack([x0+2.2*np.sin(A*1.2)+.35*np.sin(A*5+i),-np.cos(A)*H_,np.sin(A)*Z_],1);broke=i in(3,9)
        if broke:C=C[:int(k*.62)]
        tt=np.linspace(0,1,len(C));R=np.interp(tt,[0,.2,.7,1],[.85,1.05,.95,.30 if broke else .75])*(1+.06*np.sin(tt*23+i));d=np.gradient(C,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];e1=np.cross(d,[1,0,0]);e1/=np.linalg.norm(e1,axis=1)[:,None];e2=np.cross(d,e1);th=np.linspace(0,2*np.pi,28,endpoint=False);Xr=C[:,None]+R[:,None,None]*(np.cos(th)[None,:,None]*e1[:,None]*.72+np.sin(th)[None,:,None]*e2[:,None]*1.15);o=grid('rib',Xr,bo.m,True,1);o.parent=beast
    bw=bmesh.new();bw.from_mesh(beast.data);tree=BVHTree.FromBMesh(bw);done=[]
    for _ in range(9000):
        x,y=r.uniform(-54,54),r.uniform(-12.5,14);dn=MN.noise(Vector((x*.06,y*.09,3)))
        if dn<-.28 or len(done)>=430:continue
        if any((x-a)**2+(y-b_)**2<2.6+2.8*max(0,-dn) for a,b_ in done):continue
        hi=tree.ray_cast(Vector((x,y,60)),Vector((0,0,-1)))
        if hi[0] is None or abs(hi[1].z)<.55 or hi[0].z<7:continue
        done.append((x,y));o=link(bpy.data.objects.new('p',kinds[r.integers(0,8) if r.random()<.25 else r.integers(0,6)]));o.parent=beast;o.location=hi[0]-Vector((0,0,.3));o.rotation_euler=(r.normal()*.05,r.normal()*.05,r.random()*6.28);o.scale=(r.uniform(.55,1.15),)*3
    for a in G_('ships',[]):ship(*a[0],**a[1])
    plank=hw.m;win=glow('win',(1,.52,.18),26.);thatch=NT('roof');thatch.set(Base_Color=thatch.mix(thatch.noise(5,7,.7),(.035,.026,.016),(.14,.105,.062)),Roughness=.95,Normal=thatch.bump(thatch.noise(14,6,.8),.10,.9));q=np.random.default_rng(77);hs_=[]
    def box(c,sz,m,ry_=0,par=None):
        v=[(x*sz[0]/2,y*sz[1]/2,z*sz[2]/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)];o=mesh('b',v,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],m,False);o.location=c;o.rotation_euler=(0,0,ry_);o.parent=par;return o
    for _ in range(400):
        if len(hs_)>=17:break
        x=q.uniform(-40,34);hi=tree.ray_cast(Vector((x,-40,q.uniform(9.5,15))),Vector((0,1,0)))
        if hi[0] is None or any((x-a)**2<26 for a,_b in hs_):continue
        c=hi[0];hs_.append((x,c.y));R=link(bpy.data.objects.new('hut',None));R.parent=beast;R.location=(x,c.y+.2,c.z);R.rotation_euler=(0,0,q.normal()*.25);R.scale=(q.uniform(.85,1.25),)*3
        box((0,-.6,-.15),(6.2,5.6,.25),plank,par=R)
        for a in(-2.7,2.7):o=tube('leg',[(a,-3.1,-.2),(a*.8,-1.0,-5.5)],.13,plank);o.parent=R
        box((0,0,1.55),(4.3,3.4,3.1),plank,par=R)
        for sd in(-1,1):o=mesh('rf',[(-2.7,0,4.9),(2.7,0,4.9),(2.7,sd*2.5,2.75),(-2.7,sd*2.5,2.75),(-2.7,0,5.12),(2.7,0,5.12),(2.7,sd*2.6,2.97),(-2.7,sd*2.6,2.97)],[[0,1,2,3],[4,5,6,7],[0,1,5,4],[2,3,7,6],[0,3,7,4],[1,2,6,5]],thatch.m,False);o.parent=R
        mesh('gb',[(-2.15,-1.7,3.1),(-2.15,1.7,3.1),(-2.15,0,4.85)],[[0,1,2]],plank).parent=R;mesh('gb',[(2.15,-1.7,3.1),(2.15,1.7,3.1),(2.15,0,4.85)],[[0,1,2]],plank).parent=R
        for a in(-1.15,1.05):box((a,-1.73,1.75),(.62,.06,.85),win if dim(x)>.5 else plank,par=R);box((a,-1.77,1.75),(.06,.06,.9),plank,par=R);box((a,-1.77,1.75),(.66,.06,.06),plank,par=R)
        for a in np.linspace(-3,3,7):o=tube('pst',[(a,-3.3,0),(a,-3.3,1.05)],.045,plank);o.parent=R
        o=tube('rl',[(-3,-3.3,1.0),(3,-3.3,1.0)],.04,plank);o.parent=R
        l=bpy.data.lights.new('l','POINT');l.energy=330*(1+.06*wob(T*1.6,len(hs_)))*dim(x);l.color=(1,.47,.17);l.shadow_soft_size=.25;lg=link(bpy.data.objects.new('l',l));lg.location=(0,-2.9,2.3);lg.parent=R;bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(0,-2.9,2.3),segments=10,ring_count=6);bpy.context.object.data.materials.append(lampm if dim(x)>.5 else plank);bpy.context.object.parent=R
        if q.random()<.6:
            z0=-c.z+.4;L=[(1.9,-3.4,0),(1.9+.3*math.sin(T+x),-3.7,z0*.5),(1.9+.5*math.sin(T*.8+x),-3.9,z0)];
            for dx in(-.3,.3):o=tube('ld',[(a+dx,b_,c_) for a,b_,c_ in L],.035,ro.m);o.parent=R
            for t_ in np.linspace(.03,.97,26):
                a,b_,c_=[float(np.interp(t_,[0,.5,1],[p_[i_] for p_ in L])) for i_ in range(3)];o=tube('rg',[(a-.3,b_,c_),(a+.3,b_,c_)],.03,plank);o.parent=R
    hs_.sort()
    for (xa,ya),(xb,yb) in zip(hs_[:-1],hs_[1:]): # rope bridges, with lamps along them
        if xb-xa>17:continue
        A_,B_=[np.array(tree.ray_cast(Vector((x_,-40,12.)),Vector((0,1,0)))[0] or (x_,y_,12.))+[0,-3.0,1.2] for x_,y_ in((xa+2.6,ya),(xb-2.6,yb))];t_=np.linspace(0,1,22)[:,None];P_=A_+(B_-A_)*t_+np.array([0,0,-1])*(1-(2*t_-1)**2)*1.1
        for dy,dz,rr in((-.5,0,.05),(.5,0,.05),(-.5,1.0,.035),(.5,1.0,.035)):o=tube('bg',P_+[0,dy,dz],rr,ro.m);o.parent=beast
        for p_ in P_[::1]:o=box(tuple(p_),(.42,1.1,.06),plank,par=beast)
    # lamps up in the trees: people live here
    for _ in range(16):
        x,y=done[r.integers(0,len(done))];hi=tree.ray_cast(Vector((x,min(y,-4),60)),Vector((0,0,-1)))
        if hi[0] is None:continue
        p=W(np.array(hi[0])+[0,-1.2,2.2]);bpy.ops.mesh.primitive_uv_sphere_add(radius=.16,location=p,segments=8,ring_count=6);bpy.context.object.data.materials.append(lampm if dim(x)>.5 else plank);l=bpy.data.lights.new('l','POINT');l.energy=260*dim(x);l.color=(1,.45,.15);l.shadow_soft_size=.2;link(bpy.data.objects.new('l',l)).location=p
  else:
    for a in G_('ships',[]):ship(*a[0],**a[1])
  # every boat rides the water that is really under it, and no water comes inside the hull
  bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(sea.evaluated_get(dg));sea.modifiers.clear();sea.data=me;n=len(me.vertices);P=np.zeros(n*3,'f4');me.vertices.foreach_get('co',P);P=P.reshape(-1,3).astype(float);off=np.array(sea.location)
  for root in [o for o in bpy.data.objects if o.name.split('.')[0]=='ship' and o.type=='EMPTY']:
      c=np.array(root.location);yaw=root.rotation_euler[2];sz=root.scale[0];d=(P[:,:2]+off[:2]-c[:2])/sz;k=np.flatnonzero((np.abs(d)<13).all(1));x=d[k,0]*math.cos(yaw)+d[k,1]*math.sin(yaw);y=-d[k,0]*math.sin(yaw)+d[k,1]*math.cos(yaw);z=P[k,2]+off[2];w=np.exp(-(x/2.6)**4-(y/8.2)**4);A_=np.stack([np.ones(len(k)),x,y],1);q=np.linalg.solve((A_*w[:,None]).T@A_+np.eye(3)*1e-6,(A_*w[:,None]).T@z)
      extra=G_('heave',lambda x,y:0)(c[0],c[1]);root.location[2]=q[0]-.05*sz+extra;root.rotation_euler[0]+=math.atan(q[2]/sz)*.92;root.rotation_euler[1]-=math.atan(q[1]/sz)*.75
      e=2.5*np.maximum(0,1-np.minimum(1,np.abs(y)/8.3)**2.6)**.75-.30;inn=(np.abs(x)<e)&(np.abs(y)<7.9);P[k[inn],2]=np.minimum(P[k[inn],2],(q[0]+q[1]*x+q[2]*y)[inn]-2.3*sz-off[2])
  me.vertices.foreach_set('co',P.astype('f4').ravel());me.update()
  return W_

def moonskin(name,e,warm=0.,sc=1.):
    mn=NT(name);q=mn.noise(.006/sc,12,.62);c=mn.mix(mn.ramp(q,.36,.62),(.22,.26,.29),(.86,.90,.90));c=mn.mix(mn.math('MULTIPLY',mn.ramp(mn.vor(.05/sc),.10,.0),.35),c,(.95,.96,.95));c=mn.mix(mn.math('MULTIPLY',mn.ramp(mn.noise(.05/sc,10,.7),.55,.75),.5),c,(.30,.34,.37))
    if warm>0:
        w=mn.n('TexWave');w.inputs['Scale'].default_value=.011/sc;w.inputs['Distortion'].default_value=16;w.inputs['Detail'].default_value=6;mn.l(mn.obj(),w.inputs['Vector']);ve=mn.ramp(w.outputs[1],.86,1.);g=mn.ramp(mn.noise(.0052/sc,7,.6),.30,.70);hot=mn.mix(g,(.20,.030,.008),(1.15,.40,.085));hot=mn.mix(mn.math('MULTIPLY',ve,.75),hot,(.13,.010,.005));c=mn.mix(min(1,warm)*.90,c,hot)
    mn.set(Base_Color=(0,0,0),Emission_Color=c,Emission_Strength=e);return mn.m
def moon(loc,R,e=.62,warm=0.):bpy.ops.mesh.primitive_uv_sphere_add(radius=R,location=loc,segments=128,ring_count=64);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(moonskin('moon',e,warm))
def sunlamp(frm,to,e,c,ang):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=ang;link(bpy.data.objects.new('s',l)).rotation_euler=(Vector(to)-Vector(frm)).to_track_quat('-Z','Y').to_euler()
def sky(c,k=.9):
    s=bpy.context.scene;wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;n=wd.node_tree.nodes['Background'];n.inputs[0].default_value=(*c,1);n.inputs[1].default_value=k;return wd
def skyramp(low,high,k=1.,mid=None,clouds=None,T=0):
    wd=sky(low,k);t=wd.node_tree;N=t.nodes;tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Generated'],sp.inputs[0]);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.0;e[0].color=(*low,1);e[1].position=.55;e[1].color=(*high,1)
    if mid:x=e.new(.14);x.color=(*mid,1)
    t.links.new(sp.outputs[2],r.inputs[0]);out=r.outputs[0]
    if clouds:
        mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.2,2.2,9.);mp.inputs['Location'].default_value=(T*.006,0,0);t.links.new(tc.outputs['Generated'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.1;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.62;t.links.new(mp.outputs[0],n.inputs['Vector']);mr=N.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';mr.inputs[1].default_value=.50;mr.inputs[2].default_value=.72;t.links.new(n.outputs[0],mr.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';t.links.new(mr.outputs[0],mx.inputs[0]);t.links.new(out,mx.inputs[6]);mx.inputs[7].default_value=(*clouds,1);out=mx.outputs[2]
    t.links.new(out,N['Background'].inputs[0]);return wd
def mist(d,c=(.62,.78,.92),top=52,g=.55,loc=(0,300),size=(900,700)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(*loc,top/2-2));cu=bpy.context.object;cu.scale=(*size,top);fm=bpy.data.materials.new('mist');fm.use_nodes=True;t=fm.node_tree;t.nodes.clear();v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs['Color'].default_value=(*c,1);v.inputs['Density'].default_value=d;v.inputs['Anisotropy'].default_value=g;om=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(v.outputs[0],om.inputs[1]);cu.data.materials.append(fm)
def cold(mloc,R,e=.62,d=.0026,key=9.):
    moon(mloc,R,e);sunlamp((mloc[0]*1.5,1000,330),(20,-60,8),key,(.62,.80,1.),.20);sunlamp((-.75,-.5,.55),(0,0,0),1.15,(.42,.64,1.),.5);sky((.022,.046,.070));mist(d)
def expo(x):bpy.context.scene.view_settings.exposure=x
# 1. the long water
def water(T,s):
    S=[((x,y,-.1),a,.05,.02,1,i+1) for i,(x,y,a) in enumerate([(-16,150,.3),(9,205,-.4),(34,240,.2),(-46,260,.1),(-3,330,.5),(62,340,-.2),(-70,390,.3),(24,420,0)])]
    world(T,dict(ships=[(a,dict(vel=(.5*(-1)**i,-.4),lamp=3.)) for i,a in enumerate(S)],wave=2.0,res=20));cold((0,1150,92),265,.50,.0007,2.2)
    z=ease(-1.5,7.,T);camera((-5+5*z,-8+34*z,1.7+8.5*z),(0,150,-3+34*ease(-.3,4.2,T)),34,11,90,.006*math.sin(T*.7));expo(.55-6*(1-ease(-.6,1.4,T)))
# 2. a village on a dead giant
def deep(T,s):
    world(T,dict(beast=True,ships=[(((-7.5,47,-.15),-2.55,.07,.02,1,1),dict(vel=(0,.25))),(((12.5,64,-.1),2.45,-.05,-.03,1,2),{}),(((-27,80,-.1),-2.7,.04,.03,1,3),{})]));cold((-215,1150,255),265)
    k=T/7.;k=k*k*(3-2*k)*.6+k*.4;camera((8.5-5.5*k,4+20*k,2.2+4.6*k+.10*math.sin(T*1.1)),(-3.0+1.5*k,92,15.6+2.2*k),30,11,55,.010*math.sin(T*.8));expo(1.15)
# 3. and it goes under
def sink(T,s):
    a=max(0,T-.4);dn=.55*a+.30*a*a;tip=-.012*a-.0050*a*a;o=np.random.default_rng(3);off={}
    def dim(x):
        h=abs(math.sin(x*91.7))*3.2+1.3+max(0,(x+40)/80)*1.5;return 1-ease(h,h+.12,T)
    world(T,dict(beast=True,sink=(dn,.010*a,tip),dim=dim,wave=3.0,foam=(.34,.40,.42),ships=[(((-9,52,-.1),-2.3,.05,.02,1,1),dict(rock=1+.55*min(a,3),vel=(-.35,-.9))),(((13,61,-.1),2.7,-.05,-.03,1,2),dict(rock=1+.6*min(a,3),vel=(.5,-.9))),(((-30,78,-.1),-2.7,.04,.03,1,3),dict(rock=1+.6*min(a,3)))]));cold((-190,1150,255),265)
    camera((3-.25*T,12+.5*T,4.2+.12*math.sin(T*1.5)),(-2.5,92,16.5-.75*T),31,11,58,.018*math.sin(T*.9));expo(1.15-6*ease(6.0,7.0,T))
# 7. ten crews
def fleet(T,s):
    X=[(-3.2,24),(9,40),(-13,48),(2,66),(21,72),(-27,84),(-6,98),(13,112),(34,124),(-20,136)]
    world(T,dict(ships=[(((x,y,-.1),.06*math.sin(i*2.),.05,.02,1,i+1),dict(vel=(0,1.5+.12*(i%3)),lamp=1.6)) for i,(x,y) in enumerate(X)],wave=2.7));cold((0,1150,205),265,.66,.0020)
    z=ease(-2,8,T);camera((1.5-4*z,-4+9*z,3.0+8.5*z+.12*math.sin(T*1.2)),(0,110,21+2*z),33,11,40,.012*math.sin(T*.9));expo(1.05)
# ---- the moon as ten pieces of shell
def shards(R):
    c=os.path.join('/tmp','shards.npz')
    if os.path.exists(c):z=np.load(c);return [(z[f'v{i}']*R,z[f'f{i}'],z[f'c{i}']*R) for i in range(10)]
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7,radius=1);o=bpy.context.object;me=o.data;V=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',V);V=V.reshape(-1,3);F=np.zeros(len(me.polygons)*3,int);me.polygons.foreach_get('vertices',F);F=F.reshape(-1,3);bpy.data.objects.remove(o)
    S=[(-.10,-.95,.42),(.14,-.95,-.36)]+[(math.cos(a)*.9,-.30,math.sin(a)*.9) for a in np.arange(8)*.7854+.3];S=np.array(S);S/=np.linalg.norm(S,axis=1)[:,None];C=V[F].mean(1);n=np.stack([vn(C,1.7,5,q) for q in(0,7,13)],1)*.30+np.stack([vn(C,9,4,q) for q in(3,5,11)],1)*.045;own=np.linalg.norm((C+n)[:,None]-S[None],axis=2).argmin(1);D={}
    for i in range(10):
        f=F[own==i];ids=np.unique(f);m=-np.ones(len(V),int);m[ids]=np.arange(len(ids));f=m[f];v=V[ids];k=len(v);E={}
        for a,b,c_ in f:
            for e in((a,b),(b,c_),(c_,a)):E[tuple(sorted(e))]=E.get(tuple(sorted(e)),0)+1 if tuple(sorted(e)) in E else 1
        dirs={tuple(sorted(e)):e for a,b,c_ in f for e in((a,b),(b,c_),(c_,a))};rim=[dirs[e] for e,q in E.items() if q==1];th=.085+.018*vn(v,6,3,2);vi=v*(1-th[:,None]);side=[(b,a,a+k) for a,b in rim]+[(b,a+k,b+k) for a,b in rim];D[f'v{i}']=np.concatenate([v,vi]).astype('f4');D[f'f{i}']=np.concatenate([np.c_[f,np.zeros(len(f),int)],np.c_[f[:,::-1]+k,np.ones(len(f),int)],np.c_[np.array(side),np.full(len(side),2)]]);D[f'c{i}']=v.mean(0)
    np.savez(c,**D);z=np.load(c);return [(z[f'v{i}']*R,z[f'f{i}'],z[f'c{i}']*R) for i in range(10)]
def brokenmoon(C,R,e,warm,place,rimglow,lit=None):
    out=moonskin('out',e,warm);rock=lit
    hot=NT('hot');hot.set(Base_Color=(.35,.22,.12),Emission_Color=hot.mix(hot.ramp(hot.noise(.02,8,.7),.35,.65),(1,.20,.03),(1,.62,.20)),Emission_Strength=rimglow)
    for i,(v,f,c) in enumerate(shards(R)):
        o=mesh('sh',v-c,f[:,:3].tolist(),None,True);o.data.materials.append(rock or out);o.data.materials.append(rock or hot.m);o.data.materials.append(rock or hot.m);o.data.polygons.foreach_set('material_index',f[:,3].tolist());p,ax,an=place(i,c);o.location=Vector(C)+Vector(p);o.rotation_mode='AXIS_ANGLE';o.rotation_axis_angle=(an,*ax)
# 11. something knocks back
KN=(.45,1.25,2.0,2.7,3.25,3.75,4.15)
def crack(T,s):
    p=0;pu=0
    for i,k in enumerate(KN):
        if T>=k:p=i+ease(0,.16,T-k);pu=math.exp(-(T-k)*4.)*ease(0,.07,T-k)
    p/=len(KN);w=ease(-.5,3.4,T);S=[(-3.6,24),(10,42),(-15,52),(4,74),(24,80),(-30,92),(-9,112)];C=(0,1150,215)
    world(T,dict(ships=[(((x,y,-.1),.06*math.sin(i*2.),.05,.02,1,i+1),dict(vel=(0,.3),lamp=1.4)) for i,(x,y) in enumerate(S)],wave=2.6))
    def place(i,c):
        d=np.array(c)/np.linalg.norm(c);op=min(1,max(0,p*1.5-.06*i));return c+d*(3.5*op+2.5*pu)+np.array([0,0,0]),(d[1],0.3,-d[0]),.012*op*math.sin(i*3.)
    brokenmoon(C,265,.62+.25*pu,.25+.75*w,place,1.2+7*p+9*pu);bpy.ops.mesh.primitive_uv_sphere_add(radius=236,location=C,segments=64,ring_count=32);bpy.context.object.data.materials.append(glow('core',(1,.44,.12),(.3+7*p)*(1+.9*pu)))
    warm=(1,.48+.20*(1-w),.20+.55*(1-w));sunlamp((0,1000,330),(20,-60,8),7+8*p+10*pu,warm,.20);sunlamp((-.75,-.5,.55),(0,0,0),.9,(.42,.60,.95),.5);sky((.030+.03*w,.040,.056-.02*w));mist(.0024,(.95,.72,.52) if w>.5 else (.75,.76,.78))
    z=T/5;sh=.05*pu;camera((.5+sh*wob(T*9,1),-2+5*z,3.6+.12*math.sin(T*1.2)+sh*wob(T*9,2)),(0,110,25),33,11,40,.012*math.sin(T*.9));expo(.95)
# 13 and 14. it breaks, and it comes down
LAND_=[(-95,330,3.3),(120,400,4.5),(-210,560,2.5),(235,620,5.4),(12,760,6.1),(-330,700,3.9),(350,820,3.0),(150,930,6.8),(-130,980,4.9),(40,1050,7.4)]
def plume(x,y,a,w,seed,dens=1.):
    # a wall of thrown water, as soft sheets that face us
    if a<=0 or a>7:return
    H_=w*(1.9*(1-math.exp(-a*1.5)))-a*a*3.0;W_=w*(.75+.28*a)
    if H_<6:return
    for k in range(3):
        m=NT('pl');uv=m.n('UVMap').outputs[0];sp=m.n('SeparateXYZ');m.l(uv,sp.inputs[0]);u=m.math('SUBTRACT',m.math('MULTIPLY',sp.outputs[0],2.),1.);v=sp.outputs[1];mp=m.n('Mapping');mp.inputs['Location'].default_value=(seed*3.1+k*7,-a*.34+k,0);mp.inputs['Scale'].default_value=(W_/w*2.3,H_/w*1.25,1);m.l(uv,mp.inputs[0]);n=m.noise(1.5,10,.66,mp.outputs[0]);au=m.math('ABSOLUTE',u);top=m.math('SUBTRACT',m.math('ADD',m.math('MULTIPLY',n,1.35),.12),m.math('MULTIPLY',m.math('MULTIPLY',au,au),.55));f=m.math('MULTIPLY',m.ramp(m.math('SUBTRACT',top,v),.0,.30),m.ramp(au,1.,.55));f=m.math('MULTIPLY',f,m.ramp(v,-.02,.10));f=m.math('MULTIPLY',f,(.62*dens)*math.exp(-max(0,a-1.4)*.42)*min(1,a*5));tr=m.n('BsdfTransparent');mx=m.n('MixShader');m.l(f,mx.inputs[0]);m.l(tr.outputs[0],mx.inputs[1]);tl=m.n('BsdfTranslucent');tl.inputs[0].default_value=(.82,.80,.78,1);df=m.n('BsdfDiffuse');df.inputs[0].default_value=(.72,.74,.76,1);ad=m.n('MixShader');ad.inputs[0].default_value=.62;m.l(df.outputs[0],ad.inputs[1]);m.l(tl.outputs[0],ad.inputs[2]);m.l(ad.outputs[0],mx.inputs[2]);m.l(mx.outputs[0],m.out.inputs[0]);yy=y+(k-1)*w*.22
        me=bpy.data.meshes.new('pl');me.from_pydata([(x-W_*(1+.1*k),yy,-4),(x+W_*(1+.1*k),yy,-4),(x+W_*(1+.1*k),yy,H_),(x-W_*(1+.1*k),yy,H_)],[],[[0,1,2,3]]);ul=me.uv_layers.new(name='UVMap')
        for j,c in enumerate(((0,0),(1,0),(1,1),(0,1))):ul.data[j].uv=c
        link(bpy.data.objects.new('pl',me),m.m)
def fall(T,s):
    b=max(0,T-.55);C=(0,1150,215);R=265;S=[(-3.6,26),(10,43),(-15,53),(4,75),(24,81),(-30,93)];q=np.random.default_rng(5);ax=[(lambda v:tuple(v/np.linalg.norm(v)))(q.normal(0,1,3)) for _ in range(10)];sp=q.uniform(.10,.34,10)*q.choice([-1,1],10);hv=sum(math.sin(max(0,T-t-.9)*1.9)*math.exp(-max(0,T-t-.9)*.5)*min(1,max(0,T-t-.9)) for x,y,t in LAND_[:4])
    world(T,dict(ships=[(((x,y,-.1),.10*math.sin(i*2.),.05,.02,1,i+1),dict(rock=1+.6*min(3,b),vel=(0,-.4),lamp=1.2)) for i,(x,y) in enumerate(S)],wave=2.7+.45*min(b,4),heave=lambda x,y:.25*hv,tip=lambda x,y:.07*hv,foam=(.30,.30,.29)))
    def place(i,c):
        x,y,t=LAND_[i];c=np.array(c);d=c/np.linalg.norm(c);tt=t-.0;u=min(1,b/tt);zl=-R*.10+np.array([26,34,20,30,55,20,24,40,30,50])[i]-C[2];out=c+d*(150*(1-math.exp(-b*2.2)));h=1-(1-u)**1.7;tx=np.array([x-C[0],y-C[1],0]);p=out*(1-h)+tx*h;zz=out[2]+70*b*(1-u)-(out[2]-zl)*u**2.4;after=max(0,b-tt);p[2]=zz if b<tt else zl-10*(1-math.exp(-after*2))+5*math.sin(after*2.2)*math.exp(-after*.8);return p,ax[i],sp[i]*(min(b,tt)*3.0+.25*(1-math.exp(-after*2)))
    fl=math.exp(-b*1.15) if b>0 else 0;rock=None
    if b<=0:pl=lambda i,c:(np.array(c)*(1.016),(1,0,0),0.)
    else:pl=place
    g=NT('shell');nz=g.noise(.018,10,.66);gg=g.n('NewGeometry');g.set(Base_Color=g.mix(g.ramp(nz,.35,.65),(.34,.31,.27),(.80,.76,.68)),Roughness=.85,Normal=g.bump(g.noise(.05,9,.7),5.,.8),Emission_Color=(1,.34,.08),Emission_Strength=.30*fl+.02);brokenmoon(C,R,.9,1.,pl,11 if b<=0 else 0,None if b<=0 else g.m)
    for i,(x,y,t) in enumerate(LAND_):plume(x,y-40,b-t,120 if y<700 else 150,i)
    sr=22+44*math.exp(-b*1.8) if b>0 else 236;bpy.ops.mesh.primitive_uv_sphere_add(radius=sr,location=(C[0],C[1]+120*(b>0),C[2]+95*ease(0,6,b)),segments=48,ring_count=24);bpy.context.object.data.materials.append(glow('sun',(1,.60,.26),26+210*fl if b>0 else 26))
    zc=C[2]+95*ease(0,6,b);sunlamp((0,1150,zc),(0,0,0),(7+45*fl) if b>0 else 14,(1,.60,.30),.10);sunlamp((-.75,-.5,.55),(0,0,0),1.25,(.50,.62,.95),.5);skyramp((.34+.7*fl,.135+.38*fl,.050+.16*fl),(.012+.20*fl,.016+.11*fl,.034+.06*fl),1.,(.13+.5*fl,.060+.26*fl,.045+.12*fl),(.16,.085,.060),T);mist(.00055,(1,.80,.62),60)
    sh=sum(math.exp(-(T-.55-t)*2.4)*(1 if y<650 else .5) for x,y,t in LAND_ if T-.55>t)+2.2*(math.exp(-b*2.) if b>0 else 0);z=ease(0,9,T);camera((.5+.10*sh*wob(T*6,1),0+3*z,3.8+.9*hv*.6+.10*sh*wob(T*6,2)),(0,110,36-8*z),27,11,40,.02*math.sin(T*.9)+.006*sh*wob(T*5,3));expo(.55)
# 15. the wave
def wave(T,s):
    yw=250-46*T;w=world(T,dict(ships=[(((x,y,-.1),a,.05,.02,1,i+1),dict(rock=1.6,lamp=1.3)) for i,(x,y,a) in enumerate([(-4.5,25,-2.7),(9,38,2.8),(-17,49,-2.5),(21,60,2.6)])],wave=3.6,foam=(.30,.31,.31),heave=lambda x,y:30*math.exp(-((y-yw+16)/20)**2),tip=lambda x,y:.60*math.exp(-((y-yw+30)/16)**2)))
    nx,ny=260,170;X,Y=np.meshgrid(np.linspace(-170,170,nx),np.linspace(-60,90,ny),indexing='ij');H_=52+6*np.sin(X*.021+T*.5)+4*np.sin(X*.055-T*.8);f=np.where(Y<0,np.exp(-(Y/21)**2),np.exp(-(Y/60)**2));Z=H_*f;crl=np.clip((Z/H_-.72)/.28,0,1)**2;n=vn(np.stack([X,Y,Z+T*9],-1).reshape(-1,3),.045,5).reshape(X.shape);n2=vn(np.stack([X,Y,Z+T*16],-1).reshape(-1,3),.18,4,5).reshape(X.shape);P=np.stack([X+n*2,yw+Y-crl*(19+4*np.sin(X*.05))+n*3.5*f,Z-4-crl*3+(n*3.2+n2*.9)*np.minimum(1,f*2)],-1)
    m=NT('wv');a=m.attr('fo');lace=m.ramp(m.noise(.16,11,.74),.42,.60);st=m.n('TexNoise');mp=m.n('Mapping');mp.inputs['Scale'].default_value=(.20,.05,.045);mp.inputs['Location'].default_value=(0,0,T*.5);m.l(m.obj(),mp.inputs[0]);st.inputs['Detail'].default_value=9;st.inputs['Scale'].default_value=1.;st.inputs['Roughness'].default_value=.7;m.l(mp.outputs[0],st.inputs['Vector']);fo=m.math('MAXIMUM',m.math('MULTIPLY',m.ramp(a,.70,.95),m.ramp(m.noise(.30,11,.72),.34,.52)),m.math('MULTIPLY',m.math('MULTIPLY',lace,m.ramp(st.outputs[0],.50,.62)),m.ramp(a,.05,.6)),clamp=True);m.set(Base_Color=m.mix(fo,(.005,.020,.023),(.60,.60,.58)),Roughness=m.math('ADD',.07,m.math('MULTIPLY',fo,.6)),IOR=1.33,Normal=m.bump(m.noise(.5,9,.68),.7,.6),Emission_Color=m.mix(m.ramp(a,.55,.95),(.004,.030,.030),(.10,.30,.22)),Emission_Strength=m.math('MULTIPLY',m.ramp(a,.35,.92),m.math('SUBTRACT',.85,m.math('MULTIPLY',fo,.7))));o=grid('wave',P,m.m,sub=1);at=o.data.attributes.new('fo','FLOAT','POINT');at.data.foreach_set('value',np.clip(f*.92+n*.16-.02*(Y>6)*np.clip((Y-6)/8,0,8),0,1).astype('f4').reshape(-1))
    for i in range(9):plume(-150+37*i+6*math.sin(i*7),yw+5,1.0+.20*math.sin(i*3.+T*2.),47+5*math.sin(i*5.),i+20+T*.12,1.)
    skyramp((.42,.17,.065),(.014,.019,.038),1.,(.15,.072,.050),(.20,.10,.065),T);bpy.ops.mesh.primitive_uv_sphere_add(radius=42,location=(150,1150,330));bpy.context.object.data.materials.append(glow('sun',(1,.60,.26),40));sunlamp((150,1150,330),(0,0,0),12,(1,.60,.30),.08);sunlamp((-.75,-.9,.55),(0,0,0),1.5,(.50,.62,.90),.5);mist(.0007,(1,.80,.62),60)
    camera((1.5+.05*wob(T*3,1),-3,3.4+3.2*ease(1.5,4.5,T)+.06*wob(T*3,2)),(0,110,27+14*ease(1.2,4.2,T)),25,11,34,.03*math.sin(T*1.1));expo(.75-7*ease(4.1,4.6,T))
# 16. and then there was land
ISL=[(-46,118,31,13,.3),(44,96,27,19,1.9),(-95,225,50,26,2.2),(20,262,42,16,4.),(112,250,58,34,5.),(-30,390,60,30,1.),(75,470,90,38,3.)]
def land(T,s):
    w=world(T,dict(trees=True,ships=[(((-1.5,46,-.1),.04,.03,.02,1,1),dict(vel=(.1,1.6),lamp=0.02)),(((9,92,-.1),-.1,.03,.02,1,2),dict(vel=(-.1,1.4),lamp=.02)),(((-3,150,-.1),.1,.03,.02,1,3),dict(vel=(0,1.2),lamp=.02))],wave=1.1,deep=(.006,.030,.036),foam=(.30,.33,.33)));q=np.random.default_rng(9)
    ck=NT('cliff');st=ck.n('TexWave',bands_direction='Z');st.inputs['Scale'].default_value=.14;st.inputs['Distortion'].default_value=5;st.inputs['Detail'].default_value=7;ck.l(ck.obj(),st.inputs['Vector']);n=ck.noise(.16,11,.66);c=ck.mix(ck.ramp(n,.34,.68),(.40,.36,.29),(.86,.82,.73));c=ck.mix(ck.math('MULTIPLY',st.outputs[1],.30),c,(.46,.40,.32));g=ck.attr('g');gr=ck.mix(ck.noise(.35,9,.7),(.035,.075,.014),(.16,.21,.050));c=ck.mix(ck.ramp(ck.math('ADD',g,ck.math('MULTIPLY',ck.math('SUBTRACT',ck.noise(.30,8,.7),.5),.9)),.42,.62),c,gr);pz=ck.n('SeparateXYZ');gg=ck.n('NewGeometry');ck.l(gg.outputs['Position'],pz.inputs[0]);c=ck.mix(ck.math('MULTIPLY',ck.ramp(pz.outputs[2],1.8,.2),.7),c,(.07,.075,.05));ck.set(Base_Color=c,Roughness=.9,Normal=ck.bump(ck.math('ADD',n,ck.math('MULTIPLY',st.outputs[1],.25)),1.1,.9))
    for i,(x,y,R,H_,a0) in enumerate(ISL):
        na=300;nt=90;A=np.linspace(0,2*np.pi,na,endpoint=False);lob=1+.20*np.sin(A*2+a0)+.10*np.sin(A*5+a0*2)+.04*np.sin(A*11+a0);rows=[];G=[]
        for t in np.linspace(0,1,nt):
            if t<.42:k=t/.42;rr=1.05-.10*k+.02*np.sin(k*9);z=-3+(H_*.62+3)*k**.9;gr_=0*A+(k-.93)*4
            else:k=(t-.42)/.58;rr=(.95)*(1-k)**.9;z=H_*.62+H_*.60*(1-(1-k)**2.)*(1+.28*np.sin(A*3+a0));gr_=0*A+1.
            rows.append(np.stack([x+np.sin(A)*R*lob*rr,y-np.cos(A)*R*lob*rr,0*A+z],1));G.append(gr_)
        P=np.array(rows);p=P.reshape(-1,3);d=vn(p,.055,6,i*9);e=vn(p,.30,4,i*5);ou=np.stack([np.sin(A),-np.cos(A),0*A],1)[None].repeat(nt,0).reshape(-1,3);fl=(np.arange(nt)/(nt-1)<.45)[:,None].repeat(na,1).reshape(-1);p=p+ou*(d*4.6+e*.9)[:,None]*np.where(fl,1,.0)[:,None];p[:,2]+=(d*2.6+e*.3)*(~fl);o=grid('isl',p.reshape(nt,na,3),ck.m,True);at=o.data.attributes.new('g','FLOAT','POINT');at.data.foreach_set('value',np.clip(np.array(G).reshape(-1),0,1).astype('f4'));bw=bmesh.new();bw.from_mesh(o.data);tr=BVHTree.FromBMesh(bw);n_=0
        for _ in range(4000):
            if n_>=int(260 if i<2 else 330):break
            a=q.random()*6.283;k=math.sqrt(q.random())*.95;X,Y=x+math.sin(a)*R*k,y-math.cos(a)*R*k
            if MN.noise(Vector((X*.045,Y*.045,i)))<-.12:continue
            h=tr.ray_cast(Vector((X,Y,120)),Vector((0,0,-1)))
            if h[0] is None or abs(h[1].z)<.62 or h[0].z<H_*.5:continue
            n_+=1;t=link(bpy.data.objects.new('p',w['kinds'][q.integers(0,6)]));t.location=h[0]-Vector((0,0,.3));t.rotation_euler=(0,0,q.random()*6.28);t.scale=(q.uniform(.32,.62),)*3
    skyramp((.62,.34,.17),(.035,.085,.16),.95,(.30,.25,.24),(.80,.46,.28),T);sx=(35,1150,205);bpy.ops.mesh.primitive_uv_sphere_add(radius=40,location=sx,segments=48,ring_count=24);bpy.context.object.data.materials.append(glow('sun',(1,.74,.42),16.));sunlamp(sx,(0,0,0),3.2,(1,.62,.34),.06);sunlamp((-.9,-.35,.75),(0,0,0),2.5,(1,.80,.60),.12);mist(.0011,(1,.84,.68),60)
    bd=glow('bird',(0,0,0),0.);
    for i in range(9):
        c=np.array([-26+6*(i%5)+3*math.sin(i*5.)+2.2*T,88+9*(i%3),33+3.2*(i%4)+.5*math.sin(T+i)]);f=.5*math.sin(T*5+i*1.9);o=mesh('bd',[c+[0,0,0],c+[-.75,.15,.25+f*.45],c+[-1.7,.1,.05+f],c+[.75,.15,.25+f*.45],c+[1.7,.1,.05+f],c+[0,.35,-.05]],[[0,1,5],[1,2,5],[0,5,3],[3,5,4]],bd,False)
    z=ease(-1.5,8,T);camera((-1+2*z,-6+12*z,3.5+11*z),(3,110,15+2*z),29,11,70,.004*math.sin(T*.8));expo(.15)
SHOTS=dict(water=(water,90),deep=(deep,105),sink=(sink,105),fleet=(fleet,90),crack=(crack,75),fall=(fall,135),wave=(wave,70),land=(land,105))
if __name__=='__main__':
    # python scenes.py "water:2 deep:4" width spp out.png
    from PIL import Image
    a=sys.argv;I=[]
    for i,q in enumerate(a[1].split()):
        n,t=q.split(':');t0=time.time();w=int(a[2]);s=scene(w,w*16//9,int(a[3]));SHOTS[n][0](float(t),s);b=time.time()-t0;s.render.filepath=f'/tmp/look{i}.png';bpy.ops.render.render(write_still=True);print('LOOK',n,t,'build',round(b,1),'draw',round(time.time()-t0-b,1),flush=True);os.system(f'python3 finish.py /tmp/look{i}.png /tmp/lookf{i}.png .45 .1');I.append(Image.open(f'/tmp/lookf{i}.png'))
    W=Image.new('RGB',(sum(x.width for x in I),I[0].height));x=0
    for im in I:W.paste(im,(x,0));x+=im.width
    W.save(a[4])
