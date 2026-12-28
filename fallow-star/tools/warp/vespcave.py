"""The rooms under the Drum on Vespera, cut out of the rock as one hollow. vespcave.py cut | look [views] | bake | save
Lengths in metres and axes as in the game: x east, y up, z south. The plan is the one in src/warp/land/vespmap.ts (openings, eye, floors); raw/vesp_land.bin is the ground above, from tools/warp/vespland.mjs.
Every room is a function that says how far a place is from its wall, negative in the air. Where rooms meet they run into one another."""
import sys,time; from rocklib import *
OUT=os.path.join(ROOT,'raw','vesp'); os.makedirs(OUT,exist_ok=True)
X0,X1,Z0,Z1,Y0,Y1=-54,222,-494,-170,-37,31; EYE=(44,-386,5.2); H_=.46
DOOR=dict(stair=(40,-186,0,-1,-22,9,15),throat=(206,-408,-1,0,-14,15.5,27),mouth=(36,-478,0,1,-17,13,21))
_l=np.fromfile(os.path.join(ROOT,'raw','vesp_land.bin'),F); LX,LZ,LS,LW,LH=_l[:5]; LAND=_l[5:].reshape(int(LH),int(LW))
def land(x,z): from scipy.ndimage import map_coordinates as mc; return mc(LAND,[(np.asarray(z,float)-LZ)/LS,(np.asarray(x,float)-LX)/LS],order=1,mode='nearest').astype(F)
def curve(P,step=.4):
    """a smooth line through the rows of P (x, z, and whatever else changes along it); rows every step metres, with the way along in front"""
    P=np.array(P,float); n=len(P); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); R=[]
    for i in range(1,n):
        a,b,c,d=Q[i-1],Q[i],Q[i+1],Q[i+2]; m=max(2,int(np.linalg.norm(c[:2]-b[:2])/step)); t=np.linspace(0,1,m,endpoint=False)[:,None]; R.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    R=np.vstack(R+[P[-1:]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R[:,:2],axis=0),axis=1))]; return np.c_[s,R]
class Way:
    """a passage along a line: x, z, height of the floor, half its width, its height"""
    def __init__(s,P,seed=0,foot=.38): s.C=curve(P); s.K=cKDTree(s.C[:,1:3]); T=np.gradient(s.C[:,1:3],axis=0); s.T=unit(T); s.sd=seed; s.f=foot
    def at(s,x,z):
        q=np.stack([np.ravel(x),np.ravel(z)],1); d,i=s.K.query(q,workers=1); e=q-s.C[i,1:3]; T=s.T[i]; al=np.sum(e*T,1); la=e[:,0]*T[:,1]-e[:,1]*T[:,0]; end=((i==0)&(al<0))|((i==len(s.C)-1)&(al>0)); S=np.shape(x); return s.C[i,0].reshape(S)+np.where(end,al,0).reshape(S),la.reshape(S),np.where(end,np.abs(al),0).reshape(S),s.C[i,3].reshape(S),s.C[i,4].reshape(S),s.C[i,5].reshape(S)
    def sec(s,la,h,w,H,foot=None): y0=H*(foot or s.f); up=h>y0; k=np.sqrt((la/w)**2+((h-y0)/np.where(up,H-y0,y0*2.6))**2); return (k-1)*np.minimum(w,H-y0)*np.clip(.75+.25*k,.75,1.2)
def bank(x,z,la,w,sd=0,k=1.): """rubble and dust gather along the walls"""; e=np.abs(la)/w; return k*(1.5*ss(.62,1.05,e)*(.6+.5*noise(x,0*x,z,.21,sd+5))+.10*noise(x,0*x,z,.55,sd+6)+.05*noise(x,0*x,z,1.6,sd+7))
# ---- the lines of the rooms
NAVE=Way([(40,-180,-22,11.5,17),(40,-190,-22,11.8,19),(41.5,-215,-22.6,12.4,22),(46,-250,-24,12.6,23),(45,-285,-25,12.2,23),(42.5,-316,-25.6,11,20)],1); RIBS=[9.5+13.2*i for i in range(10)]
GATE=Way([(42.5,-312,-25.6,8.2,15),(42.6,-330,-26.2,5.4,10.5),(43.2,-344,-26.6,6.6,12),(43.6,-356,-27,8,13)],2)
CRAWL=Way([(8,-262,-24,4.4,6.4),(-6,-278,-24.4,3.6,5.6),(-15,-302,-25.4,4.6,7),(-17,-330,-26.4,3.4,5.4),(-12,-356,-26.8,4.4,6.4),(0,-374,-27,4.8,7.4),(12,-383,-27,6,9)],3)
LOFT=Way([(-17,-326,-26.2,3.0,4.6),(-9,-338,-23.0,2.7,4.4),(1,-346,-19.4,2.9,4.6),(10,-353,-16.4,3.2,5.0),(17,-359,-15,4.2,6.4),(22,-364,-15,5,7)],4)
CHAP=Way([(54,-262,-24,3.6,5.2),(68,-262,-24,2.5,4.0),(76,-262,-24,3.0,4.4),(84,-262,-24,7.6,7.2),(92,-262,-24,8.2,7.4)],5)
EAST=Way([(76,-388,-27,7,12),(92,-385,-26.4,5.2,9),(108,-381,-26,4.6,8.4),(122,-383,-26,6.5,12),(134,-384,-26,8,14),(148,-388,-25,6.4,12),(160,-392,-23,7,14)],6)
NORTH=Way([(44,-418,-27,8,13),(43,-432,-25.6,6.4,12),(40,-448,-22,8.6,15),(37,-464,-18.4,12.4,20),(36,-484,-17,13.4,22)],7)
THRO=curve([(156,-391,-22.6,7.4),(170,-396,-19.6,9.6),(184,-402,-16.4,12.4),(196,-406,-14.6,14.6),(214,-409,-14,16.6)],.4); TK=cKDTree(THRO[:,1:3]); TT=unit(np.gradient(THRO[:,1:3],axis=0))
JAWS=[(48.5,2.4,.4),(38.5,2.0,1.7),(27.5,1.7,3.1),(17.5,1.3,.9)] # rings of the Throat: way along, how far they stand in, turned by
def throat(x,z):
    q=np.stack([np.ravel(x),np.ravel(z)],1); _,i=TK.query(q); e=q-THRO[i,1:3]; la=e[:,0]*TT[i,1]-e[:,1]*TT[i,0]; al=np.sum(e*TT[i],1); S=np.shape(x); return (THRO[i,0]+al*((i==0)|(i==len(THRO)-1))).reshape(S),la.reshape(S),THRO[i,3].reshape(S),THRO[i,4].reshape(S),np.where(((i==0)&(al<0)),-al,0).reshape(S)
def tiers(x,z):
    """the floor of the Vault: a round place in the middle, three broad steps round it, ways down them on four sides"""
    dx,dz=x-44,z+386; r=np.hypot(dx,dz); a=np.arctan2(dx,-dz); r_=r+.35*noise(x,0*x,z,.30,71)+.12*noise(x,0*x,z,.9,72); f=-30+0*r
    for q,k in((18.6,1.05),(23.6,1.05),(28.8,1.0)): f=f+k*ss(q-.16,q+.16,r_)
    cut=0*r
    for a0,w in((pi,.20),(pi/2,.19),(-pi/2+.10,.17),(0,.19)): d=np.abs((a-a0+pi)%(2*pi)-pi)*np.maximum(r,1); cut=np.maximum(cut,ss(w*19+1.2,w*19-.4,d))
    ramp=-30+3.05*np.clip((r-17)/16,0,1); st=np.round((ramp+30)/.17)*.17-30; f=f+(np.where(r>17,ramp*.35+st*.65,f)-f)*cut; return f+.035*noise(x,0*x,z,1.1,73)+1.6*ss(33.2,36.5,r)*(1-cut)*(.7+.4*noise(x,0*x,z,.3,74))
PILL=[(127,-377,2.3),(141,-379,2.0),(138.5,-392,2.6),(126.5,-391.5,1.9),(134.5,-371.5,1.7)]
def air(x,y,z):
    """how far from the wall, negative in the air; broad shapes, before any chipping"""
    d=np.full(np.shape(x),60.,F); wob=.55*noise(x,y,z,.13,11)+.20*noise(x,y,z,.37,12)
    def add(e,k=1.6): nonlocal d; d=smn(d,e,k)
    def near(a,b,c,e,m=9): return (x.max()>a-m)&(x.min()<b+m)&(z.max()>c-m)&(z.min()<e+m)
    if near(26,62,-318,-180,12):
        s,la,en,fl,w,H=NAVE.at(x,z); h=y-fl; rb=0*s
        for i,q in enumerate(RIBS): u=np.abs(s-q+.25*np.sin(h*.5+i)); rb=np.maximum(rb,(2.1+.25*np.sin(i*2.3))*ss(2.05,1.15,u)+.55*ss(2.9,2.3,u)*ss(6,2,h))
        ba=((s-RIBS[0])/13.2)%1; bi=np.floor((s-RIBS[0])/13.2); side=np.where(la>0,1,-1); deep=ss(.16,.34,ba)*ss(.84,.66,ba)*np.clip(.55+.75*np.sin(bi*2.7+side*1.9),0,1.2)*ss(15.5,10,h)*(s>8)*(s<RIBS[-1]); e=NAVE.sec(la,h,w,H)-2.6*deep+rb
        # the crown is split: a crack that goes up out of sight
        ck=np.maximum(np.abs(la+.9*np.sin(s*.31)+.5*np.sin(s*.83))-(.35+.55*np.clip(np.sin(s*.12-.6),0,1)+.03*(H+7-h)),h-H-8); e=smn(e,np.maximum(ck,np.maximum(34-s,s-104)),.6); add(np.maximum(smx(e,-h+bank(x,z,la,w,1),.35),en-4),1.2)
    if near(-14,34,-268,-232):
        r=np.sqrt(((x-6)/17.5)**2+((z+250)/16.5)**2); h=y+24; k=np.sqrt(r*r+(np.maximum(h-2,0)/11.5)**2); e=(k-1)*11.5+1.1*np.abs(np.sin(np.arctan2(x-6,z+250)*5.5))**3*ss(9,2,h); fl=.42*noise(x,0*x,z,.16,31)+.10*noise(x,0*x,z,.5,32)+1.6*ss(.72,1.0,r); add(smx(e,-h+fl,.3)); u=np.maximum(np.maximum(np.abs(z+251)-5.4-.6*np.sin(x*.5),19-x),x-38); b=y+24; add(np.maximum(np.maximum(smx(u,b-7.2+((z+251)/5.4)**2*2.2,1.2),-b),19-x),1.4)
    for W,bb in((GATE,(30,56,-358,-310)),(CRAWL,(-24,18,-388,-258)),(LOFT,(-22,28,-368,-322)),(CHAP,(52,102,-272,-252)),(EAST,(74,168,-400,-372)),(NORTH,(20,60,-488,-416))):
        if not near(*bb): continue
        s,la,en,fl,w,H=W.at(x,z); h=y-fl; w=w*(1+.10*noise(x,y,z,.16,W.sd+40)); H=H*(1+.07*noise(x,0*x,z,.14,W.sd+50)); e=W.sec(la,h,w,H)
        if W is NORTH: e=e+1.0*ss(1.6,.7,np.abs((s-6)%11-5.5))*(s<46)*(s>10)
        if W is CRAWL: e=e+.5*np.sin(s*.55)*ss(.4,1.,np.abs(la)/w)
        fl_=bank(x,z,la,w,W.sd,.62 if W is not LOFT else .3); add(np.maximum(smx(e,-h+fl_,.30),en-1.5),1.5)
    if near(6,82,-424,-348):
        dx,dz=x-44,z+386; r=np.hypot(dx,dz); a=np.arctan2(dx,-dz); k=np.sqrt((r/36.6)**2+(np.maximum(y+24,0)/36.)**2); e=(k-1)*36; hh=np.clip((y+28)/38,0,1); org=np.abs(np.sin(a*21+.5*np.sin(y*.10)))**1.5*.85*ss(1.,.72,hh); rib=1.7*ss(.80,.97,np.abs(np.cos(a*6)))*ss(.98,.55,hh)*(1+.25*np.sin(y*.7)); e=e+org*.75+rib; add(np.maximum(e,0*e+tiers(x,z)-y),1.0); f=np.hypot(dx,dz)-EYE[2]-.3-.22*np.maximum(0,y-15)-.30*np.maximum(0,11-y)*(y<11)+.45*np.sin(a*5+y*.8)*.6; add(np.maximum(f,7-y),1.6)
        # the balcony of the Loft: a floor that sticks out of the wall
        q=np.maximum(np.hypot(x-22,z+364)-7.6,np.abs(y+15.7)-.75); q=smx(q,-(np.hypot(x-44,z+386)-27.2),.5); lip=np.maximum(np.maximum(np.hypot(x-22,z+364)-7.6,np.abs(np.hypot(x-44,z+386)-28.1)-.42),np.abs(y+14.7)-.62-.14*np.sin(a*40)); d=smx(d,-np.minimum(q,lip),.35)
    if near(116,152,-400,-366):
        dx,dz=x-134,z+383; r=np.hypot(dx,dz)*(1+.06*np.sin(np.arctan2(dx,dz)*3+1)); a=np.arctan2(dx,dz); k=np.sqrt((r/15.4)**2+(np.maximum(y+14,0)/22.)**2); e=(k-1)*15.4+.42*np.abs(np.sin(a*13))**1.4*ss(6,-6,y); fl=-26+.12*noise(x,0*x,z,.5,81)+1.5*ss(12.4,15.4,r)*(.6+.5*noise(x,0*x,z,.25,82)); e=np.maximum(e,fl-y)
        add(e,1.4)
    if near(154,214,-430,-386):
        s,la,fl,R,en=throat(x,z); h=y-fl; hc=R*.84; rr=np.hypot(la,(h-hc)*np.where(h>hc,.98,1.)); an=np.arctan2(la,h-hc); e=rr-R+.55*np.sin(an*5+s*.25)*.6
        for q,k,t in JAWS: w=np.abs(s-q+.5*np.sin(an*3+t)); e=e+k*ss(2.6,1.0,w)*(1+.18*np.sin(an*4+t))
        lane=np.abs(la)-3.6; fl2=np.where(lane<0,0.,.55*ss(0,1.2,lane)+1.4*ss(.45*R,.80*R,np.abs(la))*(.7+.5*noise(x,0*x,z,.35,91))); g=np.maximum(np.abs(la+6.4+.5*np.sin(s*.3))-1.05-.25*np.sin(s*.9),-(h+1.05)); e=np.maximum(e,fl2+.05*noise(x,0*x,z,1.2,92)-h); e=smn(e,np.maximum(np.maximum(g,h-.75),14-s),.25); add(np.maximum(e,en-2),1.3)
    if near(116,152,-400,-366): # the pillars of the shaft stand after everything else is cut, or the gallery that runs through it bites them in two
        for i,(px,pz,pr) in enumerate(PILL): yy=np.clip((y+26)/34,0,1); w=pr*(1+.75*(1-ss(0,.10,yy))+.9*ss(.72,1,yy)+.10*np.sin(y*.55+i)); u=np.hypot(x-px-.5*np.sin(y*.13+i),z-pz-.4*np.cos(y*.11+2*i))-w+.16*np.abs(np.sin(np.arctan2(x-px,z-pz)*4)); d=smx(d,-u,.8)
    return d+wob*ss(-3.,1.,d+1.5)*.8
def topf(n,v):
    """how high the carved wall before an opening stands"""; px,pz,ix,iz,fl,w,h=DOOR[n]; return land(px+ix*6+iz*v,pz+iz*6-ix*v)+1.3+1.1*noise(v,0*v,0*v,.35,len(n))
def faces(d,x,y,z):
    """out of doors, before each opening, a carved face stands against the cliff; beyond it is open air"""
    for n,(px,pz,ix,iz,fl,w,h) in DOOR.items():
        u=(x-px)*ix+(z-pz)*iz; v=(x-px)*iz-(z-pz)*ix
        if u.min()>9 or u.max()<-14 or np.abs(v).min()>w+16: continue
        top=topf(n,v); yy=y-fl; e=np.abs(v)/(w+6.5); th=2.6+1.5*ss(.55,1.,e)-1.3*ss(top-fl-7,top-fl,yy)+.8*noise(v,y,0*v,.17,len(n)+3)+(.9 if n=='throat' else .5)*np.abs(np.sin(v*1.45+.4*np.sin(y*.25)))**1.6*.7
        so=np.maximum(np.maximum(-u-th,np.abs(v)-w-6.5-.8*noise(y,0*y,0*y,.3,9)),y-top) # the stone
        # a lip round the opening
        out=np.maximum(np.maximum(np.minimum(u-1.2,np.maximum(u-7.,top-y)),-so),fl-.5-y); d=np.where(u<3,np.minimum(d,np.where(u<1.2,out,9.)),d) if False else np.minimum(d,out)
    return d
FA=Facets(171,7.2,(X0,Y0,Z0),(X1,Y1,Z1),1.); FB=Facets(172,2.5,(X0,Y0,Z0),(X1,Y1,Z1),1.); CR=Facets(173,5.6,(X0,Y0,Z0),(X1,Y1,Z1),1.)
def hard(x,y,z,d0):
    """how much a place is broken rock and not floor: 0 on floors, 1 on walls and roofs"""; e=.35; g=air(x,y+e,z)-air(x,y-e,z); return ss(-.55,.10,g/(2*e))
def cutout(a):
    """one block of the grid"""
    from skimage.measure import marching_cubes
    (x0,x1),(y0,y1),(z0,z1)=a; h=H_; ax=[np.arange(p-h,q+h*1.5,h,dtype=F) for p,q in((x0,x1),(y0,y1),(z0,z1))]; X,Y,Z=np.meshgrid(*ax,indexing='ij'); d=faces(air(X,Y,Z),X,Y,Z).astype(F); m=np.abs(d)<2.6
    if not m.any(): return None
    x,y,z=X[m],Y[m],Z[m]; q=d[m]; w=hard(x,y,z,q); L=np.sin((y+.10*x+.06*z)*2.1+1.3*noise(x,y,z,.09,5)); q=q+w*(.80*FA.slope(x,y,z)+.26*FB.slope(x,y,z)+.34*np.exp(-(CR.edge(x,y,z)/.055)**2)+.07*L)+.05*noise(x,y,z,.7,6)*w; d[m]=q
    if d.min()>0 or d.max()<0: return None
    v,t,_,_=marching_cubes(d,0.,spacing=(h,h,h)); t=t[:,::-1]; v=v+[ax[0][0],ax[1][0],ax[2][0]]; c=v[t].mean(1); k=(c[:,0]>=x0)&(c[:,0]<x1)&(c[:,1]>=y0)&(c[:,1]<y1)&(c[:,2]>=z0)&(c[:,2]<z1); t=t[k]
    u,i=np.unique(t,return_inverse=True); return v[u],i.reshape(-1,3)
def cut():
    from multiprocessing import get_context; B=[]; s=23
    for i in range(int(math.ceil((X1-X0)/s))):
        for j in range(3):
            for k in range(int(math.ceil((Z1-Z0)/s))): B.append(((X0+i*s,X0+(i+1)*s),(Y0+j*23,Y0+(j+1)*23),(Z0+k*s,Z0+(k+1)*s)))
    t0=time.time(); V=[];T=[];n=0
    with get_context('fork').Pool(4) as p:
        for q in p.imap(cutout,B,chunksize=2):
            if q: V.append(q[0]); T.append(q[1]+n); n+=len(q[0])
    v=np.vstack(V); t=np.vstack(T); from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc; q=cKDTree(v).query_pairs(2e-3,output_type='ndarray'); k,lb=cc(coo_matrix((np.ones(len(q)),(q[:,0],q[:,1])),(n,n)),False); _,i=np.unique(lb,return_index=True); v=v[i]; t=lb[t]; t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
    # what only closes the open air before a face does not belong to the rock
    c=v[t].mean(1); n_=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); n_=unit(n_); keep=np.ones(len(t),bool)
    for n,(px,pz,ix,iz,fl,w,h) in DOOR.items(): u=(c[:,0]-px)*ix+(c[:,2]-pz)*iz; a=np.abs((c[:,0]-px)*iz-(c[:,2]-pz)*ix); nr=(u<8)&(u>-30)&(a<w+30); keep&=~(nr&((c[:,1]<fl-.2)&(u<-1.)|(a>w+6.2)&(u>-.4)|(u<-9)|(u>.7)&(a>w+4)&(c[:,1]>fl+h+6)|(u>.6)&(np.abs(n_[:,0]*ix+n_[:,2]*iz)>.72)&(c[:,1]>topf(n,(c[:,0]-px)*iz-(c[:,2]-pz)*ix)-.5)|(c[:,1]>topf(n,(c[:,0]-px)*iz-(c[:,2]-pz)*ix)+1.7)))
    keep&=~((np.hypot(c[:,0]-EYE[0],c[:,2]-EYE[1])<16)&(c[:,1]>land(c[:,0],c[:,2])+.55)); keep&=(c[:,1]<Y1-1)&(c[:,1]>Y0+1); t=t[keep]; v,t=components(v,t,1); v=relax(v,t,2,.45); print('cut',len(v),len(t),'%.0f s'%(time.time()-t0)); np.savez_compressed(os.path.join(OUT,'cut.npz'),v=v.astype(F),t=t.astype(np.int32))
def bl(v): v=np.asarray(v); return np.stack([v[:,0],-v[:,2],v[:,1]],1)
def load(tris=None):
    q=np.load(os.path.join(OUT,'cut.npz')); o=mesh('cave',bl(q['v']),q['t']); return less(o,'near',tris) if tris else o
VIEWS=dict(stair=((40,-19.6,-160),(40,-13,-190),30),nave=((37,-20.6,-206),(46,-13,-260),20),nave2=((47,-22.5,-300),(44,-13,-230),20),bay=((20,-21.5,-250),(2,-21,-250),18),crawl=((-13,-23.5,-300),(-17,-24,-330),18),vault=((44,-25.6,-356),(44,-12,-392),17),loft=((19,-13,-360),(46,-22,-392),18),vault2=((70,-25,-372),(30,-14,-396),17),shaft=((124,-24,-383),(140,-12,-386),18),throat=((236,-11.8,-408),(200,-3,-408),24),throat2=((196,-12.6,-404),(168,-13,-396),18),mouth=((36,-13.5,-512),(36,-6,-476),24),north=((38,-15,-470),(42,-20,-440),18))
def scene(sun=True):
    import bpy; sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=24; sc.cycles.use_denoising=False; sc.view_settings.view_transform='AgX'
    for o in list(sc.objects):
        if o.type in('LIGHT','CAMERA'): bpy.data.objects.remove(o)
def look(names):
    o=load(); scene(); sc=bpy.context.scene; m=bpy.data.materials.new('r'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.20,.14,.12,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.6; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',np.zeros(len(o.data.polygons),bool)); w=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.24,.16,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.6; sc.world=w; sc.render.resolution_x,sc.render.resolution_y=720,450; sc.render.image_settings.file_format='JPEG'; cams=[]
    for n in names:
        a,b,f=VIEWS[n]; a,b=bl([a])[0],bl([b])[0]; cd=bpy.data.cameras.new(n); cd.lens=f; c=bpy.data.objects.new(n,cd); sc.collection.objects.link(c); c.location=a; import mathutils; c.rotation_euler=mathutils.Vector(b-a).to_track_quat('-Z','Y').to_euler(); L=bpy.data.lights.new(n,'POINT'); L.energy=5200; L.shadow_soft_size=.6; L.color=(1,.72,.5); l=bpy.data.objects.new(n,L); sc.collection.objects.link(l); l.location=a+unit((b-a)[None])[0]*3+np.array([1.6,1.0,2.4]); sc.camera=c; sc.render.filepath=os.environ['SCR']+f'/vc_{n}.jpg'; bpy.ops.render.render(write_still=True); l.hide_render=True; print('RENDER',n)
# ---- fire: standing hearths (x, height of the ground there, z, strength), rivers of melt, and light that comes out of the rock itself
def _hearths():
    L=[]
    for b in(1,3,5,7):
        q=RIBS[b]+6.6; r=NAVE.C[np.searchsorted(NAVE.C[:,0],q)]; k=np.searchsorted(NAVE.C[:,0],q); T=NAVE.T[k]
        for m in(1,-1): la=m*(r[4]-3.0); L.append((r[1]+T[1]*la,r[3],r[2]-T[0]*la,1.))
    for a in(.78,2.36,3.93,5.50): L.append((44+math.sin(a)*26.2,-27.9,-386-math.cos(a)*26.2,1.25))
    for x,z in((128.5,-384.5),(141,-387)): L.append((x,-26,z,.8))
    for q,m in((18,1),(44,-1)): k=np.searchsorted(NORTH.C[:,0],q); r=NORTH.C[k]; T=NORTH.T[k]; la=m*(r[4]-2.6); L.append((r[1]+T[1]*la,r[3],r[2]-T[0]*la,.9))
    for q,la in((24,7.4),): k=np.searchsorted(THRO[:,0],q); r=THRO[k]; T=TT[k]; L.append((r[1]+T[1]*la,r[3]+.5,r[2]-T[0]*la,1.))
    L.append((12,-23.7,-262.5,.7)); return L
def melt():
    """the river in the Throat: middle line, half width"""
    P=[]
    for r,T in zip(THRO[::3],TT[::3]):
        if r[0]<14.4 or r[0]>52: continue
        la=-6.4-.5*math.sin(r[0]*.3); P.append((r[1]+T[1]*la,r[3]-.62,r[2]-T[0]*la,1.35+.25*math.sin(r[0]*.9)))
    return np.array(P)
def strip(P,name,n=9):
    """a flat band along P, for melt"""
    T=unit(np.gradient(P[:,[0,2]],axis=0)); V=[];f=[]
    for i,(x,y,z,w) in enumerate(P):
        for j in range(n): u=(j/(n-1)-.5)*2*w; V.append((x+T[i,1]*u,y,z-T[i,0]*u))
    for i in range(len(P)-1):
        for j in range(n-1): a=i*n+j; f+=[(a,a+1,a+n),(a+1,a+n+1,a+n)]
    return mesh(name,bl(np.array(V)),np.array(f))
def crackline():
    """where the crown of the Nave is split and light comes out of it"""
    P=[]
    for r,T in zip(NAVE.C[::3],NAVE.T[::3]):
        s=r[0]
        if s<37 or s>102: continue
        la=-(.9*math.sin(s*.31)+.5*math.sin(s*.83)); P.append((r[1]+T[1]*la,r[3]+r[5]+5.6,r[2]-T[0]*la,.35+.55*max(0,math.sin(s*.12-.6))))
    return np.array(P)
SPOTS=[(52.5,-21,-228,2.6),(33.5,-15,-243,2.2),(57.5,-14,-268,2.4),(33,-22,-291,2.8),(54.5,-20,-300,2.4),(-9,-19,-244,2.4),(8,-15,-262,2.0),(-19,-23,-312,1.8),(-9,-24,-352,1.6),(76,-10,-405,3.),(14,-22,-402,2.6),(60,-18,-352,2.4),(121,-18,-375,2.6),(146,-8,-392,2.8),(170,-8,-405,2.4),(178,-15,-394,2.2),(190,-4,-414,3.),(200,3,-396,2.8),(33,-12,-452,2.6),(50,-14,-470,2.6),(26,-9,-474,2.4)] # rock that is hot behind its skin
def heat(v):
    m=melt(); d,_=cKDTree(m[:,:3]).query(v); h=1.1*np.exp(-(np.maximum(d-1.2,0)/1.5)**2)
    for x,y,z,r in SPOTS: h=np.maximum(h,np.exp(-(np.linalg.norm(v-np.array([x,y,z]),axis=1)/r)**2)*.95)
    s,la,en,fl,w,H=NAVE.at(v[:,0],v[:,2]); lc=-(.9*np.sin(s*.31)+.5*np.sin(s*.83)); k=ss(-1.,3.5,v[:,1]-fl-H)*(en<1)*ss(33.,39.,s)*ss(106.,100.,s)*ss(3.7,1.0,np.abs(la-lc)); return np.clip(np.maximum(h,k),0,1)
def bakeall(tris=400000):
    import bpy; t0=time.time(); o=load(tris); me=o.data; scene(); sc=bpy.context.scene; sc.cycles.use_adaptive_sampling=False
    m=bpy.data.materials.new('VECAVE'); m.use_nodes=True; pb=m.node_tree.nodes['Principled BSDF']; pb.inputs['Base Color'].default_value=(.20,.15,.13,1); pb.inputs['Roughness'].default_value=1.; me.materials.append(m); n=len(me.vertices); v=co(me); g=np.stack([v[:,0],v[:,2],-v[:,1]],1); t=fa(me); print('less',n,len(t),'%.0f s'%(time.time()-t0))
    me.polygons.foreach_set('use_smooth',np.ones(len(t),bool)); w=bpy.data.worlds.new('w'); w.use_nodes=True; bg=w.node_tree.nodes['Background']; sc.world=w; B={}
    from scipy.sparse import coo_matrix
    e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]); A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)).tocsr(); A=((A+A.T)>0).astype(F); dg=1/np.maximum(np.asarray(A.sum(1)).ravel(),1)
    def go(name,typ,smp,**k):
        at=me.color_attributes.new(name,'FLOAT_COLOR','POINT'); me.color_attributes.active_color=at; pick(o); sc.cycles.samples=smp; sc.render.bake.target='VERTEX_COLORS'; t1=time.time(); bpy.ops.object.bake(type=typ,target='VERTEX_COLORS',**k); a=np.empty(n*4,F); at.data.foreach_get('color',a); a=a.reshape(-1,4)[:,:3].mean(1); a=np.nan_to_num(a)
        for _ in range(2): a=a*.5+.5*(A@a)*dg
        B[name]=a; print(name,'%.0f s'%(time.time()-t1),np.percentile(a,[1,10,50,90,99]).round(4))
    # what stands in the way of the sky: the ground above
    zs=np.arange(-520,-139,4.); xs=np.arange(-80,261,4.); XX,ZZ=np.meshgrid(xs,zs); Yl=land(XX,ZZ); GV=np.stack([XX,Yl,ZZ],-1).reshape(-1,3); nx,nz=len(xs),len(zs); ff=[]
    for j in range(nz-1):
        for i in range(nx-1):
            cx,cz=xs[i]+2,zs[j]+2
            if math.hypot(cx-EYE[0],cz-EYE[1])<EYE[2]+3.2: continue
            if any(abs((cx-p[0])*p[2]+(cz-p[1])*p[3])<5 and abs((cx-p[0])*p[3]-(cz-p[1])*p[2])<p[5]+4 for p in DOOR.values()): continue
            a=j*nx+i; ff+=[(a,a+nx,a+1),(a+1,a+nx,a+nx+1)]
    gr=mesh('ground',bl(GV),np.array(ff)); gr.data.materials.append(m)
    bg.inputs[1].default_value=0
    w.light_settings.distance=3.6; go('ao','AO',48); bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=1.; go('sky','DIFFUSE',160,pass_filter={'DIRECT','INDIRECT'}); bg.inputs[1].default_value=0
    for x,y,z,k in _hearths():
        L=bpy.data.lights.new('h','POINT'); L.energy=2600*k; L.shadow_soft_size=.45; l=bpy.data.objects.new('h',L); sc.collection.objects.link(l); l.location=bl([(x,y+2.5,z)])[0]
    for P,nm,st in((melt(),'melt',9.),(crackline(),'crack',11.)):
        q=strip(P,nm); em=bpy.data.materials.new(nm); em.use_nodes=True; em.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,1,1,1); em.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=st; q.data.materials.append(em)
    for x,y,z,r in SPOTS: L=bpy.data.lights.new('s','POINT'); L.energy=55*r*r; L.shadow_soft_size=.3; l=bpy.data.objects.new('s',L); sc.collection.objects.link(l); i=np.argmin(np.linalg.norm(g-np.array([x,y,z]),axis=1)); vn=np.array(me.vertices[int(i)].normal); l.location=v[i]+vn*1.3
    go('fire','DIFFUSE',160,pass_filter={'DIRECT','INDIRECT'}); np.savez_compressed(os.path.join(OUT,'bake.npz'),v=g.astype(F),t=t.astype(np.int32),**{k:q.astype(F) for k,q in B.items()}); print('all','%.0f s'%(time.time()-t0))
# ---- what stands and hangs in the rooms
def floorfn(g,t):
    from mathutils.bvhtree import BVHTree; from mathutils import Vector
    T=BVHTree.FromPolygons([Vector(p) for p in g.tolist()],t.tolist()); 
    def cast(p,d,far=60.): h=T.ray_cast(Vector(p),Vector(d),far); return (np.array(h[0]),np.array(h[1])) if h[0] is not None else (None,None)
    return T,cast
def turn(up,yaw=0.):
    """the turn that stands a thing's y axis along `up`: x y z w"""
    u=unit(np.asarray(up,float)); a=np.array([1.,0,0]) if abs(u[0])<.9 else np.array([0,0,1.]); x=unit(np.cross(u,np.cross(a,u))); z=np.cross(x,u); c,s=math.cos(yaw),math.sin(yaw); X=x*c+z*s; Z=np.cross(X,u); m=np.stack([X,u,Z],1); import mathutils; q=mathutils.Matrix(m.tolist()).to_quaternion(); return [q.x,q.y,q.z,q.w]
def props(g,t):
    r=np.random.default_rng(77); _,cast=floorfn(g,t); O=[]
    def put(k,p,up=(0,1,0),yaw=0.,sc=1.): O.append([k,*[round(float(v),3) for v in p],*[round(float(v),4) for v in turn(up,yaw)],round(float(sc),3)])
    def ground(x,z,y0,k=6): p,n=cast((x,y0+3.,z),(0,-1,0),k+3); return (p,n) if p is not None else (None,None)
    H=[]
    for x,y,z,k in _hearths():
        p,n=ground(x,z,y); p=p if p is not None else np.array([x,y,z]); put('hearth',p-np.array([0,.06,0]),(0,1,0),r.uniform(0,6),1.); H.append([round(float(q),2) for q in(p[0],p[1]+2.35,p[2],k)])
    # the teeth of the Throat: a crown of spikes on every ring, each ring with gaps of its own; none stands in the way
    for j,(q,kk,tt) in enumerate(JAWS):
        i=np.argmin(np.abs(THRO[:,0]-q)); c=THRO[i]; T=TT[i]; side=np.array([T[1],0,-T[0]]); ax=np.array([T[0],0,T[1]]); R=c[4]; hc=c[3]+R*.84; n=(23,19,16,13)[j]
        for m in range(n):
            a=-2.32+4.64*m/(n-1)+r.normal()*.05+.06*j
            if (m*7+j*3)%13==4: continue
            d=side*math.sin(a)+np.array([0,1.,0])*math.cos(a); o=np.array([c[1],hc,c[2]]); p,nn=cast(o+ax*r.normal()*.5,d,R+6)
            if p is None: continue
            low=abs(a)>1.9; L=R*.094*((.80+.42*r.uniform()) if m%2 else (.46+.26*r.uniform()))*(1.1 if abs(a)<1.2 else .82); put('fang_a',p+d*.75*L,-d*1.+ax*(.34+.16*r.normal())+np.array([0,.45 if low else 0,0]),r.uniform(0,6),L)
            for q in range(3): # each sits in a collar of rolled stones the rock has closed over
                b=r.uniform(0,2*pi); s1=unit(np.cross(d,ax)); w_=s1*math.cos(b)+ax*math.sin(b); pp,_n=cast(o+w_*1.45*L+ax*r.normal()*.2,d,R+6); sc=L*r.uniform(.42,.72); pp is not None and put('round_a' if q%2 else 'round_b',pp+d*.32*sc,(r.normal(),r.normal(),r.normal()),r.uniform(0,6),sc)
        for m in range(9 if j<2 else 6): # stumps along the foot of the ring
            la=(1 if m%2 else -1)*r.uniform(.46,.80)*R
            if -8.6<la<-4.2 or abs(la)<4.4: continue
            p,nn=ground(*(np.array([c[1],c[2]])+np.array([T[1],-T[0]])*la+T*r.normal()*1.6),c[3]+1.5)
            if p is not None: put('fang_b',p-np.array([0,.55,0]),(r.normal()*.12,1,r.normal()*.12),r.uniform(0,6),r.uniform(.85,1.7))
    for m in range(150): # stones the melt has rolled, heaped on both sides of the lane
        k=int(r.integers(0,len(THRO))); c=THRO[k]; T=TT[k]; la=(1 if r.uniform()<.55 else -1)*(4.6+(c[4]*.78-4.6)*r.uniform()**.8); 
        if -8.4<la<-4.6 or c[0]<4: continue
        p,nn=ground(c[1]+T[1]*la,c[2]-T[0]*la,c[3]+1.5); sc=.22+.75*r.uniform()**2.2
        if p is not None and nn[1]>.55: put('round_a' if m%2 else 'round_b',p-np.array([0,.14*sc,0]),(r.normal()*.3,1,r.normal()*.3),r.uniform(0,6),sc)
    for x,z,yw,sc in((213,-429,2.6,1.15),(214.5,-387,3.6,1.),(168,-388.2,1.2,.62),(48,-484,.8,.8),(23,-486,2.6,.95)): p,nn=ground(x,z,-14); p is not None and put('horn',p-np.array([0,.5,0]),(0,1,0),yw,sc)
    # the Nave: cords from the ribs, black stars in every second crown, stumps at the feet of the piers
    for i,q in enumerate(RIBS[:9]):
        k=np.searchsorted(NAVE.C[:,0],q); c=NAVE.C[k]; T=NAVE.T[k]; sd=np.array([T[1],0,-T[0]]); o=np.array([c[1],c[3]+7,c[2]])
        for m in range(4):
            la=(-.62,-.30,.26,.60)[m]*c[4]+r.normal()*.6; p,nn=cast(o+sd*la,(0,1,0),30)
            if p is not None and p[1]>c[3]+9: put(('cord_a','cord_b','cord_c')[(i+m)%3],p+np.array([0,.1,0]),(0,1,0),r.uniform(0,6),r.uniform(.8,1.2)*(1.25 if m in(1,2) else .9))
        if i%2: p,nn=cast(o,(0,1,0),30); p is not None and put('star',p-np.array([0,2.2,0]),(r.normal()*.3,1,r.normal()*.3),r.uniform(0,6),1.25)
        for m in(-1,1):
            if r.uniform()<.75: p,nn=ground(*(np.array([c[1],c[2]])+np.array([T[1],-T[0]])*m*(c[4]-3.4)),c[3]+1); p is not None and put('fang_b',p-np.array([0,.42,0]),(r.normal()*.1,1,r.normal()*.1),r.uniform(0,6),r.uniform(.5,.95))
    def scatter(kinds,n,fx,y0,s0,s1,flat=.7,pw=2.):
        for m in range(n):
            x,z=fx(m); p,nn=ground(x,z,y0,9); sc=s0+(s1-s0)*r.uniform()**pw
            if p is not None and nn[1]>flat: put(kinds[m%len(kinds)],p-np.array([0,.14*sc,0]),(r.normal()*.25,1,r.normal()*.25),r.uniform(0,6),sc)
    def along(W,k0,k1): 
        def f(m): i=int(r.integers(0,len(W.C))); c=W.C[i]; T=W.T[i]; la=r.choice([-1,1])*c[4]*r.uniform(k0,k1); return c[1]+T[1]*la,c[2]-T[0]*la
        return f
    scatter(['round_b','boul_a','boul_b'],90,along(NAVE,.62,.95),-23,.14,.8); scatter(['boul_a','boul_b'],46,along(CRAWL,.5,.95),-24.5,.10,.5); scatter(['boul_b','round_a'],50,along(NORTH,.6,.95),-22,.16,1.); scatter(['boul_a','round_b'],30,along(EAST,.6,.95),-25,.14,.7)
    ring=lambda a0,r0,r1:(lambda m:(44+math.sin(a0+m*2.39996)*r.uniform(r0,r1),-386-math.cos(a0+m*2.39996)*r.uniform(r0,r1)))
    scatter(['round_a','boul_b'],60,ring(0,29.5,33.5),-26.5,.2,1.1); scatter(['boul_b','round_b'],26,lambda m:(6+math.sin(m*2.4)*r.uniform(11,15.5),-250+math.cos(m*2.4)*r.uniform(11,15)),-23.5,.14,.6)
    # the Vault: light stones round the middle and on the steps, cairns at the ways down, stars and long cords from the roof
    LU=[]
    for m in range(11): a=m/11*2*pi+.28; p,nn=ground(44+math.sin(a)*13.9,-386-math.cos(a)*13.9,-29); p is not None and (put('lume_a',p-np.array([0,.1,0]),(0,1,0),a,.85+.35*math.sin(m*2.2)),LU.append([round(float(v),2) for v in(p[0],p[1]+.7,p[2],1)]))
    for m in range(14): a=m*2.39996; p,nn=ground(44+math.sin(a)*21.6,-386-math.cos(a)*21.6,-28); p is not None and put('lume_b',p-np.array([0,.05,0]),(0,1,0),a,.8+.6*r.uniform())
    for a in(pi-.30,pi+.30,pi/2-.27,pi/2+.27,-pi/2-.14,-pi/2+.36,.29,-.29): p,nn=ground(44+math.sin(a)*24.6,-386-math.cos(a)*24.6,-27.5); p is not None and put('cairn',p-np.array([0,.06,0]),(0,1,0),r.uniform(0,6),r.uniform(.85,1.25))
    for m in range(12): a=m/12*2*pi+.1; q=r.uniform(12,24); p,nn=cast((44+math.sin(a)*q,-18,-386-math.cos(a)*q),(0,1,0),40); p is not None and (put(('cord_a','cord_b','cord_c')[m%3],p+np.array([0,.1,0]),(0,1,0),a,r.uniform(1.4,2.1)),m%3==1 and put('star',p-np.array([0,r.uniform(3,6),0]),(r.normal()*.3,1,r.normal()*.3),a,1.5))
    for x,z,y in((52,-262.5,-23),(-16,-318,-24.5),(100,-383,-25),(40,-440,-23),(18,-253,-23),(24,-361,-14.5),(41.6,-333,-25)): p,nn=ground(x,z,y); p is not None and put('cairn',p-np.array([0,.06,0]),(0,1,0),r.uniform(0,6),r.uniform(.8,1.1))
    for x,z,y in((-13.5,-338,-26),(3,-372,-26.5),(126,-376,-25),(144,-386,-25),(88,-386.6,-26),(36,-330.5,-25.5)): p,nn=ground(x,z,y); p is not None and (put('lume_b',p-np.array([0,.05,0]),(0,1,0),r.uniform(0,6),1.5),LU.append([round(float(v),2) for v in(p[0],p[1]+.6,p[2],.5)]))
    SH=[]
    for i,(x,z,y) in enumerate(((-3,-257,-23),(12,-238.5,-23),(-18.5,-331,-25.5),(65,-404,-27),(24,-372.5,-27),(136,-373.5,-25),(56.5,-243,-23.5),(33.6,-296,-24.6),(43.5,-452,-21))): p,nn=ground(x,z,y); p is not None and (put('shed',p+np.array([0,.06,0]),nn*.6+np.array([0,.4,0]),r.uniform(0,6),r.uniform(.85,1.1)),SH.append([round(float(v),2) for v in p]))
    for i in range(24): # a causeway of column heads at the foot of the Stair and round the pillars
        x,z=(40+(1 if i%2 else -1)*r.uniform(8.5,11.5),-183-r.uniform(0,9)) if i<8 else (134+math.sin(i*2.4)*r.uniform(11,14),-383+math.cos(i*2.4)*r.uniform(11,14)); p,nn=ground(x,z,-24); p is not None and put('col_b',p-np.array([0,.5,0]),(0,1,0),r.uniform(0,6),r.uniform(.45,.85))
    return O,H,LU,SH
def floormap(g,t,B,S=.5):
    """the lowest floor somebody can stand on, for every half metre: its height, how far the next wall is, and the light there"""
    n=np.cross(g[t[:,1]]-g[t[:,0]],g[t[:,2]]-g[t[:,0]]); n=unit(n); W=int((X1-X0)/S); H=int((Z1-Z0)/S); fl=np.full((H,W),np.nan); sk=np.zeros((H,W)); fi=np.zeros((H,W)); up=n[:,1]>.70; T=t[up]; 
    P=g[T]; mx=P[:,:,0].max(1); cen=P.mean(1); loft=(np.hypot(cen[:,0]-22,cen[:,2]+364)<9)&(cen[:,1]>-19); T=T[~loft&(cen[:,1]<-10)]; od=np.argsort(-g[T].mean(1)[:,1]); T=T[od]
    for a,b,c in T: # lowest last
        A,Bq,C=g[a],g[b],g[c]; x0,x1=min(A[0],Bq[0],C[0]),max(A[0],Bq[0],C[0]); z0,z1=min(A[2],Bq[2],C[2]),max(A[2],Bq[2],C[2]); i0,i1=int(math.floor((x0-X0)/S)),int(math.ceil((x1-X0)/S)); j0,j1=int(math.floor((z0-Z0)/S)),int(math.ceil((z1-Z0)/S)); D=(Bq[0]-A[0])*(C[2]-A[2])-(C[0]-A[0])*(Bq[2]-A[2])
        if abs(D)<1e-9: continue
        for j in range(max(j0,0),min(j1+1,H)):
            for i in range(max(i0,0),min(i1+1,W)):
                x,z=X0+(i+.5)*S-A[0],Z0+(j+.5)*S-A[2]; u=(x*(C[2]-A[2])-(C[0]-A[0])*z)/D; v=((Bq[0]-A[0])*z-x*(Bq[2]-A[2]))/D
                if u>=-1e-4 and v>=-1e-4 and u+v<=1.0001: w=1-u-v; fl[j,i]=A[1]*w+Bq[1]*u+C[1]*v; sk[j,i]=B['sky'][a]*w+B['sky'][b]*u+B['sky'][c]*v; fi[j,i]=B['fire'][a]*w+B['fire'][b]*u+B['fire'][c]*v
    ok=~np.isnan(fl); f0=np.where(ok,fl,0); st=np.zeros_like(ok)
    for ax,dd in((0,1),(0,-1),(1,1),(1,-1)): q=np.roll(f0,dd,ax); o=np.roll(ok,dd,ax); st|=~o|(np.abs(q-f0)>.62)
    from scipy.ndimage import distance_transform_edt as E; ed=E(ok&~st)*S; return fl,ok,np.where(ok,ed,0),sk,fi
def save():
    import json,struct,zlib; z=np.load(os.path.join(OUT,'bake.npz')); g,t=z['v'].astype(float),z['t']; B={k:z[k] for k in('ao','sky','fire')}; kit.reset(); o=mesh('all',bl(g),t); t0=time.time()
    fn=np.cross(g[t[:,1]]-g[t[:,0]],g[t[:,2]]-g[t[:,0]]); fu=unit(fn); li=t.ravel(); f=np.repeat(np.arange(len(t)),3); od=np.argsort(li,kind='stable'); st=np.searchsorted(li[od],np.arange(len(g)+1)); N=np.zeros((len(li),3)); cs=math.cos(math.radians(38))
    for q in range(len(g)):
        L=od[st[q]:st[q+1]]
        if len(L): N[L]=((fu[f[L]]@fu[f[L]].T)>cs)@fn[f[L]]
    N=unit(N); vn=np.zeros_like(g)
    for k in range(3): np.add.at(vn,t[:,k],fn)
    vn=unit(vn); bay=np.hypot((g[:,0]-6)/18,(g[:,2]+250)/17); ash=ss(.72,.95,vn[:,1])*np.clip(ss(1.05,.85,bay)+.75*ss(-.15,.45,noise(g[:,0],g[:,1],g[:,2],.12,7)+.4*noise(g[:,0],g[:,1],g[:,2],.5,8)),0,1); ash*=1-ss(20,15,np.hypot(g[:,0]-44,g[:,2]+386)); ht=heat(g); fire=B['fire']; print('fire',np.percentile(fire,[50,90,99,99.9]),'sky',np.percentile(B['sky'],[50,90,99])); FM=float(np.percentile(fire,99.7)); SM=.6
    A=dict(ao=np.clip(B['ao']*1.35,0,1),sky=np.clip(B['sky']/SM,0,1)**.5,ash=ash,fire=np.clip(fire/FM,0,1)**.5,heat=ht); c=g[t].mean(1); key=(np.floor((c[:,0]-X0)/40)*100+np.floor((c[:,2]-Z0)/40)).astype(int); V=bl(g); bpy.data.objects.remove(o); mt=bpy.data.materials.new('VECAVE'); names=[]
    for k in np.unique(key):
        m=key==k; tt=t[m]; u,i=np.unique(tt,return_inverse=True); q=mesh(f'cave_{k}',V[u],i.reshape(-1,3)); me=q.data; ci=tt.ravel(); me.polygons.foreach_set('use_smooth',np.ones(len(tt),bool)); Nk=N.reshape(-1,3,3)[m].reshape(-1,3); me.normals_split_custom_set(bl(Nk).tolist()); L=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); C=np.ones((len(ci),4),F); C[:,0]=A['ao'][ci]; C[:,1]=A['sky'][ci]; C[:,2]=A['ash'][ci]; L.data.foreach_set('color',C.ravel()); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.stack([A['fire'][ci],1-A['heat'][ci]],1).astype(F).ravel()); me.materials.append(mt); names.append(q.name)
    M=melt(); lm=strip(M,'melt'); lm.data.materials.append(bpy.data.materials.new('VEMELT')); lv=co(lm.data); n9=9; al=np.r_[0,np.cumsum(np.linalg.norm(np.diff(M[:,[0,2]],axis=0),axis=1))]; uv=np.stack([np.tile(np.arange(n9)/(n9-1),len(M)),1-np.repeat(al/10,n9)],1); l=lm.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',uv[fa(lm.data).ravel()].astype(F).ravel())
    # a plain body to stand on and to run against
    b=mesh('body',V,t); d=less(b,'COL_cave',130000); bpy.data.objects.remove(b); d.data.materials.append(bpy.data.materials.new('C')); print('body',len(d.data.polygons))
    O,H,LU,SH=props(g,t); kinds=sorted(set(q[0] for q in O)); print(len(O),'things',{k:sum(q[0]==k for q in O) for k in kinds}); S_=.5; fl,ok,ed,sk,fi=floormap(g,t,B); print('floor',ok.sum(),'squares','%.0f s'%(time.time()-t0))
    h16=np.where(ok,np.round((np.where(ok,fl,0)+40)*200),0).astype('<u2'); L8=lambda q,m:np.clip(np.sqrt(np.clip(q/m,0,1))*255,0,255).astype(np.uint8)
    # light for everything that is not rock itself, one value for every half metre: how much sky, how much fire, and how high the roof over the hollow lies (nought: open country)
    from scipy.ndimage import gaussian_filter as GF, distance_transform_edt as E; near_=E(~ok)*.5; hol=near_<3.; i=E(~ok,return_indices=True)[1]; sk2=np.where(hol,np.clip(sk[tuple(i)]/SM,0,1),1.); fi2=np.where(hol,np.clip(fi[tuple(i)]/FM,0,1),0.); sk2=GF(sk2,3.); fi2=GF(fi2,2.); xs=X0+(np.arange(fl.shape[1])+.5)*S_; zs=Z0+(np.arange(fl.shape[0])+.5)*S_; XX,ZZ=np.meshgrid(xs,zs); rf=np.where(hol,np.clip((land(XX,ZZ)-.9+40)*4,1,255),0)
    for px,pz,ix,iz,yf,w,h in DOOR.values(): u=(XX-px)*ix+(ZZ-pz)*iz; a=np.abs((XX-px)*iz-(ZZ-pz)*ix); rf=np.where((u<10)&(a<w+6)&hol,np.maximum(rf,(yf+h+4+40)*4),rf); rf=np.where((u<-9)&(u>-40)&(a<w+8),0,rf)
    L=lambda q:np.clip(np.sqrt(np.clip(q,0,1))*255,0,255).astype(np.uint8); raw=h16.tobytes()+np.clip(ed*10,0,255).astype(np.uint8).tobytes()+L8(sk,SM).tobytes()+L8(fi,FM).tobytes()+L(sk2).tobytes()+L(fi2).tobytes()+rf.astype(np.uint8).tobytes(); dz=zlib.compress(raw,9); os.makedirs(os.path.join(ROOT,'public/nav'),exist_ok=True); open(os.path.join(ROOT,'public/nav/vespera.bin'),'wb').write(dz); print('map',len(dz)//1024,'KB')
    json.dump(dict(grid=[X0,Z0,.5,fl.shape[1],fl.shape[0]],fire=round(FM,4),sky=SM,kinds=kinds,put=[[kinds.index(q[0])]+q[1:] for q in O],hearths=H,lumes=LU,sheds=SH,melt=[[round(float(v),2) for v in p] for p in M[::3]],crack=[[round(float(v),2) for v in p] for p in crackline()[::4]],spots=SPOTS,cells=names),open(os.path.join(ROOT,'src/warp/land/vespcave.json'),'w'),separators=(',',':'))
    bpy.ops.export_scene.gltf(filepath=os.path.join(ROOT,'raw/vespcave.glb'),export_format='GLB',export_yup=True,export_apply=False,export_texcoords=True,export_normals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_materials='EXPORT',export_image_format='NONE'); print('saved %.1f MB'%(os.path.getsize(os.path.join(ROOT,'raw/vespcave.glb'))/1e6),'%.0f s'%(time.time()-t0))
if __name__=='__main__':
    A=sys.argv[1:]
    if 'cut' in A: cut()
    if 'bake' in A: bakeall()
    if 'save' in A: save()
    if 'look' in A: look(A[A.index('look')+1:] or list(VIEWS))
