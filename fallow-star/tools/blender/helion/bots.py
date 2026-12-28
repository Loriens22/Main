"""The seven families of robots of AURELIA and their charging post. bots.py [shot] [k=2] -> raw/hel_bots.glb, src/helion/bots.json
Forward +x, left +y, up +z, wheels on z 0. A robot is one mesh; every corner knows the joint it hangs on, and the game turns the joints: COLOR_1 = joint, roughness, metal, kind of light (0 none, 1 status, 2 white lamp, 3 face, 4 board)."""
from hk import *
import hk, json
reset(); hk.AUTO[0]=True
F32=np.float32
SH='PLAIN_e3e6e5_.30_.05'; SH2='PLAIN_c3c9ca_.36_.1'; DK='PLAIN_1b1f22_.45_.4'; DK2='PLAIN_2c3236_.55_.5'; RB='PLAIN_121314_.85'; ST='PLAIN_b9bfc2_.25_.95'; ST2='PLAIN_7e868a_.35_.9'; CO='PLAIN_b0713f_.28_.95'; BR='PLAIN_c0a062_.28_.95'; WH='PLAIN_f2f1ec_.30'; CR='PLAIN_eee6d4_.34'; GL='PLAIN_07090b_.06_.1'; YE='PLAIN_dda52c_.40_.05'; OR='PLAIN_d9642a_.42_.05'; TE='PLAIN_1f7f8c_.36_.1'; BL='PLAIN_2f6f9e_.36_.1'; GN='PLAIN_4f9e7a_.42'; SO='PLAIN_d8dedb_.70'; BRI='PLAIN_2d6fa0_.8'
SI='EMIT_62c4ff_4'; LW='EMIT_eaf4ff_6'; FC='SCR_face'; BD='SCR_board'
class RBig(Big):
    def __init__(s,n,seed=1): super().__init__(n,seed); s.bo=[]; s.bone=0
    def add(s,v,f,uv,m,smooth=False,fix=1): k=len(s.v); super().add(v,f,uv,m,smooth,fix); s.bo+=[np.full(len(q),s.bone) for q in s.v[k:]]
class Rob:
    """joints: name, parent, pivot, axis (t = slides along it), limits; j() makes a joint and the shapes that follow hang on it"""
    def __init__(s,n,q): s.b=RBig(n,7); s.q=q; s.J=[]; s.ix={}; s.j('base',None,(0,0,0),'z',-9,9)
    def j(s,n,p,at,ax='y',lo=-3.2,hi=3.2):
        if n not in s.ix: s.ix[n]=len(s.J); s.J.append({'n':n,'p':-1 if p is None else s.ix[p],'o':[round(float(x),4) for x in at],'a':ax,'lo':lo,'hi':hi})
        s.b.bone=s.ix[n]; return s.b
    def on(s,n): s.b.bone=s.ix[n]; return s.b
def seg(q,a,b=8,c=5): return (a,b,c)[q]
def se(t,rx,ry,p): c,s=np.cos(t),np.sin(t); return rx*np.sign(c)*np.abs(c)**(2/p),ry*np.sign(s)*np.abs(s)**(2/p)
def loft(b,S,m,n=40,cap=True,mats=None,smooth=True,ax='z',flat=None):
    """a skin over cross-sections (h, rx, ry, cx, cy, squareness); ax: the way they are stacked"""
    t=np.linspace(0,2*pi,n+1); R=[]
    for h,rx,ry,cx,cy,p in S:
        x,y=se(t,rx,ry,p); x=x+cx; y=y+cy; z=np.full(n+1,float(h)); R.append(np.stack([x,y,z],-1) if ax=='z' else np.stack([z,x,y],-1) if ax=='x' else np.stack([y,z,x],-1))
    P=np.stack(R,1); c=P[:-1].reshape(-1,3).mean(0); L=np.linalg.norm(np.diff(P[0],axis=0),axis=1); v=np.concatenate([[0],np.cumsum(L)]); U=np.stack(np.broadcast_arrays((t*max(e[1] for e in S))[:,None],v[None]),-1)
    if flat: U=np.stack([(P[...,1]-flat[0])/flat[2]+.5,(P[...,2]-flat[1])/flat[3]+.5],-1)
    if mats:
        for i,m_ in enumerate(mats): b.sheet(P[:,i:i+2],m_,U[:,i:i+2],smooth,away=c)
    else: b.sheet(P,m,U,smooth,away=c)
    if cap:
        for e in (0,-1):
            q=P[:-1,e]; k=q.mean(0); d=k-P[:-1,1 if e==0 else -2].mean(0); f=np.cross(q[1]-q[0],q[2]-q[1])@d>0; mm=(mats[0] if e==0 else mats[-1]) if mats else m; Q=np.vstack([q,k[None]]); b.add(Q,[[i,(i+1)%n,n] if f else [(i+1)%n,i,n] for i in range(n)],np.stack([(Q[:,1]-flat[0])/flat[2]+.5,(Q[:,2]-flat[1])/flat[3]+.5],-1) if flat else np.zeros((n+1,2)),mm,False)
    return P
def dome(h0,h1,rx,ry,p=2.4,k=5,cx=0.,cy=0.,end=.0):
    """sections that close like the top of a pebble"""
    return [(h0+(h1-h0)*math.sin(a),rx*max(math.cos(a)**.75,end),ry*max(math.cos(a)**.75,end),cx,cy,p) for a in np.linspace(0,pi/2*.96,k)]
def ringb(b,z,rx,ry,p,m,w=.012,o=.004,n=48,cx=0.,cy=0.,a0=0.,a1=2*pi):
    t=np.linspace(a0,a1,n+1); P=[]
    for h,k in((z-w,0),(z-w*.6,o),(z+w*.6,o),(z+w,0)): x,y=se(t,rx+k,ry+k,p); P.append(np.stack([x+cx,y+cy,np.full(n+1,h)],-1))
    b.sheet(np.stack(P,1),m,None,True,away=(cx,cy,z))
def wheel(b,q,c,r,w,rim=ST2,sp=6,tread=True):
    """axle along y"""
    c=A(*c); R=Rx(pi/2); n=seg(q,30,12,7); e=min(.018,w*.25); b.lathe([(r*.62,-w/2),(r-e,-w/2),(r,-w/2+e),(r,w/2-e),(r-e,w/2),(r*.62,w/2)],RB,n,c,R)
    if q==2: b.lathe([(0,-w/2+.004),(r*.62,-w/2+.004)],rim,n,c,R); b.lathe([(0,w/2-.004),(r*.62,w/2-.004)],rim,n,c,R); return
    b.lathe([(r*.62,-w*.46),(r*.56,-w*.30),(r*.56,w*.30),(r*.62,w*.46)],rim,n,c,R)
    for s in(1,-1): b.lathe([(0,s*w*.34),(r*.18,s*w*.34),(r*.22,s*w*.28),(r*.22,s*w*.10)],ST,seg(q,18,8),c,R)
    a=np.arange(sp)*2*pi/sp; D=np.stack([np.cos(a),0*a,np.sin(a)],-1); b.boxes(c+D*r*.38,[(r*.44,w*.40,r*.15)]*sp,rim,R=[Ry(-x) for x in a],bev=.004 if q==0 else 0)
    if q==0:
        if tread: k=22; a=np.arange(k)*2*pi/k; D=np.stack([np.cos(a),0*a,np.sin(a)],-1); [b.boxes(c+D*(r+.001)+A(0,s*w*.24,0),[(.012,w*.40,r*.13)]*k,RB,R=[Ry(-x)@Rx(s*.35) for x in a+s*.07]) for s in(1,-1)]
        a=np.arange(5)*2*pi/5; [b.rods([c+A(r*.12*math.cos(x),s*w*.33,r*.12*math.sin(x)) for x in a],[c+A(r*.12*math.cos(x),s*w*.37,r*.12*math.sin(x)) for x in a],.006,DK,6) for s in(1,-1)]
def servo(b,q,c,ax,r,w,m=SH,c2=DK):
    """the barrel of a joint, with its lid and bolts"""
    R={'x':Ry(pi/2),'y':Rx(pi/2),'z':np.eye(3)}[ax]; e=min(.012,r*.2); n=seg(q,28,10,6); b.lathe([(0,-w/2),(r-e,-w/2),(r,-w/2+e),(r,w/2-e),(r-e,w/2),(0,w/2)],m,n,c,R)
    if q==0:
        for s in(1,-1):
            b.lathe([(r*.78,s*(w/2+.0005)),(r*.74,s*(w/2+.004)),(0,s*(w/2+.004))],c2,24,c,R); a=np.arange(6)*pi/3; b.rods([A(*c)+R@A(r*.55*math.cos(x),r*.55*math.sin(x),s*w/2) for x in a],[A(*c)+R@A(r*.55*math.cos(x),r*.55*math.sin(x),s*(w/2+.007)) for x in a],r*.075,ST,6)
        b.lathe([(r+.0005,-w*.10),(r+.0025,-w*.06),(r+.0025,w*.06),(r+.0005,w*.10)],c2,28,c,R)
def limb(b,q,p0,p1,r0,r1,m=SH,p=2.6,n=26,dark=DK,k=5):
    """the skin of an arm between two joints"""
    p0,p1=A(*p0),A(*p1); w=nrm(p1-p0); u=nrm(np.cross(w,A(0,0,1) if abs(w[2])<.9 else A(1,0,0))); v=np.cross(w,u); L=np.linalg.norm(p1-p0); N=seg(q,n,8,5); t=np.linspace(0,2*pi,N+1); K=k if q==0 else 3; P=[]
    for s in np.linspace(0,1,K+1): r=(r0+(r1-r0)*s)*(1+.10*math.sin(s*pi)); x,y=se(t,r,r,p); P.append(p0+w*L*s+u*x[:,None]+v*y[:,None])
    P=np.stack(P,1); b.sheet(P,m,None,True,away=(p0+p1)/2)
    for e,s in((0,-1),(-1,1)): c=P[:-1,e]; b.add(np.vstack([c,(p0 if e==0 else p1)[None]+w*s*.004]),[[i,(i+1)%N,N] if s>0 else [(i+1)%N,i,N] for i in range(N)],np.zeros((N+1,2)),dark)
def cable(b,q,P,r=.007,m=RB,n=6):
    if q: return
    P=A(*P); t=np.linspace(0,1,14); k=len(P)-1; Q=[]
    for s in t: B=[math.comb(k,i)*(s**i)*((1-s)**(k-i)) for i in range(k+1)]; Q.append((A(*B)[:,None]*P).sum(0))
    Q=np.array(Q); d=nrm(np.gradient(Q,axis=0)); h=nrm(np.cross(d,A(.13,.4,.9))); g=np.cross(d,h); a=np.linspace(0,2*pi,n+1)[::-1]; b.sheet(Q[:,None]+r*(np.cos(a)[None,:,None]*h[:,None]+np.sin(a)[None,:,None]*g[:,None]),m,None,True,fix=1)
def screen(b,c,a,w,h,m,tilt=0.,curve=0.,n=1,off=0.):
    """a sheet that lights up: middle c, facing a; uv 0..1"""
    d=A(math.cos(a),math.sin(a),0); r=A(-math.sin(a),math.cos(a),0); u=A(0,0,1)*math.cos(tilt)+d*math.sin(tilt); f=np.cross(r,u); s=np.linspace(-.5,.5,n+1); P=[]
    for y in(-.5,.5): P.append([A(*c)+r*w*x+u*h*y-f*curve*(2*x)**2 for x in s])
    P=np.array(P).transpose(1,0,2); b.sheet(P,m,np.stack(np.broadcast_arrays((s+.5)[:,None],A(0,1)[None]),-1),True,fix=1)
def seams(b,q,L,w=.0025,m=DK):
    if q==0: b.rods([p for p,_ in L],[p for _,p in L],w,m,4)
# ------------------------------------------------------------------ BRUSH: washes floors
def brush(q):
    R=Rob(f'BRUSH_{q}',q); b=R.b; n=seg(q,56,18,10); p=3.0
    S=[(.075,.46,.300,-.02,0,p),(.10,.485,.318,-.02,0,p),(.235,.495,.325,-.02,0,p),(.245,.480,.312,-.02,0,p),(.262,.480,.312,-.02,0,p),(.272,.492,.322,-.02,0,p),(.33,.478,.312,-.02,0,p),(.385,.435,.280,-.03,0,p),(.42,.36,.225,-.05,0,2.8),(.432,.27,.165,-.07,0,2.8)]
    loft(b,S,SH,n,True,[DK,DK2,DK,SI if q else DK,DK,SH,SH,SH,SH] if q<2 else None)
    if q==0:
        ringb(b,.2535,.480,.312,p,SI,.0065,.004,72,-.02); b.lathe([(.500,.055),(.505,.09)],RB,4) if False else None
        ringb(b,.085,.470,.306,p,RB,.022,.012,72,-.02); # the rubber lip all round
        # water windows on the flanks, a level inside
        for s in(1,-1):
            b.boxes([(-.12,s*.316,.19)],[(.26,.012,.06)],GL,bev=.005,R=[Rz(0)]); b.boxes([(-.17,s*.3225,.183)],[(.15,.003,.034)],'EMIT_2f9fd0_2'); b.boxes([(-.12+i*.026-.11,s*.3228,.207) for i in range(9)],[(.002,.003,.008 if i%4 else .014) for i in range(9)],WH)
            b.boxes([(.20,s*.303,.31)],[(.10,.010,.035)],DK,bev=.004,R=[Rz(-s*.10)]); [b.boxes([(-.30+i*.018,s*.295,.325)],[(.007,.02,.05)],DK,R=[Rz(s*.12)]) for i in range(6)]
        seams(b,q,[((-.36,-.18,.402),(-.36,.18,.402)),((.18,-.225,.400),(.18,.225,.400))]); b.boxes([(-.44,0,.33)],[(.03,.20,.05)],DK,bev=.01,R=[Ry(-.35)]); b.boxes([(-.462,s*.05,.33) for s in(1,-1)],[(.012,.03,.012)]*2,BR,R=[Ry(-.35)]*2) # contacts for the charger
        b.boxes([(-.30,0,.436)],[(.13,.20,.012)],SH2,bev=.005); b.boxes([(-.30,0,.4435)],[(.08,.05,.006)],DK,bev=.002) # lid of the bin
    screen(b,(.452,0,.302),0,.20,.050,FC,-.32) if q<2 else None
    if q==0: b.boxes([(.444,0,.302)],[(.012,.225,.066)],GL,bev=.005,R=[Ry(-.32)]); b.boxes([(.462,s*.17,.20) for s in(1,-1)],[(.014,.05,.028)]*2,LW,bev=.004,R=[Rz(s*.42) for s in(1,-1)])
    # drive wheels, castors
    for i,s in enumerate((1,-1)): R.j('w'+'LR'[i],'base',(-.12,s*.24,.105),'y',-99,99); wheel(b,q,(-.12,s*.24,.105),.105,.055,ST2,6)
    if q<2:
        for i,s in enumerate((1,-1)): R.j('c'+'LR'[i],'base',(-.38,s*.17,.055),'z',-99,99); wheel(b,q,(-.38,s*.17,.05),.05,.03,ST2,4,False); b.boxes([(-.38,s*.17,.105)],[(.05,.05,.03)],DK2,bev=.006 if q==0 else 0)
    # the head with two turning brushes behind a glass hood
    R.j('head','base',(.43,0,.12),'tz',0.,.07); b.boxes([(.50,0,.165)],[(.20,.60,.045)],SH2 if q else SH,bev=.018 if q<2 else 0); b.boxes([(.40,s*.12,.17) for s in(1,-1)],[(.14,.04,.03)]*2,ST2,bev=.006 if q==0 else 0)
    if q<2:
        b.boxes([(.607,0,.150)],[(.018,.64,.055)],RB,bev=.008); b.rod((.50,-.36,.10),(.50,-.325,.10),.045,RB,12,cap=True) ; b.rod((.50,.36,.10),(.50,.325,.10),.045,RB,12,cap=True); b.boxes([(.50,s*.315,.115) for s in(1,-1)],[(.17,.02,.05)]*2,DK2,bev=.006)
        if q==0: b.rod((.46,0,.188),(.46,0,.225),.02,DK,12,cap=True); cable(b,q,[(.46,0,.22),(.44,.0,.30),(.38,.0,.26),(.40,0,.20)],.012,DK2,8); b.boxes([(.50+.02*i,0,.1895) for i in range(-3,4)],[(.006,.46,.004)]*7,DK)
    for i,s in enumerate((1,-1)):
        R.j('b'+'LR'[i],'head',(.50,s*.155,.05),'z',-99,99); b.lathe([(0,.135),(.05,.135),(.10,.115),(.135,.085),(.135,.075),(0,.07)],BL,seg(q,28,10,6),(.50,s*.155,0))
        if q<2:
            k=seg(q,44,14); a=np.arange(k)*2*pi/k
            for r0,r1 in((.128,.158),(.095,.118),(.055,.070))[:3 if q==0 else 1]: b.rods([(.50+r0*math.cos(x),s*.155+r0*math.sin(x),.08) for x in a],[(.50+r1*math.cos(x+.10),s*.155+r1*math.sin(x+.10),.004) for x in a],.0055 if q==0 else .016,BRI,4 if q==0 else 3)
    # the wiper at the stern
    if q<2:
        R.j('wipe','base',(-.50,0,.10),'tz',0.,.05); t=np.linspace(-1.05,1.05,seg(q,17,5)); P=np.stack([np.stack([-.40-.13*np.cos(t*.9),.33*t/1.05,np.full(len(t),z)],-1) for z in(.002,.085)],1); b.sheet(P,RB,None,True); b.sheet(P+A(.012,0,0),RB,None,True); Q=P.copy(); Q[:,0,2]=.075; Q[:,1,2]=.115; b.sheet(Q+A(-.006,0,0),ST2,None,True); b.sheet(Q+A(.018,0,0),ST2,None,True); b.boxes([(-.49,s*.12,.13) for s in(1,-1)],[(.10,.03,.03)]*2,DK2,bev=.004)
    # the arm with its hose and nozzle, folded on the back
    R.j('a0','base',(-.12,0,.43),'z',-2.9,2.9); servo(b,q,(-.12,0,.455),'z',.055,.05,SH2); b.boxes([(-.12,s*.030,.505) for s in(1,-1)],[(.05,.012,.07)]*2,DK2,bev=.004 if q==0 else 0)
    R.j('a1','a0',(-.12,0,.515),'y',-2.2,1.6); servo(b,q,(-.12,0,.515),'y',.030,.05,SH2); limb(b,q,(-.10,0,.515),(.16,0,.515),.026,.021,SH); servo(b,q,(.18,0,.515),'y',.026,.045,SH2)
    R.j('a2','a1',(.18,0,.515),'y',-2.8,2.8); limb(b,q,(.165,.0,.545),(-.07,0,.545),.021,.018,SH); b.boxes([(.18,0,.535)],[(.03,.03,.04)],DK2); servo(b,q,(-.085,0,.545),'y',.021,.038,SH2)
    R.j('a3','a2',(-.085,0,.545),'y',-2.4,2.4); b.rod((-.10,0,.545),(-.19,0,.545),.016,DK2,seg(q,14,6),cap=True); b.lathe([(.016,0),(.034,.05),(.036,.06),(.030,.06),(.012,.0)],RB,seg(q,18,6),(-.19,0,.545),Ry(-pi/2)) if q<2 else None; b.lathe([(.0365,.052),(.0365,.060),(.031,.0605)],SI,18,(-.19,0,.545),Ry(-pi/2)) if q==0 else None
    # the eye that sweeps the room
    if q<2: R.j('lid','base',(.24,0,.40),'z',-99,99); b.lathe([(0,.445),(.030,.445),(.034,.440),(.034,.420),(.036,.418),(.036,.395)],GL,seg(q,24,8),(.24,0,0)); b.boxes([(.268,0,.431)],[(.016,.020,.010)],SI)
    return R
# ------------------------------------------------------------------ MULE: carries things
def crate(R,q,pa):
    b=R.b; n=seg(q,48,14,8)
    R.j('box',pa,(-.06,0,.42),'tz',-1.,1.); loft(b,[(.415,.268,.232,-.06,0,7),(.43,.280,.243,-.06,0,7),(.80,.280,.243,-.06,0,7),(.812,.274,.238,-.06,0,7)],WH if q else CR,n)
    if q<2:
        [b.boxes([(-.06+sx*.262,sy*.225,.62)],[(.04,.04,.41)],YE,bev=.010 if q==0 else 0) for sx in(1,-1) for sy in(1,-1)]
        for s in(1,-1): b.boxes([(-.06,s*.2445,.62)],[(.30,.006,.16)],TE,bev=.002); 
        if q==0:
            for s in(1,-1): b.boxes([(-.06,s*.248,.73)],[(.13,.012,.028)],DK,bev=.004); b.rod((-.115,s*.262,.73),(-.005,s*.262,.73),.007,ST,8); b.boxes([(-.06,s*.2482,.63)],[(.11,.002,.05)],WH); b.boxes([(-.06-.045+i*.010,s*.2495,.628) for i in range(10)],[(.003+.003*(i%3==0),.002,.030) for i in range(10)],DK)
            seams(b,q,[((-.338,s*.2435,z),(.218,s*.2435,z)) for s in(1,-1) for z in(.50,.78)],.0018)
    R.j('lid','box',(-.06,-.243,.812),'x',-2.0,0.); loft(b,[(.814,.276,.240,-.06,0,7),(.822,.284,.247,-.06,0,7),(.846,.284,.247,-.06,0,7),(.862,.262,.225,-.06,0,6)],SH2,n)
    if q==0: b.boxes([(-.06,.248,.826)],[(.07,.016,.034)],DK,bev=.004); b.boxes([(-.06+x,0,.864) for x in(-.13,0,.13)],[(.02,.34,.006)]*3,DK2,bev=.002)
    # what is inside when it is open
    R.j('load','box',(-.06,0,.50),'tz',-1.,1.)
    if q==0: b.boxes([(-.16,.08,.71),(-.02,-.08,.70),(.08,.09,.69),(-.17,-.10,.68)],[(.15,.18,.15),(.20,.15,.13),(.14,.20,.12),(.14,.14,.10)],['PLAIN_b98a55_.8'][0],bev=.004); b.boxes([(-.16,.08,.786),(-.02,-.08,.766)],[(.152,.03,.003),(.03,.152,.003)],'PLAIN_d8c9a8_.6')
def parcel(q): R=Rob(f'PARCEL_{q}',q); crate(R,q,'base'); return R
def mule(q):
    R=Rob(f'MULE_{q}',q); b=R.b; n=seg(q,48,14,8); r=.13
    loft(b,[(.25,.40,.235,0,0,4),(.27,.43,.262,0,0,4),(.36,.43,.262,0,0,4),(.385,.415,.25,0,0,4)],DK2,n)
    if q<2:
        for s in(1,-1): b.boxes([(0,s*.268,.318)],[(.62,.012,.05)],YE,bev=.004 if q==0 else 0); b.boxes([(x,s*.2745,.318) for x in(-.27,-.18,-.09,0,.09,.18,.27)],[(.03,.003,.05)]*7,DK,R=[Ry(.6)]*7) if q==0 else None
        b.boxes([(.435,0,.30)],[(.03,.46,.09)],RB,bev=.012 if q==0 else 0); b.boxes([(-.435,0,.30)],[(.03,.46,.09)],RB,bev=.012 if q==0 else 0)
        b.boxes([(.452,s*.18,.31) for s in(1,-1)],[(.012,.07,.03)]*2,LW,bev=.004 if q==0 else 0); b.boxes([(-.452,s*.18,.31) for s in(1,-1)],[(.012,.07,.03)]*2,SI,bev=.004 if q==0 else 0)
        if q==0: b.boxes([(-.455,s*.05,.30) for s in(1,-1)],[(.012,.03,.012)]*2,BR); b.boxes([(0,0,.245)],[(.5,.30,.04)],DK,bev=.01)
    # the frame that holds the box; the mast with the face
    b.boxes([(x,s*.255,.41) for x in(-.36,.24) for s in(1,-1)],[(.05,.035,.07)]*4,ST2,bev=.006 if q==0 else 0)
    S=[(.36,.055,.215,.355,0,3.2),(.60,.060,.215,.352,0,3.2),(.86,.058,.205,.345,0,3.2),(.95,.050,.180,.335,0,3.0),(.985,.030,.150,.325,0,3.0)]; loft(b,S,SH,n)
    if q<2: b.boxes([(.404,0,.80)],[(.018,.315,.205)],GL,bev=.03 if q==0 else 0,R=[Ry(-.06)]); screen(b,(.4155,0,.80),0,.27,.165,FC,-.06)
    if q==0:
        ringb(b,.655,.0605,.2155,3.2,SI,.005,.003,40,.3515); b.boxes([(.41,0,.52)],[(.012,.26,.12)],SH2,bev=.01); b.boxes([(.418,.06-.03*i,.52) for i in range(5)],[(.004,.012,.07)]*5,DK); b.boxes([(.33,s*.223,.75) for s in(1,-1)],[(.05,.012,.26)]*2,YE,bev=.004)
        b.rod((.30,.14,.95),(.295,.14,1.25),.004,DK,6); b.lathe([(0,.022),(.014,.016),(.016,0),(.010,-.012),(0,-.014)],SI,12,(.295,.14,1.26)); [b.rod((.375,s*.16,.955),(.375,s*.16,.975),.010,GL,10,cap=True) for s in(1,-1)]
    else: b.rod((.30,.14,.95),(.295,.14,1.25),.008,DK,4)
    # rocker and bogie: three wheels on each side, always on the ground
    for i,s in enumerate((1,-1)):
        c='LR'[i]; y=s*.305; R.j('rk'+c,'base',(.06,s*.27,.28),'y',-.5,.5); servo(b,q,(.06,s*.275,.28),'y',.045,.04,SH2) if q<2 else None
        if q<2: b.rods([(.06,s*.288,.28),(.06,s*.288,.28)],[(.30,s*.288,.17),(-.16,s*.288,.20)],.020,ST2,8 if q==0 else 5)
        R.j('bg'+c,'rk'+c,(-.16,s*.288,.20),'y',-.6,.6)
        if q<2: b.rods([(-.16,s*.288,.20),(-.16,s*.288,.20)],[(-.005,s*.288,r+.01),(-.315,s*.288,r+.01)],.018,ST2,8 if q==0 else 5); servo(b,q,(-.16,s*.290,.20),'y',.030,.035,DK2)
        for nm,x,pa in(('f',.30,'rk'),('m',-.005,'bg'),('r',-.315,'bg')): R.j('w'+nm+c,pa+c,(x,y+s*.035,r),'y',-99,99); wheel(b,q,(x,y+s*.035,r),r,.075,YE if q else ST2,5)
    # the box: it comes off, and it has a lid; a shelf of rollers pushes it out
    R.j('shelf','base',(-.06,0,.40),'tx',-.48,0.)
    if q<2: b.boxes([(-.06,s*.225,.402) for s in(1,-1)],[(.56,.02,.024)]*2,ST2,bev=.004 if q==0 else 0); b.rods([(-.30+i*.06,-.215,.402) for i in range(9)],[(-.30+i*.06,.215,.402) for i in range(9)],.0095,ST,8 if q==0 else 4)
    crate(R,q,'shelf')
    return R
# ------------------------------------------------------------------ COURTESY: serves and shows the way
def arm(R,q,nm,pa,s,sh,up,fo,m,c2,r=.045,grip=True):
    """a round arm: shoulder forward and out, upper arm that rolls, elbow, wrist, fingers. sh: the shoulder; hangs down at rest"""
    b=R.b; c=nm; x,y,z=sh; e=(x,y+s*.012,z-up); w=(x,y+s*.012,z-up-fo)
    R.j(c+'0',pa,sh,'y',-3.0,1.0); servo(b,q,(x,y-s*.012,z),'y',r*1.18,.075,m,c2)
    R.j(c+'1',c+'0',(x,y+s*.02,z),'x',-.25 if s>0 else -1.7,1.7 if s>0 else .25); b.lathe([(r*1.02*math.cos(t),r*1.02*math.sin(t)) for t in np.linspace(-pi/2,pi/2,seg(q,11,5,4))],c2,seg(q,22,8,5),(x,y+s*.030,z)); limb(b,q,(x,y+s*.028,z-.02),(e[0],e[1]+s*.004,e[2]+r*.8),r*.92,r*.80,m,2.3)
    R.j(c+'2',c+'1',e,'z',-1.6,1.6); R.j(c+'3',c+'2',e,'y',-2.5,.0); servo(b,q,e,'y',r*.86,.070,m,c2); limb(b,q,(e[0],e[1],e[2]-r*.75),(w[0],w[1],w[2]+.03),r*.80,r*.58,m,2.3); 
    if q==0: b.lathe([(r*.70,0),(r*.74,.006),(r*.74,.016),(r*.70,.022)],SI,24,(w[0],w[1],w[2]+.055)); cable(b,q,[(e[0]-.035,e[1],e[2]+.07),(e[0]-.085,e[1],e[2]+.02),(e[0]-.080,e[1],e[2]-.05),(e[0]-.03,e[1],e[2]-.09)],.006,DK)
    R.j(c+'4',c+'3',w,'y',-1.5,1.5); b.lathe([(r*.5*math.cos(t),r*.5*math.sin(t)) for t in np.linspace(-pi/2,pi/2,seg(q,9,5,3))],c2,seg(q,18,7,5),w)
    R.j(c+'5',c+'4',w,'z',-2.8,2.8)
    if q==2: b.boxes([(w[0],w[1],w[2]-.06)],[(.05,.05,.10)],m); return
    b.boxes([(w[0],w[1],w[2]-.045)],[(.060,.050,.050)],m,bev=.016)
    if not grip: return
    for i,sx in enumerate((1,-1)):
        R.j(c+'f'+str(i),c+'5',(w[0]+sx*.022,w[1],w[2]-.062),'y',-.9,.9); 
        for d in((-.013,.013) if sx>0 else (0,)):
            a=(w[0]+sx*.026,w[1]+d,w[2]-.066); k=(w[0]+sx*.040,w[1]+d,w[2]-.108); t=(w[0]+sx*.020,w[1]+d,w[2]-.150); b.rods([a,k],[k,t],.0095,c2 if q else m,seg(q,10,5)); 
            if q==0: b.rods([(k[0]-.004,k[1]-.011,k[2])],[(k[0]-.004,k[1]+.011,k[2])],.0105,c2,10); b.boxes([((k[0]+t[0])/2-sx*.0085,k[1],(k[2]+t[2])/2)],[(.006,.015,.034)],RB,R=[Ry(sx*.45)],bev=.002)
def head(R,q,pa,c,w,h,d,m,rim,ears=True):
    """a lens of dark glass in a shell; the face is drawn on it by the game"""
    b=R.b; x,y,z=c; n=seg(q,44,14,8)
    if q<2: b.lathe([(.050,-h*.60),(.042,-h*.52),(.040,-h*.40)],DK,seg(q,20,8),(x-.01,y,z))
    P=[(-d*.60,.35,2.2),(-d*.50,.72,2.4),(-d*.25,.95,2.6),(d*.05,1.,2.8),(d*.32,.985,2.8),(d*.40,.94,2.8)]; loft(b,[(x+a,w/2*k,h/2*k,y,z,p) for a,k,p in P],m,n,ax='x')
    loft(b,[(x+d*.33,w/2*.93,h/2*.92,y,z,2.8),(x+d*.43,w/2*.90,h/2*.88,y,z,2.8),(x+d*.50,w/2*.72,h/2*.68,y,z,2.6),(x+d*.53,w/2*.40,h/2*.36,y,z,2.4)],FC,n,ax='x',flat=(y,z,w*.78,h*.66))
    if q==0:
        t=np.linspace(0,2*pi,45); yy,zz=se(t,w/2*.955,h/2*.95,2.8); P=np.stack([np.full(45,x+d*.395),yy+y,zz+z],-1); T=nrm(np.gradient(P,axis=0)); N=nrm(np.cross(T,A(1,0,0))); a=np.linspace(0,2*pi,7); b.sheet(P[:,None]+.0045*(np.cos(a)[None,:,None]*N[:,None]+np.sin(a)[None,:,None]*A(1,0,0)),rim,None,True,fix=0)
        if ears: [servo(b,q,(x-d*.02,y+s*(w/2+.006),z),'y',h*.20,.028,m,DK) for s in(1,-1)]; [b.lathe([(h*.205,s*(w/2+.012)),(h*.215,s*(w/2+.016)),(h*.205,s*(w/2+.020))],SI,24,(x-d*.02,y,z),Rx(-pi/2)) for s in(1,-1)]
def courtesy(q):
    R=Rob(f'COURTESY_{q}',q); b=R.b; n=seg(q,48,16,8)
    loft(b,[(.025,.235,.215,0,0,2.2),(.05,.255,.235,0,0,2.2),(.12,.262,.242,0,0,2.2),(.135,.252,.232,0,0,2.2),(.145,.252,.232,0,0,2.2),(.155,.256,.236,0,0,2.2),(.20,.225,.205,0,0,2.2),(.24,.150,.140,-.005,0,2.2),(.30,.085,.085,-.01,0,2.),(.42,.060,.060,-.012,0,2.),(.62,.052,.056,-.012,0,2.),(.70,.062,.072,-.010,0,2.)],CR,n,True,[RB,CR,CR,DK,SI if q else DK,DK,CR,CR,CR,DK2,DK2] if q<2 else None)
    if q==0: ringb(b,.140,.252,.232,2.2,SI,.004,.003,56); [b.lathe([(.0605+i*.0,.44+i*.022),(.066,.447+i*.022),(.0605,.454+i*.022)],DK,24,(-.012,0,0)) for i in range(8)]; b.boxes([(-.262,s*.03,.10) for s in(1,-1)],[(.012,.022,.012)]*2,BR)
    if q<2: 
        for i,a in enumerate((0,2.094,-2.094)): c=(.17*math.cos(a),.17*math.sin(a),.035); R.j('o'+str(i),'base',c,'z',-99,99); b.lathe([(0,-.018),(.030,-.018),(.035,-.010),(.035,.010),(.030,.018),(0,.018)],RB,seg(q,18,8),c,Rz(a)@Ry(pi/2))
    R.j('waist','base',(-.01,0,.70),'y',-.25,.60); z=0
    loft(b,[(.69,.070,.085,-.008,0,2.2),(.72,.092,.112,-.006,0,2.2),(.80,.112,.140,0,0,2.3),(.92,.122,.160,.004,0,2.4),(1.02,.118,.168,.002,0,2.4),(1.09,.100,.155,-.004,0,2.4),(1.135,.070,.105,-.008,0,2.2),(1.155,.046,.055,-.010,0,2.)],CR,n)
    if q<2: loft(b,[(.735,.1005,.1235,-.004,0,2.2),(.745,.107,.130,-.004,0,2.2),(.757,.1055,.1285,-.003,0,2.2)],CO,n,False); b.boxes([(.121,0,.97)],[(.014,.062,.040)],DK,bev=.008,R=[Ry(-.06)]); b.boxes([(.1285,0,.97)],[(.003,.044,.022)],SI,R=[Ry(-.06)])
    if q==0: seams(b,q,[((.107,s*.075,.80),(.108,s*.085,1.03)) for s in(1,-1)],.0016,DK2); ringb(b,1.105,.0955,.148,2.4,CO,.003,.002,48,-.005); [b.boxes([(-.114,0,.86+i*.018)],[(.012,.12,.007)],DK,bev=.002) for i in range(6)]
    [arm(R,q,c,'waist',s,(-.002,s*.190,1.035),.265,.245,CR,DK2,.043) for c,s in(('L',1),('R',-1))]
    R.j('neck','waist',(-.010,0,1.17),'z',-1.4,1.4); R.j('nod','neck',(-.012,0,1.21),'y',-.5,.6); head(R,q,'nod',(.012,0,1.315),.300,.225,.200,CR,CO)
    # the tray: it lies on the fingertips when the hand is turned up, so here it hangs head down. Five glasses, each may be taken
    a=(.0,.202,.372); R.j('tray','L5',a,'tz',-1.,1.); DN=Rx(pi)
    if q<2: b.lathe([(0,0),(.165,0),(.178,.014),(.182,.014),(.170,-.005),(0,-.005)],CO,seg(q,36,12),a,DN)
    for i in range(5):
        t=i*2*pi/5; c=(a[0]+.098*math.cos(t),a[1]+.098*math.sin(t),a[2]); R.j('g'+str(i),'tray',c,'tz',-1.,1.)
        if q<2: b.lathe([(0,.0005),(.024,.001),(.026,.004),(.031,.092),(.029,.092),(.024,.008),(0,.006)],'PLAIN_cfe4ea_.05_.2',seg(q,18,7),c,DN); b.lathe([(.0285,.066),(0,.066)],['PLAIN_9fd0e2_.05','PLAIN_e8b46a_.05'][i%2],seg(q,18,7),c,DN)
    return R
# ------------------------------------------------------------------ ANVIL: mends what is broken
def anvil(q):
    R=Rob(f'ANVIL_{q}',q); b=R.b; n=seg(q,48,14,8)
    loft(b,[(.34,.46,.27,0,0,5),(.37,.52,.32,0,0,5),(.50,.55,.345,0,0,5),(.515,.535,.335,0,0,5),(.53,.535,.335,0,0,5),(.545,.545,.342,0,0,5),(.64,.52,.32,-.01,0,5),(.685,.44,.27,-.03,0,4.5)],OR,n,True,[DK2,DK2,DK,SI if q else DK,DK,OR,OR] if q<2 else None)
    if q<2:
        for s in(1,-1): b.boxes([(0,s*.334,.435)],[(.80,.012,.06)],YE,bev=.003 if q==0 else 0); q==0 and b.boxes([(-.36+i*.09,s*.3412,.435) for i in range(9)],[(.040,.003,.060)]*9,DK,R=[Ry(.7)]*9)
        b.boxes([(.545,s*.22,.46) for s in(1,-1)],[(.025,.10,.06)]*2,LW,bev=.008 if q==0 else 0); b.boxes([(.555,0,.45)],[(.03,.26,.09)],GL,bev=.01 if q==0 else 0); screen(b,(.573,0,.45),0,.22,.065,FC)
    if q==0:
        ringb(b,.5225,.535,.335,5,SI,.004,.003,72); b.boxes([(-.30,0,.690)],[(.22,.36,.03)],DK2,bev=.008); [b.boxes([(-.39+i*.03,0,.708)],[(.012,.32,.010)],DK) for i in range(7)]; b.boxes([(-.555,s*.05,.44) for s in(1,-1)],[(.014,.03,.014)]*2,BR); seams(b,q,[((.16,-.28,.686),(.16,.28,.686)),((-.16,-.28,.686),(-.16,.28,.686))]); [b.rod((sx*.42,sy*.25,.64),(sx*.42,sy*.25,.70),.012,ST,10,cap=True) for sx in(1,-1) for sy in(1,-1)]; b.rods([(sx*.42,sy*.25,.70) for sx,sy in((1,1),(-1,1),(-1,-1))],[(sx*.42,sy*.25,.70) for sx,sy in((-1,1),(-1,-1),(1,-1))],.010,ST,8)
        # the rack of tools at the stern
        for i,y in enumerate((-.13,0,.13)): b.boxes([(-.47,y,.73)],[(.07,.08,.10)],DK2,bev=.01); b.lathe([(0,.0),(.026,0),(.026,.05),(.012,.07),(.012,.11 if i else .09),(0,.115)],[ST,YE,ST2][i],14,(-.47,y,.775)); b.lathe([(.0265,.012),(.0285,.016),(.0265,.020)],SI,14,(-.47,y,.775))
    # four legs, a wheel at each foot; at work they spread and a claw holds on
    for c,sx,sy in(('A',1,1),('B',1,-1),('C',-1,1),('D',-1,-1)):
        h=(sx*.40,sy*.33,.43); k=(sx*.52,sy*.42,.36); f=(sx*.52,sy*.44,.125); R.j('h'+c,'base',h,'x',-1.0,1.0); servo(b,q,h,'x',.062,.10,OR if q else SH2,DK); 
        if q<2: limb(b,q,h,k,.050,.045,DK2,3.)
        R.j('k'+c,'h'+c,k,'x',-1.2,1.2); servo(b,q,k,'x',.050,.085,SH2,DK) if q<2 else None; limb(b,q,(k[0],k[1]+sy*.008,k[2]-.03),(f[0],f[1]-sy*.0,f[2]+.05),.044,.036,OR,3.2)
        if q==0: b.rod((k[0]-sx*.055,k[1],k[2]-.01),(k[0]-sx*.055,k[1]+sy*.004,k[2]-.10),.012,ST,10); b.rod((k[0]-sx*.055,k[1]+sy*.004,k[2]-.08),(f[0]-sx*.045,f[1],f[2]+.03),.016,DK2,10); cable(b,q,[(h[0],h[1],h[2]+.06),(h[0]+sx*.07,h[1]+sy*.05,h[2]+.09),(k[0],k[1]+sy*.07,k[2]+.05),(k[0],k[1]+sy*.05,k[2]-.08)],.008,RB); b.boxes([(k[0],k[1]+sy*.052,k[2]-.12)],[(.05,.004,.05)],YE)
        R.j('t'+c,'k'+c,f,'y',-99,99); wheel(b,q,(f[0],f[1]+sy*.045,f[2]),.125,.085,DK2,6)
    # the big arm
    z0=.69; R.j('m0','base',(.12,0,z0),'z',-3.,3.); b.lathe([(.150,0),(.150,.045),(.135,.060),(.105,.065),(0,.065)],DK2,seg(q,36,12,8),(.12,0,z0)); b.boxes([(.12,s*.075,z0+.14) for s in(1,-1)],[(.15,.035,.19)]*2,OR,bev=.014 if q<2 else 0); 
    if q==0: a=np.arange(10)*2*pi/10; b.rods([(.12+.128*math.cos(x),.128*math.sin(x),z0+.05) for x in a],[(.12+.128*math.cos(x),.128*math.sin(x),z0+.068) for x in a],.009,ST,6); b.lathe([(.1505,.012),(.153,.016),(.153,.026),(.1505,.030)],YE,40,(.12,0,z0))
    s0=(.12,0,z0+.19); R.j('m1','m0',s0,'y',-1.7,1.9); servo(b,q,s0,'y',.078,.115,SH2,DK); e0=(-.34,0,z0+.19); limb(b,q,(.06,0,z0+.19),(-.28,0,z0+.19),.060,.050,OR,3.4); servo(b,q,e0,'y',.064,.13,SH2,DK)
    if q==0: b.rod((.10,.0,z0+.275),(-.10,0,z0+.265),.017,DK2,12,cap=True); b.rod((-.10,0,z0+.265),(-.27,0,z0+.255),.009,ST,10); cable(b,q,[(.10,.07,z0+.24),(-.05,.10,z0+.30),(-.20,.10,z0+.30),(-.33,.085,z0+.23)],.010,RB); cable(b,q,[(.10,-.07,z0+.24),(-.05,-.10,z0+.29),(-.20,-.10,z0+.29),(-.33,-.085,z0+.23)],.007,'PLAIN_8a2f22_.6'); b.boxes([(-.10,s*.0605,z0+.19) for s in(1,-1)],[(.10,.004,.05)]*2,YE)
    R.j('m2','m1',e0,'y',-2.9,2.9); w0=(.10,0,z0+.335); b.boxes([(-.34,0,z0+.27)],[(.09,.085,.13)],DK2,bev=.012 if q<2 else 0); limb(b,q,(-.33,0,z0+.335),(.05,0,z0+.335),.050,.038,OR,3.4); servo(b,q,w0,'y',.044,.088,SH2,DK)
    if q==0: cable(b,q,[(-.32,.06,z0+.33),(-.22,.085,z0+.41),(-.05,.08,z0+.41),(.08,.05,z0+.36)],.009,RB); b.boxes([(-.13,0,z0+.386)],[(.16,.05,.006)],DK,bev=.002)
    R.j('m3','m2',w0,'y',-2.1,2.1); b.rod(w0,(.20,0,z0+.335),.034,DK2,seg(q,18,8,5),cap=True)
    R.j('m4','m3',(.20,0,z0+.335),'x',-3.1,3.1); b.lathe([(0,0),(.046,0),(.050,.008),(.050,.034),(.040,.044),(0,.044)],ST2,seg(q,26,10,6),(.20,0,z0+.335),Ry(pi/2)); t0=(.244,0,z0+.335)
    if q<2: b.lathe([(.022,0),(.022,.075),(.013,.095),(.013,.150),(0,.152)],ST,seg(q,18,7),t0,Ry(pi/2)); b.boxes([(.27,s*.033,z0+.335) for s in(1,-1)],[(.07,.012,.022)]*2,YE,bev=.004 if q==0 else 0); b.boxes([(.255,0,z0+.385)],[(.045,.05,.035)],GL,bev=.008 if q==0 else 0); b.boxes([(.279,0,z0+.385)],[(.003,.026,.018)],LW)
    R.j('bcn','base',(-.18,.22,.70),'z',-99,99)
    if q<2: b.lathe([(.032,0),(.032,.014),(0,.014)],DK,seg(q,18,8),(-.18,.22,.685)); b.lathe([(.026,.014),(.026,.055),(.018,.066),(0,.068)],'EMIT_ff9a2e_3',seg(q,18,8),(-.18,.22,.685)); b.boxes([(-.164,.22,.722)],[(.004,.034,.040)],LW)
    return R
# ------------------------------------------------------------------ USHER: looks after the platforms
def usher(q):
    R=Rob(f'USHER_{q}',q); b=R.b; n=seg(q,48,16,8)
    loft(b,[(.025,.215,.235,0,0,2.4),(.05,.235,.255,0,0,2.4),(.11,.240,.260,0,0,2.4),(.122,.230,.250,0,0,2.4),(.134,.230,.250,0,0,2.4),(.146,.236,.256,0,0,2.4),(.21,.19,.215,-.01,0,2.4),(.27,.125,.165,-.015,0,2.6),(.42,.095,.150,-.018,0,2.8),(1.20,.080,.155,-.020,0,3.0),(1.33,.070,.145,-.020,0,3.0),(1.365,.050,.115,-.020,0,2.8)],SH,n,True,[RB,TE,TE,DK,SI if q else DK,DK,TE,SH,SH,SH,SH] if q<2 else None)
    if q==0: ringb(b,.128,.230,.250,2.4,SI,.004,.003,56); b.boxes([(-.24,s*.03,.09) for s in(1,-1)],[(.012,.022,.012)]*2,BR); [b.boxes([(-.104,0,.50+i*.022)],[(.010,.14,.009)],DK,bev=.002) for i in range(8)]; seams(b,q,[((-.02,s*.1545,.45),(-.02,s*.156,1.18)) for s in(1,-1)],.0016)
    if q<2:
        for i,a in enumerate((0,2.094,-2.094)): c=(.15*math.cos(a),.16*math.sin(a),.035); R.j('o'+str(i),'base',c,'z',-99,99); b.lathe([(0,-.018),(.030,-.018),(.035,-.010),(.035,.010),(.030,.018),(0,.018)],RB,seg(q,18,8),c,Rz(a)@Ry(pi/2))
    # the board on its chest
    R.j('tilt','base',(.07,0,.62),'y',-.45,.10); loft(b,[(.60,.012,.170,.078,0,6),(.615,.020,.186,.080,0,6),(1.125,.020,.186,.080,0,6),(1.14,.012,.170,.078,0,6)],DK,n) ; b.boxes([(.1005,0,.87)],[(.004,.345,.50)],GL,bev=.0015) if q<2 else None; screen(b,(.1035,0,.87),0,.325,.475,BD)
    # two arms with a round paddle each: green to board, amber to wait
    for c,s in(('L',1),('R',-1)):
        h=(-.02,s*.170,1.235); R.j(c+'0','base',h,'y',-3.1,.6); servo(b,q,(h[0],s*.172,h[2]),'y',.050,.050,TE,DK); R.j(c+'1',c+'0',h,'x',-.1 if s>0 else -1.6,1.6 if s>0 else .1); limb(b,q,(-.02,s*.198,1.225),(-.02,s*.205,.97),.030,.024,SH); servo(b,q,(-.02,s*.205,.95),'y',.028,.045,TE,DK)
        R.j(c+'2',c+'1',(-.02,s*.205,.95),'y',-2.4,.1); limb(b,q,(-.02,s*.205,.93),(-.02,s*.205,.72),.024,.018,SH); pc=(-.02,s*.205,.62); b.lathe([(0,-.010),(.078,-.010),(.088,-.004),(.088,.004),(.078,.010),(0,.010)],DK2,seg(q,32,12,7),pc,Ry(pi/2)); 
        for f in(1,-1): b.lathe([(.060,f*.0105),(.062,f*.0125),(.074,f*.0125),(.076,f*.0105)],SI,seg(q,32,12,7),pc,Ry(pi/2)); b.boxes([(-.02+f*.011,s*.205,.62)],[(.003,.012,.070)],WH) if q==0 else None
    R.j('neck','base',(-.02,0,1.37),'z',-1.6,1.6); R.j('nod','neck',(-.02,0,1.40),'y',-.4,.5); head(R,q,'nod',(0,0,1.500),.290,.190,.180,SH,TE)
    if q<2: b.lathe([(.040,0),(.040,.012),(.030,.034),(0,.040)],SI,seg(q,24,8),(-.02,0,1.592))
    return R
# ------------------------------------------------------------------ LINDEN: helps
def linden(q):
    R=Rob(f'LINDEN_{q}',q); b=R.b; n=seg(q,48,16,8)
    loft(b,[(.03,.215,.215,0,0,2.2),(.055,.240,.240,0,0,2.2),(.12,.250,.250,0,0,2.2),(.135,.242,.242,0,0,2.2),(.147,.242,.242,0,0,2.2),(.160,.250,.250,0,0,2.2),(.30,.262,.268,-.005,0,2.3),(.46,.250,.262,-.008,0,2.4),(.62,.215,.232,-.010,0,2.4),(.76,.170,.190,-.012,0,2.3),(.86,.115,.135,-.012,0,2.2),(.90,.070,.080,-.012,0,2.)],WH,n,True,[RB,SO,SO,DK,SI if q else DK,DK,WH,WH,WH,WH,WH] if q<2 else None)
    if q<2:
        for i,a in enumerate((0,2.094,-2.094)): c=(.16*math.cos(a),.16*math.sin(a),.035); R.j('o'+str(i),'base',c,'z',-99,99); b.lathe([(0,-.018),(.030,-.018),(.035,-.010),(.035,.010),(.030,.018),(0,.018)],RB,seg(q,18,8),c,Rz(a)@Ry(pi/2))
    R.on('base')
    if q==0:
        ringb(b,.141,.242,.242,2.2,SI,.004,.003,56); ringb(b,.70,.1935,.2125,2.35,GN,.008,.003,56,-.011); b.boxes([(-.25,s*.03,.10) for s in(1,-1)],[(.012,.022,.012)]*2,BR)
        # the leaf that is its sign, on the chest
        t=np.linspace(0,1,13); w=.034*np.sin(t**.8*pi)**.9; zz=.615+.10*(t-.5); fx_=lambda z,y: .2085-.231*(z-.62)-y*y*2.4; [b.sheet(np.stack([np.stack([fx_(zz+k*.016,s*w*k),s*(.0016+w*k),zz+k*.016],-1) for k in(0.,.5,1.)],1),GN,None,True,to=(2,0,.6)) for s in(1,-1)]; b.rod((fx_(.548,0),0,.548),(fx_(.572,0),0,.572),.0025,GN,6)
    # three drawers with what is needed
    for i,z in enumerate((.25,.355,.46)):
        R.j('d'+str(i),'base',(.20,0,z),'tx',0.,.20); x=.2555-.004*i-(.004 if i==2 else 0); W=.24-.012*i; P=np.linspace(-W/2,W/2,seg(q,9,3,2)); f=lambda y,dx=0.: x+dx-.012-.9*(y*y)
        if q<2: b.sheet(np.stack([np.stack([f(P,.014),P,np.full(len(P),z+h)],-1) for h in(-.044,.044)],1),SO,None,True,to=(3,0,z)); b.boxes([(x+.002-.004,0,z+.020)],[(.012,.10,.012)],DK2,bev=.004 if q==0 else 0)
        if q==0: [b.sheet(np.stack([np.stack([f(P,.014-.03*k),P,np.full(len(P),z+s*.044)],-1) for k in(0,1)],1),SO,None,True) for s in(1,-1)]; b.boxes([(x-.11,0,z-.035)],[(.20,W-.03,.006)],ST2); b.boxes([(x-.11,s*(W/2-.018),z-.01) for s in(1,-1)],[(.20,.005,.055)]*2,ST2); b.boxes([(x-.05-.05*j,-.06+.05*k,z-.012) for j in range(3) for k in range(3)],[(.036,.036,.036)]*9,[GN,WH,TE][i],bev=.006)
    # soft arms with mitten hands
    [arm(R,q,c,'base',s,(-.012,s*.232,.740),.215,.200,WH,GN,.044) for c,s in(('L',1),('R',-1))]
    R.j('neck','base',(-.012,0,.91),'z',-1.4,1.4); R.j('nod','neck',(-.012,0,.945),'y',-.5,.6); head(R,q,'nod',(.010,0,1.055),.310,.245,.230,WH,GN)
    # a case of supplies on its back
    R.on('base'); loft(b,[(.36,.075,.160,-.300,0,6),(.375,.088,.172,-.302,0,6),(.66,.088,.172,-.280,0,6),(.675,.075,.160,-.278,0,6)],GN,seg(q,36,10,7)) if q<2 else b.boxes([(-.29,0,.52)],[(.16,.33,.30)],GN)
    if q==0: b.boxes([(-.392,0,.52)],[(.004,.100,.032),][:1],WH); b.boxes([(-.392,0,.52)],[(.0045,.032,.100)],WH); b.boxes([(-.29,s*.1745,.62) for s in(1,-1)],[(.05,.008,.03)]*2,ST,bev=.003); b.rod((-.30,-.05,.69),(-.30,.05,.69),.008,DK,8); b.rods([(-.30,s*.05,.672) for s in(1,-1)],[(-.30,s*.05,.69) for s in(1,-1)],.008,DK,8)
    return R
# ------------------------------------------------------------------ MOTE: flies along the house fronts and looks
def mote(q):
    R=Rob(f'MOTE_{q}',q); b=R.b; n=seg(q,40,14,8)
    loft(b,[(-.050,.060,.050,0,0,2.4),(-.040,.115,.085,0,0,2.4),(-.006,.150,.105,0,0,2.4),(.0,.146,.101,0,0,2.4),(.006,.146,.101,0,0,2.4),(.012,.150,.105,0,0,2.4),(.045,.110,.080,-.01,0,2.4),(.060,.055,.045,-.02,0,2.4)],WH,n,True,[DK2,DK2,DK,SI if q else DK,DK,WH,OR] if q<2 else None)
    if q==0: ringb(b,.003,.146,.101,2.4,SI,.003,.002,48); b.rod((-.05,0,.05),(-.075,0,.12),.0025,DK,6); b.boxes([(-.075,s*.045,.036) for s in(1,-1)],[(.05,.02,.006)]*2,DK,bev=.002)
    for i,(sx,sy) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
        c=(sx*.185,sy*.185,.0); R.on('base'); b.lathe([(.122,-.034),(.128,-.030),(.132,.0),(.128,.026),(.120,.034),(.116,.024),(.114,-.020),(.122,-.034)],WH if q else [WH,OR][int(sx<0)],seg(q,36,12,7),c); 
        if q<2: limb(b,q,(sx*.085,sy*.055,0),(sx*.105,sy*.105,0),.026,.018,DK2); b.lathe([(0,-.018),(.020,-.018),(.024,-.008),(.024,.004),(0,.010)],DK2,seg(q,16,6),c); a=np.arange(3)*2*pi/3+.5; b.boxes([(c[0]+.068*math.cos(x),c[1]+.068*math.sin(x),-.012) for x in a],[(.10,.006,.012)]*3,DK2,R=[Rz(x) for x in a]); b.boxes([(c[0]+sx*.093,c[1]+sy*.093,.0)],[(.012,.012,.016)],LW if sx>0 else 'EMIT_ff5a3a_4',R=[Rz(.78)])
        if q==0: b.lathe([(.1285,-.012),(.1335,-.008),(.1335,.008),(.1285,.012)],SI if False else DK,36,c); [b.rod((c[0]+sx*.02,c[1]+sy*.09,-.030),(c[0]+sx*.03,c[1]+sy*.10,-.085),.004,DK,6)]
        R.j('v'+str(i),'base',c,'z',-999,999); k=5 if q==0 else 3
        for j in range(k):
            a=j*2*pi/k; r=np.linspace(.018,.112,5 if q==0 else 2); P=[]
            for e in(-1,1): w=.017*(1-.35*r/.112); P.append(np.stack([c[0]+r*math.cos(a)-e*w*math.sin(a),c[1]+r*math.sin(a)+e*w*math.cos(a),.006+e*.010*(1.3-r/.112)],-1))
            P=np.stack(P,1); b.sheet(P,DK,None,True,fix=1); b.sheet(P-A(0,0,.0012),DK,None,True,flip=True,fix=1)
    R.j('eye0','base',(.085,0,-.045),'z',-2.6,2.6); b.boxes([(.085,s*.043,-.070) for s in(1,-1)],[(.022,.008,.055)]*2,DK2,bev=.003 if q==0 else 0); b.boxes([(.085,0,-.046)],[(.024,.092,.010)],DK2) if q<2 else None
    R.j('eye1','eye0',(.085,0,-.080),'y',-.6,1.7); t=np.linspace(-pi/2,pi/2,seg(q,13,6,4)); b.lathe(np.column_stack([.037*np.cos(t),.037*np.sin(t)]),WH,seg(q,24,8,6),(.085,0,-.080)); 
    if q<2: b.lathe([(.024,.030),(.026,.040),(.020,.041),(.017,.036),(0,.035)],GL,seg(q,22,8),(.085,0,-.080),Ry(pi/2)); b.lathe([(.0265,.0385),(.0285,.0405),(.0265,.0425)],SI,22,(.085,0,-.080),Ry(pi/2)) if q==0 else None
    return R
# ------------------------------------------------------------------ the post they come home to
def dockp(q):
    R=Rob(f'DOCK_{q}',q); b=R.b
    b.boxes([(-.05,0,.0125)],[(1.05,.86,.025)],DK2,bev=.010 if q<2 else 0); b.boxes([(-.55,0,.50)],[(.16,.62,1.0)],SH,bev=.030 if q<2 else 0)
    if q<2:
        b.boxes([(-.466,0,.52)],[(.012,.46,.80)],DK,bev=.004); b.boxes([(-.455,0,.86)],[(.010,.34,.012)],SI); b.boxes([(-.452,s*.03,z) for s in(1,-1) for z in(.10,.30,.33,.44)],[(.024,.026,.012)]*8,BR,bev=.002); b.boxes([(-.55,0,1.03)],[(.13,.50,.06)],TE,bev=.02 if q==0 else 0)
        b.boxes([(-.05,s*.36,.0265) for s in(1,-1)],[(.86,.030,.004)]*2,'EMIT_62c4ff_4')
    if q==0:
        b.boxes([(.35-.10*i,0,.0262) for i in range(7)],[(.020,.50,.003)]*7,YE,R=[Rz(0)]*7); b.lathe([(.050,0),(.050,.010),(.040,.014),(0,.014)],SH2,24,(-.55,0,1.06)); b.boxes([(-.459,0,.70)],[(.004,.20,.13)],GL); screen(b,(-.4565,0,.70),0,.18,.11,FC); cable(b,q,[(-.462,.18,.60),(-.40,.20,.45),(-.42,.17,.30),(-.462,.14,.28)],.010,RB); cable(b,q,[(-.462,-.18,.60),(-.40,-.20,.45),(-.42,-.17,.30),(-.462,-.14,.28)],.010,RB); [b.rod((x,s*.38,.025),(x,s*.38,.034),.012,ST,10,cap=True) for x in(-.40,.38) for s in(1,-1)]
    return R
# ------------------------------------------------------------------ what the robots work at
def node(q):
    """a cabinet of the net in the street: door, two modules that slide out, a lamp that tells how it does"""
    R=Rob(f'NODE_{q}',q); b=R.b; b.boxes([(0,0,.06)],[(.50,.72,.12)],DK2,bev=.012 if q<2 else 0)
    if q==2: b.boxes([(0,0,.62)],[(.44,.66,1.0)],SH2); b.boxes([(0,0,1.17)],[(.48,.70,.10)],TE); R.j('lamp','base',(0,0,1.25),'z',-9,9); b.boxes([(0,0,1.25)],[(.10,.10,.06)],SI); return R
    b.boxes([(-.20,0,.62),(0,.315,.62),(0,-.315,.62),(0,0,.135),(0,0,1.105)],[(.04,.66,1.0),(.44,.03,1.0),(.44,.03,1.0),(.44,.66,.03),(.44,.66,.03)],SH2,bev=.006 if q==0 else 0); b.boxes([(0,0,1.16)],[(.50,.74,.09)],TE,bev=.022 if q==0 else 0); b.boxes([(-.175,0,.62)],[(.012,.60,.94)],DK)
    R.j('lamp','base',(0,0,1.205),'z',-9,9); b.lathe([(.055,0),(.055,.012),(.040,.012)],DK,seg(q,24,8),(0,0,1.205)); b.lathe([(.040,.0),(.040,.045),(.028,.060),(0,.063)],SI,seg(q,24,8),(0,0,1.205)); R.on('base')
    if q==0:
        b.boxes([(-.03,s*.28,z) for s in(1,-1) for z in(.52,.88)],[(.28,.03,.012)]*4,ST2); [cable(b,q,[(-.16,y,.95),(-.05,y+.03,.90),(-.12,y,.60),(-.16,y*.8,.20)],.009,m) for y,m in((.22,RB),(.16,'PLAIN_8a2f22_.6'),(-.20,'PLAIN_2f6f9e_.5'),(-.26,RB))]; b.boxes([(-.165,0,.27)],[(.02,.50,.16)],DK2,bev=.004); b.boxes([(-.150,y,.27) for y in np.linspace(-.20,.20,7)],[(.02,.035,.10)]*7,[ST,BR,DK][1]); [b.boxes([(-.10,s*.3305,.35+i*.05)],[(.20,.004,.02)],DK) for s in(1,-1) for i in range(8)]
    for i,z in enumerate((.88,.52)):
        R.j('m'+str(i),'base',(0,0,z),'tx',0.,.42); b.boxes([(-.01,0,z-.005+.10)],[(.32,.52,.17)],DK2,bev=.008 if q==0 else 0); b.boxes([(.155,0,z+.095)],[(.012,.50,.15)],ST2,bev=.003 if q==0 else 0); b.boxes([(.163,.17,z+.13)],[(.004,.08,.02)],SI)
        if q==0: b.rod((.19,-.12,z+.095),(.19,.06,z+.095),.009,DK,10,cap=True); b.rods([(.158,y,z+.095) for y in(-.11,.05)],[(.19,y,z+.095) for y in(-.11,.05)],.007,DK,8); [b.boxes([(.1625,.10+.025*k,z+.06)],[(.004,.012,.035)],DK) for k in range(5)]; b.lathe([(0,.0),(.012,0),(.012,.012),(0,.012)],BR,12,(.158,-.20,z+.06),Ry(pi/2))
    R.j('door','base',(.215,.325,.62),'z',-.0,2.2); b.boxes([(.225,0,.62)],[(.022,.655,.985)],SH,bev=.006 if q==0 else 0); b.boxes([(.238,0,.90)],[(.006,.30,.18)],GL,bev=.002 if q==0 else 0); screen(b,(.2415,0,.90),0,.27,.155,FC)
    if q==0: b.boxes([(.240,-.27,.62)],[(.012,.03,.16)],DK,bev=.004); b.rod((.252,-.27,.57),(.252,-.27,.67),.008,ST,10,cap=True); b.boxes([(.2375,0,.30)],[(.004,.42,.20)],YE); b.boxes([(.2395,-.13+.065*i,.30) for i in range(5)],[(.003,.026,.20)]*5,DK,R=[Rx(.5)]*5); [servo(b,q,(.215,.33,z),'z',.014,.08,ST) for z in(.25,.62,.98)]
    return R
def hatch(q):
    """the head of a goods lift: behind the shutter a table with rollers, as high as the shelf of a MULE; the lift itself runs below the pavement"""
    R=Rob(f'HATCH_{q}',q); b=R.b; e=lambda x: x if q==0 else 0
    if q==2: b.boxes([(-.05,0,.62)],[(.90,.92,1.24)],SH); b.boxes([(-.05,0,1.30)],[(.98,1.0,.12)],YE); R.j('lamp','base',(.30,0,1.40),'z',-9,9); b.boxes([(.30,0,1.39)],[(.10,.10,.06)],SI); return R
    b.boxes([(-.05,0,.03)],[(1.02,1.04,.06)],DK2,bev=e(.012)); b.boxes([(-.05,s*.44,.62) for s in(1,-1)],[(.90,.05,1.20)]*2,SH,bev=e(.010)); b.boxes([(-.48,0,.62)],[(.04,.90,1.20)],SH); b.boxes([(-.05,0,1.26)],[(.98,1.0,.16)],YE,bev=e(.03)); b.boxes([(.36,0,1.07)],[(.08,.84,.24)],SH,bev=e(.008)); b.boxes([(.36,0,.22)],[(.08,.84,.33)],SH,bev=e(.008))
    b.boxes([(-.455,0,.62)],[(.01,.84,1.18)],DK); b.boxes([(-.05,s*.412,.62) for s in(1,-1)],[(.82,.006,1.18)]*2,DK2); b.boxes([(-.05,0,1.17)],[(.80,.80,.02)],DK); b.boxes([(-.05,0,.07)],[(.80,.80,.02)],DK); b.boxes([(-.10,s*.40,1.10) for s in(1,-1)],[(.5,.02,.03)]*2,LW)
    screen(b,(.4045,.20,1.08),0,.30,.12,FC); b.boxes([(.402,.20,1.08)],[(.004,.33,.15)],GL)
    R.j('lamp','base',(.30,0,1.34),'z',-9,9); b.lathe([(.055,0),(.055,.012),(.040,.012)],DK,seg(q,24,8),(.30,0,1.34)); b.lathe([(.040,.0),(.040,.045),(.028,.060),(0,.063)],SI,seg(q,24,8),(.30,0,1.34)); R.on('base')
    if q==0:
        b.boxes([(.4035,-.28+.075*i,.17) for i in range(8)],[(.003,.030,.12)]*8,DK,R=[Rx(.55)]*8); b.boxes([(.402,0,.17)],[(.004,.62,.12)],YE); [b.boxes([(-.30,s*.4665,.35+i*.05)],[(.24,.004,.02)],DK) for s in(1,-1) for i in range(9)]; b.boxes([(.4035,-.26,1.08)],[(.005,.16,.13)],DK,bev=.002); b.lathe([(0,.0),(.020,0),(.022,.006),(.014,.012),(0,.012)],SI,18,(.405,-.26,1.08),Ry(pi/2))
    R.j('shut','base',(.36,0,.945),'sz',.06,1.); b.boxes([(.372,0,.40+.0365*i+.018) for i in range(15)],[(.014,.82,.034)]*15,ST2,bev=e(.004)); b.boxes([(.374,0,.40)],[(.022,.82,.03)],YE)
    R.j('plat','base',(-.05,0,.40),'tz',-1.3,0.); b.boxes([(-.03,0,.372)],[(.72,.62,.045)],DK2,bev=e(.006)); b.rods([(-.35+.066*i,-.26,.402) for i in range(11)],[(-.35+.066*i,.26,.402) for i in range(11)],.0095,ST,8 if q==0 else 4); b.boxes([(-.03,s*.29,.40) for s in(1,-1)],[(.72,.02,.03)]*2,ST2); b.boxes([(-.05,0,.20)],[(.22,.22,.32)],ST2,bev=e(.01))
    return R
FAM=[('BRUSH',brush),('MULE',mule),('COURTESY',courtesy),('ANVIL',anvil),('USHER',usher),('LINDEN',linden),('MOTE',mote),('DOCK',dockp),('PARCEL',parcel),('NODE',node),('HATCH',hatch)]
def kindof(m): return 3 if m==FC else 4 if m==BD else 2 if m==LW else 1 if m==SI else 5 if m.startswith('EMIT') else 0
def lin(h): c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return [x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in c]
def props(m):
    if m in(FC,BD): return [0.002,.003,.004],.12,0.
    e=m.split('_'); f=[float(x) for x in e[2:]]; return lin(e[1]),(f[0] if e[0]=='PLAIN' else .4),(f[1] if e[0]=='PLAIN' and len(f)>1 else 0.)
def pack(R,o):
    """one skin for the whole robot: colour, shade, joint and surface go into its corners"""
    b=R.b; me=o.data; n=len(me.vertices); bone=np.concatenate(b.bo); mv=np.zeros(n,int); k=0
    for f,m in zip(b.f,b.m): mv[f.reshape(-1)]=np.repeat(m,f.shape[1])
    pr=[props(m) for m in b.mats]; C=np.array([p[0] for p in pr])[mv]; S=np.array([[p[1],p[2],kindof(m)*32/255] for p,m in zip(pr,b.mats)])[mv]
    ao=np.ones(n); ca=me.color_attributes.get('Col')
    if ca:
        c=np.empty(len(ca.data)*4,F32); ca.data.foreach_get('color',c); c=c.reshape(-1,4)[:,0]; li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); s=np.zeros(n); w=np.zeros(n); np.add.at(s,li,c); np.add.at(w,li,1); ao=s/np.maximum(w,1)
        for a in list(me.color_attributes): me.color_attributes.remove(a)
    ao=np.clip(ao,.05,1); me.color_attributes.new('Col','FLOAT_COLOR','POINT').data.foreach_set('color',np.concatenate([np.sqrt(C),ao[:,None]],1).astype(F32).ravel()); me.color_attributes.new('W','FLOAT_COLOR','POINT').data.foreach_set('color',np.concatenate([(bone/255)[:,None],S],1).astype(F32).ravel()); me.color_attributes.active_color_index=0
    me.materials.clear(); me.materials.append(kit.mat('PLAIN_808080_.6'))
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x.startswith('k=')]; pick=[int(x) for x in a[0][2:].split(',')] if a else range(len(FAM)); ALL=[]; BOOK={}
    for i in pick:
        nm,fn=FAM[i]; L=[]
        for q in(0,1,2):
            R=fn(q); o=R.b.build(); L.append((R,o)); print(o.name,sum(len(p.vertices)-2 for p in o.data.polygons),'tris',len(R.J),'joints',flush=True)
        BOOK[nm]=L[0][0].J; assert len(BOOK[nm])<=36,nm
        for R,_ in L[1:]: # the coarser ones know fewer joints: their numbers are those of the finest
            ix=[next(k for k,j in enumerate(BOOK[nm]) if j['n']==e['n']) for e in R.J]; R.b.bo=[np.array(ix)[x] for x in R.b.bo]
        ALL.append(L)
    if arg('shot') or arg('lods') or arg('cull'):
        n=len(ALL); w=1.35
        for k,L in enumerate(ALL):
            for q,(R,o) in enumerate(L): o.location=((k-(n-1)/2)*w,(0 if q==0 else 2.2*q),0); o.hide_render=q>0 and not arg('lods'); o.rotation_euler=(0,0,-pi/2+.5); 
            if FAM[list(pick)[k]][0]=='MOTE': 
                for _,o in L: o.location.z=.9
        if arg('cull'):
            import hf; hf.cullview()
        g=Big('GR',1); g.poly([(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],'PLAIN_9a9c98_.8'); g.build(); x=0 if n>1 else 0
        h=2.0 if n==1 else 1.5; d=3.1 if n==1 else 1.9+n*1.28; render(SCR+'/bots.jpg',(0,-d,h if n>1 else 1.35),(0,0,.62 if n>1 else .60),45 if n>1 else 40,(1500,620) if n>1 else (1100,900),48,sun=(48,0,25),sun_e=3.,sky=(.62,.74,.84),sky_e=1.1)
    else:
        objs=[o for L in ALL for _,o in L]; bake_ao([o for L in ALL for _,o in L[:2]],32,.7,ground=-.002,alone=True); [pack(R,o) for L in ALL for R,o in L]; json.dump(BOOK,open(os.path.join(os.path.dirname(__file__),'../../../src/helion/bots.json'),'w'),separators=(',',':')); export('hel_bots',objs)
