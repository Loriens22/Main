"""Sinker of Vespera. From above it is a flat round stone with ash on it. Under the stone hangs the rest: a squat shell in three hoops of plates, a ring of lit slits below the rim, a dark tapering tail wound like a screw, two shovels, four legs that slide out of themselves. The stone is a lid."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from kerakit import *
b=Beast('sinker'); rg=np.random.default_rng(262)
b.bone('root',(0,0,.80),(0,.2,.80)); b.bone('shell',(0,0,.55),(0,0,1.05),'root'); b.bone('neck',(0,.0,1.05),(0,.02,1.27),'shell'); b.bone('cap',(0,-.33,1.32),(0,.50,1.40),'neck'); b.chain('tail',[(0,-.16,.58),(0,-.42,.40),(0,-.66,.24),(0,-.86,.10)],'shell')
def torso(x,y,z):
    d=egg(x,y,z,(0,.0,.80),(.455,.440,.33),1.05); d=smin(d,rc(x,y,z,(0,0,1.02),(0,.02,1.28),.300,.262),.16); d=smin(d,rc(x,y,z,(0,-.10,.62),(0,-.36,.44),.29,.20),.14); ax=np.abs(x)
    for c,r in(((.36,.29,.86),.125),((.42,-.02,.70),.085),((.36,-.30,.66),.085)): q=np.sqrt((ax-c[0])**2+(y-c[1])**2+(z-c[2])**2); d=smin(d,np.maximum(q-r*1.5,d-.045),.04); d=smax(d,-(q-r),.02)
    return d+.010*noise(x,y,z,3.4,3)+.004*noise(x,y,z,10.,5)
SA=[-1.75,-1.32,-.98,-.60,-.36,.02,.22,.66,.96,1.12,1.62]; SH=[.030,.052,.040,.062,.034,.058,.040,.050,.030,.044,.034]
ST=[]
for a,h in zip(SA,SH): r=float(girth(torso,a,1.185)); ST.append((math.sin(a)*r,math.cos(a)*r,1.185,h,a))
def tk(x,y,z):
    d=torso(x,y,z)
    for px,py,pz,h,a in ST: d=smin(d,np.maximum(np.sqrt((x-px)**2+(y-py)**2+((z-pz)*.55)**2)-.050,d-.014),.02); d=smax(d,-(np.sqrt((x-px)**2+(y-py)**2+((z-pz)*(.018/h))**2)-.0185),.008)
    return d
sk=b.sculpt('shell',tk,(-.68,-.70,.24),(.68,.62,1.36),.0165,13000,False,w=lambda v:(lambda n,t:{'shell':(1-n)*(1-t),'neck':n,'tail_00':(1-n)*t})(ss(1.04,1.20,v[:,2]),ss(-.18,-.42,v[:,1]+.4*(v[:,2]-.5))),dens=1.)
for px,py,pz,h,a in ST: b.ball('eye',(px-math.sin(a)*.016,py-math.cos(a)*.016,pz),.020,10,8,'neck',1.8,sq=(.8,.8,h/.020),ax=(math.sin(a),math.cos(a),0))
# the tail: a screw of dark glassy stone
K=np.array([(0,-.16,.58),(0,-.42,.40),(0,-.66,.24),(0,-.86,.10)],float); Q=path(K,64); t=np.linspace(0,1,64); al=b.along('tail'); R=.215*(1-t)**.85+.012; T_=unit(np.gradient(Q,axis=0)); U=np.tile([1.,0,0],(64,1)); W=np.cross(T_,U); a_=np.linspace(0,2*pi,25)[None]; tt=t[:,None]; rid=.5+.5*np.cos(a_-tt*2*pi*5.5); RR=R[:,None]*(1+.34*rid**4*(1-.4*tt)); P=Q[:,None]+U[:,None]*(np.cos(a_)*RR)[...,None]+W[:,None]*(np.sin(a_)*RR)[...,None]; b.sheet('tail',P,.003,al,1.,np.stack(np.broadcast_arrays(rid,tt),-1))
# three hoops of plates, each over the next
for k,(z0,n,L,rs,lf) in enumerate(((.690,12,.23,.030,.008),(.850,13,.23,.034,.016),(1.020,12,.24,.044,.024))): around(b,'plate',torso,z0,n,L,'shell',seed=20+k,off=.5*(k%2),lift=lf,rise=rs,keel=.022,th=.024,rag=.030,point=2.6,over=1.55)
# the lid: outline of a stone, gravel on top, thin leaves below
FA=[(.15,.560),(1.02,.525),(1.75,.590),(2.62,.545),(3.35,.500),(4.20,.575),(5.05,.520),(5.72,.585)] # broken along eight faces, like a piece of a lava flow
def OUT(a,off=0.): return np.minimum.reduce([(R_-off*(.5+.5*math.sin(i*2.7)))/np.maximum(np.cos(a-c),.2) for i,(c,R_) in enumerate(FA)])
def cap(x,y,z):
    r=np.hypot(x,y-.03); a=np.arctan2(x,y-.03); lay_=(z-1.30)/.052+.35*noise(x,y,0*x,5.,3); st=np.floor(lay_); fr=lay_-st; led=.016+.030*(.5+.5*np.sin(st*4.1+1.3+a*1.2))+.012*np.abs(fr-.5); o=OUT(a,.05)-led+.010*noise(x,y,z,14.,15)+.006*noise(x,y,z,33.,16)
    q=np.clip(r/o,0,1.2); pl=np.floor(noise(x,y,0*x,3.1,11)*2.6+1.2)*.012+.010*noise(x,y,0*x,9.,12)+.005*noise(x,y,0*x,25.,13); top=1.442+.030*(1-q**2)+pl; bot=1.275+.085*q**1.6+.010*np.abs(np.sin(a*19+np.sin(a*3)))*q; return smax(smax(z-top,bot-z,.012),(r-o)*.9,.012)
b.sculpt('cap',cap,(-.72,-.68,1.22),(.72,.74,1.56),.0128,13000,False,w='cap',dens=1.25)
for i in range(120): # grit and splinters that have baked on
    a=rg.uniform(0,2*pi); r=.44*math.sqrt(rg.uniform()); x,y=math.sin(a)*r,.03+math.cos(a)*r; s_=.006+.022*rg.uniform()**3; z_=float(1.60-1e-3*np.argmax(cap(np.full(300,x,F),np.full(300,y,F),(1.60-1e-3*np.arange(300)).astype(F))<0)); o=b.ball('grit',(x,y,z_+s_*.15),s_,5,4,'cap',1.1,sq=(.8+.9*rg.uniform(),.8+.9*rg.uniform(),.55)); o['v']=o['v']+rg.normal(size=o['v'].shape)*s_*.22; o['n']=vnormals(o['v'],o['f'])
for i in range(30): # what stands behind the slits when the lid goes up
    a=i/30*2*pi; v=np.linspace(0,1,9)[:,None]; u=np.linspace(0,1,6)[None]; r=.235*(1-u*.72); P=np.stack(np.broadcast_arrays(np.sin(a+.25*u+.05*np.sin(v*6))*r,.03+np.cos(a+.25*u+.05*np.sin(v*6))*r,1.24+.105*v*(1-.25*u)),-1); b.sheet('leaf',P,.004*np.ones((9,6)),'neck',.7,np.stack(np.broadcast_arrays(u,v),-1))
b.ball('core',(0,.03,1.27),.20,18,8,'neck',.4,sq=(1,1,.22),ax=(0,0,1))
# legs that slide: each length is a sleeve in the one before
def slide(nm,K,r,parent):
    K=[np.array(k,float) for k in K]; b.chain(nm,K,parent)
    for i in range(len(K)-1):
        A,B_=K[i],K[i+1]; d=B_-A; n=4; 
        for j in range(n): t0,t1=j/n-.03,(j+1)/n+.05; q=A+d*np.linspace(t0,t1,6)[:,None]; rr=(r[i]+(r[i+1]-r[i])*(j/n))*(1-.10*j)*np.array([.86,1.0,1.02,1.0,1.10,.96]); b.tube('sleeve',q,rr,10,f'{nm}_{i:02d}',1.)
        b.tube('cord',np.array([A,A+d*.5,B_]),r[i+1]*.62,7,f'{nm}_{i:02d}',.8)
    for i in range(1,len(K)-1): burl(b,'knot',K[i],r[i]*1.12,f'{nm}_{i:02d}',unit(K[i+1]-K[i-1]),int(abs(K[i][1])*40)+i)
for s,m in(('R',1),('L',-1)):
    for nm,K in(('legf',[(.40,.0,.70),(.86,.16,.92),(.98,.26,.05)]),('legh',[(.34,-.30,.66),(.74,-.60,.84),(.84,-.78,.05)])): K=[np.array(k)*[m,1,1] for k in K]; slide(f'{nm}_{s}',K,(.078,.052,.034),'shell'); foot(b,K[2]*[1,1,0],K[2]-K[0],f'{nm}_{s}_01',3,.17,.026)
    K=[np.array(k)*[m,1,1] for k in[(.35,.28,.86),(.72,.62,1.10),(.60,1.02,.72),(.50,1.18,.46)]]; Q,R=cords(b,'cord',f'dig_{s}',K,(.115,.075),'shell',4,1.2,40,7,1.,seed=31+m,cuff=((.10,.40,1.5),(.46,.72,1.45)))
    d=unit(K[3]-K[2]); sd=np.array([m,0,0.]); up=np.cross(sd,d)*m
    for i in range(4): # the shovel: four broad chisels side by side
        o=(i-1.5)*.085; c=K[2]+d*.10+sd*o; L=.44-.05*abs(i-1.3); v=np.linspace(0,1,12)[:,None]; u=np.linspace(-1,1,7)[None]; wd=.052*(1-.25*v)*(1-ss(.86,1.,v)*.55); P=c+d*(L*v)[...,None]+sd*(u*wd+o*.55*v)[...,None]+up*(-.10*v**2+.030*(1-u*u)*(1-v)+.02*np.sin(v*3))[...,None]; b.sheet('claw',P,.050*(1-.90*v**1.3)*(1-.35*np.abs(u)),f'dig_{s}_02',1.1,np.stack(np.broadcast_arrays(v,np.abs(u)),-1))
def paint(T):
    P=T.p; x,y,z=P.T; an=np.arctan2(x,y); A=list(shell(T,262,1.25,[bandk(T,1.075,.040,(.10,-.12),5,.06),bandk(T,.70,.030,(-.25,.1),9,.05)],[],.40,.95,(.3,1.5)))
    A=put5(T,'plate',A,shell(T,265,1.5,[ss(.86,.97,T.t+.04*fbm(P,14,3))*.75],[],.25,.8,(.3,1.35),rings=T.t*.35))
    tl=list(cordpaint(T,267,1.,'1c1216','07050a','4a2a34')); tl[0]=lay(tl[0],'5a3540',ss(.6,1.,T.s)*.6); tl[0]=lay(tl[0],'8d5a40',ss(.7,1.,T.s)*ss(.1,.5,fbm(P,20,4))*.4); tl[2]=np.clip(.20+.25*(1-T.s)+.2*fbm(P,30,5),.08,.8); A=put5(T,'tail',A,tl)
    # the lid wears the colour of the ground: dark ash, a little crust of iron
    g1,g2,gi=cell(P,17,9); med=fbm(P,7,21); fine=fbm(P,40,22,4); one=(len(z),3); up=ss(.55,.95,T.n[:,2]); ash=ss(-.15,.35,fbm(P,3.2,31)+.35*fine)*up; q=mix(np.broadcast_to(hx('2b2827'),one),hx('5b5350'),np.clip(.42+.8*med+.35*fine,0,1)); ly=np.abs(np.sin((z*19+.4*med)*pi)); q=lay(q,'191615',(1-ly)**4*(1-up)*.8); v1,v2,vi=cell(P*np.array([1,1,.3],F),6.5,41,1.); q=lay(q,'121010',ss(.05,.0,v2-v1)*.85); q=lay(q,'86604f',ash*.72); q=lay(q,'b08a74',ash*ss(.2,.6,fine)*.35); q=lay(q,'17120f',(gi<.18)*ss(.35,.15,g1)*.6); und=ss(1.372,1.330,z); ivory=shell(T,268,1.3,[],[],.2,.6,(1.2,1.5)); C=[q,.004*ss(.5,.1,g1)*(gi>.6)+.004*fine+.005*med-.010*ss(.05,.0,v2-v1)-.004*(1-ly)**3*(1-up),np.clip(.72+.20*ash+.08*fine,0,1),0*z,.05+0*z]
    for i in range(5): C[i]=C[i]*(1-und[:,None])+ivory[i]*und[:,None] if i==0 else C[i]*(1-und)+ivory[i]*und
    A=put5(T,'cap grit',A,C); A=put5(T,'cord knot core',A,cordpaint(T,263)); sl=list(shell(T,269,2.2,[],[],.1,.9,(0,1.2),rings=T.s*.6)); sl[0]=lay(sl[0],'4a2620',ss(.25,.0,T.s)*.8); A=put5(T,'sleeve',A,sl)
    cl=list(shell(T,270,2.,[],[],0.,.6,(0,1.),rings=T.s*.4)); cl[0]=lay(cl[0],'3b221c',ss(.55,.95,T.s)*.8); cl[2]=np.clip(cl[2]-.12*ss(.5,1,T.s),.12,1); A=put5(T,'claw toe',A,cl)
    m=T.is_('eye'); r=T.s; A[0][m]=mix(np.broadcast_to(hx('ffc46a'),one),hx('b5380c'),ss(.05,.45,r))[m]; A[1][m]=0; A[2][m]=.1; A[3][m]=(.9-.8*ss(.1,.5,r))[m]; A[4][m]=.6; return leafpaint(T,A)
if __name__=='__main__': run(b,paint,[((2.2,3.2,1.7),(0,.05,.78),33),((.9,1.7,1.55),(0,.1,1.12),42),((-2.6,-1.9,1.2),(0,-.1,.75),36),((.9,1.2,2.9),(0,.05,1.2),36)],size=2048,ao=.4,angle=60,light=dict(sky=(.35,.10,.07),sky_e=.9,sun=(-.45,.55,.7),sun_e=4.5,name='kr'))
