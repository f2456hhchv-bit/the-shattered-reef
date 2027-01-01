# steady.py in out : blends the in-between moments (motion blur), then averages the noise out of each point by following it through the frames either side
import sys,glob,os,re,numpy as np,cv2
src,out=sys.argv[1:3];os.makedirs(out,exist_ok=True);g={}
for p in sorted(glob.glob(src+'/*.png')):g.setdefault(re.match(r'(\d+)',os.path.basename(p))[1],[]).append(p)
K=sorted(g);L=[np.mean([(cv2.imread(x,-1).astype('f4')/65535)**2.2 for x in g[k]],0) for k in K];D=lambda x:np.clip(x,0,1)**(1/2.2);G8=[(cv2.GaussianBlur(D(x),(0,0),.8).mean(-1)*400).clip(0,255).astype('uint8') for x in L];h,w=G8[0].shape;yy,xx=np.mgrid[0:h,0:w].astype('f4');F=cv2.DISOpticalFlow_create(2);F.setFinestScale(0)
for i,k in enumerate(K):
    acc=L[i].copy();W=np.ones((h,w,1),'f4');ref=cv2.GaussianBlur(D(L[i]),(0,0),1.5)
    for d in(-3,-2,-1,1,2,3):
        j=i+d
        if not 0<=j<len(K):continue
        f=F.calc(G8[i],G8[j],None);b=F.calc(G8[j],G8[i],None);mx,my=xx+f[...,0],yy+f[...,1];q=cv2.remap(L[j],mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);bb=cv2.remap(b,mx,my,cv2.INTER_LINEAR);err=np.hypot(*(f+bb).transpose(2,0,1));r=cv2.GaussianBlur(ref,(0,0),6).mean(-1,keepdims=True)/np.maximum(cv2.GaussianBlur(D(q),(0,0),8).mean(-1,keepdims=True),.01);q=q*np.clip(r,.8,1.25)**2.2
        dif=np.abs(cv2.GaussianBlur(D(q),(0,0),1.5)-ref).max(-1);wt=(np.exp(-(err/.9)**2)*np.exp(-(dif/.035)**2)*(1-.12*abs(d)))[...,None].astype('f4');acc+=np.clip(q,0,None)*wt;W+=wt
    cv2.imwrite(f'{out}/{k}.png',(D(acc/W)*65535).astype('uint16'))
