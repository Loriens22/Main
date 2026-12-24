"""Gargantuan Crown, 10 m: the rare apex of the basins. Black whale body with hair-fine streaks, broad skull with nostril pits and deep sockets, a crown of seven horns that grow out of the brow ridges, a wide lower jaw with hooked teeth, whiskers, long shimmering fins, flukes."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('crown'); T=[(4.55,.30,.12,.16,.02),(4.42,.60,.28,.36,.02),(4.05,.92,.46,.62,.02),(3.4,1.24,.70,.92,.03),(2.5,1.46,.98,1.18,.06),(1.2,1.62,1.28,1.34,.10),(-.2,1.50,1.26,1.22,.12),(-1.8,1.05,.94,.86,.10),(-3.2,.56,.54,.50,.06),(-4.4,.25,.27,.25,.03),(-5.2,.09,.10,.10,.02)]; base=body(T,2.3); wd=lambda y:float(curve(T,np.array([y]),1)[0])
H=[path(p,18) for p in([(.30,3.62,.58),(.52,3.28,.92),(.82,2.86,1.20),(.98,2.52,1.62),(.84,2.34,2.12)],[(.52,3.78,.44),(.92,3.42,.72),(1.34,3.10,.98),(1.62,2.86,1.40),(1.56,2.74,1.92)],[(.70,3.98,.16),(1.12,3.62,.26),(1.58,3.26,.34),(1.98,3.06,.70),(2.02,3.04,1.32)],[(0,3.72,.60),(0,3.2,.92),(0,2.72,1.32),(0,2.42,1.86)])]; RR=[.17,.17,.18,.13]
def full(x,y,z):
    a=np.abs(x); d=base(x,y,z)
    for P,r in zip(H,RR):
        for i in range(10): d=smin(d,rc(a,y,z,P[i],P[i+1],r*(1-.05*i),r*(1-.05*(i+1))),.20)
    M=path([(0,2.7,1.02),(0,1.6,1.36),(0,.2,1.40),(0,-1.4,1.08),(0,-3.,.62)],14)
    for i in range(13): r=.07*(1+.5*(i%2)); d=smin(d,rc(a,y,z,M[i],M[i+1],r,r),.10)
    d=smin(d,ell(a,y,z,(.72,3.35,.30),(.36,.62,.34)),.25) # cheeks
    d=smax(d,-ell(a,y,z,(.98,3.05,.72),(.26,.34,.26)),.10); d=smax(d,-ell(a,y,z,(.27,4.18,.36),(.075,.10,.10)),.03); d=smax(d,-ell(a,y,z,(.42,4.02,.33),(.045,.06,.07)),.02); d=smax(d,-ell(a,y,z,(.52,3.86,.33),(.04,.05,.06)),.02); d=smax(d,-ell(a,y,z,(.20,3.90,.52),(.05,.07,.06)),.02)
    for k in range(5): d=smax(d,-ell(a,y+.18*(z+.2),z,(1.52-.02*k,2.05-k*.21,-.25),(.24,.035,.55-.05*k)),.05)
    d=smin(d,ell(a,y,z,(1.32,1.3,-.35),(.42,.62,.36)),.35); return d
zm=lambda y:-.10+.10*np.cos((y-2.6)*1.75)*ss(2.6,3.2,y)-.05*ss(4.0,4.6,y)
g,low,jaw=mouth(full,2.62,-.34,.46,zm,wall=.17,deep=.26,k=.12,tongue=lambda x,y,z:ell(x,y,z,(0,3.35,-.62),(.42,.85,.13)))
bw=lambda v:{**{k:a*(1-ss(1.6,2.7,v[:,1])) for k,a in b.along('spine')(v).items()},'head':ss(1.6,2.7,v[:,1])*(1-jaw(v)),'jaw':ss(1.6,2.7,v[:,1])*jaw(v)}
b.bone('root',(0,.9,.1),(0,1.9,.1)); b.bone('head',(0,2.1,.1),(0,4.4,.1),'root'); b.bone('jaw',(0,2.62,-.34),(0,4.3,-1.1),'head'); b.chain('spine',[(0,.9,.1),(0,-.1,.12),(0,-1.1,.11),(0,-2.1,.09),(0,-3.1,.06),(0,-4.0,.04),(0,-5.2,.02)],'root')
b.sculpt('skin',lambda x,y,z:g(x,y,z)+.012*noise(x,y,z,3.4,3),(-2.2,-5.35,-2.2),(2.2,4.8,2.0),.044,40000,True,w=bw)
rg=np.random.default_rng(11); n0=len(b.parts)
for P,r in zip(H[:3],RR): t=np.linspace(0,1,18); b.tube('horn',P,r*1.02*(1-t)**.75*(1+.05*np.sin(t*60))+.006,14,'head',1.1)
for y,l in((4.40,.34),(4.33,.46),(4.20,.40),(4.0,.22),(3.8,.28),(3.6,.17),(3.4,.22),(3.2,.13),(3.0,.15)):
    f_=1 if y<4.1 else .33+(4.40-y)*1.7; x=(wd(min(y,4.38))-.10)*min(f_,1); q=np.array((x,y-.05,float(zm(np.array(y)))+.07)); b.spike('tooth',q,q+[-.06*l,-.30*l,-l],.022+l*.10,(.10*l,.24*l,0),9,8,'head',.62)
for y,l in((4.40,.34),(4.24,.52),(4.02,.40),(3.80,.50),(3.57,.32),(3.35,.40),(3.12,.24),(2.92,.28)):
    f_=1 if y<4.1 else .42+(4.40-y)*1.7; x=(wd(min(y,4.38))-.15)*min(f_,1); q=np.array((x,y-.05,float(zm(np.array(y)))-.08)); e=q+[-.10*l,-.34*l,l]; b.spike('tooth',low(q),low(e),.030+l*.11,low(q+[.14*l,.26*l,0])-low(q),9,8,'jaw',.62)
for i in range(40): y=rg.uniform(2.9,4.35); q=np.array((min(wd(y)-.13,1.2)*(1 if y<4.1 else .5),y-.05,float(zm(np.array(y)))-.10)); e=q+[rg.normal(0,.02),-.02,.10]; b.spike('tooth',low(q),low(e),.022,k=5,n=3,w='jaw',dens=.6)
b.ball('eye',(.93,3.09,.60),.105,18,12,'head',ax=(.55,.65,.45))
for i in range(6): # whiskers from lip and chin
    y=(4.2,3.9,3.5,4.25,3.8,3.3)[i]; x=wd(y)*(1.0 if i<3 else .8); z=-.15 if i<3 else -.55; q=np.array((x,y,z)); q=low(q) if i>2 else q; l=(1.5,1.9,1.4,1.7,2.2,1.6)[i]; feeler(b,'whisk',f'wh{i}_R',[q,q+[.25,.05,-.20],q+[.35,-.25*l,-.5*l],q+[.30,-.6*l,-.85*l]],.016,.003,'head' if i<3 else 'jaw',3,5,18,.6)
for j in range(9): # small blades along the flank
    y=1.0-j*.42; x=wd(y)*.97; b.spike('horn',(x,y,.12),(x+.16,y-.26,.18),.05,(0,0,.03),6,4,bw,dens=.7,flat=.5)
fin=lambda v:(1.12*np.sin(np.pi*np.clip(v*.78+.14,0,1))**.8*(1-.25*v)+.06)*np.sqrt(max(0,1-v**6))+.006
flipper(b,'fin',(1.35,1.45,-.42),(.93,-.16,-.30),(-.1,-1,-.05),4.6,fin,.26,'fin_R',38,22,.42,-.05,nb=4,parent='root'); flipper(b,'fluke',(.10,-4.75,.02),(.94,-.32,.02),(-.2,-1,0),2.25,lambda v:(1.15*(1-v)**.7+.32*np.sin(np.pi*v)+.03)*np.sqrt(max(0,1-v**6))+.006,.14,'fluke_R',30,18,.55,.03,nb=2,parent='spine_05',lead=.10); flipper(b,'fin',(.85,-1.9,-.35),(.85,-.30,-.42),(-.1,-1,-.1),1.3,lambda v:fin(v)*.55,.09,'pel_R',20,14,.5,0,nb=2,parent='spine_02')
for p in b.bones[:]:
    if '_R' in p[0]: b.bone(b.other(p[0]),p[1]*[-1,1,1],p[2]*[-1,1,1],b.other(p[3]) if p[3] else None)
b.mirror(n0); t=np.linspace(0,1,18); b.tube('horn',H[3],RR[3]*1.02*(1-t)**.75*(1+.05*np.sin(t*60))+.006,14,'head',1.1)
def paint(T):
    P=T.p; s,t=T.s,T.t; hd=ss(2.0,3.3,P[:,1]); big=fbm(P,.9,5); med=fbm(P,3.2,9); fine=fbm(P,14,13,4); Q=np.stack([P[:,0]*6+med*.5,P[:,1]*.55,P[:,2]*6+med*.5],1); st=ridged(Q,1.3,21,5); st2=ridged(Q*[2.6,1.4,2.6],1.3,31,3); d1,d2,ci=cell(P,16,3); wart=np.clip(1-(d1/.55)**2,0,1); wr=ridged(P,3.2,41,5)
    h=.020*st*(1-.7*hd)+.007*st2+.020*wr*hd+.007*wart*(.3+.7*hd)+.003*fine; c=np.broadcast_to(hx('0c0f14'),(len(P),3)).copy(); c=lay(c,'26333f',st*st2*.9); c=lay(c,'2f2b28',hd*ss(-.3,.5,med)*.7); c=lay(c,'5f594f',hd*ss(.62,.95,wr)*.55); c=lay(c,'4a2f2c',hd*ss(.2,.6,big)*.35); c=lay(c,'05070a',ss(.45,.15,st)*.6); hue=big*2.2+P[:,1]*.35+med; ir=np.stack([.5+.5*np.cos(6.28*(hue+o)) for o in(0.,.33,.67)],1); shine=ss(.62,.95,st2)*ss(.05,.55,big+.3*med); c=c+ir*(shine*.16)[:,None]; c=lay(c,'8a939c',ss(.72,.95,wart)*hd*.35); ro=.30-.14*st2+.10*(1-hd)+.06*med; tr=0*h
    d=full(*P.T.astype(F)); y=P[:,1]-2.62; z=P[:,2]+.34; cs,sn=math.cos(.46),math.sin(.46); d2=full(P[:,0].astype(F),(2.62+y*cs-z*sn).astype(F),(-.34+y*sn+z*cs).astype(F)); lw=np.arctan2(z,np.maximum(y,1e-3))<-.23; ins=T.is_('skin')&(P[:,1]>2.4)&(np.where(lw,d2,d)<-.07); gm=mix(np.broadcast_to(hx('2a1012'),c.shape),hx('6e2c2a'),np.clip(.45+med+.4*fine,0,1)); c[ins]=gm[ins]; h=np.where(ins,.010*ridged(P*[1,2.5,1],4,51,3),h); ro=np.where(ins,.14,ro); lip=T.is_('skin')&(P[:,1]>2.7)&(np.abs(np.where(lw,d2,d)+.058)<.022); c=lay(c,'7a4038',lip*.5*ss(-.3,.3,med))
    f=T.is_('fin')|T.is_('fluke'); fan=(s-.3)*(1+.3*t)*34+fbm(P,1.2,61,2)*1.4; ray=(.5+.5*np.cos(fan*pi))*(1-ss(.3,.7,t))+(.5+.5*np.cos(fan*2*pi))*ss(.3,.7,t); sc=1-ss(.1,.5,cell(P*[1,1,1],26,7)[0]); hue=t*2.4+s*1.6+med*.6; ir=np.stack([.5+.5*np.cos(6.28*(hue+o)) for o in(0.,.30,.62)],1); cf=mix(np.broadcast_to(hx('10171d'),c.shape),hx('4b6470'),ray*.55*ss(.04,.4,t)); cf=cf+ir*(ss(.3,1,ray)*.20*ss(.1,.5,t)*(.4+.6*sc))[:,None]; cf=lay(cf,'0a0d10',ss(.92,1.,s)*.7); c[f]=cf[f]; h=np.where(f,.014*ray+.004*sc+.002*fine,h); ro=np.where(f,.22+.12*(1-ray),ro); tr=np.where(f,ss(.05,.4,t)*ss(.03,.2,s)*(.85-.5*ray),tr)
    k=T.is_('horn'); rng_=np.abs(np.sin(s*46+fine)); hc=mix(np.broadcast_to(hx('25221d'),c.shape),hx('8f8878'),ss(.45,1.,s)); hc=lay(hc,'191612',(1-rng_)**3*.6); c[k]=hc[k]; h=np.where(k,.006*rng_+.010*ridged(P*[2,2,1],5,71,3),h); ro=np.where(k,.26,ro)
    q=T.is_('tooth'); tc=mix(np.broadcast_to(hx('5c4a36'),c.shape),hx('cfc6b0'),ss(.10,.7,s)); tc=lay(tc,'2a1612',ss(.14,0,s)*.8); c[q]=tc[q]; h=np.where(q,.0012*np.sin(t*50),h); ro=np.where(q,.16,ro); tr=np.where(q,.35,tr); c[T.is_('whisk')]=hx('3a3e40'); tr=np.where(T.is_('whisk'),.5,tr); c,h,ro=eyepaint(T,c,h,ro,'eye','b8bdb0',.07,False,'16191a'); return c,h,ro,None,tr
run(b,paint,[((3.2,9.6,1.9),(.1,2.3,-.1),38),((9.5,-1.5,3.6),(0,-.6,0),32),((-1.2,8.2,.5),(0,3.5,.1),52),((3.5,-10,4),(0,-.6,0),36)],ao=1.2,light=dict(sky=(.05,.13,.17),sky_e=1.6))
