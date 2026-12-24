"""Ground of the later rooms of the House on Mars: leaves of paper, brick, mould, patchwork. python3 cellar.py [names]"""
import sys
from field2 import *
def page():
    """the fore-edge of ten thousand books, pressed: strata of paper, some in cloth"""
    X,Y=grid(N); r=rng(201); wob=(nz(2.6,203,1,6)-.5)*.022; y=(Y+wob)%1; k=36; w=r.uniform(.5,1.6,k); e=np.concatenate([[0],np.cumsum(w)/w.sum()]); i=np.clip(np.searchsorted(e,y.ravel(),side='right')-1,0,k-1).reshape(N,N); t=(y-e[i])/(e[i+1]-e[i]); wide=(e[i+1]-e[i])*N
    edge=np.minimum(t,1-t)*wide; cover=ss(7,4.5,edge); leaf=noise(N,1.0,205,60,None,ax=.02,ay=1.); sh=r.random(k); cut=((X*r.integers(1,4,k)[i]+sh[i])%1); gap=ss(.012,.004,np.minimum(cut,1-cut)); dep=.5+.35*(r.random(k)[i]-.5)
    H=dep+leaf*.10*(1-cover)+cover*.10-gap*.5-ss(3,0,edge)*.25; cl=np.array([col(c) for c in ['5a1f1c','1e3a2c','2a2f4a','6b4a22','3a2430','7a6a3a','232323','4a5a58']])[r.integers(0,8,k)[i]]; pa=mix(col('b79a66'),col('e6d6ac'),ss(.2,.9,leaf*.6+.4*sh[i][...])); fox=ss(.62,.85,nz(2.1,207,3)); pa=mix(pa,col('8a5a2c'),fox*.55); A=mix(pa,cl*(.7+.6*nz(1.5,209,20))[...,None],cover); A=mix(A,col('16100a'),np.clip(gap+ss(2.2,0,edge)*.7,0,1)); gilt=(r.random(k)<.16)[i]*(1-cover)*ss(.3,.6,nz(1.9,211,3)); A=mix(A,col('c79a3e'),gilt*.75); du=ss(.5,.8,nz(2.1,213,1)); A=mix(A,col('9a8a72'),du*.30)
    return A,H,.86-.45*gilt-.12*cover,0,7
def brick():
    """a cellar: bricks laid by eye, lime wept out of the joints, black where casks have stood"""
    X,Y=grid(N); R=16; C=6; row=np.floor(Y*R).astype(int); u=(X*C+.5*(row%2)); ci=np.floor(u).astype(int)%C; u=u%1; v=(Y*R)%1; r=rng(221); b=ci+C*(row%R); nx=(nz(1.8,223,20)-.5)*.13; q=r.random((C*R,5))[b]; ex=np.minimum(u,1-u)/C*R+nx-.02*q[...,0]; ey=np.minimum(v,1-v)+nx.T*.8-.02*q[...,1]; ed=ss(.045,.17,smin_(ex,ey,.12)); pit=ss(.60,.80,nz(1.4,225,14)); chip=ss(.62,.72,nz(1.9,227,6)+.10*(1-ed)); H=ed*(.52+.22*(q[...,2]-.5))+nz(1.6,229,8)*.14-pit*ed*.10-chip*ed*.22
    base=np.array([col(c) for c in ['7a3a2a','8f4a32','6a3026','9c5c3e','5c2c28','84503a','4a2a28']])[(q[...,3]*7).astype(int)]; A=base*(.72+.5*nz(1.6,231,6))[...,None]; A=mix(A,col('c98a62'),chip*.5); mort=mix(col('8d8474'),col('b8ad98'),nz(1.7,233,10)); A=mix(mort,A,ed); lime=ss(.60,.86,nz(2.1,235,2)+.12*(1-ed)); A=mix(A,col('ded6c4'),lime*.7); H+=lime*.05; soot=ss(.52,.80,nz(2.3,237,1,6)); A=mix(A,A*.5,soot*.45); damp=ss(.6,.8,nz(2.2,239,1,8)); A=mix(A,A*.62,damp*.7); A=mix(A,col('3d4a2a'),ss(.66,.84,nz(1.9,241,4))*(1-ed*.6)*.6)
    return A,H,np.clip(.90-.45*damp-.05*lime,.3,1),0,8
def smin_(a,b,k): h=np.clip(k-np.abs(a-b),0,None); return np.minimum(a,b)-h*h*.25/k
def mould():
    """earth with a skin of white threads, and small caps coming through"""
    H,i,e=balls(1400,251,jit=(.4,1.)); H=H*.30+nz(2.2,253,1)*.45+nz(1.3,255,20)*.08; th=np.zeros((N,N)); 
    for k,(n,L,w,v) in enumerate([(120,150,(2,5),(120,220)),(420,70,(1,3),(90,200)),(900,34,(1,2),(80,190))]): th=np.maximum(th,blur(strokes(n,257+k,L,w,.24,vals=v),.8))
    fan=ss(.42,.72,nz(2.4,261,1)); web=np.clip(th*1.25,0,1)*(.25+.75*fan); caps=stamp(150,263,.007,.024,lambda u,v,r:(np.clip(1-(u*u+v*v),0,1)**.42*(.75+.25*np.cos(np.arctan2(v,u)*9)*np.hypot(u,v)),r.random()*np.ones_like(u))); c=np.maximum(caps[0],0)*(caps[2]>=0); H=H+web*.20; H=np.where(c>.05,np.maximum(H,.55+c*.45),H)
    A=mix(col('17110e'),col('443226'),ss(.2,.8,H)); A=mix(A,col('d8d0bd'),web*.85); A=mix(A,col('5b6a4a'),ss(.60,.85,nz(2.1,265,2))*.35); cc=np.where((caps[1]>.5)[...,None],col('a9583a'),col('cfae7c')); A=mix(A,cc*(.6+.55*c)[...,None],ss(.03,.12,c)); return A,H,.92-.35*ss(.05,.3,c),0,8
def patch():
    """a quilt nobody finished: six by six squares of what was to hand, quilted in, sewn by hand"""
    X,Y=grid(N); K=6; dx=(nz(2.5,271,1,6)-.5)*.018; dy=(nz(2.5,273,1,6)-.5)*.018; x=((X+dx)%1)*K; y=((Y+dy)%1)*K; i=np.floor(x).astype(int)%K; j=np.floor(y).astype(int)%K; u=x%1; v=y%1; r=rng(275); b=i+K*j; n=K*K; e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v)); th=.5+.25*np.sin(X*N*pi/2.4)+.25*np.sin(Y*N*pi/2.4)
    pal=['7c2b2a','c9b27a','2f4a5e','8a9a86','d8cdb4','4b3a55','a8643a','3e5a44','b98a8a','20242e','c78f3a','6f7f96']; ca=np.array([col(pal[k]) for k in r.integers(0,12,n)])[b]; cb=np.array([col(pal[k]) for k in r.integers(0,12,n)])[b]; kind=r.integers(0,7,n)[b]; f=r.integers(3,7,n)[b]
    s=np.zeros((N,N)); s=np.where(kind==1,(np.sin(u*f*2*pi)>0)*1.,s); s=np.where(kind==2,((np.sin(u*f*2*pi)>0)*.5+(np.sin(v*f*2*pi)>0)*.5),s); s=np.where(kind==3,(np.hypot((u*f)%1-.5,(v*f)%1-.5)<.24)*1.,s); s=np.where(kind==4,(np.sin((u+v)*f*2*pi)>.4)*1.,s); s=np.where(kind==5,(np.abs(((u*f)%1)-.5)+np.abs(((v*f)%1)-.5)<.26)*1.,s); s=np.where(kind==6,(np.sin((u*f+.5*np.sin(v*f*pi))*2*pi)>.55)*1.,s)
    A=mix(ca,cb,s*.9); A*=(.78+.3*th)[...,None]; puff=np.clip(np.sin(np.clip(u,0,1)*pi)*np.sin(np.clip(v,0,1)*pi),0,1)**.35; q=np.minimum(np.abs(u-v),np.abs(u+v-1)); quil=ss(.05,.0,q); pull=nz(1.9,277,5); H=puff*.62-quil*.17*puff+pull*.14+th*.035; seam=ss(.035,.012,e); st=((np.where(np.minimum(u,1-u)<np.minimum(v,1-v),v,u)*11)%1<.55)*ss(.060,.050,e)*ss(.030,.038,e); H-=seam*.14; H+=st*.07; A=mix(A,A*.35,seam*.8); A=mix(A,col('efe4c8'),st*.85); wear=ss(.60,.84,nz(2.1,279,2)); A=mix(A,A.mean(-1,keepdims=True)*.9+.08,wear*.55); A=mix(A,A*.6,ss(.58,.82,nz(2.2,281,1))*.6)
    return A,H,.94,0,7
def board():
    """floorboards: five to a tile, butted at odd places, two nails to a joist, waxed once"""
    X,Y=grid(N); R=5; row=np.floor(Y*R).astype(int); v=(Y*R)%1; r=rng(291); off=r.random((R,2)); u=(X+off[row,0])%1; cut=off[row,1]*.4+.3; side=(u>cut).astype(int); un=np.where(side==0,u/cut,(u-cut)/(1-cut)); ln=np.where(side==0,cut,1-cut); b=row*2+side; T=r.random((R*2,6))
    ex=np.minimum(un,1-un)*ln*N; ey=np.minimum(v,1-v)/R*N; e=smin_(ex,ey,5); gap=ss(4.2,1.4,e); bev=ss(11,3,e)
    g=np.zeros((N,N)); fine=noise(N,1.1,293,30,None,ax=.035,ay=1.0); w1=noise(N,2.6,295,1,5,ax=.35,ay=1.)
    s=T[b,0]*9; yy=v-.5+(w1-.5)*.55+(T[b,1]-.5)*.6; xx=(X*6+s*3); ring=np.sqrt(yy*yy*(22+18*T[b,2])**2+((np.mod(xx+T[b,3]*6,6)-3)*(.9+1.6*T[b,4]))**2); g=.5+.5*np.sin(ring*2.6+w1*9)
    kn=np.zeros((N,N)); Kx=r.random((13,3))
    for x0,y0,q in Kx: dx=(X-x0+.5)%1-.5; dy=((Y-y0+.5)%1-.5)*1.5; d=np.hypot(dx,dy)/(.006+.010*q); kn=np.maximum(kn,ss(1.5,.7,d)); g=np.where(d<4,mix(g,.5+.5*np.sin(d*7),ss(4,1.4,d)),g)
    cb=np.array([col(c) for c in ['6d4527','7d5230','5c3a22','8a5e38','74492a','66442b','835634']])[(T[b,5]*7).astype(int)]; A=cb*(.62+.52*g*.65+.40*fine)[...,None]; A=mix(A,col('2a160b'),kn*.8)
    nail=np.zeros((N,N)); rust=np.zeros((N,N))
    for k in range(3):
        for h in(.22,.78): dx=(X-(k+.5)/3+.5)%1-.5; dy=(v-h)/R; d=np.hypot(dx,dy)*N; nail=np.maximum(nail,ss(7.5,6,d)); rust=np.maximum(rust,ss(34,6,d)*.7)
    A=mix(A,col('24130a'),rust*.55*(1-nail)); A=mix(A,col('4a4540'),nail*.9); wear=ss(.42,.75,nz(2.1,297,1)); A=mix(A,A*1.35+.04,wear*.45); st=ss(.62,.84,nz(2.2,299,2)); A=mix(A,A*.5,st*.6); sc=scratches(N,130,301,1,.02,.14); A=mix(A,col('c09a68'),sc*.35); A=mix(A,col('0b0604'),gap)
    H=.5+(T[b,2]-.5)*.12*(1-gap)+g*.05+fine*.05-gap*.75-bev*.12-nail*.10+wear*.02-kn*.04; rgh=np.clip(.42+.30*wear+.25*fine*.4+.3*gap-.12*(1-wear),.2,1); return A,H,rgh,0,8
ALL=dict(board=board,page=page,brick=brick,mould=mould,patch=patch)
import deep
deep.ALL.update(ALL)
if __name__=='__main__':
    with Pool(4) as p:
        for k in p.imap_unordered(one,sys.argv[1:] or list(ALL)): print(k,flush=True)
