# python3 landrun.py ISLAND SPP OUT tile tile ...   draws whole tiles of an island
import sys,os;from land import *;from PIL import Image
nm,spp,out=sys.argv[1],int(sys.argv[2]),sys.argv[3];os.makedirs(out,exist_ok=True)
for t in map(int,sys.argv[4:]):
    draw(nm,t%12*512,t//12*512,512,512,spp,'/tmp/t%d'%t);Image.open('/tmp/t%d.png'%t).save(f'{out}/{nm}_{t}.webp',quality=93,alpha_quality=100,method=5);np.savez_compressed(f'{out}/{nm}_{t}.npz',b=np.load('/tmp/t%d.npy'%t));print('tile',t,flush=True)
