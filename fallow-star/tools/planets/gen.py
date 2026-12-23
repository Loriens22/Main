"""Equirectangular maps for every body, evaluated as 3D noise on the sphere (no pole pinching). Earth uses Natural Earth land polygons (public domain)."""
import numpy as np, sys, json, os, time
from scipy import ndimage as ndi
from PIL import Image, ImageDraw
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../../public/tex/planets'; os.makedirs(OUT,exist_ok=True); W,H=2048,1024
lon=(np.arange(W)+.5)/W*2*np.pi-np.pi; lat=np.pi/2-(np.arange(H)+.5)/H*np.pi; LO,LA=np.meshgrid(lon,lat); X=np.cos(LA)*np.cos(LO); Y=np.sin(LA); Z=np.cos(LA)*np.sin(LO); P=np.stack([X,Y,Z]).astype(np.float32)
_v={}
def vol(seed):
    if seed not in _v: r=np.random.default_rng(seed).random((24,24,24)).astype(np.float32); _v[seed]=ndi.zoom(np.pad(r,4,mode='wrap'),4,order=3)[16:-16,16:-16,16:-16]; 
    return _v[seed]
def n3(p,f,seed): v=vol(seed%5); q=(p*f+seed*1.37+7.3)*4; s=v.shape[0]; return ndi.map_coordinates(v,np.mod(q,s),order=1,mode='grid-wrap')
def fbm(f,o=6,seed=0,g=.5,p=None,ridge=False):
    p=P if p is None else p; s=0;a=1;t=0
    for i in range(o): n=n3(p,f,seed+i); n=(1-np.abs(n*2-1)*1.6).clip(0,1)**2 if ridge else n; s=s+n*a; t+=a; a*=g; f*=2.05
    return s/t
def warp(f,k,seed,o=3): return P+k*np.stack([fbm(f,o,seed+i*11)-.5 for i in range(3)])
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
col=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32)
def ramp(x,st): x=np.clip(x,0,1); k=[s[0] for s in st]; c=np.array([col(s[1]) for s in st]); return np.stack([np.interp(x,k,c[:,i]) for i in range(3)],-1).astype(np.float32)
mix=lambda a,b,t:a+(b-a)*(t[...,None] if np.ndim(t)==2 else t)
def craters(n,rmin,rmax,seed,pw=2.0,rays=0):
    r=np.random.default_rng(seed); h=np.zeros((H,W),np.float32); br=np.zeros((H,W),np.float32); d=r.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; R=rmin*(1-r.random(n)*(1-(rmin/rmax)**pw))**(-1/pw)
    for i in np.argsort(-R):
        a=R[i]; c=d[i]; la=np.arcsin(c[1]); ext=a*(9 if i<rays else 2.2); j0=max(0,int((np.pi/2-la-ext)/np.pi*H)); j1=min(H,int((np.pi/2-la+ext)/np.pi*H)+2); q=P[:,j0:j1]; ang=np.arccos(np.clip(q[0]*c[0]+q[1]*c[1]+q[2]*c[2],-1,1))/a; m=ang<2.2
        x=ang[m]; e=np.where(x<1,-.75+.85*x**3.2,.35*np.exp(-(x-1)*3.4)); e=np.where(x<1,np.maximum(e,-.55+.0*x),e); h[j0:j1][m]=h[j0:j1][m]*np.where(x<1,.35,1)+e*min(1,a*18)
        if i<rays: t=np.cross(c,[.3,.9,.2]); t/=np.linalg.norm(t); b=np.cross(c,t); th=np.arctan2(q[0]*t[0]+q[1]*t[1]+q[2]*t[2],q[0]*b[0]+q[1]*b[1]+q[2]*b[2]); k=int(r.integers(7,13)); s=np.exp(-np.abs(np.sin(th*k/2+np.sin(th*3+i)*.7))*6)*np.exp(-ang*.42)*(ang>1)+.5*np.exp(-ang*1.1); br[j0:j1]=np.maximum(br[j0:j1],np.where(ang<9,s,0))
    return h,br
def shade(a,h,k): gx=(np.roll(h,1,1)-np.roll(h,-1,1))/np.maximum(np.cos(LA),.15); gy=np.gradient(h,axis=0); return a*(1+np.clip((gx*.6+gy*.8)*k,-.4,.5))[...,None]
def save(n,a,g=None,q=84): im=np.clip(a,0,1); Image.fromarray((im*255+.5).astype(np.uint8)).save(f'{OUT}/{n}.webp',quality=q,method=5)
def rocky(n,st,seed,cr,rays=0,mare=None,k=2.0,cs=(.004,.16),f=2.2):
    b=fbm(f,8,seed,.55); h,br=craters(cr,*cs,seed+1,1.9,rays); x=ss(.25,.75,b); a=ramp(x,st)
    if mare: m=ss(mare[1],mare[1]+.07,fbm(1.25,5,seed+40,.45,warp(2,.35,seed+60))*(1-.35*ss(.1,-.5,X))); a=mix(a,col(mare[0])*(.85+.3*b[...,None]),m*.9); h=h*(1-.7*m)
    a=shade(a,h+fbm(14,4,seed+9)*.35,k); return a*(1+.22*np.clip(h,-1,1))[...,None]+br[...,None]*.42
def bands(n,pal,seed,turb,sw,spots=()):
    lat_=LA/(np.pi/2); w=warp(3,turb,seed,4); y=np.arcsin(np.clip(w[1]/np.linalg.norm(w,axis=0),-1,1))/(np.pi/2); pz=P*np.array([1,5.5,1])[:,None,None]; q=pz+turb*4*np.stack([fbm(5,4,seed+30+i,p=pz)-.5 for i in range(3)])*np.array([1.4,.35,1.4])[:,None,None]
    y=y+(fbm(2.2,6,seed+5,.55,q)-.5)*sw; a=ramp((y+1)/2,pal); fb=np.interp(y*40,np.arange(-60,61),ndi.gaussian_filter1d(np.random.default_rng(seed+3).normal(size=121),.8)); fb2=np.interp(y*110,np.arange(-140,141),np.random.default_rng(seed+4).normal(size=281)); a=a*(1+.085*fb+.035*fb2)[...,None]; d=fbm(6,6,seed+17,.6,q); a=a*(.86+.28*d)[...,None]
    for lo,la,rx,ry,c,st in spots:
        dx=((LO-np.radians(lo)+np.pi)%(2*np.pi)-np.pi)*np.cos(LA)/rx; dy=(LA-np.radians(la))/ry; r=np.hypot(dx,dy); th=np.arctan2(dy,dx); sp=.5+.5*np.sin(th*1.0+r*9+4*fbm(5,3,seed+50)); a=mix(a,col(c)*(.82+.3*sp)[...,None],ss(1.05,.7,r)*st); a=a*(1+.25*np.exp(-((r-1.12)/.16)**2))[...,None]
    return a
R={}
def body(f): R[f.__name__]=f; return f
@body
def mercury(): save('mercury',rocky('m',[(0,'4a443e'),(.5,'7d746a'),(1,'aaa094')],11,2600,26))
@body
def moon(): save('moon',rocky('l',[(0,'6e6a64'),(.5,'a09b93'),(1,'c9c5bc')],21,2400,22,('4d4b4a',.50)))
@body
def venus():
    q=P*np.array([1,2.6,1])[:,None,None]; w=q+1.1*np.stack([fbm(1.7,5,61+i*9,p=q)-.5 for i in range(3)]); v=fbm(2.4,7,70,.58,w); a=ramp(ss(.28,.72,v+.12*np.cos(LA*2)*np.sin(LO*1+3*np.abs(LA))),[(0,'b98e55'),(.4,'d9b679'),(.75,'ecd9a8'),(1,'f6ecc9')]); save('venus',a)
@body
def mars():
    b=fbm(1.6,7,81,.52,warp(1.8,.5,90)); h,_=craters(1500,.004,.11,83,2.0); a=ramp(ss(.28,.7,b),[(0,'4e3226'),(.32,'7d4a2f'),(.6,'b0683d'),(1,'d29662')]); can=np.exp(-((LA+.12+.05*np.sin(LO*5)+.12*(fbm(5,5,95)-.5))/.028)**2)*ss(-1.75,-1.45,LO)*ss(-.45,-.8,LO); hh=h*.8+fbm(9,6,97)*.8-can*1.2
    for lo,la,r in((-134,18,.085),(-112,1,.05),(-121,-9,.045),(-104,11,.045)): d=np.arccos(np.clip(np.sin(LA)*np.sin(np.radians(la))+np.cos(LA)*np.cos(np.radians(la))*np.cos(LO-np.radians(lo)),-1,1))/r; hh+=np.exp(-d*d*1.4)*2.2-np.exp(-(d/.16)**2)*1.1; a=mix(a,col('c98a5a'),np.exp(-d*d)*.5)
    a=shade(a,hh,1.5)*(1-.45*can)[...,None]; pol=ss(1.33,1.40,LA+.10*(fbm(6,5,99)-.5)*2)+ss(1.38,1.46,-LA+.10*(fbm(6,5,98)-.5)*2); save('mars',mix(a,col('f2ece4'),np.clip(pol,0,1)))
@body
def jupiter(): save('jupiter',bands('j',[(0,'8c7a68'),(.12,'a8957e'),(.2,'c9b79c'),(.27,'a57a55'),(.32,'d9c8a8'),(.37,'d6c3a0'),(.40,'a5683f'),(.445,'8f5433'),(.47,'e3d6bb'),(.53,'efe6d2'),(.555,'b57a4d'),(.60,'97552f'),(.635,'dccbab'),(.70,'c7ae8a'),(.76,'d8c9ad'),(.84,'a7937c'),(1,'85766a')],121,.16,.055,[(-60,-22,.26,.12,'b4512f',.95),(20,-33,.05,.03,'efe6d8',.8),(48,-33,.05,.03,'efe6d8',.8),(76,-33,.045,.03,'efe6d8',.8),(130,15,.07,.03,'6f4028',.7)]))
@body
def saturn(): save('saturn',bands('s',[(0,'8f8a74'),(.1,'a89c7c'),(.25,'c9b587'),(.38,'dcc896'),(.46,'e8d7a8'),(.54,'efe0b6'),(.62,'dcc592'),(.75,'cdb688'),(.88,'b3a988'),(.95,'8f9a94'),(1,'7a8a8c')],141,.05,.03))
@body
def uranus(): save('uranus',bands('u',[(0,'a9d6d9'),(.4,'9accd3'),(.6,'a3d3d8'),(.85,'bfe2e0'),(1,'d3ecea')],161,.03,.03))
@body
def neptune(): save('neptune',bands('n',[(0,'2c4f9c'),(.2,'3a66b8'),(.4,'4676c6'),(.55,'3f6dc0'),(.75,'365fb2'),(1,'2a4c98')],181,.12,.09,[(10,-21,.17,.08,'25407f',.9),(-80,-42,.05,.03,'e8f0fa',.7),(30,28,.10,.015,'dfeaf8',.6)]))
@body
def io():
    b=fbm(2.4,7,201,.55,warp(2,.4,205)); a=ramp(ss(.25,.75,b),[(0,'8a6a2c'),(.35,'c9a83e'),(.65,'e2cf74'),(1,'f1ead0')]); r=np.random.default_rng(7); d=r.normal(size=(90,3)); d/=np.linalg.norm(d,axis=1)[:,None]
    for i,c in enumerate(d): g=np.arccos(np.clip(np.tensordot(c.astype(np.float32),P,1),-1,1)); s=float(r.uniform(.015,.05)); a=mix(a,col('2a1d14'),ss(s,s*.6,g+.02*(fbm(9,3,210+i%4)-.5))); a=mix(a,col('b5532a' if i%5==0 else 'f3ead2'),np.exp(-((g-s*3.4)/(s*1.3))**2)*(.75 if i%5==0 else .25))
    save('io',a*(1-.35*ss(.9,1.4,np.abs(LA)))[...,None])
@body
def europa():
    b=fbm(2,6,221); a=ramp(ss(.3,.7,b),[(0,'b9a68e'),(.5,'d9d0c0'),(1,'efebe2')]); r=np.random.default_rng(9); L=np.zeros((H,W),np.float32); w=warp(2.5,.10,230)
    for i in range(110): n=r.normal(size=3); n/=np.linalg.norm(n); o=r.uniform(-.7,.7); d=np.abs(np.tensordot(n,w,1)-o); k=r.uniform(.0022,.007); m=np.exp(-(d/k)**2)*ss(-.3,.35,np.tensordot(r.normal(size=3),P,1)+.3); L=np.maximum(L,m*r.uniform(.4,1))
    save('europa',mix(a,col('7c4a31'),L*.75))
@body
def titan(): v=fbm(2,6,241); a=ramp(.5+.4*(v-.5)+.12*Y,[(0,'b9782f'),(.5,'d9983f'),(1,'e8b25c')]); save('titan',a)
@body
def enceladus():
    b=fbm(3,6,251); h,_=craters(500,.006,.05,252); a=ramp(ss(.3,.7,b),[(0,'d2dde2'),(1,'fbfdfd')]); a=shade(a,h*ss(-.2,.5,Y)+fbm(12,5,255,ridge=True)*.5,1.1)
    for i in range(4): d=np.abs(X*.9+Z*.25-(-.33+i*.2)+.05*(fbm(5,4,258+i)-.5)); a=mix(a,col('6fb3c6'),np.exp(-(d/.012)**2)*ss(-.72,-.88,Y)*.9)
    save('enceladus',a)
@body
def triton(): b=fbm(2,6,261); c=np.abs(n3(warp(6,.15,266),9,267)-.5); a=ramp(ss(.3,.7,b),[(0,'a89a92'),(.6,'cbbdb2'),(1,'ddd3c8')]); a=a*(.8+.6*np.clip(c*2.5,0,.4))[...,None]; a=mix(a,col('ead2c8'),ss(-.05,-.35,Y+.2*(fbm(4,5,268)-.5))); st=fbm(3,6,269,p=P*np.array([1,1,5])[:,None,None]); save('triton',a*(1-.35*ss(.58,.75,st)*ss(-.1,-.4,Y))[...,None])
@body
def loam():
    b=fbm(1.5,8,281,.55,warp(1.6,.6,290)); r=fbm(5,6,285,.55,ridge=True); a=ramp(ss(.28,.72,b),[(0,'5b4a34'),(.3,'8d7146'),(.55,'b59a64'),(.8,'c9b98d'),(1,'d9d0b4')]); a=shade(a,b*4+r*1.6,1.2); lk=ss(.36,.33,b); a=mix(a,col('31535a'),lk*.9); a=mix(a,col('6f7f4c'),ss(.46,.38,b)*(1-lk)*.55*ss(1.1,.6,np.abs(LA))); save('loam',mix(a,col('eeeae0'),ss(1.2,1.35,np.abs(LA)+.2*(fbm(5,4,288)-.5))))
@body
def tarn(): b=fbm(2,7,301,.55,warp(2,.5,305)); a=ramp(ss(.3,.75,b),[(0,'0f2529'),(.5,'1c3b40'),(1,'35605f')]); g=fbm(1.2,3,309); r=fbm(7,5,310,.5,ridge=True); a=mix(a,col('16181b'),ss(.60,.66,b+.2*(r-.4))); cr=np.zeros((H,W),np.float32); 
_t=R['tarn']
def tarn():
    b=fbm(2,7,301,.55,warp(2,.5,305)); a=ramp(ss(.3,.75,b),[(0,'0f2529'),(.5,'1c3b40'),(1,'3a6a68')]); r=fbm(7,5,310,.5,ridge=True); a=mix(a,col('16181b'),ss(.60,.66,b+.2*(r-.4)))
    for k in range(3): d=np.abs(np.arctan2(Z,X)-(-2.2+k*2.1)+.10*(fbm(4,5,315+k)-.5)); a=mix(a,col('cfe0dd'),np.exp(-(d/.02)**2)*np.cos(LA)**1*.75)
    save('tarn',a)
R['tarn']=tarn
@body
def rime(): b=fbm(1.8,7,321,.55,warp(2,.4,325)); r=fbm(4,6,327,.55,ridge=True); a=ramp(ss(.28,.72,b),[(0,'2f5a63'),(.35,'6f9ea6'),(.7,'b9d5da'),(1,'eef6f7')]); a=mix(a,col('1f4a58'),ss(.62,.8,r)*.7); save('rime',shade(a,b*3+r*2,1.2))
@body
def earth():
    j=json.load(open(HERE+'/../../node_modules/world-atlas/land-110m.json' if not os.path.exists(HERE+'/../../node_modules/world-atlas/land-50m.json') else HERE+'/../../node_modules/world-atlas/land-50m.json')); tr=j['transform']; arcs=[]
    for a in j['arcs']: q=np.cumsum(np.array(a,float),0); arcs.append(q*tr['scale']+tr['translate'])
    S=2; im=Image.new('L',(W*S,H*S),0); d=ImageDraw.Draw(im); pj=lambda p:[((x+180)/360*W*S,(90-y)/180*H*S) for x,y in p]
    def ring(r): return np.concatenate([arcs[i] if i>=0 else arcs[~i][::-1] for i in r])
    for g in j['objects']['land'].get('geometries',[j['objects']['land']]):
        for poly in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
            d.polygon(pj(ring(poly[0])),fill=255); [d.polygon(pj(ring(h)),fill=0) for h in poly[1:]]
    land=np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255; al=np.abs(LA)/(np.pi/2); n=fbm(3,7,341,.55); hu=fbm(2,6,345,.5); r=fbm(5,6,348,.55,ridge=True); dry=np.exp(-((np.abs(LA)-.42)/.16)**2)*.9+(hu-.5)*1.5; dry=dry+.55*np.exp(-(((LO-.35)/.55)**2+((LA-.40)/.17)**2))-.5*np.exp(-(((LO+1.05)/.3)**2+((LA+.07)/.2)**2))-.4*np.exp(-(((LO-.4)/.25)**2+(LA/.12)**2))
    veg=ramp(ss(.15,.85,1-dry),[(0,'b89c6a'),(.35,'94804c'),(.6,'5f6636'),(1,'2f4524')]); cold=ss(.62,.80,al+.08*(n-.5)); veg=mix(veg,col('6e6f55'),cold*.8); veg=mix(veg,col('eef2f4'),np.clip(ss(.74,.84,al+.12*(n-.5))+ss(-1.05,-1.12,LA)+.7*ss(.72,.85,r)*ss(.3,.55,al),0,1)); veg=shade(veg,r*2+n,1.1)
    sh=ndi.gaussian_filter(land,5,mode='wrap'); sea=mix(col('0a1e38')*np.ones((H,W,3),np.float32),col('1f5a6e'),ss(.02,.6,sh)*.8)*(.9+.2*n[...,None]); a=mix(sea,veg,ss(.35,.65,land)); a=mix(a,col('eaf1f5'),ss(1.32,1.38,LA+.1*(n-.5))*(1-land)*.95); save('earth',a)
    q=P*np.array([1,1.8,1])[:,None,None]; w=q+.75*np.stack([fbm(2.1,5,361+i*7,p=q)-.5 for i in range(3)]); c=fbm(2.6,8,370,.6,w); b=.10*np.exp(-(LA/.10)**2)+.13*np.exp(-((np.abs(LA)-.85)/.25)**2)-.10*np.exp(-((np.abs(LA)-.42)/.16)**2); k=ss(.50,.74,c+b); Image.fromarray((k*255).astype(np.uint8)).save(OUT+'/earth_c.webp',quality=82)
@body
def sky():
    # galactic glow; band along the equator of the map, rotated at runtime
    r=np.abs(LA); core=np.exp(-((LO)/.75)**2); dust=fbm(3,7,381,.58,warp(2,.5,390)); b=np.exp(-(r/(.13+.10*core))**1.35)*(.35+.95*core)*(.55+.9*fbm(2.5,6,395,.55)); lane=ss(.50,.62,dust+.22*np.exp(-(LA/.055)**2)-.03); b=b*(1-.82*lane*np.exp(-(LA/.16)**2)); a=np.stack([b*.98,b*.86,b*.74],-1)*.75; neb=np.exp(-(r/.12)**2)*ss(.62,.8,fbm(5,5,400)); a=a+neb[...,None]*np.array([.20,.05,.08]); rg=np.random.default_rng(3); N=52000; u=rg.random(N); la=rg.normal(0,.16,N)*(1+.5*(u<.3)); lo=rg.uniform(-np.pi,np.pi,N); m=rg.random(N)**7; a[((np.pi/2-la)/np.pi*H).astype(int)%H,((lo+np.pi)/(2*np.pi)*W).astype(int)%W]+=(m*.55+.03)[:,None]*np.stack([rg.uniform(.85,1,N),rg.uniform(.85,1,N),rg.uniform(.8,1,N)],-1); save('sky',np.sqrt(np.clip(a,0,1)),q=88)
def go(k):
    t=time.time(); 
    try: R[k](); return k+' ok %.0f'%(time.time()-t)
    except Exception: import traceback; return k+traceback.format_exc()
if __name__=='__main__':
    with Pool(3) as p:
        for s in p.imap_unordered(go,sys.argv[1:] or list(R)): print(s,flush=True)
