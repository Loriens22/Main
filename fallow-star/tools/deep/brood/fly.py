"""FLY: a hat pin with four windows. Eyes that meet at the top, a body like a needle, a club or a pair of scissors, and wings you could read a letter through."""
from dry import *
b=Dry('fly','fly',len=2.2,mouth=[.62,-.05],bare=['lamp','hair','horn'],wings='wing')
T=[(.62,.05,.05,.06,-.03),(.54,.13,.12,.12,-.01),(.44,.11,.11,.11,.0),(.36,.075,.075,.075,.02),(.22,.150,.165,.150,.03),(.02,.140,.150,.140,.03),(-.12,.075,.075,.075,.02),(-.30,.062,.062,.060,.02),(-.80,.045,.045,.045,.02),(-1.25,.046,.046,.046,.02),(-1.46,.055,.05,.05,.02),(-1.54,.01,.01,.01,.02)]
o=fish(b,T,2.05,extra=lambda d,x,y,z:d-.007*np.abs(np.sin((y+.12)*pi/.19))**6*ss(-.1,-.2,y),neck=(.30,.40),root=.05,nsp=5,h=.0085,tris=6500,part='body:shell'); n0=len(b.parts); eye(b,(.075,.50,.045),.098,(.8,.5,.55),'head',0,30,18)
def wing(v,Lf,Wf,ys,sw,pt):
    for nm,y,L,W in(('wing',ys[0],Lf,Wf),('hind',ys[1],Lf*.93,Wf*1.22)):
        u=np.linspace(0,1,34); q=np.linspace(0,1,9); rt=A(.08,y,.16); P=np.array([[rt+A(L*x,sw*L*x*(1 if nm=='wing' else -1.)*.5+W*(.30-c)*(math.sin(min(1,x*(1-pt)+.05+pt*.4)*pi)**.55 if x<.999 else .15)*(.35+.65*min(1,x*3)),.012*math.sin(c*8+x*3)+.05*x) for x in u] for c in q]); n=nm+v+'_R'; b.chain(n,[rt,rt+A(L*.35,0,.02),rt+A(L*.68,0,.035),rt+A(L,0,.05)],'root'); al=b.along(n)
        def w(x,al=al,rt=rt): k=ss(.0,.10,x[:,0]-.07); o_=al(x); o_={a:c_*k for a,c_ in o_.items()}; o_['root']=o_.get('root',0)+1-k; return o_
        b.at=rt; b.sheet(f'wing@{v}:web',P,.004,w,1.5,np.stack(np.broadcast_arrays(u[None],q[:,None]),-1)); b.tube(f'wing@{v}:horn',P[0],np.linspace(.013,.004,34),6,w,.4); b.tube(f'wing@{v}:horn',P[3],np.linspace(.009,.003,34),5,w,.3); b.ball(f'wing@{v}:gem',tuple(P[0][27]),.020,8,6,w,.3,sq=(1.8,.7,.5)); b.at=None; auto(b,{n:'wing'})
wing('a',1.30,.30,(.24,.04),.18,.0); wing('b',1.05,.44,(.24,.04),.34,.12); wing('c',1.62,.19,(.24,.04),.10,.0)
for i,(y,x,l) in enumerate([(.30,.08,.34),(.18,.10,.36),(.04,.10,.42)]): limb(b,'leg:shell',f'leg_{i}_R',[(x,y,-.10),(x+.12,y+.12,-.12-l*.3),(x+.03,y+.22-.10*i,-.12-l*.8),(x+.06,y+.30-.14*i,-.14-l)],(.020,.017,.012,.004),'root','leg',k=7,spikes=4,sp=.14,seed=i)
b.at=A(.05,.60,.05); b.chain('fe_R',[(.04,.58,.10),(.12,.80,.22),(.22,1.0,.24)],'head'); b.tube('feel:string',path([(.04,.58,.10),(.12,.80,.22),(.22,1.0,.24)],14),np.linspace(.010,.003,14),6,b.along('fe_R'),.4); b.at=None; auto(b,{'fe_R':'feel'})
b.at=A(.03,-1.48,.02); b.spike('tail@c:horn',(.03,-1.46,.02),(.05,-1.86,.02),.030,(.13,0,0),8,10,'spine_04',.6); b.spike('horn@a:horn',(.05,.42,.10),(.12,.36,.40),.022,(.02,.05,0),7,7,'head',.4); b.at=None
lr(b,n0); b.at=A(0,-1.48,.02); b.spike('tail@a:horn',(0,-1.46,.02),(0,-1.92,-.02),.034,(0,0,-.03),8,8,'spine_04',.6); b.sculpt('tail@b:shell',lambda x,y,z:ell(x,y,z,(0,-1.58,.02),(.115,.19,.10))-.010*np.sin(y*46),(-.2,-1.85,-.15),(.2,-1.3,.2),.0125,900,True,w='spine_04'); b.at=None
b.spike('mouth:horn',(0,.60,-.06),(0,.72,-.13),.028,(0,.02,.0),7,5,'head',.4)
for i in range(6): y=-.28-.19*i; b.ball('lamp@a:lamp',(0,y,o.bot(y)+.004),.026,9,6,o.w,.5); own(b,len(b.parts)-1)
b.fur('hair@a:fur',0,700,.10,.006,lay=(0,-.6,.1),stand=.7,where=lambda c:((c[:,1]>-.1)&(c[:,1]<.36)).astype(float)); b.breed(ao=.25)
