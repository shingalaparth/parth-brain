# colour fix for the grey-background shots: less exposure, real contrast, lemon yellow back to warm gold. Skin and grey stay natural.
import numpy as np
def fix(rgb,st=1.0):
    x=np.clip(np.asarray(rgb,np.float64),0,1);mx=x.max(-1);mn=x.min(-1);d=mx-mn+1e-9
    h=np.where(mx==x[...,0],((x[...,1]-x[...,2])/d)%6,np.where(mx==x[...,1],(x[...,2]-x[...,0])/d+2,(x[...,0]-x[...,1])/d+4))*60;s=d/(mx+1e-9);h=np.where(h>330,h-360,h)
    Y=x@np.array([.2126,.7152,.0722]);px=[0,.12,.3,.45,.6,.75,.88,1];py=[0,.045,.155,.285,.44,.63,.84,1];Y2=np.interp(Y,px,py)
    skin=np.clip((43-h)/9,0,1)*np.clip((s-.12)/.12,0,1)*np.clip((h+10)/10,0,1);gold=np.clip((h-36)/9,0,1)*np.clip((84-h)/14,0,1)*np.clip((s-.09)/.13,0,1)
    Y2=Y2*(1-.55*skin)+Y*(.55*skin)-.075*gold*np.clip((Y-.35)/.3,0,1)*np.clip((1.02-Y)/.15,0,1);Y2=np.clip(Y2*st+Y*(1-st),0,1)
    w=gold*st;h2=h+w*(39.5-h)*.72;s2=np.clip(s*(1+w*(.85-.55*s)),0,.93)*(1+.04*skin*st);s2=np.clip(s2,0,.95)
    def mk(V):
        c=V*s2;hp=(h2%360)/60;q=c*(1-np.abs(hp%2-1));z=np.zeros_like(c);i=np.floor(hp).astype(int)%6
        return np.stack([np.choose(i,[c,q,z,z,q,c]),np.choose(i,[q,c,c,q,z,z]),np.choose(i,[z,z,q,c,c,q])],-1)+(V-c)[...,None]
    o=mk(np.ones_like(mx));V=np.clip(Y2/(o@np.array([.2126,.7152,.0722])+1e-6),0,1);return np.clip(o*V[...,None],0,1)
def cube(path,st=1.0,N=49):
    a=np.linspace(0,1,N);B,G,R=np.meshgrid(a,a,a,indexing='ij');o=fix(np.stack([R,G,B],-1),st).reshape(-1,3)
    open(path,'w').write(f'LUT_3D_SIZE {N}\n'+'\n'.join('%.5f %.5f %.5f'%tuple(v) for v in o)+'\n')
if __name__=='__main__':cube('grey.cube',1.0)
