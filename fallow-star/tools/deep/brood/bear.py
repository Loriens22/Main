"""BEAR: a dust bear. Eight legs like bolsters, no neck, a mouth like the end of a hose; survives everything, including being sat on. Quilted, furred, plated, or upholstered with studs."""
from dry import *
b=Dry('bear','bear',len=2.2,mouth=[1.06,-.08],legs=8,bare=['stud','lamp','plate','tuft'])
b.bone('root',(0,.30,0),(0,.62,0)); b.bone('head',(0,.66,.0),(0,1.0,-.05),'root'); b.chain('spine',[(0,.30,0),(0,.0,0),(0,-.30,0),(0,-.62,-.02),(0,-.90,-.06)],'root'); sw=b.along('spine'); st=skst(1.10,-1.05)
R=[(.82,.23,.25,-.02),(.54,.36,.38,.0),(.22,.42,.44,.01),(-.12,.43,.45,.01),(-.46,.41,.42,.0),(-.78,.30,.31,-.03)]
def f(x,y,z):
    d=None
    for yy,w,h,c in R: e=ell(x,y,z,(0,yy,c),(w,.235,h)); d=e if d is None else smin(d,e,.055)
    d=smin(d,rc(x,y,z,(0,.92,-.04),(0,1.08,-.08),.115,.085),.05); d=smax(d,-rc(x,y,z,(0,1.0,-.06),(0,1.2,-.10),.040,.050),.012); a=np.abs(x)
    for yy,w,h,c in(R[1],R[2],R[3],R[5]): d=smin(d,ell(a,y,z,(w*.62,yy,-h*.62),(.17,.15,.17)),.06)
    return d-.008*np.sin(x*40+np.sin(y*19)*2)*np.sin(z*37)*ss(.0,.2,z)*0
W_=lambda v:(lambda h,k:{**{a:c*k for a,c in sw(v).items()},'root':(1-k)*(1-h),'head':h})(ss(.66,.80,v[:,1]),ss(.40,.22,v[:,1]))
b.sculpt('body:skin',f,(-.62,-1.12,-.66),(.62,1.24,.56),.0165,9000,True,w=W_,st=st); n0=len(b.parts); eye(b,(.125,.945,.085),.040,(.75,.6,.3),'head',.30,18,11)
for i,(yy,w,h,c) in enumerate((R[1],R[2],R[3],R[5])):
    k=[.95,1.,1.,.85][i]; p=A(w*.72,yy,-h*.66); sp=[.10,.03,-.04,-.14][i]; limb(b,'leg:skin',f'leg_{i}_R',[p,p+A(.08,sp*.5,-.14*k),p+A(.10,sp,-.28*k),p+A(.10,sp*1.2,-.36*k)],(.130,.112,.088,.080),['root','spine_00','spine_01','spine_03'][i],'leg',k=13,cuff=.10,neck=.9)
    b.at=p; c_=p+A(.10,sp*1.2,-.36*k); [b.spike('leg:horn',tuple(c_+A((j-1.5)*.030,.035,.0)),tuple(c_+A((j-1.5)*.055,.105,-.075)),.014,(0,.02,.02),6,5,f'leg_{i}_R_02',.3) for j in range(4)]; b.at=None
feelers(b,'feel:string','fe_R',(.10,1.02,.05),(.5,1,.6),.30,.010,'head','feel',2,.1,.4,8,12); lr(b,n0); b.at=A(0,1.08,-.08)
[b.spike('mouth:tooth',(math.sin(a)*.055,1.09,-.08+math.cos(a)*.055),(math.sin(a)*.028,1.16,-.085+math.cos(a)*.028),.013,(0,.0,0),6,4,'head',.3) for a in np.linspace(0,2*pi,11)[:-1]]; b.at=None
for i,(yy,w,h,c) in enumerate(R): # plates like the lids of dishes; studs like a chesterfield
    P=np.array([[(math.sin(a)*(w+.012),yy+.150-.30*t,c+math.cos(a)*(h+.012)*(1-.04*abs(t-.5))) for a in np.linspace(-1.35,1.35,21)] for t in np.linspace(0,1,8)]); b.sheet('plate@a:shell',P,.022,['head','root','spine_00','spine_01','spine_02','spine_03'][i],.8,st(P)); own(b,len(b.parts)-1)
    for a in np.linspace(-1.5,1.5,7): c_=A(math.sin(a)*w*.985,yy-.17,c+math.cos(a)*h*.94); b.ball('stud@a:iron',tuple(c_),.026,9,6,W_,.3,ax=(math.sin(a),0,math.cos(a))); own(b,len(b.parts)-1)
    for s in(1,-1): b.ball('lamp@a:lamp',(s*w*.99,yy,c-.02),.030,9,6,W_,.35); own(b,len(b.parts)-1)
b.fur('fur@a:fur',0,2600,.13,.010,lay=(0,-1,-.4),stand=.40,where=lambda c:np.clip((.95-c[:,1])/.1,0,1),clump=.15); b.fur('tuft@a:fur',0,900,.30,.010,lay=(0,-.7,.7),stand=.7,where=lambda c:((np.abs(c[:,0])<.10)&(c[:,2]>.2)).astype(float),seed=3); b.meta['bare'].append('fur'); b.meta['foot']=-.70; b.breed(ao=.3)
