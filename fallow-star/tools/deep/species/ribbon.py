"""Glass Ribbon, built 2 m long and shown at 15-60 cm: a flat transparent grazer of brine with two rippling fin edges, a violet organ track down the middle, cross strands, hair-fine nerves, a narrow feeling tip and a scraper mouth below."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('ribbon'); b.bone('root',(0,.62,0),(0,.95,0)); b.chain('spine',[(0,.62-.20*i,0) for i in range(9)],'root')
al=b.along('spine')
def w(v): k=ss(.50,.75,v[:,1]); o={a:c*(1-k) for a,c in al(v).items()}; o['root']=k; return o
v=np.linspace(0,1,120)[:,None]; q=np.linspace(-1,1,29)[None]; y=1.0-2.0*v; W=.135*(np.sin(np.clip(v*.95+.03,0,1)*pi)**.55)*(1-.25*v)*(1-.55*np.exp(-((v-.03)/.06)**2))+.006; rip=.030*np.sin(v*46)*np.abs(q)**2.2*np.sin(np.clip(v*1.05,0,1)*pi); P=np.stack(np.broadcast_arrays(q*W,y-.02*q*q,rip+.012*np.sin(v*7)),-1); b.sheet('ribbon',P,(.030*np.exp(-(q/.34)**2)+.0035)*np.sin(np.clip(v*.97+.02,0,1)*pi)**.4,w,1.,np.stack(np.broadcast_arrays(np.abs(q),v),-1))
t=np.linspace(0,1,70); b.tube('organ',np.stack([.010*np.sin(t*21),.86-1.62*t,.002+0*t],1),(.0125*(1+.45*np.sin(t*44)**2)*np.sin(np.clip(t*.94+.03,0,1)*pi)**.5),9,w,1.); b.tube('organ',np.stack([.020*np.sin(t*21+2.4),.82-1.4*t,-.004+0*t],1),.0055*np.sin(np.clip(t*.94+.03,0,1)*pi)**.5+.0006,7,w,1.)
n0=len(b.parts)
for i in range(3): feeler(b,'cil',f'ant{i}_R',[(.012+.012*i,.985-.03*i,.0),(.03+.03*i,1.05-.03*i,.01),(.045+.05*i,1.12-.05*i,-.005)],.0030,.0007,'root',2,5,10,.7)
for i in range(70): y0=.86-.0245*i; k=int((1-y0)/2*119); x=float(W[k,0]); b.spike('cil',(x*.985,y0,float(rip[k,-1]+.012*math.sin(v[k,0]*7))),(x+.020,y0-.012,float(rip[k,-1]+.012*math.sin(v[k,0]*7))),.0011,k=3,n=2,w=w,dens=.4)
mirror_bones(b); b.mirror(n0)
for i in range(9): a=i/9*2*pi; b.spike('organ',(.016*math.cos(a),.885+.020*math.sin(a),-.014),(.008*math.cos(a),.885+.010*math.sin(a),-.030),.0030,k=5,n=3,w='root',dens=.7)
def paint(T):
    P=T.p; s,t=T.s,T.t; med=fbm(P,9,5); fine=fbm(P,40,7,4); c=np.broadcast_to(hx('a9bfd2'),(len(P),3)).copy(); st=np.abs(((t*86+.35*s*np.sin(t*30)+.2*med)%1)-.5)*2; k=np.exp(-((1-st)/.12)**2); q=np.stack([s*4+med*.4,t*46,0*s],1); e1,e2,_=cell(q,1.,11); nv=ss(.045,.0,e2-e1)*ss(.15,.35,s); tract=np.exp(-(s/.17)**2); c=lay(c,'5a2a8c',tract*.85); c=lay(c,'9a4ab8',tract*ss(0,.5,med)*.5); c=lay(c,'eef6ff',k*.5*ss(.1,.3,s)); c=lay(c,'d8c8f0',nv*.55); rim=ss(.90,1.,s); c=lay(c,'e8f4ff',rim*.6); mus=np.exp(-(((t*170)%1-.5)/.2)**2)*ss(.45,.15,s); c=lay(c,'7a5aa8',mus*.3); h=.0009*k+.0005*nv+.0003*fine; ro=np.full(len(h),.10,F); tr=np.clip(.95-.60*tract-.15*k-.2*rim-.1*nv,0,1)
    o=T.is_('organ'); oc=mix(np.broadcast_to(hx('4a1f7a'),c.shape),hx('a04ab0'),np.clip(.5+med,0,1)); oc=lay(oc,'2a0f3a',(.5+.5*np.cos(s*180))*.4); c[o]=oc[o]; tr=np.where(o,.15,tr); ro=np.where(o,.25,ro); l=T.is_('cil'); c[l]=hx('dfeaf6'); tr=np.where(l,.85,tr); return c,h,ro,0*h,tr
run(b,paint,[((.9,1.7,.7),(0,.1,0),44),((-.5,1.5,.35),(0,.7,0),50),((1.6,-.9,.5),(0,-.2,0),44),((0,0,2.6),(0,0,0),45)],size=1536,ao=.08,light=dict(sky=(.06,.10,.12),sky_e=1.6))
