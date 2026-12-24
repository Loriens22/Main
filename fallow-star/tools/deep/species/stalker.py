"""Abyssal Stalker, 7 m: black-blue ambush hunter. Wedge head with a ridge from the brow to the shoulder, few long hooked teeth, two pairs of paddles, whip tail with a tall fin."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from beast import *
b=Beast('stalker')
T=[(3.24,.05,.035,.03,.035),(3.19,.155,.095,.08,.03),(3.05,.225,.145,.125,.03),(2.78,.275,.175,.16,.035),(2.4,.335,.215,.205,.045),(2.0,.405,.285,.275,.045),(1.6,.435,.35,.33,.03),(1.1,.485,.42,.41,.0),(.4,.61,.53,.52,0.),(-.4,.60,.53,.52,0.),(-1.2,.43,.42,.40,.02),(-2.0,.255,.30,.27,.05),(-2.8,.135,.19,.17,.09),(-3.5,.07,.11,.10,.13),(-3.95,.02,.04,.04,.16)]
base=body(T,2.25); w_=lambda y:float(curve(T,np.array([y]),1)[0])
R1=path([(.115,3.02,.145),(.21,2.62,.200),(.315,2.05,.245),(.385,1.45,.270),(.47,.8,.310),(.50,.1,.300)],16)
def full(x,y,z):
    d=base(x,y,z); a=np.abs(x)
    for i in range(15): t=i/14; r=.030*math.sin(pi*min(1,(t+.10)*.95))**.7+.004; d=smin(d,rc(a,y,z,R1[i],R1[i+1],r,r),.12)
    d=smin(d,ell(a,y,z,(.165,2.66,.165),(.055,.13,.045)),.05); d=smax(d,-ell(a,y,z,(.205,2.66,.142),(.034,.045,.030)),.012) # brow, socket
    d=smax(d,-ell(a,y,z,(.075,3.06,.128),(.020,.032,.024)),.012); d=smin(d,ell(a,y,z,(.075,3.055,.105),(.045,.055,.03)),.03)*1.
    for k in range(4): d=smax(d,-ell(a,y+.10*(z+.1),z,(.47-.0*k,1.42-k*.11,-.06),(.10,.013,.17-.012*k)),.02) # gill slits
    d=smin(d,ell(a,y,z,(.40,1.02,-.16),(.17,.26,.16)),.16); d=smin(d,ell(a,y,z,(.40,-1.02,-.14),(.12,.20,.12)),.13) # shoulders and hips
    return d
zm=lambda y:.000+.022*np.sin((y-2.1)*7.5)*ss(2.1,2.5,y)+.03*(y-2.6)
g,low,jaw=mouth(full,2.02,-.055,.36,zm,wall=.060,deep=.10,tongue=lambda x,y,z:ell(x,y,z,(0,2.45,-.095),(.12,.44,.040)))
bw=lambda v:{**{k:a*(1-ss(1.55,2.0,v[:,1])) for k,a in b.along('spine')(v).items()},'head':ss(1.55,2.0,v[:,1])*(1-jaw(v)),'jaw':ss(1.55,2.0,v[:,1])*jaw(v)}
b.bone('root',(0,.9,0),(0,1.5,.02)); b.bone('head',(0,1.72,.03),(0,3.1,.05),'root'); b.bone('jaw',(0,2.02,-.055),(0,3.1,-.3),'head'); b.chain('spine',[(0,y,float(curve(T,np.array([y]),4)[0])) for y in(1.2,.5,-.2,-.9,-1.55,-2.2,-2.8,-3.35,-3.95)],'root')
b.sculpt('skin',g,(-.8,-4.02,-1.0),(.8,3.3,.75),.021,30000,True,st=lambda v:np.stack([(3.2-v[:,1])/7.2,np.arctan2(v[:,0],v[:,2])/6.2832+.5],1),w=bw,dens=1.12)
rng=np.random.default_rng(4)
for s in(-1,1):
    for y,l in((3.175,.15),(3.09,.21),(2.985,.105),(2.90,.165),(2.79,.085),(2.70,.135),(2.59,.07),(2.49,.10),(2.38,.055),(2.27,.065)):
        x=(w_(y)-.036)*s; q=np.array((x,y,float(zm(np.array(y)))+.026)); b.spike('tooth',q,q+[-s*.012,-.42*l,-l],.0105+l*.040,(s*.03*l,.20*l,0),8,8,'head',.62)
    for y,l in((3.14,.18),(3.045,.12),(2.955,.19),(2.85,.10),(2.75,.145),(2.64,.08),(2.54,.11),(2.43,.06),(2.33,.07)):
        x=(w_(y)-.054)*s; q=np.array((x,y,float(zm(np.array(y)))-.03)); e=q+[-s*.012,-.40*l,l]; b.spike('tooth',low(q),low(e),.0105+l*.040,low(q+[s*.03*l,.19*l,0])-low(q),8,8,'jaw',.62)
    b.ball('eye',(s*.196,2.66,.147),.0285,18,12,'head',ax=(s*.9,.25,.42))
n0=len(b.parts); ch=lambda v:(.74*np.sin(np.pi*np.clip(v*.74+.15,0,1))**.9*(1-.30*v)+.05)*np.sqrt(max(0,1-v**5))+.004
flipper(b,'fin',(.42,1.02,-.22),(.84,-.18,-.52),(-.1,-1,-.12),1.95,ch,.085,'fin_R1',30,20,.34,.05,parent='spine_00',scal=0,dens=.9)
flipper(b,'fin',(.36,-1.02,-.20),(.80,-.25,-.52),(-.1,-1,-.1),1.15,lambda v:ch(v)*.62,.055,'fin_R2',24,16,.42,.05,parent='spine_03',dens=.9)
for p in b.bones[:]:
    if p[0].startswith('fin_R'): b.bone(p[0].replace('_R','_L'),p[1]*[-1,1,1],p[2]*[-1,1,1],p[3].replace('_R','_L'))
b.mirror(n0)
# tail: one tall sickle swept back, a small lobe below, and a low keel along the back
flipper(b,'tail',(0,-3.42,.16),(0,-.42,.90),(0,-1,-.35),1.75,lambda v:(.62*(1-v)**.8+.20*np.sin(np.pi*v)+.02)*np.sqrt(max(0,1-v**6))+.004,.055,'tfin',34,14,.50,0,lead=.12,parent='spine_07',dens=.9)
flipper(b,'tail',(0,-3.46,.10),(0,-.55,-.83),(0,-1,.2),.72,lambda v:(.42*(1-v)**.8+.10*np.sin(np.pi*v)+.02)*np.sqrt(max(0,1-v**6))+.004,.04,'tlow',18,10,.42,0,lead=.12,nb=2,parent='spine_07',dens=.9)
v=np.linspace(0,1,40); u=np.linspace(0,1,6); U,Vv=np.meshgrid(u,v); y0=-.7-2.8*Vv; P=np.stack([0*U,y0-.10*U,curve(T,y0,4)+curve(T,y0,2)*.93+U*.13*np.sin(np.pi*np.clip(Vv*.9+.05,0,1))**.6],-1); b.sheet('keel',P,.030*(1-.8*U)+.002,b.along('spine'),.7,np.stack([U,Vv],-1))
def paint(T):
    P=T.p; sk=T.is_('skin'); q=P*[1.,1.,1.]; wob=fbm(P,2.2,3)*.22; big=fbm(P,1.6,5); med=fbm(P,7,9); fine=fbm(P,34,13,3); Q=np.stack([P[:,0]*3.2,(P[:,1]+wob*.5)*13,P[:,2]*3.2],1); wr=ridged(Q,1.,21,4); W2=ridged(np.stack([P[:,0]*9,(P[:,1]+wob)*30,P[:,2]*9],1),1.,31,3); d1,d2,ci=cell(P,46,3); peb=np.clip(1-(d1/.62)**2,0,1); wrk=ss(1.9,1.2,P[:,1])*.7+.3
    h=.016*wr**2*wrk+.005*W2*wrk+.0022*peb*(1.2-wrk*.5)+.0016*fine; c=np.broadcast_to(hx('10161d'),(len(P),3)).copy(); c=lay(c,'1d2a37',ss(-.1,.6,big)*.8); c=lay(c,'2b3b4b',ss(.55,.9,wr)*.55); c=lay(c,'2e2622',ss(2.2,3.0,P[:,1])*ss(-.3,.4,med)*.8); c=lay(c,'07090c',ss(.5,.15,wr)*.6); under=ss(.15,-.35,T.n[:,2]); c=lay(c,'27323c',under*.45*ss(-.3,.4,med)); c*=(.86+.28*peb*.5+.12*fine)[:,None]
    sc=ss(.965,1.,ridged(P*[1.,.35,1.],3.1,71,1))*ss(.1,.5,fbm(P,1.1,77,2)); c=lay(c,'76787a',sc*.5); h-=sc*.004; sp=ss(.20,.08,cell(P,17,8)[0])*ss(.35,.7,fbm(P,3,41,2)); c=lay(c,'8d7a5c',sp*.55); ro=.30+.22*np.clip(wr,0,1)-.10*peb+.05*med; tr=0*h; em=0*h
    ins=sk&(((T.y>2.06)&(b_in(P)<-.022))); c[ins]=(hx('3a1a1c')+(hx('6b2d2e')-hx('3a1a1c'))*np.clip(.5+med,0,1)[:,None])[ins]; h[ins]=(.004*ridged(P*[1,3,1],9,51,2))[ins]; ro[ins]=.18
    f=T.is_('fin')|T.is_('tail')|T.is_('keel'); s,t=T.s,T.t; fan=(s-.32)*(1+.25*t)*np.where(T.is_('tail'),30,46)+fbm(P,2,61,2)*1.2; ray=.5+.5*np.cos(fan*2*pi*.5); br=.5+.5*np.cos(fan*2*pi); rr=ray*(1-ss(.35,.8,t)*.5)+br*ss(.35,.8,t)*.5; tl=T.is_('keel'); ray2=.5+.5*np.cos((t*60+s*3)*2*pi*.5); rr=np.where(tl,ray2,rr); thin=np.where(tl,ss(.1,.6,s),ss(.05,.45,t)*ss(.02,.25,s)); cf=mix(np.broadcast_to(hx('121a23'),c.shape),hx('3f5d78'),(rr*.85*ss(.05,.5,np.where(tl,s,t)))); cf=lay(cf,'4b3f35',ss(.75,1.,np.where(tl,s,s))*.35*(.5+.5*med)); cf*=(.8+.4*np.clip(fine+.5,0,1))[:,None]; tear=ss(.93,1.,s)*ss(.2,.6,fbm(P,9,81,2)); cf=lay(cf,'0b0f13',tear*.7); c[f]=cf[f]; h=np.where(f,.0045*rr+.0012*fine+.003*wr*(1-thin),h); ro=np.where(f,.34+.1*rr,ro); tr=np.where(f,thin*(.75-.45*rr),tr)
    k=T.is_('tooth'); tc=mix(np.broadcast_to(hx('6a5236'),c.shape),hx('d8c7a2'),ss(.05,.65,T.s)); tc=lay(tc,'3a2a22',ss(.12,.0,T.s)*.8); c[k]=tc[k]; h=np.where(k,.0006*np.sin(T.t*60),h); ro=np.where(k,.22,ro); tr=np.where(k,.3,tr)
    e=T.is_('eye'); r=T.s; ec=np.broadcast_to(hx('0a0a0b'),c.shape).copy(); an=T.t*2*pi; ir=ss(.33,.30,r)*ss(.10,.13,r); ec=lay(ec,'9a7a3c',ir*(.55+.45*np.sin(an*29+np.sin(an*7)))); ec=lay(ec,'3b2c20',ss(.33,.40,r)); c[e]=ec[e]; h=np.where(e,0,h); ro=np.where(e,.05,ro); return c,h,ro,em,tr
def b_in(P): # inside the closed outline of either half: gums, palate, tongue
    d=full(*P.T.astype(F)); y=P[:,1]-2.02; z=P[:,2]+.055; c,s=math.cos(.36),math.sin(.36); d2=full(P[:,0].astype(F),(2.02+y*c-z*s).astype(F),(-.055+y*s+z*c).astype(F)); lowr=np.arctan2(z,np.maximum(y,1e-3))<-.18; return np.where(lowr,d2,d)
run(b,paint,[((3.4,6.0,-.2),(.1,1.9,-.1),50),((6.5,1.0,2.2),(0,-.7,.1),30),((1.7,5.0,.25),(0,2.55,-.05),55),((-3.2,-6.4,2.2),(0,-1.2,.2),36)])
