"""Grounds of Lyravia below: root bark, deep moss, mushroom gill, amber, felt of threads, leaf litter, the flesh of a leaf, petal. Written as g_d_NAME_a (colour, height) and _p (slope, roughness, hollows). python3 under.py [names]"""
import sys; from multiprocessing import Pool
from lib import *
from giant import crack
N=1024
def out(k,a,h,ro,ns=6.,ao=None,q=80):
    h=np.clip(h,0,1); n=normal(h,ns); ao=cavity(h,7,4.5) if ao is None else ao; B=lambda x:np.broadcast_to(x,(N,N)); u=lambda x:(np.clip(x,0,1)*255+.5).astype(np.uint8)
    for d,s in(('',N),('lo/',N//2)):
        Image.fromarray(u(np.dstack([np.clip(a,0,1),np.clip(h,.01,1)])),'RGBA').resize((s,s),Image.LANCZOS).save(f'{OUT}/{d}g_d_{k}_a.webp',quality=q,method=5,exact=True,alpha_quality=72)
        Image.fromarray(u(np.dstack([n[...,0],n[...,1],B(ro),ao])),'RGBA').resize((s,s),Image.LANCZOS).save(f'{OUT}/{d}g_d_{k}_p.webp',quality=q-4,method=5,exact=True,alpha_quality=72)
def warp(a,dx,dy): y,x=np.mgrid[0:N,0:N]; return ndi.map_coordinates(a,[(y+dy)%N,(x+dx)%N],order=1,mode='wrap')
def bark(): # ridges that run the length of the root, split and joined again, with the fibre showing where they have parted
    w=(noise(N,2.5,1,1,5)-.5)*150; w2=(noise(N,1.9,8,3,24)-.5)*34; f=noise(N,1.25,2,14,None,ax=1.,ay=.055); g=noise(N,1.5,3,5,70,ax=1.,ay=.11); (d1,d2),i=worley(N,210,4,ax=1.,ay=.085); e=warp(d2-d1,w+w2,w*.2); t=warp(rng(5).random(210)[i],w+w2,w*.2); (c1,c2),k=worley(N,900,14,ax=1.,ay=.30); c=warp(c2-c1,w+w2,w*.2)
    ridge=ss(.0,.42,e)**.7; split=ss(.0,.07,c); fib=f*.62+g*.38; h=ridge*.62*(.65+.35*t)+fib*.26+split*.10; b=noise(N,2.2,6,1)
    a=mix(col('20120e'),col('7a5240'),np.clip(ridge*.62+fib*.42+t*.12-.1,0,1)); a=mix(a,col('a98670'),ss(.62,.95,ridge*.55+fib*.6)*.55); a=mix(a,col('5e3036'),ss(.5,.75,b)*.38); a=mix(a,col('150b09'),(1-ridge)*.55); a=mix(a,col('b06a48'),(1-ss(.0,.10,c))*ridge*.35)
    mo=ss(.56,.80,noise(N,2.2,7,2)*.75+(1-ridge)*.30); tu=noise(N,1.2,17,60); a=mix(a,mix(col('24453a'),col('74a878'),tu*.7+fib*.4),mo*.62); li=ss(1.1,.55,dots(N,rng(9).random((150,2)),.0085))*ss(.35,.6,ridge); a=mix(a,col('c6cfb6'),li*.55)
    out('bark',a,h+mo*tu*.08+li*.03,.74+.16*(1-ridge)-.14*mo,9.)
def moss(): # cushions, and on the cushions, stars
    r=rng(11); h0=np.zeros((N,N))
    for k,(c,q) in enumerate(((60,.105),(170,.066),(420,.040),(900,.024))): d=dots(N,r.random((c,2)),q); h0=np.maximum(h0,np.sqrt(np.clip(1-np.clip(d,0,1)**2,0,1))*(q/.105)**.55*(1-.05*k))
    h0=blur(h0,2.); cu=h0/h0.max(); (e1,e2),j=worley(N,6400,12); st=np.clip(1-e1/.78,0,1); t=rng(13).random(6400)[j]; f=noise(N,1.1,14,40); b=noise(N,2.2,15,1); h=cu*.70+st*.20*(.5+.5*t)+f*.07; dp=ss(.62,.30,cu)
    a=mix(col('17382f'),col('3a8a63'),st*.55+cu*.45); a=mix(a,col('9ad98f'),ss(.60,1.,st*.6+t*.36+cu*.16)*.60); a=mix(a,col('4797a0'),ss(.52,.72,b)*.40*st); a=mix(a,col('0c1f1b'),dp*.7); a=mix(a,col('7d6a3a'),ss(.66,.8,noise(N,1.9,18,3))*.30*(1-dp)); ca=dots(N,rng(16).random((190,2)),.0042); c=ss(1.05,.6,ca); a=mix(a,mix(col('d8743c'),col('f2c25a'),rng(17).random((N//32,N//32)).repeat(32,0).repeat(32,1)),c*.9)
    out('moss',a,h+c*.12,.88-.12*st-.25*c,8.)
def gill(): # the plates of it, seen from the side: silk along, a tide line here and there, spores
    f=noise(N,1.15,21,20,None,ax=.035,ay=1.); g=noise(N,1.6,22,3,30,ax=.06,ay=1.); X,Y=grid(N); w=(noise(N,2.5,23,1,4)-.5)*.10; r=np.abs(((X+w)*26)%1-.5)*2; ri=ss(.35,1.,r); b=noise(N,2.2,24,1); a=mix(col('6e3f4e'),col('e7b9a4'),ri*.45+f*.38+b*.25); a=mix(a,col('f8e6cf'),ss(.72,1.,ri*.6+f*.6)*.55); a=mix(a,col('8a4a78'),ss(.55,.78,b)*.42); sp=ss(1.1,.4,dots(N,rng(25).random((1500,2)),.0026)); a=mix(a,col('3a1c2c'),sp*.55); wet=ss(.62,.8,noise(N,1.9,26,2)); out('gill',a,ri*.55+f*.28+g*.1,.52+.2*f-.22*wet,7.)
def resin(): # amber that has run, stood, and run again
    r=rng(31); Y,X=np.mgrid[0:N,0:N].astype(float); H=np.zeros((N,N)); T=np.zeros((N,N)); w0=(noise(N,2.4,32,2,9)-.5)*70
    for i in range(230):
        w=r.uniform(9,38)*(1.3-.6*i/230); x=r.random()*N; y=r.random()*N; l=r.uniform(120,620); dx=(X+w0-x+N/2)%N-N/2; dy=(Y-y+N/2)%N-N/2; dy=np.where(dy>N*.32,dy-N,dy); up=np.clip(-dy/l,0,1); ww=w*(1-.55*up); tip=np.where(dy>0,np.hypot(dx/ww,dy/(ww*1.25)),np.abs(dx)/ww); m=np.sqrt(np.clip(1-tip**2,0,1))*np.clip(1-up,0,1)**.35*(dy>-l); g=m*w/38; k=g>H*.92; H=np.where(k,np.maximum(H,g)+.08*np.minimum(H,g),H); T=np.where(k&(g>.05),r.random(),T)
    H=blur(np.clip(H,0,1.1),1.6); b=noise(N,2.6,33,1); f=noise(N,1.3,34,24); bub=dots(N,r.random((620,2)),.0042); bu=ss(1.,.7,bub); rim=ss(.62,.95,bub)*bu; fl=ss(.74,.9,noise(N,1.8,35,6,None,ax=.35,ay=1.))
    a=mix(col('5a2408'),col('c96a16'),b*.6+T*.4); a=mix(a,col('f3a63a'),ss(.15,.75,H)*.62); a=mix(a,col('ffd98c'),ss(.62,1.,H)*.45); a=mix(a,col('3a1206'),ss(.22,.02,H)*.5); a=mix(a,col('8a2f10'),ss(.6,.8,noise(N,2.,36,2))*.35); a=mix(a,col('2a0f06'),fl*.35); a=mix(a,col('fff0c4'),rim*.4); a=mix(a,col('7a340c'),(bu-rim)*.35)
    out('resin',a,H*.82+bu*.05+f*.03,np.clip(.13+.10*f+.30*fl,0,1),7.)
def felt(): # threads by the thousand, laid by something that had time
    a0=np.zeros((N,N)); h=np.zeros((N,N))
    for k,(c,wd,l) in enumerate(((900,3,.35),(2600,2,.22),(6500,1,.12))): s=scratches(N,c,40+k,wd,l*.4,l); s=warp(s,(noise(N,2.6,50+k,2,8)-.5)*150,(noise(N,2.6,60+k,2,8)-.5)*150); h=np.maximum(h*.93,s*(1-.22*k)); a0+=s*(.6-.15*k)
    b=noise(N,2.2,44,1); n=ss(.62,.86,noise(N,2.0,45,3)); a=mix(col('2a1e22'),col('b7a497'),np.clip(a0*.9+h*.35,0,1)); a=mix(a,col('efe6d6'),ss(.7,1.2,a0)*.7); a=mix(a,col('6a4a6e'),ss(.5,.75,b)*.35); a=mix(a,col('7fb8a6'),n*.35); out('felt',a,blur(h,.5)*.75+a0*.12,.80-.1*h,7.)
def litter(): # leaves, dropped, of nine years
    from PIL import ImageDraw
    r=rng(71); K=2; im=np.zeros((N*K,N*K,3),np.uint8); H=np.zeros((N*K,N*K),np.uint8); A=Image.fromarray(im); HH=Image.fromarray(H); d=ImageDraw.Draw(A); dh=ImageDraw.Draw(HH); d.rectangle([0,0,N*K,N*K],fill=(26,15,13)); P=['7a2f28','a8543a','c98a52','5d3a2c','8f6a4a','d8b27a','6d4b5e','4f5d4a','b0746a']
    for i in range(1500):
        x,y=r.random(2)*N*K; a=r.random()*6.28; l=r.uniform(46,120)*(1+.25*(i<500)); w=l*r.uniform(.24,.44); z=int(40+190*i/1500); c=col(P[int(r.integers(len(P)))])*r.uniform(.55,1.1)*(.6+.4*i/1500); cv=r.uniform(-.5,.5); pts=[]; mid=[]
        for s in(1,-1):
            for t in(np.linspace(0,1,12) if s>0 else np.linspace(1,0,12)): u=(t-.5)*l; v=s*w*.5*np.sin(np.pi*t**.8)*(1+.10*np.sin(t*40)); b=a+cv*(t-.5); pts.append((x+np.cos(b)*u-np.sin(b)*v,y+np.sin(b)*u+np.cos(b)*v))
        for t in np.linspace(0,1.12,8): u=(t-.5)*l; b=a+cv*(t-.5); mid.append((x+np.cos(b)*u,y+np.sin(b)*u))
        for ox in(-N*K,0,N*K):
            for oy in(-N*K,0,N*K):
                if not(-160<x+ox<N*K+160 and -160<y+oy<N*K+160): continue
                q=[(p[0]+ox,p[1]+oy) for p in pts]; m=[(p[0]+ox,p[1]+oy) for p in mid]; sh=[(p[0]+5,p[1]+6) for p in q]; d.polygon(sh,fill=(14,8,8)); d.polygon(q,fill=tuple(int(v) for v in np.clip(c*255,0,255))); d.line(m,fill=tuple(int(v) for v in np.clip(c*255*1.45+10,0,255)),width=3); dh.polygon(q,fill=z); dh.line(m,fill=min(255,z+34),width=4)
                for t in range(2,9): f=m[min(7,int(t*.8))]; [dh.line([f,(f[0]+np.cos(a+s)*w*.36,f[1]+np.sin(a+s)*w*.36)],fill=min(255,z+16),width=2) for s in(.8,-.8)]
    a=np.asarray(A.resize((N,N),Image.LANCZOS),float)/255; h=np.asarray(HH.resize((N,N),Image.LANCZOS),float)/255; f=noise(N,1.3,72,14); a=a*(.75+.5*f)[...,None]; a=mix(a,col('dfe6dc'),ss(.80,.9,noise(N,1.6,73,8))*.35); out('litter',a,h*.85+f*.12,.70+.15*f,9.)
def leaf(): # the flesh of a leaf from inside: big ribs, small ribs, cells
    X,Y=grid(N); w=(noise(N,2.6,81,1,4)-.5)*.05; k=2; m=np.abs(((X+w)*k)%1-.5)*2; mid=np.exp(-((1-m)/.055)**2); dia=np.abs(((Y*8+np.abs(((X+w)*k)%1-.5)*5.0+w*8)%1)-.5)*2; side=np.exp(-((1-dia)/.13)**2); (d1,d2),i=worley(N,1500,82); net=ss(.13,.02,d2-d1); (e1,e2),j=worley(N,15000,83); ce=ss(.12,.0,e2-e1); b=noise(N,2.2,84,1); t=rng(85).random(1500)[i]
    a=mix(col('1f4a34'),col('5fae6a'),b*.5+t*.22+(1-ce)*.2); a=mix(a,col('3f9f9a'),ss(.55,.75,noise(N,2.0,86,2))*.45); a=mix(a,col('d5efb0'),np.clip(net*.38+side*.62+mid*.9,0,1)*.8); a=mix(a,col('7a2b45'),ss(.72,.88,noise(N,1.8,87,3))*.55); out('leaf',a,.34+net*.12+side*.24+mid*.38+(1-ce)*.05,.36+.18*b+.1*net,7.)
def petal(): # soft, veined, lit from somewhere
    X,Y=grid(N); w=(noise(N,2.6,91,1,5)-.5)*.12; v=np.abs(((X+w)*22)%1-.5)*2; ve=ss(.70,1.,v); f=noise(N,1.1,92,20,None,ax=.06,ay=1.); (d1,d2),i=worley(N,9000,93); pa=np.clip(1-d1,0,1); b=noise(N,2.3,94,1); a=mix(col('c2557e'),col('f6c3c8'),b*.55+pa*.18+f*.22); a=mix(a,col('8f2f6a'),ve*.42); a=mix(a,col('fff0dc'),ss(.62,.85,noise(N,2.1,95,2))*.45); fr=ss(1.1,.5,dots(N,rng(96).random((260,2)),.0052)); a=mix(a,col('7a1f4a'),fr*.6); out('petal',a,.4+ve*.16+pa*.12+f*.16-fr*.05,.46+.14*f,4.)
REG=dict(bark=bark,moss=moss,gill=gill,resin=resin,felt=felt,litter=litter,leaf=leaf,petal=petal)
def go(k): REG[k](); return k
if __name__=='__main__':
    with Pool(4) as p:
        for k in p.imap_unordered(go,sys.argv[1:] or list(REG)): print(k,flush=True)
