"""The Haywain, fourteen units (a hundred and thirty metres): a hermit crab that found a farm cart when it was small, or the cart was larger then. Six legs, one claw kept for carrying the lantern. On the cart: a load of weed under a sheet, a stable door with the light on, a stovepipe, a ladder, shelves of things in jars, and a board that says OPEN. It keeps to the road. It has never been seen to stop anywhere else."""
from giantkit import *
b=Beast('haywain'); b.bone('root',(0,0,4.6),(0,1,4.6)); b.bone('cart',(0,-1.2,5.4),(0,-1.2,7.),'root')
# the cart
FL=5.6; X_,Y0,Y1=2.35,-6.4,3.2
for i in range(9): x=-X_+.26+i*(2*X_-.52)/8; board(b,'board',(x,Y0,FL),(x,Y1+.1*math.sin(i*2),FL),.50,.16,'cart',seed=i,n=16)
for y in(-5.8,-3.4,-1.0,1.4,2.9): board(b,'board',(-X_-.3,y,FL-.28),(X_+.3,y,FL-.28),.34,.40,'cart',seed=int(y*7+60))
for sx in(-1,1):
    board(b,'board',(sx*(X_+.05),Y0,FL+.15),(sx*(X_+.05),Y1,FL+.15),.24,.40,'cart',seed=sx+20,n=14); board(b,'paintw',(sx*(X_+.62),Y0+.2,FL+1.75),(sx*(X_+.62),Y1-.2,FL+1.75),.20,.34,'cart',seed=sx+24,n=14); board(b,'paintw',(sx*(X_+.34),Y0+.1,FL+.95),(sx*(X_+.34),Y1-.1,FL+.95),.14,.26,'cart',seed=sx+28,n=14)
    for i in range(13): y=Y0+.35+i*.72; b.tube('board',np.stack([A(sx*(X_+.05),y,FL+.2),A(sx*(X_+.33),y,FL+.95),A(sx*(X_+.64),y,FL+1.85)]),.085,7,'cart',.7)
    for y in(-4.4,1.3): nm=f'wh{"R" if sx>0 else "L"}{"B" if y<0 else "F"}'; b.bone(nm,(sx*(X_+.9),y,FL-.75),(sx*(X_+1.6),y,FL-.75),'cart'); wheel(b,'paintw',(sx*(X_+.95),y,FL-.75),2.05 if y<0 else 1.65,(sx,0,0),nm,14 if y<0 else 12,.34)
for y,s_ in((Y0,-1),(Y1,1)): # ladders fore and aft
    for sx in((-.8,0,.8) if s_<0 else(-.92,-.66,.66,.92)): b.tube('board',path([(sx*X_,y,FL),(sx*X_,y+s_*.35,FL+1.5),(sx*X_,y+s_*.95,FL+3.1)],6),.11,7,'cart',.7)
    for k in range(5):
        z=FL+.45+k*.62
        for g0,g1 in (((-X_-.1,X_+.1),) if s_<0 else ((-X_-.1,-1.45),(1.45,X_+.1))): board(b,'board',(g0,y+s_*(.10+.17*k),z),(g1,y+s_*(.10+.17*k),z),.16,.14,'cart',seed=k+40)
for y in(-4.4,1.3): b.tube('iron',np.stack([A(-X_-1.2,y,FL-.75),A(0,y,FL-.75),A(X_+1.2,y,FL-.75)]),.16,10,'cart',.6)
# the load, with a room in it
def load(x,y,z):
    d=ell(x,y,z,(0,-1.6,FL+1.7),(3.0,5.1,3.5)); d=smax(d,-(z-FL-.12),.1); d=smin(d,ell(x,y,z,(.2,-3.6,FL+3.4),(2.3,2.5,2.3)),.8); d=d+.16*noise(x,y,z,.9,3)+.10*noise(x,y,z,2.2,5); d=smax(d,-np.maximum(np.maximum(np.abs(x-0)-1.02,np.abs(z-FL-1.45)-1.52),np.abs(y-3.0)-1.6),.06); return d
b.sculpt('hay',load,(-3.6,-7.4,FL-.1),(3.6,3.9,FL+6.3),.12,22000,False,w='cart',dens=.9); r=np.random.default_rng(4)
for i in range(420): # stalks sticking out of it, weed hanging down
    a=r.uniform(0,2*pi); y=r.uniform(-6.2,2.6); zz=r.uniform(FL+.6,FL+5.); q=(y+1.6)/5.1; R_=3.0*math.sqrt(max(.03,1-q*q))*math.sqrt(max(.03,1-((zz-FL-1.7)/3.6)**2)); sg=1 if a<pi else -1; p=A(sg*R_*.92,y,zz)
    if y>1.6 and abs(p[0])<1.3: continue
    d=unit(A(sg*r.uniform(.3,1),r.uniform(-.5,.5),r.uniform(-.8,.7))); l=r.uniform(.4,1.3); b.tube('stalk',path([p-d*.2,p+d*l*.6,p+d*l+A(0,0,-.35*l*l)],5),np.array([.030,.028,.022,.016,.008]),4,'cart',.5)
for i in range(14): # long weed off the back and sides
    sx=r.choice([-1,1]); y=r.uniform(-6.6,2.4); p=A(sx*(X_+.5*r.uniform(.6,1.2)),y,FL+r.uniform(.8,2.2)); l=r.uniform(2.2,4.4); C=[p,p+A(sx*.4,-.1,-.3*l),p+A(sx*.5,-.3,-.65*l),p+A(sx*.4,-.5,-l)]; nm=f'weed{i}'; b.chain(nm,path(C,5),'cart'); Q=path(C,18); t=np.linspace(0,1,18); wd=.16*np.sin(np.clip(t*1.1+.05,0,1)*pi)**.5+.02; sd=unit(A(.2*sx,1,.1)); b.sheet('weed',Q[:,None]+sd[None,None]*(np.linspace(-1,1,5)[None,:,None]*(wd*(1+.3*np.sin(t*26+i)))[:,None,None]),.02,b.along(nm),.6)
# a tarpaulin over the hump, roped
u=np.linspace(-1,1,41)[None]; v=np.linspace(-1,1,41)[:,None]; TX=.1+u*2.75; TY=-3.7+v*2.6; Z=FL+1.7+3.5*np.sqrt(np.clip(1-(TX/3.25)**2-((TY+1.6)/5.6)**2,.02,1)); Z2=FL+3.4+2.45*np.sqrt(np.clip(1-((TX-.2)/2.55)**2-((TY+3.6)/2.75)**2,.0,1)); ZZ=np.maximum(Z,Z2)+.12+.05*np.sin(u*13+v*3)+.05*np.sin(v*11)-.35*np.maximum(np.abs(u),np.abs(v))**6; b.sheet('tarp',np.stack([TX*np.ones_like(ZZ),TY*np.ones_like(ZZ),ZZ],-1),.05,'cart',1.,np.stack(np.broadcast_arrays((u+1)/2,(v+1)/2),-1))
for k in(4,14,26,36): b.tube('rope',np.vstack([[A(-X_-.6,TY[k,0],FL+1.7)],np.stack([TX[0],np.full(41,TY[k,0]),ZZ[k]+.07],-1),[A(X_+.6,TY[k,0],FL+1.7)]]),.055,6,'cart',.6)
# the front of the shop: doorway, half door, counter, jars, lamp, stovepipe, board
yF=3.12; board(b,'paintd',(-1.12,yF,FL+.1),(-1.12,yF,FL+3.0),.26,.3,'cart',up=(0,1,0)); board(b,'paintd',(1.12,yF,FL+.1),(1.12,yF,FL+3.0),.26,.3,'cart',up=(0,1,0)); board(b,'paintd',(-1.35,yF,FL+3.05),(1.35,yF,FL+3.05),.34,.3,'cart',up=(0,1,0)); [board(b,'paintd',(x,yF+.02,FL+.15),(x,yF+.02,FL+1.35),.36,.12,'cart',up=(0,1,0),seed=int(x*10+50)) for x in(-.76,-.38,0,.38,.76)]; board(b,'board',(-1.4,yF+.2,FL+1.45),(1.4,yF+.2,FL+1.45),.75,.12,'cart',up=(0,0,1))
b.sheet('room',np.stack([np.stack([np.linspace(-1,1,9),np.full(9,1.45),np.full(9,z)],-1) for z in np.linspace(FL+.1,FL+2.95,9)]),.02,'cart',.8)
for k,z in enumerate((FL+1.15,FL+1.85,FL+2.45)):
    board(b,'board',(-.95,1.75,z),(.95,1.75,z),.42,.06,'cart'); 
    for i in range(6): x=-.78+i*.31; h=.30+.10*r.random(); b.tube(['jar','jar2','jar3'][(i+k)%3],np.stack([A(x,1.78,z+.04),A(x,1.78,z+.06),A(x,1.78,z+h*.75),A(x,1.78,z+h*.9),A(x,1.78,z+h)]),np.array([.09,.105,.105,.07,.07]),12,'cart',1.4)
b.ball('glow',(0,2.2,FL+2.72),.16,14,9,'cart',1.5); b.tube('iron',path([(-1.5,.2,FL+3.4),(-1.55,.2,FL+5.6),(-1.5,.25,FL+7.2)],12),.24,14,'cart',.8); a=np.linspace(0,2*pi,21); b.sheet('iron',np.stack([np.stack([-1.5+q*np.cos(a),.25+q*np.sin(a),FL+7.25+.45*(1-q/.5)+0*a],-1) for q in(.5,.3,.05)]),.03,'cart',.8)
sg=np.linspace(-1,1,21)[None]; sv=np.linspace(0,1,7)[:,None]; b.sheet('sign',np.stack([sg*1.75*np.ones_like(sv),np.full((7,21),yF+.42),FL+4.15-.95*sv+.14*np.cos(sg*1.3)],-1),.10,'cart',2.2,np.stack(np.broadcast_arrays(1-(sg+1)/2,sv),-1)); [b.tube('iron',path([(x,yF+.1,FL+3.1),(x*1.05,yF+.4,FL+3.3)],5),.05,6,'cart',.6) for x in(-1.2,1.2)]
for i,(x,y,z) in enumerate(((-1.95,3.6,FL+3.3),(1.95,3.6,FL+3.3),(-3.15,-1.4,FL+1.6),(3.15,-1.4,FL+1.6),(-3.15,-5.6,FL+1.6),(3.15,-5.6,FL+1.6),(0,-7.3,FL+2.9))): nm=f'lamp{i}'; b.bone(nm,(x,y,z),(x,y,z-1.),'cart'); lantern(b,(x,y,z),.62,nm)
[b.tube('board',path([(sx*.42,3.55,FL+.1),(sx*.42,4.6,FL-2.6)],5),.06,6,'cart',.7) for sx in(-1,1)]; [b.tube('board',path([(-.42,3.65+.15*k,FL-.3-.40*k),(.42,3.65+.15*k,FL-.3-.40*k)],3),.045,6,'cart',.6) for k in range(6)]
# underneath: the crab
S=dome([(5.6,.25,.35,4.0),(5.0,1.0,.95,3.7),(3.8,1.65,1.35,3.5),(2.0,1.95,1.45,3.5),(0,1.9,1.3,3.6),(-2.,1.5,1.0,3.9),(-4.2,.7,.6,4.3)],.8); 
b.sculpt('shell',lambda x,y,z:smin(smin(ell(x,y,z,(0,2.9,3.9),(1.75,2.7,1.15)),ell(x,y,z,(0,-.8,4.0),(1.7,2.8,1.1)),.5),ell(x,y,z,(0,4.9,4.0),(.95,1.0,.75)),.4)+.05*noise(x,y,z,1.6,7)+.04*np.sin(y*5)*ss(.5,1.4,np.abs(x)),(-2.1,-4.,2.5),(2.1,6.2,5.4),.075,15000,True,w='root')
n0=len(b.parts); b.chain('stalk_R',[(.55,5.5,4.55),(.75,6.0,5.5),(.85,6.2,6.4)],'root'); b.tube('shell',path([(.5,5.3,4.4),(.75,6.0,5.5),(.85,6.2,6.35)],14),np.linspace(.26,.20,14)*(1+.08*np.sin(np.linspace(0,20,14))),12,b.along('stalk_R'),.9); b.ball('eye',(.86,6.24,6.62),.42,24,16,'stalk_R_01',1.6,ax=(.2,1,.1)); b.sheet('shell',np.stack([np.stack([.86+.45*np.sin(q)*np.cos(a),6.22-.05+.45*np.sin(q)*np.sin(a),6.62+.46*np.cos(q)+0*a],-1) for q in np.linspace(.05,1.15,8) for a in [np.linspace(0,2*pi,25)]]),.03,'stalk_R_01',.9)
for j,(y,hx_,kn,ft) in enumerate(((3.4,1.5,(4.6,5.0,6.2),(5.9,6.2,0)),(1.2,1.65,(5.1,1.4,6.6),(6.7,1.6,0)),(-1.2,1.55,(4.7,-2.6,6.2),(6.1,-3.6,0)))): seglimb(b,'shell',f'leg{j}_R',[(hx_,y,3.7),(hx_+1.1,y+.2,4.35),kn,(ft[0]-.1,(kn[1]+ft[1])/2+.2,2.6),ft],[.55,.55,.50,.36,.10],'root',16,.16,.62,flat=.8,dens=1.,spikes=4,sp=.07,seed=j,part2='spine',last=((0,.75),(.2,1.05),(.7,.9),(1.02,.6)))
[b.tube('hair',path([p,p+d*.35,p+d*.6+A(0,0,-.1)],4),.018,4,w_,.4) for p,d,w_ in [(A(4.6+r.uniform(-.4,.4),4.9+r.uniform(-.4,.4),6.1+r.uniform(-.3,.3)),unit(r.normal(size=3)),'leg0_R_02') for _ in range(18)]]
feeler(b,'spine','ant_R',[(.35,5.9,4.4),(1.6,8.0,5.6),(3.4,10.2,5.4),(5.0,12.0,4.2)],.09,.02,'root',5,6,30,.7,22)
mirror_bones(b); b.mirror(n0)
# claws: the small one is folded; the great one carries a lantern out in front
for sx,sc in((1,1.25),(-1,.72)):
    nm='claw_'+('R' if sx>0 else 'L'); K=[(sx*1.2,4.6,3.6),(sx*2.4,5.6,3.3),(sx*2.7,7.2,4.4*(1 if sx>0 else .72)),(sx*1.6,8.8 if sx>0 else 7.9,5.0 if sx>0 else 3.0)]; seglimb(b,'shell',nm,K,[.42*sc,.50*sc,.62*sc,.80*sc],'root',18,.12,.62,flat=.85,spikes=5,sp=.08,seed=9+sx,part2='spine'); p=A(*K[-1]); d=unit(p-A(*K[-2])); sd=unit(np.cross(d,A(0,0,1))); up=np.cross(sd,d); b.bone('palm_'+nm[-1],tuple(p-d*.3),tuple(p+d*1.6*sc),nm+'_02'); b.bone('thumb_'+nm[-1],tuple(p+up*.35*sc),tuple(p+up*.6*sc+d*1.7*sc),'palm_'+nm[-1])
    Q=path([p-d*.4,p+d*.5*sc,p+d*1.5*sc-up*.15*sc,p+d*2.5*sc+up*.05*sc,p+d*3.1*sc+up*.4*sc],26); t=np.linspace(0,1,26); b.tube('shell',Q,sc*np.interp(t,[0,.2,.4,.7,1],[.62,.86,.72,.40,.05]),18,'palm_'+nm[-1],1.1,flat=sc*np.interp(t,[0,.2,.4,.7,1],[.55,.62,.5,.3,.05]),up=up); Q=path([p+up*.55*sc+d*.2*sc,p+d*1.0*sc+up*1.05*sc,p+d*2.1*sc+up*.95*sc,p+d*3.0*sc+up*.5*sc],22); t=np.linspace(0,1,22); b.tube('shell',Q,sc*np.interp(t,[0,.2,.6,1],[.30,.42,.30,.04]),14,'thumb_'+nm[-1],1.1,flat=sc*np.interp(t,[0,.2,.6,1],[.28,.34,.22,.04]),up=up)
    for j in range(9): q=.35+.6*j/9; o=p+d*(.9+2.0*q)*sc+up*.30*sc; b.ball('spine',o,.11*sc*(1.2-.5*q),9,6,'palm_'+nm[-1],.7)
    if sx>0: e=p+d*2.7*sc+up*.1; b.bone('lampH',tuple(e),tuple(e-A(0,0,1)),'palm_R'); lantern(b,tuple(e),1.25,'lampH')
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.5,3); med=fbm(P,1.8,5); fine=fbm(P,9,7,4); c,h,ro=woodpaint(T,'6a553c','2a1e12','9a845f',1.,3,1); em=np.zeros(len(P),F); tr=np.zeros(len(P),F); q=T.is_('board'); 
    g=ridged(np.stack([s*7+med*.2,t*3+P[:,2]*.3,P[:,0]*.4],1),1.,9,4); wc=mix(np.broadcast_to(hx('6a553c'),c.shape),hx('a08c66'),np.clip(.4+.7*med+.4*fine,0,1)); wc=lay(wc,'2a1e12',ss(.5,.15,g)*.7); wc=lay(wc,'4f5f36',ss(.1,.6,med+.3*big)*.4); wh=.02*g+.004*fine
    for nm,pc in(('board',None),('paintw','b8452c'),('paintd','2f6a5c')):
        q=T.is_(nm); cc=wc.copy(); hh=wh.copy(); rr=.75+0*h
        if pc: m=ss(-.30,-.18,fbm(P,2.4,21)*.9-(g-.5)*.7+.12); pcol=np.broadcast_to(hx(pc),c.shape)*(.85+.25*med)[:,None]; cc=mix(cc,pcol,m); hh=hh*(1-.6*m)+.012*m; rr=np.where(m>.5,.42,rr)
        c[q]=cc[q]; h=np.where(q,hh,h); ro=np.where(q,rr,ro)
    q=T.is_('hay'); st=ridged(P*A(1,1,.5).astype(F),3.2,23,4); s2=ridged(P*A(.5,1.,1.).astype(F),7.,25,3); hc=mix(np.broadcast_to(hx('6f5a22'),c.shape),hx('d2b056'),np.clip(.35+.5*med+.6*(st-.4),0,1)); hc=lay(hc,'2e2610',ss(.45,.15,st)*.75); hc=lay(hc,'5a6e2c',ss(.05,.5,big+.4*med)*.55); hc=lay(hc,'f0dc90',ss(.75,.95,s2)*.5); c[q]=hc[q]; h=np.where(q,.05*st+.03*s2,h); ro=np.where(q,.85,ro); q=T.is_('stalk'); c[q]=mix(np.broadcast_to(hx('8a6e2c'),c.shape),hx('e8cf80'),np.clip(.5+med,0,1))[q]
    q=T.is_('weed'); c[q]=mix(np.broadcast_to(hx('3a4a1e'),c.shape),hx('8a9a3c'),ss(.0,1.,t))[q]; tr=np.where(q,.7,tr); ro=np.where(q,.3,ro); q=T.is_('tarp'); tc,th,tr_=clothpaint(T,'4a6450','24362c',1.,31,60,'6a5a3c'); e=np.minimum(np.minimum(s,1-s),np.minimum(t,1-t)); tc=lay(tc,'d8c8a0',ss(.004,.0,np.abs(e-.03))*.8); pt=(np.abs(s-.68)<.10)&(np.abs(t-.35)<.09); tc[pt]=lay(np.broadcast_to(hx('8a4a3a'),c.shape).copy(),'5a2a22',ss(-.3,.4,med))[pt]; c[q]=tc[q]; h=np.where(q,th,h); ro=np.where(q,.8,ro)
    q=T.is_('rope'); c[q]=mix(np.broadcast_to(hx('8a7a54'),c.shape),hx('4a3e26'),.5+.5*np.sin(s*420+t*6.28*2))[q]; ic,ih,ir=ironpaint(T,1.,33); q=T.is_('iron'); c[q]=ic[q]; h=np.where(q,ih,h); ro=np.where(q,ir,ro); q=T.is_('room'); c[q]=lay(np.broadcast_to(hx('8a5a30'),c.shape).copy(),'3a2412',ss(.2,.6,np.abs(((P[:,0]*3)%1)-.5)*2-.4))[q]; em=np.where(q,.10*np.exp(-((P[:,0])**2+(P[:,2]-FL-2.4)**2)),em)
    for nm,col in(('jar','7ad0a0'),('jar2','f0a050'),('jar3','c878d8')): q=T.is_(nm); c[q]=hx(col); em=np.where(q,.16*(s<.75),em); ro=np.where(q,.08,ro)
    q=T.is_('sign'); w=words(np.where(T.n[:,1]<0,1-s,s),t,'OPEN',.14,.20,.86,.80,3); sc=wc.copy(); sc=mix(sc,np.broadcast_to(hx('e9dcbc'),c.shape)*(.85+.2*med)[:,None],ss(-.35,-.2,fbm(P,2.,35)+.1)); sc=lay(sc,'9a1f1a',w); fr=np.minimum(np.minimum(s*3.6,(1-s)*3.6),np.minimum(t,1-t)); sc=lay(sc,'2f6a5c',ss(.11,.09,fr)*.95); c[q]=sc[q]; em=np.where(q,.035,em)
    cc,ch,cr=shellpaint(T,'8a4a34','3a1c18','d89a6a','4f5f34','a8542c',.8,7,37,.4,.9,1.2); an=(P[:,2]*1.1+med)%1; cc=lay(cc,'e8d8b8',ss(.12,.05,np.abs(an-.5))*T.is_('shell')*ss(.6,1.6,np.abs(P[:,0])-1.8)*.55); q=T.is_('shell'); c[q]=cc[q]; h=np.where(q,ch,h); ro=np.where(q,cr,ro); q=T.is_('spine'); c[q]=mix(np.broadcast_to(hx('4a2a20'),c.shape),hx('e8d0a8'),ss(.2,.9,s))[q]; ro=np.where(q,.35,ro); q=T.is_('hair'); c[q]=hx('6a5a3a'); q=T.is_('glow'); c[q]=hx('ffc464'); em=np.where(q,1.,em); c,h,ro=eyepaint(T,c,h,ro,'eye','d8a43a',.10,True); return c,h,ro,em,tr
run(b,paint,[((15,18,9),(0,0,5),34),((3.5,11,8.6),(0,3,7.8),40),((-17,-10,8),(0,-1,5),34),((9,13,3.),(1.,5.5,5),38)],ao=2.,bump=.7)
