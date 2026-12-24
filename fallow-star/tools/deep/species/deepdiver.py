"""Deepdiver, built 5 units (10-30 m): the armoured wedge of the deep cloud. Broad shut snout, overlapping three-cornered plates of charcoal with scratched silver edges, a row of torn sails on the back, layered blade fins, streamers behind, a red-brown throat."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('deepdiver'); T=[(2.42,.05,.03,.05,-.12),(2.34,.16,.085,.09,-.12),(2.10,.33,.19,.18,-.10),(1.75,.48,.34,.27,-.06),(1.30,.62,.50,.38,.0),(.80,.72,.62,.48,.02),(.20,.74,.64,.50,.03),(-.50,.62,.52,.42,.03),(-1.20,.42,.36,.30,.02),(-1.90,.24,.22,.18,.0),(-2.5,.10,.10,.08,.0),(-2.8,.02,.02,.02,.0)]; cu=lambda y,k:float(curve(T,np.array([y]),k)[0]); base=body(T,2.15)
zm=lambda y:-.135+.055*np.sin((y-1.35)*3.0)
def f(x,y,z):
    a=np.abs(x); d=base(x,y,z); d=smin(d,rc(a,y,z,(.10,2.30,-.05),(.40,1.62,.17),.030,.075),.07); d=smin(d,rc(a,y,z,(.02,2.26,-.02),(.08,1.3,.44),.03,.06),.08); d=smin(d,ell(a,y,z,(.44,1.40,-.10),(.16,.34,.15)),.10)
    d=smax(d,-ell(a,y,z,(.405,1.735,.085),(.045,.095,.042)),.02); g=np.where((y>1.30)&(y<2.6),np.abs(z-zm(y))-.010,9.); d=smax(d,-np.maximum(g,-(d+.075)),.012); d=smin(d,rc(a,y,z,(.05,2.38,-.155),(.36,1.70,-.15),.018,.022),.02)
    for k in range(7): Y=1.30-.12*k; d=smax(d,-ell(a,y+.25*(z+.3),z,(.30,Y,-.42),(.36,.020,.16)),.03)
    return d
b.bone('root',(0,.2,0),(0,.9,0)); b.bone('head',(0,1.15,.0),(0,2.3,-.1),'root'); b.chain('spine',[(0,.2,.02),(0,-.35,.02),(0,-.9,.02),(0,-1.4,.01),(0,-1.9,0),(0,-2.35,0),(0,-2.8,0)],'root')
def bw(v): k=ss(.95,1.35,v[:,1]); m=ss(-.1,.5,v[:,1]); o={a:c*(1-m) for a,c in b.along('spine')(v).items()}; o['root']=m*(1-k); o['head']=k; return o
b.sculpt('skin',f,(-1.0,-2.85,-.75),(1.0,2.5,.85),.026,30000,True,w=bw); n0=len(b.parts); rg=np.random.default_rng(14)
def S(a,y): # the hull's surface: angle from the top
    y=np.asarray(y,float); a=np.asarray(a,float); W=curve(T,y,1); U=curve(T,y,2); D=curve(T,y,3); C=curve(T,y,4); s_,c_=np.sin(a),np.cos(a); H=np.where(c_>0,U,D); r=1/np.maximum((np.abs(s_/W)**2.15+np.abs(c_/H)**2.15)**(1/2.15),1e-6); return np.stack([s_*r,y,C+c_*r],-1)
def N(a,y): e=.01; return unit(np.cross(S(a+e,y)-S(a-e,y),S(a,y+e)-S(a,y-e)))
sg=np.sign(np.dot(N(.5,.2),[.5,0,.8]))
def scale(a0,y0,W,L,lift,keel,part='plate',seed=0): # one three-cornered plate, root forward, point back, laid over the next
    R,C=11,9; v=np.linspace(0,1,R)[:,None]; q=np.linspace(-1,1,C)[None]; r=np.random.default_rng(seed); jw=1+.10*np.sin(v*19+seed)*(np.abs(q)>.9); hw=W*np.clip(1-v**1.6,0,1)**.8*jw+.006; rad=np.maximum(np.linalg.norm(S(a0,y0)*[1,0,1]),.08); A=a0+q*hw/rad; Y=y0-L*v*(1-.12*q*q); P=S(A,np.maximum(Y,-2.75)); n=N(A,np.maximum(Y,-2.75))*sg; h=.012+lift*v**1.3+keel*np.exp(-(q/.22)**2)*np.sin(np.clip(v*.9+.08,0,1)*pi)**.7-.5*lift*q*q*v; th=.020*(1-.6*v)*(1-.5*np.abs(q))+.004; b.sheet(part,P+n*h[...,None]-n*(th*.3)[...,None],th,bw,1.,np.stack(np.broadcast_arrays(q*.5+.5,v),-1))
i=0
for row in range(17):
    y0=1.36-.225*row; w0=cu(y0,1); n=6 if row<11 else 4
    for k in range(n):
        a=(k+.5*(row%2)+.04)*(2.05/n)+.10
        if a>2.15 or (abs(a-1.42)<.42 and 1.42<y0<2.0) or (a>1.15 and y0>1.30): continue
        W=.21*(w0/.74)**.7*(1.12-.10*k); L=.46*(w0/.74)**.4; scale(a+rg.uniform(-.03,.03),y0+rg.uniform(-.03,.03),W,L*rg.uniform(.9,1.15),.050+.035*rg.uniform(),.030,seed=i); i+=1
for (a,y,W,L) in [(.32,1.98,.15,.42),(.72,2.02,.12,.34),(.28,1.68,.19,.48),(.86,1.50,.17,.44),(1.52,1.42,.15,.40)]: scale(a,y,W,L,.035,.030,seed=i); i+=1 # forehead shields
b.ball('eye',(.415,1.735,.082),.036,14,10,'head',ax=(.8,.55,.15),dens=1.2)
for i_,(x,y,z,A,L,ch) in enumerate([(.66,.78,-.12,(.86,-.50,-.10),2.35,.74),(.70,.30,-.20,(.72,-.60,-.42),1.95,.60),(.60,-.12,-.30,(.50,-.72,-.62),1.45,.44)]): flipper(b,'blade',(x-.10,y,z),A,(-.30,-.95,-.05),L,lambda v:(ch*(1-v)**.8+.10*math.sin(pi*v)*ch*2)*math.sqrt(max(0,1-v**6))+.004,.095,f'fin{i_}_R',30,16,.40,-.12,lead=.22,nb=3,parent='root',dens=1.1)
flipper(b,'blade',(.36,-1.25,-.06),(.50,-.86,-.10),(-.3,-.95,0),1.5,lambda v:(.42*(1-v)**.8)*math.sqrt(max(0,1-v**6))+.004,.05,'pel_R',20,12,.4,0,lead=.2,nb=2,parent='spine_02')
for i_ in range(7): a=1.0+.32*i_; y=-.55-.28*i_; p=S(np.array(a),np.array(y)); e=unit(p*[1,0,1]); feeler(b,'stream',f'str{i_}_R',[p*.95,p+e*.16+[0,-.35,0],p+e*.24+[0,-1.0,-.05],p+e*.28+[0,-1.9-.4*rg.uniform(),-.12]],.017,.0020,f'spine_{min(5,1+int(i_*.75)):02d}',4,6,22,.6)
mirror_bones(b); b.mirror(n0)
for i_ in range(8): # torn sails along the back
    y=1.05-.40*i_; H=.52*math.sin(math.pi*min(1,(i_+1.6)/9.4))+.10; z=cu(max(y,-2.6),4)+cu(max(y,-2.6),2); V=14; v=np.linspace(0,1,V)[:,None]; q=np.linspace(0,1,13)[None]; l=.40*(1-.45*v)*(1-.03*i_); Z=z-.05+H*v*(1-.62*q**1.4)*(1+.10*np.sin(q*17+i_*2)*v); Y=y-l*q-.30*v*(1-.3*q)*H/.5; b.sheet('sail',np.stack([0*Z+.012*np.sin(q*9+i_)*v,np.broadcast_to(Y,Z.shape),Z],-1),(.034*(1-v)*(1-.75*q)+.0035)*np.ones_like(Z),bw,.9,np.stack(np.broadcast_arrays(q,v),-1))
veil(b,'sail',[(0,-2.45,.07),(0,-2.7,0),(0,-2.45,-.06)],[(0,-.7,.75),(0,-1,0),(0,-.75,-.65)],lambda u:1.15*(.55+.45*abs(math.cos(pi*u))),.018,'tail','spine_05',18,30,.03,1.5,3,0,dens=.8,edge=.10,st=None)
def paint(T_):
    P=T_.p; s,t=T_.s,T_.t; big=fbm(P,1.2,3); med=fbm(P,4.5,5); fine=fbm(P,19,7,4); wr=ridged(P,6,11,5); sk=T_.is_('skin'); un=ss(.0,-.7,T_.n[:,2])*ss(1.7,1.0,np.abs(P[:,1]-.6)); c=np.broadcast_to(hx('1a1d22'),(len(P),3)).copy(); c=lay(c,'31363e',ss(.45,.9,wr)*.7); c=lay(c,'0b0c0e',ss(.4,.1,wr)*.7); c=lay(c,'5a2416',un*.75*sk); c=lay(c,'a04a22',un*ss(.0,.5,med+.4*fine)*.6*sk); h=.012*wr+.002*fine; ro=.44-.08*wr+.05*fine; tr=0*h
    zz=np.abs(P[:,2]-zm(P[:,1])); lip=sk&(P[:,1]>1.28)&(zz<.05); c[lip]=lay(c,'0a0909',ss(.05,.01,zz)*.9)[lip]; c=lay(c,'8a96a4',ss(.70,.95,ridged(P*np.array([3,1,3],F),7,31,4))*sk*(1-un)*.35)
    p=T_.is_('plate'); ed=np.maximum(ss(.55,1.,t),ss(.72,.98,np.abs(s*2-1)))*ss(.05,.25,t); gr=ridged(np.stack([s*7+med*.4,t*1.6,big*2+T_.id*0],1),1.2,21,4); pc=np.broadcast_to(hx('1d2127'),c.shape).copy(); pc=lay(pc,'3a414b',gr*.65); pc=lay(pc,'6a3a22',ss(.25,.7,big+.5*med)*.40); scr=ss(.72,.92,ridged(np.stack([P[:,0]*9,P[:,1]*2.2,P[:,2]*9],1),1.8,41,4)); pc=lay(pc,'aab2bc',scr*.5*ss(-.2,.4,med)); pc=lay(pc,'b4bcc6',ed*ss(-.25,.45,fine+.5*med)*.75); pc=lay(pc,'08090b',ss(.16,.0,t)*.7); c[p]=pc[p]; h=np.where(p,.0065*gr+.004*wr*.6-.0025*scr+.0016*fine,h); ro=np.where(p,.36-.10*ed+.08*fine,ro)
    f=T_.is_('blade'); g2=ridged(np.stack([s*1.4,t*8+med*.4,big],1),1.3,51,4); fc=np.broadcast_to(hx('20242b'),c.shape).copy(); fc=lay(fc,'424a55',g2*.6); fc=lay(fc,'a8b2be',ss(.8,1.,t)*ss(-.3,.4,fine+med)*.6); fc=lay(fc,'c8a07a',ss(.6,1.,s)*ss(.0,.5,med)*.35); fc=lay(fc,'0a0b0d',ss(.35,.1,g2)*.6); c[f]=fc[f]; h=np.where(f,.008*g2+.0015*fine,h); ro=np.where(f,.34,ro)
    a=T_.is_('sail'); q=veilpaint(T_,'3a3436','7a7672','c0a890',7,.6,3,True,0); sc=lay(q[0],'8a4424',ss(.0,.6,big+med*.5)*.55); sc=lay(sc,'15171b',ss(.45,.05,t)*.85); c[a]=sc[a]; h=np.where(a,q[1]*1.4,h); tr=np.where(a,ss(.25,.9,t)*ss(.0,.3,s)*.8*(1-.5*wr),tr); k=T_.is_('stream'); c[k]=mix(np.broadcast_to(hx('2a2624'),c.shape),hx('a87850'),ss(.2,1.,s))[k]; tr=np.where(k,.4*s,tr); c,h,ro=eyepaint(T_,c,h,ro,'eye','a82818',.12,True,'120808'); return c,h,ro,None,tr
run(b,paint,[((3.4,4.6,.75),(.05,.9,-.02),40),((4.6,-3.8,2.4),(0,-.6,.1),38),((1.7,3.5,.25),(.12,1.55,-.02),44),((0,-.3,8.5),(0,-.45,0),40)],ao=.6,light=dict(sky=(.24,.22,.22),sky_e=1.6))
