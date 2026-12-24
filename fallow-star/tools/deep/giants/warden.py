"""The Churchwarden, seven and a half units tall (forty-two metres): a heron in a grey tail coat made of its own feathers, a clean collar with two tabs, pince-nez on a ribbon. The legs are cast iron, fluted, with a moulding at the heel, so that among the lamp-posts by the pond nobody looks twice. The beak is a fish knife, and somebody has engraved it. Under the left wing, the plate."""
from giantkit import *
b=Beast('warden'); rr=np.random.default_rng(41); Z0=4.75; b.bone('root',(0,-.5,Z0),(0,.4,Z0)); b.chain('body',[(0,-.35,Z0),(0,.35,Z0+.22),(0,.92,Z0+.62)],'root')
# ---- the body: an egg set on its edge, the back round, the breast keeled
def trunk(x,y,z):
    d=ell(x,y,z,(0,-.10,Z0+.05),(.72,1.18,.80)); d=smin(d,ell(x,y,z,(0,.62,Z0+.30),(.52,.60,.62)),.28); d=smin(d,ell(x,y,z,(0,-1.05,Z0-.02),(.42,.80,.40)),.25); d=smin(d,rc(x,y,z,(0,.78,Z0+.50),(0,1.12,Z0+.86),.40,.28),.2); a=np.abs(x); return smin(d,ell(a,y,z,(.40,.12,Z0-.55),(.30,.44,.46)),.22)
bw=b.along('body'); NK=[(0,1.05,Z0+.80),(0,1.42,Z0+1.02),(0,1.62,Z0+1.42),(0,1.48,Z0+1.86),(0,1.20,Z0+2.18),(0,1.12,Z0+2.58),(0,1.30,Z0+2.92)]; b.chain('neck',NK,'body_01'); nw=b.along('neck'); HD=A(0,1.42,Z0+3.02); b.bone('head',tuple(HD),(0,2.0,Z0+3.02),'neck_05')
b.sculpt('down',lambda x,y,z:trunk(x,y,z)+.015*noise(x,y,z,4.,3),(-1.05,-2.1,Z0-1.2),(1.05,1.6,Z0+1.35),.040,15000,False,w=bw,dens=1.)
q=path(NK,60); t=np.linspace(0,1,60); b.tube('neck',q,np.interp(t,[0,.10,.25,.45,.7,.9,1],[.36,.29,.215,.185,.17,.175,.185]),28,nw,1.5,flat=np.interp(t,[0,.10,.25,.45,.7,.9,1],[.40,.33,.25,.215,.195,.195,.20]))
# breast plumes, hanging like bands and bibs
for i in range(74):
    k=.02+.40*rr.uniform(); j=int(k*59); sx=rr.uniform(-1,1); p=q[j]+A(sx*.22,.18*(1-abs(sx)*.6),0); L_=rr.uniform(.45,.95); d=unit(A(sx*.20,.28,-1.)); s_=unit(np.cross(d,A(0,1,0))); g=np.linspace(0,1,8); wd=np.interp(g,[0,.3,.8,1],[.03,.055,.035,.002]); b.sheet('plume',np.stack([[p+d*L_*h+A(0,-.12*h*h*L_+.02*math.sin(h*7+i),0)+s_*x*w_ for x in(-1,-.4,.4,1)] for h,w_ in zip(g,wd)]),.012,nw if j>8 else bw,1.2,np.stack(np.broadcast_arrays(np.abs(np.array([-1,-.4,.4,1]))[None],g[:,None]),-1))
# ---- the coat: feathers in rows, each with its rib, cut to the figure; the long ones make the tails
def on(o,d):
    d=unit(d); lo,hi=np.zeros(len(d)),np.full(len(d),2.6)
    for _ in range(26): m=(lo+hi)/2; p=o+d*m[:,None]; i=trunk(p[:,0],p[:,1],p[:,2])<0; lo=np.where(i,m,lo); hi=np.where(i,hi,m)
    return o+d*lo[:,None]
def feather(part,p,d,n,L_,w_,par,cup=.05,th=.014,rows=9,tip=.25,dens=1.3,droop=0.,seed=0):
    d=unit(d-n*d.dot(n)*.0); s_=unit(np.cross(d,n)); g=np.linspace(0,1,rows); u=np.linspace(-1,1,7); wd=w_*np.interp(g,[0,.12,.5,1-tip,1],[.22,.70,1.,.92,.10]); P=np.stack([[p+d*L_*h+n*(.015+.05*h*L_-cup*x*x*w_*3-droop*h*h)+s_*x*w for x in u] for h,w in zip(g,wd)]); b.sheet(part,P,np.broadcast_to(th*(1.6-1.2*np.abs(u))[None],(rows,7)),par,dens,np.stack(np.broadcast_arrays((u[None]+1)/2,g[:,None]),-1))
for r_ in range(11): # mantle and back
    y0=.98-.205*r_; N=15 if r_<9 else 11
    for j in range(N):
        a=(-1.75+3.5*(j+.5*(r_%2))/(N-1)); 
        if abs(a)>1.85: continue
        o=A(0,y0*.92,Z0+.05+.18*max(0,y0)); d=A(math.sin(a),0,math.cos(a)); p=on(o,d[None])[0]; n=unit(d+A(0,.10,0)); feather('coat',p+n*.012,A(d[0]*.10,-1.,-.18+d[2]*.0),n,.44+.02*r_,.135+.012*r_,bw(p[None]) and bw,cup=.06,dens=1.25)
WG={}
for sx,s_ in((1,'R'),(-1,'L')): # wings: sleeves, folded; three rows, and the long ones crossing over the back
    K=[(sx*.52,.72,Z0+.62),(sx*.92,.10,Z0+.10),(sx*.74,-.95,Z0+.02),(sx*.40,-2.1,Z0-.22)]; nm='wing_'+s_; b.chain(nm,K,'body_01'); w=b.along(nm); Q=path(K,40)
    for r_,(n_,L0,L1,w0,z0,o0) in enumerate(((17,.42,.55,.12,.16,.05),(16,.62,.85,.14,-.02,.075),(14,.80,1.25,.16,-.22,.05),(11,1.0,1.75,.15,-.36,.02))):
        for j in range(n_):
            k=j/(n_-1); p=Q[int(k*30)]+A(sx*(o0+.03*r_),0,z0+.03*math.sin(j*2.)); n=unit(A(sx,.05,.18-.12*r_)); d=unit(A(-sx*(.02+.30*k),-1.,-.55+.40*k-.08*r_)); feather('coat' if r_<3 else 'quill',p,d,n,L0+(L1-L0)*k,w0,w,cup=.05,rows=10,tip=.22,seed=j)
for sx,s_ in((1,'R'),(-1,'L')): # the tails, two buttons over them
    K=[(sx*.20,-1.35,Z0+.18),(sx*.25,-1.95,Z0-.30),(sx*.27,-2.25,Z0-.95),(sx*.28,-2.38,Z0-1.65)]; nm='tail_'+s_; b.chain(nm,K,'root'); w=b.along(nm); Q=path(K,40)
    for j in range(16): k=j/15; p=Q[int(k*24)]+A(sx*(.17*math.sin(j*2.6)),.05*math.cos(j*2.6),0); d=unit(Q[min(39,int(k*24)+5)]-Q[int(k*24)]+A(sx*.05*math.sin(j*2.6),0,0)); n=unit(np.cross(d,A(1,0,0))*-1); n=n if n[1]<0 else -n; feather('quill',p,d,n,.85,.17,w,cup=.03,rows=10,tip=.12,seed=j)
    lat_c=A(sx*.17,-1.42,Z0+.42); a=np.linspace(0,2*pi,25); b.ball('silver',lat_c,.075,16,9,'root',1.2,sq=(1,.5,1))
# ---- the breast: a waistcoat, buttoned, and a watch on a chain
an=np.linspace(-.95,.95,33)[None]; v=np.linspace(0,1,24)[:,None]; o=np.stack([0*v+0*an,.10+.55*(1-v)+0*an,Z0+.12+.42*(1-v)+0*an],-1); d=np.stack([np.sin(an)*np.ones_like(v),np.cos(an)*np.interp(v,[0,1],[.85,.55])*np.ones_like(an),(-.05-.95*v)*np.ones_like(an)],-1); WC=on(o.reshape(-1,3),d.reshape(-1,3)).reshape(24,33,3)+unit(d)*.045; b.sheet('waistcoat',WC,.05,bw,1.4,np.stack(np.broadcast_arrays((an+.95)/1.9,v),-1))
for i in range(6): p=WC[3+i*3,16]; b.ball('silver',p+unit(A(0,.8,-.4))*.025,.042,14,8,bw,1.2,sq=(1,.7,1))
c0,c1=WC[12,17],WC[14,28]; ch=path([c0,(c0+c1)/2+A(.02,.05,-.20),c1],26); [b.ball('silver',p+A(0,.03,-.01),.026,8,6,bw,.7,sq=(1,.8,1.3)) for p in ch]
# ---- collar and tabs
i0=30; T=unit(q[i0+1]-q[i0-1]); u_=A(1,0,0); v_=np.cross(T,u_); a=np.linspace(0,2*pi,49); cr=.225; b.sheet('linen',np.stack([q[i0]+T*h+(u_*np.cos(a)[:,None]*r_+v_*np.sin(a)[:,None]*r_*1.1) for r_,h in((cr,-.13),(cr+.018,-.12),(cr+.022,0),(cr+.018,.12),(cr,.13))]),.025,nw,1.5,np.stack(np.broadcast_arrays(np.linspace(0,1,5)[:,None],a[None]/(2*pi)),-1)); fr_=v_ if v_[1]>0 else -v_
b.chain('tabs',[tuple(q[i0]+fr_*.24),tuple(q[i0]+fr_*.30+A(0,.02,-.30)),tuple(q[i0]+fr_*.32+A(0,.02,-.62))],'neck_02'); w=b.along('tabs')
for sx in(-1,1): t_=np.linspace(0,1,9); b.sheet('linen',np.stack([[q[i0]+fr_*(.245+.07*h)+A(sx*(.035+.05*h)+x*(.06+.045*h),.012*math.sin(x*3+h*4),-.62*h-.02) for x in np.linspace(-1,1,6)] for h in t_]),.022,w,1.6,np.stack(np.broadcast_arrays(np.linspace(0,1,6)[None],t_[:,None]),-1))
# ---- the head: flat, long, severe; a white brow, a black cap that runs out into two quills
def headf(x,y,z): a=np.abs(x); d=ell(x,y,z,(0,1.52,Z0+3.05),(.205,.40,.205)); d=smin(d,rc(x,y,z,(0,1.62,Z0+3.04),(0,2.02,Z0+3.00),.165,.105),.10); d=smin(d,rc(a,y,z,(.115,1.40,Z0+3.17),(.10,1.86,Z0+3.13),.055,.035),.05); return smax(d,-ell(a,y,z,(.225,1.70,Z0+3.07),(.09,.125,.095)),.04)
b.sculpt('head',lambda x,y,z:headf(x,y,z)+.004*noise(x,y,z,14.,3),(-.4,.95,Z0+2.7),(.4,2.2,Z0+3.42),.0165,14000,False,w='head',dens=2.6)
for sx,s_ in((1,'R'),(-1,'L')):
    c=A(sx*.148,1.705,Z0+3.075); ax=unit(A(sx*.93,.36,.05)); b.bone('eye_'+s_,tuple(c),tuple(c+ax*.1),'head'); b.ball('eye',c,.098,28,18,'eye_'+s_,3.4,ax=ax)
    for nm_,sg in(('lidu_',1),('lidd_',-1)): b.bone(nm_+s_,tuple(c),tuple(c+A(0,.1,0)),'head'); th=np.linspace(-1.5,1.5,19)[None]; ph=np.linspace(.66,1.55,8)[:,None]; f_=unit(np.cross(A(0,0,1),ax)); uu=np.cross(ax,f_); b.sheet('head',c+(ax*(np.cos(ph)*np.ones_like(th))[...,None]+(f_*np.sin(th)[...,None]+uu*(sg*np.cos(th))[...,None])*np.sin(ph)[...,None])*.111,.012,nm_+s_,2.2)
    K=[(sx*.05,1.20,Z0+3.16),(sx*.08,.75,Z0+3.14),(sx*.11,.30,Z0+2.98),(sx*.13,-.12,Z0+2.72)]; b.chain('quill_'+s_,K,'head'); w=b.along('quill_'+s_); Q=path(K,30); g=np.linspace(0,1,30); wd=np.interp(g,[0,.15,.6,1],[.02,.06,.075,.004]); X=np.stack([[p+A(x*w_,0,.012*math.cos(x*1.5)) for x in(-1,-.5,0,.5,1)] for p,w_ in zip(Q,wd)]); b.sheet('quillb',X,.012,w,1.8,np.stack(np.broadcast_arrays(np.linspace(0,1,5)[None],g[:,None]),-1))
# ---- the beak: silver, a fish knife over a plain lower blade, a shoulder and a notch, scrolls on it
b.bone('jaw',(0,1.86,Z0+2.93),(0,3.3,Z0+2.86),'head'); BY=np.linspace(0,1,46); BL=1.72
def blade(sg,part,par,prof,wprof,z1,dens):
    u=np.linspace(-1,1,13); rows=[]
    for k in BY: h=np.interp(k,*prof); w_=np.interp(k,*wprof); rows.append([A(x*w_,1.92+BL*k,Z0+3.005+z1*k+sg*(.004+h*(1-abs(x)**2.2)**.8)-sg*.0) for x in u])
    top=np.array(rows); bot=top.copy(); bot[:,:,2]=(Z0+3.005+z1*BY)[:,None]+sg*.002; P=np.concatenate([top,bot[:,::-1]],1); b.sheet(part,P,.006,par,dens,np.stack(np.broadcast_arrays(np.concatenate([(u+1)/2,(u[::-1]+1)/2+2])[None],BY[:,None]),-1))
blade(1,'silver_k','head',([0,.10,.20,.23,.30,.5,.8,1],[.105,.100,.085,.125,.115,.085,.045,.004]),([0,.2,.24,.45,.8,1],[.105,.085,.105,.085,.045,.004]),-.03,3.2); blade(-1,'silver_k','jaw',([0,.2,.5,.8,1],[.070,.060,.048,.030,.004]),([0,.2,.5,.8,1],[.098,.080,.062,.036,.004]),-.03,2.6)
b.sheet('gum',np.stack([[A(x*(.075-.02*k),1.80+.95*k,Z0+2.985-.03*k) for x in(-1,0,1)] for k in np.linspace(0,1,9)]),.015,'jaw',1.6)
# ---- pince-nez, and the ribbon
b.bone('nez',(0,2.02,Z0+3.12),(0,2.02,Z0+3.4),'head'); a=np.linspace(0,2*pi,41)
for sx in(-1,1): c=A(sx*.165,2.06,Z0+3.14); u_=unit(A(1,-.30*sx,0)); b.tube('gold',c+u_*(np.cos(a)*.118)[:,None]+A(0,0,1)*(np.sin(a)*.108)[:,None],.0125,8,'nez',1.6); rs=np.linspace(.80,1,5)[:,None]; b.sheet('lens',c+(u_*(np.cos(a)[None]*rs*.115)[...,None]+A(0,0,1)*(np.sin(a)[None]*rs*.105)[...,None]+A(0,1,0)*(.02*(1-rs*rs)*np.ones_like(a)[None])[...,None]),.005,'nez',1.4,np.stack(np.broadcast_arrays(a[None]/(2*pi),rs),-1))
b.tube('gold',path([A(-.055,2.05,Z0+3.15),A(0,2.03,Z0+3.215),A(.055,2.05,Z0+3.15)],12),.0125,8,'nez',1.6); K=[(.28,2.03,Z0+3.12),(.36,1.92,Z0+2.45),(.34,1.72,Z0+1.75),(.30,1.30,Z0+1.05)]; b.chain('ribbon',K,'nez'); Q=path(K,50); s_=A(0,1,0); b.sheet('ribbon',Q[:,None]+s_*(np.linspace(-1,1,3)[None,:,None]*.020),.006,b.along('ribbon'),1.2)
# ---- legs of iron. A thigh in a grey stocking, a moulding at the heel, fluted below; gaiters with buttons; long toes
n0=len(b.parts); LP=[(.34,.12,Z0-.35),(.40,.52,Z0-1.05),(.42,-.22,2.10),(.42,.06,.20)]; b.chain('leg_R',LP,'root'); w=b.along('leg_R'); K0,K1,K2,K3=[A(*p) for p in LP]; Q=path([K0,(K0+K1)/2+A(0,.05,0),K1],20); b.tube('down',Q,np.interp(np.linspace(0,1,20),[0,.5,1],[.36,.27,.17]),20,w,1.)
def lathe(part,p,q_,prof,wt,dens=1.4,n=41,fl=0,fd=.0):
    d=q_-p; L_=np.linalg.norm(d); d=d/L_; u=unit(np.cross(d,A(0,1,.1))); v=np.cross(d,u); a=np.linspace(0,2*pi,n); f=1-fd*np.abs(np.sin(a*fl/2))**.7 if fl else 1+0*a; b.sheet(part,np.stack([p+d*h*L_+(u*(np.cos(a)*f)[:,None]+v*(np.sin(a)*f)[:,None])*r for r,h in prof]),.02,wt,dens,np.stack(np.broadcast_arrays(np.linspace(0,1,len(prof))[:,None],a[None]/(2*pi)),-1))
lathe('iron',K1,K2,[(.10,-.03),(.165,.0),(.175,.03),(.13,.05),(.115,.07),(.15,.085),(.15,.10),(.105,.12)],'leg_R_01'); lathe('iron',K1,K2,[(.105,.12),(.100,.35),(.092,.6),(.090,.90)],'leg_R_01',1.4,73,12,.18); lathe('iron',K1,K2,[(.09,.89),(.13,.905),(.135,.92),(.10,.935),(.16,.95),(.185,.975),(.19,1.0)],'leg_R_01'); b.ball('iron',K2,.185,24,14,'leg_R_02',1.3)
lathe('iron',K2,K3,[(.18,.0),(.165,.04),(.10,.06),(.14,.072),(.14,.085),(.095,.10)],'leg_R_02'); lathe('iron',K2,K3,[(.098,.10),(.092,.4),(.088,.72)],'leg_R_02',1.4,73,12,.18); lathe('gaiter',K2,K3,[(.085,.700),(.125,.705),(.132,.72),(.128,.80),(.145,.90),(.18,.97),(.19,1.0)],'leg_R_02',1.5)
for i in range(6): h=.735+.044*i; p=K2+(K3-K2)*h+A(.142+.03*(i/5)**2,0,0); b.ball('silver',p,.022,10,7,'leg_R_02',1.)
b.bone('foot_R',tuple(K3),tuple(K3+A(0,.4,-.12)),'leg_R_02')
for e,L_ in((0.,1.05),(.52,.90),(-.55,.92),(math.pi+.12,.72)):
    d=A(math.sin(e),math.cos(e),0); Qt=path([K3+A(0,0,-.02),K3+d*.18+A(0,0,.02),K3+d*.55*L_+A(0,0,-.10),K3+d*L_+A(0,0,-.15)],22); g=np.linspace(0,1,22); b.tube('toe',Qt,np.interp(g,[0,.2,1],[.12,.082,.050])*(1+.10*np.abs(np.sin(g*22))),14,'foot_R',1.4); e_=Qt[-1]; b.spike('claw',e_-d*.03,e_+d*.24+A(0,0,-.055),.046,(0,0,.05),10,6,'foot_R',dens=1.3)
mirror_bones(b); b.mirror(n0)
# ---- the plate, under the left wing, with what people have given
PC=A(-.92,.20,Z0-.32); b.bone('plate',tuple(PC),tuple(PC+A(0,0,.3)),'body_00'); ax=unit(A(-.80,.25,.55)); u_=unit(np.cross(A(0,1,0),ax)); v_=np.cross(ax,u_); a=np.linspace(0,2*pi,61); b.sheet('brass',np.stack([PC+ax*h+(u_*np.cos(a)[:,None]+v_*np.sin(a)[:,None])*r_ for r_,h in((.01,.0),(.28,.0),(.33,.02),(.37,.09),(.42,.115),(.50,.12),(.515,.105),(.50,.09))]),.018,'plate',1.7,np.stack(np.broadcast_arrays(np.linspace(0,1,8)[:,None],a[None]/(2*pi)),-1)); b.sheet('baize',np.stack([PC+ax*.014+(u_*np.cos(a)[:,None]+v_*np.sin(a)[:,None])*r_ for r_ in(.01,.15,.285)]),.008,'plate',1.2)
for i in range(13): e=i*2.4; r_=.24*math.sqrt((i+.5)/13); p=PC+ax*(.032+.012*(i%3))+(u_*math.cos(e)+v_*math.sin(e))*r_; b.ball('silver' if i%3 else 'brass',p,.048,14,6,'plate',1.,ax=unit(ax+rr.normal(size=3)*.25),sq=(1,1,1)) if i%4==0 else b.sheet('silver' if i%3 else 'brass',np.stack([p+(u_*np.cos(a[::3])[:,None]+v_*np.sin(a[::3])[:,None])*g for g in(.006,.05,.056)]),.014,'plate',1.1)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.8,3); med=fbm(P,2.8,5); fine=fbm(P,14,7,4); n=len(P); em=np.zeros(n,F); tr=np.zeros(n,F); up=T.n[:,2]
    fl=ridged(P*A(3,1,3).astype(F),7.,9,3); c=mix(np.broadcast_to(hx('8e9298'),(n,3)),hx('d4d6d6'),np.clip(.45+.6*med+.4*fl,0,1)); c=lay(c,'4a525c',ss(-.45,.05,up+.35*med)*ss(1.3,.8,P[:,1])*.92); h=.010*fl+.003*fine; ro=np.full(n,.9,F); tr[:]=.15
    # the neck: white-grey, two broken black lines down the front like a hymn that has been rubbed out
    q=T.is_('neck'); an=t*2*pi; k=mix(np.broadcast_to(hx('dcdad2'),c.shape),hx('a4a6aa'),np.clip(.35+.6*med+.3*fl,0,1)); fx=P[:,0]; st_=ss(.030,.014,np.abs(np.abs(fx)-.055-.02*np.sin(P[:,2]*3)))*(T.n[:,1]*np.sign(P[:,1]-.0)>-.2)*(np.sin(P[:,2]*19+3*med)>-.15); front=T.n[:,1]>.1; k=lay(k,'14141a',st_*front*.95); c[q]=k[q]; h=np.where(q,.012*ridged(P*A(6,6,1.6).astype(F),3.,11,3)+.002*fine,h)
    q=T.is_('plume'); k=mix(np.broadcast_to(hx('e4e2da'),c.shape),hx('9a9ca2'),ss(.0,.5,t)*.5); k=lay(k,'14141a',ss(.55,.30,s)*ss(.25,.8,t)*(cell(P,2.2,13)[2]>.35)*.9); c[q]=k[q]; h=np.where(q,.004*np.sin(s*40),h); tr=np.where(q,.5,tr)
    # coat: feather by feather, slate, bloom on it, a darker edge, and a few that have been let in later
    x=np.abs(s-.5)*2; barb=np.sin((t*3.2+x*1.3)*62); rib=ss(.10,.02,x); sp=fbm(P*A(1,1,1).astype(F),.9,15); q=T.is_('coat'); k=mix(np.broadcast_to(hx('4c545e'),c.shape),hx('8a939c'),np.clip(.42+.8*sp+.4*med,0,1)); k=lay(k,'23282e',ss(.72,1.,np.maximum(x,t))*.65); k=lay(k,'b4bcc2',ss(.30,.75,barb*.3+med)*.35); k=lay(k,'c8ccca',rib*.6); c[q]=k[q]; h=np.where(q,.0035*barb+.012*rib+.006*x,h); ro=np.where(q,.66+.1*fine,ro); tr=np.where(q,.15,tr); q=T.is_('quill')|T.is_('quillb'); k=mix(np.broadcast_to(hx('15171c'),c.shape),hx('343c48'),np.clip(.4+.8*sp+.3*barb,0,1)); k=lay(k,'5a6a80',ss(.4,.9,up+.4*med)*.35); k=lay(k,'8a8c8e',rib*.5); c[q]=k[q]; h=np.where(q,.0035*barb+.012*rib,h); ro=np.where(q,.42,ro); tr=np.where(q,.08,tr)
    q=T.is_('waistcoat'); k=mix(np.broadcast_to(hx('1a1a20'),c.shape),hx('34323c'),np.clip(.4+.6*med,0,1)); g1=(s*9)%1; g2=(t*9)%1; cr_=((np.abs(g1-.5)<.055)&(np.abs(g2-.5)<.30))|((np.abs(g2-.38)<.055)&(np.abs(g1-.5)<.19)); k=lay(k,'6a5a78',cr_*.75); k=lay(k,'08080a',ss(.012,.004,np.abs(s-.5))*.9); c[q]=k[q]; h=np.where(q,.004*cr_-.008*ss(.012,.004,np.abs(s-.5))+.0012*np.sin(s*900)*np.sin(t*800),h); ro=np.where(q,np.where(cr_,.35,.75),ro); tr=np.where(q,0,tr)
    q=T.is_('linen'); c[q]=mix(np.broadcast_to(hx('f2efe6'),c.shape),hx('d0ccc0'),np.clip(.2+.6*med,0,1))[q]; h=np.where(q,.001*np.sin(P[:,2]*500)+.003*med,h); ro=np.where(q,.6,ro); tr=np.where(q,.35,tr)
    # head: white face, black cap from the eye back, lead-blue about the eye
    q=T.is_('head'); y,z=P[:,1],P[:,2]-Z0; k=mix(np.broadcast_to(hx('e2dfd6'),c.shape),hx('b0b0b2'),np.clip(.3+.7*med+.3*fl,0,1)); cap=ss(3.135,3.165,z-.05*(1.7-y)*0+.018*med)*ss(1.98,1.80,y); k=lay(k,'101116',cap*.97); k=lay(k,'5a6c7c',ss(.17,.12,np.sqrt((y-1.72)**2+(z-3.07)**2))*ss(.09,.12,np.abs(P[:,0]))*.8); k=lay(k,'c89a3a',ss(.045,.02,np.abs(z-3.035+.03*(y-1.9)))*ss(1.76,1.9,y)*.75); c[q]=k[q]; h=np.where(q,.005*ridged(P*A(9,2.2,9).astype(F),3.,17,3)+.001*fine,h); ro=np.where(q,.72,ro); tr=np.where(q,.15,tr); c,h,ro=eyepaint(T,c,h,ro,'eye','e0a81c',.12,False,'d8c890'); q=T.is_('eye'); tr=np.where(q,0,tr); em=np.where(q,.05*ss(.36,.30,s),em)
    # the knife: plate silver, bright on the edge, black in the engraving
    q=T.is_('silver_k'); side=s>1.5; xx=(s-2*side)*2-1; k=mix(np.broadcast_to(hx('8a8e94'),c.shape),hx('cfd3d4'),np.clip(.5+.7*med,0,1)); yy=t; ph=yy*26; sc1=np.abs(xx-.42*np.sin(ph)); vine=ss(.17,.09,sc1); lf=np.zeros(n,F)
    for j in range(9): cy=.26+.068*j; cx=.40*(-1)**j; r_=np.hypot((yy-cy)*10.,(xx-cx)*.9); a_=np.arctan2(xx-cx,(yy-cy)*10.); lf=np.maximum(lf,ss(.42,.36,r_*(1+.30*np.cos(a_*5)))*ss(.10,.15,r_)); 
    eng=np.maximum(vine*ss(.24,.28,yy)*ss(.90,.80,yy),lf); eng=np.maximum(eng,ss(.012,.004,np.abs(np.abs(xx)-.88))*ss(.22,.26,yy)); eng=eng*(~side); mon=words(xx,yy,'ST. J.',-.55,.05,.55,.17,3)*(~side); eng=np.maximum(eng,mon); k=lay(k,'1c1c20',eng*.85); k=lay(k,'4a4034',ss(.4,.9,fbm(P,3.6,19))*.3); c[q]=k[q]; h=np.where(q,-.006*eng+.0004*fine,h); ro=np.where(q,.13+.35*ss(.3,.8,fbm(P,3.6,19))+.2*eng,ro); tr=np.where(q,0,tr); q=T.is_('gum'); c[q]=hx('a85a5a'); ro=np.where(q,.15,ro)
    q=T.is_('silver'); c[q]=mix(np.broadcast_to(hx('8e9296'),c.shape),hx('dcdedf'),np.clip(.5+med,0,1))[q]; ro=np.where(q,.16,ro); h=np.where(q,0,h); tr=np.where(q,0,tr); q=T.is_('brass')|T.is_('gold'); c[q]=mix(np.broadcast_to(hx('8a5f1e'),c.shape),hx('e2b85e'),np.clip(.5+.8*med,0,1))[q]; tx=np.zeros(n,F); q2=T.is_('brass')
    if q2.any(): tx=np.maximum(words((t*2.2)%1,s,'FOR THE ROOF',.05,.72,.95,.86,3)*(s>.6)*(s<.9),0)*q2
    c[q]=lay(c,'3a2408',tx*.85)[q]; h=np.where(q,-.004*tx+.0006*fine,h); ro=np.where(q,.20+.10*fine,ro); tr=np.where(q,0,tr); q=T.is_('baize'); c[q]=hx('1f4a30'); ro=np.where(q,.95,ro); q=T.is_('ribbon'); c[q]=hx('0c0c10'); ro=np.where(q,.45,ro); h=np.where(q,.0015*np.sin(t*500),h); q=T.is_('lens'); c[q]=hx('b4ccd4'); ro=np.where(q,.03,ro); h=np.where(q,0,h); tr=np.where(q,1.,tr); em=np.where(q,.02,em)
    # iron: black paint, many coats, chipped to rust at the mouldings; the water line
    q=T.is_('iron'); ic,ih,ir=ironpaint(T,2.2,21,'2a2624','7a4426','101416'); wl=ss(1.0,.75,P[:,2]+.06*med); ic=lay(ic,'3c4a34',wl*.55); c[q]=ic[q]; h=np.where(q,ih*.6,h); ro=np.where(q,ir*.8,ro); tr=np.where(q,0,tr); q=T.is_('gaiter'); k=mix(np.broadcast_to(hx('3a3c40'),c.shape),hx('5a5c5e'),np.clip(.4+med,0,1)); k=lay(k,'4a5038',ss(.6,.2,P[:,2])*.5); c[q]=k[q]; h=np.where(q,.002*np.sin(t*900)*np.sin(s*300)+.006*med,h); ro=np.where(q,.9,ro); q=T.is_('toe'); d1,d2,ci=cell(P*A(1,1,1).astype(F),16,23); k=mix(np.broadcast_to(hx('3a3a2e'),c.shape),hx('7a765a'),np.clip(.4+.8*med+.3*(ci-.5),0,1)); k=lay(k,'14140f',ss(.12,.02,d2-d1)*.7); c[q]=k[q]; h=np.where(q,.010*ss(.0,.2,d2-d1),h); ro=np.where(q,.5,ro); tr=np.where(q,.05,tr); c,h,ro=clawpaint(T,'claw',c,h,ro)
    return c,h,ro,em,tr
run(b,paint,[((9.5,12.5,5.0),(0,.2,4.1),42),((2.2,4.2,8.9),(0,2.3,7.7),36),((-9.,-5.5,6.2),(0,-.5,4.2),46),((-3.4,3.0,5.8),(-.3,.3,4.7),40)],ao=.8,bump=.7)
