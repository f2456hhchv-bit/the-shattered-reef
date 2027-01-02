# python3 gaitlook.py run|walk|fell|stand  : one action, several moments, seen from the side, the front and from the game's own camera
import sys;sys.path.insert(0,'.');from sprites import *;import hero as HR,moves as MV
w=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 8;f={'run':lambda k:MV.run(k/N),'walk':lambda k:MV.walk(k/N),'fell':lambda k:MV.fell([0,1,2,3,4,5,6,7,8,9][k]),'stand':MV.stand}[w];from PIL import Image;R=[]
for k in range(N):
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    s=stage(2,2,10);r,l=HR.hero(.0,1.,pose=f(k));spin(r,l,4,2,2,1.27,oxy=(96,140),cell=192);shoot('/tmp/gl.png');R.append([x for x in cut('/tmp/gl.png',4,2,cell=192)])
Image.fromarray(np.concatenate([np.concatenate([R[k][j] for k in range(N)],1) for j in(1,0)],0)).save('/tmp/gl.png')
i=Image.open('/tmp/gl.png');b=Image.new('RGBA',i.size,(72,84,48,255));b.alpha_composite(i);b.save('/tmp/gl.png')
