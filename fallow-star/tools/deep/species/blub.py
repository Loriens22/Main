"""Azure Blub, pictures 16 and 17: a plump sky-blue block on four stub feet, two tall squared ears near the front edge, slit eyes and a nose of the same dark purple. .44 m long, .36 m high in the body, feet .11, ears .21."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from liftkit import *
b=Beast('blub'); H=.108; C=(0,0,H+.176); B=(.215,.222,.180)
b.bone('root',(0,0,H),(0,0,H+.12)); b.bone('body',(0,-.05,H+.12),(0,.05,H+.20),'root'); b.bone('head',(0,.05,H+.17),(0,.22,H+.17),'body')
def f(x,y,z):
    ax=np.abs(x); d=rb(x,y,z,C,B,.052); d=d-.010*np.exp(-(((ax-.0)/.15)**2+((z-C[2]+.02)/.12)**2))*0; d=smin(d,ell(ax,y,z,(.115,.200,H+.085),(.105,.050,.075)),.05); d=smin(d,ell(x,y,z,(0,.216,H+.105),(.062,.034,.046)),.030) # cheeks and muzzle
    d=smin(d,ell(x,y,z,(0,-.02,H+.02),(.17,.18,.05)),.05); d=smin(d,ell(x,y,z,(0,-.225,H+.12),(.045,.030,.040)),.03) # belly, stub of a tail
    for sy in(1,-1): d=smin(d,rb(ax,y,z,(.150,sy*.150,.074),(.046,.050 if sy>0 else .054,.074),.026),.028)
    d=smin(d,rbt(ax,y,z,(.107,.105,H+.352+.012),(.056,.024,.105),.021,ry=.10,rx=-.10),.022); e=rbt(ax,y,z,(.109,.131,H+.372),(.032,.010,.078),.010,ry=.10,rx=-.10); d=smax(d,-e,.012) # ears, hollow in front
    d=smin(d,ell(ax,y,z,(.150,.216,H+.186),(.052,.018,.012)),.016); d=smin(d,ell(ax,y,z,(.150,.217,H+.137),(.044,.014,.010)),.014); d=smax(d,-rb(ax,y,z,(.150,.236,H+.160),(.040,.030,.0165),.012),.009) # lids over and under, sockets between them
    d=d+.004*np.exp(-((z-(H+.035))/.012)**2)*ss(.05,.10,np.abs(y))*ss(.05,.09,ax) # fold where the legs begin
    return d+.0022*noise(x,y,z,24.,2)+.0010*noise(x,y,z,60.,4)
def w(v):
    x,y,z=v.T; ear=ss(H+.335,H+.365,z); e2=ss(H+.40,H+.44,z); o={}; R=x>0; leg=ss(H+.03,H-.03,z); lo=ss(.050,.026,z)
    for s,m in(('R',R),('L',~R)):
        o[f'ear_{s}_00']=ear*(1-e2)*m; o[f'ear_{s}_01']=ear*e2*m
        for k,q in(('f',y>0),('h',y<=0)): o[f'leg{k}_{s}_00']=leg*(1-lo)*m*q; o[f'leg{k}_{s}_01']=leg*lo*m*q
    r=(1-ear)*(1-leg); h=ss(.02,.14,y); o['head']=r*h; o['body']=r*(1-h)*ss(H,H+.09,z); o['root']=r*(1-h)*(1-ss(H,H+.09,z)); return o
for s,m in(('R',1),('L',-1)):
    b.chain(f'ear_{s}',[(m*.100,.105,H+.345),(m*.107,.108,H+.42),(m*.115,.118,H+.475)],'head')
    for k,y in(('f',.150),('h',-.150)): b.chain(f'leg{k}_{s}',[(m*.150,y,H+.01),(m*.150,y,.048),(m*.150,y+.012,.0)],'root')
    b.bone(f'eye_{s}',(m*.150,.205,H+.158),(m*.150,.235,H+.158),'head')
b.sculpt('skin',f,(-.29,-.29,-.02),(.29,.29,.62),.0052,15000,True,w=w,dens=1.)
from sculpt import ell as E_
for s,m in((('R',1)),(('L',-1))): b.sculpt('eye',lambda x,y,z:rb(x,y,z,(m*.150,.211,H+.160),(.041,.012,.020),.0095),(m*.150-.06,.18,H+.12),(m*.150+.06,.25,H+.20),.0022,700,w=f'eye_{s}',dens=1.3)
b.sculpt('nose',lambda x,y,z:smin(rb(x,y,z,(0,.243,H+.112),(.036,.012,.0165),.0095),ell(x,y,z,(0,.246,H+.116),(.022,.012,.012)),.01)+.0006*noise(x,y,z,90.,3),(-.06,.215,H+.08),(.06,.27,H+.15),.0022,900,w='head',dens=1.3)
rg=np.random.default_rng(3)
for i in range(6): # whiskers, short and clear
    m=1 if i%2 else -1; k=i//2; a=np.array([m*.052,.246,H+.098-.012*k]); b.tube('hair',path([a,a+[m*.040,.012,.004-.006*k],a+[m*.082,.006,-.004-.014*k]],8),.0011*np.linspace(1,.35,8),4,'head',.4)
def paint(T):
    P=T.p; q=P-np.array(C,F); ed=edgeness(P,C,B); med=fbm(P,14,5); big=fbm(P,6,8); fine=fbm(P,90,7,3); up=T.n[:,2]; z=P[:,2]; one=np.ones(len(z),F)
    k=ss(.52,.86,ed+.13*med+.06*fine); pane=ss(.62,.30,ed+.12*big); pan2=ss(.40,.16,ed+.10*med); side=np.abs(T.n[:,0])
    c=mix(np.broadcast_to(hx('63b4ee'),(len(z),3)),hx('8fd4f8'),k); c=lay(c,'4a9be4',pane*.60); c=lay(c,'3a86d8',pan2*.55); c=lay(c,'3f8fd0',.40*side); c=lay(c,'b9f0ff',ss(.80,.97,ed+.05*med)*.75); c=lay(c,'59b8d8',.5*ss(H+.13,H-.02,z))
    # beads of light under the skin, thick along the border of each pane, and slow clouds between them
    b1,b2,bi=cell(P,42,11,.9); rim=np.exp(-((ed-.60+.08*big)/.13)**2); bead=ss(.30,.10,b1)*(bi>.74-.38*rim); halo=ss(.75,.15,b1)*(bi>.74-.38*rim); c=lay(c,'c8f6ff',bead*.65); c=lay(c,'8adcff',halo*.25)
    vein=ridged(P,9,9,4); c=lay(c,'2f74c4',ss(.82,.95,vein)*.30*(1-k)); c=lay(c,'7fd0ff',ss(.35,.9,big)*.25)
    # soft scales, only where the skin folds: along the edges, the crown and the feet
    g,si=scales(P,95,5,.8,.14); sc=np.clip(ss(.66,.92,ed)+ss(H+.02,H-.04,z)+.0,0,1)*ss(-.2,.5,med+.3); c*=(1+.05*fine+(si-.5)*.10*sc)[:,None]; c=lay(c,'3d8cc8',(1-g)*.30*sc)
    ear=ss(H+.33,H+.36,z); inn=ear*ss(.45,.8,T.n[:,1])*ss(.036,.026,np.abs(np.abs(P[:,0])-.110)); c=lay(c,'a6e6fc',ear*.55*(1-inn)); c=lay(c,'3f8fe0',inn*.70); ev=ridged(P*np.array([1,1,.35],F),30,4,3); c=lay(c,'2c66bc',inn*ss(.72,.92,ev)*.6); c=lay(c,'d6f8ff',ear*ss(H+.455,H+.475,z)*.6)
    leg=ss(H,H-.03,z); c=lay(c,'86d6ee',leg*.45); c=lay(c,'4f9cc4',ss(.030,.0,z)*.7); mz=np.exp(-((P[:,0]/.070)**2+((z-H-.095)/.050)**2))*ss(.17,.22,P[:,1]); c=lay(c,'3377c4',mz*.55)
    es=np.exp(-(((np.abs(P[:,0])-.150)/.055)**2+((z-H-.160)/.032)**2)**1.5)*ss(.17,.21,P[:,1]); c=lay(c,'2d64ac',es*.65)
    h=.0007*g*sc+.0005*bead+.0003*fine+.0005*med-.0006*ss(.8,.95,vein)*(1-k); ro=np.clip(.24+.10*(1-g)*sc+.06*med+.10*leg-.06*bead,.08,1); em=.02+.05*k+.20*bead+.10*halo*.6+.04*ear; tr=np.clip(.45+.35*k+.30*ear+.2*halo-.25*mz,0,1)
    e=T.is_('eye'); ey=mix(np.broadcast_to(hx('180a2c'),c.shape),hx('5b2f8c'),np.clip(ss(H+.170,H+.150,z)*.9+.15*fine,0,1)); c[e]=ey[e]; h=np.where(e,0,h); ro=np.where(e,.035,ro); em=np.where(e,.01,em); tr=np.where(e,0,tr)
    n=T.is_('nose'); c[n]=mix(np.broadcast_to(hx('331848'),c.shape),hx('6a3c92'),np.clip(.45+.6*med+.5*ss(H+.112,H+.128,z),0,1))[n]; h=np.where(n,.0007*ridged(P,130,3,2),h); ro=np.where(n,.22,ro); em=np.where(n,0,em); tr=np.where(n,.05,tr); w_=T.is_('hair'); c[w_]=hx('dff6ff'); tr=np.where(w_,.6,tr); em=np.where(w_,.02,em); void=one; return c,h,ro,em,tr
if __name__=='__main__': run(b,paint,[((.62,1.02,.72),(0,0,.31),38),((.05,.80,.36),(0,0,.27),40),((1.2,.1,.35),(0,0,.30),38),((.9,-.8,.65),(0,0,.30),38)],size=2048,ao=.35,angle=62,light=dict(sky=(.35,.62,.75),sky_e=1.0,sun_e=3.5))
