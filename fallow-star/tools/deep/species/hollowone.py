"""The Hollow Organism of Vespera. Not one animal but thousands of the same kind that never let go: they line the mouth of a great cave and are the mouth. Tall mineral fins that lean inward, pale wedges in rows between them, dark skins stretched from fin to fin, small round rooms with a fire in each. It cannot walk and does not have to. When something heavy goes past below, the rings tighten, one after the other, and it calls.
Four pieces, set round an opening by the game: a fin with its wedges (three sizes), and the skin between."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from kerakit import *
b=Beast('hollowone'); rg=np.random.default_rng(565)
# one sector of the ring: X along the rim, Y out of the cave, Z towards the middle of the opening
W_=2.6; b.bone('root',(0,0,0),(0,0,.6)); b.chain('fin',[(0,0,.2),(0,.25,1.9),(0,.10,3.5),(0,-.35,4.9)],'root'); b.chain('finb',[(1.30,-.9,.1),(1.32,-.75,1.3),(1.34,-.80,2.4)],'root'); b.chain('finc',[(-1.25,.7,.1),(-1.28,.95,1.0),(-1.30,.85,1.8)],'root')
def base(x,y,z): # the bed they all grew on
    d=z-.28-.22*noise(x,y,0*z,.9,3)-.09*noise(x,y,z,2.4,4)-.25*np.exp(-((y+.1)/.9)**2); return np.maximum(smax(d,np.abs(y)-1.75,.3),np.maximum(-z-.35,np.abs(x)-W_-.02))
RM=[(-1.9,-.55,.30),(-.75,-.62,.36),(.62,-.70,.30),(2.0,-.35,.26),(-1.95,1.05,.20),(.72,1.02,.27),(1.70,.85,.22),(-.55,1.05,.18)]
def room_(i):
    x,y,r_=RM[i]; out=unit(np.array([.15*math.sin(i*2.1),(-.55 if y<0 else .75),.75])); z0=float(on(base,(x,y,1.0))[2]); return np.array([x,y,z0-.10]),out,r_
RO=[room_(i) for i in range(len(RM))]
def bed(x,y,z):
    d=base(x,y,z)
    for c,o,r_ in RO:
        h=(x-c[0])*o[0]+(y-c[1])*o[1]+(z-c[2])*o[2]; q=np.sqrt(np.maximum((x-c[0])**2+(y-c[1])**2+(z-c[2])**2-h*h,0)); d=smin(d,np.maximum(q-r_*1.75,h-r_*.12),.12); d=smax(d,-np.maximum(q-r_*1.04,-(h+r_*.85)),.03)
    return d
sk=b.sculpt('shell',bed,(-2.7,-1.95,-.40),(2.7,1.95,1.15),.050,9000,False,w='root',dens=.42)
def fin(nm,K,h0,th,part='crest',seed=0,N=34,M=17):
    Q=path(K,N); t=np.linspace(0,1,N); D=unit(np.gradient(Q,axis=0)); sd=unit(np.cross(D,np.array([0,1.,0]))); f_=unit(np.cross(sd,D)); v=t[:,None]; u=np.linspace(-1,1,M)[None]; wd=h0*(1-.80*v**1.5)*(1-ss(.80,1.,v)*.93)*(1+.10*np.sin(v*23+seed)+.06*np.sin(v*51+seed*2)*(np.abs(u)>.7)); hook=.16*h0*np.sin(v*pi*1.5)
    P=Q[:,None]+f_[:,None]*(u*wd+hook)[...,None]+sd[:,None]*(.13*h0*np.sin(v*4+u*1.5+seed)*(1-.4*v)+.05*h0*np.sin(u*9+seed))[...,None]; b.sheet(part,P,th*(1-.55*v)*(1-.80*np.abs(u)**2.2)*(1+.28*np.cos(u*21)),b.along(nm),.62,np.stack(np.broadcast_arrays(np.abs(u),v),-1)); return Q,sd,f_
F1=fin('fin',[(0,0,-.1),(0,.05,.8),(0,.28,2.0),(0,.12,3.5),(0,-.40,5.05)],.74,.30,seed=1); F2=fin('finb',[(1.30,-.9,-.1),(1.32,-.72,1.2),(1.34,-.85,2.5)],.46,.19,seed=4,N=24,M=13); F3=fin('finc',[(-1.25,.7,-.1),(-1.28,.98,1.0),(-1.30,.82,1.9)],.40,.17,seed=7,N=22,M=13)
# wedges: shorter than the fins, in two rows, each leaning its own way
for i in range(15):
    row=i%2; x=-2.35+4.7*i/14+rg.normal()*.05
    if abs(x)<.30: continue
    y=(.62 if row else -.28)+rg.normal()*.08; H=(.95+.65*rg.uniform())*(1.15 if row else .85); le=rg.normal(size=2)*.12; nm='fin_00' if abs(x)<.9 else 'finb_00' if x>0 else 'finc_00'; v=np.linspace(0,1,12)[:,None]; u=np.linspace(-1,1,9)[None]; wd=.21*(1-v**1.5*.985)*(1+.12*np.sin(v*19+i)); c=np.array([x,y,.18]); P=c+np.stack(np.broadcast_arrays(u*wd+le[0]*v**1.5,.30*v**2*(-1 if row else 1)*.5+le[1]*v+.10*(1-u*u)*(1 if row else -1)*(1-v),H*v-.10*np.abs(u)*(1-v)),-1); b.sheet('plate',P,.075*(1-.75*np.abs(u)**1.6)*(1-.7*v),nm,.7,np.stack(np.broadcast_arrays(np.abs(u),v),-1))
# small round rooms with a lip, and a fire at the back
for i,(x,y,r) in enumerate(RM):
    c,out,r=RO[i]; u_=unit(np.cross(out,[1,0,.2])); v_=np.cross(out,u_); pr=[(1.55,-.12),(1.36,.10),(1.18,.25),(1.0,.33),(.86,.30),(.80,.18),(.84,.0),(.86,-.22),(.74,-.46),(.40,-.62),(.0,-.66)]; a=np.linspace(0,2*pi,25); k=1+.08*np.sin(a*3+i)+.05*np.sin(a*7+2*i); P=np.stack([c+out*(h*r*1.9)+u_*(np.cos(a)*R_*r*k)[:,None]+v_*(np.sin(a)*R_*r*k)[:,None] for R_,h in pr]); b.sheet('cup',P,.012,'root',.75,np.stack(np.broadcast_arrays(np.linspace(0,1,len(pr))[:,None],a[None]/(2*pi)),-1))
# dark skins from fin to fin, slack, with ribs in them; and pleats that close when it pulls itself together
def skin(A,B_,na,nb,sag,seed):
    N=16; ia=np.linspace(2,int(len(A)*.72),N).astype(int); ib=np.linspace(2,int(len(B_)*.80),N).astype(int); u=np.linspace(0,1,15)[None]; pa,pb=A[ia],B_[ib]; v=np.linspace(0,1,N)[:,None]; P=pa[:,None]*(1-u)[...,None]+pb[:,None]*u[...,None]; dip=np.sin(u*pi)*(.10+.42*v**1.4); P=P+np.stack(np.broadcast_arrays(0*dip,sag*np.sin(u*pi)*np.sin(v*pi)+.035*np.sin(u*pi*9+seed)*(1-.3*v),-dip),-1)
    wa,wb=b.along(na),b.along(nb)
    def w(q): t=np.clip((q[:,0]-pa[:,0].mean())/(pb[:,0].mean()-pa[:,0].mean()),0,1); X=wa(q) if callable(wa) else {wa:1.}; Y=wb(q) if callable(wb) else {wb:1.}; o={k_:v_*(1-t) for k_,v_ in X.items()}; [o.__setitem__(k_,o.get(k_,0)+v_*t) for k_,v_ in Y.items()]; return o
    b.sheet('skin',P,.010*(1+1.2*np.abs(np.cos(u*pi*4.5))**6)*np.ones((N,1)),w,.6,np.stack(np.broadcast_arrays(u,v),-1))
skin(F1[0],F2[0],'fin','finb',-.25,1); skin(F1[0],F3[0],'fin','finc',.22,4)
fw=follow(b,sk); p,n=onskin(sk,130,rg,lambda c,n:(n[:,2]>.3)*1.)
for q,m in zip(p,n): d=unit(m+rg.normal(size=3)*.35); b.spike('hair',q-m*.01,q+d*(.10+.32*rg.uniform()**2),.008,(0,0,.02),4,4,w='root',power=.6,dens=.4)
def paint(T):
    P=T.p; x,y,z=P.T; one=(len(z),3); A=list(shell(T,565,.55,[],[],.55,.9,(0,1.6))); A[0]=lay(A[0],'4a2f29',ss(.62,.2,z+.25*fbm(P,1.6,3))*.8); A[0]=lay(A[0],'8d2a1a',ss(.2,.5,fbm(P,2.2,7))*.35)
    C=list(shell(T,568,.62,[ss(.66,.95,T.t+.10*fbm(P,3,5))*.85],[],.30,.55,(0,5.2),rings=z*.6+T.s*.4)); rb=np.abs(np.cos(T.s*10.5)); C[0]=lay(C[0],'6a5142',(1-rb)**3*.55); C[1]=C[1]*1.6+.008*rb; A=put5(T,'crest',A,C); B=shell(T,571,1.0,[ss(.80,.97,T.t+.06*fbm(P,7,4))*.9],[],.30,.6,(0,2.0),rings=T.t*.8); A=put5(T,'plate',A,B)
    s=T.s; q=mix(np.broadcast_to(hx('c9b697'),one),hx('7c2a1a'),ss(.30,.50,s)); q=lay(q,'ff7a24',ss(.55,.80,s)); q=lay(q,'ffd58a',ss(.82,1.,s)); A=put5(T,'cup',A,[q,.006*np.sin(T.t*2*pi*17)*ss(.1,.3,s)*ss(.6,.4,s)+.004*fbm(P,9,3),.42+0*s,np.clip(ss(.55,.95,s)*(.55+.5*fbm(P,6,5)),0,1),.2+0*s])
    v1,v2,vi=cell(np.stack([T.s*7,T.t*5,0*T.s],1),1.6,31,1.); ve=ss(.07,.0,v2-v1); rib=np.abs(np.cos(T.s*pi*4.5))**6; q=mix(np.broadcast_to(hx('2a0c12'),one),hx('5a1a1c'),ss(-.4,.5,fbm(P,2.,33))); q=lay(q,'8e3a2a',ve*.6); q=lay(q,'14060a',rib*.6); A=put5(T,'skin',A,[q,.004*ve+.006*rib+.002*fbm(P,12,35),.30+.15*fbm(P,5,36),.10*ve,.80-.5*rib]); m=T.is_('hair'); A[0][m]=hx('7a4030'); A[1][m]=0; A[3][m]=0; return A
if __name__=='__main__': run(b,paint,[((4.5,-8.5,4.2),(0,0,2.0),32),((-4.6,-4.2,3.0),(-.4,-.2,1.2),36),((3.2,7.5,2.6),(0,0,2.),33),((.9,-2.6,1.9),(.4,-.5,.8),40)],size=2048,ao=.9,angle=60,light=dict(sky=(.35,.10,.07),sky_e=.9,sun=(-.45,-.45,.7),sun_e=4.5,name='kr'))
