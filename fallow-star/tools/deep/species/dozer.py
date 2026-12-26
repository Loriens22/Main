"""Dozer, 15 m long: one of the hills of the Quilt. A back of moss in patches with toadstools and small flowers on it, a blunt kind head like a tortoise made of loam, eyelids like dead leaves, four feet like tree stumps. It has been asleep on and off since before the Quilt"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('dozer'); rg=np.random.default_rng(21)
b.bone('root',(0,-.6,2.6),(0,1.6,2.6)); b.chain('neck',[(0,3.6,2.3),(0,5.0,2.1),(0,6.2,2.1)],'root'); b.bone('head',(0,6.2,2.1),(0,8.3,1.9),'neck_01'); b.bone('jaw',(0,6.5,1.6),(0,8.2,1.25),'head'); b.chain('tail',[(0,-5.2,1.9),(0,-6.6,1.3),(0,-7.9,.8)],'root')
al=b.along('neck'); at=b.along('tail')
def back(x,y,z): return ell(x,y,z,(0,-.7,1.9),(3.7,5.3,3.1))
def f(x,y,z):
    a=np.abs(x); d=back(x,y,z); d=smax(d,1.25+.10*np.cos(y*1.7)-z,.6); d=smin(d,ell(x,y,z,(0,-.6,1.7),(3.0,4.8,1.05)),.5); d=smin(d,rc(x,y,z,(0,3.2,2.2),(0,5.6,2.1),1.35,1.05),.7); h=ell(x,y,z,(0,6.9,2.15),(1.12,1.62,1.02)); h=smin(h,ell(x,y,z,(0,7.9,1.75),(.92,.85,.68)),.35); h=smin(h,ell(a,y,z,(.72,7.15,2.72),(.36,.50,.28)),.20); h=smax(h,-ell(a,y,z,(1.02,7.30,2.42),(.24,.34,.24)),.08); h=smax(h,-ell(a,y,z,(.30,8.70,2.02),(.10,.16,.08)),.05); my=1.52+.10*np.cos(a*2.2)-.03*(y-7); h=smax(h,-np.maximum(np.maximum(np.abs(z-my)-.045,6.9-y),a-1.6),.05); d=smin(d,h,.45); d=smin(d,rc(x,y,z,(0,-5.0,1.9),(0,-7.6,.85),1.0,.22),.6)
    for yy,s in((2.6,1.),(-3.6,-1.)): d=smin(d,rc(a,y,z,(2.35,yy,1.8),(2.75,yy+.25*s,.62),1.12,.86),.45); d=smin(d,ell(a,y,z,(2.80,yy+.35,.42),(.98,1.05,.42)),.25); 
    return smax(d,.02-z,.1)
def W(v):
    y=v[:,1]; z=v[:,2]; kn=ss(3.3,4.4,y); kh=ss(5.9,6.7,y); o={a:c*kn*(1-kh) for a,c in al(v).items()}; my=1.52+.10*np.cos(np.abs(v[:,0])*2.2)-.03*(y-7); jw=kh*ss(.02,-.05,z-my)*ss(6.4,7.0,y); o['head']=kh-jw; o['jaw']=jw; kt=ss(-4.8,-5.8,y); o.update({a:c*kt for a,c in at(v).items()}); rest=(1-kn)*(1-kt)
    for i,yy in enumerate((2.6,-3.6)):
        for s,S_ in((1,'R'),(-1,'L')):
            k=ss(1.9,1.1,np.hypot(v[:,0]*s-2.6,y-yy-.1)/.95)*ss(2.2,1.3,z)*(v[:,0]*s>0); lo=ss(.95,.45,z); o[f'leg{i}_{S_}_00']=k*(1-lo)*rest; o[f'leg{i}_{S_}_01']=k*lo*rest; rest=rest*(1-k)
    o['root']=rest; return o
for i,yy in enumerate((2.6,-3.6)):
    for s,S_ in((1,'R'),(-1,'L')): b.chain(f'leg{i}_{S_}',[(2.45*s,yy,2.2),(2.72*s,yy+.12,1.05),(2.80*s,yy+.35,.18)],'root')
b.sculpt('skin',lambda x,y,z:f(x,y,z)+.07*noise(x,y,z,1.3,3)-.07*np.abs(noise(x,y,z,2.6,5))*ss(3.6,2.2,z)-.02*np.maximum(noise(x,y,z,7.,7),0),(-4.2,-8.3,-.1),(4.2,9.0,5.4),.125,26000,True,w=W)
top=lambda x,g:(g[:,2]>.35)&(x[:,2]>2.2)&(x[:,1]<4.4)&(x[:,1]>-6)
P,N=scatter(back,(-3.6,-5.6,2.2),(3.6,4.4,5.2),760,rg,top,.03); 
for i,(p,n) in enumerate(zip(P,N)):
    if i<560: # moss cushions: short blades
        [b.spike('blade',p+rg.normal(0,.08,3)*A(1,1,0),p+n*rg.uniform(.16,.40)+rg.normal(0,.12,3),.030,(0,0,0),4,2,'root',.6,.35) for _ in range(2)]
    elif i<640: L=rg.uniform(.25,.7); q=p+n*L*.6+A(0,0,L*.5); b.tube('stalk',path([p-n*.05,p+n*L*.4,q],7),.055*L/.5,7,'root',.6); m_=.24*L/.45; prof=[(0,.55),(.55,.42),(.95,.05),(1.,-.12),(.55,-.06),(0,-.04)]; a=np.linspace(0,2*pi,15)[:-1]; S_=np.array([[(q[0]+m_*max(r,.02)*math.cos(t),q[1]+m_*max(r,.02)*math.sin(t),q[2]+m_*z) for t in a] for r,z in prof]); loft(b,'cap',S_,'root',.9)
    elif i<700: 
        q=p+n*.30; b.tube('stalk',path([p,q],4),.014,4,'root',.4); [petal(b,'petal',q,(math.cos(t),math.sin(t),.5),(0,0,1),.17,.055,.6,.3,'root',rows=6,cols=5,th=.008) for t in np.arange(5)*1.257]
    else: t=rg.uniform(0,6.28); petal(b,'leaf',p,(math.cos(t),math.sin(t),.45),(0,0,1),rg.uniform(.5,1.1),.20,.8,.3,'root',rows=11,cols=7,th=.018,ph=i)
n0=len(b.parts); b.ball('eye',(.99,7.32,2.42),.235,26,18,'head',1.3,ax=(.92,.45,.08))
E_=A(.99,7.32,2.42); ax_=unit(A(.92,.45,.08)); up_=unit(A(0,0,1)-ax_*ax_[2]); sd=np.cross(ax_,up_)
for nm,sg in(('lidu',1),('lidd',-1)): # eyelids: old leaves
    b.bone(f'{nm}_R',E_,E_+ax_*.3,'head'); u=np.linspace(-1.35,1.35,17); v=np.linspace(0,1.45,11); PP=np.array([[E_+.262*(sd*math.sin(a)*math.cos(q*.9)+up_*sg*math.sin(q)*1.0+ax_*math.cos(a)*math.cos(q*.9))*(1+.03*math.sin(a*9)*(1-q)) for a in u] for q in v]); b.sheet('lid',PP,.030,f'{nm}_R',1.1,np.stack(np.broadcast_arrays(np.linspace(0,1,17)[None],np.linspace(1,0,11)[:,None]),-1))
for yy,z0 in((2.6,0),(-3.6,0)): i=0 if yy>0 else 1; [b.spike('claw',(2.80+.85*math.sin(a),yy+.35+.85*math.cos(a),.36),(2.80+1.28*math.sin(a),yy+.35+1.32*math.cos(a),.05),.20,(0,0,.10),8,5,f'leg{i}_R_01',.7,.8) for a in(-.55,-.12,.32,.78)]
for i in range(26): # beard of roots
    q=rg.uniform(0,1); p=A(.20+.85*q,8.35-1.7*q+rg.normal(0,.1),1.28-.10*q); L=rg.uniform(.35,1.1); b.tube('root',path([p,p+A(rg.normal(0,.1),.05,-L*.5),p+A(rg.normal(0,.16),-.05,-L)],7),.032*(1-.75*np.linspace(0,1,7)),5,'jaw',.5)
b.mirror(n0)
for nm in('lidu','lidd'): q=[z for z in b.bones if z[0]==f'{nm}_R'][0]; b.bone(f'{nm}_L',q[1]*[-1,1,1],q[2]*[-1,1,1],'head')
def paint(T):
    P=T.p; med=fbm(P,.55,7); m2=fbm(P,1.8,8); fin=fbm(P,8,9,4); c,h,ro,em,tr=barkpaint(T,'6f5a48','2c221c','a8917a',None,'b8bca0',.34,3,(1,1,1),0,'ffb050',.9); Wr=ridged(P,1.6,15,4); un=ss(.2,-.5,T.n[:,2]); c=lay(c,'b89a82',un*.35); up=ss(-.10,.35,T.n[:,2])*ss(1.5,2.3,P[:,2])*ss(5.2,4.2,P[:,1])+ss(.15,.6,T.n[:,2])*ss(5,6,P[:,1])*.6; d1,d2,ci=cell(P*A(1,1,.3).astype(F),.62,23); pal=np.array([hx(k) for k in('4f8a34','8fae3e','3a7a5a','b8b04a','6a9a78','a8743e')],F); pc=pal[np.clip((ci*6).astype(int),0,5)]; pc=pc*(.62+.55*np.clip(.5+m2+.5*fin,0,1))[:,None]; seam=np.exp(-((d2-d1)/.06)**2); pc=lay(pc,'2a3a1e',seam*.7); k=np.clip(up*1.2,0,1)*T.is_('skin'); c=c+(pc-c)*k[:,None]; h=h*(1-k)+k*(.05*np.abs(fbm(P,7.,21,3))-.05*seam); ro=ro*(1-k)+.93*k; tr=tr*(1-k)+.35*k
    s=T.s; bl=mix(np.broadcast_to(hx('2f5a24'),c.shape),hx('b8d070'),s); L={'blade':(bl,0*h,.9+0*h,0*h,.6+0*h),'stalk':stempaint(T,'efe2c8','b8a888','ffffff',.8,5),'leaf':leafpaint(T,'86b04a','3f6a30','dcf0a0',None,6,.7,4),'petal':petalpaint(T,'fff0a0','ffffff','d8b8ff',None,7,1.5,4),'root':barkpaint(T,'7a624c','382a20','b09a80',None,None,1.,5),'lid':leafpaint(T,'a87844','5a3a20','d8b078','3a2414',7,1.2,6)}
    for n,(c2,h2,r2,e2,t2) in L.items(): m=T.is_(n); c[m]=c2[m]; h=np.where(m,h2,h); ro=np.where(m,r2,ro); em=np.where(m,e2,em); tr=np.where(m,t2,tr)
    m=T.is_('cap'); d1,_,ci=cell(P,3.2,27); cc=mix(np.broadcast_to(hx('b8321e'),c.shape),hx('e8743a'),np.clip(.5+m2,0,1)); cc=lay(cc,'fff4dc',ss(.30,.22,d1)*ss(.0,.3,T.n[:,2])); cc=lay(cc,'f0dcc0',ss(.0,-.3,T.n[:,2])); c[m]=cc[m]; ro=np.where(m,.35,ro); tr=np.where(m,.5,tr); em=np.where(m,.08,em); c,h,ro=clawpaint(T,'claw',c,h,ro,'5a4a38','2a2018'); c,h,ro=eyepaint(T,c,h,ro,'eye',iris='c88a3a',pupil=.13); return c,h,ro,em,tr
run(b,paint,[((13,17,7.5),(0,.4,2.0),42),((3.6,15.4,3.2),(0,6.4,2.1),40),((-13,-15,10),(0,.2,2.2),42)],size=2048,ao=1.6,light=dict(sky=(.18,.18,.17),sky_e=1.5))
