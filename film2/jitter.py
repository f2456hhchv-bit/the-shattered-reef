# how much does each thing shake? second difference of its position, in pixels at 1280 high (smooth motion is near 0)
import sys;sys.path.insert(0,'.');from captain import *;import shots as Sh
cap={};import captain as C
S=[]
def fake(t,A):
    HF={}
    def hf(tt):
        q=rig.Rig.__new__(rig.Rig);q.__dict__.update(R0.__dict__);q.L={};y,p,ro=A['head'](tt);br=math.sin(tt*1.55)*.008;q.turn('spine03',rig.rot((1,0,0),br+A['lean'](tt)));q.turn('neck02',rig.rot((0,0,1),y*.4)@rig.rot((1,0,0),p*.4));q.turn('head',rig.rot((0,0,1),y*.6)@rig.rot((1,0,0),p*.6)@rig.rot((0,1,0),ro));q.solve();return q.G['head']
    R,T=hf(t);hc,bc,bd=resthair();H_=rotated(hc[:3000],0,hf,t,A['wind'](t));cap['head']=(R@np.array([0,-.13,ez])+T);cap['hair mid']=H_[:,22];cap['hair tip']=H_[:,-1];cap['grip']=A['grip'](t)[0]
Sh.captain=fake;Sh.area=Sh.backdrop=lambda *a,**k:None
Sh.lantern=lambda *a,**k:(cap.__setitem__('light',a[1]),bpy.data.objects.new('x',None))[1]
def cam(loc,at,lens,f,focus,roll=0):cap['cam']=np.array(loc);return None
Sh.camera=cam;out={}
for f in range(60,110):
    Sh.lamp(f/24,None)
    for k,v in cap.items():out.setdefault(k,[]).append(np.array(v,float).copy())
px=1280*62/36/1.1
for k,v in out.items():
    v=np.array(v);d1=np.diff(v,axis=0);d2=np.diff(v,2,axis=0)
    if k=='light':print('light change per frame %.1f%%, jerk %.1f%%'%(100*abs(d1/v[:-1]).mean(),100*abs(d2/v[1:-1]).mean()));continue
    n=lambda d:np.sqrt((d**2).sum(-1)).mean()*px;print(f'{k:9} moves {n(d1):5.2f} px/frame, shakes {n(d2):5.2f} px')
# do neighbouring hairs move together?
t=np.array(out['hair tip']);r=resthair()[0][:3000,0];from scipy.spatial import cKDTree;i=cKDTree(r).query(r,2)[1][:,1];m=np.diff(t,axis=0);print('neighbouring hairs move differently by %.2f px/frame'%(np.sqrt(((m-m[:,i])**2).sum(-1)).mean()*px))
