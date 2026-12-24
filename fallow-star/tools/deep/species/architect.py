"""Rift Architect, 1.5 m: builder of stone shelters. Purple-grey carapace in keeled, toothed tiers with yellow crust, two clusters of three black eyes, violet feelers, six plated legs that widen towards the foot, two slender arms with long fingers."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('architect'); T=[(.66,.10,.05,.07,.50),(.55,.21,.09,.12,.52),(.3,.27,.12,.16,.55),(0,.28,.13,.17,.56),(-.35,.22,.11,.14,.54),(-.65,.12,.06,.08,.50),(-.8,.03,.02,.02,.47)]; base=body(T,2.2)
b.bone('root',(0,0,.55),(0,.3,.56)); b.bone('head',(0,.38,.55),(0,.72,.50),'root'); b.chain('spine',[(0,0,.56),(0,-.3,.55),(0,-.6,.51),(0,-.95,.44)],'root')
LP=[[(.22,.26,.50),(.47,.40,.60),(.56,.50,.27),(.60,.56,.02)],[(.23,.00,.50),(.56,-.02,.62),(.70,.00,.30),(.74,.03,.02)],[(.20,-.26,.50),(.52,-.44,.60),(.66,-.56,.28),(.70,-.60,.02)]]; AP=[(.16,.46,.46),(.33,.66,.44),(.30,.93,.36),(.23,1.07,.24)]
def f(x,y,z):
    a=np.abs(x); d=base(x,y,z)
    for q in LP: d=smin(d,rc(a,y,z,q[0],np.array(q[0])*.55+np.array(q[1])*.45,.085,.06),.05)
    d=smin(d,rc(a,y,z,AP[0],np.array(AP[0])*.6+np.array(AP[1])*.4,.05,.035),.04); d=smin(d,ell(a,y,z,(.17,.60,.52),(.08,.06,.045)),.03); d=smax(d,-ell(x,y,z,(0,.665,.455),(.06,.05,.03)),.02); return d+.004*noise(x,y,z,16.,2)
hw=env(b,{'root':.3,'spine':.26,'head':.22}); b.sculpt('skin',f,(-.6,-.85,.3),(.6,.8,.8),.011,16000,True,w=hw)
S=dome([(.74,.16,.07,.55),(.62,.27,.13,.575),(.35,.385,.20,.60),(.0,.42,.235,.61),(-.35,.38,.205,.59),(-.65,.30,.15,.55),(-.95,.18,.09,.49),(-1.2,.07,.03,.43)])
K=(-.62,-.24,.24,.62)
for j,(y,L,am) in enumerate([(-.72,.40,.86),(-.50,.38,.93),(-.26,.38,.98),(-.02,.38,1.),(.24,.40,1.)]): band(b,'shell',S,y,L*.86,am,(0,)+K if j>1 else (0,-.5,.5),.022,.085,.004,.030,.016,hw,.22,15-j,j+2,14,75,1.2,.38)
u,v=np.meshgrid(np.linspace(-1,1,81),np.linspace(0,1,24)); aa=np.abs(u); y=.80-.62*v-.17*aa**2*(1-v)-.045*(np.abs(((u*8+.5)%1)*2-1)**1.4)*(v>.97)*1.5-.015*np.abs(((u*13)%1)*2-1)*(v<.03); P=S(u*1.0,np.minimum(y,.74)); P[...,1]=y; kk=sum(np.exp(-((u-k)/.075)**2) for k in(0,)+K); P[...,2]+=.004*(1-v)**2; P=P+S.N(u,np.clip(y,-1,.70))*(.012+.028*v**1.4+.022*np.minimum(kk,1)*(.3+.7*v)+.010*np.sin(v*22+aa*4)*np.minimum(kk,1))[...,None]; b.sheet('shell',P,.016*(1-.6*aa**6)*(1-.6*v**6),hw,1.3,np.stack([aa,v],-1))
rg=np.random.default_rng(8) # thorns on keels, along rims, and the crust of knobs
for i in range(150):
    k=rg.choice([0,-.24,.24,-.62,.62]) if i<80 else rg.uniform(-1,1); y=rg.uniform(-.95,.66); a=np.array(k+rg.normal(0,.02)); p=S(a,np.array(y)); n=S.N(a,np.array(y)); l=rg.uniform(.020,.055)*(1.3 if i<80 else .8); b.spike('thorn',p+n*.024,p+n*(.03+l)+np.array([0,-.45*l,0]),l*.34,k=5,n=3,w=hw,dens=.7)
for i in range(26):
    t=i/25; a=(-1+2*t); y=.80-.17*a*a; p=S(np.array(a),np.array(min(y,.74))); p[1]=y; p[2]-=.012; l=.028+.022*rg.uniform(); b.spike('fringe',p+[0,-.03,.0],p+[a*.2*l,.35*l,-l],.0065,(0,.1*l,0),5,3,'head',dens=.6) # fringe under the brim
n0=len(b.parts)
for i,q in enumerate(LP): # the lower pieces widen into paddles
    seglimb(b,'leg',f'leg{i}_R',q,[.062,.055,.050,.042],'root' if i<2 else 'spine_00',16,.30,.62,[1.,1.12,1.25],None,1.1,7,.13,i*5+1,.05,'thorn',last=[(-.1,.5),(-.02,.7),(.06,.8),(.3,1.45),(.55,1.6),(.75,1.35),(.9,1.15),(.985,1.25),(1.,1.15),(1.02,.5)])
    q=[np.array(p) for p in q]
    for A,B_,ra,nm,k,sc in((q[0],q[1],.062,f'leg{i}_R_00',2,1.),(q[1],q[2],.072,f'leg{i}_R_01',3,1.),(q[2],q[3],.066,f'leg{i}_R_02',2,1.)):
        d=unit(B_-A); out=unit(np.array([1,.1,.3])-d*d.dot([1,.1,.3])); sd=np.cross(d,out)
        for m in range(k): # overlapping scutes with a toothed lip
            t=np.linspace(m/k*.84,m/k*.84+1.30/k,9); s_=np.linspace(0,1,9); th=np.linspace(-2.2,2.2,25); th_,t_=np.meshgrid(th,t); lip=(.16*np.exp(-(th_/.5)**2)+.035*np.abs(np.sin(th_*4.2)))*s_[:,None]**3; R=ra*sc*(.90+.30*np.sin(np.clip(t_,0,1)**.8*pi)*(1 if nm[-1]!='2' else .7)+.10*s_[:,None]**2)*(1+.20*np.exp(-(th_/.28)**2)); Q=A+(B_-A)*(t_+lip)[...,None]+(out*np.cos(th_)[...,None]+sd*np.sin(th_)[...,None]*1.12)*R[...,None]; b.sheet('scute',Q,.009*(1-.6*s_[:,None]**4),nm,1.,np.stack([np.abs(th_)/2.2,np.broadcast_to(s_[:,None],th_.shape)],-1))
    toes(b,'toe','claw',q[3]+[-.01,.0,.035],(.25,1,0),4,.085,.017,f'leg{i}_R_02',1.0,rings=3,cl=.45,arch=.35,drop=.35,k=7)
b.chain('arm_R',AP,'root'); Q=[np.array(p) for p in AP]
for i in range(3): seglimb(b,'arm',f'tmp{i}',[Q[i],Q[i+1]],[(.034,.027,.024)[i],(.026,.021,.020)[i]],None,14,.34,.6,None,None,1.1,8,.10,i+40,.06,'thorn')
for p in b.parts: 
    if isinstance(p['w'],str) and p['w'].startswith('tmp'): p['w']=f'arm_R_{int(p["w"][3]):02d}'
b.bones=[q for q in b.bones if not q[0].startswith('tmp')]; b.bi={q[0]:i for i,q in enumerate(b.bones)}
for i,(a,l) in enumerate([(-.55,.15),(-.2,.20),(.12,.205),(.42,.18),(.95,.11)]): # long fingers, two bones each
    d=unit(np.array([-.35+a*.75,.75,-.62])); s0=Q[3]+[a*.018,.004,0]; pts=[s0,s0+d*l*.5+[0,0,.030],s0+d*l+[0,.0,-.030]]; b.chain(f'fin{i}_R',pts,'arm_R_02'); q=path(pts,15); t=np.linspace(0,1,15); b.tube('arm',q,(.0105-.0045*t)*(1+.22*np.abs(np.sin(t*3*pi))**3),7,b.along(f'fin{i}_R'),1.); e=q[-1]; dd=unit(q[-1]-q[-2]); b.spike('claw',e-dd*.004,e+dd*.045+[0,0,-.012],.0062,(0,0,-.004),6,4,f'fin{i}_R_01',.8,.8)
for i,(x,y,z,r) in enumerate([(.105,.770,.512,.0250),(.160,.742,.516,.0270),(.212,.690,.522,.0235)]): b.ball('eye',(x,y,z),r,18,12,'head',ax=(.35+i*.2,.9,.1)); b.tube('skin',[(x*.88,y-.075,z),(x*.94,y-.03,z),(x*.985,y-.002,z)],[r*1.35,r*1.22,r*.97],12,'head')
for i,(x,z,l,o) in enumerate([(.035,.47,.20,.0),(.075,.47,.27,.05),(.11,.475,.32,.12),(.15,.48,.24,.20)]): feeler(b,'feel',f'feel{i}_R',[(x,.70,z),(x+o*.3,.78,z-.02),(x+o*.9,.80,z-l*.5),(x+o*.6,.77,z-l)],.0068,.0018,'head',3,5,16,.8)
feeler(b,'feel','ant_R',[(.09,.76,.57),(.16,.90,.70),(.30,1.02,.74),(.44,1.08,.66),(.52,1.09,.56)],.0070,.0014,'head',4,5,22,.8)
for p in b.bones[:]:
    if '_R' in p[0]: b.bone(b.other(p[0]),p[1]*[-1,1,1],p[2]*[-1,1,1],b.other(p[3]) if p[3] else None)
b.mirror(n0)
def paint(T):
    c,h,ro=skinpaint(T,'4d4148','1c161c','85747a',3.,0,1.,1.); c,h,ro=put(T,'shell',c,h,ro,*shellpaint(T,'665f6c','241f2a','b9b2b6','7d6740','594068',2.4,6,3,.9,.7,1.8)); cr=ss(.15,.5,fbm(T.p,14,31)+.35*ss(.2,0,np.abs(T.s-.24)))*ss(0,.6,T.n[:,2])*T.is_('shell'); c=lay(c,'96743e',cr*.42); h=h+.004*cr*(.5+fbm(T.p,90,3,2))
    c,h,ro=put(T,'scute leg',c,h,ro,*shellpaint(T,'6e5c62','2c2228','a89a92','7a5a34','5b2f63',2.8,5,9,.8,.5,1.6)); c,h,ro=put(T,'arm toe',c,h,ro,*shellpaint(T,'7d6150','35242a','b89c84',None,'6a3a68',3.4,7,14,.4,.25,1.2)); k=shellpaint(T,'75655a','3a2c30','c2b08c',None,None,3.,4,17,.2,.1); tc=lay(k[0],'d0be94',ss(.35,1,T.s)*.8); c,h,ro=put(T,'thorn fringe',c,h,ro,tc,k[1],k[2])
    c,h,ro=clawpaint(T,'claw',c,h,ro,'8a7258','1c1512',.2,.85); fc=np.broadcast_to(hx('8a5c86'),c.shape).copy(); fc=lay(fc,'d8b4c4',ss(.5,1.,T.s)); fc=lay(fc,'4c2f50',ss(.25,0,T.s)); c,h,ro=put(T,'feel',c,h,ro,fc,0*h,0*h+.3); c,h,ro=eyepaint(T,c,h,ro); return c,h,ro,None,np.where(T.is_('feel'),.7,np.where(T.is_('fringe'),.4,0.))
run(b,paint,[((1.55,1.9,.75),(.05,.18,.42),42),((2.2,-.6,.95),(0,-.1,.42),40),((.35,1.75,.52),(.05,.75,.46),58),((-.1,.1,3.3),(0,.05,.4),42)],ao=.3,light=dict(sky=(.12,.2,.26),sky_e=1.3))
