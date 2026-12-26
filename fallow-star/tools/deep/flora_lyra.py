"""What grows small in the Understorey. flora_lyra.py a|b [look|nolook]. a: where it is kind; b: where it is not"""
import sys; from garden import *
import garden; W=[a for a in sys.argv if a in('a','b')][0]; b,rg=start('flora_lyra' if W=='a' else 'flora_lyrb',41 if W=='a' else 43); pi=math.pi; Z=np.array([0,0,1.]); U=lambda *a:rg.uniform(*a)
def frame(d): d=unit(np.array(d,float)); a=np.cross(d,[0,0,1.]) if abs(d[2])<.95 else np.cross(d,[1.,0,0]); a=unit(a); return d,a,np.cross(d,a)
def cup(part,c,d,prof,k=14,th=.004,lobe=0,la=.0,ruf=0.,rn=5,ph=0.): # a bell, a cap, a jar: profile of (radius, along d)
    d,e,f=frame(d); a=np.linspace(0,2*pi,k+1)[None]; v=np.linspace(0,1,len(prof))[:,None]; R=np.array([q[0] for q in prof])[:,None]*(1+la*np.cos(a*lobe+ph)*v**2 if lobe else 1.)*np.ones_like(a); H=np.array([q[1] for q in prof])[:,None]+ruf*np.sin(a*rn+ph)*v**3; P=np.array(c,float)+(R*np.cos(a))[...,None]*e+(R*np.sin(a))[...,None]*f+H[...,None]*d; b.sheet(part,P,th*np.ones_like(R),'root',1.,np.stack(np.broadcast_arrays(v,a/2/pi),-1)); return P
def stem(part,P,r0,r1,k=5,n=8): T=path(P,n); b.tube(part,T,np.linspace(r0,r1,n),k,'root'); return T
if W=='a':
    b.kind('fern') # it has been here longer than the ground
    for i in range(6):
        a=i*2.4; o=A2(a); L=U(.75,1.05); T=path([o*.03,o*.16*L+Z*.42*L,o*.48*L+Z*.66*L,o*.86*L+Z*.50*L,o*1.02*L+Z*.26*L],22); b.tube('fern.stem',T,np.linspace(.016,.003,22),5,'root'); sd=np.array([-o[1],o[0],0])
        for k in range(4,21):
            t=k/21; l=.30*L*math.sin(pi*min(1,t*1.05)**.72)**.8+.02; d=unit(T[min(21,k+1)]-T[k-1]); up=unit(np.cross(sd,d)); up=up if up[2]>0 else -up
            for g in(-1,1): leaf('fern',T[k],sd*g+d*.42,up,l,l*.17,-.55,4,3,.05,.003,2.,.9,.25)
    for i in range(2): a=1.1+i*2.6; o=A2(a); th=np.linspace(0,9.5,34); r=.10*np.exp(-th*.17); c=o*.14+Z*(.44+.12*i); S_=np.array([c+o*(.10-r[q]*math.cos(th[q]))+Z*r[q]*math.sin(th[q]) for q in range(34)]); T=np.concatenate([path([o*.03,o*.08+Z*.2,S_[0]-Z*.02],8)[:-1],S_]); b.tube('fern.curl',T,np.linspace(.015,.006,len(T)),5,'root')
    b.close(); b.kind('bells') # they ring when nobody is listening, she thinks
    for i,(a,h) in enumerate([(0,1.),(2.2,.74),(4.3,.55)]):
        o=A2(a); T=stem('bells.stem',[o*.03,o*.08+Z*h*.55,o*.20+Z*h*.92,o*.44+Z*h*.94,o*.60+Z*h*.76],.013,.005,5,20); sd=np.array([-o[1],o[0],0])
        for k in range(7-i): q=T[8+int(k*1.75)]; g=(-1)**k; c=q+sd*g*.035-Z*.03; r=.058-.003*k; stem('bells.stem',[q,q+sd*g*.03+Z*.01,c+Z*.01],.004,.003,4,4); cup('bells',c,-Z+sd*g*.12,[(r*.12,0),(r*.62,r*.18),(r*.86,r*.75),(r*.80,r*1.4),(r*1.12,r*1.95),(r*1.42,r*2.15)],15,.003,5,.16,-.006,5,k); b.ball('bells.tongue',c-Z*r*1.45,r*.24,8,6,'root',1.,(1,1,1.6))
    [leaf('bells.leaf',(0,0,.01),A2(i*1.26+.4)+Z*.8,Z,U(.38,.55),.05,.9,8,4,.05,.004,2.,.95,.35) for i in range(5)]
    b.close(); b.kind('lampseed') # what the trees upstairs have dropped
    for i,(x,y,r) in enumerate([(0,0,.20),(.36,.12,.145),(-.26,.24,.16),(-.18,-.30,.12),(.20,-.30,.13)]):
        tl=unit(np.array([U(-.6,.6),U(-.6,.6),1.])); c=np.array([x,y,r*.55]); a=np.linspace(0,2*pi,21)[None]; v=np.linspace(0,1,9)[:,None]; d,e,f=frame(tl); rr=r*np.sin(np.clip(v*.97+.02,0,1)*pi)**.62*(1-.15*v)*(1+.13*np.abs(np.cos(a*2.5))**3); hh=r*(1.15*v*2-1.1); P=c+(rr*np.cos(a))[...,None]*e+(rr*np.sin(a))[...,None]*f+hh[...,None]*d; b.sheet('lampseed',P,.004*np.ones_like(rr),'root',1.,np.stack(np.broadcast_arrays(v,a/2/pi),-1)); b.ball('lampseed.pip',c,r*.44,12,8,'root'); stem('lampseed.stem',[c+d*r*1.18,c+d*r*1.4+e*r*.1,c+d*r*1.6+e*r*.4],.012,.007,5,5)
    [leaf('bells.leaf',(U(-.3,.3),U(-.3,.3),.01),A2(i*1.7)+Z*.12,Z,.24,.075,.3,5,4,.08,.003,2.,1.,.2) for i in range(4)]
    b.close(); b.kind('vine') # comes down to see
    for i in range(5):
        a=i*2.4; q=A2(a)*.09*math.sqrt(i); h=U(.9,1.7); T=path([q+Z*.03,q+A2(a+1)*.09-Z*h*.33,q+A2(a+2.4)*.08-Z*h*.68,q+A2(a+.5)*.13-Z*h],24); b.tube('vine.stem',T,np.linspace(.010,.004,24),4,'root')
        for k in range(2,24,2): g=a+k*2.0; leaf('vine',T[k],A2(g)+Z*.1,Z,U(.09,.15)*(1.1-.5*k/24),.055*(1.1-.4*k/24),.9,5,4,.04,.003,1.,.95,.3)
        if i<4: c=T[-1]; [leaf('vine.star',c,A2(j*1.257+i)*.9-Z*.5,-Z,.075,.022,-.5,4,3,.0,.003,1.,1.,.2) for j in range(5)]; b.ball('vine.eye',c-Z*.012,.017,8,6,'root')
    b.close(); b.kind('cap') # a family
    for i in range(8):
        a=i*2.4; q=.10*math.sqrt(i)*1.45; h=U(.14,.52)*(1.2 if i==0 else 1); r=U(.06,.12)*(1.35 if i==0 else 1); T=stem('cap.stem',[A2(a)*q-Z*.02,A2(a)*q*1.1+Z*h*.6,A2(a)*q*1.3+Z*h],r*.26,r*.17,7,7); c=T[-1]; tl=unit(Z+A2(a)*.22); cup('cap',c-tl*r*.30,tl,[(r*1.0,-.06*r),(r*1.03,.08*r),(r*.92,.34*r),(r*.66,.62*r),(r*.30,.80*r),(.001,.86*r)][::-1],18,.004,0,0,.0); cup('cap.gill',c-tl*r*.32,tl,[(r*.18,.30*r),(r*.55,.20*r),(r*.96,-.03*r)],36,.002,18,.0,.10*r,18)
    b.close(); b.kind('veilcap') # dressed for something
    for i,(x,y,h,r) in enumerate([(0,0,.95,.15),(.36,.10,.58,.10)]):
        c=np.array([x,y,0.]); stem('veilcap.stem',[c-Z*.02,c+Z*h*.5+A2(i)*.03,c+Z*h],r*.36,r*.26,10,9); b.ball('veilcap.egg',c+Z*r*.25,r*.62,14,8,'root',1.,(1,1,.75)); cup('veilcap',c+Z*(h-.13*h),Z,[(r*.98,-.02),(r*1.02,.02),(r*.84,r*.75),(r*.52,r*1.25),(r*.20,r*1.42),(r*.10,r*1.36)][::-1],18,.006); n=20
        for g in(-1,1):
            for j in range(n):
                t=np.linspace(0,1,9); an=j/n*2*pi+g*t*1.15; R=r*(.55+1.55*np.sin(t*1.45)**1.2); hz=h*(.86-.62*t); b.tube('veilcap.lace',np.stack([x+R*np.cos(an),y+R*np.sin(an),hz],1),np.linspace(.007,.0045,9),3,'root')
    b.close(); b.kind('pin') # what moss does when it is pleased
    for i in range(16): a=i*2.4; q=A2(a)*.075*math.sqrt(i); h=U(.45,1.0); T=stem('pin.stem',[q,q*1.15+Z*h*.6,q*1.35+Z*h,q*1.5+A2(a+1)*.05+Z*(h-.012)],.0055,.0035,4,9); d=unit(T[-1]-T[-2]-Z*.5); b.tube('pin.cap',np.array([T[-1]+d*l for l in(0,.03,.065,.095,.105)]),np.array([.008,.021,.024,.017,.004]),7,'root'); b.spike('pin.hood',T[-1]+d*.10,T[-1]+d*.145,.010,(0,0,0),5,3,'root')
    for i in range(12): a=i*2.4; q=A2(a)*.09*math.sqrt(i); [leaf('pin.star',q+Z*.02,A2(a+j*1.05)+Z*.7,Z,.10,.013,.4,4,3,0,.003,1.,1.) for j in range(6)]
    b.close(); b.kind('orchid') # somebody's face, nearly
    T=stem('orchid.stem',[(0,0,0),(.03,0,.35),(.10,.02,.74),(.28,.03,.98),(.50,.02,1.0)],.015,.006,6,22); [leaf('orchid.leaf',(0,0,.01),A2(i*2.1)+Z*.45,Z,.42,.085,.9,8,5,.03,.007,1.,1.,.35) for i in range(3)]
    for k in range(5):
        q=T[9+k*3]; g=(-1)**k; n_=unit(np.array([.25,g*.9,-.12+.1*k])); c=q+n_*.07; b.tube('orchid.stem',path([q,q+n_*.04+Z*.012,c],5),np.linspace(.005,.004,5),4,'root'); d,e,f=frame(n_); e=unit(np.cross(d,Z)); f=np.cross(e,d); f=f if f[2]>0 else -f; s_=.155-.012*k
        for an,L_,w_ in((90,1.,.24),(210,.92,.22),(330,.92,.22)): leaf('orchid',c,e*math.cos(math.radians(an))+f*math.sin(math.radians(an))+d*.18,d,s_*L_,s_*w_,-.5,7,5,.03,.004,1.,1.,.3)
        for an in(24,156): leaf('orchid.wing',c+d*.004,e*math.cos(math.radians(an))+f*math.sin(math.radians(an))+d*.12,d,s_*1.05,s_*.44,-.35,8,6,.07,.004,2.,1.,.25)
        leaf('orchid.lip',c+d*.01,-f+d*.75,d,s_*.85,s_*.30,.9,8,6,.10,.004,2.5,.92,.6); b.ball('orchid.tooth',c+d*.030+f*.006,s_*.10,9,7,'root',1.,(1,1,1.3))
    b.close(); b.kind('reed') # cut to length, by whom
    for i in range(8):
        a=i*2.4; q=A2(a)*.105*math.sqrt(i); h=U(.5,1.25); n=26; t=np.linspace(0,1,n); ln=A2(a)*.10; T=q+Z*h*t[:,None]+ln*(t**2)[:,None]; r=.034*U(.8,1.15); nd=np.exp(-((np.abs((t*5)%1-.5)-.5)/.07)**2); b.tube('reed',T,r*(1-.15*t)*(1+.22*nd),9,'root'); cup('reed.mouth',T[-1],Z+ln,[(r*.98,.0),(r*.62,.004),(r*.50,-.05)],9,.002)
        if i%2==0: leaf('reed.leaf',T[16],A2(a+2)+Z*.9,Z,.34,.022,1.1,8,3,.03,.003,1.5,.9,.3)
    b.close(); b.kind('horn') # a wind instrument with nobody at it
    for i,(x,y,h,r,l) in enumerate([(0,0,.85,.23,.25),(.22,.16,.55,.16,.5),(-.22,.10,.40,.12,-.4),(.05,-.22,.30,.10,.3)]):
        c=np.array([x,y,0.]); d=unit(Z+A2(i*2.)*l); pr=[(r*.16,-.02),(r*.15,h*.30),(r*.22,h*.58),(r*.42,h*.80),(r*.74,h*.93),(r*1.02,h*.97),(r*1.12,h*.93)]; cup('horn',c,d,pr,26,.008,7,.10,.02*r/.2,9,i)
    b.close(); b.kind('rootlet') # and drinks
    for i in range(7):
        a=i*2.4; h=U(.5,1.4); q=A2(a)*.06*i**.5; T=path([q+Z*.05,q+A2(a+1)*.10-Z*h*.35,q+A2(a+2.2)*.05-Z*h*.7,q+A2(a+.6)*.13-Z*h],16); b.tube('rootlet',T,np.linspace(.030,.004,16)*U(.5,1.),6,'root'); b.ball('rootlet.drop',T[-1]-Z*.014,.017,9,7,'root',1.,(1,1,1.3))
        for k in range(6): f_=3+int(k*2); c=T[f_]; g=a+k*2.1; l=U(.10,.28); b.tube('rootlet.hair',path([c,c+A2(g)*l*.5-Z*l*.25,c+A2(g+.4)*l*.8-Z*l],5),np.linspace(.006,.002,5),3,'root')
    b.close(); b.kind('ear') # it is only a fungus
    for i in range(8):
        a=i*2.4; q=A2(a)*.11*math.sqrt(i); r=U(.09,.19); d=unit(Z+A2(a)*.9); e=A2(a+pi/2); th=np.linspace(-.1,1.1,11)[None]; v=np.linspace(0,1,6)[:,None]; rr=r*(v**.8)*(1+.08*np.sin(th*11+i)); an=th*pi; P=q+Z*.0+(rr*np.cos(an))[...,None]*e+(rr*np.sin(an)*1.1)[...,None]*d+((.35*r*v**2+.02*np.sin(th*16)*v))[...,None]*np.cross(e,d); b.sheet('ear',P,(.014-.010*v)*np.ones_like(rr),'root',1.,np.stack(np.broadcast_arrays(v,th),-1))
    b.close(); b.kind('bloom') # all at once
    T=stem('bloom.stem',[(0,0,0),(.03,.02,.3),(.02,.0,.62)],.014,.012,6,8); c=T[-1]; [leaf('bloom.leaf',T[2+i],A2(i*2.3)+Z*.6,Z,.26,.07,.8,7,5,.05,.004,2.,.95,.35) for i in range(3)]
    for r_,(n,L_,op,w_) in enumerate([(8,.30,1.15,.085),(8,.25,.72,.075),(6,.18,.36,.060)]): [leaf('bloom',c+Z*.01*r_,A2(i*2*pi/n+r_*.4)*op+Z*(1.35-op*.8),Z,L_,w_,.75-.2*r_,8,5,.06,.004,2.,.95,.35) for i in range(n)]
    for i in range(12): a=i*2.4; d=unit(A2(a)*.45+Z); b.tube('bloom.thread',np.array([c,c+d*.09,c+d*.17+A2(a)*.02]),np.array([.004,.003,.003]),4,'root'); b.ball('bloom.gold',c+d*.175+A2(a)*.02,.012,7,5,'root')
    b.close(); b.kind('clock') # do not breathe on it
    T=stem('clock.stem',[(0,0,0),(.05,.02,.4),(.03,.0,.85)],.012,.009,6,10); c=T[-1]; b.ball('clock.heart',c,.030,10,7,'root'); [leaf('fern',(0,0,.01),A2(i*1.257)+Z*.18,Z,.34,.05,.3,9,4,.18,.004,4.,1.,.2) for i in range(5)]
    for i in range(54):
        z=1-2*(i+.5)/54; a=i*2.39996; d=np.array([math.sqrt(1-z*z)*math.cos(a),math.sqrt(1-z*z)*math.sin(a),z]); q=c+d*.165; b.tube('clock.stalk',np.array([c+d*.03,q]),np.array([.0022,.0016]),3,'root'); _,e,f=frame(d)
        for j in range(5): g=j*1.257+i; b.tube('clock',np.array([q,q+d*.022+(e*math.cos(g)+f*math.sin(g))*.045]),np.array([.0024,.0008]),3,'root')
    b.close()
else:
    b.kind('eyegrass') # turns to look
    for i in range(24): a=i*2.4; q=A2(a)*.070*math.sqrt(i); leaf('eyegrass',q,A2(a)*U(.05,.35)+Z,A2(a),U(.55,1.05),U(.010,.017),U(.2,1.0),7,3,.03,.003,1.5,.6)
    for i in range(4): a=.7+i*1.6; o=A2(a); h=U(.62,.98); T=stem('eyegrass.stalk',[o*.08,o*.12+Z*h*.6,o*.20+Z*h],.007,.005,4,9); d=unit(o*.9+Z*.25); c=T[-1]+d*.02; b.ball('eyegrass.eye',c,.044,16,11,'root',1.,(1,1,1),d); [leaf('eyegrass.lid',c-d*.030+Z*g*.014,d+Z*g*.62,Z*g,.080,.042,.95,6,6,0,.003,1.,1.,.5) for g in(-1,1)]
    b.close(); b.kind('tendril') # feels about
    for i in range(6):
        a=i*2.4; o=A2(a); h=U(.4,.9); t=np.linspace(0,1,40); an=t*t*U(16,26)+a; r=.02+.055*np.clip((t-.35)/.3,0,1)*(1.15-t); T=o*.05*i**.5+Z*(h*t**.9)[:,None]+o*(t*t*.35)[:,None]+np.stack([r*np.cos(an),r*np.sin(an),0*t],1); b.tube('tendril',T,np.linspace(.013,.003,40),4,'root')
    [leaf('tendril.leaf',(0,0,.01),A2(i*1.8)+Z*.7,Z,.30,.08,.8,6,5,.06,.004,2.,.95,.3) for i in range(4)]
    b.close(); b.kind('pitcher') # mind the step
    for i,(x,y,h,r) in enumerate([(0,0,.62,.115),(.30,.10,.42,.085),(-.20,.24,.34,.070),(-.10,-.27,.26,.058)]):
        c=np.array([x,y,.02]); o=A2(i*1.9+.5); d=unit(Z+o*.16); f=d; pr=[(.006,0),(r*.45,h*.05),(r*.80,h*.18),(r*.98,h*.36),(r*.92,h*.58),(r*.66,h*.80),(r*.74,h*.93),(r*.98,h*1.0)]; P=cup('pitcher',c,d,pr,20,.005); a=np.linspace(0,2*pi,41)[None]; v=np.linspace(-1,1,5)[:,None]; dd,e,g=frame(d); R=r*(1.0+.16*(1-v*v)+.02*np.sin(a*40)*(1-v*v))+.0; H=h*1.0+v*r*.20+0*a; b.sheet('pitcher.lip',c+(R*np.cos(a))[...,None]*e+(R*np.sin(a))[...,None]*g+H[...,None]*d,.006*np.ones_like(R),'root',1.,np.stack(np.broadcast_arrays((v+1)/2,a/2/pi),-1))
        back=-o; k=c+d*h*1.02+back*r*1.0; leaf('pitcher.lid',k,o*.9+Z*.75,Z,r*2.5,r*1.05,.7,9,7,.04,.005,1.5,1.,.35); stem('pitcher.neck',[c+d*h*.93+back*r*.8,k-Z*.01+back*.015,k+o*.01],.010,.008,5,5); [leaf('pitcher.lid',c+d*h*.10+o*r*.6*0+(e if g_>0 else -e)*r*.5,Z+(e if g_>0 else -e)*.3,(e if g_>0 else -e),h*.75,r*.20,.2,7,3,.05,.004,3.,1.) for g_ in(-1,1)]
    b.close(); b.kind('cane') # was not here a minute ago
    for i in range(4):
        a=i*1.7; o=A2(a); h=U(.55,.95); L=U(.9,1.4); T=path([o*.05-Z*.03,o*.15+Z*h*.7,o*L*.5+Z*h,o*L*.85+Z*h*.55,o*L+Z*.0],26); b.tube('cane',T,np.linspace(.030,.011,26),7,'root'); sd=np.array([-o[1],o[0],0])
        for k in range(2,25): g=k*2.4; q=T[k]; d=unit(T[min(25,k+1)]-T[k-1]); _,e,f=frame(d); n_=e*math.cos(g)+f*math.sin(g); b.spike('cane.thorn',q+n_*.01,q+n_*U(.055,.10)-d*.035,.017,-d*.012,5,4,'root',flat=1.6,up=d)
        for k in(6,10,14,18): leaf('cane.leaf',T[k],sd*(-1)**k+Z*.3,Z,.17,.055,.7,6,5,.10,.004,3.,.95,.3)
    b.close(); b.kind('silk') # hangs, and is not a curtain
    for i in range(12):
        a=i*2.4; q=A2(a)*.10*math.sqrt(i); h=U(.6,1.7); T=path([q+Z*.02,q+A2(a+1)*.03-Z*h*.5,q+A2(a+2)*.05-Z*h],10); b.tube('silk',T,np.linspace(.0045,.003,10),3,'root'); [b.ball('silk.drop',T[k]-Z*.01,U(.008,.018),7,6,'root',1.,(1,1,1.25)) for k in range(2,10,2+i%2)]
    for i in range(3): e=A2(i*1.1)*.34; v=np.linspace(0,1,9)[:,None]; u=np.linspace(-1,1,7)[None]; h=U(.5,.9); P=(e*1)[None,None]*u[...,None]*(1-.35*v)[...,None]+Z*(-(h*v*(1-.45*u*u)))[...,None]+np.cross(e,Z)*(.2*np.sin(u*2+v*3+i))[...,None]; b.sheet('silk.sheet',P,.002*np.ones_like(u*v),'root',1.,np.stack(np.broadcast_arrays(np.abs(u),v),-1))
    b.close(); b.kind('cocoon') # occupied
    b.tube('cocoon.rope',path([(0,0,.03),(.02,.01,-.3),(0,0,-.52)],9),np.r_[np.linspace(.03,.010,5),np.linspace(.010,.028,4)],6,'root'); t=np.linspace(0,1,17); b.tube('cocoon',np.stack([.02*np.sin(t*5),.015*np.cos(t*4),-.50-1.0*t],1),.18*np.sin(np.clip(t*.94+.05,0,1)*pi)**.55*(1+.10*np.sin(t*21))*(1.05-.25*t),16,'root')
    for i in range(5): an=np.linspace(0,14+i,44)+i*1.3; t=np.linspace(.06,.94,44); r=.19*np.sin(np.clip(t*.94+.05,0,1)*pi)**.55*(1.05-.25*t)*(1+.10*np.sin(t*21)); b.tube('cocoon.thread',np.stack([.02*np.sin(t*5)+r*np.cos(an),.015*np.cos(t*4)+r*np.sin(an),-.50-1.0*t],1),np.full(44,.005),3,'root')
    b.close(); b.kind('hands') # it has nearly got the thumbs
    for i in range(6):
        a=i*2.4; q=A2(a)*.16*math.sqrt(i); h=U(.30,.62); fc=A2(a+U(-.6,.6)); T=stem('hands.stem',[q-Z*.02,q*1.05+Z*h*.55,q*1.1+fc*.02+Z*h],.020,.024,7,7); c=T[-1]; e=np.cross(Z,fc); s_=U(.8,1.15); th=np.linspace(0,1,6)[:,None]; w=np.linspace(-1,1,7)[None]; P=c+e*(w*(.034+.030*th)*s_)[...,None]+Z*(th*.115*s_)[...,None]+fc*(.012*(1-w*w)*s_+.0*th)[...,None]; b.sheet('hands',P,(.028*np.sqrt(np.clip(1-w*w*.9,.05,1))*s_)*np.ones_like(th),'root',1.,np.stack(np.broadcast_arrays(np.abs(w),th),-1)); base=c+Z*.105*s_
        for j,(x,L_,sp) in enumerate([(-.055,.100,-.22),(-.020,.125,-.06),(.018,.122,.06),(.052,.098,.20)]): d0=unit(Z+e*sp); p=base+e*x*s_; cu=U(.05,.5); p1=p+d0*L_*.42*s_; d1=unit(d0*math.cos(cu)+fc*math.sin(cu)); p2=p1+d1*L_*.33*s_; d2=unit(d0*math.cos(cu*2)+fc*math.sin(cu*2)); p3=p2+d2*L_*.27*s_; b.tube('hands',path([p-d0*.02,p,p1,p2,p3],11),np.r_[np.linspace(.0135,.0125,8),[.011,.008,.003]]*s_,7,'root')
        g=1 if i%2 else -1; p=c+e*g*.040*s_+Z*.03*s_; d0=unit(e*g+Z*.75+fc*.3); b.tube('hands',path([p,p+d0*.05*s_,p+d0*.075*s_+Z*.030*s_,p+d0*.08*s_+Z*.055*s_],9),np.r_[np.linspace(.016,.013,6),[.011,.008,.003]]*s_,7,'root'); [leaf('hands.leaf',T[2],A2(a+g_)+Z*.3,Z,.16,.045,.6,5,4,.05,.004,1.,1.,.3) for g_ in(1.4,-1.6)]
    b.close(); b.kind('sundew') # it is not dew
    for i in range(6):
        a=i*2.4; o=A2(a); L=U(.45,.75); up=.9 if i<3 else .35; T=path([o*.02,o*.18*L+Z*.30*L*up*2,o*.55*L+Z*.55*L*up*2],10); b.tube('sundew.stem',T,np.linspace(.013,.010,10),5,'root'); c=T[-1]; d=unit(T[-1]-T[-3]); e=unit(np.cross(d,Z)); n_=np.cross(e,d); n_=n_ if n_[2]>0 else -n_; R=.105; th=np.linspace(0,1,6)[:,None]; w=np.linspace(-1,1,7)[None]; P=c+d*(th*R*2.1)[...,None]+e*(w*R*np.sin(np.clip(th*.93+.05,0,1)*pi)**.6)[...,None]+n_*(.03*w*w-.02*np.sin(th*pi))[...,None]; b.sheet('sundew',P,.014*np.ones_like(th*w),'root',1.,np.stack(np.broadcast_arrays(np.abs(w),th),-1))
        for k in range(18): u=math.sqrt((k+.5)/18); g=k*2.4; x=u*math.cos(g); y=u*math.sin(g); p=c+d*(R*1.05+y*R*.98)+e*x*R*.95; l=.045+.075*u; q=p+n_*l*(1.05-.55*u)+(d*y+e*x)*l*u*1.1; b.tube('sundew.arm',path([p,p+(q-p)*.55+n_*.012,q],5),np.linspace(.0045,.0032,5),4,'root'); b.ball('sundew.dew',q,U(.011,.017),9,7,'root')
    b.close(); b.kind('podhead') # they rattle, on the beat
    for i in range(7): a=i*2.4; q=A2(a)*.12*math.sqrt(i); h=U(.45,1.0); T=stem('podhead.stem',[q,q*1.1+Z*h*.6,q*1.3+Z*h],.009,.010,5,8); r=U(.050,.078); c=T[-1]; cup('podhead',c-Z*.005,Z,[(r*.18,0),(r*.7,r*.28),(r*1.0,r*.95),(r*.90,r*1.65),(r*.52,r*2.05),(r*.55,r*2.15)],18,.004,9,.05); cup('podhead.crown',c+Z*r*2.08,Z,[(.001,r*.18),(r*.45,r*.14),(r*.80,r*.05),(r*.95,-r*.06)],18,.006,9,.13); leaf('podhead.leaf',T[2],A2(a+1)+Z*.6,Z,.26,.05,.9,7,4,.20,.004,4.,1.,.2)
    b.close(); b.kind('amber') # there is something in this one
    def blobs(L):
        def f(x,y,z):
            d=99.
            for (cx,cy,cz,r,s) in L: d=smin(d,np.sqrt((x-cx)**2+(y-cy)**2+((z-cz)/s)**2)-r,.05)
            return np.maximum(d+.004*noise(x,y,z,9.,3),-z-.03)
        return f
    b.sculpt('amber',blobs([(0,0,.10,.17,1.1),(.02,.01,.36,.10,1.6),(.03,.0,.60,.05,1.8),(.27,.10,.06,.12,.9),(-.22,.15,.05,.13,.9),(-.10,-.24,.05,.11,.9),(.27,.11,.20,.05,1.5),(.12,-.17,.03,.09,.8)]),(-.45,-.42,-.05),(.48,.36,.76),.016,1900,w='root'); [b.ball('amber.bub',(U(-.2,.2),U(-.2,.2),U(.06,.3)),U(.008,.02),7,5,'root') for _ in range(10)]
    b.close(); b.kind('grey') # soft, and best left
    for i in range(44): a=i*2.4; q=A2(a)*.055*math.sqrt(i); h=U(.18,.62); T=path([q,q*1.1+Z*h*.6,q*1.3+A2(a+1)*.05+Z*h],6); b.tube('grey.hair',T,np.linspace(.0035,.0022,6),3,'root'); b.ball('grey.head',T[-1],U(.010,.020),7,5,'root')
    b.close(); b.kind('petals') # dropped
    for i in range(11): a=i*2.4; q=A2(a)*.17*math.sqrt(i); leaf('petals',q+Z*(.015+.012*(i%3)),A2(a*1.7)+Z*U(.02,.3),Z,U(.20,.34),U(.07,.12),U(-.5,.9),7,5,.10,.004,1.5,.95,U(.1,.5))
    b.close(); b.kind('samara') # came down spinning
    for i in range(6):
        a=i*2.4; q=A2(a)*.17*math.sqrt(i); tl=unit(Z+A2(a+1)*U(.1,.9)); r=U(.035,.055); b.ball('samara.nut',q+Z*r*.7,r,12,8,'root',1.,(1,.8,1.1)); leaf('samara',q+Z*r*1.3,tl,A2(a+2.2),U(.42,.72),.085,.35,10,5,.05,.004,2.,.85,.15)
    b.close(); b.kind('sapweed') # drinks from the river
    for i in range(7):
        a=i*2.4; q=A2(a)*.07*math.sqrt(i); L=U(.45,.95); d=unit(A2(a)*U(.2,.6)+Z); up=unit(A2(a)-d*np.dot(A2(a),d)); cu=U(.4,1.1); leaf('sapweed',q,d,A2(a),L,.032,cu,10,4,.14,.006,3.,1.,.2)
        for k in range(3): v=.35+.22*k; c=q+d*L*math.sin(v*cu)/cu+up*L*(1-math.cos(v*cu))/cu; r=U(.022,.042); g=A2(a+pi/2)*(-1)**k; b.tube('sapweed.stalk',np.array([c,c+g*r*.7+Z*r*.3]),np.array([.005,.004]),4,'root'); b.ball('sapweed.bulb',c+g*r*1.15-Z*r*.1,r,12,8,'root',1.,(1,1,1.2))
    b.close()
def paint(T):
    q=Shade(T); K,B,s,t,z,big,med,fine,wr,d1,d2,ci,g1,P=q.K,q.B,q.s,q.t,q.z,q.big,q.med,q.fine,q.wr,q.d1,q.d2,q.ci,q.g1,q.P; vein=np.maximum(np.exp(-(s/.07)**2),.6*np.exp(-((np.abs((t*8-s*1.6)%1-.5)-.5)/.11)**2)); rim=ss(.72,1.,s)
    if W=='a':
        x=mix(B('0f3a34'),hx('3f9a72'),t); x=lay(x,'7fe0b0',vein*.4); x=lay(x,'c060a0',ss(.75,1.,t)*.75); K('fern',x,.001*(1-vein),.4,.55*ss(.72,1.,t)+.10*vein,.8); K('fern.stem',mix(B('3a1c30'),hx('7a4a5a'),s),.001*wr,.5,None,.3); x=mix(B('4a7a4a'),hx('b8e078'),s); x=lay(x,'e890b8',ss(.6,1.,s)*.8); K('fern.curl',x,.0015*np.sin(s*160),.45,.5*ss(.45,1.,s),.7)
        K('bells.stem',mix(B('24443a'),hx('6a4a6a'),s),None,.45,None,.4); x=mix(B('f2e8ff'),hx('a070e0'),ss(.35,1.,s)); x=lay(x,'ff9ac0',.35*(.5+.5*np.cos(t*5*6.283))*s); x=lay(x,'5a2a9a',(.5+.5*np.cos(t*30*6.283))**8*.35); K('bells',x,.0006*np.sin(t*190),.3,.25+.55*(1-s),.95); K('bells.tongue','ffe8b0',None,.4,1.); x=mix(B('16443c'),hx('4a8a5a'),t); x=lay(x,'a8e0b8',vein*.45); K('bells.leaf',x,.001*vein,.35,None,.6)
        rb=(.5+.5*np.cos(t*5*6.283))**3; nt=ss(.16,.02,d2-d1); x=mix(B('ff8a2a'),hx('ffd070'),ss(-.3,.5,med)); x=lay(x,'c03a1a',ss(.7,1.,s)*.6+ss(.25,.0,s)*.5); x=lay(x,'8a2a18',np.maximum(rb*.8,nt*.6)); K('lampseed',x,.002*np.maximum(rb,nt),.45,(.32+.35*np.sin(np.clip(s,0,1)*pi))*(1-.6*np.maximum(rb,nt)),1.); K('lampseed.pip','fff0c0',None,.3,1.); K('lampseed.stem',mix(B('3a5a34'),hx('8a5a3a'),s),None,.6)
        K('vine.stem',mix(B('2a3a2a'),hx('5a7a4a'),s),.001*wr,.6,None,.3); x=mix(B('1a4a3a'),hx('58a060'),t); x=lay(x,'c8f0a0',vein*.45); x=lay(x,'9a4a7a',ss(.25,.6,big)*.5); K('vine',x,.0008*vein,.4,.03*vein,.8); K('vine.star',mix(B('fff4e0'),hx('ff9ad0'),t),None,.4,.6,.9); K('vine.eye','ffe070',None,.4,1.)
        x=mix(B('e88a5a'),hx('b83a5a'),ss(.1,.9,s)); x=lay(x,'ffe8c8',ss(.12,.06,d1)*(ci>.55)*.9); x=lay(x,'fff0d8',ss(.90,1.,s)*.6); K('cap',x,.002*ss(.12,.06,d1)*(ci>.55)+.0006*np.sin(t*150)*s,.22,.10*ss(.85,1.,s),.6); K('cap.gill',mix(B('ffd8b0'),hx('f0a0a8'),s),.0015*np.sin(t*18*6.283),.6,.42*ss(0.,.8,s),.9); K('cap.stem',mix(B('f0dcc8'),hx('c88a78'),ss(.5,.0,s)),.001*np.sin(t*70),.55,.05,.6)
        x=mix(B('6a4a3a'),hx('b89a6a'),1-g1); x=lay(x,'3a2a2a',ss(.10,.0,d1)*.8); K('veilcap',x,.005*ss(.0,.14,d2-d1),.4,None,.3); K('veilcap.stem','f8f0e0',-.003*ss(.12,.0,d1),.6,.05,.7); K('veilcap.lace','fff8ea',None,.55,.30,.9); K('veilcap.egg',mix(B('d8b8b0'),hx('9a6a7a'),ss(-.3,.4,med)),.001*wr,.4,None,.5)
        K('pin.stem',mix(B('5a2a2a'),hx('e07a4a'),s),None,.35,.03,.6); K('pin.cap',mix(B('8ab04a'),hx('e8c850'),s),.0004*fine,.4,.18,.7); K('pin.hood','ffb070',None,.4,.55,.7); x=mix(B('1c4a34'),hx('7ac878'),t); K('pin.star',x,None,.5,.03,.7)
        K('orchid.stem',mix(B('34543a'),hx('7a4a5a'),s),None,.4,None,.3); x=mix(B('1a4038'),hx('3a7a58'),t); K('orchid.leaf',x,.001*np.exp(-(s/.08)**2),.25,None,.4); sp=ss(.13,.06,d1); x=mix(B('fff0f4'),hx('f2a8c8'),t); x=lay(x,'8a1c4a',sp*.85*ss(.95,.4,t)); K('orchid',x,.0006*np.sin(s*22),.35,.04,.9); x=mix(B('fff4ea'),hx('f8c0d0'),ss(.3,1.,s)); x=lay(x,'b02a6a',(.5+.5*np.cos(s*40))**5*.5*ss(1.,.3,t)); K('orchid.wing',x,.0006*np.sin(s*30),.35,.05,.9); x=mix(B('ffd040'),hx('d02060'),ss(.12,.55,t)); x=lay(x,'5a0a2a',sp*.8); K('orchid.lip',x,.001*np.sin(s*24),.3,.10*ss(.3,.0,t),.8); K('orchid.tooth','fff6d0',None,.25,.15,.7)
        nd=np.exp(-((np.abs((s*5)%1-.5)-.5)/.06)**2); x=mix(B('2a6a5a'),hx('9ac88a'),ss(-.4,.5,fbm(P*np.array([1,1,.12],F),22,33))); x=lay(x,'3a2030',nd*.8); x=lay(x,'e8d890',ss(.92,1.,s)*.8); K('reed',x,.0015*np.sin(t*120)+.002*nd,.3,None,.3); K('reed.mouth',mix(B('d8c080'),hx('1a1410'),s),None,.6,.0,.2); K('reed.leaf',mix(B('2a6a4a'),hx('9ab85a'),t),.0008*np.sin(s*24),.45,None,.7)
        rl=(.5+.5*np.cos(t*21*6.283)); x=mix(B('5a2a6a'),hx('f0a0a0'),ss(.1,.85,s)); x=lay(x,'ffe0b8',ss(.80,1.,s)*.7); x=lay(x,'3a1a4a',rl*.35); K('horn',x,.003*rl,.35,.16*ss(.55,1.,s),.8)
        x=mix(B('7a5a4a'),hx('d8c0a0'),ss(-.4,.4,fbm(P*np.array([1,1,.2],F),16,3))); K('rootlet',x,.004*wr,.7,None,.3); K('rootlet.hair','e0d0b8',None,.8,.02,.6); K('rootlet.drop','a0f0e0',None,.05,.75,.9)
        bd=.5+.5*np.sin(s*30+med*2.5); x=mix(B('c87a5a'),hx('f0c0a0'),bd); x=lay(x,'8a4a6a',ss(.35,.0,s)*.8); x=lay(x,'fff0dc',ss(.88,1.,s)*.8); K('ear',x,.002*bd,.38,.16*ss(.85,1.,s),.9)
        K('bloom.stem',mix(B('2a5a40'),hx('7a5a5a'),s),None,.5,None,.3); K('bloom.leaf',lay(mix(B('1c5040'),hx('4a9a68'),t),'b8f0c0',vein*.4),.001*vein,.38,None,.7); x=mix(B('ffe890'),hx('ff7a9a'),ss(.05,.6,t)); x=lay(x,'c04ad0',ss(.55,1.,t)*.75); x=lay(x,'fff6f0',(.5+.5*np.cos(s*26))**6*.35); K('bloom',x,.0007*np.sin(s*26),.35,.22*ss(.5,.0,t)+.08,1.); K('bloom.thread','fff0c0',None,.5,.3,.7); K('bloom.gold','ffc830',None,.6,.9)
        K('clock.stem',mix(B('4a6a4a'),hx('b08a7a'),s),None,.5,.02,.5); K('clock.heart',mix(B('8a5a3a'),hx('e8c890'),ss(.2,.0,d1)),None,.7,.2); K('clock.stalk','f0e8d8',None,.6,.12,.8); K('clock','fffaf0',None,.7,.55,.9)
    else:
        x=mix(B('8a8a90'),hx('f4f2ea'),t); x=lay(x,'c8d8e8',np.exp(-(s/.12)**2)*.4); K('eyegrass',x,.0008*np.sin(s*26),.45,.04+.10*ss(.8,1.,t),.85); K('eyegrass.stalk',mix(B('c8c0b8'),hx('f0e0d8'),s),None,.5,.02,.6); an=s; x=mix(B('fff8f0'),hx('f0e0dc'),ss(.3,.6,s)); x=lay(x,'c02a3a',ss(.55,.8,s)*(.5+.5*np.sin(t*70+med*8))**6*.7); ir=ss(.30,.27,s); x=mix(x,mix(B('2a7a8a'),hx('a0e8d0'),.5+.5*np.sin(t*160)),ir[:,None]); x=lay(x,'04060a',ss(.145,.12,s)); K('eyegrass.eye',x,None,.03,.05*ir,.3); K('eyegrass.lid',mix(B('e8dcd4'),hx('d0a8a8'),t),None,.4,None,.8)
        x=mix(B('3a5a2a'),hx('b0c84a'),s); x=lay(x,'c04a6a',ss(.65,1.,s)*.85); K('tendril',x,.001*np.sin(s*220),.4,.10*ss(.85,1.,s),.7); K('tendril.leaf',lay(mix(B('24441c'),hx('7a9a34'),t),'d8e890',vein*.4),.001*vein,.4,None,.7)
        rd=(.5+.5*np.cos(t*22*6.283+med*3)); x=mix(B('6a8a2a'),hx('c8d060'),ss(.1,.9,s+.2*med)); x=lay(x,'8a1c2a',ss(.10,.02,ridged(P,9,44,3))*.0+ss(.25,.55,ridged(P,7,41,4))*.75*ss(.05,.5,s)); K('pitcher',x,.0012*rd,.22,.03,.9); x=mix(B('d02a3a'),hx('5a0818'),(.5+.5*np.cos(t*40*6.283))); K('pitcher.lip',x,.002*np.cos(t*40*6.283),.08,.05,.6); x=lay(mix(B('8aa03a'),hx('d8c060'),t),'9a1a2a',np.maximum(vein*.8,ss(.1,.5,big)*.4)); K('pitcher.lid',x,.0012*vein,.3,None,.9); K('pitcher.neck','6a7a2a',None,.4)
        x=mix(B('2a0f16'),hx('6a2a30'),ss(-.3,.4,fbm(P,20,9))); x=lay(x,'4a5a34',ss(.2,.5,big)*.5); K('cane',x,.003*wr,.45); K('cane.thorn',mix(B('7a2a2a'),hx('f0d0a0'),ss(.2,1.,s)),None,.2,None,.5); x=lay(mix(B('1c2a20'),hx('4a3a34'),t),'a03a4a',np.maximum(vein*.6,rim*.7)); K('cane.leaf',x,.001*vein,.4,None,.6)
        K('silk','f0ecf4',None,.35,.06,.8); K('silk.drop','e8f4ff',None,.02,.18,.9); K('silk.sheet',lay(B('d8d0e0'),'ffffff',(.5+.5*np.sin(t*160))*.4),.0004*np.sin(t*160),.4,.03,1.)
        x=mix(B('b8aca8'),hx('f0e8e4'),.5+.5*np.sin(s*150+med*4)); K('cocoon',x,.002*np.sin(s*150+med*4),.55,.10+.25*np.exp(-((s-.55)/.22)**2),1.); K('cocoon.thread','fff8f4',None,.5,.05,.8); K('cocoon.rope','d8ccc8',.001*np.sin(t*40),.6)
        x=mix(B('7aa060'),hx('d8c8a0'),ss(-.3,.5,big+.4*med)); x=lay(x,'e8a090',ss(.45,.9,med+.3)*.5); x=lay(x,'3a6a3a',ss(.30,.12,wr)*.5); K('hands',x,.0012*wr+.0004*fine,.42,.03,.85); K('hands.stem',mix(B('3a5a2a'),hx('a0b070'),s),.001*np.sin(t*40),.5,None,.5); K('hands.leaf',lay(mix(B('2a4a20'),hx('7aa048'),t),'d8e8a0',vein*.4),None,.4,None,.7)
        K('sundew.stem',mix(B('5a3a24'),hx('c04a4a'),s),None,.4,None,.5); x=mix(B('b83a3a'),hx('e8a040'),ss(.6,.0,s)); K('sundew',x,.001*wr,.4,.03,.8); K('sundew.arm',mix(B('d0304a'),hx('ff5a6a'),s),None,.3,.10,.9); K('sundew.dew','ffe0e8',None,.02,.42,.9)
        rb=(.5+.5*np.cos(t*9*6.283)); x=mix(B('4a4a34'),hx('b8a068'),ss(0.,.9,s)); x=lay(x,'8a3a44',rb*.45); K('podhead',x,.002*rb,.5,.03,.5); K('podhead.crown',mix(B('6a3a34'),hx('d8b080'),(.5+.5*np.cos(t*9*6.283))),.002*rb,.6); K('podhead.stem','6a5a44',.001*fine,.6); K('podhead.leaf',mix(B('4a4a34'),hx('9a8a5a'),t),None,.6,None,.4)
        x=mix(B('7a2a06'),hx('f0a030'),ss(.0,.6,z+.3*med)); x=lay(x,'ffe090',ss(.35,.7,big)*.4); K('amber',x,None,.05,.12+.10*ss(.0,.5,med),1.); K('amber.bub','ffe8b0',None,.1,.2,.9)
        K('grey.hair','a8a8a4',None,.8,.03,.7); K('grey.head',mix(B('2a2a30'),hx('6a7a70'),ss(-.3,.4,med)),None,.6,.0,.2)
        x=mix(B('fff0d0'),hx('f07aa0'),ss(.0,.7,t)); x=lay(x,'a83a8a',(.5+.5*np.cos(s*24))**4*.3+.3*ss(.7,1.,t)); x=lay(x,'8a4a3a',ss(.3,.6,big)*.4); K('petals',x,.0008*np.sin(s*24),.5,.03,.9)
        x=mix(B('a07a4a'),hx('f0dcb0'),t); x=lay(x,'5a3a1a',vein*.5); x=lay(x,'e8f4ff',ss(.2,.6,med)*.4); K('samara',x,.001*vein,.5,.04,.95); K('samara.nut',mix(B('4a2a16'),hx('a8683a'),ss(-.3,.4,med)),.002*wr,.35,.03)
        x=mix(B('6a3a10'),hx('d89a2a'),t); K('sapweed',lay(x,'3a1a08',vein*.4),.001*vein,.2,.05,.9); K('sapweed.stalk','8a5a1a',None,.4); K('sapweed.bulb',mix(B('ffb040'),hx('ffe8a0'),ss(-.2,.5,med)),None,.06,.40,1.)
    return q.out()
done(paint)
