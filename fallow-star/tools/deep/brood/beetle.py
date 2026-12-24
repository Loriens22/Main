"""BEETLE: a chest of drawers with legs under it. The two halves of the lid lift when it means it; horns for those who argue, antlers for those who win, a row of knobs, a fringe."""
from dry import *
b=Dry('beetle','beetle',len=2.1,mouth=[1.02,-.10],legs=6,bare=['horn','knob','spine','lamp','tuft'],frame='body')
b.bone('root',(0,0,0),(0,.4,0)); b.bone('neck',(0,.42,.02),(0,.72,0),'root'); b.bone('head',(0,.76,-.02),(0,1.0,-.06),'neck'); b.bone('case_R',(.05,.40,.26),(.10,-.55,.30),'root'); b.bone('case_L',(-.05,.40,.26),(-.10,-.55,.30),'root'); b.bone('fly_R',(.10,.30,.18),(.22,-.6,.18),'root'); b.bone('fly_L',(-.10,.30,.18),(-.22,-.6,.18),'root'); st=skst(1.05,-1.05,.0)
T=[(.50,.40,.20,.18,.0),(.40,.47,.22,.21,.0),(.10,.50,.24,.23,.0),(-.30,.47,.22,.22,.0),(-.65,.37,.17,.17,.0),(-.92,.20,.10,.10,-.02),(-1.02,.04,.04,.04,-.03)]
b.sculpt('body:shell',lambda x,y,z:body(T,2.1)(x,y,z)-.010*np.sin(y*30)*(z<.05),(-.6,-1.1,-.34),(.6,.6,.36),.0155,3600,True,w='root',st=st); own(b,0)
f=lambda x,y,z:smax(ell(x,y,z,(0,.66,.02),(.45,.27,.235)),-(z+.14),.05)-.010*np.exp(-((y-.47)/.02)**2)-.012*np.exp(-(np.abs(x)/.02)**2)*(z>0)-.018*np.exp(-(((np.abs(x)-.24)/.07)**2+((y-.62)/.10)**2))*(z>0)
b.sculpt('body:shell',f,(-.55,.34,-.26),(.55,1.0,.34),.0125,4200,True,w='neck',st=st); own(b,1)
f=lambda x,y,z:smin(ell(x,y,z,(0,.93,-.03),(.20,.155,.125)),smax(ell(x,y,z,(0,1.04,-.07),(.15,.10,.05)),-(z+.10),.02),.05)
b.sculpt('head:shell',f,(-.3,.74,-.22),(.3,1.2,.16),.0105,2400,True,w='head',st=st); own(b,2); n0=len(b.parts)
eye(b,(.165,.965,.02),.062,(.9,.35,.35),'head',.0,20,12)
# the lids: smooth, ribbed, or with drawers in them
W=lambda t:.545*math.sin(min(1,t*.80+.30)*pi*.98/1.0)**.62*(1-.10*t) if t<.995 else .06; H=lambda t:.335*math.sin(min(1,.40+.60*t)*pi)**.55+.02; ys=np.linspace(.44,-1.10,26)
W=lambda t:.545*(1-max(0,(t-.45)/.55)**2.3)**.55*(.86+.14*min(1,t/.2))+.015; H=lambda t:.345*(1-max(0,(t-.35)/.65)**2.2)**.5*(.80+.20*min(1,t/.25))+.02
half(b,'case@a:shell',ys,W,H,-.005,.015,1.78,.020,'case_R',st,19,0,lambda t,u:.010*math.sin(u*pi*7)**2*math.sin(t*pi)**.4)
half(b,'case@b:shell',np.linspace(.44,-1.10,60),W,H,-.005,.015,1.78,.020,'case_R',st,17,0,lambda t,u:.028*abs(math.sin(t*pi*7))**.5-.02)
half(b,'case@c:shell',np.linspace(.44,-1.26,30),lambda t:W(t*.92)*.80,lambda t:H(t*.90)*.86,-.005,.015,1.78,.020,'case_R',st,15,0,lambda t,u:.016*math.cos(t*pi*24)*math.cos(u*pi*8))
for i in range(5): # knobs on the drawers
    t=.13+.17*i; y=.44-1.54*t; a=.62; p=A(math.sin(a)*W(t),y,math.cos(a)*H(t)); n=unit(A(math.sin(a),0,math.cos(a)*1.4)); b.tube('knob@a:horn',np.array([p-n*.02,p+n*.025]),.016,8,'case_R',.3); own(b,len(b.parts)-1); b.ball('knob@a:gem',tuple(p+n*.055),.036,12,8,'case_R',.5,ax=tuple(n)); own(b,len(b.parts)-1)
for i in range(9): t=.10+.095*i; a=1.0-.28*(i%2); p=A(math.sin(a)*W(t),.44-1.54*t,math.cos(a)*H(t)); n=unit(A(math.sin(a),-.5,math.cos(a)*1.3)); b.spike('spine@a:horn',tuple(p-n*.02),tuple(p+n*(.17+.06*math.sin(i*2))),.028,(0,-.02,0),7,6,'case_R',.8); own(b,len(b.parts)-1)
# wings folded under them
wp=np.array([[(.10+.30*u*math.sin(min(1,t+.12)*pi*.8),.34-1.35*t,.245-.05*u-.02*math.sin(u*9)) for u in np.linspace(0,1,7)] for t in np.linspace(0,1,16)]); b.sheet('wing:web',wp,.004,'fly_R',.6); own(b,len(b.parts)-1)
# jaws: nippers, or antlers
b.bone('jaw_R',(.10,1.03,-.07),(.14,1.25,-.07),'head'); b.at=A(.10,1.02,-.07); b.grow('jaw_R',(.10,1.02,-.07),'jaw')
b.spike('jaw@a:horn',(.10,1.00,-.07),(.045,1.26,-.09),.040,(.085,.0,0),9,10,'jaw_R',.7,flat=.6); [b.spike('jaw@a:horn',(.150-.01*i,1.10+.05*i,-.08),(.09-.01*i,1.13+.05*i,-.085),.016,(0,0,0),6,4,'jaw_R',.4) for i in range(3)]
P=path([(.10,1.00,-.05),(.24,1.18,.02),(.30,1.42,.10),(.24,1.66,.15),(.13,1.80,.14)],30); q=np.linspace(0,1,30); b.tube('jaw@b:horn',P,.050*(1-.78*q**1.6)+.012*np.exp(-((q-.55)/.06)**2),10,'jaw_R',1.,flat=.042*(1-.72*q)); [b.spike('jaw@b:horn',tuple(P[k]),tuple(P[k]+A(-l,.10,.02)),.026,(0,.03,0),8,6,'jaw_R',.6) for k,l in((9,.07),(15,.15),(21,.08),(25,.06))]; b.at=None
b.at=A(0,1.0,.03); P=path([(0,.98,.04),(0,1.12,.16),(0,1.16,.36),(0,1.02,.58)],26); q=np.linspace(0,1,26); b.tube('horn@a:horn',P,.062*(1-q**1.7)+.006,12,'head',1.); b.at=A(0,.78,.22); P=path([(0,.66,.20),(0,.86,.40),(0,1.18,.44),(0,1.50,.30)],28); q=np.linspace(0,1,28); b.tube('horn@b:horn',P,.085*(1-q**1.5)+.008,12,'neck',1.); [b.spike('horn@b:horn',(s*.05,1.10,.43),(s*.16,1.24,.46),.026,(0,0,.02),7,6,'neck',.6) for s in(1,-1)]; b.spike('horn@b:horn',(0,1.02,.0),(0,1.44,.12),.050,(0,.05,-.08),10,12,'head',.6); b.at=None
# feelers: a little fan of leaves, or whips
b.at=A(.15,1.02,-.0); c=[(.15,1.02,.0),(.24,1.12,.05),(.32,1.20,.04)]; b.chain('fe_R',c,'head'); wf=b.along('fe_R'); b.tube('feel@a:string',path(c,8),.013,7,wf,.4)
for i in range(4): g=-.5+.34*i; e=A(.32,1.20,.04); b.spike('feel@a:horn',tuple(e-A(.012*i,.012*i,0)),tuple(e+A(math.cos(g)*.13,math.sin(g)*.13+.05,.015)),.020,(0,0,.01),7,6,'fe_R_01',.35,flat=.45)
b.at=None; feelers(b,'feel@b:string','fl_R',(.15,1.02,.0),(.55,1,.25),1.05,.014,'head','feel',4,.5,.7,22,26)
prof=[(0,0),(.16,.05),(.52,.20),(.80,-.06),(1.0,-.30)]; legs3(b,[((.26,.62,-.12),.75,.62,(.055,.060,.046,.032,.012),prof),((.34,.12,-.13),.02,.68,(.060,.066,.048,.034,.012),prof),((.30,-.22,-.13),-.72,.80,(.060,.068,.050,.034,.012),prof)],spikes=3,sp=.09,k=11)
for i in range(14): y=.36-.095*i; b.ball('lamp@a:lamp',(.47*math.sin(min(1,(y+1.2)/1.1)*pi/2),y,-.11),.020,8,5,'root',.4); own(b,len(b.parts)-1)
b.fur('tuft@a:fur',[1],420,.15,.007,lay=(0,-.6,.5),stand=.55,where=lambda c:(np.abs(c[:,0])<.40)*(c[:,2]>-.02)*(c[:,0]>=0)); b.fur('fringe:fur',[0],420,.13,.006,lay=(0,-.7,-.6),stand=.45,where=lambda c:(c[:,2]<.04)*(c[:,0]>.05)); lr(b,n0); b.meta['foot']=-.44; b.breed(ao=.25)
