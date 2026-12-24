"""OCTO: a head with eight ways of saying no. Bag, siphon, arms that taper to nothing with two rows of cups; a skirt between them, or ears, or a crown of warts."""
from kin import *
b=Brood('octo','octo',len=2.6,mouth=[0,-.2],axis='z',bare=['ear','horn','hook'])
def f(x,y,z):
    a=np.abs(x); d=ell(x,y,z,(0,-.30,.52),(.30,.40,.33)); d=smin(d,ell(x,y,z,(0,.02,.26),(.20,.21,.17)),.12); d=smin(d,ell(a,y,z,(.125,.095,.36),(.085,.10,.095)),.06); d=smin(d,ell(x,y,z,(0,.0,.08),(.27,.27,.12)),.10); d=smin(d,rc(a,y,z,(.20,-.02,.18),(.30,.03,.27),.050,.035),.05); d=smax(d,-rc(a,y,z,(.26,.04,.24),(.36,.12,.30),.022,.03),.01); return d-.006*np.sin(x*40+y*13)*np.sin(z*37+x*9)*ss(.2,.5,z)
b.bone('root',(0,0,.10),(0,0,.30)); b.chain('mantle',[(0,-.05,.34),(0,-.28,.50),(0,-.52,.60),(0,-.70,.62)],'root'); mw=b.along('mantle'); 
def w(v): d=v-A(0,-.05,.34); k=ss(-.02,.16,d@unit(A(0,-.75,.45))); o={q:c*k for q,c in mw(v).items()}; o['root']=1-k; return o
b.sculpt('body:skin',f,(-.42,-.78,-.10),(.42,.38,.95),.0135,11000,True,w=w,st=lambda v:np.stack([np.clip((.35-v[:,1])/1.05,0,1)*.9,np.clip((v[:,2]+.05)/.9,0,1)],1)); n0=len(b.parts); eye(b,(.158,.135,.395),.052,(.78,.55,.28),'root',.42); NM={}
def arm(i,a,s):
    nm=f'arm_{i}_{s}'; NM[nm]=a*(1 if s=='R' else -1); d=A(math.sin(a),math.cos(a),0); L=1.55-.06*i; P0=d*.15+A(0,0,.05); pts=[P0,P0+d*.34*L+A(0,0,-.10),P0+d*.66*L+A(0,0,-.17),P0+d*.88*L+A(0,0,-.10)+A(d[1],-d[0],0)*.06,P0+d*.98*L+A(0,0,.04)+A(d[1],-d[0],0)*.15]; P=path(pts,46); C=[P[int(round(j*45/6))] for j in range(7)]; b.chain(nm,C,'root'); w_=b.along(nm); t=np.linspace(0,1,46); R=.098*(1-.95*t**.75); b.at=P0; b.tube('arm@a:skin',P,R,14,w_,.9)
    for j in range(3,44,2):
        T_=unit(P[j+1]-P[j-1]); inn=unit(np.cross(T_,np.cross(A(0,0,-1),T_))); sd=np.cross(T_,inn); q=P[j]+inn*R[j]*.86
        for m in(1,-1):
            c=q+sd*m*R[j]*.40; r=R[j]*.36; h=np.linspace(0,2*pi,8,endpoint=False); S=[[c+inn*r*g+(T_*math.cos(k)+sd*math.sin(k))*r*e for k in h] for g,e in((-.3,.95),(.25,1.),(.42,.80),(.10,.45))]; loft(b,'arm@a:gum',np.array(S),w_,.5)
        if j%4==3: b.spike('hook@a:horn',tuple(q),tuple(q+inn*R[j]*1.5+T_*R[j]*.7),R[j]*.26,tuple(-T_*R[j]*.4),5,4,w_,.7)
    b.at=None; auto(b,{nm:'arm'})
for i,a in enumerate((.42,1.16,1.94,2.72)): arm(i,a,'R')
veil(b,'ear@a:fin',[(.20,-.22,.60),(.25,-.32,.58),(.24,-.44,.56)],[(.7,.2,.6),(.9,0,.35),(.7,-.4,.4)],lambda u:.34*(.5+.5*math.sin(u*pi)),.016,'ear_R','mantle_01',14,20,.08,1.,nb=2); b.grow(['ear_R_00','ear_R_01'],(.25,-.32,.58),'ear'); b.parts[-1]['b']=np.broadcast_to(A(.25,-.32,.58),b.parts[-1]['v'].shape).copy(); b.spike('horn@a:horn',(.13,.05,.44),(.20,-.02,.74),.030,(.02,.03,0),8,9,'root',.8); lr(b,n0); NM.update({b.other(k):-a for k,a in list(NM.items())})
def skirt(v,L,th,sc):
    an=np.linspace(-pi,pi,97); R0=[(math.sin(a)*.16,math.cos(a)*.16,.045) for a in an]; near=lambda a:min(abs((a-q+pi)%(2*pi)-pi) for q in NM.values()); D=[(math.sin(a),math.cos(a),-.20) for a in an]; b.at=A(0,0,.05); rayfin(b,f'skirt@{v}:web',R0,D,lambda u:L*(1-sc*min(1,near(-pi+2*pi*u)/.38)**1.2),th,None,armw(NM,1.5,6,(0,0,.05),'z'),18,97,wave=0.,edge=0.); b.at=None
skirt('a',.62,.022,.45); skirt('b',1.42,.014,.22); b.spike('beak:horn',(0,.0,.0),(0,.02,-.12),.050,(0,.02,0),9,6,'root',.7); b.breed(ao=.3)
