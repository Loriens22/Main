"""SPONGE: architecture, untroubled by an architect. A vase of glass lattice, a stack of cups, a candelabrum, a brain, a hand; often let furnished."""
from kin import *
b=Brood('sponge','rooted',len=2.2,mouth=[0,1.],axis='z',frame='form',bare=['lodger','spine'])
b.bone('root',(0,0,0),(0,0,.4)); b.chain('stem',[(0,0,0),(0,0,.6),(0,0,1.2),(0,0,1.8)],'root'); w=b.along('stem')
def vase(part,prof,n,turn,r0,hoops,cross=1): # a net of glass rods on a turned form
    P=path([(r,0,z) for r,z in prof],50)
    for i in range(n):
        for s in((1,-1) if cross else (1,)): b.tube(part,np.array([(math.sin(i/n*2*pi+s*turn*j/49)*P[j][0],math.cos(i/n*2*pi+s*turn*j/49)*P[j][0],P[j][2]) for j in range(0,50,2)]),r0,5,w,.4); own(b,len(b.parts)-1)
    for j in np.linspace(1,49,hoops).astype(int): b.tube(part,np.array([(math.sin(a)*P[j][0],math.cos(a)*P[j][0],P[j][2]) for a in np.linspace(0,2*pi,41)]),r0*1.15,5,w,.4); own(b,len(b.parts)-1)
vase('form@a:shell',[(.10,.0),(.16,.25),(.27,.70),(.33,1.15),(.30,1.55),(.26,1.75),(.30,1.84)],18,1.5,.0115,20)
def form(v,f,lo,hi,h,tr): b.sculpt(f'form@{v}:skin',f,lo,hi,h,tr,w=w,st=lambda p:np.stack([np.clip(1-p[:,2]/1.8,0,1),(np.arctan2(p[:,0],p[:,1])/(2*pi))%1],1)); own(b,len(b.parts)-1)
def cups(x,y,z):
    d=np.full_like(x,9.); 
    for i in range(5): c=A(.10*math.sin(i*2.3),.10*math.cos(i*1.9),.10+.36*i); R=.46-.05*i; q=smax(ell(x,y,z,tuple(c+A(0,0,.16)),(R,R,.20)),-ell(x,y,z,tuple(c+A(0,0,.26)),(R*.86,R*.86,.17)),.03); d=smin(d,q,.04); d=smin(d,rc(x,y,z,tuple(c+A(0,0,-.1)),tuple(c+A(0,0,.1)),.08,.10),.05)
    d=smin(d,rc(x,y,z,(0,0,-.12),(0,0,1.62),.10,.05),.05)
    return d+.010*np.sin(np.arctan2(x,y)*30)
form('b',cups,(-.6,-.6,-.12),(.6,.6,1.98),.022,9000)
def cand(x,y,z):
    d=rc(x,y,z,(0,0,-.1),(0,0,1.0),.13,.08)
    for i in range(7): a=i*2.4; r=.34+.05*(i%3); z0=.35+.13*i; q=(math.sin(a)*r,math.cos(a)*r,z0+.18); d=smin(d,rc(x,y,z,(0,0,z0),q,.06,.055),.07); d=smin(d,rc(x,y,z,q,(q[0]*1.08,q[1]*1.08,q[2]+.42),.055,.085),.04); d=smax(d,-rc(x,y,z,(q[0]*1.05,q[1]*1.05,q[2]+.22),(q[0]*1.10,q[1]*1.10,q[2]+.56),.040,.062),.015)
    return d+.006*np.sin(x*55)*np.sin(y*53)*np.sin(z*51)
form('c',cand,(-.66,-.66,-.2),(.66,.66,1.95),.021,10000)
brain=lambda x,y,z:ell(x,y,z,(0,0,.42),(.62,.56,.50))+.040*np.sin(7*x+3*np.sin(5*y+z*3))*1.-.030*np.abs(np.sin(9*x+4*np.sin(6*y+4*np.sin(5*z))+3*z)); form('d',brain,(-.8,-.75,-.2),(.8,.75,1.05),.021,9000)
def hand(x,y,z):
    d=ell(x,y,z,(0,0,.40),(.30,.14,.40))
    for i in range(5): u=(i-2); p0=(u*.115,.0,.62-.04*abs(u)); p1=(u*.22,.06*math.sin(i),1.05+.10*(2-abs(u))); d=smin(d,rc(x,y,z,p0,p1,.085,.065),.06); d=smin(d,rc(x,y,z,p1,(p1[0]*1.10,p1[1]+.10,p1[2]+.30),.065,.055),.03); d=smax(d,-rc(x,y,z,(p1[0]*1.08,p1[1]+.08,p1[2]+.20),(p1[0]*1.14,p1[1]+.12,p1[2]+.42),.030,.040),.012)
    return d+.006*np.sin(x*50)*np.sin(z*47)
form('e',hand,(-.72,-.3,-.1),(.72,.45,1.75),.02,8000)
for i in range(20): z=.18+1.45*i/20; a=i*2.4; b.at=A(0,0,z); b.spike('spine@a:horn',(math.sin(a)*.24,math.cos(a)*.24,z),(math.sin(a)*.62,math.cos(a)*.62,z+.16),.011,(0,0,0),5,6,w,.3); b.at=None
for i in range(6): z=.45+.20*i; a=i*2.1; b.ball('lodger@a:lamp',(math.sin(a)*.07,math.cos(a)*.07,z),.050,10,7,w,.5,sq=(1,1,1.3)); own(b,len(b.parts)-1)
b.sculpt('foot:shell',lambda x,y,z:ell(x,y,z,(0,0,-.06),(.34,.32,.14))+.02*np.sin(x*17)*np.sin(y*19),(-.42,-.42,-.25),(.42,.42,.12),.024,700,w='root'); b.breed(ao=.3)
