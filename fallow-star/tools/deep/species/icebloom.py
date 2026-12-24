"""Crimson Icebloom: a rosette 1 m across (shown at .3-2 m) of thin wet lamellae in ruby, magenta and violet that grow out of a dark gel cushion on ice. Three rings of leaves, each a curled sheet with forked veins, frost on the rims, beads of water."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('icebloom'); rg=np.random.default_rng(6); b.bone('root',(0,0,0),(0,0,.08)); CEN=[(0,0,1.),(.36,.12,.62),(-.26,.30,.55),(-.12,-.38,.60),(.24,-.28,.42)]
def f(x,y,z):
    d=9
    for cx,cy,s_ in CEN: d=smin(d,ell(x,y,z,(cx,cy,-.01),(.23*s_+.05,.23*s_+.05,.085*s_+.02)),.08)
    return d-.016*np.maximum(noise(x,y,z,15.,2),0)-.008*noise(x,y,z,36.,3)
b.sculpt('gel',f,(-.75,-.75,-.06),(.75,.75,.16),.012,9000,w='root')
n=0
for ci,(cx,cy,s_) in enumerate(CEN):
    for ring,(k,L,W,tilt,z0) in enumerate([(5,.17,.105,1.15,.075),(8,.27,.135,.78,.055),(11,.36,.150,.36,.03)] if s_>.5 else [(5,.18,.11,1.05,.07),(8,.30,.14,.50,.04)]):
        nm=f'r{ci}{ring}'; 
        for sec in range(3): a=sec*2*pi/3; b.bone(f'{nm}_{sec}',(cx+.03*s_*math.cos(a),cy+.03*s_*math.sin(a),z0*s_),(cx+L*s_*math.cos(a)*.8,cy+L*s_*math.sin(a)*.8,(z0+L*math.sin(tilt)*.7)*s_),'root')
        for i in range(k):
            a=2*pi*(i+.5*(ring%2)+rg.uniform(-.18,.18))/k; l=L*s_*rg.uniform(.82,1.15); w=W*s_*rg.uniform(.85,1.15); t=np.linspace(0,1,17)[:,None]; q=np.linspace(-1,1,13)[None]; th=tilt*rg.uniform(.85,1.15); cur=rg.uniform(.7,1.3); r=l*(t*math.cos(th)+.30*t**2.2*cur); z=l*(t*math.sin(th)-.42*t**2.6*cur*(1.1-tilt*.4)); ww=w*np.sin(np.clip(t*.84+.10,0,1)*pi)**.75*(1+.07*np.sin(t*31+i)*(np.abs(q)>.9)); ruf=.022*s_*np.sin(t*17+q*3+i*2)*np.abs(q)**2*t+.18*ww*(q*q-.3)*(1-.5*t); er=np.array([math.cos(a),math.sin(a),0]); et=np.array([-math.sin(a),math.cos(a),0]); tw=rg.uniform(-.35,.35); P=np.array([cx,cy,z0*s_])+er*(.03*s_+r)[...,None]+et*(q*ww*np.cos(tw*t))[...,None]+np.array([0,0,1.])*(z+ruf+q*ww*np.sin(tw*t))[...,None]; b.sheet('leaf',P,.0045*(1-.75*t)*(1-.5*np.abs(q)**3),f'{nm}_{int(a/(2*pi)*3)%3}',1.2,np.stack([np.abs(q)*np.ones_like(t),t*np.ones_like(q)],-1))
            if rg.uniform()<.5: j=rg.integers(6,15); m=rg.integers(3,10); b.ball('bead',P[j,m]+[0,0,.004],rg.uniform(.004,.0085),9,6,f'{nm}_{int(a/(2*pi)*3)%3}',.7)
    for i in range(int(16*s_)): a=rg.uniform(0,6.28); r=.05*s_*rg.uniform(.1,1); p=np.array([cx+r*math.cos(a),cy+r*math.sin(a),.07*s_]); e=p+np.array([math.cos(a)*.04,math.sin(a)*.04,rg.uniform(.05,.11)])*s_; b.tube('stam',path([p,(p+e)/2+[0,0,.01],e],7),np.array([1,.9,.8,.7,.8,1.7,1.2])*.0032*s_,6,f'r{ci}0_{i%3}',.8)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,3,3); med=fbm(P,11,5); fine=fbm(P,46,7,4); c=np.broadcast_to(hx('3a0a18'),(len(P),3)).copy(); d1,d2,_=cell(P,60,3); bub=np.clip(1-(d1/.6)**2,0,1); c=lay(c,'7a1428',bub*.6); c=lay(c,'d8c0c8',ss(.3,.7,med+.4*fine)*ss(.0,.6,T.n[:,2])*.30); h=.0025*bub+.001*fine; ro=np.full(len(h),.16,F); tr=np.full(len(h),.35,F)
    lf=T.is_('leaf'); v1=np.abs(((s*2.2+t*3.4+.12*med)%1)-.5)*2; vk=np.exp(-((1-v1)/.10)**2)*ss(.95,.5,s); mid=np.exp(-(s/.045)**2)*ss(1.,.5,t); e1,e2,_=cell(np.stack([s*6+med*.3,t*13,big],1),1.,11); nt=ss(.07,.0,e2-e1); k=np.clip(np.maximum(np.maximum(mid,vk*.7),nt*.42),0,1); lc=mix(np.broadcast_to(hx('5c0a1e'),c.shape),hx('9c1840'),ss(.2,.9,t+.3*med)); lc=lay(lc,'55207a',ss(.0,.6,big+.5*med)*.55); lc=lay(lc,'d8405c',ss(.6,1.,t)*.35); lc=lay(lc,'30040f',k*.8); edge=np.maximum(ss(.80,1.,s),ss(.90,1.,t)); fr=ss(.45,.95,edge*.8+.6*fine+.3*med)*ss(.55,.9,edge); lc=lay(lc,'f4e4ea',fr*.75); c[lf]=lc[lf]; h=np.where(lf,-.0014*k+.0009*fr*fbm(P,120,13,2)+.0004*fine,h); ro=np.where(lf,.13+.45*fr,ro); tr=np.where(lf,np.clip(.86-.45*k-.4*fr,0,1),tr); q=T.is_('bead'); c[q]=hx('e8d8e0'); ro=np.where(q,.03,ro); tr=np.where(q,.95,tr); h=np.where(q,0,h); q=T.is_('stam'); sc=mix(np.broadcast_to(hx('8a1834'),c.shape),hx('f0b84a'),ss(.72,.92,s)); c[q]=sc[q]; ro=np.where(q,.25,ro); tr=np.where(q,.5,tr); return c,h,ro,None,tr
run(b,paint,[((.9,1.1,.62),(0,0,.09),42),((.5,.55,.22),(0,.02,.12),45),((-1.2,.5,.35),(0,0,.1),45),((0,.05,2.0),(0,0,0),45)],size=1536,ao=.12,light=dict(sky=(.30,.36,.42),sky_e=1.2))
