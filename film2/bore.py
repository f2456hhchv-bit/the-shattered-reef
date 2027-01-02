# the front of the flood: a wall of white water, repeating from side to side
import sys;from world2d import *;from PIL import Image
from scipy.ndimage import gaussian_filter as GF
PX=32.5;S_=math.sin(PITCH);L=384/PX;s=view(864,700,PX*2,(0,0,0),28,True);light(s,3.4);s.view_settings.exposure=.70;s.render.image_settings.color_mode='RGBA'
nx,ny=560,420;x=np.linspace(-L*.56,L*.56,nx);y=np.linspace(4.2,-9.5,ny);X,Y=np.meshgrid(x,y,indexing='ij');R=L/6.2832;f=lambda sc,o,sd:np.frompyfunc(lambda a,b:MN.fractal(Vector((R*math.cos(a/R)*sc+sd,R*math.sin(a/R)*sc,b*sc)),.85,2.1,o),2,1)(X,Y).astype(float)
n1,n2=f(.55,4,3),f(1.6,5,9);e=2.6+n1*1.5-Y;h=np.where(e>0,2.1*(1-np.exp(-e*1.9))*np.exp(-np.maximum(0,e-1)*.17)+.0,-1.2);foam=GF(np.clip(1.20-e*.21+n2*1.0+n1*.5,0,1),1.5)*(e>0);Z=GF(h+(n2*.13+n1*.42)*np.clip(e*2,0,1)*(.35+.65*foam),1.6)
m=NT('bore');a=m.attr('foam');n=m.noise(7,11,.74);fo=m.math('MULTIPLY',m.ramp(a,.10,.80),m.ramp(m.math('ADD',n,m.math('MULTIPLY',a,.45)),.40,.84));m.set(Base_Color=m.mix(fo,(.006,.038,.050),(.80,.84,.82)),Roughness=m.mix(fo,(.14,.14,.14),(.95,.95,.95)),Normal=m.bump(n,.05,.8))
P=np.stack([X,Y+n2*.3*np.clip(e,0,1),Z],-1);o=grid('bore',P,m.m);q=o.data.attributes.new('foam','FLOAT','POINT');q.data.foreach_set('value',foam.astype('f4').ravel());r=np.random.default_rng(2);w=m.m
k=NT('spray');k.set(Base_Color=(.85,.88,.87),Roughness=.8)
for _ in range(260):
    a_=r.uniform(-L/2,L/2);i=int((a_-x[0])/(x[1]-x[0]));yy=2.6+n1[i,120]*1.5-abs(r.normal(0,.35));z=r.uniform(1.0,2.5);R_=r.uniform(.018,.055)
    for dx in(-L,0,L):
        if abs(a_+dx)<L*.56:bpy.ops.mesh.primitive_uv_sphere_add(radius=R_,segments=8,ring_count=6,location=(a_+dx,yy,z));bpy.context.object.data.materials.append(k.m)
s.render.filepath='/tmp/bore.png';bpy.ops.render.render(write_still=True);im=Image.open('/tmp/bore.png').convert('RGBA').crop((48,0,816,700));A=np.asarray(im).copy();yy=np.arange(700)[:,None];A[...,3]=(A[...,3]*np.clip((640-yy)/170,0,1)).astype('u1');t=np.nonzero(A[...,3].max(1)>20)[0].min();A=A[t&~1:640];Image.fromarray(A).save('td/bore.png');print(A.shape)
