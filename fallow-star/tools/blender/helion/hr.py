"""WHAT MAKES A BIG ROOM A GOOD ONE: rafts of slats under the ceiling, air ducts, walls with something on them, frames full of plants, felt between the desks, coffers, pilasters. To be imported after hp"""
from hp import *
FLT=['PLAIN_3f6b66_.95','PLAIN_b98a3c_.95','PLAIN_54607a_.95','PLAIN_8f5148_.95','PLAIN_6d7a52_.95']; PEW='PLAIN_c3c9cb_.38_.85'; MOS=['PLAIN_4f6a35_.95','PLAIN_61803d_.95','PLAIN_3d5a33_.95','PLAIN_7b8f4c_.95']
def raft(b,q,c,w,l,z,top,m=WLT,lit=WHT,step=.34):
    """a cloud of slats that hangs under the ceiling (top), with lines of light between them"""
    if q==2: return
    n=max(4,round(w/(step if q==0 else step*2.4))); X=np.linspace(-w/2,w/2,n); x,y=c; b.boxes([(x+u,y,z) for u in X],[(.045 if q==0 else .12,l,.17)],m,bev=.006 if q==0 else 0)
    if q: return
    b.boxes([(x,y+v*l,z+.115) for v in(-.38,0,.38)],[(w+.06,.06,.06)],DK); k=(X[1:]+X[:-1])/2; b.boxes([(x+u,y,z-.03) for u in k[1::4]],[(.09,l-.30,.035)],lit); b.rods([(x+s*w*.42,y+v*l,z+.14) for s in(1,-1) for v in(-.38,.38)],[(x+s*w*.42,y+v*l,top) for s in(1,-1) for v in(-.38,.38)],.007,STL,4)
def duct(b,q,p0,p1,r=.27,m=PEW,every=3.2):
    """a round air duct with its flanges, straps and outlets"""
    if q==2: return
    p0,p1=A(*p0),A(*p1); L=np.linalg.norm(p1-p0); d=(p1-p0)/L; b.rod(p0,p1,r,m,(22,9)[q],cap=True)
    if q: return
    K=np.arange(every/2,L,every); s=nrm(np.cross(d,A(0,0,1)))
    for i,u in enumerate(K):
        c=p0+d*u; b.rod(c-d*.02,c+d*.02,r*1.07,m,22,cap=True); b.rod(c+A(0,0,r),c+A(0,0,r+.5),.008,STL,4)
        e=c+d*every*.45; sg=1 if i%2 else -1; b.rod(e+s*sg*r*.8,e+s*sg*(r+.16),.13,m,16); b.rod(e+s*sg*(r+.155),e+s*sg*(r+.158),.115,DK,16,cap=True)
def figure(b,w,h,seed):
    """a picture of plain shapes, in the plane x-z around the origin, seen from -y"""
    r=np.random.default_rng(seed); P=[PAL[int(i)] for i in r.permutation(len(PAL))]; k=seed%6; R=Rx(pi/2); b.boxes([(0,.004,0)],[(w,.008,h)],P[0])
    if k==0: # a sun over bars
        b.disc((w*.12,-.004,h*.16),min(w,h)*.26,P[1],36,R); b.boxes([(0,-.003,-h*.5+h*(.05+.085*i)) for i in range(5)],[(w,.006,h*.035)],P[2])
    elif k==1: # arcs inside each other
        for i in range(5): s=min(w,h)*(.46-.085*i); b.disc((-w*.1,-.003-.001*i,-h*.1),s,P[i%4+1],40,R)
    elif k==2: # a field of squares, one of them wrong
        n=max(3,round(w/h*5)); t=w/n*.62; C=[((i+.5)*w/n-w/2,-.004,(j+.5)*h/5-h/2) for i in range(n) for j in range(5)]; x=int(r.integers(len(C))); b.boxes([c for i,c in enumerate(C) if i!=x],[(t,.006,t)],P[1]); b.boxes([C[x]],[(t,.007,t)],P[2],R=[Ry(.5)])
    elif k==3: # hills
        for i in range(4): u=np.linspace(-w/2,w/2,25); z=h*(.22-.17*i)+h*.10*np.sin(u/w*(4+i*1.7)+r.uniform(0,6)); b.sheet(np.stack([np.column_stack([u,np.full(25,-.003-.001*i),z]),np.column_stack([u,np.full(25,-.003-.001*i),np.full(25,-h/2)])],0),P[i+1],None,False,to=(0,-3,0))
    elif k==4: # an orbit
        c=(0,-.005,0); t=np.linspace(0,2*pi,49); [b.rods(np.column_stack([e*w*.42*np.cos(t),np.full(49,-.006),e*h*.36*np.sin(t)])[:-1],np.column_stack([e*w*.42*np.cos(t),np.full(49,-.006),e*h*.36*np.sin(t)])[1:],.006,P[1],4) for e in(.45,.7,1.)]; b.disc(c,h*.07,P[2],24,R); b.disc((w*.42*math.cos(.9),-.008,h*.36*math.sin(.9)),h*.04,P[3],20,R); b.disc((-w*.29,-.008,h*.06),h*.028,P[4],18,R)
    else: # stripes that lean
        for i in range(7): b.boxes([((i-3)*w*.15,-.004,0)],[(w*.045,.006,h*.9)],P[1+i%3],R=[Ry(.28)])
def wallart(b,q,p0,p1,z,h,seed=0,kinds='spfbm',gap=.0,bay=3.1,base=.0):
    """a wall with something on it, from p0 to p1 and seen from the right hand side: bays between thin bronze blades. s slats with light behind, p a picture, f felt with notes, b a niche with books and things, m moss, g glass boards, _ nothing"""
    if q==2: return
    p0,p1=A(*p0),A(*p1); L=np.linalg.norm(p1-p0); a=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); n=max(1,round(L/bay)); w=L/n; r=np.random.default_rng(seed)
    with b.at((*p0,z+base),Rz(a)):
        b.boxes([(i*w,-.05,(h-base)/2) for i in range(n+1)],[(.05,.12,h-base-.02)],BRZ_)
        for i in range(n):
            k=kinds[(i*(1+seed%3)+seed)%len(kinds)]; x=(i+.5)*w; W_=w-.22; H_=h-base
            if k=='s':
                X=np.arange(-W_/2+.03,W_/2,.085 if q==0 else .3); b.boxes([(x,-.012,H_/2)],[(W_,.02,H_-.10)],DK); b.boxes([(x+u,-.045,H_/2) for u in X],[(.045 if q==0 else .2,.05,H_-.16)],WLT,bev=.004 if q==0 else 0); q==0 and b.boxes([(x+s*(W_/2+.03),-.02,H_/2) for s in(1,-1)],[(.02,.02,H_-.3)],WRM)
            elif k=='p':
                hh=min(2.1,H_*.48); ww=min(W_*.86,hh*1.5); zc=1.75-base if base<1 else H_/2
                with b.at((x,-.045,zc)): b.boxes([(0,.02,0)],[(ww+.10,.05,hh+.10)],[DK,WD,BRS][i%3],bev=.01 if q==0 else 0); b.boxes([(0,-.008,0)],[(ww+.01,.01,hh+.01)],CER); [b.at((0,-.016,0)).__enter__()] if False else None
                with b.at((x,-.064,zc)): figure(b,ww*.82,hh*.82,seed*7+i) if q==0 else b.boxes([(0,0,0)],[(ww*.8,.01,hh*.8)],PAL[(seed+i)%10])
                if q==0: b.rod((x,-.05,zc+hh/2+.16),(x,-.26,zc+hh/2+.20),.010,BRS,6); b.rod((x-ww*.3,-.27,zc+hh/2+.20),(x+ww*.3,-.27,zc+hh/2+.20),.022,BRS,10,cap=True); b.boxes([(x,-.27,zc+hh/2+.178)],[(ww*.56,.024,.01)],WRM)
            elif k=='f':
                b.boxes([(x,-.03,H_*.46)],[(W_,.04,H_*.78)],FLT[(seed+i)%5],bev=.01 if q==0 else 0); 
                if q==0:
                    for j in range(13): u=r.uniform(-.44,.44)*W_; v=r.uniform(1.0,2.1)-base; s=[(.21,.29),(.15,.15),(.29,.21),(.10,.07)][int(r.integers(4))]; b.boxes([(x+u,-.054-.0006*j,v)],[(s[0],.002,s[1])],[CER,'PLAIN_f0e2b6_.9','PLAIN_cfe0e4_.9',CER][int(r.integers(4))],R=[Ry(r.uniform(-.07,.07))]); b.rod((x+u,-.058,v+s[1]*.42),(x+u,-.072,v+s[1]*.42),.008,PAL[int(r.integers(10))],7,cap=True)
            elif k=='b':
                b.boxes([(x,-.02,H_*.5)],[(W_,.02,H_-.2)],WD); m=max(2,int((H_-.5)/.46)); Z_=[.25+j*.46 for j in range(m)]; b.boxes([(x,-.17,v) for v in Z_],[(W_,.30,.035)],WLT); b.boxes([(x+s*W_/2,-.17,H_/2) for s in(1,-1)],[(.035,.30,H_-.24)],WLT); b.col((x,-.17,H_/2),(W_,.32,H_))
                for j,v in enumerate(Z_[:-1]):
                    if q: b.boxes([(x,-.16,v+.16)],[(W_*.86,.18,.24)],PAL[(j+i)%10]); continue
                    u=-W_/2+.08
                    while u<W_/2-.12:
                        t=int(r.integers(7)) 
                        if t<5: e=float(r.uniform(.022,.055)); g=float(r.uniform(.20,.33)); b.boxes([(x+u+e/2,-.15,v+.018+g/2)],[(e-.003,.19,g)],PAL[int(r.integers(10))]); u+=e
                        elif t==5: u+=.05; b.lathe([(.05,0),(.085,.05),(.07,.16),(.035,.21),(.04,.24),(0,.235)],[CER,COP,'PLAIN_3a6fa8_.25','PLAIN_8a4b33_.8'][int(r.integers(4))],14,(x+u+.08,-.16,v+.018)); u+=.21
                        else: u+=float(r.uniform(.08,.30))
                b.boxes([(x,-.30,H_-.16)],[(W_-.1,.02,.02)],WRM)
            elif k=='m':
                b.boxes([(x,-.02,H_*.5)],[(W_,.04,H_-.24)],MOS[2])
                if q==0:
                    U=r.uniform(-.47,.47,150)*W_; V_=r.uniform(.16,H_-.24,150); S_=r.uniform(.10,.30,150)
                    for m_ in range(4): [b.lathe([(s,0),(s*.86,s*.18),(s*.5,s*.34),(0,s*.40)],MOS[m_],8,(x+u,-.036,v),Rx(pi/2),sharp=False) for u,v,s in zip(U[m_::4],V_[m_::4],S_[m_::4])]
            elif k=='g':
                b.boxes([(x,-.05,1.55-base)],[(W_*.94,.012,1.5)],GLW,bev=.004 if q==0 else 0)
                if q==0:
                    b.rods([(x+s*W_*.43,-.01,1.55-base+t*.68) for s in(1,-1) for t in(1,-1)],[(x+s*W_*.43,-.064,1.55-base+t*.68) for s in(1,-1) for t in(1,-1)],.016,STL,10); b.boxes([(x,-.10,.76-base)],[(W_*.5,.07,.02)],STL)
                    for j in range(5): # what somebody has worked out there
                        u=np.linspace(0,r.uniform(.5,1.),14); y0=r.uniform(-.42,.0)*W_; v=1.05-base+j*.22; P=np.column_stack([x+y0+u*W_*.42,np.full(14,-.058),v+.05*np.sin(u*r.uniform(6,26)+j)*r.uniform(.4,1.)]); b.rods(P[:-1],P[1:],.004,['PLAIN_24507a_.6','PLAIN_b8452f_.6','PLAIN_2c3a40_.6'][j%3],3)
BRZ_='PLAIN_7a5a34_.34_.9'; GLW='PLAIN_e9f0f0_.10'
def greens(b,q,p,a,L=3.,h=1.75,seed=0):
    """a frame full of plants that parts a room, along y"""
    if q==2: return
    with b.at(p,Rz(a)):
        n=max(1,round(L/1.5)); w=L/n; Z_=[.10,.66,1.22]; b.boxes([(s*.18,-L/2+i*w,h/2) for s in(1,-1) for i in range(n+1)],[(.03,.03,h)],DK); b.boxes([(0,0,z) for z in Z_]+[(0,0,h)],[(.40,L,.03)],DK); b.col((0,0,h/2),(.42,L,h))
        if q: b.boxes([(0,0,z+.26) for z in Z_],[(.30,L*.94,.36)],MOS[0]); return
        r=np.random.default_rng(seed); K=['bigleaf','fern','snake','agave']
        for i in range(n):
            for j,z in enumerate(Z_):
                for s in(-.25,.25):
                    y=-L/2+(i+.5+s)*w; t=int(r.integers(4))
                    if t==3: b.boxes([(0,y+u,z+.13) for u in np.linspace(-.22,.22,9)],[(.20,.045,.23)],PAL[int(r.integers(10))])
                    else: b.lathe([(.10,.015),(.13,.20),(.115,.20),(.10,.17),(0,.17)],[CER,'PLAIN_8a4b33_.8','PLAIN_54607a_.6'][t],12,(0,y,z)); leafs(b,(0,y,z+.17),.34+.10*r.random(),int(r.integers(99)))
def leafs(b,p,s,seed):
    """a bush of pointed leaves, light enough to have a hundred of them"""
    r=np.random.default_rng(abs(int(seed))); m=[f'PLAIN_{c}_.55_0_leaf' for c in('5c8a3c','3f7a45','7da04a')][seed%3]
    for i in range(15):
        a=i*2.4+r.uniform(-.2,.2); e=.30+1.05*(i/15)+r.uniform(-.1,.1); d=A(math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)); u=nrm(np.cross(d,A(0,0,1))); L=s*r.uniform(.7,1.1); w=L*.17; c=A(*p); k=np.array([0,.35,.7,1.])[:,None]; sag=A(0,0,-1.)*(k**2)*L*.28; M=c+d*k*L+sag; W_=(np.array([.25,1.,.75,.02])[:,None])*w*u; b.sheet(np.stack([M-W_,M+W_],0),m,None,True)
def felt(b,q,p,a,L=1.6,h=.46,z=.75,c=0):
    """a soft screen on the back of a desk"""
    if q==2: return
    with b.at(p,Rz(a)): b.boxes([(0,0,z+h/2)],[(.045,L,h)],FLT[c%5],bev=.02 if q==0 else 0)
def coffers(b,q,x0,x1,y0,y1,z,step=3.,d=.42,t=.16,m=WLT,lit=WRM):
    """a ceiling of deep square fields with a lamp in each"""
    if q==2: return
    nx=max(2,round((x1-x0)/step)); ny=max(2,round((y1-y0)/step)); X=np.linspace(x0,x1,nx+1); Y=np.linspace(y0,y1,ny+1); b.boxes([(x,(y0+y1)/2,z-d/2) for x in X],[(t,y1-y0,d)],m); b.boxes([((x0+x1)/2,y,z-d/2+.002) for y in Y],[(x1-x0,t,d)],m)
    if q==0: C=[((X[i]+X[i+1])/2,(Y[j]+Y[j+1])/2) for i in range(nx) for j in range(ny)]; [b.lathe([(.20,0),(.24,-.02),(.24,-.09),(.19,-.09),(.17,-.03),(0,-.03)],BRZ_,18,(x,y,z-.001),flip=True) for x,y in C]; [b.disc((x,y,z-.05),.165,lit,16,Rx(pi)) for x,y in C]
def pilasters(b,q,P,z,h,m=BRZ_,w=.34,d=.14,up=True):
    """flat posts on a wall, each with a lamp that throws light upwards. P: places with the direction they look (x, y, a)"""
    if q==2: return
    for x,y,a in P:
        with b.at((x,y,z),Rz(a)):
            b.boxes([(d/2,0,h/2)],[(d,w,h)],m,bev=.012 if q==0 else 0); q==0 and b.boxes([(d+.012,s*w*.26,h/2) for s in(1,-1)],[(.024,.03,h-.3)],BRS)
            if up and q==0: b.lathe([(.03,0),(.10,.10),(.12,.20),(.11,.20),(.03,.05),(0,.05)],BRS,16,(d+.13,0,2.1)); b.lathe([(.10,.185),(0,.185)],WRM,14,(d+.13,0,2.1)); b.rod((d,0,2.13),(d+.13,0,2.11),.014,BRS,6)
def vitrine(b,q,p,a,w=1.5,h=2.3,kind=0,seed=0):
    """a tall glass case. kind 0: a suit that was worn, 1: a model ship, 2: tools, 3: a plant press and papers"""
    if q==2: return
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.22)],[(w,w,.44)],MRB,bev=.02 if q==0 else 0); b.boxes([(0,0,h+.05)],[(w,w,.10)],BRZ_,bev=.01 if q==0 else 0); e=w/2-.04; b.boxes([(s*e,t*e,(h+.44)/2) for s in(1,-1) for t in(1,-1)],[(.03,.03,h-.44)],BRZ_); b.boxes([(0,0,(h+.44)/2)],[(w-.05,w-.05,h-.45)],GL,skip=((2,1),(2,-1))); b.boxes([(0,0,h-.008)],[(w*.6,w*.6,.016)],WRM); b.col((0,0,h/2),(w,w,h))
        if q: b.boxes([(0,0,1.1)],[(.4,.5,1.2)],'PLAIN_cdbb95_.8'); return
        r=np.random.default_rng(seed)
        if kind==0: # an old work suit on a stand
            m='PLAIN_d6cdb6_.9'; b.rod((0,0,.44),(0,0,1.0),.02,STL,8); b.lathe([(.16,1.02),(.20,1.14),(.19,1.32),(.235,1.50),(.22,1.62),(.11,1.70),(.10,1.73)],m,20,sharp=False)
            for s in(1,-1): b.rod((0,s*.10,1.06),(.02,s*.13,.56),.085,m,14,r2=.075,cap=True); b.rod((0,s*.21,1.58),(.05,s*.33,1.22),.062,m,12,cap=True); b.rod((.05,s*.33,1.22),(.16,s*.27,.98),.055,m,12,cap=True); b.boxes([(.19,s*.26,.93)],[(.10,.08,.13)],DK,bev=.03); b.boxes([(.05,s*.13,.50)],[(.28,.12,.13)],DK,bev=.04); b.lathe([(.090,0),(.090,.035)],OCH,14,(.01,s*.115,.80))
            b.lathe([(.13,1.72),(.155,1.80),(.155,1.92),(.12,2.02),(0,2.06)],CER,20,sharp=False); b.boxes([(.125,0,1.88)],[(.08,.22,.15)],'PLAIN_b88a2a_.12_.95',bev=.05); b.boxes([(-.24,0,1.36)],[(.20,.36,.50)],'PLAIN_9aa39f_.5_.3',bev=.05); b.boxes([(.20,0,1.34)],[(.06,.20,.14)],STL,bev=.02); [b.boxes([(.236,y_,1.36)],[(.006,.03,.03)],c) for y_,c in((-.05,'PLAIN_b8452f_.5'),(0,OCH),(.05,TEA))]
        elif kind==1:
            b.rod((0,0,.44),(0,0,1.0),.025,BRS,10); R=Rx(pi/2); b.lathe([(0,-.55),(.05,-.52),(.085,-.40),(.085,-.05),(.14,.0),(.14,.34),(.09,.40),(.10,.52),(.06,.55),(0,.55)],CER,24,(0,0,1.15),R); [b.boxes([(.17*math.cos(t),.02+y_,1.15+.17*math.sin(t))],[(.10,.20,.06)],[OCH,TEA,RSE][i%3],R=[Ry(-t)]) for i,t in enumerate(np.arange(6)*pi/3) for y_ in(.16,)]; b.rods([(.05*math.cos(t),-.5,1.15+.05*math.sin(t)) for t in(.5,2.6,4.7)],[(.05*math.cos(t),-.62,1.15+.05*math.sin(t)) for t in(.5,2.6,4.7)],.025,DK,10); [ringo(b,(0,y_,1.15),.16,.006,BRS,R) for y_ in(.06,.30)]
        elif kind==2:
            b.boxes([(-.2,0,1.2)],[(.04,1.1,1.4)],WD); [b.boxes([(-.165,y_,1.72-g/2)],[(.02,.035,g)],[STL,COP,DK][i%3]) or b.boxes([(-.16,y_,1.70-g)],[(.04,.05,.13)],[WD,OCH,RSE][i%3],bev=.012) for i,(y_,g) in enumerate(zip(np.linspace(-.45,.45,8),r.uniform(.22,.55,8)))]; b.lathe([(.13,0),(.13,.04),(.03,.07),(.03,.30),(.05,.32),(0,.33)],STL,18,(.15,.2,.44)); b.boxes([(.15,-.22,.52)],[(.28,.42,.16)],'PLAIN_5c6b3a_.7',bev=.015)
        else:
            b.boxes([(0,0,.92)],[(.7,.9,.05)],WLT); b.rod((0,0,.44),(0,0,.9),.05,STL,12); [b.boxes([(r.uniform(-.1,.1),r.uniform(-.2,.2),.95+i*.012)],[(.30,.42,.010)],CER,R=[Rz(r.uniform(-.3,.3))]) for i in range(6)]; leafs(b,(.05,.05,1.02),.30,seed)
def ringo(b,c,r,t,m,R,n=28): u=np.linspace(0,2*pi,n+1); P=(np.column_stack([r*np.cos(u),r*np.sin(u),0*u])@R.T)+A(*c); b.rods(P[:-1],P[1:],t,m,6)
