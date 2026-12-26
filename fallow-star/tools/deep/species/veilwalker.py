"""Veilwalker, picture 20: a dark violet thing that never touches the ground. A narrow head with one pale slit to each side of its face, four stiff antennae that step out and up and end in teal, two slabs of shoulder like doors, hems of purple with glowing specks, sheets of long ribbons under them from dark teal to almost white, and one thin stalk from the middle that feels along the ground. 4.9 m from the ribbons' ends to the antenna tips."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from liftkit import *
b=Beast('veilwalker'); HC=(0,.10,3.74)
b.bone('root',(0,0,2.7),(0,.2,2.7)); b.bone('torso',(0,0,2.35),(0,0,3.30),'root'); b.bone('neck',(0,0,3.30),(0,.04,3.46),'torso'); b.bone('head',(0,.04,3.46),(0,.10,4.05),'neck')
SL=[(.40,0,3.22),(.72,0,2.95),(.80,0,2.10)]
for s,m in(('R',1),('L',-1)): b.chain(f'slab_{s}',[(m*x,y,z) for x,y,z in SL],'torso')
def slab(ax,y,z): q=(z-2.05)/1.35; e=.47+.05*(1-q); return rbt(ax,y,z,(.735,-.02,2.735),(.300+.0*q,e*.70,.660),.075,ry=.10)
def f(x,y,z):
    ax=np.abs(x); t=np.clip((z-2.05)/1.3,0,1); d=rb(x/(.80+.28*t),y/(.86+.18*t),z,(0,0,2.76),(.300,.255,.60),.10)*.84; d=smin(d,ell(x,y,z,(0,0,2.12),(.17,.15,.22)),.10)
    d=smin(d,rc(ax,y,z,(.15,-.02,3.14),(.62,-.02,3.12),.20,.17),.10); sb=slab(ax,y,z); d=smin(d,sb,.09); d=smax(d,-(rc(ax,y,z,(.40,.60,2.10),(.39,.38,2.95),.045,.03)),.05) # a fold between slab and chest
    for k in range(3): d=smax(d,-rc(ax,y,z,(.50+.17*k,.36,2.02),(.52+.17*k,.40,2.42+.16*k),.020,.008),.02)       # gills run up from the hem
    n=smin(rb(x,y,z,(0,.02,3.42),(.17,.15,.16),.07),ell(x,y,z,(0,-.05,3.30),(.34,.24,.12)),.10); d=smin(d,n,.08)
    h=rb(x/(1-.10*np.clip((HC[2]-z)/.3,-1,1)),y,z,HC,(.225,.235,.300),.060); h=smin(h,rb(x,y,z,(0,.12,4.02),(.250,.255,.050),.035),.05); h=smin(h,ell(x,y,z,(0,.33,3.55),(.10,.07,.13)),.06)
    h=smax(h,-rb(ax,y,z,(.120,.352,3.785),(.100,.080,.032),.018),.02); h=smax(h,-rb(ax,y,z,(.245,.215,3.785),(.05,.085,.030),.018),.02); h=smax(h,-rc(ax,y,z,(.05,.43,3.44),(.03,.40,3.62),.012,.006),.015); d=smin(d,h,.05)
    return d+.010*noise(x,y,z,4.5,2)+.0055*noise(x,y,z,13.,4)
def w(v):
    x,y,z=v.T; ax=np.abs(x); o={}; q=ss(.36,.50,ax)*ss(3.52,3.36,z)*ss(1.8,1.95,z+.0*x); k=ss(3.05,2.55,z)
    for s,m in(('R',x>0),('L',x<=0)): o[f'slab_{s}_00']=q*(1-k)*m; o[f'slab_{s}_01']=q*k*m
    r=1-q; h=ss(3.44,3.52,z); n=ss(3.26,3.40,z)*(1-h); o['head']=r*h; o['neck']=r*n; o['torso']=r*(1-h-n); return o
sk=b.sculpt('skin',f,(-1.22,-.62,1.85),(1.22,.62,4.14),.0265,16000,True,w=w,dens=.62)
for s,m in(('R',1),('L',-1)): b.sculpt('eye',lambda x,y,z:np.minimum(rb(x,y,z,(m*.124,.300,3.785),(.092,.014,.0145),.009),rb(x,y,z,(m*.200,.222,3.785),(.014,.080,.0145),.009))+.012*np.maximum(0,.05-np.abs(x))*0,(m*.12-.13,.12,3.74),(m*.12+.13,.36,3.83),.0058,700,w='head',dens=1.6)
rg=np.random.default_rng(20)
# ---- antennae: out, then up, stepped like the picture, with short side twigs; the last third is alight
AN=[('ant0_R',[(.18,.14,3.98),(.40,.20,4.00),(.445,.21,4.10),(.455,.20,4.46)],.046),('ant1_R',[(.12,-.02,4.02),(.20,-.06,4.14),(.27,-.08,4.20),(.29,-.09,4.92)],.050),('ant0_L',[(-.18,.12,3.98),(-.36,.10,4.02),(-.41,.10,4.13),(-.42,.09,4.66)],.046),('ant1_L',[(-.10,-.08,4.02),(-.13,-.16,4.12),(-.14,-.20,4.22),(-.13,-.23,4.84)],.050)]
for nm,K,r in AN:
    b.chain(nm,K,'head'); Q=path(K,26); t=np.linspace(0,1,26); kn=1+.16*np.abs(np.sin(t*9*pi))**6; b.tube('antenna',Q,r*(1-.42*t)*kn*(1-.75*ss(.93,1,t)),9,b.along(nm),1.,up=(0,1,0)); D=unit(np.gradient(Q,axis=0))
    for i in range(7):
        j=int((.40+.085*i)*25); a_=rg.uniform(0,2*pi); n=unit(np.cross(D[j],[math.cos(a_),math.sin(a_),.2])); L=(.10+.07*rg.uniform())*(1-.05*i); b.spike('antenna',Q[j],Q[j]+n*L*.8+D[j]*L*.7,r*.34,D[j]*.02,5,5,w=b.along(nm),power=.7,dens=.8)
    b.ball('bulb',Q[-1]+D[-1]*.010,r*.60,10,7,f'{nm}_02',1.,sq=(1,1,1.4),ax=(0,0,1))
# ---- the stalk: jointed, with whiskers, a soft pad of light at its end
K=[(0,.0,2.06),(.0,.02,1.70),(.0,.0,1.30),(.0,.02,.95),(.0,.0,.62),(0,.02,.22)]; b.chain('stalk',K,'torso'); Q=path(K,46); t=np.linspace(0,1,46); b.tube('stalk',Q,.052*(1-.35*t)*(1+.14*np.abs(np.sin(t*12*pi))**8)+.030*ss(.10,0,t),10,b.along('stalk'),1.,up=(1,0,0)); b.ball('bulb',Q[-1],(.050),12,8,'stalk_04',1.,sq=(1,1,1.7),ax=(0,0,1))
for i in range(12): j=int(rg.integers(8,44)); a_=i*2.4; b.spike('stalk',Q[j],Q[j]+np.array([math.cos(a_)*.10,math.sin(a_)*.10,-.05]),.010,(0,0,-.02),4,4,w=b.along('stalk'),power=.8,dens=.7)
# ---- the veils: sheets of ribbons under front, side and back of every slab. Each sheet has its own chain; ribbons end in steps
def sheet_(nm,A,B,out,L,n,m):
    A,B,out=[np.array(q,float) for q in(A,B,out)]; C=(A+B)/2; nb=5; ch=[C+np.array([0,0,-L*k/nb])+out*(.10*(k/nb)**1.6*L) for k in range(nb+1)]; b.chain(nm,ch,f'slab_{m}_01'); al=b.along(nm); e=(B-A)/n; W=np.linalg.norm(e); eu=e/W
    def wt(v):
        o=al(v); k=ss(C[2]-.02,C[2]-.40,v[:,2]); o={a:c*k for a,c in o.items()}; o[f'slab_{m}_01']=o.get(f'slab_{m}_01',0)+(1-k); return o
    for i in range(n):
        l=L*(.62+.38*rg.uniform())*(1. if i%3 else .80); c0=A+e*(i+.5); v=np.linspace(0,1,17)[:,None]; q=np.linspace(-1,1,5)[None]; ph=rg.uniform(0,6); wd=W*.60*(1-.10*v)*(1-.55*ss(.955,1,v)); off=.030*np.sin(v*7+ph)*v+(.012*(i%2)-.006); dn=np.cross(eu,[0,0,1.]); G=c0+eu*(q*wd*.98+.035*np.sin(v*4+ph)*v)[...,None]+np.array([0,0,-1.])*(l*v)[...,None]+out*(.10*(l*v)**1.6/L**.6+off+.018*(1-q*q))[...,None]; T_=np.stack(np.broadcast_arrays((q+1)/2,v*l/L),-1); b.sheet('veil',G,.0045*(1-.6*v)*np.ones_like(q),wt,.62,T_)
    for i in range(4): c0=A+(B-A)*rg.uniform(); l=L*(1.02+.16*rg.uniform()); v=np.linspace(0,1,14); P=c0+np.array([0,0,-1.])*(l*v)[:,None]+out[None]*(.12*v**1.6*l+.03*np.sin(v*6+i))[:,None]; b.tube('strand',P,.0055*(1-.5*v),4,wt,.5)
for s,m in(('R',1),('L',-1)):
    sheet_(f'veilf_{s}',(m*.52,.27,2.14),(m*1.09,.25,2.10),(0,1,0),1.78,7,s); sheet_(f'veils_{s}',(m*1.11,.24,2.10),(m*1.11,-.29,2.10),(m,0,0),1.66,6,s); sheet_(f'veilb_{s}',(m*1.07,-.31,2.10),(m*.50,-.33,2.14),(0,-1,0),1.84,7,s); sheet_(f'veili_{s}',(m*.52,-.22,2.14),(m*.54,.20,2.14),(-m*.4,0,0),1.52,4,s)
# velvet: short dark plush over slabs, crown and shoulders catches the light at the rim
fw=follow(b,sk); p,n=onskin(sk,1500,rg,lambda c,n:(c[:,2]>2.2)*1.*(1-(c[:,2]>3.5)*(c[:,1]>.15))*(1+1.5*(n[:,2]>.4))); tuft(b,'plush',p-n*.004,unit(n+rg.normal(size=n.shape)*.2),np.tile([0,0,-1.],(len(p),1))+rg.normal(size=n.shape)*.3,.05+.06*rg.uniform(size=len(p)),.016+.012*rg.uniform(size=len(p)),bend=.72,weight=fw,dens=.35,rg=rg,rows=4)
p,n=onskin(sk,420,rg,lambda c,n:(c[:,2]<2.20)*(np.abs(c[:,0])>.42)*1.); tuft(b,'hem',p-n*.004,unit(n+rg.normal(size=n.shape)*.2),np.tile([0,0,-1.],(len(p),1))+rg.normal(size=n.shape)*.2,.10+.13*rg.uniform(size=len(p)),.026+.016*rg.uniform(size=len(p)),bend=.85,weight=fw,dens=.4,rg=rg,rows=5)
def paint(T):
    P=T.p; x,y,z=P.T; ax=np.abs(x); s,t=T.s,T.t; one=(len(z),3); med=fbm(P,4.5,5); big=fbm(P,1.6,8); fine=fbm(P,34,7,4); wr=ridged(P*np.array([1,1,1.8],F),6,12,4); g,si=scales(P,20,5,.85,.14)
    c=mix(np.broadcast_to(hx('17121f'),one),hx('33293f'),np.clip(.45+.7*med+.2*fine,0,1)); c=lay(c,'4a3a58',ss(.70,.95,wr)*.35); c=lay(c,'0d0a13',ss(0,-.4,big)*.5); hem=ss(2.42,2.12,z+.10*med)*ss(.36,.46,ax); c=lay(c,'5e3a60',hem*.8); c=lay(c,'86508a',hem*ss(.3,.7,si)*.35)
    # stars under the skin: many at the hem, few above, in little groups
    a1,a2,ai=cell(P,13,31,.95); dn=.965-.30*ss(3.1,2.1,z)*ss(.3,.45,ax)-.10*ss(-.1,.35,big); st=ss(.20,.07,a1)*(ai>dn); b1,b2,bi=cell(P,29,37,.95); st2=ss(.20,.08,b1)*(bi>dn+.02); hal=ss(.55,.10,a1)*(ai>dn); c=lay(c,'3f8f7c',hal*.45); c=lay(c,'8ff0d2',np.maximum(st,st2)*.95); em=.95*st+.7*st2+.10*hal; gil=np.exp(-((((ax-.50)%.17)-.0)/.02)**2)*ss(2.6,2.1,z)*ss(.30,.36,y)*ss(.45,.5,ax); c=lay(c,'2f7f78',gil*.5); em=em+.15*gil
    h=.0060*wr+.0030*g+.0014*fine+.0040*med+.004*st; ro=.72+.08*fine-.35*st; tr=.10+.20*hem; hd=ss(3.46,3.52,z)*(ax<.32); c=lay(c,'241c2c',hd*.4); sk_=np.exp(-((z-3.785)/.055)**2)*ss(.10,.22,y)*hd; c=lay(c,'0a070d',sk_*.8)
    p=T.is_('eye'); c[p]=mix(np.broadcast_to(hx('d5ece6'),one),hx('ffffff'),ss(3.77,3.79,z))[p]; em=np.where(p,.9,em); h=np.where(p,0,h); ro=np.where(p,.15,ro); tr=np.where(p,.3,tr)
    p=T.is_('antenna'); ac=mix(np.broadcast_to(hx('1a1422'),one),hx('3c3049'),np.clip(.5+.8*fine,0,1)); lt=ss(4.28,4.62,z+.05*med)*ss(.35,.6,t+.0); sp=(cell(P,30,41,.9)[2]>.80-.45*lt)*ss(.40,.18,cell(P,30,41,.9)[0]); ac=lay(ac,'3f9c86',np.clip(lt*.65+sp*.8,0,1)); ac=lay(ac,'a9f5dc',sp*lt); c[p]=ac[p]; em=np.where(p,.25*lt+.75*sp*(.25+.75*lt),em); h=np.where(p,.0020*ridged(P,30,3,3),h); ro=np.where(p,.55,ro); tr=np.where(p,.2,tr)
    p=T.is_('bulb'); c[p]=hx('b5fbe6'); em=np.where(p,1.,em); ro=np.where(p,.2,ro); tr=np.where(p,.9,tr); h=np.where(p,0,h)
    p=T.is_('stalk'); sc=mix(np.broadcast_to(hx('4a3150'),one),hx('6b6275'),ss(.10,.55,t)); sc=lay(sc,'3c8d7c',ss(.80,.97,t)*.8); sc=lay(sc,'2a2033',(np.abs(np.sin(t*12*pi))**10)*.6); sp=(cell(P,34,43,.9)[2]>.86-.3*ss(.6,1,t))*ss(.40,.18,cell(P,34,43,.9)[0]); sc=lay(sc,'9ff0d8',sp*.9); c[p]=sc[p]; em=np.where(p,.7*sp+.2*ss(.85,1,t),em); h=np.where(p,.0018*ridged(P*np.array([1,1,.3],F),26,3,3),h); ro=np.where(p,.45,ro); tr=np.where(p,.3,tr)
    p=T.is_('veil'); stp=(np.floor((t+.10*np.sin(s*pi*5+P[:,0]*21))*9)/9); q=np.clip(.55*t+.45*stp,0,1); vc=mix(np.broadcast_to(hx('16413d'),one),hx('2f8a6c'),ss(.02,.22,q)); vc=mix(vc,np.broadcast_to(hx('8fd0b2'),one),ss(.28,.52,q)); vc=mix(vc,np.broadcast_to(hx('c9eeee'),one),ss(.62,.86,q)); ray=np.abs(np.sin(s*pi*4)); vc=lay(vc,'0f3b38',ss(.25,.0,ray)*.35*(1-q)); nod=ss(.24,.08,cell(P,26,47,.9)[0])*(cell(P,26,47,.9)[2]>.80); vc=lay(vc,'e9fff8',nod*.9); c[p]=vc[p]; em=np.where(p,.05+.22*ss(.35,1,q)+.55*nod,em); h=np.where(p,.0010*ray,h); ro=np.where(p,.28,ro); tr=np.where(p,.95,tr)
    p=T.is_('strand'); c[p]=mix(np.broadcast_to(hx('2f8a78'),one),hx('dffcf6'),s*0+t)[p]; em=np.where(p,.12+.5*t,em); tr=np.where(p,.9,tr); ro=np.where(p,.3,ro)
    p=T.is_('plush'); pc=mix(np.broadcast_to(hx('17111f'),one),hx('4a3b5a'),np.clip(s*.9+.3*(t-.5),0,1)); pc=lay(pc,'3f8f80',(t>.965)*s*.9); c[p]=pc[p]; h=np.where(p,.0006*fine,h); ro=np.where(p,.70,ro); tr=np.where(p,.35,tr); em=np.where(p,0,em); p=T.is_('hem'); ec=mix(np.broadcast_to(hx('4c2f50'),one),hx('8a5a90'),np.clip(s*.8+.3*(t-.5),0,1)); ec=lay(ec,'4fb59b',(t>.80)*ss(.3,.9,s)*.9); c[p]=ec[p]; em=np.where(p,.25*(t>.80)*ss(.3,.9,s),em); h=np.where(p,.0006*fine,h); ro=np.where(p,.6,ro); tr=np.where(p,.5,tr); return c,h,ro,np.clip(em,0,1),tr
if __name__=='__main__': run(b,paint,[((4.6,8.2,3.2),(0,0,2.55),36),((.5,2.3,3.85),(0,0,3.75),40),((8.6,.4,2.6),(0,0,2.55),36),((1.9,3.0,1.6),(.55,0,1.75),44)],size=2048,ao=.5,angle=62,light=dict(sky=(.5,.55,.62),sky_e=1.0,sun_e=4.0))
