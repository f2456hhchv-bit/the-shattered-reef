import sys;from gloss import *
F=dict(boy=boy,axolotl=axolotl,octopus=octopus);N=sys.argv[2].split(',');n=len(N)
s=view(420*n,620,300,(0,0,0),40,True);s.view_settings.view_transform='Standard';s.view_settings.look='None';light(s,2.9,(1.,.88,.70),(.46,.62,.95),.50);bpy.data.objects['s'].rotation_euler=(Vector((.55,.42,-.95))).to_track_quat('-Z','Y').to_euler();bpy.data.lights['s'].angle=.10
m=NT('bounce');m.set(Base_Color=(.60,.40,.22),Roughness=1.);f=mesh('bounce',[(-99,-99,0),(99,-99,0),(99,99,0),(-99,99,0)],[[0,1,2,3]],m.m,False);f.visible_camera=False
s.render.image_settings.color_mode='RGBA'
for i,k in enumerate(N):stand(F[k],(i-(n-1)/2)*1.4,-1.05,.0 if len(sys.argv)<4 else float(sys.argv[3]))
shoot(sys.argv[1])
from PIL import Image;a=Image.open(sys.argv[1]).convert('RGBA');b=Image.new('RGBA',a.size,(225,190,140,255));b.alpha_composite(a);b.convert('RGB').save(sys.argv[1])
