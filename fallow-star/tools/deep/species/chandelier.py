"""Chandelier, 7 m across: an animal that hangs from a ceiling by one long cord and listens. A gilded stem of rings, three tiers of curved arms each ending in a cup with a soft lit bulb, ropes of clear drops looped between them that tremble when anything makes a sound, and at the bottom a clear drop as big as a head with something pale curled up in it. Harmless."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('chandelier'); A=lambda *p:np.array(p,float); rg=np.random.default_rng(17)
b.bone('root',(0,0,0),(0,0,.5)); b.chain('cord',[(0,0,1.9+2.6*i) for i in range(9)],'root'); PR=[(-2.05,.05),(-1.95,.16),(-1.75,.26),(-1.55,.18),(-1.42,.12),(-1.30,.22),(-1.10,.42),(-.85,.50),(-.60,.38),(-.45,.20),(-.30,.15),(-.15,.26),(.05,.36),(.25,.30),(.42,.17),(.60,.14),(.80,.22),(.98,.25),(1.16,.17),(1.35,.12),(1.60,.16),(1.80,.10),(2.0,.07)]; Z=np.linspace(-2.05,2.,120); Rz=curve([(a,c) for a,c in PR],Z,1); AN=np.linspace(0,2*pi,56,endpoint=False); lob=lambda z:.055*np.exp(-((z+.85)/.30)**2)+.05*np.exp(-((z-.05)/.2)**2); S=np.stack([np.stack([(r*(1+lob(z)/.4*np.cos(AN*8)))*np.cos(AN),(r*(1+lob(z)/.4*np.cos(AN*8)))*np.sin(AN),np.full(56,z)],1) for z,r in zip(Z,Rz)]); loft(b,'gilt',S,'root',1.2)
Q=np.linspace(1.9,22.7,200); t=np.linspace(0,1,200); b.tube('cord',np.stack([.045*np.cos(t*260),.045*np.sin(t*260),Q],1),.055,7,b.along('cord'),.55); b.tube('cord',np.stack([-.045*np.cos(t*260),-.045*np.sin(t*260),Q],1),.055,7,b.along('cord'),.55)
TI=[(10,-.80,3.45,-.30,.0,.085),(8,.05,2.45,.65,.39,.070),(6,.95,1.50,1.45,.2,.055)]; ends=[]
for j,(n,z0,R,z1,o,rr) in enumerate(TI):
    E=[]
    for i in range(n):
        a=2*pi*i/n+o; e=A(math.cos(a),math.sin(a),0); K=[e*.25+A(0,0,z0),e*R*.34+A(0,0,z0-.42),e*R*.68+A(0,0,z0-.38),e*R*.96+A(0,0,z1-.35),e*R*1.0+A(0,0,z1)]; nm=f'arm{j}_{i}'; b.chain(nm,path(K,4),'root'); q=path(K,44); t=np.linspace(0,1,44); al=b.along(nm); b.tube('gilt',q,rr*(1.35-.55*t)*(1+.35*np.exp(-((t-.30)/.03)**2)+.35*np.exp(-((t-.62)/.03)**2)),10,al,.9); ls=nm+'_02'
        for s in(-1,1): # a curl of leaf on either side
            c=q[20]; w_=A(-math.sin(a),math.cos(a),0)*s; k=[c,c+w_*.16+A(0,0,.16),c+w_*.34+A(0,0,.12),c+w_*.34+A(0,0,-.04),c+w_*.22+A(0,0,-.02)]; t=np.linspace(0,1,16); b.tube('gilt',path(k,16),.030*(1-.75*t),6,al,.6)
        p=q[-1]; PF=[(-.02,.05),(.04,.16),(.09,.24),(.13,.25),(.15,.10),(.17,.075),(.34,.070),(.36,.095),(.38,.06)]; AA=np.linspace(0,2*pi,36,endpoint=False); b_=np.stack([np.stack([p[0]+r_*np.cos(AA)*(1+.07*np.cos(AA*6)*(r_>.2)),p[1]+r_*np.sin(AA)*(1+.07*np.cos(AA*6)*(r_>.2)),np.full(36,p[2]+z_+.02*np.cos(AA*6)*(r_>.2))],1) for z_,r_ in PF]); loft(b,'gilt',b_,ls,.9)
        FL=[(.37,.03),(.42,.085),(.50,.125),(.60,.120),(.72,.075),(.84,.035),(.93,.006)]; AA=np.linspace(0,2*pi,20,endpoint=False); ZF=np.linspace(.37,.93,15); RF=curve(FL,ZF,1); b_=np.stack([np.stack([p[0]+r_*np.cos(AA)+.025*math.sin(z_*9+i),p[1]+r_*np.sin(AA)+.025*math.cos(z_*8+i),np.full(20,p[2]+z_)],1) for z_,r_ in zip(ZF,RF)]); loft(b,'bulb',b_,ls,1.0); E.append((p,ls,nm))
    ends.append(E)
def drop(c,l,r,w,k=7): # a cut drop: flat sides, a point below
    AA=np.linspace(0,2*pi,k,endpoint=False); PF=[(0,.12),(.10,.42),(.30,.80),(.55,1.),(.72,.78),(.88,.42),(1.,.03)]; b_=np.stack([np.stack([c[0]+r*q*np.cos(AA+z*.5),c[1]+r*q*np.sin(AA+z*.5),np.full(k,c[2]-l*z)],1) for z,q in PF]); loft(b,'glass',b_,w,.8)
def rope(p,q,sag,wp,wq,n,big=True,s=1.):
    d=np.linalg.norm(q-p)
    for i in range(1,n):
        t=i/n; c=p+(q-p)*t-A(0,0,4*sag*t*(1-t)); W=(lambda v,t=t,wp=wp,wq=wq:{wp:np.full(len(v),1-t),wq:np.full(len(v),t)}) if wp!=wq else wp; drop(c+A(0,0,.05),.11*s,.040*s,W,6)
    if big: c=(p+q)/2-A(0,0,sag+.10); W=(lambda v,wp=wp,wq=wq:{wp:np.full(len(v),.5),wq:np.full(len(v),.5)}); drop(c,.36*s,.085*s,W,8)
for j,E in enumerate(ends):
    n=len(E)
    for i in range(n): p,wp,_=E[i]; q,wq,_=E[(i+1)%n]; rope(p,q,.42-.06*j,wp,wq,[17,15,12][j],True,1.-.1*j)
    for i in range(n):
        p,wp,_=E[i]; drop(p-A(0,0,.06),.40-.05*j,.085,wp,8)
        if j<2: m=len(ends[j+1]); k=int(round(i*m/n))%m; q,wq,_=ends[j+1][k]; rope(q,p,.30,wq,wp,14,False,.85)
for i in range(12): a=2*pi*i/12; p=A(.45*math.cos(a),.45*math.sin(a),-.95); q=A(.13*math.cos(a+.3),.13*math.sin(a+.3),-2.0); rope(p,q,.10,'root','root',12,False,.9)
# the listener: a clear drop, and in it the animal
b.bone('heart',(0,0,-2.05),(0,0,-3.1),'root'); PF=[(-2.02,.05),(-2.10,.20),(-2.28,.42),(-2.52,.56),(-2.78,.55),(-3.02,.38),(-3.20,.16),(-3.30,.02)]; Zq=np.linspace(-2.02,-3.3,40); Rq=curve([(-a,c) for a,c in PF],-Zq,1); b_=np.stack([np.stack([r*np.cos(AN),r*np.sin(AN),np.full(56,z)],1) for z,r in zip(Zq,Rq)]); loft(b,'drop',b_,'heart',1.4)
t=np.linspace(0,1,60); an=t*2*pi*1.55+.6; r_=.33*(1-.62*t); pts=np.stack([r_*np.cos(an),.10*np.sin(t*5),-2.66+r_*np.sin(an)],1); b.tube('pale',pts,.115*(1-.80*t)**.7*np.minimum(1,t*9+.35),14,'heart',1.4,flat=.09*(1-.80*t)**.7*np.minimum(1,t*9+.35)); b.ball('pale',pts[2],.135,18,12,'heart',1.4)
for s in(-1,1): b.ball('eye',pts[1]+A(.055,s*.095,.02),.030,14,10,'heart',ax=(.4,s*.9,0),dens=1.4)
for i in range(7):
    q=pts[8+4*i]; b.tube('pale',path([q,q+A(.02,.10,-.06),q+A(.03,.13,-.15)],8),.012*(1-.6*np.linspace(0,1,8)),5,'heart',.7); b.tube('pale',path([q,q+A(.02,-.10,-.06),q+A(.03,-.13,-.15)],8),.012*(1-.6*np.linspace(0,1,8)),5,'heart',.7)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,1.2,3); med=fbm(P,5,5); fine=fbm(P,22,7,4); wr=ridged(P,9,11,4); up=ss(.1,.8,T.n[:,2]); c=mix(np.broadcast_to(hx('9a7434'),(len(P),3)),hx('e8c878'),np.clip(.45+.9*med+.3*fine,0,1)); c=lay(c,'4a3216',ss(.5,.15,wr)*.6); c=lay(c,'8f8272',up*ss(-.2,.5,fine+med)*.55); c=lay(c,'5f8a78',ss(.25,.7,fbm(P,2.4,31)+.3*fine)*.35); h=.0028*wr+.0010*fine; ro=.22+.35*up*ss(-.2,.5,fine+med)+.1*fine; tr=0*h; em=0*h
    k=T.is_('bulb'); c[k]=mix(np.broadcast_to(hx('ffdc9a'),c.shape),hx('ffb45a'),ss(.2,.9,s))[k]; em=np.where(k,.55+.35*ss(.75,.2,s),em); ro=np.where(k,.3,ro); tr=np.where(k,.5,tr); g=T.is_('glass'); c[g]=mix(np.broadcast_to(hx('dfe8ee'),c.shape),hx('ffffff'),np.clip(.5+med,0,1))[g]; ro=np.where(g,.03,ro); tr=np.where(g,.90,tr); h=np.where(g,0,h); em=np.where(g,.05,em)
    d=T.is_('drop'); c[d]=hx('e6eef2'); ro=np.where(d,.03,ro); tr=np.where(d,.95,tr); h=np.where(d,0,h); p=T.is_('pale'); pc=mix(np.broadcast_to(hx('f0dccb'),c.shape),hx('d89a8a'),ss(.0,.5,med)*.6); c[p]=pc[p]; tr=np.where(p,.4,tr); ro=np.where(p,.2,ro); em=np.where(p,.10,em); q=T.is_('cord'); f=np.abs(((s*90+t*3)%1)-.5)*2; c[q]=mix(np.broadcast_to(hx('6a2a24'),c.shape),hx('b0624a'),f)[q]; ro=np.where(q,.7,ro); h=np.where(q,.004*f,h); c,h,ro=eyepaint(T,c,h,ro,'eye'); return c,h,ro,em,tr
run(b,paint,[((7.5,9.5,.8),(0,0,.4),40),((2.2,3.0,-1.7),(0,0,-1.6),44),((5.2,1.6,1.3),(3.0,.4,.2),46),((3,4,-9),(0,0,0),40)],ao=.5,light=dict(sky=(.12,.10,.08),sky_e=1.2))
