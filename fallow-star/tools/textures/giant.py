"""Skins of made things in the deep: enamel that has been dropped, wood that has been drowned and sanded, bronze, bone, glazed ware, wicker. python3 giant.py [names]"""
import sys; from multiprocessing import Pool
from lib import *
N=1024
def grain(seed,k=1.): return noise(N,1.3,seed,4,ay=.03*k)
def crack(seed,count,w=.05,jit=34,ax=1.):
    (d1,d2),i=worley(N,count,seed,2,1,ax); dx=(noise(N,2.2,seed+1,3)-.5)*jit; dy=(noise(N,2.2,seed+2,3)-.5)*jit; y,x=np.mgrid[0:N,0:N]; e=ndi.map_coordinates(d2-d1,[(y+dy)%N,(x+dx)%N],order=1,mode='wrap'); return 1-ss(0,w,e),i[((y+dy)%N).astype(int),((x+dx)%N).astype(int)]
def enamel():
    r=rng(3); big=noise(N,2.2,1,1); f=noise(N,1.3,2,18); sp=dots(N,r.random((2600,2)),.0016); sp=(1-ss(.6,1.2,sp)); chips=np.zeros((N,N)); pts=r.random((34,2)); dd=dots(N,pts,.020); wob=noise(N,1.9,5,6)-.5; c1=1-ss(.62,.72,dd+wob*2.2); c2=1-ss(.42,.52,dd+wob*2.2); run=blur(c1,1); st=ndi.gaussian_filter1d(c1,46,axis=0,mode='wrap'); st=np.roll(st,40,0)*(.4+.9*noise(N,1.2,7,6,ax=.05)); cr,_=crack(11,900,.03)
    a=mix(col('d9d4c0'),col('ece8d8'),big); a=mix(a,col('5d7f95'),sp*.55); a=mix(a,col('a08a62'),cr*.18+ss(.55,.85,noise(N,2,8,2))*.22); a=mix(a,col('9a5a2c'),np.clip(st*1.5,0,.75)); a=mix(a,col('27303a'),c1); ru=mix(col('4d2915'),col('9c5526'),noise(N,1.3,9,8)); a=mix(a,ru,c2)*(.93+.1*f)[...,None]
    save('enamel',a,.5-c1*.22-c2*.14+f*.02+big*.05-cr*.015+c2*noise(N,1.1,10,20)*.12,.16+.10*big+.30*c1+.42*c2+.2*np.clip(st,0,1)+.1*cr,.05+.3*c1*(1-c2),ns=12,tint=1-np.clip(c1+np.clip(st*1.5,0,.75),0,1))
def drowned():
    X,Y=grid(N); g=grain(21); g2=grain(22,3.); b=noise(N,2.2,23,1); r=rng(24); holes=1-ss(.6,1.05,dots(N,r.random((420,2)),.0032)); gal=1-ss(.5,1.,dots(N,r.random((26,2))*[1,1],.016)); chk=ss(.60,.72,noise(N,1.5,25,5,ay=.022)); lat=np.abs(np.sin((X*9+(b-.5)*1.1+g*.22)*np.pi*2)); a=mix(col('4a4136'),col('8d8068'),g*.55+lat*.25+b*.2); a=mix(a,col('b5a98c'),ss(.6,.9,g2)*.35); a=mix(a,col('2a241d'),chk*.8); a=mix(a,col('15110d'),holes); a=mix(a,col('5f6b52'),ss(.58,.78,noise(N,1.9,26,3))*.45); (d1,d2),i=worley(N,1400,27); barn=(1-ss(.20,.46,d1))*(rng(28).random(1400)[i]>.86)*ss(.5,.6,noise(N,2.1,29,2)); a=mix(a,col('d9d1bd'),barn*.9); a*=(.9+.2*noise(N,1.1,30,30))[...,None]
    save('drowned',a,g*.18+lat*.12-chk*.35-holes*.4+gal*.04+barn*.35,.74+.12*g-.1*lat,0,ns=16)
def verdigris():
    b=noise(N,2.1,41,1); f=noise(N,1.3,42,10); d=ndi.gaussian_filter1d(noise(N,1.6,43,3),30,axis=0,mode='wrap'); g=ss(.46,.62,b*.45+f*.3+d*.35); pit=1-ss(.5,1.,dots(N,rng(44).random((900,2)),.004)); a=mix(col('4a3420'),col('8a6434'),f); gr=mix(col('2f6a5a'),col('86b8a0'),noise(N,1.5,45,5)); a=mix(a,gr,g*.92); a=mix(a,col('c9dcc8'),ss(.72,.9,noise(N,1.4,46,8))*g*.6); a=mix(a,col('1f1a14'),pit*.7); s=scratches(N,90,47,1,.02,.12); a=mix(a,col('b58a4a'),s*.5*(1-g)); save('verdigris',a,g*.12+f*.12-pit*.3,.34+.45*g+.1*f,.85*(1-g)+.08,ns=10)
def oldbone():
    g=noise(N,1.4,61,3,ax=.10); b=noise(N,2.2,62,1); f=noise(N,1.2,63,16); cr=ss(.62,.74,noise(N,1.5,64,5,ax=.035)); po=1-ss(.5,1.05,dots(N,rng(65).random((2200,2))*1.,.0036)); po*=ss(.45,.6,noise(N,2,66,2)); a=mix(col('a3977a'),col('d8cfb4'),g*.5+b*.5); a=mix(a,col('5c4f3a'),cr*.7+po*.75); a=mix(a,col('6f7d64'),ss(.60,.8,noise(N,1.9,67,3))*.5); a=mix(a,col('8a5a3a'),ss(.66,.85,noise(N,2.,68,3))*.35); save('oldbone',a*(.88+.22*f)[...,None],g*.2-cr*.4-po*.4+f*.06,.62+.14*f,0,ns=15)
def slip():
    b=noise(N,2.2,81,1); cr,_=crack(82,520,.022); c2,_=crack(83,2600,.02,14); f=noise(N,1.2,84,24); st=ss(.56,.8,noise(N,1.9,85,2)); a=mix(col('dcd8c8'),col('eeebde'),b); a=mix(a,col('8a6a42'),cr*.55+c2*.12); a=mix(a,col('b9a47c'),st*.30); sp=1-ss(.5,1.1,dots(N,rng(86).random((90,2)),.004)); a=mix(a,col('5a4630'),sp*.7); save('slip',a*(.96+.06*f)[...,None],.5-cr*.05+b*.12-sp*.06,.10+.08*b+.18*cr+.12*st,0,ns=5,tint=1-np.clip(cr*.5+st*.3+sp,0,1))
def wicker():
    X,Y=grid(N); k=16; m=24; c=np.floor(X*k); r_=np.floor(Y*m); u=X*k%1-.5; v=Y*m%1-.5; over=((c+r_)%2)==0; weft=np.sqrt(np.clip(1-(v/.47)**2,0,1))*np.where(over,.55+.45*np.cos(u*np.pi),.50-.30*np.cos(u*np.pi)); warp=np.sqrt(np.clip(1-(u/.26)**2,0,1))*.72; h=np.maximum(weft,warp); t=rng(91).random((m,1))[r_.astype(int),0]; g=grain(92); a=mix(col('5d4a30'),col('a88b5c'),h*.5+t*.3+g*.25); a*=(.35+.65*ss(.1,.6,h))[...,None]; a=mix(a,col('5a6a4a'),ss(.6,.8,noise(N,1.9,93,3))*.4); save('wicker',a,h*.8+g*.06,.72,0,ns=20,ao=.3+.7*ss(.05,.6,h))
def rubberold():
    b=noise(N,2.1,101,1); f=noise(N,1.3,102,14); cr,_=crack(103,300,.025,60,.4); a=mix(col('8a8f7c'),col('b2b49c'),b); a=mix(a,col('4a4a3e'),cr*.6); (d1,d2),i=worley(N,1100,104); barn=(1-ss(.22,.46,d1))*(rng(105).random(1100)[i]>.80)*ss(.48,.6,noise(N,2.1,106,2)); a=mix(a,col('e6decb'),barn*.9); a=mix(a,col('6b7a5c'),ss(.58,.76,noise(N,1.8,107,3))*.5); save('rubberold',a*(.9+.16*f)[...,None],.4-cr*.12+f*.05+barn*.4,.55+.15*f+.2*barn,0,ns=12,tint=1-np.clip(barn+cr*.4,0,1))
REG=dict(enamel=enamel,drowned=drowned,verdigris=verdigris,oldbone=oldbone,slip=slip,wicker=wicker,rubberold=rubberold)
def go(k): REG[k](); return k
if __name__=='__main__':
    with Pool(4) as p:
        for k in p.imap_unordered(go,sys.argv[1:] or list(REG)): print(k,flush=True)
