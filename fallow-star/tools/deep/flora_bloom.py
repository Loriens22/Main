"""What comes out when it beats by itself: six kinds of blossom for the floors, walls and ceilings of the Understorey. flora_bloom.py [look|nolook]"""
import sys; from garden import *
b,rg=start('flora_lyrc',47); pi=math.pi; Z=np.array([0,0,1.]); U=lambda *a:rg.uniform(*a)
def frame(d): d=unit(np.array(d,float)); a=np.cross(d,[0,0,1.]) if abs(d[2])<.95 else np.cross(d,[1.,0,0]); a=unit(a); return d,a,np.cross(d,a)
def cup(part,c,d,prof,k=14,th=.004,lobe=0,la=.0,ruf=0.,rn=5,ph=0.):
    d,e,f=frame(d); a=np.linspace(0,2*pi,k+1)[None]; v=np.linspace(0,1,len(prof))[:,None]; R=np.array([q[0] for q in prof])[:,None]*(1+la*np.cos(a*lobe+ph)*v**2 if lobe else 1.)*np.ones_like(a); H=np.array([q[1] for q in prof])[:,None]+ruf*np.sin(a*rn+ph)*v**3; P=np.array(c,float)+(R*np.cos(a))[...,None]*e+(R*np.sin(a))[...,None]*f+H[...,None]*d; b.sheet(part,P,th*np.ones_like(R),'root',1.,np.stack(np.broadcast_arrays(v,a/2/pi),-1)); return P
def stem(part,P,r0,r1,k=5,n=8): T=path(P,n); b.tube(part,T,np.linspace(r0,r1,n),k,'root'); return T
def petal(part,c,d,up,L,W_,curl,rows=6,cols=5,cup_=.35,notch=0.,wav=.03,fr=2.,ph=0.): # broad towards the tip, with a notch in it if wanted
    v=np.linspace(0,1,rows)[:,None]; q=np.linspace(-1,1,cols)[None]; d=unit(np.array(d,float)); up=unit(np.array(up,float)-d*np.dot(up,d)); sd=np.cross(d,up); g=1. if curl>=0 else -1.; cu=max(abs(curl),1e-3); C=np.array(c,float)+d*L*(np.sin(v*cu)/cu)+g*up*L*(1-np.cos(v*cu))/cu; w=W_*(np.sin(np.clip(v**.8*.93+.06,0,1)*pi)**.75)*(.35+.9*v**.7); n=unit(up-d*v*curl*.6); tip=-notch*L*np.exp(-(q/.35)**2)*v**6-.10*L*q*q*v**4; t_=unit(d*np.cos(v*cu)+g*up*np.sin(v*cu)); P=C[:,None]+sd*(q*w)[...,None]+t_[:,None]*tip[...,None]+n[:,None]*(cup_*w*q*q+wav*W_*np.sin(v*fr*6.283+q*2.4+ph)*v)[...,None]; b.sheet(part,P,.003*np.ones_like(w*q),'root',1.,np.stack(np.broadcast_arrays(np.abs(q),v),-1))
def flower(part,c,n,R,k=5,el=.25,wd=.42,curl=-.3,rows=5,cols=5,notch=.10,ph=0.,cup_=.35,wav=.03):
    n,e,f=frame(n)
    for i in range(k): a=ph+i*2*pi/k; o=e*math.cos(a)+f*math.sin(a); petal(part,np.array(c)+o*R*.06,o*math.cos(el)+n*math.sin(el),n,R*U(.93,1.06),R*wd,curl,rows,cols,cup_,notch,wav,2.,i)
def heart(c,n,r,k=7,col='gold'): # stamens round a boss
    n,e,f=frame(n); b.ball(col+'.boss',np.array(c)+n*r*.25,r*.55,8,6,'root',1.,(1,1,.8))
    for i in range(k): a=i*2.4; o=e*math.cos(a)+f*math.sin(a); p=np.array(c)+o*r*.45; q=p+n*r*1.35+o*r*.55; b.tube(col+'.thread',np.array([p,(p+q)/2+n*r*.12,q]),np.array([.0022,.0018,.0016])*max(1,r/.02),3,'root'); b.ball(col+'.tip',q,r*.16,5,4,'root')
# ---- a mat of daisies, no higher than a hand
b.kind('mat')
for i in range(34): a=i*2.4; q=A2(a)*.094*math.sqrt(i); leaf('mat.leaf',q+Z*.01,A2(a+U(-1,1))+Z*U(.25,.7),Z,U(.10,.16),U(.028,.042),.7,5,4,.06,.003,1.5,1.,.3)
for i in range(17):
    a=i*2.4+.5; q=A2(a)*.125*math.sqrt(i+.3); h=U(.10,.20); n=unit(Z+A2(a)*U(.1,.55)); c=q+Z*h+A2(a)*.03; stem('mat.stem',[q,q+Z*h*.6,c],.0045,.0035,4,4); R=U(.052,.086); flower('mat',c,n,R,int(rg.integers(8,12)),U(.05,.45),.19,-.35,5,3,.02,a,.35); b.ball('mat.eye',c+n*R*.05,R*.24,9,6,'root',1.,(1,1,.6))
# ---- one, with all its petals
b.close(); b.kind('crown')
for i in range(6): a=i*1.05+.3; leaf('crown.leaf',Z*.02,A2(a)+Z*U(.12,.4),Z,U(.30,.42),U(.075,.10),.55,8,5,.05,.004,2.,1.,.25)
c=Z*.17; n=unit(np.array([.18,-.08,1.])); stem('crown.stem',[(0,0,-.02),(0,0,.08),c],.020,.024,7,5)
for k,(m,R,el,wd,cu) in enumerate([(9,.30,.10,.36,-.25),(8,.27,.52,.38,.25),(7,.215,.92,.42,.6),(5,.15,1.18,.46,.9)]): flower('crown',c+n*.012*k,n,R,m,el,wd,cu,8,6,.05,k*.37,.45,.05)
heart(c+n*.05,n,.055,16)
# ---- cherry, off a bough that was never there
b.close(); b.kind('spray')
for i,(a,h,l) in enumerate([(0.,.92,.42),(1.7,.70,.50),(3.4,.62,.46),(5.0,.45,.38)]):
    o=A2(a); T=path([o*.02-Z*.02,o*.06+Z*h*.42,o*l*.5+Z*h*.80,o*l+Z*h*.92],15); b.tube('spray.bark',T,np.linspace(.017,.005,15)*(1+.12*np.sin(np.arange(15)*2.1)),6,'root')
    for k in range(4,15):
        s_=A2(a+(-1)**k*1.4+U(-.4,.4)); d=unit(s_*.8+Z*U(-.1,.9)+o*.3); tw=T[k]+d*U(.05,.10); stem('spray.twig',[T[k],T[k]+d*.03,tw],.004,.003,4,3)
        for j in range(2 if k%3 else 3):
            dd=unit(d+np.array([U(-.8,.8),U(-.8,.8),U(-.5,.7)])); cc=tw+dd*.045; stem('spray.twig',[tw,tw+dd*.02,cc],.0025,.002,3,3)
            if U()<.86: R=U(.046,.060); flower('spray',cc,dd,R,5,U(.25,.6),.47,-.35,6,5,.13,U(0,6),.55,.05); heart(cc,dd,.013,5)
            else: b.ball('spray.bud',cc+dd*.010,.015,7,6,'root',1.,(1,1,1.3))
        if k%3==0: leaf('spray.leaf',T[k],d+Z*.2,Z,.085,.022,.6,5,4,.04,.003,1.5,1.,.3)
# ---- wisteria: it only knows down
b.close(); b.kind('trail')
stem('trail.wood',[(-.16,.02,.03),(-.05,0,-.03),(.06,.03,-.035),(.18,-.02,.03)],.020,.013,6,9)
for i in range(6):
    a=i*2.4; q=A2(a)*.075*math.sqrt(i)-Z*.03; L=U(.75,1.45); sw=A2(a+1)*U(.03,.09); T=path([q,q+sw*.5-Z*L*.35,q+sw-Z*L*.72,q+sw*.7-Z*L],26); b.tube('trail.wood',T,np.linspace(.007,.002,26),4,'root')
    for k in range(3,26):
        g=k*2.4; m=2 if k<17 else 1
        for j in range(m):
            f_=1-k/27; o=A2(g+j*pi+U(-.3,.3)); r=.020+.038*f_; cc=T[k]+o*(.022+.045*f_)-Z*.012; stem('trail.pip',[T[k],cc],.0018,.0015,3,2)
            if k<20: petal('trail',cc,o*.55+Z*.9,o,r*1.35,r*.80,-.7,5,4,-.35,.12); petal('trail.keel',cc,o*.9-Z*.35,Z,r*1.05,r*.42,.6,4,4,.9)
            else: b.ball('trail.bud',cc,r*.45,6,5,'root',1.,(1,1,1.5))
    for g in range(3): d=A2(a+g*2.)+Z*.12; [leaf('trail.leaf',q+d*(.05+.05*k),d*.5+A2(a+g*2.+(-1)**k*1.2)*.7-Z*.25,Z,.095,.022,-.5,5,3,.03,.003,1.5,1.,.2) for k in range(4)]
# ---- trumpets up the wall
b.close(); b.kind('trumpet')
for i in range(3):
    a=i*2.1+.4; o=A2(a); T=path([o*.03,o*.24+Z*.05,o*.42+A2(a+1.2)*.14+Z*.035,o*.60+A2(a+1.6)*.30+Z*.05],16); b.tube('trumpet.vine',T,np.full(16,.0065),5,'root')
    for k in range(2,16,2): g=a+(-1)**k*1.3; d=A2(g)*.75+Z*.35; stem('trumpet.vine',[T[k],T[k]+d*.05],.003,.0025,3,2); p=T[k]+d*.05; n=unit(Z+A2(g)*.35); [leaf('trumpet.leaf',p,A2(g+s_*.42)+Z*.2,n,.115,.050,.5,6,4,.03,.003,1.,1.,.25) for s_ in(-1,1)]
    for k in (3,8,13): g=a+k; d=unit(Z*1.+A2(g)*.55); p=T[k]+d*.035; R=U(.070,.095); stem('trumpet.vine',[T[k],p],.0035,.005,4,3); cup('trumpet',p,d,[(R*.10,0),(R*.14,R*.45),(R*.24,R*.95),(R*.52,R*1.35),(R*.94,R*1.55),(R*1.12,R*1.50)],25,.003,5,.05,.05*R,5,k); b.tube('gold.thread',np.array([p+d*R*.3,p+d*R*1.3]),np.array([.004,.003]),4,'root'); b.ball('gold.tip',p+d*R*1.34,.008,6,5,'root')
# ---- paper, on a hair
b.close(); b.kind('poppy')
for i in range(7):
    a=i*2.4; q=A2(a)*.115*math.sqrt(i); h=U(.38,.86); w=A2(a+U(-1,1))*U(.04,.12); T=stem('poppy.stem',[q,q+w*.4+Z*h*.5,q+w+Z*h],.0055,.004,4,9); n=unit(T[-1]-T[-3]+A2(a)*U(0,.25)); c=T[-1]; R=U(.085,.13)
    if i in(3,6): b.ball('poppy.bud',c-Z*.02,.024,9,7,'root',1.,(1,1,1.5)); continue
    for ly in(0,1): flower('poppy',c+n*.004*ly,n,R*(1-.08*ly),2,.55+.18*ly,.62,.35,8,7,-.02,a+ly*pi/2,.55,.09)
    b.ball('poppy.crown',c+n*.020,.017,10,7,'root',1.,(1,1,1.15)); nn,e,f=frame(n)
    for j in range(16): g=j*2.4; o=e*math.cos(g)+f*math.sin(g); p=c+o*.012; q_=p+n*.034+o*U(.016,.034); b.tube('poppy.thread',np.array([p,q_]),np.array([.0016,.0014]),3,'root'); b.ball('poppy.tip',q_,.0042,5,4,'root')
for i in range(9): a=i*2.4+1; leaf('poppy.leaf',A2(a)*.05*math.sqrt(i),A2(a)+Z*.8,Z,U(.18,.30),.034,.8,8,4,.30,.004,5.,1.,.25)
b.close()
def paint(T):
    q=Shade(T); K,B,s,t,z,big,med,fine,wr,P=q.K,q.B,q.s,q.t,q.z,q.big,q.med,q.fine,q.wr,q.P; vein=np.maximum(np.exp(-(s/.07)**2),.6*np.exp(-((np.abs((t*8-s*1.6)%1-.5)-.5)/.11)**2)); ray=(.5+.5*np.cos(s*26+med*.8))
    gr=lambda a,c_,v:lay(mix(B(a),hx(c_),t),v,vein*.4)
    K('mat.leaf',gr('1c5038','5aa860','c8f0b0'),.001*vein,.38,None,.7); K('mat.stem',mix(B('3a6a40'),hx('8ab070'),s),None,.5,None,.4); x=mix(B('fffdf6'),hx('ffd0e0'),ss(.45,1.,t)); x=lay(x,'f090b8',ss(.75,1.,t)*ss(-.1,.35,big)*.9); x=lay(x,'ffe89a',ss(.30,.05,t)*.8); K('mat',x,.0006*ray,.42,.05,.9); K('mat.eye',mix(B('ffc020'),hx('d87a10'),q.g1),.0018*(1-q.g1),.55,.20,.3)
    K('crown.leaf',gr('164438','3f9068','b8f0c8'),.0012*vein,.28,None,.6); K('crown.stem',mix(B('2a5a3c'),hx('8a5a5a'),s),None,.45,None,.3); x=mix(B('fff2d8'),hx('ff86a6'),ss(.0,.75,t)); x=lay(x,'d8306c',ss(.62,1.,t)*.75+ss(.75,1.,s)*.35); x=lay(x,'fff6ee',ray**5*.28*ss(1.,.4,t)); K('crown',x,.0011*ray+.0008*np.sin(t*30+med*3),.36,.10*ss(.5,.0,t)+.03,1.)
    K('spray.bark',mix(B('2a1a1c'),hx('6a4a44'),ss(-.3,.4,fbm(P,30,9))),.0025*np.sin(s*260+med*3)+.001*wr,.6); K('spray.twig',mix(B('5a7a3a'),hx('a05a5a'),s),None,.5,None,.4); x=mix(B('fff4f4'),hx('ffd2de'),ss(.2,1.,t)); x=lay(x,'e83a7a',ss(.24,.0,t)*.85); x=lay(x,'ff8ab4',ray**6*.30); K('spray',x,.0005*ray,.42,.22,1.); K('spray.bud',mix(B('ff9ac0'),hx('d83a74'),ss(-.2,.4,med)),None,.35,.04,.8); K('spray.leaf',gr('4a7a2a','b06a4a','f0d8a0'),.001*vein,.38,None,.8)
    K('trail.wood',mix(B('4a3a30'),hx('9a8a6a'),ss(-.3,.4,fbm(P,24,9))),.002*wr,.6); K('trail.pip','8aa05a',None,.5,None,.5); x=mix(B('fdf4ff'),hx('b48af0'),ss(.10,.75,t)); x=lay(x,'6a3ad0',ss(.70,1.,t)*.6); x=lay(x,'ffe878',np.exp(-((t-.22)/.10)**2)*ss(.6,.0,s)*.9); K('trail',x,.0005*ray,.4,.05,1.); K('trail.keel',mix(B('8a50e0'),hx('5426b8'),t),None,.38,.04,.9); K('trail.bud',mix(B('b0a0d8'),hx('6a4ac0'),ss(-.2,.4,med)),None,.4,.03,.7); K('trail.leaf',gr('2a6a38','90c860','e0f8b8'),.0008*vein,.4,None,.8)
    K('trumpet.vine',mix(B('3a5a30'),hx('8aa060'),ss(-.3,.4,med)),.0008*wr,.55,None,.4); K('trumpet.leaf',gr('1a4c34','58a05c','d0f0b8'),.001*vein,.36,None,.75); st=(.5+.5*np.cos(t*5*6.283))**7; x=mix(B('fffbe8'),hx('3a5ae8'),ss(.42,.72,s)); x=lay(x,'2a2ab8',ss(.80,1.,s)*.6); x=lay(x,'ff9ae0',st*ss(.45,.95,s)*.9); x=lay(x,'ffe070',ss(.35,.10,s)*.8); K('trumpet',x,.0010*st*ss(.3,.6,s),.34,.10*ss(.5,.1,s)+.04,1.)
    K('poppy.stem',mix(B('3a5a38'),hx('8a9a68'),s),.0008*fine,.6,None,.4); K('poppy.leaf',gr('2a5a40','80a878','d8f0c8'),None,.5,None,.7); x=mix(B('ff5a28'),hx('ffb060'),ss(.35,1.,t)); x=lay(x,'2a0a18',ss(.26,.12,t+.04*med)); x=lay(x,'ffe0a8',ray**8*.35*ss(.3,.7,t)); K('poppy',x,.0012*ray+.0010*np.sin(t*24+med*5),.45,.03+.07*ss(.4,1.,t),1.); K('poppy.bud',mix(B('4a6a40'),hx('a0b080'),ss(-.2,.4,fine)),.001*fine,.6,None,.3); K('poppy.crown',mix(B('6a8a50'),hx('2a3a20'),(.5+.5*np.cos(t*10*6.283))**4),None,.5); K('poppy.thread','3a1a30',None,.5); K('poppy.tip','e8c060',None,.6,.1)
    K('gold.boss',mix(B('ffd040'),hx('e88a20'),q.g1),.001*(1-q.g1),.5,.15,.4); K('gold.thread','fff0c0',None,.5,.20,.7); K('gold.tip','ffb820',None,.6,.55)
    return q.out()
done(paint)
