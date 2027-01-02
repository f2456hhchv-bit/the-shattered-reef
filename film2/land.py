# python3 land.py LAYOUT X Y W H SPP OUT [PPU]   draws a window of an island (game pixels) at twice the game's detail, from the game's own map
# OUT.png is the picture (clear where the sea shows), OUT.npy says, for each game pixel, how far down the map the thing there stands (0 for plain ground)
import sys,json;from sprites import *;import kit3d as K
from scipy.ndimage import map_coordinates as MC,distance_transform_edt as EDT,gaussian_filter as GF
PX=32.5;SP_=math.sin(PITCH);VY=PX*SP_;COT=math.cos(PITCH)/math.sin(PITCH);STEP=24/(PX*math.cos(PITCH));SEA=-.95
def load(name):
    d='/home/claude/reef/maker/land3d/' if os.path.exists('/home/claude/reef/maker/land3d') else os.path.join(os.path.dirname(os.path.abspath(__file__)),'land3d/');j=json.load(open(d+name+'.json'));g=j['GC']
    if not os.path.exists(d+name+'.bin'):q=np.load(d+name+'.npz');a=q['a'].astype('f4');return j,a[0],a[1],a[2],q['z']
    a=np.fromfile(d+name+'.bin','f4').reshape(3,g,g);z=np.fromfile(d+name+'.zone','u1').reshape(g,g);return j,a[0],a[1],a[2],z
def frac(X,Y,sc,o,sd,z=0.):
    f=np.frompyfunc(lambda a,b:MN.fractal(Vector((a*sc+sd,b*sc-sd*.7,z)),.9,2.1,o),2,1);return f(X,Y).astype(float)
def fast(X,Y,sc,o,sd):   # the same kind of noise worked out on a coarse grid
    h=max(.02,.22/(sc*2.1**(o-1)));x=np.arange(math.floor(X.min()/h)-1,math.ceil(X.max()/h)+3)*h;y=np.arange(math.floor(Y.min()/h)-1,math.ceil(Y.max()/h)+3)*h;A,B=np.meshgrid(x,y,indexing='ij');return MC(frac(A,B,sc,o,sd),[(X-x[0])/h,(Y-y[0])/h],order=1)
class Land:
    def __init__(s,name):
        K.theme(name);s.name=name
        s.j,s.land,s.path,s.hill,s.zone=load(name);s.sdf={}
    def crop(s,u0,u1,v0,v1):
        g=s.j['GC'];a=lambda q,k:int(np.clip(q*k/4,0,g));s.i0,i1=a(u0,PX),a(u1,PX);s.j0,j1=a(v0,VY),a(v1,VY);S=slice(s.j0,j1),slice(s.i0,i1);s.L,s.P,s.H,s.Z=s.land[S],s.path[S],s.hill[S],s.zone[S];sd=lambda m:np.where(m,1,-1)*0+EDT(m,sampling=(4/VY,4/PX))-EDT(~m,sampling=(4/VY,4/PX)) if m.any() and not m.all() else np.full(m.shape,99. if m.all() else -99.)
        lv=np.clip(np.floor(s.H),0,3)*(s.L>0);s.lv=lv;s.D={k:sd(lv>=k) for k in(1,2,3)};s.S=GF(s.L,1.);s.sand=GF(((s.Z==1)).astype(float),2.5);s.soft={k:GF((s.Z==k).astype(float),3.) for k in(2,3,4,5,6,7,8,9)};s.Pg=GF(s.P,.8);return s
    def at(s,A,u,v,o=1):return MC(A,[v*VY/4-.5-s.j0,u*PX/4-.5-s.i0],order=o,mode='nearest')
    def height(s,x,yb,fine=True):
        """how high the ground is at a place in the scene. higher ground is moved toward us so that the game's map still lines up"""
        v=-yb;n=s.nz(x,yb) if fine else 0;f=s.at(s.S,x,v);sand=s.at(s.sand,x,v);e=np.where(sand>.35,np.clip((f+.4)/1.2,0,1),np.clip((f+.16+n*.34)/.20,0,1));h=-1.5+1.5*e*e*(3-2*e)
        for L in(1,2,3):
            if (s.lv>=L).any():
                z=L*STEP;vv=v-z*COT;d=s.at(s.D[L],x,vv);p=s.at(s.Pg,x,vv);road=np.clip((.25-p)/.4,0,1);w=.24+road*1.0;k=np.clip((d+w+(n*.42-.04)*(1-road))/w,0,1);h=np.maximum(h,np.where(k>0,(L-1)*STEP+STEP*k**(.55+.45*road),-9))
        return h
    def nz(s,x,y):return s._n1(x,y)
def cells(x0,x1,y0,y1,per,k,tag,c=2.):
    """random points that come out the same whichever window asks: k numbers for each, the first two its place"""
    o=[]
    for i in range(math.floor(x0/c),math.ceil(x1/c)):
        for j in range(math.floor(y0/c),math.ceil(y1/c)):
            g=np.random.default_rng([tag,i+5000,j+5000]);n=g.poisson(per*c*c)
            if n:q=g.random((n,k));q[:,0]=(q[:,0]+i)*c;q[:,1]=(q[:,1]+j)*c;o.append(q)
    q=np.concatenate(o) if o else np.zeros((0,k));m=(q[:,0]>x0)&(q[:,0]<x1)&(q[:,1]>y0)&(q[:,1]<y1);return q[m]
def hsh(i,j,k):v=np.sin(i*12.9898+j*78.233+k*37.719)*43758.5453;return v-np.floor(v)
def build(S,X0,Y0,W,H,grass=1.):
    """X0.. in game pixels"""
    j=S.j;u0,u1,v0,v1=X0/PX-3,(X0+W)/PX+3,Y0/VY-5,(Y0+H)/VY+11;S.crop(u0-2,u1+2,v0-8,v1+4)
    ys=(-(Y0+H)/VY-4.2,-(Y0)/VY+1.2);res=.040;x=np.arange(math.floor((X0/PX-.8)/res),math.ceil(((X0+W)/PX+.8)/res)+1)*res;y=np.arange(math.floor(ys[0]/res),math.ceil(ys[1]/res)+1)*res;X,Y=np.meshgrid(x,y,indexing='ij')
    ga=fast(X,Y,2.6,5,11);fi=lambda A:(lambda a,b:MC(A,[(a-x[0])/(x[1]-x[0]),(b-y[0])/(y[1]-y[0])],order=1,mode='nearest'));S._n1=fi(ga);lo=fast(X,Y,.5,3,3);hi=ga
    Z=S.height(X,Y);flat_=np.clip(Z/STEP,0,3);lev=np.round(flat_);v=-Y-np.maximum(lev,0)*STEP*COT;pd=S.at(S.Pg,X,v)+hi*.17;f=S.at(S.S,X,v);sand=np.clip(S.at(S.sand,X,v)*1.9+hi*.35-.35,0,1)*(1 if True else 0);off=np.abs(Z-lev*STEP);pth=np.clip(1-(pd-.0)/.14,0,1);fld=np.clip(S.at(S.soft[3],X,v)*3-1,0,1);ash=np.clip(S.at(S.soft[2],X,v)*1.6+hi*.5-.35,0,1);mar=np.clip(S.at(S.soft[4],X,v)*1.6+hi*.5-.35,0,1);raw=np.clip(S.at(S.soft[5],X,v)*1.7+hi*.7-.42+lo*.25,0,1);bar=np.clip(S.at(S.soft[6],X,v)*1.7+hi*.8-.45+lo*.35,0,1);big=S.name=='big'
    gx,gy=np.gradient(Z,x,y);slope=np.hypot(gx,gy);cliff=np.clip((slope-1.3)/1.2,0,1)*(1-np.clip((.35-S.at(S.Pg,X,v))/.3,0,1));cliff=np.maximum(cliff,np.clip((-.10-Z)/.15,0,1)*(1-sand));a_=(X+(-Y))*math.sqrt(.5);fur=np.sin(a_*1.25*2*math.pi)
    Zo=Z+(lo*.05+hi*.022)*(1-cliff)-.060*pth*(1-cliff)+fld*fur*.055+cliff*hi*.05
    m=NT('land');P=m.n('NewGeometry').outputs['Position'];a=m.attr;n=m.noise(3.2,12,.70,P);g=m.noise(26,8,.72,P);c=m.mix(m.ramp(n,.32,.68),(.135,.092,.054),(.235,.165,.098));c=m.mix(m.math('MULTIPLY',m.ramp(g,.50,.70),.45),c,(.060,.038,.022));pb=m.vor(13.,P);c=m.mix(m.math('MULTIPLY',m.ramp(pb,.20,.13),m.ramp(m.noise(2.1,4,.6,P),.48,.62)),c,(.34,.29,.22))
    turf=m.mix(m.ramp(n,.35,.65),(.030,.048,.013),(.085,.105,.032));c=m.mix(a('path'),turf,c);sd_=m.mix(m.ramp(n,.3,.7),(.285,.205,.112),(.455,.345,.205));sd_=m.mix(m.math('MULTIPLY',m.ramp(g,.55,.72),.35),sd_,(.27,.20,.12));c=m.mix(a('sand'),c,sd_);c=m.mix(a('field'),c,m.mix(m.ramp(g,.35,.65),(.050,.030,.018),(.150,.095,.055)));c=m.mix(a('ash'),c,m.mix(m.ramp(n,.35,.65),*(((.016,.016,.018),(.070,.068,.070)) if big else ((.085,.083,.082),(.215,.205,.195)))));c=m.mix(a('marsh'),c,m.mix(m.ramp(n,.35,.65),(.030,.036,.015),(.085,.080,.038)))
    if big:
        w_=m.noise(.34,7,.62,P);w2=m.noise(1.1,8,.66,P);rw=m.mix(m.ramp(n,.32,.66),(.042,.011,.009),(.150,.036,.022));rw=m.mix(m.math('MULTIPLY',m.ramp(w_,.47,.60),.85),rw,(.030,.016,.013));rw=m.mix(m.math('MULTIPLY',m.ramp(w2,.55,.66),.7),rw,(.215,.080,.036));rw=m.mix(m.math('MULTIPLY',m.ramp(g,.52,.72),.7),rw,(.022,.006,.006));kk=m.vor(.85,P,'DISTANCE_TO_EDGE');rw=m.mix(m.math('MULTIPLY',m.ramp(kk,.030,.0),.75),rw,(.012,.004,.004));c=m.mix(a('raw'),c,rw)
        ck=m.vor(.62,P,'DISTANCE_TO_EDGE');c2=m.vor(2.3,P,'DISTANCE_TO_EDGE');bs=m.mix(m.ramp(n,.30,.68),(.26,.25,.225),(.50,.48,.43));bs=m.mix(m.math('MULTIPLY',m.ramp(w_,.46,.62),.7),bs,(.36,.325,.255));bs=m.mix(m.math('MULTIPLY',m.ramp(c2,.030,.0),.40),bs,(.15,.145,.13));bs=m.mix(m.math('MULTIPLY',m.ramp(ck,.028,.0),.85),bs,(.060,.062,.058));c=m.mix(a('bare'),c,bs)
    mp=m.n('Mapping');mp.inputs['Scale'].default_value=(1.5,1.5,3.1);m.l(P,mp.inputs[0]);ad=m.n('VectorMath');ad.operation='ADD';m.l(mp.outputs[0],ad.inputs[0]);nn=m.n('TexNoise');nn.inputs['Scale'].default_value=2.2;nn.inputs['Detail'].default_value=5;m.l(P,nn.inputs['Vector']);sc_=m.n('VectorMath');sc_.operation='SCALE';sc_.inputs['Scale'].default_value=.9;m.l(nn.outputs[1],sc_.inputs[0]);m.l(sc_.outputs[0],ad.inputs[1]);crk=m.vor(1.35,ad.outputs[0],'DISTANCE_TO_EDGE');cel=m.vor(1.35,ad.outputs[0],'F1','Color');blk=m.ramp(crk,.0,.075);rk=m.mix(m.ramp(n,.28,.72),(.060,.062,.068),(.225,.222,.212));sx=m.n('SeparateXYZ');m.l(cel,sx.inputs[0]);rk=m.mix(m.math('MULTIPLY',sx.outputs[0],.55),rk,(.040,.043,.050));rk=m.mix(blk,(.012,.012,.014),rk);rk=m.mix(m.math('MULTIPLY',m.ramp(g,.52,.70),.5),rk,(.035,.036,.040));c=m.mix(a('cliff'),c,rk);wet=m.mix(a('wet'),c,m.mix(.45,c,(.02,.025,.022)))
    m.set(Base_Color=wet,Roughness=m.mix(a('wet'),(.95,.95,.95),(.35,.35,.35)),Normal=m.bump(m.math('ADD',m.math('MULTIPLY',n,.6),m.math('ADD',m.math('MULTIPLY',g,.25),m.math('MULTIPLY',m.math('MULTIPLY',blk,a('cliff')),.9))),.05,1.))
    o=grid('ground',np.stack([X,Y,Zo],-1),m.m)
    wetA=np.clip((-.42-Z)/.25,0,1)*(1-sand)+sand*np.clip(1-(f-.05)/.5,0,1)
    for k,A in dict(path=pth,sand=sand,field=fld,ash=ash,marsh=mar,raw=raw,bare=bar,cliff=cliff,wet=np.clip(wetA,0,1)).items():q=o.data.attributes.new(k,'FLOAT','POINT');q.data.foreach_set('value',A.astype('f4').ravel())
    fz=fi(Zo);fp=fi(pth);r=np.random.default_rng(int(X0*7+Y0))
    # ---- turf
    tag=[0]
    def blades(per,ok,ln,rad,col,K_=7,bend=.55,name='grass',tip=(.22,.24,.09)):
        tag[0]+=1;R=cells(x[0],x[-1],y[0]+.05,y[-1]-.05,per,8,tag[0]);w=ok(R[:,0],R[:,1]);k=R[:,2]<w;R,w=R[k],w[k];n=len(R)
        if n<20:return
        bx,by=R[:,0],R[:,1];z=fz(bx,by);q=np.linspace(0,1,K_)[None,:,None];L=(ln[0]+(ln[1]-ln[0])*R[:,3]**1.6)*(.55+.45*np.minimum(1,w*1.4));d=np.stack([np.cos(R[:,4]*6.283),np.sin(R[:,4]*6.283)],1);d=d*bend*(.3+.8*R[:,5])[:,None]+[.16,-.10];C_=np.zeros((n,K_,3));C_[:,:,0]=bx[:,None]+d[:,0:1]*L[:,None]*q[0,:,0]**1.8;C_[:,:,1]=by[:,None]+d[:,1:2]*L[:,None]*q[0,:,0]**1.8;C_[:,:,2]=z[:,None]-.01+L[:,None]*q[0,:,0]*(1-.25*q[0,:,0])
        gm=NT(name);hi_=gm.n('HairInfo');rd_=gm.attr('rnd');Pp=gm.n('NewGeometry').outputs['Position'];c=gm.mix(rd_,*col);c=gm.mix(gm.math('MULTIPLY',gm.ramp(gm.noise(.42,5,.6,Pp),.42,.64),.7),c,(.135,.135,.045));c=gm.mix(gm.math('MULTIPLY',gm.ramp(gm.noise(.17,4,.6,Pp),.46,.62),.5),c,(.045,.085,.022));c=gm.mix(gm.math('MULTIPLY',hi_.outputs['Intercept'],.35),c,tip);gm.set(Base_Color=c,Roughness=.6);tl=gm.n('BsdfTranslucent');gm.l(c,tl.inputs[0]);mx=gm.n('MixShader');mx.inputs[0].default_value=.3;gm.l(gm.p.outputs[0],mx.inputs[1]);gm.l(tl.outputs[0],mx.inputs[2]);gm.l(mx.outputs[0],gm.out.inputs[0]);so=strands(name,C_,rad,rad*.25,gm.m);so.data.attributes.new('rnd','FLOAT','CURVE').data.foreach_set('value',R[:,6].astype('f4'))
    area=(x[-1]-x[0])*(y[-1]-y[0]);F=lambda A:fi(A);ffl,fsa,fas,fma,fcl,ff,flo,fra=[F(A) for A in(fld,sand,np.maximum(np.maximum(ash,bar*1.08),raw),mar,cliff,f,lo,raw)];base=lambda a,b:(1-np.minimum(1,1.15*fp(a,b)))*(1-ffl(a,b))*(1-fsa(a,b)*1.1).clip(0,1)*(1-fcl(a,b)*1.2).clip(0,1)*(ff(a,b)>.10)
    blades(1900*grass,lambda a,b:np.clip(base(a,b)*(1-.85*fas(a,b))*np.clip(.72+.9*flo(a,b),.25,1),0,1),(.05,.17),.0062,((.030,.060,.012),(.115,.165,.040)))
    blades(16*grass,lambda a,b:np.clip(base(a,b)*(1-fas(a,b))*np.clip(flo(a,b)*2.2,0,1),0,1),(.20,.38),.0075,((.050,.075,.020),(.190,.200,.070)),8,.7,'tall')
    if big and raw.max()>.2:blades(620*grass,lambda a,b:np.clip(fra(a,b)*base(a,b)*np.clip(.15+1.5*flo(a,b),0,1),0,1),(.08,.24),.0066,((.060,.020,.014),(.23,.095,.040)),7,.6,'rawgrass',(.36,.19,.09));blades(26*grass,lambda a,b:np.clip(fra(a,b)*(ff(a,b)>.1)*np.clip(flo(a,b)*3-.1,0,1),0,1),(.25,.55),.0085,((.10,.045,.022),(.30,.17,.075)),8,.6,'bracken',(.42,.27,.13))
    blades(150*grass,lambda a,b:np.clip(fma(a,b)*(ff(a,b)>.0)*np.clip(.4+1.5*flo(a,b),0,1),0,1),(.30,.62),.0085,((.050,.060,.018),(.170,.160,.060)),8,.35,'reeds',(.26,.20,.08));blades(40*grass,lambda a,b:np.clip(fsa(a,b)*(ff(a,b)>1.4)*np.clip(flo(a,b)*3,0,1),0,1),(.18,.40),.0075,((.12,.13,.05),(.30,.29,.13)),8,.8,'marram',(.45,.40,.20))
    # crops: rows of young cabbages
    if fld.max()>.5:
        for _ in range(1):
            A=np.arange(-400,400,.8);pts=[];cs=(x[0],x[-1],y[0],y[-1])
            for i in range(int((cs[1]+(-cs[2]))*math.sqrt(.5)*1.25)+2,int((cs[0]+(-cs[3]))*math.sqrt(.5)*1.25)-2,-1):
                aa=(i+.25)/1.25
                for bb in np.arange(-260,260,.46):
                    U=(aa-bb)*math.sqrt(.5);V=(aa+bb)*math.sqrt(.5)
                    if cs[0]<U<cs[1] and cs[2]<-V<cs[3]:pts.append((U,-V))
            if pts:
                P=np.array(pts);P=P+np.stack([hsh(P[:,0],P[:,1],1)-.5,hsh(P[:,0],P[:,1],2)-.5],1)*.08;P=P[(ffl(P[:,0],P[:,1])>.9)&(hsh(P[:,0],P[:,1],3)<.93)]
                if len(P):
                    E=np.column_stack([P,fz(P[:,0],P[:,1])+.05,np.full(len(P),.16)]);leaves(E,len(P)*26,.075,leafmat((.035,.085,.030),(.13,.21,.085),'cabb'),r,1.2)
    # flowers, here and there
    R=cells(x[0],x[-1],y[0],y[-1],5*grass,3,61);bx,by=R[:,0],R[:,1];k=(base(bx,by)>.9)&(fas(bx,by)<.1)&(fast(bx,by,.6,2,77)>.22)
    if k.sum()>3:
        bx,by=bx[k],by[k];z=fz(bx,by)+.08+.07*R[k,2]
        for c_,s_ in(((.72,.66,.50),0),((.62,.42,.05),1),((.30,.14,.42),2)):
            q=(np.floor(bx*.35)+np.floor(by*.35)).astype(int)%3==s_
            if q.any():L=K.Lot(s_+5);[L.add(np.array([(a+math.cos(t)*.022,b+math.sin(t)*.022,zz+.004*(i%2)) for i,t in enumerate(np.linspace(0,6.283,6)[:-1])]),[(0,1,2,3,4)],np.zeros((5,3))) for a,b,zz in zip(bx[q],by[q],z[q])];L.done('fl',K.flat(c_),0)
    # small stones on the paths, and fallen rock under the cliffs
    st_=K.Lot(8);R=cells(x[0],x[-1],y[0],y[-1],9,7,62);bx,by=R[:,0],R[:,1];q=(fp(bx,by)>.35)&(fp(bx,by)<.98)&(fcl(bx,by)<.1);[st_.box((a,b,fz(np.array([a]),np.array([b]))[0]+.004),(s,s*.8,s*.5),K.eul(u1*.8-.4,u2*.8-.4,u3*6),.22) for a,b,s,u1,u2,u3 in zip(bx[q],by[q],.012+.033*R[q,2],R[q,3],R[q,4],R[q,5])];st_.done('peb',K.rockm(),.008)
    bases=[]
    rk_=K.rockm((.060,.063,.068),(.235,.235,.225),.5)
    for sd in range(6):bases.append(rock(0,0,1.,sd+40,rk_));bases[-1].hide_render=True
    gi=np.round(x/res).astype(int);gj=np.round(y/res).astype(int);GI,GJ=np.meshgrid(gi,gj,indexing='ij')
    def boulder(a,b,s,dx=0.,dz=-.02,flat_=(.8,1.3)):
        i,j=GI[a,b],GJ[a,b];u=[float(hsh(i,j,k)) for k in range(3,12)];e=bpy.data.objects.new('cr',bases[int(u[0]*5.99)].data);link(e);e.location=(X[a,b]+(u[1]-.5)*dx,Y[a,b]-.02,Zo[a,b]+dz);e.scale=(s*(flat_[0]+(flat_[1]-flat_[0])*u[2]),s,s*(.7+.45*u[3]));e.rotation_euler=(u[4]*6.28,u[5]*6.28,u[6]*6.28)
    for a,b in np.argwhere((cliff>.5)&(GI%5==0)&(GJ%5==0)&(hsh(GI,GJ,1)<.34)&(Zo>-1.1)):u=float(hsh(GI[a,b],GJ[a,b],2));boulder(a,b,(.07+.17*u)*(1.5 if u>.85 else 1),.1)
    for L in(1,2,3):
        if not (S.lv>=L).any():continue
        D=S.at(S.D[L],X,-Y-L*STEP*COT);pp=S.at(S.Pg,X,-Y-L*STEP*COT);E=np.argwhere((D>.02)&(D<.20)&(pp>.25)&(hsh(GI,GJ,20+L)<.020))
        for a,b in E:boulder(a,b,.06+.12*float(hsh(GI[a,b],GJ[a,b],30)),0.,.01,(.9,1.5))
        from scipy.ndimage import label
        M,nb=label((D>-.72)&(D<-.56)&(pp<-.02));gx_,gy_=np.gradient(D,x,y)
        for k in range(1,nb+1):
            q=M==k
            if q.sum()<25:continue
            g_=np.array([gx_[q].mean(),gy_[q].mean()]);g_/=np.linalg.norm(g_)+1e-9;t_=np.array([-g_[1],g_[0]]);c_=np.array([X[q].mean(),Y[q].mean()]);w=np.ptp(X[q]*t_[0]+Y[q]*t_[1])/2;B=K.Lot(k)
            for i in range(6):
                u_=c_+g_*(-.52+i*.21);z_=(L-1)*STEP+STEP*(i+1)/6.2
                if x[0]<u_[0]<x[-1] and y[0]<u_[1]<y[-1]:B.box((u_[0],u_[1],z_-.05),(w*.95,.10,.07),K.rz(math.atan2(t_[1],t_[0]))@K.eul(r.normal(0,.02),r.normal(0,.02),r.normal(0,.03)),.02)
            B.done('deck',K.timber((.060,.042,.028),(.215,.160,.108),.25),.012)
    return S,fi(Zo),(x,y)
def decks(S,X0,Y0,W,H):
    R2=math.sqrt(.5);f=lambda a,c,z:np.array([(a-c)*R2,-(a+c)*R2,z])   # the docks lie at forty-five degrees
    for di,(a,c,ha,hc) in enumerate(S.j['docks']):
        m=f(a,c,0);b=K.Lot(21+di);t=K.Lot(41+di);r=np.random.default_rng(5+di)
        if not(X0/PX-9<m[0]<(X0+W)/PX+9 and -(Y0+H)/VY-16<m[1]<-Y0/VY+9):continue
        L=hc>=ha;hl,hw=(hc,ha) if L else (ha,hc);n=int(round(hl*2/.26));R=K.rz(-math.pi/4 if not L else -math.pi/4+math.pi/2)
        for i in range(n):
            q=-hl+(i+.5)*hl*2/n;p=f(a+(0 if L else q),c+(q if L else 0),.035+r.normal(0,.006));b.box(p,(hl/n*.94,hw+r.uniform(-.03,.05),.026),R@K.eul(r.normal(0,.012),0,r.normal(0,.008)),.012,1)
        for s in(-1,1):
            P=[f(a+(s*hw*.8 if L else q),c+(q if L else s*hw*.8),-.10) for q in(-hl,hl)];t.beam(P[0],P[1],.060,.085)
        for q in np.arange(-hl+.3,hl,1.1):P=[f(a+(s*hw if L else q),c+(q if L else s*hw),-.20) for s in(-1,1)];t.beam(P[0],P[1],.055)
        b.done('deck',K.timber((.060,.042,.028),(.215,.160,.108),.25),.008);t.done('under',K.timber((.028,.020,.014),(.100,.070,.046),.3),.01)
import homes as HM;HOMES=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'homes.json')))     # the houses that aren't boxes
def put(S,X0,Y0,W,H,fz):
    """everything that stands on this window, or leans into it"""
    for i,t in enumerate(S.j['list']):
        big=t['t'] in(0,1,23,25);mx,my=(9,16) if big else (3.2,6)
        if not(X0-mx*PX<t['x']<X0+W+mx*PX and Y0-3.5*VY<t['y']<Y0+H+my*VY):continue
        u,v=t['x']/PX,t['y']/VY;L=0
        if not t.get('wet'):L=float(S.at(S.lv,np.array([u]),np.array([v]),0)[0])
        b=set(bpy.data.objects);hm=HOMES.get(S.name,{}).get(str(i)) if t['t']==0 else None;(HM.ALL[hm](t['p']) if hm else K.kit_(t['t'],t['p']));n=[o for o in bpy.data.objects if o not in b and o.parent is None];q=link(bpy.data.objects.new('r',None));bpy.context.view_layer.update()
        for o in n:o.parent=q
        z=L*STEP;q.location=(u,-v-z*COT,z);q.scale=(t['p'][0]/100*(.74 if t['t']==23 else 1),)*3;q.rotation_euler=(0,0,(math.pi/4 if t['p'][5] else -math.pi/4) if hm else -t['p'][5]/32*2*math.pi-math.pi/4)
def draw(name,X0,Y0,W,H,spp,out,z=2,grass=1.,lay=True):
    t0=time.time();S=Land(name);s=view(int(W*z),int(H*z),PX*z,((X0+W/2)/PX,-(Y0+H/2)/VY,0),spp,True);light(s,3.6);s.view_settings.exposure=.70;s.render.image_settings.color_mode='RGBA';s.render.image_settings.file_format='PNG'
    S,fz,(x,y)=build(S,X0,Y0,W,H,grass);decks(S,X0,Y0,W,H);put(S,X0,Y0,W,H,fz);print('built',round(time.time()-t0,1),len(bpy.data.objects),flush=True)
    # the sea is the game's own, so it is left clear: a sheet that cuts away whatever is under it
    hx=np.linspace(x[0]-9,x[-1]+9,150);hy=np.linspace(y[0]-9,y[-1]+9,220);A,B=np.meshgrid(hx,hy,indexing='ij');sd=np.clip(S.at(S.sand,A,-B)*3-.6,0,1)*(S.at(S.S,A,-B)<.55);zz=SEA+(SEA*-1-.045)*GF(sd,1.)*(S.at(S.S,A,-B)<.9);h=bpy.data.materials.new('hold');h.use_nodes=True;nt=h.node_tree;nt.nodes.clear();o_=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(nt.nodes.new('ShaderNodeHoldout').outputs[0],o_.inputs[0]);sea=grid('sea',np.stack([A,B,zz],-1),h);sea.visible_shadow=False;sea.visible_diffuse=False;sea.visible_glossy=False
    if lay:
        bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();sc=bpy.context.scene;d=Vector((0,math.cos(PITCH),-math.sin(PITCH)));bm=np.zeros((H,W),'u2')
        for yy in range(H):
            vy=(Y0+yy+.5)/VY
            for xx in range(W):
                o=Vector(((X0+xx+.5)/PX,-vy,0))-d*60;ok,p,_,_,ob,_=sc.ray_cast(dg,o,d)
                if ok and ob.name.split('.')[0] not in('ground','sea','cr','deck','under','peb','fl'):
                    v=-p[1];l=round(max(0,float(S.at(S.lv,np.array([p[0]]),np.array([v]),0)[0])));v=v-l*STEP*COT if l else v;g=l*STEP
                    if p[2]-g>.10 or p[2]<-.05:bm[yy,xx]=int(np.clip(v*VY,1,8191))
        np.save(out+'.npy',bm);print('laid',round(time.time()-t0,1),flush=True)
    shoot(out+'.png');print('drawn',round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    a=sys.argv;draw(a[1],*map(int,a[2:7]),a[7],float(a[8]) if len(a)>8 else 2,float(a[9]) if len(a)>9 else 1.,len(a)<=10)
