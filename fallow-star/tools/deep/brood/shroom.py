"""SHROOM: a mushroom that got up. Walks on its roots with its hat on; gills it breathes through, a skirt it holds, a face well down where nobody looks. Round hat, pointed hat, a hat inside out, a hat with rain in it."""
from dry import *
b=Dry('shroom','amble',len=2.0,mouth=[.18,.05],axis='z',frame='stalk',legs=4,bare=['spot','bell','lamp'])
b.bone('root',(0,0,-.10),(0,0,.20)); b.chain('stem',[(0,0,.10),(0,0,.42),(0,0,.74)],'root'); b.bone('cap',(0,0,.74),(0,0,1.10),'stem_01'); sw=b.along('stem'); stz=lambda v:np.stack([np.clip((1.2-v[...,2])/1.9,0,1),np.clip(np.hypot(v[...,0],v[...,1])*1.6,0,1)],-1).reshape(-1,2); stc=lambda v:np.stack([np.clip(np.hypot(v[...,0],v[...,1])/.80,0,1),np.arctan2(v[...,0],v[...,1])/(2*pi)%1],-1).reshape(-1,2)
W=lambda v:(lambda k:{**{a:c*k for a,c in sw(v).items()},'root':1-k})(ss(.05,.25,v[:,2]))
b.sculpt('stalk:skin',lambda x,y,z:smin(rc(x,y,z,(0,0,.10),(0,0,.76),.200,.125),ell(x,y,z,(0,0,-.02),(.27,.27,.19)),.09)-.012*np.abs(np.sin(np.arctan2(x,y)*7+z*3))*ss(.0,.3,z)+.0,(-.36,-.36,-.28),(.36,.36,.92),.0135,4200,True,w=W,st=stz); own(b,0); n0=len(b.parts)
eye(b,(.085,.185,.20),.046,(.35,1,.05),'root',.36,18,11); b.at=A(0,.2,.05); b.spike('tooth:tooth',(.030,.225,.075),(.028,.235,.015),.014,(0,.01,0),5,4,'root',.2); b.at=None
for i,(a,L) in enumerate([(.72,.62),(-.72,.66)]): d=A(math.cos(a),math.sin(a),0); p=d*.16+A(0,0,-.08); limb(b,'leg:skin',f'leg_{i}_R',[p,p+d*.16*L+A(0,0,.03),p+d*.48*L+A(0,0,-.10),p+d*.72*L+A(0,0,-.36)],(.080,.066,.046,.030),'root','leg',k=9,cuff=.05,neck=.95); b.at=p; c=p+d*.72*L+A(0,0,-.35); [b.tube('leg:string',path([c,c+A(math.sin(q),math.cos(q),0)*.08+A(0,0,.01),c+A(math.sin(q),math.cos(q),0)*.18+A(0,0,-.03)],7),np.linspace(.018,.004,7),6,f'leg_{i}_R_02',.25) for q in np.linspace(-2.6,2.6,6)]; b.at=None
lr(b,n0); b.at=A(0,.2,.06); b.tube('mouth:gum',path([(-.07,.215,.075),(0,.24,.055),(.07,.215,.075)],9),.014,7,'root',.3); b.at=None
R=lambda x,y:np.hypot(x,y)
def cap(v,prof,under,wr=0.,k=72):
    S=np.array([[(math.sin(a)*r*(1+wr*math.sin(a*5+1)*(r>.35)),math.cos(a)*r*(1+wr*math.sin(a*5+1)*(r>.35)),z+wr*.5*math.sin(a*5)*(r>.35)*.6) for a in np.linspace(0,2*pi,k,endpoint=False)] for r,z in prof]); b.at=A(0,0,.80); loft(b,f'cap@{v}:skin',S,'cap',1.,stc(S),True)
    # gills: thin leaves from the stalk to the rim
    for i in range(k//2): a=i/(k//2)*2*pi; e=A(math.sin(a),math.cos(a),0); L=1. if i%2==0 else .55; g=np.linspace(0,1,8); r0=.12+(1-L)*.35; P=np.array([[e*(r0+(under[0]-r0)*q)+A(0,0,np.interp(r0+(under[0]-r0)*q,under[2],under[3])-under[1]*math.sin(q*pi)**.6*s-.004) for q in g] for s in(0,.5,1.)]); b.sheet(f'cap@{v}:fin',P,.006,'cap',.3,np.stack(np.broadcast_arrays(g[None],np.array([.2,.6,1.])[:,None]),-1))
    b.at=None
for v_ in 'ae': cap(v_,[(.03,1.18),(.16,1.165),(.36,1.09),(.54,.95),(.64,.80),(.655,.75),(.63,.735),(.40,.80),(.12,.84)],(.62,.075,[.12,.40,.63],[.84,.80,.735]))
cap('b',[(.02,1.62),(.05,1.52),(.12,1.30),(.24,1.06),(.42,.86),(.58,.72),(.60,.69),(.57,.70),(.36,.80),(.12,.86)],(.56,.060,[.12,.36,.57],[.86,.80,.70]))
cap('c',[(.03,.80),(.18,.82),(.40,.90),(.60,1.06),(.72,1.20),(.73,1.215),(.70,1.18),(.52,.94),(.32,.80),(.12,.74)],(.68,.055,[.12,.32,.52,.70],[.74,.80,.94,1.18]),.05)
cap('d',[(.03,.98),(.20,.97),(.36,.96),(.44,1.00),(.50,1.06),(.54,1.02),(.56,.90),(.53,.80),(.34,.79),(.12,.83)],(.52,.070,[.12,.34,.53],[.83,.79,.80]))
b.at=A(0,0,.66); a_=np.linspace(0,2*pi,61); b.sheet('skirt@a:web',np.array([[(math.sin(a)*(.13+.15*q),math.cos(a)*(.13+.15*q),.66-.20*q**1.4+.015*math.sin(a*11)*q) for a in a_] for q in np.linspace(0,1,8)]),.007,'stem_01',.7,np.stack(np.broadcast_arrays(np.linspace(0,1,61)[None],np.linspace(0,1,8)[:,None]),-1))
b.sheet('skirt@b:web',np.array([[(math.sin(a)*(.15+.42*q),math.cos(a)*(.15+.42*q),.74-.62*q**1.2+.03*math.sin(a*9)*q) for a in a_] for q in np.linspace(0,1,14)]),.006,'stem_01',1.,np.stack(np.broadcast_arrays(np.linspace(0,1,61)[None],np.linspace(0,1,14)[:,None]),-1)); b.at=None; b.meta['bare'].append('skirt')
rg=np.random.default_rng(6); b.meta['bare'].remove('spot')
for i in range(26): a,r=rg.uniform(0,2*pi),.60*math.sqrt(rg.random()); z=np.interp(r,[.03,.16,.36,.54,.64],[1.18,1.165,1.09,.95,.80]); b.at=A(0,0,.80); b.ball('cap@e:gem',(math.sin(a)*r,math.cos(a)*r,z-.004),.028+.040*rg.random(),9,6,'cap',.3,sq=(1,1,.55),ax=(0,0,1)); b.at=None
for i in range(9): a=i/9*2*pi; b.at=A(0,0,.8); e=A(math.sin(a)*.34,math.cos(a)*.34,0); q=.10+.10*(i%3); b.tube('lamp@a:string',np.array([e+A(0,0,.83),e+A(0,0,.76-q)]),.006,5,'cap',.2); b.ball('lamp@a:lamp',tuple(e+A(0,0,.74-q)),.028,9,6,'cap',.3); b.at=None
b.meta['foot']=-.47; b.breed(ao=.25)
