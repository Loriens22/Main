"""Doorman, 8 m tall here and shown at 15 and more: stands in doorways. A tall flat animal the colour of an old door, with a panelled front of horn, one round brass-bright knob of an eye low on the left, a letter slot of a mouth, two thin legs held together and two arms folded behind until they are needed. Holds out a hand."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('doorman'); A=lambda *p:np.array(p,float); Z0,Z1=2.75,7.75; W=1.02
def full(x,y,z):
    a=np.abs(x); v=(z-Z0)/(Z1-Z0); w=W*(.86+.20*np.sin(np.clip(v,0,1)*pi*.85+.35))-.10*ss(.86,1.05,v); top=np.sqrt(np.maximum(a/1.02,0)**2+0)*.30
    d=smax(smax(a-w,np.abs(y+.02+.10*(v-.5)**2)-(.185+.05*np.sin(np.clip(v,0,1)*pi)),.16),smax(z-(Z1-top*a),Z0+.10*np.cos(a*3)-z,.20),.18)
    f=ss(.0,.10,y) # six panels sunk in the front, with a moulding round each
    for (px,pz,hw,hh) in((.46,6.72,.29,.52),(.46,5.30,.29,.62),(.46,3.72,.29,.66)): q=np.maximum(np.abs(a-px)-hw,np.abs(z-pz)-hh); d=d+f*(.050*ss(.02,-.05,q)-.050*np.exp(-((q-.015)/.030)**2)-.022*np.exp(-((q+.10)/.030)**2)-.030*ss(-.10,-.16,q))
    d=smax(d,-smax(np.abs(z-4.52-.02*np.cos(x*6))-.045,smax(a-.36,.02-y,.02),.03),.03); lip=np.abs(np.maximum(np.abs(z-4.52-.02*np.cos(x*6))-.075,a-.40))-.022; d=smin(d,np.maximum(lip,np.abs(y-.20)-.06),.05)
    d=smin(d,rc(a,y,z,(.80,-.10,7.02),(.88,-.16,6.72),.17,.13),.14); d=smin(d,rc(a,y,z,(.30,-.02,2.95),(.30,-.02,2.60),.19,.15),.14)
    for k in range(3): d=smin(d,np.maximum(np.abs(np.sqrt((x+1.04)**2+(y+.02)**2)-.07)-.03,np.abs(z-(3.4+k*1.55))-.17),.06) # hinges, down one side
    return d
b.bone('root',(0,0,2.8),(0,0,3.4)); b.chain('up',[(0,0,3.2),(0,0,4.5),(0,0,5.9),(0,0,7.7)],'root'); b.bone('slot',(0,.16,4.58),(0,.30,4.45),'up_00'); al=b.along('up')
def w(v): k=ss(3.0,3.7,v[:,2]); o={a:c*k for a,c in al(v).items()}; o['root']=1-k; return o
b.sculpt('skin',lambda x,y,z:full(x,y,z)+.007*noise(x,y,z*.35,5.,3)+.004*np.abs(noise(x,y,z*.3,17.,4)),(-1.35,-.62,2.2),(1.35,.62,7.95),.026,34000,False,w=w,dens=1.2)
KN=A(.80,.24,4.72); b.bone('knob',KN,KN+A(0,.3,0),'up_00') # the eye it opens with
b.tube('brass',[KN+A(0,-.10,0),KN+A(0,.02,0),KN+A(0,.05,0),KN+A(0,.09,0),KN+A(0,.12,0)],np.array([.165,.165,.150,.075,.07]),26,'up_00',1.1); b.ball('eye',KN+A(0,.22,0),.150,30,20,'knob',ax=(0,1,0),dens=2.); b.tube('brass',[KN+A(0,.10+.012*k,0) for k in range(4)],np.array([.10,.125,.125,.10]),24,'knob',.8)
for i in range(26): x=-.33+.0264*i; b.spike('tooth',A(x,.10,4.575),A(x+.01*math.sin(i*2),.13,4.505-.02*(i%2)),.014,k=5,n=4,w='up_00',dens=.7); b.spike('tooth',A(x+.013,.10,4.46),A(x+.013,.13,4.52),.013,k=5,n=4,w='slot',dens=.7)
n0=len(b.parts)
LG=[A(.30,-.02,2.78),A(.335,.05,1.45),A(.30,-.05,.22),A(.30,.10,.05)]; seglimb(b,'limb','leg0_R',LG,[.155,.120,.090,.070],'root',k=16,cuff=.24,neck=.62,seed=3,bow=.03); toes(b,'limb','tooth',LG[-1]+A(0,-.03,.02),(0.05,1,0),3,.36,.055,'leg0_R_02',.42,drop=.06,cl=.3,arch=.2)
AR=[A(.86,-.16,6.80),A(1.16,-.42,5.15),A(1.02,-.30,3.50),A(1.00,-.18,3.18)]; seglimb(b,'limb','arm_R',AR,[.115,.092,.072,.060],'up_02',k=14,cuff=.24,neck=.62,seed=9,bow=-.03)
for i in range(4):
    a=-.45+.30*i; o=A(math.sin(a)*.9,.18,-1.); o=unit(o); c=AR[-1]+A(.05*math.sin(a),0,-.02); L=.78*(1-.10*abs(i-1.4)); K=[c,c+o*L*.36+A(0,.05,0),c+o*L*.70+A(0,.05,0),c+o*L]; nm=f'fg{i}_R'; b.chain(nm,K,'arm_R_02'); Q=path(K,28); t=np.linspace(0,1,28); b.tube('hand',Q,.044*(1-.5*t)+.013*np.exp(-((t-.36)/.05)**2)+.011*np.exp(-((t-.70)/.05)**2),9,b.along(nm),1.2)
c=AR[-1]; o=unit(A(-.75,.35,-.5)); K=[c+A(-.03,0,.02),c+o*.24,c+o*.44]; b.chain('fg4_R',K,'arm_R_02'); t=np.linspace(0,1,20); b.tube('hand',path(K,20),.048*(1-.5*t),9,b.along('fg4_R'),1.2)
mirror_bones(b); b.mirror(n0)
# round the edges a draught-strip of hair, and a brass plate where hands have been
rg=np.random.default_rng(5)
for i in range(230):
    q=i/230; 
    if q<.42: z=2.85+4.6*q/.42; x=-1.0; o=A(-1,.2,-.3)
    elif q<.58: x=-1.0+2.0*(q-.42)/.16; z=7.66-.24*x*x; o=A(.15*x,.1,1)
    else: z=7.45-4.6*(q-.58)/.42; x=1.0; o=A(1,.2,-.3)
    v=(z-Z0)/(Z1-Z0); ww=W*(.86+.20*math.sin(min(max(v,0),1)*pi*.85+.35)); p=A(np.sign(x)*(ww-.03) if abs(x)>=.999 else x,-.02,z); l=.13*rg.uniform(.6,1.4); b.spike('hair',p,p+unit(o+A(*rg.uniform(-.35,.35,3)))*l,.011,A(0,0,-.02),4,4,w,.6,.5)
def paint(T):
    P=T.p; s,t=T.s,T.t; Q=P*A(1,1,.13).astype(F); big=fbm(P,1.,3); med=fbm(P,4,5); fine=fbm(P,17,7,4); gr=ridged(Q+med[:,None]*.02,9,11,5); g2=ridged(Q+med[:,None]*.03,30,13,4); fr=ss(.0,.10,P[:,1]); q=np.full(len(P),9.,F); a=np.abs(P[:,0])
    for (px,pz,hw,hh) in((.46,6.72,.29,.52),(.46,5.30,.29,.62),(.46,3.72,.29,.66)): q=np.minimum(q,np.maximum(np.abs(a-px)-hw,np.abs(P[:,2]-pz)-hh))
    c=mix(np.broadcast_to(hx('26362f'),(len(P),3)),hx('3f5a4c'),np.clip(.5+.9*med+.3*fine,0,1)); chip=ss(.12,.34,fbm(P*A(1,1,.5).astype(F),3.2,21)+.45*fine+.35*np.exp(-(q/.05)**2)-.1); wood=mix(np.broadcast_to(hx('4a3020'),c.shape),hx('8a6844'),gr); c=c+(wood-c)*chip[:,None]; c=lay(c,'0f1512',np.exp(-((q+.05)/.022)**2)*.75*fr); c=lay(c,'8fa392',np.exp(-((q-.02)/.020)**2)*.35*fr); c=lay(c,'14100c',ss(4.9,2.6,P[:,2])*.45); rub=np.exp(-((P[:,0]-.80)**2/.05+(P[:,2]-4.75)**2/.5))*fr; c=lay(c,'a98a5c',rub*.6); c=lay(c,'8f7a62',ss(.1,.8,T.n[:,2])*.6)
    h=.0040*gr*(.4+.6*chip)+.0016*g2+.0010*fine-.003*chip; ro=.44+.25*chip-.12*rub; ins=T.is_('skin')&(np.abs(P[:,2]-4.52)<.075)&(a<.36)&(P[:,1]>.0)&(P[:,1]<.17); c[ins]=hx('4a1412'); ro=np.where(ins,.15,ro)
    hg=T.is_('skin')&(P[:,0]<-.985); bc=mix(np.broadcast_to(hx('6a4f26'),c.shape),hx('d2a858'),ss(-.1,.5,med+.5*fine)); bc=lay(bc,'2a2014',ss(.35,.1,cell(P,16,13)[0])*.6); m=T.is_('brass'); c[m|hg]=bc[m|hg]; ro=np.where(m|hg,.24,ro)
    l=T.is_('limb'); fold=ridged(P*A(1,1,.3).astype(F),9,51,5); lc=mix(np.broadcast_to(hx('1e1a18'),c.shape),hx('5a4a40'),fold); lc=lay(lc,'8a7462',ss(.2,.7,fbm(P,2,57))*.3); c[l]=lc[l]; h=np.where(l,.011*fold+.0015*fine,h); ro=np.where(l,.45,ro); g=T.is_('hand'); gc=mix(np.broadcast_to(hx('e4ddd0'),c.shape),hx('b9ab98'),ss(.55,.2,ridged(P,14,33,4))); gc=lay(gc,'6a5a50',ss(.85,1.,s)*.3); c[g]=gc[g]; h=np.where(g,.0022*ridged(P,15,33,4),h); ro=np.where(g,.5,ro); tr=np.where(g,.35,.08)
    k=T.is_('tooth'); c[k]=mix(np.broadcast_to(hx('5a4630'),c.shape),hx('e6dcc0'),ss(.05,.6,s))[k]; ro=np.where(k,.25,ro); r=T.is_('hair'); c[r]=mix(np.broadcast_to(hx('2a221c'),c.shape),hx('8a7a66'),s)[r]; ro=np.where(r,.7,ro); e=T.is_('eye'); rr=s; ec=mix(np.broadcast_to(hx('c8963e'),c.shape),hx('f2d68c'),np.clip(.5+med+.2*fine,0,1)); key=np.minimum(np.hypot(P[:,0]-.80,P[:,2]-4.755)-.030,np.maximum(np.abs(P[:,0]-.80)-.014-.012*(4.75-P[:,2])/.09,np.abs(P[:,2]-4.705)-.05)); ec=lay(ec,'050404',ss(.006,-.004,key)); ec=lay(ec,'7a4a1c',ss(.35,.6,rr)*.7); c[e]=ec[e]; h=np.where(e,0,h); ro=np.where(e,.07,ro); em=np.where(e,ss(.018,.004,key)*ss(-.006,.002,key)*.8,0*h); return c,h,ro,em,tr
run(b,paint,[((5.5,14.5,5.2),(0,0,4.0),40),((1.5,4.6,4.9),(.25,0,4.75),46),((-6.5,-11,5.),(0,0,4.0),42),((2.4,3.0,2.7),(.9,-.1,3.0),44)],ao=.7,light=dict(sky=(.13,.10,.08),sky_e=1.4))
