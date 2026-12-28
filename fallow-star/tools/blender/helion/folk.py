"""The people of Aurelia, for a crowd: fourteen figures from the anatomy of human.py in three grades each, dressed as the city dresses.
Mesh FKnn_g. Col = (tint times ambient light, weight of jaw or lid); W = (bone, bone, mix, part/16): parts 0 skin 1 hair 2 upper cloth 3 trousers 4 outer cloth 5 shoes 6 as painted 7 trim. -> raw/hel_folk.glb"""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from kit import *; import kit
from sculpt import *; import human,time
from human import Head,Hand,Body,Y0,Z0,EY,ER
O=np.array((0,Y0,Z0)); GR=3
class Garb(Body):
    """the one-piece of human.py, plus an outer garment of any length: hem, how far it flares, how wide it stands open in front, sleeves or none"""
    def __init__(s,outer=None,**k): super().__init__(over=False,coat=False,**k); s.o=outer
    def pock(s,x,y,z): return 0*x
    def under(s,x,y,z):
        d=super().field(x,y,z)
        if not s.o: return d
        s.out(x,y,z); hem=s.o.get('hem',.5); return np.where(z>hem+.012,np.maximum(d,s.cl+.0055),d)
    def out(s,x,y,z):
        o=s.o; hem,flare,gap,sl,th=o.get('hem',.5),o.get('flare',1.),o.get('gap',.02),o.get('sleeve',True),o.get('th',0.); q=np.clip(z,hem,1.46); fl=ss(1.05,.50,z)*flare; w=np.maximum(q,.80); rx=s.rx(w).astype(F)+.018+th+.040*fl; ry=s.ry(w).astype(F)+.020+th+.038*fl; cy=s.fy(w).astype(F); an=np.arctan2(y,x); pl=1+fl*.06*np.sin(an*(7 if hem<.7 else 5)+noise(x,y,z,5,3)*2); u,v=np.abs(x)/(rx*pl),np.abs(y-cy)/(ry*pl); n=(u**2.3+v**2.3)**(1/2.3); c=(n-1)*np.minimum(rx,ry)*.9
        c=smin(c,ell(np.abs(x),y,z,(.074,.066,1.295),(.074,.066,.070)),.04); c=smin(c,rc(np.abs(x),y,z,(.045,-.034,1.505),(.160,-.026,1.430),.038,.048),.04)
        if sl: c=smin(c,s.arm(x,y,z)-.0075-th*.5,ss(1.300,1.375,z)*.06+.004)
        else: c=np.maximum(c,-(s.arm(x,y,z)-.004)); c=np.maximum(c,np.abs(x)-.172)
        dt,da,dl=s.torso(x,y,z),s.arm(x,y,z),s.leg(x,y,z); c=c+s.folds(x,y,z,dt,da,dl+9.)*.8+.0026*noise(x,y,z,13,8)
        if o.get('waist'): c=c+.012*np.exp(-((z-1.075)/.035)**2)*(da>.03)
        s.cl=c if sl else smin(c,s.arm(x,y,z)-.03,.02)
        if gap>0: c=np.maximum(c,np.maximum(gap+gap*2.6*fl+.030*ss(1.30,1.45,z)-np.abs(x-o.get('side',0.)),-y))
        elif gap==0: c=c+.0035*ss(.0045,.0,np.abs(x-o.get('side',.0)))*(y>0)*(z<1.44)
        c=smax(np.maximum(c,hem-z+.010*np.sin(an*3)),z-1.494+.34*np.maximum(np.abs(x)-.055,0),.022); rn=np.sqrt(x*x+(y+.022)**2)
        if o.get('hood'): h=ell(x,y,z,(0,-.105,1.475),(.115,.075,.062)); h=smin(h,rc(np.abs(x),y,z,(.075,-.06,1.49),(.045,.055,1.425),.026,.020),.03); c=np.minimum(c,np.maximum(h,.054-rn))
        else: # a stand collar
            h=np.maximum(np.abs(rn-.0625-.10*np.maximum(z-1.47,0))-.0042,np.maximum(z-1.522+.35*np.maximum(y-.02,0),1.45-z)); h=np.maximum(h,np.where(y>0,.010+o.get('gap',0)*.6-np.abs(x-o.get('side',0.)*.4),-1)); c=np.minimum(c,h)
        e=seg(np.abs(x),y,z,human.AR[1],human.AR[2])[0]; return np.maximum(c,np.where((e>.8)&(np.abs(x)>.17),(e-.965)*.254,-1))
def headhair(H,st):
    """a solid of hair on the skull: thickness by place, long hair as a curtain behind the ears"""
    kind={'short':'short','side':'short','crop':'buzz','bob':'back','long':'back','bun':'back','tail':'back','curl':'curl','grey':'short'}.get(st)
    def f(x,y,z):
        X,Y,Z=x,y-Y0,z-Z0; m=H.hair_mask(X,Y,Z,kind); c=H.core(X,Y,Z); a=np.abs(X); az=np.arctan2(X,Y); k=ss(-.002,.020,m); top=ss(.150,.215,Z)
        if st=='crop': t=.0040*k
        elif st=='curl': t=(.026+.010*top)*k+(.0075*noise(X,Y,Z,88,2)+.0035*noise(X,Y,Z,190,3))*k
        elif st in('short','grey'): t=(.0075+.011*top)*k+(.0040*noise(X,Y*.4,Z*.4,120,2)+.0016*noise(X,Y*.3,Z*.3,300,6))*k
        elif st=='side': t=(.0080+.017*top*ss(-.05,.03,X+.02))*k-.007*np.exp(-((X+.030)/.0045)**2)*top*(Y>-.02)+(.0036*noise(X*.4,Y*.5,Z,110,2))*k
        else: t=(.0095+.004*top)*k+(.0030*noise(X,Y*.4,Z*.3,130,2)+.0012*noise(X,Y*.3,Z*.2,320,6))*k
        d=np.maximum(c-t,-m*.8)
        if st in('bob','long'):
            lo=.004 if st=='bob' else -.150; sh=ss(.03,-.10,Z); up=ss(.095,.172,Z); rx=.083+.012*ss(.13,.02,Z)*(1 if st=='bob' else .7)+.03*sh*(st=='long')-.022*up; ry=.100+.010*ss(.13,.02,Z)-.016*up; r=np.sqrt((X/rx)**2+((Y+.012)/ry)**2); w=.0125+.0035*np.sin(az*17+Z*30)+.0014*np.sin(az*41); cu=np.abs(r-1)*.09-w; fr=(.044 if st=='bob' else .034-.6*np.maximum(.06-Z,0))-.045*ss(.085,.165,Z)-.010*ss(.05,.0,Z)*(st=='bob'); cu=smax(smax(cu,Y-fr,.012),np.maximum(lo+.012*np.sin(az*9)-Z,Z-.185),.008); d=smin(d,cu,.014)
        if st=='bun': d=smin(d,ell(X,Y,Z,(0,-.122,.172),(.040,.034,.038))+.0020*np.sin(np.arctan2(Z-.172,X)*3+np.sqrt(X*X+(Z-.172)**2)*260),.004)
        if st=='tail':
            q=None
            for p0,p1,ra,rb in(((0,-.098,.150),(0,-.128,.120),.016,.024),((0,-.128,.120),(0,-.140,.030),.024,.027),((0,-.140,.030),(0,-.132,-.090),.027,.010)): e=rc(X,Y,Z,p0,p1,ra,rb); q=e if q is None else smin(q,e,.01)
            d=smin(d,q+.0018*np.sin(X*330+Z*20),.006)
        return np.maximum(d,-(c+.004))
    return f
def scarf(H):
    def f(x,y,z):
        X,Y,Z=x,y-Y0,z-Z0; a=np.abs(X); c=H.core(X,Y,Z); n=noise(X,Y,Z,26,4)
        d=smin(c-.0125,ell(X,Y,Z,(0,-.030,.140),(.090,.108,.092)),.02); d=smin(d,ell(X,Y,Z,(0,-.010,-.030),(.082,.085,.060)),.06); d=d-.0022*(1-np.abs(np.sin(Z*95+n*3+a*20)))**2*ss(.10,.02,Z)-.0016*n
        face=np.sqrt((a/.0560)**2+((Z-.104)/.082)**2)-1; return np.maximum(np.maximum(d,-np.maximum(face*.06,-(Y-.012))),-.085-Z)
    return f
# ---------------------------------------------------------------- the fourteen
UNI=None
T=[ # head, hair, body, outer, extras
 dict(n='f1',h=dict(fem=1.,wide=.965,jaw=.85,nose=.93,brow=.62,cheek=1.12,lips=1.15,eye=1.06,neck=.93),st='bob',b=dict(sex='f'),o=None),
 dict(n='f2',h=dict(fem=1.,wide=.98,jaw=.88,nose=.88,brow=.60,cheek=1.12,lips=1.05,eye=.98,neck=.92),st='bun',b=dict(sex='f'),o=dict(hem=.66,flare=.35,gap=0,side=.055,waist=1)),
 dict(n='f3',h=dict(fem=1.,wide=.955,jaw=.84,nose=1.0,brow=.66,cheek=1.15,lips=1.30,eye=1.08,neck=.92),st='long',b=dict(sex='f'),o=dict(hem=.34,flare=1.15,gap=-1,waist=1)),
 dict(n='f4',h=dict(fem=1.,wide=.98,jaw=.88,nose=1.06,brow=.70,cheek=1.12,lips=1.42,eye=1.05,neck=.94),st='curl',b=dict(sex='f'),o=dict(hem=.56,flare=.9,gap=.022)),
 dict(n='f5',h=dict(fem=1.,wide=.96,jaw=.86,nose=.92,brow=.64,cheek=1.05,lips=1.1,eye=1.05,neck=.93),st='tail',b=dict(sex='f'),o=dict(hem=.88,flare=.15,gap=.008,hood=1,th=.006),pack=1),
 dict(n='f6',h=dict(fem=.9,wide=1.0,jaw=.94,nose=1.10,nlen=1.05,brow=.75,cheek=1.12,lips=.90,age=.95,fat=.3,neck=.96),st='grey',b=dict(sex='f',belly=.012),o=dict(hem=.80,flare=.2,gap=.024),sat=1),
 dict(n='f7',h=dict(fem=1.,wide=.97,jaw=.87,nose=1.02,brow=.70,cheek=1.1,lips=1.18,eye=1.08,neck=.93),st='scarf',b=dict(sex='f'),o=dict(hem=.30,flare=1.0,gap=-1)),
 dict(n='m1',h=dict(wide=1.0,jaw=1.02,nose=1.06,brow=1.02,lips=1.0,age=.15),st='short',b=dict(),o=None),
 dict(n='m2',h=dict(wide=1.02,jaw=1.05,nose=1.12,brow=1.12,lips=1.22,age=.25),st='crop',beard=.0036,b=dict(build=1.04),o=dict(hem=.72,flare=.2,gap=0,side=.05)),
 dict(n='m3',h=dict(wide=1.0,jaw=1.0,nose=1.18,nlen=1.06,brow=1.1,lips=.82,age=.95,cheek=1.15),st='grey',b=dict(belly=.010),o=dict(hem=.50,flare=.8,gap=.020)),
 dict(n='m4',h=dict(wide=1.0,jaw=.98,nose=1.05,brow=1.0,lips=1.25,age=.0),st='curl',b=dict(build=.98),o=dict(hem=.90,flare=.1,gap=.010,th=.004),sat=1),
 dict(n='m5',h=dict(wide=.99,jaw=1.0,nose=1.0,brow=.98,lips=.95,age=.1),st='side',b=dict(),o=dict(hem=.93,flare=.1,gap=.026,sleeve=False)),
 dict(n='m6',h=dict(wide=1.07,jaw=1.10,nose=1.2,brow=1.15,lips=.9,age=.6,fat=.6,neck=1.08),st='none',beard=.0060,b=dict(belly=.036,build=1.06),o=None),
 dict(n='k1',h=dict(fem=.7,wide=1.0,jaw=.84,nose=.80,brow=.5,cheek=.95,lips=1.1,eye=1.16,fat=.5,neck=.82),st='short',b=dict(sex='f',build=.96),o=dict(hem=.88,flare=.15,gap=.008,hood=1),kid=1,pack=1)]
CUT={'body':(4300,1100,250),'outer':(4000,1000,240),'head':(4600,560,90),'hair':(1700,330,70),'scarf':(1300,320,80),'hand':(620,90,14),'boot':(420,90,20),'bag':(420,110,24)}
def part(L,kind,name,f,lo,hi,h,mirror,rid,W,paint=None,keep=None,cuts=1):
    v,t=march(f,lo,hi,h,mirror); v,t=components(v,t,cuts)
    if keep is not None: k=keep(v); t=t[k[t].any(1)]; r=np.full(len(v),-1); q=np.unique(t); r[q]=np.arange(len(q)); v=v[q]; t=r[t]
    for g in range(GR): o=to_mesh(f'{name}_{g}',v,t,CUT[kind][g],f); L.append((g,o,rid,W,paint,f))
def light(F_,v,n):
    """how much sky a point sees: the field of the whole figure, sampled outward"""
    a=np.zeros(len(v)); wt=0
    r=np.random.default_rng(3); dirs=r.normal(size=(7,3)); dirs/=np.linalg.norm(dirs,axis=1,keepdims=True)
    for d,w in((.012,1.2),(.03,1.),(.07,.9),(.15,.7)):
        for u in dirs:
            q=n+u*.75; q=q/np.linalg.norm(q,axis=1,keepdims=True); p=v+q*d; e=F_(p[:,0].astype(F),p[:,1].astype(F),p[:,2].astype(F)); a+=w*np.clip(1-e/(d*.72),0,1); wt+=w
    return np.clip(1-a/wt*1.15,.06,1)
def person(i,c):
    t0=time.time(); H=Head(**c['h'],beard=c.get('beard',0),crop=0); B=Garb(outer=c['o'],seed=i*7+3,**c['b']); L=[]; fem=c['h'].get('fem',0)>.5; st=c['st']; fields=[H.skin,B.under]
    def wh(v): z=v[:,2]; return np.stack([0*z+3,0*z+4,ss(1.49,1.56,z)],1)
    def face(v):
        h=v-O; kind={'short':'short','side':'short','grey':'short','crop':'buzz','curl':'curl','none':'buzz','scarf':'back'}.get(st,'back'); red,hs,ins=H.paint(h,.8 if c.get('beard') else 0,kind); fl=np.clip(red*2,0,1)[:,None]; lip=ss(.52,.95,red)[:,None]; C=np.ones((len(v),3)); C=C*(1-fl)+C*np.array((1.05,.84,.79))*fl; C=C*(1-lip*.85)+np.array((.80,.52,.48))*lip*.85; k=(hs*(.45 if st=='none' else .92))[:,None]; C=C*(1-k)+np.array((.20,.155,.135))*k; C[ins]=.05
        a=np.abs(h[:,0])/H.k['wide']; y,z=h[:,1],h[:,2]; near=ss(.0285,.0200,a)*ss(.055,.080,y); jaw=(ss(.060,.030,z)*(1-near)+(z<.0470)*near)*ss(-.036,-.004,z+np.minimum(y-.055,0)*.35)*ss(-.004,.034,y)*ss(.066,.050,a); ex,ey,ez=EY; r=np.sqrt((a-ex)**2+(y-ey)**2+(z-ez)**2); q=(a-ex)/.0150; lid=ss(.0195,.0150,r)*ss(.0158,.0138,np.abs(a-ex))*ss(ey+.001,ey+.005,y)*ss(-.0008,.0012,z-ez-.0012*q)*ss(.0125,.0068,z-ez); return C,np.where(z>.085,lid,jaw)
    part(L,'head','head',H.skin,(-.115,-.115,1.420),(.115,.140,1.770),.0013,True,0,wh,face,(lambda v:v[:,2]>1.47))
    if st=='scarf': f=scarf(H); fields.append(f); part(L,'scarf','scarf',f,(-.13,-.16,1.42),(.13,.13,1.80),.0024,True,7,wh)
    elif st!='none':
        f=headhair(H,st); fields.append(f); lo=1.33 if st in('long','tail') else 1.50
        def whh(v):
            W=wh(v)
            if st in('long','tail'): m=v[:,2]<1.56; k=ss(1.34,1.56,v[:,2]); W[m]=np.stack([0*k+2,0*k+4,k],1)[m]
            return W
        part(L,'hair','hair',f,(-.13,-.20,lo),(.13,.12,1.82),.0022,False,1,whh)
    # eyes
    for g in range(2):
        for s in(-1,1):
            nr,na=((5,12),(2,7))[g]; C=np.array((s*EY[0]*H.k['wide'],EY[1]+Y0,EY[2]+Z0)); th=np.array((.0,.17,.24,.47,.55,1.45))[:nr+1] if g==0 else np.array((0,.45,1.4)); V_=[C+np.array((0,ER+.0006,0))]; K=[(.012,.012,.014)]
            for a in th[1:]:
                for j in range(na): b=j/na*2*pi; V_.append(C+np.array((math.sin(a)*math.cos(b),math.cos(a),math.sin(a)*math.sin(b)))*(ER+.0004)); K.append((.012,.012,.014) if a<.20 else (.16,.10,.065) if a<.5 else (.62,.59,.56))
            t=[(0,1+j,1+(j+1)%na) for j in range(na)]+[q for r in range(len(th)-2) for j in range(na) for q in((1+r*na+j,1+(r+1)*na+j,1+(r+1)*na+(j+1)%na),(1+r*na+j,1+(r+1)*na+(j+1)%na,1+r*na+(j+1)%na))]; V_=np.array(V_); t=np.array(t)[:,::-1]; o=to_mesh(f'eye{s}_{g}',V_,t,len(t),(lambda C:lambda x,y,z:np.sqrt((x-C[0])**2+(y-C[1])**2+(z-C[2])**2))(C)); L.append((g,o,6,wh,np.array(K),None))
    W2=lambda v:human.weights(B,v.astype(F))[0]
    if c['o']:
        fields.append(B.out); hid=lambda v:B.out(*v.T.astype(F))>-.010
        def wo(v):
            W,arm=human.weights(B,v.astype(F)); x,z=v[:,0],v[:,2]; lo=(z<.96)&~arm; W[lo]=np.stack([0*z,np.where(x>0,14,11),ss(1.0,.62,z)*.42],1)[lo]; return W
        part(L,'outer','outer',B.out,(-.36,-.26,c['o'].get('hem',.5)-.03),(.36,.26,1.56),.0042,False,4,wo)
        part(L,'body','body',B.under,(-.345,-.235,.095),(.345,.245,1.51),.0045,False,2,W2,None,hid,3)
    else: part(L,'body','body',B.under,(-.345,-.235,.095),(.345,.245,1.51),.0042,False,2,W2)
    # hands and shoes
    HD=Hand(); sc=.93 if fem else 1.; f0=HD.f_; v,t=march(f0,(-.075,-.065,-.195),(.045,.095,.056),.0021); wr=np.array((.264,.006,.888)); hv=[]
    for s in(1,-1):
        for g in range(GR):
            o=to_mesh(f'hand{s}_{g}',v*np.array((s,1,1)),t[:,::s],CUT['hand'][g],lambda x,y,z,s=s:f0(x*s,y,z)); q=co(o.data).astype(np.float64); N=normals(lambda x,y,z:f0(x*s,y,z),q); an=-.06*s; w=q*sc; w=np.stack([w[:,0]*math.cos(an)-w[:,2]*math.sin(an),w[:,1],w[:,2]],1)+wr*np.array((s,1,1)); o.data.vertices.foreach_set('co',w.astype(F).ravel()); o.data.update(); o.data.normals_split_custom_set_from_vertices(N.tolist())
            L.append((g,o,0,(lambda s:lambda v:np.stack([0*v[:,2]+(9 if s>0 else 6),0*v[:,2]+(10 if s>0 else 7),1-ss(.880,.925,v[:,2])],1))(s),'hand',None))
    v,t=march(human.boot,(.03,-.10,-.003),(.18,.18,.18),.0030); fields.append(lambda x,y,z:human.boot(np.abs(x),y,z))
    for s in(-1,1):
        for g in range(GR):
            o=to_mesh(f'boot{s}_{g}',v*np.array((s,1,1)),t[:,::s],CUT['boot'][g],lambda x,y,z,s=s:human.boot(x*s,y,z)); L.append((g,o,5,(lambda s:lambda v:np.stack([0*v[:,2]+(15 if s>0 else 12),0*v[:,2]+(16 if s>0 else 13),1-ss(.085,.150,v[:,2])],1))(s),None,None))
    skin_=B.out if c['o'] else B.under
    if c.get('pack'):
        bx=lambda x,y,z,c_,h,r:np.sqrt(sum(np.maximum(np.abs(p-q)-(e-r),0)**2 for p,q,e in zip((x,y,z),c_,h)))-r
        f=lambda x,y,z:smax(np.minimum(np.minimum(bx(x,y,z,(0,-.225,1.255),(.140,.072,.190),.050),bx(x,y,z,(0,-.305,1.185),(.105,.030,.095),.024)),np.maximum(np.maximum(skin_(x,y,z)-.0075,np.abs(np.abs(x)-.098)-.017),1.18-z)),-(skin_(x,y,z)-.0005),.003); fields.append(f); part(L,'bag','bag',f,(-.17,-.36,1.02),(.17,.20,1.56),.0040,True,7,lambda v:np.stack([0*v[:,2]+1,0*v[:,2]+2,ss(1.05,1.25,v[:,2])],1),None,None,3)
    if c.get('sat'):
        bx=lambda x,y,z,c_,h,r:np.sqrt(sum(np.maximum(np.abs(p-q)-(e-r),0)**2 for p,q,e in zip((x,y,z),c_,h)))-r
        f=lambda x,y,z:np.minimum(bx(x,y,z,(.232,-.030,.86),(.036,.130,.105),.026),np.maximum(np.maximum(np.maximum(skin_(x,y,z)-.0075,-(skin_(x,y,z)-.0005)),np.abs((x*.62+(z-1.20)*.78+.02))-.018),.90-z)); fields.append(f); part(L,'bag','bag',f,(-.24,-.26,.72),(.30,.22,1.54),.0046,False,7,lambda v:np.stack([0*v[:,2],0*v[:,2]+2,ss(1.0,1.25,v[:,2])],1),None,None,3)
    FA=lambda x,y,z:np.minimum.reduce([f(x,y,z) for f in fields]); res=[]
    AOP=[]; from scipy.spatial import cKDTree
    for g in range(GR):
        if g==1: tree_=cKDTree(np.concatenate([a for a,_ in AOP])); near_=np.concatenate([b for _,b in AOP])
        P=[e for e in L if e[0]==g]
        for _,o,rid,Wf,pt,f in P:
            me=o.data; v=co(me).astype(np.float64); me.update(); n=np.empty(len(me.vertices)*3); 
            if f is not None: n=normals(f,v)
            else: n=np.array([p.normal[:] for p in me.vertices])
            W=Wf(v); C=np.ones((len(v),3)); fw=np.zeros(len(v))
            if callable(pt): C,fw=pt(v)
            elif isinstance(pt,str): C=C*np.array((1.,.93,.90)); 
            elif pt is not None: C=pt[:len(v)] if len(pt)==len(v) else np.ones((len(v),3))*.4
            if rid==5: C=np.where(v[:,2:3]<.022,.35,1.)*C
            ao=np.ones(len(v))*.9 if rid==6 else light(FA,v,n) if g==0 else near_[tree_.query(v)[1]]; g==0 and rid!=6 and AOP.append((v,ao))
            if c.get('kid'): # a child: the head is bigger for the body, the limbs are not
                k=wh(v)[:,2]*(v[:,2]>1.42) if o.name[:4] in('head','hair','eye-','eye1') else 0*v[:,2]; p=np.array((0,0,1.52)); v=p+(v-p)*(1+.36*k[:,None]); me.vertices.foreach_set('co',v.astype(F).ravel()); me.update()
            me.color_attributes.new('Col','FLOAT_COLOR','POINT'); me.color_attributes.new('W','FLOAT_COLOR','POINT'); me.color_attributes['Col'].data.foreach_set('color',np.concatenate([np.clip(C*ao[:,None],0,1),fw[:,None]],1).astype(F).ravel()); me.color_attributes['W'].data.foreach_set('color',np.stack([W[:,0]/255,W[:,1]/255,np.round(np.clip(W[:,2],0,1)*255)/255,np.full(len(v),rid*16/255.)],1).astype(F).ravel()); me.color_attributes.active_color_index=0; me.materials.clear(); me.materials.append(mat('PLAIN_808080_.6'))
            if not me.uv_layers: me.uv_layers.new(name='UVMap')
        bpy.ops.object.select_all(action='DESELECT'); [e[1].select_set(True) for e in P]; bpy.context.view_layer.objects.active=P[0][1]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=f'FK{i:02d}_{g}'; o.data.name=o.name; res.append(o)
    print(c['n'],[len(o.data.polygons) for o in res],round(time.time()-t0,1),flush=True); return res
if __name__=='__main__':
    reset(); a=[x for x in sys.argv[1:] if x.startswith('t=')]; pick=[int(x) for x in a[0][2:].split(',')] if a else range(len(T)); ALL=[]
    for i in pick: ALL.append(person(i,T[i]))
    if arg('shot'):
        # a look at them: parts in plain colours, the light in the vertices
        COL=[(.60,.36,.24),(.05,.035,.03),(.10,.16,.30),(.10,.11,.13),(.42,.12,.10),(.05,.045,.04),(1,1,1),(.45,.36,.20)]; m=bpy.data.materials.new('v'); m.use_nodes=True; nt=m.node_tree; at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='S'; nt.links.new(at.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); nt.nodes['Principled BSDF'].inputs['Roughness'].default_value=.65
        for k,L in enumerate(ALL):
            for g,o in enumerate(L):
                me=o.data; n=len(me.vertices); c=np.empty(n*4,F); w=np.empty(n*4,F); me.color_attributes['Col'].data.foreach_get('color',c); me.color_attributes['W'].data.foreach_get('color',w); c=c.reshape(-1,4); w=w.reshape(-1,4); s=np.ones((n,4),F); s[:,:3]=c[:,:3]*np.array(COL)[np.round(w[:,3]*255/16).astype(int)]; me.color_attributes.new('S','FLOAT_COLOR','POINT').data.foreach_set('color',s.ravel()); me.materials.clear(); me.materials.append(m); me.polygons.foreach_set('material_index',np.zeros(len(me.polygons),np.int32)); o.location=(k*.85-(len(ALL)-1)*.425,-g*1.4*(-1 if not arg('far') else 1),0); o.hide_render=g>0 and not arg('lods')
        n=len(ALL); w_=n*.85
        if arg('face'): render(SCR+'/folk.jpg',(0,1.7+.62*n,1.62),(0,0,1.60),44,(1500,int(min(700,1500*.62/max(1,n*.6)))),48,sun=(50,0,150),sun_e=2.6,sky=(.7,.8,.9),sky_e=.8)
        else: render(SCR+'/folk.jpg',(0,8.2 if n>4 else 5.2,1.35),(0,0,.90),40 if n>4 else 38,(1500,560 if n>4 else 760),40,sun=(50,0,150),sun_e=2.6,sky=(.7,.8,.9),sky_e=.8)
    else: export('hel_folk',[o for L in ALL for o in L])
