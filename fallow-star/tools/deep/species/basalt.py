"""Basalt Mimic, 2.5 m: a cave ambusher that passes for a lava flow. Three-cornered head with an overhanging brow, amber slit eyes deep under it, black blistered skin with rust in the hollows, slabs along the back, six strong limbs with four hooked digits."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('basalt'); T=[(1.12,.05,.035,.035,.150),(1.05,.13,.055,.060,.155),(.90,.26,.085,.085,.165),(.70,.410,.110,.110,.180),(.52,.455,.135,.130,.200),(.35,.36,.165,.140,.225),(.05,.415,.205,.165,.250),(-.30,.430,.210,.170,.255),(-.65,.31,.170,.140,.240),(-.95,.17,.110,.095,.200),(-1.22,.080,.060,.050,.145),(-1.48,.015,.015,.015,.100)]; base=body(T,2.3); wd=lambda y:float(curve(T,np.array([y]),1)[0])
LP=[[(.30,.34,.24),(.66,.20,.37),(.80,.55,.115),(.83,.66,.055)],[(.36,-.12,.25),(.74,-.22,.38),(.90,.05,.115),(.94,.16,.055)],[(.26,-.60,.23),(.58,-.76,.36),(.74,-.50,.115),(.78,-.40,.055)]]
BRW=path([(0,1.13,.185),(.16,1.03,.200),(.34,.84,.225),(.47,.62,.250),(.50,.50,.262)],16)
SL=[(.0,.86,.255,.15,.17),(.17,.66,.30,.16,.18),(.0,.50,.345,.17,.15),(.24,.38,.36,.17,.17),(.0,.20,.43,.17,.20),(.27,.05,.41,.20,.22),(.05,-.14,.455,.20,.20),(.28,-.30,.41,.19,.22),(.03,-.46,.43,.18,.20),(.20,-.62,.36,.16,.18),(.0,-.76,.35,.13,.18),(.09,-.98,.27,.10,.15),(.0,-1.14,.22,.07,.14)]
def full(x,y,z):
    a=np.abs(x); d=base(x,y,z)
    zc=.208+.115*np.clip(1.16-y,0,.8)-.10*a*a+.010*np.sin(a*21+y*9); ed=a*.792+(y-1.165)*.611+.012*np.sin(y*31)+.007*np.sin(y*77+1); sl=smax(smax(ed,np.abs(z-zc)-.030-.02*np.clip(.3-a,0,.3),.016),.40-y,.05); d=smin(d,sl,.022)
    d=smin(d,rc(a,y,z,(.03,1.06,.205),(.10,.60,.335),.030,.040),.05); d=smax(d,-ell(a,y,z,(.285,.870,.172),(.085,.080,.040)),.018); d=smin(d,ell(a,y,z,(.250,.862,.166),(.052,.054,.038)),.012) # brow over the eye, lid
    for cx,cy,cz,rx,ry in SL: q=ell(a,y,z,(cx,cy,cz-.010),(rx,ry,.040)); d=smin(d,q+.004*np.sin(a*38+cy*9),.016)
    for q in LP:
        d=smin(d,rc(a,y,z,q[0],q[1],.125,.080),.06); d=smin(d,rc(a,y,z,q[1],q[2],.088,.058),.03); d=smin(d,rc(a,y,z,q[2],q[3],.062,.060),.04); d=smin(d,ell(a,y,z,((q[0][0]+q[1][0])/2,(q[0][1]+q[1][1])/2,(q[0][2]+q[1][2])/2+.01),(.13,.09,.085)),.05)
    return d
zm=lambda y:.128+.055*ss(1.05,.62,y)+.012*np.sin((y-.6)*13)
g,low,jaw=mouth(full,.56,.165,.075,zm,wall=.045,deep=.05,k=.03); nz=lambda x,y,z:.016*noise(x,y,z,5.,3)+.010*np.abs(noise(x,y,z,11.,5))
b.bone('root',(0,0,.25),(0,.32,.24)); b.bone('head',(0,.42,.22),(0,1.1,.15),'root'); b.bone('jaw',(0,.56,.165),(0,1.08,.10),'head'); b.chain('spine',[(0,0,.25),(0,-.3,.25),(0,-.62,.24),(0,-.92,.20),(0,-1.2,.145),(0,-1.48,.10)],'root')
for i,q in enumerate(LP): b.chain(f'leg{i}_#',q,'root' if i<2 else 'spine_01',True)
E={'root':.40,'spine':.34,'head':.40}; E.update({f'leg{i}_{s}':.115 for i in range(3) for s in 'LR'}); e0=env(b,E,6)
def w(v): o=e0(v); j=jaw(v)*ss(.50,.62,v[:,1])*(np.abs(v[:,0])<.50); return {**{k:a*(1-j) for k,a in o.items()},'jaw':j}
b.sculpt('skin',lambda x,y,z:g(x,y,z)-nz(x,y,z),(-1.12,-1.55,-.02),(1.12,1.22,.62),.0145,52000,True,w=w); n0=len(b.parts)
for i,q in enumerate(LP): toes(b,'toe','claw',np.array(q[3])+[-.0,.01,.010],(.18,1,0) if i<2 else (.45,1,0),4,.155,.030,f'leg{i}_R_02',.72,rings=4,cl=.72,arch=.42,drop=.32,k=10,dens=1.2)
b.ball('eye',(.276,.884,.170),.037,18,12,'head',ax=(.62,.78,-.02),dens=1.4)
for i in range(16): y=1.075-.030*i; x=wd(y)-.030; q=np.array((x*.96,y,float(zm(np.array(y)))+.012)); l=.036*(1+.5*(i%3==0)); b.spike('tooth',q,q+[.004,.004,-l],.008,k=6,n=4,w='head',dens=.6); q=np.array((x*.90,y-.015,float(zm(np.array(y)))-.014)); b.spike('tooth',low(q),low(q+[.003,.002,l*.9]),.0075,k=6,n=4,w='jaw',dens=.6)
b.mirror(n0)
def paint(T):
    P=T.p; big=fbm(P,2.2,3); med=fbm(P,7,5); fine=fbm(P,30,7,4); d1,d2,ci=cell(P,24,3); e1,e2,cj=cell(P,52,5); g1,g2,_=cell(P,9,11); crack=ss(.05,.0,g2-g1); pit=ss(.36,.15,d1)*(ci>.35)+.7*ss(.36,.15,e1)*(cj>.6); wart=np.clip(1-(e1/.55)**2,0,1)*(cj<.5); rock=ridged(P,9,13,5); h=.008*rock-.0075*pit+.0035*wart+.0022*fine-.006*crack; c=np.broadcast_to(hx('211f22'),(len(P),3)).copy(); c=lay(c,'4a4648',ss(.6,.95,rock)*.5); c=lay(c,'0c0b0d',pit*.8+crack*.6); sp1=fbm(P,60,17,3); rust=ss(.0,.45,big*.55+med*.55+.75*fine+.5*sp1-.02); c=lay(c,'7a3016',rust*(.55+.4*(1-rock))); c=lay(c,'b0532a',rust*ss(.15,.5,fine+.3*med)*.6); un=ss(.0,-.7,T.n[:,2]); sk=T.is_('skin'); c=lay(c,'4a352b',un*sk*.6); h=h*1.5+.0022*sp1; ro=.50+.20*rust+.15*pit-.20*wart+.12*sp1-.10*ss(.6,.95,rock); jl=sk&(P[:,1]>.55)&(P[:,2]<.17)&(np.abs(P[:,0])<.5); sc=np.clip(1-(e1/.6)**2,0,1); c=np.where(jl[:,None],lay(c,'5f5240',.55*ss(-.4,.4,med)),c); h=np.where(jl,h*.5+.004*sc,h)
    k=skinpaint(T,'3a2820','120e0e','8a5034',3.,5,1.2,1.4); tc=lay(k[0],'9a4a28',rust*.6); c,h,ro=put(T,'toe',c,h,ro,tc,k[1],k[2]); c,h,ro=clawpaint(T,'claw',c,h,ro,'3a2c26','0b0a0b',.05,.5); q=T.is_('tooth'); c[q]=hx('8a7a62'); ro=np.where(q,.25,ro)
    e=T.is_('eye'); r=T.s; an=T.t*2*pi; sl=np.abs(r*np.cos(an-.0))*5.+.35*r*np.abs(np.sin(an)); ir=ss(.42,.38,r); ec=np.broadcast_to(hx('1a1008'),c.shape).copy(); ec=lay(ec,'c8882a',ir*(.65+.35*np.sin(an*37+np.sin(an*9)))); ec=lay(ec,'5a3008',ir*ss(.25,.42,r)*.7); ec=lay(ec,'060404',ss(.30,.20,sl)*ir); c[e]=ec[e]; h=np.where(e,0,h); ro=np.where(e,.05,ro); em=np.where(e,ir*.12,0); return c,h,ro,em,0*h
run(b,paint,[((1.7,2.9,.85),(.05,.25,.18),44),((2.9,-.9,1.1),(0,-.1,.18),40),((.75,2.05,.40),(.06,.82,.18),50),((-.1,-.1,4.4),(0,-.1,.2),42)],ao=.45,light=dict(sky=(.24,.17,.14),sky_e=1.1))
