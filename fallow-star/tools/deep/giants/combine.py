"""The Combine, sixteen units (two hundred metres): what the Threshing Floor is threshed by. Red paint over rust over something that was never iron. Thirteen units of reel turn in front of it, six bars of hooked fingers; behind them teeth that go from side to side; behind those a screw, and behind that a throat with a light on in it. Two great lamps. A cab, with a seat, and the door open. It works in straight rows, at night, and there is only night."""
from giantkit import *
b=Beast('combine'); b.bone('root',(0,0,3.4),(0,1,3.4)); b.chain('back',[(0,-1.,3.4),(0,-4.2,3.3),(0,-7.0,2.9),(0,-9.4,2.3)],'root'); b.bone('head',(0,3.8,2.2),(0,5.6,1.6),'root'); W=6.4
# the body: hoop after hoop of plate over a dark hide
S=dome([(4.6,2.0,2.5,1.5),(3.2,2.7,3.7,1.4),(1.0,3.05,4.3,1.3),(-1.6,3.0,4.1,1.3),(-4.4,2.6,3.4,1.3),(-7.,1.9,2.5,1.2),(-9.2,1.0,1.4,1.1),(-10.4,.35,.5,1.2)],.72)
bw=b.along('back'); 
def bodyw(v): o=bw(v); k=ss(-1.6,.2,v[:,1]); o={a:c*(1-k) for a,c in o.items()}; o['root']=k; return o
b.sculpt('hide',lambda x,y,z:smin(smin(ell(x,y,z,(0,1.2,3.0),(2.75,4.2,2.3)),ell(x,y,z,(0,-3.2,2.9),(2.5,4.6,2.0)),.6),ell(x,y,z,(0,-7.6,2.1),(1.3,3.0,1.1)),.6)+.06*noise(x,y,z,1.4,3),(-3.,-10.8,.5),(3.,5.6,5.6),.12,12000,True,w=bodyw,dens=.6)
for i in range(13): y=4.4-i*1.12; band(b,'plate',S,y,1.55,.97,(0.,-.55,.55),.12,.05,.10-.004*i,.16,.07,bodyw,.10,15,i,10,61,1.,.10)
for i in range(120): # rivets
    j=i//10; a=((i%10)-4.5)/4.9*.93; y=4.15-j*1.12; p=S(a,max(y,-9.5)); n=S.N(a,max(y,-9.4)); b.ball('rivet',p+n*.16,.075,8,5,bodyw,.8,ax=n)
# legs like tracks: twenty-two short ones, in skirts of rubber
n0=len(b.parts)
for i in range(11):
    y=3.0-i*1.05; x=2.5-.012*(i-3)**2; b.chain(f'leg{i:02d}_R',[(x*.86,y,1.9),(x+.75,y+.05,1.55),(x+.85,y-.05,0.02)],'root' if i<4 else f'back_{min((i-4)//3,2):02d}'); w=b.along(f'leg{i:02d}_R'); Q=path([(x*.8,y,1.95),(x+.70,y+.05,1.6),(x+.90,y,.9),(x+.85,y-.05,.12)],16); t=np.linspace(0,1,16); b.tube('hide',Q,np.interp(t,[0,.4,.8,1],[.42,.44,.34,.40])*(1+.10*np.sin(t*24)),12,w,.6); a=np.linspace(0,2*pi,17); b.sheet('rubber',np.stack([np.stack([x+.86+q*np.cos(a),y-.05+q*1.15*np.sin(a),z+0*a],-1) for q,z in((.30,.42),(.46,.34),(.52,.16),(.50,.02),(.05,.0))]),.03,f'leg{i:02d}_R_01',.7); [b.spike('iron',A(x+.86+.42*math.cos(e),y-.05+.48*math.sin(e),.10),A(x+.86+.85*math.cos(e),y-.05+.95*math.sin(e),-.02),.10,(0,0,.10),6,4,f'leg{i:02d}_R_01',dens=.6) for e in(-.5,.3,1.1,1.9)]
# cheeks: the great pointed dividers at either end of the header, and the lamps
DV=[(W-.3,2.2,2.2),(W+.05,4.4,2.6),(W+.15,6.4,2.3),(W+.05,8.6,1.2),(W-.15,10.4,.35)]; Q=path(DV,34); t=np.linspace(0,1,34); b.tube('plate',Q,np.interp(t,[0,.2,.5,.8,1],[.5,.62,.60,.34,.03]),18,'head',1.,flat=np.interp(t,[0,.2,.5,.8,1],[1.3,1.9,1.7,.85,.05]),up=(1,0,0)); b.tube('iron',Q+A(.0,.0,.05)+np.array([0,0,1.])*np.interp(t,[0,.2,.5,.8,1],[1.35,1.95,1.75,.90,.08])[:,None],.09,6,'head',.6)
b.chain('lamp_R',[(1.9,2.8,5.0),(2.35,3.9,6.1),(2.35,4.9,6.3)],'root'); b.tube('iron',path([(1.9,2.6,4.6),(2.35,3.8,6.0),(2.35,4.7,6.3)],14),.24,10,b.along('lamp_R'),.8); a=np.linspace(0,2*pi,41); c=A(2.35,4.9,6.3); LP=np.stack([np.stack([c[0]+q*np.cos(a),c[1]+d+0*a,c[2]+q*np.sin(a)],-1) for q,d in((.10,-.55),(.62,-.40),(.92,0),(1.0,.42),(1.08,.50),(1.02,.58),(.93,.46))]); b.sheet('iron',LP,.04,'lamp_R_01',1.); b.ball('lens',c+A(0,.30,0),.94,36,14,'lamp_R_01',1.6,sq=(1,.42,1),ax=(0,1,0)); [b.tube('iron',path([c+A(.95*math.cos(e),.55,.95*math.sin(e)),c+A(.5*math.cos(e),.80,.5*math.sin(e)),c+A(0,.86,0)],7),.035,5,'lamp_R_01',.5) for e in np.linspace(0,2*pi,9)[:-1]]
for j,(x,y,z,r) in enumerate(((1.25,4.6,4.3,.34),(.75,4.9,4.0,.20),(1.65,4.45,3.9,.18),(1.05,4.95,3.5,.14),(.55,4.95,4.45,.14))): b.ball('eye',(x,y-.12,z),r,20,14,'root',1.5,ax=(.25,1,.05)); b.sheet('hide',np.stack([np.stack([x+q*np.cos(a),y-.16+d+0*a,z+q*np.sin(a)],-1) for q,d in((r*1.5,-.15),(r*1.35,.06),(r*1.02,.10),(r*.9,-.02))]),.03,'root',.8)
mirror_bones(b); b.mirror(n0)
# the face between: a brow of plate, a throat with rings of teeth
def face(x,y,z): d=ell(x,y,z,(0,3.6,3.2),(2.9,1.9,2.5)); d=smax(d,-rc(x,y,z,(0,1.2,2.2),(0,6.4,1.5),1.05,1.85),.25); return d+.05*np.abs(noise(x,y,z,2.2,5))
b.sculpt('hide',face,(-3.1,1.6,.4),(3.1,5.7,5.9),.085,15000,True,w='root')
for k,(y,r,n) in enumerate(((5.0,1.50,20),(4.2,1.25,17),(3.4,1.05,14))):
    zc=1.55+.14*(5.0-y); b.bone(f'ring{k}',(0,y,zc),(0,y+.8,zc),'root')
    for i in range(n): e=2*pi*i/n+k*.3; d=A(math.cos(e),0,math.sin(e)); p=A(0,y,zc)+d*r; b.spike('tooth',p+d*.15,p-d*r*.50+A(0,-.30,0),.17,(0,.12,0),7,6,f'ring{k}',flat=.6,up=(0,1,0))
b.ball('ember',(0,2.2,2.0),.95,20,12,'root',.8)
# header: trough, screw, knife, reel
u=np.linspace(-1,1,49)[None]; an=np.linspace(-.35,2.55,13)[:,None]; TR=np.stack([u*W*np.ones_like(an),5.7-1.35*np.sin(an)+.0*u,1.55-1.25*np.cos(an)+0*u],-1); kk=(np.abs(u)*W<1.75)&(an>1.1); TR=np.where(kk[...,None],TR+A(0,-.55,0)*0,TR); 
for sx in(-1,1): uu=np.linspace(1.75/W,1,25)[None]*sx; b.sheet('plate',np.stack([uu*W*np.ones_like(an),5.7-1.35*np.sin(an)+0*uu,1.55-1.25*np.cos(an)+0*uu],-1),.10,'head',.9,np.stack(np.broadcast_arrays(np.abs(uu),(an+.35)/2.9),-1))
b.sheet('plate',np.stack([u*W*np.ones((4,1)),5.7+np.linspace(-.2,1.0,4)[:,None]+0*u,np.linspace(.28,.20,4)[:,None]+0*u],-1),.08,'head',.8); board(b,'plate',(-W,4.35,2.75),(W,4.35,2.75),.5,.34,'head',n=20)
b.bone('screw',(0,5.5,1.45),(1.,5.5,1.45),'head'); b.tube('iron',np.stack([A(x,5.5,1.45) for x in np.linspace(-W+.2,W-.2,12)]),.34,16,'screw',.8)
for sx in(-1,1): th=np.linspace(0,2*pi*6.5,260); x=np.linspace(W-.25,.9,260); R=np.array([.30,.62,.92,1.0]); b.sheet('blade',np.stack([np.stack([sx*x,5.5+r*np.cos(th),1.45+r*np.sin(th)*1.0],-1) for r in R]),.05,'screw',.8,np.stack(np.broadcast_arrays(np.linspace(0,1,4)[:,None],np.linspace(0,1,260)[None]),-1))
b.bone('knife',(0,6.75,.24),(1,6.75,.24),'head')
for i in range(40): x=-W+.2+i*(2*W-.4)/39; b.sheet('blade',np.array([[[x-.16,6.55,.30],[x+.16,6.55,.30]],[[x-.11,6.85,.30],[x+.11,6.85,.30]],[[x-.01,7.20,.29],[x+.01,7.20,.29]]]),.03,'knife',1.)
for i in range(27): x=-W+.1+i*(2*W-.2)/26; b.spike('iron',(x,6.4,.12),(x,7.75,.30),.12,(0,0,-.05),7,6,'head',dens=.8,flat=.7)
C=A(0,7.0,3.15); b.bone('reel',tuple(C),tuple(C+A(1,0,0)),'head'); b.tube('iron',np.stack([C+A(x,0,0) for x in np.linspace(-W+.1,W-.1,10)]),.20,12,'reel',.8); RR=2.35
for i in range(6):
    e=i*pi/3; d=A(0,math.cos(e),math.sin(e)); q=C+d*RR; b.bone(f'bar{i}',tuple(q),tuple(q+A(1,0,0)),'reel'); board(b,'paintr',q-A(W-.25,0,0),q+A(W-.25,0,0),.30,.16,'reel',up=tuple(d),n=18,seed=i)
    for x in(-W+.3,-W/2,0,W/2,W-.3): b.tube('paintr',np.stack([C+A(x,0,0),C+d*RR*.5+A(x,0,0),q+A(x,0,0)]),np.array([.13,.09,.11]),7,'reel',.7)
    for j in range(22): # the fingers
        x=-W+.5+j*(2*W-1.0)/21; o=q+A(x,0,0); g=A(0,0,-1.); K=[o,o+g*.45+A(0,-.02,0),o+g*.85+A(0,-.12,0),o+g*1.15+A(0,-.42,0)]; Q=path(K,11); t=np.linspace(0,1,11); b.tube('finger',Q,.105*np.interp(t,[0,.36,.4,.7,.74,1],[1,.85,1.1,.8,1.0,.55]),7,f'bar{i}',.7); b.spike('tooth',Q[-1],Q[-1]+A(0,-.30,-.02),.055,(0,0,-.04),6,4,f'bar{i}',dens=.6)
for sx in(-1,1):
    b.tube('iron',np.stack([A(sx*(W+.12),4.2,2.9),A(sx*(W+.14),5.8,3.4),C+A(sx*(W+.12),0,0)]),.18,8,'head',.7); a=np.linspace(0,2*pi,49); b.sheet('paintr',np.stack([np.stack([0*a+C[0]+sx*(W+.02),C[1]+q*np.cos(a),C[2]+q*np.sin(a)],-1) for q in(RR*.80,RR*.86,RR*.90)]),.07,'reel',.7)
# the cab: glass, a seat, a coat on a hook, the light on
CX,CY,CZ=0.,.3,5.35; b.bone('cab',(CX,CY,CZ),(CX,CY,CZ+1),'root')
for sx in(-1,1):
    for sy in(-1,1): board(b,'paintr',(CX+sx*1.0,CY+sy*.95,CZ),(CX+sx*.92,CY+sy*.85,CZ+2.05),.16,.16,'cab',up=(0,1,0))
    board(b,'paintr',(CX+sx*1.0,CY-.95,CZ+.75),(CX+sx*1.0,CY+.95,CZ+.75),.12,.12,'cab')
board(b,'paintr',(CX,CY-1.25,CZ+2.12),(CX,CY+1.25,CZ+2.12),2.4,.18,'cab',n=6); board(b,'paintr',(CX,CY-1.05,CZ+.02),(CX,CY+1.05,CZ+.02),2.2,.16,'cab',n=6); board(b,'paintr',(-1.,CY+.95,CZ+.75),(1.,CY+.95,CZ+.75),.12,.12,'cab',up=(0,1,0)); board(b,'paintr',(-1.,CY-.95,CZ+.75),(1.,CY-.95,CZ+.75),.12,.12,'cab',up=(0,1,0)); [board(b,'plate',(x,CY+.96,CZ+.05),(x,CY+.96,CZ+.72),.42,.06,'cab',up=(0,1,0)) for x in(-.76,-.25,.25,.76)]
b.sculpt('seat',lambda x,y,z:smin(ell(x,y,z,(0,CY-.35,CZ+.55),(.48,.46,.14)),ell(x,y,z,(0,CY-.80,CZ+1.0),(.42,.12,.52)),.12),(-.6,CY-1.1,CZ+.3),(.6,CY+.3,CZ+1.65),.04,2200,False,w='cab',dens=1.); b.tube('iron',path([(0,CY+.55,CZ+.1),(0,CY+.30,CZ+.95)],5),.05,6,'cab',.8); a=np.linspace(0,2*pi,33); b.tube('iron',np.stack([.34*np.cos(a),CY+.27+.14*np.sin(a)*0-.10*np.sin(a),CZ+.98+.32*np.sin(a)*.5],-1),.035,6,'cab',.8); b.ball('ember',(0,CY,CZ+1.95),.13,14,8,'cab',1.); u=np.linspace(-1,1,13)[None]; v=np.linspace(0,1,11)[:,None]; b.sheet('coat',np.stack([.72+.16*u*(.5+.6*v),CY-.82+.10*np.cos(u*2.4)+.03*np.sin(u*9)*v,CZ+1.75-1.15*v+0*u],-1),.03,'cab',1.)
# straw and smoke at the back
b.tube('iron',path([(1.4,-2.2,5.2),(1.5,-2.3,7.2),(1.55,-2.6,8.1),(1.6,-3.1,8.4)],16),.22,12,'root',.8); r=np.random.default_rng(6)
def straw(P0,n,sp,w):
    for i in range(n): d=unit(r.normal(size=3)+A(*sp)); p=A(*P0)+r.normal(size=3)*A(.5,.35,.3); l=r.uniform(.6,1.8); b.tube('straw',path([p,p+d*l*.6,p+d*l+A(0,0,-.3*l)],5),np.array([.04,.035,.03,.02,.01]),4,w,.4)
straw((0,-10.2,1.9),70,(0,-1.6,.2),'back_02'); straw((-3.6,5.6,.9),40,(0,.6,.8),'head'); straw((4.2,5.7,.8),40,(0,.7,.7),'head'); straw((0,4.4,5.2),34,(0,.3,1.),'root')
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.45,3); med=fbm(P,1.6,5); fine=fbm(P,8,7,4); em=np.zeros(len(P),F); tr=np.zeros(len(P),F); rx,rh,rr=ironpaint(T,.8,9,'2a211e','7a3e1e','a3241c'); edge=np.maximum(ss(.80,1.,t),ss(.10,.0,t)*.6)*T.is_('plate'); rx=lay(rx,'4a2616',edge*ss(-.3,.4,med)*.9); run_=ss(.45,.75,fbm(np.stack([P[:,0]*2.2,P[:,1]*2.2,P[:,2]*.35],1),1.,15,4)+.15); rx=lay(rx,'3a1a10',run_*.5); rx=lay(rx,'6f6240',ss(.0,.6,big+.3*med)*ss(.2,.9,T.n[:,2])*.45); c,h,ro=rx,rh+.012*ridged(P,1.4,17,3),rr
    ir,ih,iro=ironpaint(T,1.,19); q=T.is_('iron')|T.is_('rivet'); c[q]=ir[q]; h=np.where(q,ih,h); ro=np.where(q,iro,ro); q=T.is_('blade'); bc=mix(np.broadcast_to(hx('4a3a32'),c.shape),hx('c9c4b8'),ss(.55,.98,s)*.8+.1); bc=lay(bc,'7a3a1c',ss(.0,.5,med)*.5); c[q]=bc[q]; ro=np.where(q,.3,ro)
    hc,hh,hr=skinpaint(T,'2a2023','100a0c','5a4344',.55,21,1.,1.); hc=lay(hc,'6a2a2a',ss(.1,.6,med)*.35); ins=T.is_('hide')&(np.hypot(P[:,0],P[:,2]-1.7)<1.75)&(P[:,1]>1.5); hc=lay(hc,'7a2018',ins*.8); q=T.is_('hide'); c[q]=hc[q]; h=np.where(q,hh,h); ro=np.where(q,np.where(ins,.18,hr),ro); em=np.where(ins,.35*ss(4.9,2.6,P[:,1]),em); q=T.is_('rubber'); c[q]=mix(np.broadcast_to(hx('1a1918'),c.shape),hx('4a443c'),np.clip(.4+med,0,1))[q]; ro=np.where(q,.85,ro)
    q=T.is_('paintr'); pr,ph,prr=ironpaint(T,1.1,23,'2c2420','8a4a22','d8b23a'); c[q]=pr[q]; h=np.where(q,ph,h); ro=np.where(q,prr,ro); q=T.is_('finger'); fc,fh,fr=oldskin(T,'b79a86',2.2,25,.6,.6,1.6,1.); fc=lay(fc,'5a3a34',ss(.3,.0,s)*.6); c[q]=fc[q]; h=np.where(q,fh,h); ro=np.where(q,fr,ro); q=T.is_('tooth'); c[q]=mix(np.broadcast_to(hx('6a5236'),c.shape),hx('efe2c2'),ss(.1,.7,s))[q]; ro=np.where(q,.25,ro); h=np.where(q,.004*np.sin(t*40),h)
    q=T.is_('lens'); R=s; lc=mix(np.broadcast_to(hx('fff2cc'),c.shape),hx('e8b050'),ss(.0,.45,R)); lc=lay(lc,'8a5a20',(np.abs(((P[:,0]*4)%1)-.5)<.08)*.35); c[q]=lc[q]; em=np.where(q,1.-.4*ss(.15,.5,R),em); ro=np.where(q,.08,ro); q=T.is_('ember'); c[q]=hx('ff8a3a'); em=np.where(q,.8,em); q=T.is_('seat'); sc,sh,sr=skinpaint(T,'5a3424','24120c','8a6044',1.6,31,1.,1.); c[q]=sc[q]; h=np.where(q,sh,h); q=T.is_('coat'); kc,kh,kr=clothpaint(T,'3a4450','1c222a',1.,33,40); c[q]=kc[q]; q=T.is_('straw'); c[q]=mix(np.broadcast_to(hx('8a6e2c'),c.shape),hx('e2c878'),np.clip(.5+med,0,1))[q]; c,h,ro=eyepaint(T,c,h,ro,'eye','c8341e',.10,True); return c,h,ro,em,tr
run(b,paint,[((15,21,8),(0,2.5,2.8),34),((2.5,14.5,3.4),(0,4.5,2.8),34),((-16,-13,9),(0,-1.5,3),34),((4.4,6.6,8.2),(0,1.2,5.9),40)],ao=2.4,bump=.6)
