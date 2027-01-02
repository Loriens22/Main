"""Veil Kite, two metres across and four and a half long with its threads: a folded ribbon for a body, a head like a paper boat, two leaves of skin one can read a book through. Metres"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('veilkite'); rg=np.random.default_rng(23); J=lambda s,t:np.stack(np.broadcast_arrays(s,t),-1)
b.bone('root',(0,-.10,0),(0,.28,0)); b.bone('head',(0,.34,.01),(0,.74,.03),'root')
TK=[(0,-.22,0),(0,-.62,-.01),(0,-1.08,-.02),(0,-1.60,-.03),(0,-2.16,-.03),(0,-2.80,-.02)]; b.chain('tail',TK,'root'); al=b.along('tail')
# ---- the core: a slim pod, pearl all through
t=np.linspace(0,1,40); Q=np.stack([0*t,.40-.80*t,.006*np.sin(t*pi)],-1); b.tube('core',Q,.006+.046*np.sin(np.clip(t*.92+.05,0,1)*pi)**.75,14,lambda v:{'root':ss(-.34,-.14,v[:,1]),'tail_00':1-ss(-.34,-.14,v[:,1])},1.6,flat=.005+.060*np.sin(np.clip(t*.92+.05,0,1)*pi)**.75,up=(0,0,1))
t=np.linspace(0,1,80); b.tube('core',path([(0,-.34,0)]+TK[1:],80),.011*(1-t)**.8+.0018,7,al,1.)
# ---- the ribbon behind: folded along the middle, as wide as a hand, its edges waved
R_,C_=74,13; v=np.linspace(0,1,R_)[:,None]; u=np.linspace(-1,1,C_)[None]; y=-.26-2.50*v; w_=(.055+.105*np.sin(np.clip(v*.95+.05,0,1)**.7*pi))*(1-.55*v); fr=.020*np.sin(v*46+u*2)*np.abs(u)**3; P=np.stack([u*w_,y-.05*np.abs(u)*(1-v)+0*u,-.012*v+.55*np.abs(u)*w_+fr],-1); b.sheet('ribbon',P,.0022,al,1.15,J(np.abs(u),v))
# ---- the head: two folds that meet in a keel, like something a child made
def boat(s):
    a=np.linspace(0,1,18)[:,None]; q=np.linspace(0,1,9)[None]; y=.30+.46*a; h=.115*np.sin(np.clip(a*.86+.10,0,1)*pi)**.7+.03*a**3; keel=.004-.060*np.sin(np.clip(a*.9+.08,0,1)*pi)+.055*a**2.4; o=(.082*np.sin(np.clip(a*.95+.10,0,1)*pi)**.65)*(1-a**5); x=s*(.004+o*q**.75*(1+.35*q)); z=keel+h*q-.018*np.sin(q*pi)+.0; return np.stack([x,y+.05*q*a,z*np.ones_like(x)],-1)
for s in(1,-1): b.sheet('head',boat(s),.0030,'head',1.8,J(np.linspace(0,1,9)[None],np.linspace(0,1,18)[:,None]))
n0=len(b.parts)
b.ball('eye',(.060,.548,.014),.0200,14,10,'head',2.2,ax=(.85,.35,.2))
Q=path([(.030,.70,.03),(.10,.96,.10),(.24,1.20,.10)],18); b.chain('feel_R',path([(.030,.70,.03),(.10,.96,.10),(.24,1.20,.10)],3),'head'); t=np.linspace(0,1,18); b.tube('thread',Q,.0032*(1-t)+.0010,5,b.along('feel_R'),1.); b.ball('bead',Q[-1],.011,10,8,'feel_R_01',1.)
# ---- the leaf: from the shoulder to the hip, its edge thinner than breath, seven ribs that do not reach it
WK=[(.03,.06,.0),(.30,.10,.03),(.58,.06,.05),(.84,-.06,.05),(1.04,-.24,.03)]; b.chain('wing_R',WK,'root'); aw=b.along('wing_R')
R_,C_=46,35; v=np.linspace(0,1,R_)[:,None]; u=np.linspace(0,1,C_)[None]; x=.022+1.04*v; le=.30+.16*np.sin(v*pi*.9)-.56*v**2.4; te=-.24-.46*np.sin(np.clip(v*1.10,0,1)*pi)**.9-.10*v; cl=ss(.90,1.,v); mid=(le+te)/2; le=le+(mid-le)*cl**2; te=te+(mid-te)*cl**2; y=le+(te-le)*u; z=.16*v**1.4-.055*np.sin(u*pi)*np.sin(v*pi)+.032*np.sin(v*23+u*2.)*u**3.5+.012*np.sin(u*25)*ss(.86,1,v)+.010*np.sin(v*46)*u**7; P=np.stack([x*np.ones_like(u),y,z],-1); b.sheet('wing',P,.0030*(1-.55*v*np.ones_like(u))*(1-.6*(2*u-1)**6),lambda V_:{**{k:a*ss(.02,.16,V_[:,0]) for k,a in aw(V_).items()},'root':1-ss(.02,.16,V_[:,0])},1.5,J(v,u))
for i in range(7): # ribs
    vv=.10+.125*i; k=np.linspace(0,1,26)[:,None]; uu=.06+.84*k; V_=np.full_like(uu,vv)+.075*k; I=(V_*(R_-1)); i0=np.clip(I.astype(int),0,R_-2); f=I-i0; J0=uu*(C_-1); j0=np.clip(J0.astype(int),0,C_-2); g=J0-j0; p=(P[i0[:,0],j0[:,0]]*(1-f)*(1-g)+P[i0[:,0]+1,j0[:,0]]*f*(1-g)+P[i0[:,0],j0[:,0]+1]*(1-f)*g+P[i0[:,0]+1,j0[:,0]+1]*f*g); b.tube('rib',p,.0036*(1-k[:,0])**.7+.0007,5,aw,.8)
# ---- a veil from the end of the leaf, and threads from its hind edge
SK=[(1.02,-.26,.16),(1.03,-.62,.15),(.96,-1.02,.11),(.90,-1.44,.08),(.84,-1.86,.05)]; b.chain('veil_R',SK,'wing_R_03'); R_,C_=40,7; v=np.linspace(0,1,R_)[:,None]; u=np.linspace(-1,1,C_)[None]; C=path(SK,R_); w_=.055*(1-v)**.6*(.55+.45*ss(0,.15,v))+.004; Pv=C[:,None]+np.stack([u*w_,0*u*w_,.35*np.abs(u)*w_+.014*np.sin(v*34+u)*u],-1); b.sheet('ribbon',Pv,.0016,b.along('veil_R'),.9,J(np.abs(u),.3+.7*v))
for i,(xx,yy,L) in enumerate(((.24,-.60,1.35),(.46,-.68,1.75),(.70,-.62,1.5))): K=[(xx,yy,.02),(xx*.98,yy-L*.34,-.01),(xx*.92,yy-L*.68,-.02),(xx*.90,yy-L,.0)]; b.chain(f'th{i}_R',K,f'wing_R_{min(i,2):02d}'); t=np.linspace(0,1,34); b.tube('thread',path(K,34),.0030*(1-t)**.6+.0011,4,b.along(f'th{i}_R'),.7); b.ball('bead',K[-1],.0095,9,7,f'th{i}_R_02',.8,sq=(1,1,1.5),ax=(0,-1,0)); b.ball('bead',path(K,34)[20],.0062,8,6,f'th{i}_R_01',.8)
mirror_bones(b); b.mirror(n0)
def paint(T):
    P,s,t=T.p,T.s,T.t; med=fbm(P,5,7); fin=fbm(P,30,9,3); pearl=['f4efff','cfe6ff','ffe2f2','fff6dc','d6fff0','e6d6ff']; c=irid(T,np.clip(.5+.55*med+.25*np.sin(P[:,1]*9),0,1),pearl); h=.0004*fin; ro=np.full(len(h),.16,F); tr=np.full(len(h),.55,F); em=np.full(len(h),.10,F)
    w=T.is_('wing'); nv=np.abs(np.sin(t*pi*9+s*5+.5*med)); net=ss(.10,.0,nv)*ss(.02,.2,s); cw=irid(T,np.clip(s*.8+.35*t+.25*med,0,1),['fdf6ff','bfe0ff','f7c8ea','fff0cf','c6f7ea','d8c8ff']); cw=lay(cw,'ffffff',net*.5); ed=ss(.90,1.,t)+ss(.90,1.,s)+ss(.06,.0,t); cw=lay(cw,'fff8ea',np.clip(ed,0,1)*.7); c[w]=cw[w]; tr=np.where(w,np.clip(.97-.10*net,0,1),tr); em=np.where(w,.05+.22*np.clip(ed,0,1)+.10*net,em); h=np.where(w,.0006*net+.0003*med,h); ro=np.where(w,.10,ro)
    r=T.is_('ribbon'); cr=irid(T,np.clip(.15+t*1.1+.2*med,0,1),['e9f3ff','d2c6ff','ffd0ea','fff0d4','c8f4ff']); cr=lay(cr,'ffffff',ss(.10,.0,s)*.7); c[r]=cr[r]; tr=np.where(r,.93,tr); em=np.where(r,.06+.20*ss(.82,1,s),em); ro=np.where(r,.12,ro)
    q=T.is_('head'); ch=irid(T,np.clip(.3+.5*t+.2*med,0,1),['fff4f8','e2dcff','d4f0ff']); ch=lay(ch,'fffaf0',ss(.86,1.,s)*.9); c[q]=ch[q]; tr=np.where(q,.80,tr); em=np.where(q,.08+.16*ss(.86,1.,s),em)
    k=T.is_('core'); em=np.where(k,.30+.20*np.sin(P[:,1]*26)**2,em); i=T.is_('rib'); c[i]=hx('fffaff'); tr=np.where(i,.60,tr); em=np.where(i,.16,em); d=T.is_('thread'); c[d]=hx('eef4ff'); em=np.where(d,.14,em); tr=np.where(d,.6,tr); e=T.is_('bead'); c[e]=mix(np.broadcast_to(hx('ffeecb'),c.shape),hx('cfe8ff'),ss(-.3,.3,med))[e]; em=np.where(e,.95,em); c,h,ro=eyepaint(T,c,h,ro,'eye','9ab0e8',.40,True); y=T.is_('eye'); tr=np.where(y,0,tr); em=np.where(y,0,em); return c,h,ro,em,tr
run(b,paint,[((1.9,2.3,1.5),(0,-.5,0),36),((0,-.9,4.4),(0,-.9,0),36),((.75,1.35,.35),(0,.5,.02),46),((-2.2,-3.2,.9),(0,-.9,0),36)],ao=0,angle=70,light=dict(sky=(.16,.15,.24),sky_e=1.0))
