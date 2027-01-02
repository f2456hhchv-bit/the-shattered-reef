import sys,os,time;A=sys.argv[1:];sys.argv=['x'];import icons3d as I
import builtins
for m in('icons3d_b','icons3d_c','icons3d_d','icons3d_e','icons3d_f'):
    if os.path.exists(m+'.py'):__import__(m)
from icons3d import *;import traceback
out=A[0] if A[0]!='look' else 'icl';os.makedirs(out,exist_ok=True);N=A[1:] or list(J)
for n in N:
    if A[0]!='look' and os.path.exists(f'{out}/{n}.png'):continue
    t=time.time()
    try:take(n,f'{out}/{n}.png');print('did',n,round(time.time()-t,1),flush=True)
    except Exception:print('BAD',n);traceback.print_exc(limit=-2)
if A[0]=='look':
    C=8;o=Image.new('RGB',(C*200,-(-len(N)//C)*200),(92,60,38))
    for i,n in enumerate(N):
        if os.path.exists(f'{out}/{n}.png'):q=frame(Image.open(f'{out}/{n}.png')).resize((196,196),Image.LANCZOS);o.paste(q,(i%C*200,i//C*200),q)
    o.save('/tmp/icl.png')
