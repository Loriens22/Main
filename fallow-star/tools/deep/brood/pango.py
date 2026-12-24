"""PANGO: an artichoke that walks. Scales laid like slates from its forehead to the end of its tail; a nose for keyholes; rolls up into a door knob when addressed."""
from dry import *
b=Dry('pango','roll',len=3.0,mouth=[1.12,-.14],legs=4,bare=['spike','lamp','ear'],tails='tail')
T=[(1.16,.022,.022,.022,-.13),(1.06,.045,.045,.042,-.12),(.92,.085,.085,.070,-.08),(.78,.120,.125,.095,-.03),(.62,.150,.160,.130,.0),(.38,.215,.220,.200,.02),(.05,.275,.290,.240,.02),(-.28,.270,.280,.230,.0),(-.55,.205,.200,.165,-.05),(-.90,.155,.140,.105,-.10),(-1.35,.110,.090,.070,-.14),(-1.75,.055,.045,.040,-.16),(-1.85,.015,.015,.015,-.16)]
o=fish(b,T,2.1,neck=(.58,.70),root=.30,nsp=8,h=.0135,tris=7500); n0=len(b.parts); eye(b,(.090,.860,-.010),.026,(.9,.4,.3),'head',.35,14,9)
quad(b,{'leg_0_R':([(.18,.34,-.10),(.24,.30,-.26),(.21,.42,-.40),(.22,.50,-.47)],(.090,.066,.050,.044),'root'),'leg_1_R':([(.20,-.32,-.10),(.28,-.20,-.26),(.25,-.40,-.40),(.26,-.32,-.47)],(.110,.080,.056,.050),'spine_02')},part='leg',k=11)
for i,c in enumerate([(.22,.50,-.455),(.26,-.32,-.455)]):
    b.at=A([.18,.20][i],[.34,-.32][i],-.10); [b.spike('leg:horn',(c[0]+(j-1)*.028,c[1]+.01,c[2]),(c[0]+(j-1)*.040,c[1]+[.20,.10][i],c[2]-.02),.020,(0,.0,.03),7,6,f'leg_{i}_R_02',.4) for j in range(3)]; b.at=None
b.at=A(.10,.72,.05); b.sheet('ear@a:skin',np.array([[(.11+.10*q,.70-.05*q+.09*x*math.sin(min(1,q*.9+.1)*pi)**.5,.06+.12*q) for x in np.linspace(-1,1,9)] for q in np.linspace(0,1,8)]),.012,'head',.5); b.at=None; lr(b,n0)
# the slates: rows round the body, each over the next
S_=curve if 0 else None; n=0
def scales(v,rows,L,W,lift,cls='shell',curl=0.,rag=0.):
    rg=np.random.default_rng(7)
    for i,y in enumerate(rows):
        w,tp,bt,md=o.wid(y),o.top(y),o.bot(y),o.mid(y); ht=(tp-md); m=max(3,int(round((w+ht)*pi*.62/W(y)))); 
        for j in range(m):
            u=(j+.5*(i%2))/m; a=-1.85+3.7*u; 
            if abs(a)>1.88: continue
            H=ht if math.cos(a)>0 else md-bt; c=A(math.sin(a)*w,y,md+math.cos(a)*H); n_=unit(A(math.sin(a)/w,0,math.cos(a)/H)); d=unit(A(0,-1,0)+n_*lift); x=unit(np.cross(n_,d)); l=L(y)*(1+rag*(rg.random()-.5)); q=np.linspace(0,1,7); P=np.array([[c-n_*.012+d*l*t+x*s*W(y)*.62*(math.sin(min(1,t*.62+.38)*pi)**.55 if t<1 else .05)+n_*(-.030*s*s*(1-t)+curl*t*t+.012*(1-abs(s))) for s in np.linspace(-1,1,5)] for t in q]); own_=len(b.parts); b.sheet(f'scale@{v}:{cls}',P,.013,o.w,.42,np.stack(np.broadcast_arrays(.02+.96*((1.16-y)/3.0)+0*q[:,None],np.full((1,5),.5+.5*math.cos(a)*.98)),-1)); own(b,own_)
Y=[]; y=.88
while y>-1.76: Y.append(y); y-=.050+.075*min(1,(.95-y)/.6)*(1 if y>-1. else .75)
Lx=lambda y:.10+.17*min(1,max(0,(.95-y)/.6))*(1 if y>-.7 else max(.45,1-(-.7-y)*.5)); Wx=lambda y:.055+.10*min(1,max(0,(.95-y)/.6))*(1 if y>-.7 else max(.5,1-(-.7-y)*.45))
scales('a',Y,Lx,Wx,.16); scales('b',Y[::1],lambda y:Lx(y)*.86,lambda y:Wx(y)*.72,.42,'shell',.05,.5)
for i,y in enumerate(np.linspace(.45,-1.5,14)): b.spike('spike@a:horn',(0,y,o.top(y)),(0,y-.14,o.top(y)+.24*(1-i/18)),.034,(0,-.03,0),7,6,o.w,.4); own(b,len(b.parts)-1); b.ball('lamp@a:lamp',(0,y,o.bot(y)-.004),.024,8,5,o.w,.3); own(b,len(b.parts)-1)
b.fur('under:fur',0,800,.09,.007,lay=(0,-1,-.3),stand=.35,where=lambda c:(c[:,2]<np.interp(c[:,1],[-1.8,0,1.2],[-.17,-.10,-.14])).astype(float)); b.meta['foot']=-.48; b.breed(ao=.25)
