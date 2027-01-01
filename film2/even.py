import cv2,numpy as np,sys
def track(d,n0=40,n1=120,per=4,S=1.):
    g=[(cv2.imread(f'{d}/{i:04d}.png',-1)[...,1]/257.).astype('f4') for i in range(n0,n1)];h,w=g[0].shape;u8=[x.clip(0,255).astype('uint8') for x in g];p=cv2.goodFeaturesToTrack(u8[0][int(h*.15):int(h*.85),int(w*.2):int(w*.9)],160,.01,10)+np.array([[int(w*.2),int(h*.15)]],'f4');T=[p[:,0]]
    for a,b in zip(u8[:-1],u8[1:]):T.append(cv2.calcOpticalFlowPyrLK(a,b,T[-1][:,None],None,winSize=(31,31),maxLevel=2,criteria=(3,80,1e-5))[0][:,0])
    T=np.array(T);v=np.diff(T,axis=0);a=np.diff(v,axis=0);m=np.median(np.hypot(a[...,0],a[...,1]),1);sm=np.median(np.abs(np.diff(np.median(v,1),axis=0)).sum(1));return 'shake by position '+str([round(float(m[i::per].mean()),3) for i in range(per)])+' whole-picture %.3f'%sm
if __name__=='__main__':
    for d in sys.argv[1:]:print(d,track(d))
