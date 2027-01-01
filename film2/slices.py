import cv2,numpy as np,sys
rd=lambda p:(lambda x:((x/257).astype('uint8') if x.dtype==np.uint16 else x)[...,:3])(cv2.imread(p,-1))
def go(raw,fin,f0,f1,out,S=1.):
    A=np.stack([rd(f'{fin}/{i:04d}.png') for i in range(f0,f1)]);R=np.stack([rd(f'{raw}/{i:04d}.png') for i in range(f0,f1)]);q=lambda v:int(v*S);o=[]
    for n,k,c,a,b in(('hat braid','v',200,90,250),('eyes+hair','h',258,90,250),('mouth+freckles','h',300,90,250),('scarf+strap','h',480,90,250)):
        for V,t in((R,'no grain'),(A,'final')):
            s=V[:,q(c),q(a):q(b)] if k=='h' else V[:,q(a):q(b),q(c)];im=np.clip(cv2.resize(s,(480,640),interpolation=cv2.INTER_NEAREST).astype(float)*1.7,0,255).astype('uint8');cv2.putText(im,f'{n}, {t}',(6,16),0,.5,(255,255,255),1);o.append(im)
    cv2.imwrite(out,np.concatenate([np.concatenate(o[0::2],1),np.concatenate(o[1::2],1)],0))
    g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY).astype('f4') for x in R]
    for nm,bx in dict(hat=(110,215,60,350),face=(225,370,130,280),strap=(500,640,180,330)).items():
        y0,y1,x0,x1=[q(v) for v in bx];w=cv2.createHanningWindow((x1-x0,y1-y0),cv2.CV_32F);d=np.array([cv2.phaseCorrelate(a[y0:y1,x0:x1],b[y0:y1,x0:x1],w)[0] for a,b in zip(g[:-1],g[1:])])/S;j=np.diff(d,axis=0);print(f'{nm:6} speed',np.round(np.abs(d).mean(0),2),'jerk',np.round(np.abs(j).mean(0),3),'worst',np.round(np.abs(j).max(0),2),'at frame',f0+np.abs(j).argmax(0))
if __name__=='__main__':go('v2s','v2f',36,108,'/tmp/k.png')
