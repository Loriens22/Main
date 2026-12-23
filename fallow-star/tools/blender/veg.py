from props import *
from PIL import Image
sc=reset(); T=TEX
def corn(p,seed,detail=1):
    r=random.Random(seed); h=r.uniform(1.95,2.35); lean=(r.uniform(-.05,.05),r.uniform(-.05,.05)); S=lambda z:V((lean[0]*z*z*.3,lean[1]*z*z*.3,z)); k=6 if detail else 3
    p._sweep([(S(h*i/(8 if detail else 2)),.015*(1-.6*i/(8 if detail else 2))) for i in range((9 if detail else 3))],'corn',k,False,M.Identity(4),False); n=12 if detail else 8; a0=r.random()*3.14
    for i in range(n):
        t=i/(n-1); z=.28+t*(h-.5); L=(.55+.55*math.sin(pi*(t*.75+.2)))*r.uniform(.85,1.1); a=a0+i*pi+r.uniform(-.45,.45); droop=r.uniform(1.3,2.0)*(1.15-.5*t); el=.95-.15*t; w=.045+.03*math.sin(pi*(t*.8+.15)); tw=r.uniform(-.5,.5); o=S(z); nu,nv=(2,9) if detail else (1,4)
        def f(u,v):
            th=el-droop*v*v*.9; s=v*L; x=sum(math.cos(el-droop*(q*v/6)**2*.9) for q in range(6))/6*s; zz=sum(math.sin(el-droop*(q*v/6)**2*.9) for q in range(6))/6*s; ww=w*(min(1,v*9+.35)*(1-v**2.6))**.8; b=(u-.5)*2; wav=.012*math.sin(v*17+seed+i)*abs(b)*(1 if detail else 0); side=b*ww; up=-abs(b)*ww*-.35+wav; an=a+tw*v; return(o.x+math.cos(a)*x-math.sin(an)*side,o.y+math.sin(a)*x+math.cos(an)*side,o.z+zz+up)
        p.grid(f,nu,nv,'corn',uvfn=lambda u,v:(u*.98+.01,v))
    top=S(h)
    for i in range(9 if detail else 3): a=r.random()*6.28; e=r.uniform(.15,.6) if i else 0; p.tube([top,top+V((math.cos(a)*math.sin(e)*.16,math.sin(a)*math.sin(e)*.16,.16*math.cos(e))),top+V((math.cos(a)*math.sin(e)*.3,math.sin(a)*math.sin(e)*.3,.26*math.cos(e)))],.005 if detail else .008,'PLAIN_b89b5c_.9_0',4 if detail else 3,cap=False)
    if detail:
        for q in(.45,.52): a=a0+q*20; o=S(h*q); d=V((math.cos(a)*.35,math.sin(a)*.35,1)).normalized(); p._sweep([(o+d*.05,.014),(o+d*.11,.028),(o+d*.18,.031),(o+d*.26,.022),(o+d*.31,.006)],'corn',7,False,M.Identity(4)); p.tube([o+d*.30,o+d*.36+V((.02,.01,-.02))],.007,'PLAIN_6a3a1c_.9_0',4)
objs=[]
for i in range(3): 
    p=Part(f'corn{i}'); corn(p,10+i,1); objs.append(p.build())
for i in range(2): 
    p=Part(f'cornlo{i}'); corn(p,20+i,0); objs.append(p.build())
p=Part('stubble'); r=random.Random(3)
for i in range(6): x=.2*(i-2.5); p._sweep([(V((x,0,-.05)),.014),(V((x+r.uniform(-.03,.03),r.uniform(-.03,.03),r.uniform(.12,.3))),.012)],'PLAIN_a08a58_.9_0',5,False,M.Identity(4))
for i in range(6): p.grid(lambda u,v,a=r.random()*6,x=r.uniform(-.5,.5):(x+math.cos(a)*v*.5-math.sin(a)*(u-.5)*.05,math.sin(a)*v*.5+math.cos(a)*(u-.5)*.05,.03+.04*math.sin(v*5)),1,4,'corn',uvfn=lambda u,v:(u,.5+v*.5))
objs.append(p.build())
def tuft(p,seed,n=46,h=.5,sp=.16):
    r=random.Random(seed)
    for i in range(n):
        a=r.random()*6.28; d=sp*math.sqrt(r.random()); L=h*r.uniform(.5,1.15); b=r.uniform(.2,.9); w=.006; a2=r.random()*6.28
        p.grid(lambda u,v:(math.cos(a)*d+math.cos(a2)*math.sin(b*v)*L*v-math.sin(a2)*(u-.5)*w*2*(1-v*.85),math.sin(a)*d+math.sin(a2)*math.sin(b*v)*L*v+math.cos(a2)*(u-.5)*w*2*(1-v*.85),L*v*math.cos(b*v*.8)),1,3,'drygrass',uvfn=lambda u,v:(u*.1+i*.07,v*.3+i*.13))
p=Part('tuft'); tuft(p,5); objs.append(p.build())
def rockm(p,seed,s=(1,1,.7),sub=4,m='rock'):
    from mathutils import noise as ns
    tmp=bmesh.new(); bmesh.ops.create_icosphere(tmp,subdivisions=sub,radius=1); o=V((seed*7.3,seed*3.1,seed)); r=random.Random(seed); cuts=[(V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.6,1))).normalized(),r.uniform(.62,.9)) for _ in range(9)]
    for v in tmp.verts:
        d=v.co.normalized(); R=1+.28*ns.noise(d*1.3+o)+.12*ns.noise(d*3.1+o)+.05*ns.noise(d*8+o)+.02*ns.noise(d*19+o); c=d*R
        for n,k in cuts:
            q=c.dot(n)-k
            if q>0: c-=n*q*.92
        v.co=V((c.x*s[0],c.y*s[1],c.z*s[2]))
    p._merge(tmp,m,2.2,True)
for i,s in enumerate(((1,.8,.6),(.9,1.1,.8),(1.2,.7,.5))): p=Part(f'rock{i}'); rockm(p,i+1,s); objs.append(p.build(60))
for i in range(2): p=Part(f'rocklo{i}'); rockm(p,i+5,(1,.9,.65),2); objs.append(p.build(60))
# cottonwood tree with leaf cards
def tree(p,seed,H=9,dead=False):
    r=random.Random(seed); tips=[]
    def br(o,d,L,R,lv):
        P=[(o,R)]; c=V(o); dd=V(d)
        for i in range(5): dd=(dd+V((r.uniform(-.2,.2),r.uniform(-.2,.2),r.uniform(-.05,.16)))).normalized(); c=c+dd*L/5; P.append((c.copy(),R*(1-.62*(i+1)/5)))
        p._sweep(P,'bark',(10,7,5,3)[lv],False,M.Identity(4),False)
        if lv>=3 or (lv==2 and L<.5): tips.append((P[-1][0],dd)); tips.append((P[3][0],dd)); return
        n=(5,4,4)[lv]
        for i in range(n):
            q=r.randint(2,5) if lv else r.randint(3,5); a=i*2.4+r.random(); side=dd.orthogonal().normalized(); side.rotate(M.Rotation(a,3,dd)); nd=(dd*r.uniform(.5,.9)+side*r.uniform(.6,1.0)).normalized(); br(P[q][0],nd,L*r.uniform(.5,.72),P[q][1]*.7,lv+1)
    br(V((0,0,-.2)),V((.04,.02,1)),H*.52,H*.028,0)
    if not dead:
        for o,d in tips:
            for _ in range(3):
                s=r.uniform(.55,.95); c=o+V((r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(-.3,.3))); E=Euler((r.uniform(0,3),r.uniform(0,3),r.uniform(0,6))).to_matrix(); p.grid(lambda u,v:tuple(c+E@V(((u-.5)*s,(v-.5)*s,.1*math.sin(u*3)*s))),2,2,'CARD_leaf',uvfn=lambda u,v:(u,v))
p=Part('tree0'); tree(p,7,9); objs.append(p.build()); p=Part('tree1'); tree(p,12,7.5); objs.append(p.build()); p=Part('treedead'); tree(p,21,7,True); objs.append(p.build())
p=Part('bush'); r=random.Random(9)
for i in range(16):
    a=r.random()*6.28; L=r.uniform(.4,.8); d=V((math.cos(a)*.7,math.sin(a)*.7,r.uniform(.5,1))).normalized(); p.tube([(0,0,0),d*L*.5,d*L+V((0,0,.05))],.008,'bark',3,cap=False)
    for _ in range(2): c=d*L*r.uniform(.6,1); s=.34; E=Euler((r.uniform(0,3),r.uniform(0,3),r.uniform(0,6))).to_matrix(); p.grid(lambda u,v:tuple(c+E@V(((u-.5)*s,(v-.5)*s,0))),1,1,'CARD_leaf',uvfn=lambda u,v:(u,v))
objs.append(p.build())
# ---- card renders
def card(path,fn,center,size,view,res):
    keep=[o for o in bpy.data.objects]; [setattr(o,'hide_render',True) for o in keep]
    q=Part('tmp'); fn(q); o=q.build(); c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=size; k=bpy.data.objects.new('c',c); sc.collection.objects.link(k); C=V(center); k.location=C+V(view)*8; k.rotation_euler=V(view).to_track_quat('Z','Y').to_euler(); sc.camera=k
    if sc.world is None: sc.world=bpy.data.worlds.new('w')
    sc.world.use_nodes=True; b=sc.world.node_tree.nodes['Background']; b.inputs[0].default_value=(1,1,1,1); b.inputs[1].default_value=1.0
    sc.render.film_transparent=True; sc.render.resolution_x=sc.render.resolution_y=res; sc.cycles.samples=24; sc.cycles.use_denoising=False; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath='/tmp/claude-0/s/694743953794/scratchpad/card.png'; bpy.ops.render.render(write_still=True)
    a=np.asarray(Image.open(sc.render.filepath).convert('RGBA'),float); al=a[...,3:]/255
    from scipy import ndimage as ndi # bleed colour into transparent texels
    rgb=a[...,:3]*(al>.3); w=(al>.3).astype(float); 
    for s in(2,6,18,60): B=np.stack([ndi.gaussian_filter(rgb[...,i],s) for i in range(3)],-1)/(ndi.gaussian_filter(w[...,0],s)[...,None]+1e-4); rgb=np.where(w>0,rgb,B); w=np.maximum(w,(ndi.gaussian_filter(w[...,0],s)[...,None]>.02)*1.)
    Image.fromarray(np.dstack([np.clip(rgb,0,255),a[...,3]]).astype(np.uint8),'RGBA').save(path,quality=86,exact=True); [bpy.data.objects.remove(z) for z in(o,k)]; [setattr(z,'hide_render',False) for z in keep]; print('RENDER',path,flush=True)
if arg('cards'):
    def rowc(q):
        for i in range(8):
            with q.at(-1.05+.3*i,random.uniform(-.1,.1),0,rz=i*1.7): corn(q,40+i,1)
    card(T+'/card_corn.webp',rowc,(0,0,1.28),2.6,(0,-1,0),512)
    def top(q):
        for i in range(-1,9):
            for j in range(-1,5):
                for dx in(0,): 
                    with q.at(-1.5+.375*i,-1.5+.75*j+random.uniform(-.05,.05),0,rz=i*1.3+j): corn(q,60+(i%8)+(j%4)*8,0)
    card(T+'/top_corn.webp',top,(0,0,0),3.0,(0,0,1),1024)
    def leafc(q):
        r=random.Random(2)
        for i in range(34):
            a=r.random()*6.28; d=.46*math.sqrt(r.random()); c=V((math.cos(a)*d,math.sin(a)*d,r.uniform(-.1,.1))); s=r.uniform(.10,.16); E=Euler((r.uniform(-.7,.7),r.uniform(-.7,.7),r.random()*6.28)).to_matrix(); q.grid(lambda u,v:tuple(c+E@V(((u-.5)*s*1.15*math.sin(pi*min(1,v*.95+.05))**.6,(v-.5)*s*1.3,.02*abs(u-.5)))),4,6,'corn#a5a86a',uvfn=lambda u,v:(u*.4+.3,v*.4))
        [q.tube([(0,0,0),(math.cos(i*1.3)*.4,math.sin(i*1.3)*.4,0)],.006,'bark',4) for i in range(5)]
    card(T+'/card_leaf.webp',leafc,(0,0,0),1.05,(0,0,1),512)
    def gr(q):
        for i in range(7):
            with q.at(-.42+.14*i,0,0): tuft(q,80+i,40,.62,.1)
    card(T+'/card_grass.webp',gr,(0,0,.44),1.0,(0,-1,0),512)
bake_ao([o for o in objs if o.name.startswith(('corn','tree','bush','stub','tuft'))],10,.8); bake_ao([o for o in objs if o.name.startswith('rock')],10,.6,0)
export('veg')
