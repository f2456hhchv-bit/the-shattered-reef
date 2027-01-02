# the creatures, sculpted for the new look: round, glossy, all eyes. same frames as creatures.py (0-7 moving, 8-11 going for you)
from gcast import *;import creatures as CR
V3=V
def clay_(parts,m,paint=None,at=(0,0,0),**k):at=V(*at);return clay([(lambda P,f=f:f(P+at),c,b) for f,c,b in parts],m,paint,at=tuple(at),**k)
limb0=limb
def limb(n,P,R,m,k=14,flat=1.):
    """rounded off at both ends"""
    P=np.array(P,float);R=np.array(R,float);a=P[0]-P[1];b=P[-1]-P[-2];a/=np.linalg.norm(a)+1e-9;b/=np.linalg.norm(b)+1e-9;r0,r1=R[0],R[-1];P=np.concatenate([[P[0]+a*r0*.62],[P[0]+a*r0*.45],P,[P[-1]+b*r1*.45],[P[-1]+b*r1*.62]]);R=np.concatenate([[r0*.02,r0*.72],R,[r1*.72,r1*.02]]);return limb0(n,P,R,m,k,flat)
def ph_(f):return f/8*2*pi,(sin((f-8)/3*pi) if 8<=f<12 else 0.),float(f<8)
def eye1(p,r,iris,look=0.,lid=None,white=(.95,.94,.90)):
    """one big round eye, looking ahead. lid, if given, comes down over the top of it and makes it cross"""
    p=V(*p);orb(tuple(p),r,mt(white,rough=.12,coat=1.),(1,.9,1));orb(tuple(p+V(look*r*.5,-.48*r,0)),.66*r,mt(tuple(c*.4 for c in iris),iris,4.,.1,coat=1.),(1,.72,1));orb(tuple(p+V(look*r*.5,-.66*r,0)),.42*r,DK(),(1,.72,1));orb(tuple(p+V(look*r*.5+.24*r,-1.00*r,.30*r)),.15*r,HI(),seg=10)
    if lid:s,c=lid;grid('lid',np.array([[p+V(1.07*r*cos(b)*sin(a),1.02*r*(-cos(a)),1.07*r*sin(b)*1.) if 0 else p+1.08*r*V(sin(a)*cos(e),-cos(a)*cos(e)*.95,sin(e)) for a in lin(-pi,pi,30)] for e in lin(.30,pi/2,8)])@np.eye(3),c,False,1,.0)
def pincer(w,d,S,op,m,tip):
    """a fat claw, open by op"""
    d=V(*d)/np.linalg.norm(d);u=V(0,0,1);e=np.cross(d,u);e/=np.linalg.norm(e);orb(tuple(w+d*.30*S),.34*S,m,(1,1,.82))
    for s,k in((1,.5),(-1,1.)):
        a=op*k;b=w+d*.42*S+e*s*.15*S;P=[b,b+(d*cos(a)+e*s*sin(a))*.38*S+e*s*.06*S,b+(d*cos(a)+e*s*sin(a))*.72*S-e*s*.10*S];limb('pn',smooth(P,12),lin(.17,.035,12)*S,m,14);orb(tuple(P[2]),.045*S,tip)
def crab(f):
    ph,at,w=ph_(f);m=mt((.66,.050,.020),(.96,.19,.055),6.,.18,coat=1.);be=mt((.95,.62,.34),(1.,.78,.52),4.,.3,coat=.6);z=.25+.018*sin(ph*2)*w+.05*at
    clay([(ell((0,0,0),(.335,.265,.190)),(.92,.13,.040),.01),(ell((0,-.05,-.085),(.27,.22,.115)),(1.,.66,.40),.03)]+[(ell((s*(.20-.06*i),.05+.07*i,.155-.01*i),(.040,.040,.030)),(1.,.52,.20),.012) for s in(-1,1) for i in range(3)],shiny('shell',.20,1.,.15),at=(0,0,z))
    for s in(-1,1):
        for i in range(3):
            q=ph+i*2.1+(0 if s>0 else pi);lf=max(0,sin(q))*.09*w;sw=cos(q)*.075*w;b=V(s*.24,-.05+.11*i,z-.05);k=b+V(s*.19,-.02+.07*i+sw*.6,.07+lf);e=V(s*(.45-.02*i),-.12+.19*i+sw,.015+lf);limb('leg',smooth([b,k,e],14),[.052]*5+list(lin(.052,.020,9)),m,12)
        b=V(s*.25,-.13,z+.01);el=V(s*(.40-.06*at),-.24-.06*at,z+.05+.13*at);wr=V(s*(.31-.03*at),-.32-.16*at,z+.0+.16*at);limb('arm',smooth([b,el,wr],12),[.055]*12,m,14);pincer(wr,(-s*.30,-1,.10),.42 if s>0 else .34,.18+.75*at+.10*sin(ph)*w,m,be)
        o=V(s*.105,-.15,z+.12);limb('stalk',np.array([o,o+V(s*.01,-.015,.08),o+V(s*.02,-.02,.14)]),[.034,.030,.030],m,12);eye1(o+V(s*.022,-.03,.185),.078,(.10,.30,.34),lid=(s,m))
    tube('mo',np.array([(x,-.262+.9*x*x,z-.045-.55*x*x*(-1)) for x in lin(-.07,.07,14)]),.009,mt((.30,.02,.015),rough=.4))
def goose(f):
    ph,at,w=ph_(f);W_=(.96,.95,.92);z=.36+.02*sin(ph*2)*w;om=mt((.90,.34,.02),(1.,.56,.07),5.,.18,coat=1.);N=smooth([(0,-.15,z+.06),(0,-.23-.06*at,z+.22-.06*at),(0,-.20-.26*at,z+.44-.24*at)],8);H=N[-1]+V(0,-.02,.03)
    clay_([(ell((0,.03,z),(.215,.275,.195)),W_,.01),(cap((0,.22,z+.04),(0,.40,z+.15),.10,.035),W_,.07),(ell((0,-.02,z-.08),(.17,.21,.13)),(.86,.88,.93),.05)]+[(cap(tuple(N[i]),tuple(N[i+1]),.095-.004*i,.095-.004*(i+1)),W_,.04) for i in range(7)]+[(ell(tuple(H),(.115,.125,.110)),W_,.03)],shiny('down',.34,.5,.25),at=(0,0,z+.20),res=.006)
    op=.10*at+.0;h=H+V(0,-.10,-.02);limb('b1',np.array([h,h+V(0,-.075,.005+op*.2),h+V(0,-.150,-.012+op*.5)]),[.056,.050,.030],om,18,.60);limb('b2',np.array([h+V(0,.0,-.026),h+V(0,-.06,-.034-op),h+V(0,-.120,-.040-op*1.5)]),[.042,.036,.022],om,16,.55);orb(tuple(h+V(0,-.035,.032)),.030,om,(1.1,1,.8))
    if at>.2:orb(tuple(h+V(0,-.05,-.022-op*.45)),.030,mt((.45,.03,.03),rough=.3),(1,1.6,.6))
    for s in(-1,1):
        orb(tuple(H+V(s*.058,-.082,.035)),.036,DK(),(.8,.8,1.15));orb(tuple(H+V(s*.062,-.112,.050)),.011,HI(),seg=10);limb('bw',np.array([H+V(s*.022,-.118,.072),H+V(s*.058,-.112,.094),H+V(s*.096,-.080,.108)]),[.010,.015,.007],mt((.24,.24,.28),rough=.4),10)
        q=ph+(0 if s>0 else pi);lf=max(0,sin(q))*.08*w;sw=cos(q)*.10*w;ft=V(s*.10,-.02+sw,.02+lf);limb('lg',np.array([(s*.095,.03,z-.14),(s*.10,.03+sw*.5,(z-.14+ft[2])/2),ft]),[.032,.026,.026],om,12)
        for a in(-.5,0,.5):limb('toe',np.array([ft,ft+V(sin(a)*.10,-cos(a)*.11,-.012)]),[.024,.020],om,10)
        orb(tuple(ft+V(0,-.05,-.008)),.060,om,(1,1.1,.22))
        L=mt((.84,.87,.94),(.98,.98,.98),6.,.3,coat=.5)
        for i in range(4):
            if at<.05:b=V(s*(.185+.012*i),-.10+.06*i,z+.075-.045*i);P=[b,b+V(s*.035,.14,-.02),b+V(s*.01,.27-.02*i,-.005)]
            else:a=.15+.42*i;b=V(s*.17,-.02+.04*i,z+.09);d=V(s*cos(a*.8),.30*i/3-.05,sin(.95-a*.55)*at);P=[b,b+d*.22,b+d*(.44-.03*i)]
            limb('wg',smooth(P,10),np.sin(lin(.5,pi-.35,10))*.062,L,12)
def moth(f):
    """as big as a dog, and in love with the lamp"""
    ph,at,w=ph_(f);z=.72+.06*sin(ph)*w-.16*at;cr=(1.,.90,.70);br=mt((.42,.20,.09),(.66,.36,.17),6.,.35,coat=.5);bp=V(0,-.10,z)
    clay([(ell((0,-.13,.02),(.150,.140,.140)),cr,.01),(ell((0,.05,0),(.145,.17,.130)),(.98,.72,.42),.05),(cap((0,.18,-.02),(0,.42,-.10),.100,.035),(.86,.48,.22),.05)],shiny('fuzz',.5,.2,.35,(60,.006)),lambda v,n,c:c*(1-.35*(np.sin(v[:,1]*46)>.35)*(v[:,1]>.16))[:,None],at=(0,0,z))
    for i in range(13):a=i/13*2*pi;orb((.135*cos(a),-.015+.02*sin(a*3),z+.01+.125*sin(a)),.055,mt(cr,(1.,.96,.84),8.,.6,sheen=.6),seg=14)
    for s in(-1,1):
        eye1((s*.078,-.215,z+.045),.075,(.95,.30,.05),0,white=(.14,.05,.10));limb('an',smooth([(s*.045,-.19,z+.13),(s*.12,-.26,z+.24),(s*.22,-.28,z+.27)],10),lin(.014,.008,10),br,10);[orb((s*(.10+.03*k),-.235-.012*k,z+.20+.018*k),.024-.002*k,br,(1,.6,1.5),12) for k in range(4)]
        fl=(.55*sin(ph) if w else .2+.5*at)
        for L_,y0,y1,A_,c in((.62,-.20,.22,0.,((.80,.42,.13),(1.,.66,.26))),(.44,.10,.46,.25,((.86,.62,.34),(1.,.84,.58)))):
            def P(u,v):r_=L_*u*(1-.30*abs(v)**2.2);el=fl*(1-.3*(L_<.5));return V(s*(.10+r_*cos(el)),y0+(y1-y0)*(v*.5+.5)*(.35+.75*u**.7)-.16*u*(L_>.5)+A_*u*.5,z+.06+r_*sin(el)+.03*sin(v*3)*u)
            M=mt(*c,5.,.32,coat=.6);grid('wing',np.array([[P(u,v) for v in lin(-1,1,17)] for u in lin(0,1,17)]),M,False,1,.022);tube('edge',np.array([P(1,v) for v in lin(-1,1,24)]),.022,br)
            e=P(.66,0.);e2=P(.66,.06);o=orb(tuple(e+V(0,0,.014)),.105*L_/.62,mt((.35,.10,.10),rough=.3,coat=.6),(1,1,.14));o.rotation_euler=(0,-s*fl,0);o=orb(tuple(e+V(0,0,.024)),.062*L_/.62,mt((1.,.86,.30),rough=.3,coat=.8),(1,1,.16));o.rotation_euler=(0,-s*fl,0)
    smile(.03,-.275,z-.035,9.,.5)
def leech(f):
    ph,at,w=ph_(f);n=40;t=lin(0,1,n);P=np.stack([.11*np.sin(t*5.2+ph)*t*(.35+.65*w),-.26-.16*at+.86*t*(1+.06*sin(ph*2)*w)*1.,.15+.05*np.sin(t*6.28-ph)*w*t+(.30+.16*at)*np.exp(-(t/.16)**2)],1);r=.150*(np.sin(np.clip(t*.93+.20,0,1)*pi*.94)**.5)*(1+.055*np.sin(t*62));r[0]*=.9
    b=mt((.28,.030,.13),(.56,.10,.24),5.,.10,coat=1.);limb('body',P,r,b,28);H=P[0]+V(0,-.005,.02);orb(tuple(H),.165,b,(1,.95,.95))
    for s in(-1,1):tube('str',P[2:-3]+np.stack([s*r[2:-3]*.72,0*t[2:-3],r[2:-3]*.72],1),.016,mt((1.,.62,.16),rough=.15,coat=1.));eye1(H+V(s*.085,-.085,.105),.066,(.95,.75,.10),lid=(s,b))
    o=.55+.55*at;m=H+V(0,-.135,-.045);orb(tuple(m),.082*(o+.35),mt((.95,.42,.48),(1.,.58,.60),5.,.15,coat=1.),(1,.55,1));orb(tuple(m+V(0,-.028,0)),.055*(o+.35),mt((.14,.01,.03),rough=.2),(1,.5,1));T_=mt((1.,.97,.86),rough=.15,coat=1.)
    for i in range(7):a=i/7*2*pi+.3;q=m+V(cos(a),-.55,sin(a))*.055*(o+.35)*V(1,.8,1);limb('th',np.array([q,q+V(-cos(a)*.030,-.030,-sin(a)*.030)*(o+.2)]),[.014,.002],T_,8)
bell0=CR.boss
def boss(f):
    """a hermit crab that has made its home in one of the ten bells"""
    bell0(12);piv=bpy.data.objects['bellroot'];from gland import paint_up;paint_up([m for m in bpy.data.materials if m.name.startswith(('bellm','iron'))],1.9,1.4,.24,.8)
    for m in bpy.data.materials:m['up']=1
    if f==12:return
    ph,at,w=ph_(f);k=.035*sin(ph)*w;piv.location=(0,.62,.34+.02*sin(ph*2)*w);piv.rotation_euler=(-.50+.10*at,k,k*.5);b0=set(bpy.data.objects);crab(f);R=link(bpy.data.objects.new('cb',None));bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in b0 and o is not R and o.parent is None]:o.parent=R
    R.scale=(2.15,)*3;R.location=(0,-.28-.10*at,.02)
def knot(f):
    """leeches, dozens of them, tied into one. the big one does the thinking"""
    hid=f==12;ph,at,w=ph_(f);B=mt((.28,.030,.13),(.56,.10,.24),5.,.10,coat=1.);B2=mt((.40,.05,.10),(.74,.16,.20),5.,.10,coat=1.);Y=mt((1.,.62,.16),rough=.15,coat=1.);T_=mt((1.,.97,.86),rough=.15,coat=1.);pk=mt((.95,.42,.48),(1.,.58,.60),5.,.15,coat=1.);dk=mt((.14,.01,.03),rough=.2)
    r=np.random.default_rng(8)
    for k in range(9 if not hid else 6):      # the tangle
        t=lin(0,1,46);a0=r.uniform(0,6.28);tl=r.normal(0,.34,2);Rr=(.70-.058*k)*(1 if not hid else .80);z=.20+.085*k*(1 if not hid else .6);a=a0+t*2*pi*1.02;P=np.stack([Rr*np.cos(a)*(1+.10*np.sin(a*3+k)),Rr*np.sin(a)*(1+.10*np.cos(a*2+k)),z+tl[0]*Rr*.45*np.cos(a)+tl[1]*Rr*.45*np.sin(a)+.02*np.sin(ph+k)*w],1);P[:,2]=np.maximum(P[:,2],.15);m=B if k%2 else B2;q=.165-.004*k;limb('coil',P,q*(1+.050*np.sin(t*92)),m,20)
        if k%3!=1:tube('ys',P[2:-2]+np.stack([.35*q*np.cos(a),.35*q*np.sin(a),0*a+q*.93],1)[2:-2],.020,Y)
    orb((0,0,.48 if not hid else .30),.50,B,(1,1,.72))
    if hid:[orb((s*.13,-.60,.40),.060,mt((1.,.85,.20),emit=1.2),(1,.6,1)) for s in(-1,1)];return
    def one(b,tip,rr,S,m,mad):
        b,tip=V(*b),V(*tip);mid=(b+tip)/2+V((tip[0]-b[0])*-.25,.10,.16*S);P=smooth([b,mid,tip],22);t=lin(0,1,22);limb('nk',P,rr*(1.12-.22*t)*(1+.05*np.sin(t*40)),m,20);H=P[-1]+V(0,-.03*S,.02);d=V(H[0]*.7,-1,0);d/=np.linalg.norm(d);e=V(-d[1],d[0],0);orb(tuple(H),rr*1.22,m,(1,1,.95),28)
        for s in(-1,1):eye1(H+e*s*rr*.62+d*rr*.66+V(0,0,rr*.78),rr*.50,(.98,.78,.08),lid=(s,m))
        o=.62+.55*at*mad;q=H+d*rr*1.06+V(0,0,-rr*.28);orb(tuple(q),rr*.58*(o+.3),pk,(1,.62,1));orb(tuple(q+d*rr*.20),rr*.42*(o+.3),dk,(1,.55,1));u=V(0,0,1)
        for i in range(8):a=i/8*2*pi+.2;g=q+d*rr*.34+(e*cos(a)+u*sin(a))*rr*.42*(o+.3);limb('th',np.array([g,g-(e*cos(a)+u*sin(a))*rr*.24*(o+.3)+d*rr*.18]),[rr*.095,rr*.012],T_,8)
    sw=lambda i:.07*sin(ph+i*1.4)*w
    one((0,.05,.70),(sw(0),-.44-.46*at,1.92-.55*at),.265,1.,B,1.)
    for i,(x,y,z,h) in enumerate(((-.72,-.10,.62,1.36),(.74,-.06,.62,1.50),(-.92,.12,.42,.78),(.94,.14,.42,.86))):one((x*.6,y+.15,z),(x*1.22+sw(i+1),y-.24-.30*at,h-.10*at+sw(i+3)*.6),.170,.9,B2 if i%2 else B,.7)
    bn=mt((.95,.90,.78),rough=.3,coat=.6);limb('bone',np.array([(.20,-.70,.30),(.48,-.62,.44)]),[.035,.035],bn,10);[orb(p,.050,bn) for p in((.19,-.74,.31),(.18,-.67,.27),(.50,-.60,.47),(.51,-.65,.42))]
    for a in(0,):tube('ring',np.array([(-.40+.12*cos(t),-.70+.05*sin(t),.36+.12*sin(t)) for t in lin(0,2*pi,24)[:-1]]),.026,mt((.90,.50,.04),(1.,.74,.12),4.,.15,coat=1.),True)
CR.JOB.update(knot=(knot,13,1.24,1.,(190,170,95,118)),boss=(boss,13,1.14,1.,(190,170,95,115)),crab=(crab,12,1.16,1.,(76,60,38,40)),goose=(goose,12,1.24,1.,(72,68,36,50)),moth=(moth,12,1.25,1.,(96,92,48,70)),leech=(leech,12,1.42,1.,(84,76,42,54)))
if __name__=='__main__':      # python3 gbeasts.py OUT.png name:f ...
    from sprites import spin;N=sys.argv[2:];s=gstage(len(N),1,24,200,420)
    for i,n in enumerate(N):
        k,_,f=n.partition(':');b0=set(bpy.data.objects);CR.JOB[k][0](int(f or 0));R=link(bpy.data.objects.new('r',None));bpy.context.view_layer.update()
        for o in [o for o in bpy.data.objects if o not in b0 and o is not R and o.parent is None]:o.parent=R
        R.location=((i-(len(N)-1)/2)*2.1,-.5,0);R.rotation_euler=(0,0,.55);R.scale=(1.5,)*3
    s.render.filepath=sys.argv[1];bpy.ops.render.render(write_still=True)
