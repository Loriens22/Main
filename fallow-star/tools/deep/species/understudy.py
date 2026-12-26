"""Understudy, 3.2 m: a cutting of JUNIPER, grown from memory by something that has never seen a machine up close. A box of woven stems, two seed pods on a stalk for a head, six ferns that have not unrolled for wheels, a bud where the hammer goes. The name on its side is nearly right"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
from grow import rbox
from PIL import ImageDraw,ImageFont
b=Beast('understudy'); rg=np.random.default_rng(31); Z=1.32
b.bone('root',(0,0,Z),(0,.6,Z)); b.chain('mast',[(0,.80,Z+.25),(.03,.82,Z+.75),(0,.86,Z+1.18)],'root'); b.bone('head',(0,.86,Z+1.18),(0,1.25,Z+1.22),'mast_01'); b.chain('ram',[(0,-1.30,Z+.75),(0,-1.75,Z+.60),(0,-1.95,Z+.05),(0,-1.98,Z-.5)],'root')
# the box: rounded, dented, grown round with canes
bx=lambda x,y,z:rbox(x,y,z-Z,(0,0,0),(.62,1.12,.29),.12)
b.sculpt('bark',lambda x,y,z:bx(x,y+.0*x,z+.05*np.sin(y*2.2))+.035*noise(x,y,z,2.6,3)+.012*noise(x,y,z,9.,4)-.018*np.abs(np.sin(y*16+3*np.sin(z*5)))*ss(.2,.0,np.abs(x)-.4),(-.90,-1.40,Z-.56),(.90,1.40,Z+.56),.030,8000,False,w='root')
for i in range(30): # woven canes
    s=-1 if i%2 else 1; y=-1.02+.07*i; P=[]
    for k in range(25): a=k/24*2*pi; r_=1/max(abs(math.cos(a))**6+abs(math.sin(a))**6,1e-9)**(1/6); P.append((.725*r_*math.cos(a),y+.10*math.sin(a*2+i)*s,Z+.395*r_*math.sin(a)+.03*math.sin(a*5+i)))
    b.tube('cane',np.array(P),.024+.010*rg.uniform(),6,'root',.8)
for i in range(18): a=rg.uniform(0,2*pi); x=.72*math.cos(a); z=Z+.38*math.sin(a); y=rg.uniform(-1,1); petal(b,'leaf',(x*1.02,y,z),(math.cos(a),rg.normal(0,.7),math.sin(a)*.6+.2),(0,0,1),rg.uniform(.16,.34),.06,.8,.3,'root',rows=9,cols=6,th=.008,ph=i)
n0=len(b.parts)
# the plate with the name: a leaf pressed flat
u=np.linspace(-1,1,29); v=np.linspace(-1,1,11); PP=np.array([[(.775+.018*math.cos(p*3+q*2)-.03*q*q,-p*.66*(1-.10*q*q),Z+.02+.165*q*(1-.25*abs(p)**3)) for p in u] for q in v]); b.sheet('plate',PP,.016,'root',1.8,np.stack(np.broadcast_arrays(((u+1)/2)[None],((v+1)/2)[:,None]),-1))
# head: two pods, the lens is an anther
e=A(.175,.95,Z+1.28); b.sculpt('pod',lambda x,y,z:smax(smin(ell(x,y,z,tuple(e),(.150,.235,.150)),rc(x,y,z,(0,.84,Z+1.20),tuple(e-A(0,.12,.02)),.075,.08),.06),-ell(x,y,z,tuple(e+A(0,.235,0)),(.108,.125,.108)),.02)+.006*noise(x,y,z,12.,2),(-.03,.55,Z+.98),(.42,1.30,Z+1.52),.015,3200,False,w='head',dens=1.3)
b.ball('lens',e+A(0,.155,0),.080,20,14,'head',1.2,ax=(0,1,0)); [b.spike('lash',e+A(.115*math.cos(a),.205,.115*math.sin(a)),e+A(.20*math.cos(a),.30,.20*math.sin(a)),.012,(0,0,0),5,3,'head',.6,.5) for a in np.arange(12)*.5236]; petal(b,'leaf',e+A(0,-.02,.13),(.15,1,.25),(0,0,1),.34,.15,.35,.35,'head',rows=10,cols=9,th=.012)
# wheels that are ferns
for i,y in enumerate((1.02,.0,-1.02)):
    K=[(.60,y,Z-.20),(.95,y+.05,Z-.12),(.98,y+.02,.80),(.98,y,.40)]; nm=f'leg{i}_R'; b.chain(nm,K,'root'); t=np.linspace(0,1,24); b.tube('cane',path(K[:3]+[(.98,y+.30,.62)],24),.062*(1-.3*t),9,b.along(nm),1.)
    th=np.linspace(0,2*pi*2.35,96); r=.42*(1-th/th[-1]*.86); C=np.stack([.98+.05*np.sin(th*.5),y+r*np.cos(th+.75),.44+r*np.sin(th+.75)],1); R=.072*(1-.72*th/th[-1])+.008; b.tube('fern',C,R,10,f'{nm}_02',1.2)
    for k in range(4,80,2): # leaflets folded along the inside
        c=A(.98,y,.44); d=unit(c-C[k]); l=R[k]*1.5+.02; [b.spike('frond',C[k]+A(s*R[k]*.6,0,0),C[k]+A(s*(R[k]*.9+l*.5),0,0)+d*l*1.1,R[k]*.42,(0,0,0),5,3,f'{nm}_02',.7,.5) for s in(-1,1)]
mirror_bones(b); b.mirror(n0)
b.tube('cane',path([(0,.80,Z+.25),(.03,.82,Z+.75),(0,.86,Z+1.18)],14),.055*np.ones(14),9,b.along('mast'),1.); Q=path([(0,-1.10,Z+.35),(0,-1.30,Z+.75),(0,-1.75,Z+.60),(0,-1.95,Z+.05),(0,-1.98,Z-.42)],36); b.tube('cane',Q,.070*(1-.35*np.linspace(0,1,36)),9,b.along('ram'),1.); b.sculpt('bud',lambda x,y,z:ell(x,y,z,(0,-1.98,Z-.60),(.21,.21,.30))+.02*np.cos(np.arctan2(y+1.98,x)*5+z*7),(-.3,-2.3,Z-1.0),(.3,-1.7,Z-.25),.024,1800,False,w='ram_02')
for i in range(5): a=i*1.257; petal(b,'leaf',(.09*math.cos(a),-1.98+.09*math.sin(a),Z-.36),(math.cos(a),math.sin(a),-1.0),(math.cos(a),math.sin(a),.3),.34,.10,.6,.3,'ram_02',rows=10,cols=7,th=.012)
FT=ImageFont.truetype(next(q for q in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(q)),92); IM=Image.new('L',(640,160),0); dr=ImageDraw.Draw(IM); x_=26
for i,ch in enumerate('JVNIPFR'): g=Image.new('L',(130,150),0); ImageDraw.Draw(g).text((20,16),ch,255,font=FT); g=g.rotate((-9,6,-4,11,-7,5,-12)[i],Image.BICUBIC); IM.paste(255,(x_,(4,-6,8,0,-8,6,2)[i]+4),g); x_+=(62,80,86,44,78,74,80)[i]
TX=ndi.gaussian_filter(np.asarray(IM,F)/255,1.6)
def paint(T):
    P=T.p; s,t=T.s,T.t; med=fbm(P,3.,7); fin=fbm(P,24,9,3); c,h,ro,em,tr=barkpaint(T,'7c6a44','33281a','b8a878','6f9a44',None,1.6,3,(1,.4,1)); o=ss(.05,.35,fbm(P,1.5,41)); c=lay(c,'c06a34',o*.35*T.is_('bark'))
    L={'cane':stempaint(T,'9aa454','5a6a30','d8dc98',1.6,5,9),'fern':stempaint(T,'6f9a3c','35561f','c8e07a',1.6,6,16),'frond':leafpaint(T,'a8cc5a','4f7a2c','e0f09a',None,3,2.,7),'leaf':leafpaint(T,'8ab852','3f6a30','dcf0a0','c08040',6,1.4,8),'pod':barkpaint(T,'c8c4a0','7a7450','ece8cc','8aa84a',None,2.4,9,(1,.4,1),0,'ffb050',.4),'bud':petalpaint(T,'8ab852','d87a44','c0502a',None,12,1.5,5,.1)}
    for n,(c2,h2,r2,e2,t2) in L.items(): m=T.is_(n); c[m]=c2[m]; h=np.where(m,h2,h); ro=np.where(m,r2,ro); em=np.where(m,e2,em); tr=np.where(m,t2,tr)
    m=T.is_('bud'); c[m]=mix(np.broadcast_to(hx('86a84a'),c.shape),hx('d06a34'),ss(Z-.45,Z-.75,P[:,2]))[m]
    m=T.is_('plate'); pc,ph,pr,_,pt=leafpaint(T,'d07a40','9a4a20','eec090','5a3a20',13,1.4,11,None,0,.03,.3); u_=np.clip(np.where(T.n[:,0]*P[:,0]>0,s,s),0,1); u_=np.where(P[:,0]<0,1-u_,u_); tx=TX[np.clip(((1-t)*159),0,159).astype(int),np.clip((u_*639),0,639).astype(int)]; q=ss(.25,.6,tx+.12*fin); pc=lay(pc,'3f2412',q*.92); c[m]=pc[m]; h=np.where(m,ph-.004*q,h); ro=np.where(m,pr,ro); tr=np.where(m,pt*.6,tr)
    m=T.is_('lens'); c[m]=lay(np.broadcast_to(hx('ffcf70'),c.shape).copy(),'3a1a08',ss(.20,.14,s))[m]; em=np.where(m,.75*ss(.14,.2,s),em); ro=np.where(m,.1,ro); m=T.is_('lash'); c[m]=hx('2a2014'); return c,h,ro,em,tr
run(b,paint,[((4.2,4.4,2.6),(0,-.2,1.2),40),((.9,4.6,2.1),(0,.4,1.6),36),((4.6,-4.0,2.6),(0,-.3,1.2),40)],size=2048,ao=.6,light=dict(sky=(.17,.18,.17),sky_e=1.5))
