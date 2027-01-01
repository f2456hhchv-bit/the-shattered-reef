# between.py folder out first last steps : steadies each picture along exact paths, then makes `steps` true in-betweens from every pair
import sys,os,numpy as np,cv2,numba as nb
d,out,k0,k1,S=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]);os.makedirs(out,exist_ok=True)
rd=lambda k:(cv2.imread(f'{d}/{k:04d}.png',-1)[...,:3].astype('f4')/65535)**2.2;D=lambda x:np.clip(x,0,1)**(1/2.2)
I={k:rd(k) for k in range(k0,k1+1)};Pn={k:np.load(f'{d}/{k:04d}_p.npy') for k in I};h,w=I[k0].shape[:2];yy,xx=np.mgrid[0:h,0:w].astype('f4')
smp=lambda im,f,m=cv2.INTER_CUBIC:cv2.remap(im,xx+f[...,0].astype('f4'),yy+f[...,1].astype('f4'),m,borderMode=cv2.BORDER_REPLICATE)
G=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
def chain(k,dr,n):
    # the path n pictures ahead (dr=1) or behind (dr=-1), and whether the point is still in view there
    f=np.zeros((h,w,2),'f4');ok=np.ones((h,w),'f4');o=0 if dr>0 else 3;r=[]
    for i in range(n):
        j=k+dr*i
        if not(k0<=j+dr<=k1):break
        p=Pn[j];st=smp(p[...,o:o+3],f,cv2.INTER_NEAREST);f=f+st[...,:2];z=smp(Pn[j+dr][...,6],f,cv2.INTER_NEAREST);ok=ok*(np.abs(z-st[...,2])<.012+.01*st[...,2].clip(0,50));r.append((f.copy(),G(ok,1.)))
    return r
St={}
for k in I:
    a=I[k];acc=a.copy();W=np.ones((h,w,1),'f4');ref=G(D(a),2.)
    for dr in(1,-1):
        for n,(f,ok) in enumerate(chain(k,dr,4)):
            q=np.clip(smp(I[k+dr*(n+1)],f),0,None);g=(G(ref,8).mean(-1,keepdims=True)+.004)/(G(D(q),8).mean(-1,keepdims=True)+.004);q=q*np.clip(g,.85,1.18)**2.2;df=np.abs(G(D(q),2.)-ref).max(-1);wt=(ok*np.exp(-(df/.030)**2)*(1-.13*n))[...,None].astype('f4');acc+=q*wt;W+=wt
    St[k]=acc/W
@nb.njit(cache=True)
def splat(f,z,s,h,w):
    o=np.zeros((h,w,2),np.float32);Z=np.full((h,w),1e9,np.float32)
    for y in range(h):
        for x in range(w):
            X=x+f[y,x,0]*s;Y=y+f[y,x,1]*s;a=int(np.floor(X));b=int(np.floor(Y))
            for v in(b,b+1):
                for u in(a,a+1):
                    if 0<=u<w and 0<=v<h and z[y,x]<Z[v,u]:Z[v,u]=z[y,x];o[v,u,0]=f[y,x,0];o[v,u,1]=f[y,x,1]
    return o,Z
n=0
for k in range(k0,k1):
    A,B=St[k],St[k+1];fa,fb=Pn[k][...,:2],Pn[k+1][...,3:5]
    for i in range(S):
        s=(i+.5)/S;Fa,Za=splat(fa.astype('f4'),Pn[k][...,6].astype('f4'),s,h,w);Fb,Zb=splat(fb.astype('f4'),Pn[k+1][...,6].astype('f4'),1-s,h,w);ha,hb=(Za<1e8),(Zb<1e8)
        # one agreed path per pixel: whichever side saw the nearer thing
        ab=np.where((ha&(Za<=Zb+.004))[...,None],Fa,-Fb);ab=np.where((~ha&~hb)[...,None],0,ab).astype('f4');ab=np.stack([cv2.medianBlur(ab[...,c],3) for c in(0,1)],-1)
        a_=np.clip(smp(A,-ab*s),0,None);b_=np.clip(smp(B,ab*(1-s)),0,None);va=G((np.abs(smp(Pn[k][...,6],-ab*s,cv2.INTER_NEAREST)-np.minimum(Za,Zb))<.03+.02*np.minimum(Za,50)).astype('f4'),1.2)+.02;vb=G((np.abs(smp(Pn[k+1][...,6],ab*(1-s),cv2.INTER_NEAREST)-np.minimum(Za,Zb))<.03+.02*np.minimum(Zb,50)).astype('f4'),1.2)+.02
        wa,wb=(va*(1-s))[...,None],(vb*s)[...,None];cv2.imwrite(f'{out}/{n:04d}.png',(D((a_*wa+b_*wb)/(wa+wb))*65535).astype('uint16'));n+=1
print(n,'pictures')
