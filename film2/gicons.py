# every icon in the new paint and light: python3 gicons.py OUT name ...   (gicons.py look name ... makes /tmp/icl.png)
import sys,os,time;A=sys.argv[1:];sys.argv=['x'];import icons3d as I
for m in('icons3d_b','icons3d_c','icons3d_d','icons3d_e','icons3d_f'):__import__(m)
from icons3d import *;from gland import paint_up;import traceback
import gprops as GP
def TT(ang,S=1.,z0=-.06):
    c,t=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    def T(P):P=np.asarray(P,float);x,y,z=P[...,1]*S,P[...,0]*S*1.15,(P[...,2]+z0)*S;return np.stack([x*c+z*t,-y,-x*t+z*c],-1)
    return T
GR=dict(old=((.50,.24,.09),(.86,.50,.22)),iron=((.24,.28,.36),(.50,.56,.66)),steel=((.42,.54,.72),(.78,.86,.98)),sky=((.20,.55,.95),(.66,.92,1.)))
def tool_(f,g,ang,**k):
    def go():
        o=GP.ST;GP.ST=lambda:mt(*GR[g],4.,.14,coat=1.,emit=.35 if g=='sky' else 0.);f(TT(ang,**k));GP.ST=o
        for m in bpy.data.materials:m['own']=1
    return go
for n,g in(('axe','old'),('iaxe','iron'),('saxe','steel'),('kaxe','sky')):J[n]=tool_(GP.axe,g,38)
for n,g in(('pick','old'),('ipick','iron'),('spick','steel'),('kpick','sky')):J[n]=tool_(GP.pick,g,38)
for n,g in(('sword','old'),('isword','iron'),('ssword','steel')):J[n]=tool_(GP.sword,g,40,z0=0.)
J['knife']=tool_(GP.knife,'steel',40)
def sock():
    """the thunder whelk: a fat curled shell with a storm in it"""
    from gloss import limb,orb
    a=lin(0,1,150);th=a*4.6*2*pi;R=.030+.46*a**1.35;cx=np.stack([R*.62*np.cos(th),-R*.55*np.sin(th),.78-1.02*a**1.05],1);r=.045+.36*a**1.25
    c,t=math.cos(.55),math.sin(.55);T=lambda P:np.stack([P[:,0]*c+P[:,2]*t,P[:,1],-P[:,0]*t+P[:,2]*c],1)
    m=NT('whelk');P=m.obj();at=m.n('Attribute');at.attribute_name='st';k=at.outputs['Fac'];m.set(Base_Color=m.mix(m.ramp(k,.46,.54),(.98,.92,.80),(.05,.50,.72)),Roughness=.16,Coat_Weight=1.,Coat_Roughness=.05,Subsurface_Weight=.15,Subsurface_Scale=.05)
    o=limb('wh',T(cx),r,m.m,36);n=len(o.data.vertices);q=o.data.attributes.new('st','FLOAT','POINT');q.data.foreach_set('value',np.repeat((np.sin(th*3.)*.5+.5),36)[:n].astype('f4')) if n==150*36 else None
    E=T(cx)[-1];orb(tuple(E+V(-.06,-.26,-.10)),.30,mt((.95,.36,.34),(1.,.60,.50),4.,.12,coat=1.),(1.05,.50,1.15));orb(tuple(E+V(-.06,-.40,-.12)),.19,mt((.42,.06,.14),rough=.3),(1.05,.35,1.2))
    lp=[E+V(-.06+.34*math.cos(u),-.30,-.10+.37*math.sin(u)) for u in lin(0,2*pi,40)[:-1]];tube('lip',np.array(lp),.062,mt((1.,.95,.84),rough=.18,coat=1.),True);orb(tuple(T(cx)[0]+V(0,0,.02)),.07,mt((.90,.50,.04),(1.,.76,.14),4.,.15,coat=1.))
    y=mt((1.,.74,.05),(1.,.88,.25),4.,.2,coat=.8,emit=.9)
    for x,z,s,f in((.66,.56,.34,1),(.78,-.02,.24,-1)):pts=[(-.10,.50),(.30,.50),(.08,.12),(.34,.12),(-.20,-.56),(-.04,-.06),(-.28,-.06)];n_=len(pts);V_=[(x+f*a*s*1.2,-.3-d,z+b*s*1.2) for d in(0,.12) for a,b in pts];mesh('bolt',V_,[list(range(n_))[::-1],list(range(n_,2*n_))]+[[i,(i+1)%n_,n_+(i+1)%n_,n_+i] for i in range(n_)],y,False)
    for m_ in bpy.data.materials:m_['own']=1
J['sock']=sock
def take_(n,path):
    K._M.clear();sc=studio();w=sc.world.node_tree.nodes['Background'];w.inputs[0].default_value=(.50,.47,.46,1);w.inputs[1].default_value=.62;had=set(bpy.data.materials);J[n]()
    for m in list(bpy.data.materials):
        if not m.use_nodes or m.get('own'):continue
        for p in [q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED']:
            met=p.inputs['Metallic'].default_value;b=p.inputs['Base Color'];t=m.node_tree
            if not p.inputs['Emission Strength'].is_linked and p.inputs['Emission Strength'].default_value>1.5:continue
            if b.is_linked:h=t.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=1.38;h.inputs['Value'].default_value=1.55 if met<.5 else 1.25;fr=b.links[0].from_socket;t.links.new(fr,h.inputs['Color']);t.links.new(h.outputs[0],b)
            else:c=np.array(b.default_value[:3]);g=c.mean();b.default_value=(*np.clip((g+(c-g)*1.38)*(1.55 if met<.5 else 1.25),0,.95),1)
            r=p.inputs['Roughness']
            if r.is_linked:t.links.remove(r.links[0]);r.default_value=.3
            r.default_value=min(r.default_value,.36);p.inputs['Coat Weight'].default_value=max(.65,p.inputs['Coat Weight'].default_value);p.inputs['Coat Roughness'].default_value=.08
    fit();s=bpy.context.scene;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=.20;s.render.filepath=path;bpy.ops.render.render(write_still=True)
look=A[0]=='look';out='/tmp/icl' if look else A[0];os.makedirs(out,exist_ok=True);N=A[1:] or list(J)
for n in N:
    t=time.time()
    try:take_(n,f'{out}/{n}.png');print('did',n,round(time.time()-t,1),flush=True)
    except Exception:print('BAD',n);traceback.print_exc(limit=-2)
if look:
    C=8;o=Image.new('RGB',(C*200,-(-len(N)//C)*200),(36,110,190))
    for i,n in enumerate(N):
        if os.path.exists(f'{out}/{n}.png'):q=frame(Image.open(f'{out}/{n}.png')).resize((196,196),Image.LANCZOS);o.paste(q,(i%C*200,i//C*200),q)
    o.save('/tmp/icl.png')
