# both ships in the new paint and light.  python3 gship.py look | OUT ship|navy [quarters]
import sys;A_=sys.argv;sys.argv=['x'];from gland import *;import shipspr as SS,sprites as SP
sys.argv=A_
m0=SS.model
def model(k):
    had=set(bpy.data.materials);wl=m0(k);nv=k=='navy'
    for m in set(bpy.data.materials)-had:
        n=m.name
        if n.startswith('lace'):m['up']=1;[setattr(p.inputs['Base Color'],'default_value',(.96,1.,.98,1)) for p in m.node_tree.nodes if p.type=='BSDF_PRINCIPLED']
    paint_up(set(bpy.data.materials)-had,3.0 if not nv else 2.5,1.35 if not nv else 1.3,.30,.7)
    L_,hw,sh=SS.L_,SS.hw,SS.sh;a=lin(-.985,1,44);gd=metal('gold',(.95,.62,.16),.18);rail=mt((.50,.050,.030),(.86,.13,.07),5.,.2,coat=.9) if not nv else mt((.030,.070,.20),(.08,.17,.42),5.,.2,coat=.9);mast=mt((.24,.10,.040),(.55,.28,.12),6.,.35,coat=.6);o=[]
    for s in(-1,1):o.append(limb('gw',np.array([(s*(hw(x)+.01),x*L_,sh(x)+.03) for x in a]),np.full(44,.085),rail,14));o.append(limb('gw2',np.array([(s*(hw(x)+.03),x*L_,sh(x)-.20) for x in a]),np.full(44,.030),gd,10))
    o.append(limb('tr',np.array([(x,L_*1.0,sh(1)+.03) for x in lin(-hw(1),hw(1),8)]),np.full(8,.085),rail,14));o.append(limb('bow',np.array([(0,-L_*.97,.80),(0,-L_*1.16,1.08),(0,-L_*1.40,1.34)]),[.10,.085,.055],mast,14));orb((0,-L_*1.41,1.35),.085,gd);o.append(limb('ma',np.array([(0,-.35,.1),(0,-.35,2.6),(0,-.35,5.2)]),[.14,.12,.085],mast,16));orb((0,-.35,5.24),.13,gd);[tube('rp',np.array([(.145*cos(t),-.35+.145*sin(t),z) for t in lin(0,2*pi,24)[:-1]]),.030,mt((.55,.36,.16),(.80,.60,.32),12.,.6),True) for z in(.62,.69,.76,2.0,2.07)]
    if nv:o.append(limb('m2',np.array([(0,1.15,.1),(0,1.15,4.3)]),[.12,.075],mast,14));orb((0,1.15,4.34),.10,gd)
    # the sign on the sail: her shell for you, an anchor for the Admiralty
    f=lambda x,z:-.47-.42*math.sin(clampf((4.20-z)/2.22)*3.14)**.9*math.sin(max(.001,clampf(.5-x/2.6))*3.14)**.5
    k_=mt((.045,.016,.020),rough=.4) if not nv else mt((.030,.065,.18),rough=.4);P=lambda x,z:(x,f(x,z)-.035,z)
    if nv:[o.append(tube('sg',np.array([P(x,z) for x,z in q]),.045,k_)) for q in([(0,3.75),(0,3.1),(0,2.55)],[(.42*cos(t),2.95+.42*sin(t)) for t in lin(-2.75,-.39,18)],[(-.22,3.5),(0,3.5),(.22,3.5)],[(.10*cos(t),3.85+.10*sin(t)) for t in lin(0,6.28,16)])]
    return wl
clampf=lambda v:min(1.,max(0.,v))
SS.model=model;st0=SS.stage
def stage_(a,b,spp):
    s=st0(a,b,spp)
    for o in list(bpy.data.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o,do_unlink=True)
    light(s,3.55,(1.,.86,.62),(.42,.60,1.),.50);o=bpy.data.objects['s'];o.rotation_euler=Vector(SUN).to_track_quat('-Z','Y').to_euler();o.data.angle=.10;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;return s
SS.stage=stage_
if __name__=='__main__':
    if A_[1]=='look':
        for k in A_[2:]:SS.sheet(k,[2,7,13,20],4,1,16,f'/tmp/gl_{k}.png')
    else:
        os.makedirs(A_[1],exist_ok=True)
        for q in(map(int,A_[3].split(',')) if len(A_)>3 else range(4)):SS.sheet(A_[2],range(q*8,q*8+8),4,2,40,f'{A_[1]}/{A_[2]}_{q}.png')
