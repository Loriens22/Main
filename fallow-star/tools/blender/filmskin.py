"""Skin of the sleeper's film (milk in red, beads and creases in green, the cream strip in blue) and the little ring on its zip"""
from kit import *; reset(); from sculpt import noise as nz; from scipy import ndimage as ndi; from PIL import Image
W_,H_=1536,608; L_,B_=1.577,.616; u,v=np.meshgrid((np.arange(W_)+.5)/W_*L_,((np.arange(H_)+.5)/H_-.5)*B_); o=u*0; f=lambda s,k,a=1.,b=1.:nz(u*s*a,v*s*b,o,1.,k); st=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
n1,n2,n3,n4=f(4,1),f(11,2),f(31,3),f(90,4); milk=.34+.26*n1+.20*n2+.10*n3+.05*n4; cl=st(-.05,.65,f(6,7,.6,1.4)+.35*n2)
rng=np.random.default_rng(8); bead=np.zeros((H_,W_)); hi=np.zeros((H_,W_)); px=W_/L_
for _ in range(5200):
    x,y=rng.integers(0,W_),rng.integers(0,H_); 
    if rng.random()>cl[y,x]*.9+.05: continue
    r=max(.8,rng.gamma(1.5,.0011)*px); r=min(r,7); k=int(r+2); a,b,c,d=max(0,y-k),min(H_,y+k+1),max(0,x-k),min(W_,x+k+1); yy,xx=np.mgrid[a:b,c:d]; q=np.hypot(xx-x,(yy-y)*rng.uniform(.8,1.25))/r; bead[a:b,c:d]=np.maximum(bead[a:b,c:d],np.sqrt(np.clip(1-q*q,0,1))*min(1,r/3))
milk+=.16*cl+.22*st(.55,.8,f(9,21,.5,2.)+.3*n3)-.12*ndi.gaussian_filter(bead,2); cre=1-np.abs(f(7,31,.45,2.6)+.25*n2)*7; cre=np.clip(cre,0,1)**2*.5+np.clip(1-np.abs(f(19,33,.8,1.5)+.3*n3)*8,0,1)**2*.3
hgt=np.clip(.12+.80*bead+.22*cre+.05*n4,0,1)
e=.035+.0009*f(60,41,1.,0)+.0006*f(260,42,1.,0); yt=v-.018-.002*np.sin(u*3.1); tape=st(.0014,-.0006,np.abs(yt)-e); shade=.80+.10*f(26,43,.5,2)+.06*f(120,44)+.05*n2-.18*st(.0035,.0,np.abs(np.abs(yt)-e+.002)); tape=tape*np.clip(shade,.4,1)
zp=np.abs(v+.108+.0015*np.sin(u*4)); teeth=st(.0030,.0016,zp)*(.45+.55*(np.sin(u*2*np.pi/.0042)>0)); hgt=np.maximum(hgt*(1-st(.004,.002,zp)),teeth*.9); milk=np.maximum(milk,st(.0075,.006,zp)*.62)
im=(np.stack([np.clip(milk,.04,1),hgt,tape],-1)*255+.5).astype(np.uint8); Image.fromarray(im).save(TEX+'/podfilm.webp',quality=82,method=6); print('  LM skin',os.path.getsize(TEX+'/podfilm.webp')//1000,'kB')
# slider, tongue and ring; lies in its x-y plane, x towards the head
P=Part('ZIP'); P.box((0,0,.004),(.017,.011,.006),'steel',.0016,2); P.box((.004,0,.0085),(.009,.0045,.003),'steel',.001,2); P.at(.018,0,.0085,0,0,0).torus((0,0,0),.0045,.0012,'steel') if False else P.torus((.0175,0,.0085),.0050,.0012,'steel',14,6)
P.torus((.0365,.001,.0065),.0150,.0016,'steel',28,8); z=P.build(); orient_all(); bake_ao([z],16,.05); export('podzip')
