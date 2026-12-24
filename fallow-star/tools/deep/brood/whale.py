"""WHALE: weather with an eye in it. Grooved throat, long flippers, a tail that lies flat; barnacled, or tusked, or square in the forehead and full of teeth."""
from kin import *
b=Brood('whale','whale',len=6.2,mouth=[2.6,-.25],jaw=1,bare=['tusk','barn','lamp','square'])
T=[(2.95,.06,.05,.05,-.02),(2.84,.22,.10,.13,-.02),(2.55,.42,.21,.33,-.02),(2.1,.60,.36,.56,.0),(1.5,.76,.55,.76,.02),(.7,.84,.70,.86,.04),(-.2,.76,.66,.76,.05),(-1.1,.54,.49,.52,.06),(-1.9,.30,.31,.30,.06),(-2.5,.15,.19,.18,.05),(-2.95,.075,.11,.10,.05),(-3.12,.02,.06,.055,.05)]
zm=lambda y:.02-.16*np.clip((2.95-y)/1.1,0,1)**.8-.16*np.clip((2.2-y)/.4,0,1)**2
def ex(d,x,y,z):
    a=np.abs(x); th=np.arctan2(a,-(z-.05)); g=ss(1.25,1.0,th)*ss(2.8,2.6,y)*ss(-.15,.4,y); d=d+.022*g*(np.abs(np.sin(th*17+.25*np.sin(y*3)))**.6-.4); d=smin(d,ell(a,y,z,(.47,1.92,-.02),(.10,.16,.10)),.10); d=d-.03*np.exp(-((a)/.07)**2)*ss(2.7,2.2,y)*ss(1.4,1.9,y)*(z>0); d=smax(d,-ell(a,y,z,(.055,1.75,.50),(.030,.10,.05)),.03)
    for i in range(14): d=d-.012*np.exp(-(((a-(.10+.10*(i%3)))/.025)**2+((y-(2.75-.075*i))/.025)**2))*(z>0)
    return d
o=fish(b,T,2.1,dict(y=1.72,z=-.30,ang=.15,zm=zm,wall=.05,deep=.10,tongue=(0,2.2,-.28,.22,.35,.06)),extra=ex,neck=(1.35,1.75),root=.75,end=-2.95,nsp=8,h=.030,tris=17000,pad=.12)
n0=len(b.parts); eye(b,(.545,1.93,-.02),.042,(.97,.2,-.05),'head',.40,18,12)
for i in range(30): # the comb in the upper jaw
    t=i/29; y=2.84-1.0*t; x=.10+.36*t**.6; z=float(zm(y))+.03; b.sheet('mouth@a:hair',np.array([[A(x-.02+.06*c,y+.03*c,z-.24*r*(1-.45*abs(t-.55)))+A(-.05*r,0,0) for c in(0,.5,1)] for r in np.linspace(0,1,6)]),.012,'head',.5)
for i in range(12): t=i/11; y=2.80-.80*t; q=o.low((.09+.34*t**.6,y,float(zm(y))-.02)); b.spike('mouth@b:tooth',tuple(q-A(0,0,.04)),tuple(q+A(.03,.02,.19)),.036,(0,.02,0),8,6,'jaw',.7); q=A(.10+.35*t**.6,y-.03,float(zm(y))+.03); b.spike('mouth@b:tooth',tuple(q),tuple(q-A(-.02,0,.10)),.028,(0,0,0),7,5,'head',.7)
P=A(.70,1.05,-.40); paired(b,'pec@a:skin',P,(.72,-.52,-.42),(-.1,-.9,-.2),1.65,lambda v:.42*(1-.55*v)+.05*math.sin(v*22)*(v>.2),.12,'pec_R','root',rows=34,cols=18,sweep=.28,nb=3,notch=0); paired(b,'pec@b:skin',P,(.72,-.55,-.40),(-.1,-.9,-.2),.95,lambda v:.52*(1-.45*v),.12,'pecb_R','root',rows=22,cols=18,sweep=.30,nb=2); auto(b,{'pec_R':'pec','pecb_R':'pec'})
P=path([(.13,2.84,.0),(.18,3.15,-.02),(.24,3.55,.10),(.20,3.95,.34)],22); b.at=A(.13,2.8,0); b.tube('tusk@a:horn',P,.055*np.linspace(1,.12,22),12,'head',.9); b.at=None; lr(b,n0)
b.at=A(0,2.85,.02); P=np.array([(0,2.80+1.5*t,.02+.12*t) for t in np.linspace(0,1,60)]); a=np.linspace(0,2*pi,18,endpoint=False); S=np.stack([np.stack([(.06*(1-.9*t)+.006*np.sin(a*3+t*60))*np.cos(a),np.full(18,p[1]),p[2]+(.06*(1-.9*t)+.006*np.sin(a*3+t*60))*np.sin(a)],1) for t,p in zip(np.linspace(0,1,60),P)]); loft(b,'tusk@b:horn',S,'head',.8); b.at=None
rg=np.random.default_rng(6)
for i in range(46): # passengers
    y=rg.uniform(-1.6,2.6); s=rg.choice([-1,1]); an=rg.uniform(-.2,1.3); r_=A(s*o.wid(y)*math.cos(an),y,o.mid(y)+(o.top(y)-o.mid(y))*math.sin(an)); d=unit(A(r_[0]/max(.1,o.wid(y))**2,0,(r_[2]-o.mid(y))/max(.1,(o.top(y)-o.mid(y)))**2)); R=.045+.04*rg.random(); S=[]
    u=unit(np.cross(d,[0,1,.1])); v=np.cross(d,u)
    for q,h in((1.15,-.3),(1.,.15),(.72,.62),(.50,.85),(.40,.80),(.36,.35)): S.append([r_+d*R*h+(u*math.cos(k)+v*math.sin(k))*R*q*(1+.10*math.cos(k*6)) for k in np.linspace(0,2*pi,12,endpoint=False)])
    b.at=r_; loft(b,'barn@a:shell',np.array(S),o.w,.5); b.at=None
for i in range(13): y=2.3-.36*i; [b.ball('lamp@a:lamp',(s*o.wid(y)*.985,y,o.mid(y)+.02),.036*(1-.03*i),10,7,o.w,.6) for s in(1,-1)]
own(b,len(b.parts)-26); back(b,o,'dorsal@a:skin',-.85,-1.35,lambda u:.34*(1-.7*u),(-.3,1),(-.9,.5),7,.07,12,16,sweep=(0,-.25,0),wave=0.); spikes(b,o,'dorsal@b:horn',[-.2-.26*i for i in range(9)],lambda t:.24*(1-.5*t),.07,-.10); back(b,o,'dorsal@c:fin',1.3,-1.6,lambda u:.95*(.25+.75*math.sin(u*pi*.9+.15)),(.05,1),(-.9,.7),14,.03,20,54,spiny=.25)
fluke(b,'tail@a:skin',o,1.35,'flk'); fluke(b,'tail@b:fin',o,1.9,'flkb')
def sq(x,y,z): return smax(ell(x,y,z,(0,2.45,.34),(.50,.78,.50)),y-3.12,.12)-.01*np.sin(y*21+np.sin(z*9)*1.5)*ss(3.0,2.5,y)
b.sculpt('square@a:skin',sq,(-.6,1.55,-.25),(.6,3.3,.95),.04,2600,True,w='head',st=lambda v:np.stack([np.clip((3.1-v[:,1])/6.2,0,1),np.arctan2(v[:,2]-.2,np.abs(v[:,0]))/pi+.5],1)); own(b,len(b.parts)-1)
b.breed(ao=.6)
