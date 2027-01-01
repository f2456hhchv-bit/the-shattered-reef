import sys;sys.path.insert(0,'.');import bpy,numpy as np,time
from mathutils import Vector
import human as H
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=True;s.render.resolution_x=360;s.render.resolution_y=480
ex=[{},H.add(H.lr('eyebrows-#-down',.5),{H.U+'mouth-corner-puller':.25,H.U+'mouth-compression':.2},H.lr('eye-#-slit',.3)),H.add(H.lr('eyebrows-#-up',.7),H.lr('eye-#-opened-up',.7),{H.U+'mouth-open':.35})]
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.25,.28,.32,1)
def L(loc,e,size,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=size;l.color=c;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(HD)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
V=H.toz(H.shape(H.NELL));eye=[c[0]-1 for f in H.G['helper-l-eye'] for c in f];eyr=[c[0]-1 for f in H.G['helper-r-eye'] for c in f];HD=((V[eye].mean(0)+V[eyr].mean(0))/2).tolist();print('eyes at',V[eye].mean(0),V[eyr].mean(0),'eye r',(V[eye].max(0)-V[eye].min(0))/2);bd=np.array(sorted({c[0]-1 for f in H.G['body'] for c in f}));hd=V[bd][V[bd][:,2]>HD[2]-.13];print('head box',hd.min(0),hd.max(0))
L((.5,-.6,HD[2]+.4),12,.4);L((-.6,.3,HD[2]+.3),8,.3)
c=bpy.data.cameras.new('c');c.lens=85;co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co
n=0
for i,e in enumerate(ex):
    v=H.shape(H.add(H.NELL,e));obs=[H.part('b',v,['body'],2),H.part('e',v,['helper-l-eye','helper-r-eye'],1),H.part('t',v,['helper-upper-teeth','helper-lower-teeth','helper-tongue'])]
    for a in ((0,.9) if i<2 else (.5,)):
        d=.95;co.location=(HD[0]+np.sin(a)*d,HD[1]-np.cos(a)*d,HD[2]);co.rotation_euler=(Vector((HD[0],HD[1]+.05,HD[2]-.03))-co.location).to_track_quat('-Z','Y').to_euler();s.render.filepath=f'/tmp/clay{n}.png';t=time.time();bpy.ops.render.render(write_still=True);print('t',round(time.time()-t,1));n+=1
    for o in obs:bpy.data.objects.remove(o)
