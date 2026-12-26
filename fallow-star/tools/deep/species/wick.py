"""Wick, 3 m long: a slug that has moved into a tulip. The house is five closed petals with a lamp in it; the light comes through them. Two eyes on stalks, two short feelers, a frill round the foot"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('wick'); rg=np.random.default_rng(5); H=[(0,-1.55,.10),(0,-1.0,.16),(0,-.4,.20),(0,.2,.22),(0,.75,.26),(0,1.15,.42)]
b.bone('root',(0,-.25,.35),(0,.05,.35)); b.chain('foot',[H[2],H[1],H[0]],'root'); b.chain('neck',[(0,.2,.24),(0,.70,.32),(0,1.12,.52)],'root'); b.bone('head',(0,1.12,.52),(0,1.45,.58),'neck_01')
def f(x,y,z):
    t=np.clip((y+1.65)/2.75,0,1); w=.36*np.maximum(np.sin(np.clip(t*.94+.02,0,1)**.62*pi),0)**.65+.02; hgt=.30*np.maximum(np.sin(np.clip(t+.02,0,1)**.8*pi),0)**.6+.05; d=(np.sqrt((x/np.maximum(w,.02))**2+(np.maximum(z,0)/np.maximum(hgt,.02))**2)-1)*np.minimum(w,hgt)*.8; d=np.maximum(d,np.maximum(-1.65-y,y-1.10)); d=smin(d,rc(x,y,z,(0,.65,.26),(0,1.14,.54),.24,.19),.16); d=smin(d,ell(x,y,z,(0,1.30,.56),(.19,.26,.18)),.10); sk=np.abs(x)-(w*1.18+.035*np.sin(y*13+.6)); d=smin(d,np.maximum(np.maximum(sk,z-.075),np.maximum(-1.72-y,y-.95)),.06); d=smax(d,.012-z,.02); d=smax(d,-(ell(x,y,z,(0,1.56,.47),(.10,.05,.02))),.02); return d
wn,wf=b.along('neck'),b.along('foot')
def W(v): y=v[:,1]; k=ss(-.45,.25,y); hd=ss(1.02,1.22,y); o={a:c*k*(1-hd)*ss(.0,.45,y) for a,c in wn(v).items()}; o['root']=np.clip(1-ss(.0,.45,y)-ss(-.35,-.75,y),0,1); o['head']=hd; o.update({a:c*ss(-.35,-.75,y) for a,c in wf(v).items()}); return o
b.sculpt('skin',lambda x,y,z:f(x,y,z)+.007*noise(x,y,z,9.,3)-.006*np.maximum(noise(x,y,z,24.,5),0),(-.60,-1.80,-.01),(.60,1.62,.82),.021,16000,True,w=W)
P,N=scatter(f,(-.45,-1.4,.12),(.45,1.0,.6),150,rg,lambda x,g:g[:,2]>.15); tufts(b,'frond',P,N,.055,.013,lambda p:'neck_00' if p[1]>.3 else 'root' if p[1]>-.4 else 'foot_00',rg,5,3,.5,-.1,.35)
n0=len(b.parts); K=[(.10,1.32,.68),(.17,1.42,.90),(.21,1.50,1.10),(.22,1.55,1.27)]; b.chain('eyes_R',K,'head'); Q=path(K,26); t=np.linspace(0,1,26); b.tube('stalk',Q,.042*(1-.45*t)+.012*np.exp(-((t-.97)/.05)**2),10,b.along('eyes_R'),1.2); b.ball('eye',(.222,1.565,1.315),.062,22,14,'eyes_R_02',1.5,ax=(.25,.9,.25))
for i in range(5): a=i*2*pi/5; petal(b,'collar',(.222+.03*math.cos(a),1.55+.03*math.sin(a),1.255),(math.cos(a),math.sin(a),.55),(0,0,1),.15,.045,.9,.3,'eyes_R_02',rows=9,cols=7,th=.006,dens=1.2)
K=[(.09,1.50,.50),(.15,1.62,.46),(.20,1.70,.36),(.21,1.72,.24)]; b.chain('feel_R',K,'head'); Q=path(K,16); t=np.linspace(0,1,16); b.tube('stalk',Q,.026*(1-.6*t)+.012*np.exp(-((t-1)/.08)**2),8,b.along('feel_R')); mirror_bones(b); b.mirror(n0)
# the house: a stem of moss on the back, sepals, five petals round a lamp
Z=.42; c=A(0,-.42,Z); b.bone('house',c,c+A(0,0,.4),'root'); b.sculpt('moss',lambda x,y,z:ell(x,y+.42,z-.42,(0,0,0),(.42,.52,.17))+.035*noise(x,y,z,8.,9)+.02*noise(x,y,z,21.,4),(-.6,-1.1,.2),(.6,.25,.72),.026,4500,False,w='house')
b.ball('lamp',(0,-.42,1.28),.26,22,16,'house',.9,sq=(1,1,1.6),ax=(0,0,1))
for i in range(5):
    a=i*2*pi/5+.3; o=A(math.cos(a),math.sin(a),0); r=c+o*.20+A(0,0,.06); petal(b,'petal',r,o*.85+A(0,0,1),o,2.05,.56,1.42,-.42,name=f'petal{i}',parent='house',nb=4,rows=30,cols=21,shape=lambda v:(np.sin(np.clip(v*.90+.10,0,1)**.70*pi)**.72)*(1-.25*v),wav=.016,wn=4,ph=i*1.7,th=.030,dens=1.25)
    a+=pi/5; o=A(math.cos(a),math.sin(a),0); petal(b,'collar',c+o*.26,o*1.2+A(0,0,.7),o*.3+A(0,0,1),.72,.17,.95,.35,'house',rows=14,cols=11,th=.022,ph=i,dens=1.1)
def paint(T):
    P=T.p; big=fbm(P,1.7,5); med=fbm(P,6,7); fin=fbm(P,30,9,3); W_=ridged(P,8,11,4); d1,_,ci=cell(P,17,13); y=P[:,1]; c=mix(np.broadcast_to(hx('6d7f52'),(len(P),3)),hx('c9cf9a'),np.clip(.42+.8*med,0,1)); c=lay(c,'3b4a36',ss(.5,.2,W_)*.55); c=lay(c,'e8e6c4',ss(.36,.16,d1)*.6); st=np.abs(np.abs(P[:,0])-.13-.03*med); c=lay(c,'7a4a5a',np.exp(-(st/.035)**2)*ss(.1,.25,P[:,2])*.75); c=lay(c,'f0d9c0',ss(.10,.03,P[:,2])*.7); h=.006*W_+.004*ss(.4,.1,d1)+.0012*fin; ro=.26-.08*W_+.05*fin; tr=.55+.2*ss(.12,.02,P[:,2]); em=0*h
    for n,(q) in {'petal':petalpaint(T,'f6dca0','ee9a4e','d8506a','a83050',24,1.,3,.30,None,'f4c8b0'),'collar':leafpaint(T,'86a85a','3d5a34','c8dc98',None,7,1.4,4),'stalk':stempaint(T,'a8b880','5e7048','e8ecc4',2.,5,14),'frond':leafpaint(T,'c0d08a','6a8050','e6eebc',None,3,3.,6)}.items():
        c2,h2,r2,e2,t2=q; m=T.is_(n); c[m]=c2[m]; h=np.where(m,h2,h); ro=np.where(m,r2-.08,ro); em=np.where(m,e2,em); tr=np.where(m,t2,tr)
    m=T.is_('moss'); mc=mix(np.broadcast_to(hx('24401e'),c.shape),hx('8cae4a'),np.clip(.5+.9*med+.5*fin,0,1)); c[m]=mc[m]; h=np.where(m,.010*np.abs(fbm(P,40,21,2)),h); ro=np.where(m,.9,ro); tr=np.where(m,.3,tr); m=T.is_('lamp'); c[m]=hx('ffe2a0'); em=np.where(m,.8,em); tr=np.where(m,.8,tr); c,h,ro=eyepaint(T,c,h,ro,'eye',iris='d8a040',pupil=.17); return c,h,ro,em,tr
run(b,paint,[((3.6,2.9,1.9),(0,-.05,.95),44),((.9,3.6,1.2),(0,.6,.8),40),((3.2,-3.6,2.6),(0,-.3,1.0),42)],size=2048,ao=.6,light=dict(sky=(.16,.16,.20),sky_e=1.4))
