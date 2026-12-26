"""Petalray, 5 m across: two petals that found they could do without the flower. A slim body like a seed pod, small eyes at the root of each wing, a row of stamens for a mouth beard, and a long pistil of a tail with a lit stigma at the end"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('petalray'); rg=np.random.default_rng(3); b.bone('root',(0,-.1,0),(0,.35,0)); b.bone('head',(0,.45,0),(0,.95,0),'root'); K=[(0,-.45,0),(0,-.95,.0),(0,-1.5,-.02),(0,-2.15,-.05),(0,-2.9,-.08),(0,-3.8,-.10)]; b.chain('tail',K,'root'); al=b.along('tail')
def f(x,y,z):
    t=np.clip((y+1.1)/2.05,0,1); r=.21*np.maximum(np.sin(np.clip(t*.92+.05,0,1)**1.15*pi),0)**.62+.012; d=(np.sqrt((x/1.25)**2+(z/.80)**2)-r)*.8; d=np.maximum(d,np.maximum(-1.12-y,y-.96)); a=np.abs(x); d=smin(d,ell(a,y,z,(.20,.52,.035),(.085,.12,.07)),.07); q=np.arctan2(z,x); d=d-.010*np.cos(q*9)*ss(-1.0,-.4,y)*ss(.75,.4,y); return smax(d,-ell(x,y,z,(0,.98,-.045),(.13,.10,.030)),.03)
b.sculpt('skin',lambda x,y,z:f(x,y,z)+.004*noise(x,y,z,14.,3),(-.42,-1.2,-.26),(.42,1.04,.26),.016,9000,True,w=lambda v:{'root':(1-ss(.35,.6,v[:,1]))*ss(-.75,-.35,v[:,1]),'head':ss(.35,.6,v[:,1]),'tail_00':1-ss(-.75,-.35,v[:,1])})
Q=path([(0,-.9,0)]+K[1:],60); t=np.linspace(0,1,60); b.tube('stalk',Q,.050*(1-.72*t),9,al); b.ball('stig',(0,-3.86,-.10),.085,20,14,'tail_04',1.4,sq=(1,1.35,1),ax=(0,-1,0)); 
for i in range(6): a=i*pi/3; o=A(math.cos(a),-.7,math.sin(a)); petal(b,'collar',A(0,-3.74,-.10)+o*.02,o,A(math.cos(a),0,math.sin(a)),.20,.035,-.8,.2,'tail_04',rows=8,cols=5,th=.005)
for i in range(3): a=-.5+i*.5; petal(b,'collar',(0,-1.0-.16*i,.02),(.75*(1 if i%2 else -1),-1,.15),(0,0,1),.42,.075,.5,.3,'tail_00',rows=10,cols=7,th=.008)
n0=len(b.parts); b.ball('eye',(.262,.565,.050),.048,20,14,'head',1.5,ax=(.75,.55,.25))
# the wing: a petal from the side of the body, swept, its edge thin and frilled
R_,C_=34,27; v=np.linspace(0,1,R_)[:,None]; u=np.linspace(0,1,C_)[None]; x=.13+2.42*v; le=.62+.42*np.sin(v*pi*.80)-.98*v**2.6; te=-.72-.70*np.sin(np.clip(v*1.15,0,1)*pi)**1.1+.42*v; te=te+(le-te)*np.clip((v-.90)/.10,0,1)**2*.8; y=le+(te-le)*u; z=.05+.34*v**1.5-.12*np.sin(u*pi)*v*(1-v)*2+.055*np.sin(u*17+v*5)*u**2*v+.028*np.sin(v*30+u*3)*(np.abs(u-.5)*2)**4*(v>.05); P=np.stack([x*np.ones_like(u),y,z],-1); b.chain('wing_R',[(.13+2.42*k/5,.10+.30*math.sin(k/5*pi*.8)-.45*(k/5)**2.4,.05+.34*(k/5)**1.5) for k in range(6)],'root'); th=.030*(1-.8*v)*(1-.6*np.abs(u*2-1)**2); b.sheet('petal',P,th,b.along('wing_R'),1.25,np.stack(np.broadcast_arrays(u,v),-1))
for i in range(5): # beard of stamens
    r=A(.035+.028*i,.93-.025*i,-.06); e=r+A(.05*i-.02,.26-.03*i,-.24-.02*i); feeler(b,'stalk',f'beard{i}_R',[r,(r+e)/2+A(0,.09,.02),e],.010,.006,'head',2,5,12); b.ball('anther',e,.024,10,8,f'beard{i}_R_01',.9,sq=(1,1,1.7))
petal(b,'petal',(.12,-.62,.0),(.85,-1,.1),(0,0,1),.95,.24,.35,.25,name='pel_R',parent='root',nb=3,rows=18,cols=13,wav=.02,th=.012)
mirror_bones(b); b.mirror(n0)
def paint(T):
    P=T.p; med=fbm(P,5,7); fin=fbm(P,26,9,3); q=np.arctan2(P[:,2],P[:,0]); c=mix(np.broadcast_to(hx('7a9a4e'),(len(P),3)),hx('d6e29a'),np.clip(.5+.8*med,0,1)); c=lay(c,'8a3a5e',ss(.55,.95,np.cos(q*9))*.55+ss(.3,.7,P[:,1])*.35); h=.002*med+.0012*fin; ro=.32+.1*fin; em=0*h; tr=.5+0*h
    for n,g in {'petal':petalpaint(T,'fbe6c0','f59ab8','b03a8a','7a2470',22,.8,3,.35,'8a1e5a','ffd8ec'),'stalk':stempaint(T,'c9a0b8','8a5a7a','f0d8e4',2.,5),'collar':petalpaint(T,'f8d8a0','f4a060','e05a80',None,8,2.,4,.3)}.items():
        c2,h2,r2,e2,t2=g; m=T.is_(n); 
        if n=='petal': s,t=T.s,T.t; e_=np.hypot((s-.46)/.62,(t-.56)/.30)+.10*med; c2=lay(c2,'5a1460',ss(1.02,.90,e_)*ss(.70,.80,e_)*.8); c2=lay(c2,'ffd27a',ss(.62,.52,e_)*ss(.30,.40,e_)*.8); c2=lay(c2,'2a0a38',ss(.32,.24,e_)*.9); e2=np.maximum(e2,ss(.62,.52,e_)*ss(.30,.40,e_)*.45)
        c[m]=c2[m]; h=np.where(m,h2,h); ro=np.where(m,r2,ro); em=np.where(m,e2,em); tr=np.where(m,t2,tr)
    m=T.is_('stig'); c[m]=hx('ffe08a'); em=np.where(m,.8,em); m=T.is_('anther'); c[m]=hx('ffb84a'); em=np.where(m,.5,em); c,h,ro=eyepaint(T,c,h,ro,'eye',iris='e8c060'); return c,h,ro,em,tr
run(b,paint,[((4.2,4.4,3.2),(0,-.8,0),44),((1.1,2.9,.7),(0,.3,.05),40),((.4,-1.2,-6.0),(0,-.8,0),46)],size=2048,ao=.2,light=dict(sky=(.18,.16,.22),sky_e=1.5))
