"""SCORP: the old sea-scorpion. Grocer's scoops for hands or a cage of spines, paddles behind, a tail in twelve hoops ending in a knife. Bigger than it has any right to be."""
from kin import *
b=Brood('scorp','scorp',len=3.4,mouth=[.95,-.06],legs=6,bare=['cage','thorn','lamp'])
b.bone('root',(0,.35,0),(0,.8,0)); Ys=[.30,.12,-.06,-.24,-.42,-.60,-.78,-.96,-1.14,-1.32,-1.50,-1.70]; b.chain('spine',[(0,y,0) for y in Ys]+[(0,-2.25,.02)],'root')
def f(x,y,z): a=np.abs(x); q=((a/.40)**3.2+(np.abs(y-.62)/.34)**3.2)**(1/3.2); d=np.maximum((q-1)*.30,(np.abs(z-.02)-.13*np.sqrt(np.maximum(0,1.08-q*q))-.012)*.8); d=smin(d,ell(a,y,z,(.215,.70,.115),(.085,.13,.055)),.03); d=d-.008*np.exp(-((q-.90)/.035)**2)*(z>0); return d-.004*np.maximum(0,np.sin(x*55)*np.sin(y*51))*(z>.05)
b.sculpt('body:shell',f,(-.46,.22,-.20),(.46,1.04,.26),.0115,6000,True,w='root',st=lambda v:np.stack([np.clip((1.-v[:,1])/3.2,0,1),np.clip(.5+v[:,2]*3,0,1)],1)); W=[.385,.43,.44,.425,.395,.35,.295,.235,.185,.155,.135,.115,.10]; H=[.13,.155,.16,.155,.145,.135,.125,.115,.105,.095,.085,.075,.065]; Q=[(Ys[i] if i<12 else -1.90,0,W[i],H[i],H[i]*.75) for i in range(13)]; segs(b,'body:shell',Q,[f'spine_{i:02d}' for i in range(12)],.25,40,.045,.85,.8,2.5)
n0=len(b.parts); b.at=A(.215,.70,.12); b.ball('eye:eye',(.215,.70,.145),.060,18,11,'root',1.2,sq=(.8,1.45,.7),ax=(.3,.3,.9)); b.at=None
for i,(a,L) in enumerate([(.70,.66),(.25,.78),(-.15,.86)]): d=A(math.cos(a),math.sin(a),0); p=A(.30,.74-.16*i,-.05); limb(b,'leg@a:shell',f'leg_{i}_R',[p,p+d*.20*L+A(0,0,.05),p+d*.60*L+A(0,0,.16),p+d*.90*L+A(0,0,.0),p+d*1.05*L+A(0,0,-.34)],(.040,.042,.034,.026,.006),'root','leg',k=10,spikes=3,sp=.12,seed=i)
p=A(.33,.42,-.04); limb(b,'pad@a:shell','pad_R',[p,p+A(.22,-.05,.02),p+A(.48,-.22,.02),p+A(.62,-.46,.0)],(.055,.055,.050,.05),'root','pad',k=12,flat=.6); b.at=p; S=[]; 
for t in np.linspace(0,1,14): c=p+A(.60,-.44,0)+A(.16,-.44,0)*t; w_=.16*math.sin(min(1,t*.92+.10)*pi)**.7+.01; S.append([(c[0]+math.cos(a)*w_*.95,c[1]+math.cos(a)*w_*.32,c[2]+math.sin(a)*.018*(1-t*.6)) for a in np.linspace(0,2*pi,16,endpoint=False)])
loft(b,'pad@a:shell',np.array(S),'pad_R_02',.9); b.at=None
def hand(v,L,W_,sl): p=A(.16,.90,-.04); P=[p,p+A(.14,.20,.02),p+A(.24,.56,.04),p+A(.17,.88,.02)]; nm='hnd'+v+'_R'; limb(b,f'claw@{v}:shell',nm,P,(.045,.050,.052,.050),'root','claw',k=12,cuff=.16); pincer(b,f'claw@{v}',P[-1],(-.10,1,-.02),(1,0,.15),L,W_,nm+'_02','snap'+v+'_R','claw',p,10,sl,hook=.36)
hand('a',.78,.115,1.); hand('b',1.15,.080,.9)
p=A(.18,.86,-.06); 
for j in range(3): q=p+A(.02*j,-.03*j,-.01*j); limb(b,'cage@a:shell',f'cag_{j}_R',[q,q+A(.18+.05*j,.16-.05*j,.03),q+A(.26+.08*j,.46-.08*j,-.02),q+A(.20+.10*j,.72-.14*j,-.12)],(.034,.034,.028,.008),'root','cage',k=9,spikes=7,sp=.42,seed=j)
for i in range(11): b.spike('thorn@a:horn',(W[i+1]*.97,Ys[i]-.13,0),(W[i+1]+.10,Ys[i]-.32,-.01),.024,(.01,0,0),7,7,f'spine_{i:02d}',.7); own(b,len(b.parts)-1)
for i in range(9): b.ball('lamp@a:lamp',(W[i+1]*.55,Ys[i]-.09,H[i+1]*.86),.022,9,6,f'spine_{i:02d}',.6); own(b,len(b.parts)-1)
lr(b,n0); b.at=A(0,-1.86,0); b.spike('tail@a:horn',(0,-1.84,.0),(0,-2.62,.05),.070,(0,0,.03),12,16,'spine_11',.9,flat=.45); S=[]
for t in np.linspace(0,1,12): w_=.24*math.sin(min(1,t*.95+.08)*pi)**.6+.01; S.append([(math.cos(a)*w_,-1.84-.50*t,math.sin(a)*.026*(1-t*.5)+.03*(1-abs(math.cos(a)))*(math.sin(a)>0)) for a in np.linspace(0,2*pi,20,endpoint=False)])
loft(b,'tail@b:shell',np.array(S),'spine_11',.9); b.spike('tail@c:horn',(0,-1.84,.02),(0,-2.20,.42),.065,(0,-.16,-.02),12,16,'spine_11',.9); b.ball('tail@c:shell',(0,-1.92,.02),.095,16,10,'spine_11',.8,sq=(1,1.3,1)); b.at=None; b.meta['foot']=-.38; b.breed(ao=.3)
