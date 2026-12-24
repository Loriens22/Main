"""Wallpaper, 10 m by 6: hangs flat in a room that is papered and is one length more than there should be. The front is a damask pattern to the inch, in which eight of the medallions can open; the back is paste-pale, with rows of small wet feet and a long comb of a mouth down the middle. Peels from the top."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('wallpaper'); A=lambda *p:np.array(p,float); HL,HW=5.0,2.9; NS=9; ys=np.linspace(HL,-HL,NS+1) # head end is +y; +z is the papered side
b.bone('root',(0,.2,0),(0,.8,0)); b.chain('fore',[(0,.0,0),(0,1.7,0),(0,3.4,0),(0,5.0,0)],'root'); b.chain('hind',[(0,.0,0),(0,-1.7,0),(0,-3.4,0),(0,-5.0,0)],'root'); RW=[(4.2,'fore_02'),(2.55,'fore_01'),(.85,'fore_00'),(-.85,'hind_00'),(-2.55,'hind_01'),(-4.2,'hind_02')]
for i,(y,p) in enumerate(RW): b.chain(f'rib{i}_#',[(.55,y,0),(1.35,y,0),(2.15,y,0),(2.95,y,0)],p,True)
def w(v):
    y,a=v[:,1],np.abs(v[:,0]); q=np.clip((4.2+.85-y)/1.7-.5,0,4.9999); i=np.floor(q).astype(int); f=q-i; f=f*f*(3-2*f); u=np.clip((a-.55)/.8,0,2.9999); k=np.floor(u).astype(int); g=u-k; core=ss(.75,.35,a); o={}; sg=np.where(v[:,0]>=0,'R','L')
    for r in range(6):
        wr=(i==r)*(1-f)+(i==r-1)*f
        if not wr.any(): continue
        o[RW[r][1]]=o.get(RW[r][1],0)+wr*core
        for s in 'RL':
            m=(sg==s)
            for j in range(3): h=(k==j)*(1-.5*ss(.5,1.,g)*(j<2)-.5*ss(.5,0.,g)*(j>0))+(k==j-1)*.5*ss(.5,1.,g)+(k==j+1)*.5*ss(.5,0.,g); o[f'rib{r}_{s}_{j:02d}']=wr*(1-core)*m*h
    return o
rg=np.random.default_rng(3); nv,nu=121,75; v=np.linspace(0,1,nv)[:,None]; u=np.linspace(-1,1,nu)[None]
ed=lambda q,s:.10*np.sin(q*17+s)+.06*np.sin(q*41+s*2)+.045*np.sin(q*97+s*3)+.03*np.sin(q*203+s)
xs=u*(HW+(np.abs(u)**6)*(ed(v*5,1.3)*(u>0)+ed(v*5,4.1)*(u<0))); yy=HL-2*HL*v; yy=yy+(1-v)**14*(ed(u*3,2.)*1.6-.25*np.abs(u)**8)+v**14*(ed(u*3,5.)*2.4-.5*np.exp(-((u-.45)/.10)**2)+.35*np.exp(-((u+.2)/.14)**2)); zz=.018*np.sin(xs*2.6+yy*.8)+.014*np.sin(yy*3.7+xs*1.1)+.05*np.abs(u)**10*np.sin(yy*2.3)+.05*(1-v)**16; b.sheet('paper',np.stack(np.broadcast_arrays(xs,yy,zz),-1),.045*(1-.6*np.abs(u)**8)*(1-.5*(np.abs(2*v-1))**12),w,1.35,np.stack(np.broadcast_arrays(u*.5+.5,v),-1))
# eyes where medallions are: turned away they are just more paper
EY=[(-1.55,3.55),(1.62,3.05),(-.45,2.15),(1.05,.95),(-1.75,.55),(.35,-.95),(-1.05,-2.05),(1.65,-2.6)]
for i,(x,y) in enumerate(EY):
    b.bone(f'eye{i}',(x,y,-.05),(x,y,.2),None or ('fore_01' if y>1.7 else 'fore_00' if y>0 else 'hind_00' if y>-1.7 else 'hind_01')); 
    b.ball('eye',(x,y,-.045),.150,24,16,f'eye{i}',ax=(0,0,1),dens=2.0,sq=(1.25,1,.62)); t=np.linspace(0,2*pi,26); b.tube('lid',np.stack([x+.205*np.cos(t),y+.165*np.sin(t),.030+.0*t],1),.026,7,w,.9)
# paste feet
for i in range(520):
    q=i*.61803; x=(q%1*2-1)*2.72; y=(i/520*2-1)*4.75
    if abs(x)<.42: continue
    l=.085*(1+.5*math.sin(i*2.3)); b.tube('foot',[A(x,y,-.012),A(x+.01,y,-.03-l*.5),A(x+.02*math.sin(i),y+.02,-.03-l),A(x+.02*math.sin(i),y+.02,-.045-l)],np.array([.030,.018,.020,.034]),6,w,.5)
# the mouth: two combs that lie across each other
for i in range(74):
    y=3.9-.105*i; l=.30*(.45+.55*math.sin((i+.5)/74*pi)); 
    for s in(-1,1): b.spike('tooth',A(s*.17,y+.05*(s>0),-.03),A(-s*(l-.17),y+.05*(s>0)-.05,-.075-.02*(i%2)),.026,A(0,0,-.075),5,5,w,.85,.8)
t=np.linspace(0,1,60); 
for s in(-1,1): b.tube('gum',np.stack([s*(.18+.02*np.sin(t*50)),4.05-8.0*t,-.082+0*t],1),.050*np.sin(np.clip(t*.96+.02,0,1)*pi)**.35,8,w,.8)
DM=np.asarray(Image.open(TEX+'/damask_a.webp').convert('RGB'),F)/255
def samp(I,u,v): h,w_=I.shape[:2]; x=(u%1)*w_; y=((-v)%1)*h; x0=np.floor(x).astype(int); y0=np.floor(y).astype(int); fx,fy=(x-x0)[:,None],(y-y0)[:,None]; g=lambda a,c:I[a%h,c%w_]; return (g(y0,x0)*(1-fx)+g(y0,x0+1)*fx)*(1-fy)+(g(y0+1,x0)*(1-fx)+g(y0+1,x0+1)*fx)*fy
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.7,3); med=fbm(P,3,5); fine=fbm(P,14,7,4); fr=ss(-.2,.2,T.n[:,2]); d=samp(DM,(P[:,0]+.013*med)/11,(P[:,1]+.013*med)/11).astype(F); lum=d.mean(1); c=lay(d,'2a2414',ss(.1,.7,fbm(P*A(1,.35,1).astype(F),1.6,21)+.3*fine)*.45); edge=np.maximum(ss(.94,1.,np.abs(s*2-1)),np.maximum(ss(.985,1.,t),ss(.015,0,t))); c=lay(c,'cfc4a4',edge*.75)
    bk=mix(np.broadcast_to(hx('b7a48c'),c.shape),hx('dccfb8'),np.clip(.5+med,0,1)); bk=lay(bk,'9a5f58',ss(1.1,.2,np.abs(P[:,0]))*.6); vn=ss(.08,.0,np.abs(fbm(P,1.5,25))); bk=lay(bk,'7a5a6a',vn*.5); bk=lay(bk,'8a7a5a',ss(.2,.7,fbm(P,2.2,27)+.3*fine)*.4); c=bk+(c-bk)*fr[:,None]; bl=np.zeros(len(P),F)
    for (x,y) in EY: r=np.hypot((P[:,0]-x)/1.25,P[:,1]-y); bl=np.maximum(bl,np.exp(-(r/.26)**2))
    h=(.010*ss(.35,.65,lum/ max(float(np.percentile(lum,95)),.05))*fr+.0025*fine+.010*vn*(1-fr)+.004*ridged(P,6,29,3)*(1-fr)); ro=.62*fr+.26*(1-fr)+.05*med; tr=.35*(1-.3*fr); f=T.is_('foot'); c[f]=mix(np.broadcast_to(hx('c9a898'),c.shape),hx('f0dccb'),s)[f]; ro=np.where(f,.12,ro); tr=np.where(f,.8,tr); g=T.is_('gum'); c[g]=hx('7a2a2a')*(.8+.4*np.clip(.5+med,0,1))[g][:,None]; ro=np.where(g,.12,ro); k=T.is_('tooth'); c[k]=mix(np.broadcast_to(hx('8a6a4a'),c.shape),hx('efe6d0'),ss(.05,.6,s))[k]; ro=np.where(k,.2,ro); l=T.is_('lid'); c[l]=lay(d*.75,'6a4a34',.25+0*s)[l]
    e=T.is_('eye'); rr=s; ang=t*2*pi; ir=mix(np.broadcast_to(hx('b98a3a'),c.shape),hx('4a5a2a'),ss(.12,.30,rr)); ir=lay(ir,'efe2c0',ss(.30,.36,rr)); ir=lay(ir,'a83a2a',ss(.36,.5,rr)*np.exp(-(np.sin(ang*7+rr*20)/.25)**2)*.6); slit=np.hypot(rr*np.cos(ang)*4,rr*np.sin(ang)); ir=lay(ir,'050404',ss(.20,.17,slit)); ir=ir+(d-ir)*ss(.53,.58,rr)[:,None]; c[e]=ir[e]; ro=np.where(e,np.where(rr<.55,.06,.62),ro); h=np.where(e,0,h); return c,h,ro,None,tr
run(b,paint,[((5.5,3.5,11.5),(0,0,0),40),((-4,3.5,-9.),(0,.3,0),42),((-1.0,4.9,1.7),(-.7,2.9,0),46),((.6,1.0,-2.0),(0,2.2,0),46)],ao=.35,light=dict(sky=(.17,.15,.12),sky_e=1.6))
