"""The giants of Verdantis. Plants, all of them, though some do not look it: split-horn trees with their seed pods ajar, thorned spires, ribbed shells, window-leaved trees, root arches, a fallen tower one can walk through, organ reeds, bells of light; and wet rock.
Each in three grades (0 near, 1 middle, 2 far) and a plain body to bump into (c). Corner colours: hollow light; how much it sways (for the horns: how far it opens and shuts, .5 is still); light that comes through or out. verdgiants.py [look [names]]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(HERE,'lyragiants.py')).read(); fl=open(os.path.join(HERE,'lyraflora.py')).read()
TX={'VDHORN':'vdhorn','VDTHROAT':'card_vdleaf','VDBARK':'vdbark','VDSHELL':'vdshell','VDLEAF':'card_vdleaf','VDGLASS':'card_vdglass','VDROCK':'g_vd_rock','VDFRUIT':'vdfruit'}
H_=src.split("CU=lambda")[0].replace("MATS=['LYBARK','LYSTALK','LYCAP','LYLACE','LYROCK','LYGEM']","MATS=list(TX)").replace("f={'LYBARK':'lybark','LYSTALK':'lystalk','LYCAP':'lycap','LYLACE':'card_lylace','LYROCK':'g_ly_rock','LYGEM':''}[m]","f=TX[m]").replace("if m=='LYLACE'","if m in('VDLEAF','VDGLASS')").replace("if m=='LYROCK'","if m=='VDROCK'").replace("th.operation='GREATER_THAN'; th.inputs[1].default_value=.42","th.operation='GREATER_THAN' if m=='VDLEAF' else 'ADD'; th.inputs[1].default_value=.42 if m=='VDLEAF' else 0."); assert 'LYLACE' not in H_; exec(H_)
exec("LU=lambda"+fl.split("LU=lambda")[1].split("def feather(")[0].replace("LYLEAF","VDLEAF"))
nz=lambda x,y,z,f,s:noise(np.asarray(x,F),np.asarray(y,F),np.asarray(z,F),f,s)
def spike(K,p,d,L,r,q=0,glow=.4,sway=0.,bend=0.):
    p=np.asarray(p,float); d=unit(np.asarray(d,float)); n=3 if q==0 else 2; t=np.linspace(0,1,n); C=p+d*L*t[:,None]+Zu*bend*L*(t*t)[:,None]; m={0:5,1:4,2:3}[q]; th=np.linspace(0,2*pi,m+1); e=unit(np.cross(d,[.31,.2,.93])); b=np.cross(d,e); R=r*(1-t)**.9+r*.03; P=C[:,None]+R[:,None,None]*(e*np.cos(th)[None,:,None]+b*np.sin(th)[None,:,None]); K.grid('VDLEAF',P,LU(6,np.broadcast_to(th/2/pi,(n,m+1)),np.broadcast_to(t[:,None],(n,m+1))),sway,glow,wrap=True)
def tuft(K,q,c,d,L,n,spread,r,wide=1.5,soft=None,sw=(.0,.35),glow=.45,col=0):
    """a rosette of jagged blades standing on c, facing d"""
    d=unit(np.asarray(d,float)); e=unit(np.cross(d,[.23,.17,.95])); b=np.cross(d,e); g=[(5,3),(3,2),(2,2)][q]
    for i in range(n):
        a=i*2.4+r.uniform(0,.5); k=spread*math.sqrt((i+.4)/n); o=e*math.cos(a)+b*math.sin(a); l=L*r.uniform(.72,1.15)*(1.12-.32*k/max(spread,.01)); leaf(K,c+o*L*.05,unit(d+o*k),unit(d*.8-o*.6),l,l*.25*wide*r.uniform(.85,1.2),col,g,r.uniform(-.55,.15) if col==0 else r.uniform(.4,1.),.16,glow,r.normal(0,.25),sw=r.uniform(*sw),soft=soft)
def horn(K,q,p,d,up,L,R,gape,curl,seed,part=(1,1)):
    """a split horn: two valves of one seed pod, hinged at p, pointing along d. curl: how much the far end turns up"""
    r=np.random.default_rng(seed); p=np.asarray(p,float); d=unit(np.asarray(d,float)); up=unit(np.asarray(up,float)-d*np.dot(up,d)); s_=np.cross(d,up); nt,nf=[(46,17),(19,9),(6,5)][q]; t=np.linspace(0,1,nt)
    for side in(1,-1):
        if not part[0 if side>0 else 1]: continue
        l=L*(1. if side>0 else .93)*r.uniform(.95,1.05); g=gape*.5*side; cu=curl*(1. if side>0 else 1.)+(.10*side); an=g+cu*t**1.6; dr=d*np.cos(an)[:,None]+up*np.sin(an)[:,None]; C=p+np.concatenate([[[0,0,0]],np.cumsum((dr[1:]+dr[:-1])*.5*l/(nt-1),0)]); T=unit(np.gradient(C,axis=0)); O=unit(up*side-T*np.sum(up*side*T,1)[:,None]); w=R*(1.-.54*t**1.15)*np.sqrt(np.clip(1-t**7,0,1))*(1+.10*np.sin(t*7+seed)); w[-1]=max(w[-1],.02*R); h=w*(.80 if side>0 else .66); C=C-O*(h*.10)[:,None]
        ph=np.linspace(-pi/2,pi/2,nf); ca,sa=np.cos(ph),np.sin(ph); f=np.ones((nt,nf))
        if q==0:
            for k,(a0,a) in enumerate(((0,.17),(.62,.12),(-.62,.12),(1.1,.07),(-1.1,.07))): f+=a*np.exp(-((ph[None]-a0)/.16)**2)*(np.abs(((t*17+k*.5)%1)-.5)*2)[:,None]**.8*np.clip(1.15-t,0,1)[:,None]*(1 if side>0 else .7)
        P=C[:,None]+s_*(w[:,None]*sa*f)[...,None]+O[:,None]*(h[:,None]*ca*f)[...,None]; ti=max(1,round(R*1.6/1.5)); uv=np.stack([np.broadcast_to((ph/pi+.5)*ti*.95,(nt,nf)),np.broadcast_to((t*l/(R*1.6)*ti*.5)[:,None],(nt,nf))],-1); fx=np.broadcast_to((.5+.5*side*t**1.25)[:,None],(nt,nf)); K.grid('VDHORN',P,uv,fx,.35,flip=side<0,soft=None)
        ni=[7,4,3][q]; pi_=np.linspace(-pi/2,pi/2,ni); lip=C[:,None]+s_*(w[:,None]*np.sin(pi_)*.985)[...,None]+O[:,None]*(h[:,None]*np.cos(pi_)*(.46 if q<2 else .2))[...,None]; K.grid('VDTHROAT',lip,LU(4,np.broadcast_to(pi_/pi+.5,(nt,ni)),np.broadcast_to((.98-.95*t**.6)[:,None],(nt,ni))),fx[:,:1]*np.ones((1,ni)),1.,flip=side>0)
        if q<2: # pale teeth along both rims
            m=[42,26][q]; tt=np.linspace(.03,.80,m); 
            for z in(1,-1):
                b=np.stack([np.interp(tt,t,(C+s_*(w*z*.99)[:,None])[:,j]) for j in range(3)],1); o=np.stack([np.interp(tt,t,O[:,j]) for j in range(3)],1); hh=np.interp(tt,t,w)*np.where(np.arange(m)%2,.30,.02)*(1.1-tt); K.grid('VDTHROAT',np.stack([b,b-o*hh[:,None]+s_*z*hh[:,None]*.25],0),LU(7,np.full((2,m),.25+.125),np.stack([np.full(m,.5),np.full(m,.98)])),np.broadcast_to(np.interp(tt,t,fx[:,0]),(2,m)),.9,flip=z>0)
def lump(K,q,c,R,h,seed,mat='VDBARK',lo=-.9,tile=2.4,amp=.10):
    """a lumpy dome"""
    a,b=[(26,14),(12,6),(7,4)][q]; th=np.linspace(0,2*pi,a+1); v=np.linspace(lo,pi/2,b); P=np.stack([np.cos(v)[:,None]*np.cos(th),np.cos(v)[:,None]*np.sin(th),np.broadcast_to(np.sin(v)[:,None],(b,a+1))],-1); n_=1+amp*nz(P[...,0].ravel(),P[...,1].ravel(),P[...,2].ravel(),2.1,seed).reshape(b,a+1) if q<2 else 1.; P=np.asarray(c,float)+P*[R,R,h]*np.asarray(n_)[...,None] if q<2 else np.asarray(c,float)+P*[R,R,h]; K.grid(mat,P,np.stack([np.broadcast_to(th/2/pi*max(1,round(2*pi*R/tile)),(b,a+1)),np.broadcast_to((v*h/tile)[:,None],(b,a+1))],-1),0.,0.,wrap=True)
def trunk(K,q,seed,H,r0,r1,lean,bend=.0,nb=6,fl_=1.25,tile=2.2,rows=None,neck=0.):
    r=np.random.default_rng(seed); ph=r.uniform(0,6); n=rows or {0:28,1:8,2:4}[q]; z=np.linspace(0,1,n)**1.25*H; z[0]=-1.4; t=np.clip(z/H,0,1); az=seed*1.7; C=np.stack([math.cos(az)*(lean*t*t+bend*np.sin(t*pi)),math.sin(az)*(lean*t*t+bend*np.sin(t*pi)),z],1)
    def rf(i,th): h=max(z[i],0); base=r0+(r1-r0)*t[i]**.7+neck*max(0,(t[i]-.72)/.28)**2; f=1+fl_*math.exp(-h/(.055*H+.25))*np.abs(np.cos(th*nb/2+ph))**2.6+.30*math.exp(-h/(.2*H))*np.abs(np.cos(th*nb/2+ph))**1.5; return base*(f+((.06*np.abs(np.sin(th*nb*.5+t[i]*2.4+ph))+.035*np.sin(th*11+t[i]*6)) if q==0 else 0.))
    K.tube('VDBARK',C,rf,{0:34,1:9,2:5}[q],tile=tile); return C,rf
def body(K,q,c,rt,Rc,hc,seed,tile=2.4):
    """the head of a split-horn tree: it opens out of the trunk like a goblet and closes in a low dome"""
    pr=np.array([(rt*.96,-.72*hc),(rt*1.06,-.55*hc),(.40*Rc+rt*.25,-.38*hc),(.60*Rc,-.20*hc),(.76*Rc,.0),(.80*Rc,.18*hc),(.74*Rc,.38*hc),(.57*Rc,.56*hc),(.32*Rc,.68*hc),(.02,.73*hc)]); m,a=[(24,30),(9,12),(5,7)][q]; u=np.linspace(0,1,m); k=np.linspace(0,1,len(pr)); from scipy.interpolate import CubicSpline as CS; r_=np.maximum(CS(k,pr[:,0])(u),.02); z=CS(k,pr[:,1])(u); th=np.linspace(0,2*pi,a+1); f=1+(.10*nz((r_[:,None]*np.cos(th)).ravel()/Rc,(r_[:,None]*np.sin(th)).ravel()/Rc,np.repeat(z/Rc,a+1),2.4,seed).reshape(m,a+1)+(.045*np.abs(np.sin(th*7+u[:,None]*3)) if q==0 else 0))*np.clip(u*6,0,1)[:,None]; P=np.asarray(c,float)+np.stack([r_[:,None]*f*np.cos(th),r_[:,None]*f*np.sin(th),z[:,None]+0*th],-1); L=np.concatenate([[0],np.cumsum(np.hypot(np.diff(r_),np.diff(z)))]); K.grid('VDBARK',P,np.stack([np.broadcast_to(th/2/pi*max(1,round(2*pi*.6*Rc/tile)),(m,a+1)),np.broadcast_to((L/tile)[:,None],(m,a+1))],-1),0.,0.,wrap=True)
def splithorn(K,q,seed,H,Rc,hc,arms,nt,lean,skirt=1,thorns=10):
    """H: height of the crown's foot; Rc: its half width; hc: its height; arms: (azimuth, height under the crown in crown heights, elevation, length and thickness in crown widths, gape, curl)"""
    r=np.random.default_rng(seed); r1=.25*Rc+.03*H; C,_=trunk(K,q,seed,H,r1*1.25,r1,lean,lean*.3,6,1.0); top=C[-1]; c=top+Zu*hc*.60; body(K,q,c,r1,Rc,hc,seed); so=(c-Zu*hc*.5,.55); 
    n=[nt,max(24,nt*11//20),max(12,nt//6)][q]
    for i in range(n): # the crown: rosettes from the top down to its rim, the lowest hang out over the neck
        u=(i+.5)/n; b=math.acos(max(-1,1-u*1.24)); a=i*2.4+r.normal(0,.14); o=A2(a); d=unit(o*math.sin(b)/Rc+Zu*math.cos(b)/hc); p=c+Zu*hc*.10+o*math.sin(b)*Rc*.74+Zu*math.cos(b)*hc*.60; L=Rc*r.uniform(.26,.52)*(1.18-.30*u); tuft(K,q,p,unit(d+Zu*(.55-.25*u)),L,[7,4,2][q],.95,r,[1.7,2.4,4.4][q],so,(.02,.30),.45)
    for (a,h,el,L,R,g,cu) in arms:
        L*=Rc; R*=Rc*1.52; o=A2(a); d=unit(o*math.cos(el)+Zu*math.sin(el)); z0=c-Zu*hc*h; p=z0+o*(.40*Rc); m=[8,4,3][q]; C2=bez(z0+Zu*-.10*hc,p+d*R*.12,z0+o*.22*Rc+Zu*-.02*hc,m)
        K.tube('VDHORN',C2,lambda i_,th,R=R,m=m:R*(1.22-.18*i_/(m-1))*(1+(.05*np.cos(th*9+i_) if q==0 else 0)),[20,11,5][q],tile=R*1.5,sway=.5,glow=.35); horn(K,q,p,d,Zu,L,R,g,cu,seed*13+int(a*100))
        if q==0: # a ruff of small blades where the pod sits
            for j in range(9): aa=j*.698; e=unit(np.cross(d,Zu)); b=np.cross(d,e); w=e*math.cos(aa)+b*math.sin(aa); tuft(K,1,p-d*R*.35+w*R*1.0,unit(w+d*.35),R*r.uniform(.7,1.2),2,.4,r,2.0,None,(.0,.1))
    if skirt:
        m=[30,13,5][q]; rb=r1*1.95
        for i in range(m): a=i*2.4; o=A2(a); tuft(K,q,o*rb*r.uniform(.85,1.45),unit(o*r.uniform(.35,.9)+Zu),Rc*r.uniform(.20,.36)*skirt,[7,3,2][q],.75,r,[1.5,2.2,3.6][q],None,(.02,.35))
    if q<2:
        for i in range(thorns if q==0 else thorns//2): a=i*2.4+seed; h=r.uniform(.12,.80); k=np.array([np.interp(h*H,C[:,2],C[:,j]) for j in range(3)]); o=A2(a); spike(K,k+o*r1*1.05,unit(o+Zu*r.uniform(-.2,.5)),r.uniform(.05,.10)*H+.3,.035*Rc+.03,q)
def frondring(K,q,c,n,L,W,el,curl,r,seed,col=1,ph=0.,soft=None,sw=(.05,.6)):
    for i in range(n):
        a=ph+i*2*pi/n+r.normal(0,.07); o=A2(a); d=unit(o*math.cos(el)+Zu*math.sin(el)); l=L*r.uniform(.88,1.10); nr=[11,4,3][q]; nc=[5,3,2][q]; t=np.linspace(0,1,nr); leaf(K,c+o*.2,d,unit(Zu*math.cos(el)-o*math.sin(el)),l,W*r.uniform(.9,1.1),col,(nr,nc),curl*r.uniform(.85,1.15),-.16,.4,r.normal(0,.10),sw=(np.linspace(0,1,nr)[:,None]**1.6)*sw[1],soft=soft,wav=.02 if q==0 else 0)
def spire(K,q,seed,H,r0,tiers,nf,Lf,cr):
    """Spirefern: a thorned pillar with nine ribs. Every few years it lets go a ring of fronds that meet those of its neighbours; at the top the leaf of a hundred years to come is still rolled up"""
    r=np.random.default_rng(seed); Ht=H*.80; n={0:52,1:13,2:6}[q]; z=np.linspace(0,1,n)**1.15*Ht; z[0]=-1.6; t=np.clip(z/Ht,0,1); az=seed*1.7; w=H*.022; C=np.stack([w*np.sin(t*4.2+seed)*t+math.cos(az)*H*.03*t*t,w*np.cos(t*3.4+seed)*t-w*math.cos(seed)*0+math.sin(az)*H*.03*t*t,z],1); ph=r.uniform(0,6); at=lambda h:np.array([np.interp(h,C[:,2],C[:,j]) for j in range(3)]); R=lambda h:r0*(1-.70*np.clip(h/Ht,0,1)**.85)
    def rf(i,th): h=max(z[i],0); tw=t[i]*2.6; f=1+1.9*math.exp(-h/(.045*H))*np.abs(np.cos((th+tw)*4.5+ph))**2.2+.4*math.exp(-h/(.13*H))*np.abs(np.cos((th+tw)*4.5+ph)); sw=1+.16*sum(math.exp(-((h/H-k[0])/.012)**2) for k in tiers); return R(h)*sw*(f+((.13*np.abs(np.sin((th+tw)*4.5+ph+pi/2))+.03*np.sin(th*17+t[i]*9)) if q==0 else .05))
    K.tube('VDBARK',C,rf,{0:46,1:11,2:5}[q],tile=3.0)
    # the crosier: a spiral in an upright plane
    a=seed*2.1; o=A2(a); m=[46,14,7][q]; u=np.linspace(0,1,m); tn=1.75; rad=cr*(1-u)**1.25*.96+cr*.05; an=pi-u*tn*2*pi; top=C[-1]; T=unit(C[-1]-C[-2]); L0=cr*1.35; stemz=np.linspace(0,1,[9,4,2][q])[:-1]; c0=top+T*L0+o*rad[0]; sp=c0+o*(rad*np.cos(an))[:,None]+Zu*(rad*np.sin(an))[:,None]; Cc=np.concatenate([top+(top+T*L0-top)*stemz[:,None],sp]); s_=np.concatenate([stemz*.35,.35+.65*u]); rr=R(Ht)*(1-.86*s_)+.03; K.tube('VDBARK',Cc,lambda i,th:rr[i]*(1+(.10*np.abs(np.sin(th*3)) if q==0 else 0)),[14,7,4][q],tile=2.4,sway=.12*s_[:,None])
    Tn=unit(np.gradient(Cc,axis=0)); sd=np.cross(Zu,o)
    for i in range([64,20,8][q]): # leaflets on the outer side of the roll, in two rows
        k=(i+.5)/[64,20,8][q]; j=int(k*(len(Cc)-1)); out=unit(np.cross(Tn[j],sd)); z1=1 if i%2 else -1; l=cr*(.62-.42*k)*r.uniform(.85,1.1); leaf(K,Cc[j]+out*rr[j]*.7,unit(out+sd*z1*.55+Tn[j]*.35),unit(sd*z1),l,l*.34*[1,1.6,2.6][q],1,[(6,3),(3,2),(2,2)][q],.5*z1,-.1,.55,0.,sw=.15)
    for k,(h,l,el,cu) in enumerate(tiers): frondring(K,q,at(h*H),[nf,max(6,nf*2//3),5][q],Lf*l,Lf*l*[.27,.38,.60][q],el,cu,r,seed+k,1,k*.6+seed); frondring(K,q,at(h*H+r0*.35),[nf//2,3,2][q],Lf*l*.72,Lf*l*[.20,.30,.50][q],el+.45,cu*.9,r,seed+k+9,1,k*.6+seed+.3)
    m=[190,40,0][q] # thorns run round it in a screw
    for i in range(m): u=(i+.5)/m; h=H*(.035+.74*u); a=i*2.4+.3; o=A2(a); L=r.uniform(.6,1.5)*r0*.50*(1.15-.55*u); spike(K,at(h)+o*R(h)*1.0,unit(o+Zu*r.uniform(.15,.7)),L*(1 if q==0 else 1.5),L*.115*(1 if q==0 else 1.6),q,.5,0.,.12)
    if q==0:
        for k,(h,l,el,cu) in enumerate(tiers): # old fronds hang like a beard under each crown
            for i in range(11): a=i*2.4; o=A2(a); leaf(K,at(h*H-r0*.3)+o*R(h*H)*1.05,unit(o*.35-Zu*.6),o,Lf*l*r.uniform(.22,.42),Lf*l*.11,1 if i%2 else 2,(5,2),.5,.1,.15,r.normal(0,.3),sw=.4)
    for i in range([9,5,0][q]): # buttresses that run out as roots
        a=i*2*pi/9*(1 if q==0 else 1.8)+.2; o=A2(a); s=np.cross(Zu,o); n=[13,5][q]; t=np.linspace(0,1,n)[:,None]; C2=o*(r0*.95+r0*3.1*t)+Zu*(r0*1.8*(1-t)**2.4-.14*r0*t)+s*r0*.5*np.sin(t*4+i); K.tube('VDBARK',C2,lambda j,th,n=n:r0*(.32-.23*j/(n-1))*(1+(.10*np.cos(th*4+j) if q==0 else 0)),[12,5][q],tile=2.2)
def shell(K,q,p,d,n_,R,cup=.42,am=1.95,seed=0,lip=True):
    """one ribbed pad: stands along d, its hollow side looks along n_"""
    r=np.random.default_rng(seed); p=np.asarray(p,float); d=unit(np.asarray(d,float)); n_=np.asarray(n_,float); n_=unit(n_-d*np.dot(n_,d)); s_=np.cross(d,n_); nv,nu=[(13,33),(5,11),(3,6)][q]; u=np.linspace(-1,1,nu)[None]; v=np.linspace(0,1,nv)[:,None]**.85; a=u*am; rh=R*(1-.13*np.abs(u)**3+.035*np.sin(u*7+seed)+(.012*np.cos(u*52) if q==0 else 0)); x=rh*v*np.sin(a)*1.02; y=rh*(v*np.cos(a)*.92)+R*.30*v; z=cup*R*(v**1.9)*(1+.12*np.sin(u*5+seed))-.05*R*np.exp(-((1-v)/.05)**2)*0+.05*R*np.sin(v*5)*np.sin(u*9+seed); P=p+s_*x[...,None]+d*y[...,None]+n_*z[...,None]; K.grid('VDSHELL',P,np.stack([u*.80+.5+0*v,.004+.990*v+0*u],-1),np.clip(v*.35,0,1)+0*u,.6+.4*v+0*u)
    if lip and q<2: E=P[-1]; K.tube('VDSHELL',E,lambda i,th:R*(.011 if q==0 else .018),[6,3][q],tile=R*2.,sway=.35,glow=1.,up=n_,vo=.0); K.P[-1]=(K.P[-1][0],K.P[-1][1],K.P[-1][2],K.P[-1][3],np.stack([K.P[-1][4][:,1]*2,np.full(len(K.P[-1][4]),.985)],-1),K.P[-1][5],K.P[-1][6])
def shells(K,q,seed,L):
    """L: (azimuth, distance, radius, lean outwards, turn)"""
    for i,(a,x,R,le,tw) in enumerate(L): o=A2(a); d=unit(Zu+o*le); shell(K,q,o*x-Zu*R*.10,d,unit(-o*math.cos(tw)+np.cross(Zu,o)*math.sin(tw)+Zu*.2),R,.40,1.9 if i%3 else 2.1,seed+i)
def pane(K,q,p,d,up,L,W,curl,r,glow=.8): g=[(7,5),(4,3),(2,2)][q]; leaf_=K.grid; nr,nc=g; d=unit(np.asarray(d,float)); up=np.asarray(up,float); up=unit(up-d*np.dot(up,d)+1e-9); sd=np.cross(d,up); t=np.linspace(0,1,nr)[:,None]; x=np.linspace(-1,1,nc)[None]; C=np.asarray(p,float)+L*(d*np.sin(t*curl)/curl-up*(1-np.cos(t*curl))/curl); nn=unit(up*np.cos(t*curl)+d*np.sin(t*curl)); P=C[:,None]+sd*(W*.5*x)[...,None]+nn[:,None]*(-.10*W*x*x+.05*W*np.sin(t*6+x*3)*np.abs(x))[...,None]; leaf_('VDGLASS',P,np.stack([(x+1)/2+0*t,.002+.996*t+0*x],-1),.15+.75*t*t+0*x,glow)
def twig(K,C,r0,r1,strip,q,glow=.3): stem(K,C,r0,r1,strip,q,glow)
def glasstree(K,q,seed,H,nodes,L):
    """Glassleaf: pale wands, each carrying parasols of leaves one can look through"""
    r=np.random.default_rng(seed); m=[18,7,3][q]
    for j,(a,h,sp) in enumerate(nodes):
        o=A2(a); T=o*sp+Zu*H*h; C=bez(o*.25*(j>0)-Zu*.5,T,o*sp*.12+Zu*H*h*.72,m); twig(K,C,.0175*H*(.55+.45*h),.0050*H,1,[9,6,3][q]); 
        for lv in range([3,2,1][q]):
            z=C[-1]-Zu*H*.13*lv*h-o*sp*.10*lv; n=[7,5,4][q]-lv; ph=r.uniform(0,6)
            for i in range(n): b=ph+i*2*pi/n+r.normal(0,.14); w=A2(b); l=L*r.uniform(.72,1.08)*(1+.12*lv); pane(K,q,z+w*.06,unit(w+Zu*r.uniform(.10,.42)),Zu,l,l*.52,r.uniform(.75,1.25),r)
        if q==0:
            for i in range(5): b=i*2.4; w=A2(b); C2=bez(C[-2],C[-2]+w*L*.35+Zu*r.uniform(-.1,.5),C[-2]+w*L*.12+Zu*.1,5); twig(K,C2,.004*H,.0015*H+.004,1,3); 
    if q<2:
        for i in range(8 if q==0 else 4): a=i*2.4; o=A2(a); C=np.stack([o*(.1+x*H*.10)+Zu*(.35*(1-x)**2-.08) for x in np.linspace(0,1,6 if q==0 else 3)]); twig(K,C,.016*H,.004*H,2,[6,3][q],.1)
def arch(K,q,A,B,h,r0,seed,side=0.):
    r=np.random.default_rng(seed); n=[26,8,4][q]; t=np.linspace(0,1,n); A,B=np.asarray(A,float),np.asarray(B,float); s=unit(np.cross(B-A,Zu)); C=A+(B-A)*t[:,None]+Zu*(h*np.sin(t*pi)**.8*(1+.16*np.sin(t*9+seed)))[:,None]+s*(side*np.sin(t*pi)+.25*r0*3*np.sin(t*7+seed))[:,None]; C[0]-=Zu*.6; C[-1]-=Zu*.6; kn=r.uniform(.15,.9,6); 
    def rf(i,th): k=1+.35*sum(math.exp(-((t[i]-x)/.028)**2) for x in kn) if q==0 else 1; return r0*(1.12-.5*t[i])*k*(1+(.09*np.cos(th*3+i*.5+seed)+.05*np.cos(th*7-i) if q==0 else 0))
    K.tube('VDBARK',C,rf,[13,6,3][q],tile=1.3)
    if q==0:
        for i in range(int(6+h*3)): j=int(r.uniform(.15,.85)*n); l=r.uniform(.25,.8)*h*.7; p=C[j]-Zu*r0*.7; twig(K,np.stack([p,p+[.04,.02,-l*.5],p+[r.normal(0,.05),r.normal(0,.05),-l]]),.018,.005,2,3,.1); K.P[-1]=K.P[-1][:5]+(np.linspace(0,.8,3).repeat(4),)+K.P[-1][6:]
    return C
def roots(K,q,seed,n,S,h,r0):
    r=np.random.default_rng(seed); 
    for i in range(n if q<2 else max(3,n//2)): a=i*2.4; o=A2(a); w=A2(a+r.uniform(1.7,2.7)); arch(K,q,o*S*r.uniform(.15,.5)*(i>0),o*S*.2+w*S*r.uniform(.6,1.),h*r.uniform(.35,1.),r0*r.uniform(.45,1.05),seed*7+i,S*r.uniform(-.2,.2))
def rootmat(K,q,seed,R):
    """a floor of roots over the water: wide enough to walk on"""
    r=np.random.default_rng(seed)
    for i in range([34,18,8][q]):
        a=r.uniform(0,6.28); m=[14,6,3][q]; x=r.uniform(-.75,.75)*R; o=A2(a); s=np.cross(Zu,o); hw=math.sqrt(R*R-x*x); t=np.linspace(-1,1,m); P=s*x+o*(t*hw*r.uniform(.8,1.12))[:,None]+s*(R*.10*np.sin(t*r.uniform(2,5)+i))[:,None]+Zu*(.14+.24*(1-(t*.98)**2)*r.uniform(.5,1.1)-.55*np.abs(t)**5+.06*np.sin(t*7+i))[:,None]; rr=r.uniform(.07,.20); K.tube('VDBARK',P,lambda i_,th,rr=rr:rr*(1+(.16*np.cos(th*3+i_) if q==0 else 0)),[9,5,3][q],tile=1.)
def fallen(K,q,seed,L,R):
    """a spire that came down long ago; hollow, one can walk through. Lies along x"""
    r=np.random.default_rng(seed); nx,na=[(60,40),(24,16),(8,8)][q]; x=np.linspace(-.5,.5,nx)*L; th=np.linspace(0,2*pi,na+1); X_,T_=np.meshgrid(x,th,indexing='ij'); ph=1.3; f=1+.085*np.abs(np.sin(T_*4.5+X_*.03+ph))+.05*nz(X_.ravel()/5,np.cos(T_).ravel()*1.5,np.sin(T_).ravel()*1.5,1.,seed).reshape(X_.shape); ro=R*(1.05-.20*(X_/L+.5))*f; ri=ro*.80-.05; sag=-.35*np.abs(X_/L*2)**2; cx=np.stack([X_,.9*np.sin(X_/L*2.6),R*.60+sag],-1); jag=(np.abs(X_)>L*.5-1e-6)*(1.6*np.sin(T_*7+X_)+1.1*np.sin(T_*13))*np.sign(X_)*(1 if q<2 else 0); O=np.stack([0*T_,np.cos(T_),np.sin(T_)],-1); Po=cx+O*ro[...,None]; Pi=cx+O*ri[...,None]; Po[...,0]+=jag; Pi[...,0]+=jag; hole=np.zeros(X_.shape,bool)
    for (hx_,ha,sx,sa) in ((-.20*L,1.7,3.4,.62),(.06*L,1.15,2.3,.42),(.27*L,2.1,4.2,.55),(-.36*L,.75,2.,.36)): hole|=((X_-hx_)/sx)**2+(((T_-ha+pi)%(2*pi)-pi)/sa)**2<1
    def sheet(P,flip,til):
        n0=len(K.P); K.grid('VDBARK',P,np.stack([T_/2/pi*round(2*pi*R/til),X_/til],-1)[...,::1],0.,0.,flip=flip,wrap=False); m,Q,t,N_,U,a,b=K.P[-1]; h=hole.ravel(); keep=~(h[t].any(1)); K.P[-1]=(m,Q,t[keep],N_,U,a,b)
    sheet(Po,True,3.4); sheet(Pi,False,2.6)
    for e in(0,-1): K.grid('VDBARK',np.stack([Po[e],Pi[e]],0),np.stack([np.stack([th*2,th*0]),np.stack([th*2,th*0+.4])],0)[:, :, :].transpose(0,2,1) if False else np.stack([np.broadcast_to(th*2,(2,na+1)),np.broadcast_to(np.array([[0.],[.35]]),(2,na+1))],-1),flip=e==0)
    if q<2: # rims of the holes: join inner and outer skin where the sheet stops
        for i in range(nx-1):
            for j in range(na):
                a=hole[i,j] or hole[i+1,j] or hole[i,j+1] or hole[i+1,j+1]
                if not a: continue
                for (di,dj,e0,e1) in ((-1,0,(i,j),(i,j+1)),(1,0,(i+1,j),(i+1,j+1)),(0,-1,(i,j),(i+1,j)),(0,1,(i,j+1),(i+1,j+1))):
                    a2,b2=i+di,(j+dj)%na
                    if 0<=a2<nx-1 and not (hole[a2,b2] or hole[a2+1,b2] or hole[a2,b2+1] or hole[a2+1,b2+1]): G=np.stack([np.stack([Po[e0],Po[e1]]),np.stack([Pi[e0],Pi[e1]])]); K.grid('VDBARK',G,np.array([[[0,0],[.3,0]],[[0,.3],[.3,.3]]]),flip=(di+dj>0)==(di!=0))
    fz=.34; ny=[9,5,3][q]; y=np.linspace(-1,1,ny)[None]; xx=x[:,None]; w=np.sqrt(np.clip((R*.80)**2-(R*.60-fz)**2,0,None))*.98; P=np.stack([xx+0*y,.9*np.sin(xx/L*2.6)+y*w,fz+sag[:,:1]*.6+.10*np.sin(xx*1.1+y*2)+.22*np.abs(y)**3+0*xx],-1); K.grid('VDROCK',P,P[...,:2]/3.,1.,0.,flip=False)
    if q<2:
        for i in range([26,10][q]): a=r.uniform(.5,2.6); X0=r.uniform(-.48,.48)*L; o=np.array([0,math.cos(a),math.sin(a)]); p=np.array([X0,.9*math.sin(X0/L*2.6),R*.60-.35*abs(X0/L*2)**2])+o*R*.98; tuft(K,q,p,unit(o+Zu*.4),r.uniform(.6,1.3),[6,3][q],.9,r,[1.5,2.4][q],None,(.05,.4),.45,2 if i%3 else 0)
        for i in range([20,8][q]): X0=r.uniform(-.42,.42)*L; a=r.uniform(.4,2.7); o=np.array([0,math.cos(a),math.sin(a)]); p=np.array([X0,.9*math.sin(X0/L*2.6),R*.60-.35*abs(X0/L*2)**2])+o*R*.74; l=r.uniform(.6,1.9); twig(K,np.stack([p,p+[.05,.0,-l*.5],p+[.0,.06,-l]]),.022,.006,2,3,.1)
def reeds(K,q,seed,n,H,S):
    """organ reeds: hollow, cut off aslant by age; wind plays on them"""
    r=np.random.default_rng(seed)
    for i in range([n,n,n//2][q]):
        a=i*2.4; o=A2(a); p=o*S*math.sqrt((i+.3)/n); h=H*r.uniform(.35,1.)*(1.1-.4*(i/n)); R=.020*H*r.uniform(.7,1.4); le=o*h*r.uniform(-.02,.10)+A2(a+1.6)*h*r.uniform(-.05,.05); m=[14,5,2][q]; t=np.linspace(0,1,m); C=p+le*(t**2)[:,None]+Zu*(h*t-.3*(t==0))[:,None]; nth=[11,6,4][q]; sl=r.uniform(.6,1.8)*R*2
        s0=len(K.P); K.tube('VDBARK',C,lambda i_,th,m=m:R*(1.10-.30*i_/(m-1))*(1+(.16 if q==0 and i_%4==2 else 0)),nth,tile=.9,sway=(t[:,None]*.5)); M=K.P[-1]; Q=M[1].reshape(m,nth+1,3).copy(); ed=Q[-1]; ed[:,2]+=(ed-ed.mean(0))@A2(a)/R*sl*.5; K.P[-1]=(M[0],Q.reshape(-1,3))+M[2:]
        if q<2: c_=ed.mean(0); inn=np.stack([ed,c_+(ed-c_)*.80,c_+(ed-c_)*.72-Zu*R*5]); K.grid('VDLEAF',inn,LU(7,np.full((3,nth+1),.625+.06),np.broadcast_to(np.array([[.9],[.7],[.0]]),(3,nth+1))),.5,.2,flip=True)
        if q==0 and i%2==0: K.P.append(None); K.P.pop(); g=r.uniform(.35,.7); k=C[int(g*m)]; leaf(K,k+A2(a+2)*R*1.02,Zu,A2(a+2),h*.16,R*1.1,7,(2,2),.0,0,.1,v=(0.,.05),sw=.2)
def bell(K,q,seed,H,n):
    """Light bells: crooks that carry lamps; the light is their own"""
    r=np.random.default_rng(seed)
    for i in range(n):
        a=i*2.4+seed; o=A2(a); h=H*(1-.14*i)*r.uniform(.9,1.06); m=[18,6,3][q]; t=np.linspace(0,1,m); C=o[None]*(h*.03*i+h*.46*np.clip(t-.42,0,1)[:,None]**1.5*2.)+Zu[None]*(h*np.sin(np.clip(t*1.62,0,1)*pi/2)-h*.30*np.clip(t-.70,0,1)**1.5*4.4)[:,None]; C[0]-=Zu*.2; stem(K,C,.019*h+.01,.006*h+.004,3,[8,4,3][q],.2); e=C[-1]
        for k in range([3,2,1][q]): # one big lamp, buds further back
            j=len(C)-1-k*[4,1,1][q]; p=C[j]-Zu*(.10*h if k else 0); R=(.105 if k==0 else .055)*h; 
            if k: stem(K,np.stack([C[j],p]),.004*h,.003*h,3,3,.2)
            a_=np.linspace(0,2*pi,[17,8,5][q]); pr=[(.10,.10),(.42,-.02),(.80,-.42),(.93,-1.0),(.86,-1.5),(1.12,-1.95)] if q==0 else [(.1,.08),(.85,-.6),(1.1,-1.9)]; sc=1+(.10*np.cos(a_*8) if q==0 else 0); P=np.stack([np.stack([p[0]+np.cos(a_)*x*R*(sc if y<-1.4 else 1),p[1]+np.sin(a_)*x*R*(sc if y<-1.4 else 1),p[2]+y*R+0*a_],-1) for x,y in pr]); K.grid('VDLEAF',P,LU(4,np.broadcast_to(np.linspace(.03,.97,len(a_)),P.shape[:2]),np.broadcast_to(np.linspace(.05,.98,len(pr))[:,None],P.shape[:2])),.7,1.,wrap=True)
            if q==0: [stem(K,np.stack([p-Zu*R*.3,p-Zu*R*1.3+A2(z*2.1)*R*.25,p-Zu*R*2.35+A2(z*2.1)*R*.42]),.012*R*4,.02*R,1,3,1.) for z in range(3)]
    if q<2: [leaf(K,A2(j*2.4)*.05,unit(A2(j*2.4)*r.uniform(.5,1.1)+Zu),unit(Zu*.8-A2(j*2.4)),H*r.uniform(.18,.30),H*.085*[1,1.5][q],2,[(6,3),(3,2)][q],r.uniform(.6,1.2),-.1,.4,0) for j in range([11,5][q])]
def rock(K,q,seed,S,n,kind='ledge',mossy=1.):
    """wet rock, cut with the shards and facets of rocklib.py. S: half length, half width, height"""
    import importlib; RL=ROCKS.setdefault('m',None) or importlib.import_module('rocklib'); ROCKS['m']=RL; from sculpt import to_mesh,co,faces; r=np.random.default_rng(seed); L,W,H=S; key=(seed,L,W,H)
    if key not in ROCKS:
        Sh=[]
        for i in range(n):
            u=(i+.5)/n*2-1; x=u*L*.72+r.normal()*L*.06; y=r.normal()*W*.22; h=H*(1-.45*abs(u)**1.5)*r.uniform(.72,1.08) if kind!='crag' else H*(1-.62*abs(u)**1.2)*r.uniform(.7,1.05); R=(L*1.15/n+W*.34)*r.uniform(.85,1.15); Sh.append(RL.Shard(r,(x,y),h*2.6+R,R,5,(r.normal()*.10,r.normal()*.08),0,0,.55 if kind!='crag' else .8,as_=.72,ro=r.uniform(-.4,.4),top=(h,r.normal()*.22,r.normal()*.22+(.14 if kind=='ledge' else 0))))
        for i in range(max(2,n//2)): a=r.uniform(0,6.28); R=W*r.uniform(.26,.42); Sh.append(RL.Shard(r,(math.cos(a)*L*.72,math.sin(a)*W*.80),H*1.6,R,5,(r.normal()*.1,r.normal()*.1),0,0,.7,as_=.7,top=(H*r.uniform(.18,.42),r.normal()*.4,r.normal()*.4)))
        m=min(L,W,H*1.2); ROCKS[key]=RL.Rock('v',Sh,(-L*1.35,-W*1.5,-.30*H),(L*1.35,W*1.5,H*1.25),seed,.05*m,((.62*m,.085*m,1.1),(.25*m,.030*m,1.05),(.10*m,.009*m,1.)),(.55*m,.055*m,1.2),(.26*H,.022*m,(.10,.07)))
    rk=ROCKS[key]; m=min(L,W,H*1.2); v,t=rk.grid(max(2.7*L,3*W)/[96,70,44][q],q==2); v=RL.relax(v,t,1); o=to_mesh('rk',v,t[:,::1],{0:4200,1:760,2:110}[q]); V_=co(o.data).astype(float); T=faces(o.data); bpy.data.objects.remove(o); fn=np.cross(V_[T[:,1]]-V_[T[:,0]],V_[T[:,2]]-V_[T[:,0]]); n0=rk.grad(V_,.02*m,9 if q==0 else 1); g=np.einsum('ij,ij->i',fn,n0[T[:,0]]); 
    if (g<0).mean()>.5: T=T[:,::-1]; fn=-fn
    # sharp across an edge, soft within a face: corners split where their faces part by more than 32 degrees
    u=unit(fn); li=T.ravel(); f=np.repeat(np.arange(len(T)),3); od=np.argsort(li,kind='stable'); st=np.searchsorted(li[od],np.arange(len(V_)+1)); N=np.zeros((len(li),3))
    for k in range(len(V_)):
        J=od[st[k]:st[k+1]]
        if len(J): W_=(u[f[J]]@u[f[J]].T)>math.cos(.56); N[J]=W_@fn[f[J]]
    N=unit(N); P=V_[li]; mo=ss(.62,.93,N[:,2])*ss(-.30,.35,nz(P[:,0],P[:,1],P[:,2],1.6/m,seed+5))*mossy; K.P.append(('VDROCK',P,np.arange(len(li)).reshape(-1,3),N,P[:,:2]/3,mo,0*mo))
ROCKS={}
from sculpt import march,normals,smax,ss,noise
T3=((.30,1.,.62,1.42),(.46,.84,.70,1.5),(.60,.66,.80,1.55),(.72,.48,.92,1.5)); T2=((.38,1.,.60,1.4),(.56,.78,.75,1.5),(.71,.55,.9,1.5))
SET={'horn_a':(splithorn,(3,15,7.4,9.0,((.15,.14,.10,1.32,.235,.34,.16),(2.3,.40,-.10,1.12,.20,.46,.30),(4.2,.10,.24,1.20,.215,.24,-.05),(5.5,.62,.02,.74,.13,.38,.28)),120,2.6,1.,14)),
 'horn_b':(splithorn,(8,7.0,7.6,7.4,((.05,.16,-.10,1.22,.215,.36,.62),(3.1,.20,-.14,1.30,.225,.07,.85),(1.6,.10,.02,1.0,.18,.42,.40),(4.6,.06,.16,1.05,.19,.28,.30)),112,.9,1.5,9)),
 'horn_c':(splithorn,(14,4.4,3.9,4.2,((.7,.16,.08,1.26,.22,.40,.40),(3.4,.10,.14,1.15,.21,.22,.20),(5.1,.40,-.05,.85,.16,.46,.45)),70,.7,1.3,6)),
 'spire_a':(spire,(5,68,2.9,T3,13,24.,5.6)),'spire_b':(spire,(11,53,2.3,T3,12,19.5,4.6)),'spire_c':(spire,(17,37,1.6,T2,11,14.,3.6)),
 'shell_a':(shells,(3,((.2,1.5,3.3,.35,.2),(1.5,1.9,2.4,.55,-.3),(2.7,1.7,2.9,.45,.3),(4.0,2.1,2.1,.75,.1),(5.2,1.8,2.6,.5,-.2),(.9,2.9,1.4,1.1,.3)))),
 'shell_b':(shells,(9,((.0,.8,1.9,.40,.2),(2.1,1.0,1.5,.65,-.2),(4.1,.9,1.7,.5,.2),(5.3,1.5,.9,1.2,0.)))),
 'glass_a':(glasstree,(4,13.5,((.4,1.,1.6),(2.4,.78,3.4),(4.3,.66,3.9),(5.6,.50,3.)),3.7)),'glass_b':(glasstree,(9,8.6,((1.,1.,1.),(3.2,.74,2.3),(5.1,.60,2.4)),2.8)),'glass_c':(glasstree,(15,5.2,((.3,1.,.6),(2.7,.7,1.3)),2.1)),
 'root_a':(roots,(3,8,7.5,3.6,.42)),'root_b':(roots,(9,6,4.6,1.7,.27)),'mat_a':(rootmat,(5,4.6)),
 'fall_a':(fallen,(7,42,3.9)),'reed_a':(reeds,(3,17,8.2,1.5)),'reed_b':(reeds,(8,11,4.4,.8)),'bell_a':(bell,(4,5.6,4)),'bell_b':(bell,(9,3.1,3)),
 'rock_a':(rock,(4,(5.2,2.9,1.75),6)),'rock_b':(rock,(9,(1.9,1.45,1.7),3,'boulder')),'rock_c':(rock,(15,(7.2,4.4,12.5),6,'crag',.8)),'rock_d':(rock,(21,(.66,.46,.42),3,'boulder',.7)),'rock_e':(rock,(33,(3.0,2.2,.95),5))}
def solid(nm):
    K=Kit(); f,a=SET[nm]; f(K,1,*a); hard=('VDHORN','VDBARK','VDROCK'); K.P=[p for p in K.P if p[0] in hard or p[0]=='VDSHELL']
    if f is glasstree: K=Kit(); H=a[1]; [K.tube('VDBARK',bez(A2(z)*.2*(j>0),A2(z)*s*.45+Zu*H*h*.62,A2(z)*s*.1+Zu*H*h*.4,4),lambda i,th:.026*H,5) for j,(z,h,s) in enumerate(a[2])]
    if f is bell: K=Kit(); K.tube('VDBARK',np.array([[0,0,-.2],[0,0,a[1]*.6]]),lambda i,th:.05*a[1],5)
    if f is rootmat: K=Kit(); R=a[1]; th=np.linspace(0,2*pi,17); K.grid('VDBARK',np.stack([np.stack([np.cos(th)*R*x,np.sin(th)*R*x,0*th+z],-1) for x,z in((1.12,-.5),(.9,.12),(.55,.33),(0.01,.40))]),np.zeros((4,17,2)),wrap=True)
    return K
if __name__!='__main__' or 'nogo' in ARG: pass
else:
    rest=src[src.index("if 'look' in ARG:"):].replace("obs.append((f'{nm}_c',)+solid(nm).mesh(f'{nm}_c',(i%10*140.,i//10*140.,0))); i+=1","(lambda k:obs.append((f'{nm}_c',)+k.mesh(f'{nm}_c',(i%10*140.,i//10*140.,0))) if k.P else None)(solid(nm)); i+=1").replace('lygiants.glb','vdgiants.glb').replace("['pale_a','cap_a','weep_a']","list(SET)").replace("'isle' in n","False").replace("w/gi","w/vd").replace("(.75,.25,.28,1)","(.05,.10,.085,1)").replace("(.45,.72,.86),1.1","(.50,.80,.76),.9")
    exec(rest)
