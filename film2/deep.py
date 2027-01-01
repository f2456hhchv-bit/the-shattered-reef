# a dead greatback in the Long Water, for the path-traced film
import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from nell import *
from mathutils import noise as MN
import os
def wob(t,s=0):
    i=math.floor(t);f=t-i;f=f*f*(3-2*f);h=lambda k:(math.sin((k+s*57.3)*127.1)*43758.5453)%1;return (h(i)*(1-f)+h(i+1)*f)*2-1
name,outd,f0,f1,st,w,spp=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:8]);h=w*16//9;os.makedirs(outd,exist_ok=True);LAST=143
def frame(F):
  T=F/24
  s=scene(w,h,spp);t0=time.time();r=np.random.default_rng(11)
  s.cycles.volume_bounces=0;s.cycles.max_bounces=5
  def vn(P,sc,oct=5,seed=0):
      return np.array([MN.fractal(Vector((p[0]*sc+seed,p[1]*sc,p[2]*sc)),.9,2.1,oct) for p in P])
  # --- the sea
  me=bpy.data.meshes.new('sea');sea=link(bpy.data.objects.new('sea',me));o=sea.modifiers.new('o','OCEAN');o.geometry_mode='GENERATE';o.resolution=o.viewport_resolution=20;o.spatial_size=90;o.size=1.;o.repeat_x=5;o.repeat_y=5;o.wave_scale=2.3;o.choppiness=1.15;o.wind_velocity=11;o.wave_scale_min=.02;o.wave_alignment=.35;o.wave_direction=1.2;o.random_seed=4;o.time=4+T*1.15;o.use_foam=True;o.foam_layer_name='foam';o.foam_coverage=-.12;sea.location=(-225,-60,0)
  m=NT('water');f=m.n('Attribute');f.attribute_name='foam';fo=m.math('MULTIPLY',m.ramp(f.outputs['Fac'],.15,.9),m.ramp(m.noise(1.6,10,.72),.42,.62));n=m.bump(m.noise(3.2,8,.62),.055,.55);n=m.bump(m.noise(.7,5,.6),.16,.4,n);m.set(Base_Color=m.mix(fo,(.004,.014,.018),(.16,.20,.215)),Roughness=m.math('ADD',.045,m.math('MULTIPLY',fo,.6)),IOR=1.333,Specular_IOR_Level=.5,Normal=n);sea.data.materials.append(m.m)
  # --- the greatback: 130 m from nose to tail, x runs along it
  Y0=98.;L_=62.
  def top(u):return 15.5*np.sqrt(np.clip(1-np.abs(u)**2.5,0,1))*(1+.07*np.sin(u*7+1))
  def half(u):return 17.*np.sqrt(np.clip(1-np.abs(u)**2.8,0,1))*(1-.18*u)
  nu,nv=420,260;u=np.linspace(-.998,.998,nu);a=np.linspace(-.55,math.pi+.55,nv);U_,A_=np.meshgrid(u,a,indexing='ij');X=np.stack([U_*L_,-np.cos(A_)*half(U_),np.sin(A_)*top(U_)],-1)
  P=X.reshape(-1,3);n1=vn(P,.05,6);n2=vn(P,.22,5,9);N=np.stack([np.zeros(len(P)),-np.cos(A_).reshape(-1),np.sin(A_).reshape(-1)],1);side=np.exp(-((P[:,0]+8)/27)**4)*np.exp(-((P[:,2]-5.0)/5.4)**4)*(P[:,1]<0);P=P+N*(n1*1.9+n2*.55)[:,None]+N*(-5.5*side)[:,None];P[:,2]+=.9*np.sin(P[:,0]*.11)*(P[:,2]>6)
  b=NT('hide');co=b.noise(.35,10,.68);c=b.mix(b.ramp(co,.35,.68),(.020,.024,.028),(.105,.108,.105));ba=b.vor(1.5,feature='F1');bn=b.noise(.28,4);bm_=b.math('MULTIPLY',b.ramp(ba,.34,.20),b.ramp(bn,.50,.60));c=b.mix(bm_,c,(.40,.38,.32));st=b.n('TexWave',bands_direction='X');st.inputs['Scale'].default_value=.32;st.inputs['Distortion'].default_value=6;st.inputs['Detail'].default_value=6;b.l(b.obj(),st.inputs['Vector']);c=b.mix(b.math('MULTIPLY',st.outputs[1],.4),c,(.012,.014,.016));g=b.n('NewGeometry');sp=b.n('SeparateXYZ');b.l(g.outputs['Normal'],sp.inputs[0]);mo=b.math('MULTIPLY',b.ramp(sp.outputs[2],.35,.75),b.ramp(b.noise(.5,8,.7),.30,.5));c=b.mix(mo,c,b.mix(b.noise(3,6),(.008,.016,.007),(.040,.060,.022)))
  pz=b.n('SeparateXYZ');b.l(b.obj(),pz.inputs[0]);wet=b.ramp(pz.outputs[2],2.6,.6);hh=b.math('ADD',b.noise(1.4,10,.7),b.math('MULTIPLY',bm_,.5));b.set(Base_Color=b.mix(b.math('MULTIPLY',wet,.55),c,(.006,.009,.011)),Roughness=b.math('SUBTRACT',.72,b.math('MULTIPLY',wet,.55)),Normal=b.bump(hh,.55,.8))
  beast=grid('beast',P.reshape(nu,nv,3),b.m);beast.location=(6,Y0,-.6);beast.rotation_euler=(0,.015,-.20);bpy.context.view_layer.update();MW=np.array(beast.matrix_world)
  W=lambda p:(MW[:3,:3]@np.asarray(p).T).T+MW[:3,3]
  # ribs, where the side has gone
  bo=NT('bone');q=bo.noise(.9,10,.7);cr=bo.n('TexWave',bands_direction='Z');cr.inputs['Scale'].default_value=.5;cr.inputs['Distortion'].default_value=14;cr.inputs['Detail'].default_value=8;bo.l(bo.obj(),cr.inputs['Vector']);c=bo.mix(bo.ramp(q,.35,.65),(.30,.25,.18),(.68,.62,.50));c=bo.mix(bo.math('MULTIPLY',bo.ramp(cr.outputs[1],.80,.98),.22),c,(.09,.07,.05));pz=bo.n('SeparateXYZ');bo.l(bo.obj(),pz.inputs[0]);c=bo.mix(bo.math('MULTIPLY',bo.ramp(pz.outputs[2],3.5,.4),.8),c,(.030,.040,.026));bo.set(Base_Color=c,Roughness=.62,Normal=bo.bump(bo.math('ADD',q,bo.math('MULTIPLY',cr.outputs[1],.22)),.16,.8),Subsurface_Weight=.15,Subsurface_Scale=.4)
  for i,x in enumerate(np.arange(-34,22,5.1)):
      k=70;A=np.linspace(-.35,1.50+.06*math.sin(i*2.1),k);x0=x+r.normal()*.5;uu=x0/L_;H_,Z_=half(uu)*1.00,top(uu)*1.02;C=np.stack([x0+2.2*np.sin(A*1.2)+.35*np.sin(A*5+i),-np.cos(A)*H_,np.sin(A)*Z_],1);broke=i in(3,9)
      if broke:C=C[:int(k*.62)]
      tt=np.linspace(0,1,len(C));R=np.interp(tt,[0,.2,.7,1],[.85,1.05,.95,.30 if broke else .75])*(1+.06*np.sin(tt*23+i));d=np.gradient(C,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];e1=np.cross(d,[1,0,0]);e1/=np.linalg.norm(e1,axis=1)[:,None];e2=np.cross(d,e1);th=np.linspace(0,2*np.pi,28,endpoint=False);Xr=C[:,None]+R[:,None,None]*(np.cos(th)[None,:,None]*e1[:,None]*.72+np.sin(th)[None,:,None]*e2[:,None]*1.15);o=grid('rib',Xr,bo.m,True,1);o.parent=beast
  # --- pines: a trunk, whorls of drooping boughs, needles as fine fans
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
  kinds=[pine(i,13+i*1.3) for i in range(6)]+[pine(20+i,12+i*2,1) for i in range(2)];bw=bmesh.new();bw.from_mesh(beast.data);tree=BVHTree.FromBMesh(bw);done=[]
  for _ in range(9000):
      x,y=r.uniform(-54,54),r.uniform(-12.5,14);dn=MN.noise(Vector((x*.06,y*.09,3)))
      if dn<-.28 or len(done)>=430:continue
      if any((x-a)**2+(y-b_)**2<2.6+2.8*max(0,-dn) for a,b_ in done):continue
      hi=tree.ray_cast(Vector((x,y,60)),Vector((0,0,-1)))
      if hi[0] is None or abs(hi[1].z)<.55 or hi[0].z<7:continue
      done.append((x,y));o=link(bpy.data.objects.new('p',kinds[r.integers(0,8) if r.random()<.25 else r.integers(0,6)]));o.parent=beast;o.location=hi[0]-Vector((0,0,.3));o.rotation_euler=(r.normal()*.05,r.normal()*.05,r.random()*6.28);o.scale=(r.uniform(.55,1.15),)*3
  print('trees',len(done))
  # --- ships: 17 m, clinker planks, a square sail, rigging, a lamp
  hw=NT('hull');sp=hw.n('SeparateXYZ');hw.l(hw.obj(),sp.inputs[0]);pl=hw.attr('plank');gr=hw.n('TexNoise');mp=hw.n('Mapping');mp.inputs['Scale'].default_value=(1,.12,1);hw.l(hw.obj(),mp.inputs[0]);gr.inputs['Scale'].default_value=9;gr.inputs['Detail'].default_value=9;hw.l(mp.outputs[0],gr.inputs['Vector']);c=hw.mix(hw.ramp(gr.outputs[0],.35,.7),(.030,.017,.010),(.115,.066,.036));hw.set(Base_Color=c,Roughness=.55,Normal=hw.bump(gr.outputs[0],.03,.6))
  sc=NT('sail');sn=sc.noise(.9,8,.65);c=sc.mix(sc.ramp(sn,.35,.7),(.24,.17,.095),(.52,.42,.28));sw=sc.n('TexWave',bands_direction='X');sw.inputs['Scale'].default_value=.20;sc.l(sc.obj(),sw.inputs['Vector']);c=sc.mix(sc.ramp(sw.outputs[1],.035,.0),c,(.17,.115,.065));sc.set(Base_Color=c,Roughness=.9,Normal=sc.bump(sc.noise(3,8,.7),.05,.5),Transmission_Weight=0.);tl=sc.n('BsdfTranslucent');sc.l(c,tl.inputs[0]);mx=sc.n('MixShader');mx.inputs[0].default_value=.45;sc.l(sc.p.outputs[0],mx.inputs[1]);sc.l(tl.outputs[0],mx.inputs[2]);sc.l(mx.outputs[0],sc.out.inputs[0])
  ro=NT('rope');ro.set(Base_Color=(.10,.075,.045),Roughness=.9);lampm=glow('lamp',(1,.50,.16),420.)
  def ship(loc,yaw,roll,pitch,sz=1.,seed=0):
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
      dk=np.array([[(x*2.35*(1-abs(y)**2.6)**.75,y*7.4,.35+.9*abs(y)**2.6) for x in np.linspace(-1,1,9)] for y in np.linspace(-.97,.97,30)]);O.append(grid('deck',dk,hw.m))
      for y in(-4.6,-2,.8,3.6):O.append(tube('th',[(-2.2,y,.85),(2.2,y,.85)],.11,hw.m))
      mast=(0,.6,11.2);O.append(tube('mast',[(0,.5,0),(0,.55,6),mast],.13,hw.m));O.append(tube('yard',[(-3.5,.25,9.9),(0,.15,10.05),(3.5,.25,9.9)],.085,hw.m));O.append(tube('boom',[(-3.6,.2,3.2),(3.6,.2,3.2)],.07,hw.m))
      q=np.random.default_rng(seed);SV=np.array([[(x*(3.35+.15*v),.15-1.55*(math.sin(min(1,v*1.02)*math.pi)**.75)*(1-.45*x*x)-.10*math.sin(x*9+v*3+seed)*v,9.85-6.55*v+.18*math.cos(x*math.pi)*v) for x in np.linspace(-1,1,40)] for v in np.linspace(0,1,40)]);O.append(grid('sail',SV,sc.m,sub=1))
      for x,y,z in((2.4,-3.2,1.6),(-2.4,-3.2,1.6),(2.4,3.8,1.6),(-2.4,3.8,1.6),(0,-8.2,2.8),(0,8.2,2.8),(2.5,1.8,1.5),(-2.5,1.8,1.5)):O.append(tube('r',[(x,y,z),(0,.6,10.9)],.022,ro.m))
      for sx in(-1,1):O.append(tube('r',[(sx*3.5,.25,9.9),(sx*2.1,5.5,1.9)],.018,ro.m));O.append(tube('r',[(sx*3.6,.2,3.2),(sx*2.2,4.5,1.7)],.018,ro.m))
      bpy.ops.mesh.primitive_uv_sphere_add(radius=.15,location=(.0,6.6,3.1),segments=12,ring_count=8);lo=bpy.context.object;lo.data.materials.append(lampm);O.append(lo);O.append(tube('post',[(0,7.3,1.6),(0,7.1,3.7),(0,6.6,3.6),(0,6.6,3.25)],.04,hw.m))
      l=bpy.data.lights.new('l','POINT');l.energy=900;l.color=(1,.47,.17);l.shadow_soft_size=.12;lg=link(bpy.data.objects.new('l',l));lg.location=(0,6.3,2.9);O.append(lg)
      for i in range(5): # people, as shapes
          x,y=q.uniform(-1.2,1.2),[6.9,4.4,2.2,-2.6,-5][i]+q.normal()*.3;z=.5+.9*abs(y/7.4)**2.6;rs=np.array([[((.27-.10*t+.05*math.sin(t*3.1))*(1 if t<.80 else .46*(1 if t<.97 else .5))*math.cos(a)+x,(.20-.06*t)*(1 if t<.80 else .62)*math.sin(a)+y,z+1.75*t) for a in np.linspace(0,6.283,14)[:-1]] for t in(0,.15,.35,.55,.7,.79,.805,.86,.93,.975,1.)]);O.append(grid('man',rs,bk.m,True,1))
      for o_ in O:o_.parent=root
      root.location=(loc[0]+.12*math.sin(T*.5+seed),loc[1]+T*.25*(seed%2),loc[2]+.34*math.sin(T*1.15+seed*2.1));root.rotation_euler=(pitch+.035*math.sin(T*1.3+seed),roll+.055*math.sin(T*.95+seed*1.7),yaw);root.scale=(sz,)*3
  ship((-7.5,47,-.15),-2.55,.07,.02,1,1);ship((12.5,64,-.1),2.45,-.05,-.03,1,2);ship((-27,80,-.1),-2.7,.04,.03,1,3)
  # the people who live up there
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
      for a in(-1.15,1.05):box((a,-1.73,1.75),(.62,.06,.85),win,par=R);box((a,-1.77,1.75),(.06,.06,.9),plank,par=R);box((a,-1.77,1.75),(.66,.06,.06),plank,par=R)
      for a in np.linspace(-3,3,7):o=tube('pst',[(a,-3.3,0),(a,-3.3,1.05)],.045,plank);o.parent=R
      o=tube('rl',[(-3,-3.3,1.0),(3,-3.3,1.0)],.04,plank);o.parent=R
      l=bpy.data.lights.new('l','POINT');l.energy=330*(1+.12*wob(T*6,len(hs_)));l.color=(1,.47,.17);l.shadow_soft_size=.25;lg=link(bpy.data.objects.new('l',l));lg.location=(0,-2.9,2.3);lg.parent=R;bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(0,-2.9,2.3),segments=10,ring_count=6);bpy.context.object.data.materials.append(lampm);bpy.context.object.parent=R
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
      p=W(np.array(hi[0])+[0,-1.2,2.2]);bpy.ops.mesh.primitive_uv_sphere_add(radius=.16,location=p,segments=8,ring_count=6);bpy.context.object.data.materials.append(lampm);l=bpy.data.lights.new('l','POINT');l.energy=260;l.color=(1,.45,.15);l.shadow_soft_size=.2;link(bpy.data.objects.new('l',l)).location=p
  # --- the Low Moon, and the air
  mn=NT('moon');q=mn.noise(.006,12,.62);cr=mn.vor(.030);cv=mn.math('MULTIPLY',mn.ramp(cr,.16,.34),1.);c=mn.mix(mn.ramp(q,.36,.62),(.22,.26,.29),(.86,.90,.90));c=mn.mix(mn.math('MULTIPLY',mn.ramp(mn.vor(.05),.10,.0),.35),c,(.95,.96,.95));c=mn.mix(mn.math('MULTIPLY',mn.ramp(mn.noise(.05,10,.7),.55,.75),.5),c,(.30,.34,.37));mn.set(Base_Color=(0,0,0),Emission_Color=c,Emission_Strength=.62);bpy.ops.mesh.primitive_uv_sphere_add(radius=265,location=(-215,1150,255),segments=96,ring_count=48);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(mn.m)
  sun=bpy.data.lights.new('s','SUN');sun.energy=9.;sun.color=(.62,.80,1.);sun.angle=.20;so=link(bpy.data.objects.new('s',sun));so.rotation_euler=(Vector((20,-60,8))-Vector((-330,1000,330))).to_track_quat('-Z','Y').to_euler()
  k=bpy.data.lights.new('k','SUN');k.energy=1.15;k.color=(.42,.64,1.);k.angle=.5;link(bpy.data.objects.new('k',k)).rotation_euler=(Vector((.75,.50,-.55))).to_track_quat('-Z','Y').to_euler()
  wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;N=wd.node_tree;N.nodes['Background'].inputs[0].default_value=(.022,.046,.070,1);N.nodes['Background'].inputs[1].default_value=.9
  # mist as a slab lying on the sea
  bpy.ops.mesh.primitive_cube_add(size=1,location=(0,300,24));cu=bpy.context.object;cu.scale=(900,700,52);fm=bpy.data.materials.new('mist');fm.use_nodes=True;t=fm.node_tree;t.nodes.clear();vs=t.nodes.new('ShaderNodeVolumeScatter');vs.inputs['Color'].default_value=(.62,.78,.92,1);vs.inputs['Density'].default_value=.0026;vs.inputs['Anisotropy'].default_value=.55;om=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(vs.outputs[0],om.inputs[1]);cu.data.materials.append(fm)
  k_=T/6.;k_=k_*k_*(3-2*k_)*.6+k_*.4;camera((8.5-5.5*k_,4+20*k_,2.2+4.6*k_+.10*math.sin(T*1.1)),(-3.0+1.5*k_,92,15.6+2.2*k_),30,11,55,.010*math.sin(T*.8));s.view_settings.exposure=1.15
  s.cycles.seed=F;s.render.image_settings.color_depth='16';s.render.filepath=f'{outd}/{name}{F:04d}.png';b_=time.time()-t0;bpy.ops.render.render(write_still=True);print('FRAME',F,'build',round(b_,1),'render',round(time.time()-t0-b_,1),flush=True)
for F in range(f0,min(f1,LAST)+1,st):frame(F)
