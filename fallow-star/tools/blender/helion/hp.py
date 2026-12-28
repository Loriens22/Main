"""The common part of the public houses of AURELIA (prism.py, verdure.py, orchard.py, canal.py, arc.py, civic.py): parapets, rafts, lamps and mirrors, and the machine that makes a house of a shell and rooms.
A house is a shell NAME(q) and rooms, each a piece of its own, so that the small things in a room are only there when somebody stands before it."""
from ht import *
from flora import *
OUT=[]; BOOK={'t':[],'l':[],'fx':{},'yards':[]}; ROOMS=[]; T0={}; COL=[]
HUE=['EMIT_ff5a4a_2','EMIT_ff9a3c_2','EMIT_ffd84a_2','EMIT_8be05a_2','EMIT_3fd6c0_2','EMIT_4a9cff_2','EMIT_8a6bff_2','EMIT_e06bd8_2']; HU=['PLAIN_c2483a_.4','PLAIN_c9803a_.4','PLAIN_c9ab3e_.4','PLAIN_6aa24a_.4','PLAIN_3a9c8e_.4','PLAIN_3a74b8_.4','PLAIN_6c55b8_.4','PLAIN_a85aa0_.4']
def rl(b,q,p0,p1,z,h=1.1):
    """a glass parapet from p0 to p1"""
    p0,p1=A(*p0),A(*p1); L=np.linalg.norm(p1-p0)
    if L<.1: return
    rail(b,[p0,p1],z,STL,h,True,False) if q<2 else None; c=(p0+p1)/2; t=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); b.col((*c,z+h/2),(L+.08,.12,h),Rz(t)); q<2 and b.boxes([(*c,z+.05)],[(L+.08,.12,.10)],W2,R=[Rz(t)])
def rls(b,q,p0,p1,z,cut=()):
    """the same with gaps, given in metres from p0"""
    p0,p1=A(*p0),A(*p1); L=np.linalg.norm(p1-p0); u=(p1-p0)/L; x=0
    for a,c in sorted(cut)+[(L,L)]: rl(b,q,p0+u*x,p0+u*max(x,a),z); x=max(x,c)
def prisms(b,q,P,n=1):
    """long three-sided glasses on wires, each with one edge in colour"""
    for i,(x,y,z,l,r) in enumerate(P):
        t=np.arange(4)*2*pi/3+i*.9; c=np.column_stack([x+r*np.cos(t),y+r*np.sin(t)])
        b.sheet(np.stack([np.column_stack([c,np.full(4,z)]),np.column_stack([c,np.full(4,z+l)])],1),GL,None,False,away=(x,y,z+l/2)); 
        if q<2: b.rods([(*c[0],z)],[(*c[0],z+l)],r*.09,HUE[i%8],4); [b.poly(np.column_stack([c[:3],np.full(3,zz)]),HU[i%8],f) for zz,f in((z,True),(z+l,False))]
        if q==0: b.rods([(x,y,z+l)],[(x,y,z+l+3.)],.008,STL,4)
def slats(b,q,x0,x1,y0,y1,z,m=WLT,along='x',step=.55,h=.26):
    """a raft of thin boards that hangs under the ceiling"""
    if q: return
    if along=='x': V=np.arange(y0,y1+.01,step); b.boxes([((x0+x1)/2,y,z) for y in V],[(x1-x0,.05,h)],m); X=np.arange(x0+.6,x1,3.2); b.boxes([(x,(y0+y1)/2,z+h/2+.02) for x in X],[(.05,y1-y0,.04)],DK); b.rods([(x,y,z+h/2) for x in X for y in(y0+.5,y1-.5)],[(x,y,z+h/2+.5) for x in X for y in(y0+.5,y1-.5)],.006,STL,4)
    else: V=np.arange(x0,x1+.01,step); b.boxes([(x,(y0+y1)/2,z) for x in V],[(.05,y1-y0,h)],m); Y=np.arange(y0+.6,y1,3.2); b.boxes([((x0+x1)/2,y,z+h/2+.02) for y in Y],[(x1-x0,.05,.04)],DK); b.rods([(x,y,z+h/2) for y in Y for x in(x0+.5,x1-.5)],[(x,y,z+h/2+.5) for y in Y for x in(x0+.5,x1-.5)],.006,STL,4)
def hoop(b,q,x,y,z,r,top,w=.11,m=WHT):
    """a ring of light on three wires"""
    n=(48,16)[q]; b.lathe([(r-w,.05),(r-w,0),(r,0),(r,.05)],m,n,(x,y,z),sharp=True); b.lathe([(r+.012,-.01),(r+.012,.08),(r-w-.012,.08),(r-w-.012,-.01)],BRS,n,(x,y,z)); q==0 and b.rods([(x+r*math.cos(t),y+r*math.sin(t),z+.08) for t in(.4,2.5,4.6)],[(x+.1*math.cos(t),y+.1*math.sin(t),top) for t in(.4,2.5,4.6)],.005,STL,4)
def glass_(b,q,p,a,w=.9,h=2.):
    """a mirror to stand before"""
    with b.at(p,Rz(a)): b.boxes([(0,0,h/2+.06)],[(.05,w,h)],BRS,bev=.012); b.boxes([(.028,0,h/2+.06)],[(.006,w-.08,h-.08)],MIR); q==0 and b.boxes([(-.12,0,.03)],[(.5,w*.8,.04)],DK); b.col((0,0,h/2),(.3,w,h))
def folded(b,q,p,a,L=2.6,W_=1.2,seed=0,n=5):
    """a table with folded things in piles, the smallest on top"""
    r=np.random.default_rng(seed+5)
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.80)],[(W_,L,.05)],WLT,bev=.01); b.boxes([(0,0,.30)],[(W_-.1,L-.1,.04)],WLT); b.boxes([(sx*(W_/2-.06),sy*(L/2-.06),.40) for sx in(1,-1) for sy in(1,-1)],[(.06,.06,.78)],BRS); b.col((0,0,.42),(W_,L,.85))
        if q: b.boxes([(0,0,.93)],[(W_-.3,L-.4,.2)],CLO[seed%10]); return
        for i in range(n):
            for s_ in(1,-1):
                k=int(r.integers(4,9)); x,y=s_*W_*.24,(i-(n-1)/2)*(L-.35)/max(1,n-1); c0=int(r.integers(10)); hh=.03; b.boxes([(x+r.normal()*.008,y+r.normal()*.008,.83+(j+.5)*hh) for j in range(k)],[(.34,.27,hh-.004)],CLO[c0],R=[Rz(r.normal()*.05) for _ in range(k)],bev=.010)
                k2=int(r.integers(3,7)); b.boxes([(x,y,.33+(j+.5)*.05) for j in range(k2)],[(.36,.30,.046)],CLO[(c0+3)%10],bev=.012)
def swags(b,q,x0,x1,y,z,w,m,k=3,d=.5,seed=0):
    """a length of cloth that hangs in bows under the ceiling"""
    if q==2: return
    n=(30,9)[q]; t=np.linspace(0,1,n); X=x0+(x1-x0)*t; f=np.abs(np.sin(t*k*pi)); Zz=z-d*f*(1+.18*np.sin(seed+t*k*3)); v=np.linspace(-.5,.5,(7,3)[q]); P=np.stack([np.column_stack([X,np.full(n,y)+w*u*(.62+.38*f),Zz-.16*f*(1-(2*u)**2)+.02*np.sin(u*25+t*14)*(q==0)]) for u in v],1); b.sheet(P,m,None,True); b.sheet(P+A(0,0,.012),m,None,True,flip=True); q==0 and b.rods([(x,y-w*.36,z+.03) for x in np.linspace(x0,x1,k+1)],[(x,y+w*.36,z+.03) for x in np.linspace(x0,x1,k+1)],.012,BRS,6); q==0 and b.rods([(x,y+s*w*.3,z+.03) for x in np.linspace(x0,x1,k+1) for s in(1,-1)],[(x,y+s*w*.3,z+.45) for x in np.linspace(x0,x1,k+1) for s in(1,-1)],.004,STL,4)
CLAY=['PLAIN_b06a45_.8','PLAIN_dcd8ce_.6','PLAIN_3f4a4e_.6','PLAIN_8c9a7e_.7','PLAIN_c99a3e_.6']
def pot(b,q,p,kind='bigleaf',s=1.,c=0,seed=0,col=True):
    """a plant in a pot; s: 1 = knee high pot with a plant as tall as a person"""
    r,h=.26*s,.44*s; b.lathe([(r*.72,0),(r*.78,.01),(r,h*.94),(r*1.05,h*.95),(r*1.05,h),(r*.92,h),(r*.90,h*.90),(0,h*.90)],CLAY[c%5],(24,8)[min(q,1)],p,mats=[CLAY[c%5]]*6+[SOIL]); z=p[2]+h*.88; o=(p[0],p[1],z); col and b.col((p[0],p[1],p[2]+h/2),(r*1.8,r*1.8,h)); k=len(b.cols)
    {'bigleaf':lambda:bigleaf(b,q,o,s*1.05,seed),'palm':lambda:palm(b,q,o,1.1*s,seed,10,1.15*s),'fern':lambda:treefern(b,q,o,.35*s,seed,11,.95*s),'banana':lambda:banana(b,q,o,1.2*s,seed,7),'agave':lambda:rosette(b,q,o,s*.9,seed),'brom':lambda:rosette(b,q,o,s*.7,seed,18,(G_[1],G_[3]),('PLAIN_c23a4a_.5_0_leaf','PLAIN_e0a13a_.5_0_leaf')[seed%2],.13,(1.2,.5),.3),'cactus':lambda:cactus(b,q,o,1.1*s,.11*s,9,2,seed=seed),'reed':lambda:reeds(b,q,o,.16*s,1.2*s,30,seed),'fig':lambda:tree(*o,seed%3,.42*s)}[kind](); del b.cols[k:]
def frame_(b,q,p,a,w,h,seed=0,fr=WD):
    """a picture on a wall: plain shapes in good colours"""
    with b.at(p,Rz(a)):
        b.boxes([(.012,0,0)],[(.03,w,h)],fr); b.boxes([(.028,0,0)],[(.006,w-.05,h-.05)],'PLAIN_efeadd_.9')
        if q==0:
            r=np.random.default_rng(seed+3); y0,z0=-(w-.16)/2,-(h-.16)/2; k=seed%4
            if k==0: [b.boxes([(.032,0,z0+(h-.16)*(i+.5)/5)],[(.003,w-.16,(h-.16)/5)],CLO[(seed+i)%10]) for i in range(5)]
            elif k==1: b.disc((.033,w*.08,h*.06),min(w,h)*.28,HU[seed%8],28,Ry(pi/2)); b.disc((.034,-w*.12,-h*.10),min(w,h)*.17,CLO[(seed+3)%10],28,Ry(pi/2)); b.boxes([(.0325,0,-h*.26)],[(.003,w-.16,.02)],DK)
            elif k==2: n=7; b.boxes([(.032,y0+(w-.16)*(i+.5)/n,z0+(h-.16)*v/2) for i,v in enumerate(r.uniform(.25,1,n))],[(.003,(w-.16)/n*.72,(h-.16)*1.) if False else (.003,(w-.16)/n*.72,(h-.16)*v) for v in r.uniform(.25,.9,n)],HU[(seed+2)%8])
            else: [b.lathe([(R_-.012,0),(R_,0)],CLO[(seed+j)%10],30,(.034,0,0),R=Ry(pi/2),flip=False) for j,R_ in enumerate(np.linspace(.08,min(w,h)*.42,6))]
def stool(b,q,p,c):
    x,y,z=p; b.lathe([(.0,.43),(.19,.43),(.21,.46),(.19,.50),(0,.505)],c,(18,8)[q],(x,y,z)); b.rod((x,y,z+.03),(x,y,z+.44),.024,STL,8); b.lathe([(.20,0),(.20,.018),(.03,.035)],STL,(16,8)[q],(x,y,z)); q==0 and b.lathe([(.145,.20),(.16,.212),(.145,.224)],STL,16,(x,y,z)); b.col((x,y,z+.25),(.34,.34,.5))
def birds(b,c,r,n=24,seed=0):
    """paper birds on threads: folded from one sheet, a flock that turns"""
    g=np.random.default_rng(seed)
    for i in range(n):
        t=i*2.399+g.normal()*.2; R_=r*math.sqrt((i+.7)/n); z=c[2]+.9*math.sin(t*1.3+seed)+g.uniform(-.3,.3); p=A(c[0]+R_*math.cos(t),c[1]+R_*math.sin(t),z); a=t+pi/2+.3; k=g.uniform(.16,.26); f=g.uniform(.15,.8); m=(HU+[LIN,CER,CER])[int(g.integers(len(HU)+3))]
        with b.at(p,Rz(a)):
            V_=[(k*1.1,0,0),(-k*.9,0,.02),(0,k*1.25,k*f),(0,-k*1.25,k*f),(k*.25,0,-k*.35),(-k*1.5,k*.28,k*.10),(-k*1.5,-k*.28,k*.10)]; F_=[(0,2,1),(0,1,3),(0,1,4),(1,5,6)]; T_=[V_[j] for f_ in F_ for j in f_]; n_=len(F_); b.add(T_,[[3*j,3*j+1,3*j+2] for j in range(n_)],np.zeros((3*n_,2)),m); b.add(T_,[[3*j+2,3*j+1,3*j] for j in range(n_)],np.zeros((3*n_,2)),m); b.rod((0,0,0),(0,0,c[3]-z),.0025,STL,3)
def shop(c,r=18.):
    """a room: its middle and how far it reaches"""
    def f(fn): ROOMS.append((fn,c,r)); return fn
    return f
def fit_(o,step=4.):
    """a wide floor high up is not flat: cut into strips first, then squeezed to the curve of the city"""
    import bmesh
    me=o.data; bm=bmesh.new(); bm.from_mesh(me); done=0
    lay=bm.faces.layers.int.new('wide'); W_=[f for f in bm.faces if max(v.co.z for v in f.verts)>3. and max(v.co.x for v in f.verts)-min(v.co.x for v in f.verts)>step*1.3]
    if W_:
        for f in W_: f[lay]=1
        for X in np.arange(-44,45,step):
            F=[f for f in bm.faces if f[lay] and min(v.co.x for v in f.verts)<X-.05 and max(v.co.x for v in f.verts)>X+.05]
            if F: bmesh.ops.bisect_plane(bm,geom=list({v for f in F for v in f.verts})+list({e for f in F for e in f.edges})+F,dist=1e-5,plane_co=(X,0,0),plane_no=(1,0,0)); done+=1
        bm.faces.layers.int.remove(lay); bm.to_mesh(me); me.update()
    bm.free(); return fitb(o)
def piece(nm,fn,q,mid=None,r=0):
    TREES.clear(); FX.clear(); LAMPS.clear(); b=Big(f'{nm}_{q}',70+len(OUT)%40) if mid is not None else None; c=fn(b,q) if b else fn(q); b=b or c
    if q==0:
        for k,L in fitfx().items(): BOOK['fx'].setdefault(k,[]).extend(L)
        T0[nm]=[list(t) for t in TREES]; BOOK['t']+=T0[nm]; BOOK['l']+=[list(l) for l in LAMPS]
        if mid is not None: BOOK['yards'].append([nm,*mid,r])
        if b.cols: COL.append(fit_(cmesh(nm,b.cols)))
    elif nm in T0: lumps(b,q,[t for t in T0[nm] if t[4]>.4])
    b.cols=[]
    if not b.v: b.boxes([(0,0,-3)],[(.1,.1,.1)],W2)
    OUT.append(fit_(b.build()))
def house(name,shell,key,rooms,views,short,arms=False,sun=(48,0,40),extra=()):
    """name of the file, the shell and its name, the first letters of its rooms; views {letter: (from, to, lens, how)}: how 0 by the lamps, 'x' by daylight"""
    Q=(0,1,2) if not arg('shot') else (0,); ON=next((a[2:].split(',') for a in sys.argv if a.startswith('n=')),None)
    for q in Q:
        piece(key,shell,q)
        for i,(fn,c,r) in enumerate(ROOMS): (not ON or str(i) in ON) and piece(f'{rooms}{i:02d}',fn,q,c,r)
    if arms:
        for q in Q: # the moving links of the kitchen arms
            for k in range(3): b=Big(f'AR{k}_{q}',7+k); arm_part(b,q,k); OUT.append(b.build())
    for nm,fn in extra: # animals and other small things that the game moves by itself
        for q in Q: b=Big(f'{nm}_{q}',11); fn(b,q); OUT.append(b.build())
    for o in COL: o.hide_render=True
    print({o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in OUT if o.name.endswith('_0')},{k:len(v) for k,v in BOOK['fx'].items()})
    if not arg('shot'): save(name,BOOK); LOOSE={'AR0','AR1','AR2',*[e[0] for e in extra]}; bake_ao([o for o in OUT if o.name[-2:] in('_0','_1') and o.name[:-2] not in LOOSE],24,6.); EX=[o for o in OUT if o.name[:-2] in LOOSE]; EX and bake_ao(EX,24,.6,None,True); export('hel_'+name,OUT+COL); return
    S_=dict(sun=sun,sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0); LT=[]
    for v in next((a[2:] for a in sys.argv if a.startswith('v=')),'a'):
        for l in LT: bpy.data.objects.remove(l,do_unlink=True)
        LT.clear(); n0=set(bpy.data.objects); V=views[v]
        if V[3]!='x': [light((e[0],e[1],e[2]),600,(1,.93,.84),.4,'POINT') for e in sorted((e for e in BOOK['fx'].get('bulb',[]) if math.dist(e[:3],V[0])<44),key=lambda e:math.dist(e[:3],V[0]))[:26]]
        LT+=[o for o in bpy.data.objects if o not in n0]; bpy.context.view_layer.update(); render(SCR+f'/{short}_{v}.jpg',V[0],V[1],V[2],(1000,560),24,**S_)
