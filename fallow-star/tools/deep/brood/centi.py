"""CENTI: a zip that has got loose. Hoop after hoop after hoop and a pair of legs to each; long fine ones that run like fingers down a comb, or a short fringe; two fangs, a fork behind, or a house on its back."""
from dry import *
b=Dry('centi','centi',len=4.4,mouth=[2.0,-.05],bare=['spine','lamp','comb'])
N=16; ys=np.linspace(1.62,-1.90,N+1); b.bone('root',(0,1.62,0),(0,1.95,0)); b.chain('spine',[(0,y,0) for y in ys],'root'); b.bone('head',(0,1.66,0),(0,2.0,-.03),'root'); st=skst(2.05,-2.0); sw=b.along('spine')
Wd=lambda y:np.interp(y,[-2.0,-1.7,-1.0,.5,1.4,1.7],[.10,.17,.22,.235,.22,.19]); 
b.sculpt('body:gum',lambda x,y,z:body([(1.70,.10,.06,.07,-.02),(1.4,.16,.08,.10,-.02),(.2,.18,.09,.11,-.02),(-1.2,.16,.08,.10,-.02),(-1.95,.06,.05,.05,-.01)],2.)(x,y,z),(-.3,-2.05,-.2),(.3,1.85,.16),.018,2600,True,w=sw,st=st); own(b,0)
def plates(v,hh,over,lip,n=21,wid=1.,ridge=0.):
    for i in range(N):
        y0,y1=ys[i],ys[i+1]; P=[]
        for t in(-.06,0,.1,.35,.7,1.,1+over): 
            y=y0+(y1-y0)*t; w=Wd(y)*wid*(1+lip*max(0,t-.5)); P.append([(math.sin(a)*w*(1+.0*t),y-.035*abs(math.sin(a))**3*(t>.9),-.02+hh*math.cos(a)*(.80+.24*min(1,t*3) if t<.35 else 1.04-.02*t)+ridge*abs(math.cos(a*5))**6*(t>.1)) for a in np.linspace(-1.62,1.62,n)])
        P=np.array(P); b.sheet(f'plate@{v}:shell',P,.014,f'spine_{i:02d}',1.,st(P)); own(b,len(b.parts)-1)
plates('a',.13,.22,.05); plates('b',.21,.10,.02,25,.92,.012); plates('c',.10,.35,.30,21,1.10)
b.sculpt('head:shell',lambda x,y,z:smax(ell(x,y,z,(0,1.80,-.005),(.215,.23,.105)),-(z+.06),.04),(-.3,1.5,-.12),(.3,2.1,.16),.0115,1600,True,w='head',st=st); own(b,len(b.parts)-1); n0=len(b.parts)
eye(b,(.150,1.90,.045),.034,(.8,.5,.5),'head',0,14,9); [b.ball('eye:eye',(.175-.02*j,1.84-.05*j,.055+.012*j),.018,8,6,'head',.4,ax=(1,.2,.6)) for j in range(3)]
for i in range(N):
    y=(ys[i]+ys[i+1])/2; w=Wd(y); k=1+.35*(i/N)**2; d=unit(A(1,.30-1.0*i/N,0)); p=A(w*.80,y,-.05)
    limb(b,'leg@a:horn',f'leg_{i:02d}x_R',[p,p+d*.16*k+A(0,0,.05),p+d*.40*k+A(0,0,-.16)],(.030,.026,.006),f'spine_{i:02d}','leg',k=7,cuff=.14)
    q=p; b.at=p; l=.95*k; P=path([p,p+d*.25*l+A(0,0,.26),p+d*.62*l+A(0,0,.24),p+d*l+A(0,0,-.17)],18); W=lambda x,n=f'leg_{i:02d}x_R',D=d,p=p:(lambda t:{n+'_00':1-ss(.20,.34,t),n+'_01':ss(.20,.34,t)})((x-p)@D); b.tube('leg@b:string',P,np.interp(np.linspace(0,1,18),[0,.3,.6,1],[.020,.015,.010,.003]),6,W,.35)
    for s in(-.25,.25): b.spike('leg@c:string',tuple(p+A(-.03,s*.10,0)),tuple(p+A(.09,s*.14-.02,-.115)),.016,(.03,0,.02),6,5,f'leg_{i:02d}x_R_00',.3)
    b.at=None; b.spike('spine@a:horn',(w*.55,y-.06,.08),(w*.85,y-.20,.30),.022,(0,-.02,.02),6,6,f'spine_{i:02d}',.4); own(b,len(b.parts)-1); b.ball('lamp@a:lamp',(w*1.0,y-.06,-.02),.024,8,5,f'spine_{i:02d}',.35); own(b,len(b.parts)-1)
feelers(b,'feel:string','fe_R',(.10,1.98,.02),(.55,1,.3),1.1,.018,'head','feel',4,.3,.6,24,26)
b.bone('jaw_R',(.14,1.86,-.07),(.12,2.08,-.09),'head'); b.at=A(.14,1.84,-.07); b.spike('fang:horn',(.17,1.82,-.07),(.025,2.12,-.10),.052,(.13,.02,0),10,11,'jaw_R',.7,flat=.8); b.at=None; b.grow('jaw_R',(.14,1.84,-.07),'fang')
P=path([(.06,-1.90,-.01),(.20,-2.25,.05),(.34,-2.65,.03),(.36,-3.05,-.10)],22); b.at=P[0]; b.tube('tail@a:horn',P,np.linspace(.034,.006,22)*(1+.25*np.abs(np.sin(np.linspace(0,1,22)*14))),7,f'spine_{N-1:02d}',.6); b.spike('tail@b:horn',(.05,-1.92,0),(.10,-2.28,.03),.050,(.13,0,0),9,10,f'spine_{N-1:02d}',.6); b.at=None; lr(b,n0)
for i in range(N): y=(ys[i]+ys[i+1])/2; b.at=A(0,y,.12); b.sheet('comb@a:fin',np.array([[(0,y+.12-.24*u,.10+.26*q*(math.sin(u*pi)**.5)) for u in np.linspace(0,1,7)] for q in np.linspace(0,1,6)]),.010,f'spine_{i:02d}',.4); b.at=None
b.meta['foot']=-.21; b.breed(ao=.25)
