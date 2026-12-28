"""The train of the Aurelia Maglev, our own design: two car kinds (NOSE, MID), door leaf (LEAF), the bellows between cars (BELL). x forwards, floor at z 0; the top of the guide beam lies 1.19 m under the floor.
train.py [shot VIEW] -> raw/hel_train.glb"""
from hf import *
reset(); OUT=[]
HL=11.3; DX=(-5.65,5.65); DW=.78; BOD='PLAIN_e4e8ea_.24_.12'; BLU='PLAIN_1f6fa8_.28_.25'; BLK='PLAIN_14181b_.35_.3'; LIN='PLAIN_e6e3dc_.5'; WDN='MEGA_9a7350_.45_0_o'; FLO='PLAIN_474e52_.82'; SEAT='PLAIN_1d5c78_.85'; SEA2='PLAIN_c98b3a_.85'; TNT='GLASS_dark'; STL='PLAIN_c9ced1_.22_.95'; RUB='PLAIN_22262a_.9'
Zs=A(-1.0,-.86,-.55,0,.85,1.5,2.06,2.35,2.6,2.8,2.92,2.97); Ys=A(1.16,1.40,1.53,1.585,1.60,1.565,1.49,1.38,1.17,.84,.45,0)
yo=lambda z: np.interp(z,Zs,Ys)
YI=1.47; ZC=2.44
def side(b,s,x0,x1,z0,z1,m,n=5,inn=False,uv=None):
    """a piece of the side wall, outside (or the lining inside); s +1 left, -1 right"""
    z=np.linspace(z0,z1,n); y=np.full(n,YI) if inn else yo(z); P=np.stack([np.column_stack([np.full(n,x0),s*y,z]),np.column_stack([np.full(n,x1),s*y,z])],0); b.sheet(P,m,None,True,**({'to':((x0+x1)/2,0,1)} if inn else {'away':((x0+x1)/2,0,1)}))
def reveal(b,s,x0,x1,z0,z1,m):
    """the thickness of the wall round an opening"""
    z=np.linspace(z0,z1,5); 
    mid=((x0+x1)/2,s*1.53,(z0+z1)/2)
    for x,f in((x0,s>0),(x1,s<0)): b.sheet(np.stack([np.column_stack([np.full(5,x),s*yo(z),z]),np.column_stack([np.full(5,x),np.full(5,s*YI),z])],0),m,None,True,to=mid)
    for zz,f in((z0,s<0),(z1,s>0)): b.sheet(A([(x0,s*yo(zz),zz),(x0,s*YI,zz)],[(x1,s*yo(zz),zz),(x1,s*YI,zz)]),m,None,False,to=mid)
def pane(b,s,x0,x1,z0,z1,m=TNT,t=.03):
    z=np.linspace(z0,z1,5); y=yo(z)-t; b.sheet(np.stack([np.column_stack([np.full(5,x0),s*y,z]),np.column_stack([np.full(5,x1),s*y,z])],0),m,None,True,away=((x0+x1)/2,0,1))
def seat(b,x,y,a,c=SEAT,n=1):
    """n seats side by side, looking along +x turned by a"""
    with b.at((x,y,0),Rz(a)):
        for i in range(n):
            Y=(i-(n-1)/2)*.50; t=np.linspace(0,1,9); P=np.array([(.22,.40),(.20,.445),(.0,.44),(-.18,.43),(-.235,.47),(-.275,.70),(-.31,.98),(-.33,1.12),(-.37,1.13)]); Q=np.array([(-.39,1.12),(-.355,.95),(-.32,.68),(-.29,.44),(-.22,.37),(.0,.375),(.17,.385),(.22,.40)])
            O=np.array([[0,Y-.235,0],[0,Y+.235,0.]]); b.sweep(P,O,np.tile(A(1,0,0),(2,1)),np.tile(A(0,0,1),(2,1)),c,round_=True,to=(.7,Y,1.8)); b.sweep(Q,O,np.tile(A(1,0,0),(2,1)),np.tile(A(0,0,1),(2,1)),LIN,round_=True,away=(.7,Y,1.8))
            al=np.vstack([P,Q[1:-1]]); 
            for yy,f in((Y-.235,0),(Y+.235,1)): k=len(P)-1; b.sheet(np.stack([np.column_stack([P[:8,0],np.full(8,yy),P[:8,1]]),np.column_stack([np.interp(np.linspace(0,1,8),np.linspace(0,1,8),Q[::-1][:8,0]),np.full(8,yy),Q[::-1][:8,1]])],0),LIN,None,False,away=(0,Y,.7))
        w=n*.5; b.boxes([(-.06,0,.20)],[(.10,w*.5,.38)],STL,bev=.02); b.boxes([(-.06,0,.38)],[(.34,w-.06,.05)],BLK,bev=.015); b.cols.append(('box',(x-.02*math.cos(a),y-.02*math.sin(a),.22),(.44,w-.02,.46),a)); b.cols.append(('box',(x-.30*math.cos(a),y-.30*math.sin(a),.62),(.10,w-.02,1.02),a))
def pole(b,x,y,z1=2.40): b.rod((x,y,0),(x,y,z1),.019,STL,10); b.lathe([(.045,0),(.045,.012),(.02,.03)],STL,12,(x,y,0)); b.cols.append(('box',(x,y,1.2),(.05,.05,2.4),0))
def car(kind,q):
    nose=kind=='NOSE'; b=Big(f'{kind}_{q}',3 if nose else 4); xe=6.72 if nose else HL-.22; x0=-HL+.22
    wins=[(-9.72,-6.86),(-4.42,-1.56),(-1.44,1.44),(1.56,4.42)]+([] if nose else [(6.86,9.72)]); Wz=(.86,1.98)
    for s in(1,-1):
        cuts=sorted([(d-DW,d+DW,-.02,2.06) for d in DX]+[(u,v,*Wz) for u,v in wins]); X=x0
        for u,v,z0,z1 in cuts:
            if u>X: side(b,s,X,u,-.86,2.06,BOD,8 if q==0 else 4); 
            side(b,s,u,v,-.86,z0,BOD,5 if q==0 else 3); z1<2.05 and side(b,s,u,v,z1,2.06,BOD,2); X=v
            if q<2: reveal(b,s,u,v,max(z0,0.),z1,BLK)
            if z0>.1: pane(b,s,u,v,z0,z1)
        side(b,s,X,xe,-.86,2.06,BOD,8 if q==0 else 4)
        if q<2: # the blue band, the seams, the running lamps
            for u,v in((x0,DX[0]-DW-.02),(DX[0]+DW+.02,DX[1]-DW-.02),(DX[1]+DW+.02,xe)):
                if v-u<.05: continue
                for z0,z1,m in((.46,.62,BLU),(.655,.675,CYA)): z=np.linspace(z0,z1,3); b.sheet(np.stack([np.column_stack([np.full(3,u),s*(yo(z)+.004),z]),np.column_stack([np.full(3,v),s*(yo(z)+.004),z])],0),m,None,True,away=((u+v)/2,0,1))
        if q==0:
            for x in(-9.95,-6.72,-1.5,1.5,4.57,6.71)+(() if nose else (9.86,)): z=np.linspace(-.8,2.3,9); b.sheet(np.stack([np.column_stack([np.full(9,x-.006),s*(yo(z)+.0025),z]),np.column_stack([np.full(9,x+.006),s*(yo(z)+.0025),z])],0),BLK,None,True,away=(0,0,1))
            b.boxes([(x,s*1.50,-.40) for x in(-8.3,-2.4,2.4)]+([] if nose else [(8.3,s*1.50,-.40)]),[(1.5,.10,.50)],W2,bev=.02); b.boxes([(x+dx,s*1.555,-.40) for x in(-8.3,2.4) for dx in np.linspace(-.6,.6,13)],[(.03,.02,.40)],BLK)
            b.boxes([(d,s*(yo(2.2)+.012),2.20) for d in DX],[(.9,.02,.10)],CYA,R=[Rx(s*.16)]); b.boxes([(d+sx*1.02,s*(yo(1.2)+.01),1.25) for d in DX for sx in(1,)],[(.10,.03,.18)],BLK,bev=.01); b.boxes([(d+1.02,s*(yo(1.2)+.026),1.27) for d in DX],[(.05,.01,.05)],'EMIT_7dffb0_3')
            b.boxes([(d,s*1.63,-.045) for d in DX],[(1.56,.10,.05)],STL,bev=.01)
            quad(b,(-3.45,s*1.602,.78),s*pi/2,.9,.12,'SCR_helnum')
    # roof, belly
    z=Zs[6:]; y=Ys[6:]; pr=[(yy,zz) for yy,zz in zip(y,z)]; pr=pr+[(-a,c) for a,c in pr[::-1][1:]]; P=A(*[[(x,p[0],p[1]) for p in pr] for x in(x0,xe)]); b.sheet(P,BOD,None,True,away=(0,0,1))
    b.sheet(A(*[[(x,p[0],p[1]) for p in((-1.40,-.86),(-1.16,-1.0),(1.16,-1.0),(1.40,-.86))] for x in(x0,xe)]),BLK,None,False,away=(0,0,1))
    if q<2:
        b.boxes([(-3.4,0,3.0),(3.0,0,3.0)],[(4.6,1.5,.16)],W2,bev=.06); b.boxes([(x,0,3.09) for x in np.linspace(-5.2,-1.6,13 if q==0 else 5)]+[(x,0,3.09) for x in np.linspace(1.2,4.8,13 if q==0 else 5)],[(.10,1.2,.02)],BLK)
        # magnets that hold the beam between them without touching it
        for x in((-8.2,-2.8,2.8) if nose else (-8.2,-2.8,2.8,8.2)):
            for s in(1,-1): b.boxes([(x,s*1.06,-1.32)],[(2.9,.26,.62)],BLK,bev=.03); b.boxes([(x,s*.915,-1.32)],[(2.7,.03,.34)],'PLAIN_a86b3c_.35_.9'); q==0 and b.boxes([(x+dx,s*1.205,-1.32) for dx in np.linspace(-1.2,1.2,7)],[(.06,.05,.50)],STL)
            b.boxes([(x,0,-1.06)],[(2.7,1.1,.06)],'PLAIN_a86b3c_.35_.9')
        for s in(1,-1): b.boxes([((x0+xe)/2-.2,s*1.20,-1.05)],[(xe-x0-1.2,.05,.03)],CYA)
    # ends
    def bulk(x,f):
        """the end wall with the way through"""
        O=[(1.16,-1.),(1.40,-.86),(1.53,-.55),(1.585,0),(1.6,.85),(1.565,1.5),(1.49,2.06),(1.38,2.35),(1.17,2.6),(.84,2.8),(.45,2.92),(0,2.97)]; I=[(.66,-.02),(.66,-.02),(.66,-.02),(.66,0),(.66,.85),(.66,1.5),(.66,2.06),(.62,2.12),(.5,2.14),(.3,2.14),(.1,2.14),(0,2.14)]
        for s in(1,-1): b.sheet(A([(x,s*p[0],p[1]) for p in O],[(x,s*p[0],p[1]) for p in I]),BLK if q else BOD,None,False,away=(0,0,1)); 
        b.add([(x,-1.16,-1),(x,1.16,-1),(x,.66,-.02),(x,-.66,-.02)][::1 if not f else -1],[[0,1,2,3]],[(0,0),(2,0),(1.5,1),(.5,1)],BLK)
        xi=x+(.22 if not f else -.22) # lining of the end, inside
        for s in(1,-1): b.sheet(A([(xi,s*YI,0),(xi,s*YI,2.44)],[(xi,s*.66,0),(xi,s*.66,2.44)]),WDN,None,False,to=(0,0,1))
        b.add([(xi,-.66,2.10),(xi,.66,2.10),(xi,.66,2.44),(xi,-.66,2.44)][::-1 if not f else 1],[[0,1,2,3]],[(0,0),(1.3,0),(1.3,.3),(0,.3)],WDN)
        Q=[(.66,0),(.66,2.10),(-.66,2.10),(-.66,0)]; b.sheet(A([(x,*p) for p in Q],[(xi,*p) for p in Q]),STL,None,False,to=((x+xi)/2,0,1))
    bulk(x0,False); 
    if not nose: bulk(xe,True)
    if nose: nosecone(b,q,xe)
    if q==2: 
        [pane(b,s,d-DW,d+DW,0,2.06,BLK,.02) for s in(1,-1) for d in DX]; b.boxes([(0,0,1.0)],[(18,2.6,.1)],LIN); return b
    # inside: floor, lining, ceiling
    xf=xe if not nose else 9.0; b.poly([(x0+.2,-YI,0),(xe,-YI,0),(xe,YI,0),(x0+.2,YI,0)],FLO); X0=x0+.22
    if q==0: b.boxes([(d,s*1.30,.004) for d in DX for s in(1,-1)],[(1.5,.34,.008)],'PLAIN_d8a531_.7'); b.boxes([((X0+xe)/2,0,.003)],[(xe-X0-.2,.62,.006)],'PLAIN_59626a_.85')
    for s in(1,-1):
        X=X0
        for u,v,z0,z1 in sorted([(d-DW,d+DW,0,2.06) for d in DX]+[(u,v,*Wz) for u,v in wins]):
            if u>X: side(b,s,X,u,0,2.06,LIN,2,True)
            if z0>.1: side(b,s,u,v,0,z0,WDN,2,True); side(b,s,u,v,z1,2.06,LIN,2,True)
            X=v
        side(b,s,X,xe,0,2.06,LIN,2,True)
        C=[(YI,2.06),(YI-.03,2.20),(YI-.20,2.36),(YI-.42,ZC)]; b.sheet(A(*[[(x,s*p[0],p[1]) for p in C] for x in(X0,xe)]),LIN,None,True,to=(0,0,1))
        b.boxes([((X0+xe)/2,s*(YI-.52),ZC-.012)],[(xe-X0-.1,.10,.02)],WRM); b.boxes([((X0+xe)/2,s*(YI-.012),2.09)],[(xe-X0-.1,.02,.012)],CYA)
    b.sheet(A(*[[(x,p,ZC) for p in(-1.05,-.36,.36,1.05)] for x in(X0,xe)]),LIN,None,False,to=(0,0,1)); b.boxes([(x,0,ZC-.02) for x in np.arange(X0+.9,xe-.6,1.8)],[(1.5,.46,.03)],W2,bev=.01); b.boxes([(x+dx,0,ZC-.038) for x in np.arange(X0+.9,xe-.6,1.8) for dx in np.linspace(-.6,.6,9 if q==0 else 1)],[(.05,.36,.01)],BLK)
    if q==1: return b
    # displays over the doors, hand rails, loops, poles
    for d in DX:
        for s in(1,-1):
            quad(b,(d,s*(YI-.124),2.22),-s*pi/2,2.1,.283,'SCR_helline',.555); b.boxes([(d,s*(YI-.028),2.10)],[(2.2,.06,.03)],BLK)
            for sx in(-1,1): b.rod((d+sx*.90,s*(YI-.10),.55),(d+sx*.90,s*(YI-.10),1.95),.016,STL,8); b.boxes([(d+sx*.90,s*(YI-.05),z) for z in(.6,1.9)],[(.03,.10,.03)],STL)
            b.boxes([(d+.93,s*(YI-.012),1.18)],[(.12,.03,.26)],W2,bev=.01); b.boxes([(d+.93,s*(YI-.03),1.23)],[(.06,.012,.06)],'EMIT_7dffb0_2'); b.boxes([(d+.93,s*(YI-.03),1.12)],[(.06,.012,.06)],'EMIT_ff5a3c_2')
        pole(b,d,0); 
    for s in(1,-1):
        b.rod((X0+.2,s*.98,2.02),(xe-.2,s*.98,2.02),.016,STL,8); b.rods([(x,s*.98,2.02) for x in np.arange(X0+.6,xe-.3,2.2)],[(x,s*1.10,2.42) for x in np.arange(X0+.6,xe-.3,2.2)],.012,STL,6)
        xs=[x for x in np.arange(X0+.9,xe-.4,.62) if min(abs(x-DX[0]),abs(x-DX[1]))>.3]; b.rods([(x,s*.98,2.02) for x in xs],[(x,s*.98,1.80) for x in xs],.008,RUB,5)
        for x in xs: b.lathe([(.062,-.008),(.072,0),(.062,.008),(.052,0),(.062,-.008)],W,16,(x,s*.98,1.735),Ry(pi/2))
    # seats: benches along the walls in the middle, pairs across at the ends
    for s in(1,-1):
        for x in(-3.55,-3.05,-2.55,2.55,3.05,3.55): seat(b,x,s*1.10,-s*pi/2,SEAT if abs(x)!=3.05 else SEA2)
        for x in(-1.0,1.0): seat(b,x,s*.94,0 if x<0 else pi,SEAT,2)
        b.boxes([(0,s*1.20,.72)],[(.62,.50,.035)],WDN,bev=.012); b.boxes([(0,s*1.40,.36)],[(.08,.10,.70)],STL)
        for x in(-4.25,4.25): b.boxes([(x,s*1.10,.70)],[(.03,.66,1.4)],'GLASS_clear'); b.rod((x,s*.76,0),(x,s*.76,2.02),.018,STL,8); b.boxes([(x,s*1.10,.05)],[(.04,.68,.1)],W2); b.cols.append(('box',(x,s*1.10,.75),(.05,.70,1.5),0))
        for x in(-1.72,1.72): pole(b,x,s*.62)
    if True: # behind the first door: place for a wheelchair and for luggage
        seat(b,-9.55,1.0,0,SEA2,2) ; b.boxes([(-9.0,-1.38,.95)],[(1.9,.10,.28)],BLK,bev=.03); b.rod((-9.9,-1.28,.95),(-8.1,-1.28,.95),.02,STL,8); quad(b,(-8.4,-YI+.006,1.44),pi/2,.40,.40,'SCR_helchair')
        b.boxes([(-7.5,1.15,z) for z in(.34,.98,1.62)],[(1.0,.58,.03)],STL); b.rods([(-7.98,y,0) for y in(.88,1.42)]+[(-7.02,y,0) for y in(.88,1.42)],[(-7.98,y,2.0) for y in(.88,1.42)]+[(-7.02,y,2.0) for y in(.88,1.42)],.018,STL,8); b.boxes([(-7.71,1.15,.535)],[(.40,.44,.36)],'PLAIN_7d2f2a_.55',bev=.05); b.boxes([(-7.26,1.13,.52)],[(.30,.46,.33)],'PLAIN_31465a_.55',bev=.05); b.boxes([(-7.60,1.15,1.135)],[(.56,.38,.28)],'PLAIN_b79a62_.7',bev=.07); b.boxes([(-7.71+d,1.15,.535) for d in(-.10,.10)],[(.02,.45,.37)],BLK); b.rods([(-7.71-.08,.915,.55),(-7.26-.07,.885,.55)],[(-7.71+.08,.915,.55),(-7.26+.07,.885,.55)],.012,BLK,6); b.cols.append(('box',(-7.5,1.15,1.),(1.,.6,2.),0))
    b.boxes([(-10.86+.13,.98,1.5)],[(.06,.36,.52)],W2,bev=.015); b.boxes([(-10.86+.165,.98,1.62)],[(.015,.24,.14)],'EMIT_ffb14a_2'); b.lathe([(.035,0),(.03,.02),(0,.022)],'EMIT_ff5a3c_2',12,(-10.86+.165,.98,1.42),Ry(pi/2)); b.lathe([(.075,0),(.075,.42),(.05,.50),(.02,.55),(0,.55)],'PLAIN_b5231c_.35',14,(-10.60,-1.20,.10)); b.boxes([(-10.60,-1.20,.05)],[(.2,.2,.1)],BLK)
    if nose:
        for y in(-.78,.78): seat(b,8.55,y,0,SEA2)
        b.cols.append(('box',(9.9,0,.5),(.6,2.6,1.0),0))
    else:
        for y in(-1.0,1.0): seat(b,9.55,y,pi,SEAT if y>0 else SEA2,2)
        for x in(8.2,): seat(b,x,-1.0,0,SEAT,2)
    return b
def nosecone(b,q,xe):
    """every seam of the nose is an edge of the mesh: strips run from t 0 (saloon) to 1 (tip), s 0 is the crown and 1 the keel"""
    n=(34,14,7)[q]; LN=HL+3.3-xe; I1=np.linspace(0,1,len(Zs)); T0,T1=.07,.87
    def S(t,s,sg=1,off=0.):
        t,s=np.broadcast_arrays(np.asarray(t,float),np.asarray(s,float)); z=np.interp(1-s,I1,Zs); y=np.interp(1-s,I1,Ys); w=np.sqrt(np.maximum(1-t**2.5,0)); zc=.10; X=xe+LN*np.sin(t*pi/2)**.92
        Z=np.where(z>zc,zc+(z-zc)*np.maximum(1-t**2,0)**.62,zc+(z-zc)*(1-.55*t**2.6)*np.sqrt(np.maximum(1-t**5,0))); Y=y*w
        if off: # the lining: at the saloon it has the saloon's own outline
            k=np.clip(t/.16,0,1); k=k*k*(3-2*k); yl=np.minimum(y,YI); zl=np.minimum(z,np.interp(yl,[0,1.05,1.27,1.44,1.47],[2.44,2.44,2.36,2.20,2.06])); r=np.maximum(np.hypot(Y,Z-zc),.2); Y,Z,X=yl+(Y*(1-off/r)-yl)*k,zl+(zc+(Z-zc)*(1-off/r)-zl)*k,X-off*t*1.4
        return np.stack([X,sg*Y,Z],-1)
    edge=lambda t,a,b_,g,p=2.7: g*np.maximum(1-np.abs((2*t-a-b_)/(b_-a))**p,0)**(1/p)
    def strip(f0,f1,k,m,t0=0.,t1=1.,off=0.,nn=None):
        """from s=f0(t) to s=f1(t), k faces wide, both sides"""
        c=np.linspace(0,1,(nn or n)); t=t0+(t1-t0)*(.5-.5*np.cos(c*pi)*(1 if t0>0 or t1<1 else 1)); 
        for sg in(1,-1):
            a=np.linspace(0,1,k+1)[None]; s=f0(t)[:,None]*(1-a)+f1(t)[:,None]*a; P=S(t[:,None],s,sg,off); u=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P[:,0],axis=0),axis=1))]); b.sheet(P,m,np.stack(np.broadcast_arrays((u if u[-1]>1 else t*LN)[:,None],(s*4.4)),-1),True,**({'to':(xe+1.2,0,1.1)} if off else {'away':(xe+LN*.4,0,.5)}))
    G=lambda t: edge(t,T0,T1,.60); Rm=lambda t: edge(t,T0-.035,T1+.03,.635); k_=lambda c: (lambda t: np.full_like(t,c)); K=(8,5,3)[q]
    strip(k_(0.),G,K,TNT,T0,T1); strip(G,Rm,2 if q==0 else 1,BLK,T0,T1); 
    for a,c in((T0-.035,T0),(T1,T1+.03)): strip(k_(0.),Rm,4 if q<2 else 2,BLK,a,c,nn=4)
    strip(k_(0.),k_(.640),K+2 if q==0 else K,BOD,0.,T0-.035,nn=4); strip(k_(0.),k_(.640),K,BOD,T1+.03,1.,nn=5); strip(Rm,k_(.640),(10,5,3)[q],BOD,T0-.035,T1+.03)
    zs=lambda z: 1-np.interp(z,Zs,I1); s0,s1=zs(.62),zs(.46); strip(k_(.640),k_(s0),1,BOD); strip(k_(s0),k_(s1),1,BLU); strip(k_(s1),k_(zs(-.86)),K,BOD); strip(k_(zs(-.86)),k_(1.),1,BLK)
    b.sheet(A([(xe,-1.40,-.86),(xe,-1.16,-1.),(xe,1.16,-1.),(xe,1.40,-.86)],[(xe+LN*.55,-1.2,-.80),(xe+LN*.55,-1.,-.93),(xe+LN*.55,1.,-.93),(xe+LN*.55,1.2,-.80)]),BLK,None,False,away=(xe+1,0,1))
    tt=np.linspace(0,1,13); b.sheet(np.stack([S(tt,k_(1.)(tt),-1),S(tt,k_(1.)(tt),1)],1),BLK,None,True,away=(xe+1,0,1))
    if q<2: # lamps: a thin line below the visor that runs round the nose, two headlights
        for sg in(1,-1):
            t=np.linspace(.16,.985,26 if q==0 else 12); P=S(t,.642,sg)+A(.006,sg*.010,0); b.rods(P[:-1],P[1:],.013,WHT,6)
            t=np.linspace(.80,.95,9); P0,P1=S(t,.70+(t-.8)*.10,sg),S(t,.755-(t-.8)*.10,sg); o=A(.012,sg*.012,0); b.sheet(np.stack([P0+o,P1+o],1),WHT,None,True,away=(xe+1,0,.3)); P0,P1=S(t,.692,sg),S(t,.765,sg); o=A(.006,sg*.006,0); b.sheet(np.stack([P0+o,P1+o],1),BLK,None,True,away=(xe+1,0,.3))
    if q==0: # inside of the nose: floor, sill, lining round the glass
        Bt=lambda t: np.full_like(t,zs(.76))
        strip(k_(0.),Bt,24,LIN,0.,T0-.035,.05,7); strip(Rm,Bt,24,LIN,T0-.035,T1+.03,.05,60); strip(G,Rm,5,BLK,T0,T1,.05,60); strip(k_(0.),Rm,12,BLK,T0-.035,T0,.05,9); strip(k_(0.),Rm,8,BLK,T1,T1+.03,.05,6); strip(k_(0.),Bt,8,LIN,T1+.03,.99,.05,5)
        t=T0+(T1-T0)*(.5-.5*np.cos(np.linspace(0,1,60)*pi))
        for sg in(1,-1): b.sheet(np.stack([S(t,G(t),sg),S(t,G(t),sg,.05)],1),BLK,None,True,to=(xe+LN*.4,0,2.2))
        t2=np.linspace(0,.84,12); xw=xe+LN*np.sin(t2*pi/2)**.92; w2=np.sqrt(np.maximum(1-t2**2.5,0))*1.45; b.sheet(np.stack([np.column_stack([xw,-w2,t2*0]),np.column_stack([xw,w2,t2*0])],1),FLO,None,False,to=(xe+1,0,1))
        for sg in(1,-1):
            h=.80-.22*t2; b.sheet(np.stack([np.column_stack([xw,sg*w2,t2*0]),np.column_stack([xw,sg*w2,h])],1),WDN,None,True,to=(xe+1,0,.5)); o=S(t2,zs(.80),sg,.03); o[:,2]=h+.012; o[:,0]=xw; b.sheet(np.stack([np.column_stack([xw,sg*w2,h]),o],1),LIN,None,True,to=(xe+1,0,3))
            b.rod((xw[1],sg*(w2[1]-.07),.90),(xw[7],sg*(w2[7]-.07),.86),.018,STL,8); b.rods([(xw[k],sg*(w2[k]-.07),.89-.006*k) for k in(1,4,7)],[(xw[k],sg*(w2[k]+.02),.80-.02*k) for k in(1,4,7)],.012,STL,6); b.rods([(xw[k]+.02,sg*(w2[k]-.02),.05) for k in range(1,9)],[(xw[k+1]-.02,sg*(w2[k+1]-.02),.05) for k in range(1,9)],.010,WRM,5)
        b.add([(xw[-1],-w2[-1],0),(xw[-1],w2[-1],0),(xw[-1],w2[-1],h[-1]),(xw[-1],-w2[-1],h[-1])],[[3,2,1,0]],[(0,0),(1,0),(1,1),(0,1)],LIN); tip=S(np.linspace(.84,.99,7),zs(.80),1,.03); b.sheet(np.stack([np.column_stack([tip[:,0],-tip[:,1],np.full(7,h[-1]+.012)]),np.column_stack([tip[:,0],tip[:,1],np.full(7,h[-1]+.012)])],1),LIN,None,True,to=(xe+1,0,3))
        b.boxes([(xe+3.05,0,.78)],[(.9,1.9,.05)],WDN,bev=.02); b.boxes([(xe+3.15,s_*.80,.38) for s_ in(1,-1)],[(.5,.05,.76)],LIN,bev=.015); quad(b,(xe+2.835,0,.962),pi,.84,.305,'SCR_helrun',-.854); b.boxes([(xe+2.88,0,.93)],[(.2,.90,.05)],BLK,R=[Ry(-.72)],bev=.01)
def leaf(M=1):
    """half a door: x 0 … .775 from the middle outwards, on the left side (y+)"""
    b=Big('LEAF' if M>0 else 'LEAFM',9); z=np.linspace(0,2.04,7)
    for z0,z1,m in((0,.34,BOD),(1.92,2.04,BOD)): zz=np.linspace(z0,z1,3); b.sheet(np.stack([np.column_stack([np.full(3,M*(0.)),yo(zz)-.02,zz]),np.column_stack([np.full(3,M*(.775)),yo(zz)-.02,zz])],0),m,None,True,away=(0,0,1)); b.sheet(np.stack([np.column_stack([np.full(3,M*(0.)),yo(zz)-.075,zz]),np.column_stack([np.full(3,M*(.775)),yo(zz)-.075,zz])],0),LIN,None,True,to=(0,0,1))
    zz=np.linspace(.34,1.92,5)
    for x0,x1 in((0.,.07),(.705,.775)): b.sheet(np.stack([np.column_stack([np.full(5,M*(x0)),yo(zz)-.02,zz]),np.column_stack([np.full(5,M*(x1)),yo(zz)-.02,zz])],0),BOD,None,True,away=(0,0,1)); b.sheet(np.stack([np.column_stack([np.full(5,M*(x0)),yo(zz)-.075,zz]),np.column_stack([np.full(5,M*(x1)),yo(zz)-.075,zz])],0),LIN,None,True,to=(0,0,1))
    b.sheet(np.stack([np.column_stack([np.full(5,M*(.07)),yo(zz)-.045,zz]),np.column_stack([np.full(5,M*(.705)),yo(zz)-.045,zz])],0),TNT,None,True,away=(0,0,1))
    for x,q in((.07,.5),(.705,.3)): b.sheet(np.stack([np.column_stack([np.full(5,M*x),yo(zz)-o,zz]) for o in(.02,.075)],1),BOD,None,True,to=(M*.39,1.5,1.1))
    for z_ in(.34,1.92): b.sheet(np.stack([[(M*x,yo(z_)-o,z_) for x in(.07,.705)] for o in(.02,.075)],1),BOD,None,False,to=(M*.39,1.5,1.1))
    b.sheet(np.stack([np.column_stack([z*0-M*.012,yo(z)-.015,z]),np.column_stack([z*0-M*.012,yo(z)-.08,z])],1),RUB,None,True,away=(M*.4,1.5,1)); zb=(.46,.62); zz=np.linspace(*zb,3); b.sheet(np.stack([np.column_stack([np.full(3,M*(0.)),yo(zz)-.016,zz]),np.column_stack([np.full(3,M*(.07)),yo(zz)-.016,zz])],0),BLU,None,True,away=(0,0,1)); return b
def bell():
    """the bellows and the turntable floor between two cars: x -.35 … .35"""
    b=Big('BELL',10); Q=[(1.30,-.6),(1.42,.3),(1.40,1.6),(1.22,2.30),(.80,2.62),(0,2.70)]; Q=Q+[(-y,z) for y,z in Q[::-1][1:]]; n=9; x=np.linspace(-.36,.36,n); k=np.where(np.arange(n)%2==0,1.,.93); P=np.stack([np.array([(xx,y*kk,(z-1)*kk+1) for y,z in Q]) for xx,kk in zip(x,k)],0); b.sheet(P,RUB,None,False,away=(0,0,1))
    I=[(.70,0),(.70,2.12),(-.70,2.12),(-.70,0)]; k2=np.where(np.arange(n)%2==0,1.,1.05); P=np.stack([np.array([(xx,y*kk,min(z*kk,z+.06)) for y,z in I]) for xx,kk in zip(x,k2)],0); b.sheet(P,'PLAIN_5c6a72_.85',None,False,to=(0,0,1)); b.poly([(-.36,-.70,.002),(.36,-.70,.002),(.36,.70,.002),(-.36,.70,.002)],STL); b.lathe([(.52,.004),(.52,.008),(.50,.010),(0,.010)],'PLAIN_59626a_.85',24); return b
for kd in('NOSE','MID'):
    for q in(0,1,2):
        b=car(kd,q); col=list(b.cols); b.cols=[]; OUT.append(b.build())
        if q==0: # what one bumps into inside a car
            xe=6.72 if kd=='NOSE' else HL-.22; xF=9.6 if kd=='NOSE' else HL; col.append(('box',((-HL+xF)/2,0,-.15),(xF+HL,3.0,.30),0)); col.append(('box',((-HL+xF)/2,0,2.54),(xF+HL,3.0,.2),0))
            for s in(1,-1):
                X=-HL
                for d in DX: col.append(('box',((X+d-DW)/2,s*1.57,1.2),(d-DW-X,.2,2.6),0)); X=d+DW; col.append(('box',(d,s*1.57,2.3),(2*DW,.2,.5),0))
                col.append(('box',((X+xF)/2,s*1.57,1.2),(xF-X,.2,2.6),0))
                for x in((-HL+.22,) if kd=='NOSE' else (-HL+.22,HL-.22)): col.append(('box',(x,s*1.10,1.2),(.44,.86,2.6),0))
            if kd=='NOSE': col.append(('box',(xF+.05,0,1.2),(.2,3.,2.6),0))
            OUT.append(cmesh(kd,col))
for b in(leaf(),leaf(-1),bell()): OUT.append(b.build())
if arg('shot'):
    import mathutils
    N={o.name:o for o in OUT}
    for o in OUT: o.hide_render=o.name not in('NOSE_0','LEAF','LEAFM','BELL','MID_0')
    N['MID_0'].location.x=-22.6; N['BELL'].location.x=-11.3; L=[]
    for car_,cx in(('N',0),('M',-22.6)):
        for d in DX:
            for sx in(1,-1):
                for sy in(1,-1): o=N['LEAF' if sx*sy>0 else 'LEAFM'].copy(); bpy.context.collection.objects.link(o); o.location=(cx+d,0,0); o.rotation_euler=(0,0,0 if sy>0 else pi); L.append(o)
    N['LEAF'].hide_render=N['LEAFM'].hide_render=True; b=Big('GND'); b.boxes([(-10,0,-1.5)],[(90,1.5,.62)],W); b.poly([(-60,-30,-1.8),(40,-30,-1.8),(40,30,-1.8),(-60,30,-1.8)],PD); g=b.build()
    v=next((a[2:] for a in sys.argv if a.startswith('v=')),'a'); cullview()
    if v=='a': render(SCR+'/tr_a.jpg',(24,-15,3.2),(2,0,.7),32,(1300,620),48,sun=(50,0,35),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0)
    if v=='d': render(SCR+'/tr_d.jpg',(20.5,-3.4,1.9),(13.2,.3,.7),30,(1300,720),48,sun=(50,0,60),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0)
    if v=='b':
        light('AREA',(-2,0,2.38),60,(1,.93,.82),2.) if False else None
        render(SCR+'/tr_b.jpg',(-9.6,.1,1.62),(3,-.1,1.15),17,(1300,720),64,sun=(50,0,35),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.2)
    if v=='c': render(SCR+'/tr_c.jpg',(5.2,.2,1.62),(11,0,1.1),17,(1300,720),64,sun=(50,0,35),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.2)
else: bake_ao([o for o in OUT if o.name[-2:] in('_0','_1') or o.name in('LEAF','LEAFM','BELL')],32,2.5); export('hel_train',OUT)
