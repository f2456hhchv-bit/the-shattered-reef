import os;os.environ['REEF_SOFT']='1'
# the townsfolk of Little End. python3 folk.py look NAME... | sprites OUT NAME... | faces OUT NAME...
import sys,os;from sprites import *;import hero as HR,moves as MV,crew as W,beast as B,kit3d as K,captain as C;from crew import growth,both_,jaw,lipz,scalp,down,tash,b,M
fw=lambda sex,*a:{f'{M}{k}':v for k,v in a}
def old(sex,race='caucasian',q=1.,fat=.5):
    u=f'{M}universal-{sex}-old-averagemuscle-';return {f'{M}{race}-{sex}-old':q,f'{M}{race}-{sex}-young':1-q,u+'averageweight':1-fat,u+('maxweight' if fat>=0 else 'minweight'):abs(fat)}
cup=lambda q:{'breast/female-old-averagemuscle-averageweight-averagecup-averagefirmness':q} if 0 else {}
bun=lambda col,z=.088,y=.060,r_=.046:lambda t,A,HF,hR,hT,rot:knob(col,z,y,r_,hR,hT)
def knob(col,z,y,R,hR,hT):
    g=np.random.default_rng(3);C_=[]
    for i in range(1500):   # a bun: hair wound round itself
        u=g.uniform(0,6.283);v=g.normal(0,.55);k=np.linspace(0,1,14);a=u+k*2.6;h=np.sin(v+.5*np.sin(a*2))*R*.85;q=np.sqrt(np.maximum(0,R*R-h*h))*g.uniform(.93,1.06);C_.append(np.stack([np.cos(a)*q,y+h*.35+np.sin(a)*q*.95,C.ez+z+h],1))
    X=np.array(C_);strands('bun',(X.reshape(-1,3)@hR.T+hT).reshape(X.shape),.00022,.00016,C.NELLG_hm('bunm',col,.75) if 0 else W.NELLG['hairmat2']('bunm',col,.8))
def pulled(R,n,to=(0,.06,.095)):   # combed flat to the head, back to where the bun is
    d=np.array([to[0],to[1],C.ez+to[2]])-R;d/=np.linalg.norm(d,axis=1)[:,None]+1e-6;n=n/np.linalg.norm(n,axis=1)[:,None];t=d-n*(d*n).sum(1)[:,None];t/=np.linalg.norm(t,axis=1)[:,None]+1e-6;return t-n*.42
low=lambda x,y,z:((z>np.interp(y,[-.145,-.105,-.075,-.045,-.01,.04],[.046,.040,.022,.002,-.030,-.065]))&~((np.abs(x)>.079)&(z<.014)&(y<-.005)))*1.
swept=lambda col,n=34000,sd=73,L=.10:growth(n,low,pulled,lambda x,y,z:L+0*x,sd,0,r=.00013,name='swept',col=col,grey=.85,curl=.06)
def bighat(ez):
    root=link(bpy.data.objects.new('hatroot',None));b0=set(bpy.data.objects);f=NT('felt3');f.set(Base_Color=f.mix(f.noise(30,8),(.030,.050,.110),(.085,.130,.260)),Roughness=.85,Sheen_Weight=.5,Normal=f.bump(f.noise(160,4),.003,.7));B.lathe('bh',[(.001,.118),(.045,.114),(.078,.094),(.095,.055),(.099,.010),(.108,.002),(.155,-.006),(.200,.006),(.208,.014),(.203,.016),(.155,.004),(.105,.008)],f.m,80,.08,(0,.0,.010),1,1.10);B.lathe('bhb',[(.101,.010),(.104,.014),(.101,.036),(.098,.038)],B.Kflat((.030,.040,.075),.5),60,0,(0,0,.010),0,1.10)
    for o in set(bpy.data.objects)-b0:o.parent=root
    return root
def bobble(ez):
    root=link(bpy.data.objects.new('hatroot',None));b0=set(bpy.data.objects);B.beanie((.060,.085,.110),(.20,.27,.33),.020,.096,True,.004,1.17)
    for o in set(bpy.data.objects)-b0:o.parent=root
    return root
CY=lambda a,b:(a,b)
_K={k[8:-6] for k in H._t.files};LADY={k:v for k,v in {'forehead/forehead-scale-vert-decr':.55,'forehead/forehead-trans-backward':.2,'nose/nose-scale-horiz-decr':.35,'nose/nose-scale-vert-decr':.25,'nose/nose-volume-decr':.35,'chin/chin-width-decr':.45,'chin/chin-height-decr':.35,'chin/chin-prominent-decr':.2,'neck/neck-scale-horiz-decr':.5,'eyes/l-eye-scale-incr':.45,'eyes/r-eye-scale-incr':.45,'mouth/mouth-scale-horiz-decr':.2,'mouth/mouth-lowerlip-volume-incr':.3,'torso/torso-scale-horiz-decr':.8,'torso/torso-vshape-decr':.8,'measure/measure-shoulder-dist-decr':.9,'armslegs/l-upperarm-scale-horiz-decr':.6,'armslegs/r-upperarm-scale-horiz-decr':.6}.items() if k in _K};print('lady',len(LADY))
W.CREW|=dict(
 nan=dict(face=H.add({M+'caucasian-female-old':1.,M+'universal-female-old-minmuscle-minweight':.5,M+'universal-female-old-minmuscle-averageweight':.5},LADY,{'head/head-age-incr':.25,'head/head-round':.45},b('cheek/#-cheek-volume-incr',.45)),hat=W.bare,tone=(1.02,.90,.86),haircol=((.62,.60,.56),.95),browcol=(.45,.43,.40),hair=False,cloth=dict(coat=((.060,.020,.070),(.170,.065,.185)),scarf=((.45,.42,.34),(.72,.68,.58))),cut=dict(open=-1.),extra=both_(swept((.60,.58,.54),L=.085),bun((.62,.60,.56),.092,.070,.050)),
   look=dict(skirt=.84,gap=.015,flare=1.9,dress=True,leg=((.05,.02,.06),(.12,.05,.13))),sc=1.12,mood={'mouth-corner-puller':.55}),
 crump=dict(face=H.add(old('male','caucasian',.7,1.),{'head/head-fat-incr':.45,'head/head-round':.25,'nose/nose-scale-horiz-incr':.5,'nose/nose-volume-incr':.4,'head/head-scale-horiz-incr':.5,'head/head-scale-vert-incr':.4},b('cheek/#-cheek-volume-incr',.5)),hat=W.bare,tone=(1.06,.88,.80),haircol=((.11,.060,.030),.2),browcol=(.10,.055,.028),hair=False,cloth=dict(coat=((.085,.032,.014),(.240,.095,.044)),scarf=((.20,.15,.09),(.42,.33,.22))),extra=growth(9000,lambda x,y,z:lipz(x,y,z),tash,lambda x,y,z:.050+0*x,82,160,r=.00013,name='ctash',col=(.10,.050,.022),grey=.15,curl=.25),
   look=dict(skirt=.30,gap=.20,leg=((.030,.022,.016),(.095,.070,.050)),boot=((.022,.013,.008),(.085,.050,.028)),apron=((.26,.21,.14),(.52,.44,.31))),sc=1.32,wide=1.16,hold='hammer',mood={'mouth-compression':.3}),
 pike=dict(face=H.add(old('male','caucasian',.3,0.),{}),beast='pike',hz=1.28,hat=W.bare,tone=(.20,.42,.10),hair=False,cloth=dict(coat=((.060,.085,.110),(.175,.235,.290)),scarf=((.20,.18,.12),(.42,.38,.27))),look=dict(skirt=.30,leg=((.035,.028,.022),(.11,.085,.062)),boot=((.035,.022,.013),(.13,.080,.045)),apron=((.34,.30,.22),(.60,.54,.41))),sc=1.30),
 herdwick=dict(face=H.add(old('male','caucasian',.3,.3),{}),beast='herdwick',hz=1.22,hat=W.bare,tone=(.34,.27,.24),hair=False,cloth=dict(coat=((.022,.040,.105),(.075,.125,.270)),scarf=((.34,.30,.22),(.60,.54,.41))),look=dict(skirt=.32,leg=((.30,.28,.24),(.62,.58,.50)),boot=((.010,.009,.009),(.045,.040,.038)),apron=((.34,.30,.22),(.60,.54,.41))),sc=1.24),
 dot=dict(face=H.add({M+'african-female-old':.8,M+'african-female-young':.2,M+'universal-female-old-averagemuscle-averageweight':1.},{'head/head-age-incr':.1,'head/head-scale-horiz-incr':.5,'head/head-scale-vert-incr':.4},b('cheek/#-cheek-bones-incr',.5)),hat=W.wrapcloth,tone=(.44,.30,.23),haircol=((.45,.43,.41),.9),browcol=(.30,.28,.27),hair=True,cloth=dict(coat=((.032,.038,.050),(.115,.130,.160)),scarf=((.38,.33,.25),(.66,.60,.47)),windm=((.16,.030,.020),(.38,.085,.055))),look=dict(skirt=.28,leg=((.085,.034,.016),(.235,.100,.050))),sc=1.25,hold='cutlass'),
 bassett=dict(face=H.add(old('male','caucasian',.3,.4),{}),beast='bassett',hz=1.24,hat=W.bare,tone=(.95,.80,.66),hair=False,cloth=dict(coat=((.028,.050,.018),(.095,.140,.050)),scarf=((.30,.16,.02),(.62,.37,.06))),look=dict(skirt=.34,leg=((.045,.032,.022),(.14,.10,.07))),sc=1.20),
 hollis=dict(face=H.add(old('male','caucasian',1.,-.0),{'head/head-age-incr':.2,'chin/chin-prominent-incr':.3,'head/head-scale-horiz-incr':.45,'head/head-scale-vert-incr':.4},b('cheek/#-cheek-bones-incr',.4),b('cheek/#-cheek-volume-decr',.5)),hat=bobble,tone=(1.04,.87,.80),haircol=((.55,.52,.48),.95),browcol=(.42,.40,.37),hair=False,cloth=dict(coat=((.055,.080,.105),(.165,.225,.280)),scarf=((.34,.30,.22),(.62,.56,.43))),extra=both_(growth(9000,scalp,down,lambda x,y,z:.045+0*x,83,200,r=.00012,name='hfringe',col=(.55,.52,.48),grey=.9,curl=.3),growth(7000,jaw,down,lambda x,y,z:.010+0*x,84,0,r=.00010,name='hstub',col=(.55,.52,.48),grey=.9,curl=.5)),look=dict(skirt=.33,leg=((.045,.055,.070),(.13,.155,.185))),sc=1.16,hold='lantern'),
 tuppence=dict(face=H.add(old('female','caucasian',.3,0.),{}),beast='tuppence',hz=1.18,hat=W.bare,tone=(.30,.13,.30),hair=False,cloth=dict(coat=((.055,.075,.105),(.155,.205,.275)),scarf=((.055,.075,.105),(.155,.205,.275))),cut=dict(open=-1.),look=dict(skirt=.84,gap=.015,flare=1.5,dress=True),sc=1.00),
 clinker=dict(face=H.add(old('male','caucasian',.3,.2),{}),beast='clinker',hz=1.20,hat=W.bare,tone=(1.10,.40,.14),hair=False,cloth=dict(coat=((.28,.15,.040),(.55,.34,.105)),scarf=((.28,.15,.040),(.55,.34,.105))),look=dict(skirt=.16,leg=((.045,.032,.024),(.13,.095,.070)),boot=((.025,.018,.013),(.090,.062,.042)),apron=((.38,.34,.26),(.66,.60,.47))),sc=1.12,hold='hammer',tail=((.56,.165,.030),)),
 hattersley=dict(face=H.add({M+'caucasian-female-old':.7,M+'caucasian-female-young':.3,M+'universal-female-old-minmuscle-minweight':.4,M+'universal-female-old-minmuscle-averageweight':.6},LADY,{'head/head-oval':.3,'head/head-scale-horiz-incr':.45,'head/head-scale-vert-incr':.4},b('cheek/#-cheek-bones-incr',.6)),hat=bighat,tone=(.84,.64,.52),haircol=((.60,.57,.53),.92),browcol=(.45,.42,.39),hair=False,cloth=dict(coat=((.022,.040,.105),(.075,.125,.270)),scarf=((.30,.16,.02),(.62,.37,.06))),extra=growth(34000,lambda x,y,z:((z>np.interp(y,[-.145,-.105,-.075,-.045,-.01,.04],[.060,.050,.010,-.020,-.035,-.060]))&~((np.abs(x)>.085)&(z<.0)&(y<-.005)))*1.,lambda R,n:n*.7+np.stack([np.sign(R[:,0])*.30,.25+0*n[:,1],-1.+0*n[:,2]],1),lambda x,y,z:.12+.05*np.clip((.06-z)/.10,0,1),72,300,r=.00016,name='hatbob',col=(.60,.57,.53),grey=.85,curl=.5),look=dict(skirt=.34,leg=((.045,.032,.022),(.14,.10,.07))),sc=1.27,hold='lantern'),
)
def greyknit(ez):
    root=link(bpy.data.objects.new('hatroot',None));b0=set(bpy.data.objects);B.beanie((.030,.034,.034),(.100,.110,.108),.022,.096,False,.004,1.17)
    for o in set(bpy.data.objects)-b0:o.parent=root
    return root
def weed(t,r):   # what the sea has hung on him
    g=np.random.default_rng(8);R_,T_=r.G['spine01'];C_=[]
    for i in range(70):
        a=g.uniform(0,6.283);x,y=math.sin(a)*.135,-.02-math.cos(a)*.085;L=g.uniform(.12,.42);q=np.linspace(0,1,10);C_.append(np.stack([x*(1+.35*q**.6)+.012*np.sin(q*8+a*3),y*(1+.75*q**.6)+.012*np.cos(q*7+a*5),.445-.02*q**.5-L*q**1.3],1))
    X=np.array(C_);m=NT('weedm');hi=m.n('HairInfo');m.set(Base_Color=m.mix(hi.outputs['Random'],(.020,.032,.010),(.085,.105,.030)),Roughness=.22);strands('weed',(X.reshape(-1,3)@R_.T+T_).reshape(X.shape),.0095,.0045,m.m)
W.CREW['drowned']=dict(face=H.add({M+'caucasian-male-old':.9,M+'caucasian-male-young':.1,M+'universal-male-old-averagemuscle-minweight':1.},{'head/head-scale-horiz-incr':.4,'head/head-scale-vert-incr':.4},b('cheek/#-cheek-bones-incr',1.),b('cheek/#-cheek-volume-decr',1.),b('eyes/#-eye-bag-incr',.8)),hat=greyknit,tone=(.30,.47,.27),haircol=((.030,.040,.022),.25),browcol=(.02,.03,.015),hair=True,cloth=dict(coat=((.030,.045,.052),(.105,.140,.150)),scarf=((.060,.070,.045),(.17,.18,.12))),look=dict(skirt=.27,shirt=((.10,.11,.075),(.27,.28,.20)),leg=((.030,.024,.017),(.090,.070,.048)),boot=((.018,.015,.011),(.060,.048,.034))),sc=1.25,mood={'mouth-open':.45,'mouth-depression':.4},extra2=weed)
def dpose(f):
    if f<8 or f>17:
        ph=f/8 if f<8 else (f-17.5)/8;p=MV.walk(ph);S=math.sin(ph*6.283);p.lean=.16;p.head=(.10*S,.16,.10*S);p.R=('grip',V3(-.285,-.12-.05*S,.02),(-.10,-.62,-.78));p.tool='cutlass';p.L=('free',V3(.17,-.34-.04*S,.34+.03*S),(-.2,-1.,.15),(0,-.2,-1.),(.35,.55,.5));return p
    if f<10:p=standing('drowned',(f-8)*4);p.lean=.14;p.head=(.06*(f-8.5),.18,.10);p.R=('grip',V3(-.285,-.12,.03),(-.10,-.60,-.80));p.tool='cutlass';return p
    return MV.slash(min(9,int((f-10)*1.29)))
def hammer(T):MV.rod_(T,(0,0,-.16),(0,0,.24),.017,MV.ash());b=K.Lot(1);M_=np.stack([T([(1,0,0)])[0]-T([(0,0,0)])[0],T([(0,1,0)])[0]-T([(0,0,0)])[0],T([(0,0,1)])[0]-T([(0,0,0)])[0]],1);b.box(T([(0,0,.25)])[0],(.036,.085,.036),M_);b.done('hh',MV.iron_(),.008)
def lantern(T):
    o=T([(0,0,0)])[0];ir=K.Lot(2);f=lambda x,y,z:o+V3(x,y,z)
    for a in range(6):q=a/6*6.283;ir.pole(f(math.cos(q)*.052,math.sin(q)*.052,-.235),f(math.cos(q)*.052,math.sin(q)*.052,-.115),.006,k=5)
    ir.pole(f(0,0,-.255),f(0,0,-.235),.066,.066,12);ir.pole(f(0,0,-.115),f(0,0,-.075),.066,.018,12);t=np.linspace(0,3.14,12);tube('hd',np.array([f(math.cos(x)*.045,0,-.085+math.sin(x)*.085) for x in t]),.0055,K.iron((.30,.22,.10),.4));ir.done('lan',K.iron((.30,.22,.10),.4),0);cylm('gl',f(0,0,-.225),f(0,0,-.120),.038,K.light_((1,.58,.16),7.),12);K.bulb(f(0,-.08,-.17),2.5,(1,.55,.18),.05)
V3=MV.V3;MV.TOOLS|=dict(hammer=hammer,lantern=lantern,cutlass=MV.sword)
def standing(who,k):
    """quiet breathing, eight pictures to a breath"""
    w=W.CREW[who];br=math.sin(k*math.pi/4);h=w.get('hold');a=lambda g:('free',V3(g*(.236+.004*br+(.05 if w.get('wide') else 0)),-.05,.030+.008*br),(-g*.06,-.30,-1.),(-g,-.12,0.),(.55,.70,.5),(g*(.45 if not w.get('wide') else .58),.55,.15))
    R=a(-1)
    if h=='hammer':R=('grip',V3(-.285,-.13,.02+.008*br),(.10,-.45,-.92))
    if h=='cutlass':R=('grip',V3(-.285,-.12,.03+.008*br),(-.10,-.55,-.84))
    if h=='lantern':R=('grip',V3(-.27,-.23,.16+.010*br),(.1,-1.,.05))
    sw=.05*math.sin(k*math.pi/4);p=MV.Pose(*(((-.02,.03,.02),(.02,.03,.02)) if w.get('look',{}).get('dress') else ((-.06,.06,.015),(.04,.04,.015))),.02+.012*br,0.,R,a(1),(sw,.06,0.),0.,wind=.08+.05*br,tool=h);p.blink=k==6;return p
def friendly(w):
    """bigger heads, open eyes and a kinder mouth, so a face reads at the size of a thumbnail. And a hat that sits down on the head"""
    if w.get('kind'):return
    w['kind']=1
    if w.get('beast'):return
    w['face']=H.add(w['face'],{'head/head-scale-horiz-incr':.40,'head/head-scale-vert-incr':.34,'head/head-scale-depth-incr':.45,'eyes/l-eye-scale-incr':.75,'eyes/r-eye-scale-incr':.75,'eyes/l-eye-height2-incr':.45,'eyes/r-eye-height2-incr':.45,'measure/measure-shoulder-dist-decr':.45});m=dict(w.get('mood',{}))
    if not any('depression' in k or 'open' in k for k in m):m['mouth-corner-puller']=max(.55,m.get('mouth-corner-puller',0));m.pop('mouth-compression',None)
    w['mood']=m;h=w['hat']
    if h is not W.bare:
        dz,sc=w.get('seat',(-.022,1.10))
        def sat(ez):
            r=h(ez)
            for o in r.children:o.location=Vector((o.location.x*sc,o.location.y*sc+.004,o.location.z*sc+dz));o.scale=tuple(x*sc for x in o.scale)
            return r
        w['hat']=sat
def dress_up(who,pose,blink=False):
    w=W.CREW[who];friendly(w);U=H.U;w['face0']=w.get('face0',w['face']);r0=C.captain;keep={}
    def cap_(t,A):A['face']=lambda tt:H.add({U+'eye-left-closure':1.,U+'eye-right-closure':1.} if blink else {U+'eye-left-closure':-.10,U+'eye-right-closure':-.10},{U+k:v for k,v in w.get('mood',{}).items()});q=r0(t,A);keep['q']=q;return q
    HR.C.captain=cap_;before=set(bpy.data.objects);root,lift=HR.hero(0,1,who,pose=pose);HR.C.captain=r0;r,Q,Hm=keep['q'];lk=w.get('look',{});new=lambda:[o for o in bpy.data.objects if o not in before]
    def child(bf,m=None):
        for o in [o for o in bpy.data.objects if o not in bf and o.parent is None and o is not root]:
            o.parent=root
            if m is not None:o.matrix_parent_inverse=m.copy()
    if w.get('beast'):
        for o in new():   # off with the human head
            n=o.name.split('.')[0]
            if n in('eye','lash','brows','lashes','tear','peach','fuzz','teeth','tongue') or n.startswith(('eye','lash','brow','tear','fuzz','peach','cornea')):bpy.data.objects.remove(o);continue
            if n=='nell':
                ids=np.array(o['ids']);bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[q for q in bm.verts if C.P0[ids[q.index]][2]>C.NZ+.02],context='VERTS');bm.to_mesh(o.data);bm.free()
        bf=set(bpy.data.objects);B.HEAD[w['beast']](blink);z=w.get('hz',1.2);m=Hm@Matrix.Translation(Vector((0,-.045,C.ez-.015+.10*(z-1))))@Matrix.Scale(z,4);child(bf,m)
    Rc,Tc=r.G['spine05'];body=lambda X:(np.asarray(X,float).reshape(-1,3)@Rc.T+Tc).reshape(np.shape(X));bf=set(bpy.data.objects)
    if lk.get('apron'):   # tied on over everything, and hung from the neck
        from scipy.ndimage import gaussian_filter as gf,minimum_filter as mf
        bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();Ri=Rc.T;bvs=[]
        for o in new():
            if o.type=='MESH' and o.name.split('.')[0] in('coat','skirt','belt','shirt2'):e=o.evaluated_get(dg);me=e.to_mesh();V_=np.array([q.co[:] for q in me.vertices]);bvs.append(BVHTree.FromPolygons((((V_-Tc)@Rc)).tolist(),[f.vertices[:] for f in me.polygons]));e.to_mesh_clear()
        Zs=np.linspace(.27,-.34,34);U_=np.linspace(-1,1,30);Xg=np.zeros((34,30));Yg=np.full((34,30),-.10)
        for a_,z in enumerate(Zs):
            hw=.088+.075*min(1,max(0,(.20-z)/.10))
            for b_,u_ in enumerate(U_):
                Xg[a_,b_]=u_*hw;y=[h[0][1] for bv in bvs for h in [bv.ray_cast(Vector((u_*hw,-1.5,z)),Vector((0,1,0)))] if h[0] is not None and h[0][1]<.02];Yg[a_,b_]=min(y) if y else -.12
        Yg=gf(mf(Yg,(3,3)),(1.6,1.6));Yg=np.minimum.accumulate(Yg,0)*.75+Yg*.25-.016;f=np.sin(Xg*55)*.006*np.clip((.05-Zs)/.3,0,1)[:,None];G=np.stack([Xg,Yg+f,np.broadcast_to(Zs[:,None],Xg.shape)],-1);m=C.clothm('apr',*lk['apron'],1100,.1,.6);o=grid('apron',body(G),m,False,1,.006);C.rest(o,G.reshape(-1,3))
        for sg in(-1,1):tube('strap',body(np.array([(sg*.075,G[0,0,1],.27),(sg*.072,G[0,0,1]+.01,.36),(sg*.070,-.085,.43)])),.008,m)
    if w.get('tail'):
        u=np.linspace(0,1,24);P=body(np.stack([.05*np.sin(u*3),.10+.34*u,-.02-.34*u+.30*u**2.2],1));th=np.linspace(0,6.283,18,endpoint=False);X=np.array([[p+V3(math.cos(a)*(.050*(1-k)+.004),0,math.sin(a)*(.052+.055*math.sin(min(1,k*1.5)*3.14))*(1-k*.72)) for a in th] for p,k in zip(P,u)]);m=NT('tl');m.set(Base_Color=w['tail'][0],Roughness=.28,Coat_Weight=.5,Subsurface_Weight=.2,Subsurface_Scale=.01);grid('tail',X,m.m,True,1)
    if w.get('extra2'):w['extra2'](0,r)
    child(bf);return root,lift
NAMES='nan crump pike herdwick dot bassett hollis tuppence clinker hattersley'.split()
def sprite(who,k,path,n=8,cols=8):
    s=stage(cols,-(-n//cols),16);p=standing(who,k);root,l=dress_up(who,p,p.blink);w=W.CREW[who];c=spin(root,l,n,cols,-(-n//cols),w['sc']);wd=w.get('wide',1.);root.scale=(w['sc']*wd,w['sc']*wd,w['sc']);shoot(path);shade(path[:-4]+'_s.png',n,cols,150,(54,92))
def face(who,blink,path,px=300):
    W.NELLG['P0']=W.NELLG['P0']
    w=W.CREW[who] if who!='captain' else W.CREW['hero'];s=scene(px,px,36);s.render.film_transparent=True;p=standing(who if who!='captain' else 'hero',0);p.R=('free',V3(-.27,-.04,.035),(-.05,-.25,-1.),(1,-.12,0.));p.tool=None;p.head=(.0,-.02,0.);root,l=dress_up(who if who!='captain' else 'hero',p,blink);wd=w.get('wide',1.)**.6;root.scale=(wd,wd,1.);ez=C.ez;be=w.get('beast');hz=w.get('hz',1.)
    wo=bpy.data.worlds.new('w');s.world=wo;wo.use_nodes=True;wo.node_tree.nodes['Background'].inputs[0].default_value=(.34,.44,.60,1);wo.node_tree.nodes['Background'].inputs[1].default_value=.55
    area((-.9,-1.5,ez+.8),(0,-.05,ez),34,.5,(1.,.84,.66));area((1.2,-.9,ez+.1),(0,-.05,ez),7,.8,(.60,.76,1.));area((.8,1.0,ez+.7),(0,0,ez),38,.5,(.62,.78,1.));area((-.8,.9,ez+.4),(0,0,ez),16,.4,(1.,.70,.42));d=3.0;f=.60 if not be else .80*hz/1.2
    f*=1.12 if who in('suet','hattersley','herdwick','bassett','cupping','loveday') else 1.;up=dict(suet=.05,cupping=.095,loveday=.045,skerry=.02,wick=.02,broad1=.02,broad2=.02,bassett=.085,herdwick=.03,hattersley=.03,tuppence=.05,hollis=.03).get(who,-.005);camera((-.30,-d,ez+.10),(0,-.03,ez-.055+up),36/f*d/1.0*.98 if 0 else 50,2.8,d,0);c=bpy.context.scene.camera;c.data.type='ORTHO';c.data.ortho_scale=f;c.data.dof.use_dof=False;s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.25;s.render.image_settings.color_mode='RGBA';shoot(path)
if __name__=='__main__':
    a=sys.argv;from PIL import Image
    if a[1]=='look':
        R=[]
        for w in a[2:]:
            t=time.time();face(w,False,f'/tmp/f_{w}.png');sprite(w,0,f'/tmp/s_{w}.png');print(w,round(time.time()-t,1),flush=True)
            g=lambda p,bg:(lambda q:q[...,:3]*(q[...,3:]/255.)+np.array(bg)*(1-q[...,3:]/255.))(np.asarray(Image.open(p).convert('RGBA')).astype(float));f=g(f'/tmp/f_{w}.png',(38,58,70));sp=g(f'/tmp/s_{w}.png',(62,72,36));q=np.zeros((384,384+588,3));q[:,:384]=f;q[:196,384:]=sp[:,:588];q[196:384,384:]=sp[:188,588:588+588];R.append(q)
        Image.fromarray(np.concatenate(R).clip(0,255).astype('u1')).save('/tmp/folk.png')
    elif a[1]=='drowned':
        os.makedirs(a[2],exist_ok=True)
        for f in map(int,a[3:] or range(18)):
            pth=f'{a[2]}/drowned_{f}.png'
            if os.path.exists(pth[:-4]+'_s.png') and not a[3:]:continue
            t=time.time();s=stage(8,2,14);root,l=dress_up('drowned',dpose(f));spin(root,l,16,8,2,1.25);shoot(pth);shade(pth[:-4]+'_s.png',16,8,150,(54,92));print('drowned',f,round(time.time()-t,1),flush=True)
    else:
        os.makedirs(a[2],exist_ok=True)
        for w in a[3:] or NAMES+(['captain'] if a[1]=='faces' else []):
            for k in range(8 if a[1]=='sprites' else 2):
                f=f'{a[2]}/{w}_{k}.png'
                if os.path.exists(f) and (a[1]!='sprites' or os.path.exists(f[:-4]+'_s.png')):continue
                if a[1]=='sprites' and k in(3,4,7):   # the breath out is the breath in, backwards
                    import shutil
                    for e in('.png','_s.png'):shutil.copy(f"{a[2]}/{w}_{ {3:1,4:0,7:5}[k]}{e}",f[:-4]+e)
                    continue
                t=time.time();sprite(w,k,f) if a[1]=='sprites' else face(w,k==1,f);print(w,k,round(time.time()-t,1),flush=True)
