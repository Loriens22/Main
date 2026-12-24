"""TUBES: chimneys with somebody in. A clump of pipes, a red plume in each that is gone the instant you look; or fans, or brushes, or brass-coloured organ pipes."""
from kin import *
b=Brood('tubes','rooted',len=2.6,mouth=[0,1.],axis='z',frame='pipe',bare=['weed'])
b.bone('root',(0,0,0),(0,0,.3)); rg=np.random.default_rng(6); N=9; P_=[(0,0)]+[(math.sin(i*2.4)*(.16+.055*i),math.cos(i*2.4)*(.16+.055*i)) for i in range(1,N)]; H=[1.55,1.25,1.4,1.0,1.2,.85,1.05,.7,.6]
for i,((x,y),h) in enumerate(zip(P_,H)):
    lean=A(x*.55,y*.55,0); C=[A(x,y,-.10),A(x,y,h*.35)+lean*.15,A(x,y,h*.7)+lean*.5+A(.04*math.sin(i*3),.04*math.cos(i*2),0),A(x,y,h)+lean]; nm=f'pipe_{i:02d}x'; b.chain(nm,[C[0]+A(0,0,.1),C[1],C[2],C[3]],'root'); w=b.along(nm); Q=path(C,54); t=np.linspace(0,1,54); r=(.062-.003*i)
    for v,rr in dict(a=r*(1+.10*np.abs(np.sin(t*(15-i)*pi))+.22*ss(.965,1.,t)),b=r*1.35*(1+.03*np.sin(t*40))*(1+.35*ss(.80,1.,t))).items():
        U,B_,T_=frames(Q) if False else (None,None,None); b.tube(f'pipe@{v}:shell',Q,rr,16,w,.9); own(b,len(b.parts)-1); q=Q[-1]; d=unit(Q[-1]-Q[-2]); b.at=q; b.tube(f'pipe@{v}:gum',np.array([q+d*.012,q-d*.05,q-d*.16]),np.array([rr[-1]*.86,rr[-1]*.70,rr[-1]*.5]),14,w,.3); b.at=None
    q=Q[-1]; d=unit(Q[-1]-Q[-2]); s=unit(np.cross(d,[0,1,.2])); u=np.cross(s,d); pn=f'plume_{i:02d}x'; b.chain(pn,[q-d*.02,q+d*.16,q+d*.34],f'{nm}_02'); wp=b.along(pn); b.at=q; b.tube('plume@a:gum',np.array([q-d*.04,q+d*.10,q+d*.26,q+d*.36]),np.array([.030,.030,.024,.006]),8,wp,.4)
    for k in range(34): z=.05+.30*k/33; g=k*2.4; e=s*math.cos(g)+u*math.sin(g); l=.13*math.sin(min(1,k/33*.85+.18)*pi)**.6; b.sheet('plume@a:web',np.array([[q+d*(z+l*.65*rr2)+e*l*rr2+(-s*math.sin(g)+u*math.cos(g))*x*.016*(1-.6*rr2) for x in(-1,0,1)] for rr2 in(0,.4,.75,1)]),.005,wp,.3)
    for k in range(26): g=k/26*2*pi; e=s*math.cos(g)+u*math.sin(g); R0=q+d*.03; b.sheet('plume@b:web',np.array([[R0+e*(.02+.27*rr2)+d*(.24*rr2**.8)+(-s*math.sin(g)+u*math.cos(g))*x*(.006+.020*rr2) for x in(-1,0,1)] for rr2 in np.linspace(0,1,7)]),.004,wp,.35)
    for sg in(1,-1): # a pair of turrets
        t2=np.linspace(0,1,64); X=np.array([q+s*sg*.075+d*(.04+.28*z)+(s*math.cos(z*9*pi)+u*math.sin(z*9*pi))*(.115*(1-z*.92)) for z in t2]); b.sheet('plume@c:web',np.array([[X[j]*(1)+((s*math.cos(z*9*pi)+u*math.sin(z*9*pi))*.050*o_*(1-z*.6)+d*.02*o_) for j,z in enumerate(t2)] for o_ in np.linspace(0,1,4)]),.005,wp,.5)
    b.at=None; b.grow([f'{pn}_00',f'{pn}_01'],q,'plume')
b.sculpt('foot:shell',lambda x,y,z:ell(x,y,z,(0,0,-.10),(.62,.58,.20))+.05*np.sin(x*9)*np.cos(y*8)+.02*np.sin(x*23+z*9)*np.sin(y*21),(-.75,-.75,-.4),(.75,.75,.25),.03,1600,w='root'); leaves(b,'weed@a:leaf',[(math.sin(i)*.4,math.cos(i)*.4,.02) for i in range(14)],'root',9,.42,2,(.5,.5,.2),(0,0,1),.25); b.breed(ao=.3)
