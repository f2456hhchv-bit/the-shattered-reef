import sys,json;sys.path.insert(0,'/home/claude/reef/film2');from world2d import *;import hero as HR,moves as MV
T=[[] for _ in range(16)]
for k in(6,7,8,9):
    view(8,8,1);p=MV.fishing(k);r,l=HR.hero(0,1,pose=p);g,M=p.grips;P=((g+M@np.array([0,0,.68]))+np.array([0,0,l]))*1.27
    for d in range(16):a=d/16*2*math.pi;x=P[0]*math.cos(a)-P[1]*math.sin(a);y=P[0]*math.sin(a)+P[1]*math.cos(a);T[d]+=[round(x*32.5,1),round(-(y*math.sin(PITCH)+P[2]*math.cos(PITCH))*32.5,1)]
json.dump(T,open('/home/claude/reef/maker/tips.json','w'),separators=(',',':'));print(T[0],T[4])
