"""The Falling Man, eleven units tall (a hundred and ten metres): a good dark suit, a shirt, a tie, one shoe, and nobody. He has been falling down the Long Drop for as long as there has been anybody to look. Cloth flies up as he goes down. There is a lit lamp in the breast pocket."""
from giantkit import *
b=Beast('falling'); b.bone('root',(0,0,0),(0,0,1.)); b.chain('spine',[(0,0,.2),(0,-.05,1.2),(0,-.08,2.3),(0,0,3.45)],'root')
def ring(c,t,u,rx,ry,k,fold,n=0,ph=0.,sq=2.3):
    a=np.linspace(0,2*pi,k,endpoint=False); w=np.cross(t,u); e=2/sq; r=1+fold*np.cos(a*n+ph)+.35*fold*np.cos(a*(n*2+1)+ph*2); return c+u*(np.sign(np.cos(a))*np.abs(np.cos(a))**e*rx*r)[:,None]+w*(np.sign(np.sin(a))*np.abs(np.sin(a))**e*ry*r)[:,None]
def cloth_limb(part,P,R,w,k=56,N=64,fold=.045,n=7,ph=0.,open_=True,th=.05,asp=.86,cr=.07,dens=1.,up=(1,0,0)):
    """a sleeve or a leg: a skin with a wall, open at the end, with creases where it bends"""
    Q=path(P,N); t=np.linspace(0,1,N); T_,U,W=frames(Q,up); r=np.interp(t,np.linspace(0,1,len(R)),R); bend=np.r_[0,np.linalg.norm(np.diff(T_,axis=0),axis=1)]; bend=ndi.gaussian_filter1d(bend,3); bend/=bend.max()+1e-6; S_=[]
    for i in range(N): cre=1+cr*(.35+bend[i])*np.sin(i*1.15+ph); S_.append(ring(Q[i],T_[i],U[i],r[i]*cre,r[i]*asp*(2-cre),k,fold*(.4+.8*t[i]),n,ph+t[i]*2.6))
    S_=np.array(S_); inn=[]
    if open_:
        for i in range(N-1,int(N*.55),-1): c=S_[i].mean(0); inn.append(c+(S_[i]-c)*(1-th/max(r[i],.1)))
        S_=np.concatenate([S_,np.array(inn)]); tt=np.r_[t,t[N-1:int(N*.55):-1]]
    else: tt=t
    kk=S_.shape[1]; x=np.arange(kk)/kk; X_,Y_=np.meshgrid(x,tt); loft(b,part,S_,w,dens,np.vstack([np.stack([Y_,X_],-1).reshape(-1,2)])) ; return Q
import scipy.ndimage as ndi
# trousers
n0=len(b.parts); LP=[(.52,0,.1),(.74,.10,-1.3),(1.02,.52,-3.0),(1.12,.10,-4.6),(1.22,-.55,-5.75)]; b.chain('leg_R',[(.55,0,.1),(1.02,.52,-3.0),(1.22,-.55,-5.75)],'root'); lw=b.along('leg_R')
Q=cloth_limb('wool',LP,[.80,.78,.66,.60,.60],lw,64,84,.05,6,1.,cr=.06); b.bone('foot_R',(1.22,-.5,-5.7),(1.34,-.05,-7.1),'leg_R_01')
# waist and seat
def seat(x,y,z):
    d=ell(x,y,z,(0,-.02,.15),(1.22,.84,1.15)); return d
n1=len(b.parts); mirror_bones(b); b.mirror(n0); b.sculpt('wool',lambda x,y,z:smin(seat(x,y,z)+.02*np.sin(z*9+x*3)*ss(.2,.8,np.abs(x)),9*np.ones_like(x),.01),(-1.4,-1.1,-1.1),(1.4,1.1,1.4),.045,9000,False,w='root')
# shoe on the right; on the left a sock with a hole in it
R0=turn_to((.09,.33,-1.),(0,1,.3)); 
def shoe(x,y,z):
    d=rc(x,y,z,(0,0,-.15),(0,.10,-.62),.36,.36); d=smin(d,rc(x,y,z,(0,.02,-.60),(.03,1.02,-.86),.38,.34),.16); d=smin(d,ell(x,y,z,(.04,1.12,-.86),(.38,.42,.24)),.12); d=smin(d,rc(x,y,z,(0,-.05,-.86),(.04,1.10,-.92),.35,.36),.10); d=smax(d,-(z+1.05),.03); d=smax(d,-rc(x,y,z,(0,0,.4),(0,.06,-.45),.27,.25),.05); return d
def put_at(p,R,t,s=1.): p['v']=(p['v']*s)@R.T+t; p['n']=p['n']@R.T; return p
RS=rot((1,0,0),-.75)@rot((0,0,1),-.12); st_=A(1.24,-.60,-5.55); p=b.sculpt('leather',lambda x,y,z:shoe(x,y,z)+.006*noise(x,y,z,6,3),(-.6,-.6,-1.12),(.6,1.7,.25),.030,14000,False,w='foot_R',dens=1.2); put_at(p,RS,st_)
def sole(x,y,z): g=np.minimum(rc(x,y,z,(0,0,-1.08),(0,.05,-1.08),.40,.40),smin(rc(x,y,z,(0,.45,-1.06),(.04,1.12,-1.06),.33,.42),9*np.ones_like(x),.01)); return smax(np.abs(z+1.09)-.075,g-.04,.03)
p=b.sculpt('sole',sole,(-.6,-.6,-1.25),(.62,1.75,-.95),.025,5000,False,w='foot_R'); put_at(p,RS,st_); p=b.sculpt('sole',lambda x,y,z:smax(np.abs(z+1.20)-.10,rc(x,y,z,(0,-.02,-1.2),(0,.12,-1.2),.38,.38),.03),(-.5,-.5,-1.35),(.5,.6,-1.05),.025,2500,False,w='foot_R'); put_at(p,RS,st_)
for i in range(5): p=b.tube('lace',path([(-.24,.18+.13*i,-.33-.055*i),(0,.20+.13*i,-.24-.055*i),(.24,.24+.13*i,-.35-.055*i)],12),.030,6,'foot_R',1.); put_at(p,RS,st_)
for s_ in(-1,1):
    lp=path([(0,.70,-.44),(.35*s_,.85,-.30),(.55*s_,1.05,-.42),(.25*s_,.92,-.50),(0,.72,-.46)],24); p=b.tube('lace',lp,.028,6,'foot_R',1.); put_at(p,RS,st_); p=b.tube('lace',path([(0,.72,-.44),(.3*s_,1.0,-.45),(.45*s_,1.35,-.30),(.60*s_,1.6,-.10)],18),.026,6,'foot_R',1.); put_at(p,RS,st_)
def sock(x,y,z): d=rc(x,y,z,(0,0,.5),(0,.06,-.62),.32,.33); d=smin(d,rc(x,y,z,(0,.02,-.72),(.0,.95,-.88),.32,.27),.2); d=smin(d,ell(x,y,z,(0,1.1,-.90),(.30,.34,.19)),.12); d=d+.02*np.sin(y*21+z*13)*ss(-.2,-.5,z)*ss(.4,.0,y); return d
RL=rot((1,0,0),-1.0)@rot((0,0,1),.20); tl=A(-1.24,-.60,-5.60); p=b.sculpt('sock',sock,(-.5,-.6,-1.3),(.5,1.6,.9),.032,9000,False,w='foot_L'); put_at(p,RL,tl)
# jacket: a barrel of cloth, open down the front, standing away from the shirt
k=121; N=70; a=np.linspace(-pi/2+.10,3*pi/2-.10,k); H=np.linspace(0,1,N); zz=3.55-5.1*H; RX=np.interp(H,[0,.06,.16,.34,.55,.72,.88,1],[.55,1.10,1.52,1.56,1.42,1.45,1.62,1.86]); RY=np.interp(H,[0,.06,.16,.34,.55,.72,.88,1],[.50,.70,.86,1.02,.94,.95,1.06,1.20]); fl=np.interp(H,[0,.5,.75,1],[0,.06,.35,1.0]); P=np.zeros((N,k,3))
for i in range(N): f=.035*np.sin(a*9+H[i]*6)*(.3+H[i])+.05*np.sin(a*4+H[i]*9)*H[i]; e=2/2.5; lap=np.exp(-((np.abs(a-pi/2)-pi+.10)/.35)**2); P[i]=np.stack([np.sign(np.cos(a))*np.abs(np.cos(a))**e*RX[i]*(1+f),np.sign(np.sin(a))*np.abs(np.sin(a))**e*RY[i]*(1+f)-.10*lap*(1+1.5*fl[i]),np.full(k,zz[i])+.55*fl[i]*np.sin(a*2+.6)**2*.5+.05*np.sin(a*13)*fl[i]],-1)
jw_ax=b.along('spine')
for j,(ang) in enumerate((-pi/2+.5,-pi/2+1.5,pi/2-.45,pi/2+.45,3*pi/2-1.5,3*pi/2-.5)): i0=int(N*.62); q=int(np.argmin(np.abs(a-ang))); b.chain(f'tail{j}',[tuple(P[int(i0+(N-1-i0)*m/3),q]) for m in range(4)],'spine_00')
TA=np.array([-pi/2+.5,-pi/2+1.5,pi/2-.45,pi/2+.45,3*pi/2-1.5,3*pi/2-.5])
def jw(v,ar,hr):
    o=jw_ax(v); q=ss(.60,.72,hr); o={m:c*(1-q) for m,c in o.items()}; g=np.interp(ar,TA,np.arange(6)); hk=np.clip((hr-.62)/.38,0,.999)*3
    for j in range(6):
        kj=np.clip(1-np.abs(g-j),0,1)
        for m in range(3): o[f'tail{j}_{m:02d}']=kj*np.clip(1-np.abs(hk-.5-m),0,1)*q if 0<m<2 else kj*q*np.where((hk-.5<=0) if m==0 else (hk-.5>=2),1,np.clip(1-np.abs(hk-.5-m),0,1))
    return o
ar=np.broadcast_to(a,(N,k)).ravel(); hr=np.broadcast_to(H[:,None],(N,k)).ravel(); W2=lambda v:jw(v,np.r_[ar,ar],np.r_[hr,hr]); b.sheet('jacket',P,.07,W2,1.1,np.stack(np.broadcast_arrays(((a+pi/2)/(2*pi))[None],H[:,None]),-1))
# lapels, collar, pockets
for s_ in(-1,1):
    v=np.linspace(0,1,26)[:,None]; u=np.linspace(0,1,9)[None]; wd=np.interp(v,[0,.10,.32,.40,.42,1],[.30,.42,.80,.86,.70,.02]); x=s_*(.26+(.10+wd*u)*(1-.0*v)-.12*v); z=3.42-2.65*v+.10*u*np.sin(v*3); y=-np.interp(z,[0.6,1.2,2.2,3.0,3.5],[.99,1.04,1.02,.80,.50])-.18-.06*np.sin(u*pi)+.24*(np.abs(x)-.3)**2*.9; b.sheet('lapel',np.stack([x*np.ones_like(z),y,z],-1),.05,lambda v_:jw_ax(v_),1.2,np.stack(np.broadcast_arrays(u,v),-1))
an=np.linspace(-pi/2+.42,3*pi/2-.42,61)[None]; v=np.linspace(0,1,9)[:,None]; r1=.60+.30*v**.8; b.sheet('lapel',np.stack([r1*1.05*np.cos(an),r1*.86*np.sin(an),3.60+.42*np.sin(np.clip(v*1.15,0,1)*pi*.9)*(.55+.45*np.sin(an))-.30*v**2],-1),.05,'spine_02',1.2,np.stack(np.broadcast_arrays((an+pi/2)/(2*pi),v),-1))
for x,z,w_,h_ in((.78,2.15,.62,.16),(.92,-.25,.80,.26),(-.92,-.25,.80,.26)):
    u=np.linspace(-.5,.5,13)[None]; v=np.linspace(0,1,7)[:,None]; X=x+u*w_; Y=-np.interp(z,[-.6,.4,1.2,2.2,3.0],[1.05,.96,1.02,1.03,.85])*np.sqrt(np.clip(1-(np.abs(X)/1.62)**2.5,.05,1))**.8-.13-.04*v; b.sheet('lapel',np.stack([X*np.ones_like(v),Y,z+.10*u*np.sign(x)-h_*v*np.ones_like(u)],-1),.05,lambda v_:jw_ax(v_),1.2,np.stack(np.broadcast_arrays(u+.5,v),-1))
# the breast pocket is a real one: a pouch you could drive into, with a handkerchief and a lamp in it
u=np.linspace(0,1,33); po=np.stack([.78+.36*np.cos(u*2*pi),-1.24-.17*np.sin(u*2*pi),2.22+0*u],-1); v=np.linspace(0,1,12); PK=np.stack([np.stack([.78+(.36-.05*q*q)*np.cos(u*2*pi),-1.22-(.20*(1-q**3)+.01)*np.sin(u*2*pi)-.02,2.26-.95*q+0*u],-1) for q in v]); b.sheet('lapel',PK,.03,'spine_01',1.2)
for j in range(3): c=.62+.17*j; b.sheet('silk',np.stack([np.stack([c+(uu-.5)*(.26*(1-q)+.03),-1.24+.05*np.sin(uu*7+j)*(1-q),2.05+.62*q*(1.05-.12*j)+0*uu],-1) for q in np.linspace(0,1,10) for uu in [np.linspace(0,1,9)]]),.02,'spine_01',1.4)
b.ball('lamp',(.98,-1.32,2.52),.10,20,12,'spine_01',1.4)
# shirt front, tie flying up over the shoulder, collar with nothing in it
b.sculpt('shirt',lambda x,y,z:smax(ell(x,y,z,(0,.0,1.2),(1.30,.90,2.6))+.015*np.sin(z*11+x*4),z-3.35,.06),(-1.4,-1.05,-1.5),(1.4,1.05,3.5),.055,9000,False,w=lambda v_:jw_ax(v_),dens=.8)
an=np.linspace(-pi/2+.16,3*pi/2-.16,57)[None]; v=np.linspace(0,1,9)[:,None]; r1=.60+.10*v; b.sheet('collar',np.stack([r1*np.cos(an)*1.02,r1*.84*np.sin(an),3.42+.58*np.sin(np.clip(1-v,0,1)*pi/2)*(1-.20*(np.sin(an)<-.6))-.05],-1),.05,'spine_02',1.2,np.stack(np.broadcast_arrays((an+pi/2)/(2*pi),v),-1)); b.tube('dark',path([(0,0,3.9),(0,0,3.3)],6),np.array([.50,.52,.54,.54,.52,.50]),36,'spine_02',.6,flat=np.full(6,.43))
b.ball('tie',(0,-.62,3.42),.20,16,10,'spine_02',1.2,sq=(1,.7,1.05)); TP=[(0,-.66,3.42),(.10,-1.10,3.95),(.30,-1.15,4.9),(.22,-.75,6.0),(.42,-.62,7.0),(.30,-.30,7.9)]; b.chain('tie',TP,'spine_02'); Q=path(TP,48); t=np.linspace(0,1,48); wd=np.interp(t,[0,.1,.85,.94,1],[.12,.20,.42,.44,.01]); b.sheet('tie',Q[:,None]+np.array([1.,.25,0])[None,None]*(np.linspace(-1,1,9)[None,:,None]*wd[:,None,None])+np.array([0,.06,0])[None,None]*np.abs(np.linspace(-1,1,9))[None,:,None],.05,b.along('tie'),1.3)
# sleeves, arms flung wide and up; cuffs; nothing
n0=len(b.parts); AP=[(1.18,0,3.02),(1.75,-.05,3.15),(3.05,-.25,3.75),(3.75,-.45,4.65),(4.20,-.70,5.95)]; b.chain('arm_R',[(1.25,0,3.0),(3.25,-.30,3.95),(4.20,-.70,5.95)],'spine_02'); Q=cloth_limb('wool',AP,[.66,.74,.60,.52,.50],b.along('arm_R'),56,84,.05,6,2.,cr=.07,up=(0,1,0)); e=Q[-1]; d=unit(Q[-1]-Q[-4]); 
CP=np.stack([ring(e+d*(q-.45),d,unit(np.cross(d,A(0,1,0))),r_,r_*.88,40,.01,5) for q,r_ in((0,.40),(.35,.42),(.75,.45),(.78,.43),(.40,.38),(.02,.34))]); loft(b,'shirt',CP,'arm_R_01',1.2); b.ball('stud',e+d*.1+unit(np.cross(d,A(1,0,0)))*.44,.07,14,8,'arm_R_01',1.2); [b.ball('stud',Q[-6-3*j]+unit(np.cross(d,A(1,0,0)))*.50,.065,12,8,'arm_R_01',1.) for j in range(3)]; mirror_bones(b); b.mirror(n0)
for z in(1.05,.25): b.ball('stud',(.10,-1.19,z),.11,18,10,'spine_00' if z<1 else 'spine_01',1.3,sq=(1,.5,1),ax=(0,1,0))
# the hat keeps up as best it can
b.bone('hat',(.35,.2,6.4),(.45,.25,7.4),'root'); hr_=rot((1,.4,0),.42); prof=[(0,1.12),(.55,1.10),(.80,1.02),(.92,.80),(.94,.40),(.99,.10),(1.30,.02),(1.72,.10),(1.76,.16),(1.70,.17),(1.28,.10),(.94,.12),(.88,.40),(.84,.78),(0,1.0)]; an=np.linspace(0,2*pi,73); HP=np.stack([np.stack([r_*np.cos(an)*(1+.05*np.cos(2*an)),r_*.86*np.sin(an),z_-.30*np.exp(-((r_*np.cos(an))/.32)**2)*(z_>.6)*(r_<.93)+.10*np.cos(2*an)*(r_>1.2)*(r_-1.2)*2+0*an],-1) for r_,z_ in prof]); HP=HP@hr_.T+A(.35,.2,6.3); b.sheet('felt',HP,.02,'hat',1.1); an=np.linspace(0,2*pi,49); b.sheet('band',(np.stack([np.stack([r_*np.cos(an)*(1+.05*np.cos(2*an)),r_*.86*np.sin(an),z_+0*an],-1) for r_,z_ in((.99,.12),(.98,.36))])@hr_.T)+A(.35,.2,6.3),.02,'hat',1.2)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.5,3); med=fbm(P,1.6,5); fine=fbm(P,9,7,4); em=np.zeros(len(P),F); tr=np.zeros(len(P),F); u=np.where(T.is_('jacket')|T.is_('lapel'),P[:,0],np.arctan2(P[:,1],P[:,0])*.8); her=np.sign(np.sin(P[:,2]*36)); wv=np.sin((P[:,0]+her*P[:,2]*.9)*90)
    c=mix(np.broadcast_to(hx('23262f'),(len(P),3)),hx('3b404d'),np.clip(.45+.7*big+.3*fine,0,1)); st=np.abs(((u*4.2)%1)-.5); c=lay(c,'8d8a80',ss(.035,.012,st)*.55); c*=(.92+.10*wv)[:,None]; c=lay(c,'6b6250',ss(.15,.7,med+.3*big)*.35); h=.004*fine+.0025*wv+.010*ridged(P,1.2,9,3); ro=.82+0*h
    q=T.is_('lapel'); e=np.minimum(np.minimum(s,1-s),np.minimum(t,1-t)); c=np.where(q[:,None],lay(c,'5a6072',.45),c); c[q]=lay(c,'101218',ss(.06,.02,np.abs(e-.09))*.8)[q]; ro=np.where(q,.5,ro); q=T.is_('shirt')|T.is_('collar'); sc,sh,sr=clothpaint(T,'e9e4d6','b9b09b',1.,21,70,'8a7c5e',uv=False); sc=lay(sc,'7f97b8',(np.abs(((P[:,0]*7)%1)-.5)<.07)*T.is_('shirt')*.6); c[q]=sc[q]; h=np.where(q,sh,h); tr=np.where(q,.3,tr)
    q=T.is_('tie'); a=P[:,0]*.7+P[:,2]; tc=mix(np.broadcast_to(hx('8a1622'),c.shape),hx('5a0c16'),np.clip(.4+med,0,1)); tc=lay(tc,'e0b84a',ss(.10,.06,np.abs(((a*2.2)%1)-.5))*.9); c[q]=tc[q]; ro=np.where(q,.42,ro); q=T.is_('silk'); c[q]=mix(np.broadcast_to(hx('e8dcc0'),c.shape),hx('b84030'),ss(.8,.95,t))[q]; tr=np.where(q,.6,tr)
    q=T.is_('leather'); lc,lh,lr=skinpaint(T,'241510','0e0806','5a3524',.9,31,.7,.6); k_=np.sin(P[:,1]*0+P[:,2]*22)*ss(.2,.6,med+.4); lc=lay(lc,'8a7a66',ss(.3,.7,fbm(P,2.2,33))*.35); c[q]=lc[q]; h=np.where(q,lh*.5+.004*k_,h); ro=np.where(q,.22+.3*ss(.2,.6,med),ro); q=T.is_('sole'); c[q]=mix(np.broadcast_to(hx('6a4a30'),c.shape),hx('9a7a54'),np.clip(.5+fine,0,1))[q]; ro=np.where(q,.7,ro); q=T.is_('lace'); c[q]=hx('4a3a2c')*(.8+.3*np.sin(s[q]*300))[:,None]
    q=T.is_('sock'); kn=np.sin(P[:,0]*60)*np.sin(P[:,2]*60+P[:,1]*60); oc=mix(np.broadcast_to(hx('7a2430'),c.shape),hx('4a1520'),np.clip(.5+med,0,1)); oc=lay(oc,'d8b04a',(np.abs(((P[:,2]*1.6+P[:,1]*.9)%1)-.5)<.08)*.8); c[q]=oc[q]; h=np.where(q,.008*kn,h); ro=np.where(q,.95,ro)
    q=T.is_('felt'); c[q]=mix(np.broadcast_to(hx('2c2a2c'),c.shape),hx('4a464a'),np.clip(.4+big+.5*fine,0,1))[q]; ro=np.where(q,.95,ro); q=T.is_('band'); c[q]=hx('6a1622'); q=T.is_('dark'); c[q]=hx('020203'); q=T.is_('stud'); c[q]=mix(np.broadcast_to(hx('1a1614'),c.shape),hx('5a4a3a'),ss(.3,.6,np.sin(P[:,0]*30)*.5+.5))[q]; ro=np.where(q,.2,ro); q=T.is_('lamp'); c[q]=hx('ffd890'); em=np.where(q,1.,em)
    wd=ss(.35,.8,fbm(P,.8,41)+.4*med)*ss(.0,.5,T.n[:,2]*-1+.4)*T.is_('wool'); c=lay(c,'4f5f34',wd*.5); return c,h,ro,em,tr
run(b,paint,[((7,-19,5),(0,0,.4),40),((3.2,-5.6,4.2),(.3,-.4,2.6),36),((-9,12,-9),(0,0,0),40),((3.6,2.2,-9.2),(.2,-.3,-6.2),34)],ao=2.)
