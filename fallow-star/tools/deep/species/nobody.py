"""Nobody, 12 units tall (300 m): a nightgown. White lawn gone the colour of tea at the hem, a yoke of pin-tucks, a collar and cuffs of lace, seven buttons down the front of which one is missing, a blue ribbon. Long sleeves that end in nothing. It hangs in the steam over the Copper with its arms a little out, as if asked to dance."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('nobody'); A=lambda *p:np.array(p,float); Y0,Y1=3.30,-6.6
b.bone('root',(0,0,3.2),(0,0,4.2)); b.bone('neck',(0,0,4.75),(0,0,5.5),'root')
sq=(1.,.74)
# the yoke: from the collar out over the shoulders and down to the gathering seam
n=129; m=34; a=np.linspace(0,2*pi,n)[None]; v=np.linspace(0,1,m)[:,None]; R=np.interp(v[:,0],[0,.10,.28,.50,.72,1.],[.62,.70,1.10,1.44,1.50,1.42])[:,None]; Z=np.interp(v[:,0],[0,.10,.28,.50,.72,1.],[5.02,4.86,4.60,4.20,3.80,Y0])[:,None]; sh=np.abs(np.cos(a))**2.2; RX=R*(1+.26*sh*np.sin(np.clip(v*1.6,0,1)*pi*.9)); Zz=Z+.26*sh*np.sin(np.clip(v*1.5,0,1)*pi)*.6+.02*np.sin(a*23)*v; tk=.012*np.cos(a*62)*ss(.10,.2,v)*ss(1.,.9,v)*(np.abs(np.sin(a))>.35); P=np.stack([(RX+tk)*np.cos(a),(R*.80+tk)*np.sin(a)+.04*np.sin(a*3)*v,Zz],-1)
def yw(q): k=ss(4.55,4.85,q[:,2]); return {'neck':k,'root':1-k}
b.sheet('lawn',P,.022,yw,1.5,np.stack(np.broadcast_arrays(a/(2*pi),v),-1))
# collar: two falls of lace
for j,(z0,r0,r1,dz) in enumerate(((5.02,.62,1.10,.42),(5.05,.60,.88,-.34))):
    m2=16; v2=np.linspace(0,1,m2)[:,None]; an=np.linspace(0,2*pi,241)[None]; ru=.085*np.sin(an*26+j)*v2**1.2; rr=r0+(r1-r0)*v2**.8+ru; zz=z0-dz*v2**1.3+.05*np.sin(an*26+1.2+j)*v2; b.sheet('lace',np.stack([rr*np.cos(an),rr*.84*np.sin(an),zz*np.ones_like(an)],-1),.010,'neck',1.4,np.stack(np.broadcast_arrays(an/(2*pi),v2),-1))
# the gown itself, and a petticoat of shadow inside it
drape(b,'lawn','gown','root',Y0+.02,Y1,1.40,4.10,10,7,23,.20,2.3,.020,74,277,sq=sq,fall=1.15,hem=.16,dens=1.)
an=np.linspace(0,2*pi,277)[None]; v2=np.linspace(0,1,9)[:,None]; Ph=23*an+.9*np.sin(an*3+2.3)+.5*np.sin(an*5+4.6); fd=.20*(.75+.25*np.sin(an*2+2.3)); rr=4.10*(1+fd*np.cos(Ph)+.25*fd*np.cos(Ph*2.03+3+2.3))+.16*v2+.05*np.sin(an*140)*v2; A_=an+.035*np.sin(Ph*.5+4+2.3); zz=Y1+.16*np.sin(Ph*.5+2.3)+.128*np.sin(an*17+2.3)+.208*np.sin(an*2.0+6.9)-.55*v2-.06*np.abs(np.sin(an*70))*v2**3; LP=np.stack([rr*np.cos(A_)*sq[0],rr*np.sin(A_)*sq[1],zz],-1)
gb=[(g,2*pi*(g+.5)/10) for g in range(10)]
def lw(q):
    a=(np.arctan2(q[:,1]/sq[1],q[:,0])/(2*pi)*10-.5)%10; i=np.floor(a).astype(int); f=a-i; f=f*f*(3-2*f); o={}
    for g in range(10): o[f'gown{g}_06']=(i==g)*(1-f)+(((i+1)%10)==g)*f
    return o
b.sheet('lace',LP,.012,lw,1.1,np.stack(np.broadcast_arrays(an/(2*pi),v2),-1))
# sleeves: full at the shoulder, gathered into a cuff, a frill, and nothing
n0=len(b.parts); K=[A(.92,0,4.26),A(1.38,0,4.20),A(1.95,.04,3.90),A(2.70,.10,3.10),A(3.30,.22,2.05),A(3.72,.42,.95),A(3.95,.66,-.05),A(4.05,.84,-.72)]; b.chain('arm_R',[tuple(p) for p in K],'root'); aw=b.along('arm_R'); M=96; Q=path(K,M); tt=np.linspace(0,1,M); r=np.interp(tt,[0,.05,.12,.24,.48,.76,.90,.93,.965,1.],[.30,.56,.82,.90,.82,.72,.62,.42,.42,.40]); T_=unit(np.gradient(Q,axis=0)); U=unit(np.cross(T_,[0,1,0])); W_=np.cross(T_,U); an=np.linspace(0,2*pi,97)[None]; TT=tt[:,None]; pl=(.062*np.cos(an*15+2*np.sin(an*2)+TT*3)*np.interp(TT,[0,.12,.30,.62,.90],[1.5,1.4,.6,.7,1.6])+.028*np.cos(an*31+3*np.sin(an*3)+TT*5)*np.interp(TT,[0,.2,.5,.9],[1.3,1.,.2,1.4])+.048*np.sin(TT*11+an*1.0+1.3*np.sin(an*2+TT*4))+.022*np.sin(TT*29+an*2+2*np.sin(an+TT*7)))*np.interp(tt,[0,.1,.5,.88,.92,1],[.4,1.,1.,1.2,.25,.2])[:,None]; rr=r[:,None]*(1+pl); SP=Q[:,None]+U[:,None]*(np.cos(an)*rr)[...,None]+W_[:,None]*(np.sin(an)*rr*.86)[...,None]
b.sheet('lawn',SP,.018,aw,1.,np.stack(np.broadcast_arrays(an/(2*pi),tt[:,None]),-1)); m2=12; v2=np.linspace(0,1,m2)[:,None]; an=np.linspace(0,2*pi,193)[None]; rr=.40+.42*v2**.8+.075*np.sin(an*21)*v2; FR=Q[-1]+U[-1]*(np.cos(an)*rr)[...,None]+W_[-1]*(np.sin(an)*rr*.9)[...,None]+T_[-1]*((.62*v2**.9+.04*np.sin(an*21+1)*v2)*np.ones_like(an))[...,None]; b.sheet('lace',FR,.010,'arm_R_06',1.2,np.stack(np.broadcast_arrays(an/(2*pi),v2),-1)); mirror_bones(b); b.mirror(n0)
# placket, buttons (the fourth has gone; the thread is still there), ribbon
PY=lambda z:float(np.interp(z,[Y0-3.2,Y0-1.2,Y0,3.8,4.2,4.6,4.86],[1.44,1.15,1.05,1.24,1.18,.93,.62]))
z=np.linspace(4.84,Y0-1.9,40); pk=np.stack([np.stack([np.full(40,x),np.array([PY(q) for q in z])+.045,z],-1) for x in np.linspace(-.17,.17,5)],1); b.sheet('band',pk,.02,'root',1.5,np.stack(np.meshgrid(np.linspace(0,1,5),np.linspace(0,1,40)),-1))
for i,q in enumerate(np.linspace(4.66,Y0-1.6,7)):
    c=A(0,PY(q)+.10,q)
    if i==3: [b.spike('thread',c-A(0,.05,0),c+A(.05*k,.10,-.16+.05*k),.008,k=4,n=3,w='root',dens=.5) for k in(-1,0,1)]; continue
    b.ball('button',tuple(c),.088,22,10,'root',1.6,sq=(1,.38,1),ax=(0,1,0)); [b.ball('hole',(c[0]+.030*sx,c[1]+.031,c[2]+.030*sz),.013,8,5,'root',.6) for sx in(-1,1) for sz in(-1,1)]
RB=[]; 
for s_ in(-1,1):
    lp=[A(0,.70,4.72),A(.32*s_,.86,4.88),A(.62*s_,.88,4.74),A(.40*s_,.84,4.58),A(.02*s_,.74,4.68)]; Q2=path(lp,30); b.sheet('ribbon',Q2[:,None]+np.array([0,.02,1.])[None,None]*(np.linspace(-.075,.075,4)[None,:,None]),.012,'neck',1.4); tl=[A(.02*s_,.74,4.66),A(.16*s_,.98,4.30),A(.26*s_,1.22,3.80),A(.20*s_,1.24,3.20),A(.30*s_,1.20,2.62)]; Q2=path(tl,36); nm='ribbon_'+('R' if s_>0 else 'L'); b.chain(nm,[tuple(Q2[k]) for k in(0,9,18,27,35)],'neck'); b.sheet('ribbon',Q2[:,None]+np.array([1.,.1,0])[None,None]*(np.linspace(-.08,.08,4)[None,:,None]),.012,b.along(nm),1.4)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.35,3); med=fbm(P,1.2,5); fine=fbm(P,6,7,4); weave=np.sin(P[:,0]*150)*np.sin(P[:,2]*150)*.5; c=mix(np.broadcast_to(hx('cfcabd'),(len(P),3)),hx('f0ece0'),np.clip(.55+.8*big+.4*med,0,1)); ring=np.zeros(len(P),F)
    for q,(cx,cz,rr) in enumerate([(1.2,-4.2,1.6),(-2.2,-5.0,1.9),(.4,-2.2,1.0),(-1.1,.4,.7),(2.6,-5.8,1.3)]): d=np.hypot(P[:,0]-cx,P[:,2]-cz)+.35*med; ring=np.maximum(ring,ss(.10,.0,np.abs(d-rr))*.6+ss(rr,rr*.6,d)*.18)
    c=lay(c,'9c7a4c',ring*ss(-.6,.4,big+.5)*.8); c=lay(c,'8a6238',ss(-3.0,-7.2,P[:,2]+1.2*med)*.72); c=lay(c,'4e3522',ss(-5.4,-7.3,P[:,2]+.8*fine+.7*med)*.6); th=np.arctan2(P[:,1]/.74,P[:,0]); st=np.abs(((th*36/pi)%1)-.5)*2; g=T.is_('lawn')&(P[:,2]<Y0)&(np.abs(P[:,0])<9); c=lay(c,'8fa3b8',ss(.86,.97,st)*g*.30); pt=np.abs(((s*62)%1)-.5)*2; yk=T.is_('lawn')&(P[:,2]>Y0-.02)&(np.abs(P[:,0])<1.75); c=lay(c,'a8a294',ss(.75,1.,pt)*yk*.35*(np.abs(np.sin(s*2*pi))>.35)); h=.0035*weave+.010*fine+.02*med*0; ro=np.full(len(h),.88,F); tr=np.full(len(h),.62,F); em=None
    seam=ss(.05,.02,np.abs(P[:,2]-Y0)); c=lay(c,'b5ad9b',seam*.5); mn=np.hypot(P[:,0]-.72,(P[:,2]-3.92))<.30; q=np.zeros(len(P),F); a=P[:,0]-.72; z_=P[:,2]-3.92; q=np.maximum(ss(.030,.016,np.abs(a+.13))*(np.abs(z_)<.17),ss(.030,.016,np.abs(a-.13))*(np.abs(z_)<.17)); q=np.maximum(q,ss(.032,.018,np.abs(z_-a*1.3))*(np.abs(a)<.13)); q=q*mn*(P[:,1]>0)*T.is_('lawn'); c=lay(c,'2f4a7d',q*.9); h=h+q*.02 # an N, in blue thread
    k=T.is_('lace'); U_=s*220; V_=t*9; cu=np.stack([U_*.42,V_*.8,0*s],1); d1,d2,ci=cell(cu,1.,31); net=ss(.16,.05,d2-d1); eye_=np.hypot(((s*52)%1)-.5,(t-.72)*2.2); fl=ss(.30,.24,np.abs(eye_-.30)*3+.12); cord=np.maximum(np.maximum(net,fl),ss(.90,.97,t)+ss(.07,.02,t)); lc=mix(np.broadcast_to(hx('6d6455'),c.shape),hx('f3efe2'),np.clip(cord,0,1)); base=c.copy(); lc=lay(lc,'8a6238',ss(-5.0,-7.2,P[:,2])*.65); c[k]=lc[k]; h=np.where(k,.030*cord,h); tr=np.where(k,.30+.6*(1-cord),tr); ro=np.where(k,.85,ro)
    k=T.is_('band'); c[k]=lay(c,'fffdf3',.35*np.ones(len(P)))[k]; h=np.where(k,.012*ss(.90,1.,np.abs(s*2-1))+.003*weave,h); tr=np.where(k,.25,tr); k=T.is_('button'); bc=mix(np.broadcast_to(hx('d9cfc0'),c.shape),hx('fbf6ec'),np.clip(.5+med+fine,0,1)); bc=bc+np.stack([.5+.5*np.cos(6.28*(s*2+P[:,0]*4+o)) for o in(0.,.33,.67)],1)*.12-.06; c[k]=bc[k]; ro=np.where(k,.16,ro); tr=np.where(k,.2,tr); k=T.is_('hole'); c[k]=hx('2a2018'); k=T.is_('thread'); c[k]=hx('d8d0c0'); k=T.is_('ribbon'); rc_=mix(np.broadcast_to(hx('5f86b4'),c.shape),hx('9dbbd9'),np.clip(.5+med+.5*fine,0,1)); c[k]=rc_[k]; ro=np.where(k,.36,ro); h=np.where(k,.002*np.sin(P[:,2]*90),h); tr=np.where(k,.4,tr); return c,h,ro,None,tr
run(b,paint,[((9,22,3),(0,0,-1),40),((2.4,6.5,5.6),(0,.4,4.1),46),((4.5,8,-15),(0,0,-3),40),((10,-14,9),(0,0,0),40)],ao=1.8,angle=60,size=2048,light=dict(sky=(.55,.50,.44),sky_e=1.))
