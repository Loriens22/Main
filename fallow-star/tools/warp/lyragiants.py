"""The giants of Lyravia: white lace trees, cap towers, weeping trees, comb spines, roots, red ribs, floating islands. Each in three grades (0 near, 1 middle, 2 far) and a plain body to bump into (c).
Corner colours: hollow light, how much it sways, how much light comes through or out. lyragiants.py [look [names]]"""
import sys,os,math; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../deep')); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
ARG=[a for a in sys.argv[1:]]; 
from beast import *
from beast import unit
kit.reset(); pi=math.pi; A2=lambda a:np.array([math.cos(a),math.sin(a),0.]); Zu=np.array([0,0,1.]); lerp=lambda a,b,t:a+(b-a)*t
MATS=['LYBARK','LYSTALK','LYCAP','LYLACE','LYROCK','LYGEM']
class Kit:
    def __init__(s): s.P=[]
    def grid(s,mat,P,uv,sway=0.,glow=0.,N=None,flip=False,wrap=False,soft=None):
        """P (rows, cols, 3), uv (rows, cols, 2)"""
        P=np.asarray(P,float); a,b=P.shape[:2]; q=np.arange(a*b).reshape(a,b); t=np.concatenate([np.stack([q[:-1,:-1],q[:-1,1:],q[1:,1:]],-1).reshape(-1,3),np.stack([q[:-1,:-1],q[1:,1:],q[1:,:-1]],-1).reshape(-1,3)]); du=np.gradient(P,axis=1)
        if wrap: du[:,0]=du[:,-1]=(P[:,1]-P[:,-2])*.5
        n=unit(np.cross(du,np.gradient(P,axis=0))+1e-12) if N is None else N
        if flip: n=-n; t=t[:,::-1]
        if soft is not None: c,k=soft; o=unit(P-c); s_=np.sign(np.sum(n*o,-1,keepdims=True)); s_[s_==0]=1; n=unit(n*s_*(1-k)+o*k)
        Q=P.reshape(-1,3); ar=np.linalg.norm(np.cross(Q[t[:,1]]-Q[t[:,0]],Q[t[:,2]]-Q[t[:,0]]),axis=1); s.P.append((mat,Q,t[ar>1e-7],n.reshape(-1,3),np.broadcast_to(uv,(a,b,2)).reshape(-1,2),np.broadcast_to(sway,(a,b)).ravel(),np.broadcast_to(glow,(a,b)).ravel()))
    def tube(s,mat,C,rf,nth,tile=3.2,sway=0.,glow=0.,up=(0,1,0),cap=False,vo=0.):
        """C (n,3) the middle line; rf(i,theta)-> radius"""
        C=np.asarray(C,float); n=len(C); T=unit(np.gradient(C,axis=0)); r_=[]; e=np.array(up,float); 
        for i in range(n): e=unit(e-T[i]*np.dot(e,T[i])); r_.append(e)
        E=np.array(r_); B_=np.cross(T,E); th=np.linspace(0,2*pi,nth+1); R=np.stack([np.broadcast_to(rf(i,th),nth+1) for i in range(n)]); P=C[:,None]+R[...,None]*(E[:,None]*np.cos(th)[None,:,None]+B_[:,None]*np.sin(th)[None,:,None]); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); k=max(1,round(2*pi*float(np.mean(R[len(R)//3]))/tile)); uv=np.stack([np.broadcast_to(th/2/pi*k,(n,nth+1)),np.broadcast_to((L/tile+vo)[:,None],(n,nth+1))],-1); s.grid(mat,P,uv,sway if np.ndim(sway)<2 else sway,glow,wrap=True)
    def mesh(s,name,off,keep=None):
        me=bpy.data.meshes.new(name); mats=[m for m in MATS if any(p[0]==m for p in s.P)]; v=[];f=[];n=[];uv=[];sw=[];gl=[];mi=[]; o=0
        for m,Q,t,N,U,a,b in s.P: v.append(Q); f.append(t+o); n.append(N); uv.append(U); sw.append(a); gl.append(b); mi.append(np.full(len(t),mats.index(m))); o+=len(Q)
        v,f,n,uv,sw,gl,mi=[np.concatenate(x) for x in(v,f,n,uv,sw,gl,mi)]; me.from_pydata(v.tolist(),[],f.tolist()); me.update(); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); me.polygons.foreach_set('material_index',mi.astype(np.int32)); li=f.ravel(); u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',uv[li].astype(F).ravel()); me.normals_split_custom_set_from_vertices(n.tolist())
        for m in mats: me.materials.append(bpy.data.materials.get(m) or mk(m))
        ob=bpy.data.objects.new(name,me); ob.location=off; bpy.context.scene.collection.objects.link(ob); return ob,sw[li],gl[li],len(f)
def mk(m):
    t=bpy.data.materials.new(m); t.use_nodes=True; nt=t.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); L=nt.links; f={'LYBARK':'lybark','LYSTALK':'lystalk','LYCAP':'lycap','LYLACE':'card_lylace','LYROCK':'g_ly_rock','LYGEM':''}[m]
    if not f: b.inputs['Base Color'].default_value=(.1,.7,.7,1); return t
    i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'{TEX}/{f}_a.webp'); L.new(i.outputs[0],b.inputs['Base Color'])
    if m=='LYLACE': th=nt.nodes.new('ShaderNodeMath'); th.operation='GREATER_THAN'; th.inputs[1].default_value=.42; L.new(i.outputs[1],th.inputs[0]); L.new(th.outputs[0],b.inputs['Alpha']); b.inputs['Transmission Weight'].default_value=0
    if m=='LYROCK': mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); mp.inputs['Scale'].default_value=(.06,.12,.12); L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],i.inputs[0])
    b.inputs['Roughness'].default_value=.8; return t
CU=lambda k,u,v:np.stack([(k+.012+np.clip(u,0,1)*.976)/4,1-np.clip(v,0,1)],-1)
def plate(K,p,d,down,L,Wd,card,q,curl=.5,cup=.18,soft=None,sway=(.2,1.),glow=.5,v0=0.,tw=0.,tilt=0.):
    """a sheet of lace fixed at p, going along d and bending towards `down`"""
    nr,nc=q; d=unit(np.asarray(d,float)); dn=np.asarray(down,float); dn=unit(dn-d*np.dot(dn,d)+1e-9); sd=np.cross(d,dn); t=np.linspace(0,1,nr)[:,None]; x=np.linspace(-1,1,nc)[None]; c=max(abs(curl),1e-3); C=np.asarray(p,float)+L*(d*np.sin(t*c)/c+dn*(1-np.cos(t*c))/c); nn=unit(-dn*np.cos(t*c)+d*np.sin(t*c)); S_=sd*np.cos(tilt)+0; P=C[:,None]+(S_*Wd*.5)*x[...,None]*(1+.0*t[...,None])-nn[:,None]*(cup*Wd*x*x)[...,None]+nn[:,None]*(tw*Wd*x*t)[...,None]
    uv=CU(card,(x+1)/2+0*t,v0+(1-v0)*t+0*x); K.grid('LYLACE',P,uv,sway[0]+(sway[1]-sway[0])*(t*t+0*x),glow+0*t*x,soft=soft,flip=True)
def dome(K,c,R,hh,card,fr,q,rg,rings,nf,fl,soft,droop=.55,open_=.0,glow=.5):
    """a head of overlapping plates with a fringe. c: middle of its base"""
    g={0:((5,4),(4,3)),1:((3,3),(3,2)),2:((2,2),(2,2))}[q]; c=np.asarray(c,float); sf=(c-[0,0,hh*.35],soft)
    for j,(a0,n) in enumerate(rings): # a0: angle from the crown's top
        ph=rg.uniform(0,6.28)
        for i in range(n):
            a=ph+i*2*pi/n+rg.normal(0,.10); b=a0*(1+rg.normal(0,.05)); o=A2(a); sb,cb=math.sin(b),math.cos(b); p=c+o*R*sb*.94+Zu*hh*cb*(1+rg.normal(0,.03)); d=unit(o*R*cb+Zu*(-hh*sb)); d=unit(d+Zu*rg.uniform(-.06,.08)); L=(.62 if q<2 else .85)*R*rg.uniform(.85,1.12)*(1. if j else .92); W=2*pi*R*max(sb,.34)/n*(1.75 if q<2 else 1.9); plate(K,p-d*L*.22,d,-Zu,L,W,card,g[0],droop*rg.uniform(.7,1.3)*(1.25 if j==len(rings)-1 else .8),.14,sf,(.08,.55),glow,0.,rg.normal(0,.10))
    ph=rg.uniform(0,6.28)
    for k,(rr,l) in enumerate(((.97,1.),(.74,.86)) if q<2 else ((.95,1.),)):
        n=nf if k==0 else max(4,nf*2//3)
        for i in range(n):
            a=ph+k*.5+i*2*pi/n+rg.normal(0,.08); o=A2(a); p=c+o*R*rr*rg.uniform(.93,1.05)+Zu*hh*(.22 if k==0 else .34); L=fl*l*rg.uniform(.65,1.25); W=2*pi*R*rr/n*1.5; plate(K,p,unit(o*.30-Zu),o*-1.+Zu*.0,L,W,fr,g[1],rg.uniform(.05,.35),.10,sf,(.25,1.),glow,.0,rg.normal(0,.12))
def fl_(th,n,ph,k): return np.abs(np.cos(th*n/2+ph))**k
def bough(K,mat,a,b,c_,r0,r1,q,sw=0.,seg=None):
    n=(seg or {0:9,1:4,2:2}[q]); t=np.linspace(0,1,n)[:,None]; a,b,c_=map(lambda x:np.asarray(x,float),(a,b,c_)); C=(1-t)**2*a+2*t*(1-t)*c_+t*t*b; K.tube(mat,C,lambda i,th:(r0+(r1-r0)*t[i,0])*(1+(.07*np.cos(th*3+i) if q==0 else 0)),{0:9,1:5,2:3}[q],sway=(t*sw)*np.ones(1),up=(.3,1,.2)); return C
def pale(K,q,seed,H,Rc,lean,nl):
    """Palewood: a white umbrella on a dark ribbed trunk"""
    r=np.random.default_rng(seed); hc=.60*H; rb=.062*H; lv=np.array([lean*math.cos(seed),lean*math.sin(seed),0]); ph,nb=r.uniform(0,6),6+seed%3; n={0:26,1:7,2:3}[q]; z=np.linspace(0,1,n)**1.35*(hc*1.02); z[0]=-1.2; t=z/hc; C=np.stack([lv[0]*t*t+.25*np.sin(t*4+seed),lv[1]*t*t+.25*np.cos(t*3+seed)-.25,z],1)
    def rf(i,th): h=max(z[i],0); base=rb*(1-.52*min(1,h/hc)**.8)+rb*.35*max(0,(h/hc-.8)/.2)**2; f=1+1.55*math.exp(-h/(.052*H))*fl_(th,nb,ph,3)+.30*math.exp(-h/(.16*H))*fl_(th,nb,ph,2); return base*(f+(.085*np.abs(np.sin(th*5.5+t[i]*2.2+ph))+.04*np.sin(th*13+t[i]*5) if q==0 else 0.))
    K.tube('LYBARK',C,rf,{0:44,1:10,2:4}[q]); top=C[-1]; L=[(np.array([top[0],top[1],hc+.02*H]),Rc*.70,(H-hc)*.98)]
    for i in range(nl): a=i*2*pi/nl+r.normal(0,.25)+seed; k=r.uniform(.42,.60); L.append((np.array([top[0],top[1],hc-.015*H+r.uniform(-.07,.10)*H])+A2(a)*Rc*r.uniform(.50,.70),Rc*k*.92,(H-hc)*r.uniform(.42,.68)))
    for i,(c,R,h) in enumerate(L):
        rr=np.random.default_rng(seed*31+i); m=i==0
        if q==0: rg_=((.18,5),(.62,9 if m else 7),(1.10,14 if m else 9)); nf,fl=(18 if m else 12),R*.62
        elif q==1: rg_=((.30,4),(1.0,7 if m else 5)); nf,fl=(8 if m else 6),R*.66
        else: rg_=((.55,4 if m else 3),); nf,fl=(5 if m else 4),R*.75
        dome(K,c,R,h,0,1,q,rr,rg_,nf,fl,.72)
        if i and q<2: a=C[int(n*.72)]; bough(K,'LYBARK',a+Zu*r.uniform(-.02,.10)*H,c+Zu*h*.45,(a+c)/2+Zu*(.02*H)+unit((c-a)*[1,1,0])*Rc*.10,rb*.34,rb*.09,q,.15)
def capstalk(K,q,seed,H,Rc,braid,nbk):
    """Capstalk: a ribbed tower under a wide flat cap"""
    r=np.random.default_rng(seed); ph=r.uniform(0,6); rb=.070*H+1.; n={0:34,1:9,2:4}[q]; z=np.linspace(0,1,n)**1.12*H*.93; z[0]=-2; t=z/(H*.93); lv=A2(r.uniform(0,6))*H*.07; C=lv*np.sin(t*2.2)[:,None]+np.stack([0*z,0*z,z],1); led=np.random.default_rng(seed+5).uniform(-1,1,40)
    def rad(h): u=np.clip(h/(H*.93),0,1); s=np.floor(u*13)/13 if q==0 else u; return rb*(1-.42*np.sin(np.clip(u*1.25,0,1)*pi*.5)+.95*np.clip((s-.80)/.20,0,1)**1.6)*(1+(.055*led[np.int64(np.clip(u*13,0,39))] if q==0 else 0))
    if braid:
        for k in range(3):
            a=ph+k*2*pi/3; w=rb*1.05*np.sin(np.clip((t-.10)/.72,0,1)*pi)**.8; D=C+np.stack([np.cos(a+t*3.4)*(w+rb*.38),np.sin(a+t*3.4)*(w+rb*.38),0*t],1); K.tube('LYSTALK',D,lambda i,th:rad(z[i])*(.62-.10*math.sin(t[i]*pi))*(1+(.10*fl_(th,7,k,1.2)+.05*np.cos(th*3+t[i]*9) if q==0 else 0)+.9*math.exp(-max(z[i],0)/(.05*H))*fl_(th,3,k,2)),{0:22,1:7,2:3}[q],4.2)
    else: K.tube('LYSTALK',C,lambda i,th:rad(z[i])*(.90+(.38*fl_(th,9,ph+.5*math.sin(t[i]*5),.55)+.09*fl_(th,23,ph,1.)+.07*np.cos(th*4+t[i]*7)+.10*(((t[i]*13+.35*np.sin(th*2+ph))%1)**2) if q==0 else .24)+1.1*math.exp(-max(z[i],0)/(.045*H))*fl_(th,7,ph,2.4)),{0:72,1:13,2:5}[q],4.2)
    def hat(c,R,th_,ns,sd,up=Zu,arc=None):
        """a cap: under side, rim and top in one skin, its edge in lobes"""
        rr=np.random.default_rng(sd); a=np.linspace(0,2*pi,ns+1); k1,k2=rr.uniform(0,6,2); lob=1+.10*np.sin(a*3+k1)+.07*np.sin(a*5+k2)+(.035*np.sin(a*11+k1) if q==0 else 0); pr=[(.16,-1.0),(.45,-.72),(.80,-.44),(.97,-.30),(1.0,-.02),(.95,.26),(.72,.52),(.38,.72),(.0,.78)] if q==0 else [(.16,-1.),(.96,-.34),(.97,.22),(.45,.66),(0,.78)] if q==1 else [(.16,-1.),(.98,-.1),(0,.78)]
        P=np.stack([np.stack([c[0]+np.cos(a)*x*R*(1+(lob-1)*min(1,x*1.2)),c[1]+np.sin(a)*x*R*(1+(lob-1)*min(1,x*1.2)),c[2]+y*th_*(1+.0*a)+(.10*th_*np.sin(a*4+k2)*x if q<2 else 0)],-1) for x,y in pr]); uv=np.stack([P[...,0]/5.,P[...,1]/5.+P[...,2]/5.*.6],-1); m=2 if q==2 else 3 if q==1 else 5
        lo=slice(0,m); hi=slice(m-1,None); K.grid('LYSTALK',P[lo],np.stack([np.broadcast_to(a/2/pi*round(R*1.2),P[lo].shape[:2]),np.linspace(0,R/4.2,P[lo].shape[0])[:,None]*np.ones(ns+1)],-1),0,.0,wrap=True); K.grid('LYCAP',P[hi],uv[hi],0,.12,wrap=True)
        nf={0:max(9,int(R*2.1)),1:max(5,int(R*.8)),2:4 if R>6 else 0}[q]
        for i in range(nf): b=i*2*pi/nf+rr.normal(0,.08); o=A2(b); e=1+(np.interp(b%(2*pi),a,lob)-1); p=c+o*R*e*.955+Zu*(-.22*th_); plate(K,p,unit(o*.10-Zu),-o,rr.uniform(.22,.52)*min(R,14)+1.2,2*pi*R/nf*1.35,3,{0:(4,3),1:(2,2),2:(2,2)}[q],.12,.06,(c+Zu*2,.45),(.1,1.),.7,0.,rr.normal(0,.1))
    ns={0:44,1:14,2:6}[q]; T=C[-1]+Zu*.03*H; hat(T,Rc,.085*H+.6,ns,seed+1)
    if q<2: hat(T+A2(ph)*Rc*.22+Zu*(.075*H),Rc*.66,.05*H,ns*3//4,seed+2); hat(T+A2(ph+2.2)*Rc*.42-Zu*(.075*H),Rc*.62,.045*H,ns*3//4,seed+3)
    for i in range(nbk if q<2 else 0): # shelves on the stem
        h=H*r.uniform(.30,.74); a=ph+i*2.4+r.normal(0,.3); j=int(np.argmin(np.abs(z-h))); R=r.uniform(.045,.085)*H; hat(C[j]*[1,1,0]+Zu*h+A2(a)*(rad(h)*1.0+R*.42),R,R*.34,{0:20,1:8}[q],seed+10+i)
    for i in range({0:16,1:5,2:0}[q]): # veils from the ledges of the stem
        h=H*r.uniform(.12,.80); a=r.uniform(0,6.28); j=int(np.argmin(np.abs(z-h))); g=rad(h); plate(K,C[j]*[1,1,0]+Zu*h+A2(a)*g*(1.10 if not braid else 1.2),unit(A2(a)*.22-Zu),-A2(a),H*r.uniform(.05,.12),g*r.uniform(.7,1.3),1 if i%3==0 else 3,{0:(4,3),1:(2,2)}[q],.25,.12,(C[j]*[1,1,0]+Zu*h,.6),(.05,.8),.7)
    if q==0: # what has settled on the top
        for i in range(5): a=r.uniform(0,6.28); c=T+A2(a)*Rc*r.uniform(.1,.7)+Zu*.075*H; dome(K,c,r.uniform(1.1,2.2),r.uniform(1.2,2.4),2,2,1,r,((.5,4),),5,2.,.7)
def weep(K,q,seed,H,nh):
    """Weeping Lantern: cyan veils hanging from a few knuckled boughs"""
    r=np.random.default_rng(seed); ph=r.uniform(0,6)
    for i in range(5 if q==0 else 3 if q==1 else 1): a=ph+i*2*pi/(5 if q==0 else 3); bough(K,'LYBARK',A2(a)*H*.11*(q<2)-Zu*.5,A2(a+.5)*H*.02+Zu*H*.50,A2(a)*H*.035+Zu*H*.18,H*.030*(1 if q<2 else 1.8),H*.020,q)
    for i in range(nh):
        a=ph+.4+i*2*pi/max(1,nh-1); m=i==nh-1; c=(np.zeros(3) if m else A2(a)*H*r.uniform(.20,.34))+Zu*H*(r.uniform(.84,.93) if m else r.uniform(.56,.80)); R=H*r.uniform(.17,.23)*(1.1 if m else 1); 
        if q<2: bough(K,'LYBARK',Zu*H*r.uniform(.36,.48),c+Zu*R*.35,(c*[.6,.6,1]+Zu*H*.06),H*.018,H*.007,q,.1)
        rr=np.random.default_rng(seed*17+i); dome(K,c,R,R*.62,2,2,q,rr,{0:((.25,4),(.95,8)),1:((.6,5),),2:((.55,3),)}[q],{0:11,1:6,2:4}[q],H*r.uniform(.26,.44),.72,.9,glow=1.)
def comb(K,q,seed,L,H,n):
    """Combspine: a row of ladder-toothed blades on one buried back"""
    r=np.random.default_rng(seed); x=np.linspace(-L/2,L/2,n); 
    if q<2: t=np.linspace(-.62,.62,{0:18,1:6}[q]); K.tube('LYBARK',np.stack([t*L,np.sin(t*3+seed)*.35,.10*L*np.cos(t*2.4)-.42*L*.2-.2],1),lambda i,th:(.085*L*np.cos(t[i]*2.3)+.12)*(1+(.12*np.abs(np.cos(th*4+i*.4)) if q==0 else 0)),{0:14,1:6}[q])
    for i in range(0,n,1 if q<2 else 2):
        k=(i+.5)/n; h=H*(.30+.70*math.sin(k*pi)**.8)*r.uniform(.86,1.12); m={0:22,1:4,2:2}[q]; t=np.linspace(0,1,m); b=r.uniform(-.09,.09); C=np.stack([x[i]+b*h*t**2+0*t,np.sin(k*3+seed)*.35+.10*h*t**2.2,-.3+h*t],1); w=.030*H+.05
        def rf(j,th): tt=t[j]; tooth=1+(.42*(1-((tt*13)%1))*(tt>.18)*(np.abs(np.cos(th))**2) if q==0 else 0); return w*(1.25-1.12*tt**1.4)*np.hypot(np.cos(th)*1.35*tooth,np.sin(th)*.72)
        K.tube('LYBARK',C,rf,{0:10,1:4,2:3}[q],1.6,sway=(t**2*.10)[:,None]*np.ones(1),glow=((t>.86)*.9)[:,None]*np.ones(1),up=(1,0,0))
def roots(K,q,seed,L,H,n):
    """Bridge roots: strong enough to walk on"""
    r=np.random.default_rng(seed)
    for i in range(n if q<2 else 1):
        a=r.uniform(-.5,.5)+(i%2)*pi; m={0:30,1:9,2:4}[q]; t=np.linspace(-1,1,m); l=L*r.uniform(.7,1.)*.5; h=H*r.uniform(.45,1.) if i else H; w=.060*L*(1 if i==0 else r.uniform(.4,.75)); o=np.array([r.normal(0,.7),(i-(n-1)/2)*L*.10,0]) if i else np.zeros(3); C=o+np.stack([t*l*math.cos(a),t*l*math.sin(a)+np.sin(t*4+i)*L*.045,(1-np.abs(t)**2.3)*h-(np.abs(t)**5)*1.3+.12*np.sin(t*9+i)],1); K.tube('LYBARK',C,lambda j,th:w*(1+.55*np.abs(t[j])**4)*(1+(.10*np.abs(np.cos(th*3.5+t[j]*3))+.05*np.sin(th*5+t[j]*8) if q==0 else 0)),{0:16,1:7,2:4}[q],2.6)
        if q==0:
            for k in range(3): e=r.uniform(-.6,.6); j=int((e+1)/2*(m-1)); p=C[j]-Zu*w*.6; bough(K,'LYBARK',p,p*[1,1,0]+A2(r.uniform(0,6))*r.uniform(.3,1.6)-Zu*.4,p*[1,1,.45]+A2(r.uniform(0,6))*.5,w*.26,w*.10,q)
    if q<2:
        for k in range(7): t_=r.uniform(-.75,.75); p=np.array([t_*L*.5,r.normal(0,.12)*1.,(1-abs(t_)**2.3)*H]); plate(K,p-Zu*.05*L,unit([r.normal(0,.2),r.normal(0,.2),-1.]),A2(r.uniform(0,6)),min(H*.55,2.6)*r.uniform(.6,1.1),1.1*r.uniform(.8,1.5),1,{0:(4,3),1:(2,2)}[q],.3,.1,None,(.1,1.),.6)
def rib(K,q,seed,L,H):
    """Red rib: an arch of old stalk, grown over"""
    r=np.random.default_rng(seed); m={0:36,1:10,2:5}[q]; t=np.linspace(-1,1,m); th0=1.42; w=.115*L
    for i,(sc,y0,k) in enumerate(((1.,0.,1.),(.66,.20*L,.72),(.5,-.17*L,.6))[:3 if q<2 else 1]):
        C=np.stack([np.sin(t*th0)*L*.5*sc,y0+np.sin(t*2+seed+i)*L*.05,np.cos(t*th0)*H*sc-(.17*H)],1); C[0,2]-=1; C[-1,2]-=1; K.tube('LYSTALK',C,lambda j,th:w*k*(1+.45*np.abs(t[j])**3)*(1+(.11*fl_(th,9,i,1.1)+.07*((t[j]*9+i)%1) if q==0 else 0)),{0:26,1:8,2:4}[q],3.4)
        for j in range({0:9,1:4,2:0}[q]): u=r.uniform(-.7,.7); e=int((u+1)/2*(m-1)); c=C[e]+Zu*w*k*.9; R=r.uniform(.05,.12)*L*sc; a=np.linspace(0,2*pi,{0:15,1:7}[q]); P=np.stack([np.stack([c[0]+np.cos(a)*x*R,c[1]+np.sin(a)*x*R*.8,c[2]+y*R+0*a],-1) for x,y in((.35,-.55),(.95,-.10),(1.,.12),(.7,.34),(0,.42))]); K.grid('LYCAP',P,P[...,:2]/5+P[...,2:]*.1,0,.1,wrap=True)
        if q<2: [plate(K,C[int(m*u)]-Zu*w*k*.7,unit([r.normal(0,.1),r.normal(0,.1),-1.]),A2(r.uniform(0,6)),L*r.uniform(.12,.24),L*.12,3,{0:(4,3),1:(2,2)}[q],.2,.1,None,(.1,1.),.7) for u in r.uniform(.22,.78,6 if q==0 else 3)]
def isle(K,q,seed,R):
    """a piece of ground that never came back down. Colour G: how much of the soil lies on it"""
    from sculpt import to_mesh,components,co,faces; r=np.random.default_rng(seed); k1=r.uniform(0,9,6); dp=r.uniform(1.0,1.45); sh=r.uniform(.75,1.,2); hs=[(r.uniform(-.5,.5,2),r.uniform(.25,.6),r.uniform(.5,1.)) for _ in range(5)]
    def f(x,y,z):
        X,Y,Z=x/R/sh[0],y/R/sh[1],z/R; a=np.arctan2(Y,X); d=np.hypot(X,Y); ed=.86+.10*np.sin(a*3+k1[0])+.06*np.sin(a*5+k1[1])+.10*noise(X,Y,Z,1.5,seed); u=np.clip(-Z/dp,0,1); cone=ed*(1-u)**.62*(1-.06*np.floor(u*9)/9+.05*np.sin(np.floor(u*11)*2.4)); lo=(d-cone)*.62
        for c,w,h in hs: lo=np.minimum(lo,smax(np.hypot(X-c[0],Y-c[1])-w*.36*np.clip(1-(-Z)/(dp*h*1.15),0,1)**.8,Z,.06)*.7)
        top=Z-.03-.07*noise(X,Y,0*Z,1.2,seed+3)-.05*(1-d); return smax(lo+.10*noise(X,Y,Z,3.,seed+1)+.035*noise(X,Y,Z,8.,seed+2),top,.06)*R
    v,t=march(f,(-1.25*R,-1.25*R,-1.55*R),(1.25*R,1.25*R,.30*R),R*2.5/78); v,t=components(v,t,1); o=to_mesh('is',v,t[:,::1],{0:2600,1:420,2:90}[q]); V_=co(o.data).astype(float); T=faces(o.data); n=normals(f,V_.astype(F),R*.02); g=np.einsum('ij,ij->i',np.cross(V_[T[:,1]]-V_[T[:,0]],V_[T[:,2]]-V_[T[:,0]]),n[T[:,0]]); T=T[:,::-1] if (g<0).mean()>.5 else T; bpy.data.objects.remove(o)
    so=ss(.45,.8,n[:,2])*ss(-.35,-.05,V_[:,2]/R); K.P.append(('LYROCK',V_,T,n,V_[:,:2]/6,so,0*so))
    if q<2:
        for i in range({0:16,1:6}[q]): a=i*2.4; j=np.argmax(V_@np.array([math.cos(a),math.sin(a),-.25])-1e3*(V_[:,2]<-.55*R)); plate(K,V_[j]-A2(a)*R*.05-Zu*R*.02,unit(A2(a)*.25-Zu),-A2(a),R*r.uniform(.22,.5),R*r.uniform(.2,.34),3 if i%3 else 1,{0:(4,3),1:(2,2)}[q],.2,.1,None,(.1,1.),.7)
def gem(K,q,seed,R,n):
    r=np.random.default_rng(seed)
    for i in range(n if q==0 else max(4,n//2) if q==1 else 3):
        a=i*2.4+r.normal(0,.3); s=R*.12*math.sqrt(i); d=unit(A2(a)*(.10+.75*s/R)+Zu+r.normal(0,.10,3)); h=R*r.uniform(.45,1.)*(1.25-.5*s/R); w=h*r.uniform(.11,.19); e=unit(np.cross(d,[.3,.9,.1])); b=np.cross(d,e); p=A2(a)*s-d*h*.12; m=6 if q<2 else 4; th=np.arange(m)*2*pi/m; Q=[(0,1.),(.74+.10*r.uniform(),.86),(1.,.0)]; ring=[p+d*h*z+w*x*(e*np.cos(t)[...,None]+b*np.sin(t)[...,None]) for z,x in Q for t in[th]]
        for k in range(m): # flat faces
            k2=(k+1)%m; quad=np.stack([np.stack([ring[j][k],ring[j][k2]]) for j in range(3)]); K.grid('LYGEM',quad,np.zeros((3,2,2))+[r.uniform(),0],0.,(np.array([.15,.7,1.])[:,None]*np.ones(2)))
SET={'pale_a':(pale,(3,27,14.,1.6,5)),'pale_b':(pale,(8,33,17.5,2.6,6)),'pale_c':(pale,(14,21,10.5,3.0,4)),'cap_a':(capstalk,(4,62,15.,False,3)),'cap_b':(capstalk,(9,44,12.,False,2)),'cap_c':(capstalk,(15,56,13.,True,3)),'weep_a':(weep,(5,13,5)),'weep_b':(weep,(11,9.5,4)),'comb_a':(comb,(2,13,11,12)),'comb_b':(comb,(7,8,6.5,9)),'root_a':(roots,(3,17,4.2,5)),'root_b':(roots,(9,11,2.6,4)),'rib_a':(rib,(5,22,15)),'rib_b':(rib,(12,13,9)),'isle_a':(isle,(1,9.)),'isle_b':(isle,(2,14.)),'isle_c':(isle,(4,6.)),'isle_d':(isle,(7,24.)),'gem_a':(gem,(3,1.7,15)),'gem_b':(gem,(8,1.0,10))}
def solid(nm):
    K=Kit(); f,a=SET[nm]
    if f is pale: pale(K,1,a[0],a[1],a[2],a[3],0); K.P=[p for p in K.P if p[0]!='LYLACE']
    elif f is weep: K2=Kit(); weep(K2,1,*a); K.P=[p for p in K2.P if p[0]!='LYLACE'][:3]
    else: f(K,1,*a); K.P=[p for p in K.P if p[0]!='LYLACE']
    return K
if 'look' in ARG:
    nm=[a for a in ARG if a in SET] or ['pale_a','cap_a','weep_a']; q=int(next((a[1:] for a in ARG if a[0]=='q' and a[1:].isdigit()),0)); I=[]
    bpy.ops.mesh.primitive_plane_add(size=900,location=(0,0,0)); gp=bpy.context.object; gm=bpy.data.materials.new('gr'); gm.use_nodes=True; next(n for n in gm.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Base Color'].default_value=(.75,.25,.28,1); gp.data.materials.append(gm)
    for n in nm:
        K=Kit(); SET[n][0](K,q,*SET[n][1]); o,_,_,c=K.mesh(n,(0,0,0)); b=np.array([v.co for v in o.data.vertices]); lo,hi=b.min(0),b.max(0); print(n,c,'tris',np.round(hi-lo,1),flush=True); gp.location=(0,0,lo[2]-hi[2]*2 if 'isle' in n else 0); z0=lo[2] if 'isle' in n else 0; m=np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,(z0+hi[2])/2]); R=max(hi[0]-lo[0],hi[2]-z0,hi[1]-lo[1])*1.12; up='low' in ARG; cam=m+np.array([-.45*R,-1.0*R,-.05*R if not up else -m[2]+1.7]); f=S+f'w/gi_{n}.jpg'; kit.render(f,tuple(cam),tuple(m+[0,0,R*.05 if up else 0]),34,(640,640),24,(-.45,-.35,.8),4.2,(.45,.72,.86),1.1); I.append(Image.open(f)); bpy.data.objects.remove(o)
    k=min(3,len(I)); W=Image.new('RGB',(640*k,640*(-(-len(I)//k)))); [W.paste(i,(640*(j%k),640*(j//k))) for j,i in enumerate(I)]; W.save(S+'w/gi.jpg',quality=88)
else:
    kit._ORI[0]=True; import time; t0=time.time(); obs=[]; i=0; want=[a for a in ARG if a in SET] or list(SET)
    for nm in want:
        for q in(0,1,2): K=Kit(); SET[nm][0](K,q,*SET[nm][1]); obs.append((f'{nm}_{q}',)+K.mesh(f'{nm}_{q}',(i%10*140.,i//10*140.,0))); i+=1
        obs.append((f'{nm}_c',)+solid(nm).mesh(f'{nm}_c',(i%10*140.,i//10*140.,0))); i+=1
    print({o[0]:o[4] for o in obs},round(time.time()-t0,1),'s',flush=True)
    kit.bake_ao([o[1] for o in obs if not o[0].endswith('_c')],20,5.); print('ao',round(time.time()-t0,1),'s',flush=True)
    for n,o,sw,gl,c in obs:
        o.location=(0,0,0); me=o.data; ca=me.color_attributes.get('Col') or me.color_attributes.new('Col','BYTE_COLOR','CORNER'); k=np.ones(len(me.loops)*4,F); ca.data.foreach_get('color',k); k=k.reshape(-1,4); 
        if not n.endswith('_c'): li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); av=np.zeros(len(me.vertices)); cn=av.copy(); np.add.at(av,li,k[:,0]); np.add.at(cn,li,1); k[:,0]=(av/np.maximum(cn,1))[li]
        k[:,1]=np.clip(sw,0,1); k[:,2]=np.clip(gl,0,1); k[:,3]=1; ca.data.foreach_set('color',k.astype(F).ravel()); me.color_attributes.active_color=ca
        if n.endswith('_c'):
            for l in list(me.uv_layers): me.uv_layers.remove(l)
    for m in bpy.data.materials: m.use_nodes=False
    p=f'{kit.MOD}/lygiants.glb'; bpy.ops.export_scene.gltf(filepath=p,export_format='GLB',export_yup=True,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_normals=True); print('EXPORT',round(os.path.getsize(p)/1e6,2),'MB',round(time.time()-t0,1),'s')
