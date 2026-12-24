"""TRILO: a doorbell with legs. Three lobes, many hoops, crescent eyes; rolls up when spoken to. Fine-toothed hems, long cheek spines, a trident, or eyes on towers."""
from kin import *
b=Brood('trilo','trilo',len=1.9,mouth=[.70,-.10],bare=['trident','spine'])
b.bone('root',(0,.30,0),(0,.72,0)); N=11; ys=np.linspace(.26,-.72,N+1); b.chain('spine',[(0,y,0) for y in ys]+[(0,-.95,-.01)],'root')
def lob(x,W,h): a=abs(x)/W; ax=math.exp(-(a/.30)**4)*.42+0; return h*((1-min(1,a)**2.4)*.72+ax*.62)
def shield(part,rowsY,Wf,hf,wt,flare,n=46,th=.022,edge=None):
    P=[]
    for t,y in rowsY: W=Wf(t); P.append([(W*u,y-flare(t,abs(u)),hf(t)*lob(u,1,1)-.02*abs(u)**6) for u in np.linspace(-1,1,n)])
    P=np.array(P); m,k=P.shape[:2]; st=np.stack(np.broadcast_arrays(np.clip((.80-P[...,1])/1.75,0,1),1-.5*np.abs(np.linspace(-1,1,k))[None]),-1); b.sheet(part,P,th,wt,1.,np.concatenate([st]).reshape(-1,2)); own(b,len(b.parts)-1)
T_=np.linspace(0,1,16); shield('body:shell',[(t,.86-.62*t) for t in T_],lambda t:.62*math.sin(min(1,t*.62+.06)*pi/1.24)**.55,lambda t:.26*(math.sin(min(1,t*1.1+.08)*pi/2)**.8),'root',lambda t,u:.52*u**2.6*(1-.25*t),50)
for i in range(N):
    t0=i/N; W=.64*(1-.62*t0**1.7); h=.245*(1-.55*t0**1.6); y0,y1=ys[i],ys[i+1]; shield('body:shell',[(t,y0+.012+(y1-.030-y0-.012)*t) for t in(0,.25,.55,.85,1.)],lambda t:W*(1+.015*t),lambda t:h*(.93+.07*math.sin(t*pi))+(.012*t),f'spine_{i:02d}',lambda t,u:.085*max(0,(u-.55)/.45)**1.5,34,.016)
shield('body:shell',[(t,-.70-.26*t) for t in np.linspace(0,1,9)],lambda t:.265*(1-t**2.4)**.5+.012,lambda t:.115*(1-.72*t),f'spine_{N:02d}',lambda t,u:-.0*u,30)
und=np.array([[(x*(.50*max(.05,1-((y-.2)/.62)**2)**.6 if y>.2 else .50*(1-.6*((.2-y)/1.1)**1.5)),y,-.035-.03*(1-x*x)) for x in np.linspace(-1,1,9)] for y in np.linspace(.70,-.88,22)]); sw=b.along('spine'); b.sheet('body:gum',und,.03,lambda v:{**{k:c*ss(.34,.22,v[:,1]) for k,c in sw(v).items()},'root':ss(.22,.34,v[:,1])},.6); own(b,len(b.parts)-1); n0=len(b.parts)
# eyes: a crescent of lenses on a low mound
c=A(.30,.44,.175); b.at=c; b.sculpt('eye:shell',lambda x,y,z:ell(x,y,z,tuple(c),(.085,.125,.085)),(.18,.28,.05),(.42,.60,.30),.012,700,w='root'); [b.ball('eye:eye',tuple(c+A(math.cos(a)*math.cos(e)*.080,math.sin(a)*.115,math.sin(e)*.080+.004)),.0165,7,5,'root',.35,ax=(math.cos(a),math.sin(a),.4)) for e in(.25,.62,1.0) for a in np.linspace(-1.15,1.15,8)]; b.at=None
b.at=A(.28,.46,.16); b.tube('eye@b:shell',path([(.28,.46,.14),(.34,.46,.36),(.36,.48,.58)],9),np.linspace(.055,.045,9),12,'root',.7); b.ball('eye@b:eye',(.365,.485,.63),.075,20,12,'root',1.3,ax=(.7,.5,.3)); b.at=None; b.meta['bare'].append('eye2')
b.at=A(.52,.26,.02); b.spike('cheek@a:shell',(.545,.30,.01),(.66,-.50,.0),.050,(.09,0,0),9,14,'root',.9,flat=.5); b.at=None
for i in range(N): p=A(.16*(1-.4*i/N),.24-.090*i,-.05); L=(.50-.022*i); d=unit(A(1,.25-.09*i,0)); limb(b,'leg:shell',f'leg_{i:02d}x_R',[p,p+d*L*.5+A(0,0,.02),p+d*L+A(0,0,-.17)],(.022,.018,.004),f'spine_{i:02d}' if i else 'root','leg',k=7,cuff=.12)
for i in range(0,N,1): y=ys[i]-.05; W=.64*(1-.62*(i/N)**1.7); b.spike('hem@a:horn',(W*.96,y-.05,-.005),(W+.10+.05*(i%2),y-.20,-.02),.017,(.01,0,0),6,6,f'spine_{i:02d}',.6); own(b,len(b.parts)-1)
feelers(b,'feel:string','fe_R',(.10,.84,-.02),(.45,1,.12),.95,.013,'root','feel',4,.4,.6,26,24); lr(b,n0)
for i in range(N): b.spike('spine@a:horn',(0,ys[i]-.03,.22*(1-.5*i/N)),(0,ys[i]-.16,(.22+.24*(1-.3*i/N))*(1-.3*i/N)+.05),.020,(0,-.02,.0),7,7,f'spine_{i:02d}',.7); own(b,len(b.parts)-1)
b.at=A(0,.84,.03); b.tube('trident@a:horn',path([(0,.80,.02),(0,1.05,.10),(0,1.35,.22)],12),np.linspace(.035,.026,12),10,'root',.8); [b.spike('trident@a:horn',(0,1.33,.21),(s*.20,1.72,.36),.028,(s*.06,0,0),8,9,'root',.7) for s in(1,0,-1)]; b.at=None; b.meta['foot']=-.24; b.breed(ao=.2)
