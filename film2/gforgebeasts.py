# eight creatures, each with its own way of being. frames 0-7 moving, 8-11 going for you. c: the two colours chosen for it
from gsunbeasts import *
def FA(p,a):return V(*p)*V(1,1,1)
def shl(P,nm,paint,at,rough=.16,coat=1.,cut=()):return clay([(f,c,b) for f,c,b in P],shiny(nm,rough,coat,.2),paint,cut,at=at)
from gsunkit import rk
SK=lambda c,r=.16:mt(tuple(x*.72 for x in c),c,6.,r,coat=1.)
def bites(c,u,w,n,l,m,up=-1):[rl('th',np.array([c+u*x,c+u*x+V(0,-.01,up*l*(1. if i%2 else .7))]),[l*.34,l*.03],m,8) for i,x in enumerate(lin(-w,w,n))]
def legs4(ph,w,xs,ys,z,r,m,foot,at=0.,k0=.10):
    for s in(-1,1):
        for i,y in enumerate(ys):q=ph+(0 if (s>0)==(i==0) else pi);lf=max(0,sin(q))*.08*w;sw=cos(q)*.09*w;b=V(s*xs,y,z);e=V(s*(xs+.05),y-.04+sw,.05+lf);rl('lg',smooth([b,(b+e)/2+V(s*k0,-.02,.03),e],10),lin(r*1.25,r,10),m,14);orb(tuple(e+V(0,-.05,-.012)),r*1.25,m,(1,1.3,.55),16);[rl('cw',np.array([e+V(t*r*.8,-.05-r*1.35,-.02),e+V(t*r*.95,-.05-r*2.0,-.030)]),[r*.26,r*.03],foot,8) for t in(-1,0,1)]
def rockback(f,c):
    """a snapping turtle that has sat so long there's a rock garden on it"""
    ph,at,w=ph_(f);z=.30+.015*sin(ph*2)*w;m=SK(c[0],.28);iv=mt((.80,.70,.50),(.98,.92,.76),5.,.2,coat=.9);legs4(ph,w,.33,(-.20,.34),z-.04,.095,m,iv)
    clay([(ell((0,.05,.02),(.40,.42,.17)),c[0],.01),(ell((0,.05,-.06),(.36,.38,.11)),c[1],.04)],shiny('tu',.26,.8,.2),None,at=(0,0,z));rk((0,.06,z+.02),(.72,.86,.58),7,.60)
    gr=mt((.07,.30,.02),(.28,.58,.06),9.,.35,coat=.4);[rk(p,(.30,.28,.34),sd,.45) for p,sd in(((-.20,-.02,z+.24),3),((.16,.24,z+.26),9))];[orb((x,y,z+h),.030,mt(q,rough=.3,coat=.6),seg=10) for x,y,h,q in((.05,-.12,.36,(1.,.45,.6)),(.12,.0,.39,(1.,.9,.5)),(-.02,.06,.41,(1.,.97,.95)))]
    hd=V(0,-.50-.20*at,z+.10+.03*at);rl('nk',smooth([(0,-.26,z+.02),(0,-.38,z+.04),hd],10),[.13]*10,m,16);clay([(ell((0,0,0),(.175,.175,.140)),c[0],.01),(ell((0,-.10,-.035),(.145,.130,.095)),c[0],.05),(ell((0,-.11,-.085),(.12,.11,.05)),c[1],.03)],shiny('th',.24,.9,.2),None,[(ell((0,-.205,-.060),(.130,.085,.012+.055*at)),(.45,.06,.08),.01)],at=tuple(hd));rl('be',np.array([hd+V(0,-.19,.0),hd+V(0,-.250,-.025),hd+V(0,-.245,-.085)]),[.055,.036,.006],iv,14);[eye1(hd+V(s*.100,-.085,.090),.062,(1.,.70,.06),lid=(s,m)) for s in(-1,1)];rl('tl',smooth([(0,.42,z-.02),(.05*sin(ph),.58,z-.06),(.12*sin(ph),.72,.12)],10),lin(.09,.015,10),m,12)
def pincushion(f,c):
    """a sea urchin out for a walk, on a great many small feet"""
    ph,at,w=ph_(f);z=.44+.03*sin(ph*2)*w+.08*at;r=np.random.default_rng(3);b=SK(c[0]);orb((0,0,z),.30,b,(1.05,1.,.92),36);s_=mt(tuple(x*.55 for x in c[1]),c[1],5.,.14,coat=1.);tp=mt((.96,.90,.80),(1.,.98,.92),5.,.2,coat=.8)
    for i in range(130):
        t=(i+.5)/130;a=i*2.39996;q=1-1.72*t;k=math.sqrt(max(0,1-q*q));d=V(cos(a)*k,sin(a)*k,q)
        if d[1]<-.55 and abs(d[2]-.05)<.62:continue
        L=.20+.05*(i%3)+.10*at;p=V(0,0,z)+d*V(.30,.285,.265);e=nz(d+V(.10*sin(ph+d[2]*3)*w,0,.10));rl('sp',np.array([p,p+e*L*.6,p+e*L]),[.027,.019,.004],s_,8);orb(tuple(p+e*L*.94),.011,tp,seg=6)
    [eye1((s*.115,-.265,z+.065),.092,(1.,.74,.10),look=0) for s in(-1,1)];mo=V(0,-.300,z-.085);orb(tuple(mo),.060+.05*at,mt((.30,.03,.08),rough=.3),(1.15,.35,.9));[rl('th',np.array([mo+V(cos(a)*1.1,-.03/.06,sin(a)*.85)*(.056+.045*at),mo+V(cos(a)*.35,-.05/.06,sin(a)*.30)*(.056+.045*at)]),[.017,.003],tp,8) for a in lin(.63,6.28+.63,6)[:-1]]
    for i in range(12):a=i/12*2*pi;q=ph+i*2.1;rl('ft',smooth([(.18*cos(a),.17*sin(a),z-.20),(.27*cos(a),.25*sin(a),z-.27),(.29*cos(a)+.03*cos(q)*w,.27*sin(a),.03+.05*max(0,sin(q))*w)],8),[.022]*8,b,8);orb((.29*cos(a)+.03*cos(q)*w,.27*sin(a),.022+.05*max(0,sin(q))*w),.036,b,(1,1,.55),12)
def gulper(f,c):
    """a mudskipper that is mostly mouth"""
    ph,at,w=ph_(f);hop=abs(sin(ph))*.10*w;z=.30+hop+.06*at;op=.07+.10*at;clay([(ell((0,-.10,.03),(.335,.310,.235)),c[0],.01),(cap((0,.12,.0),(0,.56,-.07),.20,.060),c[0],.08),(ell((0,-.14,-.09),(.29,.26,.13)),c[1],.05)],shiny('gu',.10,1.,.3),lambda v,n,q:(lambda k:q*(1-.55*k[:,None])+np.array((.10,.62,.66))*.55*k[:,None])(np.clip((np.sin(v[:,0]*29+1)*np.sin(v[:,1]*27)*np.sin(v[:,2]*31+1)-.35)*6,0,1)*(v[:,2]>-.02)),[(ell((0,-.42,-.045),(.275,.26,.025+op)),(.62,.10,.16),.02)],at=(0,0,z))
    t_=mt((.98,.95,.84),rough=.14,coat=1.);[rl('th',np.array([V(x,-.385+.85*x*x,z-.045+s*(.022+op)*(1-(x/.30)**2)**.5),V(x,-.395+.85*x*x,z-.045+s*((.022+op)*(1-(x/.30)**2)**.5-.060))]),[.019,.002],t_,8) for s in(-1,1) for x in lin(-.21,.21,7)];orb((0,-.25,z-.10-op*.4),.13,mt((.95,.40,.46),(1.,.58,.60),5.,.15,coat=1.),(1.2,1.1,.35))
    for s in(-1,1):rl('st',np.array([(s*.14,-.16,z+.18),(s*.155,-.20,z+.29)]),[.085,.075],SK(c[0]),14);eye1((s*.160,-.225,z+.315),.100,(1.,.66,.05),lid=(s,SK(c[0])));fm=mt(tuple(x*.8 for x in c[2]),c[2],6.,.16,coat=1.);q=ph+(0 if s>0 else pi);rl('ar',smooth([(s*.27,-.10,z-.04),(s*.42,-.16,z-.02),(s*.47,-.22+.07*cos(q)*w,.05+hop*.6)],9),lin(.090,.055,9),SK(c[0]),14);grid('pf',np.array([[V(s*.47,-.20+.07*cos(q)*w,.05+hop*.6)+V(s*.20*u*cos(a),-.20*u*sin(a)*1.,-.02*u+.01*sin(a*12)*u) for a in lin(-.5,2.1,26)] for u in lin(0,1,6)]),fm,False,1,.026)
    grid('df',np.array([[(0,-.04+.52*u,z+.22-.16*u+.24*v*sin(.3+u*2.6)*(1+.10*sin(u*34))) for v in lin(0,1,6)] for u in lin(0,1,36)]),fm,False,1,.022);grid('tf',np.array([[(.05*sin(ph)*w*u,.56+.20*u*(1-.3*v*v),z-.07+.24*v*u+.02) for v in lin(-1,1,13)] for u in lin(.05,1,7)]),fm,False,1,.022)
def lampbug(f,c):
    """a beetle with a lamp in its tail. it only wants somewhere dark"""
    ph,at,w=ph_(f);z=.27+.015*sin(ph*2)*w;k=SK((.16,.11,.16));gl=mt((.98,.80,.18),(1.,.94,.50),2.,.10,coat=1.,emit=1.5+1.5*at);orb((0,.42,z+.04+.08*at),.215,gl,(1,1.15,.90),26);[tube('rg',np.array([((.217-.02*abs(y-.42)*3)*cos(a),y,z+.04+.08*at+(.196-.02*abs(y-.42)*3)*sin(a)) for a in lin(0,2*pi,31)[:-1]]),.014,k,True) for y in(.40,.52)];lf=.10+.55*at
    for s in(-1,1):grid('wc',np.array([[(lambda P:V(s*(P[0]*cos(lf)+P[2]*sin(lf)*.4)+s*.012,P[1],z+.06+P[2]*1.+P[0]*sin(lf)*.8))(V(.285*sin(b)*sin(.12+u*2.9)**.55,-.18+.62*u,.235*cos(b)*sin(.12+u*2.9)**.55)) for b in lin(0,1.75,13)] for u in lin(0,1,18)]),SK(c[0],.08),False,1,.035);[orb((s*(.13+.05*i%2)*1.,y,z+.285-.03*i+.11*at),.042,SK(c[1]),(1,1,.3),14) for i,y in enumerate((-.04,.12,.26))]
    orb((0,.05,z),.24,k,(1,1.2,.75),24);orb((0,-.235,z+.05),.185,SK(c[0],.10),(1.1,.75,.95),26);H=V(0,-.385,z+.04);orb(tuple(H),.135,k,(1.1,.95,.95),24);[eye1(H+V(s*.095,-.070,.055),.075,(.30,.86,.60)) for s in(-1,1)]
    for s in(-1,1):
        rl('an',smooth([H+V(s*.05,-.05,.11),H+V(s*.16,-.15,.25),H+V(s*.27,-.14,.24)],10),lin(.018,.012,10),k,8);orb(tuple(H+V(s*.27,-.14,.24)),.034,gl,seg=12);rl('mn',smooth([H+V(s*.05,-.10,-.04),H+V(s*(.11+.05*at),-.20,-.05),H+V(s*(.03+.05*at),-.27,-.05)],9),lin(.034,.006,9),SK(c[1]),10)
        for i in range(3):q=ph+i*2.1+(0 if s>0 else pi);l=max(0,sin(q))*.07*w;sw=cos(q)*.07*w;b=V(s*.20,-.16+.17*i,z-.05);rl('lg',smooth([b,b+V(s*.17,-.05+.06*i+sw*.5,.05+l),V(s*(.47),-.28+.25*i+sw,.02+l)],12),lin(.040,.016,12),k,10)
def toad(f,c):
    """as old as the pond, and about the same shape"""
    ph,at,w=ph_(f);hop=abs(sin(ph))*.08*w;z=.31+hop;br=1+.05*sin(ph)*(1-w)+.10*at
    clay([(ell((0,.06,0),(.365,.370,.265)),c[0],.01),(ell((0,-.24,.02),(.30,.20,.19)),c[0],.07),(ell((0,-.22,-.10),(.29*br,.22*br,.15*br)),c[1],.05)]+[(ell((s*.17,-.22,.19),(.100,.095,.090)),c[0],.04) for s in(-1,1)]+[(ell((x,y,q),(.045,.045,.036)),tuple(t*1.25 for t in c[0]),.02) for x,y,q in((.10,.10,.235),(-.14,.16,.215),(.02,.26,.20),(.22,.05,.180),(-.24,.0,.180),(-.06,-.0,.250),(.17,.26,.155))],shiny('to',.20,.95,.25),None,at=(0,0,z))
    tube('mo',np.array([(x,-.432+1.15*x*x,z+.005+.55*x*x) for x in lin(-.25,.25,26)]),.011,mt(tuple(x*.25 for x in c[0]),rough=.4));[eye1((s*.175,-.285,z+.215),.092,(1.,.56,.05),lid=(s,SK(c[0]))) for s in(-1,1)];m=SK(c[0],.2)
    if at>.1:t=lin(0,1,16);P=np.stack([0*t,-.42-.55*at*t,z-.0+.10*np.sin(t*pi)],1);rl('tg',P,np.interp(t,[0,.8,1],[.040,.034,.030]),mt((.92,.32,.42),(1.,.55,.60),5.,.1,coat=1.),14);orb(tuple(P[-1]),.070,mt((.92,.32,.42),(1.,.55,.60),5.,.1,coat=1.),(1,1,.7),16)
    for s in(-1,1):
        for b,k_,e,r in((V(s*.24,-.18,z-.08),V(s*.36,-.26,z-.12),V(s*.31,-.36,.035+hop*.7),.065),(V(s*.28,.20,z-.06),V(s*.47,.12,z-.02),V(s*.42,.0,.035+hop*.7),.085)):rl('lg',smooth([b,k_,e],10),lin(r*1.3,r*.75,10),m,14);[rl('te',np.array([e,e+V(s*.05+t*.08,-.12,-.012)]),[r*.5,r*.42],m,10) for t in(-1,0,1)]
    g=mt((.20,.44,.06),(.44,.66,.12),6.,.25,coat=.7);br_=mt((.34,.16,.06),(.56,.30,.12),12.,.5,coat=.3)        # the pond it brought with it
    for x,y,h in((-.16,.20,.46),(-.08,.30,.38),(.18,.26,.42)):rl('rd',np.array([(x,y,z+.16),(x*1.2,y+.05,z+.16+h)]),[.013,.010],g,8);rl('rh',np.array([(x*1.17,y+.043,z+.16+h*.72),(x*1.2,y+.05,z+.16+h*.98)]),[.032,.030],br_,10)
    grid('pd',np.array([[(.02+.16*u*cos(a),.10+.15*u*sin(a),z+.262-.05*u*u) for a in lin(.35,2*pi-.1,30)] for u in lin(0,1,5)]),g,False,1,.018);daisy_(V(.05,.06,z+.31))
def daisy_(p):w=mt((.94,.60,.74),(1.,.80,.88),5.,.25,coat=.8);[orb(tuple(p+V(.045*cos(a),.045*sin(a),.01)),.034,w,(1,1,.8),10) for a in lin(0,2*pi,7)[:-1]];orb(tuple(p+V(0,0,.035)),.026,mt((1.,.74,.10),rough=.3),seg=10)
def thornback(f,c):
    """low, wide, and prickly down the middle"""
    ph,at,w=ph_(f);z=.20+.012*sin(ph*2)*w+.04*at;n=18;t=lin(0,1,n);B=np.stack([.10*np.sin(t*5.5-ph)*w*t,-.30+1.25*t,z+.02-.10*t*t],1);R=np.interp(t,[0,.12,.35,.60,1],[.13,.165,.20,.12,.022]);m=SK(c[0],.18);rl('bd',B,R,m,24,.80);H=B[0]+V(0,-.13-.14*at,.04+.05*at)
    clay([(ell((0,.03,.02),(.180,.170,.120)),c[0],.01),(ell((0,-.14,-.01),(.130,.140,.075)),c[0],.06),(ell((0,-.13,-.055),(.115,.125,.045)),c[1],.03)],shiny('tb',.18,.95,.2),None,[(ell((0,-.25,-.035),(.13,.13,.008+.055*at)),(.60,.10,.14),.01)],at=tuple(H));[orb((s*.045,H[1]-.262,H[2]+.030),.012,DK(),seg=8) for s in(-1,1)];[eye1(H+V(s*.105,-.045,.105),.062,(1.,.72,.08),lid=(s,m)) for s in(-1,1)];bites(H+V(0,-.235,-.028+.045*at),V(1,0,0),.075,5,.032+.01*at,mt((.98,.95,.84),rough=.14,coat=1.))
    th=mt(tuple(x*.7 for x in c[2]),c[2],5.,.16,coat=1.)
    for i in range(1,n-3):h=.20*sin(.35+i/n*2.9)**1.2*(1+.35*at);p=B[i]+V(0,0,R[i]*.70);rl('tn',np.array([p,p+V(0,.05,h*.6),p+V(0,.10,h)]),[.046*(1-i/n*.5),.028,.004],th,10)
    for s in(-1,1):[rl('ts',np.array([B[i]+V(s*R[i]*.85,0,.03),B[i]+V(s*(R[i]+.11),.05,.06)]),[.032,.003],th,8) for i in(3,5,7,9)];[rl('th',np.array([H+V(s*.10,.09,.09),H+V(s*.17,.20,.17)]),[.036,.004],th,10)]
    for s in(-1,1):
        for i,y in((0,-.14),(1,.38)):q=ph+(0 if (s>0)==(i==0) else pi);l=max(0,sin(q))*.07*w;sw=cos(q)*.10*w;b=V(s*.14,y,z);e=V(s*.38,y-.08+sw,.030+l);rl('lg',smooth([b,V(s*.30,y+.02+sw*.4,z+.02+l),e],10),lin(.070,.046,10),m,12);[rl('cl',np.array([e,e+V(s*.06+a*.06,-.085,-.008)]),[.026,.006],th,8) for a in(-1,0,1)]
def whorl(f,c):
    """a snail with horns, carrying a very good shell"""
    ph,at,w=ph_(f);st=.06*sin(ph)*w;u=lin(0,1,24);P=np.stack([0*u,-.46-.10*at-st+(1.02+st*1.5)*u,.10+.24*np.exp(-(u/.16)**2)+.0*u],1);m=SK(c[0],.10);rl('bd',P,np.interp(u,[0,.10,.4,.8,1],[.120,.135,.165,.120,.020]),m,22,.9);grid('sk',np.array([[(s_*(.215*sin(.25+2.75*t)**.6+.022*sin(t*40-ph*2)),-.40-st+.98*t,.018+.03*(1-abs(s_))) for s_ in lin(-1,1,9)] for t in lin(0,1,60)]),mt(tuple(x*.8 for x in c[1]),c[1],6.,.14,coat=1.),False,1,.03)
    H=P[0]+V(0,-.02,.03)
    for s in(-1,1):rl('es',smooth([H+V(s*.05,-.02,.08),H+V(s*.095,-.05,.20),H+V(s*.125,-.075,.30+.03*sin(ph+s))],9),lin(.036,.030,9),m,12);eye1(H+V(s*.128,-.095,.345),.078,(.20,.66,.92),lid=(s,m));rl('hn',smooth([H+V(s*.095,.0,.06),H+V(s*.19,-.03,.13),H+V(s*.20,-.10,.22)],9),lin(.044,.006,9),mt((.82,.70,.48),(.99,.94,.80),5.,.15,coat=1.),12);rl('fe',np.array([H+V(s*.045,-.09,-.01),H+V(s*.085,-.18,-.005)]),[.026,.020],m,10)
    tube('sm',np.array([H+V(x,-.118+1.5*x*x,-.035+4.*x*x) for x in lin(-.055,.055,12)]),.008,mt(tuple(x*.25 for x in c[0]),rough=.4))
    t=lin(0,1,150);a=t*2.9*2*pi+2.5;R=.02+.30*t**1.25;cx=np.stack([.11*(1-t)**1.2*1.*np.ones(150)*(1),.14+R*np.cos(a),.50+R*np.sin(a)+.02],1);r=.022+.150*t**1.15;M=NT('wh');q=M.n('Attribute');q.attribute_name='st';M.set(Base_Color=M.mix(M.ramp(q.outputs['Fac'],.40,.60),c[2],c[3]),Roughness=.14,Coat_Weight=1.,Coat_Roughness=.05)
    for s in(1,-1):X=cx*V(s,1,1);o=limb('wl',X,r*(1+.05*np.sin(a*9)),M.m,26);orb(tuple(X[-1]),r[-1]*.95,m,(1,1,1),20);at_=o.data.attributes.new('st','FLOAT','POINT');at_.data.foreach_set('value',np.repeat((np.sin(a*4.5)*.5+.5),26).astype('f4')) if len(o.data.vertices)==150*26 else None
def kelpie(f,c):
    """a walking heap of weed, with somebody peering out"""
    ph,at,w=ph_(f);z=.02;r=np.random.default_rng(5);b=mt(tuple(x*.25 for x in c[0]),rough=.6);orb((0,0,.48),.30,b,(1,1,1.35),26);ms=[mt(tuple(x*.6 for x in q),q,5.,.14,coat=1.) for q in(c[0],c[0],c[1])];bl=mt(tuple(x*.7 for x in c[2]),c[2],5.,.1,coat=1.)
    for k in range(4):
        n=(24,20,15,9)[k];zt=(.50,.70,.86,.98)[k];Rr=(.30,.27,.20,.10)[k];L=(.50,.48,.44,.40)[k]
        for i in range(n):
            a=i/n*2*pi+k*.3+r.normal(0,.04);fr=-sin(a)
            if k<3 and fr>.72 and zt-L<.62 and k!=0:L_=.16
            else:L_=L
            if k==0 and fr>.80:L_=.44
            d=V(cos(a),sin(a),0);e=V(-sin(a),cos(a),0);X=[];sway=.05*sin(ph+a*2)*w
            for u in lin(0,1,12):p=V(0,0,zt)+d*(Rr*min(1,u*2.2+.25)+.10*u+.05*sin(u*7+i))+e*sway*u+V(0,0,-L_*u**1.3+.07*sin(min(1,u*2)*pi));X.append([p+e*v*.060*sin(min(1,u*.86+.16)*2.95)+d*(.022*(1-abs(v))+.012*sin(u*19)*abs(v)) for v in(-1,-.5,0,.5,1)])
            grid('kl',np.array(X),ms[(i+k)%3],False,1,.016);(i%3==0) and orb(tuple(np.array(X[8][2])+d*.03),.030,bl,seg=12)
    [eye1((s*.095,-.325,.66),.082,(.98,.86,.20)) for s in(-1,1)];orb((0,-.33,.50),.050+.06*at,mt((.20,.03,.06),rough=.3),(1.5,.35,.7+.8*at));[rl('tf',np.array([(x,-.352,.515+.03*at),(x,-.355,.475+.03*at)]),[.015,.003],mt((.98,.95,.84),rough=.14,coat=1.),8) for x in(-.05,0,.05)]
    for s in(-1,1):
        q=ph+(0 if s>0 else pi);e=V(s*.15,-.03+.11*cos(q)*w,.05+.07*max(0,sin(q))*w);rl('lg',np.array([(s*.13,0,.30),e]),[.075,.065],ms[0],12);orb(tuple(e+V(0,-.05,-.01)),.090,ms[0],(1,1.3,.5),16);h=V(s*(.44-.10*at),-.16-.30*at,.42+.26*at+.04*sin(ph+s));rl('am',smooth([(s*.24,-.02,.62),(s*.42,-.05,.54),h],10),lin(.070,.050,10),ms[1],12);[rl('fg',np.array([h,h+V(s*.03+a*.07,-.11,-.03)]),[.030,.010],ms[2],8) for a in(-1,0,1)]
BEASTS=[dict(nm='rockback',f=rockback,sc=1.15,looks=[((.34,.52,.16),(.86,.82,.48)),((.16,.46,.50),(.80,.90,.78)),((.66,.38,.14),(.98,.82,.52))]),
 dict(nm='pincushion',f=pincushion,sc=1.05,looks=[((.34,.10,.44),(.72,.28,.86)),((.52,.06,.12),(.98,.30,.20)),((.05,.24,.50),(.16,.66,.92))]),
 dict(nm='gulper',f=gulper,sc=1.05,looks=[((.20,.46,.66),(.96,.90,.72),(1.,.56,.16)),((.60,.42,.18),(.98,.90,.66),(.16,.66,.72)),((.66,.26,.40),(1.,.86,.80),(1.,.78,.24))]),
 dict(nm='lampbug',f=lampbug,sc=1.10,looks=[((.05,.34,.60),(.98,.56,.14)),((.66,.07,.07),(.08,.06,.08)),((.10,.46,.22),(.98,.84,.24))]),
 dict(nm='toad',f=toad,sc=1.05,looks=[((.34,.50,.12),(.96,.90,.58)),((.58,.34,.16),(.98,.84,.62)),((.18,.44,.46),(.90,.94,.78))]),
 dict(nm='thornback',f=thornback,sc=1.05,looks=[((.94,.48,.10),(1.,.90,.64),(.34,.10,.34)),((.22,.56,.34),(.94,.96,.70),(.96,.64,.14)),((.28,.34,.62),(.88,.90,.96),(.98,.42,.30))]),
 dict(nm='whorl',f=whorl,sc=1.0,looks=[((.94,.70,.48),(1.,.50,.36),(.98,.88,.70),(.80,.24,.14)),((.56,.72,.46),(.94,.84,.36),(.96,.94,.84),(.10,.44,.48)),((.76,.58,.80),(1.,.70,.50),(1.,.90,.72),(.42,.16,.58))]),
 dict(nm='kelpie',f=kelpie,sc=1.0,looks=[((.18,.42,.08),(.48,.56,.10),(.96,.70,.16)),((.50,.13,.13),(.80,.28,.16),(1.,.72,.30)),((.05,.36,.34),(.20,.60,.42),(.98,.56,.40))])]
