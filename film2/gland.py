# python3 gland.py LAYOUT X Y W H SPP OUT   the island in the new look: the same map, made of speckled shell plates with yolk in the seams
import land as LD;from land import *;from gloss import *;import gprops;from glossmove import SUN
from scipy.spatial import cKDTree
def paint_up(mats,val=2.1,sat=1.30,rough=.40,coat=.45,lim=.92):
    """the old things in fresh paint: cleaner, brighter, and with a shine on"""
    for m in mats:
        if m is None or not m.use_nodes or m.get('up'):continue
        m['up']=1;t=m.node_tree
        for p in [n for n in t.nodes if n.type=='BSDF_PRINCIPLED']:
            b=p.inputs['Base Color'];e=p.inputs['Emission Strength']
            if not e.is_linked and e.default_value>1.:continue
            if b.is_linked:
                h=t.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;fr=b.links[0].from_socket;t.links.new(fr,h.inputs['Color']);t.links.new(h.outputs[0],b)
            else:c=np.array(b.default_value[:3]);g=c.mean();b.default_value=(*np.clip((g+(c-g)*sat)*val,0,lim),1)
            q=p.inputs['Roughness']
            if q.is_linked:t.links.remove(q.links[0])
            q.default_value=rough if p.inputs['Metallic'].default_value<.5 else .25;p.inputs['Coat Weight'].default_value=max(coat,p.inputs['Coat Weight'].default_value);p.inputs['Coat Roughness'].default_value=.12
_rocks=K.rocks
def RK():m=mt((.66,.42,.23),(.92,.71,.46),3.,.34,coat=.5);m['up']=1;return m
def shellrocks(p):
    import gtrees;sd=int(p[6]) if len(p)>6 else 1;k=sd%7;nm=f'boulder{k}';me=bpy.data.meshes.get(nm)
    if me is None:
        had=set(bpy.data.materials);o=gtrees.boulders(1.28,k*5+2,(3,2,3,2,3,1,3)[k],(.62,.50,.30,.66,.45,.55,.38)[k],1.);o.data.name=nm
        for m in set(bpy.data.materials)-had:m['up']=1
    else:o=link(bpy.data.objects.new('rock',me));o.scale=(2.35*1.28,)*3
K.rocks=shellrocks
CEL=7.4
def sites(x0,x1,y0,y1):
    i=np.arange(math.floor(x0/CEL)-2,math.ceil(x1/CEL)+3);j=np.arange(math.floor(y0/CEL)-2,math.ceil(y1/CEL)+3);I,J=np.meshgrid(i,j,indexing='ij');I,J=I.ravel(),J.ravel();return np.stack([(I+.5+.78*(hsh(I,J,51)-.5))*CEL,(J+.5+.78*(hsh(I,J,52)-.5))*CEL],1),I,J
def sig(x,a,b):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def inland(S):
    """water that isn't the sea: rivers, tarns and ponds. they run with yolk"""
    w=S.land<=0;k=(4/VY,4/PX);er=EDT(w,sampling=k)>3.3;from scipy.ndimage import label;lb,_=label(er);sea=lb==lb[0,0];sea=EDT(~sea,sampling=k)<3.5;I=w&~sea;lb,n=label(I);ar=np.bincount(lb.ravel());ar[0]=0;edge=set(np.unique(lb[EDT(~(w&sea))<2.5]));keep=[q for q in range(1,n+1) if q==ar.argmax() or (ar[q]>250 and q not in edge)];return np.isin(lb,keep)
def gbuild(S,X0,Y0,W,H,res=.034):
    S.crop(X0/PX-5,(X0+W)/PX+5,Y0/VY-13,(Y0+H)/VY+15);S_=slice(S.j0,S.j0+S.L.shape[0]),slice(S.i0,S.i0+S.L.shape[1])
    if not hasattr(S,'inl'):S.inl=inland(S)
    I_=S.inl[S_];k=(4/VY,4/PX);S.YD=GF((EDT(I_,sampling=k)-EDT(~I_,sampling=k)) if I_.any() else np.full(I_.shape,-9.),.8);Lc=np.where(I_,2.,S.L);S.S=GF(Lc,3.5)
    ys=(-(Y0+H)/VY-4.2,-Y0/VY+1.2);x=np.arange(math.floor((X0/PX-.8)/res),math.ceil(((X0+W)/PX+.8)/res)+1)*res;y=np.arange(math.floor(ys[0]/res),math.ceil(ys[1]/res)+1)*res;X,Y=np.meshgrid(x,y,indexing='ij');fi=lambda A:(lambda a,b:MC(A,[(a-x[0])/(x[1]-x[0]),(b-y[0])/(y[1]-y[0])],order=1,mode='nearest'))
    lo=fast(X,Y,.5,3,3);md=fast(X,Y,1.3,3,21);w1=.27*(np.sin(X*.52+1.5*np.sin(Y*.29+1.))+.55*np.sin(Y*.83+1.*np.sin(X*.43)))+.04*np.sin(X*1.5+Y*.9+1.4*np.sin(Y*.6));w2=.27*(np.sin(Y*.49+1.4*np.sin(X*.33+2.))+.55*np.sin(X*.77+1.1*np.sin(Y*.41+.5)))+.04*np.sin(Y*1.4-X*1.1+1.3*np.sin(X*.5))
    # how high. each step of the hill is a plate lying on the one below, rolled over at the lip
    V_=-Y;f=S.at(S.S,X,V_);sand=sig(S.at(S.sand,X,V_)+md*.10,.25,.6);e=np.where(sand>.3,0,1);dc=(f+.12+lo*.30);cl=-1.6+1.6*(1-(1-np.clip(dc/1.05,0,1))**2.6)**.5;bch=-1.5+1.5*sig(f,-.5,1.4);h=cl*(1-sand)+bch*sand;lev=np.zeros(X.shape);lip=np.clip(dc,0,9)
    for L in(1,2,3):
        if (S.lv>=L).any():
            z=L*STEP;vv=V_-z*COT;d=S.at(S.D[L],X,vv)+lo*.25;p=S.at(S.Pg,X,vv);road=np.clip((.25-p)/.4,0,1);w=.95+road*1.0;k=np.clip((d+w*.55)/w,0,1);zz=np.where(k>0,(L-1)*STEP+STEP*np.where(road>.5,sig(k,0,1),(1-(1-k)**2.6)**.5),-9);lev=np.where(zz>h,np.where(k>.5,L,lev),lev);lip=np.where(zz>h,np.minimum(np.maximum(d+w*.55,0),9),lip);h=np.maximum(h,zz)
    v=V_-lev*STEP*COT;pd=S.at(S.Pg,X,v);pth=sig(pd+md*.22,.22,-.10)*(1-sand*.6);zn=lambda q,a=1.6:np.clip(S.at(S.soft[q],X,v)*a+md*.5-.35,0,1)
    fld=np.clip(S.at(S.soft[3],X,v)*3-1,0,1);ash=zn(2);mar=zn(4);raw=zn(5,1.7);bar=zn(6,1.7);burn=S.name=='big'
    # plates
    A=X+w1*3.2;B=v+w2*3.2;P_,I,J=sites(A.min(),A.max(),B.min(),B.max());T=cKDTree(P_);dd,ii=T.query(np.stack([A.ravel(),B.ravel()],1),k=3);FL=lambda q:np.sin(q[:,0]*.118+1.3*np.sin(q[:,1]*.061+1.))+.55*np.sin(q[:,1]*.137-.9*np.sin(q[:,0]*.083));ds=np.full(A.size,9.);own=ii[:,0];yk=np.zeros(A.size);Q=np.stack([A.ravel(),B.ravel()],1)
    for k in(1,2):
        b=ii[:,k];ab=P_[b]-P_[own];l=np.linalg.norm(ab,axis=1);q=(dd[:,k]**2-dd[:,0]**2)/(2*l);a_,b_=np.minimum(own,b),np.maximum(own,b);mp=(P_[a_]+P_[b_])/2;hh=np.abs(FL(mp));yk=np.where(q<ds,hh,yk);ds=np.minimum(ds,q)
    PV=P_[own].reshape(X.shape+(2,));pz=lambda q,t_=.30:(np.clip(S.at(S.soft[q],PV[...,0],PV[...,1]),0,1)>t_)*1.;ash,mar,raw,bar=pz(2),np.maximum(mar,pz(4)),pz(5),pz(6)
    ds=ds.reshape(X.shape);yk=yk.reshape(X.shape);flat_=(lip>.75)*1.;moist=sig(lo+.02,-.12,.10);BL=np.array([(t['x']/PX,t['y']/VY) for t in S.j['list'] if t['t'] in(0,1,23,25,2,3,4,5)] or [(-99,-99)]);bd_=cKDTree(BL).query(np.stack([X.ravel(),v.ravel()],1))[0].reshape(X.shape);run=sig(bd_,2.2,3.4)*(yk<.34)*(1-pth)*(1-sand)*(1-fld)*flat_;run=GF(run,3.);wd=.40+.16*lo
    yd=S.at(S.YD,X,v)+lo*.5;riv=(yd>0)&(lev==0);ys_=np.maximum(np.where(run>.5,wd-ds,-9),yd*1.);YL=ys_>0
    gro=np.exp(-(np.maximum(ds-.01,0)/.30)**1.35)*(1-pth*.85)*(1-sand)*(1-fld);dome=.05*(1-np.exp(-ds/1.4))
    bank=np.clip(-ys_/.50,0,1);rb=(1-(1-bank)**2.4)**.5;depth=.20
    Z=h+(dome-.36*gro)*(1-sand)*flat_+lo*.05-.035*pth;zy=lev*STEP-.24+np.where(riv,-.14*sig(yd,0,.8),0)+.010*md;Z=np.where(YL,zy,np.minimum(Z,zy+.02+(Z-zy)*rb) if 0 else zy*(1-rb)+Z*rb);Z=np.where((ys_>-.50)|YL,Z,h+(dome-.36*gro)*(1-sand)*flat_+lo*.05-.035*pth)
    Z=np.where((S.at(S.YD,X,v)>-3.5)&(S.at(S.L,X,v)>-.3),np.maximum(Z,-.50),Z);fur=np.sin((X+V_)*math.sqrt(.5)*1.25*2*math.pi);Z=Z+fld*(np.sin((X+V_)*math.sqrt(.5)*.92*2*math.pi)*.13+.05);gx,gy=np.gradient(Z,x,y);slope=np.hypot(gx,gy);ok=(1-pth)*(1-sand)*(1-fld)*(~YL)*(slope<1.1)
    E=np.array([(e[2]/PX,e[3]/VY,{'bush':.8,'stone':0,'copper':0,'iron':0,'gstorm':0,'gfire':0,'kelp':0}.get(e[0],1.25)) for e in S.trees if X0/PX-4<e[2]/PX<(X0+W)/PX+4 and Y0/VY-6<e[3]/VY<(Y0+H)/VY+10]);E=E[E[:,2]>0] if len(E) else E;E=E if len(E) else np.array([(-999,-999,1.)]);tk=cKDTree(E[:,:2]);td,ti=tk.query(np.stack([(X+lo*.5).ravel(),(v+md*.25).ravel()],1),k=min(4,len(E)));td=td.reshape(-1,min(4,len(E)));ti=ti.reshape(td.shape);tm_=(np.exp(-(td/(E[:,2][ti]*1.05))**2.4)).sum(1).reshape(X.shape)
    mossy=sig(tm_+np.clip(fast(X,Y,.16,2,91)*1.6-.25,0,1)*1.2+.5*mar,.42,.58)*ok*sig(-ys_,.15,.55)*flat_*(1-np.clip(gro*1.1,0,1)*.6);Z=Z+mossy*(.07+.05*np.abs(md)+.02*fast(X,Y,9.,2,13))
    m=NT('shell');P=m.n('NewGeometry').outputs['Position'];a=m.attr;n=m.noise(.9,4,.6,P);n2=m.noise(6.,6,.65,P);v1=m.vor(.72,P);v2=m.vor(2.1,P);sz=m.noise(2.3,2,.5,P);c=m.mix(m.ramp(n,.3,.7),(.84,.57,.30),(.95,.74,.45));c=m.mix(m.math('MULTIPLY',m.ramp(n2,.35,.75),.25),c,(.95,.83,.64));rg=m.noise(.105,3,.5,P);c=m.mix(m.math('MULTIPLY',m.ramp(rg,.50,.66),.55),c,(.93,.52,.34));c=m.mix(m.math('MULTIPLY',m.ramp(rg,.46,.33),.60),c,(.98,.84,.50));c=m.mix(a('level'),c,(1.,.93,.80));c=m.mix(m.math('MULTIPLY',a('foot'),.60),c,(.50,.22,.09));c=m.mix(a('ash'),c,m.mix(m.ramp(n,.3,.7),(.34,.36,.44),(.60,.60,.64)) if S.name!='big' else m.mix(m.ramp(n,.3,.7),(.20,.17,.19),(.40,.34,.35)));c=m.mix(a('bare'),c,m.mix(m.ramp(n,.3,.7),(.86,.84,.78),(.98,.97,.93)));rwc=m.mix(m.ramp(n,.3,.7),(.62,.15,.11),(.86,.33,.21));rwc=m.mix(m.math('MULTIPLY',m.ramp(n2,.45,.75),.5),rwc,(.96,.52,.34));c=m.mix(a('raw'),c,rwc);sp=m.math('MAXIMUM',m.ramp(m.math('ADD',v1,m.math('MULTIPLY',sz,.20)),.262,.235),m.math('MULTIPLY',m.ramp(m.math('ADD',v2,m.math('MULTIPLY',sz,.22)),.262,.225),.8));c=m.mix(m.math('MULTIPLY',sp,.60),c,(.84,.33,.15))
    c=m.mix(m.math('MULTIPLY',a('seam'),.62),c,(.46,.22,.085));pn=m.mix(m.ramp(n2,.35,.65),(.70,.36,.15),(.84,.50,.23));pb=m.vor(7.,P);pn=m.mix(m.math('MULTIPLY',m.ramp(pb,.20,.14),.55),pn,(.95,.78,.55));c=m.mix(a('path'),c,pn);sd_=m.mix(m.ramp(n2,.3,.7),(.90,.60,.27),(1.,.78,.44));c=m.mix(a('sand'),c,sd_);c=m.mix(a('field'),c,m.mix(m.ramp(n2,.35,.65),(.36,.155,.060),(.66,.36,.16)))
    mo=m.noise(13.,6,.7,P);mc=m.mix(m.ramp(mo,.32,.68),(.085,.20,.012),(.36,.52,.040));mc=m.mix(a('raw'),mc,m.mix(m.ramp(mo,.32,.68),(.22,.015,.030),(.66,.075,.070)));c=m.mix(a('moss'),c,mc);wet=a('wet');c=m.mix(m.math('MULTIPLY',wet,.5),c,(.42,.50,.44))
    yn=m.noise(1.3,4,.6,P,.6);y2=m.noise(4.5,5,.6,P,1.2);yc=m.mix(m.ramp(yn,.3,.7),(.93,.34,.004),(1.,.60,.012));yc=m.mix(m.math('MULTIPLY',m.ramp(y2,.55,.72),.6),yc,(1.,.80,.10));c=m.mix(a('yolk'),c,yc);em=m.math('MULTIPLY',a('yolk'),.16)
    ro=m.math('ADD',m.math('MULTIPLY',a('moss'),.35),m.math('ADD',.32,m.math('MULTIPLY',a('sand'),.35)));ro=m.math('SUBTRACT',ro,m.math('MULTIPLY',a('yolk'),.25),clamp=True);h_=m.math('ADD',m.math('MULTIPLY',m.noise(9.,7,.65,P),.30),m.math('MULTIPLY',m.math('MULTIPLY',mo,a('moss')),2.2));m.set(Base_Color=c,Roughness=ro,Coat_Weight=m.math('SUBTRACT',.50,m.math('MULTIPLY',m.math('ADD',a('moss'),a('sand')),.4),clamp=True),Coat_Roughness=.15,Subsurface_Weight=.20,Subsurface_Scale=.08,Emission_Color=yc,Emission_Strength=em,Normal=m.bump(h_,.05,.6))
    o=grid('ground',np.stack([X,Y,Z],-1),m.m)
    ft_=np.zeros(X.shape)
    for L in(1,2,3):
        if (S.lv>=L).any():dz=S.at(S.D[L],X,V_-L*STEP*COT)+lo*.25;ft_=np.maximum(ft_,np.exp(-((dz+.62)/.34)**2)*(lev<L)*(1-pth))
    for k,A_ in dict(raw=raw*(1-sand),bare=bar*(1-sand)*(1-raw),level=lev*.27*(1-mossy),foot=ft_*(1-mossy),path=pth,sand=sand,field=fld,ash=ash*(1-sand),moss=mossy,seam=np.clip(gro*1.15,0,1)*flat_,yolk=sig(ys_,-.012,.022),wet=np.clip((-.55-Z)/.3,0,1)*(1-sand)*(~YL)).items():q=o.data.attributes.new(k,'FLOAT','POINT');q.data.foreach_set('value',np.asarray(A_,'f4').ravel())
    # bubbles in the yolk, tufts on the moss
    r=np.random.default_rng(3);by=mt((.95,.50,.02),(1.,.74,.10),4.,.05,coat=1.,emit=.10)
    R=cells(x[0],x[-1],y[0],y[-1],.55,4,81);q=fi(ys_)(R[:,0],R[:,1])>.14;fz=fi(Z)
    for a_,b_,s_,_ in R[q]:orb((a_,b_,float(fz(np.array([a_]),np.array([b_]))[0])-.01),.03+.10*s_**2,by,(1,1,.6),16)
    R=cells(x[0],x[-1],y[0],y[-1],90,7,82);mk=fi(mossy)(R[:,0],R[:,1])>.55;R=R[mk]
    if len(R)>20:
        z=fz(R[:,0],R[:,1]);q=np.linspace(0,1,5)[None,:];L=.06+.09*R[:,3:4];C_=np.stack([R[:,0:1]+np.cos(R[:,4:5]*6.28)*L*.5*q**1.6,R[:,1:2]+np.sin(R[:,4:5]*6.28)*L*.5*q**1.6,z[:,None]-.01+L*q],-1);g=NT('tuft');hi=g.n('HairInfo');ra=fi(raw)(C_[:,0,0],C_[:,0,1]);tc=g.mix(hi.outputs['Random'],(.10,.24,.015),(.42,.60,.050));tc=g.mix(g.attr('raw'),tc,g.mix(hi.outputs['Random'],(.26,.015,.030),(.80,.12,.09)));g.set(Base_Color=tc,Roughness=.35,Coat_Weight=.3);so=strands('tuft',C_,.016,.004,g.m);so.data.attributes.new('raw','FLOAT','CURVE').data.foreach_set('value',ra.astype('f4'))
    S._fl=lambda a_,b_:fz(a_,b_);return S,fz,(x,y)
def offdeck(S):
    """no rock within its own width of a jetty or a bridge"""
    R2=math.sqrt(.5)
    def ok(t):
        if t['t']!=7:return True
        u,v=t['x']/PX,t['y']/VY;a,c=(u+v)*R2,(v-u)*R2
        return all(math.hypot(max(abs(a-A)-ha,0),max(abs(c-C)-hc,0))>.55+1.25*t['p'][0]/100 for A,C,ha,hc in S.j['docks'])
    S.j['list']=[t for t in S.j['list'] if ok(t)]
def spaced(S):
    """rocks don't queue up in lines, sit on a path or lean on a house. the biggest stay"""
    W=dict([(k,1.9) for k in(0,1,9,23,13,17,18,19,20)]+[(k,.8) for k in(8,11,12,14,15,16,21,22,25,27,5)]);r=lambda t:1.25*t['p'][0]/100;keep=[];drop=[];g=S.path.shape
    hs=[(t['x']/PX,t['y']/VY,W.get(t['t'],.8)*max(.6,min(2.,(t['p'][0] or 100)/100))) for t in S.j['list'] if t['t']!=7]
    for t in sorted((t for t in S.j['list'] if t['t']==7),key=lambda t:-t['p'][0]):
        u,v,R=t['x']/PX,t['y']/VY,r(t);i0,i1,j0,j1=[int(np.clip(q,0,g[0]-1)) for q in((t['y']-R*.7*VY)/4,(t['y']+R*.7*VY)/4+1,(t['x']-R*.8*PX)/4,(t['x']+R*.8*PX)/4+1)]
        if ((S.path[i0:i1,j0:j1]<.1)&(S.land[i0:i1,j0:j1]>0)).any() or any(math.hypot(u-a,v-b)<R+c for a,b,c in hs) or any(math.hypot(u-k['x']/PX,v-k['y']/VY)<1.15*(R+r(k)) for k in keep):drop.append(t)
        else:keep.append(t)
    i={id(t) for t in drop};S.j['list']=[t for t in S.j['list'] if id(t) not in i];return drop
def lifted(*a):
    b=set(bpy.data.objects);decks(*a)
    for o in bpy.data.objects:
        if o not in b:o.location[2]+=.14
def gdraw(name,X0,Y0,W,H,spp,out,z=2,things=True,lay=False):
    t0=time.time();S=Land(name);S.j['list']=[dict(t,p=[t['p'][0]*(1.35+.9*float(hsh(t['x'],t['y'],8)))]+t['p'][1:]) if t['t']==7 else t for t in S.j['list'] if t['t']!=7 or hsh(t['x'],t['y'],7)<.26];offdeck(S);spaced(S);S.trees=json.load(open('/home/claude/reef/maker/'+('' if name=='little' else 'big/')+'island.json' if os.path.exists('/home/claude/reef/maker/island.json') else os.path.join(os.path.dirname(os.path.abspath(__file__)),'land3d',name+'_ents.json')))['ents'];s=view(int(W*z),int(H*z),PX*z,((X0+W/2)/PX,-(Y0+H/2)/VY,0),spp,True);light(s,3.55,(1.,.86,.62),(.42,.60,1.),.44);o=bpy.data.objects['s'];o.rotation_euler=Vector(SUN).to_track_quat('-Z','Y').to_euler();o.data.angle=.10;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG'
    S,fz,(x,y)=gbuild(S,X0,Y0,W,H,.034 if z>=1 else .075);print('land',round(time.time()-t0,1),flush=True)
    if things:had=set(bpy.data.materials);lifted(S,X0,Y0,W,H);put(S,X0,Y0,W,H,fz);paint_up(set(bpy.data.materials)-had,2.7,1.42,.32,.6)
    hx=np.linspace(x[0]-9,x[-1]+9,150);hy=np.linspace(y[0]-9,y[-1]+9,220);A,B=np.meshgrid(hx,hy,indexing='ij');sd=np.clip(S.at(S.sand,A,-B)*3-.6,0,1)*(S.at(S.S,A,-B)<.55);zz=SEA+(SEA*-1-.045)*GF(sd,1.)*(S.at(S.S,A,-B)<.9);h=bpy.data.materials.new('hold');h.use_nodes=True;nt=h.node_tree;nt.nodes.clear();o_=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(nt.nodes.new('ShaderNodeHoldout').outputs[0],o_.inputs[0]);sea=grid('sea',np.stack([A,B,zz],-1),h);sea.visible_shadow=False;sea.visible_diffuse=False;sea.visible_glossy=False
    if lay:      # what stands in front of whom
        bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();sc=bpy.context.scene;d=Vector((0,math.cos(PITCH),-math.sin(PITCH)));bm=np.zeros((H,W),'u2')
        for yy in range(H):
            vy=(Y0+yy+.5)/VY
            for xx in range(W):
                o=Vector(((X0+xx+.5)/PX,-vy,0))-d*60;ok,p,_,_,ob,_=sc.ray_cast(dg,o,d)
                if ok and ob.name.split('.')[0] not in('ground','sea','cr','deck','under','peb','fl','Sphere','tuft'):
                    v=-p[1];l=round(max(0,float(S.at(S.lv,np.array([p[0]]),np.array([v]),0)[0])));v=v-l*STEP*COT if l else v;g=l*STEP
                    if p[2]-g>.10 or p[2]<-.05:bm[yy,xx]=int(np.clip(v*VY,1,8191))
        np.save(out+'.npy',bm);print('laid',round(time.time()-t0,1),flush=True)
    shoot(out+'.png');print('drawn',round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    a=sys.argv;gdraw(a[1],*map(int,a[2:7]),a[7],float(a[8]) if len(a)>8 else 2,len(a)<=9)
