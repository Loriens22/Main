"""Hanger-On, 10 units across the shoulders (30 m): one length of galvanised wire, bent once, with a paper cape and a skirt of the thin film things come back from the cleaner's in. The hook is the head. It hooks on; that is all it does. A ticket hangs from the neck."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
from PIL import ImageDraw,ImageFont
b=Beast('hangeron'); A=lambda *p:np.array(p,float); r0=.085
# flat in x (shoulders) and y (ahead = hook), z up. The neck is at the origin
hook=[A(0,.95,0)]+[A(1.02*math.sin(a)*(1 if a<pi else .92)-0*a,2.02-1.02*math.cos(a),0)*1. for a in np.linspace(.0,pi*1.42,20)]; hook=[A(0,.0,0),A(0,.45,0),A(0,.86,.0)]+[A(-.92+.92*math.cos(a)*1.0+0,1.30+.95*math.sin(a),.02) for a in np.linspace(-.25,pi*1.18,20)]
HK=path(hook,90); b.bone('root',(0,-.6,0),(0,.1,0)); b.chain('hook',[tuple(HK[int(k*89/6)]) for k in range(7)],'root'); hw=b.along('hook')
t=np.linspace(0,1,90); b.tube('wire',HK,r0*np.ones(90),12,lambda v:{**{a:c*ss(.0,.35,v[:,1]) for a,c in hw(v).items()},'root':ss(.35,.0,v[:,1])},1.); b.ball('bead',tuple(HK[-1]),.155,18,12,'hook_05',1.,sq=(1,1.25,1))
SH=[A(0,.02,.0),A(.55,-.28,.02),A(1.6,-.80,.05),A(3.1,-1.48,.10),A(4.55,-2.12,.12),A(4.98,-2.42,.10),A(4.98,-2.78,.06),A(4.62,-2.98,.02)]; BAR=[A(4.62,-2.98,.02),A(3.0,-3.02,-.02),A(1.2,-3.10,-.05),A(0,-3.12,-.06)]
b.chain('wing_R',[(.15,-.05,0),(1.6,-.80,.05),(3.1,-1.48,.10),(4.4,-2.05,.12),(5.0,-2.6,.08)],'root'); ww=b.along('wing_R'); 
def wx(v):
    x=np.maximum(v[:,0],0); q=v.copy(); q[:,1]=-.05-.46*x; o=ww(q); k=ss(.05,.75,x); o={a:c*k for a,c in o.items()}; o['root']=1-k; return o
n0=len(b.parts); b.tube('wire',path(SH,110),r0,12,wx,1.); b.tube('wire',path(BAR,70),r0,12,wx,1.)
TW=[]; # the end of the wire is wound round the neck, seven turns
for k in range(100): a=k/99*2*pi*6.5; TW.append(A(.155*math.cos(a),-.30+1.05*k/99,.155*math.sin(a)))
# the film: from the shoulders back past the bar, in tatters
R=44; C=30; v=np.linspace(0,1,R)[:,None]; u=np.linspace(0,1,C)[None]; SHq=path(SH[:5],R); lx=SHq[:,0:1]; X=lx+(u*.35*np.sin(v*9)*.4); ty=-3.05-1.75*(.55+.45*np.sin(v*21+1))*(.7+.3*np.sin(v*47))-1.0*np.sin(v*3.0)*.6; Y=SHq[:,1:2]+(ty-SHq[:,1:2])*u; Z=SHq[:,2:3]-.05+.10*np.sin(u*7+v*13)*u+.16*np.sin(v*19+u*3)*u**1.5+.05*np.sin(u*23+v*31)*u-.10*u; P=np.stack([X,Y,Z],-1)
for g in range(4): x=.5+1.25*g; b.chain(f'film{g}_R',[(x,-3.0,0),(x,-3.7,-.05),(x,-4.4,-.10),(x,-5.1,-.15)],'root' if g==0 else f'wing_R_{min(3,g):02d}')
def fw(q):
    o=wx(q); k=ss(-2.7,-3.3,q[:,1]); o={a:c*(1-k) for a,c in o.items()}; g=np.clip((q[:,0]-.5)/1.25,0,2.999); i=np.floor(g).astype(int); f=g-i; f=f*f*(3-2*f); m=np.clip((-q[:,1]-3.0)/.7,0,2.999); j=np.floor(m).astype(int)
    for a in range(4):
        c=(i==a)*(1-f)+(i+1==a)*f
        for d in range(3):
            e=c*(j==d)*k
            if e.any(): o[f'film{a}_R_{d:02d}']=e
    return o
b.sheet('film',P,.010,fw,1.,np.stack(np.broadcast_arrays(u,v),-1))
P2=P+np.stack(np.broadcast_arrays(.05*np.sin(v*17),-.35*u,-.16-.12*np.sin(u*5+v*11)),-1); b.sheet('film',P2,.010,fw,.7,np.stack(np.broadcast_arrays(u,v),-1))
mirror_bones(b); b.mirror(n0); b.tube('wire',np.array(TW),r0*.93,9,'root',.9)
# the paper cape, folded over both shoulders with print on it
U=np.linspace(-1,1,61)[None]; Vv=np.linspace(-1,1,31)[:,None]; xs=3.35*U; crest=-np.abs(xs)*.455-.02; fold=np.abs(Vv); yy=crest-1.62*fold*(1+.02*np.sin(U*19))-.0*fold; zz=(.135+.10*np.sin(np.clip(fold*2.2,0,1)*pi*.5)+.05*np.sin(U*7+2)*fold)*np.sign(Vv+1e-9)*np.minimum(1,fold*14)+.02*np.sin(U*31)*fold; CP=np.stack([xs*np.ones_like(Vv),yy,zz],-1)
def cw(q): a=np.abs(q[:,0]); o=wx(np.stack([a,q[:,1],q[:,2]],1)); r=q[:,0]>=0; z={'root':o.pop('root')}; [z.update({k:c*r,b.other(k):c*~r}) for k,c in o.items()]; return z
b.sheet('cape',CP,.016,cw,1.5,np.stack(np.broadcast_arrays((U+1)/2,(Vv+1)/2),-1))
S_=[A(0,-.10,-.16),A(.10,-.55,-.5),A(.03,-1.0,-.82)]; b.chain('tag',[tuple(p) for p in S_]+[(.0,-1.9,-1.35)],'root'); b.tube('string',path(S_,20),.018,5,b.along('tag'),.5); g=np.linspace(0,1,14)[:,None]; q=np.linspace(-1,1,9)[None]; TG=np.stack(np.broadcast_arrays(.34*q*np.minimum(1,.35+g*3),-1.0-.95*g,-.82-.55*g+.03*np.sin(q*2+g*3)),-1); b.sheet('tag',TG,.018,'tag_02',1.6,np.stack(np.broadcast_arrays((q+1)/2,g),-1))
def text(L,W_,H_,fs):
    I=Image.new('L',(W_,H_)); d=ImageDraw.Draw(I); ft=ImageFont.load_default(size=fs); n=len(L)
    for i,t in enumerate(L): q=d.textbbox((0,0),t,font=ft); d.text(((W_-q[2]+q[0])/2-q[0],(i+.5)*H_/n-(q[3]+q[1])/2),t,255,font=ft)
    return np.asarray(I,F)/255
CT=text(['RETURNED','WITH THANKS'],1400,340,140); TT=text(['No. 1','NOT','COLLECTED'],420,420,72)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.7,3); med=fbm(P,2.6,5); fine=fbm(P,12,7,4); mic=fbm(P,34,9,2); c=mix(np.broadcast_to(hx('6c7072'),(len(P),3)),hx('b7bcbd'),np.clip(.5+.7*fine+.3*med,0,1)); rs=ss(.05,.5,fbm(P,1.8,11)+.35*fine); c=lay(c,'8a4a26',rs*.75); c=lay(c,'4d2c1c',rs*ss(.1,.5,fine)*.5); h=.004*fine+.010*rs*(.5+mic); ro=.30+.45*rs+.1*fine; tr=0*h
    k=T.is_('bead'); c[k]=mix(np.broadcast_to(hx('8c2c22'),c.shape),hx('c14a35'),np.clip(.5+med,0,1))[k]; ro=np.where(k,.38,ro)
    k=T.is_('film'); lin=np.abs(((P[:,0]*3.1+.5*med)%1)-.5)*2; cr=ss(.80,.97,ridged(P*np.array([1,.5,1],F),1.6,17,4)); fc=mix(np.broadcast_to(hx('b9c6cc'),c.shape),hx('eef4f5'),np.clip(.3+.6*cr+.3*med,0,1)); fc=fc+np.stack([.5+.5*np.cos(6.28*(P[:,1]*.45+.7*med+o)) for o in(0.,.33,.67)],1)*.10-.05; fc=lay(fc,'8f9ba0',(1-lin)**8*.35); fc=lay(fc,'7d6a55',ss(.75,1.,s)*ss(-.1,.5,fine+med)*.5); c[k]=fc[k]; h=np.where(k,.018*cr+.004*fine,h); ro=np.where(k,.14+.10*fine,ro); tr=np.where(k,.93,tr)
    k=T.is_('cape'); y=np.abs(t*2-1); pc=mix(np.broadcast_to(hx('d9cbb0'),c.shape),hx('efe5cf'),np.clip(.5+.7*med+.4*fine,0,1)); U_=np.clip((s-.5)*1.55+.5,0,.999); rot=y+np.abs(s-.5)*0; Vt=np.clip((rot-.30)/.50,0,.999); m_=(rot>.30)&(rot<.80)&(np.abs(s-.5)<.32); fl=np.where(t>.5,U_,1-U_); ink=np.zeros(len(P),F); ink[m_]=CT[(Vt[m_]*339).astype(int),(fl[m_]*1399).astype(int)]; bl=ss(.93,.90,y)*ss(.86,.89,y); pc=lay(pc,'27418c',np.maximum(ink,bl)*.85*ss(-.7,.1,fine+.5*med)); pc=lay(pc,'8a7550',ss(.1,.6,fbm(P,1.1,23)+.3*fine)*.45); cre=ss(.90,.98,ridged(P,1.3,29,3)); pc=lay(pc,'a8977a',cre*.4); c[k]=pc[k]; h=np.where(k,.010*cre+.003*fine,h); ro=np.where(k,.85,ro); tr=np.where(k,.45,tr)
    k=T.is_('tag'); tc=mix(np.broadcast_to(hx('d8a24a'),c.shape),hx('ecc277'),np.clip(.5+med+.4*fine,0,1)); ty_=np.clip((t-.22)/.72,0,.999); m_=k&(t>.22)&(t<.94); ink=np.zeros(len(P),F); ink[m_]=TT[(ty_[m_]*419).astype(int),(np.clip(s[m_],0,.999)*419).astype(int)]; tc=lay(tc,'1d1a1c',ink*.9); tc=lay(tc,'8c5a22',ss(.93,1.,np.maximum(np.abs(s*2-1),t))*.5); c[k]=tc[k]; ro=np.where(k,.8,ro); tr=np.where(k,.3,tr); k=T.is_('string'); c[k]=hx('e8e0cc'); return c,h,np.clip(ro,.08,1),None,tr
run(b,paint,[((7,8,8),(0,-1.3,0),44),((.3,5.5,3.2),(-.3,.6,0),48),((3.5,-9,-6.5),(0,-2,0),44),((0,-1.6,16),(0,-1.6,0),40)],ao=.5,angle=60,size=2048,light=dict(sky=(.62,.60,.56),sky_e=.9))
