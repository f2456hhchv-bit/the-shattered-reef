# trees and bushes made of fat glossy leaves
from gloss import *;import wild as WI,gprops as GP
def leafm(a,b,nm='lf'):
    m=NT(nm);g=m.n('NewGeometry').outputs['Random Per Island'];m.set(Base_Color=m.mix(g,a,b),Roughness=.24,Coat_Weight=.65,Subsurface_Weight=.22,Subsurface_Scale=.04);return m
def ball(L,c,r,n,size,rg,flat=.9,hang=.75,w=.42,cut=-.55):
    """a round head of leaves, each one a little shell lying over the next"""
    i=np.arange(n)+.5;ph=np.arccos(1-i/n*(1-cut));th=i*2.39996+rg.uniform(0,6)
    for a,b in zip(th,ph):
        N_=V(cos(a)*sin(b),sin(a)*sin(b),cos(b));p=np.array(c)+N_*r*.93*V(1,1,flat);dn=V(0,0,-1)+N_*N_[2];dn=dn/(np.linalg.norm(dn)+1e-6)+rg.normal(0,.35,3);d=dn*hang+N_*.55;d/=np.linalg.norm(d);e=np.cross(d,N_);e/=np.linalg.norm(e)+1e-6;l=size*rg.uniform(.8,1.2);L.grid(np.array([[p+d*l*u+e*v*l*w*sin(min(1,u+.04)**.8*pi)+N_*.14*l*(1-abs(v))*sin(u*pi) for v in(-1,0,1)] for u in lin(0,1,6)]))
def trunk(pts,R0,R1,a=(.16,.075,.032),b=(.42,.23,.115),rough=.4):limb('tk',smooth(pts,20),lin(R0,R1,20)*(1+.05*np.sin(lin(0,20,20))),mt(a,b,6.,rough,coat=.35,st=(5,5,.7),bump=.03),18)
def roots(s,r,m):[limb('rt',np.array([(.5*r*cos(a),.5*r*sin(a),.20*s),(1.2*r*cos(a),1.2*r*sin(a),.07*s),(2.1*r*cos(a),2.1*r*sin(a),-.03)]),[r*.5,r*.38,r*.12],m,10) for a in lin(0.3,6.5,6)[:-1]]
def oak(s,sd):
    r=np.random.default_rng(sd);trunk([(0,0,-.05),(.03,.02,.4*s),(-.02,0,.95*s)],.17*s,.12*s);roots(s,.16*s,mt((.16,.075,.032),(.42,.23,.115),6.,.4,coat=.35));L=K.Lot(1);B=[((0,.02,1.62*s),.66*s)]+[((cos(a)*.52*s,sin(a)*.50*s,(1.30+.16*((i*7)%3))*s),.44*s) for i,a in enumerate(lin(.4+sd,.4+sd+2*pi,6)[:-1])]
    for c,q in B:orb(c,q*.90,mt((.018,.085,.008),rough=.8),(1,1,.88));ball(L,c,q,int(560*(q/.5/s)**2),.20*s,r)
    L.done('lf',leafm((.045,.23,.014),(.17,.47,.028)).m,0,True)
def pine(s,sd,n=4):
    r=np.random.default_rng(sd);H_=2.75*s;trunk([(0,0,-.05),(.01,0,H_*.5),(0,0,H_*.93)],.13*s,.02,(.13,.055,.028),(.34,.17,.09));L=K.Lot(1);T=7
    for i in range(T):
        q=i/(T-1);z=.50*s+(H_-.72*s)*q;R=(.98-.80*q**.9)*s*.95
        orb((0,0,z+.04*s),R*.62,mt((.010,.060,.022),rough=.8),(1,1,.50))
        for k,(rr,dz,cn) in enumerate(((1.,0.,int(21-9*q)),(.74,.085,int(17-7*q)),(.45,.16,int(12-5*q)))):
            for j in range(cn):
                a=j/cn*2*pi+i*.7+k*.4+r.normal(0,.05);d=V(cos(a),sin(a),0);e=V(-sin(a),cos(a),0);l=R*rr*r.uniform(.94,1.08);b=V(0,0,z+dz*s);L.grid(np.array([[b+d*l*(.28+.72*u)+e*v*.150*s*(1.-.35*q)*sin(min(1,u*.86+.16)**1.0*pi)-V(0,0,1)*(.30*l*u**1.5-.07*s*(u>.9)*(u-.9)*10)+V(0,0,.045*s)*(1-abs(v)) for v in(-1,0,1)] for u in lin(0,1,7)]))
    for j in range(7):a=j*.9;L.grid(np.array([[V(0,0,H_*.90)+V(cos(a),sin(a),0)*.13*s*u*(1-.6*u)+V(-sin(a),cos(a),0)*v*.045*s*sin(u*2.9+.1)+V(0,0,.24*s*u) for v in(-1,0,1)] for u in lin(0,1,6)]))
    L.done('lf',leafm((.018,.160,.050),(.070,.370,.105)).m,0,True)
def birch(s,sd):
    r=np.random.default_rng(sd);m=NT('bb');P=m.obj();mp=m.n('Mapping');mp.inputs['Scale'].default_value=(4,4,16);m.l(P,mp.inputs[0]);q=m.noise(1.,5,.6,mp.outputs[0]);m.set(Base_Color=m.mix(m.ramp(q,.58,.63),(.90,.87,.80),(.09,.055,.045)),Roughness=.35,Coat_Weight=.4);T=smooth([(0,0,-.05),(.06*s,0,.7*s),(-.02*s,0,1.5*s),(.04*s,0,2.1*s)],24);limb('tk',T,lin(.105*s,.04*s,24),m.m,18);L=K.Lot(1)
    for c,q in(((.05,0,2.08),.42),((-.34,.05,1.66),.33),((.38,-.04,1.58),.33),((.02,-.28,1.42),.30),((.0,.28,1.62),.32)):c=tuple(np.array(c)*s);q*=s;orb(c,q*.88,mt((.10,.14,.008),rough=.8),(1,1,.9));ball(L,c,q,int(500*(q/.4/s)**2),.145*s,r,.95,.85,.46)
    L.done('lf',leafm((.24,.40,.020),(.62,.70,.050)).m,0,True)
def bush_(s,sd,berry=True):
    r=np.random.default_rng(sd);L=K.Lot(1)
    for c,q in(((0,0,.24),.42),((.26,-.06,.17),.28),((-.25,.02,.18),.29)):c=tuple(np.array(c)*s);q*=s;orb(c,q*.88,mt((.02,.10,.01),rough=.8),(1,1,.85));ball(L,c,q,int(330*(q/.4/s)**2),.155*s,r,.85,cut=-.3)
    L.done('lf',leafm((.05,.25,.016),(.18,.48,.030)).m,0,True);m=mt((.62,.010,.045),(.92,.05,.12),5.,.12,coat=1.)
    if berry:
        for i in range(20):a=-pi/2+r.normal(0,1.1);e=r.uniform(.15,1.25);p=V(cos(a)*.50*cos(e),sin(a)*.44*cos(e),.24+.38*sin(e))*s;orb(tuple(p),.050*s,m,seg=14);orb(tuple(p+V(.012,-.035,.022)*s),.011*s,mt((1.,1.,1.),emit=2.),seg=6)
def slabby(c,r,sq,sd,n=12,k=70.):
    """a lump of rock broken along flat faces, its edges worn round"""
    rg=np.random.default_rng(sd);i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=i*2.39996+rg.uniform(0,6);N_=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)+rg.normal(0,.27,(n,3));N_=np.concatenate([N_,[[rg.normal(0,.16),rg.normal(0,.16)-.05,1.]]]);N_/=np.linalg.norm(N_,axis=1)[:,None];d=np.concatenate([rg.uniform(.74,1.02,n),[rg.uniform(.62,.80)]])*r;c=np.array(c,float);S=np.array(sq,float)
    def f(P):Q=((np.asarray(P)-c)/S)@N_.T-d;m=Q.max(-1);return m+np.log(np.exp(np.clip((Q-m[...,None])*k/r*.5,-40,0)).sum(-1))/(k/r*.5)
    return f
ROCK=((.31,.27,.33),(.66,.58,.60))
def boulders(s,sd,n=3,mossy=.5,wet=0.,col=None,flat=False):
    """a stack of two or three, mossy on top, dark and damp at the foot"""
    rg=np.random.default_rng(sd+40);a0=rg.uniform(-.4,.4);P=[(slabby((0,.06,.20),.47,(1.12,.92,.98),sd),(1,1,1),.012)]
    if n>1:P.append((slabby((.50*cos(a0),-.24+.1*sin(a0),.06),.27,(1.15,.95,.85),sd+7),(1,1,1),.012))
    if n>2:P.append((slabby((-.48,-.14+.1*cos(sd),.03),.22,(1.1,1.,.9),sd+13),(1,1,1),.012))
    c0,c1=(np.array(c) for c in(col or ROCK));o1=rg.uniform(0,9,3)
    def paint(v,nn,c):
        nn=nn*(1 if (nn[:,2]*(v[:,2]-v[:,2].mean())).sum()>0 else -1);z=v[:,2];q=.5+.25*np.sin(v[:,0]*5.1+o1[0]+1.7*np.sin(v[:,2]*4.3+o1[1]))+.25*np.sin(v[:,1]*6.3+o1[2]+1.3*np.sin(v[:,0]*3.7));b=np.clip(.25+.55*q+.35*nn[:,2],0,1)[:,None];k=c0*(1-b)+c1*b;st=np.clip(np.sin(z*26+1.6*np.sin(v[:,0]*3.+o1[0]))*3-2.1,0,1)*(nn[:,2]<.55);k=k*(1-.20*st[:,None])
        m=np.clip((nn[:,2]-.72)*5+(q-.5)*1.6+.55*np.sin(v[:,0]*17+o1[1])*np.sin(v[:,1]*15+o1[2])+mossy*2-1.3,0,1)*(z>.12);g=np.array((.20,.40,.045))*(.75+.5*q[:,None]);k=k*(1-m[:,None])+g*m[:,None];w=np.clip((.10+wet*.18-z)/.12,0,1)[:,None]*.45;return np.clip(k*(1-w)+np.array((.20,.15,.13))*w,0,1)
    return clay(P,shiny('rock',.48,.22,.04,(9,.016)),paint,[(lambda p:p[...,2]+.02,(.3,.25,.25),.01)] if flat else (),k=2.35*s,res=.0062,name='rock')
def pebble(s,sd,n=3):return boulders(s,sd,n,.34,flat=True)
def studs(s,sd,c,k=22,rough=.14,emit=0.):
    """lumps of ore set in the stones"""
    r=np.random.default_rng(sd+50);m=mt(tuple(x*.55 for x in c),c,7.,rough,met=.35,coat=1.,emit=emit);L=K.Lot(2)
    for (x,y,q),nn in zip(((0,.05,.46),(.36,-.16,.26),(-.34,-.12,.24)),(k,k//2,k//2)):
        a0=r.uniform(-2.4,-.8)
        for i in range(nn):a=a0+r.normal(0,.55);e=r.uniform(.15,1.25);p=V(x,y,q*.50)*s+V(cos(a)*cos(e)*1.12,sin(a)*cos(e)*.95,sin(e)*.80)*q*s*.97;u=r.uniform(.035,.065)*s;L.box(p,(u,u*.8,u*.75),K.eul(*r.uniform(0,6,3)),.25)
    L.done('ore',m,.016)
def crystals(s,sd,c,live=True):
    pebble(s*.86,sd,3);r=np.random.default_rng(sd);m=NT('gem');fr=m.n('LayerWeight');m.set(Base_Color=c,Roughness=.06,Coat_Weight=1.,Emission_Color=m.mix(fr.outputs[1],c,tuple(min(1,x+.25) for x in c)),Emission_Strength=.75);L=K.Lot(2);mm=m.m if live else mt((.25,.22,.22),(.42,.38,.36),5.,.3,coat=.5)
    for i in range(10 if live else 6):a=i*2.4;q=.05+.30*(i/10);b=V(cos(a)*q,sin(a)*q-.06,.30-.20*q)*s;h=r.uniform(.42,.78)*(1-q)*(1 if live else .28)*s;d=V(cos(a)*q*1.3,sin(a)*q*1.3-.1,1.);w=(.062+.03*(i%3==0))*s;L.pole(b,b+d*h*.70,w*.9,w,6);L.pole(b+d*h*.70,b+d*h,w,.004,6)
    L.done('cr',mm,.006);live and K.bulb((0,-.4,.65),14,c,.25)
def yew_(s,sd):
    """old, dark and low, on a trunk like twisted rope, hung with red berries"""
    r=np.random.default_rng(sd);L=K.Lot(1);B=mt((.10,.045,.030),(.30,.14,.09),6.,.4,coat=.35,st=(5,5,.7),bump=.03)
    for j in range(4):a=j*1.57+.4;limb('tk',smooth([(cos(a)*.13*s,sin(a)*.13*s,-.05),(cos(a+.9)*.12*s,sin(a+.9)*.12*s,.45*s),(cos(a+1.6)*.30*s,sin(a+1.6)*.30*s,1.0*s)],16),lin(.15*s,.09*s,16),B,14)
    C=[((0,0,1.38),.62)]+[((.60*cos(a),.56*sin(a),1.12+.08*sin(a*3)),.42) for a in lin(.3,6.58,8)[:-1]]
    for c,q in C:c=tuple(np.array(c)*s);q*=s;orb(c,q*.88,mt((.006,.040,.022),rough=.8),(1,1,.82));ball(L,c,q,int(440*(q/.45/s)**2),.150*s,r,.85,.85,.34,-.55)
    L.done('lf',leafm((.010,.100,.055),(.040,.230,.110)).m,0,True);m=mt((.62,.010,.03),(.94,.06,.06),5.,.12,coat=1.)
    for i in range(30):a=-pi/2+r.normal(0,1.2);z=r.uniform(.98,1.55);w=(.98 if z<1.3 else .74)*s;orb((cos(a)*w,sin(a)*w*.95,z*s),.050*s,m,seg=12)
    return 1.
def herb(n,k):
    """a knee-high bush: holly or myrtle"""
    r=np.random.default_rng(n+5);L=K.Lot(1);s=1.+.16*n
    for c,q in(((0,0,.20),.25),((.17,-.04,.13),.17),((-.17,.02,.14),.18)):c=tuple(np.array(c)*s);q*=s;orb(c,q*.86,mt((.01,.06,.015) if k=='holly' else (.06,.11,.06),rough=.8),(1,1,.85));ball(L,c,q,int((120 if k=='holly' else 190)*(q/.25/s)**2),(.125 if k=='holly' else .088)*s,r,.85,cut=-.3)
    L.done('lf',leafm(*(((.008,.110,.030),(.040,.290,.075)) if k=='holly' else ((.14,.26,.15),(.34,.50,.30)))).m,0,True)
    for i in range(16 if k=='holly' else 14):
        a=-pi/2+r.normal(0,1.1);e=r.uniform(.25,1.3);p=V(cos(a)*.30*cos(e),sin(a)*.27*cos(e),.20+.25*sin(e))*s
        if k=='holly':orb(tuple(p),.036*s,mt((.70,.010,.02),(.96,.06,.05),5.,.12,coat=1.),seg=12)
        else:[orb(tuple(p+V(cos(b)*.026,-.01,sin(b)*.026)*s),.021*s,mt((1.,.96,.94),(1.,.86,.90),5.,.3,coat=.6),(1,.6,1),10) for b in lin(0,2*pi,6)[:-1]];orb(tuple(p+V(0,-.022,0)*s),.014*s,mt((1.,.72,.10),rough=.3),seg=8)
    return 1.25
def weed(n):
    """kelp: fat ribbons with bladders, standing up"""
    r=np.random.default_rng(n+3);m=mt((.08,.16,.012),(.34,.40,.040),5.,.16,coat=1.);o=mt((.55,.42,.06),(.85,.66,.14),5.,.12,coat=1.)
    for i in range(7+2*n):
        a=i/(7+2*n)*2*pi+r.normal(0,.2);d=V(cos(a),sin(a)*.8,0);h=r.uniform(.34,.56)*(1+.1*n);e=V(-sin(a),cos(a),0);X=[]
        for u in lin(0,1,14):c=d*(.05+.20*u+.06*sin(u*6+i))+V(0,0,h*sin(u*1.75));X.append([c+e*v*.058*sin(min(1,u*.9+.12)*2.95)+V(0,0,.012*sin(u*19)*abs(v)) for v in(-1,-.5,0,.5,1)])
        grid('fr',np.array(X),m,False,1,.014);[orb(tuple(np.array(X[k][2])+d*.02),.026,o,seg=12) for k in(6,10)]
    return 1.25
def willow(s,sd):
    """long gold-green hair hanging to the ground"""
    r=np.random.default_rng(sd);trunk([(0,0,-.05),(.10*s,0,.55*s),(-.04*s,0,1.15*s),(0,0,1.70*s)],.20*s,.10*s);roots(s*.9,.20,mt((.16,.075,.032),(.42,.23,.115),6.,.4,coat=.35));C=[((0,0,1.95),.50),((.45,-.05,1.78),.36),((-.45,.03,1.80),.36),((.05,-.42,1.74),.34),((0,.40,1.80),.34)];L=K.Lot(1);M=leafm((.20,.38,.030),(.50,.66,.070)).m
    for c,q in C:c=tuple(np.array(c)*s);orb(c,q*.9*s,mt((.10,.19,.012),rough=.8),(1,1,.72));ball(L,c,q*s,int(300*(q/.4)**2),.17*s,r,.72,.8,.36,.05)
    for i in range(46):      # the curtains
        a=i/46*2*pi+r.normal(0,.05);R=(.74+.16*r.random())*s;x,y=cos(a)*R,sin(a)*R*.95;z1=(1.72-.20*r.random())*s;z0=(.30+.45*r.random())*s;n=9
        for j in range(n):
            u=j/(n-1);p=V(x*(1+.10*sin(u*2.6)),y*(1+.10*sin(u*2.6)),z1+(z0-z1)*u);l=.21*s*(1-.35*u);d=V(cos(a)*.25,sin(a)*.25,-1.);d/=np.linalg.norm(d);e=V(-sin(a),cos(a),0);nn=V(cos(a),sin(a),.2);L.grid(np.array([[p+d*l*v+e*w*l*.36*sin(min(1,v+.05)*pi)+nn*(.03*(1-abs(w))+.02*(j%2)) for w in(-1,0,1)] for v in lin(0,1,5)]))
    L.done('lf',M,0,True);return 1.
def thorn(s,sd):
    """blackthorn: black twisted limbs, white blossom, and blue sloes"""
    r=np.random.default_rng(sd);b=mt((.035,.020,.030),(.14,.075,.095),6.,.32,coat=.6);E=[]
    for j in range(5):
        a=j*1.257+r.normal(0,.2);P=smooth([(cos(a)*.05,sin(a)*.05,-.05),(cos(a)*.20*s,sin(a)*.20*s,.50*s),(cos(a+.5)*.52*s,sin(a+.5)*.50*s,.92*s),(cos(a+.3)*.66*s,sin(a+.3)*.62*s,1.28*s)],16);limb('b',P,lin(.095*s,.030*s,16),b,12);E+=[P[-1],P[11]]
        for k in(5,8,10,12,14):q=r.uniform(0,6.28);d=V(cos(q),sin(q),.5);limb('th',np.array([P[k],P[k]+d*.15*s]),[.030*s,.003],b,8)
    L=K.Lot(1)
    for p in E+[V(0,0,1.25*s)]:q=.27*s;orb(tuple(p),q*.8,mt((.05,.10,.05),rough=.8),(1,1,.8));ball(L,tuple(p),q,110,.12*s,r,.85,.6,.42,-.4)
    L.done('lf',leafm((.05,.17,.07),(.16,.36,.14)).m,0,True);w=mt((.96,.92,.94),(1.,.98,1.),4.,.3,coat=.6);y=mt((1.,.75,.15),rough=.3);k=mt((.03,.05,.20),(.10,.14,.42),5.,.15,coat=1.)
    for i in range(44):
        p=E[r.integers(len(E))] if i%5 else V(0,0,1.25*s);a=-pi/2+r.normal(0,1.2);e=r.uniform(0,1.3);p=p+V(cos(a)*cos(e),sin(a)*cos(e),sin(e)*.85)*.30*s
        if i%3:[orb(tuple(p+V(cos(t)*.036,0,sin(t)*.036)*s),.027*s,w,(1,.5,1),10) for t in lin(0,2*pi,6)[:-1]];orb(tuple(p+V(0,-.020*s,0)),.016*s,y,seg=8)
        else:orb(tuple(p),.048*s,k,seg=12)
    return 1.
def ironwood(s,sd):
    """tall, straight, blue-black, with copper leaves"""
    r=np.random.default_rng(sd);m=mt((.07,.10,.16),(.24,.31,.42),6.,.22,coat=.9,st=(5,5,.7),bump=.03);trunk([(0,0,-.05),(.02*s,0,1.2*s),(0,0,2.5*s)],.19*s,.10*s,(.07,.10,.16),(.24,.31,.42),.22);roots(s,.20,m);L=K.Lot(1)
    for c,q in(((0,0,2.72),.44),((.42,-.06,2.34),.33),((-.42,.04,2.30),.33),((.02,-.36,2.16),.30),((.0,.34,2.30),.30),((.30,-.10,1.72),.24),((-.30,-.06,1.62),.22)):c=tuple(np.array(c)*s);q*=s;orb(c,q*.88,mt((.14,.045,.012),rough=.8),(1,1,.82));ball(L,c,q,int(330*(q/.4/s)**2),.155*s,r,.82,.8,.40,-.55)
    L.done('lf',leafm((.46,.13,.030),(.88,.36,.085)).m,0,True);return 1.
T={}
for i,(s,sd) in enumerate(((1.,3),(1.22,11),(.88,23))):T[f'pine{i}']=lambda s=s,sd=sd:pine(s,sd)
for i,(s,sd) in enumerate(((1.,3),(1.14,8))):T[f'oak{i}']=lambda s=s,sd=sd:oak(s,sd);T[f'birch{i}']=lambda s=s,sd=sd:birch(s,sd+2);T[f'bush{i}']=lambda s=s,sd=sd:bush_(s*1.25,sd);T[f'bush{i}x']=lambda s=s,sd=sd:bush_(s*1.25,sd,False);T[f'stone{i}']=lambda s=s,sd=sd:pebble(s,sd)
for k,c in(('copper',(.98,.42,.12)),('iron',(.72,.13,.06)),('coal',(.05,.05,.06)),('silver',(.86,.91,1.)),('nacre',(.55,.86,.86))):
    for i,(s,sd) in enumerate(((1.12,k.__len__()*7+1),(1.0,k.__len__()*9+4))):
        T[f'{k}{i}']=lambda s=s,sd=sd,c=c:(pebble(s,sd),studs(s,sd,c),1.)[2];T[f'{k}{i}x']=lambda s=s,sd=sd:pebble(s,sd)
for k,c in(('gstorm',(.10,.45,1.)),('gfire',(1.,.26,.02)),('glight',(1.,.80,.25)),('gblood',(.90,.02,.07))):
    for i,s in enumerate((1.1,1.25)):
        for x in('','x'):T[f'{k}{i}{x}']=lambda s=s,c=c,x=x,i=i:crystals(s,i+5,c,not x)

for i,(s,sd) in enumerate(((1.12,4),(1.28,9))):T[f'yew{i}']=lambda s=s,sd=sd:yew_(s,sd)
for n in(0,1):T[f'holly{n}']=lambda n=n:herb(n,'holly');T[f'myrtle{n}']=lambda n=n:herb(n,'myrtle');T[f'kelp{n}']=lambda n=n:weed(n)
T.update(GP.T)
for i,(s,sd) in enumerate(((1.,5),(1.16,9))):T[f'willow{i}']=lambda s=s,sd=sd:willow(s,sd);T[f'thorn{i}']=lambda s=s,sd=sd:thorn(s*1.05,sd);T[f'ironw{i}']=lambda s=s,sd=sd:ironwood(s*.95,sd)
