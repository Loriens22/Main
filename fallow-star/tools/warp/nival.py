"""The ice, the glass and the stones of Nivalith. nival.py [NAMES...]: sculpts what is named (all without names) into raw/nival/NAME.npz; nival.py join: puts the kit together, raw/nirock.glb and public/tex/ni_bake_n.webp.
Four stuffs: ICE (blue, bubbles, bands of old snow), GLA (silica glass, violet), OBS (volcanic glass, black), STO (warm stone and the crust round the vents)."""
import sys,time; from rocklib import *
import cinder as C0
OUT=os.path.join(ROOT,'raw','nival'); os.makedirs(OUT,exist_ok=True); rot=C0.rot
class Ice(Rock):
    """a rock whose faces the wind has hollowed out (dim: size, depth, how much taller than wide) or that broke like glass: hollows with rings in them (ring: size, depth, rings to the metre, how deep those)"""
    def __init__(s,*a,dim=(),ring=(),wind=None,**k):
        super().__init__(*a,**k); q=s.sd*31+5; s.dim=[(Facets(q+i,z,s.lo,s.hi,st),z,am) for i,(z,am,st) in enumerate(dim)]; s.ring=[(Facets(q+50+i,z,s.lo,s.hi,1.2),z,am,f,ar) for i,(z,am,f,ar) in enumerate(ring)]; s.wind=wind
    def fine(s,d,x,y,z,lv=9):
        d=super().fine(d,x,y,z,lv)
        for i,(f,z0,am) in enumerate(s.dim):
            if i>lv-1: break
            e,_=f.K.query(f.q(x,y,z),workers=2); e=(e/z0).reshape(np.shape(x)); w=1. if s.wind is None else s.wind(x,y,z); d=d+am*w*np.clip(1-(e/.78)**2,-.25,1)
        for i,(f,z0,am,fr,ar) in enumerate(s.ring):
            p=f.q(x,y,z); e,j=f.K.query(p,workers=2); e=(e/z0).reshape(np.shape(x)); d=d+am*np.clip(1-(e/.80)**2,-.3,1)
            if lv>2: o=f.c[j]+f.g[j]*z0*.9; r=np.linalg.norm(p-o,axis=1).reshape(np.shape(x)); d=d+ar*np.sin(r*fr*6.283+2.*noise(x,y,z,.35,s.sd))*np.clip(1.15-e,0,1)
        return d
    def band(s): return 0
def box(x,y,z,c,h,M,cut=()):
    """a block: middle, half sizes, how it is turned; cut: more planes (direction, distance) in its own axes"""
    X=np.stack([x-c[0],y-c[1],z-c[2]],-1)@M; d=None
    for i in range(3): e=np.abs(X[...,i])-h[i]; d=e if d is None else np.maximum(d,e)
    for n,q in cut: n=unit(np.array(n,float)); d=np.maximum(d,X@n-q)
    return d
def boxes(L,k):
    def body(d,x,y,z):
        o=None
        for c,h,M,cut in L: e=box(x,y,z,c,h,M,cut); o=e if o is None else smn(o,e,k)
        return o
    return body
E3=lambda a,b,c: rot([0,0,1],a)@rot([0,1,0],b)@rot([1,0,0],c)
NIL=lambda r:[Shard(r,(0,0),1,1,5)]
SM=((6.,.01,2.),)
# ---- the edge of the shelf: a wall where ice has broken away for ten thousand years. It looks towards -y
def face(seed,name):
    r=np.random.default_rng(seed); L=[]; x=-33.
    while x<33:
        w=r.uniform(4.2,10.5); cx=x+w/2; o=r.uniform(-3.6,2.6); top=108+r.uniform(-7,3.5); zb=r.uniform(22,86); sl=r.uniform(-.55,.55); st=r.uniform(1.0,4.6)*(1 if r.random()<.62 else -.7); a=r.normal()*.13; tl=r.uniform(-.020,.045)
        for (z0,z1,oo,cs) in((-6,zb+2,o,1),(zb-2,top,o+st,-1)):
            M=E3(a+r.normal()*.05,r.normal()*.006,tl); h=(w*.5+.10,9.,(z1-z0)/2); q=[((-.9*sl if cs<0 else sl,.35*cs,.9*cs),h[2]*.985)] if cs>0 else [((r.uniform(-.4,.4),-.35,1),h[2]*.97),((-sl,-.35,-.9),h[2]*.985)]; L.append(((cx,6.+oo+9.*0,(z0+z1)/2),h,M,q))
        if r.random()<.30: zz=r.uniform(6,60); L.append(((cx+r.uniform(-1,1),-3.4+o*.5,zz),(w*.33,2.6,r.uniform(5,14)),E3(a+r.normal()*.2,0,.03),[((r.uniform(-.6,.6),-.5,1),r.uniform(5,9)),((r.uniform(-.6,.6),-.7,-1),r.uniform(5,9))]))
        x+=w-.05
    for i in range(16): L.append(((r.uniform(-32,32),-5.5-abs(r.normal())*3.4,r.uniform(-.6,1.6)),(r.uniform(.9,3.4),r.uniform(.8,2.4),r.uniform(.7,2.6)),E3(r.uniform(0,6),r.normal()*.5,r.normal()*.5),[((r.normal(),r.normal(),r.normal()),r.uniform(.8,2.2))]))
    return Ice(name,NIL(r),(-34.5,-15,-3),(34.5,12.5,113),seed,.3,((7.5,.42,2.6),(2.6,.14,2.0),(.9,.04,1.6)),(7.5,.42,3.8),(2.7,.13,(.012,.02)),extra=boxes(L,.5),dim=((3.1,.20,1.5),(1.2,.07,1.3)))
def face_a(): return face(5,'face_a')
def face_b(): return face(14,'face_b')
def serac(seed,name,n,H,sp):
    """towers that have come away and stand by themselves, leaning"""
    r=np.random.default_rng(seed); L=[]
    for i in range(n):
        a=r.uniform(0,6.28); R=sp*math.sqrt(i/n)*1.0; h=H*r.uniform(.45,1.)*(1.08 if i==0 else 1); w=r.uniform(2.6,5.0)*(1.25 if i==0 else 1); M=E3(r.uniform(-.4,.4),r.normal()*.07,r.normal()*.08); L.append(((R*math.cos(a),R*math.sin(a),h/2-2),(w,w*r.uniform(.6,.95),h/2+2),M,[((r.uniform(-1,1),r.uniform(-1,1),1.2),h*.40),((1,r.uniform(.3,1),r.uniform(-.1,.1)),w*1.16),((-1,r.uniform(-.8,.8),r.uniform(-.05,.05)),w*1.12),((r.uniform(-.5,.5),1,.02),w*.8)]))
    for i in range(12): a=r.uniform(0,6.28); R=sp*r.uniform(.8,1.5); L.append(((R*math.cos(a),R*math.sin(a),r.uniform(-.3,.9)),tuple(r.uniform(.5,1.8,3)),E3(r.uniform(0,6),r.normal()*.5,r.normal()*.5),[((r.normal(),r.normal(),r.normal()),r.uniform(.5,1.2))]))
    return Ice(name,NIL(r),(-sp*1.5-4,-sp*1.5-4,-2),(sp*1.5+4,sp*1.5+4,H*1.06),seed,.3,((4.2,.34,2.2),(1.5,.10,1.8),(.6,.025,1.6)),(4.6,.30,3.2),(1.9,.09,(.05,.03)),extra=boxes(L,.35),dim=((2.0,.18,1.4),(.8,.06,1.2)))
def serac_a(): return serac(22,'serac_a',4,27,6.5)
def serac_b(): return serac(27,'serac_b',5,15,6.0)
def keel():
    """the Keel: pressed up out of the glacier by its own weight, forty-six metres of clear ice standing on edge like the stern of a ship going down"""
    r=np.random.default_rng(33); S=lambda c,h,a,b,g,cut: (c,h,E3(a,b,g),cut)
    L=[S((-2.5,0,17),(9.8,3.4,34),0,.40,.05,[((1,0,.62),24.8),((-.9,.1,1),24.),((0,1,.10),3.6),((.3,-1,.06),4.0)]),S((-10.5,3.8,8.5),(8.,2.6,20),.16,.62,-.10,[((1,0,1.1),15.2),((-.5,0,1),15.5)]),S((8.5,-3.6,5.5),(6.6,2.4,15),-.22,.14,.16,[((1,.2,1),11.6),((-1,0,.8),11.5)]),S((14.,3.0,2.5),(5.6,1.9,8.5),.35,-.45,-.1,[((1,0,1),8.4)]),S((-19.,-2.6,2.2),(6.2,1.5,7.5),-.2,1.0,.12,[((.4,.3,1),6.4)])]
    for i in range(20): a=r.uniform(0,6.28); R=r.uniform(7,21); L.append(((R*math.cos(a)*1.15,R*math.sin(a)*.62,r.uniform(-.7,1.2)),(r.uniform(.8,3.2),r.uniform(.6,2.2),r.uniform(.3,1.2)),E3(r.uniform(0,6),r.normal()*.55,r.normal()*.5),[((r.normal(),r.normal(),.4*r.normal()),r.uniform(.7,2.0))]))
    return Ice('keel',NIL(r),(-32,-17,-3),(30,17,50),33,.3,((6.0,.26,1.8),(2.2,.09,1.8),(.8,.025,1.6)),(6.8,.30,2.4),(1.6,.055,(.42,.05)),extra=boxes(L,.22),dim=((2.6,.15,1.3),(1.0,.05,1.2)))
def block(seed,name,L_,R):
    r=np.random.default_rng(seed); L=[]
    for i in range(L_): a=r.uniform(0,6.28); q=R*.62*(i>0)*r.uniform(.6,1.2); L.append(((q*math.cos(a),q*math.sin(a),R*r.uniform(.0,.30)*(1 if i else 1.4)),(R*r.uniform(.45,.80),R*r.uniform(.35,.6),R*r.uniform(.12,.30)),E3(r.uniform(0,6),r.uniform(.15,.9)*(1 if i%2 else -1),r.normal()*.25),[((r.normal(),r.normal(),.3*r.normal()),R*r.uniform(.3,.55)),((r.normal(),r.normal(),.3*r.normal()),R*r.uniform(.35,.6))]))
    return Ice(name,NIL(r),(-R*1.7,-R*1.7,-R*.5),(R*1.7,R*1.7,R*1.25),seed,.3,((R*.7,R*.030,1.),(R*.25,R*.012,1.)),(R*.9,R*.05,1.4),(R*.22,R*.010,(.3,.2)),extra=boxes(L,.03*R),dim=((R*.30,R*.022,1.),))
def block_a(): return block(41,'block_a',4,2.6)
def block_b(): return block(46,'block_b',3,1.6)
# ---- the ridges of glass
def fin(seed,name,Ln,H,win=()):
    r=np.random.default_rng(seed); ph=r.uniform(0,6.28,8)
    def top(x):
        u=x/(Ln*.5); env=np.clip(1-np.abs(u)**3.2,0,1)**.6; t1=x/6.6+.5*np.sin(x*.13+ph[0]); t1=t1-np.floor(t1); t2=x/2.15+.4*np.sin(x*.5+ph[1]); t2=t2-np.floor(t2); return H*env*(.70+.20*np.sin(x*.105+ph[2])+.08*np.sin(x*.27+ph[3]))+env*((1-t1)**1.6*5.4+(1-t2)**1.8*1.5)-2.5*(1-env)
    def body(d,x,y,z):
        T=top(x); q=np.clip(z/np.maximum(T,1),0,1.05); y0=2.6*np.sin(x*.085+ph[4])+1.1*np.sin(x*.21+ph[5])+.0036*z*z*(.6+.5*np.sin(x*.12+ph[6]))+.7*np.sin(z*.22+x*.1); w=.14+(4.3*np.maximum(1-q,0)**1.35+.55*np.maximum(1-q,0))*(1+.26*np.sin(x*.95+ph[7]+.05*z)+.13*np.sin(x*2.3+ph[0]-.07*z)); e=np.maximum((np.abs(y-y0)-w)*.86,(z-T)*.62)
        for cx,cz,a,b in win: e=smx(e,-(np.sqrt(((x-cx)/a)**2+((z-cz)/b)**2)-1)*min(a,b)*.8,.5)
        return e
    return Ice(name,NIL(r),(-Ln*.5-1,-9,-3),(Ln*.5+1,17,H*1.04+7),seed,.3,((5.,.20,2.),(1.8,.06,1.8)),(8.,.16,3.4),(1.45,.035,(.12,.1)),extra=body,dim=((2.1,.28,1.35),(.85,.10,1.2)),wind=lambda x,y,z:np.clip(.45+z/18,0,1.1))
def fin_a(): return fin(51,'fin_a',46,29,((-6,14.5,3.4,5.2),(9.5,9.2,2.0,3.0)))
def fin_b(): return fin(57,'fin_b',40,20,((4,9.0,2.6,3.2),))
def fin_c(): return fin(63,'fin_c',22,11)
def pin(seed,name,H,R,neck):
    """carved by sand of glass: a keel into the wind, a waist where the grains fly thickest, a cap that leans"""
    r=np.random.default_rng(seed); ph=r.uniform(0,6.28,6)
    def body(d,x,y,z):
        t=z/H; ax=.13*z+.035*H*np.sin(t*5+ph[0]); ay=.03*H*np.sin(t*4+ph[1]); u,v=x-ax,y-ay; pr=.60+.26*np.exp(-((t+.05)/.13)**2)-neck*np.exp(-((t-.24)/.13)**2)+.34*np.exp(-((t-.60)/.20)**2)-.14*np.exp(-((t-.42)/.05)**2)-.10*np.exp(-((t-.76)/.04)**2); pr=pr*np.clip((1.0-t)/.30,0,1)**.55; a=np.where(u<0,1.75,1.05); e=np.sqrt((u/a)**2+(v*1.18)**2+1e-6)-R*np.maximum(pr,.0); return np.maximum(e*.72,z-H)
    return Ice(name,NIL(r),(-R*2.6,-R*1.7,-1.4),(R*2.6+.13*H,R*1.7,H*1.02),seed,.3,((R*1.1,R*.09,1.6),(R*.45,R*.03,1.4)),None,(H*.062,R*.055,(.10,.05)),extra=body,dim=((R*.62,R*.13,1.1),(R*.26,R*.045,1.)))
def pin_a(): return pin(71,'pin_a',14.5,3.0,.30)
def pin_b(): return pin(77,'pin_b',8.4,2.0,.34)
def pen_a():
    """penitents: old snow that the sun has cut into rows of blades, all leaning towards noon"""
    r=np.random.default_rng(83)
    def body(d,x,y,z):
        X=x+.30*noise(x,y,z*0,.55,3); Y=y+.16*np.sin(x*1.7)+.22*noise(x,y,z*0,.8,5)+.24*z; q=Y/.60; f=q-np.floor(q); i=np.floor(q); s=np.sin(X*3.3+i*2.4+.8*np.sin(X*1.3+i))*.5+.5; R2=x*x+y*y; h=(.40+1.75*s**.8*(.72+.34*np.sin(i*1.9+X*.6)))*np.clip(1.25-R2/7.6,0,1)**.8; p=np.clip(1-np.abs(f-.5)*2,0,1); return (z-h*p**1.05+.55*ss(3.2,7.6,R2)-.03)*.30
    return Ice('pen_a',NIL(r),(-3.1,-3.1,-.35),(3.1,3.1,2.3),83,.3,((.9,.02,1.4),),None,(.24,.012,(.05,.05)),extra=body,dim=((.34,.030,1.3),))
# ---- black glass
def scarp_a():
    """a colonnade: splinters of black glass as thick as a man is tall is wide, side by side, broken off at all heights"""
    r=np.random.default_rng(91); S=[]
    for i in range(30): x=-22+i*1.52+r.normal()*.5; y=r.uniform(-4.2,3.); h=(34-3.1*max(0,-y-.5)+4*math.sin(i*.42))*r.uniform(.62,1.04); S.append(Shard(r,(x,y),h*3.2,r.uniform(1.7,2.9),int(r.integers(4,7)),(r.normal()*.03,.045+r.normal()*.03),.0,0,.55,as_=.75,round_=.02,top=(h,r.uniform(-.9,.9),r.uniform(-1.1,.1))))
    for i in range(9): x=-20+i*5+r.normal()*1.2; h=r.uniform(3,10); S.append(Shard(r,(x,-6.2+r.normal()*.8),h*2.4,r.uniform(1.3,2.4),5,(r.normal()*.08,.13),0,0,.7,as_=.7,round_=.02,top=(h,r.uniform(-.8,.8),r.uniform(-1.2,-.2))))
    return Ice('scarp_a',S,(-26,-10.5,-3),(26,8,41),91,.10,((4.,.30,2.6),(1.3,.07,2.)),(3.,.18,4.),None,ring=((3.2,.34,1.1,.030),(1.1,.09,3.,.008)))
def scarp_b():
    r=np.random.default_rng(97); S=[]
    for i in range(11): a=r.uniform(0,6.28); R=7.*math.sqrt(i/11); h=54*(1-.62*(i/11)**.7)*r.uniform(.85,1.05); S.append(Shard(r,(R*math.cos(a),R*math.sin(a)*.6),h*1.12,r.uniform(3.4,5.2)*(1-.25*i/11),4+i%2,(-.05*math.cos(a)+r.normal()*.03,.06-.05*math.sin(a)),.04*r.normal(),a,1.0,as_=.55,round_=.015,ro=r.uniform(-.5,.5)))
    return Ice('scarp_b',S,(-15,-12,-3),(15,12,58),97,.12,((5.,.34,2.6),(1.6,.09,2.)),(3.6,.22,4.),None,ring=((3.8,.42,.9,.035),(1.3,.10,2.6,.009)))
def obs(seed,name,R,sq=.8):
    r=np.random.default_rng(seed); A=unit(r.normal(size=(12,3))*[1,1,.9]); Q=r.uniform(.66,1.,12)
    def body(d,x,y,z):
        o=None
        for a,q in zip(A,Q): e=x*a[0]+y*a[1]+(z-R*.40*sq)*a[2]/sq-R*q; o=e if o is None else np.maximum(o,e)
        return o
    return Ice(name,NIL(r),(-R*1.2,-R*1.2,-R*.5),(R*1.2,R*1.2,R*1.4),seed,.2,((R*.9,R*.03,1.),),None,None,extra=body,ring=((R*.80,R*.17,3.4/R,R*.010),(R*.30,R*.04,8./R,R*.003)))
def obs_a(): return obs(101,'obs_a',1.8)
def obs_b(): return obs(107,'obs_b',.9,.7)
def obs_c():
    """fangs: splinters of black glass driven up through the floor"""
    r=np.random.default_rng(113); S=[Shard(r,(r.normal()*.8*(i>0),r.normal()*.7*(i>0)),h,h*.17,4+i%2,(r.normal()*.16,r.normal()*.14),.10*r.normal(),r.uniform(0,6),.95,as_=.45,round_=.01) for i,h in enumerate((3.6,2.6,2.2,1.7,1.4,1.1,.9))]
    return Ice('obs_c',S,(-2.4,-2.2,-.6),(2.4,2.2,3.7),113,.02,((.9,.03,2.4),),None,None,ring=((.75,.09,6.,.006),))
# ---- round the vents
def sint_a():
    """chimneys of opal, grown lip over lip by hot water that froze as it ran"""
    r=np.random.default_rng(121); L=[(0,0,2.7,.95),(1.35,.55,1.7,.70),(-1.05,.95,1.15,.62),(.35,-1.3,.75,.60),(-1.4,-.7,.45,.5)]; ph=r.uniform(0,6.28,9)
    def body(d,x,y,z):
        o=None
        for k,(cx,cy,h,R0) in enumerate(L):
            u,v=x-cx-.10*z*math.sin(k*2+1),y-cy-.09*z*math.cos(k*3); a=np.arctan2(v,u); q=np.sqrt(u*u+v*v+1e-9); t=np.clip(z/h,-.3,1.1); n=6 if h>1.2 else 3; s=t*n+.18*np.sin(a*3+ph[k]); f=s-np.floor(s); rr=R0*(.34+.78*np.abs(1-np.minimum(t,1))**1.5)*(1+.16*(1-f)**3*np.where(t<1,1,0))*(1+.05*np.sin(a*7+ph[k+1]+z*3)+.035*np.sin(a*15-z*7)); e=np.maximum((q-rr)*.7,(z-h-.05*np.sin(a*4+ph[k]))*.9); e=smx(e,-(q-R0*(.17+.09*t))*.8,.06) ; o=e if o is None else smn(o,e,.22)
        return o
    return Ice('sint_a',NIL(r),(-2.9,-2.7,-.4),(3.1,2.8,2.95),121,.2,((.6,.02,1.2),(.25,.008,1.)),None,(.085,.012,(.03,.02)),extra=body)
POOL=[(0,0,1.45,1.05)]+[(2.0*math.cos(a)*q,2.0*math.sin(a)*q,h,R) for a,q,h,R in((.3,1.,.98,.62),(1.15,1.05,.82,.50),(2.2,1.0,.90,.66),(3.2,1.1,.70,.55),(4.0,1.0,.86,.5),(5.0,1.06,.74,.64),(.75,1.62,.46,.6),(1.75,1.6,.38,.66),(2.75,1.62,.42,.55),(3.65,1.68,.30,.62),(4.5,1.6,.36,.6),(5.55,1.66,.34,.66))]
def pools(n):
    """the water in the basins: a disc in each, bent like its rim. Shade tells how far it is from the rim"""
    V,T,A=[],[],[]
    for k,(cx,cy,ht,R) in enumerate(POOL):
        b=len(V); V.append((cx,cy,ht-.05)); A.append(1.)
        for rg,q in((1,.5),(2,1.)):
            for i in range(n): a=i/n*2*math.pi; rr=q*R*.915/(1+.10*math.sin(a*3+k)+.05*math.sin(a*7+k*2)); V.append((cx+math.cos(a)*rr,cy+math.sin(a)*rr,ht-.05)); A.append(1-q)
        for i in range(n): j=(i+1)%n; p,q_=b+1+i,b+1+j; T+=[(b,p,q_),(p,p+n,q_+n),(p,q_+n,q_)]
    return np.array(V,F),np.array(T),np.array(A,F)
def sint_b():
    """a cone with a pool in it, and smaller pools down its side, each held by a rim as thin as a cup's"""
    r=np.random.default_rng(127); P=POOL
    def body(d,x,y,z):
        rr=np.sqrt(x*x+y*y); h=1.30*np.exp(-(rr/2.3)**2)-.03*rr-.55*ss(2.5,3.7,rr)-2.6*ss(3.2,4.7,rr); o=(z-h)*.72
        for k,(cx,cy,ht,R) in enumerate(P):
            u,v=x-cx,y-cy; a=np.arctan2(v,u+1e-9); q=np.sqrt(u*u+v*v)*(1+.10*np.sin(a*3+k)+.05*np.sin(a*7+k*2)); b=np.maximum(q-R-.10*np.clip(ht-z-.3,0,2),np.abs(z-ht+1.4)-1.4)*.8; o=smn(o,b,.16); o=smx(o,-np.maximum(q-R*.90,ht-.16-z)*.9,.03)
        return o
    return Ice('sint_b',NIL(r),(-4.8,-4.8,-2.2),(4.8,4.8,1.7),127,.2,((.5,.012,1.),),None,(.06,.008,(.0,.0)),extra=body,dim=((.16,.010,1.),))
def stone(seed,name,R,sq): return C0.boul(seed,R,name,sq)
def stone_a(): return stone(131,'stone_a',1.5,.72)
def stone_b(): return stone(137,'stone_b',.8,.6)
# name: (maker, mesh of the grid, triangles near/middle/far/solid, picture size, stuff)
K={'face_a':(face_a,.30,(26000,5200,760,260),1024,'ICE'),'face_b':(face_b,.30,(26000,5200,760,260),1024,'ICE'),'keel':(keel,.17,(20000,4200,700,300),1024,'ICE'),'serac_a':(serac_a,.12,(10000,2400,380,150),512,'ICE'),'serac_b':(serac_b,.10,(9000,2200,360,150),512,'ICE'),'block_a':(block_a,.045,(3600,900,150,70),512,'ICE'),'block_b':(block_b,.028,(2600,640,110,50),512,'ICE'),'pen_a':(pen_a,.030,(7000,1700,300,60),512,'FRN'),
 'fin_a':(fin_a,.13,(22000,5200,800,340),1024,'GLA'),'fin_b':(fin_b,.11,(17000,4200,640,280),1024,'GLA'),'fin_c':(fin_c,.075,(9000,2200,360,150),512,'GLA'),'pin_a':(pin_a,.055,(7000,1700,260,110),512,'GLA'),'pin_b':(pin_b,.036,(5200,1300,220,90),512,'GLA'),
 'scarp_a':(scarp_a,.105,(22000,5200,780,300),1024,'OBS'),'scarp_b':(scarp_b,.115,(15000,3600,560,220),1024,'OBS'),'obs_a':(obs_a,.036,(2600,640,120,60),512,'OBS'),'obs_b':(obs_b,.018,(1800,440,90,50),512,'OBS'),'obs_c':(obs_c,.022,(3000,760,140,60),512,'OBS'),
 'sint_a':(sint_a,.024,(8000,2000,300,110),512,'SIN'),'sint_b':(sint_b,.032,(12000,2800,400,150),512,'SIN'),'stone_a':(stone_a,.036,(2400,600,110,60),512,'STO'),'stone_b':(stone_b,.020,(1700,420,90,50),512,'STO')}
def thin(rk,p,n,s0):
    """how much light gets through where one looks at it: 1 a rim as thin as a pane, 0 metres of stuff"""
    o=np.zeros(len(p)); hit=np.zeros(len(p),bool)
    for s in(.08,.16,.3,.5,.8,1.2,1.8,2.7,4.,6.): q=p-n*s*s0; out=(rk.base(q[:,0],q[:,1],q[:,2])>.0)&~hit; o[out]=np.exp(-s/1.5); hit|=out
    return o
def make(n):
    t0=time.time(); fn,h,(a,b,c,e),N,mt=K[n]; rk=fn(); kit.reset(); v,t=rk.grid(h); v=relax(v,t,1); print(n,len(t),'faces',round(time.time()-t0,1),'s',flush=True); hi=mesh('hi',v,t); o0=less(hi,n+'_0',a); unwrap(o0,.005); sm=mesh('sm',relax(v,t,5),t); o1=less(sm,n+'_1',b); o2=less(o1,n+'_2',c); o3=less(o1,n+'_c',e); nn={}; s0=max(.25,min(2.2,(rk.hi-rk.lo).max()/24))
    for o,lv in((o0,9),(o1,1),(o2,1)): nn[o.name]=finish(o,rk,lv,'X'); 
    I=bake(o0,rk,nn[n+'_0'][0],N); print(n,'baked',round(time.time()-t0,1),'s',flush=True); d={'I':(I*255+.5).astype(np.uint8)}
    for o in(o0,o1,o2,o3):
        k=o.name[len(n):]; me=o.data; d['v'+k]=co(me).astype(F); d['t'+k]=fa(me)
        if k!='_c': d['n'+k]=nn[o.name][2].astype(F); d['a'+k]=nn[o.name][1].astype(F); d['b'+k]=thin(rk,co(me),nn[o.name][0],s0).astype(F)
    uv=np.empty(len(o0.data.loops)*2,F); o0.data.uv_layers[0].data.foreach_get('uv',uv); d['uv']=uv.reshape(-1,2); np.savez_compressed(f'{OUT}/{n}.npz',**d); print(n,'done',round(time.time()-t0,1),'s',[len(d['t_'+q]) for q in '012c'],flush=True)
BIG=[n for n in K if K[n][3]==1024]; SMA=[n for n in K if K[n][3]==512]
ATL={**{n:(i%4,i//4,1) for i,n in enumerate(BIG)},**{n:(((i+len(BIG)*4)%16%8 if 0 else i%8)*.5,(2+(i//8)*.5),.5) for i,n in enumerate(SMA)}}
def join():
    from PIL import Image
    kit.reset(); W,H=4096,3072+(512 if len(SMA)>16 else 0); img=np.full((H,W,3),(128,128,140),np.uint8); tris=0
    for n,(cx,cy,sz) in ATL.items():
        f=f'{OUT}/{n}.npz'
        if not os.path.exists(f): print('missing',n); continue
        d=dict(np.load(f));
        if n.startswith('face'): # the wall leans back a little, as such walls do
            for k in('_0','_1','_2','_c'): d['v'+k]=d['v'+k]+np.array([0,.14,0],F)*d['v'+k][:,2:3]
            for k in('_0','_1','_2'): q=d['n'+k]-np.array([0,0,.14],F)*d['n'+k][:,1:2]; d['n'+k]=q/np.linalg.norm(q,axis=1,keepdims=True)
        if n=='sint_b':
            for k,m in(('_0',28),('_1',16),('_2',8)): wv,wt,wa=pools(m); b=len(d['v'+k]); d['v'+k]=np.vstack([d['v'+k],wv]); d['t'+k]=np.vstack([d['t'+k],wt+b]); d['n'+k]=np.vstack([d['n'+k],np.tile(np.array([0,0,1],F),(len(wt)*3,1))]); d['a'+k]=np.concatenate([d['a'+k],wa]); d['b'+k]=np.concatenate([d['b'+k],np.ones(len(wv),F)])
            d['uv']=np.vstack([d['uv'],np.full((len(d['t_0'])*3-len(d['uv']),2),.002,F)])
        I=d['I']; N=int(sz*1024); x0,y0=int(cx*1024),int(cy*1024); img[y0:y0+N,x0:x0+N]=I; mt=K[n][4]
        for k in('_0','_1','_2','_c'):
            o=mesh(n+k,d['v'+k],d['t'+k]); me=o.data; tris+=len(d['t'+k])
            if k=='_c': me.materials.append(bpy.data.materials.get('C') or bpy.data.materials.new('C')); continue
            me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.normals_split_custom_set(d['n'+k].tolist()); L=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); t=d['t'+k].ravel(); q=np.ones((len(t),4),F); q[:,0]=d['a'+k][t]; q[:,1]=ss(.35,.85,d['n'+k][:,2]); q[:,2]=d['b'+k][t]; L.data.foreach_set('color',q.ravel()); m='NI'+mt+('0' if k=='_0' else '1'); me.materials.append(bpy.data.materials.get(m) or bpy.data.materials.new(m))
            if k=='_0': uv=d['uv'].copy(); uv[:,0]=(x0+uv[:,0]*N)/W; uv[:,1]=1-(y0+(1-uv[:,1])*N)/H; me.uv_layers.new(name='UVMap').data.foreach_set('uv',uv.astype(F).ravel())
    Image.fromarray(img).save(os.path.join(ROOT,'public/tex/ni_bake_n.webp'),quality=86,method=6); Image.fromarray(img).resize((W//2,H//2),Image.LANCZOS).save(os.path.join(ROOT,'public/tex/lo/ni_bake_n.webp'),quality=90,method=6)
    bpy.ops.export_scene.gltf(filepath=os.path.join(ROOT,'raw/nirock.glb'),export_format='GLB',export_yup=True,export_apply=False,export_texcoords=True,export_normals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_materials='EXPORT',export_image_format='NONE'); print('kit',tris,'triangles',W,H,round(os.path.getsize(os.path.join(ROOT,'raw/nirock.glb'))/1e6,1),'MB',round(os.path.getsize(os.path.join(ROOT,'public/tex/ni_bake_n.webp'))/1e6,2))
if __name__=='__main__':
    A=sys.argv[1:]
    if 'join' in A: join(); sys.exit()
    for n in [a for a in A if a in K] or list(K): make(n)
