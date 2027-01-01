import sys;sys.path.insert(0,'.');import bpy,numpy as np;from mathutils import Vector;import human as H,rig
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=16;s.cycles.use_denoising=True;s.render.resolution_x=420;s.render.resolution_y=620
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.38,.42,1)
P=H.toz(H.shape(H.NELL));r=rig.Rig(P);print({b:np.round(r.h[b],3).tolist() for b in('spine01','neck01','head','upperarm01.R','lowerarm01.R','wrist.R','finger3-1.R')})
r.turn('head',rig.rot((0,0,1),.25));T=np.array([-.17,-.36,.55]);r.arm('R',T,(-.45,-.1,.15));r.hand('R',(.25,-.85,.35),(.1,-.35,-.9) if len(sys.argv)<2 else eval(sys.argv[1]),(.95,1.25,.8),1.);Q=r.skin(P);print('wrist',r.at('wrist.R',r.h['wrist.R']))
v=Q*10;v=np.stack([v[:,0],v[:,2],-v[:,1]],1);o=H.part('b',v,['body'],1)
l=bpy.data.lights.new('l','AREA');l.energy=40;l.size=.6;lo=bpy.data.objects.new('l',l);s.collection.objects.link(lo);lo.location=(.9,-1.2,1.3);lo.rotation_euler=(Vector((0,0,.5))-lo.location).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c');c.lens=50;co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co
for i,(loc,at) in enumerate([((0,-1.9,.55),(0,0,.5)),((-1.5,-1.1,.7),(-.1,-.1,.5)),((-.35,-.85,.62),tuple(T+np.array([.02,-.08,.02])))]):
    co.location=loc;co.rotation_euler=(Vector(at)-co.location).to_track_quat('-Z','Y').to_euler();s.render.filepath=f'/tmp/r{i}.png';bpy.ops.render.render(write_still=True)
