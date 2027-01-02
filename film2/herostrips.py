# python3 herostrips.py OUTDIR [which...]  draws the player's every frame, all facings at once.  which: h3 a1.5 ...
import sys,os;sys.path.insert(0,'/home/claude/reef/film2');from sprites import *;import hero as HR,moves as MV
SPAD=150;SOXY=(54,92);out=sys.argv[1];os.makedirs(out,exist_ok=True);J=MV.frames();want=sys.argv[2:]
for k,f in J.items():
    nm=k[0]+'.'.join(map(str,k[1:]))
    if want and nm not in want or not want and os.path.exists(f'{out}/{nm}.png'):continue
    t=time.time();n=32 if k[0]=='h' else 16;big={} if k[0]=='h' else dict(pad=256);s=stage(8,n//8,20,**big);p=f();r,l=HR.hero(.0,1.,pose=p);spin(r,l,n,8,n//8,1.27,**({} if k[0]=='h' else dict(oxy=(120,164),cell=240,pad=256)));shoot(f'{out}/{nm}.png');shade(f'{out}/s_{nm}.png',n,8,SPAD,SOXY);print(nm,round(time.time()-t,1),flush=True)
