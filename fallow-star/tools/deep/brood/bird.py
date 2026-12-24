"""BIRD: poultry, in the wide sense. Long legs or short, a neck that asks a question, a beak for the job in hand; feathers one by one; a tail like a fan, a train, a bustle or an exclamation."""
from dry import *
b=Dry('bird','bird',len=2.4,mouth=[1.30,.62],legs=2,bare=['crest','wattle','lamp','spur2'],wings='wing')
T=[(.46,.06,.06,.06,.10),(.36,.14,.15,.15,.08),(.16,.215,.225,.225,.05),(-.10,.245,.235,.250,.03),(-.36,.210,.200,.205,.03),(-.58,.120,.120,.120,.06),(-.72,.04,.05,.05,.09)]
bd=body(T,2.1); NK=[(0,.34,.10),(0,.50,.26),(0,.54,.46),(0,.62,.62),(0,.74,.70)]; Np=path(NK,30); nr=np.interp(np.linspace(0,1,30),[0,.2,.6,1],[.125,.095,.070,.066])
def f(x,y,z):
    d=bd(x,y,z)
    for i in range(0,29,3): j=min(29,i+3); d=smin(d,rc(x,y,z,tuple(Np[i]),tuple(Np[j]),nr[i],nr[j]),.035)
    return smin(d,ell(x,y,z,(0,.80,.72),(.092,.125,.092)),.03)
b.bone('root',(0,0,.05),(0,.30,.08)); b.chain('neck',[Np[0],Np[8],Np[15],Np[22]],'root'); b.bone('head',tuple(Np[23]),(0,.92,.71),'neck_02'); b.chain('spine',[(0,-.10,.04),(0,-.38,.04),(0,-.66,.07)],'root'); nw=b.along('neck'); sw=b.along('spine'); st=lambda v:np.stack([np.clip((.95-v[...,1])/1.75,0,1),np.clip(np.arctan2(v[...,2]-np.interp(v[...,1],[-.7,.3,.5,.9],[.05,.06,.30,.70]),np.abs(v[...,0]))/pi+.5,0,1)],-1).reshape(-1,2)
def W(v): n=ss(.02,.12,(v[:,1]-.36)*.6+(v[:,2]-.16)*.8); h=ss(.60,.72,v[:,1]+(v[:,2]-.66)*.3)*(v[:,2]>.5); s=ss(-.02,-.25,v[:,1]); o_={a:c*n*(1-h) for a,c in nw(v).items()}; [o_.__setitem__(a,c*s*(1-n)) for a,c in sw(v).items()]; o_['head']=h; o_['root']=(1-n)*(1-s)*(1-h); return o_
b.sculpt('body:skin',f,(-.34,-.80,-.28),(.34,1.0,.90),.0125,8000,True,w=W,st=st); own(b,0); n0=len(b.parts); eye(b,(.072,.845,.745),.030,(.95,.3,.15),'head',.22,16,10)
S,E_,H=[A(*q) for q in((.19,.18,.12),(.29,-.06,.16),(.27,-.40,.10))]; b.chain('wing_R',[S,E_,H,(.20,-.78,.08)],'root'); ww=b.along('wing_R'); b.at=S
for lay,(n,L,wd) in enumerate([(13,.52,.058),(11,.32,.056),(9,.18,.052)]):
    for i in range(n): t=i/(n-1); p=S*(1-t)+(E_*.6+H*.4)*t+A(.012*lay+.012,0,.07-.13*(1-t)*1.0+.16*(t-.5)*0-.03*lay+.02); d=unit(A(.02,-1,-.10+.16*(t-.5))); b.feather('wing:plume',tuple(p+A(0,.04,.11*(.5-t)*2*.7)),tuple(p+A(0,.04,.11*(.5-t)*2*.7)+d*L*(.8+.35*t)),wd,ww,.005,.0,7,3,up=(1,0,.15),dens=.5)
b.at=None; auto(b,{'wing_R':'wing'})
p=A(.13,.0,-.12); limb(b,'leg:skin','leg_0_R',[p,p+A(.02,-.06,-.22),p+A(.02,-.02,-.62),p+A(.02,.04,-.96)],(.085,.045,.024,.022),'root','leg',k=9,cuff=.10,neck=.9); b.at=p; c=p+A(.02,.04,-.965)
for a,l in((-.5,.24),(0,.28),(.5,.24),(pi,.14)): d=A(math.sin(a),math.cos(a),0); b.tube('leg:skin',path([c,c+d*l*.5+A(0,0,.02),c+d*l+A(0,0,-.01)],8),np.linspace(.022,.012,8)*(1+.12*np.abs(np.sin(np.arange(8)*2))),7,'leg_0_R_02',.4); b.spike('leg:horn',tuple(c+d*l),tuple(c+d*(l+.07)+A(0,0,-.012)),.012,(0,0,.012),6,4,'leg_0_R_02',.2)
b.spike('spur2@a:horn',tuple(p+A(.02,-.0,-.76)),tuple(p+A(.02,-.18,-.70)),.020,(0,0,-.02),7,6,'leg_0_R_02',.3); b.at=None; lr(b,n0)
BK=[('a',[(0,.90,.725),(0,1.0,.72),(0,1.08,.68)],[.050,.036,.006]),('b',[(0,.90,.72),(0,1.10,.72),(0,1.34,.60),(0,1.50,.40)],[.040,.026,.018,.006]),('c',[(0,.90,.72),(0,1.14,.705),(0,1.42,.70)],[.042,.030,.052]),('d',[(0,.89,.735),(0,1.04,.77),(0,1.17,.71),(0,1.19,.60)],[.066,.075,.050,.010])]
b.bone('jaw',(0,.88,.695),(0,1.05,.67),'head'); b.at=A(0,.89,.71)
for v,P,r in BK:
    Q=path(P,22); R=np.interp(np.linspace(0,1,22),np.linspace(0,1,len(r)),r); b.tube(f'beak@{v}:horn',Q+A(0,0,.010),R,12,'head',.8,flat=R*(.34 if v=='c' else .72) if v!='d' else R*.9,up=(1,0,0) if v=='c' else None); b.tube(f'beak@{v}:horn',Q*[1,.985,1]+A(0,.012,-.022-(.012 if v=='d' else 0)),R*.74,10,'jaw',.5,flat=R*(.28 if v=='c' else .5) if v!='d' else R*.6,up=(1,0,0) if v=='c' else None)
b.at=None; b.grow('jaw',(0,.89,.71),'beak')
b.at=A(0,.80,.80); 
for i in range(6): t=i/5; b.feather('crest@a:plume',(0,.84-.10*t,.80),(.0+.03*(i%2-.5),.80-.42*t,1.10-.10*t+.05*math.sin(t*pi)),.024,'head',.004,.10,7,3,up=(1,0,0),dens=.4)
b.sheet('crest@b:gum',np.array([[(.0,.92-.26*u,.785+.02*math.sin(u*pi)+q*(.085+.05*abs(math.sin(u*pi*2.5+.4)))) for u in np.linspace(0,1,21)] for q in np.linspace(0,1,5)]),.020,'head',.5)
for i in range(7): a=-.9+.3*i; b.tube('crest@c:string',path([(0,.78,.80),(math.sin(a)*.10,.72,.98),(math.sin(a)*.20,.64,1.12)],10),.0055,5,'head',.2); b.ball('crest@c:gem',(math.sin(a)*.20,.64,1.13),.022,9,6,'head',.2)
b.at=None; b.chain('wtl',[(0,.92,.67),(0,.93,.56),(0,.92,.44)],'jaw'); b.at=A(0,.92,.68); [b.sheet('wattle@a:gum',np.array([[(s*.022+.008*x,.93+.045*x*math.sin(min(1,q*.8+.15)*pi)**.5,.68-.22*q) for x in np.linspace(-1,1,7)] for q in np.linspace(0,1,9)]),.014,b.along('wtl'),.4) for s in(1,-1)]; b.at=None; auto(b,{'wtl':'wattle'})
b.chain('tl',[(0,-.64,.09),(0,-.86,.14),(0,-1.10,.16)],'spine_01'); wt=b.along('tl'); b.at=A(0,-.62,.09)
for i in range(13): u=-1+i/6; b.feather('tail@a:plume',(u*.04,-.60,.10),(u*.46,-1.04+.16*u*u,.42-.32*abs(u)**1.5),.050,wt,.005,-.05,8,3,up=(0,.6,1),dens=.6)
for i in range(9): u=-1+i/4; b.feather('tail@b:plume',(u*.04,-.60,.10),(u*.20,-1.70-.35*(1-abs(u)),-.42+.08*abs(u)),.044,wt,.005,.10,12,3,up=(0,.3,1),dens=.7); b.ball('tail@b:gem',(u*.20,-1.70-.35*(1-abs(u)),-.41+.08*abs(u)),.034,9,6,wt,.2,sq=(1,1,.3))
for i in range(11): u=-1+i/5; b.feather('tail@c:plume',(u*.05,-.58,.12),(u*.24,-.62-.12*(1-abs(u)),.78-.18*abs(u)),.046,wt,.005,-.22,8,3,up=(0,1,.2),dens=.55)
for i in range(16): u=-1+i/7.5; b.feather('tail@d:plume',(u*.10,-.50,.06),(u*.30,-.92+.10*abs(u),-.10+.05*math.sin(i*2)),.040,wt,.005,.06,6,3,up=(0,.2,1),dens=.4)
b.at=None; auto(b,{'tl':'tail'}); rg=np.random.default_rng(4); p0=b.parts[0]; V0,N0=p0['v'],p0['n']; ok=np.nonzero((V0[:,2]<.62)&(V0[:,2]>-.24))[0]
for i in rg.choice(ok,330,replace=False): v,n=V0[i],N0[i]; bk=A(0,-1,-.35) if v[1]<.36 else A(0,-.25,-1); d=unit(bk-n*n.dot(bk)+n*.16); nk=v[2]>.3; b.at=v; b.feather('coat:plume',tuple(v-n*.004),tuple(v+d*(.075 if nk else .12)*(.8+.4*rg.random())),.018 if nk else .032,W,.003,-.04,4,3,up=tuple(n),dens=.30); b.at=None
for i in range(5): b.ball('lamp@a:lamp',(0,.20-.16*i,np.interp(.20-.16*i,[-.72,-.36,-.1,.16,.36],[.04,-.175,-.22,-.175,-.07])),.024,8,6,W,.3); own(b,len(b.parts)-1)
b.meta['foot']=-1.10; b.breed(ao=.25)
