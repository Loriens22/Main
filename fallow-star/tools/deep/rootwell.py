"""The way down on Lyravia: a hole between the roots at Lantern Deep, west of the hide. JUNIPER put half a winding tower over it. The other half grew: it had seen how it was done. DORMOUSE stands on the deck, under a blanket of moss.
Blender axes: one comes from -Y, the car looks along +Y, down is -Z. Origin: middle of the shaft, on the ground. rootwell.py [look [v=0123]]"""
from grow import *
import grow
rg=np.random.default_rng(41); U=lambda a,b:float(rg.uniform(a,b)); L('well'); Q_=ALL['well'][1]; KIDS=[]
def N(n,o=(0,0,0),rot=(0,0,0),par=None): p=Part(n,None,o,rot); g=G('g_'+n); KIDS.append((g,p,par)); return p,g
D0=.32; DEEP=-72.; RW=8.25
OX='paint#c86a34'; ST='steel'; DK='darkmetal'; PL='barnwood#c8b096'; PL2='barnwood#b8a48e'; BS='brass'
SOIL='LIVE_loam_3a2a22_7a5a44_402818_0'; BARK='LIVE_bark_4a362a_8a684a_304020_0'; TWIG='LIVE_bark_6a4a34_a07a50_402818_0'; WD='LIVE_wood_8a5c34_e0b478_402010_0'; PITH='LIVE_wood_c89a78_f2d4b4_ff9060_.06_b2'; FLESH='LIVE_petal_7a2440_f0a0a8_ff6070_.16_b2'; MOSS='LIVE_moss_28523a_8cbc62_306040_.02'; BANK='LIVE_moss_1c4c4c_62ae9c_285058_.03'; MOSS2='LIVE_moss_245048_6ab08a_306050_.03'; LEAF='LIVE_leaf_2f6e40_a4d066_60a040_.05'; VINE='LIVE_leaf_3a6a30_8ab850_507020_.03'; SAP='LIVE_resin_a04808_ffb84a_ff9a30_.9_b3_w'; ROOT='LIVE_bark_c8a880_f0dcb8_604830_0'; SHELF='LIVE_felt_f0d8a8_9a4a24_ffb070_.03'; SHG='LIVE_gill_f4e4cc_e0b890_ffd0a0_.10'; BELL='LIVE_petal_4a3a8a_c8b0f4_b090ff_.12_s.02'; SILK='LIVE_fluff_f4f0ea_ffffff_c0c8e0_.05'; LAMP='LIVE_petal_ff8a28_ffd070_ff7018_.6_b1'; CAPM='LIVE_petal_5a2414_c8622a_ff8040_.03_w'; CRM='LIVE_fluff_f8ecd4_e8cfa4_ffe0b0_.02'
def tb(p,a,b,r,m,k=8): p.tube([tuple(a),tuple(b)],r,m,k)
def word(p,t,c,w,h,dark=False,rz=0.,mir=False): # lettering facing -y, turned about z
    x,y,z=c; C=math.cos(rz); S_=math.sin(rz); p.grid(lambda u,v:(x+(u-.5)*w*C,y+(u-.5)*w*S_,z+(v-.5)*h),1,1,'DECAL_'+t+('~' if dark else '^'),uvfn=lambda u,v:((1-u) if mir else u,v))
def frame_(d): d=unit(np.array(d,float)); a=np.array([0,0,1.]) if abs(d[2])<.9 else np.array([1.,0,0]); e=unit(np.cross(a,d)); return e,np.cross(d,e)
LOOK=arg('look') # the short moss is grown by the game (src/deep/entry_lyra.ts, `turf`); here only for the pictures
def tuft(g,p,nn,Ln,w,m,gf=.5,lay=1.2,flow=(0,0,1),spread=.6):
    p=np.asarray(p,float); nn=unit(np.asarray(nn,float)); n=len(p); fl=np.array(flow,float)+rg.normal(0,spread,(n,3)); fl=unit(fl-nn*np.sum(fl*nn,1,keepdims=True)+1e-9); d=unit(fl+nn*(lay+rg.uniform(-.3,.5,(n,1)))); L_=rg.uniform(*Ln,n)[:,None]; sd=unit(np.cross(d,nn)+1e-9)*w; b=p-nn*.006; t=b+d*L_; mid=b+d*L_*.5+nn*L_*.06; V_=np.stack([b-sd,b+sd,mid-sd*.7,mid+sd*.7,t],1); T=np.array([[0,1,3],[0,3,2],[2,3,4]]); NN=np.repeat(unit(nn+d*.3)[:,None],5,1); gg=np.repeat(np.broadcast_to(gf,(n,))[:,None],5,1)+np.array([-.2,-.2,.05,.05,.3])+rg.uniform(-.14,.14,(n,1)); uv=np.zeros((n,5,2)); uv[...,0]=rg.uniform(0,1,(n,1)); uv[...,1]=np.array([0,0,.03,.03,.06])+rg.uniform(0,1,(n,1)); g.raw(m,V_.reshape(-1,3),(T[None]+5*np.arange(n)[:,None,None]).reshape(-1,3),NN.reshape(-1,3),uv.reshape(-1,2),gg.ravel(),0.)
def wand(g,pts,r0,r1,m=TWIG,n=14,k=8,gn=(0,.8),kn=0,cap=1):
    C=path(pts,n); g.tube(m,C,lambda t,th:lerp(r0,r1,t)*(1+.08*np.sin(th*3+t*9)+.05*np.sin(t*37)),k,gn,(0,0),cap=cap)
    for j in range(kn): i=int(U(.15,.85)*(n-1)); a=U(0,6.28); T=unit(C[min(i+1,n-1)]-C[max(i-1,0)]); e,f=frame_(T); u=e*math.cos(a)+f*math.sin(a); q=lerp(r0,r1,i/n); g.ball(m,C[i]+u*q*.7,q*.55,8,5,(.2,1),0.,(1,1,.6),u)
    return C
def cord(g,c,d,r,n=4,m=SILK,t=.012): e,f=frame_(d); d=unit(np.array(d,float)); h=np.linspace(0,2*pi*n,n*14+1); g.tube(m,np.array(c)+(e[None]*np.cos(h)[:,None]+f[None]*np.sin(h)[:,None])*(r+t*.5)+d[None]*((h/(2*pi)-n/2)*t*1.8)[:,None],t,5,(.2,.9))
def lf(g,p,d,up,L_,W_,m=LEAF,cu=.7,q=(8,4)): g.leaf(m,p,d,up,L_,W_,cu,.18,q,None,.05,2.5,(0,1),0.,0.,U(0,6),-.05)
def rings(g,c,d,r,n=9,m=WD,rim=BARK,seed=0,k=30):
    N_=n*3; ph=seed*1.7; lb=lambda th,t:1+.035*np.sin(th*2+ph)+.02*np.sin(th*5+ph*2); pr=[((0. if i==N_ else max(r*(1-i/N_),.001)),.003*math.cos(i*2.094)) for i in range(N_+1)]; g.spin(m,pr,k,[(.95 if i%3 else .10)*(1-.25*(i/N_)) for i in range(N_+1)],0.,lb,c,0,2*pi,d); g.spin(rim,[(r,-.01),(r,.006),(r*1.07,.008),(r*1.12,-.004),(r*1.12,-.05)],k,0.4,0.,lambda th,t:lb(th,t)*(1+.03*np.sin(th*17+ph)*t),c,0,2*pi,d)
def lampseed(g,c,s=.30,up=1.): # what lights the way: a paper lantern that grew
    c=np.array(c,float); g.spin(LAMP,[(s*.12,s*.78),(s*.42,s*.62),(s*.62,s*.18),(s*.60,-.24*s),(s*.38,-.62*s),(s*.05,-.80*s)],22,[0,.3,.6,.9,1,1],0.,lambda th,t:1+.10*np.abs(np.cos(th*3))**2*math.sin(t*pi),c); [g.leaf(VINE,c+Zu*s*.74,A2(a)*.8-Zu*.5,A2(a)*.3+Zu,s*.55,s*.13,-.5,.2,(5,2),f=0.) for a in np.arange(6)*1.047]; g.ball('EMIT_ffd48a_7',c+Zu*.05*s,s*.24,10,7)
def fern(g,c,s,n=9,m=LEAF):
    c=np.array(c,float); a0=U(0,6)
    for i in range(n):
        a=a0+i*2.4; d=A2(a)*U(.6,1.)+Zu*U(.5,1.1); L_=s*U(.75,1.1); d=unit(d); t=np.linspace(0,1,9); C=c+L_*(t[:,None]*d+(t**2.2)[:,None]*(A2(a)*.25-Zu*.55)); g.tube(TWIG,C,np.linspace(.012,.003,9)*s*1.4,4); T=unit(np.gradient(C,axis=0))
        for k in range(1,9):
            for q in(-1,1): sd=unit(np.cross(T[k],Zu))*q; g.leaf(m,C[k],sd+T[k]*.55-Zu*.15,Zu,L_*.30*math.sin((t[k]*.85+.12)*pi)**.7,L_*.045,.5,.2,(2,2),f=0.)
def toad(g,c,s,m=CAPM):
    c=np.array(c,float); h=s*U(.8,1.3); ln=A2(U(0,6))*s*.12; g.tube(CRM,path([c,c+Zu*h*.5+ln*.4,c+Zu*h+ln],6),lambda t,th:s*(.11-.04*t),7,(.2,.7)); q=c+Zu*h+ln; g.spin(m,[(0,s*.26),(s*.22,s*.22),(s*.42,s*.07),(s*.46,-.03*s)],16,[0,.2,.7,1],0.,None,q); g.spin(SHG,[(s*.46,-.03*s),(s*.2,.03*s),(s*.05,0)],16,.4,0.,None,q)
def shelf(g,c,d,R,m=SHELF,bands=17.,thick=.06): # a bracket growing out along d (level)
    d=unit(np.array([d[0],d[1],0.])); e=np.array([-d[1],d[0],0]); c=np.array(c,float); fine=R>.55 or bands<17.01; th=np.linspace(-1.42,1.42,23 if fine else 15)[None]; v=np.linspace(0,1,9 if fine else 7)[:,None]; w=1+.05*np.sin(th*5+c[2]*3)+.03*np.sin(th*11); r=R*v*w; P_=c+(r*np.cos(th))[...,None]*d+(r*1.08*np.sin(th))[...,None]*e+Zu*(R*(.06*(1-v)**.8-.10*v**2.4*(1+.35*np.abs(np.sin(th))))+.010*np.sin(v*22)*v)[...,None]; g.grid(m,P_,None,np.where(v>.86,0.,.25+.75*(.5+.5*np.sin(v*bands+1.+.4*np.sin(th*3))))*np.ones_like(th),0.,out=c-Zu*3); Pb=P_-Zu*(thick*(1-v)**.5+.012)[...,None]; g.grid(SHG,Pb,None,.3+.5*v,0.,out=c+Zu*3); g.grid(m,np.stack([P_[-1],P_[-1]*[1,1,1]-Zu*.006,Pb[-1]],0),None,0.,0.,out=c)
# ================================================================ the ground round it: a collar of boards, a bank of roots and moss
C_,cg=N('RIM'); OP=(5.72,5.55) # the opening the cage goes through
def boards(x0,x1,y0,y1,along,w=.92,z=D0):
    if along=='x':
        y=y0
        while y<y1-.05: ww=min(w,y1-y); C_.box(((x0+x1)/2+U(-.10,.10),y+ww/2,z-.06),(x1-x0+U(-.15,.25),ww-.03,.12),PL2 if U(0,1)<.6 else PL,.012,1,rot=(U(-.006,.006),U(-.004,.004),0)); y+=ww
    else:
        x=x0
        while x<x1-.05: ww=min(w,x1-x); C_.box((x+ww/2,(y0+y1)/2+U(-.10,.10),z-.06),(ww-.03,y1-y0+U(-.15,.25),.12),PL2 if U(0,1)<.6 else PL,.012,1,rot=(U(-.004,.004),U(-.006,.006),0)); x+=ww
boards(-7.6,7.6,-8.0,-OP[1],'y'); boards(-7.6,7.6,OP[1],8.0,'y'); boards(-8.1,-OP[0],-OP[1],OP[1],'x'); boards(OP[0],8.1,-OP[1],OP[1],'x')
for sx in(-1,1): C_.box((sx*(OP[0]+.12),0,D0-.26),(.26,2*OP[1]+.5,.28),'wood#7a5c44',.03,2); C_.box((0,sx*(OP[1]+.12),D0-.26),(2*OP[0]+.5,.26,.28),'wood#7a5c44',.03,2)
for a in((0,-6.85,15.6,2.5),(0,6.85,15.6,2.5),(-6.95,0,2.4,11.2),(6.95,0,2.4,11.2)): C_.colbox((a[0],a[1],D0-.5),(a[2],a[3],1.0))
C_.colbox((0,0,D0-.5),(11.6,11.2,1.0)) # the deck, when it is up
for i in range(4): C_.box((U(-.05,.05),-8.35-.80*i,.235-.075*i),(3.6+U(-.2,.2),.70,.10),PL2,.012,1,rot=(.02,U(-.01,.01),U(-.03,.03))) # and boards to get on to the boards
C_.colbox((0,-9.6,-.02),(3.8,3.2,.42),rot=(.10,0,0))
def nz2(x,y,s=1.,q=0): x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float)); h=np.atleast_1d(x); return np.asarray(sn(h,np.atleast_1d(y),0*h+q*3.7,s,q)).reshape(x.shape)
gate=lambda a:np.exp(-(np.angle(np.exp(1j*(a+pi/2)))/.24)**4) # one gets in here
def bank(r,a): x,y=r*np.cos(a),r*np.sin(a); t=np.clip((r-7.7)/8.6,0,1); h=.62*np.sin(np.clip(t*1.25,0,1)*pi)**1.2*(1+.55*nz2(x,y,.45,1))+.10*nz2(x,y,1.6,2)*np.sin(t*pi); return (h*(1-gate(a)*.92)+.16*(1-t)**3-.18*t**2.2)
r=np.r_[7.55,7.9,np.linspace(8.3,16.4,26)][:,None]; a=np.linspace(0,2*pi,133)[None]; X,Y=r*np.cos(a),r*np.sin(a); Zz=bank(r,a); g_=np.clip(.45+.5*nz2(X,Y,.8,3)+.3*np.clip(Zz,0,1),0,1); cg.grid(BANK,np.stack([X,Y,Zz],-1),None,g_,0.,wrap=True,out=(0,0,-40))
n=15000 if LOOK else 1; rr=np.sqrt(rg.uniform(8.0**2,15.6**2,n)); aa=rg.uniform(0,2*pi,n); k=gate(aa)<.5; rr,aa=rr[k],aa[k]; p=np.stack([rr*np.cos(aa),rr*np.sin(aa),bank(rr,aa)],1); tuft(cg,p,np.tile(Zu,(len(p),1)),(.05,.15),.007,BANK,np.clip(.6+.4*nz2(p[:,0],p[:,1],.8,3),0,1),1.6)
for i in range(34): # roots come over the bank and go down
    a=i*2*pi/34+U(-.06,.06)
    if gate(a)>.25: continue
    w=U(.10,.30); r1=U(12.5,17.5); tw=U(-.35,.35); f=lambda r,a_:np.array([r*math.cos(a_),r*math.sin(a_),float(bank(np.array(r),np.array(a_)))+w*.25]); pts=[np.array([r1*math.cos(a+tw),r1*math.sin(a+tw),-.35]),f((r1+10.5)/2,a+tw*.6),f(10.3,a+tw*.3),f(9.0,a+tw*.1)+Zu*w*.6,np.array([8.35*math.cos(a),8.35*math.sin(a),.18+w*.4]),np.array([8.05*math.cos(a),8.05*math.sin(a),-.9]),np.array([8.0*math.cos(a+.05),8.0*math.sin(a+.05),-3.6]),np.array([7.95*math.cos(a+U(-.12,.12)),7.95*math.sin(a),-U(6,10)])]; wand(cg,pts,w,w*.5,BARK if i%3 else ROOT,30,10,(.1,.8),2,2)
    if i%2 and LOOK: C=np.array(pts[2]); tuft(cg,C+rg.normal(0,.12,(90,3))*[1,1,.2]+Zu*w*.8,np.tile(Zu,(90,1)),(.04,.10),.006,BANK,.8,1.6)
for i in range(22): a=U(0,6.28); r=U(9.2,14.2); (fern(cg,(r*math.cos(a),r*math.sin(a),float(bank(np.array(r),np.array(a)))),U(.7,1.35),8) if gate(a)<.2 else None)
for i in range(46): a=U(0,6.28); r=U(8.7,13.6); (toad(cg,(r*math.cos(a),r*math.sin(a),float(bank(np.array(r),np.array(a)))-.02),U(.16,.42)) if gate(a)<.2 else None)
# her tracks: two, and both go one way
for s in(-1,1):
    for i in range(40): y=-8.25-.24*i; C_.box((s*1.05+.02*math.sin(i*2.1),y,.02-.0*i+(.20 if y>-9.2 else .0)-.03),(.52,.13,.05),'dirt#6a5040',.015,1,rot=(U(-.05,.05),0,U(-.05,.05))) if y<-11.4 else None
# ================================================================ the shaft: earth; then wood; then something that is not wood
S_,sg_=N('SHAFT'); ZT=[-10.5,-41.]; NA=168
fold=lambda a,z,n,q:.5+.5*np.sin(a*n+1.6*nc(a,z*.12,.5,q)+q)
def wall(z0,z1,rows,R,m,gfn,lip0=0.,seed=0):
    a=np.linspace(0,2*pi,NA+1)[None]; v=np.linspace(0,1,rows+1)[:,None]; q=lambda s:sn(np.cos(a)*3.,np.sin(a)*3.,0*a+s,1.,seed); e0=z0+(1.1*q(1.)+.5*sn(np.cos(a)*9,np.sin(a)*9,0*a,1.,seed+4))*(lip0>0); z=e0+(z1-e0)*v; r=R(a,z); r=r-lip0*np.exp(-((e0-z)/.35)**2); P_=np.stack([r*np.cos(a),r*np.sin(a),z],-1); P_[:,-1]=P_[:,0]; sg_.grid(m,P_,None,gfn(a,z),0.,wrap=True,out=None); q=sg_.P[-1]; nn=-q[1]*np.array([1,1,0.]); 
    if np.sum(q[3]*nn)<0: sg_.P[-1]=(q[0],q[1],q[2][:,::-1],-q[3])+q[4:]
nc=lambda a,z,s,q:(lambda a,z:sn(np.cos(a)*8.,np.sin(a)*8.,z*1.,s,q))(*np.broadcast_arrays(a,z))
wall(.12,ZT[0]-1.6,26,lambda a,z:RW+.30*nc(a,z,.35,3)+.16*nc(a,z,1.1,5)-.15,SOIL,lambda a,z:np.clip(.45+.35*nc(a,z,.5,6)+.35*np.sin(z*2.6+1.2*nc(a,z,.25,7)),0,1))
wall(ZT[0],ZT[1]-1.8,62,lambda a,z:RW-.12-.34*fold(a,z,17,2)**1.5-.10*nc(a,z,.6,8),BARK,lambda a,z:np.clip(.25+.6*fold(a,z,17,2)+.25*nc(a,z,.7,9),0,1),.30,2)
wall(ZT[1],DEEP,56,lambda a,z:RW-.10-.30*fold(a,z,11,5)**1.2-.12*nc(a,z,.4,11)-.16*(.5+.5*np.sin(z*1.25)),PITH,lambda a,z:np.clip(.3+.55*fold(a,z,11,5)+.3*nc(a,z,.5,12),0,1),.42,5)
sg_.spin(FLESH,[(RW,.0),(5.,-.5),(0,-.8)],40,.3,0.,None,(0,0,DEEP),0,2*pi,(0,0,1),inside=True)
for i in range(30): # roots cross the earth
    a=U(0,6.28); z=-U(.8,9.); a1=a+U(-.6,.6); pts=[((RW+.3)*math.cos(a),(RW+.3)*math.sin(a),z),((RW-.28)*math.cos(lerp(a,a1,.3)),(RW-.28)*math.sin(lerp(a,a1,.3)),z-.4),((RW-.34)*math.cos(lerp(a,a1,.7)),(RW-.34)*math.sin(lerp(a,a1,.7)),z-1.6),((RW+.2)*math.cos(a1),(RW+.2)*math.sin(a1),z-3.)]; wand(sg_,pts,U(.05,.15),.04,ROOT if i%2 else BARK,14,7,(0,1),1)
for i in range(130): a=U(0,6.28); z=-U(.3,10.); l=U(.3,1.6); sg_.tube(ROOT,path([((RW-.12)*math.cos(a),(RW-.12)*math.sin(a),z),((RW-.42)*math.cos(a),(RW-.42)*math.sin(a),z-l*.3),((RW-.50)*math.cos(a+U(-.05,.05)),(RW-.50)*math.sin(a),z-l)],6),np.linspace(.016,.003,6),4,(0,1),(0,.3))
for i in range(11): # veins, with the light in them
    a=i*2*pi/11+U(-.1,.1); C=[]; z=ZT[0]-U(1,3)
    while z>DEEP+2: R=RW-.42+.05*math.sin(z); C.append((R*math.cos(a),R*math.sin(a),z)); a+=U(-.055,.055); z-=2.4
    sg_.tube(SAP,path(C,len(C)*3),lambda t,th:.030+.022*np.sin(t*47)**2,7,(0,1))
    for j in range(1,len(C)-2,2): # and they fork, and the forks fork
        c=np.array(C[j]); sg=1 if j%4==1 else -1; w_=U(.9,2.2)*sg; pts=[c]
        for k in range(1,5): q=c+np.array([-c[1],c[0],0])/RW*w_*(k/4)**.7-Zu*(.5*k+U(-.1,.2)); q[:2]*=(RW-.40)/np.linalg.norm(q[:2]); pts.append(q)
        sg_.tube(SAP,path(pts,12),np.linspace(.030,.007,12),6,(0,1)); c2=pts[2]; q=c2+np.array([-c2[1],c2[0],0])/RW*sg*.8-Zu*.15; q[:2]*=(RW-.40)/np.linalg.norm(q[:2]); sg_.tube(SAP,path([c2,(c2+q)/2+Zu*.10,q],7),np.linspace(.016,.005,7),5,(0,1))
for i in range(13): # brackets keep company
    a=U(0,6.28); z=-U(12,38); n_=int(U(4,9)); R=RW-.42
    for k in range(n_): b_=a+.05*k*math.sin(i)+U(-.05,.05); shelf(sg_,(R*math.cos(b_),R*math.sin(b_),z-.30*k+U(-.05,.05)),(-math.cos(b_),-math.sin(b_)),(.22+.50*math.sin((k+.7)/(n_+.4)*pi))*U(.85,1.1),bands=U(12,20))
for i in range(70): # stones in the earth, and one or two that are too square
    a=U(0,6.28); z=-U(.6,10.8); R=RW-.18; q=U(.10,.34); u=np.array([math.cos(a),math.sin(a),0]); sg_.ball('LIVE_ly_5a4e48_a89a88_403020_0' if i%3 else 'LIVE_ly_6a4a3a_c08a68_403020_0',u*R+Zu*z,q,12,8,(0,1),0.,(1,1,U(.55,.85)),u+Zu*U(-.4,.4),lambda th,t,p_=U(0,6):1+.10*np.sin(th*3+p_)+.06*np.sin(th*5+t*7))
for i,(a,z,q) in enumerate(((.95,-5.2,.34),(2.75,-8.3,.26),(4.4,-6.6,.42))):
    with S_.at((RW-.22)*math.cos(a),(RW-.22)*math.sin(a),z,U(-.5,.5),U(-.5,.5),a+U(-.3,.3)): S_.box((0,0,0),(q*2,q*2,q*2),'slate#2a3036',.012,1); [S_.box((0,0,q*k),(q*2.012,q*2.012,.012),'EMIT_7adfff_1.6',0) for k in(-.5,0,.5)]
for i in range(22): # ivy has come down to have a look
    a=U(0,6.28); z=-U(.2,14); l=U(3,9); R=RW-.50; C=path([((R+.2)*math.cos(a),(R+.2)*math.sin(a),z+.3)]+[((R-.05*math.sin(k*2.))*math.cos(a+.05*math.sin(k*1.7+i)),(R-.05*math.sin(k*2.))*math.sin(a+.05*math.sin(k*1.7+i)),z-l*k/6) for k in range(7)],22); sg_.tube(VINE,C,np.linspace(.022,.006,22),5,(0,1),(0,.2)); [sg_.leaf(LEAF,C[k],np.array([-C[k][0],-C[k][1],0])/R*.5+A2(U(0,6))*.7-Zu*.4,Zu,U(.16,.30),U(.06,.10),.7,.2,(4,2),f=(.1,.4)) for k in range(1,22) for _ in(0,1)]
for z0,m_,n_,l_ in((ZT[0]-.9,BARK,46,1.2),(ZT[1]-1.0,PITH,40,1.5)): # where one stops and the next begins the skin has let go in strips
    for i in range(n_): a=i*2*pi/n_+U(-.05,.05); R=RW-.28; u=np.array([math.cos(a),math.sin(a),0]); sg_.leaf(m_,u*R+Zu*(z0+U(-.7,.2)),Zu*.9-u*.35,-u,l_*U(.5,1.15),U(.16,.34),U(.9,2.2),.25,(9,4),lambda v:1-.55*v**1.5+.12*math.sin(v*23),.04,2.,(.7,.15),(0,.05))
for i in range(26): # below, it has threads out, with something at the end of each
    a=U(0,6.28); z=-U(44.5,64); R=RW-.45; l=U(.5,2.2); u=np.array([math.cos(a),math.sin(a),0]); c=u*R+Zu*z; e_=c-u*U(.15,.5)-Zu*l; sg_.tube(SILK,path([c,c-u*.12-Zu*.1,e_+Zu*l*.4,e_],9),.006,4,(.2,.9),(0,.5)); sg_.ball(SAP,e_-Zu*.05,U(.035,.07),10,7,(.2,1),.5,(1,1,1.4))
for i in range(34): a=U(0,6.28); z=-U(4,40); R=RW-.45; tuft(sg_,np.stack([R*np.cos(a+rg.normal(0,.05,40)),R*np.sin(a+rg.normal(0,.05,40)),z+rg.normal(0,.22,40)],1),np.tile([-math.cos(a),-math.sin(a),.4],(40,1)),(.08,.24),.009,MOSS if i%2 else MOSS2,.7,1.0,(0,0,-1))
LMPS=[]
for i,z in enumerate((-6.5,-14.,-21.5,-29.,-36.5,-50.,-58.)): # lanterns, on two sides
    for s in(-1,1): a=(.55 if s>0 else pi-.55)+.35*math.sin(i*2.1); R=RW-.35; b=np.array([R*math.cos(a),R*math.sin(a),z+.7]); c=b*[.925,.925,1]+Zu*-.45; sg_.tube(VINE,path([b,b*[.955,.955,1]+Zu*.18,c+Zu*.26],8),np.linspace(.035,.014,8),6,(0,1)); lampseed(sg_,c,.34)
plate=[(-10,'10 M',False),(-20,'20 M',False),(-30,'30 M',False)]
for z,t,_ in plate: S_.box((0,RW-.52,z),(1.6,.05,.72),OX,.015,2); word(S_,t,(0,RW-.55,z),1.2,.44); [S_.cyl((x*.70,RW-.56,z+q*.27),.025,.02,ST,7,'y') for x in(-1,1) for q in(-1,1)]; S_.box((.5,RW-.42,z+.55),(.10,.10,.8),DK,.01)
# ---- it has seen a door. It has seen a shelf, and what stands on one, and a chair. It has seen the plates
def grown(z,a,f):
    R=RW-.40; c=math.cos(a); s=math.sin(a)
    with sg_.at(R*c,R*s,z,rz=a-pi/2), S_.at(R*c,R*s,z,rz=a-pi/2): f()
def gdoor():
    v=np.linspace(0,1,15)[:,None]; u=np.linspace(-1,1,17)[None]; sg_.grid(WD,np.stack(np.broadcast_arrays(u*.62*(1-.22*np.clip(v-.72,0,1)**1.2*4),-.10-.035*(np.abs(np.sin(u*7.8))**.3)+.03*np.sin(v*9),v*2.35*(1-.10*np.abs(u)**2.4)),-1),None,.35+.5*np.abs(np.sin(u*7.8))**.4,0.,out=(0,5,1)); sg_.tube(BARK,path([(-.74,-.10,-.1),(-.78,-.12,1.2),(-.60,-.12,2.2),(0,-.13,2.52),(.60,-.12,2.2),(.78,-.12,1.2),(.74,-.10,-.1)],30),lambda t,th:.10*(1+.12*np.sin(th*3+t*20)),9,(0,.9),cap=2); sg_.ball(SAP,(.42,-.22,1.05),.07,14,9); [sg_.spin(TWIG,[(.05,-.02),(.055,.05),(.02,.07),(0,.07)],10,.6,0.,None,(-.50,-.14,q),0,2*pi,(0,-1,0)) for q in(.5,1.8)]; [sg_.box if False else sg_.tube('EMIT_ffb060_2.5',[(.66,-.045,.05),(.665,-.045,2.0)],.014,5)]; shelf(sg_,(0,-.05,-.12),(0,-1),.80)
def gshelf():
    shelf(sg_,(0,0,0),(0,-1),.85,thick=.10)
    for i,x in enumerate((-.42,-.06,.34)): sg_.spin(WD if i!=1 else ROOT,[(0,.01),(.07,.012),(.095,.07),(.10,.15),(.093,.155),(.08,.05),(0,.04)],16,[.2,.3,.5,.8,1,.4,.3],0.,lambda th,t:1+.02*np.sin(th*7),(x,-.34,.02)); sg_.tube(WD if i!=1 else ROOT,path([(x+.09,-.34,.05),(x+.16,-.34,.08),(x+.15,-.34,.12),(x+.09,-.34,.13)],8),.012,5) if i!=2 else [sg_.leaf(LEAF,(x,-.34,.15),A2(b)*.4+Zu,A2(b),.18,.03,.5,.2,(4,2)) for b in(0,2,4)] # the third has not quite understood
def gchair():
    [wand(sg_,[(sx*.24,-.35,.45),(sx*.25,-.34,0),(sx*.27,-.30+.0,-.5+(.0 if sx<0 else .12))],.030,.022,TWIG,8,7) for sx in(-1,1)]; [wand(sg_,[(sx*.24,.12,1.2),(sx*.24,.10,.45),(sx*.25,.12,-.15)],.030,.020,TWIG,10,7,kn=1) for sx in(-1,1)]; v=np.linspace(-1,1,9)[:,None]; u=np.linspace(-1,1,9)[None]; sg_.grid(MOSS,np.stack(np.broadcast_arrays(u*.30,-.12+v*.28,.48+.05*(1-u*u)*(1-v*v)),-1),None,.7,0.,out=(0,-.1,-3)); [sg_.tube(TWIG,path([(-.24,.12,z),(0,.15,z+.04),(.24,.12,z)],6),.02,6) for z in(.75,.95,1.15)]; wand(sg_,[(0,.40,.7),(0,.25,.72),(0,.13,.80)],.06,.03,TWIG,5,7); [lf(sg_,(sx*.24,.12,1.2),(sx*.3,-.2,1),(0,-1,0),.22,.05) for sx in(-1,1)]
def gplate(t,mir):
    def f(): v=np.linspace(-1,1,9)[:,None]; u=np.linspace(-1,1,13)[None]; sg_.grid(WD,np.stack(np.broadcast_arrays(u*.82*(1-.05*v*v),-.16-.03*np.cos(u*2)+.012*np.sin(u*19),v*.38*(1-.06*u*u)),-1),None,.6+.3*np.sin(u*19),0.,out=(0,5,0)); word(S_,t,(0,-.215,0),1.2,.44,True,0.,mir); [sg_.ball(BARK,(sx*.70,-.19,sz*.28),.035,8,5) for sx in(-1,1) for sz in(-1,1)]; wand(sg_,[(.5,.1,.9),(.5,-.10,.75),(.5,-.14,.30)],.06,.04,TWIG,6,7)
    return f
grown(-17.3,.30,gdoor); grown(-25.2,2.55,gshelf); grown(-33.,1.02,gchair); grown(-47.,pi/2,gplate('10 M',True)); grown(-55.,pi/2,gplate('41 M',False)); grown(-52.,2.3,gdoor); grown(-49.5,.75,gdoor); grown(-60.5,1.95,gdoor); grown(-62.5,1.1,gchair)
# ================================================================ the flower that shuts the hole: ten petals, hinged on the wall
ZI=-44.
for i in range(10):
    lo=i%2; a=2*pi*i/10; _,pg=N(f'A_petal{i}',((RW-.45)*math.cos(a),(RW-.45)*math.sin(a),ZI-.35*lo),(0,0,a+pi/2)); LL=RW-.25; # local +y runs to the middle
    v=np.linspace(0,1,21)[:,None]; u=np.linspace(-1,1,13)[None]; w=3.05*np.sin(np.clip(v*.80+.16,0,1)*pi)**.62*(1-.55*v**3); z=.55*np.sin(v*pi)*(1-.25*u*u)-.40*v**2+.10*np.sin(v*21+u*2)*np.abs(u)**2+.10*np.cos(u*9)*v*(1-v); X=u*w; Y=LL*v; pg.grid(FLESH,np.stack(np.broadcast_arrays(X,Y,z),-1),None,np.clip(.10+.80*v+.12*np.cos(u*20),0,1),0.,out=(0,LL/2,-30)); pg.grid(FLESH,np.stack(np.broadcast_arrays(X,Y,z-.10*(1-v**3)*(1-.8*u*u)-.012),-1),None,np.clip(.35+.6*v,0,1),0.,out=(0,LL/2,30))
    for q in(-.62,-.32,0,.32,.62): t=np.linspace(.02,.93,16); ww=3.05*np.sin(np.clip(t*.80+.16,0,1)*pi)**.62*(1-.55*t**3); pg.tube(SAP,np.stack([q*ww*(1-.25*t),LL*t,.55*np.sin(t*pi)*(1-.25*q*q)-.40*t**2+.02],1),np.linspace(.045,.008,16),5,(0,1))
    pg.ball(BARK,(0,0,-.05),.34,12,8,(0,.6),0.,(3.2,1,1))
# ================================================================ the tower: hers on the left, its own on the right
T_,tg=N('TOWER'); TOP=17.2; LG={}
for sx in(-1,1):
    for sy in(-1,1): LG[sx,sy]=(np.array([sx*8.7,sy*5.9,.05]),np.array([sx*1.35,sy*.95,TOP]))
at=lambda sx,sy,z:LG[sx,sy][0]+(LG[sx,sy][1]-LG[sx,sy][0])*((z-.05)/(TOP-.05))
def bay(z0,z1,f): f(at(1,-1,z0),at(1,1,z1)); f(at(1,1,z0),at(1,-1,z1))
for sy in(-1,1):
    a,b=LG[-1,sy]; nB=24 # steel, bolted, painted, numbered
    [T_.tube([tuple(a+[ox,oy,0]),tuple(b+[ox*.8,oy*.8,0])],.055,OX,10) for ox in(-.17,.17) for oy in(-.17,.17)]
    for i in range(nB):
        q=a+(b-a)*i/nB; r_=a+(b-a)*(i+1)/nB; s=1 if i%2 else -1; k=.17*(1-.2*i/nB)
        for u in(-1,1): tb(T_,q+[s*k,u*k,0],r_+[-s*k,u*k,0],.018,OX,5); tb(T_,q+[u*k,s*k,0],r_+[u*k,-s*k,0],.018,OX,5)
    T_.box((a[0],a[1],.10),(.80,.80,.10),DK,.02,2); [T_.cyl((a[0]+ox,a[1]+oy,.18),.045,.12,ST,6) for ox in(-.30,.30) for oy in(-.30,.30)]; T_.box((a[0],a[1],.34),(.48,.48,.40),OX,.03,2); T_.colbox((a[0]+.15,a[1]-sy*.1,1.1),(.7,.7,2.2))
    a,b=LG[1,sy] # and here it is again
    for j,(ox,oy) in enumerate(((-.17,-.17),(.17,-.17),(.17,.17),(-.17,.17))): wand(tg,[a+[ox*1.6,oy*1.6,-.5],a+[ox,oy,.4]]+[a+(b-a)*t+[ox*(1-.2*t)+.05*math.sin(t*17+j),oy*(1-.2*t)+.05*math.cos(t*13+j),0] for t in(.15,.3,.45,.6,.75,.9)]+[b+[ox*.8,oy*.8,.1]],.075,.050,TWIG if j%2 else BARK,44,8,(0,.9),5,2)
    for i in range(nB):
        q=a+(b-a)*i/nB; r_=a+(b-a)*(i+1)/nB; s=1 if i%2 else -1; k=.17*(1-.2*i/nB); [tg.tube(TWIG,path([q+[s*k,u*k,0],(q+r_)/2+[0,u*k*1.25,.04],r_+[-s*k,u*k,0]],5),.022,5,(.2,.9)) for u in(-1,1)]; [tg.tube(TWIG,path([q+[u*k,s*k,0],(q+r_)/2+[u*k*1.25,0,.04],r_+[u*k,-s*k,0]],5),.022,5,(.2,.9)) for u in(-1,1)]; tg.ball(MOSS2 if i%3 else SAP,q+[s*k*1.1,k*1.1,0],.045,8,5) # bolts
        if i%2: d=unit(np.array([U(.2,1),sy*U(.1,1),U(-.1,.7)])); lf(tg,q+[.18,sy*.18,0],d,Zu,U(.28,.55),U(.06,.11))
    tg.spin(BARK,[(.62,-.35),(.46,.05),(.30,.35),(.26,.6)],20,[0,.3,.7,1],0.,lambda th,t:1+.18*np.sin(th*5+sy)*(1-t),tuple(a)); T_.colbox((a[0]-.15,a[1]-sy*.1,1.1),(.7,.7,2.2)); [wand(tg,[a+[0,0,.3],a+A2(b_)*.7+Zu*.18,a+A2(b_)*1.5-Zu*.35],.12,.04,BARK,8,7) for b_ in np.arange(5)*1.257+sy]
for z in(5.2,10.4): # rails between: steel, and not
    tb(T_,at(-1,-1,z),at(-1,1,z),.065,OX,10); C=[at(1,-1,z),(at(1,-1,z)+at(1,1,z))/2+[.10,0,-.12],at(1,1,z)]; wand(tg,C,.075,.075,TWIG,14,9,(0,.9),3,2); wand(tg,[at(1,-1,z)+[0,.3,-.1],at(1,-1,z)*.6+at(1,1,z)*.4+[.05,0,-.55],at(1,1,z)+[0,-.3,-.1]],.03,.03,VINE,12,6)
    for sy in(-1,1): h1=at(-1,sy,z); h2=at(1,sy,z); 
    tb(T_,at(-1,1,z),(at(-1,1,z)+at(1,1,z))/2,.065,OX,10); wand(tg,[(at(-1,1,z)+at(1,1,z))/2-[.25,0,0],(at(-1,1,z)+3*at(1,1,z))/4+[0,0,.10],at(1,1,z)],.080,.070,TWIG,12,9,(0,.9),2,2); m=(at(-1,1,z)+at(1,1,z))/2; T_.box(tuple(m+[-.12,0,0]),(.30,.16,.16),DK,.02,2); cord(tg,m+[.12,0,0],(1,0,0),.09,6,SILK,.018)
for z0,z1 in((.4,5.2),(5.2,10.4),(10.4,16.4)):
    tb(T_,at(-1,-1,z0),at(-1,1,z1),.032,OX,7); tb(T_,at(-1,1,z0),at(-1,-1,z1),.032,OX,7); m=(at(-1,-1,z0)+at(-1,1,z1)+at(-1,1,z0)+at(-1,-1,z1))/4; T_.box(tuple(m),(.05,.30,.30),OX,.02)
    A_,B_=at(1,-1,z0),at(1,1,z1); wand(tg,[A_,(A_+B_)/2+[.08,0,.1],B_],.040,.032,TWIG,14,7,(0,.9),2,2); A_,B_=at(1,1,z0),at(1,-1,z1); wand(tg,[A_,(A_+B_)/2+[-.06,0,.1],B_],.040,.032,TWIG,14,7,(0,.9),2,2); m=(at(1,-1,z0)+at(1,1,z1)+at(1,1,z0)+at(1,-1,z1))/4; tg.ball(BARK,m,.17,12,8,(.1,.9),0.,(.6,1,1)); [lf(tg,m,(.6,math.cos(b),math.sin(b)),(1,0,0),.36,.08) for b in(0,1.7,3.3,5)]
with T_.at(-7.72,-5.42,3.05,ry=.44): T_.box((0,-.30,0),(1.7,.05,.42),OX,.015,2); word(T_,'JUNIPER',(0,-.328,0),1.35,.24)
with tg.at(7.72,-5.42,3.05,ry=-.44), T_.at(7.72,-5.42,3.05,ry=-.44): v=np.linspace(-1,1,7)[:,None]; u=np.linspace(-1,1,13)[None]; tg.grid(WD,np.stack(np.broadcast_arrays(u*.88,-.30-.03*np.cos(u*2),v*.24*(1-.05*u*u)),-1),None,.6+.3*np.sin(u*17+v*2),0.,out=(0,5,0)); word(T_,'JUNIPER',(0,-.345,0),1.35,.24,True,0.,True); wand(tg,[(-.8,-.3,.2),(-.9,-.2,.4),(-.8,.0,.5)],.03,.02,VINE,6,6)
# ---- the head: one beam, half and half; the big sheave; and the ring where the other rope ends
Z=TOP; [T_.box((-.62,sy*.95,Z+.15),(1.9,.22,.34),OX,.03,2) for sy in(-1,1)]; [wand(tg,[(.20,sy*.95,Z+.15),(.8,sy*.98,Z+.20),(1.65,sy*.92,Z+.10)],.17,.15,BARK,10,10,(0,.9),2,2) for sy in(-1,1)]; [cord(tg,(.30,sy*.95,Z+.15),(1,0,0),.185,8,SILK,.022) for sy in(-1,1)]; T_.box((0,-.62,Z-.02),(.36,.30,.42),DK,.03,2); T_.torus((0,-.62,Z-.30),.10,.035,ST,16,8,'x')
SC=np.array([0,1.62,Z+1.05]); RS_=1.0
for sx in(-1,1): T_.box((sx*.30,1.62,Z+.60),(.10,.30,.95),OX if sx<0 else 'wood#8a5c34',.02,2); T_.lathe([(0,-.09),(.15,-.07),(.15,.07),(0,.09)],BS,18,'x',c=(sx*.32,SC[1],SC[2]))
T_.box((0,1.62,Z+.14),(1.4,1.1,.12),PL,.02,2); [wand(tg,[(.45,1.2,Z+.2),(.55,1.5,Z+.8),(.42,1.62,Z+1.3)],.05,.03,VINE,8,7)]; [lf(tg,(.5,1.4+.1*i,Z+.5+.25*i),(.8,.3*(-1)**i,.4),Zu,.34,.08) for i in range(4)]
for i in range(9): a=i*.7+.3; lf(tg,(1.3+.2*math.cos(a),.6*math.sin(a),Z+.25),(math.cos(a),math.sin(a),.9),Zu,U(.5,.9),U(.10,.16)) # it has gone into leaf up there
def sheave(p,R): p.lathe([(.86*R,-.05),(1.06*R,-.075),(1.08*R,-.06),(.985*R,0),(1.08*R,.06),(1.06*R,.075),(.86*R,.05)],'castiron#8a8a88',44,'x',cap=False); p.lathe([(.86*R,-.05),(.86*R,.05)],'castiron#8a8a88',44,'x',cap=False); p.lathe([(0,-.13),(.17,-.12),(.17,.12),(0,.13)],'castiron#8a8a88',20,'x'); [p.box((0,.5*R*math.cos(a),.5*R*math.sin(a)),(.055,.80*R,.10),'castiron#8a8a88',.015,1,rot=(a,0,0)) for a in np.arange(6)*pi/3]
q,_=N('A_sheave0',tuple(SC)); sheave(q,RS_)
# ---- the winch behind: her own drum, off her own back
WI=np.array([0,11.6,1.35]); W_,wg=N('WINCH'); [W_.box((sx*1.75,11.6,.70),(.14,1.5,1.4),OX,.03,2) for sx in(-1,1)]; [W_.box((sx*1.75,11.6,1.35),(.26,.5,.5),DK,.04,2) for sx in(-1,1)]; W_.box((0,11.6,.06),(4.4,2.4,.16),DK,.02,2); W_.box((-2.65,11.7,.72),(1.3,1.7,1.1),OX,.05,3); W_.box((-2.65,10.83,.80),(1.0,.04,.60),'grate',0); word(W_,'JUNIPER 02',(-2.65,10.79,1.12),.95,.13); W_.cyl((-1.95,11.6,1.35),.16,.5,ST,14,'x'); [W_.cyl((-2.2-.45*i,11.9,1.42),.13,.32,DK,14) for i in range(3)]; W_.colbox((-.4,11.6,.9),(5.8,2.3,1.9))
W_.tube([(-2.9,12.5,.6),(-3.6,13.2,.12),(-5.2,13.4,.10),(-6.8,12.6,.12)],.05,'rubber#1a1a1a',7); wg.tube(VINE,path([(1.75,10.9,.0),(1.9,10.9,.7),(1.7,11.3,1.45),(1.85,11.9,1.75),(1.5,12.3,1.3),(1.8,12.2,.5)],24),.035,7,(0,1)); [lf(wg,(1.85,10.9+.25*i,.5+.2*i),(1,.4*(-1)**i,.4),Zu,.30,.07) for i in range(6)]; [toad(wg,(U(1.0,2.6),12.75+U(-.1,.3),.0),U(.15,.3)) for i in range(7)]
q,_=N('A_drum',tuple(WI)); q.lathe([(.92,-1.55),(.96,-1.52),(.96,-1.46),(.70,-1.44),(.70,1.44),(.96,1.46),(.96,1.52),(.92,1.55)],OX,48,'x'); [q.torus((-1.30+.066*i,0,0),.722,.030,'hemp',28,5,'x') for i in range(24)]; [q.torus((.55+.066*i,0,0),.722,.030,'hemp',28,5,'x') for i in range(12)]; [q.box((sx*1.53,.5*math.cos(a),.5*math.sin(a)),(.02,.36,.12),DK,.01,1,rot=(a,0,0)) for a in np.arange(6)*pi/3 for sx in(-1,1)]
def tangent(a,ra,b,rb): d=b-a; l=np.linalg.norm(d); e=d/l; n=np.array([0,-e[2],e[1]]); s=(ra-rb)/l; k=math.sqrt(1-s*s); m=e*s+n*k; return a+m*ra,b+m*rb
A_,B_=tangent(np.array([0,SC[1],SC[2]]),RS_,WI,.722); B_=B_+[-.4,0,0]; T_.tube([tuple(A_),tuple(B_)],.030,'hemp',8); th=math.atan2(A_[2]-SC[2],A_[1]-SC[1]); T_.tube([(0,SC[1]+RS_*math.cos(a),SC[2]+RS_*math.sin(a)) for a in np.linspace(pi,th,18)],.030,'hemp',8)
# the weight: a stone fruit from below, in a net of roots, over a wheel at the edge
WS_=np.array([2.6,7.05,3.1]); [W_.tube([(2.6+sx*.55,6.3,D0),(2.6+sx*.22,7.05,3.1)],.07,OX,9) for sx in(-1,1)]; [W_.tube([(2.6+sx*.55,8.6,D0-.2),(2.6+sx*.22,7.05,3.1)],.07,OX,9) for sx in(-1,1)]; [W_.lathe([(0,-.07),(.12,-.06),(.12,.06),(0,.07)],BS,16,'x',c=(2.6+sx*.24,7.05,3.1)) for sx in(-1,1)]; [W_.colbox((2.6,y,1.4),(1.2,.3,2.4)) for y in(6.5,8.2)]
q,_=N('A_sheave1',tuple(WS_)); sheave(q,.55); A_,B_=tangent(WS_,.55,WI+[0,0,0],.722); B_=np.array([.95,B_[1],B_[2]]); W_.tube([tuple(A_),tuple(B_)],.026,'hemp',7); th=math.atan2(A_[2]-WS_[2],A_[1]-WS_[1]); W_.tube([(2.6,WS_[1]+.55*math.cos(a),WS_[2]+.55*math.sin(a)) for a in np.linspace(pi,th,14)],.026,'hemp',7)
_,g=N('A_weight',(2.6,6.5,0)); g.ball('LIVE_ly_6a5a4a_b8a488_403020_0',(0,0,-1.3),.95,28,18,(0,1),0.,(.62,.62,1.25),(0,0,1),lambda th,t:1+.05*np.sin(th*4+t*9)); [g.tube(ROOT,path([(0,0,.5),(.52*math.cos(a),.52*math.sin(a),-.5),(.66*math.cos(a+.5),.66*math.sin(a+.5),-1.3),(.50*math.cos(a+1.),.50*math.sin(a+1.),-2.1),(0,0,-2.6)],18),.035,6,(0,1)) for a in np.arange(6)*pi/3]; [g.tube(ROOT,path([(0,0,.5),(.52*math.cos(a),.52*math.sin(a),-.5),(.66*math.cos(a-.5),.66*math.sin(a-.5),-1.3),(.50*math.cos(a-1.),.50*math.sin(a-1.),-2.1),(0,0,-2.6)],18),.035,6,(0,1)) for a in np.arange(6)*pi/3+.5]
for sx in(-1,1): # guide poles: two hers, two that saw them
    for sy in(-1,1):
        x,y=sx*5.62,sy*5.42; R_=math.hypot(x,y); [T_.tube([(x+.25*sx,y+.25*sy,z0),(x+.25*sx,y+.25*sy,z1)],.05,ST,8) for z0,z1 in(((-41,.2),) if sx<0 else ())]; wand(tg,[(x+.25*sx,y+.25*sy,.2)]+[(x+(.25+.03*math.sin(z))*sx,y+(.25+.03*math.cos(z*1.3))*sy,z) for z in np.arange(-6,-42,-6.)],.075,.055,TWIG,40,7,(0,.9),3,2) if sx>0 else None
# ================================================================ the cage: the same as down there, because it is the same one
CO,g=N('A_cage',(0,0,D0)); W1='barnwood#c0a890'; TEN=VINE
[CO.box((x,0,-.12),(.98,9.6,.22),W1,.02,2) for x in np.arange(-4.5,4.6,1.0)]; [CO.box((0,y,-.38),(10.2,.34,.30),'wood#7a5c44',.02,2) for y in(-4.2,-1.4,1.4,4.2)]
for sx in(-1,1):
    for sy in(-1,1): g.tube(BARK,path([(sx*5.0,sy*4.9,-1.0),(sx*5.15,sy*5.0,2.4),(sx*4.6,sy*4.4,6.2),(sx*2.0,sy*1.9,8.6),(sx*.2,sy*.2,9.4)],18),np.linspace(.34,.20,18),10,(0,1)); g.tube(TEN,[(sx*5.0+.42*math.cos(t*20),sy*4.9+.42*math.sin(t*20),t*5.6-.4) for t in np.linspace(0,1,70)],.06,5,(0,1)); [g.leaf(TEN,(sx*5.0+.4*math.cos(t),sy*4.9+.4*math.sin(t),t*.55),(math.cos(t),math.sin(t),.7),Zu,.8,.2,.9,.2,(5,3),f=0.) for t in(1,2.4,4,5.5,7,8.6)]
for z in(.9,1.7): [g.tube(BARK,path([(sx*5.1,-4.9,z),(sx*5.3,0,z+.12),(sx*5.1,4.9,z)],12),.10,7) for sx in(-1,1)]
for sx in(-1,1): [g.tube('LIVE_wood_a88a58_c8b078_604020_0',path([(sx*5.05,y,-.1),(sx*(5.28 if i%2 else 4.98),y+.28,.9),(sx*5.05,y+.1*(-1)**i,1.75)],6),.05,5) for i,y in enumerate(-4.6+np.arange(17)*.575)]; C_.colbox((sx*5.15,0,D0+1.),(.3,10.,2.0))
C_.colbox((0,5.2,D0+1.),(10.4,.3,2.0)); [g.tube(TWIG,path([(-5.0,4.95,z),(0,5.10,z-.10),(5.0,4.95,z)],14),.055,6,(0,.9)) for z in(.95,1.55)]
CO.torus((0,0,9.6),.55,.13,'castiron',20,9,'x')
with CO.at(4.2,4.0,0): CO.box((0,0,.55),(.7,.5,1.1),'paint#c86a34',.04,2); CO.box((0,-.26,.75),(.5,.02,.3),'steel',.005); word(CO,'DOWN',(0,-.275,.75),.46,.22,True)
with CO.at(-4.3,4.2,3.4): CO.tube([(0,0,1.2),(0,0,.4)],.02,'steel',6); CO.lathe([(.05,.4),(.20,.34),(.24,.25),(.20,.24)],'enamel#3a6a5a',16); CO.lathe([(.14,.24),(.17,.05),(.12,-.14),(0,-.16)],'GLASS_clear',14,cap=False); CO.lathe([(0,.20),(.06,.14),(.06,-.02),(0,-.08)],'EMIT_ffd090_8',10)
lv,_=N('A_lever',(4.2,3.9,D0+1.1)); lv.tube([(0,0,0),(0,-.25,.65)],.045,'steel',8); lv.lathe([(0,-.11),(.10,-.05),(.10,.05),(0,.11)],'rubber#8a2020',12,c=(0,-.26,.70))
q,_=N('A_pulley',(0,0,D0+9.6)); sheave(q,.60)
_,g=N('A_swing',(0,-5.05,D0)); [g.tube(TWIG,path([(-5.0,0,z),(0,-.10,z-.12),(5.0,0,z)],16),.055,6,(0,.9)) for z in(.95,1.55)]; [g.tube('LIVE_wood_a88a58_c8b078_604020_0',path([(x,0,.30),(x+.1,-.06,.9),(x-.05,0,1.65)],5),.04,5) for x in np.arange(-4.5,4.6,.75)] # the gate: it folds down into the deck
# steps: three shelves on a stump, and they come out when somebody comes
_,g=N('STUMP_c',(-2.62,.10,D0)); g.spin(BARK,[(.52,-.02),(.36,.20),(.30,.7),(.29,1.5),(.27,1.78)],22,[0,.3,.6,.8,.9],0.,lambda th,t:1+.10*np.sin(th*5+t*3)*(1-.5*t),(0,0,0)); rings(g,(0,0,1.78),(0,0,1),.26,9,seed=6); tuft(g,np.stack([.36*np.cos(np.linspace(0,40,220)),.36*np.sin(np.linspace(0,40,220)),rg.uniform(0,.5,220)],1),np.stack([np.cos(np.linspace(0,40,220)),np.sin(np.linspace(0,40,220)),np.full(220,.3)],1),(.04,.10),.006,MOSS,.7,1.2); [toad(g,(.42*math.cos(a),.42*math.sin(a),.0),.17) for a in(2.2,2.7,3.4)]
for i,(a,z) in enumerate(((-1.75,.46),(-.95,.94),(-.25,1.42))): _,g=N(f'A_step{i}',(-2.62+.20*math.cos(a),.10+.20*math.sin(a),D0+z)); shelf(g,(0,0,0),(math.cos(a),math.sin(a)),.72,thick=.11)
# ================================================================ the bell: a flower on a crook, and it rings
_,g=N('CROOK'); wand(g,[(-4.6,-9.2,-.2),(-4.65,-9.25,1.6),(-4.5,-9.2,2.9),(-3.9,-9.1,3.45),(-3.3,-9.0,3.30),(-3.1,-9.0,3.0)],.11,.035,TWIG,26,9,(0,.9),3); [lf(g,(-4.6,-9.2,.6+.5*i),(math.cos(i*2.4),math.sin(i*2.4),.5),Zu,.45,.10) for i in range(5)]; C_.colbox((-4.6,-9.2,1.2),(.3,.3,2.4))
_,g=N('A_bell',(-3.1,-9.0,3.0)); g.tube(VINE,[(0,0,.05),(0,0,-.12)],.02,6); g.spin(BELL,[(.03,-.10),(.12,-.13),(.20,-.24),(.23,-.42),(.27,-.60),(.40,-.76),(.44,-.78)],32,None,0.,lambda th,t:(1+.07*np.sin(th*5)*t**2.5,-.03*np.cos(th*5)*t**5),(0,0,0)); g.spin(BELL,[(.02,-.13),(.11,-.16),(.19,-.26),(.22,-.42),(.26,-.60),(.39,-.755),(.44,-.78)],32,[.4,.5,.6,.7,.9,1,1],0.,lambda th,t:(1+.07*np.sin(th*5)*t**2.5,-.03*np.cos(th*5)*t**5),(0,0,0),inside=True); [g.leaf(LEAF,(0,0,-.10),A2(a)*.8-Zu*.6,A2(a),.26,.06,.4,.2,(5,3),f=0.) for a in np.arange(5)*1.257]; g.tube(SAP,[(0,0,-.15),(0,0,-.62)],.012,5); g.ball(SAP,(0,0,-.68),.06,14,9); g.tube(SILK,path([(0,0,-.74),(.02,0,-1.0),(-.02,0,-1.35)],6),.010,5,(.2,.9)); g.ball(WD,(-.02,0,-1.40),.045,10,7)
# ================================================================ what she left: a drum, a coil, a box of labels, a lamp on a stick
J_,jg=N('LEFT'); J_.lathe([(0,0),(.29,0),(.30,.02),(.30,.26),(.315,.28),(.30,.30),(.30,.56),(.315,.58),(.30,.60),(.30,.84),(.29,.86),(0,.86)],OX,32,c=(4.4,-9.3,.24)); word(J_,'DAY 367',(4.4,-9.604,.68),.34,.09); J_.cyl((4.5,-9.25,1.115),.035,.03,DK,12); [J_.box((4.28+.05*i,-9.62,.40),(.03,.03,.03),('EMIT_ffb040_3' if i==0 else DK),.004,1) for i in range(4)]; J_.colbox((4.4,-9.3,.6),(.6,.6,1.2))
[J_.torus((5.5+.02*math.sin(i*2),-9.0,.30+.055*i),.42-.01*i,.032,'hemp',36,7,'z') for i in range(6)]
J_.box((3.35,-9.15,.42),(.62,.42,.34),PL,.015,1); J_.box((3.35,-9.15,.60),(.54,.34,.02),'PLAIN_2a1c12_.9_0',0); [J_.box((3.12+.05*i,-9.15+U(-.03,.03),.70+U(-.03,.03)),(.006,.06,.20),'PLAIN_ead9b4_.75_0',0,1,rot=(U(-.2,.2),U(-.25,.25),0)) for i in range(10)]; word(J_,'LABELS',(3.35,-9.363,.42),.4,.11)
for x,y,s in((-2.3,-9.9,1),(2.3,-9.9,-1)): wand(jg,[(x,y,-.2),(x+.03,y,1.0),(x-.05*s,y,2.0),(x-.30*s,y,2.35),(x-.45*s,y,2.2)],.05,.018,TWIG,16,7,(0,.9),2); lampseed(jg,(x-.45*s,y,1.98),.26); J_.colbox((x,y,1.),(.2,.2,2.))
_,g=N('A_way',(0,0,-3000)); wand(g,[(0,0,-.3),(.03,0,1.0),(-.05,0,2.0),(-.30,0,2.35),(-.45,0,2.2)],.05,.018,TWIG,16,7,(0,.9),2); lampseed(g,(-.45,0,1.98),.26); [toad(g,(.16*math.cos(a),.16*math.sin(a),-.02),.14) for a in(.4,1.5,3.9)]
# ================================================================ the blanket: moss, eleven years of it, in the shape of what is under it
Zb=D0+1.28
def car(): # every corner of the car as it stands on its springs, but for what comes through: ears, tail, and the tools on the turret
    import json,struct; d=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../raw/dormouse.glb'),'rb').read(); n=struct.unpack('<I',d[12:16])[0]; J=json.loads(d[20:20+n]); B=d[28+n:]; out=[]
    def walk(i,M,nm):
        o=J['nodes'][i]; nm=nm+'/'+o.get('name',''); T=np.eye(4)
        if 'matrix' in o: T=np.array(o['matrix'],float).reshape(4,4).T
        else:
            x,y,z,w=o.get('rotation',(0,0,0,1)); T[:3,:3]=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])*np.array(o.get('scale',(1,1,1))); T[:3,3]=o.get('translation',(0,0,0))
        M=M@T
        if 'mesh' in o and not any(k in nm for k in('A_ear','A_whip','/T_','/U_','A_arm','A_claw','COL','A_turret')):
            for q in J['meshes'][o['mesh']]['primitives']: c=J['accessors'][q['attributes']['POSITION']]; v=J['bufferViews'][c['bufferView']]; P=np.frombuffer(B,np.float32,c['count']*3,v.get('byteOffset',0)+c.get('byteOffset',0)).reshape(-1,3); I=J['accessors'][q['indices']]; iv=J['bufferViews'][I['bufferView']]; ix=np.frombuffer(B,{5123:np.uint16,5125:np.uint32}[I['componentType']],I['count'],iv.get('byteOffset',0)+I.get('byteOffset',0)).reshape(-1,3); P=P@M[:3,:3].T+M[:3,3]; P=P-np.array([0,.35,0]) if 'A_wheel_' in nm else P; P=np.stack([P[:,0],-P[:,2],P[:,1]],1); out.append(P); [out.append((P[ix]*np.array(w)[None,:,None]).sum(1)) for w in((1/3,1/3,1/3),(.5,.5,0),(0,.5,.5),(.5,0,.5))]
        [walk(k,M,nm) for k in o.get('children',[])]
    [walk(i,np.eye(4),'') for i in J['scenes'][0]['nodes']]; return np.concatenate(out)
nx,ny=101,147; xs=np.linspace(-2.45,2.45,nx); ys=np.linspace(-3.55,3.62,ny); XX,YY=np.meshgrid(xs,ys); C3=car(); HH=np.full((ny,nx),-1.2); ix_=np.clip(np.rint((C3[:,0]-xs[0])/(xs[1]-xs[0])).astype(int),0,nx-1); iy_=np.clip(np.rint((C3[:,1]-ys[0])/(ys[1]-ys[0])).astype(int),0,ny-1); k_=(C3[:,2]<2.2)&(np.abs(C3[:,0])<2.3)&(np.abs(C3[:,1])<3.3); np.maximum.at(HH,(iy_[k_],ix_[k_]),C3[k_,2]+.045)
from scipy.ndimage import grey_dilation,gaussian_filter
rock=grey_dilation(HH,footprint=np.hypot(*np.meshgrid(np.arange(-2,3),np.arange(-2,3)))<2.4); HH=rock.copy(); print('car under it',C3.min(0),C3.max(0))
for _ in range(150): # a wet blanket: it hangs by its own weight between what holds it up, and is a little stiff
    m_=HH.copy(); m_[1:-1,1:-1]=(HH[:-2,1:-1]+HH[2:,1:-1]+HH[1:-1,:-2]+HH[1:-1,2:])/4-.0035; HH=np.maximum(rock,m_)
HH=np.maximum(gaussian_filter(HH,1.1),rock-.02); up_=sst(-1.15,-.6,HH); HH=HH+(.035*nz2(XX,YY,1.7,6)+.022*nz2(XX,YY,4.2,7)+.030*nz2(XX*.4,YY,2.6,11))*(.3+.7*up_)+.035; HH=np.maximum(HH,-1.19)
from scipy.ndimage import distance_transform_edt as edt
ed=.95+(edt(rock<=-1.0)*(xs[1]-xs[0])-(.36+.22*nz2(XX,YY,1.3,8)+.10*nz2(XX,YY,5.,3))); ed=np.where((np.abs(XX)>2.36)|(np.abs(YY)>3.48),2.,ed)
P0=np.stack([XX,YY,HH],-1); NN=unit(np.stack([-np.gradient(HH,xs,axis=1),-np.gradient(HH,ys,axis=0),np.ones_like(HH)],-1)); wob=lambda:.32*nz2(XX,YY,.9,9); ib=np.clip(np.floor((YY+3.55)/7.17*7+wob()*1.4),0,6).astype(int); sd=(XX+.35*nz2(XX,YY,.8,13)>0).astype(int); cell=(ib*2+sd)[:-1,:-1]; keep=(ed[:-1,:-1]<.95)
xc,yc,hc=XX[:-1,:-1]+.025,YY[:-1,:-1]+.025,HH[:-1,:-1]
for sx in(-1,1): keep&=(np.hypot(xc-sx*.74,yc-.74)>.23+.04*np.sin(8*xc))|(hc<1.0) # an ear comes through on each side
keep&=~((np.abs(xc)<.20)&(yc<-2.1)&(hc>.30)) # and a tail
keep&=~((np.hypot(xc,(hc-.36)*1.1)<.21)&(yc>2.45)) # and a nose
idx=np.arange(nx*ny).reshape(ny,nx); du_=np.linalg.norm(np.diff(P0,axis=1),axis=2); dv_=np.linalg.norm(np.diff(P0,axis=0),axis=2); UU=np.concatenate([np.zeros((ny,1)),np.cumsum(du_,1)],1); UU=gaussian_filter(UU-UU[:,nx//2:nx//2+1],(2.5,0)); VV=np.concatenate([np.zeros((1,nx)),np.cumsum(dv_,0)],0); VV=gaussian_filter(VV-VV[ny//2:ny//2+1],(0,2.5)); UVc=np.stack([UU,VV],-1).reshape(-1,2)
for c in range(14):
    m=(cell==c)&keep
    if m.sum()<4: continue
    j,i=np.nonzero(m); quad=np.stack([idx[j,i],idx[j,i+1],idx[j+1,i+1],idx[j+1,i]],1); used,inv=np.unique(quad.ravel(),return_inverse=True); quad=inv.reshape(-1,4); Pp=P0.reshape(-1,3)[used]; Nn=NN.reshape(-1,3)[used]; cen=Pp.mean(0); _,g=N(f'A_moss{c}',(cen[0],cen[1],Zb+cen[2])); T=np.concatenate([quad[:,[0,1,2]],quad[:,[0,2,3]]]); q=Pp-cen; uv=UVc[used]; gg=np.clip(.55+.45*nz2(Pp[:,0],Pp[:,1],1.2,3),0,1); g.raw(MOSS,q,T,Nn,uv,gg,0.); g.raw(SOIL,q-Nn*.075,T[:,::-1],-Nn,uv,.3,0.); e=np.concatenate([quad[:,[a_,(a_+1)%4]] for a_ in range(4)]); ks,ct=np.unique(np.sort(e,1),axis=0,return_counts=True); bd={tuple(k_) for k_,n_ in zip(ks,ct) if n_==1}; ee=np.array([k_ for k_ in e if tuple(sorted(k_)) in bd]); a0,b0=q[ee[:,0]],q[ee[:,1]]; k_=len(ee); nn=unit(np.cross(b0-a0,Nn[ee[:,0]])); g.raw(SOIL,np.stack([a0,b0,b0-Nn[ee[:,1]]*.075,a0-Nn[ee[:,0]]*.075],1).reshape(-1,3),(np.array([[0,2,1],[0,3,2]])[None]+4*np.arange(k_)[:,None,None]).reshape(-1,3),np.repeat(nn,4,0),np.zeros((k_*4,2)),.6,0.) # and the edge of it, which is earth
    s_=rg.integers(0,len(quad),int(len(quad)*3.0) if LOOK else 1); w=rg.dirichlet((1,1,1,1),len(s_)); tuft(g,np.einsum('ij,ijk->ik',w,q[quad[s_]]),np.einsum('ij,ijk->ik',w,Nn[quad[s_]]),(.04,.13),.006,MOSS,np.clip(.62+.38*nz2(Pp[quad[s_,0],0],Pp[quad[s_,0],1],1.2,3),0,1),1.4); fr=rg.integers(0,k_,int(k_*2.2)); fo=(cen+a0[fr]); fr=fr[(ed[np.clip(np.searchsorted(ys,fo[:,1]),0,ny-1),np.clip(np.searchsorted(xs,fo[:,0]),0,nx-1)]>.70)]; (tuft(g,a0[fr]+rg.normal(0,.02,(len(fr),3)),np.tile(Zu,(len(fr),1)),(.10,.30),.007,MOSS,.75,.12,(0,0,0),1.) if len(fr) else None)
    for _ in range(3): k=rg.integers(0,len(q)); (toad(g,q[k]-Nn[k]*.02,U(.12,.26)) if U(0,1)<.5 else fern(g,q[k],U(.30,.5),6)) if Nn[k][2]>.6 else None
    for _ in range(9): # and it is in flower
        k=rg.integers(0,len(q)); n_=Nn[k]; e_,f_=frame_(n_); h_=U(.05,.13)
        if n_[2]<.35: continue
        g.tube(VINE,[q[k]-n_*.02,q[k]+n_*h_],.004,4); [g.leaf(SILK if c%3 else BELL,q[k]+n_*h_,(e_*math.cos(b_)+f_*math.sin(b_))+n_*.35,n_,U(.035,.055),.016,.5,.2,(3,2),f=0.) for b_ in np.arange(5)*1.2566+U(0,1)]; g.ball(SAP,q[k]+n_*(h_+.006),.009,6,4)
# ---- leaves on the boards, and moss in the joints
n=420; x_,y_=rg.uniform(-7.4,7.4,n),rg.uniform(-7.8,7.8,n); k=(np.maximum(np.abs(x_)/5.9,np.abs(y_)/5.7)>1.02); x_,y_=x_[k],y_[k]
for x,y in zip(x_,y_): a=U(0,6.28); cg.leaf(('LIVE_leaf_7a4a20_d89a48_a06030_.02','LIVE_leaf_5a6a28_b8b050_607020_.02','LIVE_leaf_6a2a20_c86a48_a04030_.02')[int(U(0,3))],(x,y,D0+U(.012,.03)),A2(a)+Zu*U(0,.25),Zu,U(.10,.24),U(.030,.055),U(-.6,.9),.2,(4,2),f=0.)
n=900; q=rg.uniform(-1,1,(n,2))*[7.4,7.8]; k=(np.maximum(np.abs(q[:,0])/5.9,np.abs(q[:,1])/5.7)>1.02)&(np.hypot(q[:,0],q[:,1])>6.2+.8*nz2(q[:,0],q[:,1],.6,5)*3); q=q[k]; tuft(cg,np.c_[q,np.full(len(q),D0+.004)],np.tile(Zu,(len(q),1)),(.03,.09),.007,BANK,.6,1.2)
# ================================================================ together
for n_,q in(('P_boat',(0,0,D0+1.28)),('P_stand',(-3.35,-2.55,D0)),('P_side',(9.5,-14.5,3.2)),('P_ring',(0,0,D0+9.6)),('P_dead',(0,-.62,TOP-.35)),('P_sheave',(0,.62,SC[2])),('P_wsheave',(2.6,6.5,3.1)),('P_bell',(-3.1,-9.0,2.4)),('P_drum',(4.4,-9.3,.8)),('P_tracks',(0,-12.2,.1)),('P_leg',(8.2,-5.5,1.6)),('P_labels',(3.35,-9.15,.7))): empty(n_,q)
objs=[]
for g,p,par in KIDS:
    ob=p.build(34) if len(p.bm.faces) else None
    if ob is None: ob=bpy.data.objects.new(p.name,None); ob.location=p.origin; ob.rotation_euler=p.rot; bpy.context.scene.collection.objects.link(ob); ALLCOLS.extend((ob,t,d) for t,d in p.cols)
    else: objs.append(ob)
    if g.P: g.parent=ob; objs.append(g.build())
bpy.data.objects.remove(ALL['well'][0]); bpy.context.view_layer.update(); build_cols(); tr=lambda o:sum(len(q.vertices)-2 for q in o.data.polygons); print('parts',len(objs),'tris',sum(tr(o) for o in objs),{o.name:tr(o) for o in objs if tr(o)>5000})
if arg('look'):
    W_=dict(sun=(-.45,-.5,.74),sun_e=3.0,sky=(.62,.70,.72),sky_e=.9); f=[a for a in sys.argv if a.startswith('v=')]; f=f[0][2:] if f else '0123'
    CAM=[((13,-24,6.5),(0,1,6.2),30),((-6.5,-15,2.2),(0,-2,2.6),28),((-3.2,-9.5,3.4),(-.2,.2,2.0),24),((-7.5,-5.,7.5),(0,0,-10),18),((-3.,-4,-13.),(2.,7,-19),17),((-2.,-5.5,-38.),(0,1,-45),15),((-3.6,-3.6,-47.5),(1.5,6,-54),17),((9,-12,2.4),(7.7,-5.5,3.0),30)]
    for i in f: i=int(i); a,b_,l=CAM[i]; render(S+'rw%d.jpg'%i,a,b_,l,(960,640),20,**W_)
    sys.exit()
bake_ao([o for o in objs if not o.name.startswith(('GLASS','DECAL')) and not o.name.startswith(('A_petal','g_A_petal'))],24,2.2); grow.export2('rootwell')
