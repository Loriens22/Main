"""SNAKE: draught excluder. All neck. A hood with a mark on the back of it, a rattle, a pair of horns, a crest; it lies along the bottom of the door and does its job."""
from dry import *
b=Dry('snake','snake',len=5.6,mouth=[2.36,-.02],jaw=1,bare=['hood','horn','lamp','crest','frill'],tails='tail')
T=[(2.42,.04,.035,.035,.0),(2.34,.105,.075,.065,.0),(2.18,.165,.105,.080,.01),(2.02,.160,.105,.080,.01),(1.88,.105,.090,.080,.0),(1.70,.110,.105,.100,.0),(1.0,.150,.145,.130,.0),(.0,.175,.170,.150,.0),(-1.0,.150,.145,.130,.0),(-1.9,.095,.095,.085,.0),(-2.6,.045,.045,.045,.0),(-3.0,.018,.018,.018,.0),(-3.08,.006,.006,.006,.0)]
o=fish(b,T,2.1,jaw=dict(y=2.06,z=-.02,ang=.46,zm=lambda y:-.022-.010*np.sin((y-2.06)*9),wall=.022,deep=.04,tongue=None),brow=(.095,2.20,.085,.045,.08,.03),neck=(1.84,1.94),root=1.45,nsp=14,h=.0165,tris=11000,nk=(3,1.62)); n0=len(b.parts)
eye(b,(.118,2.215,.052),.036,(.9,.35,.3),'head',.22,18,11); b.at=A(.05,2.32,-.03); b.spike('tooth:tooth',(.055,2.315,-.028),(.050,2.345,-.150),.017,(0,.03,0),7,8,'head',.5); b.at=None
b.at=A(.08,2.16,.10); b.spike('horn@a:horn',(.085,2.17,.10),(.13,2.08,.27),.026,(0,.03,0),8,7,'head',.4); b.at=None
P=path([(.0,2.38,-.028),(.0,2.56,-.03),(.02,2.68,-.02),(.05,2.76,.0)],16); b.chain('lickr_R',[P[0],P[7],P[15]],'jaw'); b.at=P[0]; b.tube('tongue:gum',P,np.linspace(.010,.003,16),6,b.along('lickr_R'),.3); b.at=None; lr(b,n0)
nw=o.w; hy=np.linspace(1.95,1.18,20)
def hood(v,W,pat=0): 
    for s in(1,-1): P=np.array([[(s*(o.wid(y)*.8+W*math.sin(min(1,(1.95-y)/.77*.94+.04)*pi)**.75*q),y,o.mid(y)+.02-.05*q*q) for q in np.linspace(0,1,11)] for y in hy]); b.sheet(f'hood@{v}:skin',P,np.linspace(.05,.012,11)[None],nw,1.1,np.stack(np.broadcast_arrays(np.linspace(.12,.30,20)[:,None],np.linspace(.62,.80,11)[None]),-1)); own(b,len(b.parts)-1)
hood('a',.30); hood('b',.52)
a_=np.linspace(-2.3,2.3,41); b.at=A(0,1.92,0); b.sheet('frill@a:fin',np.array([[(math.sin(t)*(.09+.30*q*(1+.10*math.cos(t*16))),1.92-.10*q,.0+math.cos(t)*(.08+.30*q*(1+.10*math.cos(t*16)))) for t in a_] for q in np.linspace(0,1,10)]),.009,'head',.9,np.stack(np.broadcast_arrays(np.linspace(0,1,41)[None],np.linspace(0,1,10)[:,None]),-1)); b.at=None
back(b,o,'crest@a:fin',1.8,-2.4,lambda u:.20*math.sin(min(1,u*.92+.06)*pi)**.7+.02,cols=90,spiny=.2,wave=.02); spikes(b,o,'crest@b:horn',np.linspace(1.8,-2.2,34),lambda u:.13*(1-u)**.5+.03,.024)
b.at=A(0,-2.95,0)
for i in range(8): r=.075-.006*i; b.ball('tail@a:horn',(0,-2.92-.075*i,.0),r,14,8,'spine_13',.4,sq=(1.,.62,.8))
b.sculpt('tail@b:skin',lambda x,y,z:ell(x,y,z,(0,-3.14,.0),(.13,.20,.12))-.012*np.sin(y*40),(-.2,-3.4,-.2),(.2,-2.9,.2),.016,700,True,w='spine_13'); b.spike('tail@b:horn',(0,-3.30,0),(0,-3.62,.10),.040,(0,-.04,-.03),8,8,'spine_13',.4); b.spike('tail@c:horn',(0,-2.98,0),(0,-3.12,.0),.020,(0,0,0),6,4,'spine_13',.2); b.at=None
for i in range(18): y=1.3-.23*i; b.ball('lamp@a:lamp',(0,y,o.top(y)),.026,8,5,o.w,.3); own(b,len(b.parts)-1)
b.meta['foot']=-.15; b.breed(ao=.25)
