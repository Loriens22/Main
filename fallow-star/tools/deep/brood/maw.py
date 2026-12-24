"""MAW: the first thing that ever hunted anything. A row of flaps down either side that ripple like piano keys, eyes on posts, two curled arms with thorns, and a mouth like a slice of pineapple."""
from kin import *
b=Brood('maw','maw',len=2.9,mouth=[1.10,-.20],bare=['gill','lamp','brush'])
T=[(1.18,.07,.05,.05,.02),(1.08,.19,.11,.10,.01),(.88,.255,.15,.13,0),(.55,.265,.165,.14,0),(.0,.225,.15,.125,0),(-.6,.155,.115,.095,0),(-1.05,.085,.075,.06,0),(-1.30,.04,.045,.035,0),(-1.36,.015,.03,.02,0)]
o=fish(b,T,2.3,extra=lambda d,x,y,z:d+.010*np.exp(-((np.abs(((y*9.)%1)-.5))/.09)**2)*ss(.62,.55,y),neck=(.60,.78),root=.42,nsp=8,h=.0118,tris=9000)
n0=len(b.parts); stalkeye(b,(.17,.94,.06),(.95,.10,.35),.12,.085,'head')
def armv(v,L,sp): P=path([(.09,1.12,-.05),(.15,1.36*1,-.02),(.17,1.58,-.16),(.12,1.66,-.40),(.07,1.52,-.56)],30); P=P[0]+(P-P[0])*L; C=[P[int(round(i*29/5))] for i in range(6)]; nm='arm'+v+'_R'; b.chain(nm,C,'head'); w_=b.along(nm); b.at=P[0]; t=np.linspace(0,1,30); b.tube(f'arm@{v}:shell',P,.066*(1-.72*t)*(1+.18*np.abs(np.sin(t*13*pi))),12,w_,.9); [ (lambda q,T_,n_:[b.spike(f'arm@{v}:horn',tuple(q),tuple(q+unit(n_+T_*.35+A(s*.45,0,0))*sp*(1-.55*t[i])),.014,(0,0,0),6,5,w_,.7) for s in(-1,1)])(P[i],unit(P[i]-P[i-1]),unit(np.cross(unit(P[i]-P[i-1]),A(1,0,0)))*1.) for i in range(4,29,2)]; b.at=None; auto(b,{nm:'arm'})
armv('a',1.,.20); armv('b',1.45,.42)
N=13
for i in range(N):
    y=.62-.140*i; t=i/(N-1); L=.44*(1-.62*t)*(1 if i else .8); x=o.wid(y)*.80; b.at=A(x,y,0); veil(b,'flap@a:fin',[(x,y+.085,-.01),(x+.01,y,-.015),(x,y-.085,-.02)],[(1,.10,-.10),(1,-.22,-.12),(1,-.55,-.12)],lambda u:L*(.55+.45*math.sin(min(1,u*1.1+.05)*pi)),.020,f'flap_{i:02d}x_R',f'spine_{min(7,max(0,int((.42-y)/.222))):02d}' if y<.42 else 'root',12,14,.02,1.,nb=1,edge=.01); 
    for j in range(5): b.sheet('gill@a:hair',np.array([[(x*.9+.02+.05*c,y+.05-.022*j-.16*r,.10*(1-.4*t)+.02+.10*r*(1-r)*2) for c in(-1,0,1)] for r in np.linspace(0,1,5)]),.004,f'spine_{min(7,max(0,int((.42-y)/.222))):02d}' if y<.42 else 'root',.4)
    b.at=None; auto(b,{f'flap_{i:02d}x_R':'flap'})
for j in range(3): a=.55+.42*j; b.at=A(.03,-1.20,.02); veil(b,'tail@a:fin',[(.03,-1.10-.03*j,.03),(.035,-1.14-.03*j,.03),(.03,-1.18-.03*j,.03)],[(math.cos(a)*.8,-.5,math.sin(a)),(math.cos(a)*.7,-.8,math.sin(a)),(math.cos(a)*.55,-1.1,math.sin(a)*.8)],lambda u:(.46-.06*j)*(.6+.4*math.sin(u*pi)),.013,f'tl{j}_R','spine_07',14,12,.02,1.,nb=1); b.at=None; auto(b,{f'tl{j}_R':'tail'})
for i in range(10): y=.60-.17*i; b.ball('lamp@a:lamp',(o.wid(y)*.42,y,o.top(y)*.90),.022,9,6,o.w,.6); own(b,len(b.parts)-1)
feel(b,'brush@a:string','bru_R',[(.05,-1.28,.0),(.10,-1.7,.05),(.22,-2.3,.0)],.013,.003,'spine_07',3); auto(b,{'bru_R':'brush'}); lr(b,n0)
b.at=A(0,.94,-.12); n=32
for i in range(n): a=i/n*2*pi; big=i%8==0; d=A(math.cos(a),math.sin(a)*.9,0); r0,r1=.055,.175 if big else .160; c=A(0,.94,-.135); s=A(-math.sin(a),math.cos(a),0); w0=.0085; b.sheet('mouth@a:horn',np.array([[c+d*(r0+(r1-r0)*r)+s*q*(w0+(.0165-w0)*r)*(1.05 if not big else 1.3)+A(0,0,-.03*math.sin(r*pi)-.012*(1-q*q)) for q in(-1,-.4,.4,1)] for r in np.linspace(0,1,6)]),.022,'head',.5); b.spike('mouth@a:tooth',tuple(c+d*(r0+.02)+A(0,0,-.015)),tuple(c+d*(r0-.035)+A(0,0,-.05)),.011,(0,0,0),5,4,'head',.4)
b.at=None; b.sheet('crest@a:shell',np.array([[(x*.20*math.sin(min(1,r*.9+.12)*pi)**.6,1.20-.42*r,.10+.075*(1-x*x)*math.sin(min(1,r+.15)*pi/1.2)) for x in np.linspace(-1,1,13)] for r in np.linspace(0,1,12)]),.022,'head',.9); own(b,len(b.parts)-1); b.spike('crest@b:shell',(0,.86,.10),(0,1.62,.42),.17,(0,0,.06),20,18,'head',1.,flat=.35); b.breed(ao=.25)
