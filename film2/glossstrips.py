# python3 glossstrips.py LOOK OUTDIR [which...]   every frame of somebody in the new look, all facings at once, laid out as herostrips.py does
import sys,os;from glossmove import *;from sprites import spin,shade,PAD
SPAD=150;SOXY=(54,92);SC=1.34;look,out=sys.argv[1:3];os.makedirs(out,exist_ok=True);J=MV.frames();want=sys.argv[3:]
def shade2(path,n,cols,pad,oxy):
    shade(path,n,cols,pad,oxy)
for k,f in J.items():
    nm=k[0]+'.'.join(map(str,k[1:]))
    if want and nm not in want or not want and os.path.exists(f'{out}/{nm}.png'):continue
    t=time.time();n=32 if k[0]=='h' else 16;big={} if k[0]=='h' else dict(pad=256);s=gstage(8,n//8,24,**big);r,l=figure(f(),look);spin(r,l,n,8,n//8,SC,**({} if k[0]=='h' else dict(oxy=(120,164),cell=240,pad=256)));s.render.filepath=f'{out}/{nm}.png';bpy.ops.render.render(write_still=True);shade2(f'{out}/s_{nm}.png',n,8,SPAD,SOXY);print(nm,round(time.time()-t,1),flush=True)
