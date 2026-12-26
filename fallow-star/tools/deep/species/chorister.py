"""Antlered Chorister, picture 18: a hooded column taller than a man in a thatch of teal fibres, a small pale sleeping face let into it, cream comb antlers at the sides, a mantle over hanging arms, a dark blue robe under it with a pale diamond, fringed cream hands and feet. 2.45 m to the crown, 2.85 m to the antler tips."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from liftkit import *
b=Beast('chorister'); FZ=2.155; FY=.262
b.bone('root',(0,0,.60),(0,.1,.60)); b.bone('hips',(0,0,.62),(0,0,.92),'root'); b.bone('chest',(0,0,.92),(0,0,1.34),'hips'); b.chain('neck',[(0,0,1.34),(0,0,1.56),(0,0,1.78),(0,0,2.0)],'chest'); b.bone('head',(0,0,2.0),(0,0,2.42),'neck_02'); b.bone('jaw',(0,.20,2.085),(0,.30,2.075),'head')
ARM=[(.375,0,1.33),(.470,0,1.02),(.545,0,.70),(.600,.02,.46)]
for s,m in(('R',1),('L',-1)): b.chain(f'arm_{s}',[(m*x,y,z) for x,y,z in ARM],'chest'); b.chain(f'leg_{s}',[(m*.185,0,.62),(m*.190,.012,.34),(m*.190,0,.09),(m*.190,.15,.03)],'hips')
for j in range(8): a=2*pi*(j+.5)/8; e=np.array([math.cos(a)*.40,math.sin(a)*.27,0]); b.bone(f'hem{j}',e+[0,0,.62],e*1.06+[0,0,.32],'hips')
tw=lambda z:0*z
def col(x,y,z):
    k=1-.10*np.exp(-((z-1.72)/.26)**2)+.03*ss(2.0,2.2,z); return rb(x/k,y/k,z,(0,0,1.86),(.236,.228,.575),.085)*.93
def f(x,y,z):
    ax=np.abs(x); d=col(x,y,z); q=.88+.16*ss(1.3,.45,z); d=smin(d,rb(x/q,y/q,z,(0,0,.905),(.385,.262,.505),.090)*.9,.10)
    A=[np.array(p) for p in ARM]
    for i,(r0,r1) in enumerate(((.165,.170),(.170,.140),(.135,.105))): d=smin(d,rc(ax,y,z,tuple(A[i]),tuple(A[i+1]),r0,r1),.05)
    h=rbt(ax,y,z,(.612,.018,.440),(.092,.105,.075),.040,ry=-.22)
    for k in(-1.5,-.5,.5,1.5): h=smin(h,rc(ax,y,z,(.612,.018+k*.050,.40),(.628,.030+k*.058,.315),.025,.017),.018) # four blunt fingers
    h=smin(h,rc(ax,y,z,(.555,.075,.44),(.520,.120,.385),.026,.018),.02); d=smin(d,h,.035)
    d=smin(d,rc(ax,y,z,(.188,0,.45),(.190,.0,.14),.135,.115),.05); ft=rb(ax,y,z,(.190,.030,.075),(.118,.155,.078),.045)
    for k in(-1,0,1): ft=smin(ft,rc(ax,y,z,(.190+k*.070,.150,.055),(.190+k*.078,.215,.035),.036,.026),.02)
    d=smin(d,ft,.035); d=smax(d,-z,.01)
    d=smax(d,-rb(x,y,z,(0,FY,FZ),(.142,.062,.104),.045),.020)                                      # the window in the hood
    return d+.008*noise(x,y,z,9.,2)+.004*noise(x,y,z,24.,4)
def armt(v): 
    x=np.abs(v[:,0]); z=v[:,2]; return ss(.33,.43,x+.10*ss(1.25,.6,z)*0)*ss(1.44,1.38,z)*ss(.29,.31,z+.0*x)
def w(v):
    x,y,z=v.T; ax=np.abs(x); R=x>0; o={}; edge=.36+.05*ss(1.3,.6,z); a=ss(edge-.02,edge+.06,ax)*ss(1.47,1.36,z)*ss(.27,.30,z); ks=[1.02,.70,.47]; k=[ss(ks[0]+.07,ks[0]-.07,z),ss(ks[1]+.06,ks[1]-.06,z)]
    for s,m in(('R',R),('L',~R)): o[f'arm_{s}_00']=a*m*(1-k[0]); o[f'arm_{s}_01']=a*m*k[0]*(1-k[1]); o[f'arm_{s}_02']=a*m*k[0]*k[1]
    r=1-a; l=r*ss(.44,.36,z); k1=ss(.36,.24,z); k2=ss(.13,.08,z)*ss(.05,.12,y)
    for s,m in(('R',R),('L',~R)): o[f'leg_{s}_00']=l*m*(1-k1); o[f'leg_{s}_01']=l*m*k1*(1-k2); o[f'leg_{s}_02']=l*m*k1*k2
    r=r*ss(.36,.44,z); st=[(.92,.12,'hips','chest'),(1.36,.09,'chest','neck_00'),(1.56,.08,'neck_00','neck_01'),(1.78,.08,'neck_01','neck_02'),(2.0,.08,'neck_02','head')]; cur=r
    for zc,h,lo_,hi_ in st: t=ss(zc-h,zc+h,z); o[lo_]=o.get(lo_,0)+cur*(1-t); cur=cur*t
    o['head']=o.get('head',0)+cur; return o
sk=b.sculpt('skin',f,(-.86,-.44,-.04),(.86,.46,2.56),.0165,15000,True,w=w,dens=.75)
# ---- the face: heavy lids shut, a low nose, a small mouth that can open
def face(x,y,z):
    ax=np.abs(x); d=rb(x,y,z,(0,FY-.052,FZ),(.150,.050,.112),.045); d=smin(d,ell(x,y,z,(0,FY-.014,FZ-.030),(.074,.042,.050)),.030) # a short broad muzzle
    d=smin(d,ell(ax,y,z,(.078,FY-.016,FZ+.026),(.050,.022,.027)),.014); d=smin(d,rc(ax,y,z,(.030,FY+.002,FZ+.050),(.118,FY-.010,FZ+.040),.010,.008),.014); d=smin(d,ell(x,y,z,(0,FY+.026,FZ-.012),(.030,.014,.017)),.010) # lids, brow, nose pad
    d=smax(d,-ell(ax,y,z,(.013,FY+.041,FZ-.013),(.0055,.010,.0045)),.004); d=smax(d,-np.maximum(np.abs(x)-.0022,np.maximum(z-(FZ-.026),FZ-.052-z)+.0-np.maximum(0,y-FY)*.0),.004) if False else d
    zl=FZ-.052+.0035*np.clip(ax/.055,0,1.2)**2; return smax(d,-np.maximum(np.maximum(np.abs(z-zl)-.0026,ax-.050),FY-.030-y),.003)+.0009*noise(x,y,z,60.,3)
def lipw(v): ax=np.abs(v[:,0]); zl=FZ-.052+.0035*np.clip(ax/.055,0,1.2)**2; return ss(.002,-.003,v[:,2]-zl)*np.exp(-(v[:,0]/.066)**4)*ss(FY-.045,FY-.01,v[:,1])
b.sculpt('face',face,(-.17,FY-.12,FZ-.13),(.17,FY+.06,FZ+.13),.0046,4000,w=lambda v:{'jaw':lipw(v),'head':1-lipw(v)},dens=1.8)
rg=np.random.default_rng(18)
for m in(1,-1):
    for k in range(9): u=-1+2*k/8; a=np.array([m*(.078+.046*u),FY+.001+.006*(1-u*u),FZ+.012+.006*u*u-.006*u]); b.spike('lash',a,a+np.array([m*.008*u+m*.004,.012,-.012]),.0016,(0,.002,.003),4,4,w='head',dens=.6)
# ---- antlers: a flat beam that sweeps out and up, teeth like a comb along its outer edge, all of one bone
for s,m in(('R',1),('L',-1)):
    K=path([(m*.205,-.01,2.300),(m*.300,-.005,2.285),(m*.400,.010,2.335),(m*.475,.020,2.470),(m*.505,.010,2.640),(m*.490,-.015,2.830)],30); b.bone(f'antler_{s}',K[0],K[-1],'head'); t=np.linspace(0,1,30); b.tube('antler',K,.040*(1-t)**.62+.004+.012*np.exp(-(t/.07)**2),10,f'antler_{s}',1.1,up=(0,1,0)) ; D_=unit(np.gradient(K,axis=0))
    for i in range(11):
        q=.14+.080*i; j=int(q*29); a=K[j]; n=np.array([D_[j,2]*m,0,-D_[j,0]*m])*1.; n=unit(n*m if (n[0]*m<0) else n); n=unit(n*np.array([1,1,1])); L=(.150*math.sin(min(q*1.35+.25,1.45))**1.0*(1-.62*max(0,q-.45)/.55)); tip=a+n*L+D_[j]*L*.42+np.array([0,.012*math.sin(i*2.1),0]); b.spike('antler',a-n*.012,tip,.034*(1-.50*q)+.003,(D_[j]*.018*1.0),8,7,w=f'antler_{s}',power=.62,dens=1.,flat=.42,up=(0,1,0))
    for i,q in enumerate((.34,.52,.70)): # lichen threads with a drop of dew
        j=int(q*29); a=K[j]+np.array([m*.0,.0,-.02]); L=.20+.07*rg.uniform(); n0=f'dew{i}_{s}'; P=[a,a+[m*.006,.004,-L*.5],a+[0,.0,-L]]; b.chain(n0,P,f'antler_{s}'); b.tube('thread',path(P,9),.0022,4,b.along(n0),.4); b.ball('drop',a+[0,0,-L-.008],.0105,10,7,f'{n0}_01',.8,sq=(1,1,1.35),ax=(0,0,1))
# ---- the diamond, woven of pale fibres
def dia(x,y,z): return smax((np.abs(x)/.100+np.abs(z-.66)/.165-1)*.075,np.abs(y-.300)-.034,.012)+.0012*noise(x,y,z,40.,4)
b.sculpt('diamond',dia,(-.13,.24,.46),(.13,.36,.86),.0055,1100,w=lambda v:{'hips':1.},dens=1.2)
# ---- thatch: rows of flat strands, long on the mantle, short on the crown; every row covers the root of the next
fw=follow(b,sk)
def lay_(n,ok,L,wd,part,bend=.90,rows=5,lift=0.):
    p,nn=onskin(sk,n,rg,ok); lie=np.tile([0,0,-1.],(n,1))+rg.normal(size=(n,3))*[.10,.10,0]; tp=nn[:,2]>.6; r=p*[1,1,0]; lie[tp]=(r/np.maximum(np.linalg.norm(r,axis=1,keepdims=True),.03)+rg.normal(size=(n,3))*.25)[tp]; u=rg.uniform(size=n); tuft(b,part,p-nn*.004,unit(nn+rg.normal(size=nn.shape)*.10+[0,0,lift]),lie,L[0]+(L[1]-L[0])*u,wd[0]+(wd[1]-wd[0])*rg.uniform(size=n),bend=bend,weight=fw,dens=.42,rg=rg,rows=rows)
win=lambda c:1-(np.abs(c[:,0])<.150)*(np.abs(c[:,2]-FZ)<.112)*(c[:,1]>.12); front=lambda c:1-(np.abs(c[:,0])/.16+np.abs(c[:,2]-.74)/.34<1)*(c[:,1]>.15)
lay_(1150,lambda c,n:(c[:,2]>1.42)*win(c)*(1.+.6*(c[:,2]>2.3)),(.12,.19),(.040,.062),'hood',rows=4)
lay_(230,lambda c,n:(c[:,2]>2.28)*win(c),(.10,.17),(.030,.050),'hood',bend=.80,rows=5)
lay_(1500,lambda c,n:front(c)*(c[:,2]>.78)*(c[:,2]<1.47)*(np.abs(n[:,2])<.98),(.17,.27),(.044,.072),'mantle',rows=5,lift=.05)
lay_(560,lambda c,n:(c[:,2]>.44)*(c[:,2]<.86)*front(c)*(np.abs(c[:,0])<.47),(.13,.21),(.038,.060),'robe',rows=4)
lay_(250,lambda c,n:(c[:,2]>.50)*(c[:,2]<.86)*(np.abs(c[:,0])>.46),(.11,.17),(.034,.052),'robe',rows=4)
a=rg.uniform(0,2*pi,330); ex=np.sign(np.cos(a))*np.abs(np.cos(a))**.45*.392; ey=np.sign(np.sin(a))*np.abs(np.sin(a))**.45*.270; q=np.stack([ex,ey,.46+.06*rg.uniform(size=330)],1); nn=unit(np.stack([ex/.39,ey/.27,0*a],1)); J=((a/(2*pi)*8)%8)
def hw(v):
    a=(np.arctan2(v[:,1]/.27,v[:,0]/.39)/(2*pi)*8-.5)%8; i=np.floor(a).astype(int); t=a-i; k=ss(.52,.36,v[:,2]); o={'hips':1-k}
    for j in range(8): o[f'hem{j}']=k*((i==j)*(1-t)+(((i+1)%8)==j)*t)
    return o
tuft(b,'fringe',q,nn,np.tile([0,0,-1.],(330,1))+rg.normal(size=(330,3))*.07,.17+.12*rg.uniform(size=330),.036+.022*rg.uniform(size=330),bend=.93,weight=hw,dens=.45,rg=rg,rows=5)
lay_(170,lambda c,n:(c[:,2]>.40)*(c[:,2]<.53)*(np.abs(c[:,0])>.48),(.060,.12),(.020,.034),'cuff',rows=4); lay_(210,lambda c,n:(c[:,2]>.10)*(c[:,2]<.26)*(np.abs(c[:,0])<.36),(.07,.12),(.024,.038),'cuff',rows=4)
def paint(T):
    P=T.p; x,y,z=P.T; ax=np.abs(x); one=(len(z),3); s,t=T.s,T.t; med=fbm(P,8,5); big=fbm(P,2.6,8); fine=fbm(P,60,7,3); fib=ridged(P*np.array([1,1,.16],F),34,3,3)
    c=mix(np.broadcast_to(hx('2f7a72'),one),hx('55a594'),np.clip(.5+.6*med,0,1)); blue=ss(.92,.72,z+.10*med); c=mix(c,mix(np.broadcast_to(hx('1f4056'),one),hx('35657e'),np.clip(.5+.7*med,0,1)),blue); hand=np.maximum(ss(.50,.44,z+.02*med)*ss(.46,.52,ax),ss(.24,.15,z+.03*med)*(ax<.42)); skin=mix(np.broadcast_to(hx('cdb692'),one),hx('ecdfc4'),np.clip(.5+.7*med,0,1)); wr=ridged(P*np.array([1,1,2.2],F),30,12,3); skin=lay(skin,'9a7a55',ss(.70,.95,wr)*.45); skin=lay(skin,'8a6a48',ss(.35,.31,z)*ss(.5,.55,ax)*.35); c=mix(c,skin,hand); c=lay(c,'5d4630',ss(.03,.0,z)*.6*(ax<.42)); h=.0022*fib*(1-hand)+.0012*wr*hand+.0006*fine; ro=.78-.16*hand+.06*fine; em=0*h; tr=.10+.15*hand
    def strand(p,lo_,mid,hi_,seed,tip=None,alt=None):
        k=mix(np.broadcast_to(hx(lo_),one),hx(mid),np.clip(s*1.5+.35*(t-.5),0,1)); k=mix(k,np.broadcast_to(hx(hi_),one),np.clip(ss(.45,1,s)*(.35+.9*t),0,1)); 
        if alt: k=lay(k,alt,((t*7.13)%1<.20)*.6)
        if tip: k=lay(k,tip,ss(.6,1,s)*((t*3.7)%1>.45)*.8)
        c[p]=k[p]
    p=T.is_('hood'); strand(p,'2c7a70','5fb6a3','b4ead8',1,alt='3f8f86'); p=T.is_('mantle'); strand(p,'2a746c','57ab9a','a4e0cc',2,alt='347f80'); m2=p&True; bl=ss(1.02,.80,z+.16*(t-.5)); c[m2]=mix(c,mix(np.broadcast_to(hx('24506a'),one),hx('4b86a0'),s*.7+.3*t),bl)[m2]
    p=T.is_('robe'); strand(p,'1a3a50','2d5a75','5c93ab',3,alt='24485f'); p=T.is_('fringe'); strand(p,'1c3d53','30617c','6aa2b4',4,tip='c9b48e'); p=T.is_('cuff'); strand(p,'8a6b48','d3bd97','f3e8d0',5,alt='a98a62')
    hair=T.is_('hood')|T.is_('mantle')|T.is_('robe')|T.is_('fringe')|T.is_('cuff'); h=np.where(hair,.0010*ridged(np.stack([t*7+P[:,0]*18,P[:,1]*18,s*1.2],1),2.2,6,3),h); ro=np.where(hair,.66-.12*s,ro); tr=np.where(hair,.35+.45*s,tr)
    f_=T.is_('face'); u=(ax-.078)/.048; v_=(z-FZ-.022)/.028; fc=mix(np.broadcast_to(hx('d6bf9f'),one),hx('efe2ca'),np.clip(.5+.7*med,0,1)); mz=np.exp(-((ax/.070)**2+((z-FZ+.032)/.045)**2)**1.5); fc=lay(fc,'f6ecda',mz*.7); lid=np.exp(-(u*u+v_*v_)); fc=lay(fc,'a98873',lid*.60); ln=np.exp(-((z-FZ-.012-.006*u*u+.006*u)/.0034)**2)*ss(1.08,.92,np.abs(u)); fc=lay(fc,'2c1c19',ln*.95)
    tear=np.exp(-((ax-.050-.20*(FZ+.005-z))/.0065)**2)*ss(FZ+.012,FZ-.005,z)*ss(FZ-.085,FZ-.05,z); fc=lay(fc,'6fa99b',tear*.75); br=np.exp(-((z-FZ-.050+.10*(ax-.03))/.010)**2)*ss(.02,.035,ax)*ss(.13,.11,ax); fc=lay(fc,'8f7355',br*.55); nose=np.exp(-((ax/.030)**2+((z-FZ+.012)/.017)**2)**2)*ss(FY+.010,FY+.022,y); fc=lay(fc,'7d5a50',nose*.85); zl=FZ-.052+.0035*np.clip(ax/.055,0,1.2)**2; fc=lay(fc,'2a1616',np.exp(-((z-zl)/.0036)**2)*ss(.056,.046,ax)*.95); fc=lay(fc,'5f9d8f',ss(.100,.145,np.maximum(ax,np.abs(z-FZ)*1.32)+.012*med)*.75); fr=cell(P,150,4,.9)[0]; fc=lay(fc,'a98560',ss(.28,.10,fr)*(z>FZ-.02)*.40)
    vel=ridged(P*np.array([1,.4,1],F),160,5,2); fc*=(.94+.10*vel)[:,None]; c[f_]=fc[f_]; h=np.where(f_,.0006*vel+.0008*med-.0012*ln,h); ro=np.where(f_,.62-.30*nose,ro); tr=np.where(f_,.35,tr)
    p=T.is_('lash'); c[p]=hx('2a1b18'); ro=np.where(p,.5,ro); p=T.is_('antler'); gr=ridged(P*np.array([1.,1.,.35],F),46,3,3); ac=mix(np.broadcast_to(hx('cbb48c'),one),hx('f3ead6'),np.clip(ss(.26,.50,ax)*.8+.35*med,0,1)); ac=lay(ac,'8c7048',ss(.72,.95,gr)*.5); ac=lay(ac,'6ba48e',ss(.30,.22,ax)*.6); ac=lay(ac,'8fbf9c',ss(.18,.45,fbm(P,18,33))*.35); c[p]=ac[p]; h=np.where(p,.0012*gr+.0004*fine,h); ro=np.where(p,.55,ro); tr=np.where(p,.25,tr)
    p=T.is_('diamond'); we=np.abs(np.sin((x+z*.6)*230))*.5+np.abs(np.sin((x-z*.6)*230))*.5; r_=np.abs(x)/.10+np.abs(z-.66)/.165; dc=mix(np.broadcast_to(hx('d9c69e'),one),hx('fbf3dc'),np.clip(we*.7+.4*med+.2,0,1)); dc=lay(dc,'a98a5c',ss(.80,.95,r_)*.6); dc=lay(dc,'8fd8c8',np.exp(-((r_-.52)/.05)**2)*.55); c[p]=dc[p]; h=np.where(p,.0016*we,h); ro=np.where(p,.6,ro); em=np.where(p,.05+.35*np.exp(-((r_-.52)/.05)**2),em); tr=np.where(p,.3,tr)
    p=T.is_('thread'); c[p]=hx('a8d6b0'); tr=np.where(p,.6,tr); p=T.is_('drop'); c[p]=hx('c8fff0'); ro=np.where(p,.04,ro); em=np.where(p,.75,em); tr=np.where(p,.9,tr); return c,h,ro,em,tr
if __name__=='__main__': run(b,paint,[((3.2,4.6,2.6),(0,0,1.40),36),((.35,1.75,2.25),(0,0,2.22),38),((4.4,.1,1.6),(0,0,1.40),38),((1.1,2.6,1.0),(.05,0,.75),44)],size=2048,ao=.55,angle=62,light=dict(sky=(.5,.6,.62),sky_e=1.0,sun_e=3.8))
