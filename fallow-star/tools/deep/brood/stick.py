"""STICK: a coat stand that shifts its weight. Six legs too long to be quite serious about, a body like a turned rail; leaves, pegs, a knot in the wood that opens."""
from dry import *
b=Dry('stick','stick',len=3.2,mouth=[1.42,.02],legs=6,bare=['leaf','peg','lamp','tail','wing'])
T=[(1.50,.02,.03,.03,.02),(1.42,.055,.055,.055,.02),(1.28,.060,.062,.055,.02),(1.16,.040,.040,.040,.01),(.95,.050,.050,.050,.0),(.55,.052,.052,.052,.0),(.20,.066,.066,.066,.0),(-.10,.062,.062,.062,.0),(-.70,.056,.056,.056,.0),(-1.25,.046,.046,.046,.0),(-1.55,.030,.030,.030,.0),(-1.62,.008,.008,.008,.0)]
def ex(d,x,y,z): r=0; return d-.016*np.exp(-(((y-.90)/.03)**2))-.018*np.exp(-(((y-.20)/.035)**2))-.018*np.exp(-(((y+.10)/.035)**2))-.012*np.exp(-(((y+.62)/.03)**2))-.012*np.exp(-(((y+1.05)/.03)**2))-.006*np.sin(y*47+np.sin(np.arctan2(x,z)*2)*2)
o=fish(b,T,2.,extra=ex,neck=(1.10,1.20),root=.45,nsp=6,h=.0095,tris=6000,part='body:shell',pad=.05); n0=len(b.parts); eye(b,(.050,1.40,.045),.026,(.9,.5,.3),'head',.25,14,9)
feelers(b,'feel:string','fe_R',(.03,1.47,.05),(.30,1,.5),1.2,.010,'head','feel',4,.2,.5,26,24)
pr=[(0,0),(.08,.05),(.48,.46),(.90,-.20),(1.02,-.74)]
legs3(b,[((.045,.90,.0),.70,1.35,(.030,.034,.024,.019,.010),pr),((.055,.20,.0),.02,1.25,(.030,.034,.024,.019,.010),pr),((.055,-.10,.0),-.62,1.40,(.030,.034,.024,.019,.010),pr)],part='leg@a:shell',k=9,spikes=2,sp=.06)
for i,(y,a,L) in enumerate([(.90,.70,1.35),(.20,.02,1.25),(-.10,-.62,1.40)]): # knees with leaves on them
    d=A(math.cos(a),math.sin(a),0); p=A(.05,y,0); K=[p+d*L*x+A(0,0,z) for x,z in pr]; b.at=p
    for j,(u0,u1) in enumerate([(1,2),(2,3)]): c0,c1=K[u0],K[u1]; e=unit(np.cross(c1-c0,[0,0,1])); nm=f'leg_{i}_R_{u0:02d}'; b.sheet('leaf@a:leaf',np.array([[c0*(1-q)+c1*q+e*x*.115*math.sin(min(1,q*.95+.02)*pi)**.7+A(0,0,.012+.02*abs(x)) for x in np.linspace(-1,1,9)] for q in np.linspace(.02,.98,15)]),.007,nm,.6,np.stack(np.broadcast_arrays(np.linspace(0,1,9)[None],np.linspace(0,1,15)[:,None]),-1))
    b.at=None
P=np.array([[(x*.62*math.sin(min(1,q*.86+.10)*pi)**.6,.30-1.45*q,.07+.10*x-.03*x*x+.02*math.sin(q*19)*x) for x in np.linspace(0,1,9)] for q in np.linspace(0,1,20)]); b.sheet('wing@a:wing',P,.006,o.w,1.2,np.stack(np.broadcast_arrays(np.linspace(.1,1,20)[:,None],np.linspace(0,1,9)[None]),-1)); own(b,len(b.parts)-1); lr(b,n0)
for i in range(9): y=1.0-.27*i; s=1 if i%2 else -1; b.spike('peg@a:horn',(s*.03,y,.04),(s*.15,y+.02,.25),.026,(s*.05,0,-.03),8,7,o.w,.5); own(b,len(b.parts)-1); b.ball('peg@a:gem',(s*.15,y+.02,.265),.034,10,7,o.w,.4); own(b,len(b.parts)-1); b.ball('lamp@a:lamp',(0,y-.1,-.066),.022,8,6,o.w,.3); own(b,len(b.parts)-1)
b.at=A(0,-1.55,0); P=path([(0,-1.55,0),(0,-1.85,.10),(0,-2.05,.34),(0,-1.98,.62),(0,-1.78,.66)],24); b.chain('tail',[P[0],P[8],P[16],P[23]],'spine_05'); b.tube('tail@a:shell',P,np.linspace(.034,.012,24),9,b.along('tail'),.5); b.ball('tail@a:lamp',tuple(P[-1]),.048,12,8,'tail_02',.5); b.at=None; auto(b,{'tail':'tail'}); b.meta['foot']=-.75; b.breed(ao=.25)
