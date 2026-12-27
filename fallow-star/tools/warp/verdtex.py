"""Skins of Verdantis. horn: the scaled skin of a split horn; bark: trunk of thorn trees and spires; shell: ribs of the great pads (u across the fan, v from the root to the rim); fruit: amber skin.
leaf: one sheet, eight columns of 256 x 1024, root at the bottom: 0 jagged blade, 1 spire frond, 2 fine crosier frond, 3 wet grass, 4 bell of light, 5 finger, 6 thorn, 7 four plain strips (green stem, pale stem, root, teal stem)
glass: a leaf like a window: colour + how much of it one sees (alpha), veins. verdtex.py [horn bark shell fruit leaf glass]"""
import sys,os; A_=sys.argv[1:]; sys.argv=[sys.argv[0]]
A0=A_; sys.argv=[sys.argv[0],'none']; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lyratex.py')).read().split("def bark():")[0]); A_=A0
pi_=math.pi
def hornskin():
    """rows of knobs, big ones on small ones, like the skin of a cactus grown into scales"""
    big=noise(3,401,4); med=noise(8,402,5,.55,2.); fine=noise(60,403,3); nu,nv=9,11; r=np.random.default_rng(405)
    pt=np.array([[(i+.5+(j%2)*.5+r.normal(0,.15))/nu%1,(j+.5+r.normal(0,.13))/nv%1] for j in range(nv) for i in range(nu)]); KT=cKDTree(pt,boxsize=1); wa=np.stack([(X+.010*med).ravel(),(Y+.010*noise(8,404,4)).ravel()],1)%1; dd,ii=KT.query(wa,k=2); e_=((dd[:,1]-dd[:,0])*10).reshape(N,N); tone=r.uniform(size=len(pt))[ii[:,0]].reshape(N,N); sz=(.62+.5*r.uniform(size=len(pt)))[ii[:,0]].reshape(N,N); dv=wa-pt[ii[:,0]]; dv-=np.round(dv); fx=dv[:,0].reshape(N,N)*nu; fy=dv[:,1].reshape(N,N)*nv; d=np.clip(1-ss(.0,.62,e_)*sz*.9,0,2)*1.05; knob=np.sqrt(np.clip(1-d**2*.92,0,1)); keel=np.exp(-(fx/.10)**2)*np.clip(.5-fy,0,1)*knob
    d1,d2,ci=cells(1700,406,.8); sm=ss(.02,.30,d2-d1); h=.50*knob*(.75+.5*tone)+.14*keel+.13*sm*(1-.6*knob)+.08*med+.03*fine; edge=ss(.80,1.02,d)
    c=mix(hx('1f3b33')[None,None],hx('6f8f74'),np.clip(.12+.62*knob+.3*(tone-.5)+.25*med,0,1)); c=mix(c,hx('c8d2a4')[None,None],ss(.70,.98,knob)*ss(-.3,.5,med+.6*(tone-.5))*.62); c=mix(c,hx('0b1a17')[None,None],edge*.72*(1-.45*sm)); c=mix(c,hx('2c5a4a')[None,None],ss(.1,.7,big)*.3); po=ss(.16,.06,cells(420,407)[0])*edge; c=mix(c,hx('dfe8b4')[None,None],po*.35)
    out('vdhorn',c*(1+.10*fine+.06*(ci-.5))[...,None],h,np.clip(.46+.2*edge-.10*knob+.05*fine,.1,1),None,np.clip(.30+.25*knob,0,1),9.)
def bark():
    big=noise(3,411,4); med=noise(8,412,5,.55,2.5); fine=noise(60,413,3,.5,3.); a,ia=ropes(6,414,1.1); b,ib=ropes(17,415,.9); f=np.sqrt(np.clip(a,0,1)); g=np.sqrt(np.clip(b,0,1)); r=np.random.default_rng(416); h=.46*f+.22*g*(.6+.4*ia)+.10*med+.06*fine; sc=np.zeros_like(h); pal_=np.zeros_like(h)
    for i in range(17): # scars where a thorn has broken off: a lens with a raised lip
        x0,y0=r.uniform(size=2); s=r.uniform(.020,.045); dx=X-x0; dx-=np.round(dx); dy=Y-y0; dy-=np.round(dy); q=np.hypot(dx/s,dy/(s*.55)); lip=np.exp(-((q-1.05)/.22)**2); pit=ss(1.,.55,q); h=h*(1-.45*np.maximum(lip,pit))+(.30*lip+.10*pit)*np.maximum(lip,pit)+.03*med; sc=np.maximum(sc,pit); pal_=np.maximum(pal_,lip)
    c=mix(hx('0a1715')[None,None],hx('2c4a40'),np.clip(.12+.66*g*f+.3*med+.25*(ib-.5),0,1)); c=mix(c,hx('5b7a68')[None,None],ss(.62,1.,f)*ss(.0,.6,med+.3*fine)*.5); c=mix(c,hx('050b0a')[None,None],(1-ss(.0,.24,a))*.8); c=mix(c,hx('5a6a54')[None,None],pal_*.22); c=mix(c,hx('1c1a14')[None,None],sc*.6)
    mo=ss(.52,.20,cells(420,417,.8)[0]+.24*noise(26,418,3))*ss(.0,.45,noise(4,419,4)); c=mix(c,hx('2f6f4e')[None,None],mo*.75); c=mix(c,hx('7fb56a')[None,None],mo*ss(.2,.8,fine)*.45); h+=mo*.07; e1,_,ei=cells(420,420,.7); po=ss(.20,.09,e1)*(ei>.70)*ss(-.05,.3,noise(3,421,3)); c=mix(c,hx('9af0c0')[None,None],po*.6)
    out('vdbark',c*(1+.12*fine)[...,None],h,np.clip(.40+.38*mo+.10*fine-.18*(1-f),.08,1),po*.8,None,9.)
def shell():
    """fine ribs run from the root to the rim and fork; between them the skin lets light through"""
    big=noise(3,431,4); med=noise(8,432,5); fine=noise(60,433,3); v=1-Y; n=22; w=noise(2,434,3,.5,3.)*.16; x=(X+w*.02)*n; k2=ss(.34,.44,v); k3=ss(.66,.76,v); rib=lambda m,o:np.clip(1-np.abs(((x*m+o)%1)-.5)*2/.34,0,1); a=np.clip(1-np.abs((x%1)-.5)*2/.30,0,1); b=np.clip(1-np.abs(((x+.5)%1)-.5)*2/.22,0,1)*k2; c4=np.clip(1-np.abs(((x*2+.5)%1)-.5)*2/.26,0,1)*k3*.8; r_=np.maximum.reduce([a,b*.85,c4*.7]); r_=np.sqrt(r_); ring=.5+.5*np.sin(v*70+3*med); d1,d2,ci=cells(2600,435); net=ss(.0,.10,d2-d1)
    h=.42*r_+.08*med+.03*ring+.035*net+.02*fine; c=mix(hx('0b3a2c')[None,None],hx('1f7a5a'),np.clip(.30+.45*med+.35*v+.25*(ci-.5),0,1)); c=mix(c,hx('57b48a')[None,None],r_*.24); c=mix(c,hx('9fe0b8')[None,None],ss(.86,1.,v)*.55); c=mix(c,hx('06241c')[None,None],(1-net)*.20*(1-r_)); c=mix(c,hx('b9d08a')[None,None],ss(.35,.8,big)*ss(.4,.9,v)*.25)
    out('vdshell',c*(1+.08*fine)[...,None],h,np.clip(.44+.14*r_+.12*med*.5+.05*fine,.1,1),.10*ss(.90,1.,v),np.clip(.85-.5*r_,0,1),4.6)
def fruit():
    big=noise(3,441,4); med=noise(8,442,5); fine=noise(60,443,3); d1,d2,ci=cells(1100,444); pore=ss(.20,.08,d1); d3,d4,cj=cells(90,445); c=mix(hx('b86414')[None,None],hx('f2ae48'),np.clip(.50+.30*med+.35*big+.06*(ci-.5),0,1)); c=mix(c,hx('ffe08a')[None,None],ss(.35,.9,med+.3*fine)*.4); c=mix(c,hx('7a3a0c')[None,None],pore*.28); c=mix(c,hx('8c4a10')[None,None],ss(.08,.0,d4-d3)*.10); h=.3+.10*med-.10*pore+.03*fine+.02*ss(.0,.2,d4-d3)
    out('vdfruit',c*(1+.05*fine)[...,None],h,np.clip(.28+.25*pore+.08*med,.08,1),np.clip(.18+.3*med,0,1),np.clip(.75+.2*med-.5*pore,0,1),2.8)
def leafsheet():
    src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lyraleaf.py')).read(); g=globals(); exec("W,H=256,1024; yy,xx=np.mgrid[0:H,0:W].astype(F)\nclass Card:"+src.split("class Card:")[1].split("def feather(")[0],g); Card,curve=g['Card'],g['curve']; W,H,yy,xx=g['W'],g['H'],g['yy'],g['xx']; v=(H-yy)/H; x=xx-W/2; n1=noise(12,501,4)[:H,:W]; n2_=noise(60,502,3)[:H,:W]
    def blade(): # a thick leaf with long teeth; each tooth ends in a pale spine
        K=Card(); r=np.random.default_rng(451); hw=50*np.clip(1-v,0,1)**.62*(1-.35*np.exp(-(v/.05)**2)); q=np.abs(x)/np.maximum(hw,1e-3); on=(q<1)&(v<.94); K.a=on.astype(F); mid=np.clip(1-np.abs(x)/9,0,1); K.c=mix(mix(hx('12352c')[None,None],hx('4f8f6a'),np.clip(.15+.8*v+.35*n1,0,1)),hx('b9cf8c')[None,None],np.maximum(ss(.70,1.,q)*.55,mid*.25)); K.h=.30+.22*np.sqrt(np.clip(1-q*q,0,1))+.05*n1+.02*n2_; K.t=np.where(on,.45,0)
        ti=[]; y=.045
        while y<.93: ti.append(y); y+=r.uniform(.040,.062)*(1.1-.4*y)
        for s_ in(-1,1):
            for t in ti:
                t+=r.uniform(-.012,.012); w0=50*(1-t)**.62; L=(62*(1-t)**.35+10)*r.uniform(.65,1.15); a=s_*(1.02-.30*t); P=curve((W/2+s_*w0*.55,t*H),a,L+w0*.45,-s_*r.uniform(.35,.7),7); K.stroke(P,np.array([17,15,11.5,8,5,2.8,1.2])*(1.08-.55*t),hx('2a5f4c'),hx('a9c77f'),.36,.40,0,.0,.55); K.stroke(P[4:],[3.0,1.9,.9],'d9e39a','fbf7cf',.62,.66,.05,.22,.9)
        K.stroke(curve((W/2,H*.86),0,H*.135,0,5),[11,8,5,3,1.2],'7fae78','fbf7cf',.45,.5,.0,.25,.8); K.stroke(np.stack([W/2+0*np.linspace(0,1,9),np.linspace(4,H*.93,9)],1),np.linspace(6,1.4,9),'2c6150','cfe0a0',.52,.56,0,0,.3); return K
    def frond(): # spire frond: an arching rib, pinnae like bent swords with spines between
        K=Card(); r=np.random.default_rng(452); m=curve((W/2,2),0,H*.975,.05,16); m[:,0]=W/2+(m[:,0]-W/2)*.5; at=lambda t:np.array([np.interp(t,np.linspace(0,1,16),m[:,j]) for j in(0,1)]); n=30
        for i in range(n*2):
            t=.05+.93*(i//2)/n; s_=1 if i%2 else -1; L=122*np.sin(np.clip(t*.93+.05,0,1)*pi_)**.55*(1.08-.35*t)*r.uniform(.86,1.1); a=s_*(1.28-.55*t); C=curve(at(t),a,L,-s_*r.uniform(.35,.7),8); q=r.uniform(-.04,.05); w=np.array([4.5,9,11,10.5,8.5,6,3.4,1.])*(1.1-.45*t); K.stroke(C,w,hx('0b2b26')+q,hx('3d8a70')+q,.22+.10*((i//2)%2),.30,0,0,.8); K.stroke(C,np.linspace(2.0,.8,8),hx('4f9a7c'),hx('cfe6b0'),.42,.42,0,.06,.5); K.stroke(C[-3:],[2.6,1.6,.8],'cfe6b0','fffbe0',.5,.5,.1,.35,.8)
            if i%4<2: K.stroke(curve(at(t+.012),a*.75,26*(1.1-.6*t),s_*.2,4),[3.4,2.6,1.6,.7],'5f7a5c','f1efc8',.55,.6,0,.2,.5)
        K.stroke(m,np.linspace(8.5,1.8,16),'101f1b','6fa583',.6,.66,0,0,.3); return K
    def crosier(): # fine twice-divided frond, tips rolled
        K=Card(); r=np.random.default_rng(453); m=curve((W/2,2),0,H*.95,-.10,14); m[:,0]=W/2+(m[:,0]-W/2)*.5; at=lambda t:np.array([np.interp(t,np.linspace(0,1,14),m[:,j]) for j in(0,1)])
        for i in range(48):
            t=.12+.84*(i//2)/24; s_=1 if i%2 else -1; L=112*np.sin(np.clip(t*.95+.03,0,1)*pi_)**.75*(1.15-.5*t); a=s_*(1.18-.4*t); C=curve(at(t),a,L,s_*.25,8); q=r.uniform(-.03,.03); K.stroke(C,np.linspace(2.4,1.,8),hx('0e3d3a')+q,hx('49b39a')+q,.45,.5,0,.08,.4)
            for k in range(1,8):
                for z in(-1,1): K.stroke(curve(C[k-1],a+z*.9,L*.22*(1.1-k/9),-z*.5,4),np.array([3.,4.6,3.4,.8])*(1.15-k/11),hx('0f4a44')+q,hx('2f9c86')+q,.2,.3,0,.06,.85)
            e=C[-1]; T=[e+5*(1-j/9)*np.array([math.sin(a+j*.8*s_),math.cos(a+j*.8*s_)]) for j in range(9)]; K.stroke(T,np.linspace(2.6,1.6,9),'49b39a','c8ffe0',.55,.6,.15,.6,.7)
        K.stroke(m,np.linspace(6,1.6,14),'0b2f2c','49b39a',.6,.6,0,.05,.3); return K
    def grass(): # wet blades: the column holds a narrow tuft, so that one card is many blades
        K=Card(); r=np.random.default_rng(454); pal=[('0a2a2a','2f7f80'),('0c3230','3f9a8c'),('0a2430','2c6f8a'),('103a30','57a884')]
        for i in range(26):
            u=(i+.5)/26; x0=W*(.18+.64*u)+r.normal(0,5); h=H*r.uniform(.52,.975)*(1-.25*abs(u-.5)); C=curve((x0,0),(u-.5)*.20+r.normal(0,.03),h,(u-.5)*r.uniform(.0,.22),12); C[:,0]=np.clip(C[:,0],5,W-5); w=np.linspace(1,0,12)**.55*r.uniform(5.2,8.5)+.7; q=pal[r.integers(4)]; K.stroke(C,w,q[0],q[1],.2+.02*i,.3+.02*i,0,0,.8); K.stroke(C[2:]+[1.2,0],w[2:]*.20+.3,'4fa79c','d8fff4',.5+.02*i,.55+.02*i,0,.10,.3)
            if i%5==0: e=C[int(r.integers(6,11))]; K.stroke([e,e-[0,4]],[4.6,5.2],'c8fff4','f4ffff',1.1,1.1,.05,.25,1.) # a drop hanging on it
        return K
    def bell(): # skin of a light bell: u round it, v from the stalk to the lip
        K=Card(); K.a+=1; f=xx/W*8; r_=np.clip(1-np.abs((f%1)-.5)*2/.30,0,1); K.c=mix(mix(hx('2a7a5c')[None,None],hx('d8f07a'),np.clip(v+.2*n1,0,1)),hx('fbffd0')[None,None],r_*.5); K.h=.3+.2*r_+.04*n2_; K.e=np.clip(.25+.75*v**1.2+.25*n1+.2*r_,0,1); K.t+=.9; return K
    def finger(): # a succulent finger, wrapped round: v up to the blunt tip
        K=Card(); K.a+=1; y=(v*26+.35*np.sin(xx/W*6.2832))%1; g_=ss(0,.22,y)*ss(1.,.78,y); st=np.clip(1-np.abs(((xx/W*9)%1)-.5)*2/.5,0,1); K.c=mix(mix(hx('2f5a1e')[None,None],hx('c9d83a'),np.clip(v*1.15-.05+.25*n1,0,1)),hx('fbf59a')[None,None],ss(.80,1.,v)*.7); K.c=K.c*(.87+.15*g_)[...,None]; K.h=.25+.13*g_+.08*st+.03*n2_; K.e=np.clip(ss(.35,1.,v)*.75+.12*g_,0,1); K.t+=.8; return K
    def thorn():
        K=Card(); K.a+=1; f=np.abs(((xx/W*6)%1)-.5)*2; K.c=mix(mix(hx('17251f')[None,None],hx('8c9a74'),np.clip(v*1.1-.1+.2*n1,0,1)),hx('f3efd0')[None,None],ss(.72,1.,v)); K.h=.3+.12*f+.04*n2_; K.e=.25*ss(.85,1.,v); K.t+=.25; return K
    def strips():
        K=Card(); k=np.floor(xx/64).astype(int); f=(xx%64)/64; pal=[('10291f','5f9a62'),('6f8a74','dfeccc'),('10150f','5a5f4a'),('0a2a2c','3f9a94')]; c=np.zeros((H,W,3),F)
        for i,(a,b) in enumerate(pal): c=np.where((k==i)[...,None],mix(hx(a)[None,None],hx(b),np.clip(v+.16*n1,0,1)),c)
        g_=np.abs(np.sin(f*pi_*4))**4; K.c=c*(1+.10*n2_-.18*g_)[...,None]; K.a+=1; K.h=.3+.08*n1+.05*n2_-.10*g_; K.e=np.where(k==1,.12*ss(.5,1.,v),0); K.t+=.35; return K
    C=[blade(),frond(),crosier(),grass(),bell(),finger(),thorn(),strips()]; c,al,h,em,tr=[np.concatenate([getattr(k,n) for k in C],1) for n in 'cahet']; i=edt(al<.45,return_distances=False,return_indices=True); c=c[i[0],i[1]]; h=np.where(al>.45,h,h[i[0],i[1]]*.8); ro=np.where(em>.2,.30,.42)+0*h; ro[:,W*3:W*4]=.16; out('card_vdleaf',c,gf(h,.8),ro,em,tr,5.,al,'nearest',.9,86)
def glass():
    """512 x 1024, root at the bottom: a broad window leaf with a drip tip. alpha: rim and veins are seen, the skin between them hardly"""
    global N,X,Y; W,H=512,1024; y,x=np.mgrid[0:H,0:W].astype(F); v=1-(y+.5)/H; u=(x+.5)/W*2-1; r=np.random.default_rng(471); nz=lambda f,s:(lambda q:q/q.std()*.42)(sum(gf(np.random.default_rng(s+i).normal(size=(H,W)),H/(f*2**i)/3.2,mode='nearest')/gf(np.random.default_rng(s+i).normal(size=(H,W)),H/(f*2**i)/3.2,mode='nearest').std()*.5**i for i in range(4))); n1=nz(5,472); n2_=nz(26,476)
    tt=np.clip(v/.86,0,1); hw=np.clip(np.sin(tt**.72*pi_),0,1)**.80*.95*(1-.30*ss(.55,1.,tt)); hw=np.maximum(hw,.055*ss(1.,.72,v)*(v>.5)); hw=np.maximum(hw,.045*(v<.06)); hw*=1+.03*np.sin(v*44); q=np.abs(u)/np.maximum(hw,1e-3); on=(q<1)&(v<.995); d=edt(on); rim=np.exp(-((d-4)/4.5)**2)*on; mid=np.clip(1-np.abs(u)*W/2/(7-4*v),0,1)
    vn=np.zeros((H,W),F)
    for s_ in(-1,1): # side veins leave the middle at a slant and curl towards the tip
        for k in range(11):
            t0=.05+.062*k; e=np.clip(np.abs(u)*(u*s_>0),0,1); yv=t0+.30*e**.8+.05*e*e+.004*np.sin(e*20+k); vn=np.maximum(vn,np.clip(1-np.abs(v-yv)*H/(4.6-2.8*e),0,1)*(u*s_>0))
    pt=r.uniform(0,1,(620,2))*[1,2]; K=cKDTree(pt); d_,_i=K.query(np.stack([(x/W+.012*n2_).ravel(),(y/W+.012*n1).ravel()],1),k=2); net=np.clip(1-(d_[:,1]-d_[:,0]).reshape(H,W)*W/2.6,0,1)*.62; vein=np.maximum.reduce([vn,mid,net*.8])*on
    a=np.clip(np.maximum.reduce([.13+.05*n1,.80*np.maximum(vn,mid),.42*net,.75*rim]),0,1)*on; drop=np.zeros((H,W),F)
    for i in range(240): # drops standing on it
        px,py=r.uniform(-1,1),r.uniform(0,1); s=r.uniform(2.2,8.5); xx0=int((px+1)/2*W); yy0=int((1-py)*H); g=int(s+2); ys=slice(max(0,yy0-g),min(H,yy0+g)); xs=slice(max(0,xx0-g),min(W,xx0+g)); rr=np.hypot(x[ys,xs]-xx0,y[ys,xs]-yy0)/s; drop[ys,xs]=np.maximum(drop[ys,xs],np.sqrt(np.clip(1-rr*rr,0,1)))
    drop*=on; a=np.maximum(a,ss(.0,.5,drop)*.42*ss(1.,.3,drop)+.10*(drop>.1)); c=mix(hx('8fe0c4')[None,None],hx('e8fff2'),np.clip(.4+.5*vein+.3*n1,0,1)); c=mix(c,hx('b9e07a')[None,None],ss(.1,.8,n1)*.35); h=.3+.28*np.maximum(vn,mid)+.14*net+.35*drop+.05*n2_; out('card_vdglass',c,h,np.where(drop>.05,.04,.12)+.25*vein,np.clip(.05+.25*vn+.2*rim,0,1),1-.5*vein,5.,a,'nearest',.6,88)
W_={'horn':hornskin,'bark':bark,'shell':shell,'fruit':fruit,'leaf':leafsheet,'glass':glass}
for k in (A_ or W_): W_[k]()
