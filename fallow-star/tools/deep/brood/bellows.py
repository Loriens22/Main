"""BELLOWS: breathes for a living. Two leaf-shaped boards with a pleated lung between, a brass nose; swims by sighing, and holds a note when alarmed."""
from kin import *
b=Brood('bellows','pump',len=2.2,mouth=[1.05,0],frame='lung',bare=['stud','key','lamp'])
b.bone('root',(0,.55,0),(0,.95,0)); b.bone('lidu',(0,.48,.05),(0,-.6,.30),'root'); b.bone('lidd',(0,.48,-.05),(0,-.6,-.30),'root'); wd=lambda y:.52*math.sin(min(1,max(0,(.62-y)/1.42*.86+.10))*pi)**.62; op=lambda y:.05+.27*max(0,(.50-y)/1.1)
a=np.linspace(0,2*pi,73); 
def outline(k): # goes round the leaf
    y=.50-.65*(1-math.cos(k)); return y
O=[]; 
for q in np.linspace(0,1,97): y=.55-1.28*(1-abs(2*q-1)); s=1 if q<.5 else -1; O.append((s*wd(y)*(1 if abs(2*q-1)<.995 else 0),y))
O=np.array(O); O[0]=(0.0,.56); O[-1]=(0,.56); m=O.shape[0]; from scipy.ndimage import uniform_filter1d as uf; O=np.stack([uf(O[:,0],7,mode='nearest'),uf(O[:,1],7,mode='nearest')],1)
rows=[]; st=[]; nP=11
for j in range(nP*4+1): z=-1+2*j/(nP*4); ins=.93-.13*abs(((j/4)%1)*2-1) ; rows.append([(O[i,0]*ins,O[i,1]*(ins if O[i,1]<.3 else 1)+(0 if O[i,1]<.3 else 0),z*op(O[i,1])*1.0) for i in range(m)]); st.append(np.stack([np.clip((.6-O[:,1])/1.3,0,1),np.full(m,.5+.5*z)],1))
lw=lambda v:(lambda o,s:{'root':1-s,'lidu':s*o,'lidd':s*(1-o)})(np.clip(.5+.5*v[:,2]/np.array([op(y) for y in v[:,1]]),0,1),ss(.52,.40,v[:,1])); b.sheet('lung:skin',np.array(rows),.016,lw,1.2,np.array(st)); own(b,0)
for sg,nm in((1,'lidu'),(-1,'lidd')):
    n=22; X=[]; 
    for r in np.linspace(0,1,n): X.append([(O[i,0]*r*1.03,-.12+(O[i,1]+.12)*r*1.03,sg*(op(-.12+(O[i,1]+.12)*r)+.035+.035*(1-r**4))) for i in range(m)])
    b.sheet('board@a:shell',np.array(X),.050,nm,1.1,np.stack(np.broadcast_arrays(np.linspace(0,1,n)[:,None],np.linspace(0,1,m)[None]),-1)); own(b,len(b.parts)-1); b.sheet('board@b:skin',np.array(X)*A(1.0,1,1)+np.array([[A(0,0,sg*.09*max(0,1-r**2)*(.7+.3*math.cos(i/m*2*pi*8))) for i in range(m)] for r in np.linspace(0,1,n)]),.05,nm,1.1,np.stack(np.broadcast_arrays(np.linspace(0,1,n)[:,None],np.linspace(0,1,m)[None]),-1)); own(b,len(b.parts)-1)
    b.at=A(0,-.72,sg*op(-.7)); Q=path([(0,-.66,sg*(op(-.66)+.03)),(0,-.95,sg*(op(-.8)+.04)),(0,-1.20,sg*(op(-.9)+.08))],14); b.tube('handle:shell',Q,np.interp(np.linspace(0,1,14),[0,.3,.7,.9,1],[.075,.050,.060,.075,.045]),13,nm,.7); b.at=None
    for i in range(4,m-4,6): b.ball('stud@a:iron',(O[i,0]*.97,-.12+(O[i,1]+.12)*.97,sg*(op(O[i,1])+.06)),.024,8,5,nm,.3); own(b,len(b.parts)-1)
    for i in range(5): b.ball('lamp@a:lamp',(0,.25-.20*i,sg*(op(.25-.2*i)+.085)),.030,9,6,nm,.4); own(b,len(b.parts)-1)
    b.at=A(0,-.1,sg*op(-.1)); b.tube('key@a:iron',np.array([(math.sin(g)*.12,-.10+math.cos(g)*.10,sg*(op(-.1)+.24)) for g in np.linspace(0,2*pi,25)]),.020,8,nm,.4); b.tube('key@a:iron',np.array([(0,-.10,sg*(op(-.1)+.05)),(0,-.10,sg*(op(-.1)+.15))]),.022,8,nm,.3); b.at=None
Q=np.array([(0,y,0) for y in np.linspace(.44,1.14,24)]); t=np.linspace(0,1,24); b.tube('nose@a:iron',Q,np.interp(t,[0,.2,.3,.36,.42,.9,.96,1],[.15,.13,.10,.12,.080,.048,.062,.050]),18,'root',1.); own(b,len(b.parts)-1); b.at=A(0,.5,0); b.tube('nose@b:iron',np.array([(0,y,0) for y in np.linspace(.44,1.30,30)]),np.interp(np.linspace(0,1,30),[0,.2,.3,.6,.85,1],[.15,.11,.055,.060,.14,.26]),22,'root',1.); b.at=None
n0=len(b.parts); eye(b,(.120,.52,.115),.060,(.78,.52,.35),'root',.30); paired(b,'pec@a:fin',(.26,.28,0),(.85,-.5,0),(-.05,-.5,-.85),.30,lambda v:.12+.12*math.sin(min(1,v*1.3)*pi*.5),.010,'pec_R','root',rows=12,cols=16,sweep=.2,nb=1); auto(b,{'pec_R':'pec'}); lr(b,n0); b.breed(ao=.2)
