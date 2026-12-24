"""TOAD: a hassock with an opinion. Sits. A throat it blows up like a paper bag, eyes that sink when it swallows, horns over them, a back full of buttons, or a back full of somebody else's furniture."""
from dry import *
b=Dry('toad','toad',len=1.7,mouth=[.66,-.03],jaw=1,legs=4,bare=['horn','button','lamp','frill','stool'])
T=[(.72,.06,.03,.04,-.02),(.64,.22,.075,.10,-.01),(.48,.33,.150,.19,.0),(.28,.38,.215,.26,.01),(.0,.43,.275,.29,.0),(-.28,.40,.270,.27,-.02),(-.52,.28,.19,.20,-.05),(-.68,.10,.09,.10,-.09),(-.74,.02,.03,.03,-.10)]
def ex(d,x,y,z): a=np.abs(x); d=smin(d,ell(a,y,z,(.30,-.34,-.08),(.17,.26,.16)),.07); d=smin(d,ell(a,y,z,(.24,.18,.15),(.06,.16,.05)),.05); return d-.008*np.sin(x*31)*np.sin(y*27)*(z>.05)
o=fish(b,T,2.2,jaw=dict(y=.30,z=-.02,ang=.30,zm=lambda y:-.02+.02*np.cos((y-.4)*6),wall=.025,deep=.05,tongue=(0,.46,-.07,.13,.16,.02)),brow=(.215,.42,.165,.10,.11,.09),extra=ex,neck=(.10,.24),root=.0,nsp=2,h=.0135,tris=10000); n0=len(b.parts)
b.bone('sac',(0,.40,-.15),(0,.52,-.30),'jaw'); eye(b,(.245,.455,.205),.078,(.75,.45,.45),'head',.34,24,14)
limb(b,'leg:skin','leg_0_R',[(.30,.22,-.14),(.42,.12,-.26),(.38,.36,-.38),(.40,.44,-.44)],(.090,.062,.045,.036),'root','leg',k=11,cuff=.05,neck=.9); b.at=A(.30,.22,-.14); toes(b,'leg:skin','leg:skin',(.40,.44,-.435),(.15,1,0),4,.13,.020,'leg_0_R_02',.75,(0,0,-1),.1,7,3,.3,.5,.12); b.at=None
limb(b,'leg:skin','leg_1_R',[(.30,-.40,-.10),(.58,-.12,.02),(.44,-.56,-.22),(.56,-.24,-.42)],(.130,.085,.052,.040),'spine_00','leg',k=12,cuff=.05,neck=.9); b.at=A(.30,-.40,-.10)
c=A(.56,-.24,-.43); D=[A(math.sin(a),math.cos(a),0) for a in np.linspace(-.35,.95,5)]; [b.tube('leg:skin',path([c,c+d*.14+A(0,0,.018),c+d*.27+A(0,0,-.012)],8),np.linspace(.022,.012,8),7,'leg_1_R_02',.4) for d in D]; b.sheet('leg:fin',np.array([[c+(D[int(min(3,u))]*(1-(u-min(3,int(u))))+D[int(min(3,u))+1]*(u-min(3,int(u))))*(.03+.22*q*(1-.22*math.sin((u%1)*pi)))+A(0,0,-.004+.012*math.sin(q*pi)) for u in np.linspace(0,4,25)] for q in np.linspace(0,1,8)]),.007,'leg_1_R_02',.6); b.at=None
b.at=A(.24,.44,.25); b.spike('horn@a:horn',(.24,.44,.25),(.33,.40,.56),.050,(0,.02,0),10,8,'head',.6); b.at=None; lr(b,n0)
b.at=A(0,.42,-.17); b.sculpt('sac@a:skin',lambda x,y,z:ell(x,y,z,(0,.44,-.18),(.20,.17,.13)),(-.4,.1,-.5),(.4,.8,.1),.016,900,True,w='sac',st=lambda v:np.stack([np.full(len(v),.2),np.full(len(v),.25)],1)); b.sculpt('sac@b:skin',lambda x,y,z:ell(np.abs(x),y,z,(.22,.36,-.14),(.13,.13,.12)),(-.5,.1,-.5),(.5,.8,.1),.015,1100,True,w='sac',st=lambda v:np.stack([np.full(len(v),.2),np.full(len(v),.25)],1),keep=2); b.at=None; b.grow('sac',(0,.42,-.17),'sac')
rg=np.random.default_rng(5); V0,N0=b.parts[0]['v'],b.parts[0]['n']; ok=np.nonzero((V0[:,2]>.10)&(V0[:,1]<.30))[0]
for i in rg.choice(ok,26,replace=False): v,n=V0[i],N0[i]; b.at=v; b.ball('button@a:gem',tuple(v+n*.012),.040*(.6+.7*rg.random()),12,7,o.w,.5,sq=(1,1,.62),ax=tuple(n)); b.at=None
for i in rg.choice(ok,14,replace=False):
    v,n=V0[i],unit(N0[i]*.4+A(0,-.1,1)); H=.16+.20*rg.random(); b.at=v; b.tube('stool@a:gum',np.array([v-n*.02,v+n*H*.6,v+n*H]),np.array([.020,.015,.016]),8,o.w,.3); b.sculpt if 0 else b.ball('stool@a:skin',tuple(v+n*H),.085*(.6+.7*rg.random()),16,8,o.w,.5,sq=(1,1,.5),ax=tuple(n)); b.at=None
for i in range(6):
    for s in(1,-1): y=.18-.13*i; b.ball('lamp@a:lamp',(s*(o.wid(y)*.80),y,o.mid(y)+.55*(o.top(y)-o.mid(y))+.03),.026,9,6,o.w,.4); own(b,len(b.parts)-1)
rayfin(b,'frill@a:fin',[(math.sin(a)*.40*(1-.1*abs(math.cos(a))),-.06+math.cos(a)*-.58,-.10) for a in np.linspace(-2.2,2.2,33)],[(math.sin(a),math.cos(a)*-1.,-.25) for a in np.linspace(-2.2,2.2,33)],lambda u:.15,.010,None,o.w,9,80,wave=.25,ripple=11.); own(b,len(b.parts)-1)
b.meta['foot']=-.45; b.breed(ao=.3)
