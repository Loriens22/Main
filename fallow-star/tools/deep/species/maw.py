"""Sediment Maw, 2.4 m: a pit with an animal round it. A mound crusted with pebbles, a funnel mouth of radial folds and beads, stubby ringed diggers in front and behind. Lies buried to the rim."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('maw'); C0=np.array([0,.16,.40]); AXM=unit(np.array([0,.40,.92])); U0=np.array([1.,0,0]); V0=np.cross(AXM,U0) # mouth frame: right, back/down, out
def pol(x,y,z): q=np.stack([x-C0[0],y-C0[1],z-C0[2]],-1); h=q@AXM; u=q@U0; v=q@V0; return np.hypot(u,v),np.arctan2(v,u),h
def funnel(h): return np.interp(h,[-.95,-.70,-.45,-.22,-.06,.06,.14],[-.12,.03,.20,.36,.47,.57,.70])
def f(x,y,z):
    r,a,h=pol(x,y,z); d=ell(x,y,z,(0,-.06,-.06),(1.15,1.12,.60)); d=smin(d,ell(x,y,z,(0,-.55,.04),(.80,.62,.42)),.22)
    rim=np.hypot(r-.60,(h-.02)*.95)-.135; d=smin(d,rim,.10); fold=np.sin(a*46+3.*np.sin(a*3)+h*5)*.5+np.sin(a*23+1.7)*.5; d=smax(d,(funnel(h)-r)*.86*1.-.022*fold*np.clip(1.3-np.abs(h+.12)*1.5,0,1),.05); d=d-.010*np.maximum(noise(x,y,z,9.,3),0)-.014*np.sin(a*46+h*30*0)*np.exp(-((r-.60)/.12)**2)*np.exp(-((h-.10)/.10)**2)
    for q in D: 
        for i in range(2): d=smin(d,rc(np.abs(x),y,z,q[i],q[i+1],.13-.02*i,.11-.02*i),.10)
    return np.maximum(d,-.62-z)
D=[[(.72,.72,.12),(.92,.98,.10),(1.02,1.12,-.04)],[(.88,-.55,.10),(1.12,-.72,.08),(1.22,-.80,-.05)]]
b.bone('root',(0,0,-.2),(0,.3,-.2)); b.bone('throat',C0-AXM*.45,C0-AXM*.95,'root'); nR=12
for i in range(nR): a=2*pi*i/nR; e=U0*math.cos(a)+V0*math.sin(a); b.bone(f'lip_{i:02d}',C0+e*.86-AXM*.16,C0+e*.50+AXM*.06,'root')
for i,q in enumerate(D): b.chain(f'dig{i}_R',q,'root'); b.chain(f'dig{i}_L',[(-p[0],p[1],p[2]) for p in q],'root')
def w(v):
    r,a,h=pol(*v.T); k=ss(1.0,.62,r)*ss(-.60,-.20,h); a=(a/(2*pi)*nR)%nR; i=np.floor(a).astype(int); t=a-i; o={f'lip_{j:02d}':k*((i==j)*(1-t)+(((i+1)%nR)==j)*t) for j in range(nR)}; th=ss(-.30,-.55,h)*(r<.45); o['throat']=(1-k)*th; o['root']=(1-k)*(1-th)
    for i,q in enumerate(D):
        for s_,nm in((1,'R'),(-1,'L')):
            P=np.array(q)*[s_,1,1]; d0=P[1]-P[0]; t0=np.clip((v-P[0])@d0/(d0@d0),0,1); l=np.linalg.norm(v-P[0]-d0*t0[:,None],axis=1); d1=P[2]-P[1]; t1=np.clip((v-P[1])@d1/(d1@d1),0,1); m=np.linalg.norm(v-P[1]-d1*t1[:,None],axis=1); k0=ss(.30,.16,l)*ss(.1,.6,t0)*(m>l*.7); k1=ss(.26,.15,m)*ss(0,.4,t1); 
            for z in list(o): o[z]=o[z]*(1-np.maximum(k0,k1))
            o[f'dig{i}_{nm}_00']=k0*(1-k1); o[f'dig{i}_{nm}_01']=k1
    return o
b.sculpt('skin',f,(-1.55,-1.45,-.66),(1.55,1.45,.80),.022,52000,True,w=w); rg=np.random.default_rng(7)
# beads and combs that hang into the funnel
for i in range(92):
    a=2*pi*(i+.3*rg.uniform())/92; e=U0*math.cos(a)+V0*math.sin(a); h0=rg.uniform(-.04,.10); h1=h0-rg.uniform(.16,.34); r0=float(funnel(h0))-.03; r1=float(funnel(h1))+.0; t=np.linspace(0,1,9)[:,None]; P=C0+e*(r0+(r1-r0)*t-.055*np.sin(t*pi*.9))+AXM*(h0+(h1-h0)*t); b.tube('comb',P,(.017*(1-t[:,0]*.75))*(1+.25*np.abs(np.sin(t[:,0]*16))),7,w,1.)
n0=len(b.parts)
for i,q in enumerate(D): toes(b,'digit','claw',np.array(q[2])+[-.02,-.02,.02],(.45,1 if i==0 else -.4,0),3,.40,.075,f'dig{i}_R_01',.55,rings=8,cl=.10,arch=.40,drop=.35,k=11)
b.mirror(n0)
g=lambda p:float(f(np.array([p[0]],F),np.array([p[1]],F),np.array([p[2]],F))[0]); cnt=0 # real pebbles stuck in the crust, so that the outline breaks up
while cnt<230:
    x,y=rg.uniform(-1.1,1.1),rg.uniform(-1.1,1.1); r,a,h=pol(np.array(x),np.array(y),np.array(.3)); 
    if r<.78 or x*x+y*y>1.25: continue
    z=.9
    while g((x,y,z))>.004 and z>-.4: z-=max(.004,g((x,y,z))*.6)
    if z<-.25: continue
    s_=rg.uniform(.012,.042)*(1.5 if rg.uniform()<.1 else 1); b.ball('stone',(x,y,z+s_*.25),s_,8,6,w,.8); p=b.parts[-1]; k=rg.uniform(.65,1.25,3)*[1,1,.75]; c=np.array([x,y,z+s_*.25]); q=p['v']-c; p['v']=c+q*k*(1+.16*np.sin(q@rg.normal(0,1,3)*90/ (s_*30)))[:,None]; p['n']=vnormals(p['v'],p['f']); cnt+=1
def paint(T):
    P=T.p; r,a,h_=pol(*P.T); big=fbm(P,2.2,3); med=fbm(P,8,5); fine=fbm(P,34,7,4); ins=np.clip(ss(.80,.62,r)*ss(-1.1,-.9,h_),0,1); d1,d2,ci=cell(P,26,3); e1,e2,cj=cell(P,60,4); peb=np.clip(1-(d1/.62)**2,0,1); gr=np.clip(1-(e1/.62)**2,0,1); dark=ss(-.25,.25,big+.5*(ci-.5)); sand=np.broadcast_to(hx('a3916f'),(len(P),3)).copy(); sand=lay(sand,'6d5f48',ss(.1,-.4,med)*.6); st=np.where((ci>.45)[:,None],hx('2a2c2e'),hx('57524a')); st=np.where((ci>.86)[:,None],hx('c2a468'),st); s2=np.where((cj>.5)[:,None],hx('1f2123'),hx('8a7a5c')); c=mix(sand,s2,gr*.8*(.35+.5*dark)); c=mix(c,st,ss(.15,.45,peb)*dark*.9); hh=.020*np.sqrt(peb)*dark+.006*np.sqrt(gr)+.002*fine
    flesh=np.broadcast_to(hx('8a675a'),c.shape).copy(); fo=.5+.5*np.sin(a*46+3*np.sin(a*3)+h_*5); bead=np.abs(np.sin(h_*46+a*7))*np.abs(np.sin(r*52+2*med)); flesh=lay(flesh,'c79a80',fo*.55); flesh=lay(flesh,'5a3436',ss(.5,0,fo)*.6); flesh=lay(flesh,'d8b08a',ss(.5,.9,bead)*.45); flesh=lay(flesh,'1c0f10',ss(-.12,-.55,h_)*.92); flesh=lay(flesh,'c08a4e',np.exp(-((r-.70)/.05)**2)*ss(-.2,.4,med)*.6); k=ins; c=mix(c,flesh,k); hh=hh*(1-k)+k*(.010*bead+.010*fo+.004*med); ro=.55-.33*k-.18*ss(.15,.45,peb)*dark
    q=T.is_('comb'); g_=mix(np.broadcast_to(hx('9a7464'),c.shape),hx('4a2a2a'),ss(.3,1,T.s)); c[q]=g_[q]; hh=np.where(q,.003*np.sin(T.s*60),hh); ro=np.where(q,.18,ro); d=skinpaint(T,'8f7360','4f3a30','c4a588',1.6,5,1.2,1.); ring=.5+.5*np.cos(T.s*52); dc=lay(d[0],'5d4438',(1-ring)*.5); c,hh,ro=put(T,'digit',c,hh,ro,dc,d[1]+.005*ring,d[2]-.1); c,hh,ro=clawpaint(T,'claw',c,hh,ro,'6a5444','2a2019'); s=T.is_('stone'); ss_=np.where((ci>.4)[:,None],hx('26282b'),hx('6b655a')); ss_=np.where((ci>.88)[:,None],hx('b89a62'),ss_)*(.8+.4*np.clip(.5+med,0,1))[:,None]; c[s]=ss_[s]; hh=np.where(s,.003*fbm(P,30,9,3),hh); ro=np.where(s,.34,ro); return c,hh,ro,None,np.where(q,.6,k*.35)
run(b,paint,[((1.3,3.6,1.7),(0,.1,.10),42),((3.2,-1.4,1.6),(0,-.1,0),42),((.0,2.0,1.55),(0,.18,.2),40),((0,.2,5),(0,0,0),36)],ao=.8,light=dict(sky=(.42,.45,.48),sky_e=1.0))
