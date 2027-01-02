# creatures, trees, rocks and the rest in the new paint and light.  python3 gcreat.py creatures OUT name...  |  wild OUT name...
import sys,os;from gland import *;from glossmove import gstage;import gbeasts,creatures as CR,wild as WI,wild_b as WB,sprites as SPR
OPT=dict(goose=(1.35,1.1,.45,.3),crab=(1.9,1.45,.22,.9),boss=(1.9,1.4,.24,.8),moth=(1.7,1.3,.4,.4),leech=(2.0,1.4,.2,.9),knot=(1.9,1.4,.25,.8))
def creature(nm,f,path):
    o0,o1=CR.stage,CR.spin;CR.stage=lambda c,r,spp,ppu,pad:gstage(c,r,24,ppu,pad);had=set(bpy.data.materials)
    def sp(*a,**k):
        if nm in('crab','goose','moth','leech','boss','knot'):return o1(*a,**k)
        v,s,r,c=OPT.get(nm,(1.9,1.35,.3,.6));paint_up(set(bpy.data.materials)-had,v,s,r,c);return o1(*a,**k)
    CR.spin=sp;CR.one(nm,f,path);CR.stage,CR.spin=o0,o1
WOPT=dict(pine=(2.5,1.25,.35,.4),oak=(2.3,1.3,.3,.5),birch=(1.5,1.2,.3,.5),bush=(2.3,1.3,.28,.6),yew=(2.4,1.3,.3,.5),stone=None,copper=None,iron=None,willow=(1.9,1.25,.3,.5),thorn=(1.15,1.2,.4,.3),ironw=(1.9,1.25,.3,.5),silver=None,nacre=None)
import gtrees as GT
def wild(nm,out):
    """as wild.one, lit by the new sun"""
    M=WB if nm in WB.JOB else WI;fam=nm.rstrip('x').rstrip('0123456789');new=nm in GT.T;g=GT.T[nm] if new else M.JOB[nm];M=WI
    l0=WI.light;rk=K.rockm
    def li(s,*a):
        light(s,3.55,(1.,.86,.62),(.42,.60,1.),.48);o=bpy.data.objects['s'];o.rotation_euler=Vector(SUN).to_track_quat('-Z','Y').to_euler();o.data.angle=.10;s.view_settings.view_transform='Standard';s.view_settings.look='None'
    had=set(bpy.data.materials)
    def job():
        K.rockm=(lambda *a,**k:mt((.64,.42,.24),(.92,.72,.48),2.6,.34,coat=.5)) if fam in('stone','silver','nacre','copper','iron','coal','gstorm','gfire','glight','gblood') else rk
        z=g();K.rockm=rk;o=WOPT.get(fam,(1.9,1.3,.34,.5));o and not new and paint_up(set(bpy.data.materials)-had,*o);return z
    WI.light=li;WI.JOB=dict(WI.JOB)|{nm:job};sh=WI.shoot
    def shoot_(p):
        s=bpy.context.scene;s.view_settings.exposure=0;s.cycles.samples=40;sh(p)
    WI.shoot=shoot_;WI.one(nm,out,40);WI.shoot,WI.light=sh,l0
WJ=dict(WI.JOB)|dict(WB.JOB) if 0 else None
if __name__=='__main__':
    a=sys.argv;os.makedirs(a[2],exist_ok=True)
    if a[1]=='creatures':
        for w in a[3:]:
            n,_,fr=w.partition(':')
            for f in(map(int,fr.split(',')) if fr else range(CR.JOB[n][1])):t=time.time();creature(n,f,f'{a[2]}/{n}_{f}');print(n,f,round(time.time()-t,1),flush=True)
    else:
        for n in a[3:]:t=time.time();wild(n,a[2]);print(n,round(time.time()-t,1),flush=True)
