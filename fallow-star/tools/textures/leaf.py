"""Skins that repeat along something very long: grass blade, seed husk. Channels as for creatures: _a colour, _n normal xy and light of its own, _m hollows, roughness, how much light comes through. python3 leaf.py"""
from lib import *
from PIL import Image
N=1024
def warp(a,dx,dy):
    n=a.shape[0]; y,x=np.mgrid[0:n,0:n]; return ndi.map_coordinates(a,[(y+dy)%n,(x+dx)%n],order=1,mode='wrap')
def out(k,a,h,ro,tr,em,ns):
    h=blur(h,.6); n=normal(h,ns); ao=cavity(h,6,4); u=lambda x:(np.clip(x,0,1)*255+.5).astype(np.uint8); B=lambda x:np.broadcast_to(x,(N,N))
    for d,s in(('',N),('lo/',N//2)):
        for t,im in(('a',u(a)),('n',u(np.dstack([n[...,0],n[...,1],B(em)]))),('m',u(np.dstack([ao,B(ro),B(tr)])))): Image.fromarray(im).resize((s,s),Image.LANCZOS).save(f'{OUT}/{d}b_{k}_{t}.webp',quality=86,method=4)
def blade():
    X,Y=grid(N); s=np.abs(X-.5)*2; w=(noise(N,2.6,1,1,5,ax=1.,ay=.3)-.5)*.03; v=np.abs(((X+w)*34)%1-.5)*2; vein=ss(.55,.95,v); fib=noise(N,1.2,2,20,None,ax=1.,ay=.03); mid=np.exp(-((X-.5+w*.4)/.030)**2); edge=ss(.90,1.,s)
    big=noise(N,2.2,3,1,None,ax=1.,ay=.6); A=mix(col('3d4f16'),col('8f9a34'),ss(.2,.8,fib*.5+big*.5)); A=mix(A,col('c2b85c'),vein*.42); A=mix(A,col('e2d99a'),mid*.75); A=mix(A,col('5a3c1c'),ss(.60,.78,noise(N,2.0,4,2))*.65); A=mix(A,col('c9a05a'),edge*.6)
    (d1,d2),i=worley(N,900,5); lace=ss(.10,.02,np.abs(d2-d1-.12))*ss(.60,.68,noise(N,2.4,6,1,9)); A=mix(A,col('eee6d0'),lace*.9); r=rng(7); sp=dots(N,r.random((60,2)),.007); A=mix(A,col('20180c'),ss(1.2,.6,sp)*.8); A=mix(A,col('b9763a'),ss(2.3,1.2,sp)*ss(.9,1.3,sp)*.7)
    H=.5+vein*.10+fib*.10+mid*.45-ss(1.1,.6,sp)*.15+lace*.12; out('blade',A,H,.38+.3*lace+.12*big,np.clip(.85-.65*mid-.25*vein-.7*lace-.5*ss(1.3,.7,sp),.05,1),0,6)
def husk():
    X,Y=grid(N); v=np.abs((X*18)%1-.5)*2; hair=noise(N,1.1,12,30,None,ax=1.,ay=.04); big=noise(N,2.2,13,1,None,ay=.5); A=mix(col('7a5a26'),col('d8b86c'),ss(.2,.8,hair*.5+big*.5)); A=mix(A,col('f0e2b0'),ss(.7,1.,v)*.6); A=mix(A,col('7a2a3a'),ss(.55,.8,big)*.45); out('husk',A,.5+ss(.6,1.,v)*.25+hair*.15,.55,.55,0,5)
blade(); husk()
