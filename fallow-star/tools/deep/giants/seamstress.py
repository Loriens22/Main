"""The Seamstress, ten units across (about fifty metres): a spider made up out of the workbox. The body is a pincushion, a satin tomato with the strawberry still on its string and some sixty pins in it, a few of them left threaded. A front of black velvet sewn over with jet, and a lace collar. Eight eyes, and no two buttons alike. Where jaws would be she keeps the pinking shears. Legs of cotton reels and turned beech, and on the end of each a silver thimble; one arm has the needle, the other the reel it is threaded from."""
from giantkit import *
b=Beast('seamstress'); rr=np.random.default_rng(23); Z0=2.95; b.bone('root',(0,-.2,Z0),(0,.8,Z0)); b.bone('head',(0,.95,Z0+.05),(0,1.75,Z0+.05),'root'); b.bone('abd',(0,-.62,Z0+.05),(0,-2.4,Z0+.55),'root')
def fr(ax): ax=unit(A(*ax)); u=unit(np.cross(A(0,0,1) if abs(ax[2])<.92 else A(0,1,0),ax)); return ax,u,np.cross(ax,u)
def lat(part,c,ax,prof,w,dens=1.,n=41,th=.02,tw=1.):
    ax,u,v=fr(ax); c=A(*c); a=np.linspace(0,2*pi,n); return b.sheet(part,np.stack([c+ax*h_+(u*np.cos(a)[:,None]+v*np.sin(a)[:,None])*r for r,h_ in prof]),th,w,dens,np.stack(np.broadcast_arrays(np.linspace(0,1,len(prof))[:,None],a[None]/(2*pi)*tw),-1))
# ---- the cushion: eight lobes, drawn in by green thread, a calyx on top
AX,AU,AV=fr((0,-.42,.91)); AC=A(0,-2.35,Z0+.42)
def cush(x,y,z):
    q=np.stack([x-AC[0],y-AC[1],z-AC[2]],-1); h=q@AX; e=np.arctan2(q@AV,q@AU); r=np.hypot(q@AU,q@AV); g=np.abs(np.cos(e*4)); k=1-.115*np.exp(-(g/.20)**2)-.02*(1-g); d=ell(r,h,0*h,(0,0,0),(1.86,1.42,9.))
    return np.hypot(r/k/1.86,h/1.42)*1.5-1.5+.34*np.exp(-(r/.34)**2)*(np.abs(h)>.6)+.02*noise(x,y,z,1.6,3)
b.sculpt('satin',cush,(-2.1,-4.5,Z0-1.4),(2.1,-.3,Z0+2.3),.045,30000,False,w='abd',dens=1.05,st=lambda v:np.stack([((np.arctan2((v-AC)@AV,(v-AC)@AU)*8/(2*pi)+.5)%1),(v-AC)@AX/1.42*.5+.5],-1))
def on(d): # where a ray from the middle leaves the cushion
    d=unit(d); lo,hi=np.zeros(len(d)),np.full(len(d),3.)
    for _ in range(34): m=(lo+hi)/2; p=AC+d*m[:,None]; i=cush(p[:,0],p[:,1],p[:,2])<0; lo=np.where(i,m,lo); hi=np.where(i,hi,m)
    return AC+d*lo[:,None]
for i in range(8): # the thread that draws it in
    e=(i+.5)*pi/4; t=np.linspace(.10,2.72,44); D=AX*np.cos(t)[:,None]+(AU*math.cos(e)+AV*math.sin(e))*np.sin(t)[:,None]; b.tube('green',on(D)+D*.02,.026,7,'abd',.8)
for i in range(7): # calyx
    e=2*pi*i/7+.2; o=AU*math.cos(e)+AV*math.sin(e); s_=-AU*math.sin(e)+AV*math.cos(e); t=np.linspace(0,1,14); u=np.linspace(-1,1,9); wd=np.interp(t,[0,.2,.5,.8,1],[.10,.26,.30,.15,.01]); L_=.95+.2*rr.uniform(); P=np.stack([[AX*0+o*(.05+L_*k)+s_*x*w_ for x in u] for k,w_ in zip(t,wd)]); D=P+AX*1.05; Q=on(D.reshape(-1,3)).reshape(P.shape); b.sheet('leaf',Q+AX*(.05+.06*np.abs(u)[None]*np.sin(t*pi)[:,None]+.20*t[:,None]**3)[...,None],.035,'abd',1.4,np.stack(np.broadcast_arrays(np.abs(u)[None],t[:,None]),-1))
b.tube('green',path([on(AX[None])[0]-AX*.1,on(AX[None])[0]+AX*.30+A(.05,0,0),on(AX[None])[0]+AX*.42+A(.22,-.1,0),on(AX[None])[0]+AX*.25+A(.30,-.12,0),on(AX[None])[0]+AX*.06+A(.10,-.05,0)],20),.045,8,'abd',.8)
# ---- the pins: glass heads, some long, a few still threaded, three safety pins, a hat pin
k=0; D=[]
for i in range(400): 
    d=unit(rr.normal(size=3)); h=d@AX
    if h<-.35 or h>.93 or d[1]>.62 and d[2]<.35 or min([1-d@q for q in D]+[1])<.012: continue
    D.append(d)
    if len(D)>=62: break
D=np.array(D); O=on(D)
for i,(d,o) in enumerate(zip(D,O)):
    d=unit(d+rr.normal(size=3)*.22); L_=rr.uniform(.35,.95) if i%9 else 1.7; e=o+d*L_; r=.075+.05*rr.uniform() if i%9 else .17; b.tube('steel',np.stack([o-d*.15,o+d*L_*.5+rr.normal(size=3)*.02,e]),.019 if i%9 else .028,6,'abd',.5)
    if i%9==0: b.ball('pearl',e,r,16,10,'abd',1.2,ax=d)
    elif i%5==0: b.ball('flat',e,r*1.35,16,8,'abd',1.,ax=d,sq=(1,1,1)) if i%2 else b.ball(f'g{i%6}',e,r*1.2,14,9,'abd',1.,ax=d)
    else: b.ball(f'g{i%6}',e,r,14,9,'abd',1.,ax=d)
for i in(3,17,31,44): # needles left threaded, the ends trailing
    d,o=unit(D[i]+A(.3,-.2,.1)),O[i]+A(.12,.05,.03); e=o+d*1.0; b.tube('steel',np.stack([o-d*.1,o+d*.5,e]),np.array([.030,.026,.034]),7,'abd',.6); s_=unit(np.cross(d,A(0,0,1))); q=path([e-d*.08+s_*.02,e+s_*.30-d*.02,e+s_*.55-d*.45,e+s_*.62-d*.95,e+s_*.95-d*1.15,e+s_*1.2-d*1.0],36); b.tube(('red','blue','red','gold_')[i%4],q,.016,6,'abd',.6)
for i,(e,h) in enumerate(((.9,.35),(2.6,.55),(4.0,.15))): # safety pins
    d=unit(AX*h+(AU*math.cos(e)+AV*math.sin(e))); o=on(d[None])[0]+d*.05; s_=unit(np.cross(d,AX)); f_=np.cross(s_,d); a=np.linspace(0,2*pi,18); loop=[o+f_*.62+(f_*np.sin(q)*.09+d*(.09*np.cos(q)+.0)) for q in a[:15]]; b.tube('steel',path([o-f_*.55+d*.14,o+d*.17,o+f_*.60+d*.10],10),.022,6,'abd',.6); b.tube('steel',np.array(loop),.022,6,'abd',.6); b.tube('steel',path([o+f_*.60-d*.06,o-d*.10,o-f_*.55-d*.02],10),.020,6,'abd',.6); b.ball('steel',o-f_*.62+d*.06,.14,14,8,'abd',.8,sq=(1,1,1),ax=f_)
# ---- the strawberry, for keeping them sharp, on its cord
E0=on(unit(A(0,-1,-.45))[None])[0]; EM=[tuple(E0),tuple(E0+A(0,-.35,-.18)),tuple(E0+A(0,-.52,-.62)),tuple(E0+A(0,-.55,-1.12))]; b.chain('emery',EM,'abd'); ew=b.along('emery'); q=path(EM[:3]+[tuple(A(*EM[3])+A(0,0,.42))],24); b.tube('green',q,.032,8,ew,.8); sc=A(*EM[3]); 
b.sculpt('straw',lambda x,y,z:np.hypot(np.hypot(x-sc[0],y-sc[1])/np.interp(z-sc[2],[-.52,-.35,0,.30,.42],[.04,.22,.42,.46,.30]),0*z)*.42-.42+.0*z,(-.6,sc[1]-.6,sc[2]-.55),(.6,sc[1]+.6,sc[2]+.42),.030,3600,False,w='emery_02',dens=1.4)
for i in range(6): e=2*pi*i/6; o=A(math.cos(e),math.sin(e),0); t=np.linspace(0,1,9); u=np.linspace(-1,1,7); s_=A(-o[1],o[0],0); b.sheet('leaf',np.stack([[sc+A(0,0,.43)+o*(.04+.52*k)+s_*x*np.interp(k,[0,.3,.7,1],[.05,.15,.11,.01])+A(0,0,.05-.30*k*k) for x in u] for k in t]),.03,'emery_02',1.3,np.stack(np.broadcast_arrays(np.abs(u)[None],t[:,None]),-1))
# ---- the front: black velvet on a carapace, a waist, and a face
def front(x,y,z):
    a=np.abs(x); d=ell(x,y,z,(0,.10,Z0),(1.02,1.02,.66)); d=smin(d,ell(x,y,z,(0,1.05,Z0+.20),(.86,.66,.72)),.22); d=smin(d,ell(a,y,z,(.30,1.40,Z0-.30),(.26,.32,.24)),.16); d=smin(d,rc(x,y,z,(0,-.55,Z0),(0,-1.05,Z0+.10),.30,.26),.18); d=d-.05*np.exp(-((a-.12-.55*np.clip(.4-y,0,1))/.07)**2)*(z>Z0)*0; d=d+.045*np.exp(-(a/.05)**2)*ss(.5,-.4,y)*(z>Z0+.2)
    for y0 in(.72,.28,-.18,-.62): d=smin(d,ell(a,y,z,(.88,y0*.95,Z0-.20),(.27,.24,.26)),.10)
    return d
b.sculpt('velvet',lambda x,y,z:front(x,y,z)+.012*noise(x,y,z,5.,3),(-1.4,-1.4,Z0-.85),(1.4,2.0,Z0+1.1),.032,26000,False,w=lambda v:{'head':ss(.60,1.0,v[:,1]),'root':1-ss(.60,1.0,v[:,1])},dens=1.25)
def surf(d,o): # from a point inside, outwards
    d=unit(d); lo,hi=np.zeros(len(d)),np.full(len(d),1.9)
    for _ in range(30): m=(lo+hi)/2; p=o+d*m[:,None]; i=front(p[:,0],p[:,1],p[:,2])<0; lo=np.where(i,m,lo); hi=np.where(i,hi,m)
    return o+d*lo[:,None]
OC=A(0,.10,Z0) # jet: a spray of beads up the back, and rows round the edge
for i in range(16):
    for sx in(-1,1):
        for j in range(3): e=.18+.062*i; d=A(sx*(.10+.55*math.sin(i*.42+j*.35)*(.3+.05*i)),.95-.135*i-.05*j,.75+.02*j); p=surf(d[None],OC)[0]; b.ball('jet',p,.030+.012*(j==1),9,6,'root',.7)
for i in range(46): e=-2.6+5.2*i/45; d=A(math.sin(e)*1.,-math.cos(e)*-1.*.9,.10+.05*math.sin(i*2.1)); p=surf(d[None],OC)[0]; b.ball('jet',p,.036,9,6,'root' if p[1]<.8 else 'head',.7)
for i in range(520): # nap, long enough to feel a draught with
    d=unit(rr.normal(size=3)*A(1,1,.8)+A(0,0,.25)); p=surf(d[None],OC)[0]; hd='root' if p[1]<.8 else 'head'
    if p[1]>1.5: continue
    b.spike('hair',p-d*.02,p+unit(d+A(0,-.55,.1)+rr.normal(size=3)*.2)*rr.uniform(.16,.36),.011,(0,0,.03),4,3,hd,dens=.35)
a=np.linspace(-2.75,2.75,161)[None]; v=np.linspace(0,1,12)[:,None]; sc_=np.abs(np.sin(a*8.5)); R_=.62+(.50+.10*sc_)*v; X=R_*np.sin(a); Y=.72+.02*0*a-(.10+.10*np.cos(a))*v+0*a; ZZ=Z0+.12+R_*np.cos(a)*.80*(1+.0*v)+.05*np.sin(a*17)*v; b.sheet('lace',np.stack([X*1.02,Y-.16*v,ZZ-.10*v],-1),.016,'root',2.0,np.stack(np.broadcast_arrays((a+2.75)/5.5,v),-1))
# ---- eyes. A coat button, a shirt button, brass off a uniform, mother of pearl, a leather football, a duffel toggle's cousin, glass, and one covered in tartan
def button(i,part,c,ax,r,holes,rim=.16,dome_=.0,thr='white'):
    ax,u,v=fr(ax); c=A(*c); nm=f'eye{i}'; b.bone(nm,tuple(c-ax*r*.5),tuple(c),'head'); t=r*.22
    lat(part,c,ax,[(.02,-t),(r*.8,-t),(r*.97,-t*.7),(r,0),(r*.96,t*.55),(r*(1-rim*.5),t*.75),(r*(1-rim),t*.45),(r*(1-rim)*.7,t*(.25+dome_*.8)),(r*.3,t*(.2+dome_*1.5)),(.01,t*(.2+dome_*1.7))],nm,1.7,49,.02)
    H=[(u*math.cos(e)+v*math.sin(e))*r*.24 for e in (np.arange(holes)*2*pi/max(1,holes)+(.6 if holes==4 else .2+i))]
    for h_ in H: b.ball('hole',c+h_+ax*t*.32,r*.095,12,6,nm,.7,sq=(1,1,1),ax=ax)
    for j in range(holes//2):
        p,q=H[j],H[j+holes//2]
        for g in(-1,0,1): w_=np.cross(ax,unit(q-p))*g*r*.045; b.tube(thr,path([c+p+w_+ax*t*.2,c+p*.7+q*.0+w_+ax*(t*.62+.012),c+(p+q)/2+w_+ax*(t*.72+.02+.01*j),c+q*.7+w_+ax*(t*.62+.012),c+q+w_+ax*t*.2],9),r*.032,6,nm,.6)
    if holes: b.tube(thr,np.stack([c-ax*(t+.02),c-ax*(t+.20)]),r*.16,8,'head',.6)
HC=A(0,.95,Z0+.16); BT=[('bone',(.42,.90,.10),.40,4,.18,0,'red'),('pearl',(-.46,.88,.06),.345,2,.12,0,'black'),('brass',(.90,.30,.34),.27,0,.14,.9,'red'),('horn',(-.88,.34,.36),.30,4,.22,0,'white'),('football',(.32,.52,.80),.255,0,.05,1.2,'red'),('green_b',(-.30,.58,.76),.225,4,.16,0,'white'),('glassb',(.92,-.25,.42),.20,2,.12,0,'white'),('tartan',(-.92,-.22,.42),.245,0,.06,1.1,'red')]; BT=[(a_,surf(A(*d_)[None],HC)[0]+unit(A(*d_))*(.05+.10*r_),d_,r_,*z_) for a_,d_,r_,*z_ in BT]
for i,q in enumerate(BT): button(i,*q)
# ---- the pinking shears, hung at the screw. Each blade goes with the bow on the other side
PV=A(0,1.62,Z0-.42); DN=unit(A(0,.93,-.36)); SD=A(1,0,0); UPN=np.cross(SD,DN)
for sx,s_ in((1,'R'),(-1,'L')):
    nm='jaw_'+s_; b.bone(nm,tuple(PV),tuple(PV+DN*1.2),'head'); t=np.linspace(0,1,89); L_=2.15; zg=.062*(np.abs((t*22)%1-.5)*4-1)*ss(.06,.10,t)*ss(1.0,.93,t); wo=np.interp(t,[0,.12,.6,1],[.17,.30,.22,.015]); u=np.linspace(0,1,9)
    OP=rot(UPN,-sx*.24); P=np.stack([DN*(L_*k-.05)+SD*sx*((-.045+z_)+(w_+.045-z_)*q)+UPN*sx*.045 for k,z_,w_ in zip(t,zg,wo) for q in u]).reshape(89,9,3)@OP.T+PV; b.sheet('steel',P,np.interp(u,[0,.25,.8,1],[.022,.075,.075,.045])[None],nm,1.5,np.stack(np.broadcast_arrays(u[None],t[:,None]),-1))
    # shank and bow, black japan, crossing to the other cheek
    tq=lambda X:(np.asarray(X)-PV)@OP.T+PV; q=tq(path([PV+UPN*sx*.045,PV-DN*.22-SD*sx*.18+UPN*sx*.03,PV-DN*.42-SD*sx*.40+A(0,0,-.02)],14)); b.tube('japan',q,np.interp(np.linspace(0,1,14),[0,.5,1],[.13,.10,.085]),12,nm,1.1,flat=np.interp(np.linspace(0,1,14),[0,.5,1],[.055,.06,.075])); a=np.linspace(0,2*pi,37); c=PV-DN*.72-SD*sx*.62+A(0,0,-.04); b.tube('japan',tq(np.stack([c+DN*(.36*np.cos(e)+.04*np.cos(2*e))+SD*sx*(-.27*np.sin(e)) for e in a])),.075,12,nm,1.1)
lat('brass',PV+UPN*.10,UPN,[(.0,.05),(.05,.05),(.10,.035),(.125,.0),(.12,-.03)],'head',1.2,25); lat('brass',PV-UPN*.10,-UPN,[(.0,.05),(.05,.05),(.10,.035),(.125,.0),(.12,-.03)],'head',1.2,25)
# ---- a tape measure round her neck, both ends down
LY=np.linspace(-1,1,5)
def tape(Q,nrm,part,w,s0,s1,wd=.115): T=unit(np.gradient(Q,axis=0)); N=unit(nrm-T*(nrm*T).sum(1)[:,None]); W_=np.cross(T,N); b.sheet(part,Q[:,None]+W_[:,None]*(LY[None,:,None]*wd),.014,w,2.1,np.stack(np.broadcast_arrays((LY[None]+1)/2,np.linspace(s0,s1,len(Q))[:,None]),-1))
a=np.linspace(-2.2,2.2,60); Q=np.stack([.92*np.sin(a),.62+.13*np.cos(a),Z0+.12+.86*np.cos(a)],-1); tape(Q,np.stack([np.sin(a),0*a+.1,np.cos(a)],-1),'tape','root',.35,.65)
for sx,s_,ln in((1,'R',2.1),(-1,'L',1.55)):
    q0=Q[-1] if sx>0 else Q[0]; K=[tuple(q0+A(0,0,.02)),tuple(q0+A(sx*.16,.12,-.30*ln*.7)),tuple(q0+A(sx*.20,.16,-.62*ln*.7)),tuple(q0+A(sx*.20,.12,-ln*.72)),tuple(q0+A(sx*.18,.10,-ln*.95))]; b.chain('tape_'+s_,K,'root'); w=b.along('tape_'+s_); q=path(K,46); q[:,1]+=.03*np.sin(np.linspace(0,5,46)); tape(q,np.broadcast_to(A(sx,.25,0),q.shape),'tape',w,(.65 if sx>0 else .35),(.65+.14*ln if sx>0 else .35-.14*ln)); e=q[-1]; b.sheet('brass',np.stack([e+A(0,y,z)+A(sx*.0,0,0) for z in(.03,-.10) for y in(-.12,0,.12)]).reshape(2,3,3),.035,'tape_'+s_+'_03',1.)
# ---- legs: a cotton reel for a thigh, turned beech for a shin, a stocking, a thimble
COL=['c_red','c_mus','c_teal','c_vio']; LG=[((.98,.68),(2.15,1.95,4.55),(3.35,3.35,1.75),(3.70,4.05,.02)),((1.06,.27),(2.75,.75,4.80),(4.35,1.20,1.85),(4.85,1.35,.02)),((1.06,-.17),(2.75,-.95,4.75),(4.35,-1.75,1.85),(4.85,-2.05,.02)),((.96,-.60),(2.25,-2.35,4.65),(3.55,-4.35,1.80),(3.95,-5.15,.02))]; n0=len(b.parts)
def lathe(part,p,q,prof,w,dens=1.,n=33,tw=1.): d=A(*q)-A(*p); L_=np.linalg.norm(d); return lat(part,p,d,[(r,h*L_) for r,h in prof],w,dens,n,.02,tw)
for i,((x,y),K1,K2,K3) in enumerate(LG):
    nm=f'leg{i}_R'; K0=A(x,y,Z0-.16); K1,K2,K3=A(*K1),A(*K2),A(*K3); b.chain(nm,[tuple(K0),tuple(K1),tuple(K2),tuple(K3)],'root'); b0,b1,b2=[f'{nm}_{j:02d}' for j in range(3)]; b.ball('velvet',K0,.27,20,12,b0,1.)
    # thigh: reel, flanges, thread wound on it
    lathe('beech',K0,K1,[(.10,.06),(.13,.12),(.12,.20),(.10,.22),(.30,.235),(.335,.25),(.335,.285),(.30,.30),(.14,.315)],b0,1.1); lathe('beech',K0,K1,[(.14,.725),(.30,.74),(.335,.755),(.335,.79),(.30,.805),(.11,.82),(.13,.86),(.15,.90),(.12,.95),(.10,1.)],b0,1.1); h=np.linspace(0,1,40); r_=.245+.040*np.sin(h*pi)+.010*np.sin(h*pi*39); lathe(COL[i],K0,K1,[(r,.30+.44*g) for r,g in zip(r_,h)],b0,1.3,41); 
    d=unit(K1-K0); e,u,v=fr(d); L_=np.linalg.norm(K1-K0); o=K0+d*L_*.70; b.tube(COL[i],path([o+u*.27,o+u*.33-d*.05,o+u*.36-d*.3+v*.12,o+u*.42-d*.55+v*.10-A(0,0,.2),o+u*.38-d*.7+v*.16-A(0,0,.5)],18),.017,6,b0,.6) # a loose end
    for bb,p,ax_,r in((b1,K1,np.cross(K1-K0,K2-K1),.24),(b2,K2,np.cross(K2-K1,K3-K2),.17)): # pearl button at the joint
        ax_=unit(ax_); b.ball('velvet',p,r*.92,16,10,bb,.9)
        for g in(-1,1): lat('pearl',p+ax_*g*r*.86,ax_*g,[(.0,.03),(r*.25,.03),(r*.5,.02),(r*.68,.05),(r*.78,.05),(r*.82,.0),(r*.7,-.03)],bb,1.1,25,.015)
    lathe('leg',K1,K2,[(.12,.05),(.17,.07),(.18,.09),(.10,.105),(.09,.12),(.17,.135),(.18,.15),(.10,.165),(.13,.19),(.215,.24),(.235,.29),(.19,.35),(.105,.41),(.08,.44),(.155,.455),(.165,.47),(.155,.485),(.08,.50),(.10,.53),(.15,.60),(.155,.66),(.12,.75),(.075,.83),(.07,.855),(.14,.865),(.15,.88),(.14,.895),(.07,.91),(.09,.94),(.10,.97)],b1,1.1)
    t=np.linspace(0,1,34); Q=K2+(K3-K2)*(.04+.80*t)[:,None]; b.tube('stock',Q,np.interp(t,[0,.12,.35,.8,1],[.13,.15,.135,.095,.10]),20,b2,1.2); lathe(COL[(i+1)%4],K2,K3,[(.145,.05),(.165,.065),(.165,.095),(.145,.11)],b2,1.) # a garter
    ns=11 # the thimble
    lathe('silver',K2,K3,[(.150,.760),(.215,.765),(.228,.775),(.218,.788),(.205,.795),(.200,.84),(.185,.89),(.160,.94),(.125,.968),(.07,.988),(.0,.995)],b2,2.0,49)
    for j in range(16): q=K1+(K2-K1)*(.10+.85*rr.uniform()); d=unit(rr.normal(size=3)); d=unit(d-unit(K2-K1)*d.dot(unit(K2-K1))+unit(K2-K1)*.7); b.spike('hair',q+d*.08,q+d*rr.uniform(.30,.52),.013,(0,0,0),4,3,b1,dens=.35)
    for j in range(12): q=K2+(K3-K2)*(.10+.65*rr.uniform()); d=unit(rr.normal(size=3)); d=unit(d-unit(K3-K2)*d.dot(unit(K3-K2))+unit(K3-K2)*.8); b.spike('hair',q+d*.08,q+d*rr.uniform(.22,.38),.011,(0,0,0),4,3,b2,dens=.35)
# ---- the two arms: velvet sleeves, lace at the wrist, three small hooks to hold with
PA=[(.62,1.12,Z0-.46),(1.45,1.95,Z0-.10),(1.50,3.05,Z0-.62),(1.15,3.62,Z0-1.05)]; b.chain('palp_R',PA,'head'); w=b.along('palp_R'); q=path(PA,26); t=np.linspace(0,1,26); b.tube('velvet',q,np.interp(t,[0,.12,.3,.5,.56,.62,.8,1],[.17,.13,.135,.095,.125,.115,.095,.075]),16,w,1.1); c=A(*PA[2]); d=unit(A(*PA[3])-c); lat('lace',c+d*.05,d,[(.09,.0),(.13,.12),(.19,.25),(.25,.31)],'palp_R_02',1.6,61,.014,5.); e=A(*PA[3]); ax,u,v=fr(d)
for j in range(3): g=2*pi*j/3+.5; o=u*math.cos(g)+v*math.sin(g); b.tube('hook',path([e-d*.05+o*.05,e+d*.10+o*.13,e+d*.24+o*.10,e+d*.30+o*.02],10),np.interp(np.linspace(0,1,10),[0,.6,1],[.055,.040,.008]),8,'palp_R_02',.9)
for i in range(44): k=rr.uniform(.08,.85); p=q[int(k*25)]; d_=unit(rr.normal(size=3)); b.spike('hair',p+d_*.10,p+d_*rr.uniform(.22,.36),.011,(0,0,0),4,3,w,dens=.35)
mirror_bones(b); b.mirror(n0)
# in the right hand the needle, point down and forwards; in the left the reel it comes off
e=A(*PA[3])+unit(A(*PA[3])-A(*PA[2]))*.22; nd=unit(A(-.10,.42,-.90)); b.bone('needle',tuple(e),tuple(e+nd),'palp_R_02'); t=np.linspace(-1.0,1.55,30); b.tube('steel',e+nd*t[:,None],np.interp(t,[-1.,-.96,-.78,-.55,1.0,1.55],[.020,.050,.062,.040,.036,.003]),12,'needle',1.3,flat=np.interp(t,[-1.,-.96,-.78,-.55,1.0,1.55],[.012,.026,.026,.034,.036,.003])); sd=unit(np.cross(nd,A(1,0,0))); b.ball('hole',e-nd*.84,.030,10,6,'needle',.6,sq=(1.25,1.25,2.2)); b.tube('red',path([e-nd*.84-sd*.05,e-nd*.84+sd*.05,e-nd*1.05+sd*.25,e-nd*.9+sd*.55,e-nd*.4+sd*.62],22),.018,6,'needle',.7)
e=(A(*PA[3])+unit(A(*PA[3])-A(*PA[2]))*.24)*A(-1,1,1); rx=unit(A(1,.25,0)); b.bone('reel',tuple(e-rx*.4),tuple(e+rx*.4),'palp_L_02'); lathe('beech',e-rx*.42,e+rx*.42,[(.04,.0),(.25,.02),(.27,.06),(.26,.11),(.12,.15)],'reel',1.2); lathe('beech',e-rx*.42,e+rx*.42,[(.12,.85),(.26,.89),(.27,.94),(.25,.98),(.04,1.)],'reel',1.2); h=np.linspace(0,1,34); lathe('red',e-rx*.42,e+rx*.42,[(.19+.018*math.sin(g*pi)+.008*math.sin(g*pi*33),.14+.72*g) for g in h],'reel',1.4,41)
CC=dict(c_red='a8242c',c_mus='c88a24',c_teal='1f6a68',c_vio='5a3470',red='b8202a',blue='2a4a8a',gold_='c89a3a',green='3f6a34',white='e8e0cc',black='1a1614')
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.8,3); med=fbm(P,2.8,5); fine=fbm(P,14,7,4); n=len(P); em=np.zeros(n,F); tr=np.zeros(n,F); up=T.n[:,2]
    # satin: warm red, worn pale on the crowns, old water marks, pulled round every pin
    c=mix(np.broadcast_to(hx('8e1a1c'),(n,3)),hx('c8382c'),np.clip(.5+.8*med+.35*up,0,1)); g=np.abs(s-.5)*2; c=lay(c,'4a0a10',ss(.72,1.,g)*.75); c=lay(c,'d8725a',ss(.35,.0,g)*ss(.1,.6,med+.4*up)*.45); wv=.5+.5*np.sin(s*900); th=np.sin(t*620); c*=(.92+.08*wv)[:,None]; d1=np.full(n,9.,F); q=T.is_('satin'); Oq=O.astype(F)
    for i in range(0,len(Oq)): d1=np.minimum(d1,((P-Oq[i])**2).sum(1))
    d1=np.sqrt(d1); c=lay(c,'3a0a0c',ss(.13,.03,d1)*.8); pk=np.exp(-(d1/.16)**2); h=.010*med+.0012*th*wv-.05*pk+.012*ridged(P*A(1,1,.6).astype(F),3.2,9,3)*ss(.4,.9,g); ro=.34+.10*med+.25*ss(.3,.7,fbm(P,1.4,11)); c=lay(c,'6a4a30',ss(.35,.75,fbm(P,1.1,13))*.35); tr[:]=.12
    q=T.is_('straw'); d_1,d_2,ci=cell(P,7.5,17); k=mix(np.broadcast_to(hx('b01e28'),c.shape),hx('d84038'),np.clip(.5+med,0,1)); k=lay(k,'f0d060',ss(.16,.09,d_1)*.95); c[q]=k[q]; h=np.where(q,-.02*ss(.3,.1,d_1)+.02*ss(.12,.06,d_1),h); ro=np.where(q,.7,ro)
    q=T.is_('leaf'); k=mix(np.broadcast_to(hx('2f5a2c'),c.shape),hx('6a8a3c'),np.clip(.4+.7*med,0,1)); k=lay(k,'a8b860',ss(.10,.0,s)*.6); k=lay(k,'c8b040',((np.abs(s-.86)<.05)&(np.sin(t*90)>-.2))*.9); c[q]=k[q]; h=np.where(q,.004*fine+.006*np.sin(t*70+s*14),h); ro=np.where(q,.92,ro); tr=np.where(q,.25,tr)
    # velvet: black, that is brown and violet where it is rubbed, and lies one way
    q=T.is_('velvet'); k=mix(np.broadcast_to(hx('120d10'),c.shape),hx('2e1f2a'),np.clip(.4+.8*med+.3*up,0,1)); k=lay(k,'5a3f38',ss(.35,.8,fbm(P,2.,19)+.3*up)*.45); c[q]=k[q]; h=np.where(q,.004*fbm(P,34,21,3)+.010*med,h); ro=np.where(q,.96,ro); tr=np.where(q,.05,tr)
    q=T.is_('jet')|T.is_('hole'); c[q]=hx('07070a'); ro=np.where(q,.06,ro); h=np.where(q,0,h); tr=np.where(q,0,tr); q=T.is_('hair'); c[q]=mix(np.broadcast_to(hx('241a1c'),c.shape),hx('8a6a4a'),s)[q]; ro=np.where(q,.6,ro); h=np.where(q,0,h); tr=np.where(q,.2,tr)
    q=T.is_('steel'); c[q]=mix(np.broadcast_to(hx('5a6068'),c.shape),hx('b0b4b8'),np.clip(.45+.8*med,0,1))[q]; c[q]=lay(c,'7a4a2a',ss(.45,.8,fbm(P,3.,23))*.5)[q]; h=np.where(q,.0008*np.sin(P[:,1]*300),h); ro=np.where(q,.18+.25*ss(.3,.8,fbm(P,3.,23)),ro); tr=np.where(q,0,tr); q=T.is_('silver'); a_=(t*24)%1; b_=(s*13)%1; dm=ss(.40,.18,np.hypot(a_-.5,b_-.5)); c[q]=mix(np.broadcast_to(hx('a8a49c'),c.shape),hx('3a3a40'),np.clip(dm*.9+ss(.1,.6,med)*.5,0,1))[q]; h=np.where(q,-.012*dm*(s>.38),h); ro=np.where(q,.16+.12*fine,ro); tr=np.where(q,0,tr)
    q=T.is_('brass'); c[q]=mix(np.broadcast_to(hx('7a5418'),c.shape),hx('dcb050'),np.clip(.5+.8*med,0,1))[q]; ro=np.where(q,.20,ro); an=(np.abs(np.sin(t*2*pi*4))>.6)&(s>.6)&(s<.9); h=np.where(q,.010*an,h); tr=np.where(q,0,tr); q=T.is_('japan'); c[q]=hx('0c0a0a'); c[q]=lay(c,'8a8a8a',ss(.55,.75,fine+.5*med)*.8)[q]; ro=np.where(q,.12,ro); h=np.where(q,.002*med,h); tr=np.where(q,0,tr); q=T.is_('hook'); c[q]=mix(np.broadcast_to(hx('2a1c1c'),c.shape),hx('8a5a3a'),s)[q]; ro=np.where(q,.2,ro); h=np.where(q,0,h); tr=np.where(q,.3,tr)
    for i,x in enumerate(('d8262a','f0c030','2f62c0','f4f0e6','2c8a4a','e06a9a')): q=T.is_(f'g{i}'); c[q]=hx(x); ro=np.where(q,.05,ro); h=np.where(q,0,h); tr=np.where(q,.7,tr); em=np.where(q,.05,em)
    q=T.is_('flat'); c[q]=hx('c8ccd0'); ro=np.where(q,.15,ro); h=np.where(q,0,h); tr=np.where(q,0,tr); q=T.is_('pearl'); e=.5+.5*np.sin(t*9+med*5+s*6); k=mix(np.broadcast_to(hx('e8dcd6'),c.shape),hx('b8d4cc'),e); k=lay(k,'e8b8c8',ss(.6,1.,1-e)*.6); c[q]=k[q]; ro=np.where(q,.10,ro); h=np.where(q,.001*np.sin(s*60+med*8),h); tr=np.where(q,.4,tr)
    # buttons
    q=T.is_('bone'); c[q]=mix(np.broadcast_to(hx('d8c49a'),c.shape),hx('f0e6c8'),np.clip(.5+med+.4*fine,0,1))[q]; ro=np.where(q,.22,ro); h=np.where(q,.002*fine,h); tr=np.where(q,.3,tr); q=T.is_('horn'); sw=np.sin(P[:,0]*9+P[:,2]*7+4*med); k=mix(np.broadcast_to(hx('2a1a12'),c.shape),hx('c89058'),ss(-.2,.9,sw)); c[q]=k[q]; ro=np.where(q,.10,ro); h=np.where(q,.001*sw,h); tr=np.where(q,.6,tr); q=T.is_('football'); X_=np.minimum(np.abs(np.sin(t*pi*2)),1); k=mix(np.broadcast_to(hx('4a2412'),c.shape),hx('8a4a24'),np.clip(.5+med,0,1)); k=lay(k,'1a0c08',ss(.20,.05,X_)*.9); c[q]=k[q]; h=np.where(q,-.02*ss(.25,.05,X_)+.003*fine,h); ro=np.where(q,.35,ro); q=T.is_('green_b'); c[q]=mix(np.broadcast_to(hx('1c5a3c'),c.shape),hx('4aa070'),np.clip(.4+.6*np.sin(P[:,0]*14+med*6),0,1))[q]; ro=np.where(q,.08,ro); h=np.where(q,0,h); tr=np.where(q,.5,tr); q=T.is_('glassb'); c[q]=hx('9cc4d8'); ro=np.where(q,.04,ro); h=np.where(q,.012*np.abs(np.sin(t*2*pi*8)),h); tr=np.where(q,1.,tr); em=np.where(q,.04,em); q=T.is_('tartan'); a1,b1=P[:,1]*26,P[:,2]*26; k=np.broadcast_to(hx('7a1a1c'),c.shape).copy(); k=lay(k,'1a3a2a',((a1%4<1.4)*.55+(b1%4<1.4)*.55)); k=lay(k,'e8c040',((a1%4>2.4)&(a1%4<2.65)|(b1%4>2.4)&(b1%4<2.65))*.8); c[q]=k[q]; h=np.where(q,.002*np.sin(a1*6)*np.sin(b1*6),h); ro=np.where(q,.9,ro)
    for nm,x in CC.items(): q=T.is_(nm); wd=np.abs(np.sin(s*pi*39+.12*np.sin(t*2*pi+med))) if nm[:2]=='c_' else np.abs(np.sin((P[:,0]+P[:,1]+P[:,2])*70)); k=np.broadcast_to(hx(x),c.shape)*(.55+.55*wd)[:,None]; k=lay(k,'f0e8d8',ss(.5,.9,med+.3*fine)*.18); c[q]=k[q]; ro=np.where(q,.62,ro); tr=np.where(q,.15,tr); h=np.where(q,.010*wd,h)
    q=T.is_('lace'); u_=(s*34)%1; v_=t; hole=(np.hypot(u_-.5,(v_*3.2)%1-.5)<.27)&(v_<.86); star=(np.hypot(u_-.5,((v_*3.2)%1)-.5)<.36)&(np.abs(np.sin(np.arctan2((v_*3.2)%1-.5,u_-.5)*3))>.75); k=mix(np.broadcast_to(hx('efe6d0'),c.shape),hx('c8b890'),np.clip(.3+med,0,1)); k=lay(k,'2a1f20',(hole&~star)*.85); c[q]=k[q]; h=np.where(q,.010*(~hole|star)+.002*np.sin(s*1400),h); ro=np.where(q,.9,ro); tr=np.where(q,.5,tr)
    q=T.is_('tape'); L_=62; x=t*L_; k=mix(np.broadcast_to(hx('d8a828'),c.shape),hx('f0d060'),np.clip(.5+med,0,1)); i_=np.floor(x); f_=x-i_; tick=((f_<.045)&(s<.52))|((np.abs((x*2)%1)<.06)&(s<.36))|((np.abs((x*8)%1)<.14)&(s<.20))|(np.abs(s-.03)<.02)|(np.abs(s-.97)<.02); k=lay(k,'1a1410',tick*.9); Lt=np.zeros(n,F)
    if q.any():
        for j in range(int(i_[q].min()),int(i_[q].max())+1): m=q&(i_==j); Lt[m]=words(s[m],1-f_[m],str(j+1),.46,.22,.46+.20*len(str(j+1)),.60,3)
    k=lay(k,'1a1410',Lt); k=lay(k,'7a5a20',ss(.3,.8,fbm(P,3.,29))*.35); c[q]=k[q]; h=np.where(q,.001*fine,h); ro=np.where(q,.35,ro); tr=np.where(q,.2,tr)
    q=T.is_('beech')|T.is_('leg'); sh=T.is_('leg'); a_=t*2*pi; G=np.stack([np.cos(a_)*2.2+P[:,0]*.10,np.sin(a_)*2.2+P[:,1]*.10,P[:,2]*.35+P[:,0]*.2],-1).astype(F); g1=ridged(G,1.6,31,4); g2=fbm(G*A(6,6,1.2).astype(F),2.,33,3); k=mix(np.broadcast_to(hx('b07a44'),c.shape),hx('dcb47c'),np.clip(.5+.8*g2,0,1)); k=lay(k,'6a3e1c',ss(.55,.2,g1)*.6); kk=mix(np.broadcast_to(hx('6a3318'),c.shape),hx('9a5a2c'),np.clip(.5+.8*g2,0,1)); kk=lay(kk,'2a1008',ss(.6,.2,g1)*.75); k=np.where(sh[:,None],kk,k); band=sh&((np.abs(s-.155)<.022)|(np.abs(s-.52)<.018)|(np.abs(s-.90)<.018)); k=lay(k,'d8a840',band*ss(-.5,-.2,med)*.9); c[q]=k[q]; h=np.where(q,.004*g1+.0015*g2,h); ro=np.where(q,.17+.12*ss(.0,.7,med)+.05*g2,ro); tr=np.where(q,.05,tr)
    q=T.is_('stock'); rib=np.sin(t*2*pi*22); k=mix(np.broadcast_to(hx('16121a'),c.shape),hx('3c3444'),.5+.5*rib); lad=(np.abs(t-.30)<.035)&(s>.2)&(s<.75); k=lay(k,'c8a88a',lad*(np.sin(s*160)>-.3)*.65); c[q]=k[q]; h=np.where(q,.007*rib*(~lad),h); ro=np.where(q,.9,ro); tr=np.where(q,.1,tr)
    return c,h,ro,em,tr
run(b,paint,[((9.5,10.5,5.2),(0,.2,2.6),34),((.3,7.2,3.9),(0,1.2,2.8),40),((-9,-9.5,7.),(0,-1.2,2.8),34),((4.2,3.9,4.6),(.2,1.5,3.0),40)],ao=1.0,bump=.7)
