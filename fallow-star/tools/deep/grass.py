"""The Long Grass: two clumps, a hundred and twenty metres high when they stand in the field. Built a metre high, u across the blade, v along it (one turn of the skin for every three metres of the real thing). grass.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from beast import *
import kit
pi=math.pi; rg=np.random.default_rng(5); H=128.; T=3.0/H; M={}
def add(k,V_,F_,UV,C,mat): M.setdefault((k,mat),[]).append((V_,F_,UV,C))
def strip(k,Q,W,nrm,cols=5,cup=.30,mat='blade',ao0=.35): # a blade along the points Q, W half width at each, nrm: which way its face looks
    n=len(Q); D=unit(np.gradient(Q,axis=0)); S_=unit(np.cross(D,nrm)); N_=unit(np.cross(S_,D)); q=np.linspace(-1,1,cols); P=Q[:,None]+S_[:,None]*(q[None]*W[:,None])[...,None]+N_[:,None]*(cup*W[:,None]*(np.abs(q)[None]**1.4))[...,None]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
    i=np.arange(n*cols).reshape(n,cols); f=np.concatenate([np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:]],-1).reshape(-1,3),np.stack([i[:-1,:-1],i[1:,1:],i[1:,:-1]],-1).reshape(-1,3)]); u=np.broadcast_to((q+1)/2,(n,cols)); v=np.broadcast_to((L/T)[:,None],(n,cols)); ao=np.clip(ao0+(1-ao0)*np.minimum(1,Q[:,2]/.30),0,1)[:,None]*(1-.18*(1-np.abs(q))[None]); add(k,P.reshape(-1,3),f,np.stack([u,v],-1).reshape(-1,2),np.stack([ao,np.broadcast_to(np.abs(q),(n,cols)),np.broadcast_to((L/L[-1])[:,None],(n,cols)),np.ones((n,cols))],-1).reshape(-1,4),mat)
def round_(k,Q,R,m=7,mat='husk',vt=T):
    n=len(Q); D=unit(np.gradient(Q,axis=0)); u=np.cross(D[0],[.3,1,.1]); P=[]
    for i in range(n): u=u-D[i]*u.dot(D[i]); u/=np.linalg.norm(u); w=np.cross(D[i],u); a=np.linspace(0,2*pi,m+1); P.append(Q[i]+(u*np.cos(a)[:,None]+w*np.sin(a)[:,None])*R[i])
    P=np.array(P); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; i=np.arange(n*(m+1)).reshape(n,m+1); f=np.concatenate([np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:]],-1).reshape(-1,3),np.stack([i[:-1,:-1],i[1:,1:],i[1:,:-1]],-1).reshape(-1,3)]); U=np.broadcast_to(np.linspace(0,1,m+1),(n,m+1)); V_=np.broadcast_to((L/vt)[:,None],(n,m+1)); ao=np.broadcast_to(np.clip(.4+Q[:,2]/.3,0,1)[:,None],(n,m+1)); add(k,P.reshape(-1,3),f,np.stack([U,V_],-1).reshape(-1,2),np.stack([ao,U*0+.5,np.broadcast_to((L/L[-1])[:,None],(n,m+1)),np.ones((n,m+1))],-1).reshape(-1,4),mat)
def blade(k,a,r0,h,w,lean,curl,rows,cols,broken=0,seed=0):
    d=np.array([math.cos(a),math.sin(a),0]); t=np.linspace(0,1,rows)[:,None]; b=d*r0+np.array([0,0,-.01]); s=np.array([-d[1],d[0],0]); sw=.03*math.sin(seed*3.1); Q=b+d*(lean*t+curl*t**3.2)*h+np.array([0,0,1.])*h*(t-.30*curl*t**4)+s*sw*np.sin(t*4+seed)*t*h
    if broken: # snapped over, and hanging
        i=int(rows*broken); m=Q[i]; e=unit(d*1.+[0,0,-.55]+s*.3); L_=np.linalg.norm(Q[1:]-Q[:-1],axis=1); 
        for j in range(i+1,rows): g=(j-i)/(rows-i); m=m+unit(e+np.array([0,0,-1.])*g*1.3)*L_[j-1]; Q[j]=m
    v=t[:,0]; W=w*(.55+.9*v**.6)*(1-v**3.4)**.75; W[-1]=w*.03; strip(k,Q,W,-d if not broken else -d+[0,0,.05],cols)
def head(k,p,d,L,n,lod): # what the grass flowers with: a drooping plume of husks
    t=np.linspace(0,1,14 if not lod else 6)[:,None]; Q=p+d*L*.35*t+np.array([0,0,1.])*L*(t-.55*t**2.2)+d*L*.45*t**2.5; round_(k,Q,np.linspace(.0022,.0008,len(Q)),5 if not lod else 3)
    for i in range(n):
        g=.12+.86*i/n; j=min(len(Q)-2,int(g*(len(Q)-1))); o=Q[j]+(Q[j+1]-Q[j])*(g*(len(Q)-1)-j); a=i*2.4; e=unit(np.array([math.cos(a),math.sin(a),.35])); l=L*.17*(1.15-g); q=np.stack([o,o+e*l*.4,o+e*l*.75+[0,0,-l*.18],o+e*l+[0,0,-l*.5]]); 
        if not lod: round_(k,path(q,5),np.full(5,.0005),3)
        z=q[-1]; s=.0062*rg.uniform(.8,1.25); w=np.array([0,0,-1.])*.9+e*.25; c=np.linspace(0,1,7 if not lod else 4); round_(k,z+unit(w)*c[:,None]*s*3.4,s*np.sin(np.clip(c*.92+.06,0,1)*pi)**.8*.62+1e-5,6 if not lod else 4,vt=s*3.4)
        if not lod: round_(k,np.stack([z+unit(w)*s*3.2,z+unit(w)*s*5+e*s*.5,z+unit(w)*s*7+e*s*2]),np.array([.0004,.00025,.0001]),3)
for lod in(0,1):
    x='_far' if lod else ''; rg=np.random.default_rng(5); r_=26 if not lod else 9; c_=5 if not lod else 3
    for i in range(6): blade('grass'+x,i*1.05+rg.uniform(-.3,.3),rg.uniform(.006,.030),rg.uniform(.62,1.0),rg.uniform(.0095,.0150),rg.uniform(.02,.16),rg.uniform(.04,.34),r_,c_,.62 if i==4 else 0,i+1)
    for i in range(4): blade('grass'+x,i*1.6+.5,.012,rg.uniform(.16,.34),.0085,.3,.5,max(6,r_//2),c_,0,i+9)
    rg=np.random.default_rng(8)
    for i in range(3): blade('straws'+x,i*2.1+rg.uniform(-.3,.3),rg.uniform(.004,.016),rg.uniform(.50,.78),rg.uniform(.0080,.0120),rg.uniform(.05,.2),rg.uniform(.15,.5),r_,c_,0,i+3)
    for i in range(2): a=i*2.7+.4; d=np.array([math.cos(a),math.sin(a),0]); h=[.86,.70][i]; t=np.linspace(0,1,16 if not lod else 7)[:,None]; Q=d*.006*(1+i)+d*.05*t**2+np.array([0,0,1.])*(h*t-.01); round_('straws'+x,Q,.0036*(1-.45*t[:,0])*(1+.5*np.exp(-((((t[:,0]*4+.5)%1)-.5)/.06)**2)),7 if not lod else 4,'blade'); head('straws'+x,Q[-1],d,.24,34 if not lod else 16,lod)
for x in list(bpy.data.objects): bpy.data.objects.remove(x)
mats={k:bpy.data.materials.new(k) for k in('blade','husk')}; roots={}
for (k,mt),L in M.items():
    if k not in roots: e=bpy.data.objects.new('G_'+k,None); bpy.context.scene.collection.objects.link(e); roots[k]=e
    n=0; V_,F_,U,C=[],[],[],[]
    for v,f,u,c in L: V_.append(v); F_.append(f+n); U.append(u); C.append(c); n+=len(v)
    V_,F_,U,C=map(np.concatenate,(V_,F_,U,C)); me=bpy.data.meshes.new(k+'.'+mt); me.from_pydata(V_.tolist(),[],F_.tolist()); me.polygons.foreach_set('use_smooth',np.ones(len(F_),bool)); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',U[F_.ravel()].astype(np.float32).ravel()); a=me.color_attributes.new('Col','BYTE_COLOR','CORNER'); a.data.foreach_set('color',C[F_.ravel()].astype(np.float32).ravel()); me.color_attributes.active_color=a; me.update(); ob=bpy.data.objects.new(k+'.'+mt,me); me.materials.append(mats[mt]); bpy.context.scene.collection.objects.link(ob); ob.parent=roots[k]; print('  ',k,mt,len(F_),'tris')
p=f'{kit.MOD}/b_grass.glb'; bpy.ops.export_scene.gltf(filepath=p,export_format='GLB',export_yup=True,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_normals=True); print('EXPORT',os.path.getsize(p)//1000,'kB')
