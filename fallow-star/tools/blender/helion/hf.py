"""Fittings for every public building in AURELIA: escalators, stairs, lifts, sliding doors, ticket gates, platform doors, boards, counters, seats, shelves.
What moves or shows text is only noted down (FX) and built by the game: fx(b, kind, ...). Local axes as in hh.py: x spinward, y across, z up. An angle a is the way a thing faces: (cos a, sin a)."""
from hh import *
import json, hk
hk.AUTO[0]=True
FX={}; RG=4600.; RUB='PLAIN_1b1d20_.75'; STL='PLAIN_c9ced1_.22_.95'; STO='MEGA_b9b4a8_.22_0_z'; STD='MEGA_4a4d50_.25_0_z'; LIN='PLAIN_e6e3dc_.5'; GLB='GLASS_dark'; COM='PLAIN_a9adb0_.35_.9'; YEL='PLAIN_d8a531_.7'; TEA='PLAIN_1d5c78_.85'; OCH='PLAIN_c98b3a_.85'; WDK='MEGA_5e4630_.5_0_o'; NVY='PLAIN_1b2c3c_.6'
def tp(b,p): q,t=b.T[-1]; return q@np.asarray(p,float)+t
def ta(b,a): q=b.T[-1][0]; d=q@A(math.cos(a),math.sin(a),0); return math.atan2(d[1],d[0])
def fx(b,k,p,a,*v): c=tp(b,p); FX.setdefault(k,[]).append([round(float(c[0]),3),round(float(c[1]),3),round(float(c[2]),3),round(ta(b,a),4),*[round(x,3) if isinstance(x,float) else x for x in v]])
def bend(x,z,on=True): w=np.clip((z-3)/10,0,1); w=w*w*(3-2*w); return x*(RG-z)/RG,z+(w*x*x/(2*RG) if on else 0)
def fitb(o,on=True):
    """squeezed to the curve of the city; what lies high up is truly round, so that rails join without a kink"""
    me=o.data; n=len(me.vertices); a=np.empty(n*3,np.float32); me.vertices.foreach_get('co',a); a=a.reshape(-1,3).astype(float); a[:,0],a[:,2]=bend(a[:,0],a[:,2],on); me.vertices.foreach_set('co',a.astype(np.float32).reshape(-1)); me.update(); return o
def fitfx(on=True):
    """the notes, moved with the building"""
    o={}
    for k,L in FX.items():
        o[k]=[]
        for r in L: x,z=bend(r[0],r[2],on); o[k].append([round(float(x),3),r[1],round(float(z),3),*r[3:]])
    return o
def cullview():
    """what the game leaves out: sheets seen from behind"""
    kit.orient_all()
    for m in bpy.data.materials:
        if not m.use_nodes or m.name.startswith('GLASS'): continue
        t=m.node_tree; o=next((n for n in t.nodes if n.type=='OUTPUT_MATERIAL'),None)
        if not o or not o.inputs[0].links: continue
        s=o.inputs[0].links[0].from_socket; g=t.nodes.new('ShaderNodeNewGeometry'); x=t.nodes.new('ShaderNodeMixShader'); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,0,.8,1); e.inputs[1].default_value=2.; t.links.new(g.outputs['Backfacing'],x.inputs[0]); t.links.new(s,x.inputs[1]); t.links.new(e.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o.inputs[0])
def quad(b,c,a,w,h,m,tilt=0.,uv=(0,0,1,1)):
    """a sheet that can be read: middle c, facing a; tilt > 0 looks downwards"""
    d=A(math.cos(a),math.sin(a),0); r=A(-math.sin(a),math.cos(a),0)*w/2; u=(A(0,0,1)*math.cos(tilt)+d*math.sin(tilt))*h/2; c=np.asarray(c,float); b.add([c-r-u,c+r-u,c+r+u,c-r+u],[[0,1,2,3]],[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])],m)
# ------------------------------------------------ escalators and stairs
A30=pi/6
def escpath(rise,fl=1.3,r=1.8,n=4):
    """the line of the steps: s along the floor, z"""
    t=np.linspace(0,A30,n+1); lo=[(fl+r*math.sin(x),r*(1-math.cos(x))) for x in t]; run=2*fl+2*r*math.sin(A30)+(rise-2*r*(1-math.cos(A30)))/math.tan(A30); hi=[(run-s,rise-z) for s,z in lo[::-1]]; return np.array([(0,0)]+lo+hi+[(run,rise)]),run
def escrun(rise): return escpath(rise)[1]
def esc(b,q,p,a,rise,way=1,w=1.0):
    """a moving stair from p up along a; way 1 goes up, -1 down. p is the middle of the lower comb"""
    S,run=escpath(rise); 
    with b.at(p,Rz(a)):
        k=len(S); O=np.column_stack([S[:,0],np.zeros(k),S[:,1]]); N=np.tile(A(0,-1,0),(k,1)); H=np.tile(A(0,0,1),(k,1)); g=w/2+.012; o=w/2+.24
        b.sweep([(-g,-.35),(-g,.24),(-o,.24),(-o,-.95),(o,-.95),(o,.24),(g,.24),(g,-.35)][::-1],O,N,H,W2,mats=[STL,STL,W2,W2,W2,STL,STL],low=True)
        if q==2: b.sheet(np.stack([O-A(0,w/2,0),O+A(0,w/2,0)],1),D,None,False); return run
        for s in(1,-1):
            y=s*(w/2+.125); b.sheet(np.stack([O+A(0,y,.24),O+A(0,y,.93)],1),GL,None,False); X=O+A(0,y,.97); b.rods(X[:-1],X[1:],.042,RUB,8 if q==0 else 4)
            if q==0:
                t=np.linspace(-pi/2,pi/2,8)
                for e,f in((X[0],-1),(X[-1],1)): c=[e+A(f*(.42*math.cos(u)+.55),0,-.31+.31*math.sin(u)) for u in t]; c=[e+A(f*.35,0,-.62)]+c+[e]; b.rods(c[:-1],c[1:],.042,RUB,8); b.add([e+A(0,0,-.72),e+A(f*.92,0,-.72),e+A(f*.92,0,-.12),e+A(f*.6,0,-.03),e+A(0,0,-.03)],[[0,1,2,3,4],[4,3,2,1,0]],[(0,0),(1,0),(1,.6),(.6,.7),(0,.7)],GL)
                Y=O+A(0,s*(w/2+.004),.17); b.rods(Y[1:-2],Y[2:-1],.008,CYA,4)
        for x,f in((0,-1),(run,1)):
            z=0 if f<0 else rise; b.boxes([(x+f*.62,0,z-.028)],[(1.24,2*o,.07)],COM,bev=.01); q==0 and b.boxes([(x+f*(.10+.075*i),0,z+.009) for i in range(15)],[(.03,w-.04,.006)],DK); b.boxes([(x+f*.035,0,z+.010)],[(.07,w,.012)],YEL)
        # solid: the way itself, and its two walls
        P=[(-1.2,0)]+[tuple(e) for e in S[1:-1]]+[(run+1.2,rise)]
        for (s0,z0),(s1,z1) in zip(P[:-1],P[1:]): b.ramp((s0,0,z0),(s1,0,z1),w+.5,.5)
        P=[(-1.2,0),(S[3][0],S[3][1]),(S[-4][0],S[-4][1]),(run+1.2,rise)]
        for (s0,z0),(s1,z1) in zip(P[:-1],P[1:]):
            L=math.hypot(s1-s0,z1-z0); t=math.atan2(z1-z0,s1-s0)
            for s in(1,-1): b.col(((s0+s1)/2,s*(w/2+.13),(z0+z1)/2+.42),(L,.16,1.05),Ry(-t))
        fx(b,'esc',(0,0,0),0.,float(rise),float(w),way)
    return run
def strun(rise,land=1): n=math.ceil(rise/.168); return n*.29+land*1.5
def stair(b,q,p,a,rise,w,land=1,m=STO,und=W2):
    """a stone stair from p up along a, with landings; returns its length"""
    n=math.ceil(rise/.168); h=rise/n; g=.29; f=land+1; per=[n//f+(1 if i<n%f else 0) for i in range(f)]
    with b.at(p,Rz(a)):
        x=0.; z=0.; T=[]; 
        for i,k in enumerate(per):
            if q==0:
                b.boxes([(x+(j+.5)*g,0,z+(j+1)*h-.03) for j in range(k)],[(g+.03,w,.06)],m); b.boxes([(x+j*g+.012,0,z+(j+.5)*h-.03) for j in range(k)],[(.02,w,h)],und); b.boxes([(x+j*g+.022,0,z+(j+1)*h+.001) for j in range(k)],[(.045,w-.1,.006)],YEL if i==0 else DK)
            x1,z1=x+k*g,z+k*h; b.sheet(A([(x+.25,-w/2,z-.16),(x+.25,w/2,z-.16)],[(x1+.1,-w/2,z1-.24),(x1+.1,w/2,z1-.24)]),und,None,False,flip=True)
            if q: b.sheet(A([(x,-w/2,z),(x,w/2,z)],[(x1,-w/2,z1),(x1,w/2,z1)]),m,None,False,flip=False)
            for s in(1,-1): L=math.hypot(x1-x,z1-z); t=math.atan2(z1-z,x1-x); b.boxes([((x+x1)/2,s*(w/2+.05),(z+z1)/2-.02)],[(L+.1,.10,.52)],W2,R=[Ry(-t)]); b.col(((x+x1)/2,s*(w/2+.05),(z+z1)/2+.55),(L,.12,1.2),Ry(-t))
            b.ramp((x-.1,0,z-.058),(x1,0,z1),w,.4); T+=[(x,z),(x1,z1)]; x,z=x1,z1
            if i<f-1: b.boxes([(x+.75,0,z-.12)],[(1.5,w+.2,.24)],m); b.col((x+.75,0,z-.15),(1.5,w+.2,.3)); [b.col((x+.75,s*(w/2+.05),z+.55),(1.5,.12,1.2)) for s in(1,-1)]; x+=1.5; T.append((x,z))
        T=A(*T)
        if q<2:
            for s in(1,-1):
                y=s*(w/2+.05); a_=np.column_stack([T[:,0],np.full(len(T),y),T[:,1]]); b.rods(a_[:-1]+A(0,0,1.02),a_[1:]+A(0,0,1.02),.026,STL,8 if q==0 else 4); b.sheet(np.stack([a_+A(0,0,.26),a_+A(0,0,.96)],1),GL,None,False); q==0 and b.rods(a_[:-1]+A(0,-s*.12,.88),a_[1:]+A(0,-s*.12,.88),.020,WD,8)
    return x
def well(b,x0,x1,y0,y1,z,sides='xyXY',h=1.1):
    """a glass parapet round an opening in a floor; sides without a letter stay open"""
    C={'y':((x0,y0),(x1,y0)),'X':((x1,y0),(x1,y1)),'Y':((x1,y1),(x0,y1)),'x':((x0,y1),(x0,y0))}
    for s in sides:
        p,r=(A(*C[s][0]),A(*C[s][1])); rail(b,[p,r],z,STL,h,True,False); L=np.linalg.norm(r-p); c=(p+r)/2; t=math.atan2(r[1]-p[1],r[0]-p[0]); b.boxes([(c[0],c[1],z+.05)],[(L+.1,.10,.10)],W2,R=[Rz(t)]); b.col((c[0],c[1],z+h/2),(L+.1,.10,h),Rz(t))
# ------------------------------------------------ lifts
LW_,LD_=2.6,2.5 # shaft across the door, and in depth
def lift(b,q,p,a,Z,names,top=3.0,glass=True,pit=.0):
    """a shaft with a door on every floor in Z, facing a; the car, the leaves and the lamps are the game's"""
    with b.at(p,Rz(a)):
        z0,z1=Z[0]-pit,Z[-1]+top; m=GL if glass else W2; h=2.15; fr=STL
        for y in(-1.25,1.25): b.boxes([(x,y,(z0+z1)/2) for x in(-1.2,1.13)],[(.10,.10,z1-z0)],fr if glass else W2)
        b.boxes([(-.03,0,z1+.10)],[(2.55,2.7,.20)],W2,bev=.04)
        if q<2:
            for s in(1,-1): b.sheet(A([(-1.2,s*1.25,z0),(-1.2,s*1.25,z1)],[(1.13,s*1.25,z0),(1.13,s*1.25,z1)]),m,None,False,flip=s<0)
            b.sheet(A([(-1.2,-1.25,z0),(-1.2,-1.25,z1)],[(-1.2,1.25,z0),(-1.2,1.25,z1)]),m,None,False)
            zz=np.arange(z0+3.4,z1-.5,3.4); len(zz) and [b.boxes([(-.03,s*1.25,z) for z in zz],[(2.3,.07,.09)],fr) for s in(1,-1)]; len(zz) and b.boxes([(-1.2,0,z) for z in zz],[(.07,2.45,.09)],fr)
            b.rods([(-1.10,s*.7,z0) for s in(1,-1)],[(-1.10,s*.7,z1) for s in(1,-1)],.035,COM,6)
        E=[z0]+[v for z in Z for v in(z,z+h)]+[z1]
        for z,e in zip(E[0::2],E[1::2]):
            if e-z>.02: b.boxes([(1.13,0,(z+e)/2)],[(.05,2.4,e-z)],m if glass and e-z>1.2 else W2)
        for i,z in enumerate(Z):
            b.boxes([(1.17,s*.93,z+h/2) for s in(1,-1)],[(.13,.62,h)],W2,bev=.012); b.boxes([(1.17,0,z+h+.12)],[(.13,2.48,.24)],W2,bev=.012)
            if q==0: b.boxes([(1.20,s*.63,z+h/2) for s in(1,-1)]+[(1.20,0,z+h+.02)],[(.12,.05,h)]*2+[(.12,1.31,.05)],STL); b.boxes([(1.22,0,z-.012)],[(.22,1.22,.03)],COM); b.boxes([(1.245,.95,z+1.12)],[(.03,.12,.30)],DK,bev=.01)
            b.col((1.17,.93,z+h/2),(.16,.64,h)); b.col((1.17,-.93,z+h/2),(.16,.64,h)); b.col((1.17,0,z+h+.4),(.16,2.5,.8)); fx(b,'call',(1.27,.95,z+1.12),0.,i,len(FX.get('lift',[])))
        b.col((-1.2,0,(z0+z1)/2),(.1,2.5,z1-z0)); [b.col((-.03,s*1.25,(z0+z1)/2),(2.4,.1,z1-z0)) for s in(1,-1)]
        fx(b,'lift',(0,0,Z[0]),0.,[round(z-Z[0]+p[2]-p[2],3) for z in Z],names)
# ------------------------------------------------ doors, gates
def sdoor(b,q,p,a,w=2.4,h=2.6,kind=0,frame=W2,name=''):
    """two glass leaves that slide aside when somebody comes; kind 1: stays shut, with an honest word beside it"""
    with b.at(p,Rz(a)):
        b.boxes([(0,s*(w/2+.06),h/2) for s in(1,-1)],[(.20,.12,h)],frame,bev=.01); b.boxes([(0,0,h+.13)],[(.30,w+.24,.26)],frame,bev=.02)
        if q==0: b.boxes([(s*.153,0,h+.13) for s in(1,-1)],[(.012,w*.5,.03)],CYA if kind==0 else 'EMIT_ff9a50_2'); b.boxes([(0,0,.006)],[(.24,w,.012)],COM); b.boxes([(s*.19,0,h+.03) for s in(1,-1)],[(.08,.22,.06)],DK)
        fx(b,'door',(0,0,0),0.,float(w),float(h),kind,name)
def glasswall(b,q,p0,p1,z0,z1,bay=1.5,rows=1,m=W2,t=.10,gl=GL,cut=(),solid=True):
    """a curtain of panes with posts between them; cut: stretches (from, to, height) left open for doors"""
    p0,p1=A(*p0),A(*p1); L=np.linalg.norm(p1-p0); a=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); n=max(1,round(L/bay))
    with b.at((*p0,0),Rz(a)):
        X=np.linspace(0,L,n+1); E=sorted({0.,L,*[float(v) for c in cut for v in c[:2]]})
        for x0,x1 in zip(E[:-1],E[1:]):
            c=next((c for c in cut if c[0]<(x0+x1)/2<c[1]),None); lo=z0+(c[2] if c else 0)
            if z1-lo<.05: continue
            b.sheet(A([(x0,0,lo),(x0,0,z1)],[(x1,0,lo),(x1,0,z1)]),gl,None,False); solid and b.col(((x0+x1)/2,0,(lo+z1)/2),(x1-x0,.12,z1-lo))
        op=lambda x: max([c[2] for c in cut if c[0]+.02<x<c[1]-.02] or [0]); K=[x for x in X]
        b.boxes([(x,0,(z0+op(x)+z1)/2) for x in K],[(t*.6,t*1.6,z1-z0-op(x)) for x in K],m)
        for i in range(rows+1):
            z=z0+(z1-z0)*i/rows
            for x0,x1 in zip(E[:-1],E[1:]):
                c=next((c for c in cut if c[0]<(x0+x1)/2<c[1]),None)
                if c and z<z0+c[2]-.01: continue
                b.boxes([((x0+x1)/2,0,min(max(z,z0+.05),z1-.05))],[(x1-x0,t*1.3,t)],m)
def gates(b,q,p,a,n):
    """a row of n ticket gates across y, walked through along a; the first one is wide"""
    with b.at(p,Rz(a)):
        W_=[1.0]+[.66]*(n-1); T=sum(W_)+.24*(n+1); y=-T/2; Y=[]
        for i in range(n+1): Y.append(y+.12); y+=.24+(W_[i] if i<n else 0)
        P=rr(1.7,.22,.10,4); 
        for y in Y: b.prism(P+A(0,y),0,.98,W2 if q else 'PLAIN_dfe4e6_.3_.1',top=DK); q==0 and (b.prism(rr(1.5,.12,.05,3,(0,y)),.98,1.0,STL),b.boxes([(sx*.52,y,1.006) for sx in(1,-1)],[(.22,.13,.02)],'EMIT_9fe2ff_2'),b.boxes([(0,y+s*.111,.86) for s in(1,-1)],[(1.3,.006,.03)],CYA)); b.col((0,y,.5),(1.7,.22,1.))
        for i in range(n): fx(b,'gate',(0,(Y[i]+Y[i+1])/2,0),0.,float(W_[i]))
        return T
def kiosk(b,q,p,a,k='tick'):
    """a machine with a sloping screen"""
    with b.at(p,Rz(a)):
        b.boxes([(-.12,0,.98)],[(.36,.84,1.92)],W2,bev=.05); b.boxes([(-.12,0,.05)],[(.44,.90,.10)],DK,bev=.02)
        if q==0: b.boxes([(.075,0,1.36)],[(.03,.70,.92)],DK,bev=.012); fx(b,'scr',(.094,0,1.42),0.,k,.60,.70); b.boxes([(.09,0,.72)],[(.10,.60,.20)],DK,bev=.02); b.boxes([(.13,0,.72)],[(.03,.5,.10)],'EMIT_9fe2ff_1.5'); b.boxes([(.08,0,1.88)],[(.02,.5,.04)],CYA)
        b.col((-.1,0,.98),(.42,.88,1.95)); fx(b,'use',(.7,0,0),pi,k)
def vend(b,q,p,a,c='PLAIN_1d5c78_.4_.1'):
    """a cabinet of cold things behind glass"""
    with b.at(p,Rz(a)):
        b.boxes([(0,0,1.02)],[(.80,1.24,1.96)],c,bev=.04); 
        if q==0:
            b.boxes([(.36,-.14,1.22)],[(.10,.86,1.36)],DK); b.boxes([(.40,.47,1.2)],[(.03,.20,.62)],DK,bev=.01); fx(b,'scr',(.42,.47,1.30),0.,'vend',.16,.30); r=b.r; C=['PLAIN_b8452f_.4','PLAIN_d6a53a_.4','PLAIN_3f7f5a_.4','PLAIN_3a6fa8_.4','PLAIN_d8d6cf_.4','PLAIN_7a4a86_.4']
            for i in range(5):
                b.boxes([(.41,-.14,.66+i*.26)],[(.08,.82,.012)],STL)
                for j in range(8): b.lathe([(.034,0),(.034,.13),(.014,.165),(.014,.185),(0,.185)],C[int(r.integers(6))],7,(.42,-.50+j*.103,.668+i*.26))
            b.boxes([(.47,-.14,1.22)],[(.008,.88,1.38)],GL); b.boxes([(.41,-.14,.40)],[(.03,.62,.18)],RUB,bev=.02); b.boxes([(.41,-.14,1.93)],[(.02,.8,.05)],WHT)
        b.col((0,0,1.),(.84,1.28,2.)); fx(b,'use',(.95,0,0),pi,'vend')
# ------------------------------------------------ boards and signs
def board(b,q,p,a,w,h,k,rods=1.2,two=True,arg_=''):
    """a screen that hangs from above, read from both sides"""
    with b.at(p,Rz(a)):
        b.boxes([(0,0,0)],[(.12,w+.10,h+.10)],DK,bev=.02); 
        if rods and q==0: b.rods([(0,s*w*.36,h/2+.04) for s in(1,-1)],[(0,s*w*.36,h/2+rods) for s in(1,-1)],.018,STL,6)
        fx(b,'scr',(.068,0,0),0.,k,float(w),float(h),arg_); two and fx(b,'scr',(-.068,0,0),pi,k,float(w),float(h),arg_)
def plate(b,q,p,a,w,h,k,arg_='',m=DK):
    """a screen or sign on a wall"""
    with b.at(p,Rz(a)): b.boxes([(-.03,0,0)],[(.06,w+.06,h+.06)],m,bev=.015); fx(b,'scr',(.006,0,0),0.,k,float(w),float(h),arg_)
# ------------------------------------------------ things to sit on, to stand behind
def seats(b,q,p,a,n=4,c=TEA,c2=OCH):
    """a row of moulded seats on a beam, facing a"""
    with b.at(p,Rz(a)):
        L=n*.60; b.boxes([(0,0,.34)],[(.09,L,.07)],STL,bev=.01); b.boxes([(0,s*L*.36,.17) for s in(1,-1)],[(.34,.07,.34)],STL,bev=.02)
        for i in range(n):
            y=(i-(n-1)/2)*.60; m=c2 if (i*7+n)%5==0 else c
            if q==0:
                P=A((.24,.385),(.22,.44),(.0,.43),(-.17,.42),(-.225,.47),(-.27,.66),(-.31,.86),(-.33,.885)); Q=P+A(-.02,-.028); O=A((0,y-.25,0),(0,y+.25,0)); N=np.tile(A(1,0,0),(2,1)); H=np.tile(A(0,0,1),(2,1)); b.sweep(P,O,N,H,m,round_=True,to=(.6,y,1.7)); b.sweep(Q[::-1],O,N,H,LIN,round_=True,away=(.6,y,1.7))
                for yy,f in((y-.25,False),(y+.25,True)): b.sheet(np.stack([np.column_stack([P[:,0],np.full(8,yy),P[:,1]]),np.column_stack([Q[:,0],np.full(8,yy),Q[:,1]])],0),LIN,None,False,away=(0,y,.6))
            else: b.boxes([(0,y,.42),(-.27,y,.66)],[(.46,.5,.05),(.06,.5,.44)],m)
            fx(b,'seat',(-.02,y,.44),0.)
        b.col((-.03,0,.23),(.46,L,.46)); b.col((-.28,0,.6),(.10,L,.6))
def desk(b,q,p,a,L=5.,m=WD,top=STO,curve=0.):
    """a counter one stands at; the staff side is behind (-x)"""
    with b.at(p,Rz(a)):
        b.boxes([(-.30,0,.52)],[(.56,L,1.04)],m,bev=.02); b.boxes([(-.24,0,1.07)],[(.78,L+.12,.06)],top,bev=.012); b.boxes([(-.86,0,.74)],[(.62,L,.05)],LIN,bev=.01); b.boxes([(-.86,s*(L/2-.03),.37) for s in(1,-1)],[(.62,.06,.74)],LIN)
        if q==0: b.boxes([(.0,0,.12)],[(.03,L-.1,.05)],WRM); b.boxes([(-.012,y,.55) for y in np.arange(-L/2+.6,L/2,.6)],[(.012,.012,.92)],DK)
        b.col((-.55,0,.55),(1.1,L+.1,1.1))
def table(b,q,p,r=.42,h=.74,m=WD,sq=False):
    with b.at(p):
        if sq: b.boxes([(0,0,h-.02)],[(r*2,r*2,.04)],m,bev=.012)
        else: b.lathe([(r-.01,h-.035),(r,h-.025),(r,h-.005),(r-.01,h),(0,h)],m,20 if q==0 else 8); b.disc((0,0,h-.036),r-.01,m,20 if q==0 else 8,Rx(pi))
        b.rod((0,0,.02),(0,0,h-.03),.032,DK,8); b.lathe([(.24,0),(.24,.012),(.05,.03)],DK,16 if q==0 else 6); b.col((0,0,h/2),(r*1.5,r*1.5,h))
def chair(b,q,p,a,m=WD,c=TEA):
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.45)],[(.42,.42,.05)],c,bev=.02); T=np.linspace(-.9,.9,6); b.rods([(-.20+.05*abs(t)*0-.02*math.cos(t),.21*math.sin(t)/math.sin(.9),.72) for t in T[:-1]],[(-.20-.02*math.cos(t),.21*math.sin(t)/math.sin(.9),.72) for t in T[1:]],.022 if q==0 else .03,m,6)
        b.boxes([(-.225,0,.74)],[(.03,.40,.18)],m,bev=.012); b.rods([(sx*.18,sy*.18,.43) for sx in(1,-1) for sy in(1,-1)]+[(-.20,s*.17,.44) for s in(1,-1)],[(sx*.22,sy*.21,0) for sx in(1,-1) for sy in(1,-1)]+[(-.225,s*.17,.72) for s in(1,-1)],.014,m if q==0 else DK,6); fx(b,'seat',(.02,0,.47),0.); b.col((0,0,.3),(.42,.42,.6))
def palms(b,q,p,r=.7,h=.6,k=3,s=.55):
    """a round tub with a small tree in it"""
    with b.at(p): 
        b.lathe([(r*.80,0),(r,h),(r-.05,h),(r-.07,h-.08),(0,h-.08)],W2,24 if q==0 else 8,mats=[W2,W2,W2,LW]); c=tp(b,(0,0,h-.08)); b.col((0,0,h/2),(r*1.7,r*1.7,h)); tree(c[0],c[1],c[2],k,s); [tree(c[0]+r*.45*math.cos(t),c[1]+r*.45*math.sin(t),c[2],4,.55) for t in(.5,2.6,4.7)]
def bulb(b,p): c=tp(b,p); FX.setdefault('bulb',[]).append([round(float(x),2) for x in c]+[0])
def npc(b,p,a,role): fx(b,'npc',p,a,role)
def wayl(b,q,P0,P1,z,m=YEL):
    """the ribbed line in the floor that a stick can follow"""
    p,r=A(*P0),A(*P1); L=np.linalg.norm(r-p); t=math.atan2(r[1]-p[1],r[0]-p[0]); b.boxes([(*((p+r)/2),z+.004)],[(L,.30,.008)],m,R=[Rz(t)]); q==0 and b.boxes([(*((p+r)/2+turn(A([0,o]),t)[0]),z+.010) for o in(-.09,0,.09)],[(L,.03,.006)],m,R=[Rz(t)])
def save(name,book): json.dump(book,open(os.path.join(os.path.dirname(__file__),f'../../../src/helion/{name}.json'),'w'),separators=(',',':'))
