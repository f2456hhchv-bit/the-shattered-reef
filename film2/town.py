import sys;from world2d import *
def seg(X,Y,p,q):
    dx,dy=q[0]-p[0],q[1]-p[1];t=np.clip(((X-p[0])*dx+(Y-p[1])*dy)/(dx*dx+dy*dy),0,1);return np.hypot(X-p[0]-t*dx,Y-p[1]-t*dy)
def path(X,Y):
    d=(np.hypot((X+1.5)*.85,Y-1.6)-2.9);L=[((-8,-4.5),(-2,.5),.95),((-8,8),(-3,4),.9),((.8,4.2),(4.6,7),.85),((4.6,7),(5,13),.85),((5,13),(2.3,20),.8),((0,-.5),(3.6,-4.5),.75),((1.4,-5),(1.2,-9.4),.55),((1.2,-9.4),(7,-13),.6)]
    for p,q,w in L:d=np.minimum(d,seg(X,Y,p,q)-w)
    return d
def build(s,blades=420000):
    light(s,4.6,(1.,.86,.68),(.34,.46,.64),.85);ground(15,41,path,3,blades,0,-.5)
    house(4.9,-7.1,-math.pi/4,seed=4);house(2.3,8.6,-math.pi/4,2.7,2.5,2.0,((.045,.080,.115),(.10,.165,.215)),(.56,.53,.45),9);house(-7.6,10.5,math.pi/4,2.8,2.4,1.8,((.20,.14,.05),(.38,.28,.11)),(.62,.56,.44),6)
    well(2.9,-.6);barrel(1.9,-6.2);barrel(1.35,-6.7,.9);crate(.25,-7.5,0,.33,.3);crate(.05,-7.45,.67,.24,.8);crate(-.55,-7.9,0,.28,1.1);lamp(-1.8,-2.6);lamp(-3.5,7.6);lamp(5.0,-.4);lamp(-6.0,1.3)
    oak(-4.6,-10.6,1.35,3,n=80000);oak(-4.1,-16.2,1.4,8,n=80000);oak(-3.2,17.5,1.4,12,n=60000);oak(6.2,-15.5,1.3,15,n=60000);bush(-1.5,-14.4,1.15,5);bush(1.6,-16.2,1.,6);bush(6.6,2.6,1.1,7);bush(-5.9,-7.2,1.,9);rk=stone('rock',(.10,.11,.115),(.34,.35,.34),2.2);rock(-1.9,-5.9,.42,3,rk);rock(-1.35,-6.25,.25,5,rk);rock(5.9,-11.6,.3,7,rk);rock(-6.1,13.,.36,9,rk)
if __name__=='__main__':
    import hero as HR
    w,h,ppu,spp=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);t=time.time();s=view(w,h,ppu,(0,0,0),spp);build(s,int(sys.argv[6]) if len(sys.argv)>6 else 420000);r_,l_=HR.hero(.25,1.);HR.place(r_,l_,0,-.5,.35);s.view_settings.exposure=.35;print('build',round(time.time()-t,1),flush=True);s.render.filepath=sys.argv[5];bpy.ops.render.render(write_still=True);print('all',round(time.time()-t,1))
