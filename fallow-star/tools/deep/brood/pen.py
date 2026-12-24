"""PEN: a quill stuck in the mud by somebody who meant to come back. A stem, a bulb, leaves full of small mouths; a bottle-brush, a harp, a whip, a bunch of kettledrums."""
from kin import *
b=Brood('pen','rooted',len=3.2,mouth=[0,1.],axis='z',frame='stem',bare=['top'])
b.bone('root',(0,0,0),(0,0,.3)); C=[(0,0,-.10),(0,-.03,.45),(0,.0,1.0),(0,.06,1.55),(0,.10,2.1),(0,.10,2.7)]; b.chain('stem',C,'root'); w=b.along('stem'); Q=path(C,80); t=np.linspace(0,1,80); b.tube('stem:skin',Q,.060*(1-.80*t)+.05*np.exp(-((t-.06)/.05)**2),14,w,1.); own(b,len(b.parts)-1)
for i in range(22): # leaves, both sides, with polyps on the rim
    k=22+int(i*2.45); p=Q[k]; u=(k-22)/54; L=.62*math.sin(min(1,u*.90+.14)*pi)**.7
    for s in(1,-1):
        b.at=p; r=np.linspace(0,1,9)[:,None]; x=np.linspace(0,1,5)[None]; X=p+A(s*1.,-.15,.42)*L*r[...,None]+A(0,-.16,.0)*(x*np.sin(np.clip(r*.9+.1,0,1)*pi)**.6)[...,None]*1.1+A(0,0,1)*(.10*np.sin(r*3)*L)[...,None]; b.sheet('leaf@a:fin',X,.010,w,.55,np.stack(np.broadcast_arrays(r,x),-1)); [b.ball('leaf@a:lamp',tuple(X[j,-1]+A(0,-.012,0)),.011,6,4,w,.18) for j in range(2,9)]; b.at=None
G=(3-5**.5)*pi
for i in range(170): # the brush
    k=16+int(i*.36); p=Q[min(78,k)]; a=i*G; d=A(math.sin(a),math.cos(a),.22); L=.17*(1-.35*i/170); b.at=p; b.tube('leaf@b:gum',path([p,p+d*L*.6,p+d*L],4),np.array([.012,.011,.013,.017]),5,w,.22); [b.tube('leaf@b:hair',path([p+d*L,p+d*L+A(math.sin(a+g)*.03,math.cos(a+g)*.03,.03)],3),np.array([.005,.004,.002]),3,w,.1) for g in(-1.6,0,1.6)]; b.at=None
for i in range(12): # the harp: strings standing on one bent arm
    x=-.75+1.5*i/11; z=.62+.30*abs(x); b.at=Q[20]; b.tube('leaf@c:string',path([(x,.02,z),(x*1.02,.03,z+.55),(x*1.05,.05,z+1.15-.35*abs(x))],14),np.linspace(.016,.010,14),6,w,.4); b.ball('leaf@c:lamp',(x*1.05,.05,z+1.18-.35*abs(x)),.034,9,6,w,.3); b.at=None
b.at=Q[20]; b.tube('leaf@c:skin',path([(-.80,.02,.90),(-.45,.01,.70),(0,0,.58),(.45,.01,.70),(.80,.02,.90)],26),.034*np.ones(26),9,w,.7); b.at=None
for i in range(9): # drums on wires
    a=i*G; k=30+5*i; p=Q[min(78,k)]; d=A(math.sin(a),math.cos(a),.55); L=.42*(1-.05*i); b.at=p; P=path([p,p+d*L*.5,p+d*L+A(0,0,-.04)],9); b.tube('leaf@d:string',P,np.linspace(.013,.007,9),6,w,.35); b.ball('leaf@d:glass',tuple(P[-1]),.105,18,12,w,.8,sq=(1,1,.86)); b.ball('leaf@d:lamp',tuple(P[-1]),.036,9,6,w,.3); b.at=None
b.at=Q[-1]; b.ball('top@a:lamp',tuple(Q[-1]+A(0,0,.05)),.070,14,9,w,.7,sq=(1,1,1.4)); b.at=None; b.sculpt('foot:shell',lambda x,y,z:ell(x,y,z,(0,0,-.10),(.26,.24,.12))+.02*np.sin(x*20)*np.sin(y*19),(-.34,-.34,-.26),(.34,.34,.08),.02,700,w='root'); b.breed(ao=.2)
