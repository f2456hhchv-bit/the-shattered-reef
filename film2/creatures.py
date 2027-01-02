# Little End's creatures. python3 creatures.py look | sprites OUT [names]
import sys,os;from sprites import *;import beast as B,kit3d as K
V3=lambda *a:np.array(a,float)
def limb(name,P,R,m,k=14,flat=1.,sub=1):
    """a jointed tube that swells and tapers"""
    P=np.array(P,float);R=np.array(R,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=np.cross(T[0],[.13,.2,1.]);u/=np.linalg.norm(u);X=[];th=np.linspace(0,6.283,k,endpoint=False)
    for p,r,t in zip(P,R,T):u=u-t*(u@t);u/=np.linalg.norm(u);w=np.cross(t,u);X.append([p+r*(u*math.cos(a)+w*math.sin(a)*flat) for a in th])
    return grid(name,np.array(X),m,True,sub)
def smooth(P,n=18):from scipy.interpolate import CubicSpline;P=np.array(P,float);return CubicSpline(np.linspace(0,1,len(P)),P)(np.linspace(0,1,n))
def shellm(a,b,rough=.38,bump=.010):
    m=NT('chitin');n=m.noise(9,9,.68);p=m.vor(46,feature='F1');c=m.mix(m.ramp(n,.32,.68),a,b);c=m.mix(m.math('MULTIPLY',m.ramp(p,.22,.10),.55),c,tuple(min(1,x*1.9+.03) for x in b));m.set(Base_Color=c,Roughness=rough,Coat_Weight=.35,Coat_Roughness=.2,Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',m.ramp(p,.25,.05),.6)),bump,.9));return m.m
def claw(c,dr,up,L,open_,m,tip):
    """a pincer: a fat palm, a fixed finger and a hinged one"""
    d=V3(*dr);d/=np.linalg.norm(d);u=V3(*up);u=u-d*(u@d);u/=np.linalg.norm(u);c=V3(*c);f=lambda a,b_:c+d*a*L+u*b_*L
    limb('palm',[f(0,0),f(.10,.01),f(.26,.03),f(.44,.03),f(.58,0)],np.array([.06,.13,.20,.19,.10])*L,m,16,.72);a=open_
    limb('fing',[f(.44,-.09),f(.62,-.14),f(.82,-.10),f(1.0,.0)],np.array([.11,.085,.055,.008])*L,tip,12,.75);r=lambda x,y:f(.46+x*math.cos(a)-y*math.sin(a),.10+x*math.sin(a)+y*math.cos(a));limb('thumb',[r(0,0),r(.18,.06),r(.38,.03),r(.56,-.10)],np.array([.10,.085,.055,.008])*L,tip,12,.75)
    t=Kf((.55,.45,.34));[limb('tooth',[f(x,-.06),f(x+.005,.0)],[.018*L,.002*L],t,6,1.,0) for x in(.58,.66,.74,.82)]
Kf=B.Kflat
def crab(f,big=False):
    ph=f/8*6.283;at=math.sin((f-8)/3*math.pi) if 8<=f<12 else 0;m=shellm((.13,.022,.012),(.40,.082,.040));tip=shellm((.20,.045,.022),(.56,.16,.085));z=.235+.012*math.sin(ph*2)*(f<8)+.05*at
    if not big:B.sculpt('carapace',[(B.ell((0,0,z),(.300,.215,.115)),(1,1,1),.01),(B.ell((0,-.06,z+.035),(.225,.155,.090)),(1,1,1),.05)]+[(B.ell((s*(.20+.03*i),-.13+.075*i,z+.02),(.055,.050,.030)),(1,1,1),.02) for s in(-1,1) for i in range(3)],m,None,.0075,.42)
    for s in(-1,1):
        for i in range(4):
            a=-.35+.42*i;q=ph+i*1.57+(0 if s>0 else 3.14);lf=max(0,math.sin(q))*.075*(f<8);sw=math.cos(q)*.065*(f<8);b=V3(s*.20,-.06+.085*i,z-.02);k=b+V3(s*(.17+.015*i),-.03+.07*i+sw*.6,.085+lf*.8);e=V3(s*(.47-.035*abs(i-1.2)),-.10+.155*i+sw,.0+lf);P=smooth([b,b+(k-b)*.55+V3(0,0,.03),k,k+(e-k)*.55+V3(s*.03,0,-.02),e],16);limb('leg',P,np.interp(np.linspace(0,1,16),[0,.25,.45,.52,.8,1],[.032,.036,.024,.027,.015,.003]),m,10)
        # the arms come round to the front; they open and lunge when it strikes
        b=V3(s*.20,-.13,z+.01);el=V3(s*(.33-.05*at),-.21-.08*at,z+.04+.10*at);wr=V3(s*(.27-.03*at),-.29-.20*at,z-.03+.12*at);limb('arm',smooth([b,el,wr],12),np.interp(np.linspace(0,1,12),[0,.4,.55,1],[.045,.056,.050,.050]),m,12);claw(wr,(-s*.35+.1*s*at,-1,.05),(0,0,1),.36*(1.12 if s>0 else .92),.20+.75*at+(.08*math.sin(ph) if f<8 else 0),m,tip)
        o=V3(s*.075,-.185,z+.065);limb('stalk',[o,o+V3(s*.012,-.022,.045),o+V3(s*.02,-.032,.085)],[.016,.014,.016],m,10);B.eye(tuple(o+V3(s*.021,-.036,.102)),.027,(.010,.008,.008),look=(s*.4,-1,.25),white=(.010,.008,.008),ir=.9)
def goose(f):
    ph=f/8*6.283;at=math.sin((f-8)/3*math.pi) if 8<=f<12 else 0;W_=(.80,.79,.75);G_=(.55,.55,.54);bo=.012*math.sin(ph*2)*(f<8);z=.40+bo;O=NT('bill');O.set(Base_Color=O.mix(O.noise(30,5),(.60,.22,.022),(.85,.40,.06)),Roughness=.4);mt=B.skinmat('goosem',.7,(50,.003))
    N=smooth([(0,-.19,z+.04),(0,-.30,z+.13),(0,-.315-.13*at,z+.28-.14*at),(0,-.33-.28*at,z+.43-.30*at)],9);parts=[(B.ell((0,.0,z),(.155,.255,.145)),W_,.02),(B.cap((0,.18,z+.03),(0,.36,z+.09),.085,.020),W_,.06),(B.ell((0,-.13,z-.02),(.125,.13,.125)),W_,.06)]+[(B.cap(N[i],N[i+1],.062-.0035*i,.062-.0035*(i+1)),W_,.03) for i in range(8)]+[(B.ell(N[-1]+[0,-.012,.012],(.050,.066,.050)),W_,.02)]
    _,v,n,c=B.sculpt('goose',[(lambda P,f_=f_:f_(P+V3(0,-.12,.45)),c_,k_) for f_,c_,k_ in parts],mt,None,.0085,.60);bpy.data.objects['goose'].location=(0,-.12,.45);h=N[-1]+V3(0,-.065,.006);op=.05*at
    o=B.fur('down',v,n,c,26000,.026,lambda p,q:np.stack([0*p[:,0],1+0*p[:,0],-.25+0*p[:,0]],1),.0022,.05,2);o.location=(0,-.12,.45)
    limb('bill1',[h,h+V3(0,-.045,-.004+op*.3),h+V3(0,-.092,-.018+op*.6)],[.030,.022,.006],O.m,12,.62);limb('bill2',[h+V3(0,.004,-.016),h+V3(0,-.040,-.022-op),h+V3(0,-.080,-.030-op*1.6)],[.021,.016,.004],O.m,10,.5)
    for s in(-1,1):
        B.eye(tuple(N[-1]+V3(s*.040,-.030,.022)),.0105,(.01,.01,.012),look=(s*1.,-.5,.1),white=(.01,.01,.012),ir=.9)
        # wings: tucked in, or thrown open when it goes for you
        fm=NT('feather');g=fm.n('NewGeometry').outputs['Random Per Island'];fm.set(Base_Color=fm.mix(g,(.44,.44,.44),(.82,.81,.78)),Roughness=.75);L=K.Lot(3)
        for i in range(16):
            u=i/15
            if at<.05:b=V3(s*(.140+.016*math.sin(u*3)),-.10+.15*u,z+.085-.075*u);d=V3(s*.05,1.,.04-.10*u);l=.20+.13*u;nn=V3(s*1.,-.05,.25)
            else:sp=.15+u*1.25;b=V3(s*(.12+.26*u*at),-.06-.05*u*at,z+.08+.20*u*at);d=V3(s*math.sin(sp),.9*math.cos(sp)+.25,.30*at*u+.15);l=.20+.15*u;nn=V3(0,-.3,1.)
            d/=np.linalg.norm(d);w=np.cross(d,nn);w/=np.linalg.norm(w);nn=np.cross(w,d);X=np.array([[b+d*l*t+w*q*.040*math.sin(min(1,t*1.1+.12)*3.0)**.6+nn*(.006*(1-q*q)+.006*(i%2)) for q in(-1,-.5,0,.5,1)] for t in np.linspace(0,1,9)]);L.grid(X)
        L.done('wing',fm.m,0,True,1,.003)
        q=ph+(0 if s>0 else 3.14);lf=max(0,math.sin(q))*.06*(f<8);sw=-math.cos(q)*.075*(f<8);b=V3(s*.065,.03,z-.11);an=V3(s*.068,.02+sw,.035+lf);limb('shank',smooth([b,(b+an)/2+V3(0,.03,0),an],9),[.022,.019,.016,.014,.013,.013,.013,.013,.014],O.m,9)
        for t in(-.55,0,.55):limb('toe',[an,an+V3(math.sin(t)*.055,-math.cos(t)*.055,-.018),an+V3(math.sin(t)*.105,-math.cos(t)*.105,-.028)],[.012,.010,.004],O.m,7)
        mesh('web',[tuple(an+V3(0,0,-.008))]+[tuple(an+V3(math.sin(t)*.098*(1 if abs(t) in(0,.55) else .82),-math.cos(t)*.098*(1 if abs(t) in(0,.55) else .82),-.026)) for t in(-.55,-.28,0,.28,.55)],[[0,i,i+1] for i in range(1,5)],O.m,False)
def bellm():
    m=NT('bellm');P=m.obj();n=m.noise(3.2,10,.7);d=m.n('Mapping');d.inputs['Scale'].default_value=(4,4,.8);m.l(P,d.inputs[0]);dr=m.n('TexNoise');dr.inputs['Scale'].default_value=1.6;dr.inputs['Detail'].default_value=9;dr.inputs['Roughness'].default_value=.68;m.l(d.outputs[0],dr.inputs['Vector']);v=m.ramp(m.math('ADD',m.math('MULTIPLY',dr.outputs[0],.65),m.math('MULTIPLY',n,.42)),.50,.60);c=m.mix(m.ramp(n,.3,.7),(.30,.155,.040),(.66,.41,.125));c=m.mix(v,c,m.mix(m.noise(14,7,.7),(.030,.145,.135),(.13,.36,.31)));m.set(Base_Color=c,Metallic=m.math('SUBTRACT',1.,v),Roughness=m.math('ADD',.27,m.math('MULTIPLY',v,.55)),Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',v,.5)),.025,.8));return m.m
def boss(f):
    """a hermit crab that has made its home in one of the ten bells"""
    hid=f==12;ph=f/8*6.283;at=math.sin((f-8)/3*math.pi) if 8<=f<12 else 0;m=bellm();u=np.array([0,.03,.10,.22,.40,.58,.74,.86,.94,1.]);r=np.array([.16,.30,.345,.36,.395,.465,.57,.69,.80,.835]);H_=1.62;th=np.linspace(0,6.283,90,endpoint=False);uu=np.linspace(0,1,70);rr=np.interp(uu,u,r);from scipy.ndimage import gaussian_filter1d as g1;rr=g1(rr,1.6);rr+=.022*np.exp(-((uu-.16)/.012)**2)+.020*np.exp(-((uu-.79)/.012)**2)+.020*np.exp(-((uu-.845)/.012)**2)+.014*np.exp(-((uu-.985)/.02)**2)
    X=np.array([[(math.cos(a)*q,math.sin(a)*q,H_*(1-k)) for a in th] for k,q in zip(uu,rr)]);b0=set(bpy.data.objects);grid('bell',X,m,True,1,.035);B.lathe('crown',[(.001,H_+.045),(.12,H_+.042),(.20,H_+.022),(.25,H_-.02),(.26,H_-.06)],m,40);ir=K.iron((.16,.17,.18),.5);q=np.linspace(0,6.283,30,endpoint=False);tube('ring',np.array([(math.cos(a)*.13,0,H_+.14+math.sin(a)*.13) for a in q]),.035,ir,True)
    bn=Kf((.34,.33,.30),.9);g=np.random.default_rng(4)
    for i in range(26):   # barnacles, from a hundred years under the sea
        a=g.uniform(0,6.28);k=g.uniform(.35,.95);q=np.interp(k,uu,rr);p=V3(math.cos(a)*q,math.sin(a)*q,H_*(1-k));n=V3(math.cos(a),math.sin(a),.3);s=g.uniform(.018,.040);o=cylm('barn',p-n*.01,p+n*s*1.1,s,bn,9,s*.45)
    bell=[o for o in set(bpy.data.objects)-b0];piv=link(bpy.data.objects.new('bellroot',None));bpy.context.view_layer.update()
    for o in bell:o.parent=piv
    if hid:return
    w=.035*math.sin(ph)*(f<8);piv.location=(0,.50,.30+.02*math.sin(ph*2)*(f<8));piv.rotation_euler=(-.62+.10*at,w,w*.5)
    m2=shellm((.10,.020,.012),(.33,.075,.038),.42,.016);tip=shellm((.17,.042,.022),(.50,.15,.080),.4,.014);z=.50+.02*math.sin(ph*2)*(f<8)
    _=B.sculpt('front',[(B.ell((0,-.02,0),(.36,.34,.24)),(1,1,1),.02),(B.ell((0,-.22,.04),(.27,.22,.19)),(1,1,1),.08),(B.cap((0,.1,-.02),(0,.42,.12),.30,.24),(1,1,1),.08)],m2,None,.013,.75);bpy.data.objects['front'].location=(0,-.22,z)
    for s in(-1,1):
        for i in range(3):
            a=i;q=ph+i*2.09+(0 if s>0 else 3.14);lf=max(0,math.sin(q))*.16*(f<8);sw=math.cos(q)*.12*(f<8);b=V3(s*.26,-.28+.16*i,z-.02);k=b+V3(s*(.38+.05*i),-.10+.20*i+sw*.6,.36+lf);e=V3(s*(1.00-.05*i),-.55+.42*i+sw,0.+lf);P=smooth([b,b+(k-b)*.5+V3(0,0,.07),k,k+(e-k)*.5+V3(s*.06,0,-.03),e],22);limb('leg',P,np.interp(np.linspace(0,1,22),[0,.25,.44,.52,.8,1],[.075,.085,.062,.072,.045,.008]),m2,14)
        big=1.25 if s>0 else .92;b=V3(s*.27,-.42,z+.02);el=V3(s*(.56-.10*at),-.66-.12*at,z+.16+.45*at);wr=V3(s*(.40-.02*at),-.90-.34*at,z-.02+.55*at);limb('arm',smooth([b,el,wr],14),np.interp(np.linspace(0,1,14),[0,.4,.55,1],[.09,.115,.10,.095]),m2,16);claw(wr,(-s*.25,-1,.05-.25*at),(0,0,1),.62*big,.20+.80*at+(.07*math.sin(ph+s) if f<8 else 0),m2,tip)
        o=V3(s*.12,-.60,z+.14);limb('stalk',smooth([o,o+V3(s*.03,-.05,.11),o+V3(s*.05,-.07,.22)],8),[.034]*8,m2,12);B.eye(tuple(o+V3(s*.052,-.085,.262)),.062,(.60,.36,.04),look=(s*.25,-1,.0),white=(.80,.76,.66),ir=.62,pr=.5)
        tube('feel',smooth([(s*.07,-.60,z+.06),(s*.20,-.95,z+.28+.04*math.sin(ph)),(s*.45,-1.25,z+.18)],20),.0085,tip)
def moth(f):
    """as big as a dog, and in love with the lamp"""
    ph=f/8*6.283;at=math.sin((f-8)/3*math.pi) if 8<=f<12 else 0;z=.78+.07*math.sin(ph)-.18*at;tl=-.15+.55*at;root=link(bpy.data.objects.new('mroot',None));b0=set(bpy.data.objects);D,L_=(.20,.14,.085),(.66,.56,.40)
    mt=B.skinmat('mothm',.8,(60,.003));_,v,n,c=B.sculpt('moth',[(B.ell((0,-.02,0),(.115,.125,.110)),L_,.02),(B.cap((0,.08,-.01),(0,.36,-.07),.090,.030),D,.06),(B.ell((0,-.165,.005),(.068,.060,.060)),D,.03)],mt,lambda v,n,c:c*(1-.45*(np.sin(v[:,1]*62)>.3)*(v[:,1]>.10))[:,None],.0075,.50);B.fur('mfur',v,n,c,30000,.040,lambda p,q:np.stack([0*p[:,0],1+0*p[:,0],-.1+0*p[:,0]],1),.0018,.08,3)
    for s in(-1,1):
        B.eye((s*.052,-.195,.018),.034,(.55,.08,.02),look=(s*.9,-1,.1),white=(.55,.08,.02),ir=.99,pr=.05);q=np.linspace(0,1,14);P=np.stack([s*(.03+.17*q),-.20-.13*q+.05*q*q,.05+.10*np.sin(q*2.2)],1);tube('ant',P,.005,Kf(D));C_=[]
        for i in range(2,14):
            for g in(-1,1):C_.append(np.array([P[i]+V3(s*.10*g*.4,-.5*.1,.10*g)*.55*w*(1-abs(q[i]-.5)*.9) for w in np.linspace(0,1,4)]))
        strands('comb',np.array(C_),.0032,.0012,Kf((.42,.33,.20)))
        fl=(math.sin(ph*2)*.85+.18) if f<8 else .9-1.5*at;m=NT('wing');u=m.attr('u');w=m.attr('w');n_=m.noise(30,7,.6);c_=m.mix(m.ramp(n_,.3,.7),(.34,.25,.15),(.66,.55,.38));band=m.math('ADD',u,m.math('MULTIPLY',m.noise(7,4),.10));c_=m.mix(m.ramp(band,.80,.86),c_,(.15,.095,.055));c_=m.mix(m.ramp(band,.90,.97),c_,(.55,.42,.26));e=m.attr('e');c_=m.mix(m.ramp(e,.20,.17),c_,(.10,.05,.03));c_=m.mix(m.ramp(e,.14,.12),c_,(.95,.60,.12));c_=m.mix(m.ramp(e,.07,.05),c_,(.03,.015,.01));m.set(Base_Color=c_,Roughness=.85,Sheen_Weight=.4,Emission_Color=(1.,.55,.10),Emission_Strength=m.math('MULTIPLY',m.ramp(e,.13,.08),1.2))
        for (a0,a1,R,dz,cx) in((-.75,.62,.62,.03,.60),(.45,1.50,.44,.0,.55)):
            X=[];U=[];E_=[]
            for t in np.linspace(0,1,26):
                for k in np.linspace(0,1,26):
                    a=a0+(a1-a0)*k;r=R*(1-.16*(2*k-1)**2+.03*math.cos(k*22))*t;x,y=math.cos(a)*r,math.sin(a)*r;h=x*math.sin(fl)+.05*math.sin(t*3);X.append((s*(.07+x*math.cos(fl)),y*1.-.02,.05+dz+h));U.append(t);am=(a0+a1)/2-.10;E_.append(math.hypot(x-math.cos(am)*R*cx,y-math.sin(am)*R*cx)/R*1.15)
            o=grid('wing',np.array(X).reshape(26,26,3),m.m,False,1,.004)
            for nm_,A in(('u',U),('e',E_)):q_=o.data.attributes.new(nm_,'FLOAT','POINT');q_.data.foreach_set('value',np.array(A,'f4'))
        for i in range(3):b=V3(s*.05,-.08+.06*i,-.08);limb('leg',smooth([b,b+V3(s*.10,-.03,-.06-.04*at),b+V3(s*.09,-.06-.10*at,-.17)],9),[.011]*8+[.004],Kf(D),8)
    for o in set(bpy.data.objects)-b0:
        if o.parent is None:o.parent=root
    root.location=(0,0,z);root.rotation_euler=(tl,0,.0)
def leechskin():
    m=NT('leech');a=m.attr('t');P=m.obj();n=m.noise(9,9,.68);c=m.mix(m.ramp(n,.3,.7),(.060,.010,.014),(.235,.034,.040));c=m.mix(m.math('MULTIPLY',m.ramp(m.math('SINE',m.math('MULTIPLY',a,150.)),-.2,-.9),.65),c,(.030,.006,.010));st=m.vor(9.,P);c=m.mix(m.math('MULTIPLY',m.ramp(st,.22,.14),.65),c,(.40,.15,.050));m.set(Base_Color=c,Roughness=.16,Coat_Weight=.8,Coat_Roughness=.08,Subsurface_Weight=.15,Subsurface_Scale=.03,Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',m.math('SINE',m.math('MULTIPLY',a,150.)),.8)),.016,1.));return m.m
def worm(P,R,m,gape,rings=46):
    """a leech along a line, with its round mouth at the far end"""
    P=smooth(P,rings);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];t=np.linspace(0,1,rings);rr=np.interp(t,*R)*(1+.045*np.sin(t*150));u=np.cross(T[0],[.13,.2,1.]);u/=np.linalg.norm(u);th=np.linspace(0,6.283,26,endpoint=False);X=[]
    for p,r,d in zip(P,rr,T):u=u-d*(u@d);u/=np.linalg.norm(u);w=np.cross(d,u);X.append([p+r*(u*math.cos(a)+w*math.sin(a)) for a in th])
    r=rr[-1];p=P[-1];d=T[-1];lip=[(.10,1.06+.14*gape),(.24,1.0+.26*gape),(.28,.86+.22*gape)];inn=[(.20,.70+.20*gape),(.0,.56+.16*gape),(-.3,.34),(-.5,.02)];ring=lambda h,q:[p+d*h*r*1.3+r*q*(u*math.cos(a)+w*math.sin(a)) for a in th]
    o=grid('worm',np.array(X+[ring(*q) for q in lip]),m,True,1);tt=np.repeat(np.concatenate([t,[1.,1.,1.]]),26);q=o.data.attributes.new('t','FLOAT','POINT');q.data.foreach_set('value',(tt*(rings/46)).astype('f4'));g=NT('gum');g.set(Base_Color=g.mix(g.noise(20,6),(.30,.020,.025),(.62,.085,.075)),Roughness=.12,Coat_Weight=.8);grid('mouth',np.array([ring(*lip[-1])]+[ring(*q) for q in inn]),g.m,True,1);L=K.Lot(2)
    for (h,q),k,l in((inn[0],14,.46),(inn[1],10,.34)):
        for i in range(k):a=i/k*6.283+(l<.4)*.3;e=u*math.cos(a)+w*math.sin(a);b_=p+d*h*r*1.3+r*(q+.05)*e;L.pole(b_,b_+(-e*.85+d*.35)*r*l,r*.085,r*.008,7)
    L.done('teeth',Kf((.80,.74,.58),.3),0,True)
def leech(f):
    ph=f/8*6.283;at=math.sin((f-8)/3*math.pi) if 8<=f<12 else 0;hump=.5+.5*math.sin(ph) if f<8 else .3;w=.07*math.sin(ph);m=leechskin();worm([(w,.52-.10*hump,.075),(-w*.6,.26,.10+.16*hump),(w*.5,.0,.11+.03*hump),(0,-.20-.10*at,.20+.10*at),(0,-.30-.26*at,.42-.05*at)],([0,.08,.35,.7,.92,1],[.035,.085,.135,.125,.095,.098]),m,.25+.9*at);grid('foot',np.array([[(w+math.cos(a)*q,.52-.10*hump+math.sin(a)*q,z) for a in np.linspace(0,6.283,20,endpoint=False)] for q,z in((.10,.0),(.085,.03),(.03,.06))]),m,True,1)
def knot(f):
    """every leech in the Raw, tied in one knot round whatever it is they are feeding on"""
    hid=f==12;ph=f/8*6.283;at=math.sin((f-8)/3*math.pi) if 8<=f<12 else 0;m=leechskin();r=np.random.default_rng(6);br=1+.02*math.sin(ph)*(f<8)
    for i in range(17):   # the coils
        e=r.uniform(-.25,1.15);a0=r.uniform(0,6.28);sp=r.uniform(2.0,3.6)*(1 if i%2 else -1);R0=r.uniform(.78,.98)*br;tilt=r.uniform(-.55,.55);P=[]
        for q in np.linspace(0,1,9):a=a0+sp*q;el=e+tilt*math.sin(q*3.14*1.3);P.append((math.cos(a)*math.cos(el)*R0,math.sin(a)*math.cos(el)*R0*.95,max(.10,.10+math.sin(max(0,el))*.66*br+.05*math.sin(q*9+i))))
        R=r.uniform(.15,.225);X=smooth(P,60);t=np.linspace(0,1,60);T=np.gradient(X,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=np.cross(T[0],[.13,.2,1.]);G=[];th=np.linspace(0,6.283,20,endpoint=False)
        for p,d,k in zip(X,T,t):u=u-d*(u@d);u/=np.linalg.norm(u);w=np.cross(d,u);rr=R*(math.sin(min(1,max(0,min(k,1-k))*7)*1.571)**.7*.97+.03)*(1+.04*math.sin(k*170));G.append([p+rr*(u*math.cos(a)+w*math.sin(a)) for a in th])
        o=grid('coil',np.array(G),m,True,1);q=o.data.attributes.new('t','FLOAT','POINT');q.data.foreach_set('value',np.repeat(t*1.25+i*.13,20).astype('f4'))
    B.sculpt('core',[(B.ell((0,0,0),(.72,.70,.50)),(.1,.02,.02),.02)],m,None,.03,.95);bpy.data.objects['core'].location=(0,0,.25)
    bn=Kf((.62,.57,.45),.55);limb('bone',[(.30,-.62,.62),(.10,-.72,.78),(-.08,-.80,.96)],[.055,.045,.055],bn,12);[limb('kn',[(x,y,z),(x+.01,y,z+.05)],[.055,.05],bn,10) for x,y,z in((-.04,-.82,.97),(-.13,-.79,.97))];q=np.linspace(0,6.283,30,endpoint=False);tube('ring',np.array([(-.46+math.cos(a)*.12,-.90,.44+math.sin(a)*.12) for a in q]),.030,metal('gld',(.80,.52,.14),.25),True)
    if hid:return
    for i in range(7):
        a=-1.571+(i-3)*.72;c,d=math.cos(a),math.sin(a);H_=(1.55,1.30,1.45,1.72,1.40,1.32,1.58)[i];sw=.11*math.sin(ph+i*2.1)*(f<8);rk=1-.45*at;ou=.98+.06*(i%2)+.30*at;tip=(c*ou+sw*d*.9,d*ou-sw*c*.9,H_*rk*.80);worm([(c*.20,d*.20,.60),(c*.40-sw*d*.3,d*.40+sw*c*.3,.95),(c*(.46+.10*at)+sw*d*.4,d*(.46+.10*at)-sw*c*.4,1.16*(1-.12*at)*H_/1.4),(c*(.50+.35*at)+sw*d*.8,d*(.50+.35*at)-sw*c*.8,(H_+.06)*(1-.22*at)),tip],([0,.3,.75,.93,1],[.17,.155,.125,.108,.120]),m,.30+.75*at,52)
JOB=dict(moth=(moth,12,1.15,1.,(96,92,48,70)),leech=(leech,12,1.30,1.,(84,76,42,54)),knot=(knot,13,1.16,1.,(190,170,95,118)),crab=(crab,12,1.15,1.,(76,60,38,40)),goose=(goose,12,1.10,1.,(72,68,36,50)),boss=(boss,13,1.20,1.,(190,170,95,115)))
def one(nm,f,path):
    fn,nf,sc,_,(w,h,ox,oy)=JOB[nm];P_=w*2+8;ht=P_;s=stage(4,2,16,65,P_);b0=set(bpy.data.objects);fn(f);L=[o for o in bpy.data.objects if o not in b0 and o.parent is None];root=link(bpy.data.objects.new('cr',None));bpy.context.view_layer.update()
    for o in L:o.parent=root
    spin(root,0,8,4,2,sc,pad=P_,cell=w*2,oxy=(ox*2,oy*2+(w-h)));shoot(path+'.png');pd=int(w*1.5)+20;shade(path+'_s.png',8,4,pd,(int(pd*.36),int(pd*.62)))
if __name__=='__main__':
    a=sys.argv;from PIL import Image
    if a[1]=='look':
        R=[];g=(62,72,36)
        for nm,fs in(('moth',(0,2,10)),('leech',(0,10)),('knot',(0,10,12)),('crab',(0,10)),('goose',(0,10)),('boss',(0,10,12))):
            if len(a)>2 and nm not in a[2:]:continue
            for f in fs:
                t=time.time();one(nm,f,f'/tmp/c_{nm}{f}');q=np.asarray(Image.open(f'/tmp/c_{nm}{f}.png').convert('RGBA')).astype(float);R.append(q[...,:3]*(q[...,3:]/255)+np.array(g)*(1-q[...,3:]/255));print(nm,f,q.shape,round(time.time()-t,1),flush=True)
        w=max(q.shape[1] for q in R);Image.fromarray(np.concatenate([np.pad(q,((0,0),(0,w-q.shape[1]),(0,0))) for q in R]).astype('u1')).save('/tmp/cr.png')
    else:
        os.makedirs(a[2],exist_ok=True)
        for nm in a[3:] or JOB:
            for f in range(JOB[nm][1]):
                if not os.path.exists(f'{a[2]}/{nm}_{f}_s.png'):t=time.time();one(nm,f,f'{a[2]}/{nm}_{f}');print(nm,f,round(time.time()-t,1),flush=True)
