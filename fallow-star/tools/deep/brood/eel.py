"""EEL: all length. A narrow head or, in some, a mouth like a bag that opens wider than the animal is thick; a ribbon of fin the whole way round, gill slits, feelers."""
from kin import *
b=Brood('eel','eel',len=4.6,mouth=[1.45,.0],jaw=1,bare=['horn','beard','pouch','lure'])
T=[(1.52,.022,.022,.02,.01),(1.46,.055,.045,.045,.01),(1.34,.085,.080,.080,.008),(1.18,.112,.112,.115,.004),(1.0,.122,.134,.140,.0),(.7,.120,.140,.142,0),(.2,.112,.136,.134,0),(-.5,.098,.122,.118,0),(-1.2,.080,.102,.096,0),(-1.9,.058,.078,.074,0),(-2.5,.034,.052,.050,0),(-2.95,.012,.026,.026,0),(-3.06,.004,.014,.014,0)]
zm=lambda y:.005-.030*np.clip((1.5-y)/.34,0,1)**1.4
def ex(d,x,y,z):
    a=np.abs(x)
    for i in range(5): d=smax(d,-ell(a,y,z,(.118,.98-.062*i,-.03+.012*i),(.022,.010,.048-.004*i)),.010)
    return smin(d,ell(a,y,z,(.045,1.30,.062),(.034,.09,.030)),.03)
o=fish(b,T,2.1,dict(y=1.10,z=-.035,ang=.30,zm=zm,wall=.022,deep=.03,tongue=(0,1.24,-.05,.035,.12,.012)),nose=(.030,1.475,.030,.008),extra=ex,neck=(.92,1.06),root=.80,end=-2.9,nsp=12,h=.0105,tris=17000,pad=.05)
n0=len(b.parts); eye(b,(.078,1.315,.052),.030,(.9,.3,.25),'head',.30,20,12); dent(b,o,14,1.50,.36,.082,.022,.075,ra=.2,rb=.10)
paired(b,'pec@a:fin',(.112,.86,-.02),(.75,-.5,.05),(-.1,-.7,-.5),.20,lambda v:.06+.10*math.sin(min(1,v*1.3)*pi*.5),.010,'pec_R','root',rows=12,cols=14,sweep=.3,nb=1); feel(b,'beard@a:string','beard_R',[(.030,1.47,-.02),(.10,1.60,-.10),(.14,1.62,-.26),(.12,1.50,-.40)],.008,.002,'head',2); auto(b,{'pec_R':'pec','beard_R':'beard'}); lr(b,n0)
F=lambda k,a,c:lambda u:k*(.45+.55*math.sin(min(1,u*a+.1)*pi*.5))*(1-.35*u**c)
back(b,o,'dorsal@a:fin',.95,-2.98,F(.125,6,3),(-.4,1),(-1,.35),30,.008,9,110,wave=.10,ripple=7.); back(b,o,'anal@a:fin',.30,-2.98,F(.10,6,3),(-.4,1),(-1,.35),26,.008,8,96,side=-1,wave=.10,ripple=6.)
back(b,o,'dorsal@b:fin',.98,-1.4,lambda u:.44*(1-u)**.8+.06,(-.1,1),(-.9,.6),24,.008,16,80,spiny=.35,wave=.05,ripple=4.); spikes(b,o,'dorsal@c:horn',[.9-.16*i for i in range(22)],lambda t:.13*(1-.6*t),.012,-.08); b.spike('horn@a:horn',(0,1.44,.045),(0,1.86,.20),.022,(0,.03,-.04),8,10,'head',.9)
# the bag under the jaw, for the ones that swallow
U=np.linspace(0,1,26); V=np.linspace(-1,1,33); S=[]
for u in U:
    y=1.46-.62*u; q=o.low((0,y,float(zm(y)))); sag=.42*math.sin(min(1,u*1.15)*pi)**.8+.02; wd=.02+.10*min(1,u*2.4)**.6; S.append([(math.sin(v*pi/2)*wd*(1+.9*math.sin(u*pi)*math.cos(v*pi/2)),q[1],q[2]-sag*math.cos(v*pi/2)**.75-.012) for v in V])
b.at=None; b.sheet('pouch@a:web',np.array(S),.008,lambda v:{'jaw':ss(.92,1.12,v[:,1]),'root':1-ss(.92,1.12,v[:,1])},1.); b.parts[-1]['b']=b.parts[-1]['v'].copy()
lure(b,(0,1.36,.10),.8); y=-2.95; b.at=A(0,y,0); b.ball('tip@a:lamp',(0,-3.10,0),.040,14,9,'spine_11',1.,sq=(.8,1.7,.8)); b.at=None; b.meta['bare'].append('tip')
b.breed(ao=.2)
