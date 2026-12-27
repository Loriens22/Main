"""Ground covers of Verdantis: black wet peat, moss mat, woven roots, dark rock with pale faces, sporebed. Same files as lyraground.py writes. verdground.py [mud moss root rock spore]"""
import sys,os; A_=sys.argv[1:]; sys.argv=[sys.argv[0]]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lyraground.py')).read().split("def pink():")[0])
def rope(p,P,w,z,c0,c1,rough=.6,flat=.75,knob=0.,ph=0.):
    """a root laid along P (tile units), w thick (tile units), z how high its middle lies (a number per point)"""
    P=np.asarray(P,float); n=len(P); w=np.broadcast_to(np.asarray(w,float),(n,)); z=np.broadcast_to(np.asarray(z,float),(n,)); L0=0.
    for i in range(n-1):
        a,b=P[i]*N,P[i+1]*N; d=b-a; l2=max(d@d,1e-6); m=max(w[i],w[i+1])*N*(1+knob)+2; x0,x1=int(min(a[0],b[0])-m),int(max(a[0],b[0])+m)+1; y0,y1=int(min(a[1],b[1])-m),int(max(a[1],b[1])+m)+1; gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); t=((gx-a[0])*d[0]+(gy-a[1])*d[1])/l2; tc=np.clip(t,0,1); r=np.hypot(gx-a[0]-d[0]*tc,gy-a[1]-d[1]*tc)/N; s_=(L0+tc*math.sqrt(l2)/N); ww=(w[i]+(w[i+1]-w[i])*tc)*(1+knob*np.maximum(0,np.sin(s_*70+ph))**3); q=1-r/np.maximum(ww,1e-5); hh=z[i]+(z[i+1]-z[i])*tc+np.sqrt(np.clip(1-(1-np.clip(q,0,1))**2,0,1))*ww*flat*6; yy=gy%N; xx=gx%N; on=(q>0)&(hh>p.h[yy,xx]); yb,xb=yy[on],xx[on]; p.h[yb,xb]=hh[on]; side=np.clip(q[on],0,1); u=(i+tc[on])/(n-1); col=(c0+(c1-c0)*(side**.6)[:,None])*(.95+.05*np.sin(s_[on]*420+ph))[:,None]; p.c[yb,xb]=col; p.r[yb,xb]=rough; p.id[yb,xb]=(ph*.37)%1; L0+=math.sqrt(l2)/N
def path(r,x,y,a,L,n,bend): # a wandering line
    P=[np.array([x,y])]; st=L/(n-1)
    for i in range(n-1): a+=r.normal(0,bend); P.append(P[-1]+st*np.array([math.cos(a),math.sin(a)]))
    return np.array(P)
def smoothp(P,k=3):
    for _ in range(k): Q=[P[0]]; [Q.extend([.75*P[i]+.25*P[i+1],.25*P[i]+.75*P[i+1]]) for i in range(len(P)-1)]; Q.append(P[-1]); P=np.array(Q)
    return P
def mud():
    r=np.random.default_rng(301); big=noise(3,301,4); med=noise(8,302,5); fine=noise(70,303,3); lump=noise(20,304,4,.55); base=mix(hx('080c0b')[None,None],hx('1c2420'),ss(-.6,.7,med+.5*fine)); base=mix(base,hx('26332a')[None,None],ss(.15,.7,lump)*.5); p=Pile(base,.16+.10*med+.09*lump+.03*fine)
    for i in range(900): # leaves of other years, soaked through
        x,y=r.uniform(size=2); s=r.uniform(.012,.040); q=[('10150f','2b3020'),('171410','352c1c'),('0d1614','24382f'),('1b1a14','443a24')][r.integers(4)]; p.put(x,y,r.uniform(0,6.28),s*1.7,s*.62,.10+.12*r.uniform()+.10*med[int(y*N),int(x*N)],hx(q[0]),hx(q[1])*r.uniform(.6,1.),.42,'leaf',tilt=.6*r.uniform(-1,1),rib=.6)
    for i in range(46): x,y=r.uniform(size=2); P=smoothp(path(r,x,y,r.uniform(0,6.28),r.uniform(.25,.7),7,.5),2); rope(p,P,np.linspace(.0062,.0016,len(P))*r.uniform(.5,1.1),.17+.05*r.uniform(),hx('0c100e'),hx('3a4238')*r.uniform(.5,1.1),.5,.5,.35,r.uniform(0,6))
    for i in range(260): x,y=r.uniform(size=2); p.put(x,y,r.uniform(0,6.28),.03+.05*r.uniform(),.0026,.30+.03*r.uniform(),hx('3c4434')*r.uniform(.5,1.2),hx('707860')*r.uniform(.4,1.),.5,'leaf',rib=0.)
    h=gf(p.h,.7,mode='wrap'); wet=ss(.24,.10,h+.10*big); c=p.c*(1+.12*big+.08*fine)[...,None]; al=ss(.10,.55,noise(6,305,4)+.35*lump)*ss(.32,.18,h); c=mix(c,hx('18392a')[None,None],al*.55); c*=(1-.38*wet)[...,None]; h=np.maximum(h,.115+.004*fine); save('vd_mud',c,h,np.clip(.55-.44*wet+.05*fine,.06,1),7.,1.1)
def moss():
    r=np.random.default_rng(311); big=noise(3,311,4); med=noise(7,312,4); fine=noise(60,313,3); base=mix(hx('06120f')[None,None],hx('0f2a22'),ss(-.5,.6,med+.4*fine)); p=Pile(base,.04+.08*med+.02*fine); pal=[('0c2c25','2a6d57'),('0e332c','3a8a6b'),('0a2622','1f5a50'),('163f2b','5a9c5c'),('0b2f33','2f7a78')]
    n=1500 # stars of moss: rosettes of narrow leaves, each on its own cushion
    for i in range(n):
        x,y=r.uniform(size=2); b=big[int(y*N),int(x*N)]; m=med[int(y*N),int(x*N)]; q=pal[int(np.clip((b*.9+.5+r.normal()*.24)*5,0,4.99))]; s=r.uniform(.011,.026)*(1+.3*m); a0=r.uniform(0,6.28); k=r.integers(7,11); z=.10+.13*r.uniform()+.12*m
        for j in range(k): a=a0+j*6.2832/k+r.normal(0,.12); l=s*r.uniform(.8,1.15); p.put(x+math.cos(a)*l*.46,y+math.sin(a)*l*.46,a,l,l*.26,z+.012*(j%2),hx(q[0]),hx(q[1])*r.uniform(.8,1.1),.45,'leaf',tilt=-.5,rib=.5)
        for j in range(5): a=a0+.4+j*1.2566; l=s*.5; p.put(x+math.cos(a)*l*.4,y+math.sin(a)*l*.4,a,l,l*.34,z+.03,hx(q[1])*.75,hx(q[1])*1.25,.4,'leaf',tilt=.6,rib=.3)
    for i in range(900): x,y=r.uniform(size=2); p.put(x,y,r.uniform(0,6.28),.05+.06*r.uniform(),.0034,.26+.08*r.uniform(),hx('123c33'),hx('6fae90')*r.uniform(.6,1.1),.3,'leaf',rib=.1) # sedge laid down by the wet
    for i in range(700): x,y=r.uniform(size=2); s=.0022+.0034*r.uniform()**2; p.put(x,y,0,s*1.6,s*1.6,.33+.02*r.uniform(),hx('7fb8ac'),hx('d8f4ec'),.05,'dot') # dew
    save('vd_moss',p.c*(1+.16*big+.05*fine)[...,None],gf(p.h,.55,mode='wrap'),p.r+.05*fine,8.)
def root():
    r=np.random.default_rng(321); big=noise(3,321,4); med=noise(8,322,4); fine=noise(70,323,3); p=Pile(mix(hx('050908')[None,None],hx('101a17'),ss(-.5,.6,med)),.02+.04*med+.01*fine); pal=[('0f1815','4a5a4c'),('121b18','3b5148'),('0d1716','5e6a55'),('16201a','6b7158')]
    for g,(n,w,L,z) in enumerate(((150,.0070,.65,.08),(80,.0125,.9,.16),(34,.0215,1.2,.27),(110,.0050,.55,.42))):
        for i in range(n):
            x,y=r.uniform(size=2); a=r.uniform(0,6.28) if g!=2 else r.normal(.35,.5)+math.pi*(i%2); P=smoothp(path(r,x,y,a,L*r.uniform(.6,1.2),8,.42),2); t=np.linspace(0,1,len(P)); q=pal[r.integers(4)]; u=r.uniform(.75,1.2); zz=z+.05*np.sin(t*9+i)+.05*med[int(y*N),int(x*N)]-.10*np.maximum(0,np.abs(t-.5)*2-.75)*4*.3; rope(p,P,w*r.uniform(.7,1.25)*(1-.35*t),zz,hx(q[0])*u,hx(q[1])*u,.5,.55,.30,r.uniform(0,6))
    h=gf(p.h,.6,mode='wrap'); c=p.c*(1+.12*big+.10*fine)[...,None]; mo=ss(.05,.5,noise(9,325,4)+.3*fine)*ss(.18,.40,h); c=mix(c,hx('1f5a44')[None,None],mo*.62); c=mix(c,hx('4f8f6a')[None,None],mo*ss(.3,.8,fine)*.4); save('vd_root',c,h,np.clip(.42+.25*mo+.08*fine-.25*ss(.2,.05,h),.08,1),8.,1.15)
def rock():
    """broken faces: every cell a plane of its own, small ones on big ones"""
    def facets(n,seed,tilt):
        rr=np.random.default_rng(seed); pt=rr.uniform(0,1,(n,2)); K=cKDTree(pt,boxsize=1); q=np.stack([X.ravel(),Y.ravel()],1); wob=np.stack([noise(14,seed+1,4).ravel(),noise(14,seed+2,4).ravel()],1)*.020; d,i=K.query((q+wob)%1,k=2); s=math.sqrt(n); dv=((q+wob)%1)-pt[i[:,0]]; dv-=np.round(dv); g=rr.normal(0,tilt,(n,2)); z=(dv*g[i[:,0]]).sum(1)*s+rr.uniform(0,.35,n)[i[:,0]]; return z.reshape(N,N),((d[:,1]-d[:,0])*s).reshape(N,N),g[i[:,0]].reshape(N,N,2),rr.uniform(size=n)[i[:,0]].reshape(N,N)
    a,ea,ga,ia=facets(38,331,.42); b,eb,gb,ib=facets(260,335,.36); c_,ec,gc,ic=facets(1500,339,.30); big=noise(3,341,4); med=noise(12,342,5); fine=noise(80,343,3); h=.55*a+.26*b+.10*c_+.05*med+.018*fine-.10*ss(.10,.0,ea)-.05*ss(.10,.0,eb); lit=ga[...,1]*.55+gb[...,1]*.45+gc[...,1]*.25; pale=ss(.05,.55,lit+.25*med)*ss(-.5,.4,big+.5*(ia-.3)); c=mix(hx('0c1112')[None,None],hx('2c3535'),np.clip(.35+.5*med+.45*(ib-.5)+.3*(ic-.5),0,1)); c=mix(c,hx('b9c4c2')[None,None],pale*.80); c=mix(c,hx('e4ecea')[None,None],pale*ss(.10,.02,eb)*.6); c=mix(c,hx('06090a')[None,None],np.maximum(ss(.05,.0,ea),ss(.045,.0,eb)*.7)*.85); mo=ss(.18,.6,noise(6,344,4)+.4*fine)*(1-pale); c=mix(c,hx('16382c')[None,None],mo*.6); c*=(1+.12*fine)[...,None]; save('vd_rock',c,gf(h,.6,mode='wrap'),np.clip(.30+.35*mo+.12*pale+.10*fine,.08,1),7.)
def spore():
    r=np.random.default_rng(351); big=noise(3,351,4); med=noise(8,352,4); fine=noise(70,353,3); base=mix(hx('0a1c1c')[None,None],hx('1d4440'),ss(-.5,.6,med+.4*fine)); p=Pile(base,.05+.06*med+.02*fine); n=9000
    for i in range(n): # felt: caps the size of a fingernail, standing close
        x,y=r.uniform(size=2); m=med[int(y*N),int(x*N)]; b=big[int(y*N),int(x*N)]; k=b*.8+.5+r.normal()*.2; s=r.uniform(.0050,.0125)*(1+.4*m); q=('2f6f5e','a8d8a0') if k>.62 else ('2a6a70','9ce0d6') if k>.34 else ('4a6a34','d8e48a'); p.put(x,y,0,s*1.7,s*1.7,.10+.16*(i/n)+.06*m,hx(q[0]),hx(q[1])*r.uniform(.75,1.05),.35,'dot'); 
        if s>.0085: p.put(x,y,0,s*.55,s*.55,.16+.16*(i/n)+.06*m,hx('e8ffc8'),hx('ffffe8'),.3,'dot')
    save('vd_spore',p.c*(1+.10*big+.05*fine)[...,None],gf(p.h,.6,mode='wrap'),p.r+.05*fine,7.,.9)
for k in (A_ or ['mud','moss','root','rock','spore']): globals()[k]()
