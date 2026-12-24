"""MOLE: a muff with hands. No eyes worth the name; spades in front, a star or a trumpet for a nose; comes up through the carpet, apologises, goes down again."""
from dry import *
b=Dry('mole','run',len=2.0,mouth=[1.0,-.12],legs=4,bare=['lamp','saddle','tusk'],tails='tail')
T=[(1.04,.030,.030,.028,-.06),(.96,.065,.060,.055,-.05),(.82,.115,.115,.100,-.02),(.62,.20,.20,.17,.0),(.36,.285,.265,.24,.0),(.05,.32,.29,.27,.0),(-.30,.31,.285,.265,.0),(-.58,.225,.21,.20,-.01),(-.76,.10,.10,.10,-.03),(-.84,.02,.02,.02,-.03)]
o=fish(b,T,2.2,jaw=dict(y=.76,z=-.075,ang=.24,zm=lambda y:-.080,wall=.02,deep=.035,tongue=None),neck=(.52,.64),root=.20,nsp=3,h=.0125,tris=7000); n0=len(b.parts); eye(b,(.095,.74,.045),.016,(.9,.4,.3),'head',.4,12,8); dent(b,o,8,.99,.2,.055,.022,.05)
p=A(.24,.42,-.10); limb(b,'leg:skin','leg_0_R',[p,p+A(.14,.02,-.08),p+A(.20,.12,-.20),p+A(.22,.20,-.24)],(.120,.110,.100,.09),'root','leg',k=12,cuff=.05,neck=.9); b.at=p; c=p+A(.22,.16,-.24)
b.sculpt('leg:skin',lambda x,y,z:ell(x,y,z,tuple(c),(.12,.15,.055)),tuple(c-A(.2,.25,.12)),tuple(c+A(.2,.25,.12)),.015,700,w='leg_0_R_02')
for i in range(5): a=-.62+.36*i; d=A(math.sin(a+.25),math.cos(a+.25),-.05); b.spike('leg:horn',tuple(c+d*.09),tuple(c+d*.33+A(0,0,-.03)),.034,(0,0,.035),9,8,'leg_0_R_02',.6,flat=.5)
b.at=None; limb(b,'leg:skin','leg_1_R',[(.20,-.44,-.12),(.27,-.34,-.26),(.25,-.50,-.32),(.27,-.40,-.36)],(.100,.070,.050,.040),'spine_01','leg',k=10,cuff=.05,neck=.9); b.at=A(.20,-.44,-.12); toes(b,'leg:skin','leg:horn',(.27,-.40,-.355),(.15,1,0),5,.10,.020,'leg_1_R_02',.6,(0,0,-1),.15,7,3,.6,.5,.2); b.at=None
b.at=A(.04,1.03,-.06); 
for i in range(11): a=-pi/2+pi*(i+.5)/11; d=A(math.cos(a),.30,math.sin(a)); r=[.15,.20,.17][i%3]; P=[A(.0,1.03,-.055)+A(math.cos(a),0,math.sin(a))*.025,A(0,1.05,-.055)+d*r*.6,A(0,1.05,-.055)+d*r+A(0,.03,0)]; b.tube('nose@a:gum',path(P,9),np.interp(np.linspace(0,1,9),[0,.7,1],[.016,.013,.018]),7,'head',.5)
b.at=None; b.at=A(.05,.98,-.09); b.spike('tusk@a:tooth',(.05,.96,-.08),(.09,1.16,.04),.022,(.02,.05,-.05),8,8,'head',.4); b.at=None; lr(b,n0)
b.at=A(0,1.0,-.055); P=path([(0,1.0,-.055),(0,1.16,-.045),(0,1.32,-.02),(0,1.44,.03)],14); b.chain('hose',[P[0],P[4],P[9],P[13]],'head'); b.tube('nose@b:skin',P,np.interp(np.linspace(0,1,14),[0,.7,.9,1],[.042,.034,.040,.062])*(1+.10*np.abs(np.sin(np.arange(14)*1.7))),12,b.along('hose'),.7); b.ball('nose@c:gum',(0,1.055,-.055),.040,12,8,'head',.4,sq=(1.2,.8,.9)); b.at=None; auto(b,{'hose':'nose'})
P=path([(0,-.78,-.03),(0,-.92,.02),(0,-1.05,.08)],10); b.at=P[0]; b.chain('taila',[P[0],P[5],P[9]],'spine_02'); b.tube('tail@a:skin',P,np.linspace(.040,.016,10),8,b.along('taila'),.4); b.at=None; auto(b,{'taila':'tail'})
for i in range(10): a=-1.2+.27*i; b.ball('lamp@a:lamp',(math.sin(a)*.32,-.10,math.cos(a)*.29),.020,8,5,o.w,.3); own(b,len(b.parts)-1)
half_=[half(b,'saddle@a:cloth',np.linspace(.24,-.42,14),lambda t:.335,lambda t:.312,-.005,s*.0,s*1.25,.014,o.w,skst(1.04,-.84),12) for s in(1,-1)]
face=lambda c:np.clip((.94-c[:,1])/.16,0,1)
b.fur('fur@a:fur',0,4600,lambda q:np.interp(q[:,1],[-.8,0,.5,.9],[.075,.080,.070,.04]),.0125,lay=(0,-1,-.2),stand=.20,where=face,clump=.05,wild=.10); b.fur('fur@b:fur',0,2600,lambda q:np.interp(q[:,1],[-.8,0,.5,.9],[.24,.26,.18,.06]),.0115,lay=(0,-.8,-.5),stand=.32,where=face,clump=.22,seed=2); b.meta['foot']=-.37; b.breed(ao=.25)
