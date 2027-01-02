import numpy as np,math,subprocess
from PIL import Image
bg=Image.open('/tmp/walkbg.png').convert('RGBA');sea=Image.new('RGBA',bg.size,(24,160,196,255));sea.alpha_composite(bg);bg=sea;X0,Y0=3150,4300;SP=math.sin(.66)
L=lambda n,h:Image.fromarray(np.fromfile(f'/tmp/gstrips/{n}.raw','u1').reshape(h,-1,4))
H=[L(f'hero_{d}',170) for d in range(32)];S=[L(f'hs_{d}',90) for d in range(32)];A=[L(f'act_1_{d}',240) for d in range(16)];AS=[L(f'as_1_{d}',90) for d in range(16)]
def put(im,x,y,h,c,act=False):
    d=round(h/(2*math.pi/32))%32;X,Y=(x-X0)*2,(y-Y0)*2
    if act:
        q=round(h/(2*math.pi/16))%16;s=AS[q].crop((c*144,0,c*144+144,90)).resize((288,180),2);im.alpha_composite(s,(int(X-102),int(Y-124)));im.alpha_composite(A[q].crop((c*240,0,c*240+240,240)),(int(X-120),int(Y-164)));return
    s=S[d].crop((c*144,0,c*144+144,90)).resize((288,180),2);im.alpha_composite(s,(int(X-102),int(Y-124)));im.alpha_composite(H[d].crop((c*144,0,c*144+144,170)),(int(X-72),int(Y-142)))
W=[(3195,4905),(3290,4800),(3380,4745),(3470,4690),(3490,4590),(3420,4520),(3320,4560),(3230,4640),(3260,4760),(3340,4830)];P=[]
for a,b in zip(W[:-1],W[1:]):n=max(2,int(math.hypot(b[0]-a[0],(b[1]-a[1])/SP)));P+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n)]
P=np.array(P);k=np.ones(41)/41;P=np.stack([np.convolve(np.pad(P[:,i],20,mode='edge'),k,'valid') for i in(0,1)],1);ff=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 780x1688 -r 30 -i - -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart /tmp/newlook_walk.mp4'.split(),stdin=subprocess.PIPE)
i=0.;ph=0.;h=None;fr=0;n=len(P)
def emit(im):ff.stdin.write(im.convert('RGB').tobytes())
while i<n-2:
    run=i<n*.62;v=(142 if run else 58)/30;a=P[int(i)];b=P[min(n-1,int(i)+6)];w=math.atan2(b[0]-a[0],(b[1]-a[1])/SP);h=w if h is None else h+((w-h+3*math.pi)%(2*math.pi)-math.pi)*.3;im=bg.copy();c=int(ph*16)%16;put(im,a[0],a[1],h%(2*math.pi),c if run else 20+c);emit(im)
    if fr==40:im.save('/tmp/w40.png')
    i+=v;ph=(ph+v/(84.3 if run else 58.4))%1;fr+=1
a=P[-2];u=0.
for q in range(3):
    for f in range(24):t=f/24;im=bg.copy();put(im,a[0],a[1],1.2,min(9,int(t*10)),True);emit(im);fr+=1
for f in range(20):im=bg.copy();put(im,a[0],a[1],1.2,16+(f//8)%4);emit(im)
ff.stdin.close();ff.wait();print('frames',fr)
