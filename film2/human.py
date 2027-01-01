# loads the CC0 human, applies face shapes, returns meshes. z is up, she faces -y, metres
import bpy,numpy as np
import os;M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'mh/');_t=np.load(M+'makehuman/data/targets.npz')
def read():
    v=[];uv=[];g={};cur=None
    for l in open(M+'anny/data/mpfb2/3dobjs/base.obj'):
        if l.startswith('v '):v.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '):uv.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '):cur=l.split()[1];g.setdefault(cur,[])
        elif l.startswith('f '):g[cur].append([[int(y) for y in x.split('/')[:2]] for x in l.split()[1:]])
    return np.array(v),np.array(uv),g
V0,UV,G=read()
def shape(d):
    v=V0.copy()
    for k,w in d.items():
        n='targets/'+k;i=_t[n+'.index'].astype(int);x=_t[n+'.vector'];x=x.astype(float)*(1e-3 if x.dtype.kind=='i' else 1);v[i]+=x.reshape(-1,3)*w
    return v
toz=lambda v:np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1
def both(k,w):return {k.replace('#','l'):w,k.replace('#','r'):w}
U='expression/units/caucasian/'
def lr(k,w,w2=None):return {U+k.replace('#','left'):w,U+k.replace('#','right'):w if w2 is None else w2}
def part(name,v,groups,sub=0):
    F=[f for g in groups for f in G[g]];ids=sorted({c[0]-1 for f in F for c in f});m={a:i for i,a in enumerate(ids)}
    me=bpy.data.meshes.new(name);me.from_pydata(toz(v)[ids].tolist(),[],[[m[c[0]-1] for c in f] for f in F]);u=me.uv_layers.new(name='UVMap');k=0
    for f in F:
        for c in f:u.data[k].uv=UV[c[1]-1];k+=1
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    if sub:s=o.modifiers.new('sub','SUBSURF');s.levels=0;s.render_levels=sub
    o['ids']=ids;return o
BASE={'macrodetails/caucasian-female-young':1,'macrodetails/universal-female-young-averagemuscle-averageweight':1}
# Nell Tolley, twenty or so: strong cheekbones, a narrow jaw, wide-set eyes, a nose that's been broken once
NELL=BASE|{'head/head-oval':.35,'head/head-age-incr':.10,'chin/chin-width-decr':.25,'chin/chin-prominent-incr':.25,'chin/chin-bones-incr':.2,'nose/nose-hump-incr':.22,'nose/nose-width2-decr':.25,'nose/nose-scale-vert-decr':.12,'nose/nose-point-up':.15,'mouth/mouth-upperlip-volume-incr':.30,'mouth/mouth-lowerlip-volume-incr':.35,'mouth/mouth-scale-horiz-incr':.18,'mouth/mouth-cupidsbow-incr':.3,'neck/neck-scale-horiz-decr':.2,'eyebrows/eyebrows-trans-down':.15}|both('cheek/#-cheek-bones-incr',.55)|both('cheek/#-cheek-volume-decr',.35)|both('eyes/#-eye-scale-incr',.28)|both('eyes/#-eye-corner2-up',.25)
def add(*ds):
    o={}
    for d in ds:
        for k,w in d.items():o[k]=o.get(k,0)+w
    return o
