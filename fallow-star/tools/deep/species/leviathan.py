"""Auroral Leviathan of Serenara, built 8.1 units = 81 m (1 unit = 10 m). Broad calm torso, two pairs of long wings from thick roots, low sails along the back, a crest that rolls back from the brow like a wave, a tail that opens like a flower. No mouth to be afraid of. Lines of light run along it when it sings."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('leviathan'); rg=np.random.default_rng(24)
# y, half width, up, down, axis height
T=[(2.98,.03,.03,.03,-.115),(2.93,.13,.085,.075,-.112),(2.78,.255,.165,.145,-.095),(2.50,.385,.255,.235,-.065),(2.10,.475,.335,.330,-.030),(1.60,.555,.415,.440,.0),(1.05,.640,.470,.530,.012),(.45,.665,.475,.545,.015),(-.20,.610,.435,.480,.012),(-.90,.500,.365,.375,.010),(-1.60,.375,.290,.275,.010),(-2.30,.262,.215,.192,.008),(-3.00,.172,.152,.130,.004),(-3.60,.118,.112,.094,.0),(-4.05,.098,.092,.082,.0),(-4.30,.060,.062,.058,.0),(-4.42,.012,.012,.012,.0)]
cu=lambda y,k:curve(T,np.clip(np.asarray(y,float),-4.4,2.96),k); base=body(T,2.12)
def S(a,y): # point of the hull: angle from the top, towards +x
    y=np.asarray(y,float); a=np.asarray(a,float); W=cu(y,1); U=cu(y,2); D=cu(y,3); C=cu(y,4); s_,c_=np.sin(a),np.cos(a); H=np.where(c_>0,U,D); r=1/np.maximum((np.abs(s_/W)**2.12+np.abs(c_/H)**2.12)**(1/2.12),1e-6); return np.stack([s_*r,y*np.ones_like(r),C+c_*r],-1)
MZ=lambda y:-.175-.07*ss(2.95,2.0,y)+.020*np.sin((y-2.0)*3.2)          # the line where the two halves of the head meet: nearly a smile
RID=[[(2.80,1.02),(2.45,.98),(2.05,1.12),(1.60,1.36),(1.15,1.58)],[(2.62,.52),(2.25,.62),(1.80,.84),(1.30,1.06),(.75,1.16),(.10,1.10)],[(2.74,1.62),(2.35,1.74),(1.90,1.92),(1.40,2.06),(.85,2.10)]]
RP=[path([S(a,y)*[1,1,1] for y,a in R],34) for R in RID]
from scipy.spatial import cKDTree
RT=[cKDTree(p) for p in RP]
def near(k,x,y,z,far):
    m=(np.abs(x)<.8)&(y>-.2)&(y<3.0); o=np.full(np.shape(x),far,F); 
    if m.any(): o[m]=np.minimum(RT[k].query(np.stack([x[m],y[m],z[m]],-1).astype(float),distance_upper_bound=far)[0],far)
    return o
def f(x,y,z):
    a=np.abs(x); d=base(x,y,z)
    # brow: two soft swells that carry the crest, cheeks, the thick roots of the wings
    d=smin(d,rc(a,y,z,(.075,2.60,.085),(.17,1.60,.33),.055,.150),.17); d=smin(d,ell(a,y,z,(0*a,1.42,.40),(.20,.72,.150)),.20); d=smin(d,ell(a,y,z,(.34,1.95,-.16),(.17,.50,.17)),.14)
    d=smin(d,rc(a,y,z,(.44,1.12,-.13),(1.02,.86,-.24),.235,.115),.20); d=smin(d,rc(a,y,z,(.46,.60,-.10),(.90,.62,-.20),.17,.09),.22); d=smin(d,rc(a,y,z,(.30,-1.36,-.06),(.66,-1.60,-.13),.155,.075),.16)
    # muscle: long bundles that run from the wings to the tail
    q=np.arctan2(a,z); d=d-.016*np.cos(q*7+.5*np.sin(y*1.1))*ss(-3.6,-2.2,y)*ss(1.4,.2,y)*ss(.15,.9,q)*ss(2.9,2.2,q)
    d=smin(d,ell(a,y,z,(.16,-.4,.33),(.13,1.7,.13)),.12)
    # ridges that feel
    for k,(r,s_) in enumerate(((.034,.055),(.030,.05),(.022,.045))): d=smin(d,near(k,a,y,z,.4)-r,s_)
    # the line of the lips, shut
    g=np.where((y>1.72),np.abs(z-MZ(y))-.007,9.); d=smax(d,-np.maximum(g,-(d+.05)),.012)
    # orbit
    d=smin(d,ell(a,y,z,(.400,2.225,.020),(.060,.150,.095)),.06); d=smax(d,-ell(a,y,z,(.468,2.225,.008),(.045,.074,.036)),.012); d=smin(d,np.minimum(rc(a,y,z,(.440,2.315,.012),(.462,2.225,.064),.016,.021),rc(a,y,z,(.462,2.225,.064),(.446,2.120,.010),.021,.014)),.020); d=smin(d,rc(a,y,z,(.452,2.290,-.036),(.452,2.150,-.036),.012,.012),.018)
    # vents: five curved slits behind the head, and two rows on the back, under low hoods
    for k in range(5): Y=1.60-.105*k; d=smax(d,-ell(a,y+.55*(z+.02)**2+.13*(z+.02),z,(.60+.012*k,Y,-.02),(.115,.017,.155-.012*k)),.020); d=smin(d,ell(a,y+.55*(z+.02)**2+.13*(z+.02),z,(.535+.018*k,Y+.036,-.02),(.040,.026,.150-.012*k)),.03)
    for k in range(4): Y=1.02-.16*k; d=smin(d,ell(a,y,z,(.150,Y+.038,.462),(.075,.048,.045)),.035); d=smax(d,-ell(a,y,z,(.150,Y-.012,.500),(.050,.020,.060)),.014)
    # long folds under the throat
    p=np.arcsin(np.clip(a/np.maximum(cu(y,1),.05),0,1)); d=d+.0085*np.maximum(np.cos(p*17),-.2)*ss(-.10,-.24,z)*ss(-.8,.3,y)*ss(2.65,2.2,y)*(z<0)
    return d
SP=[(0,.45,.0),(0,-.15,0),(0,-.75,0),(0,-1.35,0),(0,-1.95,0),(0,-2.5,0),(0,-3.0,0),(0,-3.45,0),(0,-3.85,0),(0,-4.25,0)]
b.bone('root',(0,.45,0),(0,1.1,0)); b.bone('neck',(0,1.1,0),(0,1.75,-.02),'root'); b.bone('head',(0,1.75,-.02),(0,2.9,-.1),'neck'); b.chain('spine',SP,'root')
def bw(v):
    n=ss(.95,1.45,v[:,1]); h=ss(1.55,2.05,v[:,1]); m=ss(.05,.75,v[:,1]); o={a:c*(1-m) for a,c in b.along('spine',.55)(v).items()}; o['root']=m*(1-n)+0*n; o['neck']=n*(1-h); o['head']=n*h; return o
b.sculpt('skin',f,(-1.15,-4.46,-.72),(1.15,3.04,.72),.0215,60000,True,st=lambda V:np.stack([(V[:,1]+4.4)/7.4,np.arctan2(np.abs(V[:,0]),V[:,2])/pi],-1),w=bw)
# ---- the crest: rises from the brow, rolls back over the neck, ends free
def crest(u,v): # u across -1..1, v from the brow back
    y=2.36-1.98*v+.16*v*u*u; w=.012+.290*np.sin(np.clip(v,0,1)**.86*pi*.93+.05)**.95; x=u*w; z0=cu(y,4)+cu(y,2); lift=.030+.070*np.sin(np.clip(v*1.6,0,1)*pi*.5)+.40*ss(.20,1.02,v); return np.stack([x,y,z0-.050+lift-(.42*w+.10*lift*ss(.5,0,v))*np.abs(u)**1.8],-1)
v,u=np.meshgrid(np.linspace(0,1,52),np.linspace(-1,1,29),indexing='ij'); P=crest(u,v); th=(.150*(1-.90*v**.9)*(1-.80*np.abs(u)**2.0)+.006); b.bone('crest',(0,1.95,.42),(0,1.35,.80),'head'); b.bone('crest2',(0,1.35,.80),(0,.70,.80),'crest')
def cw(x): t=ss(2.2,1.6,x[:,1]); k=ss(1.45,1.0,x[:,1]); return {'head':1-t,'crest':t*(1-k),'crest2':t*k}
b.sheet('crest',P,th,cw,1.1,np.stack([u*.5+.5,v],-1))
n0=len(b.parts); b.ball('eye',(.420,2.225,.012),.0465,22,16,'head',2.2,ax=(.96,.24,.10))
# the ridges beside the crest leave the head behind the brow and end in the water
for k,(a0,y0,L_,Wd,up_) in enumerate(((.60,1.86,1.25,.105,.20),(1.04,1.62,.95,.080,.15))):
    v=np.linspace(0,1,34)[:,None]; u=np.linspace(-1,1,13)[None]; ys=y0-L_*v[:,0]; A0=S(np.full(34,a0)+.10*v[:,0],ys); o_=unit(A0*[1,0,1]-np.stack([0*ys,0*ys,cu(ys,4)],-1)); C_=A0+o_*(-.035+.05*np.sin(np.clip(v*1.6,0,1)*pi/2)+up_*ss(.25,1.,v)); td=unit(np.stack([-o_[:,2],0*ys,o_[:,0]],-1)); w=Wd*(np.sin(np.clip(v,0,1)**.8*pi*.86+.10)**.9)*np.sqrt(np.maximum(0,1-np.clip((v-.8)/.2,0,1)**2.2)*.99+.01)+.006; Q_=C_[:,None]+td[:,None]*(u*w)[...,None]-o_[:,None]*(.45*w*np.abs(u)**2)[...,None]; t_=(.085*(1-.9*v**.9)*(1-.8*np.abs(u)**2)+.005); b.bone(f'side{k}_R',C_[10],C_[33],'neck')
    b.sheet('crest',Q_,t_,(lambda k:lambda x:{**{a:c*(1-ss(y0-.25,y0-.8,x[:,1])*.85) for a,c in bw(x).items()},f'side{k}_R':ss(y0-.25,y0-.8,x[:,1])*.85})(k),1.,np.stack(np.broadcast_arrays(u*.5+.5,v),-1))
for k in range(3): y=2.02-.15*k; p=S(1.42+.05*k,y); b.ball('lamp',p*[.985,1,1],.016-.003*k,12,8,'head',1.3,ax=(1,.05,.1))
# ---- wings. v along the span, u along the chord
def wing(part,nm,root,L,rise,chord,le,sweep,th0,parent,nb,rows,cols,droop,scal,ph,dens):
    v=np.linspace(0,1,rows)[:,None]; u=np.linspace(0,1,cols)[None]; R=np.array(root,float); c=np.vectorize(chord)(v); a=v**1.08; x=R[0]+L*(np.sin(a*1.22)/np.sin(1.22)); zz=R[2]+rise*np.sin(v*pi*.62)-droop*v**2.4; Y=R[1]+le*np.sin(v*pi*.55)-sweep*v**2.1; e=1+scal*np.sin(v*31+ph)*u**6*ss(.12,.4,v)+scal*.6*np.sin(v*67+ph)*u**9; y=Y+c*.30-c*u*e; z=zz+.055*c*np.sin(u**.75*pi)-.10*c*u**2*v+.022*np.sin(u*9+v*14+ph)*u*v; P=np.stack([x*np.ones_like(u),y,z],-1)
    prof=(np.sin(np.clip(u,0,1)**.56*pi)**.85*.96+.04)*np.ones_like(v); t=th0*(1-.90*v**.62)*prof*(1-.55*u*v)+.0045; C=[]; 
    for k in range(nb+1): q=k/nb; i=int(round(q*(rows-1))); C.append(P[i,int(cols*.34)])
    b.chain(nm,C,parent); al=b.along(nm,.55)
    def w(xv): o=al(xv); d=np.clip((xv[:,0]-(R[0]-.05))/.42,0,1); k=ss(0,1,d); o={a:c_*k for a,c_ in o.items()}; o[parent]=o.get(parent,0)+(1-k); return o
    b.sheet(part,P,t,w,dens,np.stack(np.broadcast_arrays(u,v),-1)); return P
W1=wing('wing','winga_R',(.62,.98,-.19),3.05,.34,lambda v:(.92-.52*v**.9+.10*math.sin(v*pi))*math.sqrt(max(0,1-v**5))+.010,.10,1.62,.185,'root',5,74,34,.46,.030,0.,1.0)
W2=wing('wing','wingb_R',(.40,-1.44,-.09),1.92,.18,lambda v:(.60-.34*v**.9+.07*math.sin(v*pi))*math.sqrt(max(0,1-v**5))+.008,.04,1.20,.110,'spine_02',4,52,26,.26,.034,2.,1.0)
# ---- petals of the tail, on this side
def petal_(nm,ang,L,wd,back,th0,seed,rows=44,cols=19,curl=.16):
    v=np.linspace(0,1,rows)[:,None]; u=np.linspace(-1,1,cols)[None]; o=np.array([math.cos(ang),0,math.sin(ang)]); r0=np.array([0,-3.98,0])+o*.055; ax=unit(o*(1-back)+np.array([0,-1,0])*back); up=unit(np.cross(ax,np.cross(o,[0,-1,0]))); sd=unit(np.cross(ax,up)); w=wd*(np.sin(np.clip(v,0,1)**.72*pi*.93+.12)**.9*(1-.18*v))+.012; w=w*np.sqrt(np.maximum(0,1-np.clip((v-.80)/.20,0,1)**2.4)*.995+.005); ed=1+.035*np.sin(v*41+seed)*ss(.15,.5,v)+.02*np.sin(v*77+seed); bend=curl*np.sin(v*pi*.8)-.10*v**3
    P=r0+ax*(L*v)[...,None]+sd*(u*w*ed)[...,None]+up*(bend*np.ones_like(u)+.16*w*(u*u-.3)+.012*np.sin(v*19+u*3+seed)*np.abs(u)**2)[...,None]; t=(th0*(1-.93*v**.7)*(1-.80*np.abs(u)**1.5)+.004); C=[r0+ax*L*k/3+up*(curl*math.sin(k/3*pi*.8)-.10*(k/3)**3) for k in range(4)]; b.chain(nm,C,'spine_08'); al=b.along(nm,.55)
    def w_(x): o_=al(x); k=ss(.03,.26,np.linalg.norm(x-r0,axis=1)); o_={a:c*k for a,c in o_.items()}; o_['spine_08']=1-k; return o_
    b.sheet('petal',P,t,w_,1.05,np.stack(np.broadcast_arrays(u*.5+.5,v),-1))
petal_('peta_R',.10,1.62,.300,.60,.085,1.); petal_('petb_R',.86,1.22,.215,.72,.060,3.); petal_('petc_R',-.72,1.08,.190,.74,.055,5.)
mirror_bones(b); b.mirror(n0)
petal_('petd_M',pi/2,.98,.135,.80,.045,7.,34,15,.10)
# ---- low sails along the back
for i in range(8):
    y=.42-.50*i; H=.150*math.sin(math.pi*min(1,(i+1.5)/9.6))**.8+.030; Lc=.70-.030*i; V=15; v=np.linspace(0,1,V)[:,None]; q=np.linspace(0,1,27)[None]; Y=y-Lc*q*(1-.10*v)-.20*v*(1-.35*q); z=cu(np.maximum(Y,-4.0),4)+cu(np.maximum(Y,-4.0),2); Z=z-.045+(H+.045)*v*np.sin(np.clip(q**1.35*.93+.03,0,1)*pi)**.75*(1+.03*np.sin(q*19+i)*v); X=.010*np.sin(q*8+i)*v; b.sheet('sail',np.stack([X*np.ones_like(Z),np.broadcast_to(Y,Z.shape),Z],-1),(.040*(1-.9*v)*(1-.55*np.abs(2*q-1)**2)+.004)*np.ones_like(Z),bw,1.,np.stack(np.broadcast_arrays(q,v),-1))
# ------------------------------------------------------------------ the skin
def lines(a,y): # where light runs along the body: angle 0 top..1 belly, y. returns distance to the nearest line in units, and how far along
    out=np.full(len(y),9.,F)
    for k,(a0,A1,fq,ph,y0,y1) in enumerate(((.33,.075,1.25,.3,-4.1,2.5),(.50,.060,1.05,1.9,-3.9,1.55),(.20,.045,1.6,.8,-3.4,1.2),(.62,.05,1.35,3.0,-3.2,.9))):
        c=a0+A1*np.sin(y*fq+ph)+.018*np.sin(y*4.1+k); r=np.interp(y,np.array([t[0] for t in T])[::-1],np.array([(t[1]+t[2]+t[3])/3 for t in T])[::-1]); d=np.abs(a-c)*pi*r; d=np.where((y>y0)&(y<y1),d,9.); out=np.minimum(out,d)
    return out.astype(F)
def curls(P,c,R,turns,sgn): # a spiral on the skin round a place
    d=P-np.array(c,F); u_=d[:,1]; v_=d[:,2]; r=np.hypot(u_,v_); an=np.arctan2(v_,u_)*sgn; q=((r/R*turns-an/(2*pi))%1); e=np.minimum(q,1-q)*R/turns; return np.where((r<R)&(r>.09*R),e,9.).astype(F)
def paint(T_):
    P=T_.p; s,t=T_.s,T_.t; big=fbm(P,.9,3); med=fbm(P,3.6,5); fine=fbm(P,17,7,4); d1,d2,ci=cell(P*np.array([1,.62,1],F),46,3); net=ss(.015,.16,d2-d1); sk=T_.is_('skin'); x,y,z=P.T; a=np.arctan2(np.abs(x),z)/pi
    dn=ss(.42,.86,a+.05*med+.05*np.sin(y*1.7)); top=ss(.30,.02,a+.06*med); c=np.broadcast_to(hx('33505f'),(len(P),3)).copy(); c=lay(c,'1c2f3e',ss(-.2,.6,big)*.55); c=lay(c,'2a2450',top*.72); c=lay(c,'6fa3ad',ss(.30,.62,a+.09*med)*.65); c=lay(c,'cfe9dd',dn*.92); c=lay(c,'8fc7c9',ss(.15,.75,fbm(P*np.array([1,.35,1],F),4.2,9))*(1-dn)*.42)
    # flecks that lie in the direction of travel, and long pale brush strokes
    st=ridged(P*np.array([2.2,.42,2.2],F),2.0,13,4); c=lay(c,'a9d6d4',ss(.70,.95,st)*(1-.7*dn)*.42); c=lay(c,'141f2c',ss(.30,.06,st)*.38*(1-dn)); fl=ss(.42,.18,d1)*(ci>.88)*(1-dn); c=lay(c,'d5f1ea',fl*.45)
    c=c*(.90+.17*ci*net)[:,None]; c=lay(c,'0f1a26',(1-net)*.30*(1-.6*dn)); h=.0030*net+.0009*fine+.0035*st; ro=.33-.05*net+.05*fine
    # nacre where the light grazes: cheeks, flanks, roots of the wings
    na=ss(.25,.60,a)*ss(.92,.62,a)*ss(-.35,.55,med+.6*big); c=c*(1-.30*na[:,None])+.30*na[:,None]*irid(T_,np.mod(.5+.5*np.sin(y*2.1+z*5+med*2.4),1),['7fd8d6','b9c4f2','e3bfe6','c9f0d2','7fd8d6'])
    # vents are dark inside, lips too
    lip=sk&(y>1.70)&(np.abs(z-MZ(y))<.05); c[lip]=lay(c,'0e1620',ss(.030,.006,np.abs(z-MZ(y)))*.85)[lip]
    for k in range(5): Y=1.60-.105*k; g=np.abs(y+.55*(z+.02)**2+.13*(z+.02)-Y); m=sk&(np.abs(x)>.35)&(np.abs(z+.02)<.17); c[m]=lay(c,'3a1f3c',ss(.030,.008,g)*.9)[m]
    for k in range(4): Y=1.02-.16*k; m=sk&(np.abs(np.abs(x)-.15)<.07)&(z>.3); c[m]=lay(c,'20122c',ss(.035,.012,np.abs(y-Y+.012))*.9)[m]
    em=0*h; ld=lines(a,y); wd=(.0036+.0036*ss(-.5,.6,np.sin(y*2.3+a*9)+med))*(1-.45*ss(1.2,2.4,y)); em=np.where(sk,ss(1.9,.8,ld/wd)*(.45+.55*ss(-.5,.35,np.sin(y*6.5+a*20)+.6*med)),em)
    # arcs behind the eye, one within the other, and strokes that leave the long line like spray
    ey,ez=y-2.225,z-.012; er=np.hypot(ey,ez*1.12); ea=np.arctan2(ez,-ey)
    for k in range(4): R=.150+.060*k; sp=1.15-.13*k; g=np.abs(er-R*(1+.10*ea))/(.0072-.0009*k); em=np.where(sk&(np.abs(x)>.25),np.maximum(em,ss(1.6,.7,g)*ss(sp,sp-.5,np.abs(ea-.12*k))*(.95-.13*k)),em)
    La=lambda q:.50+.060*np.sin(q*1.05+1.9)+.018*np.sin(q*4.1+1); rm=np.interp(y,np.array([t[0] for t in T])[::-1],np.array([(t[1]+t[2]+t[3])/3 for t in T])[::-1])
    for k in range(11): y0=1.30-.43*k; u_=np.clip((y0-y)/(.62-.025*k),0,1); g=np.abs(a-La(y)-(.205-.010*k)*u_**.62)*pi*rm/(.0075*(1-.75*u_)+.0012); em=np.where(sk&(y<y0)&(u_<1),np.maximum(em,ss(1.6,.7,g)*ss(1.,.35,u_)*ss(0,.05,u_)*.85),em)
    dot=ss(.36,.16,d1)*ss(.085,.030,ld)*(ci>.62); em=np.where(sk,np.maximum(em,dot*.50),em); c=lay(c,'bff5ee',em*.50*sk)
    # ---- wings: rays that fan from the root, a pale rim one can see through
    w=T_.is_('wing')|T_.is_('petal'); q=np.where(T_.is_('petal'),(s-.5)*15,s*11+t*3.2)+.35*med; r1=np.abs(((q+.5)%1)-.5)*2; ray=np.exp(-(r1/.20)**2); r2=np.abs(((q*2.02+.5)%1)-.5)*2; ray2=np.exp(-(r2/.18)**2)*ss(.35,.6,t); r_=np.maximum(ray,ray2*.8); wc=np.broadcast_to(hx('2b4a5b'),c.shape).copy(); wc=lay(wc,'1f2147',ss(.35,.0,t)*.6); wc=lay(wc,'5f9aa6',r_*.60); edg=np.where(T_.is_('petal'),np.maximum(np.abs(s*2-1)**3,ss(.82,1.,t)),np.maximum(ss(.60,1.,s),ss(.86,1.,t))); wc=lay(wc,'7fc4c8',ss(.25,.85,t)*.35); wc=lay(wc,'cdeee4',edg*.72); wc=lay(wc,'7a5fae',ss(.2,.7,fbm(P,2.4,31))*.35*(1-edg)); und=ss(.15,-.35,T_.n[:,2]); wc=lay(wc,'bfe2da',und*.42); wc=wc*(.92+.14*ci*net)[:,None]
    wn=ss(-.1,.6,med)*edg; wc=wc*(1-.28*wn[:,None])+.28*wn[:,None]*irid(T_,np.mod(t*1.6+s*.9+med*.4,1),['7fd8d6','b9c4f2','e9c3e4','c9f0d2','7fd8d6']); c[w]=wc[w]; h=np.where(w,.0052*r_+.0016*net+.0008*fine,h); ro=np.where(w,.29+.05*fine,ro); tr=np.where(w,ss(.35,1.,edg)*ss(.12,.5,t)*(1-.45*r_)*.85,0*h)
    sw=np.where(T_.is_('petal'),np.minimum(np.abs(s-.5-.13*np.sin(t*5.5)),np.abs(np.abs(s-.5)-.30*np.sin(np.clip(t,0,1)*2.6))),np.minimum(np.abs(s-.30-.10*np.sin(t*6.5)-.12*t),np.abs(s-.58-.08*np.sin(t*7.5+1.2)-.10*t)))*(.55 if True else 1); we=ss(.0085,.0030,sw)*ss(.05,.14,t)*ss(.98,.70,t)*(.5+.5*ss(-.4,.5,np.sin(t*21+s*4))); em=np.where(w,we,em); c=lay(c,'bff5ee',we*.50*w)
    # ---- crest and sails
    k=T_.is_('crest'); kc=np.broadcast_to(hx('2c4a5c'),c.shape).copy(); g=ridged(np.stack([s*5,t*1.5,big],1),1.1,41,4); kc=lay(kc,'2a2352',ss(.62,.12,t)*.85); kc=lay(kc,'79b8bf',g*.42*ss(.05,.5,t)); kc=lay(kc,'5f9aa6',ss(.4,1.,t)*.4); kc=lay(kc,'cdeee4',np.maximum(np.abs(s*2-1)**5,ss(.86,1.,t))*.7); ke=ss(.017,.006,np.abs(np.abs(s-.5)-.22*np.sin(np.clip(t*1.05,0,1)*pi)))*ss(.04,.14,t); kc=lay(kc,'bff5ee',ke*.5); c[k]=kc[k]; em=np.where(k,ke*(.55+.45*np.sin(t*30)**2),em); h=np.where(k,.0055*g+.0012*net,h); tr=np.where(k,np.maximum(np.abs(s*2-1)**4,ss(.75,1,t))*.55,tr)
    k=T_.is_('sail'); g=ridged(np.stack([s*4+t,t*2.0,big],1),1.6,51,3); kc=np.broadcast_to(hx('2a2450'),c.shape).copy(); kc=lay(kc,'3f7284',ss(.1,.9,t)*.75); kc=lay(kc,'cdeee4',ss(.80,1.,t)*.65); kc=lay(kc,'8fc7c9',g*.25); c[k]=kc[k]; h=np.where(k,.004*g,h); tr=np.where(k,ss(.45,1.,t)*.7,tr)
    # ---- eyes: small, round, quite calm; a ring of pale green in a very dark blue
    e=T_.is_('eye'); r=T_.s; ec=np.broadcast_to(hx('0b1630'),c.shape).copy(); ec=lay(ec,'4fb8b4',ss(.36,.29,r)*ss(.17,.23,r)*(.60+.40*np.sin(T_.t*2*pi*37))); ec=lay(ec,'8fded0',ss(.235,.21,r)*ss(.18,.20,r)*.35); ec=lay(ec,'04070f',ss(.19,.16,r)); ec=lay(ec,'141f36',ss(.36,.5,r)); c[e]=ec[e]; em=np.where(e,ss(.35,.28,r)*ss(.17,.22,r)*.30,em); ro=np.where(e,.05,ro); h=np.where(e,0,h); m=T_.is_('lamp'); c[m]=hx('c6fbf0'); em=np.where(m,.7,em); ro=np.where(m,.12,ro); h=np.where(m,0,h); return c,h,ro,em,np.clip(tr,0,1)
run(b,paint,[((6.6,6.6,3.0),(.3,-.35,.05),50),((3.0,4.6,.95),(.15,1.55,.06),52),((6.8,-6.2,3.4),(.1,-.75,.05),46),((0,-.8,15.5),(0,-.85,0),50)],size=4096,ao=1.1,q=(82,82,78),light=dict(sky=(.12,.26,.32),sky_e=1.5,sun_e=4.6))
