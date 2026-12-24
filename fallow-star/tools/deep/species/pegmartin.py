"""Peg Martin, 6.6 units long (13 m): a dolly peg that took to the air. Turned limewood with a round knob of a head on which somebody, once, drew a face in ink; two prongs that sit astride the line and steer like a swallow's fork in flight; two wings that are single wood shavings, kept rolled up when not wanted."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('pegmartin'); A=lambda *p:np.array(p,float)
Rb=[(3.42,.02),(3.34,.30),(3.10,.52),(2.78,.60),(2.46,.52),(2.26,.33),(2.14,.29),(2.02,.36),(1.86,.52),(1.60,.60),(1.0,.61),(.2,.60),(-.8,.58),(-2.0,.55),(-2.9,.50),(-3.25,.30),(-3.32,.02)]
def f(x,y,z):
    a=np.abs(x); r=curve(Rb,y,1); d=(np.sqrt(x*x+z*z)-r)*.80; d=smax(d,y-3.42,.02); d=smax(d,-3.32-y,.05); hw=np.interp(y,[-3.4,-3.0,-1.2,.35,.75,.95],[.30,.22,.17,.150,.13,.05]); slot=smax(np.maximum(a-hw,y-.90),-(1.05-np.abs(z))*0-9,.01); d=smax(d,-slot,.035)
    for yy,k in((1.96,.020),(1.42,.012),(1.30,.012)): d=d+k*np.exp(-((y-yy)/.028)**2)
    d=smin(d,ell(x,y,z,(0,3.02,.50),(.10,.115,.15))*.9,.03) # a peck of a nose, pushed on
    return d+.006*noise(x*3,y*.5,z*3,3.2,3)
b.bone('root',(0,1.1,0),(0,1.9,0)); b.bone('head',(0,2.12,0),(0,3.4,0),'root'); b.bone('prong_R',(.36,.9,0),(.36,-3.3,0),'root'); b.bone('prong_L',(-.36,.9,0),(-.36,-3.3,0),'root')
def w(v): y=v[:,1]; h=ss(2.08,2.20,y); p=ss(1.15,.35,y); r=v[:,0]>0; return {'root':np.clip(1-h-p,0,1),'head':h,'prong_R':p*r,'prong_L':p*~r}
b.sculpt('wood',f,(-.72,-3.45,-.75),(.72,3.55,.75),.0245,17000,False,w=w,dens=1.15)
b.ball('spit',(0,2.02,0),.20,14,8,'root',.5)
n0=len(b.parts); NB=7; L=5.4; v=np.linspace(0,1,86)[:,None]; u=np.linspace(0,1,17)[None]; r_=np.random.default_rng(5)
span=.50+L*v; ch=(.62+.70*np.sin(np.clip(v*1.25,0,1)*pi*.5)-.55*v**2.2)*(1-.55*v**7); e1=.035*np.sin(v*37)+.022*np.sin(v*83+1); e2=.055*np.sin(v*29+2)+.030*np.sin(v*71)+.05*np.maximum(0,np.sin(v*13))**6; y=1.55-.55*v**1.6-ch*(u-.30)+e1*(1-u)-e2*u; z=.16+.05*np.sin(v*pi)*1+.07*np.sin(u*pi)*(1-.4*v)+.014*np.sin(v*160)*(.3+.7*u)+.05*v*np.sin(u*6+v*9); P=np.stack([span*np.ones_like(u),y,z*np.ones_like(u)],-1)
b.chain('wing_R',[tuple(A(.44+(L+.02)*k/NB,1.42-.5*(k/NB)**1.6,.17)) for k in range(NB+1)],'root'); b.sheet('shave',P,.022*(1-.5*v)*np.ones_like(u),b.along('wing_R'),1.15,np.stack(np.broadcast_arrays(u,v),-1))
for i in range(5): # stubs of shaving behind the shoulder
    c=A(.40,1.05-.22*i,.30-.03*i); K=[c]; 
    for k in range(1,16): a=k*.55; rr=.17*(1-k/19); K.append(c+A(.16+.26*k/16+.0*i,-.10*k/16,.06)+A(rr*math.sin(a),0,rr*(1-math.cos(a)))*1.)
    Q=path(K,40); n=np.linspace(-1,1,5)[None]; P2=Q[:,None]+np.array([0,1.,0])[None,None]*(n[...,None]*(.085+.02*i%.05)); b.sheet('curl',P2,.013,'root',.7)
mirror_bones(b); b.mirror(n0)
def paint(T):
    P=T.p; s,t=T.s,T.t; x,y,z=T.x,T.y,T.z; big=fbm(P,.8,3); med=fbm(P,3,5); fine=fbm(P,13,7,4); g=fbm(np.stack([x*5.5+.6*big,y*.35,z*5.5],1),1.,11,4); rg_=np.abs(np.sin((g*4.2+np.hypot(x+.3,z-.2)*2.6)*pi)); gr=ridged(np.stack([x*21,y*1.1,z*21],1),1.,13,3); c=mix(np.broadcast_to(hx('c9a878'),(len(P),3)),hx('e6cfa2'),np.clip(.45+.6*med+.35*rg_,0,1)); c=lay(c,'9a7348',(1-rg_)**3*.45); c=lay(c,'8a6a48',ss(.75,.95,gr)*.35); h=.006*rg_+.004*gr+.0015*fine; ro=.52+.12*fine
    c=lay(c,'8d8577',ss(.1,.7,fbm(P,.9,17)+.3*fine)*.5); c=lay(c,'6a5a48',ss(-2.4,-3.3,y)*.5); c=lay(c,'5d4a36',ss(.20,.12,np.abs(x))*(y<.9)*T.is_('wood')*.45); pol=ss(.4,.75,np.hypot(x,z))*0; ro=ro-.14*ss(2.3,2.8,y)+pol
    kn=np.hypot((y+.9)/.26,(np.arctan2(x,z)-2.2)/.33); c=lay(c,'5b3a20',ss(1.1,.5,kn)*.85); h=h+.012*np.sin(kn*9)*ss(1.6,.8,kn)
    # the face: ink, by a child
    hd=T.is_('wood')&(y>2.3)&(z>0); ink=np.zeros(len(P),F); jt=.012*fbm(P,9,23)
    for sx in(-1,1): d=np.hypot(x-sx*.225-.015*sx,(y-3.00)*1.); ink=np.maximum(ink,ss(.066,.050,d+jt)); d2=np.abs(np.hypot(x-sx*.24,y-3.00-.0)-.125); ink=np.maximum(ink,ss(.016,.009,d2+jt)*.85*(y>2.99+.02*sx)); ch_=np.hypot(x-sx*.36,y-2.74); c=lay(c,'c8674f',ss(.135,.05,ch_+jt*2)*.55*hd)
    ms=np.abs(np.hypot(x,(y-2.92))-.26); ink=np.maximum(ink,ss(.018,.010,ms+jt)*(y<2.76)*(np.abs(x)<.19)); c=lay(c,'1c1a2a',ink*hd*.92); ro=np.where(hd,ro-.1*ink,ro)
    k=T.is_('shave')|T.is_('curl'); G=fbm(np.stack([P[:,1]*3.2+.3*big,P[:,0]*.35,0*x],1),1.,31,4); rr=np.abs(np.sin((G*3.4+P[:,1]*1.7)*pi)); sc=mix(np.broadcast_to(hx('d8b87f'),c.shape),hx('f3e2b8'),np.clip(.35+.55*rr+.3*fine,0,1)); sc=lay(sc,'a8783f',(1-rr)**3*.5); br=np.abs(((P[:,0]*7.+.4*med)%1)-.5)*2; sc=lay(sc,'fff2d2',ss(.8,1.,br)*.35); sc=lay(sc,'8a5c30',ss(.90,1.,s)*.35+ss(.95,1.,t)*.4); c[k]=sc[k]; h=np.where(k,.004*rr+.003*br,h); ro=np.where(k,.58,ro); tr=np.where(k,.86,.08); q=T.is_('spit'); c[q]=hx('6a5238'); return c,h,np.clip(ro,.2,1),None,tr
run(b,paint,[((9,11,6),(0,.6,0),42),((1.4,6.2,4.4),(0,2.4,.1),50),((7.5,-5.5,4.5),(1.2,.5,0),46),((-.3,.6,16),(0,.3,0),40)],ao=.9,angle=66,size=1024,light=dict(sky=(.62,.58,.50),sky_e=.9))
