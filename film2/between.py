# between.py folder out first last steps : steadies each picture along exact paths, then makes `steps` true in-betweens from every pair
import sys,os,numpy as np,cv2,numba as nb
d,out,k0,k1,S=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]);os.makedirs(out,exist_ok=True)
rd=lambda k:(cv2.imread(f'{d}/{k:04d}.png',-1)[...,:3].astype('f4')/65535)**2.2;D=lambda x:np.clip(x,0,1)**(1/2.2)
I={k:rd(k) for k in range(k0,k1+1)};Pn={k:np.load(f'{d}/{k:04d}_p.npy').astype('f4') for k in I};h,w=I[k0].shape[:2];yy,xx=np.mgrid[0:h,0:w].astype('f4')
smp=lambda im,f,m=cv2.INTER_CUBIC:cv2.remap(im,xx+f[...,0].astype('f4'),yy+f[...,1].astype('f4'),m,borderMode=cv2.BORDER_REPLICATE)
G=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
K3=np.ones((3,3),'u1')
def clear(own,there):
    # a far thing seen just past the edge of a near one borrows nothing from it
    near=cv2.erode(there.astype('f4'),K3);return (~(near<.78*own)).astype('f4')
def inside(f):X,Y=xx+f[...,0],yy+f[...,1];return ((X>=0)&(X<=w-1)&(Y>=0)&(Y<=h-1)).astype('f4')
def chain(k,dr,n):
    # the path n pictures ahead (dr=1) or behind (dr=-1), and whether the point is still in view there
    f=np.zeros((h,w,2),'f4');ok=np.ones((h,w),'f4');o=0 if dr>0 else 3;r=[]
    for i in range(n):
        j=k+dr*i
        if not(k0<=j+dr<=k1):break
        p=Pn[j];st=smp(p[...,o:o+3],f,cv2.INTER_NEAREST);f=f+st[...,:2];z=smp(Pn[j+dr][...,6],f,cv2.INTER_NEAREST);ok=ok*(np.abs(z-st[...,2])<.012+.01*st[...,2].clip(0,3000))*clear(st[...,2],z)*inside(f);r.append((f.copy(),G(ok,1.)))
    return r
St={}
for k in I:
    a=I[k];acc=a.copy();W=np.ones((h,w,1),'f4');ref=G(D(a),2.)
    for dr in(1,-1):
        for n,(f,ok) in enumerate(chain(k,dr,4)):
            q=np.clip(smp(I[k+dr*(n+1)],f),0,None);g=(G(ref,8).mean(-1,keepdims=True)+.004)/(G(D(q),8).mean(-1,keepdims=True)+.004);q=q*np.clip(g,.85,1.18)**2.2;df=np.abs(G(D(q),2.)-ref).max(-1);wt=(ok*np.exp(-(df/.030)**2)*(1-.13*n))[...,None].astype('f4');acc+=q*wt;W+=wt
    St[k]=acc/W
@nb.njit(cache=True)
def splat(c,z,h,w):
    # c: where each point has got to (2), and its offset to the other picture (2)
    o=np.zeros((h,w,4),np.float32);Z=np.full((h,w),1e9,np.float32)
    for y in range(h):
        for x in range(w):
            X=x+c[y,x,0];Y=y+c[y,x,1];a=int(np.floor(X));b=int(np.floor(Y))
            for v in(b,b+1):
                for u in(a,a+1):
                    if 0<=u<w and 0<=v<h and z[y,x]<Z[v,u]:
                        Z[v,u]=z[y,x]
                        for i in range(4):o[v,u,i]=c[y,x,i]
    return o,Z
# a smooth curve through four moments, so speed never changes suddenly at a drawn picture
def curve(m1,p1,p2,s):return .5*((p1-m1)*s+(2*m1+4*p1-p2)*s*s+(-m1-3*p1+p2)*s**3)
n=0;last=os.environ.get('ENDS')=='1';SH=[float(x) for x in os.environ.get('SHARP','0,0,0,0').split(',')]
for k in range(k0,k1):
    A,B=St[k],St[k+1];pa,pb=Pn[k],Pn[k+1];Fa,Ma,Fb,Mb=pa[...,:2],pa[...,3:5],pb[...,3:5],pb[...,:2]
    nearA=(np.hypot(*(Ma+Fa).transpose(2,0,1))<np.hypot(*Fa.transpose(2,0,1))*1.2+1)[...,None];p2=Fa+smp(Mb.copy(),Fa,cv2.INTER_NEAREST);q2=Fb+smp(Ma.copy(),Fb,cv2.INTER_NEAREST)
    za=smp(pb[...,6],Fa,cv2.INTER_NEAREST);zb=smp(pa[...,6],Fb,cv2.INTER_NEAREST);p2=np.where((np.abs(za-pa[...,2])<.02+.01*pa[...,2].clip(0,3000))[...,None],p2,2*Fa);q2=np.where((np.abs(zb-pb[...,5])<.02+.01*pb[...,5].clip(0,3000))[...,None],q2,2*Fb)
    m1=np.where((k==k0)&(not last),-Fa,Ma);p2=np.where((k+1==k1)&(not last),2*Fa,p2);m2=np.where((k+1==k1)&(not last),-Fb,Mb);q2=np.where((k==k0)&(not last),2*Fb,q2)
    # never let a curve wander far from the straight line
    lim=lambda c,l,f:l+np.clip(c-l,-1,1)*0+(c-l)*np.minimum(1,(.35*np.hypot(f[...,0],f[...,1])+.6)/np.maximum(np.hypot((c-l)[...,0],(c-l)[...,1]),1e-6))[...,None]
    for i in range(S):
        s=(i+.5)/S;da=lim(curve(m1,Fa,p2,s),Fa*s,Fa);db=lim(curve(m2,Fb,q2,1-s),Fb*(1-s),Fb)
        oa,Za=splat(np.concatenate([da,Fa],-1).astype('f4'),pa[...,6].astype('f4'),h,w);ob,Zb=splat(np.concatenate([db,Fb],-1).astype('f4'),pb[...,6].astype('f4'),h,w);ha,hb=Za<1e8,Zb<1e8
        # for the pixel we want: how far back to A, how far on to B
        ua=np.concatenate([-oa[...,:2],oa[...,2:]-oa[...,:2]],-1);ub=np.concatenate([ob[...,2:]-ob[...,:2],-ob[...,:2]],-1);u=np.where((ha&(Za<=Zb+.004))[...,None],ua,ub);u=np.where((~ha&~hb)[...,None],0,u).astype('f4');u=np.stack([cv2.medianBlur(u[...,c].copy(),3) for c in range(4)],-1);Zm=np.minimum(Za,Zb)
        a_=np.clip(smp(A,u[...,:2]),0,None);b_=np.clip(smp(B,u[...,2:]),0,None);tol=.03+.02*np.minimum(Zm,50)+.05*np.maximum(0,Zm-50);ya,yb=smp(pa[...,6],u[...,:2],cv2.INTER_NEAREST),smp(pb[...,6],u[...,2:],cv2.INTER_NEAREST);va=G((np.abs(ya-Zm)<tol).astype('f4')*clear(Zm,ya)*inside(u[...,:2]),.9)+.004;vb=G((np.abs(yb-Zm)<tol).astype('f4')*clear(Zm,yb)*inside(u[...,2:]),.9)+.004
        # four drawn pictures share every in-between, on a curve that never jumps
        w4=((1-s)**3/6,(3*s**3-6*s**2+4)/6,(-3*s**3+3*s**2+3*s+1)/6,s**3/6);wa,wb=(va*w4[1])[...,None],(vb*w4[2])[...,None];num=a_*wa+b_*wb;den=wa+wb;ref=G(D(num/den),2.)
        for j,base,off,o_,own,wt in((k-1,pa,u[...,:2],3,va,w4[0]),(k+2,pb,u[...,2:],0,vb,w4[3])):
            if j not in St:continue
            st=smp(base[...,o_:o_+3],off,cv2.INTER_NEAREST);f=off+np.stack([cv2.medianBlur(st[...,c].astype('f4').copy(),3) for c in(0,1)],-1);zz=smp(Pn[j][...,6],f,cv2.INTER_NEAREST);ok=G((np.abs(zz-st[...,2])<.02+.01*st[...,2].clip(0,3000)).astype('f4')*clear(st[...,2],zz)*inside(f),1.2);q=np.clip(smp(St[j],f),0,None);df=np.abs(G(D(q),2.)-ref).max(-1);ww=(ok*np.minimum(own,1)*np.exp(-(df/.05)**2)*wt)[...,None];num=num+q*ww;den=den+ww
        x=num/den;x=x+SH[i%4]*(x-G(x,.8));cv2.imwrite(f'{out}/{n:04d}.png',(D(x)*65535).astype('uint16'));n+=1
print(n,'pictures')
