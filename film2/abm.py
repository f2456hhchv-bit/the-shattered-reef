import numpy as np,glob,os,cv2
from scipy import ndimage as nd
for d in sorted(glob.glob('ab/*')):
    fr=sorted({os.path.basename(x)[:3] for x in glob.glob(d+'/*.png')});a=[]
    for f in fr:a.append(np.mean([(cv2.imread(x,-1).astype('f4')/65535)**2.2 for x in sorted(glob.glob(f'{d}/{f}_*.png'))],0)**(1/2.2))
    b=[]
    for p,q in zip(a[:-1],a[1:]):
        P,Q=[(x.mean(-1)*255) for x in(p,q)];fl=cv2.DISOpticalFlow_create(2).calc(P.clip(0,255).astype('uint8'),Q.clip(0,255).astype('uint8'),None);h,w=P.shape;yy,xx=np.mgrid[0:h,0:w].astype('f4');W=cv2.remap(Q,xx+fl[...,0],yy+fl[...,1],cv2.INTER_CUBIC);W*=P.mean()/W.mean();b.append(abs((W-P)[4:-4,4:-4]).mean())
    print(f'{os.path.basename(d):9} leftover flicker after following the motion: {np.mean(b):.2f}   sharpness {np.mean([cv2.Laplacian(x.mean(-1)*255,cv2.CV_32F).std() for x in a]):.1f}')
