"""Aeromite, built 1 unit (centimetres in life): a golden seed with body rings, five long pale blades, hair-fine feelers and lit tips."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('aeromite'); b.bone('root',(0,-.1,0),(0,.3,0)); b.chain('spine',[(0,-.1,0),(0,-.35,0),(0,-.62,.02)],'root')
def bw(v): k=ss(-.02,-.2,v[:,1]); o={a:c*k for a,c in b.along('spine')(v).items()}; o['root']=1-k; return o
t=np.linspace(0,1,34); b.tube('seed',np.stack([0*t,.36-1.0*t,.02*t*t],1),(.105*np.sin(np.clip(t*.95+.03,0,1)*pi)**.75*(1-.35*t)+.006)*(1+.07*np.abs(np.sin(t*24))),16,bw,1.4,flat=(.088*np.sin(np.clip(t*.95+.03,0,1)*pi)**.75*(1-.35*t)+.005))
for i in range(5):
    A=2*pi*i/5+.31; e=np.array([math.cos(A),0,math.sin(A)]); L=[1.15,.95,1.25,1.0,.9][i]; r=lambda k:np.array([0,.12,0])+e*.06; q=np.linspace(-1,1,5)[None]; v=np.linspace(0,1,16)[:,None]; sd=np.array([-math.sin(A)*.25,.95,math.cos(A)*.25]); C=(np.array([0,.10,0])+e*.05)[None]+e*L*v*(1-.12*v)+np.array([0,-1.,0])*(.55*L*v**1.7); W=.062*np.sin(np.clip(v*.93+.05,0,1)*pi)**.7*(1-.35*v)+.004; b.chain(f'fin{i}',[C[0],C[5],C[10],C[15]],'root'); b.sheet('blade',C[:,None]+sd*(q*W)[...,None]+e*(.02*(1-q*q)*np.sin(v*pi))[...,None],.010*(1-.7*np.abs(q))*(1-.6*v)+.002,b.along(f'fin{i}'),1.,np.stack(np.broadcast_arrays(np.abs(q),v),-1)); b.ball('tip',C[15],.017,8,6,f'fin{i}_02',.8)
for i in range(4): A=2*pi*i/4+.8; e=np.array([math.cos(A),0,math.sin(A)]); b.tube('hair',path([e*.05+[0,.28,0],e*.16+[0,.52,0],e*.36+[0,.66,0]],8),np.linspace(.006,.0015,8),4,'root',.6)
b.ball('tip',(0,-.645,.02),.020,8,6,'spine_01',.8)
def paint(T):
    P=T.p; s,t=T.s,T.t; med=fbm(P,9,5); fine=fbm(P,40,7,4); d1,_,_=cell(P,22,3); c=mix(np.broadcast_to(hx('8a4a14'),(len(P),3)),hx('e0a040'),np.clip(.5+.5*np.cos(s*48),0,1)); c=lay(c,'ffe0a0',ss(.35,.1,d1)*.6); h=.004*np.cos(s*48)+.001*fine; ro=np.full(len(h),.28,F); em=ss(.35,.1,d1)*.5; tr=np.full(len(h),.4,F); b_=T.is_('blade'); mid=np.exp(-(s/.14)**2); bc=mix(np.broadcast_to(hx('f0d8a8'),c.shape),hx('c87a28'),mid*.7); bc=lay(bc,'fff4d8',ss(.7,1.,t)*.7); c[b_]=bc[b_]; tr=np.where(b_,.9-.4*mid,tr); em=np.where(b_,.10+.35*ss(.5,1.,t),em); k=T.is_('tip'); c[k]=hx('ffd070'); em=np.where(k,1.,em); k=T.is_('hair'); c[k]=hx('e8c890'); em=np.where(k,.15,em); return c,h,ro,em,tr
run(b,paint,[((1.6,1.9,.9),(0,-.1,0),50),((0,2.6,.2),(0,0,0),50),((.5,.9,.3),(0,.1,0),50),((0,-.1,3.),(0,-.1,0),50)],size=512,ao=.1,light=dict(sky=(.18,.13,.10),sky_e=1.4))
