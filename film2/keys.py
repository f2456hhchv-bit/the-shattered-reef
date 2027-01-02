# keys.py SHOT out first last rate width spp : draws pictures `rate` times a second, and records where every point and hair is, so the in-betweens can be exact
import sys;from shots import *
try:
    import scenes;SHOTS.update(scenes.SHOTS)
except ModuleNotFoundError:pass
import importlib.util
for m_ in('crew','close','gfilm'):
    if importlib.util.find_spec(m_):SHOTS.update(__import__(m_).SHOTS)
name,out,k0,k1,rate,w,spp=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:8]);os.makedirs(out,exist_ok=True)
def snap(p):
    dg=bpy.context.evaluated_depsgraph_get();D={};n=0
    for o in bpy.context.scene.collection.all_objects:
        M=np.array(o.matrix_world)
        # mist and thrown spray are see-through: what lies behind them sets the path
        if o.data is not None and getattr(o.data,'materials',None) and o.data.materials[0] and o.data.materials[0].name.startswith(('mist','pl.')) or o.name.split('.')[0]=='pl':continue
        if o.name=='sea':
            # the sea is an even grid: every other point will do, and its faces needn't be stored
            e=o.evaluated_get(dg);me=e.to_mesh();q=int(round(len(me.vertices)**.5));v=np.zeros(q*q*3,'f4');me.vertices.foreach_get('co',v);v=v.reshape(q,q,3)[::2,::2].reshape(-1,3)@M[:3,:3].T+M[:3,3];D['g000_v']=v.astype('f4');e.to_mesh_clear();continue
        if o.type in('MESH','CURVE'):
            e=o.evaluated_get(dg);me=e.to_mesh()
            if me is None or not len(me.polygons):continue
            v=np.zeros(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',v);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3];me.calc_loop_triangles();t=np.zeros(len(me.loop_triangles)*3,'i4');me.loop_triangles.foreach_get('vertices',t);D[f'm{n:03d}_v']=v.astype('f4');D[f'm{n:03d}_f']=t.reshape(-1,3);e.to_mesh_clear()
        elif o.type=='CURVES':
            v=np.zeros(len(o.data.points)*3,'f4');o.data.position_data.foreach_get('vector',v);D[f'h{n:03d}_v']=v.reshape(-1,3);D[f'h{n:03d}_k']=np.array([len(o.data.curves[0].points)])
        else:continue
        n+=1
    c=bpy.context.scene.camera;D['cam']=np.array(c.matrix_world);D['lens']=np.array([c.data.lens,c.data.sensor_height]);np.savez(p,**D)
for k in range(k0,k1+1):
    p=f'{out}/{k:04d}'
    if os.path.exists(p+'.npz') and (spp==0 or os.path.exists(p+'.png')):continue
    t=time.time();s=scene(w,w*16//9,max(spp,1));s.cycles.seed=k;s.cycles.denoising_prefilter='ACCURATE';s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';SHOTS[name][0](k/rate,s);bpy.context.view_layer.update();snap(p+'.npz')
    if spp:s.render.filepath=p;s.render.image_settings.color_depth='16';bpy.ops.render.render(write_still=True)
    print('KEY',k,round(time.time()-t,1),flush=True)
