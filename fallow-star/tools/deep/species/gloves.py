"""The Gloves, a pair, each 10 units long (90 m in the air): household rubber, pale mint, flock-lined, nobody in them. The cuffs are rolled, the palms have a grip pattern, the fingers have been turned inside out and back so often that they keep the creases. A size is moulded into the cuff: SMALL."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
from PIL import ImageDraw,ImageFont
b=Beast('gloves'); X=4.6; A=lambda *p:np.array(p,float)
F_=[('f1',A(-1.02,3.05,.05),A(-1.12,4.15,-.02),A(-1.16,5.02,-.24),A(-1.17,5.72,-.58),.385),('f2',A(-.33,3.25,.10),A(-.34,4.55,.02),A(-.33,5.50,-.24),A(-.31,6.26,-.62),.395),('f3',A(.36,3.12,.07),A(.44,4.32,-.03),A(.48,5.20,-.30),A(.49,5.92,-.68),.380),('f4',A(1.00,2.80,-.02),A(1.18,3.72,-.12),A(1.27,4.42,-.36),A(1.30,5.00,-.68),.335),('f0',A(-1.02,.95,-.18),A(-1.78,1.85,-.42),A(-2.18,2.72,-.62),A(-2.36,3.42,-.86),.425)]
def solid(x,y,z,o=0.):
    """the outside skin moved in by o"""
    fl=1-.24*ss(-1.2,-3.6,y); d=ell(x,y,z,(0,1.95,0),(1.52,1.85,.72))+o; d=smin(d,ell(x,y,z,(-.75,1.05,-.22),(.85,1.15,.62))+o,.35); d=smin(d,ell(x,y,z,(.85,1.2,-.16),(.72,1.35,.55))+o,.35)
    R=np.interp(y,[-4.6,-3.9,-2.4,-1.0,.0,.9],[1.62,1.55,1.34,1.12,1.00,1.05]); d=smin(d,smax(np.sqrt((x/1.05)**2+(z/(.92*fl))**2)*.90-R*.90+o,y-1.0,.3),.40)
    for n,p,q,r,t,w in F_:
        g=rc(x,y,z,p,q,w*1.05,w); g=smin(g,rc(x,y,z,q,r,w,w*.95),.05); g=smin(g,rc(x,y,z,r,t,w*.95,w*1.02),.05)
        for c,a in((q,.035),(r,.030)): l=np.sqrt((x-c[0])**2+(y-c[1])**2+(z-c[2])**2); g=g+a*np.exp(-((l-.0)/.34)**2)*np.cos(l*0+(y-c[1])*24)*.5 # creases at the joints
        d=smin(d,g+o,.16)
    return d
def f(x,y,z):
    cr=ss(.6,-1.6,y); d=solid(x,y,z); d=d+cr*(.085*noise(x,y*.55,z,.9,3)+.040*noise(x,y,z,2.1,5))+.012*noise(x,y,z,3.2,7)*(1-cr); th=np.arctan2(z,x); wr=np.exp(-((y-.25)/.55)**2); d=d+.040*wr*np.cos(y*15+1.4*np.sin(th*2+.6)); i=solid(x,y,z,.13)+cr*(.085*noise(x,y*.55,z,.9,3)+.040*noise(x,y,z,2.1,5)); d=smax(d,-smax(i,y-2.7,.1),.03); d=smax(d,-4.35-y,.02)
    R=1.60; t=np.sqrt((np.sqrt((x/1.05)**2+(z/.70)**2)-R*.985+.09*np.sin(th*3+1))**2*.80+(y+4.32+.10*np.sin(th*2+2))**2)-.125; return smin(d,t,.05) # the rolled hem
W0=F_[4][1]
b.bone('root',(0,0,0),(0,1,0)); b.bone('hand_R',(X,.1,0),(X,2.2,0),'root'); b.chain('cuff_R',[(X,.1,0),(X,-1.4,0),(X,-2.9,0),(X,-4.4,0)],'hand_R')
for n,p,q,r,t,w in F_: b.chain(n+'_R',[p+[X,0,0]-(q-p)*.18,q+[X,0,0],r+[X,0,0],t+[X,0,0]],'hand_R')
ew=env(b,{'f0_R':.62,'f1_R':.46,'f2_R':.46,'f3_R':.46,'f4_R':.42,'hand_R':1.35,'cuff_R':1.7},4.)
def w(v):
    o=ew(v); y=v[:,1]; k=ss(.6,-.4,y); th=(v[:,0]-X<-.95)&(y<3.6)
    for i in range(1,5): # the palm belongs to the hand
        a=f'f{i}_R_00'; s=ss(2.75,3.35,y)*(~th); m=o[a]*(1-s); o[a]=o[a]*s; o['hand_R']=o['hand_R']+m
        for j in(1,2): c=f'f{i}_R_{j:02d}'; s2=ss(3.4,4.0,y)*(~((v[:,0]-X<-1.6)&(y<4.0))); m=o[c]*(1-s2); o[c]=o[c]*s2; o['hand_R']=o['hand_R']+m
    for j in range(3): c=f'f0_R_{j:02d}'; s=np.where(v[:,0]-X>-.55,0,1.)*ss(.2,.9,y); m=o[c]*(1-s); o[c]=o[c]*s; o['hand_R']=o['hand_R']+m
    for j in range(3): c=f'cuff_R_{j:02d}'; m=o[c]*(1-k); o[c]=o[c]*k; o['hand_R']=o['hand_R']+m
    m=o['hand_R']*k*ss(-.2,-1.2,y); o['hand_R']=o['hand_R']-m; o['cuff_R_00']=o['cuff_R_00']+m; return o
b.sculpt('rubber',lambda x,y,z:f(x-X,y,z),(X-2.95,-4.65,-1.85),(X+2.0,6.85,1.85),.050,44000,False,w=w,dens=1.)
n0=0; bones=list(b.bones)
for n,a,c,p in bones:
    if '_R' in n: b.bone(b.other(n),a*[-1,1,1],c*[-1,1,1],b.other(p) if p else None)
b.mirror(0)
def word(t,w_,h_): I=Image.new('L',(w_,h_)); d=ImageDraw.Draw(I); fn=None
word=None
def stamp(t,W_=1024,H_=256):
    I=Image.new('L',(W_,H_)); d=ImageDraw.Draw(I); fs=200; ft=None
    for p in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(p): ft=ImageFont.truetype(p,fs); break
    ft=ft or ImageFont.load_default(size=fs); q=d.textbbox((0,0),t,font=ft); d.text(((W_-q[2]+q[0])/2-q[0],(H_-q[3]+q[1])/2-q[1]),t,255,font=ft); return ndi.gaussian_filter(np.asarray(I,F)/255,2.5)
SM=stamp('SMALL')
def paint(T):
    x=T.x; m=np.where(x>0,1.,-1.); X_=np.abs(x)-X; y,z=T.y,T.z; P=np.stack([X_,y,z],1); nz=T.n[:,2]; big=fbm(P,.45,3); med=fbm(P,1.5,5); fine=fbm(P,6,7,4); mic=fbm(P,19,9,2); r=np.hypot(X_/1.05,z/.92); inner=(solid(X_.astype(F),y,z)<-.055)&(y<2.8); inner&=(T.n[:,0]*np.sign(x)*X_+T.n[:,2]*z)<0
    c=mix(np.broadcast_to(hx('7fbfae'),(len(P),3)),hx('a3d3c0'),np.clip(.5+.8*big+.25*med,0,1)); c=lay(c,'5f9d92',ss(.1,-.6,med)*.55); c=lay(c,'c9dfce',ss(.86,1.,np.abs(nz))*0+ss(.45,.8,ridged(P,.9,11,4))*.35); c=lay(c,'d8b98a',ss(.15,.6,fbm(P,.7,13)+.3*fine)*.45) # years of soap
    c=lay(c,'8a6a4c',ss(-2.2,-4.4,y)*ss(-.1,.5,med+.3*fine)*.5)
    tips=ss(4.2,5.8,y)+ss(2.4,3.3,y)*(X_<-1.6); c=lay(c,'4f857b',np.clip(tips,0,1)*.35*ss(-.4,.3,med)); h=.020*med*.3+.010*fine+.0024*mic; ro=.42+.12*fine+.10*med
    grip=ss(-.15,-.55,nz)*ss(-.1,.6,y); u=(X_+y)*2.35; v=(X_-y)*2.35; du=np.abs((u%1)-.5)*2; dv=np.abs((v%1)-.5)*2; dia=ss(.94,.78,np.maximum(du,dv)); h=h+grip*dia*.050; c=lay(c,'6aa79a',grip*(1-dia)*.55); c=lay(c,'b9dccb',grip*dia*ss(-.2,.6,med+fine*.5)*.35); ro=ro+grip*dia*.12
    a=np.arctan2(X_*np.sign(x)*0+X_,z); U=(a/1.05*.5+.5)*1023; V=(1-((y+2.95)/1.05+.5))*255; ok=(U>=0)&(U<1023)&(V>=0)&(V<255)&(z>0); t=np.zeros(len(P),F); t[ok]=SM[V[ok].astype(int),np.where(x[ok]>0,U[ok],1023-U[ok]).astype(int)]; h=h+t*.060; c=lay(c,'9fd0bf',t*.5)
    ptch=np.maximum(ss(.62,.54,np.hypot(X_+1.0,(y-1.5)))*(nz>.2)*(x>0),0); edge=ptch*ss(.44,.54,np.hypot(X_+1.0,(y-1.5))); c=lay(c,'33383a',ptch*.92); c=lay(c,'c65a3c',edge*.85); h=h+ptch*.035; ro=ro+ptch*.2 # a bicycle patch
    dr=ss(.55,.85,ridged(np.stack([X_*2.2,y*.30,z*2.2],1),1.,17,4)); c=lay(c,'e8efe2',dr*.22*ss(-.5,.8,-nz)); ro=ro-dr*.10
    flk=fbm(P,24,21,3); ic=mix(np.broadcast_to(hx('d9cdb0'),c.shape),hx('efe6cf'),np.clip(.5+flk,0,1)); ic=lay(ic,'9a8466',ss(-1.,-3.8,y)*.4+ss(.1,.6,med)*.3); c[inner]=ic[inner]; h=np.where(inner,.018*flk,h); ro=np.where(inner,.95,ro); tr=np.where(inner,.12,.34+.10*ss(.2,-.4,med)); return c,h,np.clip(ro,.18,1),None,tr
run(b,paint,[((13,17,9),(0,.8,0),40),((4.6,-13,2.5),(4.2,0,0),46),((1.5,8.5,-9.5),(4.4,1.8,0),44),((8.2,-3.4,7.5),(4.6,-1.4,0),42)],ao=1.6,angle=60,size=2048,light=dict(sky=(.62,.58,.50),sky_e=.9))
