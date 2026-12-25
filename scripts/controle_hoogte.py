"""Vergelijkt de dakhoogte van het model met de laserhoogtemeting (AHN). De binnenplaats telt niet mee: daar meet de laser nog de (gesloopte) glazen overkapping."""
import os,sys,json,numpy as np; R=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[R,R+'/lokaal']; from lok import H; from vlakken import VLAKKEN
Z=np.load(R+'/../renders/scene.npz'); x0,y0,st=-15.875,-24.375,.25; nx,ny=160,236; z=np.full((ny,nx),-1.)
for i,(k,kl) in enumerate(json.loads(str(Z['meta']))):
    if k!='Dak - kap': continue
    for t in (Z['v%d'%i]/1000)[Z['f%d'%i]]:
        a,b=max(int((t[:,0].min()-x0)//st),0),min(int((t[:,0].max()-x0)//st)+2,nx); c,d=max(int((t[:,1].min()-y0)//st),0),min(int((t[:,1].max()-y0)//st)+2,ny)
        if a>=b or c>=d: continue
        (x1,y1,z1),(x2,y2,z2),(x3,y3,z3)=t; D=(y2-y3)*(x1-x3)+(x3-x2)*(y1-y3)
        if abs(D)<1e-6: continue
        X,Y=np.meshgrid(np.arange(a,b),np.arange(c,d)); px,py=x0+X*st,y0+Y*st; l=((y2-y3)*(px-x3)+(x3-x2)*(py-y3))/D; q=((y3-y1)*(px-x3)+(x1-x3)*(py-y3))/D; w=1-l-q; ok=(l>=0)&(q>=0)&(w>=0); z[Y[ok],X[ok]]=np.maximum(z[Y[ok],X[ok]],(l*z1+q*z2+w*z3)[ok])
gx,gy=np.meshgrid(x0+np.arange(nx)*st,y0+np.arange(ny)*st); e=z-(H(gx,gy)-5.8)
for k,p in VLAKKEN.items():
    m=(abs(z-(p[0]*gx+p[1]*gy+p[2]))<.03)&(z>9 if k not in('Ow','Oe','Zs','Zn','Zh') else z>7.6)&~np.isnan(e); q=e[m]
    if len(q): print('dakvlak %-4s mediaan %+.2f m, 80%% binnen %.2f m, n=%d'%(k,np.median(q),np.percentile(abs(q),80),len(q)))
