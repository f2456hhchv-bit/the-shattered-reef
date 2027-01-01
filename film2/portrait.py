import sys;sys.path.insert(0,'/home/claude/reef/film2');from nell import *
w,h,spp=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);out=sys.argv[4];s=scene(w,h,spp);t=time.time()
ex=H.add(H.lr('eyebrows-#-down',.35,.10),{H.U+'mouth-corner-puller':.10,H.U+'mouth-compression':.15},H.lr('eye-#-slit',.12))
b,bvh,P,E,ez=build(ex,gaze=(.06,.02),wind=.55);hat(ez);clothes(H.shape(H.add(H.NELL,ex)),P,ez)
lantern((-.150,-.300,ez-.190),3.6)
wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.010,.020,.034,1)
area((.75,.85,ez+.55),(0,-.04,ez),15,.5,(.46,.68,1.));area((-.9,.6,ez+.3),(0,-.04,ez),3.2,.4,(.42,.64,1.));area((.55,-1.0,ez+.25),(0,-.1,ez),2.6,.5,(.40,.60,.95))
# far lamps and the moon, well out of focus
r=np.random.default_rng(4)
for i in range(16):bpy.ops.mesh.primitive_uv_sphere_add(radius=.06*r.uniform(.6,1.3),location=(r.uniform(-2.6,2.6),9+r.random()*5,ez-1.25+r.random()*.75),segments=12,ring_count=8);bpy.context.object.data.materials.append(glow('g',(1,.46,.14),r.uniform(6,20)))
bpy.ops.mesh.primitive_uv_sphere_add(radius=2.3,location=(1.9,24,ez+2.3),segments=48,ring_count=24);m=NT('moon');m.set(Base_Color=(0,0,0),Emission_Color=m.mix(m.ramp(m.noise(1.1,6),.35,.65),(.42,.55,.66),(.85,.93,1.)),Emission_Strength=.75);bpy.context.object.data.materials.append(m.m)
d=.86;cam=camera((-.13,-.12-d,ez+.005),(-.012,-.10,ez-.030),66,4.0,d-.022)
s.render.filepath=out;print('built',round(time.time()-t,1));t=time.time();bpy.ops.render.render(write_still=True);print('rendered',round(time.time()-t,1))
