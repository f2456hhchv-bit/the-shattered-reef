# the bells in the belfry, kept as their own picture that the game shows once they are found
import sys,json;from gland import *;from PIL import Image
S=Land('little');t=[t for t in S.j['list'] if t['t']==25][0];X0,Y0,W,H=t['x']-90,t['y']-150,180,170
for k in(0,1):
    s=view(W*2,H*2,PX*2,((X0+W/2)/PX,-(Y0+H/2)/VY,0),48,True);light(s,3.55,(1.,.86,.62),(.42,.60,1.),.50);sn=bpy.data.objects['s'];sn.rotation_euler=Vector(SUN).to_track_quat('-Z','Y').to_euler();sn.data.angle=.10;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;had=set(bpy.data.materials);s.render.image_settings.color_mode='RGBA';S.crop(X0/PX-4,(X0+W)/PX+4,Y0/VY-5,(Y0+H)/VY+5);b=set(bpy.data.objects);K.belfry([120,58,0,k,0,0,0,0]);paint_up(set(bpy.data.materials)-had);q=link(bpy.data.objects.new('r',None));bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in b and o is not q and o.parent is None]:o.parent=q
    q.location=(t['x']/PX,-t['y']/VY,0);q.scale=(1.2,)*3;q.rotation_euler=(0,0,-math.pi/4);f=mesh('fl',[(-999,-999,0),(999,-999,0),(999,999,0),(-999,999,0)],[[0,1,2,3]],K.flat((.06,.07,.03)),False);shoot(f'/tmp/bell{k}.png')
a,b=[np.asarray(Image.open(f'/tmp/bell{k}.png').convert('RGB')).astype(int) for k in(0,1)];m=np.abs(a-b).sum(2)>26
from scipy.ndimage import binary_opening,binary_dilation;m=binary_dilation(binary_opening(m,iterations=1),iterations=2);o=np.zeros((*m.shape,4),'u1');o[...,:3]=b;o[...,3]=m*255;o[~m]=0;o.tofile('gbell/bell.raw');json.dump(dict(x=X0,y=Y0,w=W*2,h=H*2),open('gbell/bell.json','w'));Image.fromarray(o).save('/tmp/gbell.png');print(m.sum())
