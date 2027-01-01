# the skeleton: joints found on the shaped body, posed in numpy, skinned with the CC0 weights
import json,re,numpy as np,human as H
_R=json.load(open(H.M+'anny/data/mpfb2/rigs/standard/rig.default.json'));_W=json.load(open(H.M+'anny/data/mpfb2/rigs/standard/weights.default.json'))['weights']
_g={}
for l in open(H.M+'anny/data/mpfb2/3dobjs/base.obj'):
    if l.startswith('g '):cur=l.split()[1]
    elif l.startswith('f ') and cur.startswith('joint'):_g.setdefault(cur,set()).update(int(x.split('/')[0])-1 for x in l.split()[1:])
ORDER=[]
def _add(b):
    if b in ORDER:return
    p=_R[b].get('parent')
    if p:_add(p)
    ORDER.append(b)
for b in _R:_add(b)
WT=np.zeros((len(H.V0),len(ORDER)),'f4')
for j,b in enumerate(ORDER):
    for i,w in _W.get(b,[]):WT[i,j]=w
WT/=np.maximum(WT.sum(1),1e-6)[:,None];_none=WT.sum(1)<.5
def rot(ax,an):
    ax=np.asarray(ax,float);ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(an)*K+(1-np.cos(an))*K@K
def align(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);c=np.cross(a,b);s=np.linalg.norm(c);return np.eye(3) if s<1e-9 else rot(c,np.arctan2(s,a@b))
class Rig:
    def __init__(s,P):
        s.P=P;f=lambda e:P[sorted(_g[e['cube_name']])].mean(0) if e.get('strategy')=='CUBE' else P[e['vertex_index']] if e.get('strategy')=='VERTEX' else P[e['vertex_indices']].mean(0) if 'vertex_indices' in e else np.array(e['default_position'])
        s.h={b:f(_R[b]['head']) for b in ORDER};s.t={b:f(_R[b]['tail']) for b in ORDER};s.L={}
    def turn(s,b,R):s.L[b]=R@s.L.get(b,np.eye(3))      # R in rest axes, about the bone's own head
    def solve(s):
        G={}
        for b in ORDER:
            p=_R[b].get('parent');M=G[p] if p else (np.eye(3),np.zeros(3));R=s.L.get(b)
            if R is None:G[b]=M
            else:A=M[0]@R;G[b]=(A,M[0]@(s.h[b]-R@s.h[b])+M[1])
        s.G=G;return G
    def at(s,b,p):R,t=s.G[b];return R@p+t
    def skin(s,P):
        A=np.stack([s.G[b][0] for b in ORDER]);T=np.stack([s.G[b][1] for b in ORDER]);o=np.einsum('vj,jab,vb->va',WT,A,P)+WT@T;return np.where(_none[:,None],P@s.G['head'][0].T+s.G['head'][1],o)
    def arm(s,side,target,pole):
        # two-bone reach. call after the spine is set
        s.solve();u,l,w=f'upperarm01.{side}',f'lowerarm01.{side}',f'wrist.{side}';pr=s.G[_R[u]['parent']][0];S=s.at(_R[u]['parent'],s.h[u]);E0,W0=s.h[l],s.h[w];a,b=np.linalg.norm(E0-s.h[u]),np.linalg.norm(W0-E0);d=np.asarray(target)-S;D=min(np.linalg.norm(d),(a+b)*.995);d=d/np.linalg.norm(d);c=(a*a+D*D-b*b)/(2*a*D);pl=np.asarray(pole)-S;pl=pl-d*(pl@d);pl/=np.linalg.norm(pl);E=S+d*a*c+pl*a*np.sqrt(max(0,1-c*c));We=S+d*D
        R=align(pr@(E0-s.h[u]),E-S)@pr;s.L[u]=pr.T@R;s.solve();R2=align(R@(W0-E0),We-E)@R;s.L[l]=R.T@R2;s.solve()
    def hand(s,side,fwd,palm,curl,thumb=.5):
        # fwd: where the fingers point, palm: which way the palm looks (world)
        w=f'wrist.{side}';s.solve();kn=(s.h[f'finger2-1.{side}']+s.h[f'finger5-1.{side}'])/2;f0=kn-s.h[w];f0/=np.linalg.norm(f0);ac=s.h[f'finger2-1.{side}']-s.h[f'finger5-1.{side}'];n0=np.cross(f0,ac)*(1 if side=='L' else -1);n0/=np.linalg.norm(n0)
        fr=lambda f,n:np.stack([f,n-f*(n@f),np.cross(f,n-f*(n@f))],1)/np.array([1,np.linalg.norm(n-f*(n@f)),np.linalg.norm(n-f*(n@f))]);f1=np.asarray(fwd,float);f1/=np.linalg.norm(f1);n1=np.asarray(palm,float);R=fr(f1,n1)@fr(f0,n0).T
        # share the twist with the forearm so the sleeve doesn't wring
        pr=s.G[_R[w]['parent']][0];s.L[w]=pr.T@R
        ax=np.cross(f0,n0)
        for k in range(2,6):
            for j,c in enumerate(curl):s.L[f'finger{k}-{j+1}.{side}']=rot(ax,c*(1+.05*(k-3)))
        s_=-1 if side=='R' else 1;s.L[f'finger1-1.{side}']=rot(f0,s_*.85*thumb)@rot(ax,.52*thumb);s.L[f'finger1-2.{side}']=rot(ax,.85*thumb);s.L[f'finger1-3.{side}']=rot(ax,1.0*thumb);s.solve();s.n0,s.f0=n0,f0
