# the ships you sail and fight, all 32 headings, sitting in the water.   python3 shipspr.py look | OUT [ship navy]
import sys;from sprites import *;import bmesh;import kit3d as K;from kit3d import Lot,timber,clothy,light_,PALE,OAKW
from PIL import Image
SPEC=dict(ship=(300,250,125,170,1.0,1.0),navy=(390,330,165,228,1.28,1.14))   # cell w,h, origin, scale, stretch
L_=2.5;hw=lambda a:1.02*max(0,1-max(0,-a)**2.3)**.75*(1-.22*max(0,a)**2);kl=lambda a:-1.05+.55*max(0,-a)**3.2+.18*max(0,a)**4;sh=lambda a:.55+.42*max(0,-a)**2+.40*max(0,a)**2.2
def side(a,q,s,o=0):w=hw(a)*math.sin(min(1.,q)*1.38)**.62+o;return np.array([s*w,a*L_,kl(a)+(sh(a)-kl(a))*q**1.15])
def model(k):
    nv=k=='navy';K.ship([0,0,7 if nv else 2,1,0,0,0,0 if nv else 1])
    if nv:
        W=clothy((.46,.45,.41),(.74,.72,.65));Bl=clothy((.018,.035,.085),(.045,.085,.19));cr=Lot(2);ir=Lot(3);wd=Lot(4);rp=Lot(5);br=Lot(6)
        for s in(-1,1):
            cr.grid(np.array([[side(a,q,s,o) for q,o in((.70,.028),(.86,.030),(.86,-.01),(.70,-.01))] for a in np.linspace(-.97,1,40)]),True)
            for a in(-.50,-.22,.06,.34,.62):
                c=side(a,.78,s,.03);ir.box(c,(.02,.105,.085));br.box(c+[0,0,.115],(.035,.13,.018));ir.pole(c-[s*.05,0,0],c+[s*.24,0,.01],.050,.040,12);ir.pole(c+[s*.20,0,.01],c+[s*.25,0,.01],.052,.052,12)
        my=1.15;wd.pole((0,my,.1),(0,my,4.3),.08,.045,12,4);wd.pole((-1.15,my-.05,3.5),(1.15,my-.05,3.5),.038,.038,8);wd.pole((-1.0,my-.05,1.9),(1.0,my-.05,1.9),.034,.034,8)
        grid('sail2',np.array([[(1.06*(1-2*q)*(1-.08*w),my-.09-.34*math.sin(w*3.14)**.9*math.sin(max(.001,q)*3.14)**.5,3.45-1.52*w) for q in np.linspace(0,1,24)] for w in np.linspace(0,1,18)]),W,False,1,.0)
        A,B_,C=np.array((0,-L_*1.34,1.30)),np.array((0,-.42,4.4)),np.array((.28,-.72,1.25));grid('jib',np.array([[A*(1-u)+(B_*(1-v)+C*v)*u+np.array([.22*math.sin(u*3.14)*math.sin(v*3.14*.9+.1),0,0]) for v in np.linspace(0,1,14)] for u in np.linspace(0.02,1,16)]),W,False,1,.0)
        for n,y0,z0,l in(('pen1',-.35,5.24,1.25),('pen2',my,4.36,.8)):grid(n,np.array([[(.03+.12*math.sin(a*7)*a,y0+a*l,z0-.24*q*(1-.75*a)+.06*math.sin(a*6)) for q in(0,.5,1)] for a in np.linspace(0,1,14)]),Bl,False,1,.006)
        for s in(-1,1):
            for y in(.75,1.1,1.5):rp.pole((s*hw(y/L_),y,sh(y/L_)),(0,my,3.6),.011,k=5)
        for s in(-1,1):br.pole((s*.55,L_*.97,.95),(s*.55,L_*.97,1.32),.03,.03,8);box('sl',(s*.55,L_*.97,1.38),(.07,.07,.10),light_((1,.42,.10),6.),0,.01)
        for z in(.15,.45):[box('sw',(x,L_*1.035,z),(.11,.012,.10),light_(),0,0) for x in(-.45,-.15,.15,.45)]
        cr.done('band',timber((.34,.30,.21),(.60,.54,.40),.15),.004);ir.done('gun',K.iron((.05,.055,.06),.45),.004);wd.done('mast2',timber(*OAKW,.1),0);rp.done('rope2',clothy((.10,.075,.045),(.24,.18,.11)),0);br.done('brass',timber((.05,.03,.015),(.15,.09,.045)),.004)
        bpy.data.objects.remove(bpy.data.objects['flag'],do_unlink=True)
    bpy.context.view_layer.update();wl=-.18;lo=None
    for o in list(bpy.data.objects):      # nothing shows below the waterline
        if o.type!='MESH' or o.name=='bounce':continue
        b=bmesh.new();b.from_mesh(o.data);i=o.matrix_world.inverted();bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=i@Vector((0,0,wl)),plane_no=(i.to_3x3()@Vector((0,0,1))).normalized(),clear_inner=True);b.to_mesh(o.data);b.free()
    # a lace of foam where the planks meet the sea, thickest at the bow and trailing off behind
    m=NT('lace');a=m.attr('v');P=m.obj();n=m.noise(6,10,.72,P);al=m.math('MULTIPLY',m.ramp(m.math('ADD',n,a),.60,.84),.9);m.set(Base_Color=(.80,.85,.84),Roughness=.9,Alpha=al)
    def wlq(x):
        f=lambda q:kl(x)+(sh(x)-kl(x))*q**1.15;return float(np.interp(wl,[f(q) for q in np.linspace(0,1,60)],np.linspace(0,1,60)))
    for s in(-1,1):
        A_=np.linspace(-.985,1.55,70);T=np.linspace(0,1,9);X=[];V=[]
        for x in A_:
            xx=min(x,1.);w=abs(side(xx,wlq(xx),1)[0])*(1 if x<=1 else max(0.,1-(x-1)*1.3));wd_=.13+.22*max(0,x+.9)*.6
            for t in T:X.append((s*(w-.03+t*wd_),x*L_,wl+.012));V.append((.52-.50*t)*(1-.55*max(0,(x+.4)/2)))
        o=grid('lace',np.array(X).reshape(len(A_),len(T),3),m.m,False);q=o.data.attributes.new('v','FLOAT','POINT');q.data.foreach_set('value',np.array(V,'f4'));o.visible_shadow=False
    return wl
def sheet(k,idx,cols,rows,spp,path):
    w,h,ox,oy,sc,st=SPEC[k];W,H=cols*w*2,rows*h*2;s=stage(1,1,spp);s.render.resolution_x,s.render.resolution_y=W,H;s.camera.data.ortho_scale=max(W,H)/65
    f=bpy.data.objects['bounce'];f.active_material.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.014,.045,.055,1);wl=model(k);root=link(bpy.data.objects.new('root',None));bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.parent is None and o is not root and o is not f and o.type in('MESH','CURVE','EMPTY') or (o.type=='LIGHT' and o.data.type!='SUN' and o.parent is None):o.parent=root
    col=bpy.data.collections.new('fig')
    for o in [root]+list(root.children_recursive):
        for c in list(o.users_collection):c.objects.unlink(o)
        col.objects.link(o)
    root.scale=(sc,sc*st,sc);root.location=(0,0,-wl*sc)
    for j,i in enumerate(idx):
        px=(j%cols)*w*2+ox*2;py=(j//cols)*h*2+oy*2;e=bpy.data.objects.new('in',None);e.instance_type='COLLECTION';e.instance_collection=col;e.location=((px-W/2)/65,-(py-H/2)/65/math.sin(PITCH),0);e.rotation_euler=(0,0,i/32*2*math.pi);s.collection.objects.link(e)
    f.visible_camera=True;f.is_shadow_catcher=True;shoot(path)
if __name__=='__main__':
    t0=time.time()
    if sys.argv[1]=='look':
        for k in sys.argv[2:] or SPEC:sheet(k,[2,7,13,20],4,1,16,f'/tmp/look_{k}.png');print(k,round(time.time()-t0),flush=True)
    else:
        os.makedirs(sys.argv[1],exist_ok=True)
        for k in sys.argv[2:] or SPEC:
            for q in range(4):sheet(k,range(q*8,q*8+8),4,2,36,f'{sys.argv[1]}/{k}_{q}.png');print(k,q,round(time.time()-t0),flush=True)
