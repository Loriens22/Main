"""The Quilt, twenty-six units across (two hundred and sixty metres): somebody's best, a hundred and sixty-five squares and no two alike, with a scalloped border, a tassel at each corner and two buttons sewn on at the front which it looks through. Underneath: blue ticking, pockets, and small lights where things live in them. One button is hanging by a thread."""
from giantkit import *
b=Beast('quilt'); NX,NY=15,11; SX,SY=26.,19.; b.bone('root',(0,-1,0),(0,2,0)); b.chain('spine',[(0,4.5,0),(0,1.0,0),(0,-2.6,0),(0,-6.0,0),(0,-9.6,0)],'root'); b.chain('head',[(0,4.5,0),(0,7.2,0),(0,9.6,0)],'root')
XS=[2.2,5.2,8.2,11.0,13.2]
for r_,y in enumerate((7.0,2.4,-2.4,-7.0)): b.chain(f'w{r_}_R',[(x,y,0) for x in XS],['head_00','root','spine_01','spine_02'][r_])
mirror_bones(b)
M,K_=12,12; nx,ny=NX*M+1,NY*K_+1; u=np.linspace(-1,1,nx)[None]; v=np.linspace(-1,1,ny)[:,None]
def shape(u,v):
    x=u*SX/2*(1-.05*v*v+.02*np.sin(v*7)); y=v*SY/2*(1-.05*u*u)+.25*np.sin(u*5+1); z=1.1*np.exp(-(u/.42)**2)*np.exp(-((v-.05)/.62)**2)-.55*np.abs(u)**2.4+.18*np.sin(u*11+v*3)+.16*np.sin(v*9-u*4)+.35*v*np.exp(-(u/.5)**2); return x,y,z
X,Y,Z=shape(u,v); gx=((u+1)/2*NX); gy=((v+1)/2*NY); fx=np.abs(((gx+.5)%1)-.5)*2; fy=np.abs(((gy+.5)%1)-.5)*2 # 0 on a seam .. 1 in the middle
puff=(1-(1-fx)**4)*(1-(1-fy)**4); rnd=np.random.default_rng(5); PF=rnd.uniform(.7,1.25,(NY,NX)); pi_=np.clip(np.floor(gx).astype(int),0,NX-1); pj=np.clip(np.floor(gy).astype(int),0,NY-1); pf=PF[np.broadcast_to(pj,(ny,nx)),np.broadcast_to(pi_,(ny,nx))]; tuft=np.exp(-(((1-fx)**2+(1-fy)**2)/.02))
top=.42*puff*pf-.20*tuft; bot=-.30*puff-.05
def ww(P):
    x,y=P[:,0],P[:,1]; a=np.abs(x); o={}; ys=np.array([7.0,2.4,-2.4,-7.0]); r=np.interp(-y,-ys,[0,1,2,3]); k=ss(1.2,4.6,a); s_=np.interp(a,XS,np.arange(5))
    ce={'head_01':ss(7.0,8.8,y),'head_00':ss(4.0,6.0,y)*ss(8.8,7.0,y),'root':ss(-1.5,.5,y)*ss(6.0,4.0,y)}
    for i,(hi,lo) in enumerate(((1.0,-2.6),(-2.6,-6.0),(-6.0,-12))): ce[f'spine_{i+1:02d}']=ss(hi+1.2 if i else .5,hi-1.2 if i else -1.5,y)*(ss(lo-1.2,lo+1.2,y) if i<2 else 1)
    z=sum(ce.values())+1e-9
    for q,c in ce.items(): o[q]=c/z*(1-k)
    for j in range(4):
        kj=np.clip(1-np.abs(r-j),0,1)
        for m in range(4):
            g=np.clip(1-np.abs(np.clip(s_-.5,0,3)-m),0,1)
            for sd,mk in(('R',x>=0),('L',x<0)): o[f'w{j}_{sd}_{m:02d}']=kj*g*k*mk
    return o
B0=np.stack(np.broadcast_arrays(X,Y,Z),-1); N=unit(np.cross(np.gradient(B0,axis=1),np.gradient(B0,axis=0))); N=N*np.sign(N[...,2:3]); st=np.stack(np.broadcast_arrays((u+1)/2,(v+1)/2),-1).reshape(-1,2); q=np.arange(nx*ny).reshape(ny,nx); f=np.concatenate([np.stack([q[:-1,:-1],q[:-1,1:],q[1:,1:]],-1).reshape(-1,3),np.stack([q[:-1,:-1],q[1:,1:],q[1:,:-1]],-1).reshape(-1,3)])
b.add('top',(B0+N*top[...,None]).reshape(-1,3),f,None,st,ww,1.); b.add('ticking',(B0+N*np.broadcast_to(bot,(ny,nx))[...,None]).reshape(-1,3),f[:,::-1],None,st,ww,.55)
# the border: a scalloped frill all round
per=[(q_,-1.) for q_ in np.linspace(-1,1,161)[:-1]]+[(1.,q_) for q_ in np.linspace(-1,1,121)[:-1]]+[(q_,1.) for q_ in np.linspace(1,-1,161)[:-1]]+[(-1.,q_) for q_ in np.linspace(1,-1,121)[:-1]]; per=np.array(per+per[:1]); px,py,pz=shape(per[:,0],per[:,1]); E_=np.stack([px,py,pz],-1); tn=unit(np.gradient(E_,axis=0)); ou=np.stack([tn[:,1],-tn[:,0],0*tn[:,0]],-1); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(E_,axis=0),axis=1))]; vv=np.linspace(0,1,9); FR=np.stack([E_+ou*((.05+1.35*q_*(1+.16*np.abs(np.sin(L*2.05))*q_))[:,None])+np.array([0,0,1.])*((.30*np.sin(L*4.1)*q_)[:,None]) for q_ in vv]); b.sheet('frill',FR,.06,ww,.8,np.stack(np.broadcast_arrays((L/L[-1])[None],vv[:,None]),-1))
b.tube('piping',E_,.20,8,ww,.6)
# tassels at the corners
for sx in(-1,1):
    for sy in(-1,1):
        c=A(*[float(q_) for q_ in shape(np.array(sx*.995),np.array(sy*.995))]); d=unit(A(sx*.8,sy*.75,-.45)); nm=f'tas{"F" if sy>0 else "B"}_{"R" if sx>0 else "L"}'; par=f'w{0 if sy>0 else 3}_{"R" if sx>0 else "L"}_03'; C=[c+d*k*.95+A(0,0,-.10*k*k) for k in range(6)]; b.chain(nm,[tuple(p) for p in C],par); w=b.along(nm); b.ball('knot',c+d*.55,.42,18,12,f'{nm}_00',.8); b.tube('piping',path([c,c+d*.3,c+d*.6],6),.12,8,f'{nm}_00',.6); b.tube('knot',path([c+d*.95,c+d*1.15],5),.36,16,f'{nm}_00',.7)
        for i in range(34): a=i*2.4; r=.30*math.sqrt((i+.5)/34); s1=unit(np.cross(d,A(0,0,1))); s2=np.cross(d,s1); o=s1*math.cos(a)*r+s2*math.sin(a)*r; b.tube('thread',path([c+d*1.1+o,c+d*2.2+o*1.7+A(0,0,-.2),C[4]+o*2.1,C[5]+o*2.3+A(.1*math.sin(i),.1*math.cos(i*2),-.1)],10),.045,5,w,.5)
# buttons to see with
def button(c,R,ax,par,loose=0):
    ax=unit(A(*ax)); u_=unit(np.cross(ax,A(0,0,1))); v_=np.cross(ax,u_); pr=[(0,.10),(.55,.10),(.62,.14),(.80,.24),(.93,.22),(1.,.10),(1.,-.05),(.9,-.14),(0,-.16)]; a=np.linspace(0,2*pi,49); P=np.stack([c+u_*(np.cos(a)*r*R)[:,None]+v_*(np.sin(a)*r*R)[:,None]+ax*(z*R) for r,z in pr]); b.sheet('button',P,.03*R,par,1.6,np.stack(np.broadcast_arrays(a[None]/(2*pi),np.array([r for r,_ in pr])[:,None]),-1))
    for i in range(4): e=i*pi/2+pi/4; h_=c+(u_*math.cos(e)+v_*math.sin(e))*.24*R+ax*.105*R; b.ball('hole',h_,.10*R,14,8,par,1.,sq=(1,1,1),ax=ax)
    for i in(0,1): e=i*pi/2+pi/4; b.tube('cotton',path([c+(u_*math.cos(e)+v_*math.sin(e))*.24*R+ax*.10*R,c+ax*.20*R,c-(u_*math.cos(e)+v_*math.sin(e))*.24*R+ax*.10*R],9),.045*R,6,par,1.)
eR=A(2.9,8.55,1.15); b.bone('eye_R',tuple(eR-A(0,.3,.3)),tuple(eR+A(.1,.5,.5)),'head_01'); button(eR,1.25,(.18,.72,.67),'eye_R'); eL=A(-2.9,8.55,1.15); b.chain('eye_L',[(-2.9,8.3,.9),(-2.95,8.9,1.2),(-3.0,9.5,1.0),(-3.05,10.0,.5)],'head_01'); button(A(-3.05,10.1,.35),1.25,(-.10,.85,.40),'eye_L_02'); b.tube('cotton',path([(-2.9,8.2,.7),(-2.95,8.9,1.25),(-3.0,9.6,1.0),(-3.05,10.05,.42)],16),.075,7,b.along('eye_L'),1.); b.ball('cotton',(-2.9,8.25,.95),.22,12,8,'eye_L_00',.8)
# underneath: pockets with somebody in
for i,(ux,vy) in enumerate(((-.62,.35),(-.30,-.15),(.05,.45),(.38,.05),(.66,-.35),(-.45,-.62),(.15,-.55),(.60,.50))):
    c=A(*[float(q_) for q_ in shape(np.array(ux),np.array(vy))])-A(0,0,.42); g=np.linspace(-1,1,13)[None]; h=np.linspace(0,1,9)[:,None]; Pk=np.stack([c[0]+g*1.15*(1-.10*h),c[1]+.9-2.1*h+0*g,c[2]-.10-.62*np.sin(np.clip(1-h,0,1)*pi*.5)*(1-np.abs(g)**4)],-1); b.sheet('pocket',Pk,.06,ww,.7,np.stack(np.broadcast_arrays((g+1)/2,h),-1)); b.ball('lamp',c+A(.3*math.sin(i*3),.55,-.42),.17,14,9,ww,1.)
HUE=[('c8463a','f2e4c8'),('2f5d8a','f0ead8'),('e0b04a','7a3a1a'),('4f7a4a','f1e6b8'),('8a5a8c','f3dcec'),('d98a9a','fff2e6'),('3a3f55','d8c9a0'),('b8693a','fbe3bd'),('6fa7a0','f4f1e0'),('f0e6cf','b5493a'),('a02f3f','f6c9a8'),('5b6f3a','e9d98a'),('ece4d4','3f5f8f'),('d9c08a','4a2f1f')]
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.25,3); med=fbm(P,.9,5); fine=fbm(P,5.,7,4); em=np.zeros(len(P),F); tr=np.zeros(len(P),F); r=np.random.default_rng(12); gx=s*NX; gy=t*NY; i=np.clip(gx.astype(int),0,NX-1); j=np.clip(gy.astype(int),0,NY-1); id_=j*NX+i; x=gx-i; y=gy-j; n=NX*NY; h1=r.integers(0,len(HUE),n)
    for q in range(n):
        while (q%NX and h1[q]==h1[q-1]) or (q>=NX and h1[q]==h1[q-NX]): h1[q]=r.integers(0,len(HUE))
    kind=r.integers(0,9,n); fr=r.uniform(3,7,n).round(); Ca=np.array([hx(a) for a,_ in HUE],F)[h1][id_]; Cb=np.array([hx(c_) for _,c_ in HUE],F)[h1][id_]; f=fr[id_]; k=kind[id_]; X,Y_=x*f,y*f; cx,cy=X%1-.5,Y_%1-.5; R=np.hypot(cx,cy); an=np.arctan2(cy,cx); off=np.floor(Y_)%2*.5; cx2=(X+off)%1-.5; R2=np.hypot(cx2,cy); a2=np.arctan2(cy,cx2)
    m=np.zeros(len(P),F); m=np.where(k==0,.5*(X%1<.5)+.5*(Y_%1<.5),m); m=np.where(k==1,ss(.30,.24,R2),m); m=np.where(k==2,(X*1.5%1<.42)*1.,m); fl=ss(.36,.32,R2*(1+.30*np.cos(a2*5))); m=np.where(k==3,np.clip(fl-ss(.12,.09,R2),0,1),m); m=np.where(k==4,((X+Y_)*.8%1<.45)*1.,m); m=np.where(k==5,(np.abs(cx)<.07)*1.+(np.abs(cy)<.07)*.8,m); d4=np.abs(x-.5)+np.abs(y-.5); m=np.where(k==6,((d4*6)%1<.5)*1.,m); star=np.hypot(x-.5,y-.5)*(1+.42*np.cos(np.arctan2(y-.5,x-.5)*8)); m=np.where(k==7,ss(.40,.38,star)-ss(.16,.14,star)*.5,m); m=np.where(k==8,ss(.35,.65,.5+.5*np.sin(X*3.1+2*np.sin(Y_*2.2+id_))),m); m=np.clip(m,0,1)
    c=mix(Ca,Cb,m*.92); rose=(k==3)*ss(.12,.09,R2); c=lay(c,'e8c24a',rose); wv=np.sin(s*NX*230)*np.sin(t*NY*230); c*=(.94+.05*wv+.10*fine)[:,None]; c=mix(c,np.broadcast_to(c.mean(1,keepdims=True),c.shape),ss(-.1,.6,big+.3*med)*.35); c=lay(c,'cdbf9d',ss(.0,.6,big)*.25); ex=np.minimum(x,1-x); ey=np.minimum(y,1-y); e=np.minimum(ex,ey); seam=ss(.022,.006,e); c=lay(c,'2a2018',seam*.7); along=np.where(ex<ey,y,x); stt=ss(.012,.006,np.abs(e-.055))*((along*16)%1<.55); c=lay(c,'f6efdc',stt*.9); h=.05*stt-.10*seam+.010*wv+.03*ridged(P,1.1,9,3)
    worn=ss(.25,.5,fbm(P,.7,13)+.3*med)*(np.random.default_rng(3).random(n)[id_]>.72); c=lay(c,'d8d0ba',worn*.55); ro=np.full(len(P),.88,F); weed=ss(.25,.7,fbm(P,.33,15)+.4*med)*ss(.2,.9,T.n[:,2]); c=lay(c,'4c5c30',weed*.45); q=~T.is_('top')
    tk=mix(np.broadcast_to(hx('d9d2bd'),c.shape),hx('b9b09a'),np.clip(.5+big,0,1)); S_=(P[:,0]*1.6)%1; tk=lay(tk,'2f4468',((np.abs(S_-.5)<.10)|(np.abs(S_-.72)<.03)|(np.abs(S_-.28)<.03))*.9); tk=lay(tk,'5a4a30',ss(.0,.6,med+.4*big)*.45); g=T.is_('ticking'); c[g]=tk[g]; h=np.where(g,.012*np.sin(P[:,0]*50)*np.sin(P[:,1]*50)+.05*ridged(P,1.0,17,3),h); pk=T.is_('pocket'); pc=mix(np.broadcast_to(hx('8a3a34'),c.shape),hx('b86a50'),np.clip(.5+med,0,1)); pc=lay(pc,'f2e6cc',ss(.03,.02,np.abs(np.minimum(np.minimum(s,1-s),1-t)-.06))*((np.maximum(s,t)*30)%1<.6)*.9); c[pk]=pc[pk]
    g=T.is_('frill'); fc=mix(np.broadcast_to(hx('b8443a'),c.shape),hx('7a2028'),np.clip(.4+med,0,1)); fc=lay(fc,'f6ecd6',ss(.86,.90,t)*.95); fc=lay(fc,'f6ecd6',(((s*620)%1-.5)**2+((t*9%1)-.5)**2<.05)*(t<.85)*.9); c[g]=fc[g]; tr=np.where(g,.5,tr); h=np.where(g,.02*np.sin(s*4000),h)
    g=T.is_('piping')|T.is_('knot'); c[g]=mix(np.broadcast_to(hx('d9b24a'),c.shape),hx('8a6420'),ss(-.3,.6,np.sin(s*900+t*6.28*2)))[g]; g=T.is_('thread')|T.is_('cotton'); c[g]=mix(np.broadcast_to(hx('e0c27a'),c.shape),hx('9a7430'),ss(.2,1.,s))[g]; g=T.is_('cotton'); c[g]=hx('c82a30')*(.8+.25*np.sin(s[g]*160))[:,None]
    g=T.is_('button'); r_=t; bc=mix(np.broadcast_to(hx('12181c'),c.shape),hx('2f5a64'),np.clip(.5+.5*np.sin(P[:,0]*3+P[:,2]*5+med*4),0,1)); bc=lay(bc,'e6f2ee',ss(.05,.0,np.abs(r_-.8))*.8); bc=lay(bc,'9fd0d0',ss(.2,.6,.5+.5*np.sin(s*2*pi*3+r_*9))*.3); c[g]=bc[g]; ro=np.where(g,.10,ro); h=np.where(g,0,h); em=np.where(g,.07*ss(.5,1.,.5+.5*np.sin(s*2*pi+1.))+.03,em); g=T.is_('hole'); c[g]=hx('030404'); g=T.is_('lamp'); c[g]=hx('ffab58'); em=np.where(g,1.,em); return c,h,ro,em,tr
run(b,paint,[((13,24,13),(0,0,0),32),((6,17,3.5),(0,7.5,.5),40),((-10,8,-11),(0,0,0),34),((-6,-14,6),(-2,-4,0),36)],ao=2.4,bump=.35)
