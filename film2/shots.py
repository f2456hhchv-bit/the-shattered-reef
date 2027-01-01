# python shots.py SHOT outdir first last step width spp   (frames at 24 a second)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from captain import *;import captain as C
def backdrop(s,moon=(1.9,24,ez+2.3),seed=4,amb=(.010,.020,.034),t=0):
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(*amb,1);r=np.random.default_rng(seed)
    for i in range(18):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.055*r.uniform(.6,1.3),location=(r.uniform(-2.8,2.8),9+r.random()*5,ez-1.30+r.random()*.75+.05*math.sin(t*1.1+i)),segments=12,ring_count=8);bpy.context.object.data.materials.append(glow('g',(1,.46,.14),r.uniform(6,20)*(1+.08*n1(t*1.5,i))))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=2.3,location=moon,segments=48,ring_count=24);m=NT('moon');m.set(Base_Color=(0,0,0),Emission_Color=m.mix(m.ramp(m.noise(1.1,6),.35,.65),(.42,.55,.66),(.85,.93,1.)),Emission_Strength=.62);bpy.context.object.data.materials.append(m.m)
def lamp(t,s):
    U=H.U
    def grip(tt):k=ease(.25,2.55,tt);return np.array([-.215+.055*k+.004*n1(tt*1.3,1),-.315-.055*k,ez-.335+.345*k+.0035*n1(tt*1.7,2)])
    up=lambda tt:ease(1.5,3.0,tt);bl=lambda tt:max([0]+[ease(a-.17,a,tt)*(1-ease(a+.04,a+.36,tt)) for a in(.50,3.60)]);lo=lambda tt:1-ease(1.75,2.45,tt)
    A=dict(head=lambda tt:(.20-.17*up(tt)+.022*n1(tt*.42,5),.20-.26*up(tt)+.014*n1(tt*.5,6)+.010*math.sin(tt*1.55-.6),.035-.06*up(tt)+.012*n1(tt*.33,7)),lean=lambda tt:.05-.03*up(tt),grip=lambda tt:(grip(tt),(.34,-.90,.18),(.25,-.10,-.96)),gaze=lambda tt:(-.16*lo(tt)+.02*(1-lo(tt))+.004*n1(tt*1.1,8),-.20*lo(tt)+.02),wind=lambda tt:.55+.25*n1(tt*.8,9),
        face=lambda tt:H.add({U+'eye-left-closure':min(1,.30*lo(tt)+bl(tt)),U+'eye-right-closure':min(1,.36*lo(tt)+.12+bl(tt))},H.lr('eyebrows-#-down',.55-.20*up(tt),.55-.05*up(tt)),H.lr('eye-#-slit',.10+.18*ease(3.0,3.8,tt)),{U+'mouth-compression':.30-.15*up(tt),U+'mouth-corner-puller':.22*ease(3.7,4.6,tt),U+'mouth-depression':.18*(1-ease(3.6,4.5,tt)),U+'mouth-open':.05*ease(2.2,2.8,tt)*(1-ease(3.0,3.5,tt))},H.lr('nose-#-dilatation',.25*ease(2.1,2.6,tt)*(1-ease(2.9,3.5,tt)))))
    captain(t,A);g=grip(t);a=sway(t,grip);fl=1+.040*n1(t*1.3,11)+.012*n1(t*2.6,12);hang=g+np.array([.026,-.066,-.030]);ln=lantern((0,0,0),4.6*fl,1.12);ln.rotation_euler=(float(a[1])*.9,float(-a[0])*.9,.35);R=ln.rotation_euler.to_matrix();ln.location=Vector(hang)-R@Vector((0,0,.134*1.12))
    area((.75,.85,ez+.55),(0,-.04,ez),15,.5,(.46,.68,1.));area((-.9,.6,ez+.3),(0,-.04,ez),3.4,.4,(.42,.64,1.));area((.55,-1.0,ez+.25),(0,-.1,ez),2.4,.5,(.40,.60,.95));area((-.75,-.75,ez+.35),(-.17,-.36,ez),.9,.3,(.45,.62,.9));backdrop(s,t=t)
    z=ease(-.5,5.6,t);d=1.28-.20*z;camera((.10-.06*z+.0022*n1(t*.45,20),-.10-d,ez-.060+.015*z+.0022*n1(t*.4,21)),(-.050+.012*z,-.10,ez-.078+.020*z),62,2.8,d-.035)
SHOTS={'lamp':(lamp,120)}
if __name__=='__main__':
    a=sys.argv;name,out,f0,f1,st,w,spp=a[1],a[2],int(a[3]),int(a[4]),int(a[5]),int(a[6]),int(a[7]);os.makedirs(out,exist_ok=True)
    for f in range(f0,min(f1,SHOTS[name][1]-1)+1,st):
        t0=time.time();s=scene(w,w*16//9,spp);N.PH_=0;s.cycles.seed=f;s.render.use_persistent_data=False;SHOTS[name][0](f/24,s);s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16';s.render.filepath=f'{out}/{name}{f:04d}.png';b=time.time()-t0;bpy.ops.render.render(write_still=True);print('FRAME',f,'build',round(b,1),'render',round(time.time()-t0-b,1),flush=True)
