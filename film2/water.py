# the game's sea: a patch of swell that repeats in every direction and comes back round on itself in time.   python3 water.py OUT [frames]
import sys;from world2d import *;from PIL import Image
PX=32.5;S_=math.sin(PITCH);T=384;LX,LY=T/PX,T/(PX*S_);NF=12;M=40
r=np.random.default_rng(5);W=[]
for _ in range(340):
    a=r.normal(-.55,.85);l=float(np.exp(r.uniform(np.log(.30),np.log(6.0))));i,j=round(LX/l*math.cos(a)),round(LY/l*math.sin(a))
    if i==0 and j==0:continue
    k=2*math.pi*math.hypot(i/LX,j/LY);n=max(1,round(1.05*math.sqrt(k)*.9));W.append((i,j,n,.0027*(2*math.pi/k)**1.0,r.uniform(0,6.283)))
def swell(t):
    nx,ny=330,540;x=np.linspace(-LX*.62,LX*.62,nx);y=np.linspace(-LY*.62,LY*.62,ny);X,Y=np.meshgrid(x,y,indexing='ij');Z=0*X;DX=0*X;DY=0*X
    for i,j,n,A,p in W:k=math.hypot(i/LX,j/LY);q=2*math.pi*(i*X/LX+j*Y/LY-n*t)+p;Z+=A*np.cos(q);DX-=A*.8*(i/LX)/k*np.sin(q);DY-=A*.8*(j/LY)/k*np.sin(q)
    return np.stack([X+DX,Y+DY,Z],-1),Z
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    for f in map(int,sys.argv[2:] or range(NF)):
        t0=time.time();s=view((T+M)*2,(T+M)*2,PX*2,(0,0,0),20);light(s,2.6);s.view_settings.exposure=.70;wd=s.world.node_tree;bg=wd.nodes['Background'];g=wd.nodes.new('ShaderNodeTexCoord');sp=wd.nodes.new('ShaderNodeSeparateXYZ');wd.links.new(g.outputs['Generated'],sp.inputs[0]);rp=wd.nodes.new('ShaderNodeValToRGB');wd.links.new(sp.outputs[2],rp.inputs[0]);e=rp.color_ramp.elements;e[0].position=.30;e[0].color=(.62,.60,.56,1);e[1].position=.86;e[1].color=(.035,.075,.125,1);wd.links.new(rp.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.9
        P,Z=swell(f/NF);m=NT('water');h=m.attr('h');m.set(Base_Color=m.mix(m.ramp(h,.2,.95),(.0035,.021,.034),(.012,.062,.076)),Roughness=.16,IOR=1.333);o=grid('sea',P,m.m);a=o.data.attributes.new('h','FLOAT','POINT');a.data.foreach_set('value',((Z-Z.min())/(Z.max()-Z.min())).astype('f4').ravel());s.render.filepath='/tmp/w.png';bpy.ops.render.render(write_still=True);im=Image.open('/tmp/w.png').convert('RGB');im.crop((M,M,M+T*2,M+T*2)).save(f'{out}/w{f}.png');print('water',f,round(time.time()-t0,1),flush=True)
