import sys,math; from lib import *
N=1024
REG={}
def tex(f): REG[f.__name__]=f; return f
def fine(n,s,b=1.0,lo=24): return noise(n,b,s,lo)
# ---------- farm / wood ----------
def boards(n,count,seed,axis=0,gap=.012,stagger=False):
    X,Y=grid(n); U,V=(X,Y) if axis==0 else (Y,X)
    b=np.floor(V*count).astype(int); f=V*count-b; r=rng(seed); off=r.random(count)[b]; 
    e=np.minimum(f,1-f)
    if stagger:
        L=(U+off)%1; k=np.floor(L*2).astype(int); g=L*2-k; e=np.minimum(e,np.minimum(g,1-g)*count/2); idn=b*7+k
    else: idn=b
    return U,f,e,idn,off
def grain(n,seed,axis=0):
    a=noise(n,1.6,seed,2,ax=.06 if axis==0 else 1,ay=1 if axis==0 else .06); b=noise(n,.9,seed+1,8,ax=.03 if axis==0 else 1,ay=1 if axis==0 else .03); return a*.6+b*.4
@tex
def siding():
    n=N;U,f,e,i,o=boards(n,14,3); g=grain(n,5); big=noise(n,2.4,6,1); fl=noise(n,1.25,7,12,ax=.3)
    q=fl*.62+big*.16+g*.14+(1-ss(0,.10,f))*.10+ss(.93,1,f)*.08; th=np.quantile(q,.945); peel=ss(th-.008,th+.012,q); wood=mix(col('6f675c'),col('a89c8a'),g)*(.8+.4*fine(n,8)[...,None])
    paint=mix(col('dcd7ca'),col('d0c9b8'),big)*(.95+.08*fine(n,9)[...,None]); a=mix(paint,wood,peel)
    lap=f*.55; h=lap+(1-peel)*.05+g*.05*peel; dirt=ss(.0,.25,1-f)*0+ss(.80,1,f)*.35; a=a*(1-dirt[...,None]*.6)
    chalk=noise(n,2.0,12,3,ay=.4); a*=(.96+.06*chalk)[...,None]; st=ss(.60,.9,noise(n,1.6,11,6,ay=.10))*.13; a=mix(a,col('93866c'),st)
    save('siding',a,h,.62+.25*peel+.1*fine(n,3),0,ao=1-ss(.86,1,f)*.6,ns=26)
@tex
def barnwood():
    n=N;U,f,e,i,o=boards(n,10,13,axis=1); g=grain(n,15,1); big=noise(n,2.2,16,1); fl=noise(n,1.4,17,5,ay=.25)
    peel=ss(.50,.60,fl*.6+big*.3+g*.2); r=rng(4).random(20)[i]*.25
    wood=mix(col('5d554b'),col('9b8f7e'),g); paint=mix(col('7a2c22'),col('8f4435'),big)*(.8+r[...,None]); a=mix(paint,wood,peel)*(.9+.2*fine(n,2)[...,None])
    gp=ss(0,.05,e); a*=gp[...,None]*.85+.15; save('barnwood',a,gp*.5+g*.12,.78+.15*g,0,ao=gp*.8+.2,ns=22)
@tex
def shingle():
    n=N;X,Y=grid(n); rows=12; r=rng(21); b=np.floor(Y*rows).astype(int); f=Y*rows-b; D=np.ones((n,n)); I=np.zeros((n,n),int)
    for k in range(rows):
        c=np.sort(r.random(9)); c=np.concatenate([[c[-1]-1],c,[c[0]+1]]); m=b==k; x=X[m]; j=np.searchsorted(c,x)-1; D[m]=np.minimum(x-c[j],c[j+1]-x); I[m]=k*10+j%9
    t=r.random(200)[I]; g=grain(n,22,1); h=(f)*.6+t*.12+g*.08; gap=ss(0,.006,D)
    a=mix(col('5b5348'),col('8b8070'),t*.6+g*.4)*(.8+.35*fine(n,3)[...,None]); moss=ss(.62,.8,noise(n,2,24,2)); a=mix(a,col('6e6b4c'),moss*.4)
    a*=(gap*.6+.4)[...,None]*(1-ss(.9,1,f)*.5)[...,None]; save('shingle',a,h*gap,.86,0,ao=(gap*.6+.4)*(1-ss(.88,1,f)*.5),ns=24)
@tex
def planks():
    n=N;U,f,e,i,o=boards(n,12,31,stagger=True); g=grain(n,33); t=rng(5).random(200)[i]
    a=mix(col('5a3d27'),col('8a6543'),g*.55+t*.45)*(.90+.16*fine(n,3)[...,None]); w=ss(.35,.85,noise(n,2.6,35,1)*.75+noise(n,1.2,36,20,ax=.12)*.25); a=mix(a,col('947658'),w*.24); sp=ss(.72,.80,noise(n,1.0,37,40)*.55+w*.45); a=mix(a,col('4a3221'),sp*.18)
    gp=ss(0,.05,e); a*=(gp*.75+.25)[...,None]; save('planks',a,gp*.4+g*.05+t*.03,.42+.28*w+.12*g,0,ao=gp*.7+.3,ns=16)
@tex
def wood():
    n=N;g=grain(n,36); b=noise(n,2.4,37,1); X,Y=grid(n); w=noise(n,2.4,38,1); r=np.sin((Y*9+w*2.2)*np.pi*2)*.5+.5; a=mix(col('5b3d26'),col('8f6640'),g*.45+r*.25+b*.3)*(.9+.16*fine(n,3)[...,None]); sc=scratches(n,60,39,1,.01,.08); a=a+sc[...,None]*.07; save('wood',a,g*.12-sc*.04,.38+.2*g+.1*b,0,ns=5)
@tex
def deck():
    n=N;U,f,e,i,o=boards(n,12,41,stagger=True); g=grain(n,43); t=rng(5).random(200)[i]
    a=mix(col('6d665b'),col('a39986'),g*.6+t*.4)*(.85+.25*fine(n,4)[...,None]); d=ss(.45,.7,noise(n,2.2,45,1)); a=mix(a,col('a48f6c'),d*.5)
    gp=ss(0,.09,e); a*=(gp*.8+.2)[...,None]; save('deck',a,gp*.6+g*.12,.85,0,ao=gp*.8+.2,ns=22)
@tex
def plaster():
    n=N;b=noise(n,2.4,51,1); f=noise(n,1.6,52,8); cr=worley(n,14,53)[0]; tr=noise(n,1.7,55,5,ax=.5); a=mix(col('d8d1c0'),col('cbc3b0'),b*.6+tr*.4)*(.97+.05*fine(n,5)[...,None]); hl=1-ss(.0006,.0018,np.abs(cr[1]-cr[0])+ss(.42,.5,noise(n,2.2,56,1))*.02); a*=(1-.16*hl)[...,None]
    save('plaster',a,f*.25+b*.1,.88,0,ns=7)
@tex
def wallpaper():
    n=N;X,Y=grid(n); a=flat(n,'b9b59c'); s=np.cos(X*np.pi*2*8); a=mix(a,col('a3a48b'),ss(.3,.5,s)*.55)
    u=(X*8%1-.5);v=((Y*8+np.floor(X*8)*.5)%1-.5); rr=np.hypot(u,v); th=np.arctan2(v,u); fl=ss(.0,.03,.17+.06*np.cos(5*th)-rr); a=mix(a,col('8d5b4a'),fl*.55); a=mix(a,col('d2c593'),ss(0,.02,.05-rr)*.7)
    lf=ss(0,.02,.07-np.abs(rr-.27)*2-np.abs(np.sin(th*2+.6))*.09); a=mix(a,col('6d7a57'),lf*.5)
    b=noise(n,2.4,61,1); a=mix(a,col('a2926e'),ss(.62,1.,b)*.22)*(.96+.06*fine(n,5)[...,None]); a=mix(a,flat(n,'cbc7b3'),.18); save('wallpaper',a,fine(n,6)*.1,.84,0,ns=4)
@tex
def corrugated():
    n=N;X,Y=grid(n); h=np.sin(X*np.pi*2*14)*.5+.5; b=noise(n,2.0,71,1,ay=.3); r=ss(.57,.72,b*.7+noise(n,1.3,72,8)*.35); sp=noise(n,.6,73,30)
    a=mix(col('8d9190'),col('a7aaa6'),sp)*(.9+.15*b[...,None]); ru=mix(col('5d3319'),col('9a5a2c'),noise(n,1.4,74,6)); a=mix(a,ru,r)
    lap=ss(0,.006,np.abs(Y-.5)); sc=dots(n,[((k+.25)/14,.52) for k in range(0,14,2)],.006); s=1-ss(.8,1.1,sc); h=h+s*.5-(1-lap)*.3
    save('corrugated',a*(lap*.5+.5)[...,None],h,.45+.45*r,.85*(1-r),ao=.7+.3*np.sin(X*np.pi*2*14)*.5+.15,ns=30)
@tex
def paint():
    """painted steel, tint mask in alpha: chips+dust are untinted"""
    n=N;b=noise(n,2.2,81,1); m=noise(n,1.4,82,10); ch=ss(.80,.815,m*.72+b*.36); sc=scratches(n,90,83,2,.02,.12); ch=np.maximum(ch,ss(.55,.8,sc)*.8)
    ed=ss(.77,.80,m*.72+b*.36)*(1-ch); dust=ss(.45,.8,noise(n,1.8,85,2))*.35
    a=flat(n,'e9e9e6')*(.93+.09*fine(n,6)[...,None]); a=mix(a,col('6b3d22'),ch); a=mix(a,col('c9c4ba'),ed*.5); t=(1-ch)*(1-dust*.6); a=mix(a,col('a08a68'),dust*(1-ch))
    save('paint',a,(1-ch)*.25+fine(n,8)*.03,.38+.3*dust+.4*ch,.0+.35*ch,tint=t,ns=9)
@tex
def rubber():
    n=512;f=noise(n,1,91,10); a=flat(n,'1c1b1a')*(.8+.4*f[...,None]); d=ss(.45,.8,noise(n,2,92,1)); a=mix(a,col('6e5f49'),d*.55); save('rubber',a,f*.3,.88,0,ns=8)
# ---------- ground ----------
def stones(n,seed,layers=((180,.55),(700,.4))):
    H=np.zeros((n,n));T=np.zeros((n,n))
    for k,(c,r0) in enumerate(layers):
        d,i=worley(n,c,seed+k,2); r=rng(seed+k).random(c)[i]; s=np.sqrt(np.clip(1-(d[0]/(r0*(.4+r)))**2,0,1))*(.4+r)*(180/c)**.5; m=s>H; H=np.where(m,s,H); T=np.where(m,rng(seed+9+k).random(c)[i],T)
    return H,T
@tex
def dirt():
    n=N;b=noise(n,2.2,101,1); f=noise(n,1.6,102,6); H,T=stones(n,103,((120,.22),(900,.3))); cr,_=worley(n,60,104); c=ss(.0,.05,cr[1]-cr[0]+(f-.5)*.12); st=ss(.05,.12,H)
    a=mix(col('8a6f4e'),col('b0956d'),b*.5+f*.5); a=mix(a,mix(col('7d7364'),col('a89c86'),T),st*.85)*(.85+.25*fine(n,7)[...,None]); a*=(.8+.2*c)[...,None]
    save('dirt',a,f*.5+H*.5+c*.12,.95,0,ns=14)
@tex
def gravel():
    n=N;H,T=stones(n,111,((260,.62),(900,.6),(3000,.6))); f=noise(n,1.6,112,6); a=mix(col('6f675a'),col('b7ab95'),T)*(.75+.5*H[...,None])*(.85+.3*fine(n,7)[...,None]); a=mix(a,col('94805f'),ss(.45,.7,f)*.35)
    save('gravel',a,H*.9+f*.1,.92,0,ao=.35+.65*ss(0,.5,H),ns=18)
@tex
def asphalt():
    n=N;H,T=stones(n,121,((2600,.6),(9000,.6))); b=noise(n,2.4,122,1); cr,_=worley(n,9,123); w=noise(n,1.8,124,3); c=1-ss(.004,.022,np.abs(cr[1]-cr[0]+(w-.5)*.16)); c*=ss(.48,.56,noise(n,2.2,125,1)); a=mix(col('4c4a47'),col('6f6b64'),T*.6+b*.4); a=mix(a,col('9a8767'),ss(.42,.75,b)*.5); a*=(1-c*.75)[...,None]
    save('asphalt',a,H*.35-c*.7+b*.1,.9,0,ns=9)
@tex
def drygrass():
    n=N;h=np.zeros((n,n)); c=np.zeros((n,n))
    for k in range(5):
        s=scratches(n,5200,131+k,2,.012,.04,ang=k*.7+.2); m=s*(.5+.12*k)>h; h=np.where(m,s*(.5+.12*k),h); c=np.where(m,k/5,c)
    b=noise(n,2.3,136,1); a=mix(col('5a4d33'),mix(col('8b8450'),col('b9a672'),c),ss(.08,.4,h)); a=mix(a,a*col('8a9a58')*1.8,ss(.45,.7,b)*.35)*(.8+.3*fine(n,2)[...,None])
    save('drygrass',a,h*.8+noise(n,1.8,137,3)*.4,.93,0,ns=12)
@tex
def soil():
    n=N;f=noise(n,1.5,141,5); H,T=stones(n,142,((300,.5),(1500,.5))); a=mix(col('4a3826'),col('7a6143'),f*.6+T*.4)*(.6+.6*H[...,None]+.15); save('soil',a,H*.7+f*.5,.97,0,ns=16)
def rockh(n,seed,ax=.35):
    a=noise(n,2.2,seed,1,ax=ax); r=1-np.abs(noise(n,1.9,seed+1,2,ax=ax)-.5)*5; d,_=worley(n,26,seed+2,2,1,2); return a*.8+np.clip(r,0,1)*.28+ss(0,.25,d[1]-d[0])*.35
@tex
def rock():
    n=N;h=rockh(n,151); f=noise(n,1.2,154,10); a=mix(col('6a6258'),col('a89d8b'),h*.8+f*.3)*(.85+.25*fine(n,5)[...,None]); a=mix(a,col('8a6b4a'),ss(.55,.8,noise(n,2,155,2))*.35); save('rock',a*(cavity(h,10,3)[...,None]),h+f*.08,.9,0,ns=26)
@tex
def basalt():
    n=N;d,i=worley(n,64,161,2); r=rng(162).random(64)[i]; e=ss(.02,.12,d[1]-d[0]); f=noise(n,1.5,163,5); a=mix(col('22262a'),col('474c4e'),r*.5+f*.5)*(.5+.5*e[...,None]); a=mix(a,col('5c5a3f'),ss(.6,.8,noise(n,1.8,164,3))*.3); save('basalt',a,e*.5+r*.25+f*.18,.62+.2*f,0,ns=20)
@tex
def sand():
    n=N;X,Y=grid(n); w=noise(n,2.4,171,1); r=np.sin((Y*22+(w-.5)*9)*np.pi*2)*.5+.5; f=noise(n,.4,172,60); a=mix(col('b58e62'),col('d9b98a'),r*.4+w*.4)*(.88+.22*f[...,None]); save('sand',a,r*.35+f*.06,.95,0,ns=12)
@tex
def regolith():
    n=N;f=noise(n,1.7,181,3); H,T=stones(n,182,((50,.25),(500,.32),(2400,.4))); C=np.zeros((n,n))
    for c,s in((18,1.),(90,.5),(400,.25)):
        d,i=worley(n,c,183+c,1); q=d[0]/(.32+.25*rng(c).random(c)[i]); C+=s*(np.exp(-((q-1)/.18)**2)*.5-ss(1,.2,q)*.6)
    a=mix(col('6d6b68'),col('9a9793'),f*.5+T*.3+C*.15)*(.86+.24*fine(n,3)[...,None]); save('regolith',a,f*.4+H*.35+C*.45,.97,0,ns=18)
@tex
def ice():
    n=N;w=noise(n,2.6,191,2); cr,_=worley(n,22,192); c=1-ss(.0,.03,np.abs(cr[1]-cr[0]+(w-.5)*.35)); c2=1-ss(0,.02,np.abs(worley(n,90,195)[0][1]-worley(n,90,195)[0][0]+(w-.5)*.5)); s=ss(.52,.72,noise(n,2.5,193,1)); a=mix(col('6f9fae'),col('b4d3da'),w); a=mix(a,col('e6f1f3'),np.clip(c*.7+c2*.35,0,1)); a=mix(a,col('dfe8ea'),s*.85)
    save('ice',a,w*.4+s*.25-c*.12+s*fine(n,4)*.1,.14+.6*s+.15*c,0,ns=9)
@tex
def snow():
    n=N;f=noise(n,2.1,201,1); X,Y=grid(n); r=noise(n,1.6,202,3,ax=.3); a=mix(col('cfd9de'),col('f1f4f5'),f*.5+r*.5); save('snow',a*(.96+.06*fine(n,2)[...,None]),f*.5+r*.4+fine(n,9)*.05,.82,0,ns=9)
@tex
def sulfur():
    n=N;f=noise(n,1.9,211,2); H,T=stones(n,212,((90,.3),(900,.35))); p=ss(.45,.7,noise(n,2.2,213,1)); a=mix(col('b79a3f'),col('dfcf82'),f); a=mix(a,col('8a4a24'),p*.6); a=mix(a,col('3a332b'),ss(.62,.75,noise(n,1.9,214,2))*.8)*(.86+.24*fine(n,3)[...,None]); save('sulfur',a,f*.6+H*.4,.93,0,ns=14)
# ---------- concrete / industrial ----------
@tex
def concrete():
    n=N;X,Y=grid(n); b=noise(n,2.3,221,1); f=noise(n,1.4,222,8); u=np.minimum(X*2%1,1-X*2%1)/2; v=np.minimum(Y*1%1,1-Y%1); g=ss(.0015,.004,np.minimum(u,v)); tie=dots(n,[(.125+.25*i,.2+.6*j) for i in range(4) for j in range(2)],.011); t=ss(.8,1.05,tie)
    wd,wi=worley(n,2600,223,1)[:2]; rr=rng(3).random(2600)**5*.0052+.0004; pits=ss(-.0004,.0008,wd[0]-rr[wi]); st=ss(.5,.85,noise(n,1.9,224,2,ay=.1)); a=mix(col('858179'),col('a29e95'),b*.6+f*.4); a=mix(a,col('67635b'),st*.30); a*=(.965+.07*noise(n,1.9,225,1,ax=.3))[...,None]; a*=(.6+.4*g)[...,None]*(.5+.5*t)[...,None]*(.62+.38*pits)[...,None]
    save('concrete',a,g*.3+t*.4+pits*.10+f*.06,.86,0,ao=(.6+.4*g)*(.4+.6*t),ns=12)
@tex
def confloor():
    n=N;b=noise(n,2.4,231,1); f=noise(n,1.4,232,6); X,Y=grid(n); g=ss(.001,.003,np.minimum(np.minimum(X,1-X),np.minimum(Y,1-Y))); st=ss(.5,.95,noise(n,2.1,233,2)); sc=scratches(n,140,234,1,.05,.4); a=mix(col('6b6a66'),col('8f8d87'),b*.6+f*.4); a=mix(a,col('55524c'),st*.42); a=a*(.5+.5*g)[...,None]+sc[...,None]*.05
    save('confloor',a,g*.4+f*.05,.42+.35*f+.12*st,0,ao=.5+.5*g,ns=7)
@tex
def walltile():
    n=N;X,Y=grid(n); k=10; i=np.floor(X*k)+np.floor(Y*k)*k; u,v=X*k%1,Y*k%1; d=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v)); g=ss(.02,.07,d); t=rng(6).random(k*k)[i.astype(int)]; b=noise(n,2.2,241,1); a=mix(col('b7b8ae'),col('d3d3c8'),t*.6+b*.4); a=mix(col('5f5d52'),a,g); a=mix(a,col('7d745c'),ss(.55,.85,b)*.3)
    save('walltile',a,g*.5+(t-.5)*.04*u,.22+.6*(1-g)+.12*b,0,ao=.5+.5*g,ns=14)
@tex
def rustmetal():
    n=N;b=noise(n,2.1,251,1); f=noise(n,1.4,252,8); r=ss(.42,.62,b*.6+f*.45); a=mix(col('6c6e6d'),col('8a8b88'),f); ru=mix(col('4d2915'),col('a5622f'),noise(n,1.3,253,6)); a=mix(a,ru,r)*(.8+.3*fine(n,4)[...,None]); save('rustmetal',a,f*.25+r*.25+noise(n,1,254,30)*.12*r,.5+.42*r,.8*(1-r),ns=14)
@tex
def steel():
    n=N;g=noise(n,.8,261,6,ax=.02); b=noise(n,2.2,262,1); s=scratches(n,220,263,1,.02,.25); a=mix(col('7d8082'),col('9da0a1'),g*.6+b*.4)+s[...,None]*.08; save('steel',a,g*.12-s*.05,.30+.22*g+.18*b,.95,ns=4)
@tex
def darkmetal():
    n=N;b=noise(n,2.2,271,1); f=noise(n,1.0,272,20); s=scratches(n,160,273,1,.01,.2); w=ss(.62,.72,b*.6+f*.45); a=mix(col('26282a'),col('36393b'),b)+s[...,None]*.12; a=mix(a,col('77736b'),w*.35); save('darkmetal',a,f*.15-s*.08,.48+.2*f-.1*w,.55+.2*w,ns=6)
@tex
def grate():
    n=512;X,Y=grid(n); k=8; u,v=X*k%1,Y*k%1; o=(np.floor(X*k)+np.floor(Y*k))%2; a1=np.where(o==0,u-.5,v-.5);b1=np.where(o==0,v-.5,u-.5); d=np.hypot(a1/.36,b1/.13); r=1-ss(.7,1.05,d); f=noise(n,1.4,281,4); a=mix(col('4a4c4d'),col('6d6f70'),r*.6+f*.4); save('grate',a,r*.5,.42+.2*f,.8,ns=14)
@tex
def rubberfloor():
    n=512;X,Y=grid(n); k=12; u,v=X*k%1-.5,(Y*k+.5*(np.floor(X*k)%2))%1-.5; r=1-ss(.26,.36,np.hypot(u,v)); f=noise(n,1.8,291,2); a=mix(col('17191a'),col('2e3132'),r*.5+f*.4); a=mix(a,col('5f594e'),ss(.5,.8,f)*.25); save('rubberfloor',a,r*.5,.62+.2*f,0,ns=12)
# ---------- spacecraft ----------
@tex
def hull():
    n=2048;D,I,R=panels(n,301,7,.055); r=rng(302); t=r.random(len(R))[I]; g=ss(.0006,.0016,D); b=noise(n,2.1,303,1); f=noise(n,1.2,304,12)
    pts=[]
    for (x,y,w,h) in R:
        for s in np.arange(.012,w-.008,.024): pts+=[(x+s,y+.006),(x+s,y+h-.006)]
        for s in np.arange(.024,h-.02,.024): pts+=[(x+.006,y+s),(x+w-.006,y+s)]
    s=1-ss(.7,1.1,dots(n,pts,.0013)); a=mix(col('c9c5ba'),col('dedbd2'),t); a=mix(a,col('b8b0a0'),(t>.88)*.7); a*=(.93+.1*b)[...,None]
    stn=ss(.5,.85,noise(n,1.7,305,2,ay=.12))*.4+blur(1-g,6)*.9; a=mix(a,col('6f675a'),np.clip(stn,0,1)*.42); a*=(.35+.65*g)[...,None]*(1-.35*s)[...,None]; sc=scratches(n,120,306,2,.005,.05); a=mix(a,col('8a867d'),sc*.5)
    save('hull',a,g*.4+(t-.5)*.08+s*.1+f*.02,.44+.2*b+.15*(t>.7)+.1*np.clip(stn,0,1),.04,ao=.45+.55*g,ns=9,q=84)
@tex
def tps():
    """ceramic tile heat shield: staggered hex-ish blocks, individually aged"""
    n=2048;X,Y=grid(n); k=16; row=np.floor(Y*k); u=(X*k+.5*(row%2))%k; c=np.floor(u); idn=(row*k+c).astype(int); du,dv=u%1,Y*k%1; d=np.minimum(np.minimum(du,1-du),np.minimum(dv,1-dv)); g=ss(.012,.045,d); r=rng(311); t=r.random(k*k)[idn]; b=noise(n,2.2,312,1); f=noise(n,1.2,313,10)
    a=mix(col('1d1f21'),col('34373a'),t*.7+b*.3); a=mix(a,col('5a5650'),(t>.93)*.6); a=mix(a,col('8b857a'),ss(.55,.8,noise(n,1.6,314,2,ay=.15))*.28); a*=(.4+.6*g)[...,None]
    save('tps',a,g*.45+(t-.5)*.1+f*.05,.74-.18*b+.08*t,0,ao=.35+.65*g,ns=10,q=84)
@tex
def quilt():
    n=N;X,Y=grid(n); k=8; p=np.abs(np.sin(X*np.pi*k))**.55*np.abs(np.sin(Y*np.pi*k))**.55; w=noise(n,2.6,321,2); st=1-ss(.0,.02,np.minimum(np.abs((X*k+.5)%1-.5),np.abs((Y*k+.5)%1-.5))); wv=fine(n,322,.2,120); a=flat(n,'dcdcd6')*(.62+.42*p[...,None])*(.92+.12*w[...,None])*(.95+.08*wv[...,None]); save('quilt',a,p*.9+w*.3+wv*.008,.72,0,ao=.35+.65*p,tint=np.ones((n,n)),ns=26)
@tex
def ribfab():
    n=N;X,Y=grid(n); k=16; r=np.abs(np.sin(Y*np.pi*k))**.5; w=noise(n,2.6,331,2,ax=.4); wv=fine(n,332,.2,140); a=flat(n,'d6d2cb')*(.45+.6*r[...,None])*(.88+.2*w[...,None])*(.92+.12*wv[...,None]); wear=ss(.55,.8,noise(n,2,333,2)); a=mix(a,a*1.35,wear*.4); save('ribfab',a,r+w*.2+wv*.008,.6+.15*wear,0,ao=.3+.7*r,tint=np.ones((n,n)),ns=22)
@tex
def cabin():
    """powder-coated interior closeout panels, tintable: rounded recessed seams, small flush quarter-turn fasteners, a wiring raceway, vents and printed labels"""
    n=N;X,Y=grid(n); R=[(0,0,.5,.42),(.5,0,.25,.42),(.75,0,.25,.42),(0,.42,1,.075),(0,.495,.25,.505),(.25,.495,.5,.505),(.75,.495,.25,.505)]; g=np.zeros((n,n)); t=np.zeros((n,n)); ed=np.ones((n,n)); rd=.016; tn=rng(343).random(len(R))
    for k,(x,y,w,h) in enumerate(R):
        px=np.abs((X-x-w/2+.5)%1-.5)-(w/2-.0022-rd) if w<1 else np.full((n,n),-1.); py=np.abs((Y-y-h/2+.5)%1-.5)-(h/2-.0022-rd); d=-(np.hypot(np.maximum(px,0),np.maximum(py,0))+np.minimum(np.maximum(px,py),0)-rd); m=d>0; g=np.maximum(g,ss(0,.0022,d)); t[m]=tn[k]; ed[m]=np.minimum(d[m],1)
    pts=[]
    for x,y,w,h in R:
        if w>=1: pts+=[(q,y+h/2) for q in np.arange(.0625,1,.125)]; continue
        a=.02; xs=np.linspace(x+a,x+w-a,2 if w<.3 else 4); ys=np.linspace(y+a,y+h-a,3); pts+=[(u,v) for u in(x+a,x+w-a) for v in ys]+[(u,v) for v in(y+a,y+h-a) for u in xs[1:-1]]
    q=dots(n,pts,.0042); s=1-ss(.8,1.05,q); ring=ss(.95,1.1,q)*(1-ss(1.2,1.6,q))
    slot=np.zeros((n,n))
    for v in np.linspace(.62,.72,7): slot=np.maximum(slot,(1-ss(.0030,.0046,np.abs(Y-v)))*(1-ss(.066,.070,np.abs(X-.875))))
    ink=np.zeros((n,n)); r=rng(347)
    for lx,ly,lw in((.045,.045,.10),(.30,.54,.13),(.79,.05,.08),(.545,.36,.09)):
        for ln in range(3):
            x0=lx
            while x0<lx+lw*(1-.22*ln): 
                wd=r.uniform(.004,.016); ink=np.maximum(ink,((X>x0)&(X<x0+wd)&(np.abs(Y-ly-ln*.0105)<(.0030 if ln else .0042))).astype(float)); x0+=wd+.0045
    ink=blur(ink,.6)*(.75+.25*noise(n,.6,348,30)); orange=noise(n,.5,342,60); soft=noise(n,2.4,345,1); sc=blur(scratches(n,46,344,1,.008,.05),.5); hand=ss(.60,.80,noise(n,2.0,346,2))*ss(.0,.05,ed)
    chip=ss(.66,.72,noise(n,1.1,349,16))*(1-ss(.0015,.006,ed))*g
    a=flat(n,'e6e4dd')*(.955+.045*t[...,None])*(.975+.03*soft[...,None])*(.34+.66*g[...,None]); a=mix(a,col('9a988f'),s*.75); a=mix(a,col('a9a69c'),np.clip(sc*.35+hand*.10,0,1)); a*=(1-.34*ring)[...,None]; a=mix(a,col('1c1d1c'),slot*.9); a=mix(a,col('3a3c3b'),ink*.72); a=mix(a,col('8b8a86'),chip*.6)
    save('cabin',a,g*.34+s*.05+orange*.012-ring*.06-slot*.35,.50+.10*orange+.06*soft-.10*hand+.25*slot,.0+.55*s+.4*chip,ao=(.55+.45*g)*(1-.6*slot),tint=1-np.clip(s+slot+ink+chip*.7,0,1),ns=12)
@tex
def foil():
    n=N;d,i=worley(n,240,351,2); r=rng(352); th=r.random(240)[i]*6.28; m=r.random(240)[i]; X,Y=grid(n); p=(np.cos(th)*X+np.sin(th)*Y); w=noise(n,1.5,353,5); h=np.abs(np.sin(p*70+w*7))*.25*m+w*.6+d[0]*.3; a=mix(col('b7793f'),col('e8b06f'),w*.7+m*.3); save('foil',a,h,.24+.14*m,.95,ns=26)
@tex
def radiator():
    n=N;X,Y=grid(n); r=np.abs(np.sin(X*np.pi*16))**.35; v=ss(.002,.006,np.minimum(Y%.25,.25-Y%.25)); b=noise(n,2,361,1); a=mix(col('6e6a66'),col('8f8a84'),b)*(.6+.4*r[...,None]); a=mix(a,col('9a6a48'),ss(.5,.8,b)*.4)*(.5+.5*v[...,None]); save('radiator',a,r*.5*v,.4+.2*b,.6,ns=16)
@tex
def canvas():
    n=N;X,Y=grid(n); wv=(np.sin(X*np.pi*2*128)*np.sin(Y*np.pi*2*128))*.5+.5; w=noise(n,2.7,371,2); fo=np.abs(noise(n,2.7,372,2)-.5)*4; a=flat(n,'c9c3b1')*(.82+.25*w[...,None])*(.92+.1*wv[...,None]); a=mix(a,col('7b705a'),ss(.6,.85,noise(n,2,373,1))*.35); save('canvas',a,w*.8+np.clip(fo,0,1)*.4+wv*.02,.88,0,tint=np.ones((n,n)),ns=14)
@tex
def suitfab():
    n=N;X,Y=grid(n); wv=(np.sin((X+Y)*np.pi*2*90)*.5+.5)*.5+(np.sin((X-Y)*np.pi*2*90)*.5+.5)*.5; w=noise(n,2.7,381,2); fo=1-np.abs(noise(n,2.7,382,2,ay=1.8)-.5)*6; a=flat(n,'d9d6cd')*(.86+.18*w[...,None])*(.94+.08*wv[...,None]); a=mix(a,col('9b8f7b'),ss(.6,.85,noise(n,2,383,1))*.3); save('suitfab',a,np.clip(fo,0,1)*.5+w*.5+wv*.015,.86,0,tint=np.ones((n,n)),ns=14)
@tex
def cloth():
    n=1024;X,Y=grid(n); d=np.sin((X+Y)*np.pi*2*150)*.5+.5; th=np.sin(Y*np.pi*2*300)*.5+.5; fz=noise(n,.7,393,60); w=noise(n,2.4,391,2); sl=noise(n,1.2,394,40,ax=.08); a=flat(n,'dcdcdc')*(.86+.16*w[...,None])*(.95+.035*d[...,None]+.03*th[...,None])*(.93+.14*sl[...,None]); h=d*.10+th*.05+fz*.18+sl*.20+w*.10; save('cloth',a,h,.90+.06*fz,0,tint=np.ones((n,n)),ns=3.2)
@tex
def skin():
    n=512;p=worley(n,5000,401,1)[0][0]; b=noise(n,2,402,2); a=flat(n,'e6d2c4')*(.92+.12*b[...,None]); a=mix(a,col('dcae9a'),ss(.55,.85,b)*.35); save('skin',a,p*.25+b*.2,.52+.1*b,0,tint=np.ones((n,n))*.99,ns=3)
@tex
def solar():
    n=N;X,Y=grid(n); k=6; u,v=X*k%1,Y*k%1; d=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v)); g=ss(.02,.035,d); bus=1-ss(.008,.014,np.minimum(np.abs(u-.33),np.abs(u-.66))); fi=(np.sin(Y*np.pi*2*k*24)*.5+.5)**6*.25; b=noise(n,2,411,2); a=mix(col('0d1630'),col('1c2c55'),b*.6+rng(1).random(36)[(np.floor(X*k)+np.floor(Y*k)*k).astype(int)]*.4); a=mix(a,col('9aa0a8'),np.clip(bus+fi,0,1)*.7); a=mix(col('b9bbb8'),a,g); save('solar',a,g*.2,.22+.2*(1-g),.3,ns=4)
@tex
def hair():
    n=1024; a_=noise(n,1.2,471,6,ay=.010); b_=noise(n,.8,472,30,ay=.006); c_=noise(n,2.2,473,2,ay=.25); h=np.clip(a_*.45+b_*.55,0,1); a=flat(n,'ece8e2')*(.50+.58*h[...,None])*(.84+.32*c_[...,None]); save('hair',a,h,.50+.22*b_,0,tint=np.ones((n,n)),ns=5)
@tex
def plaid():
    n=1024;X,Y=grid(n); k=5; wb=noise(n,2.4,483,2)*.012-.006; u,v=(X+wb)*k%1,(Y+wb[::-1])*k%1; f=lambda t:np.clip(ss(.23,.21,np.abs(t-.5))*1.+ss(.035,.025,np.abs(t-.1))*.6,0,1); A,B=f(u),f(v); d=np.sin((X+Y)*np.pi*2*96)*.5+.5; fz=noise(n,.7,484,60); w=noise(n,2.4,481,2); a=flat(n,'e8e2d6')*(1-.38*A[...,None])*(1-.38*B[...,None]); st=ss(.012,.006,np.abs(u-.30))*.5+ss(.012,.006,np.abs(v-.30))*.5; a=mix(a,col('f2e6c8'),st*.55); a=a*(.86+.18*w[...,None])*(.97+.03*d[...,None])*(.94+.1*fz[...,None]); save('plaid',a,d*.08+fz*.40+w*.12,.94,0,tint=np.ones((n,n)),ns=3)
@tex
def denim():
    n=1024;X,Y=grid(n); d=np.sin((X*1.+Y*2.)*np.pi*2*64)*.5+.5; sl=noise(n,1.,502,30,ay=.06); sw=noise(n,1.,503,30,ax=.06); w=noise(n,2.5,501,2); fd=ss(.35,.85,w); a=mix(flat(n,'b4bccb'),col('f2f4f6'),np.clip(d*.30+sl*.42+fd*.26-.24,0,1)); a=a*(.80+.30*sl[...,None])*(.92+.14*sw[...,None]); save('denim',a,d*.42+sl*.28+sw*.18,.93,0,tint=np.ones((n,n)),ns=6)
@tex
def boot():
    n=512; (d0,d1),_=worley(n,2600,511,2); c=d1-d0; b=noise(n,2.2,512,2); sc=noise(n,1.5,513,6,ax=.25); cr=ss(.0,.35,c/(np.percentile(c,90)+1e-6)); s_=ss(.60,.78,sc); a=flat(n,'d4ccc4')*(.62+.30*b[...,None])*(.90+.10*cr[...,None]); a=mix(a,col('c9b79c'),s_*.34); save('boot',a,cr*.5+b*.3,np.clip(.50+.30*s_+.10*b,0,1),0,tint=np.ones((n,n)),ns=5)
@tex
def card_hair():
    """four lock variants side by side: root at v=0, tapering tips at v=1"""
    from PIL import Image
    n=512; ss_=3; H=n*ss_; W=n//4*ss_; r=rng(531); out=np.zeros((n,n,4),np.float32); v=np.linspace(0,1,H)[:,None]; xs=(np.arange(W)+.5)[None]/W
    for k in range(4):
        al=np.zeros((H,W),np.float32); lu=np.full((H,W),.55,np.float32); m=(34,28,40,24)[k]
        for i in range(m):
            x0=r.uniform(.10,.90); x1=.5+(x0-.5)*r.uniform(.45,1.05)+r.normal(0,.04); a_=r.uniform(-.05,.05); ph=r.uniform(0,6.28); L=r.uniform(.62,1.) if i%3 else r.uniform(.40,.8); c=x0+(x1-x0)*v**1.4+a_*np.sin(v*r.uniform(3,6)+ph)-a_*math.sin(ph); w=r.uniform(.010,.026)*(1-np.clip(v/L,0,1)**2.2)*ss(-.02,.05,v)+1e-5; q=np.clip((w-np.abs(xs-c))/(1.2/W)+.5,0,1)*(v<L); t=r.uniform(.55,1.)*(.86+.14*np.clip(1-((xs-c)/w)**2,0,1)); al=np.maximum(al,q); lu=np.where(q>.45,t,lu)
        A=al.reshape(n,ss_,W//ss_,ss_).mean((1,3)); L_=(lu*al).reshape(n,ss_,W//ss_,ss_).mean((1,3))/np.maximum(A,1e-3); L_=np.where(A>.02,L_,.72); out[:,k*n//4:(k+1)*n//4,:3]=(L_*np.linspace(.80,1.,n)[:,None])[...,None]; out[:,k*n//4:(k+1)*n//4,3]=np.clip(A,0,1)
    Image.fromarray((np.clip(out,0,1)*255+.5).astype(np.uint8),'RGBA').save(f'{OUT}/card_hair.webp',quality=90,method=4,exact=True,alpha_quality=92)
# ---------- console atlas ----------
@tex
def console():
    """2048 atlas of 4x4 distinct instrument panels; emissive map separately"""
    from PIL import ImageDraw,ImageFont
    n=2048; S=2; A=Image.new('RGB',(n,n),(54,56,54)); H=Image.new('L',(n,n),110); E=Image.new('RGB',(n,n),0); Rg=Image.new('L',(n,n),140); M=Image.new('L',(n,n),0); da,dh,de,dr,dm=[ImageDraw.Draw(i) for i in(A,H,E,Rg,M)]; r=rng(421)
    try: ft=[ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',s) for s in(11,14,18)]
    except Exception: ft=[ImageFont.load_default()]*3
    W=['PUMP A','PUMP B','BUS 1','BUS 2','CABIN','VALVE','XFEED','HTR','FAN','LOOP','RCS','GYRO','COMM','AUX','VENT','ISOL','TEMP','PRESS','FLOW','LEVEL','MAIN','STBY','N2','O2','CO2','H2O','INV','CELL','SEAL','ARM']
    def lab(x,y,t=None,f=0,c=(205,203,190)): da.text((x,y),t or W[r.integers(len(W))],font=ft[f],fill=c,anchor='mm')
    def screw(x,y): da.ellipse([x-6,y-6,x+6,y+6],fill=(120,118,112)); dh.ellipse([x-6,y-6,x+6,y+6],fill=140); da.line([x-4,y-3,x+4,y+3],fill=(40,40,38),width=2); dm.ellipse([x-6,y-6,x+6,y+6],fill=200)
    def toggle(x,y): da.rounded_rectangle([x-13,y-20,x+13,y+20],4,fill=(28,29,29)); dh.rounded_rectangle([x-13,y-20,x+13,y+20],4,fill=96); da.ellipse([x-9,y-9,x+9,y+9],fill=(140,138,130)); up=r.random()<.7; dy=-14 if up else 14; da.line([x,y,x,y+dy],fill=(214,212,204),width=8); dh.line([x,y,x,y+dy],fill=230,width=8); da.ellipse([x-5,y+dy-5,x+5,y+dy+5],fill=(236,234,226)); dm.ellipse([x-9,y-9,x+9,y+9],fill=190); lab(x,y+31); led(x,y-31,.4 if up else .1)
    def led(x,y,p=.5):
        cs=[(120,255,150),(255,186,84),(255,96,64),(150,215,255)]; c=cs[int(r.choice(4,p=[.45,.35,.06,.14]))]; on=r.random()<p; da.ellipse([x-5,y-5,x+5,y+5],fill=c if on else (52,44,38)); 
        if on: de.ellipse([x-5,y-5,x+5,y+5],fill=c)
    def button(x,y,w=22,h=16):
        cs=[(196,190,172),(176,120,52),(150,52,40),(92,118,132),(60,62,60)]; c=cs[int(r.choice(5,p=[.4,.18,.08,.14,.2]))]; da.rounded_rectangle([x-w-3,y-h-3,x+w+3,y+h+3],5,fill=(24,25,25)); dh.rounded_rectangle([x-w-3,y-h-3,x+w+3,y+h+3],5,fill=92); da.rounded_rectangle([x-w,y-h,x+w,y+h],4,fill=c); dh.rounded_rectangle([x-w,y-h,x+w,y+h],4,fill=172); t=W[r.integers(len(W))]; da.text((x,y),t,font=ft[0],fill=(20,20,18) if sum(c)>260 else (225,222,210),anchor='mm')
        if r.random()<.35: k=tuple(int(v*.75) for v in c); de.rounded_rectangle([x-w+2,y-h+2,x+w-2,y+h-2],4,fill=k)
    def knob(x,y,R=22):
        for a in range(0,300,30): t=np.radians(a+120); da.line([x+np.cos(t)*(R+6),y+np.sin(t)*(R+6),x+np.cos(t)*(R+11),y+np.sin(t)*(R+11)],fill=(200,198,186),width=2)
        da.ellipse([x-R,y-R,x+R,y+R],fill=(22,23,23)); dh.ellipse([x-R,y-R,x+R,y+R],fill=210); da.ellipse([x-R+5,y-R+5,x+R-5,y+R-5],fill=(48,50,50)); dh.ellipse([x-R+5,y-R+5,x+R-5,y+R-5],fill=235); t=np.radians(r.integers(120,420)); da.line([x,y,x+np.cos(t)*R*.85,y+np.sin(t)*R*.85],fill=(240,238,230),width=4); lab(x,y+R+20)
    def gauge(x,y,R=40):
        da.ellipse([x-R-5,y-R-5,x+R+5,y+R+5],fill=(112,110,104)); dh.ellipse([x-R-5,y-R-5,x+R+5,y+R+5],fill=170); dm.ellipse([x-R-5,y-R-5,x+R+5,y+R+5],fill=180); da.ellipse([x-R,y-R,x+R,y+R],fill=(14,16,17)); dh.ellipse([x-R,y-R,x+R,y+R],fill=100); dr.ellipse([x-R,y-R,x+R,y+R],fill=40); dm.ellipse([x-R,y-R,x+R,y+R],fill=0); g=(236,214,160)
        for k in range(0,271,15): t=np.radians(k+135); q=.72 if k%45==0 else .82; L=[x+np.cos(t)*R*q,y+np.sin(t)*R*q,x+np.cos(t)*R*.93,y+np.sin(t)*R*.93]; da.line(L,fill=g,width=2); de.line(L,fill=(150,128,82),width=2)
        t=np.radians(135+r.uniform(30,220)); L=[x,y,x+np.cos(t)*R*.75,y+np.sin(t)*R*.75]; da.line(L,fill=(255,120,60),width=3); de.line(L,fill=(210,84,34),width=3); lab(x,y+R*.55,c=(210,190,140))
    def screen(x,y,w,h):
        da.rounded_rectangle([x-7,y-7,x+w+7,y+h+7],6,fill=(30,31,31)); dh.rounded_rectangle([x-7,y-7,x+w+7,y+h+7],6,fill=150); da.rectangle([x,y,x+w,y+h],fill=(8,16,18)); dh.rectangle([x,y,x+w,y+h],fill=100); dr.rectangle([x,y,x+w,y+h],fill=30); c=[(255,190,96),(120,232,200),(255,214,150)][r.integers(3)]; de.rectangle([x,y,x+w,y+h],fill=tuple(int(v*.05) for v in c)); m=r.integers(3)
        if m==0:
            for j in range(int(h//16)): t=''.join(r.choice(list('0123456789.  -'),int(w//9))); de.text((x+6,y+4+j*16),t,font=ft[0],fill=tuple(int(v*(.5+.4*r.random())) for v in c))
        elif m==1:
            for q in range(3): p=np.cumsum(r.normal(0,h*.03,int(w)//4)); p=p-p.mean(); de.line([(x+k*4,y+h*(.25+.25*q)+np.clip(p[k],-h*.2,h*.2)) for k in range(len(p))],fill=tuple(int(v*(.9-.22*q)) for v in c),width=2)
            for q in range(1,5): de.line([x,y+h*q/5,x+w,y+h*q/5],fill=tuple(int(v*.14) for v in c))
        else:
            for q in range(6): v=r.random(); de.rectangle([x+w*.1,y+h*(.08+.15*q),x+w*(.1+.8*v),y+h*(.16+.15*q)],fill=tuple(int(k*.6) for k in c))
    def breaker(x,y): da.ellipse([x-8,y-8,x+8,y+8],fill=(16,16,16)); dh.ellipse([x-8,y-8,x+8,y+8],fill=215); da.ellipse([x-4,y-4,x+4,y+4],fill=(190,186,172)); lab(x,y+17,str(r.choice([2,5,10,15,20])))
    C=n//4; bases=[(66,69,66),(84,82,72),(46,49,51),(110,104,88)]
    for gy in range(4):
        for gx in range(4):
            X0,Y0=gx*C,gy*C; b=bases[(gx+gy*3)%4]; da.rectangle([X0,Y0,X0+C,Y0+C],fill=(18,18,18)); dh.rectangle([X0,Y0,X0+C,Y0+C],fill=80); y=Y0+8
            while y<Y0+C-60:
                hh=int(r.choice([112,152,200])); hh=min(hh,Y0+C-8-y); 
                if Y0+C-8-(y+hh)<70: hh=Y0+C-8-y
                x=X0+8
                while x<X0+C-60:
                    ww=int(r.choice([150,240,330,496])); ww=min(ww,X0+C-8-x)
                    if X0+C-8-(x+ww)<90: ww=X0+C-8-x
                    j=int(r.integers(-6,7)); da.rounded_rectangle([x+2,y+2,x+ww-2,y+hh-2],6,fill=tuple(v+j for v in b)); dh.rounded_rectangle([x+2,y+2,x+ww-2,y+hh-2],6,fill=128)
                    for sx in(x+13,x+ww-13):
                        for sy in(y+13,y+hh-13): screw(sx,sy)
                    kind=r.choice(['tog','btn','knob','gauge','scr','brk','mix'],p=[.22,.16,.12,.14,.18,.1,.08]); ix,iy,iw,ih=x+26,y+16,ww-52,hh-32
                    if kind=='scr' and ih>70: screen(ix+4,iy+4,iw*.62-8 if iw>260 else iw-8,ih-8); 
                    if kind=='scr' and iw>260: [button(ix+iw*.62+34+48*a,iy+22+38*c) for a in range(int(iw*.38//48)-0) for c in range(int(ih//38)) if ix+iw*.62+34+48*a+24<ix+iw]
                    if kind=='tog': [toggle(ix+20+44*a,iy+ih/2+(c-(ih//86-1)/2)*86) for a in range(int(iw//44)) for c in range(max(1,int(ih//86)))]
                    if kind=='btn': [button(ix+26+52*a,iy+20+40*c) for a in range(int(iw//52)) for c in range(int(ih//40))]
                    if kind=='knob': [knob(ix+34+72*a,iy+ih/2-8+(c-(ih//90-1)/2)*90) for a in range(int(iw//72)) for c in range(max(1,int(ih//90)))]
                    if kind=='gauge': R=min(40,ih//2-6); [gauge(ix+R+8+(2*R+18)*a,iy+ih/2,R) for a in range(int(iw//(2*R+18)))]
                    if kind=='brk': [breaker(ix+14+34*a,iy+14+38*c) for a in range(int(iw//34)) for c in range(int(ih//38))]
                    if kind=='mix': [toggle(ix+20+44*a,iy+ih/2) for a in range(int(iw//88))]; [led(ix+iw*.55+18*a,iy+16+18*c) for a in range(int(iw*.45//18)) for c in range(int(ih//18))]
                    x+=ww
                y+=hh
    a=np.asarray(A,float)/255; h=np.asarray(H,float)/255; w=noise(n,1.8,422,4); f=fine(n,423,.6,40); a=a*(.86+.2*w[...,None])*(.94+.1*f[...,None]); sc=scratches(n,140,424,1,.004,.03); a=mix(a,col('8d8a80'),sc*.35)
    save('console',a,blur(h,.8)*1.6,np.asarray(Rg,float)/255+.08*w,np.asarray(M,float)/255*.8,ns=14,q=90); E.save(f'{OUT}/console_e.webp',quality=88)
# ---------- foliage ----------
@tex
def corn():
    """leaf strip: u across, v along. plus stalk colour at left 1/8"""
    n=512;X,Y=grid(n); g=noise(n,1.2,431,6,ay=.03); v=np.abs(np.sin((X-.5)*np.pi*22)); mid=1-ss(.012,.035,np.abs(X-.5)); b=noise(n,2,432,1); a=mix(col('45602a'),col('7d9240'),g*.5+b*.4); a=mix(a,col('c4c78c'),mid*.75); dry=ss(.55,.8,b*.5+Y*.45); a=mix(a,col('a68f55'),dry*.7); sp=ss(.80,.9,noise(n,1.2,433,14)*.8+b*.3); a=mix(a,col('5a2f16'),sp*.8); save('corn',a,v*.25+g*.3-mid*.4,.62,0,ns=8)
@tex
def bark():
    n=512;r=noise(n,1.7,441,3,ay=.25); d,_=worley(n,60,442,2,1,.35); h=ss(0,.35,d[1]-d[0])*.6+r*.5; a=mix(col('3d342b'),col('7c6f60'),h); save('bark',a,h,.93,0,ns=20)
def _go(k):
    try: REG[k](); return k,None
    except Exception as e:
        import traceback; return k,traceback.format_exc()
if __name__=='__main__':
    import time; from multiprocessing import Pool
    names=sys.argv[1:] or sorted(REG,key=lambda k:k not in('hull','tps','console')); t=time.time()
    with Pool(4) as p:
        for k,e in p.imap_unordered(_go,names): print(k,'ok' if not e else e,round(time.time()-t,1),flush=True)
