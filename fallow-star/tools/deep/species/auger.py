"""Auger, 7 m here and shown at 14 to 30: lives in the floor with its head up. A wood screw of an animal: six plates of horn wound to a point, that turn, that open like a flower with teeth on every edge, and a ringed body with a thread cut round it and rows of short stiff hooks. +Z is up and out of the ground."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('auger'); A=lambda *p:np.array(p,float); NP=6; R0=.80; ZH=2.30; ZT=4.55; TW=2.6
b.bone('root',(0,0,-2.5),(0,0,-2.0)); b.chain('body',[(0,0,-2.5),(0,0,-1.7),(0,0,-.9),(0,0,-.1),(0,0,.7),(0,0,1.5),(0,0,2.1)],'root'); b.bone('spin',(0,0,2.1),(0,0,2.6),'body_05'); bw=b.along('body'); rg=np.random.default_rng(6)
def full(x,y,z):
    q=np.sqrt(x*x+y*y); a=np.arctan2(y,x); v=np.clip((z+2.5)/4.7,0,1); r=.60+.20*ss(0,.8,v)+.05*ss(.86,1.,v); ring=np.abs(((z/.31+.04*np.sin(a*3))%1)-.5)*2; r=r-.050*(1-ring)**3+.018*np.sin(a*16)*ring; th=((a/(2*pi)-z/.92)%1); th=np.minimum(th,1-th); r=r+.085*np.exp(-(th/.055)**2) # one thread, wound round
    d=(q-r)*.80; d=smax(d,z-2.24,.08); d=smax(d,-2.75-z,.05); d=smax(d,-(np.sqrt((q/.60)**2+((z-2.35)/1.5)**2)-1)*.55,.05); return d
def ws(v): o={a:c for a,c in bw(v).items()}; k=ss(2.0,2.24,v[:,2]); o={a:c*(1-k) for a,c in o.items()}; o['spin']=k; return o
b.sculpt('skin',lambda x,y,z:full(x,y,z)+.010*noise(x,y,z,4.,3)+.006*np.abs(noise(x,y,z,12.,4)),(-1.0,-1.0,-2.85),(1.0,1.0,2.4),.026,30000,False,w=ws)
def prof(v): return R0*(1-v)**.72*(1+.10*np.sin(v*pi))+.012 # shape of the closed point
for k in range(NP):
    a0=2*pi*k/NP; nm=f'petal{k}'; tw=lambda v:TW*v**1.15; C=[A(prof(v)*math.cos(a0+tw(v)*.0),prof(v)*math.sin(a0+tw(v)*.0),ZH+(ZT-ZH)*v) for v in(0,.36,.70)]; b.chain(nm,C,'spin'); al=b.along(nm); n_,m_=40,17; v=np.linspace(0,1,n_)[:,None]; u=np.linspace(0,1,m_)[None]; an=a0-.02+tw(v)+u*(2*pi/NP*1.22); r=prof(v)*(1+.0*u)+.10*prof(v)*(1-u)**2.4+.035*np.sin(u*pi)*prof(v)/R0-.07*prof(v)*u; P=np.stack(np.broadcast_arrays(r*np.cos(an),r*np.sin(an),ZH+(ZT-ZH)*v-.05*u*(1-v)),-1); # each plate laps the next, like a screw that has come unglued
    b.sheet('horn',P,(.070*(1-.55*v)*(1-.5*u))*np.ones((n_,m_)),al,1.15,np.stack(np.broadcast_arrays(u,v),-1))
    for i in range(20):
        q=.04+.046*i; vv=q; an_=a0-.02+tw(vv); r_=prof(vv)*1.08; p=A(r_*math.cos(an_),r_*math.sin(an_),ZH+(ZT-ZH)*vv); tan=A(-math.sin(an_),math.cos(an_),0); l=.20*(1.05-.75*q); b.spike('tooth',p+tan*.03,p-tan*l*.75+A(math.cos(an_),math.sin(an_),0)*l*.25+A(0,0,l*.45),.042*(1.05-.6*q),A(0,0,.03),7,5,al,.8,.8,flat=.6)
        an_=a0-.02+tw(vv)+2*pi/NP*1.18; r_=prof(vv)*.93; p=A(r_*math.cos(an_),r_*math.sin(an_),ZH+(ZT-ZH)*vv); i_=-A(math.cos(an_),math.sin(an_),0); b.spike('tooth',p,p+i_*l*.8+A(0,0,-l*.3),.034*(1.05-.6*q),k=6,n=4,w=al,power=.8,dens=.7)
# down the throat: rings of teeth that all lean the same way
n_,m_=26,48; v=np.linspace(0,1,n_)[:,None]; an=np.linspace(0,2*pi,m_)[None]; r=.60*(1-.62*v**1.3)+.030*np.sin(v*34); b.sheet('gum',np.stack(np.broadcast_arrays(r*np.cos(an),r*np.sin(an),2.30-2.2*v),-1),.03*np.ones((n_,m_)),lambda v_:ws(v_),.9,np.stack(np.broadcast_arrays(an/(2*pi),v),-1))
for j in range(5):
    v_=.10+.17*j; r_=.60*(1-.62*v_**1.3)-.01; n=22-2*j
    for i in range(n): a=2*pi*(i+.5*(j%2))/n; p=A(r_*math.cos(a),r_*math.sin(a),2.30-2.2*v_); l=.19-.018*j; b.spike('tooth',p,p-A(math.cos(a),math.sin(a),0)*l*.8+A(-math.sin(a),math.cos(a),0)*l*.35-A(0,0,l*.6),.030,k=6,n=4,w=ws,power=.85,dens=.7)
for i in range(300): # hooks along the thread, for turning in the ground
    q=i/300; z=-2.5+4.55*q; a=2*pi*(z/.92); v=(z+2.5)/4.7; r=.60+.20*ss(0,.8,v)+.075; p=A(r*math.cos(a),r*math.sin(a),z); o=A(math.cos(a),math.sin(a),0); t=A(-math.sin(a),math.cos(a),.12); b.spike('hook',p-o*.04,p+o*.085+t*.10*(1+.2*math.sin(i*2.1)),.026,k=5,n=3,w=ws,power=.8,dens=.6)
for i in range(18): a=2*pi*i/18; o=A(math.cos(a),math.sin(a),0); K=[o*.80+A(0,0,2.10),o*1.10+A(0,0,2.22),o*1.42+A(0,0,2.02),o*(1.62+.12*(i%2))+A(0,0,1.80)]; feeler(b,'hook',f'whisk{i%18}',K,.030,.006,'body_05',2,6,14,.6,6)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,1.2,3); med=fbm(P,5,5); fine=fbm(P,20,7,4); mic=fbm(P,55,9,2); wr=ridged(P*A(1,1,2.6).astype(F),5,11,5); d1,d2,ci=cell(P,9,13); c=mix(np.broadcast_to(hx('6a4a3c'),(len(P),3)),hx('a8806a'),np.clip(.45+.8*med,0,1)); c=lay(c,'3a211c',ss(.55,.15,wr)*.65); c=lay(c,'d0ae94',ss(.72,.98,wr)*.45); c=lay(c,'8f4a3a',ss(.1,.6,big+.3*fine)*.5); a=np.arctan2(P[:,1],P[:,0]); th=((a/(2*pi)-P[:,2]/.92)%1); th=np.minimum(th,1-th); c=lay(c,'d9c09a',np.exp(-(th/.035)**2)*.55); c=lay(c,'2a1814',ss(.0,-2.4,P[:,2])*.35); h=.0095*wr+.0035*ss(.05,.3,d2-d1)+.0018*fine; ro=.34+.14*fine; tr=.35+0*h
    k=T.is_('horn'); lam=np.abs(((s*13+.35*med+t*2)%1)-.5)*2; gr=ridged(np.stack([s*8,t*2.2,big],1),1.,21,4); hc=mix(np.broadcast_to(hx('3a2f28'),c.shape),hx('9a8464'),np.clip(.35+.9*gr*ss(1.,.2,s)+.3*med,0,1)); hc=lay(hc,'e6d8b8',ss(.16,.0,s)*.75+ss(.80,1.,t)*.7); hc=lay(hc,'1a1411',ss(.25,.0,lam)*.55); hc=lay(hc,'8f8a86',ss(.45,.9,fbm(P*A(1,1,1).astype(F),7,23)+.5*ss(.5,1.,t))*.5); hc=lay(hc,'7a3a22',ss(.2,.7,fbm(P,3,25)+.3*fine)*.35); c[k]=hc[k]; h=np.where(k,.0050*lam+.0050*gr+.0012*fine+.0006*mic,h); ro=np.where(k,.20+.25*ss(.25,.0,lam)+.12*fine,ro); tr=np.where(k,.12,tr)
    g=T.is_('gum'); gc=mix(np.broadcast_to(hx('b04a3c'),c.shape),hx('5a1612'),ss(.0,.8,t)); gc=lay(gc,'e09a80',ss(.7,.98,ridged(P,7,31,3))*.4); c[g]=gc[g]; h=np.where(g,.006*ridged(P,7,31,3),h); ro=np.where(g,.10,ro); tr=np.where(g,.6,tr); e=T.is_('tooth'); c[e]=mix(np.broadcast_to(hx('5a4028'),c.shape),hx('efe4c8'),ss(.0,.5,s))[e]; ro=np.where(e,.16,ro); q=T.is_('hook'); c[q]=mix(np.broadcast_to(hx('4a3226'),c.shape),hx('1a1210'),s)[q]; ro=np.where(q,.3,ro); return c,h,ro,None,tr
run(b,paint,[((6.5,7.5,4.8),(0,0,1.1),40),((2.2,2.6,4.6),(0,0,3.3),42),((.9,1.3,7.2),(0,0,2.5),44),((2.4,-1.6,.9),(0,0,.5),42)],ao=.5,light=dict(sky=(.14,.11,.09),sky_e=1.4))
