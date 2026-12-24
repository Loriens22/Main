"""Mrs. Frost, six units (thirty-six metres): a water bear that went into the icebox and liked it. Eight feet in eight knitted mittens, joined by a string so that none gets lost; a shawl; a snout with a ring of plates that opens like a flower, and out of it, when she yawns, comes the weather. On her back it has snowed for so long that somebody has built a hut."""
from giantkit import *
b=Beast('frost'); rr=np.random.default_rng(17); b.bone('root',(0,-.4,1.75),(0,.6,1.75))
SP_=[(0,-2.55,1.55),(0,-1.55,1.80),(0,-.45,1.92),(0,.70,1.88),(0,1.70,1.72)]; b.chain('back',SP_[2:],'root'); b.chain('rump',SP_[2::-1],'root'); b.bone('head',(0,1.70,1.72),(0,2.75,1.52),'back_01')
bw=b.along('back'); rw=b.along('rump')
def bodyw(v):
    f=ss(-.75,-.15,v[:,1]); h=ss(1.75,2.25,v[:,1]); o={k:c*f*(1-h) for k,c in bw(v).items()}
    for k,c in rw(v).items(): o[k]=o.get(k,0)+c*(1-f)
    o['head']=h; return o
# ---- the body: six rolls, each hanging over the next, soft underneath
SEG=[(-2.75,.72,.78,1.42),(-1.90,1.16,1.18,1.62),(-.90,1.42,1.40,1.80),(.15,1.46,1.42,1.84),(1.15,1.28,1.24,1.76),(1.98,.98,.96,1.62)]
def trunk(x,y,z):
    d=9.
    for i,(yc,rx,rz,zc) in enumerate(SEG): e=ell(x,y,z,(0,yc,zc),(rx,.74,rz)); d=smin(d,e,.13) if i else e
    d=smin(d,ell(x,y,z,(0,-.4,1.50),(1.10,2.4,1.05)),.25); 
    for i,(yc,rx,rz,zc) in enumerate(SEG[:5]): # a crease between
        ym=(yc+SEG[i+1][0])/2; q=np.sqrt((x/((rx+SEG[i+1][1])/2))**2+((z-1.72)/((rz+SEG[i+1][2])/2))**2); d=d+.10*np.exp(-((y-ym)/.085)**2)*ss(.6,.95,q)
    return d
def headf(x,y,z):
    a=np.abs(x); d=ell(x,y,z,(0,2.55,1.55),(.80,.62,.74)); d=smin(d,ell(a,y,z,(.46,2.72,1.38),(.36,.36,.34)),.20); d=smin(d,rc(x,y,z,(0,2.95,1.50),(0,3.34,1.44),.46,.40),.22); d=smin(d,ell(a,y,z,(.36,2.80,1.92),(.28,.30,.24)),.16); return d
MO=A(0,3.42,1.435)
def skin(x,y,z): d=smin(trunk(x,y,z),headf(x,y,z),.16); d=smax(d,-rc(x,y,z,(0,3.0,1.48),(0,3.9,1.40),.20,.34),.05); return d+.028*noise(x,y,z,2.1,3)+.010*noise(x,y,z,6.,5)
b.sculpt('hide',skin,(-1.7,-3.7,.05),(1.7,3.95,3.5),.040,46000,False,w=bodyw,dens=1.15)
# the ring about the mouth: twelve plates that fold out like petals, and inside them three rows of pegs
for i in range(12):
    e=i*pi/6+pi/12; d=A(math.cos(e),0,math.sin(e)); o=MO+d*.36; b.bone(f'pet{i:02d}',tuple(o),tuple(o+A(0,.34,0)),'head'); s_=A(-math.sin(e),0,math.cos(e)); v=np.linspace(0,1,10)[:,None]; u=np.linspace(-1,1,9)[None]; wd=np.interp(v,[0,.35,.8,1],[.100,.125,.085,.02]); b.sheet('petal',o+A(0,1,0)*(v*.42)[...,None]+d*(.05*np.sin(v*2.6)-.12*v*v-.028*u*u)[...,None]+s_*(u*wd)[...,None],.040,f'pet{i:02d}',1.5,np.stack(np.broadcast_arrays(np.abs(u),v),-1))
a=np.linspace(0,2*pi,49); b.sheet('gum',np.stack([MO+A(0,yy,0)+np.stack([r*np.cos(a)*(1+.05*np.cos(a*6)),0*a,r*np.sin(a)*(1+.05*np.cos(a*6))],-1) for yy,r in((.03,.37),(.02,.30),(-.10,.265),(-.28,.25),(-.50,.23),(-.75,.18),(-.92,.08),(-.95,.0))]),.03,'head',1.3,np.stack(np.broadcast_arrays(a[None]/(2*pi),np.linspace(0,1,8)[:,None]),-1))
for r_ in range(3):
    for i in range(16-2*r_): e=2*pi*i/(16-2*r_)+r_*.2; d=A(math.cos(e),0,math.sin(e)); o=MO+A(0,-.08-.17*r_,0)+d*(.262-.012*r_); b.spike('tooth',o,o-d*.13+A(0,.05,0),.040,(0,.02,0),8,6,'head',dens=1.2)
b.chain('tongue',[tuple(MO+A(0,-.75,-.08)),tuple(MO+A(0,-.35,-.13)),tuple(MO+A(0,.02,-.17))],'head'); q=path([MO+A(0,-.80,-.08),MO+A(0,-.35,-.13),MO+A(0,.03,-.17)],14); t=np.linspace(0,1,14); b.tube('tongue',q,np.interp(t,[0,.7,1],[.13,.12,.05]),14,b.along('tongue'),1.2,flat=np.interp(t,[0,.7,1],[.08,.05,.02]))
# ---- eyes: small, black, wet and kind, under lids; spectacles on a chain, frosted at the edge
for sx,s_ in((1,'R'),(-1,'L')):
    c=A(sx*.455,2.985,1.885); ax=unit(A(sx*.46,.80,.30)); b.bone('eye_'+s_,tuple(c),tuple(c+ax*.3),'head'); b.ball('eye',c,.135,26,16,'eye_'+s_,2.4,ax=ax)
    for nm,sg in(('lidu_',1),('lidd_',-1)): b.bone(nm+s_,tuple(c),tuple(c+A(sx*.3,0,0)),'head'); th=np.linspace(-1.45,1.45,19)[None]; ph=np.linspace(.66,1.52,8)[:,None]; f_=unit(np.cross(A(0,0,1),ax)); u_=np.cross(ax,f_); b.sheet('hide',c+(ax*(np.cos(ph)*np.ones_like(th))[...,None]+(f_*np.sin(th)[...,None]+u_*(sg*np.cos(th))[...,None])*np.sin(ph)[...,None])*.158,.022,nm+s_,1.5)
    G=c+ax*.24+A(sx*.0,.0,-.02); f_=unit(np.cross(A(0,0,1),ax)); u_=np.cross(ax,f_); a=np.linspace(0,2*pi,45); RG=G+(f_*np.cos(a)[:,None]*.225+u_*np.sin(a)[:,None]*.195); b.tube('gold',RG,.017,8,'head',1.); r=np.linspace(.70,1,6)[:,None]*(1-.10*np.abs(np.sin(a*4.5+sx))*np.linspace(1,0,6)[:,None]); b.sheet('lens',G+(f_*(np.cos(a)[None]*r*.220)[...,None]+u_*(np.sin(a)[None]*r*.190)[...,None]+ax*(.035*(1-r*r)*np.ones_like(a)[None])[...,None]),.006,'head',1.2,np.stack(np.broadcast_arrays(a[None]/(2*pi),r),-1))
    b.tube('gold',path([G+f_*sx*-.0+(f_ if (f_[0]*sx)>0 else -f_)*.225,c+A(sx*.36,-.25,.03),A(sx*.80,2.35,1.80),A(sx*.80,2.12,1.60)],16),.014,6,'head',.6)
    ch=path([A(sx*.80,2.2,1.72),A(sx*1.02,2.05,1.30),A(sx*1.06,1.70,1.16),A(sx*1.10,1.35,1.55)],40); [b.ball('bead',p,.030,8,6,bodyw,.7) for p in ch[::2]]
gp=[A(.455,2.985,1.885)+unit(A(.46,.80,.30))*.24,A(-.455,2.985,1.885)+unit(A(-.46,.80,.30))*.24]; b.tube('gold',path([gp[0]+A(-.20,.09,.02),A(0,3.30,1.98),gp[1]+A(.20,.09,.02)],12),.020,7,'head',.7)
for sx in(-1,1): # whiskers of rime, and soft horns to feel the wall with
    for i in range(9): e=-.8+.2*i; o=A(sx*(.50+.02*i),3.02-.03*i,1.36-.05*i+.02*i*i*.4); b.spike('icicle',o,o+unit(A(sx*.9,.35-.1*i,-.25+.12*i))*(.34+.10*rr.uniform()),.020,(0,0,-.05),6,7,'head',dens=.7)
    K=[(sx*.52,2.62,2.12),(sx*.68,2.72,2.42),(sx*.72,2.94,2.62)]; b.chain('horn_'+('R' if sx>0 else 'L'),K,'head'); q=path(K,14); b.tube('hide',q,np.interp(np.linspace(0,1,14),[0,.6,.9,1],[.13,.075,.085,.05]),12,b.along('horn_'+('R' if sx>0 else 'L')),1.1)
# ---- eight legs in mittens. The claws are ice tongs, and she has pushed them through the wool
LEG=[(1.30,.98,.35),(.22,1.12,.10),(-.88,1.10,-.10),(-2.25,.74,-.55)]; n0=len(b.parts); MIT=[]
for i,(y,x,sw) in enumerate(LEG):
    nm=f'leg{i}_R'; P0=[(x*.62,y,1.12),(x+.16,y+.10*(1 if i<3 else -1.4),.72),(x+.20,y+.10+.0*sw,.26)]; 
    if i==3: P0=[(x*.55,y,1.05),(x+.10,y-.22,.70),(x+.06,y-.42,.26)]
    P0.append((P0[2][0]+.02,P0[2][1]+.24,.10)); b.chain(nm,P0,('back_00' if i==0 else 'root' if i<2 else 'rump_00' if i==2 else 'rump_01')); w=b.along(nm); Q=path(P0[:3],22); t=np.linspace(0,1,22)
    b.tube('hide',Q,np.interp(t,[0,.3,.6,.85,1],[.44,.42,.35,.31,.27])*(1+.05*np.sin(t*24)),18,w,1.1); k=A(*P0[2]); MIT.append(k)
    f=lambda X,Y,Z,k=k:smin(smin(ell(X,Y,Z,(k[0]+.02,k[1]+.14,.20),(.33,.42,.20)),ell(X,Y,Z,(k[0],k[1]-.02,.32),(.29,.30,.24)),.10),ell(X,Y,Z,(k[0]-.26,k[1]+.20,.21),(.16,.24,.15)),.07); b.sculpt('knit',f,(k[0]-.55,k[1]-.45,-.03),(k[0]+.50,k[1]+.70,.70),.034,2600,False,w=w,dens=1.7,st=lambda v,k=k:np.stack([np.arctan2(v[:,1]-k[1],v[:,0]-k[0])/(2*pi)+.5,v[:,2]],-1))
    a=np.linspace(0,2*pi,41); b.sheet('cuff',np.stack([np.stack([k[0]+(r+.018*np.cos(a*20))*np.cos(a),k[1]-.02+(r+.018*np.cos(a*20))*np.sin(a),z+0*a],-1) for r,z in((.30,.44),(.33,.50),(.345,.60),(.345,.72),(.325,.80),(.30,.79))]),.035,w,1.5,np.stack(np.broadcast_arrays(a[None]/(2*pi),np.linspace(0,1,6)[:,None]),-1))
    for j in range(4): e=(-.9+.6*j); d=A(math.sin(e)*.75,1.,0); d=unit(d); o=A(k[0]+.02,k[1]+.16,.15)+d*.33; q=path([o,o+d*.24+A(0,0,.06),o+d*.40+A(0,0,-.02),o+d*.44+A(0,0,-.13)],10); b.tube('claw',q,np.interp(np.linspace(0,1,10),[0,.5,1],[.060,.045,.004]),9,nm+'_02',1.1,st0=0,st1=1)
mirror_bones(b); b.mirror(n0)
# the string, from mitten to mitten, up over her neck and back again
for sx in(-1,1):
    for i in range(3): p,q_=MIT[i]*A(sx,1,1)+A(sx*.30,0,.62),MIT[i+1]*A(sx,1,1)+A(sx*.30,0,.62); Q=path([p,(p+q_)/2+A(sx*.18,0,-.18),q_],20); b.tube('string',Q,.030,7,bodyw,.7)
Q=path([MIT[0]+A(.30,0,.62),A(1.38,1.32,1.55),A(1.02,1.48,2.62),A(0,1.52,3.06),A(-1.02,1.48,2.62),A(-1.38,1.32,1.55),MIT[0]*A(-1,1,1)+A(-.30,0,.62)],70); b.tube('string',Q,.032,7,bodyw,.7)
# ---- a shawl round the shoulders, crocheted, with a fringe and a brooch
an=np.linspace(-2.25,2.25,121)[None]; v=np.linspace(0,1,26)[:,None]; yb=1.92-(1.10+.55*np.cos(an*.8))*v; RX=np.interp(yb,[-.9,.15,1.15,1.98],[1.50,1.54,1.40,1.08]); RZ=np.interp(yb,[-.9,.15,1.15,1.98],[1.48,1.50,1.36,1.06]); ZC=np.interp(yb,[-.9,.15,1.15,1.98],[1.80,1.84,1.76,1.62]); fl=.05+.035*np.sin(an*17+v*3)*v+.05*np.sin(an*7)*v; SH=np.stack([(RX+fl)*np.sin(an),yb+.03*np.sin(an*23)*v,ZC+(RZ+fl)*np.cos(an)],-1); b.sheet('shawl',SH,.045,bodyw,1.5,np.stack(np.broadcast_arrays((an+2.25)/4.5,v),-1))
for j in range(0,121,2):
    p=SH[-1,j]; o=unit(p-A(0,p[1],1.8)); b.tube('fringe',path([p,p+o*.03+A(rr.uniform(-.03,.03),-.14,-.10),p+o*.05+A(rr.uniform(-.05,.05),-.24,-.30)],7),np.array([.028,.026,.024,.026,.024,.02,.03]),6,bodyw,.6)
b.ball('gold',(0,2.28,.72),.17,18,10,'back_01',1.2,sq=(1,.6,1)); b.ball('gem',(0,2.40,.72),.12,16,10,'back_01',1.4,sq=(1,.7,1))
for sx in(-1,1): q=path([A(sx*.98,1.95,1.15),A(sx*.62,2.18,.86),A(0,2.24,.74)],14); b.sheet('shawl',np.stack([q+A(0,.06*x,.15*x) for x in(-1,-.5,0,.5,1)]),.05,'back_01',1.3)
# ---- what has settled on her: snow, a cornice of icicles, and the hut
def topz(x,y): # where her back is
    z=np.full_like(x,3.9)
    for _ in range(40): z=z-np.maximum(trunk(x,y,z),.0)*.7
    return z
u=np.linspace(-1,1,61)[None]; v=np.linspace(-1,1,71)[:,None]; X=u*1.02*np.sqrt(np.maximum(0,1-np.abs(v)**3)*.9+.1)*np.ones_like(v); Y=-.95+v*1.75+0*u; Z=topz(X.ravel(),Y.ravel()).reshape(X.shape); Z0=Z; Z=np.maximum(Z,ndi.gaussian_filter(ndi.maximum_filter1d(Z,13,axis=0),(4,1),mode='nearest')-.10*np.abs(u)); Z=ndi.gaussian_filter(Z,(1.5,1),mode='nearest'); ed=np.clip(1-np.maximum(np.abs(u),np.abs(v)),0,1); dp=.46*ss(0,.42,ed)*(1+.25*np.sin(Y*2.2+X*3))+.05*np.sin(X*9+Y*7)*ss(.1,.5,ed); b.sheet('snow',np.stack([X,Y,Z-.05+dp],-1),.06,bodyw,1.2,np.stack(np.broadcast_arrays(np.abs(u),v*.5+.5),-1))
for i in range(64):
    y=-2.6+3.3*rr.uniform(); sx=rr.choice([-1,1]); x=np.array([sx*rr.uniform(.92,1.12)*math.sqrt(max(.1,1-abs((y+.95)/1.8)**3))]); z=float(topz(x,np.array([y]))[0]); 
    if z<1.5: continue
    l=.16+.42*rr.uniform()**2; o=A(float(x[0]),y,z+.02); b.spike('icicle',o,o+A(sx*.06,0,-l),.05+.03*rr.uniform(),(sx*.03,0,0),8,8,bodyw,dens=.8)
hz=float((Z-.05+dp)[abs(Y[:,0]+1.15).argmin(),30])-.05; H=A(0,-1.15,hz); b.bone('hut',tuple(H),tuple(H+A(0,0,.8)),'root')
for i in range(7): # logs, laid crosswise at the corners
    z=.05+.088*i
    for sx in(-1,1): board(b,'log',H+A(sx*.36,-.50,z+.03),H+A(sx*.36,.50,z+.03),.10,.092,'hut',seed=i,n=5)
    for sy in(-1,1):
        if sy>0 and i in(0,1,2,3,4): [board(b,'log',H+A(e*.46,sy*.42,z),H+A(e*.13,sy*.42,z),.10,.092,'hut',seed=i+9,n=4) for e in(-1,1)]
        else: board(b,'log',H+A(-.47,sy*.42,z),H+A(.47,sy*.42,z),.10,.092,'hut',seed=i+9,n=5)
for sx in(-1,1): # roof, shingled, with a foot of snow
    for r_ in range(5):
        for c_ in range(9): k=r_/5; p=H+A(sx*(.52-.52*k),-.58+c_*.145,.60+.42*k); d=unit(A(-sx*.52,0,.42)); b.sheet('shingle',np.stack([p+d*q+A(0,w_,0)+np.cross(A(0,1,0),d)*sx*-.0+A(0,0,.02+.012*(1-q*5)) for q in(-.02,.14) for w_ in(-.066,.066)]).reshape(2,2,3),.018,'hut',.8)
    b.sheet('snow',np.stack([H+A(sx*(.60-.60*k),-.62+1.24*q,.585+.47*k+.10*math.sin(min(1,k*1.2+.12)*pi*.6)+.02*math.sin(q*19+k*7)) for k in np.linspace(0,1,9) for q in np.linspace(0,1,17)]).reshape(9,17,3),.05,'hut',.9)
b.tube('stone',np.stack([H+A(.24,-.22,.6),H+A(.24,-.22,1.22)]),.085,8,'hut',1.); b.ball('snow',H+A(.24,-.22,1.25),.10,12,7,'hut',.8,sq=(1,1,.45)); b.sheet('door',np.stack([H+A(x,.455,z) for z in(.03,.2,.40,.50) for x in np.linspace(-.12,.12,5)]).reshape(4,5,3),.03,'hut',1.6)
for sx in(-1,1): b.sheet('window',np.stack([H+A(sx*.425,y,z) for z in(.24,.46) for y in(-.14,0,.14)]).reshape(2,3,3),.02,'hut',2.); [b.tube('log',np.stack([H+A(sx*.44,y0,z0),H+A(sx*.44,y1,z1)]),.014,5,'hut',.6) for y0,z0,y1,z1 in((-.14,.24,.14,.24),(-.14,.46,.14,.46),(-.14,.24,-.14,.46),(.14,.24,.14,.46),(0,.24,0,.46),(-.14,.35,.14,.35))]
b.sheet('window',np.stack([H+A(x,.45,z) for z in(.27,.44) for x in(.22,.36)]).reshape(2,2,3),.02,'hut',2.); b.ball('lamp',H+A(-.20,.56,.44),.040,12,8,'hut',1.,sq=(1,1,1.4)); b.tube('iron',path([H+A(-.20,.44,.54),H+A(-.20,.55,.56),H+A(-.20,.56,.49)],7),.010,5,'hut',.4)
for i in range(2): x=.38+.07*i; b.tube('log',path([H+A(x,.50,.02),H+A(x,.52,.60),H+A(x,.60,.68)],8),.018,6,'hut',.7) # skis
for i in range(9): e=.5+i*.1; p=H+A(-.02+.05*math.sin(i*1.3),.62+.10*i,0); p[2]=float((Z-.05+dp)[abs(Y[:,0]-p[1]).argmin(),30])+.01; [b.ball('hole',p+A(s_*.03,0,.012),.018,7,4,'back_00' if p[1]>.1 else 'root',.5,sq=(.8,1.3,.4)) for s_ in((1,) if i%2 else (-1,))]
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.7,3); med=fbm(P,2.6,5); fine=fbm(P,12,7,4); n=len(P); em=np.zeros(n,F); tr=np.zeros(n,F); up=T.n[:,2]
    # skin: like wet glass over milk, blue where it is thick, freckled, rime on top
    c=mix(np.broadcast_to(hx('8fb4c4'),(n,3)),hx('d8e8ea'),np.clip(.5+.7*med+.4*up,0,1)); c=lay(c,'4a7c98',ss(.1,-.7,up+.5*med)*.75); c=lay(c,'c88a98',ss(.2,.7,fbm(P,1.4,9)+.3*(P[:,1]>2.4))*.45); d1,d2,ci=cell(P,9,11); c=lay(c,'3a6078',ss(.22,.10,d1)*(ci>.55)*.6); w1=ridged(P*A(.6,1.6,.6).astype(F),2.6,13,4); w2=ridged(P*A(.7,2.2,.7).astype(F),7.,15,3); c=lay(c,'3f6c86',ss(.45,.15,w1)*.4); rime=ss(.30,.85,up+.5*med+.25*fine); c=lay(c,'f4fafc',rime*.75); h=.018*w1+.006*w2+.003*fine+.010*rime*fbm(P,24,17,3); ro=.16+.10*fine+.5*rime; tr[:]=.75*(1-.6*rime); em=.035*ss(-.1,.6,med)*(1-rime)
    q=T.is_('petal'); k=mix(np.broadcast_to(hx('e8b8b0'),c.shape),hx('7a98b0'),ss(.3,1.,t)); k=lay(k,'f4fafc',ss(.8,1.,s)*.7); c[q]=k[q]; ro=np.where(q,.18,ro); q=T.is_('gum'); k=mix(np.broadcast_to(hx('d87a84'),c.shape),hx('2a1830'),ss(.15,.95,t)); k=lay(k,'f8c8c4',(np.abs(np.sin(s*2*pi*6))>.9)*.35); c[q]=k[q]; h=np.where(q,.012*np.abs(np.sin(s*2*pi*6))+.008*np.sin(t*40),h); ro=np.where(q,.08,ro); em=np.where(q,.06*ss(.8,.2,t),em); q=T.is_('tongue'); c[q]=mix(np.broadcast_to(hx('c86878'),c.shape),hx('f0a0a0'),np.clip(.5+med,0,1))[q]; h=np.where(q,.006*ss(.2,.1,cell(P,30,19)[0]),h); ro=np.where(q,.12,ro); q=T.is_('tooth')|T.is_('claw'); c[q]=mix(np.broadcast_to(hx('8ab0c0'),c.shape),hx('f6fbfa'),ss(.0,.7,s))[q]; ro=np.where(q,.06,ro); tr=np.where(q,.8,tr); h=np.where(q,.001*fine,h); em=np.where(q,0,em)
    q=T.is_('icicle'); c[q]=mix(np.broadcast_to(hx('9cc8dc'),c.shape),hx('eefafc'),np.clip(.4+med,0,1))[q]; ro=np.where(q,.05,ro); tr=np.where(q,1.,tr); h=np.where(q,.004*np.sin(P[:,2]*60),h)
    c,h,ro=eyepaint(T,c,h,ro,'eye','2a1c14',.62,False,'0c0a0a'); em=np.where(T.is_('eye'),0,em); tr=np.where(T.is_('eye'),0,tr); q=T.is_('gold'); c[q]=mix(np.broadcast_to(hx('d8a848'),c.shape),hx('8a6020'),np.clip(.3+med,0,1))[q]; ro=np.where(q,.20,ro); tr=np.where(q,0,tr); em=np.where(q,0,em); q=T.is_('bead')|T.is_('gem'); c[q]=mix(np.broadcast_to(hx('7a1c34'),c.shape),hx('e05070'),np.clip(.4+med,0,1))[q]; ro=np.where(q,.05,ro); tr=np.where(q,.7,tr); q=T.is_('lens'); k=mix(np.broadcast_to(hx('cfe6ee'),c.shape),hx('ffffff'),ss(.55,.95,t+.35*fine)); c[q]=k[q]; ro=np.where(q,.5,ro); tr=np.where(q,1.,tr); em=np.where(q,0,em)
    # wool: rib by rib, a band of stars
    def wool(col,band,ku,kv,uu,vv): a=(uu*ku)%1; e=(vv*kv+np.abs(a-.5)*1.)%1; st=np.abs(a-.5)*2; g=(1-np.abs(e-.5)*2)*(1-.5*st); k=np.broadcast_to(hx(col),c.shape).copy()*(.62+.45*g)[:,None]; return k,.022*g+.006*fine
    q=T.is_('knit'); k,hh=wool('b8323a','',46,30,s,P[:,2]); zg=np.abs(((P[:,2]*30)//1%10)-4.5); st_=((np.floor(s*46)%8-3.5)**2+(np.floor(P[:,2]*30)%14-9)**2); k=np.where((st_<5.5)[:,None],hx('f0ead8')*(k.max(1)/.72)[:,None],k); k=lay(k,'f4fafc',rime*.55); c[q]=k[q]; h=np.where(q,hh,h); ro=np.where(q,.95,ro); tr=np.where(q,.15,tr); em=np.where(q,0,em); q=T.is_('cuff'); k,hh=wool('f0ead8','',40,8,s,t); k=lay(k,'b8323a',((t>.45)&(t<.62))*.85); c[q]=k[q]; h=np.where(q,hh+.02*np.cos(s*2*pi*20),h); ro=np.where(q,.95,ro); tr=np.where(q,.2,tr); em=np.where(q,0,em); q=T.is_('string')|T.is_('fringe'); c[q]=mix(np.broadcast_to(hx('8a2430'),c.shape),hx('d86a6a'),.5+.5*np.sin(P[:,2]*160+P[:,1]*160))[q]; ro=np.where(q,.95,ro); tr=np.where(q,.1,tr); em=np.where(q,0,em); h=np.where(q,.006*np.sin(P[:,2]*160+P[:,1]*160),h)
    q=T.is_('shawl'); a=s*44; e=t*13; cx=np.hypot((a%1)-.5,(e%1)-.5); flw=ss(.46,.36,cx); ho=ss(.16,.10,np.abs(cx-.42))*0; pet=np.abs(np.sin(np.arctan2((e%1)-.5,(a%1)-.5)*3)); pal=np.array([hx(x) for x in('c8502e','e8b04a','5a7a4a','8a3a6a','3a6a8a')]); k=pal[((np.floor(a)+2*np.floor(e))%5).astype(int)]; k=np.where((cx<.13)[:,None],hx('f0e2b0'),k); k=k*(.7+.4*pet)[:,None]; k=lay(k,'2a2230',ss(.40,.47,cx)*.9); k=lay(k,'f4fafc',rime*.35); c[q]=k[q]; h=np.where(q,.020*flw*pet+.006*fine,h); ro=np.where(q,.95,ro); tr=np.where(q,.3,tr); em=np.where(q,0,em); q=T.is_('fringe'); c[q]=mix(np.broadcast_to(hx('4a3040'),c.shape),hx('c87a3a'),(np.sin(P[:,0]*40)>.2)*1.)[q]
    q=T.is_('snow'); k=mix(np.broadcast_to(hx('eaf3f8'),c.shape),hx('b4cce0'),ss(.2,-.4,up-.75+.3*med)); c[q]=k[q]; h=np.where(q,.010*fbm(P,16,21,4)+.02*med,h); ro=np.where(q,.75,ro); tr=np.where(q,.55,tr); em=np.where(q,0,em)
    q=T.is_('log')|T.is_('shingle')|T.is_('door'); wc,wh,wr=woodpaint(T,'6a4a30','2a1a10','a87c50',3.2,23,1); wc=np.where(T.is_('door')[:,None],mix(np.broadcast_to(hx('2c5a4a'),c.shape),wc,.25),wc); c[q]=wc[q]; h=np.where(q,wh,h); ro=np.where(q,.75,ro); tr=np.where(q,0,tr); em=np.where(q,0,em); q=T.is_('stone')|T.is_('iron')|T.is_('hole'); c[q]=mix(np.broadcast_to(hx('5a544e'),c.shape),hx('8a8278'),np.clip(.5+fine,0,1))[q]; c[T.is_('hole')]=hx('7a98b4'); tr=np.where(q,0,tr); em=np.where(q,0,em); ro=np.where(q,.85,ro); q=T.is_('window')|T.is_('lamp'); c[q]=hx('ffca78'); em=np.where(q,.85,em); tr=np.where(q,0,tr); ro=np.where(q,.3,ro)
    return c,h,ro,em,tr
run(b,paint,[((5.6,7.6,3.4),(0,.4,1.6),34),((1.6,6.6,2.0),(0,2.7,1.5),50),((-6.4,-5.4,5.0),(0,-.7,1.9),34),((2.6,1.6,5.2),(0,-1.0,3.5),42)],ao=.9,bump=.7)
