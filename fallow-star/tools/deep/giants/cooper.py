"""The Cooper: a toad in a cask, eight units from the bung to the lip (forty metres). The cask has a door, and the door says number four; with it shut and his eyes shut he is one of the row. Corks where the warts would go, a candle on the head that has been burning for some time, a leather apron, a mallet on a hook. The tongue is six bones under the body, so that it can be let out."""
from giantkit import *
b=Beast('cooper'); rr=np.random.default_rng(83); CZ=2.92; RB,RE,Y0,Y1=2.62,2.24,-6.25,-.15; b.bone('root',(0,-3.2,CZ),(0,-2.,CZ)); b.bone('body',(0,-2.2,2.45),(0,.0,2.55),'root'); b.bone('head',(0,-.05,2.6),(0,1.6,2.7),'body'); b.bone('jaw',(0,.12,2.50),(0,2.0,2.35),'head'); b.bone('gular',(0,1.0,2.05),(0,1.3,1.5),'jaw')
# ---- the cask: staves with a gap between, bellied; six hoops, one of them new; a back with a tap in it
def rad(y): q=(y-(Y0+Y1)/2)/((Y1-Y0)/2); return RE+(RB-RE)*(1-q*q)
NS=26; ys=np.linspace(Y0,Y1,19)
for i in range(NS):
    a0=2*pi*i/NS; w=pi/NS*.965; am=a0; low=math.cos(am+pi)  # 0 at the top
    if abs(((a0-pi)+pi)%(2*pi)-pi)<.0: continue
    a=np.linspace(a0-w,a0+w,5); hole=(abs(abs(((a0+pi)%(2*pi))-pi)-1.98)<.30); jag=rr.uniform(-.25,.25,2)
    for y_ in ((ys,) if not hole else (np.linspace(Y0,-2.95+jag[0],10),np.linspace(-1.15+jag[1],Y1,6))):
        R_=rad(y_)[:,None]+rr.uniform(-.018,.018); O=np.stack([R_*np.sin(a)[None],y_[:,None]+0*a[None]+.02*np.sin(i*3.1),CZ+R_*np.cos(a)[None]],-1); b.sheet('stave',O,.15,'root',.60,np.stack(np.broadcast_arrays(np.linspace(0,1,5)[None]+i,(y_[:,None]-Y0)/(Y1-Y0)),-1))
g=np.linspace(0,2*pi,73)
for k,(y,w_) in enumerate(((Y0+.16,.15),(Y0+.75,.13),(Y0+1.75,.13),(Y1-1.75+.55,.13),(Y1-.72,.13),(Y1-.14,.15))): b.sheet('new' if k==3 else 'hoop',np.stack([np.stack([(rad(np.array(y+h))+r)*np.sin(g),y+h+0*g,CZ+(rad(np.array(y+h))+r)*np.cos(g)],-1) for r,h in((.08,-w_),(.125,-w_*.9),(.125,w_*.9),(.08,w_))]),.02,'root',.62,np.stack(np.broadcast_arrays(np.linspace(0,1,4)[:,None],g[None]/(2*pi)),-1)); [b.ball('hoop',A((rad(np.array(y))+.13)*math.sin(e),y,CZ+(rad(np.array(y))+.13)*math.cos(e)),.045,8,5,'root',.6) for e in(.7,.76)]
for i in range(7): x0=-1+2*i/7; x1=x0+2/7-.012; X=np.linspace(x0,x1,4); v=np.linspace(-1,1,9); b.sheet('head_b',np.stack([[A(x*(RE-.05),Y0+.28,CZ+z*math.sqrt(max(0,1-x*x*.998))*(RE-.05)) for x in X] for z in v]),.12,'root',.5,np.stack(np.broadcast_arrays(np.linspace(0,1,4)[None]+i,(v[:,None]+1)/2),-1))
def lat(part,c,ax,prof,w,dens=1.,n=25,sx=1.):
    c=A(*c); ax=unit(A(*ax)); u=unit(np.cross(ax,A(0,0,1) if abs(ax[2])<.9 else A(0,1,0))); v=np.cross(ax,u); a=np.linspace(0,2*pi,n); b.sheet(part,np.stack([c+ax*h+(u*np.cos(a)[:,None]+v*np.sin(a)[:,None])*r for r,h in prof]),.012,w,dens,np.stack(np.broadcast_arrays(np.linspace(0,1,len(prof))[:,None],a[None]/(2*pi)),-1))
lat('brass',(0,Y0+.24,1.55),(0,-1,0),((.02,.0),(.17,.0),(.18,.10),(.11,.16),(.10,.50),(.17,.55),(.17,.86),(.10,.92),(.02,.93)),'root',.8); b.tube('brass',path([A(0,Y0-.55,1.5),A(0,Y0-.58,1.25),A(0,Y0-.60,1.0)],8),.09,10,'root',.7); b.tube('brass',path([A(-.28,Y0-.45,1.82),A(0,Y0-.45,1.86),A(.28,Y0-.45,1.82)],8),.06,8,'root',.7)
for x in(-1.15,1.15): board(b,'runner',(x,Y0+.5,.34),(x,Y1-.5,.34),.42,.42,'root',dens=.45,seed=int(x*9)+20); 
lat('cork',(0,-3.2,CZ+RB-.02),(0,0,1),((.34,0),(.36,.10),(.30,.34),(.02,.36)),'root',.9)
# the mallet, on a hook
b.tube('hoop',path([A(2.60,-3.9,3.9),A(2.86,-3.9,3.92),A(2.92,-3.9,3.72),A(2.86,-3.9,3.60)],10),.035,7,'root',.8); K=[(2.86,-3.9,3.62),(2.88,-3.9,2.9),(2.88,-3.9,2.1)]; b.chain('mall',K,'root'); w=b.along('mall'); b.tube('handle',path(K,12),np.interp(np.linspace(0,1,12),[0,.1,1],[.07,.06,.075]),10,w,1.); lat('oak',(2.88,-4.32,2.05),(0,1,0),((.02,.0),(.30,.0),(.33,.05),(.33,.79),(.30,.84),(.02,.84)),w,1.)
# ---- the door: on a hinge at the left. It is drawn standing open
HG=A(-RE-.05,Y1+.02,CZ); b.bone('door',tuple(HG),tuple(HG+A(0,.6,0)),'root'); DU=unit(A(-.42,.91,0)); DN=unit(np.cross(DU,A(0,0,1))) # DU: from the hinge across the door; closed it is +x
def dq(u,z,n): return HG+DU*u+A(0,0,z)+DN*n
RD=RE-.06
for i in range(7): x0=-1+2*i/7; X=np.linspace(x0,x0+2/7-.010,5); v=np.linspace(-1,1,13); b.sheet('door',np.stack([[dq(.05+RD+x*RD,z*math.sqrt(max(0,1-x*x*.998))*RD,0) for x in X] for z in v]),.13,'door',.95,np.stack([np.broadcast_to((X[None]+1)/2,(13,5)),np.stack([[ (z*math.sqrt(max(0,1-x*x*.998))+1)/2 for x in X] for z in v])],-1))
for z in(-1.0,1.0): board(b,'door_b',tuple(dq(.30,z,.12)),tuple(dq(2*RD-.2,z,.12)),.30,.10,'door',up=tuple(DN),dens=.6,seed=5); b.tube('hoop',path([HG+A(0,0,z-.18),HG+A(0,0,z),HG+A(0,0,z+.18)],6),.075,10,'root',.8)
b.tube('hoop',path([dq(2*RD-.35,-.25,.10),dq(2*RD-.35,-.18,.32),dq(2*RD-.35,.18,.32),dq(2*RD-.35,.25,.10)],14),.04,8,'door',.9)
# ---- the toad. Upper part and jaw are cut along the lip
MZ=lambda x,y:2.56+.10*np.cos(np.clip(x/2.0,-1,1)*pi)-.05*(y-1.2)*.8
def toad(x,y,z):
    a=np.abs(x); d=ell(x,y,z,(0,-1.4,2.45),(1.92,1.95,1.62)); d=smin(d,ell(x,y,z,(0,.75,2.62),(2.02,1.72,1.18)),.35); d=smin(d,ell(x,y,z,(0,1.75,2.62),(1.30,.98,.80)),.25); d=smin(d,ell(a,y,z,(1.02,.98,3.62),(.62,.64,.58)),.22); d=smin(d,ell(a,y,z,(1.40,.02,3.30),(.52,.78,.44)),.16); d=smin(d,rc(a,y,z,(.55,1.62,3.55),(.34,2.42,3.05),.13,.08),.10); d=smin(d,ell(x,y,z,(0,1.0,1.72),(1.55,1.35,.66)),.30); d=smax(d,-ell(a,y,z,(.26,2.62,3.02),(.075,.10,.06)),.05); m=np.abs(z-MZ(x,y)); lipq=smax(-(y-.1),m-.11,.05); return np.where(y>.05,smin(d,np.maximum(d-.055,m-.085),.07),d)
cav=lambda x,y,z:ell(x,y,z,(0,1.02,2.52),(1.68,1.42,.62))
up_=lambda x,y,z:np.where(y>-.0,smax(smax(toad(x,y,z),MZ(x,y)+.012-z+np.maximum(0,.12-y)*-6.,.07),-cav(x,y,z),.06),toad(x,y,z)); lo_=lambda x,y,z:np.maximum(smax(smax(toad(x,y,z),z-MZ(x,y)+.012,.07),-cav(x,y,z),.06),.12-y)
def hw(v): k=ss(-.75,.15,v[:,1]); return {'body':1-k,'head':k}
def jw(v): k=np.exp(-(((v[:,0])/1.1)**2+((v[:,1]-1.1)/1.0)**2))*ss(2.25,1.75,v[:,2]); return {'jaw':1-k,'gular':k}
b.sculpt('skin',lambda x,y,z:up_(x,y,z)+.012*noise(x,y,z,4.,3),(-2.5,-3.6,.6),(2.5,3.0,4.5),.044,40000,False,w=hw,dens=1.12); b.sculpt('skin',lambda x,y,z:lo_(x,y,z)+.010*noise(x,y,z,4.,3),(-2.5,-.1,.7),(2.5,3.0,3.0),.036,20000,False,w=jw,dens=1.12)
# warts: corks, and wax
def on(o,d,f=toad,far=4.):
    d=unit(d); lo,hi=np.zeros(len(d)),np.full(len(d),far)
    for _ in range(26): m=(lo+hi)/2; p=o+d*m[:,None]; i=f(p[:,0],p[:,1],p[:,2])<0; lo=np.where(i,m,lo); hi=np.where(i,hi,m)
    return o+d*lo[:,None]
def nrm(p,f=toad,e=.03): p=p[None]; g_=np.array([(f(*(p+np.eye(3)[i]*e).T)-f(*(p-np.eye(3)[i]*e).T))[0] for i in range(3)]); return unit(g_)
CK=[]; 
for t in range(900):
    if len(CK)>=54: break
    s_=1 if rr.uniform()<.5 else -1; o=A(s_*.7,rr.uniform(-1.2,1.2),2.9); d=unit(A(s_*rr.uniform(.0,1.),rr.uniform(-.7,.5),rr.uniform(.05,1.))); p=on(o[None],d[None])[0]; r=rr.uniform(.075,.15)*(1.35 if abs(p[1])<.9 and abs(p[0])>1.1 else 1)
    if p[2]<2.85 or (abs(abs(p[0])-1.02)<.70 and .30<p[1]<1.80) or math.hypot(p[0],p[1]-.45)<.42 or any(np.linalg.norm(p-q)<(r+r2)*1.25 for q,r2 in CK): continue
    CK.append((p,r)); n=unit(nrm(p)+rr.normal(size=3)*.10); w_=hw(p[None]); par='head' if w_['head'][0]>.5 else 'body'; H_=r*rr.uniform(1.1,1.9); lat('cork',p-n*r*.5,n,((r*.95,0),(r*.92,H_*.55),(r*1.10,H_*.78),(r*1.13,H_*1.0),(r*.98,H_*1.10),(.01,H_*1.12)),par,1.35,17)
    if rr.uniform()<.33: # still in its wire
        u=unit(np.cross(n,A(0,1,.2))); v=np.cross(n,u); top=p-n*r*.5+n*H_*1.16; a=np.linspace(0,2*pi,21); b.tube('wire',top+(u*np.cos(a)[:,None]+v*np.sin(a)[:,None])*r*.55,.010,5,par,.7); [b.tube('wire',path([top+(u*math.cos(e)+v*math.sin(e))*r*.55,p+n*H_*.45+(u*math.cos(e)+v*math.sin(e))*r*1.16,p+n*.01+(u*math.cos(e)+v*math.sin(e))*r*1.2],6),.010,5,par,.7) for e in(0,pi/2,pi,3*pi/2)]
# ---- eyes: gold, the pupil lying down; heavy lids
n0=len(b.parts); EC,EX=A(1.10,1.12,3.76),unit(A(.62,.72,.22)); b.bone('eye_R',tuple(EC),tuple(EC+EX*.4),'head'); b.ball('eye',EC,.50,40,26,'eye_R',2.0,ax=EX); f_=unit(np.cross(A(0,0,1),EX)); uu=np.cross(EX,f_)
for nm,sg,ph0 in(('lidu',1,.72),('lidd',-1,.86)): b.bone(nm+'_R',tuple(EC),tuple(EC+A(0,0,.4)),'head'); th=np.linspace(-1.52,1.52,27)[None]; ph=np.linspace(ph0,1.62,9)[:,None]; b.sheet('lid',EC+(EX*(np.cos(ph)*np.ones_like(th))[...,None]+(f_*np.sin(th)[...,None]+uu*(sg*np.cos(th))[...,None])*np.sin(ph)[...,None])*(.545-.0*ph)[...,None],.035,nm+'_R',1.5,np.stack(np.broadcast_arrays(th,ph),-1))
# ---- arms and legs
def limbs_(nm,K,rs,foot,nf,parent,bend):
    K=[A(*k) for k in K]; b.chain(nm+'_R',[tuple(k) for k in K],parent); fb='pad'+nm[-1]+'_R'; fd=unit(A(*foot)); b.bone(fb,tuple(K[-1]),tuple(K[-1]+fd*.6),nm+'_R_01'); wr=K[-1]; sd=unit(np.cross(fd,A(0,0,1))); FG=[]
    for i in range(nf): e=(i/(nf-1)-.5)*1.75; d=unit(fd*math.cos(e)+sd*math.sin(e)); L_=(1.0+.25*math.sin(pi*i/(nf-1)))*bend; FG.append([wr+d*.16+A(0,0,-.06),wr+d*.50*L_+A(0,0,.02),wr+d*.98*L_+A(0,0,-.12)])
    def f(x,y,z):
        d=rc(x,y,z,tuple(K[0]),tuple(K[1]),rs[0],rs[1]); d=smin(d,rc(x,y,z,tuple(K[1]),tuple(K[2]),rs[1]*1.02,rs[2]),.12); d=smin(d,ell(x,y,z,tuple((K[0]*.45+K[1]*.55)+A(0,0,.05)),(rs[0]*1.15,rs[0]*1.15,rs[0]*1.05)),.2); d=smin(d,ell(x,y,z,tuple(wr+fd*.12+A(0,0,-.04)),(.34,.34,.17)),.12)
        for q in FG: g_=rc(x,y,z,tuple(q[0]),tuple(q[1]),.13,.095); g_=smin(g_,rc(x,y,z,tuple(q[1]),tuple(q[2]),.095,.085),.03); g_=smin(g_,ell(x,y,z,tuple(q[2]),(.155,.155,.10)),.05); d=smin(d,g_,.07)
        return np.maximum(d,.02-z+.0)
    al=np.concatenate([np.array(K)]+[np.array(q) for q in FG]); lo=al.min(0)-rs[0]*1.4; hi=al.max(0)+rs[0]*1.4; lo[2]=max(lo[2],-.05); b.sculpt('skin',lambda x,y,z:f(x,y,z)+.010*noise(x,y,z,5.,3),tuple(lo),tuple(hi),.040,11000,False,w=env(b,{nm+'_R':.55,fb:.42},6.),dens=1.1)
    for q in FG: d=unit(q[2]-q[1]); b.ball('nail',q[2]+d*.10+A(0,0,.05),.065,10,7,fb,1.2,ax=d,sq=(1,1,.6))
limbs_('leg0',[(1.45,.10,1.75),(2.35,.70,1.45),(2.15,1.75,.26)],(.62,.42,.24),(-.30,.95,0),4,'body',1.0)
limbs_('leg1',[(2.0,-2.1,1.55),(3.25,-1.2,1.75),(3.05,-2.35,.26)],(.70,.46,.24),(.35,.94,0),5,'root',1.25)
mirror_bones(b); b.mirror(n0)
# ---- an apron: bib, strap round the neck, a pocket with chalk and a pencil
an=np.linspace(-.92,.92,21)[None]; v=np.linspace(0,1,17)[:,None]; o=np.stack([0*v+0*an,.45-.9*v+0*an,2.0-.35*v+0*an],-1); d=np.stack([np.sin(an)*(.75+.35*v),.75*np.cos(an)*(1-.6*v)*np.ones_like(an),(-.95-.0*v)*np.ones_like(an)],-1); AP=on(o.reshape(-1,3),d.reshape(-1,3),lambda x,y,z:np.where(y>.12,np.maximum(toad(x,y,z),.0),toad(x,y,z))).reshape(17,21,3); AP[:,:,2]-=.05; AP[:,:,2]-=.10*(v[:,0:1]**2)*1.0; b.sheet('apron',AP,.045,lambda q:{'body':np.ones(len(q))},1.0,np.stack(np.broadcast_arrays((an+.92)/1.84,v),-1))
# ---- the tongue. Six bones in a row under the body; the end is a pad
TN=[A(0,.75+.36*i,2.40) for i in range(7)]; [b.bone(f'tong{i}',tuple(TN[i]),tuple(TN[i]+A(0,.36,0)),'root') for i in range(6)]
def tw(v): t=(v[:,1]-.75)/.36-.5; o={}; [o.__setitem__(f'tong{i}',np.where((i==0)&(t<0),1,np.where((i==5)&(t>5),1,np.clip(1-np.abs(t-i),0,1)))) for i in range(6)]; return o
tq=np.linspace(0,1,70); b.tube('tongue',np.stack([0*tq,.75+2.05*tq,2.40+0*tq],-1),np.interp(tq,[0,.10,.78,.88,.96,1],[.40,.30,.24,.36,.38,.20]),18,tw,1.15,flat=np.interp(tq,[0,.10,.78,.88,.96,1],[.20,.17,.15,.22,.23,.10]))
# ---- the candle, in its own wax
CC=A(0,.45,3.74); CT=on(A(0,.45,2.9)[None],A(0,0,1)[None])[0]; K=[tuple(CT-A(0,0,.05)),tuple(CT+A(.01,0,.45)),tuple(CT+A(.0,.02,.95))]; b.chain('cand',K,'head'); w=b.along('cand'); b.tube('wax',path(K,16),np.interp(np.linspace(0,1,16),[0,.15,.9,1],[.30,.215,.20,.185]),20,w,1.3); 
for i in range(26): # runs
    e=i*2.4; d=A(math.cos(e),math.sin(e),0); st=CT+A(0,0,rr.uniform(.30,.90))+d*.19; Q=[st,st-A(0,0,.22)+d*.02]; r1=rr.uniform(.30,.85); p=on((CT-A(0,0,.7))[None],unit(d*r1+A(0,0,.72))[None])[0]; Q+=[CT+d*.24+A(0,0,.02),(CT+d*.28+p)/2+A(0,0,.05),p+A(0,0,.01)]; Q=path(Q,16); r=rr.uniform(.035,.062); b.tube('wax',Q,r*np.interp(np.linspace(0,1,16),[0,.7,.93,1],[.6,.9,1.5,.7]),7,lambda v,p0=CT[2]:{'cand_00':ss(p0-.05,p0+.10,v[:,2]),'head':1-ss(p0-.05,p0+.10,v[:,2])},.9)
e=A(*K[2]); b.bone('flame',tuple(e+A(0,0,.02)),tuple(e+A(0,0,.6)),'cand_01'); b.tube('wick',path([e-A(0,0,.02),e+A(.01,0,.06),e+A(.03,0,.12)],5),.016,5,'cand_01',.8); b.tube('flame',path([e+A(.01,0,.05),e+A(.0,0,.22),e+A(0,.01,.42),e+A(0,0,.66)],16),np.interp(np.linspace(0,1,16),[0,.25,.45,.8,1],[.03,.095,.10,.04,.004]),12,'flame',1.6)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.6,3); med=fbm(P,2.0,5); fine=fbm(P,11.,7,4); n=len(P); em=np.zeros(n,F); tr=np.zeros(n,F); up=T.n[:,2]; ro=np.full(n,.5,F)
    # skin: warts between the corks, brown and olive, a pale belly with wine on it
    X=np.abs(P[:,0]); y,z=P[:,1],P[:,2]; d1,d2,ci=cell(P,3.6,11); bump=ss(.42,.05,d1)*(ci>.25); e1,e2,cj=cell(P,10.,13); gr=ss(.0,.22,e2-e1); c=mix(np.broadcast_to(hx('5c5630'),(n,3)),hx('8a7a42'),np.clip(.45+.8*med+.3*big,0,1)); bl=ss(-.05,.22,fbm(P*A(1,.7,1).astype(F),1.0,15)+.2*med); c=lay(c,'33301c',bl*.85); c=lay(c,'8c3a1e',bump*.60); c=lay(c,'c87a3a',ss(.20,.03,d1)*(ci>.25)*.7); rid=ss(.10,.0,np.abs(X-.62-.10*np.sin(y*3)))*(y<.6)*(z>3.); c=lay(c,'b89a4a',rid*.5)
    bel=ss(.15,-.35,up+.25*med)*ss(2.75,2.35,z+.12*med); c=lay(c,'d8c08a',bel*.88); c=lay(c,'6a4a2a',bel*ss(.30,.18,cell(P,4.4,17)[0])*.6); thr=np.exp(-((P[:,0]/1.15)**2+((y-1.1)/1.05)**2))*ss(2.3,1.9,z); c=lay(c,'d86a4a',thr*.55); lip=ss(.13,.06,np.abs(z-MZ(P[:,0],y)))*(y>.15); c=lay(c,'c8a060',lip*.55); wine=ss(.05,.35,fbm(P*A(1.4,1.4,.5).astype(F),1.6,19)+.2*med)*ss(2.66,2.45,z)*(y>.6); c=lay(c,'5a1024',wine*.75); in_=ss(.03,-.03,cav(P[:,0],y,z)-.03)*T.is_('skin'); c=lay(c,'8a2a34',in_); c=lay(c,'d86a70',in_*ss(-.3,.5,med)*.6)
    h=.035*bump+.010*gr*(1-in_)+.004*fine+.012*lip; ro=np.where(in_>.5,.16,.34+.18*med-.10*bump); tr=.25+.65*thr+.35*in_
    q=T.is_('lid'); k=mix(np.broadcast_to(hx('6a5c32'),c.shape),hx('a08c4e'),np.clip(.5+.8*med,0,1)); k=lay(k,'c8a860',ss(.95,.80,t)*.7); k=lay(k,'33301c',ss(.4,.1,np.abs(np.sin(t*11)))*.3); c[q]=k[q]; h=np.where(q,.010*np.sin(t*22)+.004*fine,h); ro=np.where(q,.30,ro); tr=np.where(q,.4,tr)
    q=T.is_('eye'); e_c=(P-np.where(P[:,:1]>0,EC,EC*A(-1,1,1)).astype(F)); f1=np.where(P[:,0]>0,1,-1); fx=(e_c*np.stack([f_[0]*f1,f_[1]+0*f1,f_[2]+0*f1],-1)).sum(1)/.5; fz=(e_c*np.stack([uu[0]*f1,uu[1]+0*f1,uu[2]+0*f1],-1)).sum(1)/.5; pup=(fx/.52)**2+(fz/.17)**2; r=np.hypot(fx,fz); k=mix(np.broadcast_to(hx('b87a14'),c.shape),hx('f0c840'),np.clip(.5+1.2*fbm(P,9.,21),0,1)); k=lay(k,'5a2a08',ss(.05,.35,ridged(P,8.,23,3)-.45)*.8); k=lay(k,'f8e088',ss(1.45,1.15,pup)*.8); k=lay(k,'050406',ss(1.08,.98,pup)); k=lay(k,'1a1408',ss(.70,.80,r)); c[q]=k[q]; h=np.where(q,0,h); ro=np.where(q,.04,ro); tr=np.where(q,0,tr); em=np.where(q,.10*ss(.75,.6,r)*(pup>1.05),em); q=T.is_('nail'); c[q]=hx('2a2014'); ro=np.where(q,.3,ro); h=np.where(q,0,h)
    q=T.is_('tongue'); k=mix(np.broadcast_to(hx('b8404c'),c.shape),hx('e88088'),np.clip(.4+.8*med,0,1)); k=lay(k,'6a1424',ss(.75,.95,s)*.35); d1t,d2t,cit=cell(P,9.,31); k=lay(k,'f0a8a0',ss(.35,.1,d1t)*.5); c[q]=k[q]; h=np.where(q,.016*ss(.4,.05,d1t),h); ro=np.where(q,.08,ro); tr=np.where(q,.8,tr)
    # corks: speckled, a brand on the end, wine at the bottom
    q=T.is_('cork'); d1c,d2c,cc=cell(P,14,33); k=mix(np.broadcast_to(hx('b8864e'),c.shape),hx('dcb880'),np.clip(.5+.6*med+.4*fine,0,1)); k=lay(k,'5a3a1c',ss(.24,.10,d1c)*(cc>.55)*.85); k=lay(k,'7a1a30',ss(.16,.0,s+.05*med)*.7); st=(np.hypot(((t*2)%1-.5)*2.2,(s-.45)*3.)<.45)&(np.hypot(((t*2)%1-.5)*2.2,(s-.45)*3.)>.33); k=lay(k,'3a2210',st*.6); c[q]=k[q]; h=np.where(q,-.006*ss(.24,.10,d1c)*(cc>.55),h); ro=np.where(q,.85,ro); tr=np.where(q,.1,tr); q=T.is_('wire'); c[q]=hx('b8b0a0'); ro=np.where(q,.3,ro); h=np.where(q,0,h); tr=np.where(q,0,tr)
    q=T.is_('wax'); k=mix(np.broadcast_to(hx('e8dcb8'),c.shape),hx('f8f0d8'),np.clip(.5+med,0,1)); k=lay(k,'f0b860',ss(4.3,4.75,z)*.5); c[q]=k[q]; h=np.where(q,.006*med,h); ro=np.where(q,.30,ro); tr=np.where(q,.95,tr); em=np.where(q,.22*ss(4.1,4.8,z),em); q=T.is_('wick'); c[q]=hx('100a06'); q=T.is_('flame'); k=mix(np.broadcast_to(hx('ff9a2a'),c.shape),hx('fff0b8'),ss(.0,.35,s)*ss(1.,.4,s)); k=lay(k,'5a7ae0',ss(.12,.0,s)*.7); c[q]=k[q]; em=np.where(q,1.,em); tr=np.where(q,1.,tr); h=np.where(q,0,h)
    # oak: old, black with it, runs of red, chalk
    q=T.is_('stave')|T.is_('head_b')|T.is_('runner')|T.is_('door')|T.is_('door_b')|T.is_('oak')|T.is_('handle'); sid=np.floor(s); sh=np.sin(sid*12.9)*.5; ax_=1; G=P*A(3.2,.22,3.2).astype(F); G=np.where((T.is_('door')|T.is_('head_b'))[:,None],P*A(3.2,3.2,.22).astype(F),G); gr_=ridged(G+med[:,None]*.05,4.,35,4); fi=fbm(G,16.,37,3); k=mix(np.broadcast_to(hx('5a3a20'),c.shape),hx('9a6e40'),np.clip(.42+.35*sh+.5*med+.5*fi,0,1)); k=lay(k,'20120a',ss(.55,.12,gr_)*.7); dn=ss(3.2,1.2,z+.4*med)*(T.is_('stave')|T.is_('runner')); k=lay(k,'2a2418',dn*.6); k=lay(k,'4a5a34',dn*ss(.0,.5,fbm(P,1.4,39))*.7); st_=T.is_('stave')*ss(.12,.45,fbm(P*A(.8,.9,.25).astype(F),1.3,41)+.1*med); k=lay(k,'5c1226',st_*.65); fs=s-sid; jt=T.is_('stave')*ss(.05,.0,np.minimum(fs,1-fs)); k=lay(k,'120a06',jt*.8); k=lay(k,'c8a878',T.is_('oak')*ss(.1,.0,np.minimum(s,1-s))*.6)
    tw_=np.zeros(n,F); qs=T.is_('stave'); aa=np.arctan2(P[:,0],P[:,2]-CZ); 
    if qs.any(): tw_=qs*np.maximum.reduce([words((y-Y0)/(Y1-Y0),(aa-.10)/1.0,'SOLD',.30,.10,.56,.45,2)*(aa>0),words(1-(y-Y0)/(Y1-Y0),(-aa-.10)/1.0,'NOT EMPTY',.40,.10,.80,.40,2)*(aa<0)])*ss(-.5,.0,med+.5*fine)
    qd=T.is_('door'); out=(T.n@DN.astype(F))<0; u,v=np.where(out,1-s,s),1-t; r=np.hypot(u-.5,v-.5); # seen from outside, the lettering runs from the hinge
    if qd.any(): tw_=np.maximum(tw_,qd*np.maximum.reduce([out*words(u,v,'IV',.36,.20,.64,.46,6),out*words(u,v,'ASLEEP',.24,.54,.76,.64,3),out*words(u,v,'DO NOT KNOCK',.24,.69,.76,.75,2),(~out)*words(u,v,'BACK SOON',.22,.45,.74,.55,3),ss(.012,.006,np.abs(r-.43)),ss(.006,.003,np.abs(r-.41))])*ss(-.6,-.1,med+.4*fine))
    k=lay(k,'e8e0cc',tw_*.88); c[q]=k[q]; h=np.where(q,-.016*ss(.45,.10,gr_)+.004*fi-.02*jt,h); ro=np.where(q,.68-.25*st_,ro); tr=np.where(q,0,tr)
    q=T.is_('hoop')|T.is_('new'); ic,ih,ir=ironpaint(T,1.6,43,'3a3430','8a4a22'); nw=T.is_('new'); ic=np.where(nw[:,None],mix(np.broadcast_to(hx('9a9ea2'),c.shape),hx('d0d2d2'),np.clip(.5+med,0,1)),ic); dent=ss(.35,.2,cell(P,7.,45)[0])*nw; ic=lay(ic,'6a6e72',dent*.6); c[q]=ic[q]; h=np.where(q,np.where(nw,-.012*dent,ih),h); ro=np.where(q,np.where(nw,.25,ir),ro); tr=np.where(q,0,tr); q=T.is_('brass'); c[q]=lay(mix(np.broadcast_to(hx('7a5a22'),c.shape),hx('d8ac54'),np.clip(.5+.8*med,0,1)),'3a6a58',ss(.1,.6,med)*.6)[q]; ro=np.where(q,.3,ro); h=np.where(q,.001*fine,h); tr=np.where(q,0,tr)
    q=T.is_('apron'); k=mix(np.broadcast_to(hx('6a3e1e'),c.shape),hx('9a6634'),np.clip(.4+.7*med+.3*fine,0,1)); k=lay(k,'2a160a',ss(.35,.05,ridged(P,2.2,47,4))*.5); ed=np.minimum(np.minimum(s,1-s),np.minimum(t,1-t)); k=lay(k,'e0c890',(np.abs(ed-.035)<.008)*(np.sin((s+t)*160)>-.2)*.9); k=lay(k,'4a0e1e',ss(.1,.5,fbm(P,1.5,49))*.6); c[q]=k[q]; h=np.where(q,.006*fine-.012*ss(.35,.05,ridged(P,2.2,47,4)),h); ro=np.where(q,.6,ro); tr=np.where(q,.05,tr)
    return c,h,ro,em,tr
run(b,paint,[((8.5,11.5,6.0),(0,-1.2,2.4),46),((1.8,7.6,4.2),(0,.9,3.0),44),((-9.5,1.5,7.5),(0,-2.6,2.6),46),((3.6,4.6,1.3),(.4,1.0,2.4),48)],ao=1.,bump=.7)
