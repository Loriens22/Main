"""Ground of the outer fields of Tarn: loam, turf, tallow, hide, ice, dust, limewash, boards. python3 field2.py [names]"""
import sys
from deep import *
from PIL import ImageDraw
def strokes(n,seed,L,w,curl=.1,ang=None,step=3,vals=(255,255)):
    """soft worms and roots wandering over a torus"""
    r=rng(seed); im=Image.new('L',(N,N),0); D=ImageDraw.Draw(im)
    for k in range(n):
        x,y=r.random(2)*N; a=r.random()*6.283 if ang is None else ang+r.normal()*.2; P=[]; m=int(r.uniform(.5,1.)*L)
        for i in range(m): a+=r.normal()*curl; x+=np.cos(a)*step; y+=np.sin(a)*step; P.append((x,y))
        v=int(r.uniform(*vals)); ww=max(1,int(r.uniform(*w)))
        for ox in(-N,0,N):
            for oy in(-N,0,N): D.line([(p[0]+ox,p[1]+oy) for p in P],fill=v,width=ww,joint='curve')
    return np.asarray(im,float)/255
def loam():
    h1,i1,e1=balls(420,3,jit=(.35,1.)); h2,i2,e2=balls(3800,5,jit=(.4,1.)); b=nz(2.1,7); f=nz(1.1,9,40); w=ss(.35,.65,nz(2.2,11,2)); H=h1*.55*w+h2*.24+b*.5+f*.08
    rt=blur(strokes(34,13,170,(3,9),.13),1.4); H=np.maximum(H,rt*.72); cast=stamp(70,17,.010,.020,lambda u,v,r:(np.clip(1-(u*u+v*v),0,1)**.5*(.6+.4*np.sin(np.arctan2(v,u)*1+np.hypot(u,v)*22)),r.random()*np.ones_like(u))); H=np.where(cast[2]>=0,np.maximum(H,.35+cast[0]*.5),H)
    r=rng(19); A=mix(col('1d1712'),col('4a3829'),ss(.25,.85,H)); A=mix(A,col('5d4632'),r.random(3800)[i2]*.35); A=mix(A,col('8d7452'),ss(.25,.7,rt)*.75); A=mix(A,col('6b5640'),(cast[2]>=0)*.6); st=rng(23).random((N,N))>.9982; A=mix(A,col('cfc6b0'),np.clip(blur(st*1.,1.1)*7,0,1)*.8); A*=(.82+.36*f)[...,None]
    return A,H,.93-.1*ss(.3,.7,rt),0,7
def turf():
    H=nz(2.,31,1)*.35; C=np.zeros((N,N)); r=rng(33)
    for k,(n,w,v) in enumerate([(900,(2,4),(60,130)),(1300,(2,4),(110,190)),(1500,(1,3),(160,255))]): s=blur(strokes(n,35+k,34,w,.045,vals=v),.6); q=s>.12; H=np.where(q,H*.55+s*.55,H); C=np.where(q,s,C)
    m=nz(2.1,41,1); A=mix(col('1c2413'),col('6f7d34'),C); A=mix(A,col('a99a4c'),ss(.72,1.,C)*ss(.45,.7,m)); A=mix(A,col('3a2f1e'),ss(.12,.0,C)*.8); A=mix(A,col('7b4f2c'),ss(.60,.78,nz(2.,43,3))*.45)
    return A,H,.88,0,6
def tallow():
    X,Y=grid(N); r=rng(53); run=np.zeros((N,N)); shade=np.zeros((N,N))
    for k in range(150):
        x0=r.random(); y0=r.random(); w=r.uniform(.010,.034); L=r.uniform(.12,.62); wob=.010*np.sin(Y*2*pi*r.integers(1,3)+r.random()*6); dx=(X-x0-wob+.5)%1-.5; dy=(Y-y0)%1; t=dy/L; bead=np.exp(-((t-.93)/.06)**2); ww=w*(.62+.25*np.clip(t,0,1)+.55*bead); q=1-(dx/ww)**2; end=np.sqrt(np.clip(1-np.clip((t-.93)/.07,0,1)**2,0,1)); p=np.sqrt(np.clip(q,0,1))*ss(0,.10,t)*end*(t<1)*(.45+.35*np.clip(t,0,1)+.35*bead); p*=.55+.45*r.random(); up=p>run; run=np.where(up,p,run*(1-.55*(p>0))+p*.0); shade=np.where(up,r.random(),shade)
    run=blur(run,1.3); base=nz(2.8,51,1,5); H=base*.55+run*.85+nz(1.8,63,14)*.03; pool=ss(.55,.8,nz(2.5,59,1,4)); A=mix(col('cdb27c'),col('efe2bf'),ss(.0,.75,run*.8+base*.35)); A=mix(A,col('fff8e6'),ss(.55,1.,run)*.55); A=mix(A,col('a8793f'),pool*.32*(1-run)); A=mix(A,col('d9c08c'),shade*.22); soot=ss(.60,.9,nz(2.1,65,2))*.30; A=mix(A,col('3a2c1c'),soot*(1-run*.6)); fly=rng(61).random((N,N))>.99985; A=mix(A,col('2a2016'),np.clip(blur(fly*1.,1.6)*12,0,1)*.7)
    return A,H,.26+.22*nz(1.8,63,5)+.2*soot,0,8
def hide():
    (d1,d2),i=worley(N,1500,71); e=d2-d1; wr=ridge(nz(1.9,73,2,40))*.5+ridge(nz(1.7,75,6,90))*.35; peb=ss(.02,.22,e); H=peb*.26*(.6+.8*nz(1.8,77,2))+(1-wr)*.45+nz(2.3,79,1)*.35; scar=blur(strokes(9,81,150,(4,7),.05),1.2); H-=scar*.28
    X,Y=grid(N); v=blur(strokes(16,83,220,(3,8),.11),3); H+=v*.16; m=nz(2.1,85,1); A=mix(col('3a0d0b'),col('8a2a1c'),ss(.25,.85,H)); A=mix(A,col('b9603c'),ss(.5,.75,m)*.5); A=mix(A,col('5a1636'),ss(.55,.8,nz(2.,87,1))*.35); A=mix(A,col('d9a27c'),ss(.3,.8,scar)*.6); A=mix(A,col('240607'),ss(.12,.0,e)*.5); return A,H,.50+.28*(1-peb),0,7
def ridge(a): return np.clip(1-np.abs(a-.5)*5.5,0,1)**1.6
def ice():
    dx=(nz(3.2,93,1,5)-.5)*110; dy=(nz(3.2,94,1,5)-.5)*110; (d1,d2),i=worley(N,22,91); e=warp(d2-d1,dx,dy); i=i[((np.mgrid[0:N,0:N][0]+dy)%N).astype(int),((np.mgrid[0:N,0:N][1]+dx)%N).astype(int)]; (s1,s2),_=worley(N,150,95); e2=warp(s2-s1,dy,dx); gate=ss(.42,.58,nz(2.3,97,2)); crack=ss(.060,.008,e); halo=ss(.42,.0,e); fine=ss(.05,.008,e2)*gate; r=rng(99); bd=dots(N,r.random((900,2)),.0032); bub=ss(1.1,.5,bd)*ss(.46,.62,nz(2.2,101,2)); strings=blur(strokes(26,103,30,(3,5),.02,ang=1.45),.7); veil=nz(2.8,105,1,16); plate=r.random(22)[i%22]; facet=(X_(N)*np.cos(plate*6.28)+Y_(N)*np.sin(plate*6.28))
    H=.5+plate*.22-crack*.55-fine*.18+nz(2.6,107,1,8)*.25+.05*bub; deep_=mix(col('1f5a78'),col('6fb4c8'),ss(.2,.8,veil*.7+plate*.3)); A=mix(deep_,col('c9e8ee'),halo*.45+ss(.55,.8,veil)*.35); A=mix(A,col('f4fbfc'),np.clip(crack*.95+fine*.6+bub*.8+strings*.35,0,1)); A=mix(A,col('7da08c'),ss(.66,.85,nz(2.3,113,1))*.22)
    return A,H,.07+.5*crack+.25*fine+.10*nz(1.8,115,6),0,7
def X_(n): return grid(n)[0]
def Y_(n): return grid(n)[1]
def fluff():
    H=nz(1.7,121,2)*.5; C=np.zeros((N,N)); 
    for k,(n,v) in enumerate([(700,(70,140)),(900,(110,200)),(700,(150,255))]): s=blur(strokes(n,123+k,90,(1,3),.22,vals=v),.7); H=np.maximum(H*.93,s*.6+H*.35); C=np.maximum(C,s)
    hair=blur(strokes(14,131,420,(3,4),.03),.8); H+=hair*.35; m=nz(2.2,133,1); A=mix(col('3b3733'),col('8f877b'),ss(.15,.75,H)); A=mix(A,col('6d5f66'),ss(.5,.75,m)*.5); A=mix(A,col('b9ad98'),C*.35); A=mix(A,col('201711'),ss(.2,.7,hair)*.85); red=blur(strokes(9,135,80,(2,3),.25),.7); A=mix(A,col('9d3a30'),ss(.2,.7,red)*.8); blue=blur(strokes(6,137,80,(2,3),.25),.7); A=mix(A,col('3f6a96'),ss(.2,.7,blue)*.8)
    return A,H,.97,0,6
def limewash():
    X,Y=grid(N); R=14; row=np.floor(Y*R).astype(int); u=(X*7+.5*(row%2))%1; v=(Y*R)%1; r=rng(141); bid=(np.floor(X*7+.5*(row%2)).astype(int)%7)+7*row; jx=(nz(2.,143,6,60)-.5)*.10; ex=np.minimum(u,1-u)/7*R+jx; ey=np.minimum(v,1-v)+jx.T; ed=ss(.03,.13,np.minimum(ex,ey)); tilt=(r.random(98)[bid%98]-.5); H=ed*(.45+.25*tilt)+nz(1.6,145,8)*.16; lime=ss(.36,.58,nz(1.9,147,2)+.16*tilt); H+=lime*.10; A=mix(col('77706a'),mix(col('8d4b38'),col('a9745a'),r.random(98)[bid%98]),ed); A=mix(A,mix(col('cfc9ba'),col('eee9da'),nz(1.8,149,4)),lime*(.35+.6*ed)); gr=ss(.55,.8,nz(2.2,151,1,8)); A=mix(A,col('565a48'),gr*.35); drip=ss(.62,.9,noise(N,1.8,153,3,None,ax=.10)); A=mix(A,col('3f3d38'),drip*.45*ss(.3,.7,nz(2.2,155,1)))
    return A,H,.90-.1*lime,0,7
def wood():
    X,Y=grid(N); g=noise(N,1.6,163,2,None,ax=1.0,ay=.05); w=noise(N,2.8,173,1,4,ax=1.,ay=.5); q=.5+.5*np.sin((X*17+(w-.5)*26+g*1.6)*2*pi); fine=noise(N,1.1,175,30,None,ax=1.0,ay=.04); gr=.6*q+.4*g; r=rng(177); kn=np.zeros((N,N))
    for k in range(5):
        cx,cy=r.random(2); dx=(X-cx+.5)%1-.5; dy=((Y-cy+.5)%1-.5)*.45; d=np.hypot(dx,dy)/r.uniform(.016,.034); kn=np.maximum(kn,ss(1.6,.6,d)); gr=np.where(d<3,mix(gr,.5+.5*np.sin(d*9),ss(3,1.,d)),gr)
    wear=nz(2.,181,2); paint=ss(.46,.58,nz(1.8,183,2)*.65+wear*.35); H=.4+gr*.16*(1-paint*.65)+fine*.10+paint*.09-kn*.05; split=blur(strokes(26,185,70,(1,3),.012,ang=pi/2),.8); H-=split*.3; wood=mix(col('3b2a1c'),col('9b7a52'),gr*.8+fine*.2); wood=mix(wood,col('21150d'),kn*.75); A=mix(wood,mix(col('5f7072'),col('9aaaa2'),gr*.45+fine*.35),paint*.62); A=mix(A,col('120d09'),split*.85); st=ss(.62,.8,nz(2.2,185,1)); A=mix(A,A*.55,st*.6); sc=scratches(N,90,187,1,.05,.3); A=mix(A,col('c8b592'),sc*.4); return A,H,.58+.28*(1-paint),0,8
pi=np.pi
ALL=dict(loam=loam,turf=turf,tallow=tallow,hide=hide,ice=ice,fluff=fluff,limewash=limewash,wood=wood)
import deep
deep.ALL.update(ALL)
if __name__=='__main__':
    with Pool(4) as p:
        for k in p.imap_unordered(one,sys.argv[1:] or list(ALL)): print(k,flush=True)
