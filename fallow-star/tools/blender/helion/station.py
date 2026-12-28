"""A station of the Aurelia Maglev on its viaduct, one sector long. STB: ground, hall, platforms. RFA folded, RFB ribs of a whale, RFC blades: three roofs. CLO: closes the way out of a platform where no bridge joins. SEG: a length of free track.
station.py [shot roof=B v=a] -> raw/hel_station.glb, src/helion/station.json"""
from hf import *
MAIN=__name__=='__main__'; MAIN and reset(); OUT=[]; L=2*4600*math.tan(.6*pi/180); H=L/2; P=17.5; K=RG/(RG-P); G0=.02; UP=P-G0; BOOK={}
DOORS=[(c+d)*K for c in(-33.9,-11.3,11.3,33.9) for d in(-5.65,5.65)]
def deck(b,x0,x1,y0,y1): b.poly([(x0,y0,P),(x1,y0,P),(x1,y1,P),(x0,y1,P)],STO); b.poly([(x0,y0,P-.55),(x1,y0,P-.55),(x1,y1,P-.55),(x0,y1,P-.55)],WD,True); b.col(((x0+x1)/2,(y0+y1)/2,P-.275),(x1-x0,y1-y0,.55))
def edgewall(b,q,P=P,tag=()):
    """the wall of glass at the edge of a platform, open where the train's doors stand; tag: line and way, where more than one line calls"""
    w=.85; Y=5.42; X=sorted(DOORS); E=[-H+.3]+[v for d in X for v in(d-w,d+w)]+[H-.3]
    for x0,x1 in zip(E[0::2],E[1::2]):
        c=(x0+x1)/2; l=x1-x0; b.sheet(A([(x0,Y,P+.12),(x0,Y,P+2.3)],[(x1,Y,P+.12),(x1,Y,P+2.3)]),GL,None,False); b.boxes([(c,Y,P+.06)],[(l,.12,.12)],W2); n=max(1,round(l/1.7)); b.boxes([(x0+(x1-x0)*i/n,Y,P+1.2) for i in range(n+1)],[(.07,.12,2.3)],W2); b.col((c,Y,P+1.3),(l,.12,2.6)); q==0 and b.boxes([(c,Y+.006*k,P+1.45) for k in(1,-1)],[(l-.1,.004,.05)],LIN)
    b.boxes([(0,Y,P+2.48)],[(L-.6,.26,.36)],W2,bev=.03); b.boxes([(0,Y+.135,P+2.33)],[(L-.7,.02,.03)],CYA); b.col((0,Y,P+2.48),(L-.6,.26,.36))
    for i,d in enumerate(X):
        fx(b,'psd',(d,Y,P),pi/2,i,*tag)
        if q==0: b.boxes([(d,Y+.72,P+.004)],[(1.7,.9,.008)],YEL); b.boxes([(d+k*.5,Y+1.55,P+.004) for k in(-1,1)],[(.10,.7,.006)],LIN); b.boxes([(d,Y+.134,P+2.50)],[(.9,.012,.16)],DK); fx(b,'scr',(d,Y+.142,P+2.50),pi/2,'car',.86,.12,i)
    b.boxes([(0,Y+.55,P+.005)],[(L-.8,.10,.010)],LIN); b.boxes([(0,Y+2.4,P+.005)],[(L-6,.30,.010)],YEL)
def half(b,q,s,inn=False):
    """the platform at y > 0 and its ways up; the other one is the same turned half round"""
    with b.at((0,0,0),Rz(0 if s>0 else pi)):
        y0,y1,ya,yb=5.23,14.8,10.05,13.55; xe,xs=-38.4,38.4; et=xe+escrun(UP); st=xs-strun(UP,2); E0,E1,S0,S1=-34.,et+1.24,st,34.
        for a in((-H,H,y0,ya),(-H,H,yb,y1),(-H,E0,ya,yb),(E1,S0,ya,yb),(S1,H,ya,yb)): deck(b,*a)
        b.boxes([((E0+E1)/2,y,P-.275) for y in(ya-.03,yb+.03)]+[((S0+S1)/2,y,P-.275) for y in(ya-.03,yb+.03)],[(E1-E0,.06,.56)]*2+[(S1-S0,.06,.56)]*2,W2); b.boxes([(x,(ya+yb)/2,P-.275) for x in(E0,E1,S0,S1)],[(.06,yb-ya,.56)],W2); b.boxes([(0,y0+.03,P-.30)],[(L,.10,.60)],W2); b.boxes([(0,y1+.03,P-.30)],[(L,.10,.72)],W)
        for sx in(1,-1): b.boxes([(sx*(H-.12),(y0+y1)/2,P-.30)],[(.24,y1-y0,.62)],W); b.boxes([(sx*(H-.14),6.05,P-1.75)],[(.28,1.9,2.9)],W)
        if q==2: b.sheet(A([(xe,ya,0),(xe,yb,0)],[(et,ya,P),(et,yb,P)]),D,None,False); b.sheet(A([(xs,ya,0),(xs,yb,0)],[(st,ya,P),(st,yb,P)]),D,None,False); b.boxes([(0,5.42,P+1.3)],[(L,.10,2.6)],'GLASS_dark'); return
        # ways up: two moving stairs, a stone stair, a lift
        esc(b,q,(xe,11.02,G0),0,UP,1); esc(b,q,(xe,12.58,G0),0,UP,-1); stair(b,q,(xs,11.8,G0),pi,UP,3.0,2); well(b,E0,E1,ya,yb,P,'yYx'); well(b,S0,S1,ya,yb,P,'yYX'); lift(b,q,(-44.2,12.3,G0),0,[0.,UP],['Street','Platform'],top=3.2)
        edgewall(b,q)
        # the outer wall, with a way out in the middle
        for x0,x1 in((-H,-1.7),(1.7,H)): b.boxes([((x0+x1)/2,y1-.05,P+.45)],[(x1-x0,.16,.90)],W2,bev=.02); glasswall(b,q,(x0,y1-.05),(x1,y1-.05),P+.9,P+2.9,3.0,1,t=.07); b.col(((x0+x1)/2,y1-.05,P+.5),(x1-x0,.2,1.))
        Y=5.42
        for sx in(() if inn else(1,-1)): b.boxes([(sx*(H-.1),(Y+y1)/2,P+.45)],[(.16,y1-Y,.9)],W2,bev=.02); glasswall(b,q,(sx*(H-.1),Y+.1),(sx*(H-.1),y1),P+.9,P+2.9,3.0,1,t=.07); b.col((sx*(H-.1),(Y+y1)/2,P+.5),(.2,y1-Y,1.))
        # soffit light, light over the platform
        b.boxes([(x,7.6,P-.58) for x in np.arange(-42,43,12)],[(9,.16,.06)],WHT); b.boxes([(x,14.2,P-.58) for x in np.arange(-42,43,12)],[(9,.16,.06)],WHT)
        for x in(-36,-20,-4,12,28,42): bulb(b,(x,8.,P+3.6))
        for x in(-30,-10,10,30): bulb(b,(x,8.,P-2.2))
        if q: b.boxes([(x,9.7,P+.5) for x in(-27,-13,13,27)],[(3.4,.6,.9)],TEA); return
        for x,n in((-29.5,6),(-18,6),(12.5,5),(22,6)): seats(b,q,(x,9.62,P),-pi/2,n)
        for x in(-24,-9.5,17,28): board(b,q,(x,7.7,P+3.25),0,2.6,.72,'dep',1.7)
        board(b,q,(1.2,7.7,P+3.25),0,.72,.72,'clock',1.7)
        for x in(-30,-15,18,34): plate(b,q,(x,y1-.14,P+1.95),-pi/2,4.6,.62,'name')
        for x in(-22.5,10,26): plate(b,q,(x,y1-.14,P+1.75),-pi/2,1.9,1.25,'map')
        for x,k in((-38.5,0),(-6.5,1),(42,2)): plate(b,q,(x,y1-.14,P+1.75),-pi/2,1.2,1.7,'poster',k)
        vend(b,q,(3.6,y1-.62,P),-pi/2); vend(b,q,(5.0,y1-.62,P),-pi/2,'PLAIN_dfe4e6_.4_.1'); bins(b,7.0,y1-.55,P,pi); b.cols.pop(); b.col((7.0,y1-.55,P+.5),(1.2,.5,1.))
        for x in(-40.6,37.2,44.5): palms(b,q,(x,y1-1.3,P))
        # a pillar to ask for help at
        with b.at((-1.4,9.3,P)): b.prism(rr(.34,.34,.08,3),0,2.1,W2,top=STL); b.boxes([(0,-.175,1.30)],[(.22,.02,.42)],DK,bev=.008); b.boxes([(0,-.18,1.90)],[(.26,.02,.14)],CYA); b.lathe([(.035,0),(.03,.02),(0,.022)],'EMIT_ff5a3c_2',12,(0,-.186,1.16),Rx(pi/2)); fx(b,'scr',(0,-.19,1.36),-pi/2,'help',.18,.24); b.col((0,0,1.05),(.34,.34,2.1)); fx(b,'use',(0,-.8,0),pi/2,'help')
        for i,(x,y) in enumerate(((-26,7.),(-12.5,8.3),(-2.5,7.4),(7.5,7.2),(15,8.2),(24,7.),(33,8.),(39,7.1))): npc(b,(x,y,P),-pi/2,'wait')
def base(q,inn=False):
    """inn: under the roof of Helix Central, without a front of its own and without the square"""
    b=Big(f'{"STH" if inn else "STB"}_{q}',21); hx,hy=46.6,15.2
    # the ground, the floor of the hall
    for x0,x1,y0,y1 in((-H,H,-40,-hy),(-H,H,hy,40),(-H,-hx,-hy,hy),(hx,H,-hy,hy))[2 if inn else 0:]: b.poly([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],PV)
    b.poly([(-hx,-hy,G0),(hx,-hy,G0),(hx,hy,G0),(-hx,hy,G0)],STO); b.cols+=[('box',(i*L/8,0,-.5),(L/8+.05,2*hy if inn else 80.1,1.+2*G0),0) for i in np.arange(8)-3.5] if inn else [('box',(0,0,-.5),(L+.1,80.1,1.+2*G0),0)]; q<2 and b.boxes([(0,s*3.4,G0+.003) for s in(1,-1)],[(2*hx-.6,.5,.006)],STD)
    viabody(b,q,-H,H,par=False); [viapillar(b,q,x,16.,.72) for x in(-22,22)]
    for s in(1,-1): half(b,q,s,inn)
    D3=[-4.2,0,4.2]; cut=[(x+hx-1.33,x+hx+1.33,2.88) for x in D3]
    if q==2: inn or wall(b,rect(2*hx,2*hy),0,P-.55,'GLASS_dark'); return b
    ZT=3.0 if inn else P-.55; ro=1 if inn else 5
    for s in(1,-1):
        glasswall(b,q,(-hx*s,-hy*s),(hx*s,-hy*s),G0,ZT,(3.0 if q==0 else 6.),ro,t=.14,cut=cut); glasswall(b,q,(s*hx,-hy*s),(s*hx,hy*s),G0,ZT,3.0 if q==0 else 6.,ro,t=.14)
        for x in D3: inn or sdoor(b,q,(x,s*hy,G0),s*pi/2,2.4,2.6)
        if inn: b.boxes([(0,s*hy,3.42)],[(13.,.24,.84)],DK,bev=.03); plate(b,q,(0,s*(hy+.17),3.42),s*pi/2,9.,.62,'name')
        else: b.boxes([(0,s*(hy+1.6),3.25)],[(14.6,3.4,.22)],W,bev=.06); b.boxes([(0,s*(hy+1.6),3.13)],[(13,.16,.03)],WHT); b.rods([(x,s*(hy+3.1),3.36) for x in(-6,-2,2,6)],[(x,s*(hy+.05),6.2) for x in(-6,-2,2,6)],.035,STL,6); plate(b,q,(0,s*(hy+3.32),3.62),s*pi/2,9.,.62,'name'); q==0 and b.boxes([(0,s*(hy+1.4),.012)],[(13,2.6,.024)],PD); bulb(b,(0,s*(hy+1.6),3.0))
        # between the free part and the platforms: gates
        if q==0:
            with b.at((s*9.2,0,G0),Rz(0 if s>0 else pi)):
                T=gates(b,q,(0,0,0),0,8); 
                for f in(1,-1): well(b,-.01,.01,min(f*T/2,f*hy),max(f*T/2,f*hy),0,'X',1.25)
            board(b,q,(s*8.0,0,4.6),0,7.4,.9,'way',3.,True,'E' if s>0 else 'W')
            for f in(1,-1): kiosk(b,q,(s*7.4,f*12.2,G0),pi if s>0 else 0); kiosk(b,q,(s*7.4,f*10.6,G0),pi if s>0 else 0); palms(b,q,(s*7.6,f*14.1,G0),.6)
            for x,y in((14,3),(14,-3),(29,3),(29,-3),(36,0)): seats(b,q,(s*x,y,G0),pi/2 if y>=0 else -pi/2,5)
            for x in(17.5,33,42): palms(b,q,(s*x,0,G0),.9,.65,(0,3,2)[int(x)%3],.62)
            for x in(12,25): board(b,q,(s*x,s*7.6,5.4),0,3.6,1.0,'dep',3.)
            b.boxes([(s*22,f*2.0,1.9) for f in(1,-1)],[(1.9,.06,1.3)],DK); [fx(b,'scr',(s*22,f*2.04,1.9),f*pi/2,'map',1.8,1.2) for f in(1,-1)]
            wayl(b,q,(0,s*14.6),(0,s*3.2),G0); wayl(b,q,(s*1.8,s*3.35),(s*39.4,s*3.35),G0)
            for i,(x,y) in enumerate(((5,5),(4,-7),(13,8),(20,-8),(31,6),(41,-4))): npc(b,(s*x,s*y,G0),i*1.3,'walk')
    if q==0:
        # the desk in the middle, round, with somebody in it
        r=1.75; t0,t1=.35,2*pi-.35; b.lathe([(r-.10,0),(r,.10),(r,1.02),(r-.55,1.02),(r-.55,0)],WD,40,(0,0,G0),None,t0,t1); b.lathe([(r-.62,1.02),(r+.08,1.02),(r+.08,1.07),(r-.62,1.07)],STO,40,(0,0,G0),None,t0,t1); b.lathe([(r+.004,.06),(r+.004,.10)],WRM,40,(0,0,G0),None,t0,t1); [b.boxes([(r_*math.cos(t),r_*math.sin(t),G0+.51)],[(.60,.05,1.02)],WD,R=[Rz(t)]) for t in(t0,t1) for r_ in(r-.28,)]
        for i in range(10): t=t0+.3+(t1-t0-.6)*i/9; b.col(((r-.27)*math.cos(t),(r-.27)*math.sin(t),.55),(.62,1.1,1.1),Rz(t))
        for t in(1.4,3.14,4.9):
            with b.at((1.45*math.cos(t),1.45*math.sin(t),G0+1.07),Rz(t+pi)): b.boxes([(.05,0,.02)],[(.18,.26,.03)],DK); b.boxes([(.0,0,.16)],[(.03,.03,.28)],STL); b.boxes([(.02,0,.30)],[(.03,.56,.34)],DK,bev=.01); fx(b,'scr',(.037,0,.30),0.,'desk',.52,.30)
        for i in range(4): t=i*pi/2; board(b,q,(1.9*math.cos(t),1.9*math.sin(t),4.7),t,3.3,.95,'dep',2.6,False)
        npc(b,(0,.2,G0),pi/2,'info'); fx(b,'use',(0,2.6,G0),-pi/2,'info'); fx(b,'use',(0,-2.6,G0),pi/2,'info')
    # the square outside
    for s in(() if inn else(1,-1)):
        for x in(-38,-24,24,38):
            bed(b,q,rr(8.4,5.2,1.6,4,(x,s*27)),0.); tree(x-1.9,s*27,.38,1,.95); tree(x+1.9,s*27.3,.38,0 if x>0 else 2,.8); [tree(x+dx,s*27+dy,.38,4,.9) for dx,dy in((-3.2,1.4),(0,-1.6),(3.1,1.2),(.3,1.7))]
            q==0 and bench(b,x,s*(30.6),0,pi if s<0 else 0)
        for x in(-46,-31,-15.5,15.5,31,46): lamp(b,q,x,s*33.5,0,-s*pi/2)
        if q==0: wayl(b,q,(0,s*18),(0,s*39.6),0.); bins(b,-11,s*18.5,0.); bins(b,11,s*18.5,0.,0); [b.boxes([(x,s*36.6,.4)],[(.16,.16,.8)],STL,bev=.03) for x in np.arange(-10,10.1,2.)]
        with b.at((s*12.5,s*24,0),Rz(0 if s>0 else pi)): b.boxes([(0,0,1.7)],[(.9,.34,3.4)],W2,bev=.05); fx(b,'scr',(0,.18,2.1),pi/2,'pylon',.7,2.2); fx(b,'scr',(0,-.18,2.1),-pi/2,'pylon',.7,2.2); b.col((0,0,1.7),(.9,.34,3.4))
    return b
# ------------------------------------------------ roofs: outlines from the ground on one side to the crown, (y,z)
def arch(b,x,Q,w,d,m,w2=None):
    """a bent rib with its inner edge on the line Q [k,(y,z)]"""
    Q=np.asarray(Q,float); k=len(Q); t=np.gradient(Q,axis=0); t=nrm(t); n=np.column_stack([-t[:,1],t[:,0]]); c=A(0,14); n*=np.sign(((Q-c)*n).sum(1))[:,None]; f=np.linspace(0,1,k) if w2 else np.zeros(k); ww=(w*(1-f)+(w2 or w)*f)[:,None]; O=np.column_stack([np.full(k,x),Q]); N=np.tile(A(1,0,0),(k,1)); Hh=np.column_stack([np.zeros(k),n]); D_=d if np.ndim(d) else np.full(k,d)
    C=[O-N*ww/2,O+N*ww/2,O+N*ww/2+Hh*D_[:,None],O-N*ww/2+Hh*D_[:,None]]; r=(O+Hh*D_[:,None]/2)
    for i in range(4): p,q_=C[i],C[(i+1)%4]; f_=[j for j in range(k-1)]; V_=np.stack([p,q_],1).reshape(-1,3); I=np.arange(k-1); F=np.stack([I*2,I*2+1,I*2+3,I*2+2],-1); s_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]); a=V_[F]; nn=np.cross(a[:,2]-a[:,0],a[:,3]-a[:,1]); g=((a.mean(1)-(r[:-1]+r[1:])/2)*nn).sum(1)<0; F[g]=F[g][:,::-1]; b.add(V_,F,np.stack([np.repeat(s_,2),np.tile([0,float(ww[0,0])],k)],-1),m,True)
def both(Q): Q=np.asarray(Q,float); return np.vstack([Q,(Q*A(-1,1))[::-1][1:]])
def smooth_(Q,n):
    Q=np.asarray(Q,float); t=np.linspace(0,1,len(Q)); u=np.linspace(0,1,n); from_=np.array([np.interp(u,t,Q[:,i]) for i in(0,1)]).T
    from scipy.interpolate import PchipInterpolator; return np.column_stack([PchipInterpolator(t,Q[:,i])(u) for i in(0,1)])
WH=[(18.6,0),(18.0,6),(17.5,12),(16.9,17.5),(15.9,21.5),(13.2,25.2),(8.8,27.8),(4.2,29.0),(0,29.3)]
def roofB(q):
    b=Big(f'RFB_{q}',31); n=16; g=L/n; Q=both(smooth_(WH,(22,10,5)[q])); k=len(Q); iz=[i for i in range(k) if Q[i,1]>20.4]
    for i in range(n+1): x=-H+i*g; e=i in(0,n); u=np.abs(np.linspace(-1,1,k)); arch(b,x+(.2 if i==0 else -.2 if i==n else 0),Q,.42 if not e else .8,.55+.5*u**2+(.5 if e else 0),W)
    for s in(1,-1): b.cols+=[('box',(-H+i*g,s*18.9,3),(.7,1.4,6),0) for i in range(n+1)]
    b.boxes([(np.clip(-H+i*g,-H+.5,H-.5),s*19.0,.28) for i in range(n+1) for s in(1,-1)],[(1.,1.5,.56)],CC,bev=.06 if q==0 else 0); S=Q[iz]
    for i in range(n): x0,x1=-H+i*g+.21,-H+(i+1)*g-.21; b.sheet(np.stack([np.column_stack([np.full(len(S),x0),S*A(1,1)+A(0,.12)]),np.column_stack([np.full(len(S),x1),S+A(0,.12)])],0),GL,None,True,away=((x0+x1)/2,0,18))
    cr=[i for i in iz if abs(Q[i,0])<5.2]; 
    if q<2: # shades over the middle, purlins, lights on the ribs
        for i in cr[::(1 if q==0 else 3)]: b.boxes([(-H+(j+.5)*g,Q[i,0],Q[i,1]+.38) for j in range(n)],[(g-.5,.40,.05)],W2,R=[Rx(.5)])
        for i in iz[::(3 if q==0 else 6)]: b.rods([(-H,*Q[i])],[(H,*Q[i])],.05,W2,6)
        for s in(1,-1): b.boxes([(-H+(j+.5)*g,s*14.2,24.0) for j in range(n)],[(g*.7,.14,.05)],WHT)
    else: b.boxes([(0,0,29.4)],[(L,8,.3)],W2)
    return b
def roofA(q):
    """plates folded like paper: ridges on the ribs, valleys between them"""
    b=Big(f'RFA_{q}',32); n=12; g=L/n; Q=np.array([(19.6,0),(18.2,17.2),(15.2,24.0),(7.0,28.6),(0,30.2)]); c=A(0,12); d=nrm(Q-c); R_=both(Q+d*1.0); V=both(Q-d*A([.0],[.9],[1.5],[1.6],[1.4])); V[[0,-1],0]*=.965; k=len(R_); 
    for i in range(n):
        x0,xm,x1=-H+i*g,-H+(i+.5)*g,-H+(i+1)*g
        for xa,A_,xb,B_ in((x0,R_,xm,V),(xm,V,x1,R_)):
            for j in range(k-1):
                p=[A(xa,*A_[j]),A(xb,*B_[j]),A(xb,*B_[j+1]),A(xa,*A_[j+1])]; low=max(A_[j,1],A_[j+1,1])<18.5; ridge=A_ is R_
                T=[(0,1,2),(0,2,3)] if ridge else [(0,1,3),(1,2,3)]
                for h,t in enumerate(T):
                    m=(W if h==(0 if ridge else 1) else None) if low else (W if h==(1 if ridge else 0) else GL)
                    if m is None: continue
                    a=np.array([p[u] for u in t]); u_=nrm(a[1]-a[0]); nn=nrm(np.cross(a[1]-a[0],a[2]-a[0])); v_=np.cross(nn,u_); uv=np.stack([(a-a[0])@u_,(a-a[0])@v_],-1); f=[[0,1,2],[2,1,0]] if m!=GL and q<2 else [[0,1,2]]
                    if m==GL or len(f)==1: b.add(a,[[0,1,2]] if nn@(a.mean(0)-A(a[:,0].mean(),0,12))>0 else [[2,1,0]],uv,m)
                    else:
                        # a rim half a metre wide inside the edges, so that only the rim lies in the shade of the ribs
                        s_=1 if nn@(a.mean(0)-A(a[:,0].mean(),0,12))>0 else -1; e=[np.linalg.norm(a[(i+1)%3]-a[(i+2)%3]) for i in range(3)]; c=sum(a[i]*e[i] for i in range(3))/sum(e); r=np.linalg.norm(np.cross(a[1]-a[0],a[2]-a[0]))/sum(e); kk=min(.6,.5/r); a2=np.vstack([a,a+(c-a)*kk,a+(c-a)*min(.85,kk*2.4)]); uv2=np.stack([(a2-a[0])@u_,(a2-a[0])@v_],-1)
                        fs=[[k0+i,k0+(i+1)%3,k0+3+(i+1)%3,k0+3+i] for k0 in(0,3) for i in range(3)]
                        for g_ in(fs,[[6,7,8]]): b.add(a2+nn*s_*.10,[q_[::s_] for q_ in g_],uv2,m); b.add(a2-nn*s_*.06,[q_[::-s_] for q_ in g_],uv2,W2)
        if q<2:
            for Z,xx in((R_,x0),(V,xm)): e=np.column_stack([np.full(k,xx),Z]); b.rods(e[:-1],e[1:],.16 if Z is R_ else .11,W,6 if q==0 else 4)
    e=np.column_stack([np.full(k,H),R_]); b.rods(e[:-1],e[1:],.2,W,8)
    # an opening for the bridge from the terminal, in the middle of the side towards the ships
    b.cut(lambda c: ~((np.abs(c[:,0])<4.05)&(c[:,1]<-14.2)&(c[:,2]>17.6)&(c[:,2]<23.6)))
    if q<2: v1,v2=[next(p for p in V if p[0]<0 and abs(p[1]-z)<3) for z in(17.2,24.)]; b.boxes([(0,-15.6,22.6)],[(8.2,.5,.6)],W,bev=.06); b.boxes([(s*2.9,-16.4,19.9) for s in(1,-1)],[(.4,2.2,5.6)],W,bev=.06); b.boxes([(0,-16.4,22.2)],[(6.2,2.2,.4)],W,bev=.06)
    for s in(1,-1): b.cols+=[('box',(-H+i*g,s*20.2,2),(1.,1.2,4),0) for i in range(n+1)]
    if q==0: b.boxes([(-H+(i+.5)*g,s*8.6,25.6) for i in range(n) for s in(1,-1)],[(.12,4.6,.06)],WHT,R=[Rx(-s*.52) for i in range(n) for s in(1,-1)])
    return b
def roofC(q):
    """blades that bend over from both sides in turn, thin glass between them"""
    b=Big(f'RFC_{q}',33); n=14; g=L/n; Q=smooth_([(19.4,0),(18.9,8),(18.4,16),(17.,22),(13.2,27),(6.5,30.2),(-1.5,31.4),(-9.5,30.6)],(24,10,5)[q]); k=len(Q)
    for i in range(n+1):
        s=1 if i%2 else -1; u=np.linspace(0,1,k); x=np.clip(-H+i*g,-H+.4,H-.4); arch(b,x,Q*A(s,1),1.5,.9*(1-u)**1.2+.10,W,w2=.25); b.cols.append(('box',(x,s*19.6,3),(1.5,1.2,6),0))
        if q==0: e=np.column_stack([np.full(k,x),(Q-A(.0,.06))*A(s,1)]); w=np.linspace(.70,.10,k)[:,None]; o=A(1,0,0); b.rods((e+o*w*0)[k//3:-1],(e+o*w*0)[k//3+1:],.03,WRM,5)
    S=both(np.array([(17.4,20.5),(15.8,23.0),(12.6,25.4),(8.,27.2),(3.6,28.),(0,28.2)])); m=(n if q==0 else 6 if q==1 else 1)
    for i in range(m): x0,x1=-H+i*L/m,-H+(i+1)*L/m; b.sheet(np.stack([np.column_stack([np.full(len(S),x0),S]),np.column_stack([np.full(len(S),x1),S])],0),GL,None,True,away=(0,0,16))
    if q<2: [b.rods([(-H,*p)],[(H,*p)],.07,W2,6) for p in S]; b.rods([(x,*S[i]) for x in np.linspace(-H,H,n*2+1) for i in range(len(S)-1)],[(x,*S[i+1]) for x in np.linspace(-H,H,n*2+1) for i in range(len(S)-1)],.045,W2,4); b.boxes([(x,s*9.6,26.4) for x in np.linspace(-H+3,H-3,16) for s in(1,-1)],[(3.6,.14,.05)],WHT)
    return b
def clo(q): b=Big(f'CLO_{q}',34); y=14.75; b.boxes([(0,y,P+.45)],[(3.4,.16,.90)],W2,bev=.02); glasswall(b,q,(-1.7,y),(1.7,y),P+.9,P+2.9,3.4,1,t=.07); b.col((0,y,P+1.),(3.4,.2,2.)); q==0 and plate(b,q,(0,y-.09,P+1.95),-pi/2,2.8,.62,'name'); return b
NOW=[] if not MAIN else [('STB',base),('RFA',roofA),('RFB',roofB),('RFC',roofC),('CLO',clo)]
only=next((a[5:] for a in sys.argv if a.startswith('roof=')),None)
for nm,fn in NOW:
    if arg('shot') and nm[0]=='R' and nm!='RF'+(only or 'B'): continue
    for q in(0,1,2) if not arg('shot') else (0,):
        TREES.clear(); LAMPS.clear() if q==0 else None; keep={k:list(v) for k,v in FX.items()}; FX.clear(); b=fn(q)
        if q==0: T0=[list(t) for t in TREES]; col=list(b.cols); BOOK[nm]={'t':T0,'l':[list(l) for l in LAMPS],'fx':fitfx()}
        else: lumps(b,q,T0)
        b.cols=[]; OUT.append(fitb(b.build()))
        if q==0: OUT.append(fitb(cmesh(nm,col)))
if not MAIN: pass
elif arg('shot'):
    v=next((a[2:] for a in sys.argv if a.startswith('v=')),'a'); [setattr(o,'hide_render',o.name.startswith('COL')) for o in OUT]
    if arg('cull'): cullview()
    S_=dict(sun=(50,0,35),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0)
    C={'a':((-66,-58,17),(-4,0,13),26,(1300,640),40),'b':((-46,8.0,P+1.7),(-10,8.4,P+1.9),20,(1300,720),48),'c':((-2.5,-14,1.7),(4,14,5.5),17,(1300,720),48),'d':((-41,6.5,1.7),(-15,11,7),18,(1300,720),48)}[v]
    if v!='a': [light((x,y,z),900,(1,.93,.84),.4,'POINT') for x in(-36,-12,12,36) for y,z in((8,P+4.4),(-8,P+4.4),(8,P-2.5),(-8,P-2.5))]
    render(SCR+f'/sn_{v}.jpg',*C[:5],**S_)
else: save('station',BOOK); bake_ao([o for o in OUT if o.name[-2:] in('_0','_1')],32,6.); export('hel_station',OUT)
