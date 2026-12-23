"""Kilometre-scale geology as tileable relief: cratering, slope-aligned erosion, bedded cliffs, fractured ice, dunes.
Writes public/tex/mg_NAME.webp: R,G = surface normal (x, z), B = albedo / cavity (0.5 = neutral).
usage: python macro.py [crater upland cliff ice dune]"""
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.spatial import cKDTree
N=1024; OUT=os.path.join(os.path.dirname(__file__),'../../public/tex'); yy,xx=np.mgrid[0:N,0:N].astype(np.float32)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
G=lambda a,s:gaussian_filter(a,s,mode='wrap')
def spec(seed,beta,lo=1,hi=512,ax=1.,ay=1.):
    """periodic noise with a power-law spectrum, unit variance; ax/ay stretch it"""
    r=np.random.default_rng(seed); f=np.fft.fft2(r.standard_normal((N,N))); k=np.fft.fftfreq(N)*N; kx,ky=np.meshgrid(k*ax,k*ay); q=np.hypot(kx,ky); q[0,0]=1
    f*=np.where((q>=lo)&(q<=hi),q**(-beta),0); f[0,0]=0; o=np.fft.ifft2(f).real; return (o/o.std()).astype(np.float32)
def grad(h): return (np.roll(h,-1,1)-np.roll(h,1,1))/2,(np.roll(h,-1,0)-np.roll(h,1,0))/2
def warp(a,dx,dy): return map_coordinates(a,[yy+dy,xx+dx],order=1,mode='grid-wrap')
def cavity(h,rs=(2,6,18),k=1.): return sum((h-G(h,r))/r for r in rs)*k/len(rs)
def vor(n,seed,jx=1.,ax=1.,ay=1.):
    """periodic Voronoi: nearest, second nearest distance (px) and id"""
    r=np.random.default_rng(seed); p=r.random((n,2))*N; q=np.concatenate([p+[i*N,j*N] for i in(-1,0,1) for j in(-1,0,1)]); t=cKDTree(q*[ax,ay]); d,i=t.query(np.stack([xx.ravel()*ax,yy.ravel()*ay],1),k=2,workers=4); return d[:,0].reshape(N,N),d[:,1].reshape(N,N),(i[:,0]%n).reshape(N,N),p
def save(name,h,alb,kn=1.):
    gx,gy=grad(h*kn); l=1/np.sqrt(1+gx*gx+gy*gy); im=np.stack([-gx*l*.5+.5,-gy*l*.5+.5,np.clip(alb,0,1)],-1); Image.fromarray((np.clip(im,0,1)*255+.5).astype(np.uint8)).save(f'{OUT}/mg_{name}.webp',quality=93,method=6); print(name,'slope',np.degrees(np.arctan(np.hypot(gx,gy).mean())).round(1),'alb',alb.mean().round(3),alb.std().round(3),os.path.getsize(f'{OUT}/mg_{name}.webp')//1024,'KB',flush=True)
def crater():
    r=np.random.default_rng(5); h=spec(1,2.3,2,300)*5; al=spec(2,1.7,2,200)*.035+.5; n=9000; R=np.sort(np.minimum(2.1*(1-r.random(n))**(-1/1.75),118))[::-1]
    for i,ra in enumerate(R):
        cx,cy=r.random(2)*N; e=int(ra*(3.4 if ra>9 else 2.4))+2; ix=np.arange(int(cx)-e,int(cx)+e+1); iy=np.arange(int(cy)-e,int(cy)+e+1); X,Y=np.meshgrid(ix-cx,iy-cy); an=np.arctan2(Y,X); wob=1+.05*np.sin(an*3+i)+.035*np.sin(an*5+i*2.1)+.02*np.sin(an*9+i); q=np.hypot(X,Y)/ra/wob; age=r.random()**.7
        I=np.ix_(iy%N,ix%N); H=h[I]; D=ra*.40*(1-.72*age); flat=.32*(ra>30); bowl=-D*(1-np.clip((q-flat)/(1-flat),0,1)**(2.0+1.2*(1-age))); rim=D*.30*np.where(q<1,sm(.62,1,q),np.maximum(q,1)**-3.4*sm(3.2,1.5,q)); w=sm(1.18,.86,q)*(.95-.4*age); base=H[q<1.15].mean() if (q<1.15).any() else 0
        terr=0
        if ra>34: terr=D*.05*np.sin(np.clip(q,.35,1)*24+np.sin(an*4+i))*sm(.4,.6,q)*sm(1.02,.92,q); terr=terr+D*.34*np.exp(-(q/.12)**2)
        h[I]=H*(1-w)+base*w+bowl+rim+terr
        if age<.3 and ra>3: ray=.5+.5*np.sin(an*(9+i%7)+i+np.sin(an*4)*1.5); al[I]+=(.3-age)*.75*(sm(1.6,.9,q)*.55+ray*sm(3.4,1.,q)*.5)
        al[I]-=.05*sm(.75,.2,q)*(age>.4)
    h+=spec(3,1.6,30,500)*.16; save('crater',h,al+cavity(h)*.55,.95)
def gullies(h,f,amp,seed,sh=1.):
    """adds cosine gullies running down the local slope; one pivot per cell, blended (after R. S. Johansen's erosion filter)"""
    s=max(1.2,N/f*.22); gx,gy=grad(G(h,s)); m=np.hypot(gx,gy)+1e-6; dx,dy=gx/m,gy/m; r=np.random.default_rng(seed); J=r.random((f,f,2)); c=N/f; fx,fy=xx/c,yy/c; ix,iy=np.floor(fx).astype(int),np.floor(fy).astype(int); A=np.zeros((N,N),np.float32); W=A.copy()
    for j in range(-1,3):
        for i in range(-1,3):
            q=J[(iy+j)%f,(ix+i)%f]; px=fx-(ix+i+q[...,0]-.5); py=fy-(iy+j+q[...,1]-.5); w=np.exp(-(px*px+py*py)*2.2); A+=w*np.cos(6.2832*(px*-dy+py*dx)); W+=w
    return h+(A/W)*amp*np.clip(m*sh,0,1)
def upland():
    h=spec(11,2.5,2,90)*20; h=h+G(np.abs(spec(12,2.1,3,60)),1)*-8
    for f,a in((14,7.5),(27,4.2),(52,2.3),(98,1.2),(180,.6)): h=gullies(h,f,a,f,2.6)
    d=np.clip(-cavity(h,(4,12,30)),0,1); gx,gy=grad(h); al=.5+cavity(h)*.42+spec(13,1.7,2,200)*.05-d*.1+sm(.3,.9,np.hypot(gx,gy))*.10; h+=spec(14,1.3,60,500)*.12; save('upland',h,al,.95)
def cliff():
    r=np.random.default_rng(21); w=spec(22,2.4,1,40)*9+spec(23,1.8,6,200)*1.5; v=(yy+w)%N; ed=np.sort(r.random(34))*N; hard=r.random(35); tone=r.random(35); hard[-1]=hard[0]; tone[-1]=tone[0]
    pr=np.zeros(N*4); tn=np.zeros(N*4); t=np.arange(N*4)/4; k=np.searchsorted(ed,t); lo=np.concatenate([[ed[-1]-N],ed])[k]; hi=np.concatenate([ed,[ed[0]+N]])[k]; u=(t-lo)/np.maximum(hi-lo,1); pr=hard[k]*9-(1-hard[k])*6*(u-.5); tn=tone[k]*.7+hard[k]*.3; pr=gaussian_filter(pr,3,mode='wrap'); tn=gaussian_filter(tn,2,mode='wrap'); fine=np.random.default_rng(9).random(N*4); fine=gaussian_filter(fine,5,mode='wrap'); fine=(fine-fine.mean())/fine.std(); s=lambda a:np.interp(v,t,a,period=N)
    P=s(pr); gl=np.abs(spec(24,1.5,4,150,1.,5.5)); gl=G(gl,1.2); g2=np.abs(spec(25,1.3,20,300,1.,4.)); d1,d2,i,_=vor(900,26,ax=1.,ay=.7); jo=np.clip((d2-d1)/5,0,1); H=s(gaussian_filter(np.interp(t,t,hard[k]),3,mode='wrap'))
    h=P-14*np.exp(-gl*3.2)-3.2*np.exp(-g2*3)-(1-jo)*2.6*sm(.45,.7,H)+s(fine)*.55+spec(27,1.6,20,500)*.5; talus=sm(.35,.1,H); h=h*(1-talus*.25)+talus*spec(28,1.4,30,400)*.8
    stain=warp(G(np.random.default_rng(4).random((N,N)).astype(np.float32),(1,1)),0,0); st=spec(29,1.4,8,300,1.,9.)*.045; al=.5+(s(tn)-tn.mean())*.62+s(fine)*.03+cavity(h)*.34+st; save('cliff',h[::-1],al[::-1],.9)
def ice():
    dx,dy=spec(31,2.2,2,40)*7,spec(32,2.2,2,40)*7; global xx,yy; X,Y=xx,yy; xx,yy=X+dx,Y+dy; a=vor(70,33); b=vor(520,34); xx,yy=X,Y; r=np.random.default_rng(3); H=r.random(70)*13; tx,ty=(r.random((2,70))-.5)*.16; p=a[3]; ex=(X+dx-p[a[2],0]+N/2)%N-N/2; ey=(Y+dy-p[a[2],1]+N/2)%N-N/2; e1=a[1]-a[0]; e2=b[1]-b[0]
    h=H[a[2]]+ex*tx[a[2]]+ey*ty[a[2]]; h=G(h,1.1)-13*np.exp(-(e1/4.5)**2)+5.5*np.exp(-((e1-11)/5)**2)-3.4*np.exp(-(e2/2.2)**2)*(r.random(520)[b[2]]>.35)+spec(35,2.1,4,250)*2.2; l=0
    for k in range(9): # long tension cracks
        an=r.random()*3.14; n=[(1,0),(1,1),(2,1),(1,2),(0,1),(1,-1),(2,-1),(3,1),(1,3)][k]; q=(X*n[0]+Y*n[1]+spec(40+k,2.3,1,20)*16)/N*1.+r.random(); f=np.abs(q-np.round(q))*N/np.hypot(*n); h+=4.2*np.exp(-((f-7)/4)**2)-6*np.exp(-(f/3)**2); l=l+np.exp(-(f/9)**2)
    h+=spec(36,1.4,60,500)*.2; al=.56+cavity(h)*.36-.16*np.exp(-(e1/9)**2)-.12*np.clip(l,0,1)+spec(37,1.9,2,120)*.05; save('ice',h,al,.8)
def dune():
    ph=spec(51,2.6,1,14)*.85+spec(52,2.0,4,60)*.12; h=np.zeros((N,N),np.float32); al=0
    for f,a,k in((14,9.,1.),(67,1.5,1.7),(190,.42,3.)):
        q=(xx/N*f+ph*k*1.1+yy/N*round(f*.21)+spec(53+f,2.2,2,40)*.14)%1; s=np.where(q<.72,sm(0,1,q/.72)**1.15,1-sm(0,1,(q-.72)/.28)); m=np.clip(.62+spec(60+f,2.,2,40)*.42,0,1.2); h+=s*a*m; al=al+(s-.5)*.05*m
    h+=spec(54,2.4,2,60)*6; save('dune',h,.5+al+cavity(h)*.4+spec(55,1.8,2,120)*.04,.85)
if __name__=='__main__':
    for n in sys.argv[1:] or ['crater','upland','cliff','ice','dune']: globals()[n]()
