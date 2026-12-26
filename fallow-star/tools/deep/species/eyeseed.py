"""Eyeseed, 1.4 m and a parachute of down 4 m wide: a husk that hangs in the air by its own dandelion clock, and opens in three pieces to see what you are. Inside is one eye the colour of amber, wet, with a very narrow pupil"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('eyeseed'); rg=np.random.default_rng(15); b.bone('root',(0,0,.0),(0,0,.45)); b.bone('eye',(0,0,0),(0,.5,0),'root')
b.ball('eye',(0,.0,0),.50,56,40,'eye',1.6,ax=(0,1,0)); b.ball('gel',(0,.0,0),.525,28,20,'root',.5,ax=(0,-1,0)) if False else None
# a cup of flesh behind the eye
b.sculpt('flesh',lambda x,y,z:smax(ell(x,y,z,(0,-.02,.02),(.575,.60,.60)),-smin(ell(x,y,z,(0,.0,0),(.515,.515,.515)),ell(x,y,z,(0,.62,0),(.50,.62,.50)),.05),.03)+.012*noise(x,y,z,9.,4),(-.65,-.70,-.65),(.65,.60,.70),.024,6000,True,w='root')
def husk(k):
    a0=pi/2+k*2*pi/3+pi/3*0; mid=a0
    def g(x,y,z):
        q=np.arctan2(z,x); dq=np.abs((q-mid+3*pi)%(2*pi)-pi); r=np.sqrt(x*x+z*z); t=np.clip((y+.75)/1.75,0,1); R=.70*np.maximum(np.sin(np.clip(t*.93+.055,0,1)**.86*pi),0)**.60+.012; rib=.020*np.cos(q*12+2*np.sin(y*2.5)); d=np.maximum(np.abs(r-R-rib-.022)-.050,np.maximum(-.80-y,y-1.02)); return smax(d,(dq-(pi/3-.030-.020*np.sin(y*21+k)))*np.maximum(r,.06),.02)
    return g,mid
for k in range(3):
    g,mid=husk(k); o=A(math.cos(mid),0,math.sin(mid)); h0=o*.42+A(0,-.62,0); b.chain(f'lid{k}',[h0,o*.72+A(0,.0,0),o*.42+A(0,.75,0)],'root'); b.sculpt('husk',lambda x,y,z,g=g:g(x,y,z)+.012*np.abs(noise(x,y,z,13.,3+k))*-1+.006*noise(x,y,z,30.,5),(-.85,-.86,-.85),(.85,1.08,.85),.0215,6500,False,w=b.along(f'lid{k}',.5)); 
    for i in range(70): # lashes along the edge that opens
        e=rg.choice((-1,1)); y=rg.uniform(-.35,.95); t=np.clip((y+.75)/1.75,0,1); R=.70*np.sin((t*.93+.055)**.86*pi)**.60; q=mid+e*(pi/3-.05); p=A(R*math.cos(q),y,R*math.sin(q)); d=unit(A(math.cos(q),.55,math.sin(q))+rg.normal(0,.15,3)); b.spike('lash',p,p+d*rg.uniform(.10,.22),.008,(0,0,0),4,3,f'lid{k}_{0 if y<.15 else 1:02d}',.6,.4)
# stalk and clock
K=[(0,-.10,.62),(0,-.10,1.05),(0,-.08,1.65),(0,-.05,2.30)]; b.chain('stem',K,'root'); Q=path(K,24); b.tube('stem',Q,.050*(1-.55*np.linspace(0,1,24)),9,b.along('stem')); top=A(*K[-1]); b.ball('knob',top,.12,16,11,'stem_02',.8,ax=(0,0,1)); NB=8
for g in range(NB): a=(g+.5)*2*pi/NB; b.chain(f'down{g}',[top,top+A(math.cos(a)*.9,math.sin(a)*.9,.75),top+A(math.cos(a)*1.7,math.sin(a)*1.7,.95)],'stem_02')
for i in range(150):
    q=(i+.5)/150; a=i*2.39996; el=math.acos(1-q*.98); L=1.75*rg.uniform(.92,1.06); d=A(math.cos(a)*math.sin(el),math.sin(a)*math.sin(el),math.cos(el)*.85+.12); g=int((a%(2*pi))/(2*pi)*NB)%NB; w=b.along(f'down{g}'); e=top+d*L; Q=path([top+d*.08,top+d*L*.55+A(0,0,.03),e],7); b.tube('down',Q,.0055,4,w,.4); u=unit(np.cross(d,[.3,.1,1.])); v=np.cross(d,u)
    for j in range(13): p=j*2*pi/13+i; o=unit(d*.62+u*math.cos(p)+v*math.sin(p)); b.spike('down',e,e+o*.30*rg.uniform(.8,1.1),.0052,A(0,0,.02),3,2,w,.3,.30)
for i in range(7): a=i*.9; p=A(.30*math.cos(a),-.62,.30*math.sin(a)); e=p+A(.25*math.cos(a),-.25,-.9-.12*(i%3)); feeler(b,'stem',f'root{i}',[p,(p+e)/2+A(.06*math.cos(a*3),-.12,.05),e],.020,.005,'root',3,5,16)
def paint(T):
    P=T.p; s,t=T.s,T.t; med=fbm(P,4.,7); fin=fbm(P,26,9,3); q=np.arctan2(P[:,2],P[:,0]); c,h,ro,em,tr=barkpaint(T,'8a6038','35200f','d0a468','6f8a3a',None,2.2,3,(1,.25,1),0,'ffb050',.8); r=np.hypot(P[:,0],P[:,2]); R=.70*np.maximum(np.sin(np.clip(np.clip((P[:,1]+.75)/1.75,0,1)*.93+.055,0,1)**.86*pi),0)**.60; ins=T.is_('husk')&(r<R-.004); ic=mix(np.broadcast_to(hx('7a1a2c'),c.shape),hx('f0a08c'),np.clip(.45+.9*med+.4*fin,0,1)); c[ins]=ic[ins]; ro=np.where(ins,.18,ro); tr=np.where(ins,.7,tr)
    m=T.is_('flesh'); ve=ss(.62,.86,ridged(P,5.,13,3)); fc=mix(np.broadcast_to(hx('b83a4a'),c.shape),hx('f0b0a0'),np.clip(.5+.8*med,0,1)); fc=lay(fc,'5a0a1c',ve*.7); c[m]=fc[m]; h=np.where(m,.004*ve,h); ro=np.where(m,.12,ro); tr=np.where(m,.8,tr)
    m=T.is_('eye'); an=t*2*pi; rr=s*pi; f1=fbm(np.stack([np.cos(an)*2.6,np.sin(an)*2.6,rr*2.2],1),2.2,31,5); fb=ridged(np.stack([np.cos(an)*5,np.sin(an)*5,rr*.8],1),3.,33,3); iris=ss(.98,.90,rr+.02*f1); x_,z_=P[:,0],P[:,2]; pup=ss(1.05,.85,np.hypot(x_/.050,z_/.40)*(rr<1.2)+(rr>=1.2)*9); ic=mix(np.broadcast_to(hx('b85a10'),c.shape),hx('ffd060'),np.clip(ss(.15,.75,rr)*.3+fb*.7+.3*f1,0,1)); ic=lay(ic,'5a1c06',np.exp(-((rr-.92)/.07)**2)*.95); ic=lay(ic,'8a3a08',np.exp(-((rr-.36-.05*f1)/.06)**2)*.6); wh=mix(np.broadcast_to(hx('e6d2b0'),c.shape),hx('fff2dc'),np.clip(.5+med,0,1)); vein=ss(.74,.92,ridged(P,3.2,35,4))*ss(1.0,1.5,rr); wh=lay(wh,'b8202c',vein*.8); ec=wh+(ic-wh)*iris[:,None]; ec=lay(ec,'050305',pup); c[m]=ec[m]; h=np.where(m,.002*fb*iris*(1-pup),h); ro=np.where(m,.05,ro); em=np.where(m,iris*(1-pup)*.34*(.4+fb),em); tr=np.where(m,.25,tr)
    for n,q5 in {'stem':stempaint(T,'9aa860','5f7a3a','e8eabc',2.,5),}.items(): m=T.is_(n); c[m]=q5[0][m]; h=np.where(m,q5[1],h); ro=np.where(m,q5[2],ro); em=np.where(m,0,em); tr=np.where(m,q5[4],tr)
    for n,k,e,r_ in(('down','fbf6ea',.12,.8),('lash','2a1610',0,.5),('knob','c8b060',.1,.7)): m=T.is_(n); c[m]=hx(k); em=np.where(m,e,em); ro=np.where(m,r_,ro); tr=np.where(m,.9 if n=='down' else .2,tr); h=np.where(m,0,h)
    return c,h,ro,em,tr
def pose_open():
    for k in range(3): pass
run(b,paint,[((3.6,5.6,2.6),(0,0,1.3),44),((.8,2.9,.5),(0,.1,.1),42),((3.0,-4.6,-1.0),(0,0,1.2),46)],size=2048,ao=.25,light=dict(sky=(.18,.17,.18),sky_e=1.5))
