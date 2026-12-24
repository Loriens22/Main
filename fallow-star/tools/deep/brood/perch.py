"""PERCH: the plain fish everything else is measured against. Deep head, gill cover, true lips; five tails, three backs, two kinds of belly fin, spines, barbels, a horn, a lamp."""
from kin import *
b=Brood('perch','fish',len=2.3,mouth=[1.0,-.03],jaw=1,bare=['lure','horn','beard'])
T=[(1.06,.030,.030,.030,-.03),(1.02,.075,.060,.055,-.02),(.92,.125,.120,.105,.0),(.78,.165,.190,.165,.012),(.60,.190,.262,.225,.02),(.38,.200,.318,.270,.02),(.12,.188,.325,.268,.015),(-.16,.156,.280,.215,.012),(-.44,.112,.200,.145,.01),(-.70,.066,.118,.090,.008),(-.90,.036,.076,.066,.006),(-1.02,.018,.070,.062,.006),(-1.08,.006,.056,.050,.006)]; base=body(T,2.15)
def head(x,y,z):
    a=np.abs(x); d=base(x,y,z); d=smin(d,ell(a,y,z,(.115,.74,.085),(.075,.115,.085)),.05) # the bone round the eye
    r=np.hypot((y-.50)/.80,(z+.01)/1.25); d=d-.013*ss(.225,.205,r)*ss(.36,.42,y)-.006*np.exp(-((r-.17)/.022)**2)*(y>.40) # gill cover, stepped
    d=smax(d,-ell(a,y,z,(.045,1.01,.034),(.012,.014,.010)),.006) # nostril
    return d
zm=lambda y:-.022-.05*np.clip((1.04-y)/.3,0,1)**1.5
g,low,jawf=mouth(head,.80,-.075,.34,zm,wall=.030,deep=.055,k=.02,tongue=lambda x,y,z:ell(x,y,z,(0,.87,-.085),(.045,.10,.018)))
b.bone('root',(0,.35,0),(0,.62,0)); b.bone('head',(0,.55,0),(0,1.0,0),'root'); b.bone('jaw',(0,.80,-.075),(0,1.02,-.16),'head'); b.chain('spine',[(0,.35,.01),(0,.10,.01),(0,-.15,.01),(0,-.40,.01),(0,-.65,.008),(0,-.85,.006),(0,-1.05,.006)],'root'); sw=b.along('spine')
def w(v): y=v[:,1]; k=ss(.45,.30,y); h=ss(.50,.62,y); j=jawf(v)*h; o={a:c*k for a,c in sw(v).items()}; o['root']=(1-k)*(1-h); o['head']=h*(1-j); o['jaw']=j; return o
def full(x,y,z): d=g(x,y,z); return d
b.sculpt('body:skin',full,(-.30,-1.12,-.42),(.30,1.12,.42),.0125,15000,True,w=w,st=lambda v:np.stack([np.clip((1.06-v[:,1])/2.14,0,1),np.arctan2(v[:,2],np.abs(v[:,0]))/pi+.5],1))
n0=len(b.parts); eye(b,(.150,.755,.088),.060,(.96,.22,.10),'head',.28); b.grow([],(0,0,0),'eye')
# teeth: a row above, a row below
up=[]; lo=[]; dn=[]
for i in range(11): t=i/10; y=1.028-.20*t; x=.018+.115*t**.55; z=float(zm(y)); up.append((x*.90,y-.006,z+.004)); lo.append(tuple(low((x*.86,y-.012,z-.004)))); dn.append((.12,.18,-1))
teeth(b,'tooth@a:tooth',up,dn,lambda t:.034*(1-.45*t),.17,'head'); teeth(b,'tooth@a:tooth',lo,[(.1,.35,1)]*11,lambda t:.030*(1-.4*t),.17,'jaw'); teeth(b,'tooth@b:tooth',up[::2],dn[::2],lambda t:.105*(1-.35*t),.085,'head',bend=.22); teeth(b,'tooth@b:tooth',lo[1::3],[(.1,.30,1)]*4,lambda t:.125*(1-.3*t),.08,'jaw',bend=.2)
P=A(.182,.415,-.085); paired(b,'pec@a:fin',P,(.62,-.42,-.30),(-.1,-.75,-.55),.40,lambda v:.12+.20*math.sin(min(1,v*1.25)*pi*.5)-.12*v**4,.016,'pec_R','root',rows=18,cols=22,sweep=.42,nb=2); paired(b,'pec@b:fin',P,(.55,-.62,-.10),(-.1,-.5,-.75),.82,lambda v:.13*(1-.72*v)+.10*math.sin(v*pi)*.5,.015,'pec_R','root',rows=26,cols=14,sweep=.55,nb=2) if False else None
P2=A(.075,.24,-.245); paired(b,'belly@a:fin',P2,(.22,-.45,-.80),(0,-.9,.3),.26,lambda v:.11+.06*math.sin(v*pi)-.09*v**3,.012,'bel_R','root',rows=14,cols=14,sweep=.45,nb=1); feel(b,'belly@b:string','bel2_R',[P2,P2+A(.05,-.22,-.22),P2+A(.09,-.58,-.36),P2+A(.10,-1.05,-.40)],.011,.002,'root',2)
feel(b,'beard@a:string','beard_R',[(.045,.98,-.10),(.10,1.02,-.24),(.16,.92,-.40),(.18,.74,-.50)],.012,.003,'jaw',2); auto(b,{'pec_R':'pec','bel_R':'belly','bel2_R':'belly','beard_R':'beard'}); lr(b,n0)
top=lambda y:float(curve([(t[0],t[2]+t[4]) for t in T[::-1]],np.array([y]),1)[0]) if False else float(np.interp(y,[t[0] for t in T[::-1]],[t[2]+t[4] for t in T[::-1]])); bot=lambda y:float(np.interp(y,[t[0] for t in T[::-1]],[t[4]-t[3] for t in T[::-1]]))
def ridge(ys,f,s,d): return [(0,y,f(y)*.985) for y in ys],[(0,d[0]+(d[2]-d[0])*i/(len(ys)-1),s*(d[1]+(d[3]-d[1])*i/(len(ys)-1))) for i in range(len(ys))]
Y=np.linspace(.42,-.42,9); R_,O_=ridge(Y,top,1,(-.25,1,-.95,.6)); rayfin(b,'dorsal@a:fin',R_,O_,lambda u:.24*(.35+.65*math.sin(min(1,u*1.6+.25)*pi*.5)*(1-.55*u**2.5)),.012,None,sw,14,44,.02,1.2,spiny=.16)
Y=np.linspace(.50,-.74,12); R_,O_=ridge(Y,top,1,(.15,1,-.8,.7)); rayfin(b,'dorsal@b:fin',R_,O_,lambda u:.46*(.30+.70*math.sin(u*pi*.86+.25)**1.4),.012,None,sw,20,56,.05,1.6,spiny=.10,sweep=(0,-.35,0))
Y=np.linspace(.36,.18,5); R_,O_=ridge(Y,top,1,(-.05,1,-.55,.9)); rayfin(b,'dorsal@c:fin',R_,O_,lambda u:.44*(1-.62*u),.012,None,sw,18,20,.02,1.,sweep=(0,-.55,0)); Y=np.linspace(-.20,-.56,6); R_,O_=ridge(Y,top,1,(-.5,1,-.95,.5)); rayfin(b,'dorsal@c:fin',R_,O_,lambda u:.17*(1-.5*u),.010,None,sw,10,24,.02,1.)
for i in range(9): y=.50-.13*i; h=.24*(1-.05*i)*(1 if i%2==0 else .72); b.spike('dorsal@d:horn',(0,y,top(y)-.02),(0,y-.13,top(y)+h),.017,(0,-.03,.02),7,6,sw,.8)
Y=np.linspace(-.10,-.58,8); R_,O_=ridge(Y,bot,-1,(-.3,1,-.95,.55)); rayfin(b,'anal@a:fin',R_,O_,lambda u:.19*(.5+.5*math.sin(min(1,u*2+.2)*pi*.5)*(1-.6*u**2)),.011,None,sw,12,30,.02,1.2,spiny=.08); Y=np.linspace(.0,-.80,10); R_,O_=ridge(Y,bot,-1,(-.1,1,-.9,.6)); rayfin(b,'anal@b:fin',R_,O_,lambda u:.44*(.3+.7*math.sin(u*pi*.8+.3)**1.3),.011,None,sw,18,44,.05,1.4,sweep=(0,-.4,0))
# five tails on the same stump
tb='spine_05'; st_=[(0,-1.045,.062),(0,-1.075,.030),(0,-1.085,.004),(0,-1.075,-.024),(0,-1.045,-.052)]
rayfin(b,'tail@a:fin',st_,[(0,-.62,.80),(0,-.9,.38),(0,-1,.0),(0,-.9,-.38),(0,-.62,-.80)],lambda u:.40*(.62+.38*abs(2*u-1)**1.3),.012,'tail',tb,20,36,.03,1.,2)
rayfin(b,'tail@b:fin',st_,[(0,-.34,.95),(0,-.72,.62),(0,-1,.0),(0,-.72,-.62),(0,-.34,-.95)],lambda u:.62*(.16+.84*abs(2*u-1)**1.7),.012,'tailb',tb,24,40,.02,1.,2,sweep=(0,-.30,0))
rayfin(b,'tail@c:fin',st_,[(0,-.70,.72),(0,-.93,.34),(0,-1,.0),(0,-.93,-.34),(0,-.70,-.72)],lambda u:.34*(.80+.20*math.sin(u*pi)),.012,'tailc',tb,18,34,.02,1.,2)
rayfin(b,'tail@d:fin',st_,[(0,-.60,.55),(0,-.86,.30),(0,-1,.0),(0,-.86,-.30),(0,-.60,-.55)],lambda u:1.05*(.55+.45*math.sin(u*pi*3+.4)),.010,'taild',tb,34,44,.09,2.2,4,edge=.05,sweep=(0,-.2,-.12))
rayfin(b,'tail@e:fin',st_,[(0,-.90,.30),(0,-.96,.18),(0,-1,.0),(0,-.96,-.18),(0,-.90,-.30)],lambda u:.95*(.10+.90*math.exp(-((u-.5)/.13)**2)),.012,'taile',tb,30,34,.02,1.,3)
feel(b,'lure@a:string','lure',[(0,.70,.215),(0,.86,.44),(0,1.12,.50),(0,1.32,.38)],.011,.005,'head',3); b.at=A(0,.70,.215); b.ball('lure@a:lamp',(0,1.345,.352),.040,16,10,'lure_02',1.2,sq=(1,1,1.25)); b.at=None
b.spike('horn@a:horn',(0,.93,.115),(0,1.36,.33),.040,(0,.05,-.05),10,12,'head',.9); auto(b,{'lure':'lure','tail':'tail','tailb':'tail','tailc':'tail','taild':'tail','taile':'tail'}); b.grow('jaw',(0,.80,-.075),'jaw_')
b.breed(ao=.25)
