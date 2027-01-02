# python3 lightmap.py ISLAND OUTDIR : how light it is at every place on an island, one dot for each 8 pixels of map, and where the grass is
import sys;from land import *;from PIL import Image
nm,out=sys.argv[1:3];S=Land(nm);N=6144;q=8;n=N//q;s=view(n,n,PX/q,((N/2)/PX,-(N/2)/VY,0),64,False);light(s,3.6);s.view_settings.view_transform='Raw';s.view_settings.look='None';s.view_settings.exposure=0;s.cycles.max_bounces=3
S.crop(-2,N/PX+2,-10,N/VY+12);res=.14;x=np.arange(-1,N/PX+1,res);y=np.arange(-N/VY-4.2,1.2,res);X,Y=np.meshgrid(x,y,indexing='ij');S._n1=lambda a,b:0*a;Z=S.height(X,Y,False);g=NT('grey');g.set(Base_Color=(.18,.18,.18),Roughness=1.,Specular_IOR_Level=0.);grid('ground',np.stack([X,Y,Z],-1),g.m);t=time.time()
b0=set(bpy.data.objects);put(S,0,0,N,N,None);decks(S,0,0,N,N)
for o in set(bpy.data.objects)-b0:
    if o.type in('MESH','CURVE'):o.visible_camera=False
print('built',len(bpy.data.objects),round(time.time()-t),flush=True);s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='16';s.render.filepath='/tmp/lm.exr';bpy.ops.render.render(write_still=True);im=bpy.data.images.load('/tmp/lm.exr');a=np.array(im.pixels[:],'f4').reshape(n,n,4)[::-1,:,:3];np.save('/tmp/lm.npy',a)
v=(np.arange(n)+.5)*q/VY;u=(np.arange(n)+.5)*q/PX;U,VV=np.meshgrid(u,v);f=S.at(S.S,U,VV);ok=(f>1);op=np.median(a[ok],0);print('open ground',op);r=a/op;G=np.clip((S.at(S.Pg,U,VV)-.02)/.22,0,1)*(1-np.clip(S.at(S.sand,U,VV)*2,0,1))*(1-np.clip(S.at(S.soft[3],U,VV)*3-1,0,1))*(1-np.clip(S.at(S.soft[2],U,VV)*2-.4,0,1))*np.clip(f*3,0,1)
L=np.clip(np.clip(r,0,4)**(1/2.2)/2,0,1);Image.fromarray((L*255).astype('u1')).save(f'{out}/light_{nm}.png');Image.fromarray((G*255).astype('u1')).save(f'{out}/grass_{nm}.png');print('done',round(time.time()-t))
