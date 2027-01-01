# every facing of one pose in one picture, then cut into the game's own strips.  cell(): 144 px a cell, feet at (72,116), 65 px to a pace
import sys;from world2d import *
PPU=65;CELL=144;OXY=(72,116);PAD=196
def stage(cols,rows,spp=40,ppu=PPU,pad=PAD,gain=.55):
    w,h=cols*pad,rows*pad;s=view(w,h,ppu,(0,0,0),spp,True);s.render.resolution_x,s.render.resolution_y=w,h
    # key from the same side as the land's sun, a strong sky to lift the shadows, and a rim behind to cut people out of the grass
    light(s,4.3,(1.,.86,.68),(.40,.50,.66),.85)
    for e,c,d in((1.5,(.62,.80,1.),(-.35,-.85,-.38)),(.7,(1.,.80,.60),(-.1,.9,-.45))):l=bpy.data.lights.new('r','SUN');l.energy=e;l.color=c;l.angle=.3;link(bpy.data.objects.new('r',l)).rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
    s.view_settings.exposure=gain;s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG';return s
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
        e=bpy.data.objects.new('in',None);e.instance_type='COLLECTION';e.instance_collection=col;x,y=spot(i,cols,rows,**k);e.location=(x,y,0);e.rotation_euler=(0,0,i/n*2*math.pi);bpy.context.scene.collection.objects.link(e)
    return col
def shoot(path):
    s=bpy.context.scene;s.render.filepath=path;bpy.ops.render.render(write_still=True)
def cut(path,n,cols,pad=PAD,cell=CELL):
    from PIL import Image;a=np.asarray(Image.open(path).convert('RGBA'));o=(pad-cell)//2;return [a[(i//cols)*pad+o:(i//cols)*pad+o+cell,(i%cols)*pad+o:(i%cols)*pad+o+cell] for i in range(n)]
