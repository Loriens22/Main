"""Ground of the deep worlds: sixteen textures, each painted from its own geology. python3 deep.py [names]"""
import sys; from multiprocessing import Pool
from lib import *
import lib
N=1024
def warp(a,dx,dy):
    n=a.shape[0]; y,x=np.mgrid[0:n,0:n]; return ndi.map_coordinates(a,[(y+dy)%n,(x+dx)%n],order=1,mode='wrap')
def nz(b=2.,s=0,lo=1,hi=None,**k): return noise(N,b,s,lo,hi,**k)
def balls(count,seed,pw=.5,jit=(.6,1.)):
    """packed hemispheres: height 0..1, id, edge"""
    (d1,d2),i=worley(N,count,seed); r=rng(seed+5).uniform(*jit,count)[i]; e=(d2-d1); h=np.sqrt(np.clip(1-(d1/(.80*r+.16))**2,0,1)); return h,i,e
def stamp(count,seed,smin,smax,fn,grid_n=N):
    """places many small oriented shapes on a torus; fn(u,v,rnd) -> (height or -1, value)"""
    r=rng(seed); H=np.zeros((N,N)); V=np.zeros((N,N)); I=np.full((N,N),-1)
    for k in range(count):
        s=r.uniform(smin,smax)*N; x,y=r.random(2)*N; a=r.random()*6.283; R=int(s*1.5)+2; yy,xx=np.mgrid[-R:R+1,-R:R+1]; u=(xx*np.cos(a)+yy*np.sin(a))/s; v=(-xx*np.sin(a)+yy*np.cos(a))/s; h,c=fn(u,v,r); iy=(yy+int(y))%N; ix=(xx+int(x))%N; base=H[iy,ix]; q=h>0; nh=np.where(q,base*.35+h*s/N*14,base); up=nh>base; H[iy,ix]=np.where(up,nh,base); V[iy,ix]=np.where(up&q,c,V[iy,ix]); I[iy,ix]=np.where(up&q,k,I[iy,ix])
    return H,V,I
def ripples(seed,n,ang=0.,amp=1.,w=.03):
    X,Y=grid(N); q=nz(2.6,seed,1,7)-.5; q2=nz(2.2,seed+1,3,18)-.5; p=(X*np.round(n*np.sin(ang))+Y*np.round(n*np.cos(ang))+q*w*n*3+q2*w*n)%1; return np.where(p<.72,p/.72,(1-p)/.28)**1.25*amp
def silt():
    rp=ripples(3,19,0,1,.055); f=nz(1.2,5,20); h=rp*.30*ss(.25,.6,nz(2.2,9,1,5))+nz(2,6,2,40)*.35+f*.05
    r=rng(11); pts=r.random((46,2)); d=dots(N,pts,.013); h+=.17*np.exp(-(d-1.1)**2*3)-.22*ss(1.,.3,d)
    # trails left by something dragging itself along
    from PIL import ImageDraw
    im=Image.new('L',(N,N),0); D=ImageDraw.Draw(im); 
    for k in range(7):
        x,y=r.random(2)*N; a=r.random()*6.28; P=[]
        for i in range(260): a+=r.normal()*.10; x+=np.cos(a)*3; y+=np.sin(a)*3; P.append((x,y))
        for ox in(-N,0,N):
            for oy in(-N,0,N): D.line([(p[0]+ox,p[1]+oy) for p in P],fill=255,width=9)
    t=np.asarray(im,float)/255; tr=blur(t,2.2); h+=-.10*tr+.10*np.clip(blur(t,5)-tr*.6,0,1)
    m=nz(2,21,1,9); a=mix(col('8f9484'),col('b9b6a0'),ss(.3,.7,m)); a=mix(a,col('5f6a62'),ss(.55,.2,rp)*.45*ss(.25,.6,nz(2.2,9,1,5))); a=mix(a,col('2f3530'),ss(.9,.3,d)*.8); a*=(.9+.2*f)[...,None]; sp=rng(5).random((N,N))>.9975; a=mix(a,col('e4e0cc'),blur(sp*1.,.7)*2.2)
    return a,h,.86-.12*tr,0,7
def reef():
    base=nz(2.1,31,2)*.5+nz(1.6,32,14)*.2; (d1,d2),i=worley(N,85,33); (dw1,dw2),i2=worley(N,1500,34); dx=(nz(2.2,35,3)-.5)*60; dy=(nz(2.2,36,3)-.5)*60; e=warp(d2-d1,dx,dy); I=warp(i.astype(float),0,0); y,x=np.mgrid[0:N,0:N]; I=i[((y+dy)%N).astype(int),((x+dx)%N).astype(int)]; D=warp(d1,dx,dy)
    r=rng(37); kind=r.integers(0,7,85)[I]; fine=nz(1.1,38,30); bump=np.clip(1-(dw1/.55)**2,0,1); rings=.5+.5*np.sin(D*46+nz(2,39,3,14)*7); pits=ss(.16,.34,dw1)
    C=np.array([col(c) for c in ['7d5a62','a06a5e','b98a4e','6f6a4a','8d7f76','4f5a5c','93506a']]); H=np.zeros((N,N)); A=C[kind]
    H=np.select([kind==0,kind==1,kind==2,kind==3,kind==4,kind==5],[bump*.18+.12,rings*.09+.16,(1-pits)*-.16+.26,fine*.16+.05,bump*.10+fine*.08,base*.05],bump**2*.24+.08)
    A=A*(.62+.55*np.select([kind==1,kind==2],[rings,pits],bump))[...,None]*(.85+.3*fine)[...,None]; ed=ss(0,.12,e); h=base*.7+H*ed; A=mix(col('33383a'),A,ed*.92); A=mix(A,col('c9c2b0'),ss(.86,.95,bump)*(kind==4)*.6); return A,h,.72-.2*(kind==2),0,9
def basaltw():
    a=nz(1.9,41,2); (d1,d2),i=worley(N,38,42); f=rng(43).random((38,3))[i]; X,Y=grid(N); fac=warp(d1,(a-.5)*70,(nz(1.9,44,2)-.5)*70); h=np.abs(fac)*.38+a*.35+nz(1.3,45,24)*.07; ves=dots(N,rng(46).random((620,2)),.0045); h-=.16*ss(1.,.35,ves)*ss(.35,.6,nz(2,47,2,8)); cr=ss(.045,.0,warp(d2-d1,(nz(2,48,4)-.5)*40,(nz(2,49,4)-.5)*40)); h-=cr*.22
    c=mix(col('1d2224'),col('3a4042'),ss(.3,.75,a)); c=mix(c,col('4a4a38'),ss(.55,.8,nz(2.2,50,2,14))*.55); c=mix(c,col('0b0d0e'),cr*.8); c=mix(c,col('0e1112'),ss(1.,.4,ves)*.7); return c*(.86+.28*nz(1.2,51,30))[...,None],h,np.clip(.34+.35*nz(2,52,3),0,1),0,9
def pillow():
    b1,i1,e1=balls(150,61); b2,_,_=balls(900,62); b3,_,_=balls(5200,63); h=b1*.55+b2*.22*(.4+.6*b1)+b3*.07; cav=cavity(h,9,5); c=mix(col('16120f'),col('3d3027'),ss(.2,.8,h)); c=mix(c,col('7a4a26'),ss(.55,.25,cav)*.65); c=mix(c,col('565451'),ss(.75,.98,b2)*b1*.35); return c*(.85+.3*nz(1.2,64,30))[...,None],h,.55-.18*b2,.0,11
def nodule():
    s,hs,_,_,_=silt(); r=rng(71); H=np.zeros((N,N)); cl=np.zeros((N,N)); (d1,d2),i=worley(N,330,72); R=r.uniform(.22,.52,330)*(r.random(330)>.14); q=d1/np.maximum(R[i],1e-3)*(1+.22*(nz(2,73,10,60)-.5)*2); top=np.sqrt(np.clip(1-q*q,0,1))*R[i]; b,_,_=balls(9000,74); m=ss(0,.12,top); h=hs*.35+top*1.1+m*b*.07; c=mix(s,s*.55,ss(1.6,1.,q)[...,None]*.7 if False else ss(1.7,1.,q)*.55); n=mix(col('120f0e'),col('38302b'),b*.7+.2*nz(1.5,75,20)); n=mix(n,s*.8,ss(.75,1.,top/np.maximum(R[i],1e-3))*ss(.5,.8,nz(2,76,8))*.55); return mix(c,n,m),h,mix(.86,.5,m),0,9
def sulph():
    X,Y=grid(N); w=nz(2.2,81,2,20); lay=(Y*13+w*2.6+nz(2,82,6,50)*.7)%1; sh=np.where(lay<.8,lay/.8,(1-lay)/.2); g=nz(1.4,83,14); b,_,_=balls(2600,84); h=sh*.34*ss(.2,.6,w)+g*.3+b*.14+nz(2,85,2)*.35; k=nz(2.3,86,2,12); c=mix(col('231d1a'),col('5b3a20'),ss(.3,.6,k)); c=mix(c,col('a8742c'),ss(.52,.75,nz(2.1,87,3,26))*.8); c=mix(c,col('cfc06a'),ss(.62,.8,nz(1.9,88,5,60))*.55); c=mix(c,col('e6e2d4'),ss(.68,.82,nz(1.9,89,5,70))*.6); c=mix(c,col('8c3a1c'),ss(.6,.8,nz(2.2,90,2,18))*.6); sp=blur((rng(91).random((N,N))>.994)*1.,.6); c=mix(c,col('d8b860'),np.clip(sp*2.4,0,1)); return c*(.7+.5*b)[...,None],h,.62-.35*np.clip(sp*2,0,1),0,11
def mat_():
    fl=nz(1.6,101,6); X,Y=grid(N); ang=nz(2.4,102,1,6)*9; fil=np.zeros((N,N))
    r=rng(103); wn=r.random((N,N)); y,x=np.mgrid[0:N,0:N]; acc=np.zeros((N,N))
    for k in range(-14,15): acc+=wn[((y+np.sin(ang)*k)%N).astype(int),((x+np.cos(ang)*k)%N).astype(int)]
    fil=(acc-acc.min())/(np.ptp(acc)); fil=ss(.32,.7,fil); cov=ss(.36,.50,nz(2.1,104,2,22)+.12*(fl-.5)); edge=np.clip(cov*(1-cov)*4,0,1); orn=ss(.52,.68,nz(2.2,105,2,10)); c=mix(col('dcd8c8'),col('c9722a'),orn); c=c*(.66+.5*fil)[...,None]; g=mix(col('262b29'),col('4a4c42'),nz(1.6,106,6)); c=mix(g,c,cov); h=cov*.30+fil*.10*cov+edge*.10+nz(2,107,4)*.18; return c,h,.8-.25*orn*cov,0,8
def shell():
    def sh(u,v,r):
        k=r.integers(0,4); q=np.sqrt(u*u+v*v); 
        if k==0: m=(q<1)&(v>-.35); h=np.where(m,.45+.5*np.sqrt(np.clip(1-q*q,0,1)),0); c=.5+.5*np.sin(np.arctan2(u,v+.5)*26); 
        elif k==1: m=(np.abs(u)<1)&(np.abs(v)<.22+.1*np.cos(u*1.5)); h=np.where(m,.4+.4*np.sqrt(np.clip(1-(v/.33)**2,0,1)),0); c=.5+.5*np.sin(u*22)
        elif k==2: w=.42*(1-(u+1)/2.1); m=(np.abs(u)<1)&(np.abs(v)<w); h=np.where(m,np.sqrt(np.clip(1-(v/np.maximum(w,1e-3))**2,0,1))*.8+.1,0); c=.5+.5*np.sin((u*9+v*3)*4)
        else: m=(q<.62+.2*np.sin(np.arctan2(v,u)*5+r.random()*6)); h=np.where(m,.4,0); c=np.full(u.shape,r.random())
        return h,c*.55+.45*r.random()
    H,V,I=stamp(1500,111,.010,.034,sh); g=nz(1.3,112,10); r=rng(113); C=np.array([col(c) for c in ['d9d0bf','c9b9a4','b99c88','e7e2d6','8f8478','a87f70','6b655d']])[r.integers(0,7,1501)]; c=C[I]*(.62+.45*V)[...,None]; b=mix(col('6e6a5c'),col('8f8872'),g); m=(I>=0)*1.; m=blur(m,.6); h=H*.62+g*.12+nz(2,114,2,12)*.3; return mix(b,c,m)*cavity(h,5,4)[...,None],h,.62-.2*V*m,0,9
# ---- Mars
def dust():
    rp=ripples(203,15,.0,1,.05); f=nz(1.1,205,30); st,_,I=stamp(420,206,.004,.018,lambda u,v,r:(np.clip(1-(u*u+(v*1.3)**2),0,1)**.5,np.full(u.shape,r.random()))); h=rp*.34*ss(.3,.62,nz(2.2,207,1,5))+nz(2,208,2,30)*.35+f*.05+st*.8; c=mix(col('8e4a2c'),col('b66c40'),ss(.3,.7,nz(2,209,1,9))); c=mix(c,col('6a3520'),ss(.6,.2,rp)*.35); c=c*(.9+.2*f)[...,None]; c=mix(c,mix(col('3c2620'),col('7b5a4a'),np.array(rng(210).random(421))[I]),np.clip(st*3,0,1)); return c,h,.93,0,7
def clay():
    X,Y=grid(N); w=nz(2.4,221,1,10)*1.1+nz(2,222,5,40)*.18; v=Y*9+w; k=np.floor(v).astype(int)%9; t=v%1; r=rng(223); hard=r.random(9)[k]; fineL=.5+.5*np.sin((Y*9+w)*6.283*7+nz(2,224,4,30)*3); lip=np.where(t<.86,1,1-(t-.86)/.14*1.); h=hard*.40*lip+fineL*.06+nz(1.5,225,10)*.16+nz(2,226,2)*.2; cr=ss(.05,.0,warp(worley(N,90,227,ax=1,ay=.45)[0][1]-worley(N,90,227,ax=1,ay=.45)[0][0],(nz(2,228,3)-.5)*40,0)); h-=cr*.16; P=np.array([col(c) for c in ['7a4430','9c6a48','5e3428','b28a66','86523a','c4a888','6e4a3e','a4714e','4d2c26']])[k]; c=P*(.82+.25*fineL)[...,None]*(.85+.3*nz(1.2,229,24))[...,None]; return mix(c,col('2b1814'),cr*.7),h,.88,0,9
def drip():
    X,Y=grid(N); w=(nz(2.3,241,2,16)-.5); u=X*17+w*2.2; k=np.floor(u).astype(int)%17; t=u%1; r=rng(242); L=r.random(17)[k]; rope=np.sqrt(np.clip(1-((t-.5)/.5)**2,0,1)); tip=((Y+L)*3)%1; bead=np.exp(-((tip-.86)/.06)**2)*.35; h=rope*(.32+.14*np.sin(tip*6.28))+bead*rope+nz(1.8,243,6)*.13; c=mix(col('1e1210'),col('4a261c'),rope*.8); c=mix(c,col('7d3a24'),ss(.55,.8,nz(2.2,244,2,14))*.6); return c*(.85+.3*nz(1.2,245,26))[...,None],h,.28+.28*nz(2,246,4),0,10
def salt():
    (d1,d2),i=worley(N,46,251); e=warp(d2-d1,(nz(2,252,3)-.5)*46,(nz(2,253,3)-.5)*46); rim=np.exp(-(e/.10)**2); cr=ss(.022,0,e); g=nz(1.2,254,24); b,_,_=balls(4200,255); h=rim*.42-cr*.30+b*.07+g*.10+nz(2,256,2,12)*.16; c=mix(col('d8c4b4'),col('f1ebe2'),ss(.2,.8,rim+g*.3)); c=mix(c,col('c98a78'),ss(.5,.75,nz(2.2,257,1,8))*.55*(1-rim)); c=mix(c,col('8d6456'),cr*.8); return c*(.88+.2*b)[...,None],h,.55-.2*g,0,8
def haem():
    b1,i,e=balls(210,261,jit=(.8,1.)); b2,_,_=balls(1500,262); h=b1**.8*.7+b2*.05*b1; rad=nz(1.3,263,40); c=mix(col('1c0b0a'),col('57201a'),ss(.1,.9,b1)); c=mix(c,col('8a8088'),ss(.80,.98,b1)*.35); c=mix(c,col('a8451f'),ss(.4,.1,b1)*.6); return c*(.88+.24*rad)[...,None],h,.24+.45*ss(.7,.1,b1),0,11
def frost():
    a=nz(2.1,271,2); (d1,d2),i=worley(N,26,272); v=ss(.05,0,warp(d2-d1,(a-.5)*90,(nz(2.1,273,2)-.5)*90)); bub=dots(N,rng(274).random((500,2)),.006)*(.6+nz(2,275,3)); h=a*.4-v*.12+nz(1.4,276,16)*.10+.10*ss(1.,.5,bub); c=mix(col('9fb4bc'),col('dfe9ec'),ss(.3,.75,a)); c=mix(c,col('6d8791'),ss(.6,.85,nz(2.2,277,2,12))*.6); c=mix(c,col('9a5f45'),v*.55+ss(.6,.8,nz(2.3,278,1,6))*.28); c=mix(c,col('f6fbfc'),ss(.62,.8,nz(1.3,279,20))*.7); return c,h,.22+.5*ss(.5,.75,nz(1.6,280,8)),0,7
def gyps():
    def bl(u,v,r):
        w=.13+.05*r.random(); m=(np.abs(u)<1)&(np.abs(v)<w*(1-.5*np.abs(u)**6)); s=r.random(); h=np.where(m,.55-np.abs(v)/w*.35+u*.2*(s-.5),0); return h,np.where(v>0,.95,.68)*(.8+.2*s)+.05*np.sin(u*60)
    H,V,I=stamp(900,291,.02,.075,bl); g=nz(1.5,292,8); m=blur((I>=0)*1.,.6); c=mix(col('b58c70'),mix(col('cdbfae'),col('f7f3ea'),V),m); h=H*.55+g*.12; return c*cavity(h,5,3.5)[...,None],h,.5-.32*m*V,0,10
def film():
    n=512; r=rng(301); U=np.ones((n,n)); W=np.zeros((n,n)); 
    for _ in range(90): y,x=r.integers(0,n,2); W[np.ix_(np.arange(y-5,y+5)%n,np.arange(x-5,x+5)%n)]=.5
    lap=lambda a:(np.roll(a,1,0)+np.roll(a,-1,0)+np.roll(a,1,1)+np.roll(a,-1,1))-4*a
    for _ in range(4200): q=U*W*W; U+=.16*lap(U)-q+.046*(1-U); W+=.08*lap(W)+q-(.046+.0625)*W
    p=np.asarray(Image.fromarray((np.clip(W/.35,0,1)*255).astype(np.uint8)).resize((N,N),Image.BICUBIC),float)/255; p=blur(p,1.5); a=nz(2,302,2); h=p*.34+a*.3+nz(1.5,303,16)*.08; c=mix(col('2a1c2c'),col('5a3c5e'),ss(.2,.8,p)); c=mix(c,col('3f6a58'),ss(.5,.72,nz(2.2,304,2,9))*.75); c=mix(c,col('b08a4a'),ss(.62,.8,nz(2.2,305,2,12))*.4); return c*(.85+.3*nz(1.2,306,30))[...,None],h,.26+.3*(1-p),0,8
ALL=dict(silt=silt,reef=reef,basaltw=basaltw,pillow=pillow,nodule=nodule,sulph=sulph,mat=mat_,shell=shell,dust=dust,clay=clay,drip=drip,salt=salt,haem=haem,frost=frost,gyps=gyps,film=film)
def one(k):
    a,h,r,m,ns=ALL[k](); n=N; h=blur(h,.6); nn=normal(h,ns*4.2); ao=cavity(h,7,4.5); hh=np.clip((h-np.percentile(h,1))/(np.percentile(h,99)-np.percentile(h,1)+1e-6),0,1); u=lambda x:(np.clip(x,0,1)*255+.5).astype(np.uint8); g3=lambda x:np.repeat(np.broadcast_to(x,(n,n))[...,None],3,-1)
    for d,s in(('',N),('lo/',N//2)):
        f=lambda im:im if s==N else Image.fromarray(np.hstack([np.asarray(im.crop((0,0,N,N)).resize((s,s),Image.LANCZOS)),np.asarray(im.crop((N,0,2*N,N)).resize((s,s),Image.LANCZOS))]))
        f(Image.fromarray(np.hstack([u(a),u(g3(hh))]))).save(f'{OUT}/{d}g_d_{k}_a.webp',quality=84,method=4); f(Image.fromarray(np.hstack([u(np.dstack([nn[...,0],nn[...,1],np.broadcast_to(r,(n,n))])),u(g3(ao))]))).save(f'{OUT}/{d}g_d_{k}_p.webp',quality=84,method=4)
    return k
if __name__=='__main__':
    with Pool(4) as p:
        for k in p.imap_unordered(one,sys.argv[1:] or list(ALL)): print(k,flush=True)
