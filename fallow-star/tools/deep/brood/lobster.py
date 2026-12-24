"""LOBSTER: a siege engine kept in polite company. Great shears held out in front, a knuckled back, armour to the last joint."""
from kin import *
b=Brood('lobster','crab',len=3.0,mouth=[.95,-.06],legs=8,bare=['thorn','lamp'])
b.bone('root',(0,.30,0),(0,.8,0)); Yk=[-.02,-.24,-.46,-.68,-.90,-1.10,-1.30]; b.chain('spine',[(0,y,-.01*i) for i,y in enumerate(Yk)],'root')
bd=body([(.98,.035,.04,.05,.03),(.86,.10,.10,.10,.02),(.66,.175,.175,.14,.01),(.36,.215,.225,.165,.0),(.06,.205,.215,.155,0),(-.06,.19,.20,.145,0)],2.4)
f=lambda x,y,z:bd(x,y,z)+.013*np.exp(-((y-.34+.22*np.cos(x*7)*(z>0)-.1)/.018)**2)*(z>.03)-.010*np.exp(-(((np.abs(x)-.10)/.03)**2))*(z>.1)*ss(.4,.8,y)-.004*np.maximum(0,np.sin(x*62)*np.sin(y*58))*(z>.05)
b.sculpt('body:shell',f,(-.27,-.13,-.24),(.27,1.05,.29),.0105,9000,True,w='root',st=lambda v:np.stack([np.clip((1.-v[:,1])/2.4,0,1),np.arctan2(v[:,2],np.abs(v[:,0]))/pi+.5],1)); Q=[(y,-.01*i,.195-.014*i,.200-.018*i,.13-.008*i) for i,y in enumerate(Yk)]; segs(b,'body:shell',Q,[f'spine_{i:02d}' for i in range(6)],.35,36,.07,.8,1.)
n0=len(b.parts); stalkeye(b,(.085,.90,.075),(.7,.6,.4),.05,.036,'root'); feelers(b,'feel:string','fea_R',(.07,.96,.0),(.25,1,.25),2.3,.022,'root','feel',6,.9,.7,60,48); feelers(b,'feel:string','feb_R',(.04,.98,.03),(.15,1,.7),.60,.009,'root','feel',2,.5,.5,16,14)
for i in range(4): p=A(.17,.52-.16*i,-.10); d=unit(A(1,.55-.42*i,0)); limb(b,'leg@a:shell',f'leg_{i}_R',[p,p+d*.18+A(0,0,.03),p+d*.46+A(0,0,.13),p+d*.66+A(0,0,-.04),p+d*.76+A(0,0,-.30)],(.040,.042,.034,.026,.007),'root','leg',k=10,cuff=.14)
def big(v,W,L,k,slim=1.):
    p=A(.15,.72,-.05); P=[p,p+A(.18,.06,.02),p+A(.30,.32,.03),p+A(.25,.56,.02)]; nm='clw'+v+'_R'; limb(b,f'claw@{v}:shell',nm,P,(.065,.075,.095,.085),'root','claw',k=14,spikes=3,sp=.14,seed=4); pincer(b,f'claw@{v}',P[-1],(-.04,1,-.02),(1,.05,.10),L,W,nm+'_02','snap'+v+'_R','claw',p,8,slim)
big('a',.170,.86,1); big('b',.075,1.30,1,.9); big('c',.26,.74,1)
for i in range(5): p=A(.12,-.13-.22*i,-.11); b.at=p; veil(b,'oar:fin',[(p[0],p[1]+.05,p[2]),(p[0]+.01,p[1],p[2]),(p[0],p[1]-.05,p[2])],[(.35,-.3,-1),(.4,-.4,-1),(.3,-.6,-1)],lambda u:.15*(.6+.4*math.sin(u*pi)),.012,f'oar_{i}_R',f'spine_{i:02d}',7,8,.02,1.,nb=1); b.at=None; auto(b,{f'oar_{i}_R':'oar'})
for a,l in((.40,.40),(.95,.34)): b.at=A(.03,-1.30,-.05); veil(b,'fan@a:shell',[(.03,-1.28,-.05),(.055,-1.29,-.055),(.075,-1.26,-.06)],[(math.sin(a)*.8,-1,-.06),(math.sin(a),-1,-.08),(math.sin(a)*1.35,-.9,-.08)],lambda u:l*(.8+.2*math.sin(u*pi)),.022,f'fan{int(a*100)}_R','spine_05',12,16,.02,1.,nb=1); b.at=None; auto(b,{f'fan{int(a*100)}_R':'fan'})
for i in range(6): p=(.17-.004*i,.70-.13*i,.10); b.spike('thorn@a:horn',p,(.27,.74-.13*i,.20),.020,(0,0,0),7,6,'root',.8); own(b,len(b.parts)-1)
for i in range(5): b.ball('lamp@a:lamp',(.185-.012*i,-.12-.22*i,.03),.022,9,6,f'spine_{i:02d}',.7); own(b,len(b.parts)-1)
lr(b,n0); b.at=A(0,-1.30,-.05); veil(b,'fan@a:shell',[(-.04,-1.29,-.045),(0,-1.30,-.045),(.04,-1.29,-.045)],[(-.2,-1,-.06),(0,-1,-.06),(.2,-1,-.06)],lambda u:.38*(.85+.15*math.sin(u*pi)),.024,'fanm','spine_05',12,14,.0,1.,nb=1); b.at=None; auto(b,{'fanm':'fan'}); b.spike('beak:horn',(0,.86,.09),(0,1.22,.17),.040,(0,0,-.02),9,10,'root',.9); [b.spike('thorn@a:horn',(0,-.16-.22*i,.17-.012*i),(0,-.24-.22*i,.34-.012*i),.026,(0,0,0),7,6,f'spine_{i:02d}',.8) for i in range(6)]
b.meta['foot']=-.40; b.breed(ao=.25)
