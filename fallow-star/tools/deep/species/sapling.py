"""Sapling, 1.7 m: an acorn that got up. Two legs of root with toes that hold on, a body in a cup, two big leaves where ears go and one bud on a stalk between them; two dark shiny eyes low in the face, two twigs for arms"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('sapling'); rg=np.random.default_rng(8); C=A(0,0,.78)
b.bone('root',(0,0,.62),(0,0,.80)); b.bone('head',(0,0,.84),(0,0,1.18),'root')
def nut(x,y,z): q=np.clip((z-.42)/.80,0,1); r=.33*np.sin(np.clip(q*.92+.05,0,1)**.86*pi)**.62; d=(np.hypot(x,y)-r)*.8; d=np.maximum(d,np.maximum(.44-z,z-1.20)); return smin(d,ell(x,y,z,(0,0,.80),(.335,.335,.36)),.05)
def f(x,y,z):
    d=nut(x,y,z); a=np.abs(x); d=smin(d,ell(a,y,z,(.15,.27,.83),(.10,.07,.09)),.05); d=smax(d,-ell(a,y,z,(.135,.355,.86),(.066,.05,.075)),.02); my=.735+2.2*x*x; d=smax(d,-(np.maximum(np.abs(z-my)-.007,np.maximum(a-.050,.20-y))),.010); return smin(d,rc(a,y,z,(.13,0,.50),(.15,0,.40),.10,.085),.06)
b.sculpt('skin',lambda x,y,z:f(x,y,z)+.0035*noise(x,y,z,16.,3),(-.42,-.42,.28),(.42,.46,1.26),.0125,15000,True,w=lambda v:{'root':1-ss(.62,.80,v[:,2]),'head':ss(.62,.80,v[:,2])})
def cup(x,y,z): d=ell(x,y,z,(0,-.02,1.05),(.40,.40,.24)); d=smax(d,-(ell(x,y,z,(0,0,.86),(.335,.335,.30))),.03); return smax(d,.985+.10*y+.018*np.sin(np.arctan2(y,x)*11)-z,.02)
b.sculpt('cup',lambda x,y,z:cup(x,y,z)-.016*np.abs(np.sin(np.arctan2(y,x)*9+z*26))*np.abs(np.sin(np.arctan2(y,x)*9-z*26)),(-.48,-.48,.86),(.48,.48,1.36),.0125,9000,False,w='head')
K=[(0,-.02,1.26),(.0,-.03,1.42),(.02,.0,1.56),(.05,.05,1.64)]; b.chain('stem',K,'head'); Q=path(K,20); t=np.linspace(0,1,20); b.tube('twig',Q,.036*(1-.55*t),9,b.along('stem')); b.sculpt('bud',lambda x,y,z:ell(x,y,z,(.055,.06,1.70),(.055,.055,.085)),(-.05,-.05,1.58),(.16,.17,1.82),.009,1400,False,w='stem_02',dens=1.3)
for i in range(4): a=i*pi/2+.4; petal(b,'leaf',(.05+.03*math.cos(a),.05+.03*math.sin(a),1.63),(math.cos(a),math.sin(a),1.2),(math.cos(a),math.sin(a),0),.15,.05,.5,.4,'stem_02',rows=9,cols=7,th=.006)
n0=len(b.parts); b.ball('eye',(.128,.300,.862),.058,24,16,'head',1.8,ax=(.32,1,.12)); 
petal(b,'leaf',(.17,-.03,1.18),(.86,-.18,.74),(-.5,.1,.8),.92,.23,1.05,.35,name='ear_R',parent='head',nb=4,rows=26,cols=19,shape=lambda v:np.sin(np.clip(v*.97+.03,0,1)**.72*pi)**.75,wav=.014,wn=5,th=.014,dens=1.3)
K=[(.30,.02,.80),(.46,.06,.72),(.55,.16,.62),(.56,.26,.58)]; b.chain('arm_R',K,'root'); Q=path(K,26); t=np.linspace(0,1,26); b.tube('twig',Q,(.032*(1-.45*t))*(1+.18*np.abs(np.sin(t*9))**6),8,b.along('arm_R')); [b.spike('twig',Q[-2],Q[-2]+A(.05*math.sin(a),.09,-.02+.05*math.cos(a)),.014,A(.0,.0,.012),6,4,'arm_R_02',.6) for a in(-1.3,0,1.3)]; petal(b,'leaf',(.50,.10,.70),(.7,-.1,.8),(-.6,0,.7),.17,.05,.7,.3,'arm_R_01',rows=9,cols=7,th=.006)
K=[(.14,0,.46),(.19,.06,.30),(.17,-.02,.13),(.17,.02,.045)]; b.chain('leg0_R',K,'root'); Q=path(K,26); t=np.linspace(0,1,26); b.tube('twig',Q,.078*(1-.30*t)*(1+.12*np.sin(t*21)),10,b.along('leg0_R'),1.1)
for a,l in((-.9,.17),(-.25,.23),(.35,.22),(1.0,.18),(2.7,.16)): d=A(math.sin(a),math.cos(a),0); e=A(.17,.02,.06); QQ=path([e,e+d*l*.45+A(0,0,.025),e+d*l*.8+A(0,0,-.015),e+d*l+A(0,0,-.045)],9); b.tube('twig',QQ,.034*(1-.75*np.linspace(0,1,9)),7,'leg0_R_02')
for i in range(26): p=Q[rg.integers(4,24)]; d=unit(A(*rg.normal(0,1,3))); b.tube('hair',path([p,p+d*.09+A(0,0,-.02),p+d*.13+A(0,0,-.08)],5),.0042*(1-.7*np.linspace(0,1,5)),4,b.along('leg0_R'),.4)
mirror_bones(b); b.mirror(n0)
def paint(T):
    P=T.p; med=fbm(P,7,7); fin=fbm(P,34,9,3); ang=np.arctan2(P[:,1],P[:,0]); gr=ridged(np.stack([ang*2.6,P[:,2]*.9,0*ang],1),3.2,11,3); c=mix(np.broadcast_to(hx('8a5a2c'),(len(P),3)),hx('d9a860'),np.clip(.5+.7*med,0,1)); c=lay(c,'5a3618',ss(.45,.15,gr)*.45); c=lay(c,'f0d6a0',ss(.60,.46,P[:,2])*.75); c=lay(c,'e88a6a',np.exp(-(((np.abs(P[:,0])-.215)/.06)**2+((P[:,2]-.72)/.045)**2))*ss(.1,.2,P[:,1])*.55); h=.0016*gr+.0006*fin; ro=.30+.12*fin; em=0*h; tr=.35+0*h; m=T.is_('skin')&(P[:,2]<.46); c[m]=hx('8a6a44')
    m=T.is_('cup'); d1,d2,ci=cell(P*A(1,1,1.2).astype(F),14,3); cc=mix(np.broadcast_to(hx('3f2e1e'),c.shape),hx('97764c'),ss(.6,.1,d1)); cc=lay(cc,'6d8a3c',ss(.05,.4,fbm(P,4,17)+.4*fin)*ss(1.1,1.25,P[:,2])*.9); c[m]=cc[m]; h=np.where(m,.012*ss(.6,.05,d1)+.002*fin,h); ro=np.where(m,.85,ro)
    for n,q in {'leaf':leafpaint(T,'8cc04e','3f7a34','dcf0a0','e0b060',7,1.5,4,None,.06),'twig':barkpaint(T,'8a6848','4a3424','c8a880','6f8f3e',None,2.2,5),'hair':stempaint(T,'d8c8a0','a08a60','f0e8d0',2.,5),'bud':petalpaint(T,'f4d0a0','ff9a70','e85a78',None,14,2.,3,.6)}.items():
        c2,h2,r2,e2,t2=q; m=T.is_(n); c[m]=c2[m]; h=np.where(m,h2*(.6 if n=='twig' else 1),h); ro=np.where(m,r2,ro); em=np.where(m,e2,em); tr=np.where(m,t2,tr)
    m=T.is_('bud'); c[m]=mix(np.broadcast_to(hx('f7b06a'),c.shape),hx('f05a78'),ss(1.66,1.78,P[:,2]))[m]; em=np.where(m,.55,em); c,h,ro=eyepaint(T,c,h,ro,'eye',iris='6a4020',pupil=.24); return c,h,ro,em,tr
run(b,paint,[((1.5,3.0,1.35),(0,0,.98),36),((.25,2.2,1.0),(0,0,.95),34),((-2.6,-1.9,1.9),(0,0,.98),38)],size=2048,ao=.4,light=dict(sky=(.16,.18,.20),sky_e=1.5))
