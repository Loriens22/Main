"""Everything that grows, hangs or lies about in the deep places. flora.py tarn|mars [look]. One atlas for each world; each kind is a mesh of its own, standing at the origin (z up, hanging things point down)."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from limbs import *
import kit
W=[a for a in sys.argv if a in('tarn','mars')][0]
class Garden(Beast):
    def __init__(s,name): super().__init__(name); s.kinds=[]; s.kid=[]; s.cur=None; s.off={}
    def kind(s,k): s.cur=k; s.kinds.append(k); i=len(s.kinds)-1; s.off[k]=np.array([(i%5)*9.,(i//5)*9.,0.]); s.at=len(s.parts); return s
    def close(s):
        for p in s.parts[s.at:]: p['kind']=s.cur
    def seat(s):
        for p in s.parts: p['v']=p['v']+s.off[p['kind']]
    def split(s,ao):
        s.seat(); 
    def export(s):
        kit._ORI[0]=True; o=s.o; me=o.data; ca=me.color_attributes['Col']; c=np.empty(len(me.loops)*4,F); ca.data.foreach_get('color',c); c=c.reshape(-1,3,4); n=np.concatenate([np.full(len(p['f']),s.kinds.index(p['kind'])) for p in s.parts]); objs=[]
        for i,k in enumerate(s.kinds):
            m=n==i; f=s.f[m]; u,inv=np.unique(f,return_inverse=True); f=inv.reshape(-1,3); q=bpy.data.meshes.new('G_'+k); q.from_pydata((s.v[u]-s.off[k]).tolist(),[],f.tolist()); q.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); uv=q.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',s.uv[m].ravel()); a=q.color_attributes.new('Col','BYTE_COLOR','CORNER'); a.data.foreach_set('color',c[m].ravel()); q.color_attributes.active_color=a; q.update(); q.normals_split_custom_set_from_vertices(s.n[u].tolist()); ob=bpy.data.objects.new('G_'+k,q); q.materials.append(o.data.materials[0]); bpy.context.scene.collection.objects.link(ob); objs.append(ob); print('   ',k,len(f),'tris',np.round(s.v[u].max(0)-s.v[u].min(0),2))
        for x in list(bpy.data.objects):
            if x not in objs: bpy.data.objects.remove(x)
        for m in bpy.data.materials: m.use_nodes=False
        p=f'{kit.MOD}/b_{s.name}.glb'; bpy.ops.export_scene.gltf(filepath=p,export_format='GLB',export_yup=True,export_materials='EXPORT',export_image_format='NONE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_normals=True); print('EXPORT',s.name,round(os.path.getsize(p)/1e6,2),'MB',len(s.f),'tris')
b=Garden('flora_'+W); b.bone('root',(0,0,0),(0,0,1)); rg=np.random.default_rng(77 if W=='tarn' else 99); A2=lambda a:np.array([math.cos(a),math.sin(a),0.])
def leaf(part,p,d,up,L,Wd,curl=.3,rows=12,cols=5,wav=.1,th=.006,fr=3.,taper=.8,cup=.2): # a strap from p along d, bending towards up
    v=np.linspace(0,1,rows)[:,None]; q=np.linspace(-1,1,cols)[None]; d=unit(np.array(d,float)); up=unit(np.array(up,float)-d*np.dot(up,d)); sd=np.cross(d,up); C=np.array(p,float)+d*L*(np.sin(v*curl)/max(curl,1e-3))+up*L*(1-np.cos(v*curl))/max(curl,1e-3); w=Wd*np.sin(np.clip(v*(1-.04)+.05,0,1)*pi*taper+.05*0)**.6*(1-.3*v); n=unit(up-d*v*curl*.5); P=C[:,None]+sd*(q*w)[...,None]+n[:,None]*((cup*w*q*q+wav*w*np.sin(v*fr*6.283+q*1.2))[...,None]); b.sheet(part,P,th*np.ones_like(w*q),'root',1.,np.stack(np.broadcast_arrays(np.abs(q),v),-1))
def rock(part,c,r,seed,sq=(1,1,.7),h=.16,tris=420,rough=.18,cut=5):
    r_=np.random.default_rng(seed); Nn=unit(r_.normal(0,1,(cut,3))); D=r*r_.uniform(.62,.95,cut); c=np.array(c,float)
    def f(x,y,z):
        X,Y,Z=(x-c[0])/sq[0],(y-c[1])/sq[1],(z-c[2])/sq[2]; d=np.sqrt(X*X+Y*Y+Z*Z)-r
        for i in range(cut): d=smax(d,X*Nn[i,0]+Y*Nn[i,1]+Z*Nn[i,2]-D[i],r*.10)
        return d+rough*r*.5*noise(x/r,y/r,z/r,1.6,seed)+rough*r*.18*noise(x/r,y/r,z/r,4.5,seed+1)
    R=r*1.25; b.sculpt(part,f,tuple(c-R*np.array(sq)-.02),tuple(c+R*np.array(sq)+.02),max(r*h,.012),tris,w='root')
if W=='tarn':
    b.kind('ribbon') # strapweed: a holdfast, a stem with bulbs, long torn straps
    for i in range(7): a=i*.9+rg.uniform(-.3,.3); L=rg.uniform(2.2,4.4); l=rg.uniform(.05,.26); leaf('ribbon',A2(a)*.06,A2(a)*l+[0,0,1],A2(a),L,rg.uniform(.07,.125),rg.uniform(.15,.5),20,5,.35,.006,rg.uniform(2.5,4.),.93)
    for i in range(6): a=i*1.05; b.tube('ribbon.root',path([A2(a)*.02+[0,0,.10],A2(a)*.10+[0,0,.05],A2(a+.3)*.22+[0,0,-.04]],6),np.linspace(.022,.007,6),5,'root')
    b.close(); b.kind('tubes') # chimneys of a sponge
    for i in range(6): a=i*1.05+rg.uniform(-.2,.2); r=0 if i==0 else rg.uniform(.13,.22); H=rg.uniform(.5,1.25) if i else 1.4; R=rg.uniform(.055,.10); t=np.linspace(0,1,14); C=np.stack([r*math.cos(a)*(1+.7*t),r*math.sin(a)*(1+.7*t),-.05+H*t],1); C=np.concatenate([C,C[::-1][:6]-[0,0,.004]]); q=np.concatenate([R*(.75+.45*t**2)*(1+.06*np.sin(t*40)),R*np.array([.98,.86,.82,.78,.72,.3])*1.2*.9]); b.tube('tubes',C,q,12,'root')
    b.close(); b.kind('stones'); [rock('stones',c,r,i+3,sq) for i,(c,r,sq) in enumerate([((0,0,.12),.42,(1.15,.9,.72)),((.52,.18,.02),.22,(1,1.1,.7)),((-.38,.42,.0),.17,(1.2,.9,.7)),((-.40,-.38,.0),.13,(1,1,.8)),((.32,-.46,-.02),.10,(1,1,.8))])]
    b.close(); b.kind('cups') # cup coral: ribbed goblets
    for i in range(6):
        a=i*1.13; r=.05+.13*(i>0)*rg.uniform(.8,1.3); H=rg.uniform(.10,.22); R=rg.uniform(.055,.095); v=np.linspace(0,1,10)[:,None]; A=np.linspace(0,2*pi,33)[None]; rr=R*(.35+.75*v**.8)*(1+.10*np.cos(A*12)*v); c=A2(a)*r+[0,0,-.02]; tilt=A2(a)*.5*(i>0); P=np.stack([c[0]+rr*np.cos(A)+tilt[0]*H*v,c[1]+rr*np.sin(A)+tilt[1]*H*v,c[2]+H*v**.9+.012*np.cos(A*12)*v],-1); b.sheet('cups',P,.012*np.ones_like(P[...,0]),'root',1.,np.stack(np.broadcast_arrays((A/(2*pi)*12)%1,v),-1)); b.ball('cups.in',c+tilt*H*.75+[0,0,H*.62],R*.80,12,7,'root',1.,(1,1,.55))
    b.close(); b.kind('finger') # finger sponge
    def fing(p,d,r,l,lv):
        q=p+d*l; b.tube('finger',path([p-d*r*.5,p+d*l*.5+rg.normal(0,.02,3),q],7),r*np.array([1.,1.02,.94,.98,.9,.8,.35]),8,'root'); 
        if lv<2:
            for k in range(2): fing(p+d*l*rg.uniform(.45,.8),unit(d+rg.normal(0,.55,3)*[1,1,.3]),r*.8,l*rg.uniform(.55,.85),lv+1)
    for i in range(3): fing(A2(i*2.1)*.05-[0,0,.04],unit(A2(i*2.1)*.35+[0,0,1]),.040,.34,0)
    b.close(); b.kind('lamps') # lamp-stalks: a cluster of drops on threads
    for i in range(9): a=i*.72; r=.03+.02*i; H=rg.uniform(.12,.34); e=A2(a)*r; Q=path([e-[0,0,.03],e*1.2+[0,0,H*.6],e*1.7+[0,0,H]],7); b.tube('lamps',Q,np.linspace(.0085,.0045,7),5,'root'); b.ball('lamps.bulb',Q[-1]+[0,0,.016],rg.uniform(.016,.030),10,7,'root',1.,(1,1,1.25))
    for i in range(7): a=i*.9+.2; leaf('lamps.leaf',A2(a)*.02,A2(a)+[0,0,.35],[0,0,-1],.16,.03,.8,6,3,.1,.004)
    b.close(); b.kind('shells')
    for i in range(7):
        c=np.array([*rg.uniform(-.26,.26,2),.012]); R=rg.uniform(.035,.085); n=unit(np.array([*rg.normal(0,.5,2),1.])); t=unit(np.cross(n,[1,.3,0])); u=np.cross(n,t); 
        if i<5: v=np.linspace(0,1,8)[:,None]; A=np.linspace(-1.25,1.25,19)[None]; rr=R*v*(1+.035*np.cos(A*26)); P=c+t*(rr*np.sin(A))[...,None]+u*(rr*np.cos(A)*1.05)[...,None]+n*(R*.42*(1-(1-v)**0*v**2)*1.)[...,None]; b.sheet('shells',P,.005*np.ones_like(P[...,0]),'root',1.,np.stack(np.broadcast_arrays((A*13/6.283*2)%1,v),-1))
        else: t_=np.linspace(0,1,60); th=t_*4*2*pi; rr=.8*R*(1-t_)**1.1+.002; b.tube('shells',np.stack([c[0]+rr*np.cos(th),c[1]+rr*np.sin(th)+t_*R*1.1,c[2]+R*.4+rr*0+t_*R*.5],1),.55*rr+.002,8,'root')
    b.close(); b.kind('fan') # sea fan: grows out of a wall, along -y? it stands on +z, flat in x
    def net(p,a,r,l,lv):
        q=p+np.array([math.sin(a),0,math.cos(a)])*l; q[1]=.05*math.sin(q[0]*5+q[2]*3); b.tube('fan',path([p,(p+q)/2+[.01*rg.normal(),0,.01*rg.normal()],q],5),np.linspace(r,r*.78,5),5 if lv<3 else 4,'root')
        if lv<6 and abs(q[0])<.62:
            for s_ in (-1,1): net(q,a+s_*rg.uniform(.18,.42)-a*.10,max(r*.74,.0045),l*rg.uniform(.80,.95),lv+1)
    net(np.array([0,0,-.04]),0.,.026,.20,0)
    b.close(); b.kind('drip') # rust icicles, hang down
    for i in range(6): a=i*1.1; r=.02+.045*i*.5; L=rg.uniform(.25,1.05)*(1.2 if i==0 else .8); t=np.linspace(0,1,14); b.tube('drip',np.stack([r*math.cos(a)+.012*np.sin(t*7+i),r*math.sin(a)+.012*np.cos(t*6+i),.05-L*t],1),(.055*(1-t)**.8+.006)*(1+.20*np.sin(t*31+i)*(1-t)),8,'root')
    b.close(); b.kind('orchard') # a glass tree that hangs from the ceiling, with bubbles for fruit
    def gl(p,d,r,l,lv):
        q=p+d*l; b.tube('orchard',path([p,(p+q)/2+rg.normal(0,.03*l,3),q],6),np.linspace(r,r*.66,6),8 if lv<2 else 6,'root')
        if lv<4:
            for k in range(3 if lv in(0,2) else 2): e=unit(rg.normal(0,1,3)*[1,1,.35]); gl(q,unit(d*.75+e*(.62 if lv else .8)+[0,0,-.12]),r*.62,l*rg.uniform(.58,.84),lv+1)
        else:
            b.ball('orchard.fruit',q+[0,0,-.07],rg.uniform(.05,.095),12,8,'root',1.); 
            for k in range(2): e=unit(rg.normal(0,1,3)); leaf('orchard.leaf',q,e+[0,0,-.4],[0,0,-1],.16,.035,.6,5,3,.1,.003)
    gl(np.array([0,0,.12]),np.array([.05,.02,-1.]),.085,1.05,0)
    b.close(); b.kind('glass') # glass sponge: a lattice vase on a rope of needles
    t=np.linspace(0,1,16)[:,None]; A=np.linspace(0,2*pi,37)[None]; R=.17*np.sin(np.clip(t*.80+.10,0,1)*pi)**.7*(1+.05*np.sin(A*9+t*22)); z=.24+.78*t; b.sheet('glass',np.stack([R*np.cos(A)+.06*t**2,R*np.sin(A),z*np.ones_like(A)],-1),.010*np.ones_like(R),'root',1.,np.stack(np.broadcast_arrays((A/6.283*3)%1,t),-1))
    for i in range(9): a=i*.7; b.tube('glass.rope',path([A2(a)*.05-[0,0,.06],A2(a+.5)*.015+[0,0,.12],A2(a+1)*.05+[0,0,.27]],6),np.full(6,.0055),4,'root')
    for i in range(16): a=i*.39; p=A2(a)*.115+[.055,0,1.0]; b.tube('glass.rope',np.stack([p,p+A2(a)*.04+[0,0,.09],p+A2(a)*.10+[0,0,.15]]),np.array([.004,.003,.001]),3,'root')
    b.close(); b.kind('crinoid') # sea lily
    t=np.linspace(0,1,18); b.tube('crinoid',np.stack([.06*np.sin(t*3),.03*np.sin(t*4),-.04+.82*t],1),.013*(1+.22*(np.arange(18)%2)),6,'root'); top=np.array([.06*math.sin(3),.03*math.sin(4),.80])
    for i in range(10):
        a=i*.628; Q=path([top,top+A2(a)*.10+[0,0,.08],top+A2(a)*.27+[0,0,.16],top+A2(a)*.34+[0,0,.34],top+A2(a)*.26+[0,0,.46]],12); b.tube('crinoid',Q,np.linspace(.010,.003,12),5,'root'); 
        for s_ in(-1,1): d=np.gradient(Q,axis=0); sd=unit(np.cross(d,A2(a)*.3+[0,0,1.]))*s_; q=np.linspace(0,1,3)[None]; L=.050*np.sin(np.linspace(.15,1,12)*pi*.9)[:,None]; P=Q[:,None]+sd[:,None]*(q*L)[...,None]+np.array([0,0,1.])*(.3*q*L)[...,None]; b.sheet('crinoid.arm',P,.0025*np.ones_like(q*L),'root',1.,np.stack(np.broadcast_arrays(q,np.linspace(0,1,12)[:,None]),-1))
    b.close(); b.kind('whip') # whip coral with polyps
    for i in range(4): a=i*1.6; H=rg.uniform(.9,2.1); t=np.linspace(0,1,24); Q=np.stack([.04*math.cos(a)+(.25*t+.10*np.sin(t*5+i))*math.cos(a),.04*math.sin(a)+(.25*t+.10*np.sin(t*4.4+i))*math.sin(a),-.04+H*t],1); b.tube('whip',Q,.011*(1-t*.6),5,'root'); [b.ball('whip.polyp',Q[k]+A2(k*2.4)*.016,.0105,6,4,'root',.8) for k in range(2,23)]
    b.close(); b.kind('worms') # tube worms with red plumes
    for i in range(12):
        a=i*2.4; r=.035*math.sqrt(i); H=rg.uniform(.32,.85); t=np.linspace(0,1,9); Q=np.stack([r*math.cos(a)*(1+t*.9)+.03*np.sin(t*5+i),r*math.sin(a)*(1+t*.9)+.03*np.cos(t*4+i),-.05+H*t],1); b.tube('worms',Q,.015*(1+.06*np.sin(t*50))*(1+.15*t),7,'root'); d=unit(Q[-1]-Q[-3]); 
        for k in range(5): e=A2(k*1.257+i); leaf('worms.plume',Q[-1]-d*.01,d+e*.42,e,.10,.017,.5,5,3,.1,.003)
    b.close(); b.kind('toadstool') # giant single cells: frilled lilypads of mud
    for i in range(4):
        a=i*1.7; c=A2(a)*(.0 if i==0 else .24); H=[.34,.18,.22,.13][i]; R=[.30,.16,.19,.12][i]; b.tube('toadstool',path([c-[0,0,.04],c+[.01,0,H*.5],c+[0,0,H]],7),R*np.array([.22,.15,.12,.12,.13,.18,.30]),9,'root'); v=np.linspace(0,1,9)[:,None]; A=np.linspace(0,2*pi,49)[None]; rr=R*v; P=np.stack([c[0]+rr*np.cos(A),c[1]+rr*np.sin(A),c[2]+H+.04-.10*R*v**3+.10*R*np.sin(A*9+i)*v**3+.04*R*np.sin(A*21)*v**5],-1); b.sheet('toadstool.cap',P,.026*(1-.75*v**3)*np.ones_like(A),'root',1.,np.stack(np.broadcast_arrays(v,(A/6.283*9)%1),-1))
    b.close(); b.kind('bones') # what the big ones left
    for i,(p,q,k,r) in enumerate([((-.5,-.1,.03),(.5,.12,.09),.18,.045),((-.2,.35,.02),(.35,.46,.03),.07,.030),((.05,-.40,.02),(.45,-.25,.05),.05,.025)]): t=np.linspace(0,1,16); p,q=np.array(p),np.array(q); Q=p+(q-p)*t[:,None]+np.array([0,0,k])*np.sin(t*pi)[:,None]; b.tube('bones',Q,r*(.62+.55*np.abs(2*t-1)**5+.08*np.sin(t*9)),9,'root'); [b.ball('bones',Q[k]+[.0,s_*r*.55,0],r*.70,9,6,'root') for k in(0,-1) for s_ in(-1,1)]
    v=np.array([-.45,.15,.06]); b.ball('bones',v,.085,12,8,'root',1.,(.7,1,1)); [b.spike('bones',v,v+e,.030,k=6,n=4,w='root') for e in(np.array([0,.2,.12]),np.array([0,-.2,.12]),np.array([-.02,0,.26]))]
    b.close(); b.kind('mussels') # black shells at the shore of the lake
    for i in range(22): a=i*2.4; r=.045*math.sqrt(i); c=A2(a)*r+[0,0,.02]; d=unit(A2(a+rg.uniform(-.8,.8))*.6+[0,0,1.]); L=rg.uniform(.07,.13); b.spike('mussels',c-d*.03,c+d*L,.030,A2(a)*.01,8,6,'root',.45,1.,flat=.62,up=tuple(A2(a+1.5)))
    b.close()
else:
    b.kind('rubble'); [rock('rubble',c,r,i+40,sq,.16,460,.12,7) for i,(c,r,sq) in enumerate([((0,0,.10),.40,(1.2,.9,.75)),((.50,.12,.02),.23,(1,1.1,.8)),((-.40,.38,.0),.19,(1.2,.8,.7)),((-.36,-.40,.0),.14,(1,1,.8)),((.30,-.44,-.02),.11,(1,1.2,.8)),((.10,.52,-.02),.09,(1,1,1))])]
    def crystal(part,p,d,r,L,sides=6,seed=0,tip=.18,flat=1.): # a true prism with a pointed end
        d=unit(np.array(d,float)); u=unit(np.cross(d,[.3,.2,1.] if abs(d[2])<.95 else [1,0,0])); w=np.cross(d,u); r_=np.random.default_rng(seed); A=np.arange(sides)*2*pi/sides+r_.uniform(-.12,.12,sides); R=r*r_.uniform(.8,1.1,sides); ring=lambda k,z:np.array(p)+d*z+(u*np.cos(A)[:,None]+w*np.sin(A)[:,None]*flat)*(R*k)[:,None]; o=r_.uniform(-.3,.3,2)*r; V=[ring(1.,0),ring(1.,L*(1-tip)),(np.array(p)+d*L+u*o[0]+w*o[1])[None]]; v=[];f=[];n=[];st=[]
        for i in range(sides):
            j=(i+1)%sides; a,b_,c,e=V[0][i],V[0][j],V[1][j],V[1][i]; k=len(v); v+=[a,b_,c,e]; f+=[(k,k+1,k+2),(k,k+2,k+3)]; m=unit(np.cross(b_-a,c-a)); n+=[m]*4; st+=[(0,0),(1,0),(1,1-tip),(0,1-tip)]; k=len(v); t=V[2][0]; v+=[e,c,t]; f+=[(k,k+1,k+2)]; m=unit(np.cross(c-e,t-e)); n+=[m]*3; st+=[(0,1-tip),(1,1-tip),(.5,1)]
        b.add(part,np.array(v),np.array(f),np.array(n),np.array(st),'root',1.)
    b.close(); b.kind('salt') # cubes grown through one another
    for i in range(26): c=rg.normal(0,.13,3)*[1,1,.35]+[0,0,.02]; L=rg.uniform(.05,.15)*(1.5 if i<4 else 1); d=unit(rg.normal(0,.35,3)+[0,0,1.]); crystal('salt',c-d*.03,d,L*.62,L,4,i,.004)
    b.close(); b.kind('selenite') # blades of gypsum as long as a man
    for i in range(13): a=i*2.4; l=rg.uniform(.5,1.9)*(1.25 if i<2 else 1); d=unit(A2(a)*rg.uniform(.15,1.1)+[0,0,1.]); crystal('selenite',A2(a)*.05-d*.10,d,rg.uniform(.035,.085)*(1.3 if i<2 else 1),l,6,i,.14,.55)
    b.close(); b.kind('straw') # soda straws, hang down
    for i in range(17): a=i*2.4; r=.05*math.sqrt(i); L=rg.uniform(.2,1.3); b.tube('straw',np.stack([A2(a)*r+[0,0,.05],A2(a)*r-[0,0,L*.4],A2(a)*r-[0,0,L*.8],A2(a)*r-[0,0,L]]),np.array([.017,.010,.0095,.0085]),6,'root'); b.ball('straw.drop',A2(a)*r-[0,0,L+.004],.010,6,5,'root',.8)
    b.close(); b.kind('tite') # stalactite with rings
    for i in range(4): a=i*1.9; r=0 if i==0 else .20; L=[1.5,.7,.9,.45][i]; t=np.linspace(0,1,24); b.tube('tite',np.stack([r*math.cos(a)+.015*np.sin(t*6),r*math.sin(a)+.015*np.cos(t*5),.06-L*t],1),([.17,.09,.11,.07][i]*(1-t)**.85+.008)*(1+.09*np.sin(t*44+i)+.05*np.sin(t*17)),12,'root')
    b.close(); b.kind('mite')
    for i in range(3): a=i*2.3; r=0 if i==0 else .26; L=[1.1,.5,.34][i]; t=np.linspace(0,1,22); b.tube('mite',np.stack([r*math.cos(a)+.01*np.sin(t*6),r*math.sin(a)+.01*np.cos(t*5),-.08+L*t],1),([.21,.13,.10][i]*(1-t**1.6*.72)*(1-t**14)+.004)*(1+.10*np.abs(np.sin(t*20+i))),14,'root')
    b.close(); b.kind('curtain') # drapery of stone, hangs along x
    v=np.linspace(0,1,14)[:,None]; q=np.linspace(-1,1,40)[None]; L=.95*(.55+.45*np.cos(q*1.3))*(1+.12*np.sin(q*9)); b.sheet('curtain',np.stack([q*.75*np.ones_like(v),.11*np.sin(q*9+1)*v**.6+.03*np.sin(q*23)*v,.06-L*v],-1),.030*(1-.55*v)*np.ones_like(q),'root',1.,np.stack(np.broadcast_arrays(q*.5+.5,v),-1))
    b.close(); b.kind('frost') # frost flowers
    for i in range(20): a=i*2.4; r=.032*math.sqrt(i); leaf('frost',A2(a)*r-[0,0,.01],A2(a)*(.25+r*4)+[0,0,1.],A2(a),rg.uniform(.09,.22),rg.uniform(.018,.035),.7,7,5,.15,.002,1.5,.95)
    b.close(); b.kind('hair') # gypsum flowers and hair: curls out of the rock
    for i in range(15): a=i*2.4; r=.03*math.sqrt(i); d=unit(A2(a)*rg.uniform(.3,1.)+[0,0,1.]); t=np.linspace(0,1,14); L=rg.uniform(.10,.34); e=unit(np.cross(d,[0,0,1.])+1e-6); cu=rg.uniform(2,5); Q=A2(a)*r+(d[None]*np.sin(t*cu)[:,None]+(np.cross(e,d))[None]*(1-np.cos(t*cu))[:,None])*L/cu*1.4; b.tube('hair',Q,.013*(1-t*.75),6,'root',flat=.007*(1-t*.7))
    b.close(); b.kind('helic') # helictites: coral of the caves, any way but down
    def hel(p,d,r,lv):
        n=rg.integers(3,6); Q=[p]
        for k in range(n): d=unit(d+rg.normal(0,.55,3)); Q.append(Q[-1]+d*r*3.2)
        b.tube('helic',path(Q,3*n),np.linspace(r,r*.55,3*n)*(1+.12*np.sin(np.arange(3*n)*2.1)),6,'root')
        if lv<2: [hel(Q[-1-k],unit(rg.normal(0,1,3)+[0,0,.5]),r*.72,lv+1) for k in range(2)]
    for i in range(5): hel(A2(i*1.26)*.05-[0,0,.02],unit(A2(i*1.26)*.5+[0,0,1.]),.021,0)
    b.close(); b.kind('puff') # dust puffs: soft globes on hairs, they lean from the lamp
    for i in range(9): a=i*2.4; r=.055*math.sqrt(i); H=rg.uniform(.06,.24); Q=path([A2(a)*r-[0,0,.02],A2(a)*r*1.15+[0,0,H*.5],A2(a)*r*1.4+[0,0,H]],6); b.tube('puff',Q,np.linspace(.006,.004,6),4,'root'); b.ball('puff.ball',Q[-1]+[0,0,.02],rg.uniform(.022,.05),12,8,'root',1.,(1,1,.9))
    b.close(); b.kind('shelf') # shelf lichen, on walls: stands out along z
    for i in range(7): a=[-.9,-.4,.1,.6,1.1,-.1,.4][i]; c=np.array([a*.35,(i%3-1)*.16,-.02]); R=rg.uniform(.09,.20); v=np.linspace(0,1,7)[:,None]; A=np.linspace(-1.5,1.5,21)[None]; P=np.stack([c[0]+R*v*np.sin(A),c[1]+.02*np.sin(A*7)*v**2+.10*R*v**2,c[2]+R*v*np.cos(A)*1.1],-1); b.sheet('shelf',P,.020*(1-.7*v)*np.ones_like(A),'root',1.,np.stack(np.broadcast_arrays(v,(A*2)%1),-1))
    b.close(); b.kind('lantern') # hang down on threads and breathe light
    for i in range(6): a=i*2.4; r=.09*math.sqrt(i); L=rg.uniform(.35,1.3); p=A2(a)*r; b.tube('lantern',np.stack([p+[0,0,.05],p+[.01,0,-L*.5],p-[0,0,L]]),np.array([.0055,.0035,.0035]),4,'root'); t=np.linspace(0,1,9); b.tube('lantern.bell',np.stack([0*t+p[0],0*t+p[1],-L+.02-.13*t],1),.045*np.sin(np.clip(t*.86+.06,0,1)*pi)**.7+.003,10,'root'); [b.tube('lantern',np.stack([p+A2(k*1.57)*.018-[0,0,L+.10],p+A2(k*1.57)*.034-[0,0,L+.17],p+A2(k*1.57)*.026-[0,0,L+.25]]),np.array([.0035,.0025,.001]),3,'root') for k in range(4)]
    b.close(); b.kind('spout') # a little mineral chimney with a crusted basin
    t=np.linspace(0,1,18); b.tube('spout',np.concatenate([np.stack([0*t,0*t,-.05+.75*t],1),np.array([[0,0,.66],[0,0,.5]])]),np.concatenate([(.30*(1-t)**1.6+.085)*(1+.10*np.sin(t*30)+.05*np.sin(t*70)),[.055,.04]]),16,'root')
    for i in range(3): v=np.linspace(0,1,5)[:,None]; A=np.linspace(0,2*pi,33)[None]; c=A2(i*2.2)*.42; R=.17-.03*i; P=np.stack([c[0]+R*(.6+.5*v)*np.cos(A),c[1]+R*(.6+.5*v)*np.sin(A),-.03+.09*v+.012*np.sin(A*7)*v],-1); b.sheet('spout',P,.020*np.ones_like(P[...,0]),'root',1.,np.stack(np.broadcast_arrays((A/6.283*4)%1,v),-1))
    b.close()
b.seat()
def paint(T):
    P=T.p.copy(); kd=np.concatenate([np.full(len(p['v']),b.kinds.index(p['kind'])) for p in b.parts])[b.f[b.fid[T.m]][:,0]]; P=P-np.array([b.off[k] for k in b.kinds],F)[kd]; T.p=P; s,t=T.s,T.t; big=fbm(P,2.2,3); med=fbm(P,8,5); fine=fbm(P,34,7,4); mic=fbm(P,110,9,2); d1,d2,ci=cell(P,30,3); g1,g2,gi=cell(P,75,13); wr=ridged(P,14,21,4); c=np.broadcast_to(hx('808080'),(len(P),3)).copy(); h=.0012*fine; ro=np.full(len(h),.55,F); em=0*h; tr=0*h; z=P[:,2]
    def K(n,col,hh=None,r=None,e=None,q=None):
        m=T.is_(n); c[m]=col[m]
        for a,v in((h,hh),(ro,r),(em,e),(tr,q)):
            if v is not None: a[m]=np.broadcast_to(np.asarray(v,F),h.shape)[m]
    B=lambda x:np.broadcast_to(hx(x),(len(P),3)).copy()
    if W=='tarn':
        x=mix(B('3e4a1a'),hx('7a6a24'),ss(.1,.95,t+.3*med)); vn=np.exp(-(s/.13)**2); x=lay(x,'a88a34',vn*.5); x=lay(x,'2a3010',ss(.1,.6,fbm(P*np.array([1,1,.15],F),20,31))*.5); x=lay(x,'b09a5a',ss(.86,1.,s)*.5); K('ribbon',x,.002*vn+.0012*np.sin(s*24),.30,None,.85-.4*vn); K('ribbon.root',lay(B('4a3a1c'),'1a140a',ss(0,.5,med)),.003*wr,.6)
        x=mix(B('6a2a5a'),hx('c8883a'),ss(.2,1.,t+.25*big)); x=lay(x,'2a1020',ss(.32,.10,d1)*.7); x=lay(x,'f0c890',ss(.62,.72,t)*ss(.80,.72,t)*.6); K('tubes',x,-.006*ss(.4,.1,d1)+.002*wr,.55,None,.25)
        for n in('stones',): x=mix(B('3a3a36'),hx('6a6658'),ss(-.4,.5,big+.5*med)); x=lay(x,'8a5a6a',ss(.12,.5,fbm(P,5,41)+.3*fine)*ss(-.2,.5,T.n[:,2])*.65); x=lay(x,'c8b8a0',ss(.18,.10,g1)*(gi>.72)*.7); x=lay(x,'161614',ss(.35,.1,wr)*.6); K(n,x,.010*wr+.003*(1-g1)*(gi>.72)+.002*fine,.62)
        x=mix(B('b8472a'),hx('f0a050'),t); x=lay(x,'fff0d8',np.exp(-((s-.5)/.12)**2)*.6); K('cups',x,.004*np.cos(s*6.283),.4,None,.35); K('cups.in',lay(B('3a0f1e'),'e07a30',ss(.4,.1,d1)*.8),.003*(1-d1),.25,ss(.35,.12,d1)*.18,.4)
        x=mix(B('a89a34'),hx('d8c86a'),ss(-.3,.4,med)); x=lay(x,'4a4210',ss(.28,.08,d1)*.8); K('finger',x,-.005*ss(.35,.1,d1)+.0015*fine,.6,None,.2)
        K('lamps',mix(B('24343a'),hx('4a7a7a'),t),None,.3,None,.6); K('lamps.bulb',mix(B('6ae0c8'),hx('e8fff4'),ss(.3,.9,T.t)),None,.08,.35+.65*ss(.2,.9,T.t),.7); K('lamps.leaf',mix(B('1c3a3a'),hx('4a8a80'),t),.001*np.sin(s*20),.3,None,.8)
        rb=.5+.5*np.cos(s*6.283); gr=.5+.5*np.sin(t*42); x=mix(B('d8c4ac'),hx('9a5a48'),ss(.3,.7,gr+.3*med)*.6); x=lay(x,'f4e8da',rb*.4); K('shells',x,.003*rb+.0012*gr,.30)
        x=mix(B('7a1f3a'),hx('d85a4a'),ss(-.3,.5,med+big)); x=lay(x,'ffd8b0',ss(.24,.10,g1)*.8); K('fan',x,.0025*(1-g1),.5,ss(.2,.08,g1)*.12,.3)
        x=mix(B('7a3414'),hx('c8702a'),ss(-.3,.5,med+.5*big)); x=lay(x,'2a120a',ss(.4,.1,wr)*.7); x=lay(x,'e8b070',ss(.75,.95,wr)*.4); K('drip',x,.008*wr+.002*fine,.45,None,.1)
        x=mix(B('7aa0a8'),hx('d8f0f0'),ss(.2,.9,wr)); K('orchard',x,.002*wr,.10,.06+.25*ss(.2,.06,g1),.85); K('orchard.fruit',mix(B('f0d8a0'),hx('fff8e8'),ss(-.3,.4,med)),.001*med,.04,.35+.5*ss(-.2,.5,med),.9); K('orchard.leaf',mix(B('a8d8c8'),hx('e8fff8'),t),None,.12,.20*t,.95)
        la=np.maximum(np.exp(-((np.abs((s*16)%1-.5)-.5)/.16)**2),np.exp(-((np.abs((t*22)%1-.5)-.5)/.16)**2)); x=mix(B('4a5a60'),hx('e8f0ee'),la); K('glass',x,.006*la,.25,.05*la,.8-.5*la); K('glass.rope',B('dfeae8'),None,.2,None,.7)
        rg_=.5+.5*np.cos(s*18*6.283); K('crinoid',mix(B('8a6a3a'),hx('e0c070'),rg_),.002*rg_,.45,None,.15); K('crinoid.arm',mix(B('d8a040'),hx('8a2a3a'),ss(.1,.9,s)),.001*np.cos(s*90),.45,None,.8)
        K('whip',mix(B('c8b0a0'),hx('8a4a5a'),ss(-.2,.4,med)),.001*fine,.5); K('whip.polyp',lay(B('f0e0d8'),'d06a7a',ss(-.1,.4,med)),None,.35,.10,.7)
        x=mix(B('d8d4c4'),hx('8a8a70'),ss(.9,.1,s)); x=lay(x,'c07a34',ss(.15,.5,med)*ss(.5,.0,s)*.7); K('worms',x,.0015*np.sin(s*160),.5); K('worms.plume',mix(B('7a0a14'),hx('f0343a'),ss(.1,1.,t)),.001*np.cos(s*40),.3,None,.75)
        x=mix(B('8a7a62'),hx('b8a88a'),ss(-.4,.5,med)); K('toadstool',x,.004*wr,.7); vein=np.exp(-((np.abs((t*4)%1-.5)-.5)/.12)**2); x=mix(B('a89878'),hx('6a5a4a'),s); x=lay(x,'e0d0b0',vein*.6); K('toadstool.cap',x,.004*vein+.002*fine,.65,None,.35)
        x=mix(B('c8bca0'),hx('8a7a5c'),ss(-.3,.5,big+.5*med)); x=lay(x,'3a3222',ss(.26,.06,g1)*.8); x=lay(x,'5a6a4a',ss(.2,.6,fbm(P,4,51))*.4); K('bones',x,-.004*ss(.3,.05,g1)+.002*wr,.6)
        gw=.5+.5*np.sin(s*70+med*3); x=mix(B('101318'),hx('2c3a52'),ss(-.2,.6,med)); x=lay(x,'8a94a0',gw*.18+ss(.0,.10,s)*ss(.2,.1,s)*.4); K('mussels',x,.002*gw,.22)
    else:
        x=mix(B('4a3a34'),hx('8a6048'),ss(-.4,.5,big+.4*med)); x=lay(x,'b06a40',ss(.2,.8,T.n[:,2])*ss(-.2,.4,med)*.5); x=lay(x,'1a1412',ss(.18,.07,d1)*(ci>.4)*.8); K('rubble',x,.007*wr-.006*ss(.2,.07,d1)*(ci>.4)+.002*fine,.8)
        ed=np.maximum(ss(.88,1.,np.abs(s*2-1)),ss(.90,1.,np.abs(t*2-1))); x=mix(B('d8b8a8'),hx('f4e8e0'),ss(-.3,.4,med)); x=lay(x,'b0604a',ss(.0,.5,big+.3*fine)*.45); x=lay(x,'ffffff',ed*.6); K('salt',x,.0015*np.floor((np.abs(s-.5)+np.abs(t-.5))*8)*.4+.0006*fine,.18,None,.7)
        x=mix(B('c8c4b0'),hx('f0ece0'),ss(-.3,.5,fbm(P*np.array([1,1,.3],F),14,61))); x=lay(x,'c89a5a',ss(.6,.0,t+.2*med)*.55); x=lay(x,'ffffff',ss(.90,1.,np.abs(s*2-1))*.6); K('selenite',x,.0016*np.sin(s*60)+.0008*fine,.10,.02,.85)
        x=mix(B('e0d4c0'),hx('b88a5a'),ss(.5,.0,s+.2*med)); K('straw',x,.0012*np.sin(z*90),.25,None,.6); K('straw.drop',B('e8f4ff'),None,.02,None,.95)
        for n in('tite','mite','curtain'): rr=.5+.5*np.sin(z*55+med*3); x=mix(B('b89a7a'),hx('e8dcc8'),ss(-.3,.5,med+.4*rr)); x=lay(x,'9a5230',ss(.05,.5,fbm(P*np.array([1,1,.25],F),7,71))*.7); x=lay(x,'5a3222',ss(.4,.1,wr)*.4); K(n,x,.004*rr+.004*wr,.28,None,.25 if n!='curtain' else .55)
        fv=np.exp(-((np.abs((t*12-s*2.)%1-.5)-.5)/.14)**2); K('frost',mix(B('b8d0e0'),hx('ffffff'),np.maximum(fv,ss(.7,1.,s))),.0015*fv,.3,.03,.85); K('hair',mix(B('d8ccb8'),hx('fffaf0'),s),.0012*np.sin(t*40),.35,None,.5)
        x=mix(B('e8dcc8'),hx('d8a080'),ss(.0,.5,med)); x=lay(x,'ffffff',ss(.3,.1,g1)*.6); K('helic',x,.003*(1-g1),.35,None,.4)
        K('puff',B('8a7a60'),None,.6,None,.4); x=mix(B('c8a878'),hx('f0dcb8'),1-g1); x=lay(x,'8a5a3a',ss(.0,.5,big)*.4); K('puff.ball',x,.006*(1-g1),.85,.06*ss(.3,.1,g1),.5)
        bd=.5+.5*np.sin(s*38+med*2); x=mix(B('3a5a4a'),hx('c0a050'),bd); x=lay(x,'e8d8a0',ss(.88,1.,s)); x=lay(x,'8a3a2a',ss(.1,.5,big)*.4); K('shelf',x,.004*bd+.002*wr,.6,ss(.85,1.,s)*.22,.35)
        K('lantern',mix(B('5a3a3a'),hx('c08a7a'),s),None,.4,.05,.6); rb=.5+.5*np.cos(T.t*8*6.283); x=mix(B('d86a2a'),hx('ffd890'),ss(.1,.9,s+.2*med)); x=lay(x,'8a2a1a',rb*.5); K('lantern.bell',x,.002*rb,.12,(.35+.6*ss(.2,.9,s))*(1-.45*rb),.8)
        ly=.5+.5*np.sin(z*70+med*4); x=mix(B('8a5a34'),hx('e0b870'),ly); x=lay(x,'c8d0a0',ss(.45,.65,z)*.6); x=lay(x,'3a1e14',ss(.35,.1,wr)*.6); K('spout',x,.006*ly+.004*wr,.4)
    return c,h,ro,em,tr
R=1024 if 'look' in sys.argv else 2048
_rig=b.rig
def rig(ao): # shade only: no bones
    o=b.o; me=o.data; mt=bpy.data.materials.new('SKIN_'+b.name); mt.use_nodes=True; me.materials.append(mt); kit._ORI[0]=True; kit.bake_ao([o],20,ao); ca=me.color_attributes.get('Col'); c=np.ones(len(me.loops)*4,F); ca.data.foreach_get('color',c); c=c.reshape(-1,4); c[:,1]=np.clip(b.st[b.f.ravel(),0],0,1); c[:,2]=np.clip(b.st[b.f.ravel(),1],0,1); c[:,3]=1; ca.data.foreach_set('color',c.astype(F).ravel()); me.color_attributes.active_color=ca
b.rig=rig; b.finish(paint,size=R,ao=.35)
if 'nolook' not in sys.argv:
    sh=[]
    for i,k in enumerate(b.kinds): p=np.concatenate([q['v'] for q in b.parts if q['kind']==k]); lo,hi=p.min(0),p.max(0); m=(lo+hi)/2; r=float(np.linalg.norm(hi-lo))*.5; sh.append((tuple(m+np.array([.62,.85,.42])*r*2.5),tuple(m),45))
    b.look(sh,res=(320,300),samples=12,sky=(.12,.20,.24) if W=='tarn' else (.26,.18,.14),sky_e=1.5); I=[Image.open(f'{S}bz_{b.name}{i}.jpg') for i in range(len(sh))]; w=Image.new('RGB',(320*6,300*(-(-len(I)//6)))); [w.paste(m,((i%6)*320,(i//6)*300)) for i,m in enumerate(I)]; w.save(S+f'beast_{b.name}.jpg',quality=88)
if 'look' not in sys.argv: b.export()
