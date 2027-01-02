# the menus' timber, brass and paper, in the game's bright look.  python3 gui.py OUT [NAME ...]   each at the size the old one had
import sys;A=sys.argv[1:];sys.argv=['x']
from gfilmkit import *;from gfilmfolk import ring_
OUT=A[0];U=100.
def rr(w,h,r,wob=0.,seed=0,n=10):
    """a rounded oblong, a bit uneven as if cut by hand"""
    q=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,pi/2),(-w/2+r,-h/2+r,pi),(w/2-r,-h/2+r,1.5*pi)):q+=[(cx+r*cos(a0+t),cy+r*sin(a0+t)) for t in lin(0,pi/2,n)]
    P=[]
    for i,(a,b) in enumerate(zip(q,q[1:]+q[:1])):
        k=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/.12));P+=[(a[0]+(b[0]-a[0])*t/k,a[1]+(b[1]-a[1])*t/k) for t in range(k)]
    return [(x+wob*sin(y*3.1+seed)+wob*.6*sin(y*7+seed*2),y+wob*sin(x*2.3+seed*3)+wob*.5*sin(x*5.7+seed)) for x,y in P]
def slab(P,z0,z1,m,bev,hole=None,seg=6):
    n=len(P);V_=[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P]
    if hole:k=len(hole);V_+=[(x,y,z0) for x,y in hole]+[(x,y,z1) for x,y in hole]
    bm=bmesh.new();vs=[bm.verts.new(v) for v in V_]
    for i in range(n):j=(i+1)%n;bm.faces.new((vs[i],vs[j],vs[n+j],vs[n+i]))
    if hole:
        b=2*n
        for i in range(k):j=(i+1)%k;bm.faces.new((vs[b+j],vs[b+i],vs[b+k+i],vs[b+k+j]))
        for o,p in((n,b+k),(0,b)):   # the face round the hole: both outlines must have as many points
            for i in range(n):j=(i+1)%n;bm.faces.new((vs[o+i],vs[o+j],vs[p+j],vs[p+i]) if o else (vs[o+j],vs[o+i],vs[p+i],vs[p+j]))
    else:bm.faces.new(vs[n:]);bm.faces.new(vs[:n][::-1])
    me=bpy.data.meshes.new('s');bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new('s',me));me.materials.append(m)
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=.9;b.harden_normals=False
    for p in me.polygons:p.use_smooth=True
    w=o.modifiers.new('w','WEIGHTED_NORMAL');w.keep_sharp=False;return o
def same(P,w,h,r,n=None):
    """an inner outline with one point for every point of the outer"""
    Q=np.array(rr(w,h,r));a=np.arctan2(Q[:,1]/h,Q[:,0]/w);o=np.argsort(a);a=a[o];Q=Q[o];P=np.array(P);t=np.arctan2(P[:,1]/np.ptp(P[:,1]),P[:,0]/np.ptp(P[:,0]));return [tuple(np.array([np.interp(x,a,Q[:,k],period=2*pi) for k in(0,1)])) for x in t]
def wood(a,b,coat=.8,sc=(.8,5.,1.),dark=.30):
    """smooth painted timber with a few soft lines of grain"""
    m=NT('w');mp=m.n('Mapping');mp.inputs['Scale'].default_value=sc;m.l(m.obj(),mp.inputs[0]);n=m.n('TexNoise');n.inputs['Scale'].default_value=.55;n.inputs['Detail'].default_value=2.;m.l(mp.outputs[0],n.inputs['Vector'])
    w=m.math('SINE',m.math('MULTIPLY',n.outputs[0],46.));g=m.ramp(w,.72,.96);c=m.mix(m.ramp(n.outputs[0],.36,.64),a,b);c=m.mix(m.math('MULTIPLY',g,dark),c,tuple(.55*x for x in a));m.set(Base_Color=c,Roughness=.30,Coat_Weight=coat,Coat_Roughness=.14);return m.m
HONEY=((.31,.090,.020),(.43,.145,.036));DARKW=((.20,.065,.020),(.30,.11,.035))
def nail(x,y,z,r=.045):orb((x,y,z),r,GOLD(),(1,1,.55),16)
def frame():
    dn=lambda P:[(x,y-.13 if y<0 else y) for x,y in P];o=rr(4,4,.10,.006,1);slab(o,0,.20,wood(*HONEY,sc=(1,1,1)),.05,dn(same(o,3.52,3.52,.10)))
    ins=rr(3.60,3.60,.10);slab(dn(ins),.10,.215,GOLD(),.03,dn(same(ins,3.50,3.50,.09)))
    for x in(-1,1):   # brass corners, top only. the bottom sits behind the tabs
        P=[(x*1.99,1.99),(x*1.99,1.28),(x*1.90,1.19),(x*1.72,1.25),(x*1.66,1.66),(x*1.25,1.72),(x*1.19,1.90),(x*1.28,1.99)];P=P if x<0 else P[::-1];P=[tuple(q) for q in smooth([V(*p,0) for p in P],44)[:,:2]];slab(P,.10,.30,GOLD(),.05);[orb((x*a,b,.30),.060,GOLD(),(1,1,.6),20) for a,b in((1.83,1.83),(1.84,1.42),(1.42,1.84))]
def plank():slab(rr(3.88,1.32,.17,.010,2),0,.22,wood(*HONEY),.085);[nail(x*1.78,y*.50,.22,.040) for x in(-1,1) for y in(-1,1)]
def button(a,b,s,nails=True):slab(rr(2.30,.86,.20,.006,s),0,.26,wood(a,b,sc=(1,7,1),dark=.35),.12);nails and [nail(x*1.00,0,.255,.042) for x in(-1,1)]
def board():button((.26,.10,.035),(.38,.155,.055),3)
def redbd():button((.58,.035,.030),(.80,.085,.060),4)
def brass():slab(rr(2.30,.86,.20,.004,5),0,.26,mt((.94,.50,.06),(1.,.70,.18),2.,.20,coat=1.),.12);i=rr(2.08,.64,.13);slab(i,.20,.275,mt((1.,.72,.26),(1.,.80,.36),2.,.25,coat=.9),.03)
def slotx(a,b,rim,lit=False):o=rr(1.16,1.16,.20,.004,6);slab(o,0,.24,rim,.10,same(o,.88,.88,.13));slab(rr(1.06,1.06,.15),-.1,.02,mt(a,b,3.,.45,coat=.4),.02)
def slot():slotx((.30,.13,.050),(.42,.20,.085),wood(*HONEY,sc=(1,1,1),dark=.3))
def slot2():slotx((.035,.20,.30),(.07,.36,.48),GOLD())
def parch():return mt((.86,.68,.42),(.98,.86,.62),1.3,.55,coat=.15)
def paper():slab(rr(3.86,2.28,.16,.022,7),0,.06,parch(),.028);o=rr(3.56,1.98,.10,.010,8);slab(o,.045,.064,flat((.74,.46,.20),.6,.1),.004,same(o,3.52,1.94,.09))
def tag():
    P=[(1.15,.43),(-.88,.43),(-1.15,.16),(-1.15,-.16),(-.88,-.43),(1.15,-.43)];Q=[]
    for a,b in zip(P,P[1:]+P[:1]):Q+=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in lin(0,1,8)[:-1]]
    slab(Q,0,.07,parch(),.03);ring_(V(-.96,0,.08),(0,0,1),.060,.022,mt((.60,.05,.05),(.90,.14,.10),3.,.2,coat=1.));orb((-.96,0,.06),.045,flat((.15,.07,.04)),(1,1,.3),16)
def sign():
    for x in(-1.66,1.66):limb('rp',np.array([(x,.60,.05),(x,.25,.05)]),[.065,.065],mt((.62,.42,.20),(.90,.70,.42),9.,.6),14);ring_(V(x,.36,.10),(0,1,0),.080,.030,GOLD())
    slab(rr(3.90,.94,.18,.008,9),0,.22,wood(*DARKW),.085).location.y=-.11;o=rr(3.74,.78,.13);q=slab(o,.18,.25,GOLD(),.022,same(o,3.64,.68,.11));q.location.y=-.11
def face():
    def eg(s):return [(s*1.02*cos(t)*(1-.10*sin(t)),s*1.33*sin(t)-.02) for t in lin(0,2*pi,97)[:-1]]
    slab(eg(1.12),0,.26,mt((.94,.46,.04),(1.,.66,.14),2.,.18,coat=1.),.12,eg(.90));[orb((1.01*1.02*cos(t)*(1-.10*sin(t)),1.01*1.33*sin(t)-.02,.26),.055,GOLD(),(1,1,.6),18) for t in lin(pi/8,2*pi+pi/8,9)[:-1]]
def eggring():
    def eg(s):return [(s*.60*cos(t)*(1-.10*sin(t)),s*.78*sin(t)-.01) for t in lin(0,2*pi,97)[:-1]]
    slab(eg(1.12),0,.22,mt((.94,.46,.04),(1.,.66,.14),2.,.18,coat=1.),.08,eg(.86));[orb((.99*.60*cos(t)*(1-.10*sin(t)),.99*.78*sin(t)-.01,.22),.038,GOLD(),(1,1,.6),18) for t in(.75,2.39,3.9,5.53)]
def seal():
    P=[((.455+.028*sin(t*8+.4))*cos(t),(.455+.028*sin(t*8+.4))*sin(t)) for t in lin(0,2*pi,121)[:-1]];w=mt((.62,.03,.06),(.88,.09,.12),3.,.16,coat=1.);slab(P,0,.16,w,.07);ring_(V(0,0,.15),(0,0,1),.335,.030,w);iv=mt((.95,.90,.78),(1.,.98,.90),3.,.25,coat=.8);[limb('x',np.array([(-.155*s,-.155,.19),(.155*s,.155,.19)]),[.052,.052],iv,14) for s in(-1,1)]
def hole():ring_(V(0,0,.02),(0,0,1),.085,.030,wood(*DARKW,dark=.1));orb((0,0,-.02),.085,flat((.055,.022,.012),.5,.3),(1,1,.25),20)
def peg():ring_(V(0,0,.0),(0,0,1),.085,.030,wood(*DARKW,dark=.1));orb((0,0,.03),.088,mt((.94,.50,.05),(1.,.70,.18),3.,.16,coat=1.),(1,1,.6),24)
def hull():   # a ship's side, painted sea blue
    bl=[wood((.012,.120+.02*(i%2),.200+.03*(i%3)/2),(.022,.190+.02*(i%2),.290+.03*(i%3)/2),.9,(1,8,1),.45) for i in range(5)]
    for i in range(5):
        y=1.92-.96*i;c=[.77,.85,-.86,-.72,-.58][i]
        for a,b in((-4.3,c),(c,4.3)):o=slab(rr(b-a-.02,.945,.07,.0,i),0,.16,bl[i],.055);o.location=((a+b)/2,y,0);[nail(x,y+s*.28,.16,.036) for x in((b-.13,) if b==c else (a+.13,)) for s in(-1,1)]
    bpy.ops.mesh.primitive_plane_add(size=12,location=(0,0,-.02));bpy.context.object.data.materials.append(flat((.005,.03,.05)))
SIZE=dict(frame=(400,400),plank=(400,144),slot=(120,120),slot2=(120,120),brass=(240,96),board=(240,96),redbd=(240,96),tag=(240,96),paper=(400,240),sign=(400,120),face=(240,300),eggring=(144,180),seal=(104,104),hole=(32,32),peg=(32,32),hull=(800,480))
def draw(n,path,ss=2,spp=48):
    w,h=SIZE[n];s=scene(w*ss,h*ss,spp);s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.view_settings.exposure=0;globals()[n]()
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;b=wd.node_tree.nodes['Background'];b.inputs[0].default_value=(.80,.90,1.,1);b.inputs[1].default_value=.36
    sunlamp((-.45,.85,1.25),(0,0,0),1.45,(1.,.95,.86),.35);k=max(w,h)/U;area((-.25*k,.55*k,1.1*k),(0,0,0),3.2*k*k,.55*k,(1,1,1))
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=k;o=link(bpy.data.objects.new('c',c));o.location=(0,0,10);s.camera=o;s.render.image_settings.color_mode='RGBA';s.render.filepath=path;bpy.ops.render.render(write_still=True)
    from PIL import Image
    i=Image.open(path).convert('RGBA');a=np.asarray(i).astype('f4');a[...,:3]*=a[...,3:]/255;i=np.stack([np.asarray(Image.fromarray(a[...,q]).resize((w,h),Image.LANCZOS)) for q in range(4)],-1);al=np.clip(i[...,3:],0,255);i[...,:3]=np.where(al>0,i[...,:3]/np.maximum(al,1)*255,0);Image.fromarray(np.concatenate([np.clip(i[...,:3],0,255),al],-1).round().astype('u1')).save(path)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    for n in A[1:] or SIZE:draw(n,f'{OUT}/{n}.png');print('UI',n,flush=True)
