"""Maps of the four Asterion planets, painted as 3D noise on the sphere like gen.py but half as fine again.
python asterion.py [name ...]   (python asterion.py look: orthographic previews into $LOOK)"""
import sys, os, numpy as np
import gen as G
from gen import ss, col, ramp, mix, fbm as _f, n3
from PIL import Image
from multiprocessing import Pool
W,H=3072,1536
lon=(np.arange(W)+.5)/W*2*np.pi-np.pi; lat=np.pi/2-(np.arange(H)+.5)/H*np.pi; LO,LA=np.meshgrid(lon,lat); P=np.stack([np.cos(LA)*np.cos(LO),np.sin(LA),np.cos(LA)*np.sin(LO)]).astype(np.float32)
G.W,G.H,G.P,G.LA,G.LO=W,H,P,LA,LO
fbm=lambda f,o=6,s=0,g=.5,p=None,ridge=False: _f(f,o,s,g,P if p is None else p,ridge)
v3=lambda f,o,s,p=None: np.stack([fbm(f,o,s+i*13,.5,p)-.5 for i in range(3)])
def save(n,a,q=80): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f'{G.OUT}/{n}.webp',quality=q,method=5); print(n,os.path.getsize(f'{G.OUT}/{n}.webp')//1024,'KB')
def lyravia():
    # latitude lines drawn out by currents: slow long waves, then eddies that only live where two bands rub against each other
    s=P*np.array([1,4.2,1])[:,None,None]; w=P+.10*v3(1.6,3,901)*np.array([.4,1,.4])[:,None,None]; w=w+.030*v3(3.2,5,921,s)*np.array([.6,1.4,.6])[:,None,None]
    y=np.degrees(np.arcsin(np.clip(w[1]/np.linalg.norm(w,axis=0),-1,1)))
    # the eye over the pole is an agate, not a disc: its rings have corners
    pol=ss(48,74,y); a=np.arctan2(P[2]+.035,P[0]-.02); y=y+pol*(.75*np.sin(a*5+.6)+.42*np.sin(a*8+2.1)+.16*np.sin(a*13+4)+1.8*(fbm(5,4,941)-.5))
    B=[(-90,'0d3a37'),(-76,'11504a'),(-68,'c9b9dc'),(-61,'0f4d48'),(-52,'14605a'),(-48,'b8a3d6'),(-44,'c6b9e8'),(-41,'2b7f7b'),(-33,'0f5f5c'),(-25,'15706b'),(-18,'3f9a94'),(-13,'c5a4c4'),(-9,'d9c9e4'),(-5,'bcd9e6'),(0,'d6ccea'),(4,'e8e6f2'),(6.5,'b7cfa6'),(9,'a3c98a'),(13,'b6d398'),(16.5,'8fb596'),(18.4,'6d3f5e'),(19.7,'7e4468'),(21,'a3b6a6'),(24,'c9b8d4'),(30,'d6b7d0'),(35,'bfcfc6'),(40,'cdbfdc'),(46,'a7cfc6'),(51,'c9d6d8'),(56,'9cc3bb'),(60,'d4cfe0'),(63.5,'2c7568'),(66,'0c4a40'),(71,'0a5647'),(73.5,'5fae74'),(75.5,'cfe3ae'),(77.5,'86bd86'),(79.5,'e2ecc8'),(81.5,'a8cc8c'),(84,'e6efd0'),(86.5,'c3dc9a'),(90,'eef3dc')]
    x=np.array([b[0] for b in B]); C=np.array([col(b[1]) for b in B]); R=np.stack([np.interp(y,x,C[:,i]) for i in range(3)],-1).astype(np.float32)
    # threads: hundreds of thin lines of one drop of colour each, bent by the same currents
    r=np.random.default_rng(5); yy=y+1.6*(fbm(4,5,961,.55,s)-.5)
    for n,k,am in((420,1,.045),(1100,2,.065),(2600,3,.065)):
        t=np.interp(yy+90+k*.7*(fbm(9*k,4,970+k,.5,s)-.5),np.linspace(0,180,n),r.normal(size=n)); q=np.interp(yy+90,np.linspace(0,180,n//3),r.random(n//3)); T=np.stack([np.interp(q,[0,.25,.5,.75,1],c) for c in((.82,1.16,.78,1.12,.9),(1.12,.92,1.10,.95,1.05),(.98,1.16,1.02,.84,1.16))],-1)
        R*=(1+am*t)[...,None]*(1+(T-1)*.26)
    # marbling at the seams between bands
    e=np.zeros_like(y)
    for l,wd in((18.6,4),(5,3.5),(-10,7),(-22,8),(-42,4),(-64,6),(64,4),(46,6)): e+=np.exp(-((y-l)/wd)**2)
    m=fbm(7,6,981,.56,P*np.array([1,2.3,1])[:,None,None]+.55*v3(4,4,991,s)); f=np.clip(1-np.abs(m*2-1)*7,0,1)**1.5
    R=mix(R,np.array([.88,.76,.90],np.float32),f*np.clip(e+.25,0,1)*.50); m2=fbm(5,6,1021,.56,P*np.array([1,2,1])[:,None,None]+.6*v3(3,4,1031,s)); R=mix(R,np.array([.05,.34,.33],np.float32),ss(.55,.68,m2)*ss(-6,-14,y)*ss(-60,-40,y)*.75); R=mix(R,np.array([.93,.62,.74],np.float32),ss(.56,.70,1-m2)*np.exp(-((y+12)/8)**2)*.55)
    # white ovals riding the edges
    for lo,la,rx in((20,4.4,.050),(95,18.6,.030),(140,4.8,.034),(-70,-41,.040),(-160,5.2,.028),(60,-9,.030),(-20,46,.026)):
        d=((LO-np.radians(lo)+np.pi)%(2*np.pi)-np.pi)*np.cos(LA)/rx; h=(LA-np.radians(la))/(rx*.62); q=np.hypot(d,h); sp=.5+.5*np.sin(np.arctan2(h,d)+q*8); R=mix(R,np.stack([.80+.16*sp,.90+.06*sp,.88+.08*sp],-1),ss(1.05,.6,q)*.85); R*=(1-.28*np.exp(-((q-1.15)/.18)**2))[...,None]
    R=np.clip(R,0,1); g=R.mean(-1,keepdims=True); R=g+(R-g)*1.04; save('lyravia',R*.94)
def cindervale():
    b=fbm(1.5,8,1101,.56,G.P+.9*v3(1.4,5,1111)); r=fbm(5,7,1121,.56,None,True); A=ramp(ss(.30,.72,b),[(0,'060a18'),(.35,'0c1531'),(.62,'16244a'),(.85,'25375f'),(1,'364a72')])
    A=G.shade(A,b*3+r*1.2,1.5); pl=ss(.60,.70,fbm(2.6,6,1131,.5,P+.5*v3(2,4,1141))); A=mix(A,col('04060f'),pl*.8) # glass flats
    s=P*np.array([1,1.9,1])[:,None,None]; w=P+.55*v3(1.7,5,1151,s); c=fbm(2.6,8,1161,.60,w*np.array([1,1.8,1])[:,None,None]); c2=fbm(8,6,1171,.58,w*np.array([1,2.6,1])[:,None,None]); cv=.10*np.sin(LA*2+.4)**2+.30*ss(.85,1.35,np.abs(LA)); d=ss(.55-cv,.80-cv,c*.72+c2*.28+.06*np.sin(LO+3*LA))
    curl=np.clip(1-np.abs(fbm(3.2,7,1181,.58,P+.9*v3(2.2,5,1191))*2-1)*5.5,0,1)**1.6; d=np.clip(d+curl*.34*ss(.40,.62,c),0,1); A=mix(A,col('b9c8e0')*(.62+.5*c2)[...,None],d*.80); save('cindervale',A)
def verdantis():
    # everything on this world is drawn out by wet winds and tides: coasts, mats of floating growth, cloud
    a=P*np.array([1,1.55,1])[:,None,None]; sw=P+.80*v3(1.15,5,1201,a); sw2=sw+.22*v3(3.1,5,1207,a); h=fbm(1.8,8,1211,.57,sw2*np.array([1,1.35,1])[:,None,None]); land=ss(.47,.56,h); r=fbm(7,7,1221,.6,sw2)
    sea=ramp(ss(.26,.50,h+.10*(r-.5)),[(0,'073a5c'),(.4,'0c5f8c'),(.75,'1f93b0'),(1,'4cbfc6')]); L=ramp(ss(.30,.70,fbm(4.2,8,1231,.60,sw)),[(0,'0c3a38'),(.3,'1a5348'),(.55,'3f6d55'),(.78,'7d8f69'),(1,'b0ad84')]); L=G.shade(L,h*4+r*2.2,1.5); A=mix(sea,L,land*.92)
    fl=np.clip(1-np.abs(fbm(3.4,7,1271,.62,sw)*2-1)*4.2,0,1)**1.5; c=fbm(2.6,8,1251,.63,sw2*np.array([1,1.8,1])[:,None,None]); f=fbm(18,5,1261,.62,sw2)
    d=np.clip(ss(.48,.74,c*.78+f*.22)*.9+fl*.60*ss(.36,.58,c),0,1); C=mix(col('9fc9b4'),col('f0ecd0'),ss(.3,.8,c*.45+f*.55))*(.62+.66*f)[...,None]; A=mix(A,C,d*.80); A=mix(A,col('0e6d78'),.10); save('verdantis',A)
def nivalith():
    b=fbm(1.7,8,1301,.55,P+.5*v3(1.6,4,1311)); r=fbm(4,8,1321,.58,P+.12*v3(3,4,1325),True); h,br=G.craters(90,.02,.26,1331,1.6,0); A=ramp(ss(.28,.74,b),[(0,'2c2a58'),(.30,'5d609a'),(.55,'9aa4cc'),(.8,'c9d3e8'),(1,'eef1fa')])
    A=G.shade(A,b*3+r*2.0+h*1.6,1.7); k=ss(.66,.80,fbm(2.2,6,1341,.55,P+.5*v3(2.4,4,1345))); A=mix(A,col('15132f'),k*.82) # obsidian country
    for f,s,wd in((2.0,1351,.020),(4.3,1361,.016),(9,1371,.014)): q=np.abs(fbm(f,5,s,.5,P+.25*v3(f*1.6,3,s+5))-.5); A=mix(A,col('3b3f86'),ss(wd,wd*.2,q)*.6)
    gl=ss(.60,.74,fbm(3.1,7,1381,.55)); A=mix(A,col('f7f7ff'),gl*.55); yb=P*np.array([1,3.4,1])[:,None,None]; w=P+.5*v3(2,5,1391,yb); c=fbm(2.2,8,1395,.60,w*np.array([1,3.0,1])[:,None,None]); belt=np.exp(-((np.degrees(LA)-24)/9)**2)+np.exp(-((np.degrees(LA)+31)/8)**2)+.25; A=mix(A,col('eceef8')*(.8+.35*c)[...,None],ss(.46,.72,c)*np.clip(belt,0,1)*.78); save('nivalith',A)
ALL=dict(lyravia=lyravia,cindervale=cindervale,verdantis=verdantis,nivalith=nivalith)
def run(n): ALL[n]()
if __name__=='__main__':
    L=[a for a in sys.argv[1:] if a in ALL] or list(ALL)
    if 'look' not in sys.argv:
        with Pool(min(4,len(L))) as p: p.map(run,L)
    N=560; yy,xx=np.mgrid[1:-1:N*1j,-1:1:N*1j]; m=xx**2+yy**2<1; z=np.sqrt(np.clip(1-xx**2-yy**2,0,1)); out=[]
    for n in L:
        im=np.asarray(Image.open(f'{G.OUT}/{n}.webp').convert('RGB'))/255.; t=np.radians({'lyravia':52}.get(n,15)); y=yy*np.cos(t)+z*np.sin(t); zz=z*np.cos(t)-yy*np.sin(t); la=np.arcsin(np.clip(y,-1,1)); lo=np.arctan2(xx,zz)+.6
        if n=='lyravia': y,xx2=yy*np.cos(.0)+0,xx; a=1.0; X=xx*np.cos(a)+yy*np.sin(a); Y=-xx*np.sin(a)+yy*np.cos(a); y=Y*np.cos(.55)+z*np.sin(.55); zz=z*np.cos(.55)-Y*np.sin(.55); la=np.arcsin(np.clip(y,-1,1)); lo=np.arctan2(X,zz)
        c=im[np.clip(((np.pi/2-la)/np.pi*im.shape[0]).astype(int),0,im.shape[0]-1),((lo/(2*np.pi)+.5)%1*im.shape[1]).astype(int)%im.shape[1]]; sh=np.clip(xx*-.45+yy*.45+z*.77,0,1)**.7; out.append(c*(sh*m)[...,None])
    Image.fromarray((np.clip(np.hstack(out),0,1)*255).astype(np.uint8)).save(os.environ.get('LOOK','/tmp')+'/asterion.jpg',quality=92)
