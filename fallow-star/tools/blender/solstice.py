"""SOLSTICE, DRV-01, from outside. Pictures 01-03; the stern after the text. python solstice.py [ao] [shot] [lo]"""
from solform import *
from carve import carve
reset(); LO=arg('lo'); K=.5 if LO else 1.
W,WP,GR,LG='ceram','ceram#d4dce6','ceram#98a1ab','ceram#c3cad2'; BK='PLAIN_0a0c0f_.28_0'; HOLE='PLAIN_050607_.85_0'; RED='PLAIN_9c1410_.34_0'; NVY='PLAIN_16305e_.36_0'; SKY='PLAIN_a9c9dc_.35_0'; YG='PLAIN_a7a55c_.5_0'; CY='EMIT_86ecff_3'; WARM='EMIT_ffd9a0_2'
N=lambda n:max(8,int(n*K)); rn=random.Random(77); O=[]
def P_(n,*a,**k): p=Part(n,*a,**k); O.append(p); return p
# ---------------------------------------------------------------- small things that sit on skin
def slot(p,S,w,l,m=BK,h=.012): patch(p,S,rrect(w,l,min(w,l)*.45,3),m,h,.02,1); LO or rim(p,S,rrect(w+.05,l+.05,min(w,l)*.45,3),.022,LG,.01)
def window(p,S,w,l,lit=False): patch(p,S,rrect(w+.22,l+.22,.12,3),LG,.05,.05,1); patch(p,S,rrect(w,l,.09,3),WARM if lit else BK,.065,.015,1)
def grille(p,S,w,l,n,m='darkmetal'):
    patch(p,S,rrect(w,l,.05,1),HOLE,.008,.01,1)
    for i in range(n): t=(i+.5)/n*l-l/2; q=lambda s,h,t_=t:S(s,t_,h); p.grid(lambda u,v:S((u-.5)*w*.96,t+(v-.5)*l/n*.5,.012+.035*(1-v)),max(1,round(w/.4)),1,m)
    rim(p,S,rrect(w+.06,l+.06,.05,1),.03,LG,.015)
def port(p,S,r,dish=True):
    patch(p,S,circ(r*1.22,N(28)),LG,.07,.05,1); rim(p,S,circ(r*1.02,N(28)),.045,'steel',.075); patch(p,S,circ(r,N(28)),HOLE,.074,.02,1)
    if not LO: [line(p,S,[(r*.98*cos(a),r*.98*sin(a)),(-r*.98*cos(a),-r*.98*sin(a))],.022,'steel',.085) for a in(0,pi/3,2*pi/3)]; rim(p,S,circ(r*.5,18),.02,'brass',.085)
def lid(p,S,w,l,txt=None,m=W): patch(p,S,rrect(w,l,min(w,l)*.18,3),m,.045,.05,1); LO or [line(p,S,[(s*w*.32,-l*.12),(s*w*.32,l*.12)],.018,'steel',.07) for s in(-1,1)]; txt and word(p,S,txt,w*.6,w*.14,.052)
def rail(p,S,P,h=.17,r=.022,m='PLAIN_b8902c_.42_0'):
    if LO: return
    p.tube([S(a,b,h) for a,b in P],r,m,6); [p.tube([S(a,b,0),S(a,b,h)],r*.8,m,5) for a,b in P[::max(1,len(P)//4)]+[P[-1]]]
def mast(p,q,n,h): p.cyl(tuple(q),.06,.12,'darkmetal',10); p.tube([q,V(q)+V(n)*h],.012,'steel',5,smoothn=0); p.tube([V(q)+V(n)*h*.55,V(q)+V(n)*h*.55+V(n).orthogonal()*h*.12],.007,'steel',4)
def lampd(p,S,col,r=.09): q=V(S(0,0,.05)); patch(p,S,circ(r*1.8,12),'darkmetal',.05,.02,1); p.lathe([(r,0),(r*.9,r*.6),(r*.5,r*.95),(0,r*1.05)],f'EMIT_{col}_9',12,c=tuple(q),rot=tuple((V(S(0,0,1))-V(S(0,0,0))).to_track_quat('Z','Y').to_euler()))
def crumbs(p,R,y0,y1,a0,a1,n,x0=0.,z0=0.,keep=None,seed=1):
    """what covers a working hull: lids, slots, ports, handrails, small plates, none of it where `keep` says no"""
    r=random.Random(seed); put=[]
    for _ in range(n*30):
        if len(put)>=int(n*K): break
        a,y=r.uniform(a0,a1),r.uniform(y0,y1); w,l=r.choice([(.5,.5),(.9,.6),(.6,1.4),(1.3,.8),(.35,.9),(1.7,1.1)]); rad_=R(y) if callable(R) else R
        if keep and keep(a,y): continue
        if any(abs(a-b)*rad_<(w+v)*.62+.25 and abs(y-c)<(l+q)*.62+.25 for b,c,v,q in put): continue
        put.append((a,y,w,l)); S=cyls(a,y,R,x0,z0); k=r.random()
        if k<.30: lid(p,S,w,l,m=r.choice([W,WP,LG]))
        elif k<.44: patch(p,S,rrect(w,l,.05,1),r.choice([GR,LG,WP]),.03,.02,1)
        elif k<.58: slot(p,S,min(w,.24),min(l,.8))
        elif k<.70: patch(p,S,circ(.16,12),'steel',.05,.03,1); patch(p,S,circ(.09,10),HOLE,.055,.01,1)
        elif k<.82: [patch(p,cyls(a+(i-1.5)*.3/rad_,y,R,x0,z0),rrect(.11,.42,.05,2),BK,.012,.015,1) for i in range(4)]
        elif k<.92: rail(p,S,[(-.0,-.55),(0,0),(0,.55)])
        else: grille(p,S,.9,.7,5)
# ================================================================ the disc
B=P_('XB'); B0=(0,DY,0)
if 1:
    B.lathe([(0,1.0),(8.,1.0),(12.7,1.0),(12.76,.96),(12.84,.96),(12.9,1.0),(17.3,1.0),(17.55,.985),(17.60,.90),(17.72,.90),(17.80,.93),(20.4,.02),(20.46,-.04),(20.54,-.07),(20.62,-.06),(23.05,-.98),(23.32,-1.14),(DR,-1.32)],W,N(168),c=B0,cap=False)
    B.lathe([(DR,-1.32),(DR+.05,-1.36),(DR+.05,-1.70),(DR,-1.74)],BK,N(168),c=B0,cap=False)
    B.lathe([(DR,-1.74),(23.2,-1.95),(20.8,-2.88),(20.74,-2.96),(20.62,-2.98),(20.56,-2.92),(14.6,-4.86),(14.5,-4.96),(14.36,-4.98),(14.3,-4.92),(9.4,-6.1),(9.3,-6.3),(8.8,-6.42),(0,-6.6)],WP,N(168),c=B0,cap=False)
    TP=([0,17.3,17.8,20.4,20.62,23.05,23.32,DR],[1.0,1.0,.93,.02,-.06,-.98,-1.14,-1.32]); BP=([0,8.8,9.4,14.3,14.6,20.56,20.8,23.2,DR],[-6.6,-6.42,-6.1,-4.92,-4.86,-2.92,-2.88,-1.95,-1.74])
    top=lambda r,a,h=0.:(r*sin(a),DY+r*cos(a),float(np.interp(r,*TP))+h) # a from the bow, to starboard
    def Sd(a,r): return lambda s,t,h:top(hypot(r+t,s),a+atan2(s,r+t),h)
    def Sb(a,r,sl=.33): return lambda s,t,h:((r+t)*sin(a+s/r),DY+(r+t)*cos(a+s/r),float(np.interp(r+t,*BP))-h)
    # two dark rails on each half, a wedge between their after ends
    for sd in(-1,1):
        for r,a0,a1 in((15.45,.50,2.30),(13.55,.62,2.16)):
            n=N(64); pts=[top(r,sd*(a0+(a1-a0)*i/n),.05) for i in range(n+1)]; B.tube(pts,.105,BK,8); LO or [B.box(top(r,sd*(a0+(a1-a0)*(i+.5)/14),.03),(.34,.16,.07),LG,.02,1,rot=(0,0,-sd*(a0+(a1-a0)*(i+.5)/14))) for i in range(14)]
        w0,w1=2.20,2.34; B.grid(lambda u,v:top(13.75+2.9*v,sd*(w0+(w1-w0)*u*(1-.35*v)),.035),6,3,BK); rim(B,lambda s,t,h:top(13.75+2.9*t,sd*(w0+(w1-w0)*s*(1-.35*t)),h),[(0,0),(1,0),(1,1),(0,1)],.05,LG,.04)
        for i in range(0 if LO else 5): B.grid(lambda u,v:top(13.9+.55*i+.36*v,sd*(w0+.008+(w1-w0-.016)*u*(1-.35*(.05+.19*i))),.05+.05*v),5,1,'darkmetal')
    # rim band: small black squares, pale plates, seams
    n=30
    for i in range(n):
        a=(i+.5)*2*pi/n; 
        if abs(sin(a/2))>.10: patch(B,Sd(a,21.0),rrect(.46,.46,.06,2),BK,.02,.02,1); LO or rim(B,Sd(a,21.0),rrect(.52,.52,.06,2),.025,LG,.012)
        if not LO:
            B.tube([top(17.85,a+pi/n,.004),top(23.0,a+pi/n,.004)],.018,GR,4); q=i%5
            if q==1: patch(B,Sd(a+.075,19.6),rrect(1.7,2.0,.08,2),LG,.03,.03,1)
            if q==3: patch(B,Sd(a-.07,19.4),rrect(1.35,1.5,.08,2),GR,.03,.03,1)
            if q==0: patch(B,Sd(a+.06,22.2),rrect(1.2,.5,.08,2),LG,.03,.03,1)
            if q==2: word(B,Sd(a+.07,19.0),f'{i+1:02d}',.7,.3,.03)
            patch(B,Sb(a,22.0),rrect(.5,.4,.06,2),BK,.02,.02,1)
            if i%3==0: patch(B,Sb(a,17.8),rrect(2.2,2.6,.1,2),LG,.03,.03,1)
            if i%3==1: grille(B,Sb(a,17.6),1.1,1.6,7)
    # the black pair of panes in the bow, above the edge and below it
    for S,l in((Sd,3.2),(Sb,2.6)):
        for s in(-1,1):
            q=S(s*.052,21.15 if S is Sd else 21.6); patch(B,q,rrect(2.0,l,.08,2),BK,.05,.03,4,d=.5); rim(B,q,rrect(2.08,l+.08,.08,2),.05,LG,.03); LO or [line(B,q,[(-.98,-l/2+l*(j+1)/6),(.98,-l/2+l*(j+1)/6)],.018,'darkmetal',.055) for j in range(5)]
    # deck: seams, lids, roundels, cleats
    if not LO:
        for i in range(24): a=(i+.5)*2*pi/24; abs(sin(a/2))>.28 and B.tube([top(9.4 if abs(sin(a/2))>.9 else 12.95,a,.004),top(17.3,a,.004)],.016,GR,4)
        for a in(1.05,1.62,-1.05,-1.62): lid(B,Sd(a,11.2),1.5,1.1)
        for a in(.95,-.95): patch(B,Sd(a,16.4),circ(.95,30),NVY,.025,.03,1); rim(B,Sd(a,16.4),circ(.98,30),.03,LG,.02); word(B,Sd(a,16.4),'01',1.1,.62,.03)
        for a in(1.35,-1.35,1.9,-1.9): slot(B,Sd(a,14.5),.2,.7); lid(B,Sd(a+.12,10.6),.9,.7)
        for a in(.75,-.75,2.0,-2.0): port(B,Sd(a,11.0),.36)
        for a in(1.2,-1.2): word(B,Sd(a,18.75),'SOLSTICE',4.6,.95,.02)
        for sd in(-1,1): rail(B,lambda s,t,h,sd=sd:top(17.2,sd*s,h),[(1.5+.1*i,0) for i in range(7)],.2); rail(B,lambda s,t,h,sd=sd:top(17.2,sd*s,h),[(.75+.1*i,0) for i in range(5)],.2)
        r=random.Random(9)
        for i in range(46):
            a,q=r.uniform(-pi,pi),r.uniform(9.6,13); 
            if abs(sin(a/2))<.42 or abs(sin(a/2))>.93: continue
            patch(B,Sd(a,q),rrect(r.uniform(.2,.5),r.uniform(.12,.4),.03,1),r.choice([LG,GR,BK,'steel']),.03,.02,1)
    for a,c in((pi/2,'36ff7a'),(-pi/2,'ff3a2a')): lampd(B,Sd(a,22.7),c,.13)
    for a in(.42,-.42,2.6,-2.6): lampd(B,Sd(a,22.7),'fff4e0',.07)
    # belly: a drum with a dark globe of instruments, four legs of a docking frame
    B.lathe([(4.6,-6.45),(4.6,-7.0),(4.3,-7.25),(3.1,-7.3)],LG,N(48),c=B0,cap=False); B.lathe([(3.1,-7.2),(3.05,-7.7),(2.6,-8.7),(1.7,-9.45),(.8,-9.8),(0,-9.88)],BK,N(40),c=B0,cap=False); B.torus((0,DY,-7.3),3.12,.09,'steel',N(48),8)
    for i in range(12): a=i*pi/6; B.box((4.62*sin(a),DY+4.62*cos(a),-6.75),(.5,.12,.34),'darkmetal',.03,1,rot=(0,0,-a))
# ---- canopy: panes are holes, the glass is a part of its own
def mf(u,v):
    s=-1+2*u; x,y,z=_fr(max(-1,min(1,s)),v)
    if TSILL<v<TBROW: return None
    if v>TBROW and eye(x,y): return None
    return W
def mb(sd):
    def f(u,v):
        y=36+18*u; q=back(sd,v,y)
        if paneb(v,y): return None
        if v>TBROW and eye(q[0],y): return None
        return W
    return f
from solform import _fr
sv=lambda u:sin((u-.5)*pi) # closer together where the plan turns
C=P_('XBC')
C.grid(lambda u,v:_fr(sv(u),v),N(110),N(64),W,mfn=lambda u,v:mf((sv(u)+1)/2,v),cut=True)
for sd in(-1,1): C.grid(lambda u,v:back(sd,v,36+18*u),N(60),N(56),W,mfn=mb(sd),cut=True)
G=P_('GLASS_XBC'); GL='GLASS_canopy'
G.grid(lambda u,v:front(sv(u),TSILL+(TBROW-TSILL)*v,.05),N(72),N(8),GL)
for sd in(-1,1):
    def gl(u,v): t=TSILL+.012+(TBROW-TSILL-.024)*v; y0=50.4+(t-TSILL)/(TBROW-TSILL)*1.7; return back(sd,t,y0+(54-y0)*u,.05)
    G.grid(gl,N(12),N(8),GL)
def eyeP(sd,k,off,g=0.):
    """point on the skin above the plan point inside an upper pane: angle along its border and k from the middle"""
    (cx,cy),(ax,ay),L,Wd=EYE; l=hypot(ax,ay); ax,ay=-ax/l,ay/l
    def f(a):
        # border of the almond in (u,w)
        u=cos(a); w=sin(a); su=math.copysign(abs(u)**.8,u); ww=(1-su*su)**1.2*(1-.18*su)*math.copysign(1,w) if abs(u)<.99999 else 0.; U,Vv=su*(L+g)*k,ww*(Wd+g)*k; x=cx+U*ax+Vv*ay; y=cy+U*ay-Vv*ax
        # height: solve the level on the canopy at this plan point
        lo,hi=TBROW,1.
        for _ in range(26):
            t=(lo+hi)/2; z,W_,Y=lev(t)
            if y>=54: a_=mixv(1.45,2.15,sst(.30,.60,t)); b_=mixv(1.12,2.0,sst(.30,.60,t)); X=W_*max(0,1-min(1,max(0,(y-54)/max(1e-6,Y-54)))**b_)**(1/a_)
            else: X=back(1,t,y)[0]
            if X>x: lo=t
            else: hi=t
        if y>=54: z=lev(lo)[0]
        else: z=back(1,lo,y)[2]
        return (sd*x,y,z-off)
    return f
for sd in(-1,1):
    m=N(40); G.grid(lambda u,v:eyeP(sd,.001+.999*v,.05)(u*2*pi),m,6,GL,closed_u=False); f=eyeP(sd,1.,-.0,.03); C.tube([f(2*pi*i/m) for i in range(m)],.075,LG,7,closed=True)
# frames: sill and brow bars, raked struts between the panes
for t,r,off in((TSILL,.095,-.0),(TBROW,.095,.0)):
    C.tube([front(sv(i/N(90)),t,off) for i in range(N(90)+1)],r,LG,8)
    for sd in(-1,1): y0=50.4+(.0 if t==TSILL else 1.7); C.tube([back(sd,t,y0+(54-y0)*i/8,off) for i in range(9)],r,LG,8)
for sd in(-1,1): C.tube([back(sd,TSILL+(TBROW-TSILL)*i/8,50.4+1.7*i/8) for i in range(9)],.095,LG,8)
for s in(-.965,-.80,-.50,-.17,.17,.50,.80,.965): sk=.05*(1 if s>0 else -1); C.tube([front(s,TSILL,.02),front(s-sk*.4,(TSILL+TBROW)/2,.02),front(s-sk,TBROW,.02)],.06,'PLAIN_24272b_.4_0',7)
if not LO:
    # seams and small print on the canopy, dark lip under the panes, wipers, handrails
    C.tube([front(sv(i/80),TSILL-.03,-.015) for i in range(81)],.03,BK,5)
    for t in(.17,): C.tube([front(sv(i/80),t,-.004) for i in range(81)],.016,GR,4); [C.tube([back(sd,t,36.5+17.5*i/30,-.004) for i in range(31)],.016,GR,4) for sd in(-1,1)]
    for y in(39.2,44.,49.,53.3): [C.tube([back(sd,i/40,y,-.004) for i in range(41)],.016,GR,4) for sd in(-1,1)]
    C.tube([_fr(0,TBROW+.02+.36*i/20) for i in range(21)],.016,GR,4)
    for sd in(-1,1):
        def Sc(t0,y0,sd=sd):
            def S(s,t,h): d=s/9.; return back(sd,min(.99,max(0,t0+d)),y0+t,-h)
            return S
        for t0,y0,w,l in((.30,40.5,1.1,1.6),(.52,42.0,.8,.8),(.70,40.2,1.2,1.0),(.44,46.5,.7,1.3),(.80,46.2,1.0,1.4),(.12,46.0,1.0,2.0)): lid(C,Sc(t0,y0),w,l,m=rn.choice([W,WP,LG]))
        port(C,Sc(.36,38.0),.42); slot(C,Sc(.62,47.6),.2,.8); slot(C,Sc(.24,50.0),.2,.7); word(C,Sc(.18,43.0),'DRV-01',2.4,.55,.02,up=(1,0),flip=sd<0); rail(C,Sc(.85,42),[(0,-1.5),(0,-.5),(0,.5),(0,1.5)])
        patch(C,lambda s,t,h,sd=sd:back(sd,min(.99,.10+s/9),38+t,-h),rrect(.5,2.4,.05,1),SKY,.02,.02,1)
        for s in(.33,.66): C.tube([front(sd*s,TSILL,-.06),front(sd*(s-.05),TSILL+.11,-.05),front(sd*(s-.07),TSILL+.19,-.045)],.018,'darkmetal',5)
# seam rings between neck and canopy, yellow-green as in the picture
for y in(36.15,37.0): C.tube([(9.79*cos(pi*i/64)*(1 if y<36.5 else .998),y,9.79*sin(pi*i/64)*(1 if y<36.5 else .995)) for i in range(65)],.05,YG,6)
# lower half: from the neck down into the disc
def low(u,v):
    a=A0-(pi+2*A0)*u; y=36+25*v; return (mixv(NR,3.4,sst(36,61,y))*cos(a),y,mixv(NR,6.35,sst(35,58,y))*sin(a) if a<0 and a>-pi else mixv(NR*sin(a),1.0*abs(sin(a))/sin(A0),sst(35,58,y)))
C.grid(low,N(60),N(26),WP)
# ================================================================ neck
A=P_('XN'); PH=[(0.,31.),(pi,31.)] # lock doors at both sides: a lying oval
PW,PL,PZ=2.42,3.7,-.38 # height, length, middle above the axis
def inpill(s,t,g=0.): w,l=PW/2+g,PL/2+g; q=max(0.,abs(t)-(l-w)); return hypot(s,q)<w
ap=math.asin(PZ/NR)
def nk(u,v):
    a=u*2*pi; y=14+22*v
    for a0 in(ap,pi-ap):
        d=(a-a0+pi)%(2*pi)-pi
        if inpill(d*NR,y-31.): return None
    return W
A.grid(lambda u,v:(NR*cos(u*2*pi),14+22*v,NR*sin(u*2*pi)),N(200),N(72),W,closed_u=True,mfn=nk,cut=True)
for y,h,w,m in((35.6,.07,.5,LG),(33.9,.03,.12,GR),(27.2,.03,.12,GR),(18.6,.05,.22,LG),(14.35,.12,.5,'rubber')): A.lathe([(NR-.02,y-w/2),(NR+h,y-w/2+.03),(NR+h,y+w/2-.03),(NR-.02,y+w/2)],m,N(120),'y',cap=False)
XH=[]
for sd,a0 in((1,ap),(-1,pi-ap)):
    S=cyls(a0,31.,NR); ol=[(s,t) for t,s in rrect(PL,PW,PW/2,10)]; rim(A,S,[(s*1.04,t*1.03) for s,t in ol],.075,LG,.02,.4,8); rim(A,S,[(s*1.13,t*1.09) for s,t in ol],.03,YG,.01,.4,5)
    A.grid(lambda u,v:S(ol[int(round(u*len(ol)))%len(ol)][0],ol[int(round(u*len(ol)))%len(ol)][1],-.34*v),len(ol),1,LG,smooth=False) # the reveal
    for q in(-1,1): A.tube([S(q*(PW/2+.30),-2.2,.10),S(q*(PW/2+.30),5.9 if 0 else 2.2,.10)],.035,'steel',7)
    d=Part('A_xh_'+('s' if sd>0 else 'p'),origin=S(0,0,0)); d.stack=[M.Translation(-V(S(0,0,0)))]
    patch(d,S,[(s*.985,t*.985) for s,t in ol],W,.02,.05,3,d=.5); patch(d,S,[(s*.985,t*.985) for s,t in ol],LG,-.16,.02,3,d=.5); rim(d,S,[(s*.97,t*.98) for s,t in ol],.028,YG,.018,.4,5); patch(d,lambda s,t,h:S(s-.62,t,h),rrect(.36,1.7,.17,5),BK,.05,.05,1); patch(d,lambda s,t,h:S(s-.62,t,h),rrect(.20,1.5,.1,4),'EMIT_3a5cff_1.2',.056,.02,1); word(d,S,'LOCK P' if sd<0 else 'LOCK S',.9,.22,.03,up=(-1,0)); [line(d,S,[(.45,q*1.1-.25),(.45,q*1.1+.25)],.025,'steel',.10) for q in(-1,1)]; XH.append(d); O.append(d)
# dark relief panes low on both sides, vents, stripes, lids
for sd in(-1,1):
    for a,y,w,l in((-.72,30.2,4.4,6.6),):
        S=cyls(a if sd>0 else pi-a,y,NR); patch(A,S,rrect(w+.5,l+.5,.55,5),LG,.09,.12,1); patch(A,S,rrect(w,l,.45,5),'etch',.10,.03,4,d=.6); rim(A,S,rrect(w+.03,l+.03,.45,5),.05,'steel',.10)
    s_=lambda a:a if sd>0 else pi-a
    for y in(25.6,24.9): slot(A,cyls(s_(.42),y,NR),.9,.18)
    for i in range(4): grille(A,cyls(s_(1.05),32.8-1.5*i,NR),1.5,1.0,6) if i%2 else lid(A,cyls(s_(1.05),32.8-1.5*i,NR),1.5,1.1,m=LG)
    word(A,cyls(s_(.46),32.0,NR),'NECK 31',1.5,.32,.02,up=(1,0)); word(A,cyls(s_(-.30),24.4,NR),'5',.5,.7,.02,up=(1,0)); rail(A,cyls(s_(.30),31,NR),[(0,-1.8),(0,-.6),(0,.6),(0,1.8)]); rail(A,cyls(s_(-.40),31,NR),[(0,-1.0),(0,0),(0,1.0)])
    lampd(A,cyls(s_(.62),28.4,NR),'fff4e0',.08)
crumbs(A,NR,16,35,0,2*pi,70,keep=lambda a,y:any(abs((a-c+pi)%(2*pi)-pi)*NR<w and abs(y-q)<l for c,q,w,l in((0,31,2.5,3.4),(pi,31,2.5,3.4),(-.72,30.2,3.2,4.2),(pi+.72,30.2,3.2,4.2),(pi/2,22,3.4,3.4),(7*pi/6,22,3.4,3.4),(11*pi/6,22,3.4,3.4),(1.05,30.5,1.6,3.2),(pi-1.05,30.5,1.6,3.2),(.42,25.2,1.,1.),(pi-.42,25.2,1.,1.))),seed=3)
# flare to the core: red line at the wide end, orange lines along it
A.lathe([(NR,14.),(NR+.05,13.9),(12.75,10.35),(12.96,10.12),(CR+.02,9.9),(CR+.02,9.62),(CR-.04,9.58)],W,N(128),'y',cap=False); A.lathe([(CR+.025,9.86),(CR+.05,9.82),(CR+.05,9.68),(CR+.025,9.64)],RED,N(128),'y',cap=False)
if not LO:
    fl=lambda a:lambda s,t,h:((mixv(9.8,12.75,(t+1.75)/3.5)+h*.7)*cos(a-s/11),12.1-t,(mixv(9.8,12.75,(t+1.75)/3.5)+h*.7)*sin(a-s/11))
    for i in range(18): a=i*2*pi/18+.1; line(A,fl(a),[(0,-1.75),(0,1.75)],.022,'PLAIN_c86a2c_.45_0' if i%3==0 else GR,.0); i%2 and slot(A,fl(a+.17),.16,.6); i%6==2 and lid(A,fl(a+.17),1.2,1.5); i%6==5 and (patch(A,fl(a+.17),rrect(2.2,2.4,.1,2),SKY if i>9 else LG,.07,.05,3,d=.4))
# ================================================================ core
D_=P_('XC'); PDW=4.55 # doors reach this far to both sides
def bel(y): return any(abs(y-c)<3.12 for c in PODY)
ad=math.asin(PDW/CR)
def ck(u,v):
    a=-pi/2+(u-.5)*2*pi; y=-42+51.6*v; 
    return None if abs((a+pi/2+pi)%(2*pi)-pi)<ad and bel(y) else W
D_.grid(lambda u,v:(CR*cos(-pi/2+(u-.5)*2*pi),-42+51.6*v,CR*sin(-pi/2+(u-.5)*2*pi)),N(176),N(144),W,closed_u=True,mfn=ck,cut=True)
for y,h,w,m in((8.9,.05,.25,LG),(-34.2,.06,.4,LG),(-41.3,.10,.6,'rubber'),(-40.2,.035,.16,RED),(5.4,.03,.14,GR)): D_.lathe([(CR-.02,y-w/2),(CR+h,y-w/2+.03),(CR+h,y+w/2-.03),(CR-.02,y+w/2)],m,N(128),'y',cap=False)
for y in(-3.0,-34.9): # rings round the body, broken by the belly
    D_.tube([(CR*1.002*cos(-pi/2+ad+.1+(2*pi-2*ad-.2)*i/90),y,CR*1.002*sin(-pi/2+ad+.1+(2*pi-2*ad-.2)*i/90)) for i in range(91)],.05,GR,6)
def band(p,R,y,w,m,a0,a1,h=.012): p.grid(lambda u,v:((R+h)*cos(a0+(a1-a0)*u),y+(v-.5)*w,(R+h)*sin(a0+(a1-a0)*u)),max(4,int(abs(a1-a0)*18*K)),1,m)
for y,w in((-8.2,.62),(-21.,.62),(-31.0,.62)): band(D_,CR,y,w,SKY,-.9,pi+.9)
band(D_,CR,6.9,1.5,'PLAIN_2f7f86_.35_0',pi-.62,pi-1.18,.014); band(D_,CR,6.9,1.5,'PLAIN_2f7f86_.35_0',.62,1.18,.014)
for sd in(-1,1):
    s_=lambda a:a if sd>0 else pi-a
    for y in(-24.6,-27.0,-14.2,-16.6): window(D_,cyls(s_(.62),y,CR),.62,1.25,lit=y in(-24.6,-14.2))
    for y in(3.6,1.4): window(D_,cyls(s_(.52),y,CR),.62,1.25,lit=True)
    for i in range(6): patch(D_,cyls(s_(.95),-12-.55*i,CR),rrect(1.5,.2,.09,3),BK,.012,.02,1)
    S=cyls(s_(.80),-26,CR); patch(D_,S,rrect(3.1,5.4,.4,4),LG,.08,.1,1); patch(D_,S,rrect(2.7,5.0,.34,4),'etch',.09,.03,3,d=.7)
    S=cyls(s_(1.15),-20,CR); grille(D_,S,2.0,3.2,14); lid(D_,cyls(s_(1.18),-4.5,CR),1.6,2.0,'ACCESS'); lid(D_,cyls(s_(1.10),-37.5,CR),2.2,1.6,'BAY 4')
    word(D_,cyls(s_(.98),-36.,CR),'SOLSTICE',7.0,1.35,.02,up=(1,0),nu=14); rail(D_,cyls(s_(1.32),-24,CR),[(0,-6+i*2) for i in range(7)]); word(D_,cyls(s_(-.52),-38.2,CR),'STA 38',1.6,.35,.02,up=(1,0))
    for y in(-1.4,-30.4): port(D_,cyls(s_(-.42),y+3.2,CR),.55)
    lampd(D_,cyls(s_(.30),7.4,CR),'fff4e0',.09)
crumbs(D_,CR,-39,8,-.95,pi+.95,150,keep=lambda a,y:any(abs(a-c)*CR<w and abs(y-q)<l for c,q,w,l in((.62,-20.4,1.6,8.5),(pi-.62,-20.4,1.6,8.5),(.52,2.5,1.4,2.6),(pi-.52,2.5,1.4,2.6),(.95,-13.4,1.6,2.6),(pi-.95,-13.4,1.6,2.6),(.8,-26,2.4,3.6),(pi-.8,-26,2.4,3.6),(1.15,-20,1.9,2.6),(pi-1.15,-20,1.9,2.6),(1.18,-4.5,1.6,2),(pi-1.18,-4.5,1.6,2),(pi/2,-1,6.6,6.6),(.98,-36,1.6,4.6),(pi-.98,-36,1.6,4.6),(0,-15,1.2,30),(pi,-15,1.2,30),(1.1,-37.5,2,2),(pi-1.1,-37.5,2,2))),seed=5)
# belly doors: two leaves each, hinged along the hull. Rim, hinges and the shaft's skin
for i,c in enumerate(PODY):
    for sd in(-1,1):
        o=(sd*CR*sin(ad),c,-CR*cos(ad)); d=P_(f'A_pd{i+1}_{"s" if sd>0 else "p"}',origin=o); d.stack=[M.Translation(-V(o))]
        f=lambda u,v,r=CR,sd=sd:(sd*r*sin(ad*(.004+.996*u)),c-3.10+6.2*v,-r*cos(ad*(.004+.996*u))); d.grid(f,N(18),N(10),W); d.grid(lambda u,v:f(u,v,CR-.24),N(12),4,'ribfab#8b9299'); [d.grid(lambda u,v:f(u,q,CR-.24*v),N(14),1,LG) for q in(0,1)]; [d.grid(lambda u,v:f(q,u,CR-.24*v),8,1,LG) for q in(0,1)]
        S=lambda s,t,h,sd=sd:((CR+h)*sd*sin(ad*.5+s/CR),c+t,-(CR+h)*cos(ad*.5+s/CR)); lid(d,S,1.4,2.2,m=LG); word(d,lambda s,t,h,sd=sd:((CR+h)*sin(sd*ad*.5+s/CR),c+2.35+t,-(CR+h)*cos(sd*ad*.5+s/CR)),f'POD {i+1:02d}',1.9,.42,.02); LO or [slot(d,lambda s,t,h,q=q:S(s+.9,t+q,h),.18,.6) for q in(-2,2)]
        for y in(-2.4,0,2.4): D_.cyl((sd*(CR*sin(ad)+.10),c+y,-CR*cos(ad)+.02),.12,.9,'steel',12,'y',.02)
    D_.tube([(CR*1.003*sin(ad*(-1+2*j/20)),c-3.16,-CR*1.003*cos(ad*(-1+2*j/20))) for j in range(21)],.05,YG,6); D_.tube([(CR*1.003*sin(ad*(-1+2*j/20)),c+3.16,-CR*1.003*cos(ad*(-1+2*j/20))) for j in range(21)],.05,YG,6)
# ================================================================ after body: taper, cylinder, collar
E_=P_('XA')
E_.lathe([(CR,-42),(CR-.04,-42.05),(CR-.25,-42.4),(9.98,-45.8),(AR+.02,-46.0),(AR,-46.1),(AR,-52),(AR,-58),(AR,-64),(AR,-69.6),(AR-.1,-69.8),(8.9,-70.4),(8.86,-70.6)],W,N(128),'y',cap=False); E_.lathe([(CR-.02,-42.1),(CR+.03,-42.14),(CR-.06,-42.34),(CR-.2,-42.36)],RED,N(128),'y',cap=False)
for y,h,w,m in((-46.6,.07,.5,'rubber'),(-52.2,.04,.2,GR),(-66.9,.05,.3,LG),(-69.2,.06,.35,LG),(-68.0,.03,.14,RED)): E_.lathe([(AR-.02,y-w/2),(AR+h,y-w/2+.03),(AR+h,y+w/2-.03),(AR-.02,y+w/2)],m,N(120),'y',cap=False)
for sd in(-1,1):
    s_=lambda a:a if sd>0 else pi-a
    S=cyls(s_(.14),-50.2,AR); lid(E_,S,1.6,3.0,m=W); patch(E_,S,rrect(.45,1.9,.2,4),'EMIT_3a5cff_1.2',.06,.03,1)
    for i in range(5): grille(E_,cyls(s_(.75),-48.6-1.7*i if i<2 else -65.0+1.*(i-4),AR),1.8,.8,5)
    S=cyls(s_(-.5),-50.,AR); patch(E_,S,rrect(3.4,4.0,.35,4),LG,.08,.1,1); patch(E_,S,rrect(3.0,3.6,.3,4),'etch',.09,.03,3,d=.7); word(E_,cyls(s_(.42),-49.4,AR),'DRV-01',4.2,.95,.02,up=(1,0),nu=10); window(E_,cyls(s_(.10),-59.4,AR),.9,1.5,lit=False); window(E_,cyls(s_(.10),-61.4,AR),.9,1.5,lit=False)
    # coolant mains from the core to the collar
    for j,(a,m) in enumerate(((1.20,'steel'),(1.27,'steel'),(-.86,'PLAIN_a7b0b8_.35_0'),(-.93,'PLAIN_c5763a_.4_0'))): r=.13 if j<2 else .17; S=cyls(s_(a),-57.,AR); E_.tube([(CR+.1)*V((cos(s_(a)),0,sin(s_(a))))+V((0,-41.6,0)),(CR+.12)*V((cos(s_(a)),0,sin(s_(a))))+V((0,-42.3,0)),S(0,11.0,.45),S(0,10.4,.32),S(0,8.,.30),S(0,0,.30),S(0,-9.5,.30),S(0,-12.4,.30),S(0,-13.4,-.3)],r,m,10,smoothn=4); [E_.box(S(0,q,.17),(.5,.2,.34),'darkmetal',.03,1,rot=(0,pi/2-s_(a),0)) for q in(8.6,5.5,-4.6,-7.,-9.8,-12.)]
crumbs(E_,AR,-69,-47,0,2*pi,70,keep=lambda a,y:any(abs((a-c+pi)%(2*pi)-pi)*AR<w and abs(y-q)<l for c,q,w,l in([(b,-61.,3.6,3.6) for b in(pi/2,7*pi/6,11*pi/6)]+[(.14,-50.2,1.4,2.2),(pi-.14,-50.2,1.4,2.2),(.75,-56.,1.6,12),(pi-.75,-56,1.6,12),(-.5,-50,2.4,2.8),(pi+.5,-50,2.4,2.8),(.42,-49.4,1.2,2.9),(pi-.42,-49.4,1.2,2.9),(1.23,-57,1.2,14),(pi-1.23,-57,1.2,14),(-.9,-57,1.2,14),(pi+.9,-57,1.2,14)])),seed=8)
# ================================================================ stern
Z=P_('XZ')
if 1:
    # drive collar: ribbed drum, an outer hoop on eight legs, four conventional engines between them
    Z.lathe([(8.86,-70.6),(8.5,-70.8),(8.5,-71.3),(8.75,-71.4),(8.75,-71.9),(8.5,-72.),(8.5,-72.5),(8.75,-72.6),(8.75,-73.1),(8.5,-73.2),(8.5,-73.7),(8.75,-73.8),(8.75,-74.3),(8.45,-74.45),(7.9,-75.2),(7.2,-75.7),(6.9,-75.75)],'ceram#aab2ba',N(96),'y',cap=False)
    HR=12.1; pr=[(HR+.72*cos(a)*1.0,-73.4+1.25*sin(a)) for a in [2*pi*i/16 for i in range(16)]]; Z.lathe(pr+[pr[0]],W,N(120),'y',cap=False); Z.lathe([(HR+.70,-73.55),(HR+.76,-73.5),(HR+.76,-73.3),(HR+.70,-73.25)],RED,N(120),'y',cap=False); Z.lathe([(HR-.735,-73.65),(HR-.75,-73.4),(HR-.735,-73.15)],CY,N(120),'y',cap=False)
    for i in range(16):
        a=(i+.5)*pi/8; 
        with on(Z,-73.4,a,HR+.72): Z.box((0,0,.02),(.8,1.3,.16),LG if i%2 else GR,.04,2); LO or [Z.box((0,-.4+.2*j,.11),(.6,.07,.05),'darkmetal',.01,1) for j in range(5)]
    for i in range(8):
        a=i*pi/4+pi/8; c,s=cos(a),sin(a); f=lambda r,y,b=0.:(r*c-b*s,y,r*s+b*c)
        for b in(-.42,.42): Z.tube([f(8.4,-71.6,b),f(HR-.6,-73.2,b*.7)],.15,'steel',9); Z.tube([f(8.4,-74.1,b),f(HR-.6,-73.7,b*.7)],.11,'steel',8)
        Z.tube([f(8.5,-72.9),f(HR-.65,-73.45)],.20,'ceram#c9d0d6',10); Z.tube([f(8.6,-72.2,.75),f(9.8,-72.4,.95),f(11.0,-73.0,.95),f(HR-.4,-73.3,.8)],.085,'PLAIN_c5763a_.4_0',8,smoothn=5); Z.tube([f(8.6,-72.2,-.75),f(9.8,-72.5,-.95),f(11.0,-73.1,-.95),f(HR-.4,-73.4,-.8)],.085,'PLAIN_a7b0b8_.35_0',8,smoothn=5)
    ENG=[]
    for i in range(4):
        a=i*pi/2+pi/4*0; c=(9.95*cos(a),-74.0,9.95*sin(a)); bell(Z,c,.95,2.3,'y',-1); Z.cyl((c[0],-73.4,c[2]),.62,1.3,'steel',20,'y',.06); Z.box((8.9*cos(a),-73.5,8.9*sin(a)),(1.2,.9,.9),'darkmetal',.08,2,rot=(0,-a,0)); ENG.append(c)
        [Z.tube([(c[0]*.90+q*sin(a)*.4,-72.6,c[2]*.90-q*cos(a)*.4),(c[0]+q*sin(a)*.55,-72.9,c[2]-q*cos(a)*.55),(c[0]+q*sin(a)*.45,-73.9,c[2]-q*cos(a)*.45)],.05,'PLAIN_b0713a_.35_0',7,smoothn=4) for q in(-1,1)]
    # the field nozzle: shell of petals, three steps inwards, vanes like a fan, and a heart that lies deep
    prf=[(6.9,-75.75),(6.55,-76.1),(6.4,-76.6),(6.6,-77.6),(7.0,-79.2),(7.35,-81.2),(7.55,-83.4),(7.6,-84.6)]; Z.lathe(prf,'ceram#8b939c',N(96),'y',cap=False)
    for i in range(24): # outer petals, each a plate of its own
        a=(i+.5)*pi/12; h_=pi/12*.46; Z.grid(lambda u,v:tuple(q for q in((lambda r,y,b:(r*cos(b),y,r*sin(b)))(np.interp(v,[0,.06,.5,.94,1],[6.75,6.92,7.45,7.86,7.78]),np.interp(v,[0,1],[-77.2,-86.0]),a+h_*(2*u-1)*(1-.06*v)))),4,8,W if i%2 else WP); Z.grid(lambda u,v:tuple((lambda r,y,b:(r*cos(b),y,r*sin(b)))(np.interp(v,[0,.5,1],[6.62,7.28,7.62]),np.interp(v,[0,1],[-77.2,-86.0]),a+h_*(2*u-1)*(1-.06*v))),4,6,'darkmetal')
        for e in(-1,1): Z.grid(lambda u,v:tuple((lambda r,y,b:(r*cos(b),y,r*sin(b)))(np.interp(v,[0,.5,1],[6.62,7.28,7.62])+u*(.18+.10*sin(v*pi)),np.interp(v,[0,1],[-77.2,-86.0]),a+h_*e*(1-.06*v))),1,6,LG)
        with on(Z,-78.4,a,7.12): Z.box((0,0,.10),(.36,1.5,.2),'steel',.04,2); Z.cyl((0,.9,.10),.13,.5,'darkmetal',12,'x'); Z.cyl((0,-1.2,.16),.07,1.6,'steel',10,'y')
        if i%6==2:
            with on(Z,-82.3,a,7.66,rz=0): Z.box((0,0,.03),(.9,1.2,.05),GR,.02,1); Z.box((0,0,.062),(.8,.35,.004),f'DECAL_{i//6+1}',0,uvr=(0,0,1,1),face='+z')
    Z.lathe([(7.45,-84.9),(6.9,-84.0),(6.7,-82.4),(6.35,-82.3),(6.3,-81.0),(5.7,-80.9),(5.6,-79.7),(4.9,-79.6),(4.8,-78.4)],'darkmetal',N(96),'y',cap=False)
    for r,y,q,m in((7.45,-84.9,.12,'steel'),(6.72,-82.36,.09,'PLAIN_c5763a_.35_0'),(6.32,-80.95,.08,'steel'),(5.62,-79.65,.08,'PLAIN_c5763a_.35_0'),(4.8,-78.5,.14,'steel')): Z.torus((0,y,0),r,q,m,N(80),9,'y')
    for i in range(36): # light pipes between the steps
        a=i*pi/18; Z.tube([(6.52*cos(a),-82.34,6.52*sin(a)),(6.33*cos(a),-81.1,6.33*sin(a))],.045,CY if i%3 else 'steel',6); Z.tube([(5.95*cos(a),-80.92,5.95*sin(a)),(5.66*cos(a),-79.8,5.66*sin(a))],.045,'steel',6)
    Z.lathe([(4.8,-78.4),(4.6,-77.2),(3.6,-76.4),(0,-76.2)],'PLAIN_1a1f26_.5_0',N(64),'y',cap=False)
    F=P_('A_xfan',origin=(0,-79.0,0)) # guide vanes: they turn when the field is made
    for i in range(16):
        a=i*pi/8; F.grid(lambda u,v:(lambda r,t:((r)*cos(a+t),.55*sin((u-.5)*1.5)+.1*v,(r)*sin(a+t)))(1.75+2.95*v,(u-.5)*.30*(1.25-.6*v)+.28*v),5,8,'steel'); F.grid(lambda u,v:(lambda r,t:((r)*cos(a+t),.55*sin((u-.5)*1.5)+.1*v-.05,(r)*sin(a+t)))(1.75+2.95*v,(u-.5)*.30*(1.25-.6*v)+.28*v),5,8,'darkmetal')
    F.lathe([(1.35,-.5),(1.75,-.45),(1.8,.3),(1.6,.45),(1.35,.4)],'steel',N(48),'y',cap=False); F.torus((0,.05,0),4.72,.10,'steel',N(72),8,'y')
    H=P_('XZH') # the heart, lit by the drive alone
    H.lathe([(1.36,-78.6),(1.30,-78.2),(1.0,-77.6),(.5,-77.3),(0,-77.2)],'EMIT_9fe8ff_6',N(40),'y',cap=False); H.torus((0,-78.3,0),2.55,.16,'EMIT_5fc8ff_4',N(64),10,'y'); H.torus((0,-77.4,0),3.75,.10,'EMIT_5fc8ff_4',N(64),8,'y')
    for i in range(3): a=i*2*pi/3+pi/2; Z.tube([(4.75*cos(a),-78.2,4.75*sin(a)),(1.3*cos(a),-77.9,1.3*sin(a))],.14,'steel',10)
    # cupola for the yard's tunnel and stern lights
    for a in(pi/2,): lampd(Z,cyls(a,-73.4,HR+.74),'fff4e0',.16)
# ================================================================ field ring: made once, used twice. Axis y, middle at the origin
Rg=P_('XR')
if 1:
    c=lambda cx,cy,rx,ry,a0,a1,n:[(cx+rx*cos(a0+(a1-a0)*i/n),cy+ry*sin(a0+(a1-a0)*i/n)) for i in range(n+1)]; w=RH
    inn=[(RI,-4.75),(RI,-4.55),(RI+.14,-4.53),(RI+.14,-4.07),(RI,-4.05),(RI,-3.9),(RI,0),(RI,3.9),(RI,4.05),(RI+.14,4.07),(RI+.14,4.53),(RI,4.55),(RI,4.75)]
    P=inn+c(RI+1.25,w-1.25-.35,1.25,1.25,pi,pi/2,8)[0:]+c(33.1,w-1.6,1.9,1.6,pi/2,pi/2-.5,3)+c(RO-2.9,w-2.9,2.62,2.62,pi/2-.45,.10,9)+[(RO-.16,2.4),(RO-.04,1.2),(RO,0),(RO-.04,-1.2),(RO-.16,-2.4)]+c(RO-2.9,-w+2.9,2.62,2.62,-.10,-pi/2+.45,9)+c(33.1,-w+1.6,1.9,1.6,-pi/2+.5,-pi/2,3)+c(RI+1.25,-w+1.25+.35,1.25,1.25,-pi/2,-pi,8)
    Rg.lathe(P+[P[0]],W,N(216),'y',cap=False)
    rl=next(i for i in range(len(P)) if P[i][0]>34.9 and P[i][1]>4); r0,y0=P[rl]; Rg.lathe([(r0-.30,y0+.20),(r0-.24,y0+.27),(r0+.14,y0-.10),(r0+.20,y0-.22),(r0+.12,y0-.30)],RED,N(216),'y',cap=False)
    Si=lambda a:lambda s,t,h:((RI-h)*cos(a+s/RI),t,(RI-h)*sin(a+s/RI)); So=lambda a,t0=0.:lambda s,t,h:((np.interp(abs(t0+t),[0,1.2,2.4,3.4,4.2],[RO,RO-.04,RO-.16,RO-.42,RO-.95])+h)*cos(a-s/RO),t0+t,(np.interp(abs(t0+t),[0,1.2,2.4,3.4,4.2],[RO,RO-.04,RO-.16,RO-.42,RO-.95])+h)*sin(a-s/RO))
    for i in range(24):
        a=(i+.5)*2*pi/24; near=min(abs((a-b+pi)%(2*pi)-pi) for b in(pi/2,7*pi/6,11*pi/6))<.12
        if not near: slot(Rg,Si(a),1.15,.42)
        if LO: continue
        b=a+pi/24; Rg.tube([Si(b)(0,-3.85,0),Si(b)(0,3.85,0)],.02,GR,4); Rg.tube([So(b)(0,-4.1,0.0),So(b)(0,-2.4,.0),So(b)(0,0,.0),So(b)(0,2.4,0.0),So(b)(0,4.0,0.0)],.02,GR,4)
        if i%2 and not near: patch(Rg,Si(a+.065),rrect(1.5,1.3,.08,2),LG,.03,.03,1); patch(Rg,lambda s,t,h,a=a:Si(a-.06)(s,t+2.4,h),rrect(1.2,.8,.08,2),GR,.03,.03,1)
        if i%2==0: slot(Rg,So(a,3.0),.95,.30)
        if i%6==1: port(Rg,So(a,.4),.95)
        if i%6==4: grille(Rg,So(a,-1.0),1.6,1.4,7); word(Rg,So(a,1.2),f'COIL {i//6+1}',2.0,.45,.02)
        if i%4==3: lid(Rg,So(a,-2.2),1.6,1.2,m=LG)
        if i%8==6: patch(Rg,So(a+.03,-.2),rrect(3.4,2.6,.2,3),WP,.035,.05,1); rail(Rg,So(a,-.2),[(-2.1,-1.2),(-2.1,0),(-2.1,1.2)])
    # flanks: long quiet plates parted by seams, and lamps
    for i in range(12): a=(i+.25)*pi/6; LO or [Rg.tube([(r*cos(a),y,r*sin(a)) for r,y in P if (y*sd>3.2 and r>RI+.02)],.022,GR,4) for sd in(-1,1)]
    for a in(0,pi/2,pi,1.5*pi): lampd(Rg,So(a+.09),'fff4e0',.12)
    # struts at the top and to both sides below: two tubes in one skin, a skirt where they stand on the hull, a collar in the ring
    for k,a in enumerate((pi/2,7*pi/6,11*pi/6)):
        with Rg.at(ry=pi/2-a): # local z outwards
            prs=[(9.45,3.3,2.7),(9.9,2.9,2.35),(10.5,2.45,1.95),(11.4,2.12,1.62),(13,1.98,1.46),(18,1.80,1.34),(24,1.64,1.24),(28.4,1.56,1.18),(29.4,1.75,1.36),(30.1,2.3,1.9),(30.62,2.9,2.5)]
            def st(u,v,g=0.):
                i=v*(len(prs)-1); j=min(len(prs)-2,int(i)); q=i-j; z,rx,ry=(mixv(prs[j][n],prs[j+1][n],q) for n in range(3)); b=u*2*pi; pinch=1-.16*max(0,1-abs(cos(b))*2.6)*sst(9.9,12,z)*(1-sst(28.4,30,z)); return((ry+g)*cos(b+pi/2)*(1),(rx+g)*sin(b+pi/2)*(1),z) if 0 else ((ry+g)*sin(b)*(1-.0*pinch)*(pinch if abs(cos(b))<.38 else 1),(rx+g)*cos(b),z)
            Rg.grid(st,N(40),N(40),W,closed_u=True)
            for z,h in((12.2,.05),(17.0,.03),(22.6,.03),(27.6,.05)): v=np.interp(z,[p_[0] for p_ in prs],np.linspace(0,1,len(prs))); Rg.tube([st(i/32,v,.0) for i in range(32)],h,GR if h<.04 else LG,5,closed=True)
            if not LO:
                for j,(z,e) in enumerate(((14.4,1),(15.6,1),(20.2,-1),(25.0,1),(21.4,1),(16.8,-1))): S=lambda s,t,h,z=z,e=e:(e*(np.interp(z+t,[p_[0] for p_ in prs],[p_[2] for p_ in prs])+h),s,z+t); [lambda:lid(Rg,S,.8,.8),lambda:slot(Rg,S,.2,.7),lambda:grille(Rg,S,.9,.9,5)][j%3]()
                word(Rg,lambda s,t,h:(np.interp(18.6+t,[p_[0] for p_ in prs],[p_[2] for p_ in prs])+h,s,18.6+t),'ABC'[k],.9,.9,.02); Rg.tube([(1.62,.8,12.),(1.42,.75,20.),(1.26,.7,28.2)],.05,'steel',7); Rg.tube([(1.62,.95,12.),(1.42,.9,20.),(1.26,.85,28.2)],.035,'PLAIN_c5763a_.4_0',6)
                # inspection lamp on a swivel, as in picture 01
                Rg.box((0,2.35,12.6),(.5,.5,.34),'darkmetal',.05,2); Rg.cyl((0,2.85,12.6),.34,.7,'darkmetal',18,'y',.05); Rg.torus((0,3.2,12.6),.33,.05,'brass',20,8,'y'); Rg.cyl((0,3.19,12.6),.27,.03,'EMIT_fff4e0_4',18,'y')
XL=P_('XRL') # light behind the inner wall: 72 pieces to each strip, u = place round the ring
for q in(-4.3,4.3):
    n=72
    for i in range(n): a0=2*pi*(i+.09)/n; a1=2*pi*(i+.91)/n; XL.grid(lambda u,v:((RI+.10)*cos(a0+(a1-a0)*u),q-.17+.34*v,(RI+.10)*sin(a0+(a1-a0)*u)),3,1,CY,uvfn=lambda u,v:((i+.09+.82*u)/n,v if q>0 else v+1))
# ================================================================ capsules above and below
Kp=P_('XK')
def capsule(p,y,sg):
    with p.at(0,y,0,rx=0 if sg>0 else pi):
        z0=CR-.75; p.lathe([(4.5,z0-.6),(4.5,z0+.9),(4.3,z0+1.05),(4.1,z0+1.1)],GR,N(56),cap=False); p.lathe([(4.1,z0+1.05),(4.9,z0+1.35),(5.32,z0+2.0),(5.40,z0+2.35),(5.38,z0+3.0),(5.18,z0+4.4),(4.80,z0+6.0),(4.22,z0+7.6),(3.45,z0+9.1),(2.5,z0+10.3),(1.45,z0+11.1),(.6,z0+11.45),(0,z0+11.5)],W,N(72),cap=False)
        for h,m in((2.42,RED),(2.62,NVY)): p.torus((0,0,z0+h),5.41,.045,m,N(72),6)
        R=lambda h:float(np.interp(h,[2.35,3.0,4.4,6.0,7.6,9.1,10.3],[5.40,5.38,5.18,4.80,4.22,3.45,2.5]))
        def Sk(a,h0): return lambda s,t,h:((R(h0+t)+h)*cos(a+s/R(h0)),(R(h0+t)+h)*sin(a+s/R(h0)),z0+h0+t)
        for i in range(6): a=i*pi/3+.2; window(p,Sk(a,5.0),.55,.55); LO or p.tube([Sk(a+pi/6,2.7+.5*j)(0,0,.0) for j in range(16)],.016,GR,4)
        if not LO:
            p.torus((0,0,z0+8.4),R(8.4)+.0,.02,GR,56,5); lid(p,Sk(1.6,4.4),1.7,2.2); word(p,Sk(1.6,7.0),'SURVEY 1' if sg>0 else 'SURVEY 2',2.6,.5,.02); [slot(p,Sk(i*pi/4+.5,3.3),.6,.16) for i in range(8)]; rail(p,Sk(2.0,4.6),[(0,-1),(0,0),(0,1)])
            for i in range(12): a=i*pi/6; p.box((4.55*cos(a),4.55*sin(a),z0+.3),(.2,.7,.7),LG,.04,1,rot=(0,0,a))
capsule(Kp,-1.2,1); capsule(Kp,3.6,-1)
# ================================================================ side cradles
T=P_('XT'); T2=P_('XT2')
def cradle(p,sd):
    X=sd*TX; out=0. if sd>0 else pi; s_=lambda a:a if sd>0 else pi-a
    for up in(1,-1):
        z=up*TZ
        with p.at(X,0,z):
            p.lathe([(TR,-34.0),(TR,-28.0),(TR,-20.),(TR,-10.),(TR,-1.4)],W,N(80),'y',cap=False)
            p.lathe([(TR,-1.4),(TR+.02,-1.36),(TR+.10,-1.3),(TR+.10,-.95),(TR+.02,-.9),(TR-.05,-.86)],LG,N(80),'y',cap=False); p.lathe([(TR-.05,-.86),(TR-.05,-.30)],BK,N(80),'y',cap=False)
            for i in range(N(44)): a=2*pi*i/N(44); p.box(((TR-.02)*cos(a),-.58,(TR-.02)*sin(a)),(.10,.54,.14),'darkmetal',.0,1,rot=(0,-a,0))
            nose=[(TR*sqrt(max(0.,1-(q/4.75)**2.05)),q-.30) for q in np.linspace(0,4.75,22)]; vis=(sd>0 and up>0); hexp=(sd<0 and up>0)
            if vis:
                # black visor: a lying pane from ear to ear with a bright frame
                def nm(u,v): th=u*2*pi; r,y=np.interp(v*21,range(22),[q[0] for q in nose]),np.interp(v*21,range(22),[q[1] for q in nose]); X_,Z_=r*cos(th),r*sin(th); az=atan2(X_,y+.3); zz=Z_-.35; e=1.05*(1-max(0.,(abs(az)-1.0)/.42)**2) if abs(az)<1.42 else 0; return BK if abs(zz)<e else W
                def nf(u,v): j=v*21; k=min(20,int(j)); q=j-k; r=mixv(nose[k][0],nose[k+1][0],q); y=mixv(nose[k][1],nose[k+1][1],q); th=u*2*pi; return(r*cos(th),y,r*sin(th))
                p.grid(nf,N(96),N(63),W,closed_u=True,mfn=nm,cut=True)
                def bl(az,zz):
                    lo,hi=0.,21.
                    for _ in range(24):
                        j=(lo+hi)/2; k=min(20,int(j)); q=j-k; r=mixv(nose[k][0],nose[k+1][0],q); y=mixv(nose[k][1],nose[k+1][1],q); X_=sqrt(max(0,r*r-zz*zz))
                        if atan2(X_,y+.3)>abs(az): lo=j
                        else: hi=j
                    return (math.copysign(X_,az),y,zz)
                L=[(-1.42+2.84*i/60) for i in range(61)]; g=lambda az:1.05*(1-max(0.,(abs(az)-1.0)/.42)**2); p.tube([bl(a,.35+g(a)) for a in L]+[bl(a,.35-g(a)) for a in L[::-1]],.06,LG,6,closed=True)
                for a in(-.5,.0,.5): p.tube([bl(a,.35+g(a)*q) for q in(-.96,-.5,0,.5,.96)],.03,'darkmetal',5)
            else: p.lathe(nose,W,N(80),'y',cap=False)
            if hexp:
                S=spher((0,-.30,0),4.62,(0,1,0)); H=ngon(2.35,6,0); 
                f=lambda s,t,h:(-s,4.45+.12*0-.035*(s*s+t*t)+h,t); patch(p,f,ngon(2.65,6,0),LG,.20,.16,1,d=1.); patch(p,f,H,'etch',.15,.03,4,d=.6); rim(p,f,H,.07,'brass',.17); rim(p,f,ngon(1.0,6,0),.04,'steel',.17); p.lathe([(.30,0),(.26,.10),(0,.13)],'EMIT_ff5a3a_6',18,c=(0,4.58,0),rot=(-pi/2,0,0),cap=False)
            if not vis and not hexp: # tracker dish and a cross of seams
                f=lambda s,t,h:(-s,4.38-.06*(s*s+t*t)+h,t); patch(p,f,circ(.62,24),LG,.10,.05,1); rim(p,f,circ(.62,24),.04,'steel',.10); p.cyl((0,4.75,0),.09,.7,'steel',10,'y'); p.lathe([(.05,0),(.35,.10),(.50,.28)],'brass',18,c=(0,4.7,0),rot=(-pi/2,0,0),cap=False)
            if not LO:
                for a in(pi/4,3*pi/4,5*pi/4,7*pi/4): p.tube([(q[0]*cos(a)*1.001,q[1],q[0]*sin(a)*1.001) for q in nose[:18]],.016,GR,4)
                for i in range(8): a=i*pi/4+.3; q=nose[7]; patch(p,cyls(a,q[1],q[0]-.02),rrect(.26,.26,.03,1),BK,.05,.02,1)
            p.lathe([(TR,-34.0),(TR-.1,-34.2),(4.2,-35.2),(3.2,-36.1),(1.6,-36.7),(0,-36.85)],WP,N(72),'y',cap=False); port(p,lambda s,t,h:(s,-36.85-h,t),.7)
            for y,h,w,m in((-33.4,.08,.6,LG),(-26.4,.05,.22,'steel'),(-17.8,.05,.22,'steel'),(-9.2,.05,.22,'steel'),(-22.6,.022,.42,NVY),(-14.6,.022,.42,NVY),(-13.7,.022,.20,NVY),(-31.8,.03,.12,RED),(-2.2,.03,.10,RED)): p.lathe([(TR-.02,y-w/2),(TR+h,y-w/2+.02),(TR+h,y+w/2-.02),(TR-.02,y+w/2)],m,N(80),'y',cap=False)
            hi=1. if up>0 else -1.; ang=lambda a:s_(a*hi) # a measured from the outboard side towards the free side
            for y in(-4.4,-6.6,-11.2,-24.4,-29.0,-31.): window(p,cyls(ang(.62),y,TR),.5,.95,lit=y in(-6.6,-29.0))
            for y in(-7.0,-20.2,-29.5):
                for i in range(12): patch(p,cyls(ang(.40),y+(i-6)*.24,TR),rrect(.34,.13,.03,1),HOLE,.012,.015,1)
            for y in(-12.4,-24.8): grille(p,cyls(ang(1.18),y,TR),1.0,2.2,10,'PLAIN_9a9a58_.5_0'); grille(p,cyls(ang(1.45),y,TR),.7,2.2,10,'PLAIN_9a9a58_.5_0')
            port(p,cyls(ang(.24),-16.2,TR),.95); lid(p,cyls(ang(.95),-20.4,TR),1.3,1.5); lid(p,cyls(ang(.95),-8.0,TR),1.3,1.5,m=LG); lid(p,cyls(ang(1.0),-28.6,TR),1.0,2.0,m=WP); 
            word(p,cyls(ang(.86),-16.2,TR),{(1,1):'HARROW CS-220',(1,-1):'TILLER CS-330',(-1,1):'SICKLE CS-110',(-1,-1):'WINNOW CS-440'}[(sd,up)],3.3,.40,.02,up=(1,0) if up>0 else (-1,0)); rail(p,cyls(ang(1.3),-18,TR),[(0,-9+3*i) for i in range(7)])
            if not LO: [mast(p,cyls(ang(1.55),y,TR)(0,0,0),(0,0,hi),1.5) for y in(-3.4,-13.2,-22.,-31.4)]
            crumbs(p,TR,-33,-3,ang(.1) if sd*hi>0 else ang(2.6),ang(2.6) if sd*hi>0 else ang(.1),46,keep=lambda a,y:any(abs(a-ang(c))*TR<w and abs(y-q)<l for c,q,w,l in((.5,-18,1.6,16),(1.3,-12.4,1.7,1.7),(1.3,-24.8,1.7,1.7),(.95,-20.4,1.1,1.4),(.95,-8,1.1,1.4),(1.0,-28.6,1.,1.6),(1.3,-18,.5,9.4),(.86,-16.2,.8,2.2))),seed=20+sd+3*up)
    # girders: one lengthwise between the tanks, running out fore and aft to the jets, four across to the hull
    ox=X+sd*2.6; truss(p,(X,-41.,0),(X,8.4,0),1.35,N(34),'ceram#cfd6dc',.085,.05,(0,0,1),False)
    for y in(-31.,-20.5,-10.,-1.8): truss(p,(sd*12.7,y,0),(X,y,0),1.5,3,'ceram#cfd6dc',.10,.055,(0,0,1),False); p.box((sd*13.0,y,0),(.5,2.3,2.3),LG,.1,2); [p.torus((X,y,q*TZ),TR+.13,.14,'ceram#cfd6dc',N(64),8,'y') for q in(-1,1)]; [p.tube([(X+e*1.0,y,0),(X+e*2.6,y,q*1.55)],.09,'steel',7) for e in(-1,1) for q in(-1,1)]
    for y in(8.4,-41.): f=1 if y>0 else -1; p.box((X,y+f*.2,0),(1.7,.4,1.7),'steel',.05,2); p.tube([(X,y+f*.3,0),(X+sd*2.2,y+f*.9,0)],.16,'steel',9); barrel(p,(X+sd*3.3,y+f*.9,0),(0,0,0),1.12); p.cyl((X+sd*2.35,y+f*.9,0),.3,.5,'darkmetal',14,'x',.03)
    # panels: dark cells in thin frames, leaning out from the girder; the name board ahead of them
    def panel(y0,y1,z0,z1,x0,x1,m):
        a=lambda u,v,h=0.:(X+sd*(mixv(x0,x1,v)+h*.8),mixv(y0,y1,u),mixv(z0,z1,v)+h*(.25 if z1<z0 else -.25)); p.grid(lambda u,v:a(u,v,.03),max(2,int(abs(y1-y0))),2,m); p.grid(lambda u,v:a(u,v,-.06),4,2,'darkmetal'); q=[a(0,0),a(1,0),a(1,1),a(0,1)]; p.tube(q,.09,'steel' if m!=W else LG,6,closed=True); [p.tube([a(u,0,.03),a(u,1,.03)],.03,'steel',5) for u in np.linspace(0,1,9)[1:-1]] if m!=W and not LO else None
        for u in(.12,.5,.88): p.tube([a(u,.5,-.06),(X+sd*.68,mixv(y0,y1,u),0)],.06,'steel',6); 
        return a
    panel(-33.6,-19.4,1.25,5.4,4.55,5.35,'solar'); a=panel(-18.8,-3.6,1.25,5.4,4.55,5.35,W); panel(-33.6,-18.9,-1.25,-5.4,4.55,5.35,'solar'); panel(-18.5,-3.6,-1.25,-5.4,4.55,5.35,'solar')
    bd=lambda s,t,h:a(.5+s/15.2,.5+t/4.2,.04+h); sg=1 if sd<0 else 1; word(p,lambda s,t,h:bd((s if sd>0 else -s),t+.62,h),'SOLSTICE',9.6,1.55,.015,up=(0,1),nu=8)
    fl=(1 if sd>0 else -1); S2=lambda cx,cy:lambda s,t,h:bd(fl*(cx+s),cy+t,h)
    word(p,S2(-3.2,-1.35),'DRV-01',2.6,.7,.015)
    if not LO:
        # her own badges: a rising half sun, a sheaf, a compass, a star with its twin
        patch(p,S2(1.0,-1.25),circ(.62,28),NVY,.012,.02,1); patch(p,S2(1.0,-1.36),[(.4*cos(pi*i/12),.4*sin(pi*i/12)) for i in range(13)],'PLAIN_e8a13c_.4_0',.02,.02,1); [line(p,S2(1.0,-1.36),[(.44*cos(q),.44*sin(q)),(.56*cos(q),.56*sin(q))],.014,'PLAIN_e8a13c_.4_0',.022) for q in(.3,.8,1.3,1.84,2.34,2.84)]
        patch(p,S2(2.5,-1.25),ngon(.6,6,.52),'PLAIN_c9502c_.4_0',.012,.02,1); patch(p,S2(2.5,-1.25),ngon(.34,3,pi/2),W,.02,.02,1); patch(p,S2(4.0,-1.25),circ(.58,28),'PLAIN_2f7f86_.4_0',.012,.02,1); patch(p,S2(3.86,-1.18),circ(.24,18),'PLAIN_e8764a_.4_0',.02,.02,1); patch(p,S2(4.24,-1.42),circ(.13,14),'PLAIN_c2452c_.4_0',.02,.02,1); patch(p,S2(5.4,-1.25),rrect(.95,.8,.05,1),NVY,.012,.02,1); patch(p,S2(5.4,-1.25),ngon(.28,4,0),'PLAIN_e8d9a8_.4_0',.02,.02,1)
        # lines and boxes along the girder
        r=random.Random(31+sd)
        for i in range(26): y=-38+i*1.75; p.box((X+r.uniform(-.35,.35),y,r.uniform(-.3,.3)),(r.uniform(.4,.9),r.uniform(.5,1.2),r.uniform(.3,.7)),r.choice(['darkmetal','steel',LG,GR,'brass']),.04,1)
        for q,m in((.45,'PLAIN_c5763a_.4_0'),(-.45,'PLAIN_a7b0b8_.35_0'),(.2,'rubber')): p.tube([(X+q,-40,.62),(X+q,-20,.66),(X+q,7.6,.62)],.06,m,6)
    lampd(p,lambda s,t,h:(X+sd*(3.3+s*0)+t,9.3+s,1.5+h),'36ff7a' if sd>0 else 'ff3a2a',.12)
cradle(T,1); cradle(T2,-1)
# ---------------------------------------------------------------- done
for n,l in(('P_hatch_p',(-NR,31,-1.6)),('P_hatch_s',(NR,31,-1.6)),('P_bridge',(0,58,2.4)),('P_core',(0,-78,0)),('P_ring_f',(0,RY[0],0)),('P_ring_a',(0,RY[1],0)),*[(f'P_eng{i}',(e[0],-76.3,e[2])) for i,e in enumerate(ENG)],*[(f'P_pod{i+1}',(0,c,-CR)) for i,c in enumerate(PODY)],*[(f'P_rcs{i}',(sd*(TX+3.3),y,0)) for i,(sd,y) in enumerate(((1,9.3),(-1,9.3),(1,-41.9),(-1,-41.9)))]): empty(n,l)
OB=[p.build(40) if p.name not in('XR','XB') else p.build(34) for p in O]
# the saucer's skin passes under the casing of the bridge, right through the rooms there: bridge stair, bow spine, astrometry, field operations (boxes as in sola.py, doorways included)
for o in OB:
    if o.name in('XB','XBC'): carve(o,[(1.58,6.42,37.98,50.12,-1.62,5.02),(-1.62,1.62,34.13,50.17,-1.62,1.32),(-6.52,6.52,50.13,63.0,-1.62,1.52),(-8.22,-1.58,37.98,49.02,-1.62,1.42)])
print('EXPORT tris',{o.name:sum(len(f.vertices)-2 for f in o.data.polygons) for o in OB})
for n in('XR','XRL'): bpy.data.objects[n].location=(0,RY[0],0)
if arg('ao'): R2=bpy.data.objects['XR'].copy(); bpy.context.scene.collection.objects.link(R2); R2.name='tmpR'; R2.location=(0,RY[1],0); bake_ao([o for o in OB if not o.name.startswith(('GLASS','XRL','XZH'))],int(os.environ.get('SPP',10)),3.0); bpy.data.objects.remove(R2)
if arg('shot'):
    R2=[]
    for n in('XR','XRL'): q=bpy.data.objects[n].copy(); bpy.context.scene.collection.objects.link(q); q.location=(0,RY[1],0); R2.append(q)
    V_={'a':((74,142,62),(0,8,-2),36),'b':((-40,118,16),(-4,40,1),44),'c':((78,28,16),(8,-8,0),34),'d':((52,-140,40),(0,-62,0),40),'e':((10,-112,7),(0,-76,0),36),'f':((0,86,10),(0,62,3),30),'g':((40,60,-60),(0,-6,-8),32),'h':((24,40,5),(9,27,0),30),'i':((34,-9,6),(19,-12,2.5),26),'j':((9,-4,-30),(0,-12,-12),30),'k':((-14,52,14),(-8,18,5),26)}
    for k,(c,l,le) in V_.items():
        if arg('v'+k) or arg('vall'): render(os.environ['SCR']+f'/sol_{k}.jpg',c,l,le,(960,720),int(os.environ.get('RS',10)),sky=(.10,.14,.22),sky_e=.55,sun_e=4.2)
    [bpy.data.objects.remove(q) for q in R2]
if not arg('noexp'): export('solstice_lo' if LO else 'solstice')
