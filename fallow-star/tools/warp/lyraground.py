"""Ground covers of Lyravia, stamped leaf by leaf on a tile that repeats. Writes g_NAME_a.webp (colour | height) and g_NAME_p.webp (normal xy, roughness | hollow light)."""
import numpy as np,sys,os,math
from PIL import Image
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter as gf
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','public','tex'); N=1024; F=np.float32; Y,X=np.mgrid[0:N,0:N].astype(F)/N
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],F); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); mix=lambda a,b,t:a+(b-a)*np.asarray(t)[...,None]
def noise(f,seed,o=5,g=.5,ax=1.):
    """periodic noise from filtered white noise, -1..1"""
    r=np.random.default_rng(seed); s=np.zeros((N,N),F); a=1.
    for i in range(o): w=r.normal(size=(N,N)); q=gf(w,(N/(f*2**i)/3.2*ax,N/(f*2**i)/3.2),mode='wrap'); s+=a*q/q.std(); a*=g
    return s/s.std()*.42
def cells(n,seed,asp=1.,jit=None):
    r=np.random.default_rng(seed); p=r.uniform(0,1,(n,2)); p[:,1]*=asp; K=cKDTree(p,boxsize=(1,asp)); d,i=K.query(np.stack([X.ravel(),Y.ravel()*asp],1)%[1,asp],k=2); s=math.sqrt(n/asp); return (d[:,0]*s).reshape(N,N),(d[:,1]*s).reshape(N,N),r.uniform(size=n)[i[:,0]].reshape(N,N)
class Pile:
    """things laid on the ground one over the other: the highest is seen"""
    def __init__(s,col,h): s.c=col.copy(); s.h=h.copy(); s.r=np.full((N,N),.85,F); s.id=np.zeros((N,N),F)
    def put(s,x,y,a,L,W,z,c0,c1,rough=.7,shape='leaf',tilt=.0,rib=.25,ser=0.):
        m=int(max(L,W)*.62*N)+3; ix=int(x*N); iy=int(y*N); gx,gy=np.meshgrid(np.arange(-m,m+1),np.arange(-m,m+1)); u=((gx-(x*N-ix))*math.cos(a)+(gy-(y*N-iy))*math.sin(a))/N/L; v=(-(gx-(x*N-ix))*math.sin(a)+(gy-(y*N-iy))*math.cos(a))/N/W; t=u+.5
        if shape=='leaf': w=np.sin(np.clip(t,0,1)**.8*math.pi)**.75; w=w*(1-ser*np.abs(((t*9)%1)-.5)) if ser else w; k=1-np.abs(v)*2/np.maximum(w,1e-3); k[(t<0)|(t>1)]=-1
        elif shape=='petal': k=1-np.sqrt((u*2)**2+(v*2)**2)*(1+.10*np.cos(np.arctan2(v,u)*5+x*40)); 
        else: k=1-np.sqrt((u*2)**2+(v*2)**2)
        on=k>0; e=np.minimum(1,k*3.2); hh=z+.030*np.sqrt(np.clip(e,0,1))*(W/.02)+tilt*u*(W/.02)*.05-rib*.010*np.exp(-(v/.05)**2)*(shape=='leaf')*(W/.02); yy=(iy+gy)%N; xx=(ix+gx)%N; b=on&(hh>s.h[yy,xx]); yb,xb=yy[b],xx[b]; s.h[yb,xb]=hh[b]; q=np.clip(t[b],0,1); col=c0+(c1-c0)*q[:,None]; col=col*(1-.30*rib*np.exp(-(v[b]/.05)**2)[:,None]*(shape=='leaf'))*(.80+.25*np.clip(e[b],0,1))[:,None]; s.c[yb,xb]=col; s.r[yb,xb]=rough; s.id[yb,xb]=(x*977+y*331)%1
def save(name,c,h,r,k=9.,aoK=1.):
    h=(h-h.min())/(h.max()-h.min()+1e-6); gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; l=1/np.sqrt(gx*gx+gy*gy+1); nx,ny=-gx*l*.5+.5,-gy*l*.5+.5; ao=np.clip(1-aoK*(np.clip(gf(h,5,mode='wrap')-h,0,1)*2.6+np.clip(gf(h,18,mode='wrap')-h,0,1)*1.6),.12,1); c=np.clip(c,0,1); a3=lambda q:np.repeat(q[...,None],3,2); A=np.concatenate([c,a3(h)],1); P=np.concatenate([np.stack([nx,ny,np.clip(r,0,1)],-1),a3(ao)],1)
    for n,q in(('a',A),('p',P)):
        im=Image.fromarray((np.clip(q,0,1)*255+.5).astype(np.uint8)); im.save(f'{R}/g_{name}_{n}.webp',quality=86,method=6); im.resize((N,N//2),Image.LANCZOS).save(f'{R}/lo/g_{name}_{n}.webp',quality=84,method=6)
    print(name,'ok',[round(os.path.getsize(f'{R}/g_{name}_{n}.webp')/1e6,2) for n in 'ap'])
def pink():
    r=np.random.default_rng(5); big=noise(3,1,4); med=noise(9,2,4); fine=noise(60,3,3); base=mix(hx('8e2f42')[None,None],hx('b54b5c'),ss(-.5,.6,med+.4*fine)); p=Pile(base,.05+.05*med+.02*fine); pal=[('e2536d','ff8c98'),('ee6a7c','ffb0b4'),('d8486a','f97f92'),('f58a8f','ffd0c6'),('c63f5e','ef7488')]
    n=7600; xy=r.uniform(size=(n,2)); 
    for i,(x,y) in enumerate(xy):
        b=big[int(y*N),int(x*N)]; m=med[int(y*N),int(x*N)]; q=pal[int(np.clip((b*.9+.5+r.normal()*.22)*5,0,4.99))]; s=(.018+.016*r.uniform()**2)*(1+.35*m); p.put(x,y,r.uniform(0,6.28),s*1.25,s,.10+.10*(i/n)+.05*m+.02*r.uniform(),hx(q[0])*.90,hx(q[1]),.62,'petal' if i%3 else 'leaf',tilt=.8*r.uniform(),rib=.5)
    for i in range(420): x,y=r.uniform(size=2); p.put(x,y,r.uniform(0,6.28),.0075,.0075,.36+.03*r.uniform(),hx('ffe3d2'),hx('fff4e6'),.35,'dot')      # seeds
    for i in range(260): x,y=r.uniform(size=2); p.put(x,y,r.uniform(0,6.28),.055+.05*r.uniform(),.0045,.34+.04*r.uniform(),hx('ffc6c2'),hx('ffe9df'),.5,'leaf',rib=.0) # fallen straws
    for i in range(90): x,y=r.uniform(size=2); p.put(x,y,0,.012,.012,.38,hx('58c8d8'),hx('b8f6ff'),.2,'dot')
    save('ly_pink',p.c*(1+.10*big+.05*fine)[...,None],gf(p.h,.6,mode='wrap'),p.r+.05*fine)
def teal():
    r=np.random.default_rng(9); big=noise(3,11,4); med=noise(8,12,4); fine=noise(60,13,3); base=mix(hx('0f2f2e')[None,None],hx('1d4a45'),ss(-.5,.6,med+.4*fine)); p=Pile(base,.05+.06*med+.02*fine); pal=[('1b5a54','37897c'),('1f665f','4aa08e'),('174b4a','2d7a72'),('2a7468','6bb8a0'),('235a68','4796a0')]
    n=760; k=0
    for i in range(n): # rosettes
        x,y=r.uniform(size=2); m=med[int(y*N),int(x*N)]; b=big[int(y*N),int(x*N)]; q=pal[int(np.clip((b*.9+.5+r.normal()*.25)*5,0,4.99))]; L=(.040+.030*r.uniform())*(1+.35*m); a0=r.uniform(0,6.28); c=int(7+r.integers(0,5)); z=.10+.16*(i/n)+.06*m
        for ring in range(2):
            for j in range(c): a=a0+j*6.283/c+ring*.3+r.normal()*.12; l=L*(1-.34*ring); p.put((x+math.cos(a)*l*.52)%1,(y+math.sin(a)*l*.52)%1,a,l,l*.36,z+.05*ring+.012*r.uniform(),hx(q[0]),hx(q[1]),.52,'leaf',tilt=-.9,rib=.8,ser=.30); k+=1
        p.put(x,y,0,L*.16,L*.16,z+.14,hx('8fe0c0'),hx('c8ffe0'),.4,'dot')
    for i in range(60): x,y=r.uniform(size=2); p.put(x,y,r.uniform(0,6.28),.020,.016,.40,hx('e07a90'),hx('ffb8c0'),.5,'petal')
    save('ly_teal',p.c*(1+.12*big+.06*fine)[...,None],gf(p.h,.6,mode='wrap'),p.r+.05*fine)
def rock():
    big=noise(3,21,4); lay=noise(5,22,5,.55,.10); med=noise(9,23,5); fine=noise(70,24,3); y=Y*11+.35*big+.10*med; b=y%1; bd=ss(.0,.10,b)*ss(1.,.72,b); idx=np.floor(y)%11; r=np.random.default_rng(3); tone=r.uniform(size=11)[idx.astype(int)%11]; d1,d2,ci=cells(260,31,2.6); cr=ss(.0,.10,d2-d1); g1,g2,gi=cells(5200,33); h=.45*bd+.30*tone+.22*med*.6+.18*(1-ss(.0,.5,d1))*0+.25*cr+.05*fine+.06*(1-ss(.1,.6,g1))+.10*lay; c=mix(hx('5b2a2c')[None,None],hx('a25a4b'),np.clip(tone*.7+.35*lay+.25*med+.15,0,1)); c=mix(c,hx('c98468')[None,None],ss(.62,.95,tone+.35*med)*.55); c=mix(c,hx('2f1519')[None,None],(1-cr)*.65); c=mix(c,hx('33191c')[None,None],(1-bd)*.55); c=mix(c,hx('e0a184')[None,None],ss(.78,.95,b)*ss(-.2,.4,med)*.35); c=c*(1+.12*fine+.10*(gi-.5))[...,None]; li=ss(.35,.10,cells(700,37)[0])*ss(.15,.5,noise(4,38,3)); c=mix(c,hx('4c9a94')[None,None],li*.55); save('ly_rock',c,h,.80+.08*fine-.10*(1-cr)-.12*li,11.)
def silt():
    big=noise(3,41,4); med=noise(8,42,4); fine=noise(80,43,3); d1,d2,ci=cells(210,44); cr=ss(.02,.12,d2-d1); e1,e2,ei=cells(1500,45); c2=ss(.02,.14,e2-e1); rip=np.sin((Y*26+.55*big+.22*med)*2*np.pi)*.5+.5; h=.40*cr+.12*c2+.16*rip+.10*med+.05*fine+.10*(ci-.5); c=mix(hx('d59a86')[None,None],hx('f7d9c2'),np.clip(.5+.5*med+.35*(ci-.5)+.15*rip,0,1)); c=mix(c,hx('9a5a58')[None,None],(1-cr)*.60); c=mix(c,hx('b87c74')[None,None],(1-c2)*.22); p=Pile(c*(1+.06*fine)[...,None],h); r=np.random.default_rng(8)
    for i in range(520): x,y=r.uniform(size=2); s=.006+.018*r.uniform()**3; q=[('8a4a48','c58a78'),('f2e2d6','ffffff'),('5f9aa0','a8dede'),('b06a70','e8a8a8')][int(r.integers(0,4))]; p.put(x,y,r.uniform(0,6.28),s*1.3,s,float(h[int(y*N),int(x*N)])+.05,hx(q[0]),hx(q[1]),.35,'dot')
    save('ly_silt',p.c,gf(p.h,.5,mode='wrap'),np.where(p.r<.5,p.r,.72+.06*fine-.10*(1-cr)),8.)
if __name__=='__main__':
    for k in sys.argv[1:] or['pink','teal','rock','silt']: globals()[k]()
