"""FUNG: what the damp has to say. Shelves, coral, a net with nobody in it, ink that drips from a bell, cups for whoever is thirsty, and a finger."""
from dry import *
b=Dry('fung','rooted',len=2.0,mouth=[0,1.],axis='z',frame='form',bare=['drop','spot'])
b.bone('root',(0,0,0),(0,0,.4)); b.chain('stem',[(0,0,.0),(0,0,.40),(0,0,.80),(0,0,1.2)],'root'); W=b.along('stem'); rg=np.random.default_rng(9); stc=lambda v:np.stack([np.clip(np.hypot(v[...,0],v[...,1])*1.3,0,1),np.clip(v[...,2]/1.3,0,1)],-1).reshape(-1,2)
def rev(part,c,prof,k=40,wr=0.,tilt=(0,0,1),half_=None,w=W,ph=0.,dens=1.,n_=5):
    t=unit(A(*tilt)); u=unit(np.cross(t,[.2,1,.1])); v_=np.cross(t,u); S=np.array([[A(*c)+t*z+(u*math.cos(a)+v_*math.sin(a))*r*(1+wr*math.sin(a*n_+ph+r*5)*min(1,r*4))+t*wr*r*.6*math.sin(a*(n_+2)+ph) for a in np.linspace(0,2*pi,k,endpoint=False)] for r,z in prof]); st=np.stack(np.broadcast_arrays(np.linspace(0,1,len(prof))[:,None],(np.arange(k)/k)[None]),-1).reshape(-1,2); loft(b,part,S,w,dens,st,True); own(b,len(b.parts)-1)
# a: brackets, one above another, on a rotten post
b.tube('form@a:skin',path([(0,0,-.05),(.03,.02,.4),(-.03,0,.8),(.02,0,1.25)],24),np.linspace(.13,.07,24)*(1+.08*np.sin(np.arange(24)*1.9)),14,W,.8); own(b,0)
for i in range(9): z=.12+.13*i; a=i*2.2; L=.46-.028*i; d=A(math.sin(a),math.cos(a),0); P=np.array([[A(0,0,z)+A(math.sin(a+q),math.cos(a+q),0)*(.05+L*r*(1-.18*abs(q)))+A(0,0,.05*r*r+.02*math.sin(q*7+i)*r) for q in np.linspace(-1.25,1.25,25)] for r in np.linspace(0,1,12)]); b.sheet('form@a:skin',P,np.linspace(.10,.018,12)[:,None],W,.9,np.stack(np.broadcast_arrays(np.linspace(0,1,12)[:,None],np.linspace(.2,.9,25)[None]),-1)); own(b,len(b.parts)-1)
# b: coral
def br(p,d,L,r,n):
    e=p+d*L; Q=path([p,p+d*L*.5+rg.normal(0,.03,3),e],7); b.tube('form@b:skin',Q,np.linspace(r,r*.72,7),8,W,.35); own(b,len(b.parts)-1)
    if n==0: b.ball('form@b:lamp' if rg.random()<.0 else 'form@b:skin',tuple(e),r*.95,8,5,W,.25); own(b,len(b.parts)-1); return
    for k in range(3 if n>2 else 2): br(e,unit(d+rg.normal(0,.42,3)*[1,1,.4]+A(0,0,.32)),L*.80,r*.72,n-1)
for a in np.linspace(0,2*pi,6)[:-1]: br(A(math.sin(a)*.08,math.cos(a)*.08,-.02),unit(A(math.sin(a)*.5,math.cos(a)*.5,1)),.30,.062,3)
# c: the net
rev('form@c:skin',(0,0,0),[(.12,-.05),(.115,.3),(.10,.7),(.085,.98)],22); rev('form@c:skin',(0,0,.92),[(.02,.26),(.10,.245),(.20,.12),(.24,-.06),(.225,-.08),(.12,.0),(.05,.04)],34,.02)
for i in range(18):
    for s in(1,-1): P=np.array([(math.sin(i/18*2*pi+s*q*1.1)*(.16+.40*math.sin(q*pi/2)**.8),math.cos(i/18*2*pi+s*q*1.1)*(.16+.40*math.sin(q*pi/2)**.8),.92-.86*q**1.25) for q in np.linspace(0,1,14)]); b.tube('form@c:string',P,.0095,5,W,.2); own(b,len(b.parts)-1)
# d: ink bells
for (x,y,H,r,l) in((0,0,1.15,.24,.0),(.26,.10,.80,.19,.18),(-.20,.20,.62,.16,-.15),(.05,-.26,.70,.17,.1)):
    b.tube('form@d:skin',path([(x*.5,y*.5,-.04),(x*.8,y*.8,H*.5),(x,y,H*.86)],14),np.linspace(.045,.030,14),9,W,.4); own(b,len(b.parts)-1); rev('form@d:skin',(x,y,H-.34*r/.24),[(.01,.46*r/.24),(r*.45,.42*r/.24),(r*.82,.24*r/.24),(r,.02),(r*1.05,-.06),(r*.97,-.05),(r*.70,.16),(r*.3,.30*r/.24)],34,.03,(l*.4,0,1),dens=.7)
    for q in range(9): a=q/9*2*pi; b.tube('form@d:gum',np.array([(x+math.sin(a)*r*1.02,y+math.cos(a)*r*1.02,H-.34*r/.24-.05),(x+math.sin(a)*r*1.03,y+math.cos(a)*r*1.03,H-.34*r/.24-.05-.05-.12*rg.random())]),np.array([.016,.009]),6,W,.12); own(b,len(b.parts)-1)
# e: cups
for (x,y,z,r,tx,ty) in((0,0,.30,.34,.1,.15),(.34,.18,.14,.20,.4,.2),(-.28,.24,.16,.22,-.35,.25),(-.20,-.30,.12,.18,-.2,-.4),(.26,-.26,.10,.16,.3,-.35)): rev('form@e:skin',(x*.8,y*.8,z-.30*r/.34),[(.03,-.04),(.07*r/.34,.06),(r*.62,.20*r/.34),(r*.96,.44*r/.34),(r,.50*r/.34),(r*.95,.49*r/.34),(r*.6,.29*r/.34),(r*.2,.19*r/.34)],36,.05,(tx,ty,1.4),dens=.9)
# f: fingers
for i in range(5): a=i/5*2*pi+.3; r=.16*(i>0); H=[1.15,.85,.70,.95,.60][i]; P=path([(math.sin(a)*r,math.cos(a)*r,-.05),(math.sin(a)*r*1.5,math.cos(a)*r*1.5,H*.5),(math.sin(a)*r*1.4,math.cos(a)*r*1.4+.03*i,H)],16); b.tube('form@f:skin',P,np.interp(np.linspace(0,1,16),[0,.35,.45,.62,.70,.92,1],[.085,.070,.080,.066,.076,.062,.03]),11,W,.6); own(b,len(b.parts)-1); d=unit(P[-1]-P[-3]); b.ball('form@f:horn',tuple(P[-1]+A(0,.035,-.02)),.045,10,7,W,.2,sq=(.9,.45,1.25)); own(b,len(b.parts)-1)
for v in 'abcdef':
    V=np.concatenate([p['v'] for p in b.parts if b.pn[p['id']].startswith(f'form@{v}')]); V=V[V[:,2]>.35*V[:,2].max()]
    for i in rg.choice(len(V),9,replace=False): b.ball(f'drop@{v}:lamp',tuple(V[i]-A(0,0,.012)),.024,9,6,W,.2,sq=(1,1,1.3)); own(b,len(b.parts)-1)
for i in range(16): a=i*2.4+1; b.ball('spot@a:gem',(math.sin(a)*(.1+.02*i),math.cos(a)*(.1+.02*i),.02),.030+.015*(i%3),8,5,'root',.2); own(b,len(b.parts)-1)
b.breed(ao=.3)
