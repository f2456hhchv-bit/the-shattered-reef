# the art generator, new look. the same kinds and the same commands as forge.py, but nothing is thrown together by chance:
# every number picks one of the things designed by hand in the gforge*.py files, in a set of colours chosen for it, and only
# its size, how it stands and which way it looks change a little. the same number always gives the same picture.
#   python3 gforge.py OUT KIND FIRST COUNT          one picture each, 256 across, as forge.py made them
#   python3 gforge.py look OUT.png KIND:N ...       a sheet of them
#   python3 gforge.py turns OUT person|monster N..  the game's own pictures: all eight ways round, with shadows, standing and moving
#   python3 gforge.py stand OUT house|tree|rocks|plant N..   the game's own pictures of things that stand still, with shadow and foot
#   python3 gforge.py list                          what there is
import sys,os,time,math,zlib;A=sys.argv[1:];sys.argv=['x']
ICON=('weapon','potion','fish','relic');FIELD=('house','tree','rocks','plant','monster','person')
def var(kind,n):
    import numpy as np;g=np.random.default_rng([zlib.crc32(kind.encode()),n]);return g
def split(n,k):return n%k,n//k
CACHE={}
def lib(kind):
    """the designs of a kind: a list of (name, how many sets of colours, maker(colours, chance))"""
    if kind in CACHE:return CACHE[kind]
    if kind=='house':import gforgehomes as H;L=[(f.__name__,len(p),lambda c,g,f=f,p=p:f(p[c])) for f,p in H.HOMES]
    elif kind in('tree','rocks','plant'):
        import gforgegrow as G;nm=lambda f,i:f.__name__ if f.__name__!='<lambda>' else str(i)
        if kind=='tree':NM='oak pine birch apple blossom palm willow ironwood tamarisk blackthorn yew bush'.split();L=[(NM[i],len(c),lambda k,g,f=f,c=c:f(float(g.uniform(.90,1.14)),int(g.integers(1,999)),c[k])) for i,(f,c) in enumerate(G.TREES)]
        elif kind=='rocks':L=[(f.__name__[2:],len(G.RC),lambda k,g,f=f:f(G.RC[k],float(g.uniform(.10,.34)))) for f in G.ROCKS]
        else:NM='daisies tulips poppies fern bulrush toadstools foxglove thrift seaholly gorse wheat samphire'.split();L=[(NM[i],len(c),lambda k,g,f=f,c=c:f(c[k])) for i,(f,c) in enumerate(G.PLANTS)]
    elif kind=='monster':
        import gforgebeasts as B;L=[(b['nm'],len(b['looks']),lambda c,g,b=b,f=None:beast(b,c,int(g.choice([1,3,10])) if f is None else f)) for b in B.BEASTS]
    elif kind=='person':import gforgefolk as F;L=[(f['nm'],len(f['looks']),lambda c,g,i=i:folk(i,c,g)) for i,f in enumerate(F.FOLK)]
    else:
        import gforgekit as I
        if kind=='fish':L=[(f.__name__[2:],len(c),lambda k,g,f=f,c=c:f(I.four(c[k]))) for f,c in I.FISH]
        else:S,k=dict(weapon=(I.WEAPONS,4),potion=(I.POTIONS,6),relic=(I.RELICS,3))[kind];L=[(f.__name__.rstrip('_'),k,lambda c,g,f=f:f(c)) for f in S]
    CACHE[kind]=L;return L
def beast(b,c,f):
    import gforgebeasts as B;b['f'](f,b['looks'][c]);return b['sc']*1.3
def stance(g):
    """ways of standing about, each of them worked out beforehand"""
    import gforgefolk as F;MV=F.MV;V3=MV.V3;k=int(g.integers(0,5));p=MV.stand(int(g.integers(0,4)))
    if k==1:p.head=(.30,.04,.06)
    elif k==2:p.head=(-.28,.02,-.08);p.twist=-.12
    elif k==3:p=MV.walk(.25)
    elif k==4:p.head=(0.,-.06,.12);p.lean=-.03
    return p
def folk(i,c,g,pose=None):
    import gforgefolk as F;n,z=F.person(i,c);r,l=F.figure(pose or stance(g),n);z*=1.34*float(g.uniform(.96,1.05));r.scale=(z,)*3;r.location=(0,0,l*z);return None
def name(kind,n):L=lib(kind);i,v=split(n,len(L));return L[i][0],v%L[i][1]
def field(px,spp):
    import gsunhomes as H;s=H.scene_(px,px,65,spp);b=H.bpy.data.objects['bounce'];b.is_shadow_catcher=True;return s
def fit_(fill=.90):
    """move the camera so that the thing, and a little of its shadow, fills the picture"""
    import numpy as np;from gsunhomes import bpy,Vector
    sc=bpy.context.scene;c=sc.camera;bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();Mi=np.array(c.matrix_world.inverted());lo,hi=np.full(2,1e9),np.full(2,-1e9)
    for o in sc.objects:
        if o.type not in('MESH','CURVE') or o.name.startswith('bounce'):continue
        e=o.evaluated_get(dg);me=e.to_mesh();P=np.zeros(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',P);P=P.reshape(-1,3);e.to_mesh_clear()
        if not len(P):continue
        P=np.column_stack([P,np.ones(len(P))])@np.array(o.matrix_world).T;P=P[P[:,2]>-.02]
        if not len(P):continue
        P=P@Mi.T;lo=np.minimum(lo,P[:,:2].min(0));hi=np.maximum(hi,P[:,:2].max(0))
    hi=hi+np.array((.12,0.))*(hi-lo).max();m=(lo+hi)/2;R=np.array(c.matrix_world)[:3,:3];c.location=Vector(np.array(c.location)+R[:,0]*m[0]+R[:,1]*m[1]);c.data.ortho_scale=float((hi-lo).max()/fill)
def make(kind,n,path):
    """one picture, saved as webp"""
    from PIL import Image;g=var(kind,n);L=lib(kind);i,v=split(n,len(L));f=L[i][2];c=v%L[i][1]
    if kind in ICON:import gforgekit as I;I.pic(lambda:f(c,g),path);q=I.frame(Image.open(path),256)
    else:
        import gsunhomes as H;s=field(384,int(os.environ.get('SPP','32')));had=set(H.bpy.data.objects);z=f(c,g);rz=dict(house=-math.pi/4+math.pi/2*(v%2),monster=(.5,-.5,.35)[v%3],person=(.32,-.32,.12)[v%3]).get(kind,0. if kind=='plant' else float(g.uniform(-.5,.5)));H.gather(had,rz,sc=z if isinstance(z,float) else 1.);fit_();s.render.filepath=path;H.bpy.ops.render.render(write_still=True);q=Image.open(path).convert('RGBA').resize((256,256),Image.LANCZOS)
    q.save(path[:-4]+'.webp',quality=88);os.remove(path)
def turns(kind,n,out):
    """what the game walks about: eight facings in a strip, and the shadows by themselves"""
    import gsunpeople as P;from sprites import spin,shade;bpy=P.bpy;L=lib(kind);i,v=split(n,len(L));c=v%L[i][1];g=var(kind,n)
    if kind=='person':
        import gforgefolk as F
        for k,ps in [(str(k),F.MV.stand(k*.5)) for k in range(0,8,2)]+[(f'w{k}',F.MV.walk(k/8)) for k in range(8)]:
            s=P.gstage(8,1,24);m,z=F.person(i,c);r,l=F.figure(ps,m);spin(r,l,8,8,1,1.34*z);s.render.filepath=f'{out}/{kind}-{n}_{k}.png';bpy.ops.render.render(write_still=True);shade(f'{out}/{kind}-{n}_{k}_s.png',8,8,150,(54,92))
    else:
        import gforgebeasts as B,creatures as CR;b=B.BEASTS[i];CR.JOB['_g']=(lambda f:b['f'](f,b['looks'][c]),12,b['sc']*1.25,1.,(100,92,50,60))
        for f in range(12):B.creature('_g',f,f'{out}/{kind}-{n}_{f}')
def stand(kind,n,out):
    import gsunhomes as H;L=lib(kind);i,v=split(n,len(L));H.one(lambda:L[i][2](v%L[i][1],var(kind,n)),f'{kind}-{n}',out,-math.pi/4+math.pi/2*(v%2) if kind=='house' else 0.,size=(900,900) if kind in('house','tree') else (560,560))
if __name__=='__main__':
    import traceback;m=A[0]
    if m=='list':
        for k in FIELD+ICON:L=lib(k);print(k,sum(x[1] for x in L),'pictures before sizes and stances repeat:',', '.join(f'{x[0]} x{x[1]}' for x in L))
    elif m in('turns','stand'):
        os.makedirs(A[1],exist_ok=True)
        for n in map(int,A[3:]):t=time.time();(turns if m=='turns' else stand)(A[2],n,A[1]);print('made',A[2],n,*name(A[2],n),round(time.time()-t,1),flush=True)
    else:
        jobs=[(x.split(':')[0],int(x.split(':')[1])) for x in A[2:]] if m=='look' else [(A[1],int(A[2])+i) for i in range(int(A[3]))];out='/tmp/gforge' if m=='look' else A[0];os.makedirs(out,exist_ok=True);bad=0
        for k,n in jobs:
            t=time.time()
            try:make(k,n,f'{out}/{k}-{n}.png');print('made',k,n,*name(k,n),f'{time.time()-t:.1f}',flush=True)
            except Exception:bad+=1;print('BAD',k,n,flush=True);traceback.print_exc(limit=-3)
        if m=='look':
            from PIL import Image;C=8;o=Image.new('RGB',(C*220,-(-len(jobs)//C)*220),(228,196,148))
            for i,(k,n) in enumerate(jobs):
                if os.path.exists(f'{out}/{k}-{n}.webp'):q=Image.open(f'{out}/{k}-{n}.webp').convert('RGBA').resize((216,216));o.paste(q,(i%C*220,i//C*220),q)
            o.save(A[1])
        sys.exit(1 if bad else 0)
