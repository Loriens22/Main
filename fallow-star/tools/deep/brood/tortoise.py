"""TORTOISE: a footstool that has been somewhere. The dish on its back may be scuted, quilted, spired, or have windows in it; the neck goes in and out like a thought."""
from dry import *
b=Dry('tortoise','tortoise',len=2.0,mouth=[1.02,-.02],legs=4,bare=['moss','lamp','spur','chimney'],frame='dome')
b.bone('root',(0,0,0),(0,.4,0)); b.chain('neck',[(0,.42,-.06),(0,.60,-.02),(0,.76,.04)],'root'); b.bone('head',(0,.78,.05),(0,1.02,.03),'neck_01'); b.chain('tail',[(0,-.58,-.12),(0,-.74,-.16),(0,-.90,-.22)],'root'); st=skst(1.05,-.95)
nw=b.along('neck'); b.sculpt('body:skin',lambda x,y,z:smin(smin(ell(x,y,z,(0,-.02,-.10),(.50,.60,.16)),rc(x,y,z,(0,.42,-.06),(0,.76,.04),.115,.080),.06),rc(x,y,z,(0,-.55,-.12),(0,-.88,-.21),.07,.018),.05)-.010*np.sin(y*48)*ss(.44,.52,y),(-.6,-1.0,-.34),(.6,.9,.2),.0145,5000,True,w=lambda v:(lambda k,t:{**{a:c*k for a,c in nw(v).items()},'root':(1-k)*(1-t),'tail_00':t*.5,'tail_01':t*.5})(ss(.40,.52,v[:,1]),ss(-.58,-.66,v[:,1])),st=st); own(b,0)
g,low,jf=mouth(lambda x,y,z:smin(ell(x,y,z,(0,.90,.055),(.115,.155,.100)),ell(x,y,z,(0,1.0,.02),(.065,.06,.06)),.05),.86,.01,.22,lambda y:.012-.05*np.clip((y-1.0)/.06,0,1),wall=.016,deep=.03,k=.012); b.bone('jaw',(0,.86,.01),(0,1.0,-.03),'head'); b.sculpt('body:skin',g,(-.2,.7,-.16),(.2,1.12,.22),.0085,2600,True,w=lambda v:(lambda j:{'head':1-j,'jaw':j})(jf(v)),st=st); own(b,1); n0=len(b.parts)
eye(b,(.092,.955,.085),.034,(.85,.45,.3),'head',.35,18,11)
def dome(v,f,tr=7000,h=.0145,cls='shell',hi=.72): b.sculpt(f'dome@{v}:{cls}',f,(-.74,-.84,-.26),(.74,.76,hi),h,tr,True,w='root',st=st); own(b,len(b.parts)-1)
rim=lambda x,y,z:-.040*np.exp(-((np.hypot(x/.60,(y+.03)/.70)-1)/.07)**2)*np.exp(-((z+.10)/.05)**2)
def dist(x,y,s,j=0): # hexagons over the back
    q=x/(s*.866); r=np.round(q); best=np.full(x.shape,9.); b2=np.full(x.shape,9.)
    for i in(-1,0,1):
        c=r+i; o_=np.abs(c%2)*.5; k=np.round(y/s-o_)
        for m in(-1,0,1): d=np.hypot(x-c*s*.866,y-(k+m+o_)*s); b2=np.where(d<best,best,np.minimum(b2,d)); best=np.minimum(best,d)
    return best,b2-best
def a_(x,y,z): d0,e=dist(x,y,.30); return smax(ell(x,y,z,(0,-.03,-.10),(.60,.70,.56)),-(z+.15),.03)+rim(x,y,z)+.020*np.exp(-(e/.03)**2)*(z>-.04)-.035*np.clip(1-d0/.15,0,1)*(z>.0)+.005*np.sin(d0*190)*(z>0)
def b_(x,y,z): u,v=x*5.2+y*3.6,x*5.2-y*3.6; q=np.minimum(np.abs(u%1-.5),np.abs(v%1-.5)); return smax(ell(x,y,z,(0,-.03,-.10),(.60,.70,.50)),-(z+.15),.03)+rim(x,y,z)-.040*np.sqrt(np.clip((.5-np.maximum(np.abs(u%1-.5),np.abs(v%1-.5)))*2,0,1))*(z>-.05)+.02*(z>-.05)
def c_(x,y,z): r=np.hypot(x/.60,(y+.03)/.70); H=.18+.50*np.maximum(0,1-r)**.75+.05*np.cos(np.floor(r*6)*0+r*36); return smax((z+.10-H)*.55,smax(r-1,-(z+.15),.02)*.55,.04)
dome('a',a_); dome('b',b_); dome('c',c_,7000,.0145,'shell',.78)
def d_(x,y,z): return smax(smax(ell(x,y,z,(0,-.03,-.10),(.60,.70,.62)),z-.34,.03),-(z+.15),.03)+rim(x,y,z)-.05*np.exp(-((z-.32)/.03)**2)*(np.hypot(x/.60,(y+.03)/.70)<.75)
dome('d',d_)
for k,H in enumerate(np.linspace(0,2*pi,9)[:-1]): c=A(math.sin(H)*.50,-.03+math.cos(H)*.585,.13); n=unit(A(math.sin(H),math.cos(H),.35)); b.at=c; b.ball('dome@d:lamp',tuple(c),.055,12,7,'root',.6,sq=(1,1,1.4),ax=tuple(n)); b.at=None
quad(b,{'leg_0_R':([(.34,.36,-.14),(.46,.42,-.24),(.44,.50,-.36),(.45,.52,-.46)],(.115,.105,.092,.098),'root'),'leg_1_R':([(.34,-.42,-.14),(.46,-.48,-.24),(.44,-.52,-.36),(.45,-.50,-.46)],(.120,.108,.094,.100),'root')},part='leg',k=13)
for i,c in enumerate([(.45,.52,-.44),(.45,-.50,-.44)]):
    b.at=A(.34,[.36,-.42][i],-.14); [b.spike('leg:horn',(c[0]+math.sin(a)*.08,c[1]+math.cos(a)*.08,c[2]+.01),(c[0]+math.sin(a)*.14,c[1]+math.cos(a)*.14,c[2]-.02),.020,(0,0,.01),6,4,f'leg_{i}_R_02',.3) for a in np.linspace(-.7,.7,4)]; b.at=None
for i in range(8): a=.35+.36*i; b.spike('spur@a:horn',(math.sin(a)*.58,-.03+math.cos(a)*.68,-.08),(math.sin(a)*.76,-.03+math.cos(a)*.88,-.02),.050,(0,0,.02),8,6,'root',.5); own(b,len(b.parts)-1); b.ball('lamp@a:lamp',(math.sin(a)*.59,-.03+math.cos(a)*.69,-.05),.024,8,5,'root',.35); own(b,len(b.parts)-1)
lr(b,n0); rg=np.random.default_rng(3)
for i in range(30): a,r=rg.uniform(0,2*pi),.80*math.sqrt(rg.random()); x,y=math.sin(a)*r*.60,-.03+math.cos(a)*r*.70; z=-.10+.56*math.sqrt(1-r*r); leaves(b,'moss@a:leaf',[(x,y,z-.02)],'root',8,.20,i,(.8,.8,.3),(0,0,1),.24)
b.at=A(.1,-.2,.40); b.tube('chimney@a:shell',np.array([(.12,-.2,.30),(.12,-.2,.62),(.12,-.2,.64),(.12,-.2,.70)]),np.array([.075,.066,.088,.084]),12,'root',.6); b.tube('chimney@a:horn',np.array([(.12,-.2,.70),(.12,-.2,.84)]),np.array([.050,.046]),12,'root',.4); b.at=None
b.meta['foot']=-.49; b.breed(ao=.3)
