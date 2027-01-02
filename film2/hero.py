# the player, whole, for the game: real body, real cloth, walking. hero(t) poses and dresses; phase runs 0 to 1 over two steps
import sys;from world2d import *;import crew as W
CUTS=dict(NELL=None)
W.CREW['hero']=dict(face=H.NELL|{'head/head-age-incr':.0,'head/head-scale-horiz-incr':.55,'head/head-scale-vert-incr':.45,'head/head-scale-depth-incr':.5},hat=W.bare,haircol=((.115,.026,.009),.0),hair=False,cut=dict(open=.9),cloth=dict(coat=((.046,.013,.008),(.140,.042,.022)),scarf=((.30,.13,.018),(.60,.31,.055)),shirt=((.30,.25,.17),(.58,.50,.37))),
  extra=W.growth(42000,W.scalp,lambda R,n:n*1.05+np.stack([np.sign(R[:,0])*.35,.30+0*n[:,1],-.95+0*n[:,2]],1),lambda x,y,z:.085+.085*np.clip((.06-z)/.10,0,1),63,420,r=.00016,name='herohair',col=(.115,.026,.009),grey=.0,curl=1.9))
def walk(ph,amp=1.):
    """leg and arm angles for a phase of the stride"""
    def f(r,t):
        for sd,o in(('L',0.),('R',.5)):
            q=(ph+o)%1.;s=math.sin(q*6.283);c=math.cos(q*6.283);hip=-.50*s*amp;lift=max(0,c)**1.3;knee=(.12+.95*lift)*amp+.02;foot=(-.16*s-.30*max(0,-math.sin(q*6.283))*(c>-.3))*amp
            r.turn('upperleg01.'+sd,rig.rot((1,0,0),hip-.25*lift*amp));r.turn('lowerleg01.'+sd,rig.rot((1,0,0),knee));r.turn('foot.'+sd,rig.rot((1,0,0),-foot*.6))
            sg=1 if sd=='L' else -1;sw=s*amp
            # hands hang by the hips and swing against the legs
            r.arm(sd,(sg*(.265+.02*abs(sw)),-.035+.215*sw,.035+.075*max(0,-sw)+.02*abs(sw)),(sg*.62,.42,.20));r.hand(sd,(sg*.05,-.30+.25*sw,-1.),(-sg*1.,-.12,.0),(.45,.55,.40),.5)
        r.turn('spine05',rig.rot((0,0,1),.10*math.sin(ph*6.283)*amp));r.turn('spine02',rig.rot((0,0,1),-.16*math.sin(ph*6.283)*amp))
    return f
def hero(ph,amp=1.,who='hero',t=0.,pose=None):
    W.become(who);LK=dict(shirt=((.30,.25,.17),(.58,.50,.37)),leg=((.018,.025,.042),(.058,.076,.112)),boot=None,skirt=.335,gap=.24,flare=1.,dress=False,belt=True,bare=False)|W.CREW[who].get('look',{});A=dict(head=lambda tt:(0.,.06,0.),lean=lambda tt:.05*amp,grip=lambda tt:(None,None,None),gaze=lambda tt:(0,0),wind=lambda tt:.3*amp+.15*math.sin(ph*12.57),face=lambda tt:{},body=walk(ph,amp) if pose is None else pose)
    if pose is not None:A|=dict(head=lambda tt:pose.head,lean=lambda tt:pose.lean,wind=lambda tt:pose.wind,still=True)
    before=set(bpy.data.objects);r,Q,Hm=C.captain(t,A);W.strip('strap','bk','bk2','cbraid','cb','glove','cuff');[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('shirt')];lin=C.clothm('shirt',*LK['shirt'],1900,.1,.2);J=rig.ORDER;wt=lambda *n:sum(rig.WT[:,J.index(b)] for b in J if b.startswith(n));leg=wt('upperleg','lowerleg','foot','toe','pelvis');low=wt('lowerleg02','foot','toe');lo1=wt('lowerleg01');P0=C.P0;v=C.back(Q)
    hnd=wt('wrist','finger','metacarpal')
    def skinless(nm,cut):
        for o in list(bpy.data.objects):
            if o.name.split('.')[0]==nm and o not in before:
                ids=np.array(o['ids']);k=cut(ids,P0[ids]);bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[w for w in bm.verts if k[w.index]],context='VERTS');bm.to_mesh(o.data);bm.free()
    def shell(name,off,keep,m,sub=2,thick=0):
        o=H.part(name,v,['body']);ids=np.array(o['ids']);C.rest(o,P0[ids]);bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();k=keep(ids,P0[ids]);bm.normal_update()
        for w in bm.verts:w.co=w.co+w.normal*(off(P0[ids[w.index]]) if callable(off) else off)
        bmesh.ops.delete(bm,geom=[w for w in bm.verts if not k[w.index]],context='VERTS');bm.to_mesh(o.data);bm.free();o.data.materials.append(m);x=o.modifiers.new('s','SUBSURF');x.levels=0;x.render_levels=sub;return o
    shell('shirt2',.007,lambda i,p:(p[:,2]<C.NZ+.0)&(p[:,2]>.05)&(np.abs(p[:,0])<.085)&(p[:,1]<-.01),lin)
    skinless('nell',lambda i,p:(leg[i]>.05)|((p[:,2]<C.NZ+.0)&(hnd[i]<.15)))
    den=C.clothm('denim',*LK['leg'],1300,.15,.4);shell('trousers',lambda p:.013+.006*math.sin(p[2]*60),lambda i,p:(p[:,2]<.10)&(p[:,2]>-.56)&(leg[i]>.2),den);tro=bpy.data.objects[-1] if 0 else next(o for o in bpy.data.objects if o.name.startswith('trousers') and o not in before)
    bt=C.leather() if LK['boot'] is None else C.clothm('bootm',*LK['boot'],900,.05,.1);shell('boots',lambda p:.017+.010*max(0,1-abs(p[2]+.42)/.05),lambda i,p:(p[:,2]<-.40)&(p[:,2]>C.P0[C.BODY][:,2].min()+.055)&((low[i]+lo1[i])>.3),bt)
    # the foot of each boot: a proper last, a welt and a heel
    dk=NT('sole');dk.set(Base_Color=(.016,.011,.008),Roughness=.7)
    for sd in 'LR':
        FR,FT=r.G['foot.'+sd];an=C.R0.h['foot.'+sd];fl_=(rig.WT[:,J.index('foot.'+sd)]+rig.WT[:,J.index('toe1-1.'+sd)])>.5;toe=C.P0[fl_];zb=toe[:,2].min();y1,y0=toe[:,1].min()-.012,toe[:,1].max()+.012;cx0=toe[:,0].mean();sg=1 if sd=='L' else -1
        u=np.linspace(0,1,26)[:,None];a_=np.linspace(0,6.283,36,endpoint=False)[None];wd=np.interp(u,[0,.06,.25,.5,.72,.92,1],[.006,.032,.040,.039,.049,.036,.004]);hi=np.interp(u,[0,.06,.22,.42,.70,.92,1],[.02,.095,.125,.100,.066,.050,.018]);Y=y0+(y1-y0)*u;xc=cx0+sg*.012*np.sin(u*3.1);X=np.stack([xc+np.cos(a_)*wd,Y*np.ones_like(a_),zb+.004+hi*(.5+.5*np.sin(a_))**.8],-1);f_=lambda P:(P.reshape(-1,3)@FR.T+FT).reshape(P.shape);o=grid('shoe',f_(X),bt,True,1);C.rest(o,X.reshape(-1,3))
        S2=np.stack([xc+np.cos(a_)*(wd+.005),Y*np.ones_like(a_),zb-.006+.010*(.5+.5*np.sin(a_))*np.ones_like(u)],-1);grid('welt',f_(S2),dk.m,True,1);hl=np.array([[(cx0+math.cos(q)*.036,y0-.040+math.sin(q)*.034,zb-.006-h_) for q in np.linspace(0,6.283,24,endpoint=False)] for h_ in(0,.022)]);grid('heel',f_(hl),dk.m,True)
    # and the skirts of the coat, which the legs push about
    th=np.linspace(LK['gap'],6.283-LK['gap'],110);rows=[];wool=C.clothm('coat',*W.CREW[who]['cloth']['coat']);R_,T_=r.G['spine05'];S_=math.sin(ph*6.283)*amp if pose is None else pose.skirt
    for k in np.linspace(0,1,16):
        z=.10-LK['skirt']*k;fl=LK['flare'];rx=.170+.052*fl*k**.8;ry=.130+.066*fl*k**.8;f=1+.045*k*np.sin(th*9+1)+.03*k*np.sin(th*17);side=np.sin(th);front=np.cos(th);push=.13*S_*side*front*k**1.5*np.abs(side)**.3+.030*amp*k**2*(front<0)*(1+math.sin(ph*12.57));rows.append(np.stack([side*rx*f,-.012-front*ry*f+np.where(front>0,-np.maximum(0,S_*side)*.20*k**1.1,np.maximum(0,-S_*side)*.17*k**1.1)*1.,z+.018*k*np.cos(th*2+ph*6.283)*amp+0*th],1))
    q_=rows[0];rows=[np.stack([q_[:,0]*f_,(q_[:,1]+.012)*f_-.012,q_[:,2]+dz_],1) for f_,dz_ in((.50,.030),(.72,.024),(.90,.012))]+rows;X=np.array(rows);o=grid('skirt',(X.reshape(-1,3)@R_.T+T_).reshape(X.shape),wool,False,1,.008);C.rest(o,X.reshape(-1,3));sw=o.modifiers.new('sw','SHRINKWRAP');sw.target=tro;sw.wrap_method='NEAREST_SURFACEPOINT';sw.wrap_mode='OUTSIDE';sw.offset=.016;o.modifiers.move(len(o.modifiers)-1,0);bl=metal('bkl',(.70,.48,.18),.35);b_=[];tb=C.leather()
    be=np.array([[(math.sin(a)*.158,-.012-math.cos(a)*.122,.085+dz) for a in np.linspace(0,6.283,80,endpoint=False)] for dz in(-.024,.024)]);tube('belt',(be.mean(0)@R_.T+T_),.019,tb,True);q=Vector((np.array([0,-.152,.085])@R_.T+T_).tolist());box('bkl',q,(.026,.010,.022),bl,0,.006)
    for m_ in bpy.data.materials:
        if m_.name.startswith('herohair'):
            for n_ in m_.node_tree.nodes:
                for k_,v_ in(('Roughness',.75),('Radial Roughness',.85),('Coat',0.),('Specular IOR Level',.15),('Coat Weight',0.)):
                    if k_ in n_.inputs and not n_.inputs[k_].is_linked:n_.inputs[k_].default_value=v_
    if pose is not None:pose.kit(r)
    new=[o for o in bpy.data.objects if o not in before and o.parent is None];root=link(bpy.data.objects.new('hero',None));bpy.context.view_layer.update()
    for o in new:o.parent=root
    low_z=min((Q[C.BODY][:,2]).min(),0);return root,-low_z+.012+getattr(pose,'lift',0.)
def place(root,lift,x,y,facing,sc=1.19):
    root.scale=(sc,)*3;root.location=(x,y,lift*sc);root.rotation_euler=(0,0,facing)
if __name__=='__main__':
    # python hero.py look : a turnaround, drawn large
    s=view(1400,620,230,(0,0,.85),24);light(s,4.2);s.view_settings.exposure=.45;m=NT('fl');m.set(Base_Color=(.10,.095,.07),Roughness=1.);mesh('fl',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[[0,1,2,3]],m.m,False)
    for i,(ph,f,am) in enumerate(((0,.35,0.),(.25,0,1.),(.5,.9,1.),(.0,-1.2,1.),(.75,2.6,1.))):t=time.time();r,l=hero(ph,am);place(r,l,-2.35+1.18*i,0,f);print(i,round(time.time()-t,1),flush=True)
    s.render.filepath='/tmp/hero.png';bpy.ops.render.render(write_still=True)
