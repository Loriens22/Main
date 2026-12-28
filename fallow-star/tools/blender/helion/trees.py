"""Trees of AURELIA: plane, locust, maple, poplar, shrub; two or three grades each. trees.py [shot] -> raw/hel_trees.glb"""
from hh import *
reset(); OUT=[]
def grow(seed,H,fork,cz,rx,rz,n,step,lobes=.28,flat=0.):
    """a trunk that looks for light: points in the shape of the crown pull the nearest shoot towards them until every one is reached"""
    r=np.random.default_rng(seed); u=nrm(r.normal(size=(n*3,3))); k=r.random(n*3)**(1/2.2); lob=1+lobes*(np.sin(u[:,0]*4.1+seed)*np.cos(u[:,1]*3.7+seed*2)+.5*np.sin(u[:,2]*6+seed)); P=u*k[:,None]*lob[:,None]*A(rx,rx,rz)+A(0,0,cz); P=P[P[:,2]>fork*.92][:n]
    if flat: P[:,2]=P[:,2]*(1-flat)+flat*(np.round(P[:,2]/1.5)*1.5)
    N=[A(0,0,-.15)]; par=[-1]; z=0.
    while z<fork: z+=step; N.append(A(.10*math.sin(z*.9+seed),.10*math.cos(z*.7+seed)-.10*math.cos(seed),z)); par.append(len(N)-2)
    at=P.copy(); 
    for it in range(90):
        if not len(at): break
        X=np.array(N); d=np.linalg.norm(at[:,None]-X[None],axis=2); j=d.argmin(1); m=d.min(1); keep=m>step*1.25; at=at[keep]; j=j[keep]
        if not len(at): break
        for i in np.unique(j): w=nrm(at[j==i]-X[i]).mean(0)+A(0,0,.06)+r.normal(size=3)*.05; N.append(X[i]+nrm(w)*step); par.append(int(i))
        if len(N)>1400: break
    N=np.array(N); par=np.array(par); ch=np.zeros(len(N)); [ch.__setitem__(p,ch[p]+1) for p in par if p>=0]; w=np.zeros(len(N)); w[ch==0]=1.
    for i in range(len(N)-1,0,-1): w[par[i]]+=w[i]
    return N,par,ch,w
def tree(name,seed,H,cell,q,fork,cz,rx,rz,n,step,card,R0,per=2,flat=0.,keep=1.):
    N,par,ch,w=grow(seed,H,fork,cz,rx,rz,n,step,flat=flat); b=Big(name,seed); rad=R0*(w/w[1])**.46; r2=np.random.default_rng(seed+3); thin=.05 if q else .016
    # shoots as chains, so that a limb is one smooth tube
    kids=[[] for _ in N]; [kids[p].append(i) for i,p in enumerate(par) if p>=0]; st=[(0,kids[0][0])]
    while st:
        p,i=st.pop(); C=[p,i]
        while kids[i]:
            k=sorted(kids[i],key=lambda x:-w[x]); st+= [(i,x) for x in k[1:]]; i=k[0]; C.append(i)
        rr_=rad[C].copy(); rr_[0]=min(rr_[0],rr_[1]*1.25) if C[0] else rr_[0]*1.35; C=C[:max(2,int((rr_>thin).sum())+1)] 
        if rr_[1]<thin: continue
        C=(C[::3] if q else C[::2] if rr_[1]<.05 else C) if len(C)>4 else C[::max(1,len(C)-1)] if q else C
        O=N[C]; rr_=rad[C]; rr_[0]=min(rr_[0],rr_[min(1,len(rr_)-1)]*1.3) if C[0] else rr_[0]*1.4; k=(9 if rr_[0]>.09 else 6 if rr_[0]>.04 else 4) if q==0 else (5 if rr_[0]>.09 else 3); f=nrm(np.gradient(O,axis=0)) if len(O)>2 else np.tile(nrm(O[-1]-O[0]),(len(O),1)); s=nrm(np.cross(f,A(.31,.17,.05)+np.where(np.abs(f[:1,2])>.8,0,1)*A(0,0,1))); h=np.cross(s,f); t=np.linspace(0,2*pi,k+1); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(O,axis=0),axis=1))]); X=O[:,None]+(np.cos(t)[None,:,None]*s[:,None]+np.sin(t)[None,:,None]*h[:,None])*rr_[:,None,None]; b.sheet(X,'bark',np.stack(np.broadcast_arrays(L[:,None]*.8,np.linspace(0,max(1,round(rr_[0]*8)),k+1)[None]),-1),True,flip=True)
    tips=np.flatnonzero((ch==0)|((w<=2.5)&(r2.random(len(N))<.85))); mid=A(0,0,cz); ext=A(rx,rx,rz)
    if q: tips=r2.permutation(tips)[:max(8,int(len(tips)*.55))]
    elif keep<1: tips=r2.permutation(tips)[:int(len(tips)*keep)]
    V_=[];U_=[];nn=[]; u0,v0=(cell%4)/4,1-(cell//4+1)/2
    for i in tips:
        d=nrm(N[i]-N[par[i]]); o=N[i]
        for _ in range(per if q==0 else 1):
            s=card*r2.uniform(.78,1.2)*(1 if q==0 else 1.8); w_=nrm(nrm((o-mid)/ext)*.7+d*.6+r2.uniform(-.7,.7,3)+A(0,0,.05)); side=nrm(np.cross(w_,nrm((o-mid)/ext)+r2.normal(size=3)*.8)); nz=np.cross(side,w_); p=o-w_*s*.25+r2.uniform(-.15,.15,3)*card; m=3 if q==0 else 2
            for j in range(m):
                t=j/(m-1)
                for sd in(-.5,.5): V_.append(p+w_*s*t+side*sd*s*.9-nz*.20*s*t*t-A(0,0,.10*s*t*t)); U_.append((u0+(.5+sd*.97)*.25,v0+(.01+.98*t)*.5))
            nn.append(m)
    V_=np.array(V_); f=[]; c=0
    for m in nn: f+=[[c+2*j,c+2*j+1,c+2*j+3,c+2*j+2] for j in range(m-1)]; c+=2*m
    n0=b.n; b.add(V_,f,U_,'CARD_city',True); o=b.build(); me=o.data; me.update(); nv=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('normal',nv); nv=nv.reshape(-1,3); nv[n0:]=nrm((V_-mid)/ext*A(1,1,1.05)+A(0,0,.35)); me.normals_split_custom_set_from_vertices(nv.tolist()); OUT.append(o); return o
def shrub(name,q):
    r=np.random.default_rng(4); b=Big(name,4); n=(46,14,6)[q]; V_=[];U_=[];f=[]; c=0
    for i in range(n):
        a=r.random()*6.28; e=r.uniform(.15,1.35); d=A(math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)); s=(.62,.95,1.3)[q]*r.uniform(.8,1.2); side=nrm(np.cross(d,r.normal(size=3))); cell=4 if i%6 else 6; p=d*r.uniform(.05,.35); u0,v0=(cell%4)/4,1-(cell//4+1)/2
        for t in(0,1):
            for sd in(-.5,.5): V_.append(p+d*s*t+side*sd*s*.8); U_.append((u0+(.5+sd*.96)*.25,v0+(.01+.98*t)*.5))
        f.append([c,c+1,c+3,c+2]); c+=4
    b.add(V_,f,U_,'CARD_city',True); o=b.build(); V_=np.array(V_); o.data.normals_split_custom_set_from_vertices(nrm(V_*A(1,1,1.2)+A(0,0,.3)).tolist()); OUT.append(o)
for q in(0,1):
    tree(f'TR0_{q}',11,11.,0,q,2.6,6.9,3.8,3.8,430,.40,1.05,.20,2); tree(f'TR1_{q}',23,8.6,1,q,2.4,5.6,3.4,2.6,380,.38,1.05,.13,3); tree(f'TR2_{q}',35,6.,2,q,1.3,3.7,2.5,2.0,330,.30,.78,.10,2,.3); tree(f'TR3_{q}',47,12.,3,q,1.4,6.7,1.25,5.4,420,.34,.86,.14,2); shrub(f'TR4_{q}',q)
if arg('shot'):
    for i,o in enumerate(OUT): o.location=((i%5)*12-24,(i//5)*16,0)
    g=Big('G'); g.poly([(-60,-40,0),(60,-40,0),(60,60,0),(-60,60,0)],LW); g.build(); 
    for m in bpy.data.materials:
        if m.name.startswith('CARD_city'): 
            nt=m.node_tree; bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{TEX}/card_city.webp'); nt.links.new(t.outputs[0],bs.inputs['Base Color']); nt.links.new(t.outputs[1],bs.inputs['Alpha'])
    render(SCR+'/trees.jpg',(2,-40,5),(0,4,5.4),32,(1400,620),48,sun=(50,0,35),sun_e=4.,sky=(.55,.68,.80),sky_e=1.2)
else: bake_ao(OUT,48,3.); export('hel_trees',OUT)
