"""Breaker Shield, 3.4 m: shoreline armour. Keeled bronze plates that overlap towards the tail, a three-cornered head shield, feelers under it, six pillars for legs with ringed cuffs and five clawed toes."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('breaker'); LEG=[(.86,.16),(-.12,.02),(-1.02,-.16)]
T=[(1.74,.12,.08,.10,.62),(1.58,.27,.13,.17,.66),(1.28,.36,.2,.25,.72),(.9,.60,.28,.32,.80),(.2,.74,.34,.40,.84),(-.6,.72,.32,.38,.82),(-1.2,.50,.24,.28,.74),(-1.7,.22,.12,.14,.60),(-2.0,.04,.03,.03,.52)]; base=body(T,2.3)
def legpts(y,o): return [(.50,y,.74),(1.02,y+.05+o,.80),(1.16,y+.16+o,.24),(1.20,y+.30+o,.09)]
def f(x,y,z):
    a=np.abs(x); d=base(x,y,z)
    for y0,o in LEG: q=legpts(y0,o); d=smin(d,rc(a,y,z,q[0],q[1],.25,.205),.14); d=smin(d,rc(a,y,z,q[1],q[2],.195,.165),.07); d=smin(d,ell(a,y,z,(1.18,q[3][1]-.03,.115),(.20,.21,.115)),.06)
    d=smin(d,ell(a,y,z,(.25,1.56,.57),(.12,.14,.10)),.05); d=smax(d,-ell(a,y,z,(.352,1.62,.572),(.062,.060,.046)),.015); d=smax(d,-ell(x,y,z,(0,1.76,.53),(.13,.10,.035)),.02); return d+.012*noise(x,y,z,6.,2)
b.bone('root',(0,-.1,.8),(0,.6,.82)); b.bone('head',(0,1.05,.76),(0,1.7,.64),'root'); b.chain('spine',[(0,-.1,.82),(0,-.7,.82),(0,-1.3,.72),(0,-2.0,.52)],'root')
E={'root':.45,'spine':.40,'head':.30}
for i,(y0,o) in enumerate(LEG): b.chain(f'leg{i}_#',legpts(y0,o),'root' if i<2 else 'spine_00',True); E[f'leg{i}_R']=E[f'leg{i}_L']=.20
W=env(b,E); b.sculpt('skin',f,(-1.5,-2.05,-.05),(1.5,1.95,1.3),.024,26000,True,w=W)
S=dome([(1.45,.34,.20,.72),(1.15,.60,.36,.74),(.6,.90,.50,.77),(-.1,1.0,.54,.79),(-.8,.90,.48,.76),(-1.4,.60,.34,.68),(-1.95,.26,.17,.56),(-2.4,.06,.05,.48)]); bw=env(b,{'root':.5,'spine':.42}); rg=np.random.default_rng(3)
for j,y in enumerate([-1.55,-1.12,-.68,-.22,.24,.68,1.05]):
    g=min(1,.55+.5*math.sin((y+2)/3.2*pi)); L=.92*g+.14
    for a0,da,k in((.86,.20,.05),(-.86,.20,.05),(.50,.25,.085),(-.50,.25,.085),(0,.27,.10)):
        q=rg.uniform(-1,1,3); plate(b,'plate',S,a0+.03*q[0]+(.035 if j%2 else -.035)*np.sign(a0),y+.10*abs(a0)+.05*q[1],da*1.18,L*(1+.12*q[2]),k*g*1.25,.012+.016*(1-abs(a0)),.085*g,.13*g,.028,bw,1.35,.72,.10,j*7+int(a0*10),18,15)
# head shield: two winged halves that meet in a keel, brow points over the eyes
S2=dome([(1.95,.05,.04,.60),(1.72,.24,.11,.63),(1.45,.40,.18,.67),(1.12,.50,.24,.72),(.8,.55,.27,.76)]); u,v=np.meshgrid(np.linspace(-1,1,33),np.linspace(0,1,22)); aa=np.abs(u); y=1.93-.95*v-.34*aa**1.25*(1-v)**2.2-.13*(.5-.5*np.cos(aa*2*pi*1.5))*v**6; Pn=S2(u*.96,y); Pn[...,2]+=.05*np.exp(-((v-.42)/.16)**2)*aa**2-.05*(1-v)**1.6; lift=.035+.075*np.exp(-(u/.15)**2)+.115*np.exp(-((aa-.62)/.13)**2)*np.exp(-((v-.42)/.18)**2)+.10*v**2.5*(.5+.5*np.cos(aa*pi*2.2))+.05*np.exp(-((aa-.5)/.10)**2)*v; Pn=Pn+S2.N(u*.96,np.clip(y,.85,1.93))*lift[...,None]; Pn[...,0]*=1+.16*np.exp(-((v-.52)/.12)**2)*aa**3; b.sheet('plate',Pn,.035*(1-.7*aa**5)*(1-.6*v**6),'head',1.35,np.stack([aa,v],-1))
n0=len(b.parts)
for i,(y0,o) in enumerate(LEG):
    q=[np.array(p) for p in legpts(y0,o)]; nm=f'leg{i}_R'
    for A,B_,ra,rb,w,(t0,t1),fl in((q[0],q[1],.27,.245,nm+'_00',(.18,.62),.16),(q[0],q[1],.25,.235,nm+'_00',(.55,1.02),.20),(q[1],q[2],.235,.205,nm+'_01',(-.06,.42),.16),(q[1],q[2],.215,.205,nm+'_01',(.30,.93),.24)):
        t=np.linspace(t0,t1,9); s_=(t-t0)/(t1-t0); R=(ra+(rb-ra)*s_)*(.90+.12*np.sin(s_*pi)+fl*s_**3); th=np.linspace(-2.55,2.55,25); d=unit(B_-A); out=unit(np.array([1.,.12,.55])-d*d.dot([1.,.12,.55])); sd=np.cross(d,out); th_,_=np.meshgrid(th,t); lip=.05*np.abs(np.sin(th_*2.5))*s_[:,None]**4; Q=A+(B_-A)*(t[:,None,None]+lip[...,None])+(out*np.cos(th_)[...,None]+sd*np.sin(th_)[...,None])*(R[:,None]*(1+.10*np.exp(-(th_/.35)**2)))[...,None]; b.sheet('cuff',Q,.024*(1-.6*s_[:,None]**5),w,1.,np.stack([np.abs(th_)/2.55,np.broadcast_to(s_[:,None],th_.shape)],-1))
    c=q[3]+[0,.02,-.0]; toes(b,'toe','claw',c+[0,.02,.03],(.10,1,0),5,.27,.052,nm+'_02',1.05,rings=5,cl=.34,arch=.28,drop=.18)
b.mirror(n0); n0=len(b.parts); b.ball('eye',(.345,1.625,.572),.046,18,12,'head',ax=(.72,.66,-.02))
for i,(x,y,l) in enumerate([(.045,1.80,.20),(.115,1.765,.29),(.19,1.70,.24),(.245,1.62,.17)]): feeler(b,'feel',f'feel{i}_R',[(x,y,.52),(x*1.1,y+.05,.47),(x*1.2,y+.04,.42-l*.6),(x*1.1,y+.01,.42-l)],.024,.005,'head',2,7,16,1.,8)
for p in b.bones[:]:
    if p[0].startswith('feel'): b.bone(p[0].replace('_R','_L'),p[1]*[-1,1,1],p[2]*[-1,1,1],p[3].replace('_R','_L'))
b.mirror(n0)
def paint(T):
    c,h,ro=skinpaint(T,'4a3f2f','1d1812','7c6a4e',1.,0,1.6,1.4); c=lay(c,'6b3b2a',ss(.3,-.4,T.n[:,2])*.35*ss(-.2,.4,fbm(T.p,3,8)))
    c,h,ro=put(T,'plate',c,h,ro,*shellpaint(T,'5e4e38','1c1711','b09c78','4c5236','6b3f2a',1.,7,3,.8,.5)); c,h,ro=put(T,'cuff',c,h,ro,*shellpaint(T,'524c36','1e1c14','948c68','414a34','573c2a',1.3,6,9,.7,.45)); c,h,ro=put(T,'toe',c,h,ro,*skinpaint(T,'6a5238','2b2017','a08258',1.6,4,1.2,1.)); c,h,ro=clawpaint(T,'claw',c,h,ro,'5a4630','14100c',.1,.6)
    q=skinpaint(T,'8a6a4c','4a3324','b59a78',2.,6,.6,.6); fc=lay(q[0],'1c1512',ss(.45,.95,T.s)); c,h,ro=put(T,'feel',c,h,ro,fc,q[1],q[2]); c,h,ro=eyepaint(T,c,h,ro,'eye','8a7a3a',.10,True,'3a3020'); ro=np.clip(ro-.05,.05,1); return c,h,ro,None,np.where(T.is_('feel'),.4,0.)
run(b,paint,[((2.9,3.9,.75),(0,.35,.62),42),((4.6,.6,1.6),(0,-.2,.65),40),((1.1,3.2,.95),(.05,1.45,.6),58),((-.6,-.4,6.2),(0,-.2,.6),42)],ao=.7,light=dict(sky=(.35,.4,.45),sky_e=.9))
