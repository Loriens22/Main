"""Gasgrazer, built 6 units (20-60 m): the drifting whale. A beaked forehead that overhangs one enormous comb of a mouth, hundreds of curved filter blades, long curved oars under the jaw, red vanes behind, trailing root-like filaments."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('gasgrazer'); T=[(2.10,.62,.10,.20,.62),(1.95,.98,.24,.62,.58),(1.60,1.20,.42,1.00,.50),(1.05,1.28,.60,1.10,.42),(.40,1.24,.72,1.02,.34),(-.40,1.08,.70,.82,.28),(-1.30,.82,.56,.58,.24),(-2.20,.50,.36,.36,.24),(-3.00,.22,.16,.17,.28),(-3.60,.05,.04,.04,.32)]; cu=lambda y,k:float(curve(T,np.array([y]),k)[0]); base=body(T,2.25)
MC=np.array([0,1.86,-.02]) # the mouth: a big oval bowl that opens forward and down
ca,sa=math.cos(.50),math.sin(.50) # its plane leans back at the bottom
def loc(x,y,z): Y=y-MC[1]; Z=z-MC[2]; return x,Y*ca-Z*sa,Y*sa+Z*ca # x, forward out of the mouth, up along the mouth
def rim(x,v): return (np.abs(x/1.02)**2.3+np.abs(v/.70)**2.3)**(1/2.3)
def f(x,y,z):
    a=np.abs(x); d=base(x,y,z); d=smin(d,ell(a,y,z,(.45,1.95,.60),(.62,.42,.20)),.16); X,W,V=loc(x,y,z); q=(rim(X,V)-1)*.72
    lip=np.hypot(q-.03,W+.05)-(.095+.04*(V>0)); d=smin(d,lip,.12); bowl=np.maximum(q,-W-.62); bowl=np.maximum(bowl,np.where(W>-.0,q,q)); d=smax(d,-np.where(W>-.62,bowl,9.),.06)
    d=smin(d,rc(a,y,z,(.30,2.18,.66),(1.02,1.30,.72),.05,.09),.10); d=smin(d,ell(a,y,z,(1.10,1.28,.42),(.13,.20,.11)),.10); d=smax(d,-ell(a,y,z,(1.235,1.32,.415),(.06,.085,.055)),.03)
    n=noise(x*1.2,y*.5,z*1.2,2.6,3); return d+.022*np.abs(n)*ss(1.6,.9,y)
b.bone('root',(0,.2,.3),(0,.9,.3)); b.bone('head',(0,.9,.35),(0,2.0,.4),'root'); b.bone('jaw',(0,1.15,-.45),(0,1.9,-.70),'head'); b.chain('spine',[(0,.2,.3),(0,-.5,.28),(0,-1.2,.25),(0,-1.9,.24),(0,-2.6,.26),(0,-3.6,.32)],'root')
def bw(v): m=ss(-.1,.5,v[:,1]); k=ss(.6,1.2,v[:,1]); j=ss(-.20,-.50,v[:,2])*ss(1.0,1.45,v[:,1]); o={a:c*(1-m) for a,c in b.along('spine')(v).items()}; o['root']=m*(1-k); o['head']=k*(1-j); o['jaw']=k*j; return o
b.sculpt('skin',f,(-1.5,-3.65,-1.25),(1.5,2.55,1.35),.036,42000,True,w=bw)
for i in range(74): # the comb: curved blades from the upper lip back and down to the lower
    x=-.985+1.97*(i+.5)/74; h=.70*max(0,1-abs(x/1.02)**2.3)**(1/2.3); v=np.linspace(-1,1,22)[:,None]; q=np.linspace(0,1,5)[None]; V=v*(h+.02); W=-.10-.20*(1-v**2)*(h/.7)-q*(.13+.05*(1-v*v)); Y=MC[1]+W*ca+V*sa; Z=MC[2]-W*sa+V*ca; b.sheet('comb',np.stack([x+.010*np.sin(v*9+i)+0*q,Y,Z],-1),.0125*(1-.55*q)*np.ones_like(v),bw,1.,np.stack(np.broadcast_arrays(q,v*.5+.5),-1))
n0=len(b.parts); rg=np.random.default_rng(21)
for i in range(6): # oars under the jaw, long curved blades
    y=1.42-.36*i; x=1.02-.05*i; z=-.42-.04*i; L=[1.9,2.3,2.5,2.2,1.8,1.3][i]; Q=path([(x-.22,y+.06,z+.22),(x+.02,y,z),(x+.26,y-.16*L*.4,z-.34*L),(x+.20,y-.42*L*.55,z-.68*L),(x+.02,y-.82*L*.6,z-.98*L)],30); t=np.linspace(0,1,30); b.chain(f'oar{i}_R',path(Q[4:],5),'root' if i>1 else 'head'); wo=b.along(f'oar{i}_R'); par='root' if i>1 else 'head'
    def w(v,wo=wo,o=Q[4],par=par): k=ss(.0,.22,np.linalg.norm(v-o,axis=1)); m={a:c*k for a,c in wo(v).items()}; m[par]=m.get(par,0)+1-k; return m
    b.tube('oar',Q,(.115*(1-t)**.75+.006)*(1+.05*np.sin(t*60)),12,w,1.,flat=(.060*(1-t)**.75+.005),up=(1,.3,0))
for i in range(15): # roots and threads under the chin and belly
    y=.95-.17*i+.06*rg.uniform(-1,1); x=(.15+.75*rg.uniform())*(cu(y,1)/1.28); z=cu(y,4)-cu(y,3)*.90*math.sqrt(max(0,1-(x/max(cu(y,1),.1))**2)); L=.9+1.3*rg.uniform(); feeler(b,'root_',f'thr{i}_R',[(x,y,z+.08),(x+.05,y-.06,z-.22*L),(x+.12*rg.uniform(-1,1),y-.25*L,z-.62*L),(x+.2*rg.uniform(-1,1),y-.45*L,z-L)],.020,.0025,'head' if y>.9 else ('root' if y>-.1 else 'spine_01'),3,6,20,.7)
flipper(b,'vane',(1.08,.55,.30),(.86,-.46,.10),(-.35,-.94,-.05),2.5,lambda v:(.95*(1-v)**.8+.12*math.sin(pi*v))*math.sqrt(max(0,1-v**6))+.005,.14,'wing_R',34,20,.45,-.20,lead=.16,nb=4,parent='root'); flipper(b,'vane',(.62,-1.45,.26),(.62,-.76,.22),(-.3,-.95,0),1.5,lambda v:(.62*(1-v)**.8)*math.sqrt(max(0,1-v**6))+.004,.09,'pel_R',24,14,.4,0,lead=.16,nb=3,parent='spine_01')
mirror_bones(b); b.mirror(n0); b.ball('eye',(1.215,1.325,.415),.062,14,10,'head',ax=(.9,.35,.05)); b.ball('eye',(-1.215,1.325,.415),.062,14,10,'head',ax=(-.9,.35,.05))
for i,(sx,sz) in enumerate([(0,1),(.75,.35),(-.75,.35),(.5,-.6),(-.5,-.6)]): veil(b,'sail',[(sx*.62,-1.0,.25+sz*.50),(sx*.42,-1.9,.25+sz*.34),(sx*.18,-2.9,.28+sz*.14)],[(sx*.8,-.6,sz*.8),(sx*.6,-.9,sz*.55),(sx*.3,-1,sz*.3)],lambda u:1.0+1.35*u,.022,f'sail{i}','spine_02',24,26,.10,1.2,4,i*1.3,dens=.9,edge=.10)
def paint(T_):
    P=T_.p; s,t=T_.s,T_.t; big=fbm(P,.9,3); med=fbm(P,3.2,5); fine=fbm(P,13,7,4); wr=ridged(P*np.array([1.6,.55,1.6],F),2.6,11,5); d1,d2,_=cell(P,9,3); pit=ss(.30,.12,d1); up=ss(-.2,.6,T_.n[:,2]); c=mix(np.broadcast_to(hx('3a3a42'),(len(P),3)),hx('767682'),np.clip(up*.8+.35*big,0,1)); c=lay(c,'8a7a92',ss(.0,.5,med)*up*.4); c=lay(c,'9a4a30',ss(.05,.5,fbm(P*np.array([1,.6,1],F),1.5,17)+.25*med)*ss(1.6,.2,P[:,1])*.75); c=lay(c,'b8b4c0',ss(.72,.95,wr)*.40*up); c=lay(c,'17161b',ss(.42,.12,wr)*.7); c=lay(c,'1a181c',pit*.45); h=.022*wr-.008*pit+.004*fine; ro=.42-.10*wr+.07*fine; tr=0*h
    X,W,V=loc(*P.T); lip=T_.is_('skin')&(np.abs((rim(X,V)-1)*.72-.0)<.20)&(np.abs(W+.05)<.22); c=np.where(lip[:,None],lay(c,'a89aa0',ss(.20,.05,np.abs((rim(X,V)-1)*.72))*.35),c); ins=T_.is_('skin')&(rim(X,V)<1.0)&(W<-.10)&(W>-.75); c[ins]=(hx('3a1c1a')*(.6+.5*np.clip(.5+med,0,1))[:,None])[ins]; ro=np.where(ins,.2,ro)
    k=T_.is_('comb'); f1=.5+.5*np.cos(t*330+s*8); cc=mix(np.broadcast_to(hx('c8b094'),c.shape),hx('6a4a3a'),ss(.0,.9,s)); cc=lay(cc,'2a1c18',ss(.80,1.,np.abs(t*2-1))*.55); cc=lay(cc,'f0e0c8',ss(.25,.0,s)*f1*.45); c[k]=cc[k]; h=np.where(k,.003*f1,h); ro=np.where(k,.45,ro); tr=np.where(k,.35*(1-s),tr)
    o=T_.is_('oar'); gr=ridged(np.stack([s*4,t*7,big],1),1.4,31,4); oc=mix(np.broadcast_to(hx('4a3c3a'),c.shape),hx('a8a4a8'),ss(.15,.9,s+.2*med)); oc=lay(oc,'8a4028',ss(.35,.0,s)*.5); oc=lay(oc,'15131a',ss(.4,.1,gr)*.6); c[o]=oc[o]; h=np.where(o,.010*gr,h); r=T_.is_('root_'); c[r]=mix(np.broadcast_to(hx('5a2c20'),c.shape),hx('b88868'),s)[r]; tr=np.where(r,.45*s,tr)
    v=T_.is_('vane'); vc=mix(np.broadcast_to(hx('4a4650'),c.shape),hx('8a4232'),ss(.2,.9,t+.3*med)); vc=lay(vc,'b0a8b4',ss(.6,.95,gr)*.4); vc=lay(vc,'1c1a20',ss(.4,.1,gr)*.6); c[v]=vc[v]; h=np.where(v,.010*gr,h); tr=np.where(v,ss(.5,1.,t)*.4,tr); a=T_.is_('sail'); q=veilpaint(T_,'6a2a22','c07858','d8a890',12,.4,3,True,0); ac=lay(q[0],'2a1a1e',ss(.4,.0,t)*.6); c[a]=ac[a]; h=np.where(a,q[1],h); tr=np.where(a,q[3],tr); c,h,ro=eyepaint(T_,c,h,ro,'eye','6a4a2a',.2,False,'14100f'); return c,h,ro,None,tr
run(b,paint,[((5.2,6.6,-.3),(.2,.9,-.1),38),((-6.0,-4.6,3.0),(0,-.7,.1),36),((2.0,5.2,.10),(.15,1.8,.05),46),((7.5,.3,-.2),(0,-.3,-.25),42)],ao=.9,light=dict(sky=(.30,.26,.25),sky_e=1.5))
