"""The reef under Halcyon Platform: what sits on it, what stands in the bay, and three kinds of fish. flora_sera.py [look|nolook]"""
import sys; from garden import *
import garden; b,rg=start('flora_sera',47); pi=math.pi; Z=np.array([0,0,1.]); U=lambda *a:rg.uniform(*a)
def frame(d): d=unit(np.array(d,float)); a=np.cross(d,[0,0,1.]) if abs(d[2])<.95 else np.cross(d,[1.,0,0]); a=unit(a); return d,a,np.cross(d,a)
def sheet(part,P,s,t,dens=1.,th=.004): b.sheet(part,P,th*np.ones(np.shape(P)[:2]),'root',dens,np.stack(np.broadcast_arrays(s,t),-1))
def stem(part,P,r0,r1,k=5,n=8,pw=1.,dens=1.): T=path(P,n); b.tube(part,T,r0+(r1-r0)*np.linspace(0,1,n)**pw,k,'root',dens); return T
def grow(att,root,d0,step,kill,reach,turns=400,bias=None,keep=.35,first=()):
    """finds its way to every place it wants to be, a step at a time, and forks where two places pull"""
    N=[np.array(root,float)]; par=[-1]; D=[unit(np.array(d0,float))]; [(N.append(N[0]+unit(np.array(q,float))*step),par.append(0),D.append(unit(np.array(q,float)))) for q in first]; A=np.array(att,float); alive=np.ones(len(A),bool)
    for _ in range(turns):
        if not alive.any(): break
        Q=np.array(N); d=np.linalg.norm(A[alive][:,None]-Q[None],axis=2); j=d.argmin(1); m=d.min(1); ids=np.nonzero(alive)[0]; pull={}
        for a,(jj,mm) in enumerate(zip(j,m)):
            if mm<reach: pull.setdefault(int(jj),[]).append(A[ids[a]])
        if not pull: pull={int(j[m.argmin()]):[A[ids[m.argmin()]]]}
        new=0
        for jj,L in pull.items():
            v=unit(np.mean([unit(q-N[jj]) for q in L],0)+D[jj]*keep+(0 if bias is None else np.array(bias)))
            p=N[jj]+v*step
            if np.linalg.norm(np.array(N)-p,axis=1).min()<step*.45: continue
            N.append(p); par.append(jj); D.append(v); new+=1
        if not new: alive[ids]=False if len(ids)<3 else alive[ids]&(rg.uniform(0,1,len(ids))>.34); continue # stuck between two: some of them give up
        d=np.linalg.norm(A[:,None]-np.array(N)[None],axis=2).min(1); alive&=d>kill
    return np.array(N),np.array(par)
def limbs_(part,N,par,tip,pw=2.3,k=5,mx=.05,sm_=True,dens=1.,wave=0.):
    """tubes along it, as thick as what hangs on them"""
    n=len(N); kid=[[] for _ in range(n)]; w=np.zeros(n); [kid[p].append(i) for i,p in enumerate(par) if p>=0]
    for i in range(n-1,-1,-1): w[i]=tip**pw if not kid[i] else sum(w[c] for c in kid[i])
    r=np.minimum(w**(1/pw),mx); L=np.zeros(n)
    for i in range(1,n): L[i]=L[par[i]]+np.linalg.norm(N[i]-N[par[i]])
    top=L.max(); big=[max(c,key=lambda q:w[q]) if c else -1 for c in kid]; tips=[]
    for i in range(n):
        if i and big[par[i]]==i: continue
        C=[i] if i==0 else [par[i],i]; q=i
        while big[q]>=0: q=big[q]; C.append(q)
        P=N[C].copy(); R=r[C].copy(); 
        if i: R[0]=R[1]
        if sm_ and len(P)>4: P[1:-1]=.25*P[:-2]+.5*P[1:-1]+.25*P[2:]; 
        if len(C)>5: ix=np.unique(np.r_[0,np.arange(1,len(C)-1,2),len(C)-1]); P=P[ix]; R=R[ix]; C=[C[h] for h in ix]
        b.tube(part,P,R,k,'root',dens,st0=L[C[0]]/top,st1=L[C[-1]]/top); tips.append((P[-1],unit(P[-1]-P[-2]),r[q]))
    return tips
# ------------------------------------------------ 1 the net: all in one plane, square to the swell
b.kind('fan')
for g,(ox,h,w_,tw) in enumerate([(0,1.30,.86,0.),(.34,.74,.5,.35)]):
    A=[]
    while len(A)<(760 if g==0 else 250):
        x,z=U(-1,1),U(.06,1); 
        if (x/ (.34+.66*math.sin(min(1,z*1.15)*pi*.62)))**2+max(0,z-.62)**2/.145<1 and z>.10+.30*abs(x): A.append((x*w_*.72,.05*math.sin(x*4+g)+U(-.012,.012),z*h))
    N,par=grow(A,(0,0,-.03),(0,0,1),.034*h**.5,.036*h**.5,.30,bias=(0,0,.10)); c,s=math.cos(tw),math.sin(tw); M=lambda P:np.stack([P[...,0]*c-P[...,1]*s+ox,P[...,0]*s+P[...,1]*c+ox*.3,P[...,2]],-1); N=M(N); limbs_('fan',N,par,.0034,2.15,3,.030,dens=.8)
    # where two twigs meet they grow together
    n=0; kd=set(par.tolist()); ends=[i for i in range(len(N)) if i not in kd or (N[i][2]>.28*h and rg.uniform()<.40)]
    for i in ends:
        d=np.linalg.norm(N-N[i],axis=1); anc={i}; q=i
        for _ in range(9): q=par[q] if q>=0 else q; anc.add(int(q))
        for j in np.argsort(d)[1:14]:
            if int(j) in anc or d[j]>.10 or d[j]<.026: continue
            b.tube('fan',path([N[i],(N[i]+N[j])/2+Z*.006,N[j]],3),.0040,3,'root',.6,st0=.9,st1=.9); n+=1; break
rock('crust',(.05,0,-.02),.15,3,(1.3,1.,.55),.12,260)
b.close()
# ------------------------------------------------ 2 lanterns: heads with winding grooves, alight after dark
def maze(P,seed=0,f=62.,n=26):
    """waves of one length from every side: where they add up there are walls, where not, grooves, and both wind without end"""
    r=np.random.default_rng(seed); k=unit(r.normal(0,1,(n,3)))*f*r.uniform(.93,1.07,(n,1)); ph=r.uniform(0,2*pi,n); o=np.zeros(len(P))
    for i in range(n): o+=np.cos(P@k[i]+ph[i])
    return o/math.sqrt(n/2)
b.kind('brain'); HEADS=[(0,0,.10,.46),(.52,.22,.02,.27),(-.42,.34,.0,.22),(.12,-.50,-.02,.20),(-.44,-.22,-.03,.15)]
for i,(x,y,z,r) in enumerate(HEADS):
    def f(X,Y,Z_,x=x,y=y,z=z,r=r,i=i):
        a,b_,c=X-x,Y-y,(Z_-z)/.82; d=np.sqrt(a*a+b_*b_+c*c)-r*(1+.10*noise(a/r,b_/r,c/r,1.3,i)); return d
    b.sculpt('brain',f,(x-r*1.3,y-r*1.3,z-r*.55),(x+r*1.3,y+r*1.3,z+r*1.15),r*.09,[1100,520,420,360,260][i],w='root',dens=1.5)
b.close()
# ------------------------------------------------ 3 antlers
b.kind('antler'); A=[]
while len(A)<150:
    a,rr,z=U(0,2*pi),math.sqrt(U(0,1)),U(.16,1); R=.62*(.35+.65*z)
    if rr<1: A.append((math.cos(a)*rr*R,math.sin(a)*rr*R,z*.78*(1.05-.25*rr)))
N,par=grow(A,(0,0,-.05),(0,0,1),.062,.078,.34,bias=(0,0,.42),keep=.9,first=[(math.cos(k*1.05)*(.9 if k else 0),math.sin(k*1.05)*(.9 if k else 0),1) for k in range(7)]); limbs_('antler',N,par,.0125,2.6,6,.060,dens=1.)
rock('crust',(0,0,-.04),.20,5,(1.2,1.1,.5),.12,220); b.close()
# ------------------------------------------------ 4 tables, one over the other, each reaching for the light past the last
b.kind('table')
for i,(x,y,z,R,a0) in enumerate([(0,0,.66,.62,.4),(.20,-.10,.42,.56,2.4),(-.24,.12,.24,.48,4.1),(.10,.30,.52,.36,1.2)]):
    th=np.linspace(0,2*pi,81)[None]; v=np.linspace(.04,1,9)[:,None]; out=1+.16*np.sin(th*3+a0)+.09*np.sin(th*7+a0*2)+.05*np.sin(th*13+i); q=v*R*out; zz=z+.10*v**2-.05*np.sin(th*5+a0)*v**2+.022*np.sin(th*17+a0)*v**4+.05*np.cos(th-a0)*v; P=np.stack([x+q*np.cos(th),y+q*np.sin(th),np.broadcast_to(zz,q.shape)],-1); b.sheet('table',P,.030*(1.15-.7*v)*np.ones_like(q),'root',1.2,np.stack(np.broadcast_arrays(v,th/2/pi),-1)); stem('table.foot',[(x*.5,y*.5,-.05),(x*.7,y*.7,z*.5),(x,y,z+.01)],.12,.06,8,5)
b.close()
# ------------------------------------------------ 5 pipes: a family of sponges
b.kind('pipes')
for i in range(9):
    a=i*2.4; q=.085*math.sqrt(i)*1.15; h=U(.34,.95)*(1.15-.3*q/.3); r=U(.050,.078); o=A2(a); T=path([o*q-Z*.03,o*q*1.3+Z*h*.5,o*q*(1.9+U(-.2,.5))+Z*h],9); e1,e2=frame(T[-1]-T[-2])[1:]; an=np.linspace(0,2*pi,13)[None]; v=np.linspace(0,1,9); R=r*(.66+.42*v**1.3+.06*np.sin(v*19+i)); R=np.r_[R,R[-1]*.80,R[-1]*.62,R[-1]*.55]; ax_=unit(T[-1]-T[-2]); C=np.vstack([T,T[-1:]+ax_*.008,T[-1:]-ax_*.04,T[-2:-1]-ax_*.02]); S_=np.r_[v*.8,.86,.93,1.]; rr=R[:,None]*(1+.05*np.sin(an*4+i+T[np.minimum(np.arange(len(C)),8),2][:,None]*7)*(np.arange(len(C))<9)[:,None]); P=C[:,None]+(rr*np.cos(an))[...,None]*e1+(rr*np.sin(an))[...,None]*e2; sheet('pipes',P,S_[:,None],an/2/pi)
rock('crust',(0,0,-.05),.22,8,(1.2,1.1,.5),.12,220); b.close()
# ------------------------------------------------ 6 hands full of fingers: an anemone as wide as a table
b.kind('anem'); an=np.linspace(0,2*pi,25)[None]
pr=np.array([(.24,-.03),(.22,.05),(.20,.13),(.235,.19),(.27,.215),(.21,.215),(.10,.200),(.02,.19)]); P=np.stack([pr[:,:1]*np.cos(an)*(1+.04*np.sin(an*5)),pr[:,:1]*np.sin(an)*(1+.04*np.sin(an*5)),np.broadcast_to(pr[:,1:],(8,25))],-1); sheet('anem.foot',P,np.linspace(0,1,8)[:,None],an/2/pi)
for i in range(84):
    k=math.sqrt((i+1.5)/86); a=i*2.39996; o=A2(a); p=o*.255*k+Z*.205; l=U(.20,.34)*(.75+.5*k); d=unit(Z*(1.15-.75*k)+o*(.15+1.05*k)+np.array([U(-.18,.18),U(-.18,.18),0])); s=np.array([-o[1],o[0],0])*U(-.10,.10); T=path([p,p+d*l*.45+s*.4,p+d*l*.85+Z*l*.12+s,p+d*l*1.02+Z*l*.22+s*1.6],6); b.tube('anem',T,np.array([.0125,.0115,.010,.0085,.0098,.0115]),4,'root',.8)
b.close()
# ------------------------------------------------ 7 a star with seven arms
b.kind('star'); AR=[(k*2*pi/7+U(-.12,.12),U(.86,1.1),U(-.5,.5)) for k in range(7)]
def fs(X,Y,Z_):
    d=np.sqrt(X*X+Y*Y+(Z_*1.9)**2)-.15
    for a,l,cu in AR:
        L=.60*l; best=9.
        for q in range(6):
            t0,t1=q/6,(q+1)/6; A_=[L*t0*math.cos(a+cu*t0**2),L*t0*math.sin(a+cu*t0**2)]; B_=[L*t1*math.cos(a+cu*t1**2),L*t1*math.sin(a+cu*t1**2)]; bx,by=B_[0]-A_[0],B_[1]-A_[1]; h=np.clip(((X-A_[0])*bx+(Y-A_[1])*by)/(bx*bx+by*by),0,1); r=.100*(1-.72*(t0+(t1-t0)*h)); best=np.minimum(best,np.sqrt((X-A_[0]-bx*h)**2+(Y-A_[1]-by*h)**2+(Z_*1.55)**2)-r)
        k=.05; h=np.clip(.5+.5*(best-d)/k,0,1); d=best*(1-h)+d*h-k*h*(1-h)
    return np.maximum(d,-(Z_+.030))
b.sculpt('star',fs,(-.72,-.72,-.05),(.72,.72,.10),.016,1900,w='root',dens=1.6,st=lambda V_:np.stack([np.clip(np.hypot(V_[:,0],V_[:,1])/.62,0,1),np.clip(V_[:,2]*8,0,1)],-1)); b.close()
# ------------------------------------------------ 8 long grass of the sand
b.kind('grass')
for i in range(34): a=i*2.4; q=.032*math.sqrt(i)*1.25; leaf('grass',A2(a)*q-Z*.02,A2(a+U(-1,1))*U(.08,.30)+Z,A2(a),U(.55,1.1),.016,U(.1,.7),9,3,.25,.002,1.4,.96,.25)
b.close()
# ------------------------------------------------ 9 a soft tree, blown up with water
b.kind('soft'); A=[]
while len(A)<130:
    a,rr,z=U(0,2*pi),math.sqrt(U(.05,1)),U(.28,1); A.append((math.cos(a)*rr*.40*math.sin(z*2.6)**.5,math.sin(a)*rr*.40*math.sin(z*2.6)**.5,z*.95))
N,par=grow(A,(0,0,-.05),(0,0,1),.060,.066,.4,bias=(0,0,.25),keep=.5); tips=limbs_('soft.stem',N,par,.016,2.2,6,.085,dens=1.)
for p,d,r in tips:
    for j in range(5): q=p+unit(d+rg.normal(0,.8,3))*U(.02,.055); b.ball('soft',q,U(.022,.038),6,4,'root',.8,ax=d)
b.close()
# ------------------------------------------------ 10 needles
b.kind('urchin'); b.ball('urchin',(0,0,.11),.105,14,8,'root',1.,(1,1,.72),ax=(0,0,1))
for i in range(96): z=1-(i+.5)/96*1.35; a=i*2.39996; r=math.sqrt(max(0,1-z*z)); d=np.array([r*math.cos(a),r*math.sin(a),z]); l=U(.16,.34)*(1.1 if z>0 else .5); p=np.array([0,0,.11])+d*np.array([.1,.1,.07]); b.spike('urchin.pin',p,p+unit(d+rg.normal(0,.07,3))*l,.0056,(0,0,0),3,2,'root')
b.close()
# ------------------------------------------------ 11 the clam, and its lips
b.kind('clam')
for sg in(-1,1):
    a=np.linspace(-1.18,1.18,45)[None]; v=np.linspace(.0,1,11)[:,None]; fl=1+.075*np.cos(a*13)*v**1.3; R=.46*fl*(.10+.90*v**.75)*(1-.10*np.abs(a)**2); x=R*np.sin(a)*1.22; z=R*np.cos(a)*.86; y=sg*(.20*np.sin(v**.62*pi*.62)*np.cos(a*.92)**.5+.030+.018*np.cos(a*13)*v**2); P=np.stack([x,y,z-.06],-1); P=P if sg>0 else P[:,::-1]; sheet('clam',P,v,np.broadcast_to((a+1.2)/2.4,P.shape[:2]),1.1)
    u=np.linspace(0,1,6)[:,None]; e=P[-2:-1] if sg>0 else P[-2:-1,::-1]; ins=np.array([0,-sg*.205,-.05]); q=e+ins*u[...,None]+np.stack([0*u*a,sg*.045*np.sin(a*13+1)*np.sin(u*pi)*1.,.030*np.sin(u*pi)+.020*np.sin(a*26)*u],-1); q=q if sg>0 else q[:,::-1]; sheet('clam.lip',q,np.broadcast_to(u,(6,45)),np.broadcast_to((a+1.2)/2.4,(6,45)),1.6)
b.close()
# ------------------------------------------------ 12 ladder kelp: each leaf a quarter turn from the one below, each with its own bag of gas
b.kind('kelp'); T=path([(0,0,-.03),(.06,.02,.9),(-.05,.07,1.9),(.04,-.03,3.1)],40); b.tube('kelp.stem',T,np.linspace(.020,.008,40),6,'root',.8)
for i in range(25): p=T[3+int(i*1.44)]; a=i*pi/2+U(-.25,.25); o=A2(a); s=1.15-.55*i/25; b.ball('kelp.bag',p+o*.050*s+Z*.02,.030*s,8,5,'root',1.,(1,1,1.5),ax=(0,0,1)); leaf('kelp',p+o*.055*s+Z*.03,o*.9+Z*U(.15,.55),Z,U(.46,.62)*s,.085*s,-U(.5,1.1),11,5,.16,.003,3.1,1.,.22)
for i in range(7): a=i*.9; o=A2(a); stem('kelp.stem',[(0,0,.05),o*.07+Z*.03,o*.15-Z*.02,o*.20-Z*.06],.011,.006,4,6)
b.close()
# ------------------------------------------------ 13 a boulder with everything on it that had no other place
b.kind('boulder'); rock('crust.big',(0,0,.10),.52,21,(1.25,1.,.72),.075,1500,.34,9)
for i in range(7): a=U(0,2*pi); z=U(.15,.75); o=A2(a); p=o*np.array([.60,.48,0])*math.sqrt(1-z*z*.8)+Z*(.08+.38*z); b.ball('brain',p,U(.05,.10),12,6,'root',1.4,(1,1,.7),ax=o*.6+Z)
b.close()
# ------------------------------------------------ fish. The head points along +Y; a unit long
def fish(part,prof,k=12,dens=3.): Q=np.array(prof,float); u=np.linspace(0,1,len(Q)); v=np.linspace(0,1,len(Q)*2-1); Q=np.stack([np.interp(v,u,Q[:,i]) for i in range(4)],1); Q[1:-1]=.25*Q[:-2]+.5*Q[1:-1]+.25*Q[2:]; P=np.stack([0*Q[:,0],Q[:,0],Q[:,1]],1); b.tube(part,P,Q[:,2],k,'root',dens,flat=Q[:,3],up=(1,0,0),st0=0,st1=1)
def fin(part,root,tip,rows=7,dens=2.): # a skin between a line on the body and a line of ends
    A_,B_=path(root,9),path(tip,9); v=np.linspace(0,1,rows)[:,None,None]; P=A_[None]*(1-v)+B_[None]*v; sheet(part,P,v[...,0],np.linspace(0,1,9)[None],dens,.002)
b.kind('pane') # nearly clear, tall as it is long, a line of light down the side
fish('pane',[(.50,.0,.004,.006),(.46,.0,.016,.040),(.38,.01,.030,.105),(.26,.02,.040,.190),(.10,.02,.040,.235),(-.06,.01,.032,.205),(-.20,.0,.020,.125),(-.30,.0,.012,.060),(-.37,.0,.008,.042)],14)
fin('pane.fin',[(0,.18,.235),(0,.0,.24),(0,-.25,.085)],[(0,-.02,.50),(0,-.20,.42),(0,-.36,.15)]); fin('pane.fin',[(0,.10,-.20),(0,-.05,-.18),(0,-.25,-.085)],[(0,-.06,-.46),(0,-.22,-.38),(0,-.36,-.14)]); fin('pane.fin',[(0,-.36,.04),(0,-.375,0),(0,-.36,-.04)],[(0,-.62,.20),(0,-.50,0),(0,-.62,-.20)])
for g in(-1,1): fin('pane.fin',[(g*.034,.22,-.02),(g*.034,.19,-.05),(g*.032,.15,-.07)],[(g*.15,.04,.03),(g*.17,.01,-.05),(g*.13,.00,-.12)],5); b.ball('fish.eye',(g*.024,.385,.035),.022,10,6,'root',3.,(.5,1,1),ax=(g,0,0))
b.close(); b.kind('ribbon') # long, thin, a red comb from the brow to the end of it
n=26; y=np.linspace(.5,-.5,n); h=.040*np.sin(np.clip((.5-y)*5+.18,0,pi/2))*(1-.75*np.clip(.5-y,0,1)**2)+.002; fish('ribbon',[(y[i],.006*math.sin(i*.5),h[i]*.30+.001,h[i]) for i in range(n)],10); zt=lambda yy,g:np.array([0,yy,g])
fin('ribbon.fin',[zt(q,.030*(1-.6*(.45-q))) for q in np.linspace(.44,-.48,8)],[zt(q-.05,(.030+.055*math.sin(pi*min(1,(.5-q)*1.02+.16))+(.06 if i<2 else 0))) for i,q in enumerate(np.linspace(.44,-.48,8))]); fin('ribbon.fin',[zt(q,-.026*(1-.6*(.25-q))) for q in np.linspace(.20,-.48,6)],[zt(q-.05,-.060) for q in np.linspace(.20,-.50,6)])
for g in(-1,1): b.ball('fish.eye',(g*.010,.462,.012),.012,10,6,'root',4.,(.5,1,1),ax=(g,0,0)); stem('ribbon.fin',[(g*.01,.40,-.02),(g*.05,.30,-.10),(g*.06,.12,-.16),(g*.05,-.04,-.17)],.002,.003,3,7)
b.close(); b.kind('quilt') # a ray with a pattern like a bedspread; flies slowly along the floor
m,k_=23,15; u=np.linspace(-1,1,m)[None]; v=np.linspace(0,1,k_)[:,None]; w_=np.abs(u); lead=.30*(1-w_**1.7)+.02-.16*w_; trail=-.30*(1-w_**1.2)-.20*w_; yy=lead+(trail-lead)*v; x=u*.62; zz=.060*(1-w_**1.5)*np.sin(np.clip(v*.96+.03,0,1)*pi)**.7
for g in(1,-1): P=np.stack(np.broadcast_arrays(x,yy,g*zz*(1. if g>0 else .6)),-1); P=P if g>0 else P[:,::-1]; sheet('quilt' if g>0 else 'quilt.low',P,v,np.broadcast_to(w_,(k_,m)),1.6)
stem('quilt.tail',[(0,-.27,.01),(0,-.5,.02),(0,-.85,.0),(0,-1.15,.03)],.016,.002,5,12); [b.ball('fish.eye',(g*.075,.20,.052),.018,10,6,'root',3.,(1,1,.8),ax=(g,0,.4)) for g in(-1,1)]
b.close()
def paint(T):
    q=Shade(T); P,s,t,K,B,z=q.P,q.s,q.t,q.K,q.B,q.z; big,med,fine,d1,d2,ci,g1,g2,wr=q.big,q.med,q.fine,q.d1,q.d2,q.ci,q.g1,q.g2,q.wr
    po=ss(.11,.05,g1) # the small cups the animals live in
    x=mix(B('4a1f6a'),hx('b06ad0'),ss(.15,.95,s)); x=lay(x,'f4c8f0',po*.75*ss(.1,.5,s)); K('fan',x,.0016*po,.55,.10*po+.06*ss(.8,1.,s),.7)
    x=mix(B('3a2f2c'),hx('8a7a68'),ss(-.4,.5,med)); x=lay(x,'b0506a',ss(.15,.45,big)*.65); x=lay(x,'5f7a4a',ss(.1,.5,-big+.3*med)*.55); x=lay(x,'d8c8a8',ss(.10,.05,d1)*(ci>.72)*.6); K('crust',x,.006*wr+.003*fine,.8); x2=lay(x,'e08a3a',ss(.5,.62,med+.3*fine)*.7); K('crust.big',x2,.010*wr+.004*fine,.8,.03*ss(.5,.62,med+.3*fine))
    mz=maze(P,3); iso=mz; gv=ss(-.10,-.75,iso); wl=ss(-.25,.55,iso); x=mix(B('5a6a4a'),hx('c8b890'),wl); x=lay(x,'8a5f8a',ss(.0,.5,big)*.35); x=lay(x,'1c4a3e',gv*.85); x=lay(x,'f0e4c8',ss(.35,1.2,iso)*.45); K('brain',x,.011*(wl-gv)+.001*fine,.6,gv*.95,.2)
    x=mix(B('8a5a3a'),hx('d8a868'),ss(.0,.6,s)); x=lay(x,'e8f4ff',ss(.72,1.,s)); x=lay(x,'6a3a5a',ss(.1,.5,big)*.35); K('antler',x,.0026*po+.001*fine,.62,.42*ss(.80,1.,s),.35)
    rd=.5+.5*np.cos(t*2*pi*64+med*2); x=mix(B('3a5a66'),hx('7ab0a8'),ss(.1,.9,s)); x=lay(x,'d8f0e0',ss(.90,1.,s)*.9); x=lay(x,'a06a9a',ss(.2,.5,big)*.45); x=lay(x,'20343a',po*.5); K('table',x,.0035*rd*ss(.1,.4,s)+.002*po,.6,.22*ss(.92,1.,s),.3); K('table.foot',lay(B('4a4038'),'8a6a7a',ss(0,.5,med)*.5),.005*wr,.8)
    x=mix(B('7a4a9a'),hx('e0a0c8'),ss(.05,.8,s)); x=lay(x,'f8e8a8',ss(.70,.84,s)*ss(1.,.86,s)); x=lay(x,'3a1a3a',ss(.90,1.,s)); K('pipes',x,.006*wr*ss(.9,.7,s)+.002*po,.7,.10*ss(.7,.84,s)*ss(1.,.86,s),.6)
    x=mix(B('6a2a3a'),hx('e07a5a'),s); K('anem.foot',lay(x,'f0c8a0',(.5+.5*np.cos(t*2*pi*30))*.35),.001*np.cos(t*2*pi*30),.35,None,.5); x=mix(B('3a8a7a'),hx('b8f0c0'),ss(.1,.8,s)); x=lay(x,'ff9ad8',ss(.80,.95,s)); K('anem',x,None,.3,.10+.75*ss(.82,.97,s),.95)
    rg_=ss(.13,.03,d2-d1); x=mix(B('c84a1a'),hx('f0a040'),ss(-.3,.4,med)); x=lay(x,'7a1a3a',rg_*.8); x=lay(x,'e8f0d0',ss(.09,.04,d1)*.85); x=lay(x,'f0d8b0',ss(.3,.0,t)*.6); K('star',x,.0045*ss(.0,.12,d2-d1)+.002*ss(.09,.04,d1),.55,.16*ss(.09,.04,d1),.25)
    vein=(.5+.5*np.cos(s*26)); x=mix(B('1f4a3a'),hx('7ab86a'),t); x=lay(x,'c8d890',ss(.9,1.,t)*.5); x=lay(x,'e8e0d0',(ci>.86)*ss(.10,.05,d1)*.7); K('grass',x,.0006*vein,.45,None,.95)
    x=mix(B('f0d8e0'),hx('e88ab0'),s); K('soft.stem',lay(x,'ffffff',ss(.10,.04,g1)*.6),.001*fine,.3,.02,.95); x=mix(B('ff7a8a'),hx('ffd0b0'),ss(.1,.05,g1)); K('soft',lay(x,'d03a7a',ss(0,.4,med)*.5),.004*ss(.1,.04,g1),.5,.16*ss(.1,.05,g1),.9)
    K('urchin',mix(B('1a1024'),hx('5a3a6a'),ss(.1,.05,d1)),.003*ss(.1,.05,d1),.5); K('urchin.pin',mix(B('2a1a3a'),hx('c8a0e0'),ss(.2,1.,s)),None,.3,.14*ss(.8,1.,s),.4)
    gr=.5+.5*np.sin(s*70+med*2); x=mix(B('6a6a58'),hx('d8d0b8'),gr); x=lay(x,'7a8a5a',ss(0,.5,med)*.6); x=lay(x,'a0607a',ss(.2,.5,big)*.5); K('clam',x,.005*gr+.002*fine,.75,None,.15); sp=ss(.14,.05,d1); x=mix(B('0f4a6a'),hx('2ab0b8'),ss(.1,.8,s)); x=lay(x,'1a1050',ss(.35,.0,s)*.8); x=lay(x,'a0ffe0',sp*.9); K('clam.lip',x,.0015*sp,.25,.55*sp+.08,.8)
    vn=np.exp(-(s/.10)**2); x=mix(B('4a5a1c'),hx('b0a83a'),t); x=lay(x,'e0c860',vn*.5); x=lay(x,'7a3a1a',ss(.72,1.,s)*.6); K('kelp',x,.0014*np.sin(t*60+s*9)+.0012*vn,.4,None,1.); K('kelp.stem',mix(B('3a3014'),hx('8a7a30'),s),.001*fine,.5,None,.3); K('kelp.bag',mix(B('8a8030'),hx('e0d070'),ss(0,.8,s)),None,.2,.02,.9)
    sc=ss(.0,.12,g2-g1); x=mix(B('5a8a98'),hx('d8f4f8'),ss(-.3,.3,z+.1*med)); x=lay(x,'f0ffff',(1-sc)*.25); li=np.exp(-((z-.02-.05*np.sin(P[:,1]*5))/.014)**2)*ss(-.30,-.10,P[:,1])*ss(.42,.30,P[:,1]); x=lay(x,'b0fff0',li); x=lay(x,'123a4a',ss(.11,.15,z)*ss(.3,-.1,P[:,1])*.5); K('pane',x,.0016*sc,.15,.9*li,.7); ry=.5+.5*np.cos(t*2*pi*16); x=mix(B('90c8d0'),hx('e8fff8'),ry); K('pane.fin',lay(x,'2a6a8a',ss(.6,1.,s)*.6),.0005*ry,.3,.05*ry,1.)
    x=mix(B('a8b8c8'),hx('f4f8ff'),ss(-.3,.4,med)); x=lay(x,'3a5a8a',ss(.012,.030,z)*.7); K('ribbon',x,.0008*sc,.12,.06,.3); x=mix(B('ff5a4a'),hx('ffb080'),ss(.3,1.,s)); K('ribbon.fin',lay(x,'a01a3a',(.5+.5*np.cos(t*2*pi*40))*.5),None,.35,.18*ss(.5,1.,s),1.)
    u_=P[:,0]; v_=P[:,1]; sq=np.maximum(np.abs(((u_*6+v_*6)%1)-.5),np.abs(((u_*6-v_*6)%1)-.5))*2; x=mix(B('2a3a5a'),hx('5a6a8a'),ss(-.3,.3,med)); x=lay(x,'e8d8a8',ss(.80,.92,sq)*.8); x=lay(x,'70e0d8',ss(.42,.25,sq)*.85); K('quilt',x,.0025*ss(.95,.7,sq),.4,.40*ss(.42,.25,sq),.35); K('quilt.low',mix(B('d8dcd8'),hx('f8f4ea'),ss(-.3,.3,med)),None,.45,None,.3); K('quilt.tail',mix(B('2a3a5a'),hx('c8d0d8'),(.5+.5*np.sin(s*90))),None,.45)
    x=mix(B('040608'),hx('e0c050'),ss(.30,.36,s)); x=lay(x,'081018',ss(.55,.75,s)); K('fish.eye',x,None,.04)
    return q.out()
done(paint)
