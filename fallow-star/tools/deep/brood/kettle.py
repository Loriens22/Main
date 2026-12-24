"""KETTLE: boils when crossed. A round belly, a spout it breathes and bites through, a lid that lifts to sing, a handle nobody has dared use twice; teapots, coffee pots, watering cans."""
from kin import *
b=Brood('kettle','box',len=1.9,mouth=[.92,.32],frame='body',bare=['stud','frill','lamp'])
b.bone('root',(0,0,0),(0,.4,0)); b.chain('spout',[(0,.40,-.06),(0,.62,.05),(0,.78,.22),(0,.94,.36)],'root'); b.bone('lid',(0,-.16,.42),(0,.16,.44),'root'); b.chain('spine',[(0,-.42,.0),(0,-.62,.0),(0,-.80,.0)],'root')
stl=lambda v:np.stack([np.clip(.5-v[:,1]/1.1,0,1),np.clip(.5+v[:,2]*1.05,0,1)],1)
def pot(v,f,h=.0145,tr=8500): b.sculpt(f'body@{v}:skin' if v else 'body:skin',f,(-.62,-.66,-.60),(.62,.66,.72),h,tr,True,w='root',st=stl); own(b,len(b.parts)-1)
rimr=lambda x,y,z,h,r:-.018*np.exp(-((z-h)/.022)**2)*(np.hypot(x,y)>r)
pot('a',lambda x,y,z:smax(ell(x,y,z,(0,0,-.02),(.52,.52,.46)),-(z+.40),.05)+rimr(x,y,z,.33,.1)+rimr(x,y,z,-.30,.1)); 
def tall(x,y,z): r=np.hypot(x,y); R=np.interp(z,[-.55,-.45,-.1,.3,.52,.6],[.46,.47,.40,.31,.29,.33]); return smax((r-R)*.9,np.abs(z-.0)-.55,.04)-.012*np.exp(-((z-.35)/.02)**2)-.012*np.exp(-((z+.40)/.02)**2)
pot('b',tall); 
def ribbed(x,y,z): a=np.arctan2(x,y); return smax(ell(x,y,z,(0,0,-.04),(.50,.50,.44))+.035*np.abs(np.cos(a*7))**4*ss(.45,.1,np.abs(z+.04))*1.,-(z+.38),.05)
pot('c',ribbed); b.meta['frame']='body'
Q=path([(0,.40,-.08),(0,.62,.02),(0,.76,.20),(0,.96,.38)],34); t=np.linspace(0,1,34); w=b.along('spout'); b.at=A(0,.44,-.04); b.tube('spout@a:skin',Q,np.interp(t,[0,.2,.6,.92,1],[.17,.12,.075,.062,.080]),18,w,1.); q=Q[-1]; d=unit(Q[-1]-Q[-2]); b.tube('spout@a:gum',np.array([q+d*.03,q-d*.03,q-d*.12]),np.array([.060,.050,.035]),12,w,.3)
b.tube('spout@b:skin',Q,np.interp(t,[0,.2,.7,.82,.9,1],[.15,.09,.05,.06,.14,.20]),18,w,1.); u=unit(np.cross(d,[1,0,0])); [b.ball('spout@b:lamp',tuple(q+d*.055+(A(1,0,0)*math.cos(g)+u*math.sin(g))*r),.014,6,4,w,.2) for r,m in((.0,1),(.06,6),(.13,12)) for g in np.linspace(0,2*pi,m+1)[:-1]]
for g in np.linspace(0,2*pi,10)[:-1]: e=A(1,0,0)*math.cos(g)+u*math.sin(g); b.spike('spout@a:tooth',tuple(q+e*.062),tuple(q+e*.042+d*.10),.015,(0,0,0),6,5,w,.4)
b.at=None; b.grow(['spout_00','spout_01','spout_02'],(0,.44,-.04),'spout')
b.at=A(0,0,.42); b.sculpt('lid:skin',lambda x,y,z:smin(smax(ell(x,y,z,(0,0,.40),(.27,.27,.11)),-(z-.40),.02),smin(rc(x,y,z,(0,0,.48),(0,0,.56),.030,.030),ell(x,y,z,(0,0,.60),(.062,.062,.055)),.02),.02),(-.32,-.32,.34),(.32,.32,.70),.0125,1500,w='lid'); [b.spike('lid:tooth',(math.sin(a)*.24,math.cos(a)*.24,.405),(math.sin(a)*.22,math.cos(a)*.22,.33),.016,(0,0,0),6,4,'lid',.3) for a in np.linspace(-1.9,1.9,14)]; b.at=None; b.grow('lid',(0,-.16,.42),'lid')
b.at=A(0,0,.36); b.tube('handle@a:horn',path([(0,.30,.36),(0,.34,.66),(0,.0,.92),(0,-.34,.66),(0,-.30,.36)],30),.026+.018*np.exp(-((np.linspace(0,1,30)-.5)/.16)**2),12,'root',.8); b.at=A(0,-.44,.1); b.tube('handle@b:skin',path([(0,-.40,.30),(0,-.72,.36),(0,-.84,.08),(0,-.68,-.20),(0,-.42,-.26)],30),.040,12,'root',.8); b.at=None
n0=len(b.parts); eye(b,(.335,.335,.13),.085,(.72,.66,.18),'root',.34); eye(b,(.20,.45,.20),.036,(.5,.82,.2),'root',.3,14,9,'eye2@a:eye'); paired(b,'pec@a:fin',(.49,.02,-.12),(.85,-.45,.0),(-.05,-.5,-.85),.30,lambda v:.14+.12*math.sin(min(1,v*1.3)*pi*.5),.011,'pec_R','root',rows=12,cols=18,sweep=.2,nb=1); auto(b,{'pec_R':'pec'})
for i in range(3): a=.55+1.05*i; p=A(math.sin(a)*.34,math.cos(a)*.34,-.38); b.at=p; b.tube('foot@a:skin',path([p+A(0,0,.05),p+A(math.sin(a)*.05,math.cos(a)*.05,-.06),p+A(math.sin(a)*.09,math.cos(a)*.09,-.16)],7),np.interp(np.linspace(0,1,7),[0,.6,.85,1],[.055,.035,.045,.055]),11,'root',.5); b.at=None
lr(b,n0); tail_=[(0,-.72,.05),(0,-.76,.02),(0,-.77,0),(0,-.76,-.02),(0,-.72,-.05)]; b.at=A(0,-.46,0); b.tube('tail@a:skin',path([(0,-.44,0),(0,-.62,0),(0,-.80,0)],9),np.linspace(.12,.035,9),12,b.along('spine'),.6); rayfin(b,'tail@a:fin',tail_,[(0,-.62,.80),(0,-.9,.38),(0,-1,.0),(0,-.9,-.38),(0,-.62,-.80)],lambda u:.36*(.62+.38*abs(2*u-1)**1.3),.010,'taila','spine_01',14,30,.03,1.,1); b.at=None; auto(b,{'taila':'tail','spine':'tail'})
for i in range(14): a=i/14*2*pi; b.ball('stud@a:iron',(math.sin(a)*.505,math.cos(a)*.505,-.02),.024,8,5,'root',.4); own(b,len(b.parts)-1); b.ball('lamp@a:lamp',(math.sin(a)*.40,math.cos(a)*.40,-.32),.024,8,5,'root',.4); own(b,len(b.parts)-1)
rayfin(b,'frill@a:fin',[(math.sin(a)*.27,math.cos(a)*.27,.40) for a in np.linspace(0,2*pi,49)],[(math.sin(a),math.cos(a),.55) for a in np.linspace(0,2*pi,49)],lambda u:.26,.010,None,'root',10,110,wave=.3,ripple=16.); b.breed(ao=.25)
