"""Coil Sentinel of Vespera. Seven skittles strung on one dark cord, each smaller than the last, and the last ones end in a hook that holds on to any rough rock. It hangs about a pillar like an ornament and watches with one long eye. Two feelers slide out of the cheeks and taste the draught; many short hooked legs carry it up a wall."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from kerakit import *
b=Beast('coilsentinel'); rg=np.random.default_rng(464)
# along +Y, belly down; the game bends the chain
L=[(.0,.30,.62),(.0,-.02,.60),(.0,-.38,.56),(.0,-.78,.52),(.0,-1.20,.48),(.0,-1.62,.44),(.0,-2.02,.41),(.0,-2.40,.38),(.0,-2.74,.36),(.0,-3.04,.34),(.0,-3.30,.32),(.0,-3.52,.33)]; R=[.0,.175,.225,.240,.232,.215,.190,.165,.138,.112,.088,.060]
b.bone('root',L[3],L[2]); b.chain('spine',[L[3],L[2],L[1],L[0]],'root'); b.chain('tail',L[3:],'root'); b.bone('head',L[0],(0,.80,.68),'spine_02')
NM=['spine_02','spine_01','spine_00']+[f'tail_{i:02d}' for i in range(8)]
Q=path(L+[(0,-3.64,.42),(0,-3.60,.54)],90); t=np.linspace(0,1,90)
def wt(v): # which bones a point follows, by its place along the body
    y=v[:,1]; ys=np.array([q[1] for q in L]); W={}
    names=['spine_02','spine_01','spine_00']+[f'tail_{i:02d}' for i in range(8)]; mid=[(ys[i]+ys[i+1])/2 for i in range(11)]; o=np.zeros((len(y),11)); 
    for i in range(11):
        hi=mid[i-1] if i else 9; lo=mid[i+1] if i<10 else -9; o[:,i]=np.where(y>=mid[i],np.clip((hi-y)/max(1e-3,hi-mid[i]),0,1) if i else 1.,np.clip((y-lo)/max(1e-3,mid[i]-lo),0,1) if i<10 else 1.)
    o/=o.sum(1,keepdims=True)+1e-9; return {n:o[:,i] for i,n in enumerate(names)}
for s in range(5): a=s/5*2*pi+t*11; rr=.055*(1-.55*t)+.012; T_=unit(np.gradient(Q,axis=0)); U=np.tile([1.,0,0],(90,1)); W=np.cross(T_,U); b.tube('cord',Q+U*(np.cos(a)*rr)[:,None]+W*(np.sin(a)*rr)[:,None],rr*1.05,7,wt,1.)
SK=[]
for i in range(1,12): # a skittle: belly forward, neck behind, the next one's belly over it
    c=np.array(L[i]); d=unit(np.array(L[i-1])-np.array(L[min(i+1,11)])); r=R[i]; pit=math.atan2(d[2],d[1])
    def f(x,y,z,c=c,r=r,pit=pit,i=i):
        X,Y,Z=turned(x,y,z,c,rx=pit); d_=ell(X,np.where(Y>0,Y/.92,Y/1.35),Z,(0,0,0),(r*1.02,r*.98,r)); d_=smin(d_,rc(X,Y,Z,(0,-r*.7,0),(0,-r*1.75,0),r*.62,r*.40),r*.32); d_=smax(d_,Y-r*.80,r*.12); d_=smax(d_,-ell(X,Y,Z,(0,r*1.02,0),(r*.74,r*.50,r*.74)),r*.10)
        d_=smin(d_,np.maximum(rc(X,Y,Z,(0,-.55*r,r*.72),(0,.35*r,r*.86),r*.10,r*.20),-Z),r*.18); return smax(d_,-(Y+r*1.72),r*.1)+r*.05*noise(x,y,z,2.2/r*.5,3+i)+r*.018*noise(x,y,z,6./r*.5,5)
    SK.append(f); m=r*2.15; b.sculpt('shell',f,tuple(c-[r*1.4,m,r*1.45]),tuple(c+[r*1.4,m*.8,r*1.5]),max(.0088,r*.085),2100 if i<8 else 1100,False,w=NM[i-1],dens=1.15)
    for m_ in(1,-1): # a pair of hooked legs from under each
        if i in(1,11): continue
        A=np.array([m_*r*.72,c[1]-.02,c[2]-r*.45]); l=.16+.75*r; K=[A,A+[m_*l*.72,.04,l*.30],A+[m_*l*1.18,.02,-l*.30],[A[0]+m_*l*1.02,A[1]-.01,.055]]; Q2=path(K,18); t2=np.linspace(0,1,18); b.bone(f'hook{i:02d}_{"R" if m_>0 else "L"}',K[0],K[2],NM[i-1]); hn=f'hook{i:02d}_{"R" if m_>0 else "L"}'
        for k in range(3): a=k/3*2*pi+t2*9; o=.012*(1-.5*t2); b.tube('cord',Q2+np.stack([0*a,np.cos(a)*o,np.sin(a)*o],1),.017*(1-.45*t2),6,hn,.8)
        for k in(-1,1): e=Q2[-1]; b.spike('claw',e+[0,0,.012],e+[m_*.045,k*.035,-.052],.013,(m_*.03,0,.02),6,6,w=hn,power=.7)
# the head: a wedge, a hood over it, one long eye across the front that ends higher on one side
HD=lambda x,y,z:smin(ell(x,y,z,(0,.44,.655),(.150,.215,.145)),rc(x,y,z,(0,.30,.63),(0,.64,.625),.125,.066),.07)+.006*noise(x,y,z,6.,7)+.002*noise(x,y,z,19.,9)
EA=np.linspace(-1.22,1.05,15); EZ=.672+.040*(EA+.1)/1.1+.010*np.cos(EA*5); ER_=girth(HD,EA,EZ,(0,.50)); EP=np.stack([np.sin(EA)*(ER_-.002),.50+np.cos(EA)*(ER_-.002),EZ],1)
EW=.0125*(.30+.70*np.sin(np.linspace(.12,.93,15)*pi)**.6)
def hd(x,y,z):
    d=HD(x,y,z); sl=np.minimum.reduce([rc(x,y,z,tuple(EP[i]),tuple(EP[i+1]),EW[i],EW[i+1]) for i in range(14)]); d=smin(d,np.maximum(sl-.012,d-.007),.02); d=smax(d,-(sl),.006)
    ax=np.abs(x); d=smax(d,-(np.sqrt((ax-.128)**2+(y-.50)**2+(z-.60)**2)-.030),.012); return smax(d,-(np.abs(z-.592-.012*np.sin(y*34)-.25*(y-.56)**2)-.0042*np.clip((y-.40)/.08,0,1)+.02*np.clip(.42-y,0,1)*10),.005) # the line where it opens
b.sculpt('head',hd,(-.22,.16,.46),(.22,.76,.86),.0082,9000,False,w='head',dens=1.5)
EC=np.array([0,.50,0]); EI=EP-unit((EP-EC)*[1,1,0])*.010; b.tube('eye',EI,EW*.84,9,'head',2.2)
for s,m in(('R',1),('L',-1)):
    for k in range(4): # hood plates: rooted in the skull, lifting away over the neck
        a0=(.16+.52*k); y0=.545-.035*k; ll=.36-.045*k; v=np.linspace(0,1,13)[:,None]; u=np.linspace(-1,1,11)[None]; V_=np.broadcast_to(v,(13,11)); aa=m*(a0+.30*u*(1-.15*k)*np.where(v<.35,.55+.45*np.sin(np.clip(v/.35,0,1)*pi/2),np.clip(1-((v-.35)/.65).clip(0)**1.7,0,1))*(1+.05*np.sin(v*17+k)*(np.abs(u)>.7))); yy=y0-ll*v+.012*np.sin(u*6+k)*v; yq=np.maximum(yy,.30); lo_=np.zeros((13,11)); hi_=np.full((13,11),.40)
        for _ in range(22): mi=(lo_+hi_)/2; q_=HD((np.sin(aa)*mi).astype(F),yq.astype(F),(.655+np.cos(aa)*mi).astype(F))<0; lo_=np.where(q_,mi,lo_); hi_=np.where(q_,hi_,mi)
        o=lo_+.004+.016*(1-np.abs(u))*np.sin(np.clip(v*1.6,0,1)*pi/2)+.105*V_**1.8-.012*(1-V_)**6; P=np.stack([np.sin(aa)*o,yy,.655+np.cos(aa)*o],-1); b.sheet('hood',P,.015*(1-.7*np.abs(u))*(1-.6*v),'head',1.2,np.stack(np.broadcast_arrays(np.abs(u),v),-1))
    K=[(m*.118,.49,.60),(m*.20,.70,.64),(m*.24,.93,.70),(m*.20,1.16,.70),(m*.13,1.36,.62)]; b.chain(f'feel_{s}',K,'head'); q=path(K,40); t3=np.linspace(0,1,40); b.tube('feel',q,(.0165*(1-t3)**.7+.0035)*(1+.22*np.abs(np.sin(t3*60))),8,b.along(f'feel_{s}'),1.2)
    for k in range(26): i=6+k; d=unit(np.array([m*.6*(-1)**k,.25,.55*math.cos(k*1.9)])); b.spike('hair',q[i],q[i]+d*.032,.0018,(0,0,0),3,3,w=b.along(f'feel_{s}'),dens=.6)
    b.spike('claw',np.array([m*.045,.665,.60]),np.array([m*.020,.735,.545]),.017,(0,.02,0),8,7,w='head',power=.7)
for k in range(3): a=(k-1)*.9; e=Q[-3]; b.spike('claw',e,e+np.array([math.sin(a)*.10,.05,.06+.05*math.cos(a)]),.022,(0,-.03,.02),8,7,w='tail_07',power=.7)
def paint(T):
    P=T.p; x,y,z=P.T; an=np.arctan2(x,z-.5); one=(len(z),3); sg=np.interp(-y,[-q[1] for q in L],np.arange(12)); fr=np.abs(sg-np.round(sg)); n_=np.round(sg)
    A=list(shell(T,464,1.7,[ss(.23,.27,fr+.05*noise(np.sin(an)*2,np.cos(an)*2,y*3,1.6,3))*ss(.42,.36,fr)*(noise(n_,0*n_,0*n_,1.3,5)>-.15)],[],.34,.45,(.1,1.),rings=y*1.3))
    # two dark marks on the back of every bead, like a warning
    sf=sg-np.round(sg); ia=np.interp(-y,[-q[1] for q in L],[q[2] for q in L]); a2=np.arctan2(x,z-ia); mk=1-np.sqrt(((np.abs(a2)-.55-.5*sf)/.34)**2+((sf+.03)/(.23-.10*np.sign(np.abs(a2)-.55)*0))**2); mk=mk+.30*fbm(P,15,6)+.10*fbm(P,45,7); A[0]=lay(A[0],'3d0c14',ss(.16,.34,mk)*.88); A[0]=lay(A[0],'8e2a22',ss(.02,.16,mk)*ss(.34,.18,mk)*.55)
    H=shell(T,467,2.4,[ss(.655,.60,z+.02*fbm(P,20,3))*ss(.38,.46,y)*.9],[],.30,.2,(.3,1.2),rings=y*1.6); A=put5(T,'head',A,H); Hd=list(shell(T,469,2.2,[ss(.72,.95,T.t+.08*fbm(P,25,5))],[],.12,.25,(.3,1.4),rings=T.t*.5)); A=put5(T,'hood',A,Hd)
    A=put5(T,'cord',A,cordpaint(T,470,2.2)); F_=list(cordpaint(T,471,2.6,'5a1c1a','240a0c','b0563a')); rg_=np.abs(np.sin(T.s*60)); F_[0]=lay(F_[0],'1a0708',(1-rg_)*.6); F_[3]=.5*ss(.86,1.,T.s); F_[0]=lay(F_[0],'ff9a3c',ss(.88,1.,T.s)); A=put5(T,'feel',A,F_)
    cl=list(shell(T,472,4.,[],[],0.,.2,(0,1.),rings=T.s*.2)); cl[0]=lay(cl[0],'2a1210',ss(.35,.95,T.s)*.9); cl[2]=cl[2]*0+.25; A=put5(T,'claw',A,cl); m=T.is_('hair'); A[0][m]=hx('8a4a30'); A[1][m]=0; A[3][m]=0
    m=T.is_('eye'); ea=np.arctan2(x,y-.50); co=np.exp(-((ea-.38)/.085)**2); ha=np.exp(-((ea-.38)/.34)**2); q=mix(np.broadcast_to(hx('140504'),one),hx('8a2c0a'),ha*.8); q=lay(q,'ff9a2c',np.clip(ha*.35+co,0,1)); q=lay(q,'fff0c0',co**4); A[0][m]=q[m]; A[1][m]=0; A[2][m]=.06; A[3][m]=np.clip(.05+.30*ha+.75*co,0,1)[m]; A[4][m]=.5; return A
if __name__=='__main__': run(b,paint,[((2.9,1.9,1.7),(0,-1.25,.42),30),((.62,1.55,.98),(0,.45,.66),38),((-2.6,-3.6,1.5),(0,-1.5,.42),33),((1.5,-.4,1.15),(0,-.7,.5),36)],size=2048,ao=.3,angle=60,light=dict(sky=(.35,.10,.07),sky_e=.9,sun=(-.45,.55,.7),sun_e=4.5,name='kr'))
