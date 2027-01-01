# paths.py folder first last width : for every pixel of every picture, where that point is in the next and the previous picture
import sys,os,time;import numpy as np,bpy;from mathutils import Matrix;import OpenEXR
d,k0,k1,w=sys.argv[1],*map(int,sys.argv[2:5]);h=w*16//9
def emit(m):
    m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');t.links.new(e.outputs[0],o.inputs[0]);a=t.nodes.new('ShaderNodeAttribute');v=t.nodes.new('ShaderNodeVectorMath');v.operation='ADD';v.inputs[1].default_value=(256,256,256);t.links.new(a.outputs['Vector'],v.inputs[0]);t.links.new(v.outputs[0],e.inputs['Color']);return a
def at(me,n,v):a=me.attributes.new(n,'FLOAT_VECTOR','POINT');a.data.foreach_set('vector',v.astype('f4').reshape(-1))
L={}
def load(k):
    if k not in L:L[k]=dict(np.load(f'{d}/{k:04d}.npz')) if os.path.exists(f'{d}/{k:04d}.npz') else None
    for j in [j for j in L if j<k-2]:del L[j]
    return L[k]
def proj(P,c,lens):
    M=np.linalg.inv(c);q=P@M[:3,:3].T+M[:3,3];f=lens[0]/lens[1]*h;z=-q[...,2];return q[...,0]/z*f+w/2,h/2-q[...,1]/z*f,z
for k in range(k0,k1+1):
    if os.path.exists(f'{d}/{k:04d}_p.npy'):continue
    t0=time.time();A,N,P=load(k),load(k+1),load(k-1);N=N or A;P=P or A
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=1;s.cycles.use_denoising=False;s.cycles.max_bounces=0;s.cycles.pixel_filter_type='BOX';s.cycles.filter_width=.01;s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.seed=3
    s.render.use_persistent_data=True;s.render.film_transparent=True
    m=bpy.data.materials.new('m');ATT=emit(m)
    for key in A:
        if not key.endswith('_v'):continue
        v=A[key];b=key[:-2];n,p=[(X[key] if key in X and X[key].shape==v.shape else v) for X in(N,P)]
        if key[0] in 'mg':
            if key[0]=='g':q=int(round(len(v)**.5));i_=(np.arange(q-1)[:,None]*q+np.arange(q-1)[None]).reshape(-1);f=np.concatenate([np.stack([i_,i_+1,i_+q+1],1),np.stack([i_,i_+q+1,i_+q],1)]).astype('i4')
            else:f=A[b+'_f']
            me=bpy.data.meshes.new(b);me.vertices.add(len(v));me.vertices.foreach_set('co',v.reshape(-1));me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.reshape(-1));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(len(f))*3);me.update();D=me
        else:
            K=int(A[b+'_k'][0]);D=bpy.data.hair_curves.new(b);D.add_curves([K]*(len(v)//K));D.position_data.foreach_set('vector',v.reshape(-1));a=D.attributes.get('radius') or D.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.full(len(v),.00016,'f4'))
        Mi=np.linalg.inv(A['cam']);zc=-(v@Mi[2,:3]+Mi[2,3]);at(D,'pos',np.stack([np.maximum(zc,-200),0*zc,0*zc],1));at(D,'nxt',np.clip(n-v,-250,250));at(D,'prv',np.clip(p-v,-250,250));D.materials.append(m);s.collection.objects.link(bpy.data.objects.new(b,D))
    c=bpy.data.cameras.new('c');c.lens=float(A['lens'][0]);c.sensor_fit='VERTICAL';c.sensor_height=float(A['lens'][1]);c.clip_start=.01;c.clip_end=5000;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.matrix_world=Matrix(A['cam'].tolist());s.camera=o
    s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='32';s.render.image_settings.color_mode='RGBA';R={}
    for n in('pos','nxt','prv'):
        ATT.attribute_name=n;s.render.filepath=f'/tmp/paths_{w}_{n}';bpy.ops.render.render(write_still=True);ch=OpenEXR.File(f'/tmp/paths_{w}_{n}.exr',separate_channels=True).channels();R[n]=np.stack([ch[c_].pixels for c_ in 'RGB'],-1);al=ch['A'].pixels
    # depth gives the point on the pixel's own line of sight; its movement was drawn as colour
    hit=al>.5;R={n:R[n].astype('f8')-256 for n in R};yy,xx=np.mgrid[0:h,0:w]+.5;out=np.zeros((h,w,7),'f4');x0,y0=xx,yy;z=np.where(hit,R['pos'][...,0],1.);fx=A['lens'][0]/A['lens'][1]*h;po=(np.stack([(xx-w/2)/fx,(h/2-yy)/fx,-np.ones_like(xx)],-1)*z[...,None])@A['cam'][:3,:3].T+A['cam'][:3,3];nx,pv=[po+np.where(hit[...,None],R[n],0) for n in('nxt','prv')]
    for i,(Q,X) in enumerate(((nx,N),(pv,P))):
        x,y,zz=proj(Q,X['cam'],X['lens']);out[...,i*3]=np.where(hit,x-x0,0);out[...,i*3+1]=np.where(hit,y-y0,0);out[...,i*3+2]=np.where(hit,zz,2e4)
        # the far sky only moves because the camera turns
        fx=A['lens'][0]/A['lens'][1]*h;D_=np.stack([(xx-w/2)/fx,(h/2-yy)/fx,-np.ones_like(xx)],-1)@A['cam'][:3,:3].T;a,b,_=proj(D_*1e4+X['cam'][:3,3],X['cam'],X['lens']);out[...,i*3]=np.where(hit,out[...,i*3],a-xx);out[...,i*3+1]=np.where(hit,out[...,i*3+1],b-yy)
    out[...,6]=np.where(hit,z,2e4);np.save(f'{d}/{k:04d}_p.npy',out.astype('f2') if os.environ.get('SMALL') else out);print('PATH',k,round(time.time()-t0,1),'mean move',np.round(np.hypot(out[...,0],out[...,1])[hit].mean(),2),'px',flush=True)
