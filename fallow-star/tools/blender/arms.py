"""First-person right arm (the left one is its mirror image): bare hand in a flight-suit sleeve, and the pressure suit's sleeve with a separate glove.
Rest pose: arm hanging, wrist at the origin, fingers to -Z, palm to -X, thumb to +Y; elbow at z=.255, shoulder at z=.545.
Bones: 0 upper arm, 1 forearm, 2 hand, 3-5 thumb, 6-8 index, 9-11 middle, 12-14 ring, 15-17 little."""
from kit import *; import kit, figure as G
from sculpt import *; from human import Hand
H=Hand(); EL,SH=.255,.545; TH=[(-.010,.026,-.030),(-.0165,.0475,-.056),(-.0205,.0550,-.0800),(-.0245,.0580,-.0980)]
CH=[TH]+[H.joints(i)[0] for i in range(4)]
print('BONES',[[tuple(round(float(c),4) for c in p) for p in q] for q in CH])
def weights(c):
    """two bones per vertex: the nearest phalanx, blended across the joint it is close to"""
    c=c.astype(np.float64); n=len(c); x,y,z=c.T; W=np.zeros((n,4)); W[:,3]=1; up=z>-.0; b0=np.where(z>.16,0,1); W[:,0]=b0; W[:,1]=b0+1; W[:,2]=np.where(z>.16,ss(EL+.045,EL-.045,z),ss(.030,-.018,z)); W[z>EL+.05,2]=0
    best=np.full(n,1e9); fi=np.zeros(n,int); 
    for k,q in enumerate(CH):
        d=np.full(n,1e9)
        for a,b in zip(q[:-1],q[1:]): d=np.minimum(d,rc(x,y,z,a,b,.0,.0))
        m=d<best; best[m]=d[m]; fi[m]=k
    hand=z<.02
    for k,q in enumerate(CH):
        q=np.array(q,float); m=hand&(fi==k); s0=3+3*k; r=.010 if k else .013
        ax=[(b-a)/np.linalg.norm(b-a) for a,b in zip(q[:-1],q[1:])]; t=[(c-q[j])@ax[j] for j in range(3)]
        # knuckle: hand -> first phalanx, over a wider band; then the two inner joints
        k0=ss(-r*1.3,r*1.1,t[0]); w=np.stack([0*z+2,0*z+s0,k0,0*z+1],1); u=m&(z<.004 if k else True); W[u]=np.where((k0[:,None]>.0),w,np.stack([0*z+2,0*z+2,0*z,0*z+1],1))[u]
        for j in(1,2):
            kj=ss(-.0055,.0055,t[j]); w=np.stack([0*z+s0+j-1,0*z+s0+j,kj,0*z+1],1); u=m&(kj>0)&(t[0]>r*1.1); W[u]=w[u]
    lo=hand&(W[:,1]==2)&(z>-.018); W[lo]=np.stack([0*z+1,0*z+2,ss(.030,-.018,z),0*z+1],1)[lo]; return W
def rot(name,wf=weights): return name,wf
def sdf(name,f,lo,hi,h,tris,mats,pick,uvs,group,W=None,paint=None):
    v,t=march(f,lo,hi,h); v,t=components(v,t); o=to_mesh(name,v,t,tris,f); c=co(o.data); T=faces(o.data); dress(o,mats,pick(c,T),uvs(c,T)); return G.reg(group,o,(W or weights)(c),paint(c) if paint else None)
def tube_uv(r,tile): return lambda c,T:np.stack([wrap(np.arctan2(c[:,0],c[:,1])[T])*r,c[:,2][T]],2)/tile
one=lambda c,T:np.zeros(len(T),int)
def limb(ra,rb,rc_,off=0.):
    """forearm and upper arm as one soft tube"""
    def f(x,y,z): d=rc(x,y,z,(0,.0,.045),(0,.0,.12),ra+off,ra*1.10+off); d=smin(d,rc(x,y,z,(0,0,.12),(0,-.003,EL),ra*1.10+off,rb+off),.02); return smin(d,rc(x,y,z,(0,-.003,EL),(0,.004,1.05),rb*.98+off,rc_+off),.02)
    return f
def folds(x,y,z,amp,seed):
    a=np.arctan2(y,x); e=np.exp(-((z-EL)/.075)**2); w=np.exp(-((z-.085)/.05)**2)
    return amp*(.9*e*np.abs(np.sin(z*92+1.4*np.sin(a+seed)+.5*np.sin(a*2+z*30)))**.8+.75*w*np.abs(np.sin(z*120+1.8*np.sin(a*1.0+seed*2)))**.9+.45*np.sin(z*31+a*2+seed)*np.sin(a*3-z*18)+.35*noise(x,y,z,26,seed))
def bare():
    # hand
    f=lambda x,y,z:H.f_(x,y,z); q=lambda c:c.astype(np.float64)
    def paint(c):
        c=q(c); na=H.nails(*c.T); kn=np.zeros(len(c))
        for i in range(4):
            for e in H.joints(i)[0][:3]: kn=np.maximum(kn,.42*np.exp(-np.sum((c-np.array((e[0]+.007,e[1],e[2])))**2,1)/.0075**2))
        return (np.where(na>.5,.5+.42*na,np.clip(kn+.18*ss(-.02,-.07,c[:,2])*ss(.0,-.01,c[:,0]),0,1)*.5),0*kn,np.zeros(len(c),bool))
    sdf('hand_b',f,(-.075,-.065,-.195),(.045,.095,.058),.00115,9000,['FACE_c99470_e8c0a8_2a211c'],one,lambda c,T:np.stack([wrap(np.arctan2(c[:,0],c[:,1])[T])*.03,c[:,2][T]],2)/TILE['skin'],'BARE',None,paint)
    # sleeve: cloth shell, open at the cuff
    g=limb(.0395,.0505,.062)
    def sl(x,y,z): d=g(x,y,z)-folds(x,y,z,.0052,3); inn=rc(x,y,z,(0,0,-.1),(0,0,.085),.0350,.0335); return np.maximum(np.maximum(d,.042-z),-np.maximum(inn,z-.080))
    sdf('sleeve_b',sl,(-.085,-.085,.036),(.085,.085,.98),.0023,8500,['cloth#46584f'],one,tube_uv(.045,TILE['cloth']),'BARE')
    P=Part('bare_trim'); n=44
    # cuff: turned band with two rows of stitching and a snap tab
    P.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),.040+.030*v))(u*2*pi,.0432+.0022*math.sin(v*pi)**.4),n,6,'cloth#46584f',closed_u=True); P.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),.040+.004*math.sin(v*pi)))(u*2*pi,.0432-.0085*v),n,3,'cloth#3a4a42',closed_u=True,flip=True)
    for z in(.0445,.0655): P._sweep([(V((.0453*math.cos(a),.0453*math.sin(a),z)),.0006) for a in[i*pi/16 for i in range(32)]],'cloth#c08a3a',4,True,M.Identity(4))
    P.box((.0455,.012,.055),(.006,.034,.022),'cloth#3f5048',.002,2); P.cyl((.0495,.022,.055),.0052,.003,'steel',14,'x',.001)
    o=P.build(50); G.reg('BARE',o,weights(co(o.data)))
    # mission watch, worn on the left arm only
    W=Part('watch_t'); W.grid(lambda u,v:(lambda a:(( .0318+.0028*math.sin(v*pi)**.5)*math.cos(a)*.86+.001,(.0318+.0028*math.sin(v*pi)**.5)*math.sin(a)*1.05,.016+.018*(v-.5)))(u*2*pi),40,5,'canvas#3a352c',closed_u=True); W.cyl((.0315,0,.016),.0195,.010,'steel',30,'x',.002); W.cyl((.0368,0,.016),.0180,.0016,'PLAIN_0c0d0e_.4_0',28,'x'); W.torus((.0372,0,.016),.0182,.0017,'PLAIN_1d1c1a_.35_0',30,8,'x')
    for i in range(12): a=i*pi/6; W.box((.0378,.0148*math.sin(a),.016+.0148*math.cos(a)),(.0004,.0011,.0034 if i%3 else .0050),'EMIT_d8ffd8_1.2',0,rot=(-a,0,0))
    W.box((.0381,.0035,.0195),(.0004,.0014,.0100),'EMIT_d8ffd8_1.2',0,rot=(-.75,0,0)); W.box((.0383,-.0052,.0205),(.0004,.0010,.0145),'EMIT_d8ffd8_1.2',0,rot=(.85,0,0)); W.cyl((.0312,.0215,.016),.0028,.005,'steel',12,'y',.0006)
    o=W.build(50); G.reg('WATCH',o,weights(co(o.data)))
def suit():
    # sleeve: inflated fabric with a convoluted elbow, ending in the arm-side half of the wrist lock
    g=limb(.052,.062,.074); SF='suitfab#ddd5c3'; RB='ribfab#8f8674'
    def sl(x,y,z): e=np.exp(-((z-EL)/.050)**4); d=g(x,y,z)-folds(x,y,z,.0050,5)*(1-e)-e*(.0055+.0055*np.sin(z*300)); return np.maximum(np.maximum(d,.100-z),-np.maximum(rc(x,y,z,(0,0,-.1),(0,0,.16),.040,.040),z-.15))
    sdf('sleeve_s',sl,(-.10,-.10,.09),(.10,.10,.98),.0026,9500,[SF,RB],lambda c,T:((np.abs(c[T].mean(1)[:,2]-EL)<.056)).astype(int),tube_uv(.055,TILE['suitfab']/1.9),'SUIT')
    P=Part('suit_trim'); P.lathe([(.043,.088),(.0555,.088),(.0580,.0905),(.0580,.101),(.0555,.1035),(.0555,.112),(.050,.115),(.043,.115)],'steel',48,cap=False); P.lathe([(.0588,.0915),(.0605,.093),(.0605,.0985),(.0588,.100)],'PLAIN_2c4a78_.4_0',48,cap=False)
    for i in range(3): a=i*2*pi/3+.4; P.box((.0600*math.cos(a),.0600*math.sin(a),.107),(.008,.016,.010),'steel',.002,2,rot=(0,0,a))
    for z,m in((.160,'PLAIN_9a4f30_.8_0'),(.355,'PLAIN_9a4f30_.8_0')): P._sweep([(V(((.0615 if z<.3 else .0755)*math.cos(a),(.0615 if z<.3 else .0755)*math.sin(a),z)),.0045) for a in[i*pi/14 for i in range(28)]],'suitfab#9a4f30',8,True,M.Identity(4))
    P.tube([(.050,.030,.125),(.066,.036,.17),(.074,.034,.25),(.080,.030,.36),(.082,.026,.96)],.0055,'ribfab#4a4640',8,smoothn=5)
    o=P.build(50); G.reg('SUIT',o,weights(co(o.data)))
    # glove with its own half of the lock
    inf=.0046; f0=lambda x,y,z:H.f_(x,y,z)-inf; GL='suitfab#6a6254'
    def gl(x,y,z):
        d=f0(x,y,z); cuff=smin(rc(x,y,z,(0,0,.010),(0,0,.090),.036,.047),rc(x,y,z,(0,.0,.0),(0,0,.03),.034,.036),.01); w=np.exp(-((z-.034)/.026)**2); cuff=cuff-w*.0035*np.abs(np.sin(z*190+.6*np.sin(np.arctan2(y,x))));  d=smin(d,cuff,.012)
        for i in range(4): # stitched joints that keep the inflated fingers bendable
            for e in H.joints(i)[0][1:3]: d=d+.0011*np.exp(-((z-e[2])/.0022)**2)*(np.abs(y-e[1])<.012)*(x>-.012)
        d=d-.0006*noise(x,y,z,120,4); return np.maximum(d,z-.088)
    def pick(c,T): m=c[T].mean(1); return np.where((m[:,0]<-.0085)&(m[:,2]<-.034),1,0)
    sdf('glove',gl,(-.080,-.070,-.205),(.060,.105,.092),.00125,11000,[GL,'rubber'],pick,lambda c,T:np.stack([wrap(np.arctan2(c[:,0],c[:,1])[T])*.035,c[:,2][T]],2)/TILE['suitfab']*3.2,'GLOVE')
    K=Part('glove_trim'); K.lathe([(.040,.072),(.0515,.072),(.0545,.0745),(.0545,.0845),(.0520,.0872),(.040,.0872)],'steel',48,cap=False); K.lathe([(.0552,.0760),(.0572,.0775),(.0572,.0820),(.0552,.0835)],'PLAIN_a3180f_.4_0',48,cap=False)
    K.box((.0570,0,.0797),(.007,.020,.014),'steel',.002,2); [K.box((.0555*math.cos(a),.0555*math.sin(a),.0797),(.005,.010,.012),'steel',.0015,1,rot=(0,0,a)) for a in(1.2,2.4,3.7,5.0)]
    # back of the hand: strap with buckle, knuckle guard
    K.grid(lambda u,v:tuple(project(f0,[[.030*math.cos((u-.5)*2.6),.0445*math.sin((u-.5)*2.6),-.030-.016*v]],.0016)[0]),18,3,'canvas#8c8574'); q=project(f0,[[.05,.004,-.038]],.003)[0]; K.box(tuple(q),(.004,.020,.021),'steel',.0015,2)
    for i in range(4): e=H.joints(i)[0][0]; q=project(f0,[[e[0]+.03,e[1],e[2]+.002]],.0014)[0]; K.box(tuple(q),(.0055,.0150,.0190),'rubber',.0025,3,rot=(0,.12,0))
    o=K.build(50); G.reg('GLOVE',o,weights(co(o.data)))
if __name__=='__main__':
    reset(); ALLCOLS.clear(); G.OUT.clear(); random.seed(1); bare(); orient_all(); G.finish('arms',1.,[]); G.OUT.clear()
    me=bpy.data.objects['BARE'].data; ca=me.color_attributes['Col']; c=np.empty(len(me.loops)*4,F); ca.data.foreach_get('color',c); c=c.reshape(-1,4); mi=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('material_index',mi); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); sk=np.repeat(np.array([m.name.startswith('FACE') for m in me.materials])[mi],lt); c[sk,0]=.50+.50*c[sk,0]; ca.data.foreach_set('color',c.ravel()) # daylight reaches into the cuff
    suit(); orient_all(); G.finish('arms',1.,[]); export('p_arms') # one after the other, or the glove would shade the hand inside it
    if arg('shot'): pass
