"""Lamplighter, 1 m across the wings: a dust moth with a coat, that keeps the gas lamps. Fur collar, comb feelers, wings the colour of old wallpaper with a flame on each and an eye in the flame, and a drop of light it carries under its belly from one lamp to the next."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('lampmoth'); A=lambda *p:np.array(p,float); rg=np.random.default_rng(4)
b.bone('root',(0,0,0),(0,.08,0)); b.bone('head',(0,.13,.01),(0,.20,0),'root'); b.chain('spine',[(0,-.02,0),(0,-.10,-.01),(0,-.18,-.03),(0,-.26,-.055)],'root'); sw=b.along('spine')
def full(x,y,z): d=ell(x,y,z,(0,.045,.0),(.062,.10,.064)); d=smin(d,ell(x,y,z,(0,.165,.005),(.040,.036,.038)),.02); t=np.clip((-y-.02)/.24,0,1); r=.052*(1-t)**.55*(1+.10*np.abs(np.cos(t*pi*6))); d=smin(d,np.maximum(np.sqrt(x*x+(z+.055*t*t*1.)**2)-r,np.maximum(-.265-y,y-.05)),.02); return d
b.sculpt('skin',lambda x,y,z:full(x,y,z)+.0012*noise(x,y,z,60.,3),(-.09,-.29,-.12),(.09,.22,.09),.0052,9000,True,w=lambda v:{**{a:c*ss(.0,-.05,v[:,1]) for a,c in sw(v).items()},'root':ss(-.05,.0,v[:,1])*(1-ss(.12,.15,v[:,1])),'head':ss(.12,.15,v[:,1])})
b.ball('lamp',(0,-.07,-.085),.030,18,12,'spine_00',1.4,sq=(.8,1.2,.9))
for i in range(520): # fur: collar thick, body thin
    q=i*2.39996; y=.135-.30*(i/520)**1.4; r=.060*math.sqrt(max(.05,1-((y-.045)/.12)**2)) if y>-.03 else .046*(1-(-y-.02)/.27)**.5; o=A(math.cos(q),-.35 if y<.08 else .15,math.sin(q)); c=A(r*.93*math.cos(q),y,r*.93*math.sin(q)-.055*max(0,(-y-.02)/.24)**2); l=(.052 if y>.075 else .032)*rg.uniform(.7,1.3); w='root' if y>-.02 else f'spine_{min(2,int((-y-.02)/.08)):02d}'; b.spike('fur',c,c+unit(o)*l+A(0,-.012,0),.0062,A(0,-.006,0),4,3,w,.7,.6)
n0=len(b.parts); b.ball('eye',(.031,.178,.010),.0165,16,10,'head',ax=(.85,.5,.15),dens=1.2)
def wing(nm,root,span,pts_f,n_=34,m_=26,nb=4,cup=.02,z0=0.):
    """leading edge and trailing edge as functions of v"""
    v=np.linspace(0,1,n_)[:,None]; u=np.linspace(0,1,m_)[None]; L,T_=pts_f(v); P=L[...,:]*(1-u[...,None])+T_*u[...,None] if L.ndim==3 else None; P=P+A(0,0,1)*(cup*np.sin(v*pi*.9)*np.cos((u-.4)*2.2)+.004*np.sin(u*42)*v+z0)[...,None]; C=[A(*root)+(A(*span)-A(*root))*(k/nb) for k in range(nb+1)]; b.chain(nm,C,'root'); b.sheet('wing',P,.0026*(1-.6*v)*np.ones((n_,m_)),b.along(nm),1.6,np.stack(np.broadcast_arrays(u,v),-1))
def fore(v): x=.045+.47*v; le=np.stack([x,.085+.17*v-.10*v**2.6,0*v],-1); te=np.stack([x*.94,.02-.09*np.sin(np.minimum(v*1.2,1)*pi/2)+.12*v**3+.016*np.sin(v*31)*v,0*v],-1); return le,te
def hind(v): x=.040+.33*v; le=np.stack([x,.01-.02*v,0*v],-1); te=np.stack([x*(.80-.12*v),-.05-.30*np.sin(v*pi*.62)**.8+.17*v**2.5+.020*np.sin(v*26)*v,0*v],-1); return le,te
wing('wing_R',(.045,.06,.02),(.50,.13,.02),fore,cup=.035,z0=.018); wing('hind_R',(.040,-.02,.01),(.34,-.13,.0),hind,nb=3,cup=.02,z0=.004)
b.chain('ant_R',[(.018,.195,.018),(.06,.28,.06),(.13,.35,.07),(.20,.38,.05)],'head'); Q=path([(.018,.195,.018),(.06,.28,.06),(.13,.35,.07),(.20,.38,.05)],40); al=b.along('ant_R'); b.tube('fur',Q,.0042*(1-.6*np.linspace(0,1,40)),6,al,.7)
for i in range(3,39): # combs
    q=i/39; l=.046*math.sin(q*pi)**.7; d_=unit(Q[min(i+1,39)]-Q[i-1]); s_=unit(np.cross(d_,[0,0,1.])); [b.spike('fur',Q[i],Q[i]+(s_*s+d_*.45)*l,.0020,k=4,n=3,w=al,power=.6,dens=.4) for s in(-1,1)]
for i,(y,dx,dy) in enumerate([(.10,.09,.10),(.05,.11,.02),(.0,.10,-.08)]): c=A(.035,y,-.045); K=[c,c+A(dx*.6,dy*.4,.005),c+A(dx,dy,-.06),c+A(dx*1.05,dy*1.25,-.105)]; seglimb(b,'leg',f'leg{i}_R',K,[.0085,.0065,.005,.003],'root',k=7,cuff=.15,neck=.7,seed=i,dens=.6)
mirror_bones(b); b.mirror(n0)
def paint(T):
    P=T.p; s,t=T.s,T.t; med=fbm(P,14,5); fine=fbm(P,60,7,4); c=mix(np.broadcast_to(hx('7a6450'),(len(P),3)),hx('b8a084'),np.clip(.5+med,0,1)); h=.0006*ridged(P,50,11,3); ro=.7+0*h; tr=.2+0*h; em=0*h; f=T.is_('fur'); c[f]=mix(np.broadcast_to(hx('5a4636'),c.shape),hx('e6d8c0'),ss(.1,.9,s)*.8+.2*np.clip(med,0,1))[f]; ro=np.where(f,.85,ro)
    k=T.is_('wing'); x,y=np.abs(P[:,0]),P[:,1]; dust=cell(P,240,13)[2]; wc=mix(np.broadcast_to(hx('8f8a68'),c.shape),hx('c9c09a'),np.clip(.5+med*.8+.25*fine,0,1)); wc=wc*(.86+.24*dust)[:,None]
    vein=np.abs(((s*7+.12*np.sin(t*9)+.5)%1)-.5)*2; wc=lay(wc,'5a4c38',np.exp(-((1-vein)/.10)**2)*.55); 
    for (cx,cy,r_,rot) in((.335,.085,.082,.25),(.215,-.165,.070,-.5)): # a flame with an eye in it
        dx,dy=x-cx,y-cy; ca,sa=math.cos(rot),math.sin(rot); X_=dx*ca-dy*sa; Y_=dx*sa+dy*ca; fl=np.hypot(X_/np.maximum(.75-.55*np.clip(Y_/r_,-1,1.4),.12),Y_*(.85))/r_; wc=lay(wc,'2a1d16',ss(1.32,1.18,fl)); wc=lay(wc,'d8742a',ss(1.12,.98,fl)); wc=lay(wc,'f2c25a',ss(.84,.70,fl)); wc=lay(wc,'fbf0cc',ss(.60,.48,fl)); e=np.hypot(X_,Y_+.18*r_)/r_; wc=lay(wc,'3a5a7a',ss(.36,.32,e)); wc=lay(wc,'0a0808',ss(.22,.18,e)); wc=lay(wc,'ffffff',ss(.07,.04,np.hypot(X_-.08*r_,Y_+.10*r_)/r_)); em=np.maximum(em,np.where(k,ss(.95,.4,fl)*ss(.34,.40,e)*.22,0))
    band=np.exp(-((t-.90-.02*np.sin(s*40))/.022)**2)+np.exp(-((t-.13)/.03)**2)*.6; wc=lay(wc,'4a3a2c',band*.7); wc=lay(wc,'efe4c4',ss(.955,1.,t)*.7); c[k]=wc[k]; h=np.where(k,.0004*dust+.0006*np.exp(-((1-vein)/.12)**2),h); ro=np.where(k,.6,ro); tr=np.where(k,.6,tr); l=T.is_('lamp'); c[l]=hx('ffd890'); em=np.where(l,.95,em); tr=np.where(l,.9,tr); ro=np.where(l,.2,ro); g=T.is_('leg'); c[g]=hx('4a3a2e'); c,h,ro=eyepaint(T,c,h,ro,'eye'); return c,h,ro,em,tr
run(b,paint,[((.75,.95,.75),(0,0,0),44),((.02,-.1,1.35),(0,-.02,0),46),((.32,.62,.10),(0,.10,0),46),((.3,.1,-1.1),(0,0,0),44)],size=1536,ao=.05,light=dict(sky=(.18,.15,.12),sky_e=1.6))
