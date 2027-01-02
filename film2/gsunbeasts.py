# the creatures of Sunnyside. frames 0-7 moving, 8-11 going for you, 12 and over: pretending to be something else
# python3 gsunbeasts.py creatures OUT name[:f,f] ...  |  look OUT.png name:f ...
from gsunpeople import *;import gbeasts as GB,creatures as CR,gprops as GP;from gbeasts import clay_,ph_,eye1
def TCM():return mt((.60,.18,.36),(.92,.44,.36),5.,.14,coat=1.)
def weye(p,r,lidc,look=0.,shut=0.,irs=(.98,.70,.10)):
    """a cuttlefish's eye: gold, with a pupil like a W"""
    p=V(*p);orb(tuple(p),r,mt((.97,.95,.88),rough=.1,coat=1.),(1,.9,1),28);orb(tuple(p+V(look*r*.4,-.40*r,0)),.76*r,mt(tuple(c*.55 for c in irs),irs,4.,.08,coat=1.),(1,.72,.96),28)
    x=lin(-1,1,25);tube('w',np.array([p+V(look*r*.4+.50*r*u,-.985*r+.16*r*u*u,r*(.20*cos(u*2*pi)*-1+.02)) for u in x]),.105*r,DK());orb(tuple(p+V(look*r*.4+.30*r,-.97*r,.38*r)),.13*r,HI(),seg=10)
    if lidc is not None:
        hm=mt(tuple(c*.8 for c in lidc),lidc,5.,.14,coat=1.);grid('hd',np.array([[p+V(1.08*r*cos(a)*cos(t),.10*r+1.02*r*sin(t),1.08*r*sin(a)*cos(t)) for a in lin(0,2*pi,25)[:-1]] for t in lin(-.05,pi/2-.01,8)]),hm,True,1,.08*r)
        m=mt(tuple(c*.8 for c in lidc),lidc,5.,.14,coat=1.);e0=.45-.9*shut
        for up in(1,-1):
            if up<0 and shut<.3:continue
            grid('ld',np.array([[p+V(1.06*r*cos(a)*cos(e),1.02*r*sin(a)*cos(e),up*1.08*r*sin(e)) for a in lin(-pi-.3,.3,24)] for e in lin(e0 if up>0 else .25,pi/2,9)]),m,False,0,.10*r)
def turncoat(f):
    """a cuttlefish that has come ashore, and can look like anything but"""
    if f==12:return asbarrel()
    if f==13:return aschair()
    ph,at,w=ph_(f);A_=(.54,.17,.40);B_=(.98,.86,.70);z=.34+.022*sin(ph*2)*w+.05*at;y0=-.05*at
    def paint(v,n,c):
        n=-n;x,y,q=v[:,0],v[:,1],v[:,2];s=np.sin(y*27+2.0*np.cos(x*9)+ph*w);k=np.clip(s*3-.6,0,1)*(q>-.05)*(y>-.06)*(np.abs(x)>.05+.03*np.sin(y*27));c=c*(1-k[:,None])+np.array((1.,.60,.30))*k[:,None];t=np.clip((np.sin(x*47+1)*np.sin(y*43)*np.sin(q*45+2)-.45)*6,0,1)*(n[:,2]>0);return c*(1-t[:,None])+np.array((.25,.85,.80))*t[:,None]
    clay([(ell((0,.20,.07),(.270,.360,.165)),A_,.01),(ell((0,.18,-.02),(.24,.32,.12)),B_,.05),(ell((0,-.190,.03),(.205,.180,.155)),A_,.05),(ell((0,-.24,-.055),(.17,.14,.10)),B_,.05)],shiny('cut',.12,1.,.25),paint,at=(0,y0,z))
    fm=mt((.96,.50,.34),(1.,.74,.48),5.,.14,coat=1.)
    for s in(-1,1):      # the frill it rows itself along with
        u=lin(0,1,54);grid('fn',np.array([[V(s*(.262*sin(.25+2.78*t)**.6+.0+.150*q*sin(.12+2.95*t)**.5),y0-.13+.70*t,z+.045-.02*q+.060*q*sin(t*26-ph*2*1.)) for t in u] for q in lin(0,1,6)]),fm,False,1,.018)
    m=mt((.56,.18,.40),(.86,.38,.42),6.,.14,coat=1.);sk=mt((1.,.80,.62),rough=.25,coat=.8)
    for s in(-1,1):
        weye((s*.150,y0-.285,z+.145),.112,A_,look=-s*.15,shut=-.12);
        for i in range(3):       # the arms it walks on
            q=ph+i*2.09+(0 if s>0 else pi);lf=max(0,sin(q))*.08*w;sw=cos(q)*.085*w;b=V(s*(.10+.03*i),y0-.28+.10*i,z-.06);k=b+V(s*(.15+.03*i),-.07+.08*i+sw*.5,-.02+lf);e=V(s*(.30+.07*i),y0-.46+.25*i+sw,.040+lf);P=smooth([b,k,e,e+V(s*.07,-.03,.030)],18);rl('lg',P,lin(.066,.022,18),m,14)
        for i in range(2):       # and the ones it keeps for its face
            sp=.05+.07*i;L=.22-.04*i;t=lin(0,1,20);P=np.stack([s*(sp+(.06+.16*at)*t+.03*np.sin(t*5+ph*w+i)),y0-.335-(.06+.22*at)*np.sin(t*1.7)-.02*i,z-.06-L*t*(1-.95*at)+(.10)*np.clip(t-.65,0,1)**1.3*3+.10*at*t],1);rl('am',P,lin(.050,.014,20),m,14);[orb(tuple(P[j]+V(0,-.040*(1-t[j]*.7),0)),.013,sk,(1,.5,1),10) for j in(5,8,11,14)]
    if at>.05:
        for s in(-1,1):t=lin(0,1,16);P=np.stack([s*(.045+.07*t*np.sin(t*3)),y0-.36-.52*at*t,z-.02+.06*np.sin(t*3.1)],1);rl('tn',P,lin(.028,.022,16),mt((1.,.62,.44),(1.,.80,.62),5.,.14,coat=1.),12);orb(tuple(P[-1]),.062,m,(.8,1.35,.8),18);[orb(tuple(P[-1]+V(.022*(j%2*2-1),-.05+.03*(j//2),.040)),.014,sk,seg=8) for j in range(4)]
    tube('sm',np.array([(x,y0-.372+.9*x*x,z-.020-.02*cos(x*26)) for x in lin(-.060,.060,14)]),.007,mt((.32,.05,.14)))
def toes(n,r,cols,rg=3,sy=1.,z=.0):
    """what it can never quite hide: the ends of its arms, curled under the edge"""
    m=mt(*cols,6.,.14,coat=1.);g=np.random.default_rng(rg)
    for i in range(n):a=-pi/2+(i-(n-1)/2)*2*pi/max(n,1)*.999+.1;d=V(cos(a),sin(a)*sy,0);e=V(-sin(a),cos(a),0)*(1 if i%2 else -1);rl('to',smooth([d*(r-.05)+V(0,0,.07+z),d*(r+.055)+V(0,0,.040+z),d*(r+.10)+e*.07+V(0,0,.045+z),d*(r+.06)+e*.115+V(0,0,.060+z)],12),lin(.050,.016,12),m,12)
def toes_(c,a0):
    m=mt((.56,.18,.40),(.86,.38,.42),6.,.14,coat=1.)
    for j in(-1,0,1):a=a0+j*.85;d=V(cos(a),sin(a),0);e=V(-sin(a),cos(a),0)*(1 if j>=0 else -1);rl('to',smooth([c+V(0,0,.13)+d*.02,c+d*.065+V(0,0,.045),c+d*.125+e*.02+V(0,0,.030),c+d*.125+e*.085+V(0,0,.045)],12),lin(.042,.014,12),m,12)
def asbarrel():
    GP.barrel_();m=mt((.56,.18,.40),(.86,.38,.42),6.,.14,coat=1.);toes(9,.28,((.56,.18,.40),(.86,.38,.42)))
    for s in(-1,1):weye((s*.105,-.300,.375),.066,(.60,.28,.14),look=s*.55*0+.3,shut=.22)
    fm=mt((.96,.50,.34),(1.,.74,.48),5.,.14,coat=1.);grid('fr',np.array([[((.27+.085*q)*cos(a),(.27+.085*q)*sin(a),.075+.022*q*sin(a*15)) for a in lin(0,2*pi,121)[:-1]] for q in lin(0,1,5)]),fm,True,1,.014)
def chair(c1=((.05,.24,.62),(.14,.46,.86)),c2=((.94,.92,.86),(1.,.99,.95)),k=1.):
    """a striped deckchair, facing -y"""
    w=GP.wd((.50,.25,.085),(.92,.60,.28));W=.34;t=lin(0,1,26)
    for s in(-1,1):
        for a,b in(((s*W,-.42,.05),(s*W,.36,1.02)),((s*(W+.055),.40,.04),(s*(W+.055),-.36,.50))):rl('fr',np.array([a,(V(*a)+V(*b))/2,b]),[.034]*3,w,12)
        rl('pr',np.array([(s*(W+.02),.52,.05),(s*(W+.02),.16,.72)]),[.026,.026],w,10)
    for y,z in((-.42,.06),(.36,1.02),(-.36,.50),(.40,.05)):rl('br',np.array([(-W-.06,y,z),(W+.06,y,z)]),[.032,.032],w,12)
    P=np.stack([0*t,-.375+.735*t,.515+.50*t-.30*np.sin(t*pi)**.85*(1-.35*t)],1);n=7;ms=(mt(*c1,16.,.5,coat=.3),mt(*c2,16.,.5,coat=.3));[grid('cv',np.array([[p+V(-W+.03+(i+u)*(2*W-.06)/n,0,-.018*sin((i+u)/n*pi)) for u in lin(0,1,5)] for p in P]),ms[i%2],False,1,.018) for i in range(n)];return P
def aschair():
    P=chair();[toes_(V(x,y,0),a) for x,y,a in((-.36,-.43,-2.),(.36,-.43,-1.1),(-.40,.50,2.3),(.40,.50,.9))]
    for s in(-1,1):weye((s*.115,.145,.735),.074,(.14,.46,.86),look=.3,shut=.20)
# ------------------------------------------------------------------ kiln crabs
def kilncrab(f):
    """a crab that grew up in a lime kiln and took a piece of it along. white brick, black claws, and a fire in"""
    ph,at,w=ph_(f);z=.27+.018*sin(ph*2)*w+.06*at;k=mt((.045,.035,.045),(.17,.13,.15),6.,.18,coat=1.);hot=mt((1.,.30,.02),(1.,.62,.08),5.,.3,emit=2.2);em=mt((1.,.34,.03),(1.,.60,.10),5.,.3,emit=1.9);br=mt((.80,.72,.62),(.99,.95,.88),3.,.35,coat=.5);rg=np.random.default_rng(2);so=mt((.34,.27,.26),(.60,.52,.50),5.,.4,coat=.4)
    R=lambda h:.355*(1-(h/.52)**2.4)**.5 if h<.5 else .1;orb((0,0,z-.02),.33,k,(1.06,.92,.50),30);orb((0,.01,z+.10),.330,hot,(.97,.90,1.12),30)
    L=K.Lot(3);L2=K.Lot(4);rows=6
    for i in range(rows):
        h=.035+i*.078;r=R(h);n=max(6,int(2*pi*r/.165));sl=math.atan2(R(h-.03)-R(h+.03),.06)
        for j in range(n):
            a=(j+.5*(i%2))/n*2*pi;x,y=cos(a)*r,sin(a)*r*.94
            if y<0 and abs(x)<.185 and h<.285:continue
            (L2 if rg.random()<.14 else L).box((x,y,z+h),(.045,pi*r/n*.90,.0345),K.rz(a)@K.eul(rg.normal(0,.03),-sl,rg.normal(0,.04)),.03)
    L.done('bk',br,.014);L2.done('bs',so,.014)
    for i in range(7):a=pi*i/6;q=V(.195*cos(a),-.345+.05*abs(cos(a)),z+.095+.195*sin(a));L=K.Lot(9+i);L.box(q,(.042,.055,.034),K.eul(0,-a,0),.03);L.done('ar',br,.012)
    orb((0,-.275,z+.115),.165,em,(1,.35,1.02));[orb((x,-.345-.01*abs(i%2),z+.035),.030+.008*(i%2),hot if i%2 else k,(1,1,.9),10) for i,x in enumerate(lin(-.130,.130,7))]
    a=lin(0,2*pi,25)[:-1];grid('ch',np.array([[(q*cos(t),.02+q*sin(t),z+h) for t in a] for h,q in((.46,.165),(.60,.125),(.625,.145),(.66,.145),(.66,.090),(.56,.085))]),so,True,1);orb((0,.02,z+.60),.085,em,(1,1,.5))
    for i in range(3 if at<.1 else 5):t=(f/8+i/3)%1;orb((.07*sin(i*2.3+t*3),.02,z+.68+.26*t+.10*at),.030*(1-t*.75),em,seg=10)
    for s in(-1,1):
        for i in range(3):
            q=ph+i*2.1+(0 if s>0 else pi);lf=max(0,sin(q))*.09*w;sw=cos(q)*.075*w;b=V(s*.26,-.05+.11*i,z-.05);kn=b+V(s*.20,-.02+.07*i+sw*.6,.09+lf);e=V(s*(.50-.02*i),-.12+.19*i+sw,.018+lf);rl('lg',smooth([b,kn,e],14),[.054]*5+list(lin(.054,.020,9)),k,12);orb(tuple(kn),.058,hot,(.55,1,.55),14)
        b=V(s*.26,-.15,z+.0);el=V(s*(.45-.06*at),-.27-.06*at,z+.05+.13*at);wr=V(s*(.35-.03*at),-.37-.16*at,z+.0+.16*at);rl('am',smooth([b,el,wr],12),[.056]*12,k,14);orb(tuple(el),.060,hot,(1,.5,1),14);pincer(wr,(-s*.25,-1,.10),.44 if s<0 else .36,.20+.75*at+.10*sin(ph)*w,k,hot)
        o=V(s*.185,-.225,z+.28);rl('sk',np.array([o,o+V(s*.02,-.035,.07),o+V(s*.03,-.045,.12)]),[.036,.032,.032],k,12);eye1(o+V(s*.035,-.060,.175),(.098),(1.,.36,.02));e_=o+V(s*.035,-.060,.175);grid('hd',np.array([[e_+V(.112*cos(a)*cos(t),.020-.0+.108*sin(t),.112*sin(a)*cos(t)) for a in lin(0,2*pi,25)[:-1]] for t in lin(-.05,pi/2-.01,8)]),k,True,1,.012);grid('ld',np.array([[e_+V(.108*cos(a)*cos(t),.104*sin(a)*cos(t),.110*sin(t)) for a in lin(-pi-.4,.4,24)] for t in lin(.62,pi/2,7)]),k,False,0,.012)
    K.bulb((0,-.55,z+.12),6+10*at,(1,.45,.12),.1)
# ------------------------------------------------------------------ standing men: neighbours who only move when you look away
def still(k,tw=0.,head=(0.,0.,0.),R=None,L=None,lean=0.):p=MV.stand(0);p.twist=tw;p.head=head;p.lean=lean;p.R=R or p.R;p.L=L or p.L;return p
V3=MV.V3;FR=lambda x,y,z,fw=(0,-.3,1.),pl=(0,-1.,0),c=(.1,.1,.1):('free',V3(x,y,z),fw,pl,c)
STILL=[lambda:still(0,R=FR(-.38,-.10,.70),head=(0,0,.10)),                                      # waving
 lambda:still(0,R=FR(-.30,-.10,.74,(.5,-.1,1.)),L=FR(.38,-.10,.70),head=(0,0,-.08)),          # both hands, delighted
 lambda:still(0,tw=.35,head=(.35,0,0),L=FR(.42,-.24,.44,(.6,-1,.1),(-1,0,0))),                # showing you the view
 lambda:still(0,head=(0,.05,.34)),                                                             # listening. rather too hard
 lambda:still(0,tw=-.3,head=(.5,0,-.20),R=FR(-.05,-.34,.34,(.5,-.7,.3),(0,0,1)),L=FR(.10,-.34,.34,(-.5,-.7,.3),(0,0,1))),   # hands together
 lambda:still(0,tw=.2,head=(-.5,0,.28),R=FR(-.42,-.05,.30,(-.6,-.5,-.2))),
 lambda:still(0,R=FR(-.20,-.28,.62,(.2,-.5,1.)),L=FR(.20,-.28,.62,(-.2,-.5,1.)),head=(0,.15,0)),
 lambda:still(0,lean=.10,head=(0,-.10,.45),R=FR(-.25,-.38,.40,(0,-1,.1),(0,0,-1)))]
def standing(who):
    def g(f):
        if f<8:p=STILL[f]()
        else:at=sin((f-7.5)/4*pi);p=still(0,lean=.10+.38*at,head=(.0,-.15*at,.25-.5*at),R=FR(-.14,-.30-.28*at,.42+.18*at,(0,-1,.35),(0,0,-1),(.5,.5,.3)),L=FR(.14,-.30-.28*at,.42+.18*at,(0,-1,.35),(0,0,-1),(.5,.5,.3)))
        r,l=figure(p,who);r.location=(0,0,l)
    return g
def likec(f):
    """the Likeness, as a boss: your own walk, and your own cut"""
    p=MV.walk(f/8) if f<8 else MV.slash(min(9,int((f-8)*1.29)));r,l=figure(p,'like_boy');r.location=(0,0,l)
CR.JOB.update(turncoat=(turncoat,14,1.30,1.,(84,76,42,50)),kilncrab=(kilncrab,12,1.22,1.,(84,74,42,48)),standman=(standing('paintman'),12,1.36,1.,(84,88,42,66)),standlady=(standing('paintlady'),12,1.32,1.,(84,88,42,66)))
def creature(nm,f,path):o=CR.stage;CR.stage=lambda c,r,spp,ppu,pad:gstage(c,r,24,ppu,pad);CR.one(nm,f,path);CR.stage=o
if __name__=='__main__':
    a=sys.argv
    if a[1]=='creatures':
        os.makedirs(a[2],exist_ok=True)
        for w in a[3:]:
            n,_,fr=w.partition(':')
            for f in(map(int,fr.split(',')) if fr else range(CR.JOB[n][1])):t=time.time();creature(n,f,f'{a[2]}/{n}_{f}');print(n,f,round(time.time()-t,1),flush=True)
    else:
        N=a[3:];s=gstage(len(N),1,int(os.environ.get('SPP','24')),170,360)
        for i,n in enumerate(N):
            k,_,f=n.partition(':');b0=set(bpy.data.objects);CR.JOB[k][0](int(f or 0));R=link(bpy.data.objects.new('r',None));bpy.context.view_layer.update()
            for o in [o for o in bpy.data.objects if o not in b0 and o is not R and o.parent is None]:o.parent=R
            R.location=((i-(len(N)-1)/2)*360/170,-.72,0);R.rotation_euler=(0,0,.5);R.scale=(1.30 if k[:5]!='stand' else 1.15,)*3
        f=bpy.data.objects['bounce'];f.visible_camera=True;f.is_shadow_catcher=True;s.render.filepath=a[2];bpy.ops.render.render(write_still=True);from PIL import Image;q=Image.open(a[2]).convert('RGBA');b=Image.new('RGBA',q.size,(228,196,148,255));b.alpha_composite(q);b.convert('RGB').save(a[2])
