"""MOTH: a rug with an errand. Broad dusty wings with eyes on them, a fur collar, feelers like combs. Round wings, tailed wings, wings like dead leaves, or narrow ones for going fast."""
from dry import *
b=Dry('moth','moth',len=1.5,mouth=[.62,-.06],bare=['streamer','lamp','crown'],wings='wing')
T=[(.66,.03,.03,.03,-.03),(.60,.095,.085,.085,-.01),(.48,.120,.115,.110,.0),(.36,.125,.130,.120,.01),(.18,.185,.190,.170,.01),(-.02,.180,.185,.165,.0),(-.18,.140,.150,.140,-.02),(-.36,.150,.155,.145,-.05),(-.58,.115,.115,.110,-.09),(-.76,.060,.060,.060,-.12),(-.84,.012,.015,.015,-.13)]
o=fish(b,T,2.05,extra=lambda d,x,y,z:d-.010*np.sin((y)*42)*ss(-.12,-.2,y),neck=(.36,.46),root=.10,nsp=3,h=.0115,tris=6000); n0=len(b.parts); eye(b,(.092,.555,.02),.060,(1,.35,.15),'head',0,22,14)
def edge(L): return path([A(*q) for q in L],25)
def wing(v,fl,ft,hl,ht):
    for nm,ld,tr,rt,z in((f'wing',fl,ft,(.12,.16,.10),.10),(f'hind',hl,ht,(.12,-.04,.08),.085)):
        a,c=edge(ld),edge(tr); u=np.linspace(0,1,25); V_=np.linspace(0,1,15); P=np.array([[a[i]*(1-q)+c[i]*q+A(0,0,.030*math.sin(q*pi)*(1-u[i])+.05*u[i]**2+.012*math.sin(q*22+u[i]*3)*u[i]*q) for i in range(25)] for q in V_]); n=nm+v+'_R'; m=a*.5+c*.5; b.chain(n,[A(*rt),m[8],m[16],m[24]],'root'); al=b.along(n)
        def w(x,al=al,rt=rt): k=ss(.0,.14,np.linalg.norm(x-A(*rt),axis=1)); o_=al(x); o_={q:c_*k for q,c_ in o_.items()}; o_['root']=o_.get('root',0)+1-k; return o_
        b.at=A(*rt); b.sheet(f'wing@{v}:wing',P,.0055,w,1.6,np.stack(np.broadcast_arrays(u[None],V_[:,None]),-1)); b.at=None; auto(b,{n:'wing'})
z=.10
wing('a',[(.12,.24,z),(.50,.52,z),(.98,.66,z),(1.28,.52,z)],[(.12,.0,z),(.45,-.08,z),(.90,.0,z),(1.24,.20,z)],[(.12,.04,z),(.45,.02,z),(.80,-.04,z),(1.0,-.24,z)],[(.10,-.22,z),(.28,-.62,z),(.58,-.76,z),(.90,-.58,z)])
wing('b',[(.12,.24,z),(.45,.60,z),(.85,.86,z),(1.20,.88,z)],[(.12,.02,z),(.45,.06,z),(.80,.22,z),(1.10,.54,z)],[(.12,.04,z),(.42,.06,z),(.68,-.05,z),(.60,-1.10,z)],[(.10,-.22,z),(.18,-.60,z),(.36,-.86,z),(.52,-1.30,z)])
wing('c',[(.12,.24,z),(.52,.36,z),(1.05,.40,z),(1.40,.16,z)],[(.12,-.02,z),(.50,-.22,z),(.82,-.18,z),(1.18,-.26,z)],[(.12,.0,z),(.42,-.08,z),(.70,-.22,z),(.80,-.46,z)],[(.10,-.22,z),(.22,-.52,z),(.44,-.55,z),(.62,-.78,z)])
wing('d',[(.12,.26,z),(.60,.40,z),(1.10,.36,z),(1.62,.10,z)],[(.12,.04,z),(.50,.04,z),(.95,.06,z),(1.58,.02,z)],[(.12,.02,z),(.36,-.02,z),(.62,-.12,z),(.80,-.30,z)],[(.10,-.16,z),(.24,-.34,z),(.44,-.40,z),(.72,-.40,z)])
# feelers: combs, or clubs
b.at=A(.05,.58,.09); P=path([(.05,.58,.09),(.16,.74,.18),(.32,.88,.20),(.46,.92,.14)],22); b.chain('fe_R',[P[0],P[7],P[14],P[21]],'head'); wf=b.along('fe_R'); b.tube('feel@a:string',P,np.linspace(.012,.004,22),6,wf,.4); d=unit(np.gradient(P,axis=0))
for s in(1,-1):
    for i in range(2,22): e=unit(np.cross(d[i],[0,0,1]))*s; l=.115*math.sin(min(1,(i-1)/20*.95+.12)*pi)**.7; b.spike('feel@a:string',tuple(P[i]),tuple(P[i]+e*l+d[i]*l*.5),.0045,(0,0,.006),4,3,wf,.25)
b.tube('feel@b:string',P,np.interp(np.linspace(0,1,22),[0,.7,.88,1],[.009,.007,.022,.008]),7,wf,.5); b.at=None; auto(b,{'fe_R':'feel'})
for i,(y,x,l) in enumerate([(.30,.10,.30),(.14,.13,.34),(-.02,.12,.38)]): limb(b,'leg:shell',f'leg_{i}_R',[(x,y,-.12),(x+.10,y+.03,-.12-l*.35),(x+.06,y+.10-.10*i,-.12-l),(x+.10,y+.16-.16*i,-.14-l*1.25)],(.022,.018,.013,.004),'root','leg',k=7)
b.at=A(.05,-.70,-.10); P=path([(.04,-.74,-.11),(.10,-1.15,-.16),(.22,-1.65,-.12),(.20,-2.20,-.20)],26); b.chain('stm_R',[P[0],P[8],P[17],P[25]],'spine_02'); b.sheet('streamer@a:wing',np.array([[P[i]+A(x*(.012+.040*(i/25)**3),0,0) for x in np.linspace(-1,1,5)] for i in range(26)]),.004,b.along('stm_R'),.5,np.stack(np.broadcast_arrays(np.linspace(0,1,26)[:,None],np.linspace(.3,.7,5)[None]),-1)); b.at=None; auto(b,{'stm_R':'tail'})
b.at=A(.05,.62,.10); [b.spike('crown@a:horn',(.05,.60,.08),(.05+.10*i,.72+.03*i,.26-.05*i),.014,(0,.02,0),6,5,'head',.4) for i in range(3)]; b.at=None
lr(b,n0); b.at=A(0,.62,-.05); P=path([(0,.62,-.04),(0,.72,-.10),(0,.74,-.20),(0,.68,-.24),(0,.64,-.18),(0,.68,-.15)],24); b.tube('tongue:string',P,np.linspace(.014,.007,24),6,'head',.4); b.at=None
for i in range(4): y=-.24-.14*i; b.ball('lamp@a:lamp',(0,y,o.bot(y)+.01),.034,10,7,o.w,.5); own(b,len(b.parts)-1)
b.fur('fur:fur',0,2300,lambda q:np.interp(q[:,1],[-.8,-.3,.0,.30,.5],[.09,.10,.17,.20,.10]),.0095,lay=(0,-1,-.1),stand=.45,where=lambda c:np.clip((.60-c[:,1])/.12,0,1),clump=.12); b.fur('ruff@a:fur',0,700,.26,.011,lay=(0,.5,.6),stand=.75,where=lambda c:((c[:,1]>.22)&(c[:,1]<.42)).astype(float),seed=4); b.meta['bare'].append('ruff'); b.breed(ao=.25)
