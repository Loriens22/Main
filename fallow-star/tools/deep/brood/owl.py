"""OWL: a clock face that turns to look. Real feathers, barred and frayed so that nothing hears them; a round face, a heart, or horns; it goes over like a door closing in another room."""
from dry import *
b=Dry('owl','owl',len=1.7,mouth=[.55,.0],bare=['lamp','streamer'],wings='wing')
T=[(.52,.12,.13,.13,.05),(.44,.20,.21,.20,.05),(.30,.225,.235,.225,.05),(.16,.200,.205,.205,.03),(.0,.235,.225,.250,.0),(-.24,.235,.215,.240,-.02),(-.48,.165,.150,.160,-.04),(-.66,.08,.07,.08,-.05),(-.74,.02,.02,.02,-.05)]
def ex(d,x,y,z):
    a=np.abs(x); r=np.hypot((a-.085)/.125,(z-.055)/.150); d=smax(d,-(ell(a,y,z,(.092,.555,.055),(.110,.10,.125))),.02); return d
o=fish(b,T,2.1,neck=(.10,.20),root=.05,nsp=2,h=.0115,tris=7000,extra=ex); n0=len(b.parts)
eye(b,(.090,.455,.070),.064,(.28,1,.05),'head',.20,28,16); 
# the face: feathers set in two dishes
for ring_,(R,n,l) in enumerate([(.075,20,.075),(.115,28,.085)]):
    for i in range(n):
        a=i/n*2*pi; c=A(.092+math.cos(a)*R*.62,.505-.02*ring_-.03*ring_,.060+math.sin(a)*R*.70)
        if c[0]<.004: continue
        d=A(math.cos(a),.16,math.sin(a)); b.at=c; b.feather('face:plume',tuple(c),tuple(c+unit(d)*l),.020,'head',.003,.10,5,3,up=(0,1,0),dens=.35); b.at=None
def ruff(v,f):
    for i in range(34): a=-pi/2+pi*(i+.5)/34; c=A(math.cos(a)*.200,.40,.05+math.sin(a)*.205); d=f(a); b.at=c; b.feather(f'disc@{v}:plume',tuple(c),tuple(c+d),.026,'head',.003,.12,5,3,up=(0,1,0),dens=.4); b.at=None
ruff('a',lambda a:A(math.cos(a)*.09,.05,math.sin(a)*.09)); ruff('b',lambda a:A(math.cos(a)*.09,.05,math.sin(a)*.09)*(1+1.1*max(0,math.sin(a*2-.5))**2)); 
for i in range(5): c=A(.10+.018*i,.36-.01*i,.24-.012*i); b.at=A(.13,.36,.22); b.feather('tuft@a:plume',tuple(c),tuple(c+A(.10+.03*i,-.02,.26-.05*i)),.024,'head',.004,.12,6,3,up=(0,1,0),dens=.4); b.at=None
b.meta['bare'].append('tuft')
# wings
S,E_,W_,TP=[A(*q) for q in((.19,.10,.10),(.52,.20,.16),(.92,.16,.17),(1.55,.02,.12))]; b.chain('wing_R',[S,E_,W_,W_*.4+TP*.6,TP],'root'); al=b.along('wing_R')
def wv(x): k=ss(.02,.20,x[:,0]-.12); q=al(x); q={a:c*k for a,c in q.items()}; q['root']=q.get('root',0)+1-k; return q
arm=path([S,E_,W_,W_*.4+TP*.6,TP],41); b.at=S; b.tube('wing:skin',arm[:34],np.linspace(.070,.012,34),9,wv,.6,flat=np.linspace(.045,.008,34))
def fan(v,n,L,ang,wd,lay=0):
    for i in range(n):
        t=i/(n-1); k=int(2+t*36); p=arm[k]; g=ang(t); d=A(math.sin(g),-math.cos(g),-.02); l=L(t); b.feather(f'wing@{v}:plume' if v else 'wing:plume',tuple(p+A(0,.0,.010*lay+.002*i)),tuple(p+d*l),wd(t),wv,.0045,-.05,8 if lay==0 else 6,3,dens=.75 if lay==0 else .5)
fan('a',20,lambda t:.42+.20*math.sin(t*pi*.8)+.10*t,lambda t:-.10+1.30*t**1.7,lambda t:.050-.012*t); fan('b',17,lambda t:.40+.55*t**1.3,lambda t:-.05+1.42*t**1.4,lambda t:.046-.018*t); 
fan('',17,lambda t:.27-.05*t,lambda t:.0+1.15*t**1.6,lambda t:.046-.012*t,1); fan('',15,lambda t:.15-.03*t,lambda t:.0+1.1*t**1.6,lambda t:.042-.012*t,2); b.at=None; auto(b,{'wing_R':'wing'})
limb(b,'leg:skin','ft_R',[(.10,-.20,-.20),(.12,-.16,-.36),(.12,-.12,-.52)],(.060,.040,.024),'root','leg',k=8); b.at=A(.10,-.20,-.20); toes(b,'leg:skin','leg:horn',(.12,-.12,-.53),(.1,1,-.3),3,.10,.018,'ft_R_01',.6,(0,0,-1),.6,7,3,.75,.6); toes(b,'leg:skin','leg:horn',(.12,-.13,-.53),(0,-1,-.3),1,.08,.018,'ft_R_01',.3,(0,0,-1),.6,7,3,.75,.6); b.at=None
lr(b,n0); b.at=A(0,.52,.03); b.spike('beak:horn',(0,.50,.045),(0,.565,-.055),.034,(0,.045,.02),9,8,'head',.7,flat=.8); b.at=None
b.chain('tl',[(0,-.62,-.05),(0,-.80,-.05),(0,-1.0,-.05)],'spine_01'); wt=b.along('tl'); b.at=A(0,-.60,-.05)
for i in range(11): u=-1+2*i/10; b.feather('tail@a:plume',(u*.05,-.58,-.04+.004*(5-abs(i-5))),(u*.32,-1.02+.07*u*u,-.06),.046,wt,.0045,-.03,8,3,dens=.7); b.feather('tail@b:plume',(u*.05,-.58,-.04+.004*(5-abs(i-5))),(u*.17,-1.12-.45*(1-abs(u))**1.5,-.08),.036,wt,.0045,-.03,9,3,dens=.7)
for s in(1,-1): b.feather('streamer@a:plume',(s*.03,-.62,-.05),(s*.16,-1.95,-.16),.030,wt,.004,.05,14,3,dens=.6)
b.at=None; auto(b,{'tl':'tail'})
# breast and back: small feathers laid like tiles
rg=np.random.default_rng(4); p0=b.parts[0]; V0,N0=p0['v'],p0['n']; ok=np.nonzero((V0[:,1]<.30)&(V0[:,1]>-.60))[0]; pick=rg.choice(ok,300,replace=False)
for i in pick: v,n=V0[i],N0[i]; d=unit(A(0,-1,0)-n*n.dot(A(0,-1,0))+n*.16); l=.115*(.8+.4*rg.random()); b.at=v; b.feather('coat:plume',tuple(v-n*.004),tuple(v+d*l),.030,'same' if 0 else o.w,.003,-.04,4,3,up=tuple(n),dens=.30); b.at=None
for i in range(5): b.ball('lamp@a:lamp',(0,.10-.13*i,o.bot(.10-.13*i)-.012),.024,8,6,o.w,.4); own(b,len(b.parts)-1)
b.breed(ao=.25)
