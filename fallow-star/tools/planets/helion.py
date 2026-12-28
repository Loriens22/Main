"""Maps of the two planets of HELION ARK, painted like asterion.py: Vespera after picture 14, Serenara after picture 15.
python helion.py [name ...] [look]"""
import sys, os, numpy as np
import asterion as A_
from asterion import *
from scipy import ndimage as ndi
Yz=lambda k: np.array([1,k,1],np.float32)[:,None,None]
def deg(w): return np.degrees(np.arcsin(np.clip(w[1]/np.linalg.norm(w,axis=0),-1,1)))
def bands(y,B):
    x=np.array([b[0] for b in B]); C=np.array([col(b[1]) for b in B]); return np.stack([np.interp(y,x,C[:,i]) for i in range(3)],-1).astype(np.float32)
def blur(a,s): return ndi.gaussian_filter(a,s,mode=('nearest','wrap'))
def vespera():
    # dust lifted by hot ground and wound up by the wind: one wide belt of burning threads, dark rust on both sides, and two long veils of the finest, palest dust
    s=P*Yz(3.1); a=s+.62*v3(1.5,4,2201,s)*np.array([1.5,.55,1.5])[:,None,None]; a=a+.30*v3(3.4,4,2203,a); a=a+.105*v3(9,4,2205,a); y=deg(P+.045*v3(2.0,4,2207,P*Yz(1.6))); yb=y+7.5*(fbm(1.5,4,2209,.5,P*Yz(1.4))-.5)*2+5*(fbm(4,4,2210,.55,a)-.5)*2
    base=bands(y,[(-90,'6a1a2c'),(-70,'8a2a3e'),(-58,'6e1c2c'),(-47,'8c2a3a'),(-40,'a03048'),(-33,'6e1826'),(-24,'5c121e'),(-15,'8c2430'),(-6,'b2383c'),(6,'bc3e40'),(16,'9c2a32'),(25,'701622'),(34,'5e101c'),(42,'94283e'),(50,'b63a56'),(60,'9a304a'),(72,'ae4462'),(90,'ba5472')])
    th=fbm(2.6,8,2211,.62,a); t2=fbm(6,7,2221,.62,a); fine=fbm(20,5,2231,.60,a); base=base*(.50+.70*th+.34*(t2-.5)+.16*(fine-.5))[...,None]
    rid=lambda n,k: np.clip(1-np.abs(n*2-1)*k,0,1)
    f1=rid(fbm(2.2,7,2241,.58,a),7.)**1.3; f2=rid(fbm(4.6,6,2251,.58,a),6.)**1.5; f3=rid(fbm(10,5,2261,.58,a),5.)**1.6
    big=fbm(1.6,5,2265,.52,a*.8); belt=np.exp(-(np.abs(yb-2)/14)**2.4)*(.62+.85*ss(.36,.60,big)); edge=np.exp(-((yb-2)/27.)**2); glow=np.clip((f1*.85+f2*.80+f3*.55)*(.42+1.0*ss(.35,.66,th)),0,1.5)
    A=base; A=mix(A,col('d9554a'),np.clip(ss(.40,.70,th*.55+t2*.45)*belt,0,1)*.66); A=mix(A,col('f28a70'),np.clip(glow*belt*1.05,0,1)*.80); A=mix(A,col('ffc9a4'),np.clip(ss(.50,1.12,glow)*belt,0,1)*.90); A=mix(A,col('d25a5c'),np.clip(f2*.5+f3*.35,0,1)*edge*(1-np.clip(belt,0,1))*ss(.42,.62,th)*.52)
    dk=ss(.56,.72,fbm(1.9,7,2271,.58,a)); A=mix(A,col('4a0c18'),dk*(1-np.clip(glow,0,1))*.55)
    # long thin streaks in the dark country
    s=P*Yz(6.5); st=fbm(3.4,7,2281,.58,s+.5*v3(1.6,4,2285,s)); A=A*(1+.62*(st-.5)*(1-np.clip(belt,0,1)))[...,None]
    # veils of the finest dust, soft on the pole's side and sharper on the other
    w1=y-(47+2.2*(fbm(1.4,3,2291)-.5)*2); v1=np.exp(-np.where(w1>0,w1/10.5,-w1/3.4)**2)*(.74+.7*(st-.5)); w2=y+(36+1.8*(fbm(1.6,3,2293)-.5)*2); v2=np.exp(-np.where(w2>0,w2/2.4,-w2/4.2)**2)*(.66+.8*(st-.5)); v4=np.exp(-((y-67)/3.)**2)*.4+np.exp(-((y+63)/4.)**2)*.45
    A=mix(A,col('ee7d96'),np.clip(v1,0,1)*.72); A=mix(A,col('f6aebc'),np.clip(v1-.55,0,1)*1.1*.5); A=mix(A,col('e58a9e'),np.clip(v2+v4,0,1)*.60)
    A=G.shade(A,blur(glow*belt,1.4)*2.0+th*1.0+t2*.6,1.0); g=A.mean(-1,keepdims=True); save('vespera',np.clip(g+(A-g)*1.08,0,1)*1.04,80)
def serenara():
    # the north is open water under thin bands; the south lies under one unbroken roof of pale cloud with a single slow eye in it
    eye=(24,-13); q=carried(14,.020,2301,[(eye[0],eye[1],.16,.10),(-120,-34,.22,.06),(130,-26,.2,-.05)],1.6,3); w=P+.030*v3(4.2,6,2305,P*Yz(2.4))*np.array([.5,1.5,.5])[:,None,None]+.010*v3(15,4,2307,P*Yz(2)); y=deg(w)+.085*(deg(q)-deg(P))
    s=P*Yz(4.5); st=fbm(5,7,2311,.58,s+.35*v3(2,4,2315)); fine=fbm(26,5,2317,.6,q*Yz(2.2))
    # waves on the edges of the bands: each band has its own length of wave and slides its own way
    wv=lambda c,a,n,p: a*np.exp(-((y-c)/6.)**2)*(np.sin(LO*n+p+2.6*fbm(2,4,2320+n))+.45*np.sin(LO*n*2.7+p*3)); yy=y+.42*(wv(62,1.5,17,.4)+wv(53,1.7,13,1.9)+wv(45,1.5,21,3.3)+wv(27,1.3,15,2.4)+wv(20,1.6,11,.9)+wv(-24,1.0,13,4.1))
    B=[(-90,'9fd9ec'),(-70,'a9e4f0'),(-58,'8fcfe6'),(-50,'a5e2ef'),(-40,'9adbea'),(-30,'83c9ec'),(-25,'93dcee'),(-12,'a6ecf4'),(0,'a0eaf2'),(8,'8ce2f0'),(14,'59cfe9'),(19,'22b9ee'),(26,'0ea6f2'),(30,'19a0f4'),(35,'0d7cf0'),(39,'1272f0'),(43,'3f8ef2'),(46,'9fb4ee'),(49.5,'dfe3f8'),(52,'b9bdf2'),(54.5,'6f8df0'),(58,'5a7bec'),(61,'a7a4ee'),(64,'cfc4f4'),(67,'7f8cea'),(73,'8a80e4'),(80,'a08cea'),(90,'b79df0')]
    A=bands(yy,B); r=np.random.default_rng(23); y3=yy+1.1*(fbm(4,5,2331,.55,s)-.5)
    for n,k,am in((260,1,.030),(800,2,.036),(2100,3,.036)): A*=(1+am*np.interp(y3+90+k*.6*(fbm(9*k,4,2333+k,.5,s)-.5),np.linspace(0,180,n),r.normal(size=n)))[...,None]
    deep=np.exp(-((yy-33)/9.)**2); A=mix(A,col('0458d8'),np.clip(ss(.44,.70,fbm(2.3,6,2341,.55,q*Yz(1.8)))*deep,0,1)*.55)
    # ragged streams of white at the seams
    f=np.clip(1-np.abs(fbm(5,7,2351,.60,q*Yz(3.2))*2-1)*6,0,1)**1.4; e=np.exp(-((yy-50)/6.)**2)+.7*np.exp(-((yy-20)/5.)**2)+.6*np.exp(-((yy-63)/4.)**2)+.35*np.exp(-((yy+27)/6.)**2); A=mix(A,col('eef4ff'),f*np.clip(e,0,1)*.55)
    A=mix(A,col('d9f6fb'),ss(.52,.78,fbm(2.0,7,2361,.56,q*Yz(2.6)))*ss(16,-2,yy)*.42); A=mix(A,col('6cbfe6'),ss(.58,.80,1-fbm(2.4,7,2363,.56,q*Yz(3.0)))*ss(10,-8,yy)*.26)
    # the eye
    d=((LO-np.radians(eye[0])+np.pi)%(2*np.pi)-np.pi)*np.cos(LA)/.105; h=(LA-np.radians(eye[1]))/.047; rr=np.hypot(d,h); an=np.arctan2(h,d); sp=.5+.5*np.sin(an*2+rr*9+1.2*(fine-.5)); A=mix(A,col('1f9fee')*(.80+.34*sp)[...,None],ss(1.12,.80,rr)*.96); A=mix(A,col('0b7fe0'),np.exp(-((rr-.80)/.13)**2)*.5); A=mix(A,col('bfeaff'),ss(.62,.30,rr)*.85); A=mix(A,col('ffffff'),ss(.34,.10,rr)); A=mix(A,col('d6f7fb'),np.exp(-((rr-1.30)/.16)**2)*.45)
    A=G.shade(A,st*.5+fine*.12+blur(f*np.clip(e,0,1),1.5)*.8,.8); g=A.mean(-1,keepdims=True); save('serenara',np.clip(g+(A-g)*1.10,0,1),80)
A_.ALL.clear(); A_.ALL.update(vespera=vespera,serenara=serenara)
def run(n): A_.ALL[n]()
if __name__=='__main__':
    L=[a for a in sys.argv[1:] if a in A_.ALL] or list(A_.ALL)
    if 'only' not in sys.argv:
        with Pool(2) as p: p.map(run,L)
    N=760; yy,xx=np.mgrid[1:-1:N*1j,-1:1:N*1j]; m=xx**2+yy**2<1; z=np.sqrt(np.clip(1-xx**2-yy**2,0,1)); out=[]
    for n in L:
        im=np.asarray(Image.open(f'{G.OUT}/{n}.webp').convert('RGB'))/255.; a=np.radians({'vespera':32,'serenara':8}[n]); X=xx*np.cos(a)-yy*np.sin(a); Y=xx*np.sin(a)+yy*np.cos(a); t=np.radians(8); y=Y*np.cos(t)+z*np.sin(t); zz=z*np.cos(t)-Y*np.sin(t); la=np.arcsin(np.clip(y,-1,1)); lo=np.arctan2(X,zz)+.35
        c=im[np.clip(((np.pi/2-la)/np.pi*im.shape[0]).astype(int),0,im.shape[0]-1),((lo/(2*np.pi)+.5)%1*im.shape[1]).astype(int)%im.shape[1]]; sh=np.clip(xx*.35+yy*.35+z*.87,0,1)**.6; out.append(c*(sh*m)[...,None])
    Image.fromarray((np.clip(np.hstack(out),0,1)*255).astype(np.uint8)).save(os.environ.get('LOOK','/tmp')+'/helion.jpg',quality=92)
