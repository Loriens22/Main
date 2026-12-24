"""BELL: a lampshade that breathes. Glass outside, rooms inside, four frilled arms and a curtain of threads. Shallow, tall, or pleated like a hat; some carry stripes, some a whole crown."""
from kin import *
b=Brood('bell','bell',len=3.6,mouth=[0,-.3],axis='z',frame='bell',bare=['crown','lead','bead','stripe'],rim=12)
b.bone('root',(0,0,0),(0,0,.3)); N=12; rim(b,N,.86,.18,L=.62,drop=.36); w=rimw(N,.86,.62)
bowl(b,'bell@a:glass',[(0,.52),(.30,.485),(.58,.36),(.78,.14),(.86,-.10),(.84,-.20)],[(0,.36),(.28,.33),(.52,.22),(.70,.04),(.80,-.12),(.84,-.20)],w,lap=24,lapd=-.055); bowl(b,'bell@b:glass',[(0,.98),(.16,.955),(.34,.82),(.52,.46),(.66,.08),(.80,-.20)],[(0,.80),(.14,.77),(.28,.66),(.44,.34),(.60,.0),(.80,-.20)],w,lap=16,lapd=-.08,rib=.05,ribn=16); bowl(b,'bell@c:glass',[(0,.30),(.35,.33),(.66,.26),(.95,.06),(1.12,-.10),(1.10,-.17)],[(0,.17),(.35,.20),(.62,.14),(.88,-.03),(1.06,-.14),(1.10,-.17)],w,lap=36,lapd=-.09,rib=.07,ribn=36,wob=.02)
for i in range(4): # rooms
    a=i*pi/2+pi/4; c=A(math.sin(a)*.25,math.cos(a)*.25,.20); t=np.linspace(-2.5,2.5,26); P=np.array([c+A(math.sin(a+q)*.145,math.cos(a+q)*.145,.02*math.cos(q*3)) for q in t]); b.at=A(0,0,.2); b.tube('gut:gum',P,.036*(1+.35*np.sin(np.linspace(0,1,26)*17*pi)),9,'root',.7); b.at=None
b.at=A(0,0,.2); b.sculpt('gut:gum',lambda x,y,z:smax(ell(x,y,z,(0,0,.10),(.20,.20,.22))+.02*np.cos(np.arctan2(x,y)*4),-ell(x,y,z,(0,0,-.12),(.09,.09,.16)),.03),(-.26,-.26,-.16),(.26,.26,.36),.018,1200,w='root'); b.at=None
for i in range(4): a=i*pi/2; d=(math.sin(a),math.cos(a),0); lace(b,'mouth@a:web',f'lace_{i:02d}x',(d[0]*.09,d[1]*.09,.0),d,2.3,.23,'root','mouth',6,58,13,.62,i*1.7,.9,11.)
for i in range(8): a=(i+.5)*pi/4; d=(math.sin(a),math.cos(a),0); lace(b,'mouth@b:web',f'club_{i:02d}x',(d[0]*.13,d[1]*.13,.0),d,.85,.17,'root','mouth',3,30,13,.95,i*1.3,.7,5.)
for i in range(N): a=i/N*2*pi; hang(b,'thread@a:string',f'thr_{i:02d}x',(math.sin(a)*.83,math.cos(a)*.83,-.19),2.7,.0075,.0022,f'rim_{i:02d}x_01','thread',7,4,30,.05,i,.35,5,.055)
for i in range(N): a=(i+.5)/N*2*pi; b.at=A(math.sin(a)*.84,math.cos(a)*.84,-.18); b.ball('bead@a:lamp',(math.sin(a)*.845,math.cos(a)*.845,-.185),.027,9,6,w,.6); b.at=None
for i in range(4): a=i*pi/2+pi/4; hang(b,'lead@a:web' if False else 'lead@a:string',f'led_{i:02d}x',(math.sin(a)*.80,math.cos(a)*.80,-.18),4.2,.022,.005,f'rim_{int(round((i+.5)*3))%N:02d}x_01','lead',9,6,44,.03,i+7,.6,1,0,6,14)
rg=np.random.default_rng(2)
for i in range(11): a=i/11*2*pi; r=.16+.05*(i%2); q=A(math.sin(a)*r,math.cos(a)*r,.50); b.at=A(0,0,.5); d=A(math.sin(a)*.55,math.cos(a)*.55,1); L=.30+.14*(i%2); b.tube('crown@a:string',path([q,q+d*L*.5,q+d*L+A(0,0,.05)],8),np.linspace(.013,.008,8),6,'root',.5); b.ball('crown@a:lamp',tuple(q+d*L+A(0,0,.07)),.030,10,7,'root',.5); b.at=None
for i in range(16): # painted stripes stand up a little
    a=i/16*2*pi; P=path([(math.sin(a)*r,math.cos(a)*r,z+.012) for r,z in((.10,.515),(.30,.485),(.58,.36),(.78,.14),(.86,-.10))],22); b.at=None; b.tube('stripe@a:gem',P,.010+.008*np.sin(np.linspace(0,1,22)*pi),6,w,.5); own(b,len(b.parts)-1)
b.breed(ao=.25)
