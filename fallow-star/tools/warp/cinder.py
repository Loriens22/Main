"""The rocks of Cindervale. cinder.py [NAMES...] [look]: sculpts what is named (all without names) into raw/cinder/NAME.npz; cinder.py join: puts the kit together, raw/cirock.glb and public/tex/ci_bake_n.webp"""
import sys,time; from rocklib import *
OUT=os.path.join(ROOT,'raw','cinder'); os.makedirs(OUT,exist_ok=True)
def spread(r,n,R,a0=0.,arc=2*pi,j=.2): return [(R*math.cos(a0+(i+.5)/n*arc+r.normal()*j),R*math.sin(a0+(i+.5)/n*arc+r.normal()*j)) for i in range(n)]
# ---- the spires. H about 40..60 m at size 1
def horn_a():
    """the great faceted horn at the left of the picture: standing slabs with slanted broken tops, stepping down to the right, and a point like a shark's fin"""
    r=np.random.default_rng(3); S=[Shard(r,(-1.5,0),55,12.5,5,(.11,.0),.13,3.14,.96,as_=.58,ro=.2),Shard(r,(-7.6,1.4),46,9.0,5,(.05,.0),.02,0,.95,as_=.6,ro=.5,top=(33,-.55,.2)),Shard(r,(6.6,.6),58,7.4,4,(-.05,.01),.0,0,.90,as_=.62,ro=1.2,top=(31,.75,-.2)),Shard(r,(10.6,-1.8),44,6.6,4,(-.09,.03),.0,0,.85,as_=.6,ro=1.1,top=(21.5,.55,.25)),Shard(r,(2.6,-6.2),50,7.6,5,(-.02,.09),.0,0,.95,as_=.55,ro=.15,top=(26,.3,.7)),Shard(r,(-13.2,-1.2),30,6.8,5,(.12,.01),.0,0,.9,as_=.6,ro=.9,top=(18,-.7,.2)),Shard(r,(-4.6,-7.2),30,6.4,4,(.03,.12),.0,0,.9,as_=.6,ro=.1,top=(15.5,-.3,.6)),Shard(r,(1.0,6.8),40,7.6,5,(.01,-.10),.0,0,1.0,as_=.6,ro=.2,top=(27,.2,-.5)),Shard(r,(14.4,1.4),20,5.0,4,(-.12,-.02),.0,0,.8,as_=.6,ro=1.3,top=(9.5,.6,.0)),Shard(r,(8.4,-7.0),18,5.0,5,(-.08,.12),.0,0,.8,as_=.6,ro=.4,top=(8.5,.3,.5))]
    return Rock('horn_a',S,(-23,-15,-2.4),(21,15,55),3,.25)
def horn_b():
    """the double peak before the sun: a tall narrow fin, and a round-shouldered mountain leaning on it"""
    r=np.random.default_rng(8); S=[Shard(r,(-8,0),62,10.5,5,(.05,.0),.09,3.2,.90,as_=.66,ro=.1,waist=(.62,.10,.14)),Shard(r,(7.4,1.0),54,15.5,6,(-.05,.0),.02,.4,.92,as_=.7,ro=.0,top=(43,.42,-.15)),Shard(r,(-16.5,-1.5),40,9.0,5,(.14,.02),.0,0,.95,as_=.6,ro=.6,top=(27,-.6,.1)),Shard(r,(17.6,-2.5),44,9.6,5,(-.11,.02),.0,0,.95,as_=.62,ro=1.2,top=(24,.62,.1)),Shard(r,(1.0,-8.0),46,10.2,5,(.0,.12),.03,1.2,1.0,as_=.55,ro=.0,top=(29,.2,.55)),Shard(r,(-3,9.0),40,9.6,5,(.02,-.13),.0,0,1.0,as_=.55,ro=.1,top=(26,-.1,-.6)),Shard(r,(25.0,2.2),24,7.6,4,(-.14,-.03),.0,0,.9,as_=.6,ro=1.0,top=(12.5,.6,0)),Shard(r,(-24.0,2.0),22,6.6,5,(.16,-.02),.0,0,.9,as_=.6,ro=.7,top=(11,-.6,.2)),Shard(r,(12,-9.5),26,8,5,(-.05,.14),0,0,.9,as_=.6,ro=.2,top=(14,.3,.6))]
    return Rock('horn_b',S,(-34,-21,-2.4),(35,21,63),8,.3,((10.,1.05,2.2),(3.8,.28,2.2),(1.3,.05,1.8)),(5.8,.46,3.4))
def horn_c():
    """the beak at the right: a thick neck, a waist, a head cut off square that leans out over the flat"""
    r=np.random.default_rng(12); S=[Shard(r,(2.0,0),70,11.0,5,(-.12,.0),.20,3.2,.62,as_=.62,ro=.1,waist=(.36,.36,.10)),Shard(r,(5.6,1.6),40,9.0,5,(-.06,-.03),.03,3.0,.95,as_=.6,ro=.5,top=(22,-.45,.15)),Shard(r,(10.2,-2.6),30,7.2,4,(-.08,.04),.0,0,.9,as_=.6,ro=1.2,top=(14.5,.6,.1)),Shard(r,(-4.4,3.4),22,6.2,5,(.08,-.08),.0,0,.9,as_=.6,ro=.7,top=(10,-.6,-.2)),Shard(r,(1.0,-6.6),26,6.6,5,(.0,.10),.0,0,.9,as_=.6,ro=.2,top=(12.5,-.2,.6))]
    def cut(d,x,y,z): return smx(d,(z*.90-x*.44-(37.5))*.97,.3)
    return Rock('horn_c',S,(-24,-16,-2.4),(20,15,47),12,.3,((8.5,.90,2.2),(3.2,.24,2.2),(1.1,.045,1.8)),(4.8,.38,3.4),extra=cut)
def horn_d():
    """a needle"""
    r=np.random.default_rng(21); S=[Shard(r,(0,0),47,5.0,5,(.03,.0),.06,2.4,1.0,as_=.7),Shard(r,(3.0,.6),36,4.3,4,(-.04,.0),.0,0,.95,as_=.6,top=(23,.7,.1)),Shard(r,(-3.0,1.2),30,4.2,5,(.07,-.02),.0,0,.95,as_=.6,top=(16.5,-.8,.2)),Shard(r,(-.6,-3.6),24,4.2,4,(.0,.10),.0,0,.95,as_=.6,ro=.1,top=(11,.2,.7)),Shard(r,(5.0,-2.4),14,3.6,5,(-.10,.05),.0,0,.9,as_=.6,top=(6.5,.6,.3)),Shard(r,(-5.4,-1.8),11,3.2,4,(.10,.04),0,0,.9,as_=.6,top=(5,-.6,.3))]
    return Rock('horn_d',S,(-11,-10,-2.2),(11,9,48),21,.2,((5.2,.50,2.6),(2.0,.15,2.2),(.7,.03,1.8)),(3.0,.24,3.6))
def horn_e():
    """a blade on edge, leaning, with teeth along its back"""
    r=np.random.default_rng(29); S=[]
    for i,(x,h,w,tp) in enumerate(((-13,24,5.6,(14,-.7,0)),(-8.0,38,6.0,(25,-.55,0)),(-2.4,46,6.6,None),(3.4,42,6.0,(29,.7,0)),(9.0,32,5.6,(20,.75,0)),(14.2,20,5.0,(10,.7,0)))): S.append(Shard(r,(x,.35*math.sin(i*2)),h,w,5,(.14,.02),.05,.1,1.0,flat=.6,as_=.6,ro=0,top=tp))
    def thin(d,x,y,z): return smx(d,(np.abs(y-.06*z+.6*np.sin(x*.21))-(4.0-.052*z))*.98,.3)
    return Rock('horn_e',S,(-22,-8,-2.2),(28,9,47),29,.25,((6.4,.60,2.4),(2.4,.18,2.2),(.8,.035,1.8)),(3.4,.30,3.4),extra=thin)
def horn_f():
    """three broken needles out of one foot"""
    r=np.random.default_rng(37); S=[Shard(r,(-3.6,0),37,4.6,5,(-.08,.02),.04,3.4,1.0,as_=.7),Shard(r,(2.8,1.4),36,4.4,4,(.10,.01),.05,.2,.95,as_=.65,top=(25,.9,.1)),Shard(r,(.4,-3.8),30,4.2,5,(.01,-.12),.02,5.0,.95,as_=.6,top=(17,.2,-.8)),Shard(r,(0,0),20,8.4,6,(0,0),.0,0,.8,as_=.8,top=(8,.1,.1)),Shard(r,(7.0,-1.4),18,4.2,4,(.03,0),0,0,.9,as_=.6,top=(7.5,.7,.1)),Shard(r,(-7.6,2.2),18,4.0,5,(-.03,.03),0,0,.9,as_=.6,top=(8.5,-.7,0))]
    return Rock('horn_f',S,(-15,-13,-2.2),(15,11,38),37,.25,((5.0,.46,2.4),(1.9,.14,2.2),(.7,.03,1.8)),(2.9,.24,3.4))
def crag_a():
    """a length of wall, torn along its crest: for skylines and the edge of plateaux"""
    r=np.random.default_rng(44); S=[]
    for i in range(13): x=-42+i*7.0+r.normal()*1.2; h=26+15*math.sin(i*.55+.4)+r.normal()*5; S.append(Shard(r,(x,r.normal()*1.8),max(14,h)*1.5,8.6,5,(r.normal()*.05,r.normal()*.03),.03,r.uniform(0,6),.85,as_=.62,ro=r.uniform(-.3,.3),top=(max(12,h),r.uniform(-.8,.8),r.uniform(-.2,.4))))
    for i in range(10): S.append(Shard(r,(-40+i*9.0+r.normal()*2,-7.0+r.normal()*1.6),30,7.2,5,(r.normal()*.04,.12),0,0,.9,as_=.55,ro=0,top=(r.uniform(7,17),r.uniform(-.5,.5),.6)))
    return Rock('crag_a',S,(-56,-17,-2.4),(56,13,50),44,.3,((9.,.95,2.2),(3.5,.26,2.2),(1.2,.05,1.8)),(5.2,.44,3.2))
def slab_a():
    """a broken table: thin plates one on another. Every plate is a stack of beds that broke off at different places, so its rim goes down in ledges; the rim is bitten, and no corner is left square"""
    r=np.random.default_rng(51); L=[]
    for i in range(7):
        n=9; an=np.sort((np.arange(n)+r.uniform(-.32,.32,n))/n*2*pi)+r.uniform(0,6.28); L.append((r.normal()*2.3*(1-i*.09),r.normal()*2.0*(1-i*.09),i*.54-.5,7.0-i*.78+r.normal()*.4,5.6-i*.62+r.normal()*.35,.46+r.uniform(0,.34),r.uniform(0,3.1),r.normal()*.045,r.normal()*.045,[(math.cos(q),math.sin(q),r.uniform(.70,1.02)) for q in an],r.uniform(-.24,.24,8)))
    def body(d,x,y,z):
        o=None; b0=np.abs(noise(x,y,z*.25,.085,511)); fine_=noise(x,y,z,.9,517)
        for i,(cx,cy,cz,a,b,h,ro,tx,ty,C,J_) in enumerate(L):
            c_,s_=math.cos(ro),math.sin(ro); u,v=(x-cx)*c_+(y-cy)*s_,-(x-cx)*s_+(y-cy)*c_; w=z-cz-tx*u-ty*v+.10*noise(x,y,z*0+i*9.,.16,521+i); e=None
            for p,q_,k in C: q=u*p+v*q_-math.hypot(p*a,q_*b)*k; e=q if e is None else smx(e,q,.35)
            t=np.clip((w/h+.5)*4,0,7.999); j=np.floor(t).astype(int); f=t-j; J0=np.asarray(J_); led=J0[j]+(J0[np.minimum(j+1,7)]-J0[j])*np.clip((f-.86)/.14,0,1)
            bite=.95*np.abs(noise(x+i*31.,y,z*.2,.17,531+i))+.42*np.abs(noise(x,y+i*17.,z*.3,.46,541+i))-.42; q=e+led+bite+.07*fine_+.22*w; q=smx(q,np.abs(w)-h*.5,.045); o=q if o is None else smn(o,q,.06)
        return smn(o,d+9.,.1) if d is not None else o
    return Rock('slab_a',[Shard(r,(0,0),1,1,5)],(-13,-12,-1.2),(13,12,4.8),51,.3,((2.4,.10,1.),(.85,.055,1.),(.33,.022,1.)),(1.9,.15,1.),(.40,.045,(.05,.03)),extra=body)
def boul(seed,R,name,sq=.8):
    r=np.random.default_rng(seed); A=unit(r.normal(size=(15,3))*[1,1,.9]); Q=r.uniform(.70,1.0,15)
    def body(d,x,y,z):
        o=None
        for a,q in zip(A,Q): e=x*a[0]+y*a[1]+(z-R*.42*sq)*a[2]/sq-R*q; o=e if o is None else smx(o,e,.06*R)
        return o
    return Rock(name,[Shard(r,(0,0),1,1,5)],(-R*1.25,-R*1.25,-R*.5),(R*1.25,R*1.25,R*1.5),seed,.3,((R*.8,R*.055,1.),(R*.34,R*.026,1.),(R*.13,R*.010,1.)),(R*.62,R*.05,1.2),(R*.30,R*.018,(.2,.1)),extra=body)
def boul_a(): return boul(61,2.0,'boul_a')
def boul_b(): return boul(67,1.6,'boul_b',.55)
def arch_a():
    """the Needle's Eye: a heavy leg and a lean one that meet high up; what has fallen out between them lies below"""
    r=np.random.default_rng(73); S=[Shard(r,(-16,0),66,10.2,5,(.24,.0),.05,0,.9,as_=.7,ro=.2,top=(46,-.5,.1)),Shard(r,(13.5,1.0),58,6.6,5,(-.21,-.02),.06,3.1,.8,as_=.75,ro=1.2,top=(44,.7,.1)),Shard(r,(-24,-2.0),36,6.6,5,(.16,.03),0,0,.85,as_=.6,top=(19,-.6,.2)),Shard(r,(19.5,2.5),25,5.0,5,(-.14,0),0,0,.8,as_=.6,top=(12,.7,0)),Shard(r,(-13,6.5),27,5.4,5,(.06,-.14),0,0,.8,as_=.6,top=(13,.1,-.5)),Shard(r,(14,-5.5),19,4.4,5,(-.04,.12),0,0,.8,as_=.6,top=(9,.2,.5)),Shard(r,(-30,3),16,4.6,5,(.2,-.05),0,0,.8,as_=.6,top=(8,-.4,.3)),Shard(r,(2.5,-7),6,3.6,5,(.5,.2),0,0,.8,as_=.5,top=(3,.5,.3))]
    def body(d,x,y,z):
        u=x+1.5; c=35.5-.052*u*u-.0009*u*u*u; t=2.7+.020*u*u+.6*np.sin(x*.9+1)+.4*np.sin(x*2.1); w=2.9+.010*u*u+.4*np.sin(x*1.3+2); b=np.maximum(np.maximum(np.abs(u)-14.5,(np.abs(z-c)-t)*.62),np.abs(y-.4-.05*x)-w)
        return smn(d,b,2.6)
    return Rock('arch_a',S,(-37,-14,-2.4),(27,15,52),73,.3,((7.,.90,1.9),(2.7,.30,1.9),(1.0,.05,1.7)),(4.6,.34,2.6),extra=body)
def vent(seed,H,R,name,two=False):
    """a chimney of crust grown round a vent: lip over lip, hollow"""
    r=np.random.default_rng(seed); L=[(0,0,H,R)]+([(R*1.25,R*.5,H*.62,R*.72),(-R*.9,R*1.0,H*.34,R*.62)] if two else [(R*1.1,-.4*R,H*.36,R*.55)]); ph=r.uniform(0,6.28,6); lip=[(r.uniform(.12,.95),r.uniform(0,6.28),r.uniform(.6,1.2)) for _ in range(11)]
    def body(d,x,y,z):
        o=None
        for k,(cx,cy,h,R0) in enumerate(L):
            u,v=x-cx-.10*z*np.sin(z*.6+k),y-cy-.07*z*np.cos(z*.5+k); a=np.arctan2(v,u); q=np.sqrt(u*u+v*v); t=np.clip(z/h,-.2,1.1); rr=R0*(.40+.75*np.abs(1-np.minimum(t,1))**1.7+.10*np.sin(a*5+ph[k]+z*1.7)*(1-t*.5)+.05*np.sin(a*11+ph[k+1]-z*2.6))
            for zz,aa,w in lip: rr=rr+R0*.20*w*np.exp(-((t-zz)/.030)**2)*(.55+.45*np.cos(a-aa))*np.where(t<zz,1.,.8)
            e=np.maximum((q-rr)*.72,(z-h-.10*R0*np.sin(a*3+ph[k]))*.9); e=smx(e,-(q-R0*(.20+.10*t))*.8,.10*R0) if k<2 else e; o=e if o is None else smn(o,e,.30*R0)
        return o
    return Rock(name,[Shard(r,(0,0),1,1,5)],(-R*2.6,-R*2.4,-.6),(R*3.0,R*2.6,H*1.10),seed,.2,((R*.55,.05*R,1.2),(R*.22,.028*R,1.)),None,(.16,.020,(.05,.03)),extra=body)
def vent_a(): return vent(81,6.4,1.9,'vent_a')
def vent_b(): return vent(87,3.4,1.5,'vent_b',True)
K={'horn_a':(horn_a,.13,(15000,3600,520,170),1024),'horn_b':(horn_b,.17,(16000,3800,560,190),1024),'horn_c':(horn_c,.13,(13000,3200,460,150),1024),'horn_d':(horn_d,.09,(9000,2200,300,100),1024),'horn_e':(horn_e,.11,(12000,2900,420,150),1024),'horn_f':(horn_f,.10,(11000,2700,400,150),1024),'crag_a':(crag_a,.18,(17000,4200,640,240),1024),'slab_a':(slab_a,.066,(8200,2000,280,110),1024),'boul_a':(boul_a,.05,(2600,640,110,60),512),'boul_b':(boul_b,.045,(2200,560,100,60),512),'arch_a':(arch_a,.15,(16000,4000,620,260),1024),'vent_a':(vent_a,.055,(7000,1700,240,90),512),'vent_b':(vent_b,.045,(6500,1600,230,90),512)}
SKIN={'vent_a':'S','vent_b':'S'}
def make(n):
    t0=time.time(); fn,h,(a,b,c,e),N=K[n]; rk=fn(); kit.reset(); v,t=rk.grid(h); v=relax(v,t,1); print(n,len(t),'faces',round(time.time()-t0,1),'s',flush=True); hi=mesh('hi',v,t); o0=less(hi,n+'_0',a); uv=unwrap(o0,.005); sm=mesh('sm',relax(v,t,5),t); o1=less(sm,n+'_1',b); o2=less(o1,n+'_2',c); o3=less(o1,n+'_c',e); nn={}
    for o,lv,m in((o0,9,'CIBAKE'),(o1,1,'CIROCK'),(o2,1,'CIROCK')): nn[o.name]=finish(o,rk,lv,m)
    I=bake(o0,rk,nn[n+'_0'][0],N); print(n,'baked',round(time.time()-t0,1),'s',flush=True); d={'I':(I*255+.5).astype(np.uint8)}
    for o in(o0,o1,o2,o3):
        k=o.name[len(n):]; me=o.data; d['v'+k]=co(me).astype(F); d['t'+k]=fa(me)
        if k!='_c': d['n'+k]=nn[o.name][2].astype(F); d['a'+k]=nn[o.name][1].astype(F)
    uv=np.empty(len(o0.data.loops)*2,F); o0.data.uv_layers[0].data.foreach_get('uv',uv); d['uv']=uv.reshape(-1,2); np.savez_compressed(f'{OUT}/{n}.npz',**d); print(n,'done',round(time.time()-t0,1),'s',flush=True)
def lite(n):
    """the far grade and the plain body again, from a coarse cut"""
    fn,h,(a,b,c,e),N=K[n]; rk=fn(); kit.reset(); v,t=rk.grid(h*4.4,True); v=relax(v,t,1,.35); m=mesh('m',v,t); d=dict(np.load(f'{OUT}/{n}.npz')); w=[]
    if len(d['t_1'])>b*1.3: v1,t1=rk.grid(h*2.2,True); w.append((less(mesh('m1',relax(v1,t1,1,.35),t1),n+'_1',b),'_1'))
    w+=[(less(m,n+'_2',c),'_2'),(less(m,n+'_c',e),'_c')]
    for o,k in w:
        if k!='_c': _,ao,N_=finish(o,rk,1,'CIROCK'); d['n'+k]=N_.astype(F); d['a'+k]=ao.astype(F)
        d['v'+k]=co(o.data).astype(F); d['t'+k]=fa(o.data)
    np.savez_compressed(f'{OUT}/{n}.npz',**d); print(n,'lite',len(t),[len(d['t_'+q]) for q in '012c'],flush=True)
# ---- things with plain faces, made corner by corner
def rot(ax,a): ax=unit(np.asarray(ax,float)); c,s=math.cos(a),math.sin(a); x,y,z=ax; return np.array([[c+x*x*(1-c),x*y*(1-c)-z*s,x*z*(1-c)+y*s],[y*x*(1-c)+z*s,c+y*y*(1-c),y*z*(1-c)-x*s],[z*x*(1-c)-y*s,z*y*(1-c)+x*s,c+z*z*(1-c)]])
def blades(seed,n,L,W,spread_,q,upr=.25):
    """selenite: long flat six-sided blades with chisel ends, out of one foot"""
    r=np.random.default_rng(seed); V,T,A=[],[],[]
    for i in range(n):
        a=r.uniform(0,6.28); tl=abs(r.normal(0,spread_))+(.0 if i<2 else .12); l=L*r.uniform(.35,1.)*(1.15 if i==0 else 1)*(1-.35*min(1,tl)); w=W*r.uniform(.5,1.)*(l/L)**.5; t=w*r.uniform(.28,.5); o=np.array([math.cos(a),math.sin(a),0])*W*r.uniform(.1,1.6)*(i>0); M=rot([-math.sin(a),math.cos(a),0],tl)@rot([0,0,1],r.uniform(0,6.28)); sk=r.uniform(-.8,.8)
        if q==2 and i>=max(3,n//3): break
        ring=[(-1,0),(-.55,.5),(.55,.5),(1,0),(.55,-.5),(-.55,-.5)] if q<2 else [(-1,0),(0,.5),(1,0),(0,-.5)]; lv=[(-.10*l,1.0,0),(l*.45,.96,0),(l*(1-.55*w/l),.90,sk)] if q==0 else [(-.1*l,1.,0),(l*(1-.55*w/l),.92,sk)]
        P=[]; 
        for z,s,k in lv: P.append(np.array([[x*w*s,y*t*2*s,z+k*x*w*.35] for x,y in ring]))
        tip=np.array([[-.42*w*(1-.4*sk),0,l],[.42*w*(1+.4*sk),0,l*(1+.02*sk)]]); m=len(ring); pts=np.concatenate(P+[tip])@M.T+o; b=len(np.concatenate(V)) if V else 0; f=[]
        for j in range(len(lv)-1):
            for k in range(m): u,v_=j*m+k,j*m+(k+1)%m; f+=[(u,u+m,v_),(v_,u+m,v_+m)]
        e=(len(lv)-1)*m; ti=len(lv)*m
        for k in range(m): u,v_=e+k,e+(k+1)%m; xa,xb=ring[k][0],ring[(k+1)%m][0]; ta=ti+(1 if xa>0 or (xa==0 and xb>0) else 0); tb=ti+(1 if xb>0 or (xb==0 and xa>0) else 0); f.append((u,ta,v_)); f+= [(v_,ta,tb)] if ta!=tb else []
        V.append(pts); T.append(np.array(f)+b); A.append(np.clip(np.concatenate([np.full(m,z/l) for z,_,_ in lv]+[np.ones(2)]),0,1))
    return np.concatenate(V),np.concatenate(T),np.concatenate(A)
def panes(seed,n,R,q):
    """broken red glass: curved plates on edge, their rims bevelled"""
    r=np.random.default_rng(seed); V,T,A=[],[],[]
    for i in range(n):
        if q==2 and i>=max(2,n//2): break
        k=5+int(r.integers(0,3)); an=np.sort(r.uniform(0,6.28,k)); an=np.linspace(0,6.28,k,endpoint=False)+r.normal(0,.22,k); rad=R*r.uniform(.45,1.,k)*(1 if i==0 else r.uniform(.4,.85)); th=R*.045*r.uniform(.7,1.4); cv=r.uniform(-.22,.22)/R; S_=3 if q==0 else 1; ring=[]
        for j in range(k):
            a0,a1,r0,r1=an[j],an[(j+1)%k]+(6.28 if j==k-1 else 0),rad[j],rad[(j+1)%k]; p0,p1=np.array([math.cos(a0)*r0,math.sin(a0)*r0]),np.array([math.cos(a1)*r1,math.sin(a1)*r1])
            for u in range(S_): f=u/S_; ring.append(p0*(1-f)+p1*f+(p1-p0)[::-1]*[-1,1]*(r.normal()*.03 if u else 0))
        ring=np.array(ring); m=len(ring); lay=[(ring*0,th*.5,1),(ring*.55,th*.5,0),(ring*(1-.05),th*.5,0),(ring,th*.15,0),(ring,-th*.15,0),(ring*(1-.05),-th*.5,0),(ring*.55,-th*.5,0),(ring*0,-th*.5,1)] if q==0 else [(ring*0,th*.5,1),(ring,th*.4,0),(ring,-th*.4,0),(ring*0,-th*.5,1)]; pts,idx,b=[],[],0
        for P_,z,one in lay:
            if one: pts.append(np.array([[0,0,z]])); idx.append((b,1)); b+=1
            else: pts.append(np.stack([P_[:,0],P_[:,1],z+cv*(P_[:,0]**2+.4*P_[:,1]**2)],1)); idx.append((b,m)); b+=m
        f=[]
        for (a_,na),(b_,nb) in zip(idx,idx[1:]):
            for j in range(m):
                j2=(j+1)%m
                if na==1: f.append((a_,b_+j,b_+j2))
                elif nb==1: f.append((a_+j,b_,a_+j2))
                else: f+=[(a_+j,b_+j,a_+j2),(a_+j2,b_+j,b_+j2)]
        P_=np.concatenate(pts); a=r.uniform(0,6.28); M=rot([0,0,1],a)@rot([1,0,0],1.571-abs(r.normal(.15,.35)))@rot([0,0,1],r.uniform(0,6.28)); lo=(P_@M.T)[:,2].min(); o=np.array([math.cos(a*3)*R*.7*(i>0),math.sin(a*3)*R*.7*(i>0),-lo*r.uniform(.30,.72)]); base=len(np.concatenate(V)) if V else 0; V.append(P_@M.T+o); T.append(np.array(f)+base); A.append(np.full(len(P_),r.uniform(.2,1)))
    return np.concatenate(V),np.concatenate(T),np.concatenate(A)
PLAIN={'salt_a':('CIGEM',lambda q:blades(5,15,3.4,.36,.42,q)),'salt_b':('CIGEM',lambda q:blades(9,20,.62,.075,.55,q)),'salt_c':('CIGEM',lambda q:blades(13,8,6.4,.62,.30,q)),'pane_a':('CIGLASS',lambda q:panes(3,6,1.7,q)),'pane_b':('CIGLASS',lambda q:panes(7,9,.55,q)),'pane_c':('CIGLASS',lambda q:panes(11,3,3.1,q))}
def flat(name,v,t,a,mat,smooth_=False):
    o=mesh(name,v,t); me=o.data; tt=fa(me); fn=np.cross(v[tt[:,1]]-v[tt[:,0]],v[tt[:,2]]-v[tt[:,0]]); L=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); li=tt.ravel(); q=np.ones((len(li),4),F); q[:,0]=np.clip(.35+.9*v[li,2]/max(.3,.35*v[:,2].max()),.35,1); q[:,1]=0; q[:,2]=a[li]; L.data.foreach_set('color',q.ravel()); N_=np.repeat(unit(fn),3,0); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.normals_split_custom_set(N_.tolist()); me.materials.append(bpy.data.materials.get(mat) or bpy.data.materials.new(mat)); return o
ATL=[('horn_a',0,0,1),('horn_b',1,0,1),('horn_c',2,0,1),('horn_d',3,0,1),('horn_e',0,1,1),('horn_f',1,1,1),('crag_a',2,1,1),('arch_a',3,1,1),('slab_a',2,2,1),('boul_a',.5,2,.5),('boul_b',0,2.5,.5),('vent_a',.5,2.5,.5),('vent_b',1,2,.5)]
def join():
    """the kit: raw/cirock.glb with every rock in its grades, and the picture of slopes they share"""
    from PIL import Image
    kit.reset(); W,H=4096,3072; img=np.full((H,W,3),(128,128,140),np.uint8); tris=0
    for n,cx,cy,sz in ATL:
        f=f'{OUT}/{n}.npz'
        if not os.path.exists(f): print('missing',n); continue
        d=np.load(f); I=d['I']; N=int(sz*1024); assert I.shape[0]==N,(n,I.shape); x0,y0=int(cx*1024),int(cy*1024); img[y0:y0+N,x0:x0+N]=I; sk=SKIN.get(n,'')
        for k in('_0','_1','_2','_c'):
            o=mesh(n+k,d['v'+k],d['t'+k]); me=o.data; tris+=len(d['t'+k])
            if k=='_c': me.materials.append(bpy.data.materials.get('C') or bpy.data.materials.new('C')); continue
            me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.normals_split_custom_set(d['n'+k].tolist()); L=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); t=d['t'+k].ravel(); q=np.ones((len(t),4),F); q[:,0]=d['a'+k][t]; q[:,1]=ss(.35,.85,d['n'+k][:,2]); q[:,2]=1. if sk else 0.; L.data.foreach_set('color',q.ravel()); m=('CIBAKE' if k=='_0' else 'CIROCK'); me.materials.append(bpy.data.materials.get(m) or bpy.data.materials.new(m))
            if k=='_0': uv=d['uv'].copy(); uv[:,0]=(x0+uv[:,0]*N)/W; uv[:,1]=1-(y0+(1-uv[:,1])*N)/H; me.uv_layers.new(name='UVMap').data.foreach_set('uv',uv.astype(F).ravel())
    for n,(m,fn) in PLAIN.items():
        for q in(0,1,2): v,t,a=fn(q); flat(f'{n}_{q}',v,t,a,m); tris+=len(t)
        v,t,a=fn(2); o=mesh(n+'_c',v,t); o.data.materials.append(bpy.data.materials.get('C') or bpy.data.materials.new('C'))
    Image.fromarray(img).save(os.path.join(ROOT,'public/tex/ci_bake_n.webp'),quality=92,method=6); os.makedirs(os.path.join(ROOT,'public/tex/lo'),exist_ok=True); Image.fromarray(img).resize((W//2,H//2),Image.LANCZOS).save(os.path.join(ROOT,'public/tex/lo/ci_bake_n.webp'),quality=92,method=6)
    bpy.ops.export_scene.gltf(filepath=os.path.join(ROOT,'raw/cirock.glb'),export_format='GLB',export_yup=True,export_apply=False,export_texcoords=True,export_normals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_materials='EXPORT',export_image_format='NONE'); print('kit',tris,'triangles',round(os.path.getsize(os.path.join(ROOT,'raw/cirock.glb'))/1e6,1),'MB')
if __name__=='__main__':
    A=[a for a in sys.argv[1:]]; 
    if 'lite' in A:
        for n in [a for a in A if a in K] or [n for n in K if os.path.exists(f'{OUT}/{n}.npz')]: lite(n)
        sys.exit()
    if 'join' in A: join(); sys.exit()

    for n in [a for a in A if a in K] or ([] if 'join' in A or 'look' in A else list(K)): make(n)
