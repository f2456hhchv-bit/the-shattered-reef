# trees and bushes made of fat glossy leaves
from gloss import *;import wild as WI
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
def pebble(s,sd,n=3):
    """smooth speckled stones, like the shore's"""
    r=np.random.default_rng(sd);m=NT('sh');P=m.n('NewGeometry').outputs['Position'];q=m.noise(2.,4,.6,P);v=m.vor(5.5,P);m.set(Base_Color=m.mix(m.math('MULTIPLY',m.ramp(v,.24,.19),.6),m.mix(m.ramp(q,.3,.7),(.62,.40,.22),(.92,.72,.48)),(.80,.32,.15)),Roughness=.30,Coat_Weight=.5,Subsurface_Weight=.2,Subsurface_Scale=.06)
    for i,(x,y,q) in enumerate(((0,.05,.44),(.36,-.16,.25),(-.34,-.12,.23))[:n]):orb((x*s,y*s,q*s*.50),q*s*r.uniform(.95,1.1),m.m,(1.12,.95,.80),40)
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
T={}
for i,(s,sd) in enumerate(((1.,3),(1.22,11),(.88,23))):T[f'pine{i}']=lambda s=s,sd=sd:pine(s,sd)
for i,(s,sd) in enumerate(((1.,3),(1.14,8))):T[f'oak{i}']=lambda s=s,sd=sd:oak(s,sd);T[f'birch{i}']=lambda s=s,sd=sd:birch(s,sd+2);T[f'bush{i}']=lambda s=s,sd=sd:bush_(s*1.25,sd);T[f'bush{i}x']=lambda s=s,sd=sd:bush_(s*1.25,sd,False);T[f'stone{i}']=lambda s=s,sd=sd:pebble(s,sd)
for k,c in(('copper',(.98,.42,.12)),('iron',(.72,.13,.06)),('coal',(.05,.05,.06)),('silver',(.86,.91,1.)),('nacre',(.55,.86,.86))):
    for i,(s,sd) in enumerate(((1.12,k.__len__()*7+1),(1.0,k.__len__()*9+4))):
        T[f'{k}{i}']=lambda s=s,sd=sd,c=c:(pebble(s,sd),studs(s,sd,c),1.)[2];T[f'{k}{i}x']=lambda s=s,sd=sd:pebble(s,sd)
for k,c in(('gstorm',(.10,.45,1.)),('gfire',(1.,.26,.02)),('glight',(1.,.80,.25)),('gblood',(.90,.02,.07))):
    for i,s in enumerate((1.1,1.25)):
        for x in('','x'):T[f'{k}{i}{x}']=lambda s=s,c=c,x=x,i=i:crystals(s,i+5,c,not x)
