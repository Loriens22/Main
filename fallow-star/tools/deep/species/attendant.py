"""Attendant, 2.2 m: one of the staff of the Bathhouse. A bell of soft pink skin with a frilled hem it glides on, four thin arms with a brush of anthers at the end of each, a small smooth head with two dark eyes set wide, and a folded leaf laid over it like a towel"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('attendant'); rg=np.random.default_rng(12); H=1.28
b.bone('root',(0,0,H),(0,0,H+.25)); b.bone('head',(0,0,H+.42),(0,.05,H+.78),'root')
def f(x,y,z):
    z=z-H; d=ell(x,y,z,(0,0,.06),(.30,.27,.34)); d=smin(d,rc(x,y,z,(0,0,.30),(0,.01,.50),.125,.11),.09); d=smin(d,ell(x,y,z,(0,.035,.70),(.225,.215,.185)),.07); a=np.abs(x); d=smin(d,ell(a,y,z,(.145,.17,.70),(.07,.06,.07)),.04); d=smax(d,-ell(a,y,z,(.150,.245,.705),(.050,.040,.055)),.015); my=.605-.9*x*x*0+1.2*x*x; return smax(d,-(np.maximum(np.abs(z-my)-.006,np.maximum(a-.05,.12-y))),.010)
b.sculpt('skin',lambda x,y,z:f(x,y,z)+.0022*noise(x,y,z,12.,3),(-.36,-.34,H-.32),(.36,.34,H+.95),.0125,11000,True,w=lambda v:{'root':1-ss(H+.38,H+.50,v[:,2]),'head':ss(H+.38,H+.50,v[:,2])})
drape(b,'skin','skirt','root',H+.02,.03,.285,.62,ng=8,nb=5,pleats=13,deep=.13,seed=4,th=.022,rows=44,cols=161,fall=1.5,hem=.05,dens=1.1)
drape(b,'frill','frill','root',H-.02,.42,.30,.55,ng=6,nb=3,pleats=17,deep=.17,seed=7,th=.012,rows=24,cols=161,fall=1.2,hem=.07)
for i in range(9): a=i*.698; petal(b,'collar',(.12*math.cos(a),.115*math.sin(a),H+.40),(math.cos(a),math.sin(a),.25),(0,0,1),.26,.075,.9,.4,'root',rows=12,cols=9,th=.008,ph=i,wav=.03)
# the towel
Q=np.linspace(-1,1,33); V_=np.linspace(-1,1,15); P=np.array([[(.245*math.sin(q*1.75)*(1+.06*abs(q)**3),.05+v*.155*(1-.12*abs(q)),H+.70+(.212*math.cos(q*1.75) if abs(q)<.9 else .212*math.cos(.9*1.75)-(abs(q)-.9)*1.5)+.012*math.sin(v*8+q*6)) for v in V_] for q in Q]); b.sheet('towel',P,.020,'head',1.3,np.stack(np.broadcast_arrays(((V_+1)/2)[None],((Q+1)/2)[:,None]),-1))
n0=len(b.parts); b.ball('eye',(.150,.212,H+.705),.047,24,16,'head',1.7,ax=(.45,1,.05))
for i,(z,dx,dy,dz) in enumerate([(.24,.50,.40,.10),(.06,.52,.22,-.22)]):
    p=A(.24,.05,H+z); K=[p,p+A(dx*.55,dy*.15,dz+.02),p+A(dx*.90,dy*.75,dz-.10),p+A(dx*.80,dy*1.6,dz-.04)]; nm=f'arm{i}_R'; b.chain(nm,K,'root'); Q=path(K,30); t=np.linspace(0,1,30); b.tube('skin',Q,.040*(1-.42*t)*(1+.05*np.sin(t*40)),10,b.along(nm),1.2); e=Q[-1]; d=unit(Q[-1]-Q[-3]); b.ball('cuff',e,.050,12,9,f'{nm}_02',.9,sq=(1,1,1))
    u=unit(np.cross(d,[0,0,1.])); w_=np.cross(d,u)
    for k in range(46): a=k*2.39996; r=.95*math.sqrt((k+.5)/46); o=unit(d+(u*math.cos(a)+w_*math.sin(a))*r); L=.135*rg.uniform(.85,1.15); b.tube('brush',np.array([e+o*.03,e+o*(.03+L*.6),e+o*(.03+L)]),.0045,4,f'{nm}_02',.5); b.ball('anther',e+o*(.03+L),.0115,6,5,f'{nm}_02',.5)
mirror_bones(b); b.mirror(n0)
def paint(T):
    P=T.p; s,t=T.s,T.t; med=fbm(P,3.,7); fin=fbm(P,24,9,3); mic=ridged(P,30,11,3); z=P[:,2]; c=mix(np.broadcast_to(hx('eeb0b4'),(len(P),3)),hx('fbe4dc'),np.clip(.5+.8*med,0,1)); c=lay(c,'d8788e',ss(.55,.0,z)*.55); c=lay(c,'e88a94',np.exp(-(((np.abs(P[:,0])-.17)/.05)**2+((z-H-.63)/.030)**2))*ss(.1,.16,P[:,1])*.6); h=.0014*mic+.0008*fin; ro=.24+.08*fin; em=.05*ss(.4,.0,z); tr=.62+.2*ss(.9,.1,z)
    from_=lambda n,q,c=c:None
    L={'frill':petalpaint(T,'f6c4bc','f08aa0','c83e6e','fbe0dc',40,1.5,4,.15,None,'fff0ea'),'collar':petalpaint(T,'f8d8b0','f8a080','e8607a',None,9,2.,5,.1),'towel':leafpaint(T,'dfe8c0','a8bc84','f4f6dc','fff8e8',11,1.6,6,None,0,.03,.4)}
    for n,(c2,h2,r2,e2,t2) in L.items(): m=T.is_(n); c[m]=c2[m]; h=np.where(m,h2,h); ro=np.where(m,r2,ro); em=np.where(m,e2,em); tr=np.where(m,t2,tr)
    m=T.is_('towel'); st=np.exp(-(((t*1.0-.10)%.8)/.022)**2)+np.exp(-(((t-.15)%.75)/.012)**2); c=np.where(m[:,None],lay(c,'d86a84',st*.8),c); h=np.where(m,.0016*np.abs(np.sin(s*160))*np.abs(np.sin(t*330)),h); ro=np.where(m,.9,ro)
    for n,k,e in(('brush','f8e4c0',.0),('anther','ffc24a',.30),('cuff','d86a84',.0)): m=T.is_(n); c[m]=hx(k); em=np.where(m,e,em); tr=np.where(m,.6,tr)
    c,h,ro=eyepaint(T,c,h,ro,'eye',iris='5a2a3a',pupil=.25); return c,h,ro,em,tr
run(b,paint,[((2.6,3.6,1.9),(0,.05,1.02),40),((.5,2.3,1.9),(0,.05,1.6),36),((-2.6,-2.9,2.2),(0,0,1.02),40)],size=2048,ao=.5,light=dict(sky=(.20,.17,.18),sky_e=1.6))
