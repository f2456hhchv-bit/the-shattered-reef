# lens finish: glow round bright things, a colder shadow and warmer light, grain, soft corners.  finish.py in out [glow] [exposure]
import sys,numpy as np
import cv2;from PIL import Image
from scipy import ndimage as nd
a=cv2.imread(sys.argv[1],-1)[...,2::-1];a=a.astype('f4')/(65535 if a.dtype==np.uint16 else 255);g=float(sys.argv[3]) if len(sys.argv)>3 else .5;ev=float(sys.argv[4]) if len(sys.argv)>4 else 0;h,w,_=a.shape
x=a**2.2*2**ev;hi=np.clip(x-.30,0,None);bl=sum(nd.gaussian_filter(hi,(h*s,h*s,0))*k for s,k in((.004,.5),(.016,.45),(.06,.55),(.16,.45)));bl*=np.array([1.08,1,.94]);x=x+bl*g
if g<=.2:   # the bright look: a touch of glow and nothing else
    y=np.clip(x,0,None)**(1/2.2);l=(y@[.3,.55,.15])[...,None];y=l+(y-l)*1.06;yy,xx=np.mgrid[0:h,0:w];y*=(1-.14*np.clip(((xx/w-.5)**2+(yy/h-.5)**2)*1.9,0,1))[...,None];b=nd.gaussian_filter(y,(1.1,1.1,0));y=y+(y-b)*.18
    Image.fromarray((np.clip(y,0,1)*255).round().astype('uint8')).save(sys.argv[2]);sys.exit()
x=x/(1+x*.16)*1.10;y=np.clip(x,0,None)**(1/2.2);l=(y@[.3,.55,.15])[...,None];y=l+(y-l)*1.10;sh=np.clip(1-l*2.6,0,1);y=y+sh*np.array([-.004,.006,.016]);y=y+np.clip(l-.45,0,1)*np.array([.030,.008,-.022])
yy,xx=np.mgrid[0:h,0:w];v=1-.42*np.clip(((xx/w-.5)**2*1.1+(yy/h-.5)**2*1.3)*1.9,0,1);y*=v[...,None];n=nd.gaussian_filter(np.random.default_rng(1).normal(0,1,(h,w)),.6);y+=n[...,None]*.0022;b=nd.gaussian_filter(y,(1.1,1.1,0));y=y+(y-b)*.22
Image.fromarray((np.clip(y,0,1)*255).astype('uint8')).save(sys.argv[2])
