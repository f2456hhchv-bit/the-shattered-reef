# every facing of one pose in one picture, then cut into the game's own strips.  cell(): 144 px a cell, feet at (72,116), 65 px to a pace
import sys;from world2d import *
PPU=65;CELL=144;OXY=(72,116);PAD=196
def stage(cols,rows,spp=40,ppu=PPU,pad=PAD,ground=(.050,.062,.022)):
    """lit by exactly what lights the land: the same sun, the same sky, and light coming back up off the grass"""
    w,h=cols*pad,rows*pad;s=view(w,h,ppu,(0,0,0),spp,True);s.render.resolution_x,s.render.resolution_y=w,h;light(s,3.6);s.view_settings.exposure=.70;s.cycles.max_bounces=4
    m=NT('bounce');m.set(Base_Color=ground,Roughness=1.);f=mesh('bounce',[(-99,-99,0),(99,-99,0),(99,99,0),(-99,99,0)],[[0,1,2,3]],m.m,False);f.visible_camera=False
    s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG';return s
def shade(path,n,cols,pad,oxy,ppu=32.5,spp=14):
    """the same figures again, but only the shadows they throw on the ground"""
    s=bpy.context.scene;rows=-(-n//cols);w,h=cols*pad,rows*pad;s.render.resolution_x,s.render.resolution_y=w,h;s.camera.data.ortho_scale=max(w,h)/ppu;s.cycles.samples=spp;E=[o for o in bpy.data.objects if o.name.split('.')[0]=='in']
    for i,e in enumerate(sorted(E,key=lambda o:o['i'])):px=(i%cols)*pad+oxy[0];py=(i//cols)*pad+oxy[1];e.location=((px-w/2)/ppu,-(py-h/2)/ppu/math.sin(PITCH),0)
    f=bpy.data.objects['bounce'];f.visible_camera=True;f.is_shadow_catcher=True
    for o in bpy.data.objects:
        if o is not f and o.type in('MESH','CURVE','CURVES'):o.visible_camera=False
        if o.type=='LIGHT' and o.data.type!='SUN':o.data.energy=0
    s.cycles.max_bounces=0;shoot(path)
def spot(i,cols,rows,ppu=PPU,pad=PAD,oxy=OXY,cell=CELL):
    """where on the ground cell i's origin is"""
    px=(i%cols)*pad+(pad-cell)/2+oxy[0];py=(i//cols)*pad+(pad-cell)/2+oxy[1];return ((px-cols*pad/2)/ppu,-(py-rows*pad/2)/ppu/math.sin(PITCH))
def spin(root,lift,n,cols,rows,sc,**k):
    """n copies of a figure, each turned a step further. facing 0 looks at us, and they go anticlockwise seen from above, as the game counts"""
    col=bpy.data.collections.new('fig');L=[root]+[o for o in root.children_recursive]
    for o in L:
        for c in list(o.users_collection):c.objects.unlink(o)
        col.objects.link(o)
    root.location=(0,0,lift*sc);root.scale=(sc,)*3
    for i in range(n):
        e=bpy.data.objects.new('in',None);e['i']=i;e.instance_type='COLLECTION';e.instance_collection=col;x,y=spot(i,cols,rows,**k);e.location=(x,y,0);e.rotation_euler=(0,0,i/n*2*math.pi);bpy.context.scene.collection.objects.link(e)
    return col
def shoot(path):
    s=bpy.context.scene;s.render.filepath=path;bpy.ops.render.render(write_still=True)
def cut(path,n,cols,pad=PAD,cell=CELL):
    from PIL import Image;a=np.asarray(Image.open(path).convert('RGBA'));o=(pad-cell)//2;return [a[(i//cols)*pad+o:(i//cols)*pad+o+cell,(i%cols)*pad+o:(i%cols)*pad+o+cell] for i in range(n)]
