"""Everything that grows, hangs or lies about in the deep places. flora.py tarn|mars [look]. One atlas for each world; each kind is a mesh of its own, standing at the origin (z up, hanging things point down)."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from limbs import *
import kit
W=[a for a in sys.argv if a in('tarn','mars','far','house')][0]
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
b=Garden('flora_'+W); b.bone('root',(0,0,0),(0,0,1)); rg=np.random.default_rng({'tarn':77,'mars':99,'far':55,'house':31}[W]); A2=lambda a:np.array([math.cos(a),math.sin(a),0.])
def leaf(part,p,d,up,L,Wd,curl=.3,rows=12,cols=5,wav=.1,th=.006,fr=3.,taper=.8,cup=.2): # a strap from p along d, bending towards up
    v=np.linspace(0,1,rows)[:,None]; q=np.linspace(-1,1,cols)[None]; d=unit(np.array(d,float)); up=unit(np.array(up,float)-d*np.dot(up,d)); sd=np.cross(d,up); sg=1. if curl>=0 else -1.; curl=max(abs(curl),1e-3); C=np.array(p,float)+d*L*(np.sin(v*curl)/curl)+sg*up*L*(1-np.cos(v*curl))/curl; curl*=sg; w=Wd*np.sin(np.clip(v*(1-.04)+.05,0,1)*pi*taper+.05*0)**.6*(1-.3*v); n=unit(up-d*v*curl*.5); P=C[:,None]+sd*(q*w)[...,None]+n[:,None]*((cup*w*q*q+wav*w*np.sin(v*fr*6.283+q*1.2))[...,None]); b.sheet(part,P,th*np.ones_like(w*q),'root',1.,np.stack(np.broadcast_arrays(np.abs(q),v),-1))
def rock(part,c,r,seed,sq=(1,1,.7),h=.16,tris=420,rough=.18,cut=5):
    r_=np.random.default_rng(seed); Nn=unit(r_.normal(0,1,(cut,3))); D=r*r_.uniform(.62,.95,cut); c=np.array(c,float)
    def f(x,y,z):
        X,Y,Z=(x-c[0])/sq[0],(y-c[1])/sq[1],(z-c[2])/sq[2]; d=np.sqrt(X*X+Y*Y+Z*Z)-r
        for i in range(cut): d=smax(d,X*Nn[i,0]+Y*Nn[i,1]+Z*Nn[i,2]-D[i],r*.10)
        return d+rough*r*.5*noise(x/r,y/r,z/r,1.6,seed)+rough*r*.18*noise(x/r,y/r,z/r,4.5,seed+1)
    R=r*1.25; b.sculpt(part,f,tuple(c-R*np.array(sq)-.02),tuple(c+R*np.array(sq)+.02),max(r*h,.012),tris,w='root')
if W=='house':
    ov=lambda part,c,d,up,L,Wd,cu=.5,r=4,k=3: leaf(part,c,d,up,L,Wd,cu,r,k,.04,.004,1.5,1.,.35)
    b.kind('hedge') # a hand's breadth of privet
    for i in range(8):
        a=i*2.4; q=.09*math.sqrt(i); d=unit(A2(a)*rg.uniform(.2,1.1)+[0,0,1.]); h=rg.uniform(.42,.78); T=path([A2(a)*q-d*.12,A2(a)*q+d*h*.5+rg.normal(0,.03,3),A2(a)*q+d*h],7); b.tube('hedge.twig',T,np.linspace(.016,.006,7),5,'root')
        for k in range(8):
            f=.12+.12*k; c=T[0]+(T[-1]-T[0])*f; e=np.cross(d,A2(a+k*1.6)); e=unit(e if np.linalg.norm(e)>.1 else A2(a+k)); [ov('hedge',c,e*sg+d*(.35+.5*f),d,rg.uniform(.15,.23)*(1.1-.3*f),rg.uniform(.050,.072),rg.uniform(.2,.9)) for sg in(-1,1)]
    b.close(); b.kind('hedge_far')
    for i in range(20): a=i*2.4; q=.12*math.sqrt(i); d=unit(A2(a)*rg.uniform(.3,1.4)+[0,0,.8]); leaf('hedge',A2(a)*q+[0,0,rg.uniform(.0,.35)],d,[0,0,1],rg.uniform(.30,.46),.13,.5,3,2,.0,.004,1.,1.,.2)
    b.close(); b.kind('lawn') # mown on Thursday
    for i in range(24): a=i*2.4; leaf('lawn',A2(a)*.075*math.sqrt(i),A2(a)*rg.uniform(.05,.45)+[0,0,1],A2(a),rg.uniform(.30,.62),rg.uniform(.013,.021),rg.uniform(.1,.7),6,3,.05,.003,2.,.62)
    b.close(); b.kind('lawn_far')
    for i in range(12): a=i*2.4; leaf('lawn',A2(a)*.11*math.sqrt(i),A2(a)*rg.uniform(.05,.4)+[0,0,1],A2(a),rg.uniform(.35,.6),.030,.3,3,2,.0,.003,1.,.62)
    b.close(); b.kind('daisy') # shut at night, mostly
    for i in range(6): a=i*1.05; leaf('daisy.leaf',(0,0,.01),A2(a)+[0,0,.35],[0,0,1],rg.uniform(.18,.26),.045,.6,7,4,.08,.004,2.,1.,.3)
    for j,(x,y,h,op) in enumerate([(.02,.0,.62,1.25),(-.13,.07,.40,.45),(.12,-.09,.30,.18)]):
        T=path([(x*.2,y*.2,-.02),(x*.6,y*.6,h*.5),(x,y,h)],8); b.tube('daisy.stem',T,np.full(8,.0095),5,'root'); c=T[-1]; b.ball('daisy.eye',c+[0,0,.012],.042,14,8,'root',1.,(1,1,.62))
        for r_ in(0,1): [leaf('daisy',c+A2(i*2*pi/17+r_*.18)*.026+[0,0,.004*r_],A2(i*2*pi/17+r_*.18)*op+[0,0,1.25-op],[0,0,1],.112-.012*r_,.0145,.35,5,3,.02,.0025,1.,1.,.3) for i in range(17)]
    b.close(); b.kind('clover')
    for i in range(7):
        a=i*2.4; q=.07*math.sqrt(i); h=rg.uniform(.16,.34); T=path([A2(a)*q,A2(a)*q*1.8+[0,0,h*.6],A2(a)*q*2.4+[0,0,h]],6); b.tube('clover.stem',T,np.full(6,.007),4,'root'); n_=4 if i==3 else 3
        for k in range(n_): g=a+k*2*pi/n_; leaf('clover',T[-1],A2(g)+[0,0,.25],[0,0,1],.115,.052,.35,6,5,.02,.004,1.,.72,.45)
    b.close(); b.kind('page') # it has come out of something
    def sheetp(part,c,a,w,h,cu,cv,lift):
        U,V_=np.meshgrid(np.linspace(-1,1,9),np.linspace(-1,1,11)); X=U*w; Y=V_*h; Z=.012+lift*(np.clip(U*cu+V_*cv,0,3)**2.2)+.02*np.sin(U*3+V_*2)+.015*(1-np.cos(V_*4)); ca,sa=math.cos(a),math.sin(a); P=np.stack([c[0]+X*ca-Y*sa,c[1]+X*sa+Y*ca,c[2]+Z],-1); b.sheet(part,P,.0025*np.ones_like(X),'root',1.,np.stack([(U+1)/2,(V_+1)/2],-1))
    sheetp('page',(0,0,0),.4,.30,.42,.8,.6,.13); sheetp('page',(.30,.22,.02),2.1,.30,.42,-.7,.7,.10); sheetp('page',(-.32,.20,.03),-.8,.30,.42,.2,-1.1,.12)
    b.close(); b.kind('button') # odd ones
    for i,(x,y,z,r,t1) in enumerate([(0,0,.03,.16,.1),(.24,.10,.03,.11,-.15),(-.20,.14,.05,.12,.5),(.02,-.24,.03,.09,.05),(-.10,-.02,.10,.10,.35),(.20,-.16,.03,.075,0)]):
        th=np.linspace(0,2*pi,29)[None]; pr=[(0,.0),(.10,.0),(.62,-.02),(.74,.10),(.92,.12),(1.0,.02),(.90,-.14),(0,-.14)]; R=np.array([q[0] for q in pr])[:,None]*r; H=np.array([q[1] for q in pr])[:,None]*r; P=np.stack([R*np.cos(th),R*np.sin(th),H+0*th],-1); c_,s_=math.cos(t1),math.sin(t1); P=np.stack([P[...,0]*c_-P[...,2]*s_+x,P[...,1]+y,P[...,0]*s_+P[...,2]*c_+z],-1); b.sheet('button.'+'abc'[i%3],P,.001*np.ones_like(P[...,0]),'root',1.,np.stack(np.broadcast_arrays(R/r,th/6.283),-1))
        for k in range(4 if i%2==0 else 2): g=k*(pi/2 if i%2==0 else pi)+.4; e=np.array([math.cos(g)*r*.24,math.sin(g)*r*.24,.012*r]); e=np.array([e[0]*c_-e[2]*s_+x,e[1]+y,e[0]*s_+e[2]*c_+z]); b.ball('button.hole',e,r*.085,8,5,'root',1.,(1,1,.4))
    b.close(); b.kind('thread') # a tangle, and the needle is in it
    t=np.linspace(0,26,240); b.tube('thread',np.stack([.26*np.sin(t*1.31+.4)*np.cos(t*.37),.24*np.cos(t*1.13)*np.cos(t*.29+1),.05+.05*np.sin(t*2.1)+.03*np.sin(t*.7)],1),np.full(240,.0085),5,'root'); b.tube('thread.pin',np.array([(-.42,-.10,.03),(-.1,-.02,.075),(.2,.05,.12),(.44,.11,.155),(.47,.118,.16)]),np.array([.002,.008,.010,.011,.004]),8,'root')
    b.close(); b.kind('web') # nobody has been up here with a broom
    for i in range(7):
        a=i*.9; e=A2(a)*rg.uniform(.35,.6); d=-rg.uniform(.35,.8); U=np.linspace(0,1,13)[:,None]; q=np.linspace(-1,1,5)[None]; C=np.stack([e[0]*(2*U[:,0]-1),e[1]*(2*U[:,0]-1),d*4*U[:,0]*(1-U[:,0])*(.7+.3*np.sin(U[:,0]*9+i))],1); w=.10+.16*np.sin(U*pi)**.7; sd=unit(np.cross(unit(np.array([e[0],e[1],0.])),[0,0,1.])); b.sheet('web',C[:,None]+sd*(q*w)[...,None]+np.array([0,0,1.])*(-.10*q*q*np.sin(U*pi))[...,None],.0015*np.ones_like(q*w),'root',1.,np.stack(np.broadcast_arrays(np.abs(q),U),-1))
    for i in range(9): a=i*2.4; q=.12*math.sqrt(i); h=rg.uniform(.4,1.1); b.tube('web.line',path([A2(a)*q,A2(a)*q+[.02,.03,-h*.5],A2(a)*q+[.05,.0,-h]],7),np.linspace(.004,.010,7),4,'root')
    b.close(); b.kind('coal') # still thinking about it
    for i,(x,y,r) in enumerate([(0,0,.21),(.28,.08,.13),(-.22,.17,.15),(-.10,-.26,.12),(.16,-.22,.10),(.36,-.12,.07),(-.34,-.06,.08)]): rock('coal',(x,y,r*.42),r,i+3,(1,.86,.8),.17,340 if r>.12 else 200,.12,9)
    b.close(); b.kind('match') # used
    for i,(x,y,a,L) in enumerate([(0,0,.3,.42),(.05,.12,1.9,.36)]): d=A2(a); t=np.linspace(-1,1,14)[:,None]; bn=np.clip(t-.1,0,1)**2*.22; Q=np.array([x,y,.024+.03*i])+d*t*L*(1-bn*.3)+np.array([0,0,1.])*bn*.6; b.tube('match',Q[:12],np.full(12,.020),4,'root'); b.ball('match.head',Q[-1],.036,10,7,'root',1.,(1,1,1.2)); b.tube('match.char',Q[9:],np.linspace(.019,.015,5),5,'root')
    b.close(); b.kind('crumb') # somebody has had a biscuit
    for i in range(11): a=i*2.4; q=.085*math.sqrt(i)*1.2; r=.13*rg.uniform(.35,1)*(1.35 if i==0 else 1); rock('crumb',(q*math.cos(a),q*math.sin(a),r*.5),r,i+40,(1,.9,.75),.2,260 if r>.09 else 130,.42,4)
    b.close(); b.kind('pea') # loose, in the frost
    for i,(x,y,z) in enumerate([(0,0,.09),(.19,.04,.08),(-.10,.17,.09),(-.17,-.08,.08),(.06,-.19,.09),(.02,.05,.25),(.30,-.14,.08),(-.30,.10,.08),(.14,.24,.08)]): r=.095*rg.uniform(.85,1.1); b.ball('pea',(x,y,z),r,16,10,'root',1.,(1,1,.96)); [b.spike('pea.frost',(x+r*math.cos(g)*.8,y+r*math.sin(g)*.8,z+r*.5),(x+r*math.cos(g)*1.35,y+r*math.sin(g)*1.35,z+r*rg.uniform(.7,1.3)),.014,(0,0,0),4,3,'root') for g in rg.uniform(0,6.28,5)]
    b.close(); b.kind('root') # it has found its way in
    for i in range(6):
        a=i*2.4; h=rg.uniform(.5,1.15); q=A2(a)*.05*i**.5; T=path([q+[0,0,.05],q+A2(a+1)*.10+[0,0,-h*.35],q+A2(a+2.2)*.05+[0,0,-h*.7],q+A2(a+.6)*.13+[0,0,-h]],16); b.tube('root_',T,np.linspace(.045,.006,16)*rg.uniform(.5,1.),7,'root')
        for k in range(7): f=3+int(k*1.7); c=T[f]; g=a+k*2.1; l=rg.uniform(.10,.28); b.tube('root_.hair',path([c,c+A2(g)*l*.5+[0,0,-l*.25],c+A2(g+.4)*l*.8+[0,0,-l]],6),np.linspace(.007,.002,6),4,'root')
    b.close(); b.kind('grape') # trodden round, not on
    for i in range(17): a=i*2.4; q=.055*math.sqrt(i)*1.25; z=.085+(.13 if i<5 else 0)+(.10 if i==0 else 0); b.ball('grape',(q*math.cos(a)*1.4-.03,q*math.sin(a),z),.078*rg.uniform(.85,1.1),14,9,'root',1.,(1,1,1.12))
    b.tube('grape.stem',path([(-.02,0,.30),(-.18,.03,.36),(-.34,-.03,.28),(-.46,.04,.10)],10),np.linspace(.013,.020,10),6,'root'); [leaf('grape.leaf',(-.30,-.02,.31),A2(2.6+g)+[0,0,.1],[0,0,1],.26-.05*abs(g),.095,.5,7,5,.14,.004,2.5,.9,.2) for g in(-1.5,-.75,0,.75,1.5)]
    b.close(); b.kind('milkcap') # a ring of them, each with its gills
    for i in range(9):
        a=i*2.4; q=.085*math.sqrt(i)*1.5; h=rg.uniform(.16,.42); r=rg.uniform(.055,.115); T=path([A2(a)*q-[0,0,.02],A2(a)*q*1.1+[.01,0,h*.6],A2(a)*q*1.25+[0,0,h]],8); b.tube('milkcap.stem',T,np.linspace(r*.24,r*.17,8),8,'root'); th=np.linspace(0,2*pi,17)[None]; v=np.linspace(0,1,6)[:,None]; wv=1+.05*np.sin(th*3+i); R=r*np.sin(v*1.75)*wv; H=r*(.62*np.cos(v*1.65)-.16*np.exp(-(v/.22)**2)); c=T[-1]; tl=A2(a)*.25; X=R*np.cos(th); Y=R*np.sin(th); P=np.stack([c[0]+X,c[1]+Y,c[2]+H-X*tl[0]-Y*tl[1]],-1); b.sheet('milkcap',P,.002*np.ones_like(X),'root',1.,np.stack(np.broadcast_arrays(v,th/6.283),-1))
        [b.sheet('milkcap.gill',np.stack([np.array([[c[0]+math.cos(g)*r*f,c[1]+math.sin(g)*r*f,c[2]+r*(.36-.40*f**2)-r*f*(math.cos(g)*tl[0]+math.sin(g)*tl[1])-dz*r*.26*math.sin(f*2.9)] for f in(.18,.60,.95)]) for dz in(0,1)]),.0014*np.ones((2,3)),'root',1.) for g in np.linspace(0,2*pi,14)[:-1]]
    b.close(); b.kind('coral') # a coral that has never seen the sea
    def br(p,d,L,r,n):
        q=p+d*L; b.tube('coral',path([p,p+d*L*.5+rg.normal(0,.012,3),q],5),np.linspace(r,r*.72,5),6,'root')
        if n==0: b.ball('coral.tip',q,r*1.05,7,5,'root'); return
        for k in range(2 if n<3 else 3): br(q,unit(d+rg.normal(0,.42,3)+[0,0,.25]),L*rg.uniform(.62,.85),r*.72,n-1)
    for i in range(3): br(np.array([.05*math.cos(i*2.1),.05*math.sin(i*2.1),-.02]),unit(A2(i*2.1)*.5+[0,0,1]),.17,.034,3)
    b.close(); b.kind('rose') # thrown, and it missed
    T=path([(-.55,-.06,.03),(-.3,.02,.05),(-.05,.0,.06),(.16,0,.10)],14); b.tube('rose.stem',T,np.linspace(.013,.011,14),6,'root'); [b.spike('rose.stem',T[k],T[k]+np.array([.03,.045*(-1)**k,.02]),.008,(0,0,0),3,4,'root') for k in(2,4,6,8)]; [leaf('rose.leaf',T[5],[-.2*g,1.*g,.35],[0,0,1],.17,.055,.4,7,5,.1,.004,3.,1.,.3) for g in(-1,1)]; c=T[-1]; ax=unit(np.array([1.,0,.45])); e1=np.array([0,1.,0]); e2=np.cross(ax,e1)
    for r_ in range(4):
        for i in range(3+r_): a=i*2*pi/(3+r_)+r_*.7; o=e1*math.cos(a)+e2*math.sin(a); leaf('rose',c+o*(.008+.014*r_),ax*(1.1-.22*r_)+o*(.12+.34*r_),-o if r_<3 else o,.115+.016*r_,.050+.014*r_,.95 if r_<3 else .5,7,6,.05,.003,1.,.86,.5)
    b.close(); b.kind('jacks') # and one of them is always underfoot
    for i,(x,y,r) in enumerate([(0,0,.13),(.26,.12,.11),(-.18,.2,.12),(-.1,-.24,.11)]):
        q=np.linalg.qr(rg.normal(0,1,(3,3)))[0]; q=q if np.linalg.det(q)>0 else -q; c=np.array([x,y,r*.72])
        for k in range(3): b.tube('jacks',np.stack([c+q[k]*t*r for t in np.linspace(-1,1,7)]),np.array([.012,.016,.017,.019,.017,.016,.012]),7,'root'); [b.ball('jacks',c+q[k]*sg*r,.030,9,6,'root') for sg in(-1,1) if k<2]
    b.ball('jacks.ball',(.12,-.12,.12),.12,18,12,'root')
    b.close(); b.kind('feather') # out of a pillow, or off something
    for i,(x,y,a,L) in enumerate([(0,0,.3,.46),(.12,.20,2.2,.30)]):
        d=A2(a); sd=A2(a+pi/2); t=np.linspace(0,1,20); C=np.array([x,y,.02])+d*((t-.5)*2*L)[:,None]+np.array([0,0,1.])*(.16*L*np.sin(t*2.6)**2)[:,None]; b.tube('feather.quill',C,np.linspace(.010,.003,20),6,'root')
        for sg in(-1,1): U=np.linspace(.12,1,24)[:,None]; q=np.linspace(0,1,6)[None]; w=L*.36*np.sin(np.clip(U*1.02,0,1)*pi*.93)**.62*(1-.12*(np.sin(U*31+i)>.9)); base=np.stack([np.interp(U[:,0],t,C[:,k]) for k in range(3)],1); P=base[:,None]+(sd*sg)*(q*w)[...,None]+d*(q*w*.55)[...,None]+np.array([0,0,1.])*(.16*w*q*q)[...,None]; b.sheet('feather',P,.0015*np.ones_like(q*w),'root',1.,np.stack(np.broadcast_arrays(q,U),-1))
    b.close(); b.kind('fluff') # what collects
    for i in range(34): a=rg.uniform(0,6.28); q=unit(rg.normal(0,1,3))*[1,1,.62]; r=rg.uniform(.14,.30); t=np.linspace(0,rg.uniform(3,6.5),13); e=unit(np.cross(q,rg.normal(0,1,3))); f=np.cross(unit(q),e); b.tube('fluff',np.array([0,0,.19])+r*(np.cos(t)[:,None]*unit(q)+np.sin(t)[:,None]*e)*[1,1,.66]+f*(.05*np.sin(t*2.3))[:,None]*[1,1,.6],np.full(13,.0052),3,'root')
    b.close()
elif W=='far':
    b.kind('tuft') # short grass, chewed
    for i in range(15): a=i*2.4; leaf('tuft',A2(a)*.03*math.sqrt(i),A2(a)*rg.uniform(.15,.7)+[0,0,1],A2(a),rg.uniform(.25,.62),rg.uniform(.012,.024),rg.uniform(.3,1.4),9,3,.05,.003,2.,.92)
    b.close(); b.kind('seed') # a grass seed with its awn, lying where it fell
    t=np.linspace(0,1,18); Q=np.stack([-.45+.62*t,.03*np.sin(t*3),.09+.02*np.sin(t*4)],1); b.tube('seed',Q,.085*np.sin(np.clip(t*.93+.05,0,1)*pi)**.75,12,'root'); b.tube('seed.awn',path([Q[-1],Q[-1]+[.25,.02,.05],Q[-1]+[.55,.10,.16],Q[-1]+[.72,.30,.20]],14),np.linspace(.013,.003,14),5,'root'); [b.tube('seed.awn',path([Q[2]+A2(k)*.02,Q[2]+[-.10,.06*math.cos(k*1.3),.05*math.sin(k*1.3)],Q[2]+[-.20,.13*math.cos(k*1.3),.10*math.sin(k*1.3)-.02]],6),np.linspace(.005,.0015,6),3,'root') for k in range(9)]
    b.close(); b.kind('cabbage') # a cabbage that is an animal, more or less
    for r_,(n_,L_,W_,up_,cu) in enumerate([(7,.52,.21,.25,.55),(7,.44,.19,.62,-.25),(6,.34,.155,1.3,-.85),(5,.25,.12,2.6,-1.3)]):
        for i in range(n_): a=i*2*pi/n_+r_*.5; leaf('cabbage' if r_<2 else 'cabbage.in',A2(a)*.05*(1-r_*.15)+[0,0,.04+.03*r_],A2(a)+[0,0,up_],[0,0,1] if r_<2 else -A2(a)+[0,0,.3],L_,W_,abs(cu)*1.2,9,8,.20,.007,2.2+r_*.5,.80,.42)
    b.ball('cabbage.in',(0,0,.20),.10,14,9,'root',1.,(1,1,1.1)); b.tube('cabbage.root',path([(0,0,-.05),(0,0,.03),(0,0,.12)],5),np.array([.07,.055,.05,.05,.05]),9,'root')
    b.close(); b.kind('canes') # bean canes, tied at the top, and what climbs them
    for i in range(4): a=i*pi/2+.4; p0=A2(a)*.34+[0,0,-.05]; p1=np.array([0,0,1.62])-A2(a)*.06; t=np.linspace(0,1,12)[:,None]; b.tube('canes',p0+(p1-p0)*t,.0135*(1+.35*np.exp(-((((t[:,0]*6+.2)%1)-.5)/.07)**2)),7,'root'); th=np.linspace(0,9*pi,44); f=np.linspace(.0,.93,44)[:,None]; b.tube('canes.vine',p0+(p1-p0)*f+np.stack([np.cos(th)*.028,np.sin(th)*.028,0*th],1),np.linspace(.0085,.004,44),4,'root')
    for i in range(4):
        a=i*pi/2+.4; p0=A2(a)*.34; p1=np.array([0,0,1.62])
        for k in range(7): f=.10+.125*k; c=p0+(p1-p0)*f; q=a+k*2.4+rg.uniform(-.3,.3); [leaf('canes.leaf',c,A2(q+g)+[0,0,.12],[0,0,-1],.135-.006*k,.060,.9,5,3,.14,.003,1.,.9) for g in(-.9,0,.9)]; 
        for k in range(3): f=.32+.2*k; c=p0+(p1-p0)*f+A2(a+k)*.03; leaf('canes.pod',c,A2(a+k)*.35+[0,0,-1],A2(a+k),.17,.017,.35,6,3,.03,.013,2.,1.,.1); 
        for k in range(4): f=.40+.14*k; c=p0+(p1-p0)*f+A2(a+k*2)*.055+[0,0,.02]; [leaf('canes.flower',c,A2(g*2.1+k)+[0,0,.5],[0,0,-1],.036,.017,.9,4,3,.1,.002) for g in range(3)]
    b.torus('canes.vine',(0,0,1.555),.050,.010,16,6,'root') if hasattr(b,'torus') else b.tube('canes.vine',np.stack([.048*np.cos(np.linspace(0,14*pi,70)),.048*np.sin(np.linspace(0,14*pi,70)),1.53+.05*np.linspace(0,1,70)],1),np.full(70,.007),4,'root')
    b.close(); b.kind('marrow') # striped, enormous, entered for the competition
    t=np.linspace(0,1,22); A=np.linspace(0,2*pi,41)[None]; v=t[:,None]; R=.235*np.sin(np.clip(v*.95+.03,0,1)*pi)**.52*(1-.18*v)*(1+.055*np.cos(A*10)); b.sheet('marrow',np.stack([(-.50+1.04*v)*np.ones_like(A),.06*np.sin(v*3)+R*np.cos(A),.20+R*np.sin(A)*.92],-1),.006*np.ones_like(R),'root',1.,np.stack(np.broadcast_arrays((A/6.283*10)%1,v),-1)); b.tube('marrow.stem',path([(-.49,0,.21),(-.58,.03,.27),(-.68,-.02,.20),(-.80,.06,.05),(-1.0,-.05,.02)],14),np.linspace(.040,.017,14),7,'root')
    for i,(x,y,h_,a) in enumerate([(-.70,.05,.52,.8),(-.82,-.1,.62,3.6),(-.62,.10,.40,2.0),(-.95,.0,.46,5.0)]): Q=path([(x,y,.03),(x+.03,y+.02,h_*.6),(x+.05*math.cos(a),y+.05*math.sin(a),h_)],7); b.tube('marrow.stem',Q,np.linspace(.017,.010,7),6,'root'); [leaf('marrow.leaf',Q[-1],A2(a+g)+[0,0,.05],[0,0,-1],.27-.05*abs(g),.12,.8,9,7,.13,.004,2.4,.9,.3) for g in(-1.5,-.75,0,.75,1.5)]
    b.close(); b.kind('dahlia') # a flower made of tongues
    b.tube('dahlia.stem',path([(0,0,-.04),(.02,.01,.35),(-.02,.02,.70),(.02,.0,.92)],12),np.linspace(.020,.013,12),7,'root')
    for i in range(5): leaf('dahlia.leaf',(0.01,.01,.14+.13*i),A2(i*2.4)+[0,0,.5],[0,0,1],.24,.05,.8,8,5,.12,.004,3.,.92,.3)
    c=np.array([.02,0,1.0])
    for i in range(62): f=(i+.5)/62; z=1-1.72*f; a=i*2.39996; r=math.sqrt(max(0,1-z*z)); d=np.array([r*math.cos(a),r*math.sin(a),z]); leaf('dahlia',c+d*.045,d,[0,0,1] if z<.9 else [1,0,0],.085+.095*min(1,f*1.6),.020+.014*min(1,f*1.7),-.5+.2*f,5,4,.02,.0035,1.,.94,.75)
    b.close(); b.kind('leek') # white in the shank, a fan of straps above
    b.tube('leek',path([(0,0,-.05),(0,0,.2),(.005,0,.42),(.01,0,.55)],9),np.array([.050,.062,.060,.058,.057,.057,.058,.062,.060]),14,'root'); 
    for i in range(9): s_=-1 if i%2 else 1; leaf('leek.leaf',(s_*.02,(i-4)*.005,.44+.025*i),[s_*(.75-.055*i),(i-4)*.03,1.],[s_,0,0],.72-.03*i,.052,.7+.1*(i%3),13,5,.03,.005,1.,.86,.55)
    for i in range(16): a=i*.4; b.tube('leek.root',path([A2(a)*.03+[0,0,-.02],A2(a)*.10+[0,0,.02],A2(a+.3)*.18+[0,0,-.03]],5),np.linspace(.006,.002,5),3,'root')
    b.close(); b.kind('taper') # dips, hung up in pairs by the wick: hang down
    for i in range(5):
        a=i*1.3; c=A2(a)*(.05+.055*(i>0)*math.sqrt(i)); L_=rg.uniform(.45,.85); t=np.linspace(0,1,16); r=.034*(.55+.45*t**.5)*(1+.03*np.sin(t*40+i))+.010*np.exp(-((t-.97)/.05)**2); r[-1]*=.35; b.tube('taper',np.stack([c[0]+.008*np.sin(t*4+i),c[1]+0*t,-.16-L_*t],1),r,12,'root'); b.tube('taper.wick',path([c*.3+[0,0,.05],c*.8+[0,0,-.06],c+[0,0,-.17]],6),np.full(6,.0055),4,'root'); b.spike('taper',c+[0,0,-.15-L_],c+[0,0,-.24-L_],.012,k=6,n=4,w='root')
    b.close(); b.kind('stub') # a candle end in its own lake, still going
    v=np.linspace(0,1,8)[:,None]; A=np.linspace(0,2*pi,49)[None]; rr=.36*v*(1+.16*np.sin(A*3+1)+.09*np.sin(A*7)); b.sheet('stub',np.stack([rr*np.cos(A),rr*np.sin(A),.055*(1-v**4)*np.ones_like(A)],-1),.03*np.ones_like(rr),'root',1.,np.stack(np.broadcast_arrays(v,A/6.283),-1)); t=np.linspace(0,1,12); H_=.42; prof=np.r_[.125*(1+.35*(1-t)**4+.05*np.sin(t*17)),[.118,.098,.080,.055]]; zz=np.r_[H_*t,[H_+.012,H_-.012,H_-.045,H_-.055]]; b.tube('stub',np.stack([0*zz,0*zz,zz],1)+np.array([[0,0,1e-5*i] for i in range(16)]),prof,20,'root')
    for i in range(11): a=i*.60; l=rg.uniform(.12,.40); t2=np.linspace(0,1,9); b.tube('stub',np.stack([(.122+.010*np.sin(t2*3))*math.cos(a),(.122+.010*np.sin(t2*3))*math.sin(a),H_+.01-l*t2],1),.018*(.7+.5*t2**3),7,'root')
    b.tube('taper.wick',path([(0,0,.35),(.004,0,.42),(.016,0,.47)],5),np.full(5,.009),5,'root'); t=np.linspace(0,1,14); b.tube('stub.flame',np.stack([.016+.012*t,0*t,.445+.27*t],1),.056*np.sin(np.clip(t*.86+.10,0,1)*pi)**1.1*(1-t*.45)+.0015,12,'root')
    b.close(); b.kind('straw') # what ice is packed in
    for i in range(34): a=rg.uniform(0,6.28); c=np.array([*rg.normal(0,.17,2),rg.uniform(.01,.14)]); d=np.array([math.cos(a),math.sin(a),rg.uniform(-.12,.42)]); L_=rg.uniform(.22,.52); t=np.linspace(-1,1,7)[:,None]; Q=c+d*t*L_+np.array([0,0,-1.])*(t*t)*.05; Q[:,2]=np.maximum(Q[:,2],.005); b.tube('straw',Q,.0095*(1+.5*np.exp(-((((t[:,0]+i*.3)%.8)-.4)/.05)**2)),6,'root')
    b.close(); b.kind('icicle') # hang down
    for i in range(7): a=i*2.4; r=.055*math.sqrt(i); L_=(1.15 if i==0 else rg.uniform(.25,.8)); t=np.linspace(0,1,18); b.tube('icicle',np.stack([r*math.cos(a)+.01*np.sin(t*5+i),r*math.sin(a)+.01*np.cos(t*5),.06-L_*t],1),(.062*(1-t)**.75+.003)*(1+.10*np.sin(t*44+i)),10,'root')
    b.close(); b.kind('bunny') # fluff, hair, and somebody's thread, rolled up by the draught
    fl=np.random.default_rng(3)
    def fz(x,y,z): d=np.sqrt((x/1.25)**2+(y/.95)**2+((z-.30)/.88)**2)-.27; return d+.12*noise(x,y,z,3.2,5)+.075*noise(x,y,z,8.,6)+.050*noise(x,y,z,19.,7)
    b.sculpt('bunny',fz,(-.52,-.45,-.05),(.52,.45,.72),.018,3000,w='root')
    for i in range(52): o=unit(fl.normal(0,1,3)); u_=unit(np.cross(o,fl.normal(0,1,3))); w_=np.cross(o,u_); c=np.array([0,0,.30]); th=np.linspace(0,fl.uniform(2,6),11); r=fl.uniform(.25,.42); P_=c+(u_*np.cos(th)[:,None]+w_*np.sin(th)[:,None])*r*(1+.18*np.sin(th*2.3+i))[:,None]+o*fl.uniform(-.16,.16); P_[:,2]=np.maximum(P_[:,2],.008); b.tube('bunny.hair' if i%7 else 'bunny.thread',P_,fl.uniform(.0014,.0028) if i%7 else .0052,3,'root')
    b.close(); b.kind('pin') # a dressmaker's pin, standing where it was dropped
    d=unit(np.array([.18,.05,1.])); b.tube('pin',np.stack([d*x for x in np.linspace(-.06,1.0,8)]),np.array([.0095]*7+[.0095]),10,'root'); b.ball('pin.head',d*1.035,.050,22,14,'root')
    b.close(); b.kind('balloon') # three on a string, tied to a brick
    b.ball('balloon.brick',(0,0,.04),.06,12,8,'root',1.,(1.5,.8,.7))
    for i in range(3):
        a=i*2.1; top=A2(a)*(.16+.02*i)+[0,0,.78+.13*i]; b.tube('balloon.string',path([(0,0,.07),A2(a)*.03+[0,0,.35],top-[0,0,.20]],12),np.full(12,.0022),3,'root'); t=np.linspace(0,1,16); b.tube('balloon'+str(i),np.stack([top[0]+0*t,top[1]+0*t,top[2]-.165+.34*t],1),.128*np.sin(np.clip(t*.97+.02,0,1)*pi)**.62*(.72+.36*t)+.002,18,'root'); b.spike('balloon'+str(i),top-[0,0,.155],top-[0,0,.20],.020,k=8,n=4,w='root')
    b.close(); b.kind('plume') # a feather off something the size of a barn
    m_=52; t=np.linspace(0,1,m_); Q=np.stack([-.55+1.15*t,.05*np.sin(t*2.6),.03+.10*np.sin(t*pi)+.03*t],1); b.tube('plume.quill',Q[::3],np.linspace(.013,.002,18),6,'root')
    for s_ in(-1,1): q=np.linspace(0,1,7)[None]; g=t[:,None]; wd=(.175 if s_>0 else .110)*ss(.17,.30,g)*(1-ss(.72,1.02,g)**1.6)**.6; cut=1-.55*np.maximum(ss(.93,1.,np.sin(g*31+s_*2)),ss(.96,1.,np.sin(g*47+1))); P=Q[:,None]+np.stack([.16*q*wd/.15*1.1,s_*q*wd*cut,.05*np.sin(q*2.6)*wd/.15],-1); b.sheet('plume',P[9:-1],.0032*np.ones((m_-10,7)),'root',1.,np.stack(np.broadcast_arrays(q,g[9:-1]),-1))
    Q=Q[::3]
    for i in range(12): a=i*2.4; leaf('plume.down',Q[3]+[.02*i-.1,0,.01],A2(a)+[0,0,.5],[0,0,1],.10,.010,.8,5,3,.2,.002)
    b.close()
elif W=='tarn':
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
    if W=='far':
        x=mix(B('2f4a16'),hx('9aa03c'),t); x=lay(x,'d8c878',ss(.75,1.,t)*.6); x=lay(x,'6a4a20',ss(.2,.6,med)*.4); K('tuft',x,.0015*np.sin(s*20),.4,None,.8)
        x=mix(B('8a6a30'),hx('e0c078'),ss(-.3,.5,fbm(P*np.array([.3,1,1],F),16,31))); x=lay(x,'4a2a1a',ss(.0,.4,big)*.5); K('seed',x,.003*wr,.5,None,.2); K('seed.awn',B('d8bc80'),.0006*fine,.5,None,.4)
        vn=np.maximum(np.exp(-((s-.0)/.07)**2),.6*np.exp(-((np.abs(((t*9-s*2.2)%1)-.5)-.5)/.13)**2)*ss(1.,.6,s)); x=mix(B('1f5a5c'),hx('6fae8e'),ss(.0,.9,t+.2*med)); x=lay(x,'c86aa8',ss(.62,1.,t+.25*s)*.9); x=lay(x,'e8f0d8',vn*.65); K('cabbage',x,.005*vn+.0015*fine,.34,None,.75-.5*vn); x=mix(B('d8e8b0'),hx('e07ac0'),ss(.35,1.,t+.2*s)); x=lay(x,'fff8f0',vn*.55); K('cabbage.in',x,.005*vn,.3,.05*ss(.5,1.,t),.85-.4*vn); K('cabbage.root',B('a89a70'),.002*wr,.6)
        x=mix(B('9a7a3a'),hx('d8bc70'),ss(-.4,.5,fbm(P*np.array([1,1,.2],F),20,33))); K('canes',x,.0015*wr,.45); K('canes.vine',mix(B('3a6a24'),hx('7a9a3a'),ss(-.2,.4,med)),.001*fine,.45,None,.4); vn2=np.maximum(np.exp(-(s/.09)**2),.5*np.exp(-((np.abs(((t*6-s*1.6)%1)-.5)-.5)/.14)**2)); x=mix(B('2a6a2a'),hx('8ab83c'),ss(-.3,.6,med+t*.4)); x=lay(x,'c8d880',vn2*.5); x=lay(x,'7a5a20',ss(.25,.6,big)*.5); K('canes.leaf',x,.002*vn2,.4,None,.85); bn=np.exp(-((np.abs((t*6)%1-.5))/.24)**2); K('canes.pod',mix(B('6a9a30'),hx('b8d060'),bn),.006*bn,.35,None,.6); K('canes.flower',mix(B('ff3a1a'),hx('ff8a5a'),t),None,.35,.12,.9)
        st_=ss(.25,.42,np.abs(s-.5)+.18*med); x=mix(B('e8d890'),hx('2a5a24'),st_); x=lay(x,'f0e8b8',ss(.12,.05,d1)*st_*.6); x=lay(x,'c8702a',ss(.72,1.,t)*.5); K('marrow',x,.003*fine-.002*st_,.22,None,.3); K('marrow.stem',mix(B('4a7a2a'),hx('8aa050'),ss(-.2,.5,med)),.003*wr,.5,None,.3); x=mix(B('2f6a30'),hx('86a848'),ss(-.3,.5,med+.4*t)); x=lay(x,'d0dca0',vn2*.45); x=lay(x,'e8ecd8',ss(.3,.5,fbm(P,18,37))*.45); K('marrow.leaf',x,.003*vn2,.5,None,.8)
        K('dahlia.stem',mix(B('3a5a2a'),hx('7a4a4a'),ss(-.2,.5,med)),.001*wr,.5,None,.3); K('dahlia.leaf',lay(mix(B('24522c'),hx('5a8a40'),t),'b8c880',vn2*.4),.002*vn2,.45,None,.8); x=mix(B('8a0a2a'),hx('ff5a3a'),ss(.05,.75,t)); x=lay(x,'ffd060',ss(.80,1.,t)*.85); x=lay(x,'5a0420',np.exp(-(s/.12)**2)*.35); K('dahlia',x,.0015*np.cos(s*22),.38,.06+.08*ss(.6,1.,t),.92)
        x=mix(B('f0ecd8'),hx('b8cc80'),ss(.28,.52,z+.04*med)); K('leek',lay(x,'8a9a50',.25*(.5+.5*np.sin(T.t*88))*ss(.2,.5,z)),.0012*np.sin(T.t*88),.25,None,.5); x=mix(B('a8c070'),hx('1f4a3c'),ss(.0,.45,t)); x=lay(x,'6a8a70',.35*(.5+.5*np.cos(s*50))); K('leek.leaf',x,.0014*np.cos(s*50),.3,None,.7); K('leek.root',B('d8ccb0'),None,.6,None,.5)
        x=mix(B('e0cc98'),hx('fbf2da'),ss(-.3,.5,med+.3*big)); x=lay(x,'b88a4a',ss(.1,.6,big)*.35); K('taper',x,.0018*fbm(P*np.array([1,1,.25],F),26,41)+.001*fine,.22,None,.75); K('taper.wick',B('3a2e24'),.001*fine,.8); K('stub',x,.003*med,.2,.10*ss(.25,.45,z),.8); K('stub.flame',mix(B('ff9a2a'),hx('fff6d8'),ss(.62,.50,z)),None,.5,1.,1.)
        x=mix(B('a8843a'),hx('f0d890'),ss(-.4,.5,med)); x=lay(x,'6a4a20',ss(.0,.5,big)*.4); K('straw',x,.0012*np.sin(T.t*44),.35,None,.35)
        x=mix(B('8ac0d8'),hx('f4fcff'),ss(-.3,.5,med+.4*wr)); K('icicle',x,.004*np.sin(z*60+med*2)+.002*wr,.07,None,.95)
        x=mix(B('4a4640'),hx('a89c90'),ss(-.4,.5,med+.5*fine)); x=lay(x,'7a6a78',ss(.0,.4,big)*.5); K('bunny',x,.010*med+.006*fine,.95,None,.25); K('bunny.hair',B('2a1a10'),None,.35); K('bunny.thread',mix(B('a83a30'),hx('3a6aa0'),(T.p[:,0]>0)*1.),.001*np.sin(t*400),.8)
        K('pin',B('d8d4c8'),None,.18); K('pin.head',mix(B('f0e4d8'),hx('d8b8c8'),ss(-.3,.4,big)),None,.10,None,.2)
        for i_,(q0,q1) in enumerate([('c81e2a','ff5a4a'),('e8b01e','ffe070'),('2a5ac8','7ab0f0')]): K('balloon'+str(i_),mix(B(q0),hx(q1),ss(.1,.9,t)),None,.10,.03,.95)
        K('balloon.string',B('e8e4d8'),None,.6); K('balloon.brick',lay(B('9a4a34'),'e0d8c8',ss(.1,.5,med)*.5),.004*wr,.85)
        brb=np.abs(((t*70+s*5)%1)-.5)*2; x=mix(B('e8e2d4'),hx('8a8078'),ss(.3,.9,s)*.5); bar=ss(.35,.55,.5+.5*np.sin(t*17)); x=lay(x,'3a342e',bar*.75); x=lay(x,'8a5a3a',ss(.86,1.,t)*.6); K('plume',lay(x,'5a5248',ss(.7,1.,brb)*.4),.0018*brb,.55,None,.7); K('plume.quill',B('e8dcc0'),None,.3,None,.4); K('plume.down',B('f4f0e6'),None,.8,None,.8)
    elif W=='tarn':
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
    if W=='house':
        vein=np.maximum(np.exp(-(s/.06)**2),.6*np.exp(-((np.abs((t*7-s*1.4)%1-.5)-.5)/.10)**2)); x=mix(B('1f3a1c'),hx('4a7030'),ss(-.4,.6,med+.5*big)); x=lay(x,'86a050',vein*.45); x=lay(x,'8a6a2a',ss(.55,.9,big+.3*fine)*.5); K('hedge',x,.003*(1-vein)+.0006*fine,.34,None,.55); K('hedge.twig',mix(B('4a3a24'),hx('7a6a44'),ss(-.3,.4,med)),.003*wr,.7)
        x=mix(B('2c4a1c'),hx('6a8a34'),ss(0.,.9,t)); x=lay(x,'c8b878',ss(.93,1.,t)*.9); x=lay(x,'1c3012',np.exp(-(s/.10)**2)*.4); K('lawn',x,.001*np.sin(s*30),.42,None,.6)
        K('daisy.leaf',mix(B('2a4a20'),hx('5a7a34'),ss(-.3,.5,med)),.002*wr,.5,None,.4); K('daisy.stem',mix(B('4a6a34'),hx('8a7a5a'),t),None,.6,None,.3); x=mix(B('fbf6ee'),hx('ffffff'),t); x=lay(x,'d86a8a',ss(.72,1.,t)*.65); K('daisy',x,.0006*np.sin(s*22),.45,.02,.8); x=mix(B('d89a18'),hx('ffd84a'),ss(.2,.8,.5+.5*np.sin(P[:,0]*700)*np.sin(P[:,1]*700))); K('daisy.eye',x,.003*np.sin(P[:,0]*700)*np.sin(P[:,1]*700),.6)
        x=mix(B('24502a'),hx('4a8040'),ss(-.4,.5,med)); x=lay(x,'b8d0a0',np.exp(-((t-.55-.12*s)/.07)**2)*.75); K('clover',x,.001*np.sin(s*20),.45,None,.55); K('clover.stem',mix(B('3a5a2c'),hx('7a6a4a'),t),None,.5,None,.3)
        ln=(np.abs((t*22)%1-.5)<.20)*(np.abs(s-.5)<.38)*(np.abs(t-.5)<.42); ws=(np.sin(s*74+np.floor(t*22)*3.7)>-.72)*(np.sin(s*31+np.floor(t*22)*1.9)>-.93); last=((np.floor(t*22)%7==3)&(s<.45)); x=mix(B('c8b488'),hx('e6d8b4'),ss(-.4,.4,big+.4*med)); x=lay(x,'8a6a3a',np.maximum(ss(.90,1.,np.abs(s*2-1)),ss(.92,1.,np.abs(t*2-1)))*.5+.3*ss(.35,.6,big)); x=lay(x,'2a2018',ln*ws*(1-last)*.82); K('page',x,.0006*med,.75,None,.5)
        for n,c1,c2 in(('a','b83a30','e06a50'),('b','2f5a8a','5a8ab8'),('c','e8dcc0','fff8e8')): x=mix(B(c1),hx(c2),ss(-.3,.5,big+.4*np.sin(s*40))); K('button.'+n,x,.0012*np.sin(s*60),.18,None,.2)
        K('button.hole',B('0c0a0a'),None,.9); st_=.5+.5*np.sin(s*900+t*12.6); K('thread',mix(B('9a2430'),hx('d85a5a'),st_),.0012*st_,.65,None,.35); K('thread.pin',mix(B('b8bcc4'),hx('f0f4f8'),s),None,.16)
        hl=(.5+.5*np.sin(s*60+med*6))*(.5+.5*np.sin(t*90+med*5)); K('web',mix(B('a8a49c'),hx('e8e4dc'),hl),.0004*hl,.8,.015,.85); K('web.line',mix(B('9a948a'),hx('d8d4cc'),med*.5+.5),None,.85,None,.6)
        ck=ss(.10,.0,d1)*(ci>.25); x=mix(B('141010'),hx('342c28'),ss(-.3,.5,big+.4*med)); x=lay(x,'9a948c',ss(.2,.9,T.n[:,2])*ss(-.1,.4,med)*.75); x=lay(x,'ff8a30',ck*(T.n[:,2]<.45)); K('coal',x,.006*wr-.007*ck+.002*fine,.85,ck*(.35+.65*(T.n[:,2]<.35)))
        x=mix(B('c8a468'),hx('e8cc94'),ss(-.4,.4,fbm(P*np.array([.3,.3,3],F),30,5))); K('match',x,.001*np.sin(t*60),.65,None,.2); K('match.char',mix(B('0e0c0a'),hx('3a3230'),ss(-.3,.4,med)),.004*wr,.9); K('match.head',mix(B('120c0c'),hx('4a2a24'),ss(-.2,.5,med)),.006*wr,.9)
        x=mix(B('b87c3a'),hx('e8bc78'),ss(-.4,.4,big+.6*med)); x=lay(x,'6a3a18',ss(.10,.0,d1)*(ci>.6)*.9); K('crumb',x,-.009*(1-g1)+.003*wr,.9,None,.25)
        x=mix(B('4a9a30'),hx('8ac850'),ss(-.3,.5,big+.3*med)); x=lay(x,'f0f8ff',ss(.0,.9,T.n[:,2]+.6*med)*.6); K('pea',x,.0025*wr,.3,None,.6); K('pea.frost',B('eaf4ff'),None,.3,.03,.9)
        x=mix(B('5a4028'),hx('a88458'),ss(-.3,.4,fbm(P*np.array([1,1,.2],F),16,3))); x=lay(x,'2a1a10',ss(.3,.1,wr)*.6); K('root_',x,.006*wr+.003*np.sin(z*60),.8,None,.2); K('root_.hair',mix(B('8a6a44'),hx('d8c098'),s),None,.8,None,.5)
        x=mix(B('2a0c24'),hx('6a1c3a'),ss(-.4,.5,big+.4*med)); x=lay(x,'a8a4c0',ss(-.1,.5,med+.3*fine)*.35); K('grape',x,.0006*fine,.22,None,.9); K('grape.stem',mix(B('5a5a2a'),hx('8a6a3a'),ss(-.3,.4,med)),.003*wr,.7); x=mix(B('5a3a18'),hx('9a5a24'),ss(-.4,.4,med)); x=lay(x,'3a5a24',ss(.0,.6,big)*.7); K('grape.leaf',x,.003*np.abs(np.sin(t*20+s*4)),.55,None,.5)
        rg_=.5+.5*np.sin(s*34+med*2.5); x=mix(B('c86a34'),hx('f0a060'),rg_); x=lay(x,'8a3a1c',np.exp(-(s/.18)**2)*.7); x=lay(x,'fff0d0',ss(.93,1.,s)*.8); K('milkcap',x,.0015*rg_+.0008*fine,.30,ss(.80,1.,s)*.10,.5); K('milkcap.gill',B('f4dcc0'),None,.6,.10,.8); K('milkcap.stem',mix(B('e8d0b0'),hx('c89068'),ss(.6,.0,s)),.001*np.sin(t*60),.5,None,.5)
        x=mix(B('b8a0c8'),hx('e8c8d8'),ss(0.,.5,z)); K('coral',x,.001*wr,.4,.04,.75); K('coral.tip',B('ffe8f0'),None,.3,.55,.9)
        K('rose.stem',mix(B('34502a'),hx('6a4a34'),s),.001*wr,.5,None,.2); x=mix(B('24401f'),hx('4a6a34'),ss(-.3,.5,med)); K('rose.leaf',x,.002*vein,.4,None,.4); x=mix(B('4a0410'),hx('b81c2c'),ss(.1,.95,t)); x=lay(x,'2a0208',ss(.4,.0,t)*.5); K('rose',x,.001*np.sin(s*16)+.0005*fine,.55,None,.55)
        K('jacks',mix(B('8a8e94'),hx('d8dce0'),ss(-.3,.4,med)),.001*wr,.22); x=mix(B('c03a34'),hx('e86a5a'),ss(-.3,.5,big)); x=lay(x,'f0e8d8',(np.abs(P[:,2]-T.o.kindz['jacks']-.12)<.02)*1. if hasattr(T,'o') and hasattr(T.o,'kindz') else 0*z); K('jacks.ball',x,.0008*fine,.55,None,.2)
        bb=.5+.5*np.sin(t*150-s*26); x=mix(B('c8c4bc'),hx('fffaf0'),bb*.5+.5*ss(-.2,.4,med)); x=lay(x,'6a5a4a',ss(.75,1.,t)*(np.sin(t*18)>0)*.7); K('feather',x,.0008*bb,.7,None,.75); K('feather.quill',mix(B('e8dcc0'),hx('b8a488'),s),None,.4,None,.4)
        K('fluff',mix(B('6a6460'),hx('b0a89c'),ss(-.4,.4,med)),None,.95,None,.4)
    return c,h,ro,em,tr
R=1024 if 'look' in sys.argv else 2048
_rig=b.rig
def rig(ao): # shade only: no bones
    o=b.o; me=o.data; mt=bpy.data.materials.new('SKIN_'+b.name); mt.use_nodes=True; me.materials.append(mt); kit._ORI[0]=True; kit.bake_ao([o],20,ao); ca=me.color_attributes.get('Col'); c=np.ones(len(me.loops)*4,F); ca.data.foreach_get('color',c); c=c.reshape(-1,4); c[:,1]=np.clip(b.st[b.f.ravel(),0],0,1); c[:,2]=np.clip(b.st[b.f.ravel(),1],0,1); c[:,3]=1; ca.data.foreach_set('color',c.astype(F).ravel()); me.color_attributes.active_color=ca
b.rig=rig; b.finish(paint,size=R,ao=.35)
if 'nolook' not in sys.argv:
    sh=[]
    for i,k in enumerate(b.kinds): p=np.concatenate([q['v'] for q in b.parts if q['kind']==k]); lo,hi=p.min(0),p.max(0); m=(lo+hi)/2; r=float(np.linalg.norm(hi-lo))*.5; sh.append((tuple(m+np.array([.62,.85,.42])*r*2.5),tuple(m),45))
    b.look(sh,res=(320,300),samples=12,sky=(.12,.20,.24) if W!='mars' else (.26,.18,.14),sky_e=1.5); I=[Image.open(f'{S}bz_{b.name}{i}.jpg') for i in range(len(sh))]; w=Image.new('RGB',(320*6,300*(-(-len(I)//6)))); [w.paste(m,((i%6)*320,(i//6)*300)) for i,m in enumerate(I)]; w.save(S+f'beast_{b.name}.jpg',quality=88)
if 'look' not in sys.argv: b.export()
