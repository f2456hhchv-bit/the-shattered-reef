# real people walking and running (Carnegie Mellon's free motion recordings) turned into one clean, looping stride for the game's figures
# python3 mocap.py make NAME FILE.bvh   -> moc_NAME.json     python3 mocap.py list FILE...   -> how good a stride each one holds
import numpy as np,json,sys,math,os
def load(f):
    L=open(f).read().split('MOTION');T=L[0].split();J=[];st=[];i=0
    while i<len(T):
        w=T[i]
        if w in('ROOT','JOINT'):J.append(dict(n=T[i+1],p=st[-1] if st else -1,c=[]));cur=len(J)-1;i+=2
        elif w=='End':J.append(dict(n=J[st[-1]]['n']+'_end',p=st[-1],c=[]));cur=len(J)-1;i+=2
        elif w=='{':st.append(cur);i+=1
        elif w=='}':st.pop();i+=1
        elif w=='OFFSET':J[st[-1]]['o']=np.array(list(map(float,T[i+1:i+4])));i+=4
        elif w=='CHANNELS':k=int(T[i+1]);J[st[-1]]['c']=T[i+2:i+2+k];i+=2+k
        else:i+=1
    M=L[1].strip().split('\n');n=int(M[0].split()[1]);dt=float(M[1].split()[2]);D=np.array([list(map(float,q.split())) for q in M[2:2+n]]);P=np.zeros((n,len(J),3));G=np.zeros((n,len(J),3,3));c=0
    def R(ax,a):
        a=np.radians(a);s,k=np.sin(a),np.cos(a);z,o=0*a,0*a+1;return np.stack([np.stack(r,-1) for r in {'X':((o,z,z),(z,k,-s),(z,s,k)),'Y':((k,z,s),(z,o,z),(-s,z,k)),'Z':((k,-s,z),(s,k,z),(z,z,o))}[ax]],-2)
    for q,j in enumerate(J):
        t=np.tile(j['o'],(n,1));r=np.tile(np.eye(3),(n,1,1))
        for ch in j['c']:
            v=D[:,c];c+=1
            if 'position' in ch:t[:,'XYZ'.index(ch[0])]=v if j['p']<0 else v+j['o']['XYZ'.index(ch[0])]
            else:r=r@R(ch[0],v)
        if j['p']<0:P[:,q]=t;G[:,q]=r
        else:P[:,q]=P[:,j['p']]+np.einsum('nij,nj->ni',G[:,j['p']],t);G[:,q]=G[:,j['p']]@r
    return {j['n']:P[:,q] for q,j in enumerate(J)},dt
LIMB=dict(th=('UpLeg','Leg'),sh=('Leg','Foot'),ft=('Foot','ToeBase'),ua=('Arm','ForeArm'),fa=('ForeArm','Hand'))
nrm=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
def strides(f):
    """every whole stride in a recording, turned to face the same way: left foot forward to left foot forward"""
    P,dt=load(f);hip=P['Hips'];leg=np.linalg.norm(P['LeftLeg']-P['LeftUpLeg'],axis=1).mean()+np.linalg.norm(P['LeftFoot']-P['LeftLeg'],axis=1).mean();n=len(hip);w=max(3,int(.5/dt));o=[]
    ker=np.ones(w)/w;sm=np.stack([np.convolve(np.pad(hip[:,k],w//2,mode='edge'),ker,'same')[w//2:w//2+n] for k in range(3)],1);v=np.gradient(sm,dt,axis=0);v[:,1]=0;sp=np.linalg.norm(v,axis=1);fw=nrm(v+1e-9);d=((P['LeftFoot']-P['RightFoot'])*fw).sum(1)
    pk=[i for i in range(8,n-8) if d[i]==d[i-8:i+9].max() and d[i]>.25*leg]
    for a,b in zip(pk[:-1],pk[1:]):
        if not .35/dt<b-a<1.6/dt:continue
        h=nrm(v[a:b].mean(0));le=np.cross([0,1.,0],h);ax=np.stack([le,-h,[0,1.,0]]);g=lambda q:P[q]@ax.T;u=np.linspace(a,b,33)[:32];at=lambda A:np.stack([np.interp(u,np.arange(n),A[:,k]) for k in range(3)],1);X={}
        for sd,S_ in(('L','Left'),('R','Right')):
            for k,(p,q) in LIMB.items():X[k+sd]=nrm(at(g(S_+q)-g(S_+p)))
        X['sp']=nrm(at(g('Neck')-g('Hips')));X['hd']=nrm(at(g('Head')-g('Neck')));X['sl']=nrm(at(g('LeftArm')-g('RightArm')));X['hl']=nrm(at(g('LeftUpLeg')-g('RightUpLeg')))
        H=at(g('Hips'));H=H-H.mean(0);lin=np.linspace(-.5,.5,33)[:32,None]*(g('Hips')[b]-g('Hips')[a]);X['hip']=(H-lin)/leg
        lo=np.minimum(np.minimum(at(g('LeftToeBase'))[:,2],at(g('RightToeBase'))[:,2]),np.minimum(at(g('LeftFoot'))[:,2],at(g('RightFoot'))[:,2])-.0);X['lo']=lo/leg
        e=sum(np.linalg.norm(nrm(g('Left'+q)[b]-g('Left'+p)[b])-nrm(g('Left'+q)[a]-g('Left'+p)[a]))+np.linalg.norm(nrm(g('Right'+q)[b]-g('Right'+p)[b])-nrm(g('Right'+q)[a]-g('Right'+p)[a])) for p,q in LIMB.values())
        o.append(dict(a=a,b=b,t=(b-a)*dt,len=np.linalg.norm((hip[b]-hip[a])[[0,2]])/leg,sp=sp[a:b].mean()/leg,err=e,X=X,turn=math.degrees(math.acos(np.clip((fw[a]*fw[b-1]).sum(),-1,1)))))
    return o
def make(name,f):
    S=[s for s in strides(f) if s['turn']<12];S.sort(key=lambda s:s['err']);S=S[:3];mi=np.array([-1.,1,1]);O={}
    swap=lambda k:k[:-1]+('R' if k[-1]=='L' else 'L') if k[-1] in'LR' and k not in('sl','hl') else k
    X={k:np.mean([s['X'][k] for s in S],0) for k in S[0]['X']}
    for k in X:      # the left step and the right step made the same, so that nothing limps
        if k=='lo':O[k]=(X[k]+np.roll(X[k],16))/2;continue
        m=np.roll(X[swap(k)],16,0)*mi*(-1 if k in('sl','hl') else 1);O[k]=(X[k]+m)/2
    for k in O:      # and the end joined to the beginning
        F=np.fft.rfft(O[k],axis=0);F[7:]=0;O[k]=np.fft.irfft(F,32,axis=0)
        if k not in('lo','hip'):O[k]=nrm(O[k])
    O['lo']-=O['lo'].min();J={k:np.round(v,4).tolist() for k,v in O.items()};J['len']=float(np.mean([s['len'] for s in S]));J['t']=float(np.mean([s['t'] for s in S]));json.dump(J,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'moc_{name}.json'),'w'));print(name,'stride',round(J['len'],2),'legs long in',round(J['t'],2),'s')
if __name__=='__main__':
    if sys.argv[1]=='make':make(*sys.argv[2:4])
    else:
        for f in sys.argv[2:]:
            try:S=strides(f)
            except Exception as e:print(f,'BAD',e);continue
            for s in sorted(S,key=lambda s:s['err'])[:1]:print(f'{os.path.basename(f):14} strides {len(S):2} time {s["t"]:.2f} length {s["len"]:.2f} speed {s["sp"]:.2f} err {s["err"]:.2f} turn {s["turn"]:.0f}')
