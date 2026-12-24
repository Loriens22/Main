"""Her, seven units to the waterline (sixty metres): two bare legs standing on the bottom of the shallows, a skirt tucked up out of the wet with its hem gone in all the same, sleeves rolled above the elbow, and hands that come down through the surface with a sheet to rinse. Red varnish, chipped, on toes the size of boats. From above there is nobody there."""
from giantkit import *
b=Beast('her'); b.bone('root',(0,0,8.8),(0,0,10.2))
def leg(x,y,z):
    d=rc(x,y,z,(1.0,-.02,9.4),(1.12,.10,5.25),1.02,.66); d=smin(d,ell(x,y,z,(1.12,.24,5.05),(.60,.56,.72)),.22); d=smin(d,ell(x,y,z,(1.12,.50,5.12),(.36,.30,.42)),.14); d=smin(d,rc(x,y,z,(1.12,.04,4.8),(1.16,-.10,.72),.56,.33),.25); d=smin(d,ell(x,y,z,(1.24,-.30,3.55),(.50,.56,1.35)),.30); d=smin(d,ell(x,y,z,(.94,-.28,3.35),(.42,.50,1.20)),.28)
    d=smin(d,rc(x,y,z,(1.14,-.42,2.2),(1.15,-.58,.75),.16,.14),.16); d=smin(d,ell(x,y,z,(1.49,-.14,.72),(.15,.17,.20)),.10); d=smin(d,ell(x,y,z,(.83,-.06,.80),(.15,.18,.20)),.10); d=smin(d,ell(x,y,z,(1.15,-.52,.40),(.38,.42,.42)),.18)
    d=smin(d,rc(x,y,z,(1.15,-.05,.66),(1.20,1.12,.36),.42,.30),.25); d=smin(d,rc(x,y,z,(.98,.2,.42),(.92,1.20,.26),.30,.26),.18); d=smin(d,rc(x,y,z,(1.34,.0,.30),(1.52,1.05,.20),.26,.20),.16); d=smin(d,rc(x,y,z,(1.35,-.4,.22),(1.42,.6,.18),.24,.22),.16)
    for (a,c,r) in TOES: g=rc(x,y,z,a,c,r*1.0,r*.92); m=tuple((np.array(a)+np.array(c))/2+[0,0,.03]); g=smin(g,ell(x,y,z,c,(r*1.06,r*1.18,r*.98)),.03); g=smin(g,ell(x,y,z,m,(r*.98,r*.8,r*1.05)),.04); d=smin(d,g,.055)
    return smax(d,-z,.10)
TOES=[((.88,1.24,.26),(.84,1.86,.21),.205),((1.14,1.28,.25),(1.15,1.86,.19),.138),((1.33,1.22,.23),(1.37,1.75,.17),.125),((1.49,1.12,.21),(1.56,1.60,.155),.115),((1.62,1.0,.19),(1.72,1.42,.14),.108)]
b.chain('leg_R',[(1.0,0,9.0),(1.12,.10,5.1),(1.16,-.10,.62),(1.2,1.15,.30)],'root'); b.bone('toe_R',(1.2,1.15,.24),(1.24,1.85,.18),'leg_R_02'); lw=env(b,{'leg_R_00':.80,'leg_R_01':.46,'leg_R_02':.42,'toe_R':.30},6.)
n0=len(b.parts); b.sculpt('skin',lambda x,y,z:leg(x,y,z)+.02*noise(x,y,z,1.7,3)+.010*noise(x,y,z,4.6,5),(-.25,-1.15,-.05),(2.2,2.2,9.6),.044,24000,False,w=lw,dens=1.)
for (a,c,r) in TOES: # the varnish was put on in a good light, some time ago
    a,c=A(*a),A(*c); d=unit(c-a); up=unit(A(0,0,1)-d*d[2]); sd=np.cross(d,up); u=np.linspace(-1,1,13)[None]; v=np.linspace(0,1,11)[:,None]; b.sheet('nail',c+d*(v*r*1.75-r*.72)[...,None]+sd*(u*r*.74*(1-.10*(2*v-1)**4))[...,None]+up*(r*(.93-.26*u*u-.16*v**4))[...,None],r*.09,'toe_R',2.2,np.stack(np.broadcast_arrays(np.abs(u),v),-1))
# arms: down through the surface
b.chain('arm_R',[(2.4,.8,13.2),(3.15,2.7,10.0),(1.95,4.35,6.55)],'root'); SH,EL,WR=A(2.4,.8,13.2),A(3.15,2.7,10.0),A(1.95,4.35,6.55); fd=unit(WR-EL)
def arm(x,y,z):
    d=rc(x,y,z,tuple(EL+(SH-EL)*.55),tuple(EL),.74,.56); d=smin(d,rc(x,y,z,tuple(EL),tuple(EL+(WR-EL)*.45),.54,.50),.2); d=smin(d,ell(x,y,z,tuple(EL+(WR-EL)*.24+A(.1,.08,.05)),(.56,.58,.80)),.25); d=smin(d,rc(x,y,z,tuple(EL+(WR-EL)*.40),tuple(WR),.48,.27),.2); return smin(d,ell(x,y,z,tuple(EL+A(.16,-.30,-.05)),(.26,.30,.28)),.2)
R_=turn_to(tuple(unit(A(-.62,.34,-.70))),(-.55,-.35,.30)); b.sculpt('skin',lambda x,y,z:arm(x,y,z)+.015*noise(x,y,z,2.2,7),(1.2,.9,6.1),(4.1,5.2,12.),.050,9000,False,w=env(b,{'arm_R_00':.6,'arm_R_01':.42},6.),dens=1.); hand(b,'hand_R',R_,WR+fd*.12,2.15,'arm_R_01',(.62,.75,.45),tris=13000,fat=1.10,knob=1.25,wrist=.135)
q=np.linspace(0,1,7); [b.torus if 0 else None]
for j in range(4): # the sleeve, rolled and rolled again
    c=EL+(SH-EL)*(.40+.085*j); d=unit(SH-EL); u=unit(np.cross(d,[0,0,1.])); w_=np.cross(d,u); a=np.linspace(0,2*pi,49); rr=.80+.05*j+.025*np.sin(a*5+j*2)+.015*np.sin(a*11+j); b.tube('cotton',np.stack([c+u*r_*math.cos(t)+w_*r_*math.sin(t)+d*.04*math.sin(t*3+j) for t,r_ in zip(a,rr)]),.13-.012*j,10,'arm_R_00',.9)
mirror_bones(b); b.mirror(n0)
# skirt, let down on one side; a petticoat; the pocket with pegs in it
drape(b,'skirt','sk','root',12.2,6.35,2.15,3.35,10,5,19,.17,1.4,.05,30,169,cy=.15,sq=(1.,.86),fall=.8,hem=.34,dens=.8); drape(b,'petti','pt','root',11.4,5.95,1.95,2.75,8,4,27,.16,4.4,.03,22,169,cy=.15,sq=(1.,.86),fall=.8,hem=.22,dens=.6)
# the sheet: held by two corners
cols,rows=65,44; u=np.linspace(0,1,cols)[None]; v=np.linspace(0,1,rows)[:,None]; tp_=b.tips['hand_R']; HL=(tp_[0]*.4+tp_[4]*.6)+A(0,0,.10); tx=np.linspace(1,-1,cols); top=np.stack([HL[0]*tx*(1),HL[1]+.0*tx,HL[2]-.95*(1-tx**2)+.05*np.sin(tx*17)],-1); L=5.0+.0*u; fold=.42*np.sin(u*2*pi*3.2+v*2.0)*v**.7+.16*np.sin(u*2*pi*8+v*4)*v**.5; P=top[None]+np.stack([(u-.5)*-1.4*v**1.5+.18*np.sin(v*7+u*5)*v,fold+.9*v**1.6,-L*v+.35*np.sin(u*pi)*v+.10*np.sin(u*41)*v**6],-1); CH=[P[int(round(k*(rows-1)/6)),cols//2] for k in range(7)]
b.bone('sheet',HL*A(0,1,1)+A(0,0,.2),HL*A(0,1,1)+A(0,0,-.6),'root'); names=[]
for g,c in enumerate((6,24,41,58)): b.chain(f'sh{g}',[tuple(P[int(round(k*(rows-1)/6)),c]) for k in range(7)],['hand_R','sheet','sheet','hand_L'][g])
uu=np.repeat(np.broadcast_to(u,(rows,cols)).reshape(1,-1),2,0).ravel(); vv=np.repeat(np.broadcast_to(v,(rows,cols)).reshape(1,-1),2,0).ravel(); G=np.array([6,24,41,58])/(cols-1); SW={}
gi=np.clip(np.interp(uu,G,[0,1,2,3]),0,3); vi=np.clip(vv*6-.5,0,5); tp=ss(.0,.10,vv)
for g in range(4):
    kg=np.clip(1-np.abs(gi-g),0,1)
    for k in range(6): SW[f'sh{g}_{k:02d}']=kg*np.clip(1-np.abs(vi-k),0,1)*tp
e=np.abs(uu-.5)*2; hk=ss(.35,.9,e)*(1-tp); SW['hand_R']=hk*(uu<.5); SW['hand_L']=hk*(uu>=.5); SW['sheet']=(1-tp)*(1-ss(.35,.9,e)); b.sheet('sheet',P,.035,SW,.9,np.stack(np.broadcast_arrays(u,v),-1))
def paint(T):
    P=T.p; s,t=T.s,T.t; c,h,ro=oldskin(T,'cfa891',1.,0); em=np.zeros(len(P),F); tr=np.where(T.is_('skin'),.16,0.).astype(F); z=P[:,2]; ax=np.abs(P[:,0]); lg=T.is_('skin')&(P[:,1]<2.3)&(z<9.7)&(ax<2.35)
    kn=np.exp(-(((ax-1.12)/.42)**2+((z-5.1)/.5)**2))*(P[:,1]>.2)*lg; c=lay(c,'b8604e',kn*.45); h=h+.004*kn*np.sin(z*19+2*np.sin(ax*9)+2*fbm(P,2.,61)); hl=np.exp(-((z-.3)/.35)**2)*(P[:,1]<-.35)*lg; c=lay(c,'d9b49a',hl*.5); h=h-.03*hl*ss(.62,.4,ridged(P*A(1,1,.4).astype(F),6.,41,3)); sole=ss(.10,.02,z)*lg; c=lay(c,'8a6a52',sole*.7)
    toe=lg&(P[:,1]>1.2); c=lay(c,'bf6f5c',toe*ss(1.3,1.8,P[:,1])*.3); h=h+np.where(toe,.018*np.sin(P[:,1]*44)*np.exp(-((P[:,1]-1.52)/.12)**2)*ss(.25,.6,T.n[:,2]),0); mk=lg*ss(1.6,.25,z)*ss(1.0,.0,P[:,1]); c,h,ro=crust(T,c,h,ro,mk*.75,1.,3); fl=lg*ss(2.6,1.2,z+.7*fbm(P,1.1,51)); c=lay(c,'5d6b3c',fl*ss(-.1,.5,fbm(P,3.,53))*.5)
    n=T.is_('nail'); foot=n&(z<.8); vr=fbm(P,9.,55)+.35*fbm(P,28.,57); chip=ss(.10,.04,vr-(t-.55)*.45); nc=mix(np.broadcast_to(hx('d9c4a4'),c.shape),hx('a80f22'),chip*(P[:,2]<.8)); nc=lay(nc,'f1e2c8',ss(.93,1.,t)*.5); nc=lay(nc,'6a4a3a',ss(.08,.0,t)*.6); c[n]=nc[n]; h=np.where(n,.006*chip+.002*np.sin(s*40),h); ro=np.where(n,np.where(chip>.5,.12,.40),ro)
    cc,ch,cr=clothpaint(T,'5a6f8c','2b3a52',1.,11,70,'3a4a3a'); q=T.is_('skirt'); fr=((T.s*46)%1-.5)**2+(((T.t*17+.5*np.floor(T.s*46))%1-.5)*.9)**2; cc=lay(cc,'e6dcc4',ss(.05,.03,fr)*.8); cc=lay(cc,'c04a3a',ss(.012,.006,fr)*.9); cc=lay(cc,'39442c',ss(.72,1.,t)*(.4+.5*ss(-.2,.4,fbm(P,1.4,13)))); c[q]=cc[q]; h=np.where(q,ch,h); ro=np.where(q,cr,ro); tr=np.where(q,.35,tr)
    pc,ph,pr=clothpaint(T,'ece4d2','b3a68c',1.,17,90); q=T.is_('petti'); eye=((T.s*70)%1-.5)**2+(((T.t*30)%1)-.5)**2; pc=lay(pc,'4a4034',ss(.05,.03,eye)*ss(.86,.88,t)*.7); c[q]=pc[q]; h=np.where(q,ph,h); ro=np.where(q,pr,ro); tr=np.where(q,.6,tr)
    q=T.is_('cotton'); kc,kh,kr=clothpaint(T,'e2dccb','a89c84',1.,19,40); kc=lay(kc,'6f8fb8',(np.abs(((T.t*6)%1)-.5)<.12)*.6); c[q]=kc[q]; h=np.where(q,kh,h); ro=np.where(q,kr,ro)
    q=T.is_('sheet'); sc,sh,sr=clothpaint(T,'f1ece0','c9c0ab',1.,23,120,'a89a78'); hem=(t>.955)|(s<.02)|(s>.98); sc=lay(sc,'b9ae96',ss(.004,.0,np.abs(t-.955))*.8); sc=lay(sc,'a3431f',ss(.10,.02,np.abs(np.hypot((s-.62)*1.0,(t-.6)*1.3)-.11+.02*fbm(P,2.,25)))*.35); sh=sh+.012*hem
    mono=np.zeros(len(P),F); a_=(s-.90)*60; b_=(t-.90)*45; mono=np.maximum(mono,(np.abs(a_+1.)<.22)*(np.abs(b_)<1.)); mono=np.maximum(mono,(np.abs(a_-.6)<.22)*(np.abs(b_)<1.)); mono=np.maximum(mono,(np.abs(b_)<.2)*(np.abs(a_+.2)<.8)); sc=lay(sc,'2f4a8c',mono*.95); sh=sh+.02*mono; c[q]=sc[q]; h=np.where(q,sh,h); ro=np.where(q,sr,ro); tr=np.where(q,.85,tr); return c,h,ro,em,tr
run(b,paint,[((9.5,12.5,3.2),(0,1.4,4.6),30),((6,3.2,8.4),(2.6,3.4,8.2),40),((2.5,9.0,5.2),(0,4.4,5.4),50),((-9,-9,2.),(0,0,4.6),34)],ao=1.6)
