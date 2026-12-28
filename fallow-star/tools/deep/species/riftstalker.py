"""Rift Stalker of Vespera. A skittle as tall as a door and a half, hung between four legs of twisted cords. The head leans forward and is split from crown to chin by a crooked seam; four amber lenses sit where they grew, three on one half and one on the other. It stands still for minutes. Then it does not."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from kerakit import *
b=Beast('riftstalker'); rg=np.random.default_rng(161); HC=(.02,.30,2.64); HT=-.30
b.bone('root',(0,0,1.45),(0,.2,1.45)); b.bone('shell',(0,-.02,.80),(0,.0,1.95),'root'); b.bone('neck',(0,.03,1.98),(.01,.16,2.32),'shell'); b.bone('head',(.01,.16,2.32),(.03,.36,2.95),'neck'); b.bone('lid_R',(.05,.04,2.44),(.16,.44,2.74),'head'); b.bone('lid_L',(-.03,.04,2.44),(-.12,.44,2.74),'head')
SOCK=[(.435,.235,1.70),(.430,-.265,1.62)]; HIP=[(.40,.21,1.70),(.39,-.24,1.62)]
def torso(x,y,z):
    d=egg(x,y,z,(0,-.02,1.28),(.505,.485,.66),1.24); d=smin(d,ell(x,y,z,(0,-.01,.74),(.285,.275,.16)),.12); d=smax(d,.650-z,.05) # it stands on nothing, but it has a foot like a skittle
    d=smin(d,rc(x,y,z,(0,.0,1.92),(.012,.165,2.38),.225,.128),.26); d=d+.012*noise(x,y,z,2.6,3)+.0045*noise(x,y,z,8.,5); ax=np.abs(x)
    for c in SOCK: q=np.sqrt((ax-c[0])**2+(y-c[1])**2+(z-c[2])**2); d=smin(d,np.maximum(q-.185,d-.060),.045); d=smax(d,-(q-.115),.025)
    # one shoulder is fuller than the other
    d=smin(d,ell(x,y,z,(-.27,-.10,1.86),(.24,.26,.20)),.16); d=smax(d,-(np.abs(turned(x,y,z,(0,0,1.02),.10,-.06)[2])-.006),.02)*1. if False else d
    return d
sk=b.sculpt('shell',torso,(-.72,-.66,.58),(.72,.66,2.36),.0200,15000,False,w=lambda v:(lambda n:{'shell':1-n,'neck':n})(ss(1.94,2.22,v[:,2]+.25*v[:,1])),dens=1.)
seam=lambda y,z:.022+.030*np.sin((z-2.4)*7.)+.10*(z-2.62)*.35+.0155*zig(z+.02*np.sin(z*9),17.)*np.clip((y-.18)/.10,0,1)
def hd(x,y,z): d=egg(x,y,z,HC,(.262,.285,.305),1.12,HT); d=smin(d,egg(x,y,z,(.01,.17,2.34),(.165,.165,.16),1.),.10); d=smin(d,ell(x,y,z,(-.09,.18,2.86),(.13,.18,.10)),.08); return d+.008*noise(x,y,z,4.2,7)+.003*noise(x,y,z,13,9)
EY=[on(hd,p,off=-.006) for p in((-.150,.62,2.80),(-.215,.50,2.655),(-.115,.60,2.545),(.165,.55,2.725))]; ER=(.036,.026,.021,.046); hp=pits(hd,[(p,r*1.12,0) for p,r in zip(EY,ER)],.016)
halves(b,hp,seam,((-.36,-.06,2.14),(.38,.68,3.10)),.0125,5600,wall=.032)
for p,r in zip(EY,ER):
    n=normals(hd,np.array([p]))[0]; b.ball('eye',p-n*r*.30,r*1.02,16,10,'lid_L' if p[0]<0 else 'lid_R',2.2,ax=n)
leaves(b,'leaf',(.03,.335,2.60),.225,.150,9,'head',7,HT,.30); b.sculpt('core',lambda x,y,z:egg(x,y,z,(.02,.22,2.58),(.17,.13,.23),1.,HT),(-.25,0,2.2),(.3,.45,2.95),.03,500,w='head')
# a comb of plates over the crown and down the back of the neck covers the hinge
for i in range(9):
    t=i/8; g_=lambda x,y,z:np.minimum(hd(x,y,z),torso(x,y,z)); c=on(g_,path([(.02,.36,3.05),(.01,.10,2.98),(.0,-.06,2.66),(.0,-.06,2.36),(0,-.24,2.10)],40)[int(t*38)],off=.004); nn=normals(g_,np.array([c]))[0]; al_=unit(np.cross(nn,[1.,0,0])); al_=al_ if al_[2]<0 or al_[1]<0 else -al_; d=unit(al_*.80+nn*.42); L=.095+.05*math.sin(t*pi); s_=(-1)**i*.012; v=np.linspace(0,1,8)[:,None]; u=np.linspace(-1,1,9)[None]; wd=.090*(1-.35*t)*(1-v**2.2); P=c-d*.02+np.array([1.,0,0])*(u*wd+s_)[...,None]+d*(L*v)[...,None]+unit(np.cross(d,[1,0,0]))*(.030*np.abs(u)**1.5*(1-v))[...,None]; b.sheet('comb',P,.016*(1-.7*v)*(1-.5*np.abs(u)),'head' if t<.62 else 'neck',.9,np.stack(np.broadcast_arrays(np.abs(u),v),-1))
for s,m in(('R',1),('L',-1)):
    for i,(nm,K) in enumerate((('legf',[HIP[0],(.98,.60,2.06),(1.27,.98,1.02),(1.20,1.10,.055)]),('legh',[HIP[1],(1.02,-.62,1.96),(1.36,-1.06,.96),(1.27,-1.21,.055)]))):
        # no two legs are quite the same
        j=.05*rg.normal(size=(2,3)); K=[np.array(K[0]),np.array(K[1])+j[0],np.array(K[2])+j[1],np.array(K[3])]; K=[k*[m,1,1] for k in K]; Q,R=cords(b,'cord',f'{nm}_{s}',K,(.104,.036),'shell',4,1.35+.3*i,50,7,1.,seed=20+i*7+m,cuff=((.13,.30,1.62),(.44,.62,1.50))+(((.76,.90,1.7),) if (i+(m>0))%2 else ())); foot(b,K[3]*[1,1,0],K[3]-K[0],f'{nm}_{s}_02',3,.25,.034)
        b.ball('sock',K[0]*np.array([1.,1.,1.])+np.array([m*.0,0,0]),.118,14,9,'shell',.8)
# hairs round the neck that feel the air move
fw=follow(b,sk); p,n=onskin(sk,150,rg,lambda c,n:((c[:,2]>1.98)*(c[:,2]<2.24))*1.)
for q,m in zip(p,n): d=unit(m+np.array([0,.2,-.35])+rg.normal(size=3)*.18); b.spike('hair',q-m*.004,q+d*(.05+.10*rg.uniform()),.0035,d*0+np.array([0,0,-.012]),4,4,w=fw,power=.6,dens=.6)
def paint(T):
    P=T.p; x,y,z=P.T; an=np.arctan2(x,y); S1=np.abs(x+.05*np.sin(z*5)-.03)+np.where(y>0,0,9.); S2=np.abs(z-1.18-.10*np.sin(an*2+.6)-.03*np.sin(an*7)); sm=[np.where(z<2.05,S1,9.),S2]
    A=list(shell(T,161,1.,[bandk(T,2.02,.055,(.16,.30),3,.16),bandk(T,1.80,.030,(-.22,.10),8,.09)*ss(-.5,.1,x+.2*y),bandk(T,.98,.045,(.30,.0),21,.05)*.9],sm,.42,.6,(.70,3.0)))
    H=list(shell(T,167,1.15,[bandk(T,2.86,.05,(-.5,-.4),31,.07)*(x<.02)],[],.30,.35,(1.4,3.1),rings=z+.35*y)); e=np.maximum(ss(.030,.0,np.abs(x-seam(y,z)))*(y>.1),0); H[0]=lay(H[0],'5a1512',e*.75); H[2]=np.clip(H[2]+.2*e,0,1)
    A=put5(T,'head',A,H); A=put5(T,'cord sock knot core',A,cordpaint(T,163)); K=list(shell(T,169,1.6,[],[],.12,.5,(0,3.),rings=T.t*.5)); K[0]=lay(K[0],'6b2a22',ss(.75,1.,T.t)*.6); A=put5(T,'cuff comb',A,K); F_=list(shell(T,171,2.,[],[],0.,.9,(0,1.),rings=T.s)); F_[0]=lay(F_[0],'2a1712',ss(.55,1.,T.s)*.8); A=put5(T,'toe',A,F_)
    m=T.is_('hair'); A[0][m]=mix(np.broadcast_to(hx('2a0f10'),(len(x),3)),hx('b06a3a'),T.s)[m]; A[1][m]=0; A[3][m]=0; m=T.is_('core'); A[0][m]=hx('2a0806'); A[3][m]=.12; A=lens(T,A); return leafpaint(T,A)
if __name__=='__main__': run(b,paint,[((3.3,4.6,2.0),(0,.05,1.45),33),((.75,1.9,2.75),(0,.25,2.55),42),((-4.8,1.2,1.7),(0,0,1.45),33),((1.7,2.3,1.35),(.45,.3,1.35),40)],size=2048,ao=.45,angle=60,light=dict(sky=(.35,.10,.07),sky_e=.9,sun=(-.45,.55,.7),sun_e=4.5,name='kr'))
