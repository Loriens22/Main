"""The fire under the Copper: an iron basket of coals hung between its three legs, the feet it stands on nothing with, and heaps of suds. Metres, +Z up, the rim of the Copper at 0."""
from bigkit import *
import bigkit, random, numpy as np
from mathutils import Vector
from mathutils.geometry import convex_hull_2d
pi=math.pi; bigkit.SP[0]=1500; CI='castiron'; BR='brass'
rng=random.Random(41); RR=rng.uniform
L('hob'); p=P('HOB')
BOW=lambda r:-452+46*(max(0,r)/246)**2.4 # the bottom of the basket
# the bars: bent out of flat stock, some of them have sagged where it is hottest
for i in range(40):
    a=2*pi*i/40; s_=4*nz(math.cos(a)*2,math.sin(a)*2,0,1.,3); q=[]
    for k in range(9): t=k/8; r=26+222*t; q.append((r*math.cos(a+.01*nz(i,t*3,0,1.)),r*math.sin(a+.01*nz(i,t*3,0,1.)),BOW(r)-4-9*math.sin(t*pi)*(.4+.6*abs(s_)/4)))
    q+= [(256*math.cos(a),256*math.sin(a),-392),(262*math.cos(a),262*math.sin(a),-372)]; p.tube(q,3.4 if i%5 else 5.2,CI,7,smoothn=2)
    if i%5==0: p.lathe([(0,16),(3,14),(5.4,8),(3.4,2),(5.2,-1),(4.4,-5),(0,-6)],CI,12,c=(262*math.cos(a),262*math.sin(a),-368),cap=False)
for r,z,w in((64,-458,4.4),(136,-455,4.4),(204,-441,4.6),(254,-404,4.6),(262,-374,6.4)): p.torus((0,0,z),r,w,CI,96,8)
p.lathe([(0,-466),(20,-464),(28,-458),(27,-450),(0,-449)],CI,24,cap=False)
for i in range(3): # hung on the legs by a collar and a hook each
    a=2*pi*i/3+.9; x=lambda r,z:(r*math.cos(a),r*math.sin(a),z); p.torus(x(395,-374),31,5.5,CI,28,8); p.tube([x(262,-374),x(300,-368),x(340,-380),x(366,-374)],6.4,CI,9,smoothn=4); p.lathe([(0,8),(7,5),(8,0),(7,-5),(0,-8)],CI,14,c=x(366,-374),cap=False)
    # ball and claw, holding on to nothing whatever
    c=x(462,-668); p.lathe([(0,40),(16,37),(29,27),(38,12),(40,0),(38,-12),(29,-27),(16,-37),(0,-40)],'brass',32,c=c,cap=False)
    for k in range(4):
        b=a+pi/4+k*pi/2; w=lambda r,z,b=b:(c[0]+r*math.cos(b),c[1]+r*math.sin(b),c[2]+z); p.tube([w(6,58),w(26,46),w(41,24),w(45,2),w(39,-20)],10.5,CI,10,smoothn=5); [p.lathe([(0,9),(9,5),(11.5,0),(9,-5),(0,-9)],CI,12,c=w(r,z),cap=False) for r,z in((28,45),(44,18))]; p.lathe([(8,6),(8.6,0),(6,-9),(2.4,-19),(0,-23)],'oldbone#cbbfa0',12,c=w(39,-20),rot=(0,0,0),cap=False)
    p.lathe([(28,96),(30,80),(38,72),(36,60),(24,52),(0,50)],CI,24,c=c,cap=False)
# clinker that has run down through the bars and set
for i in range(26):
    a=RR(0,2*pi); r=RR(40,236); l=RR(10,44); x,y=r*math.cos(a),r*math.sin(a); z=BOW(r)-2; p.lathe([(0,6),(RR(4,8),2),(RR(3,6),-l*.3),(RR(2.4,4.4),-l*.6),(RR(3,5.4),-l*.86),(0,-l)],'PLAIN_3a2a22_.9_0_ember0',9,c=(x,y,z),cap=False)
# ---- the coals: broken, not cast. every one is the hull of a few points
def coal(p,c,s,m,k=0):
    n=rng.randrange(11,17); pts=[]
    for i in range(n):
        while 1:
            v=Vector((RR(-1,1),RR(-1,1),RR(-1,1)));
            if .5<v.length<1.05: break
        pts.append(v)
    Q=Euler((RR(0,6),RR(0,6),RR(0,6))).to_matrix(); sc=Vector((RR(.75,1.35),RR(.7,1.05),RR(.55,.85))); bm=bmesh.new(); vs=[bm.verts.new(Q@Vector((v.x*sc.x,v.y*sc.y,v.z*sc.z))*s) for v in pts]; r=bmesh.ops.convex_hull(bm,input=vs); [bm.verts.remove(v) for v in list(bm.verts) if not v.link_faces]
    bmesh.ops.dissolve_limit(bm,angle_limit=.16,verts=bm.verts[:],edges=bm.edges[:]); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=s*.075,segments=1,profile=.6,affect='EDGES',clamp_overlap=True)
    M=p.stack[-1]; mp={v:p.bm.verts.new(M@(v.co+Vector(c))) for v in bm.verts}
    for f in bm.faces:
        try: g=p.bm.faces.new([mp[v] for v in f.verts])
        except ValueError: continue
        g.material_index=p.mi(m); g.smooth=False; ax=max(range(3),key=lambda i:abs(f.normal[i])); u,w=((1,2),(0,2),(0,1))[ax]
        for l_,v in zip(g.loops,f.verts): l_[p.uv].uv=(v.co[u]/34,v.co[w]/34)
    bm.free()
H=lambda x,y:BOW(math.hypot(x,y))+62*max(0,1-(math.hypot(x,y)/250)**2)**.7+10*nz(x/70,y/70,0,1.,8) # how high they are heaped
# underneath and between them everything is one glow
p.grid(lambda u,v:(lambda r,a:(r*math.cos(a),r*math.sin(a),H(r*math.cos(a),r*math.sin(a))-9+7*nz(r*math.cos(a)/19,r*math.sin(a)/19,0,1.,5)))(236*v,2*pi*u),84,26,'PLAIN_3a2a22_.9_0_ember2',closed_u=True)
p.grid(lambda u,v:(lambda r,a:(r*math.cos(a),r*math.sin(a),BOW(r)+3+4*nz(r*math.cos(a)/17,r*math.sin(a)/17,0,1.,6)))(244*v,2*pi*u),84,20,'PLAIN_3a2a22_.9_0_ember2',closed_u=True,flip=True)
N=0
for ring in range(200):
    r=242*math.sqrt((ring+.5)/200); a=ring*2.39996; s=RR(13,21)*(1.12 if r>190 else 1); x,y=r*math.cos(a)+RR(-5,5),r*math.sin(a)+RR(-5,5); coal(p,(x,y,H(x,y)+s*.15),s,'PLAIN_3a2a22_.9_0_ember1'); N+=1
for i in range(120): # smaller stuff on top and in the gaps
    r=236*math.sqrt(RR(0,1)); a=RR(0,2*pi); s=RR(5,11); x,y=r*math.cos(a),r*math.sin(a); coal(p,(x,y,H(x,y)+RR(8,15)),s,'PLAIN_3a2a22_.9_0_ember1'); N+=1
for i in range(90): # what looks out between the bars from below
    r=236*math.sqrt((i+.5)/90); a=i*2.39996+1; s=RR(13,20); x,y=r*math.cos(a),r*math.sin(a); coal(p,(x,y,BOW(r)+s*.55),s,'PLAIN_3a2a22_.9_0_ember1'); N+=1
for i in range(7): # some that nobody has put on yet, black, on the rim
    a=RR(0,2*pi); coal(p,(238*math.cos(a),238*math.sin(a),-372+RR(0,8)),RR(16,22),'PLAIN_3a2a22_.9_0_ember0'); N+=1
print('  coals',N)
# a tin plate, put on the fender to keep whatever is on it warm
e_=P('PLATE',o=(-118,317,-477.8)); e_.lathe([(0,.55),(8.6,.5),(9.4,.7),(11.2,2.1),(15.2,3.0),(15.7,2.9),(15.75,2.6),(15.3,2.45),(11.4,1.5),(9.2,.0),(0,.0)],'enamel#f0ede2',72,cap=False); e_.torus((0,0,2.86),15.55,.42,'enamel#24407c',72,10)
for a_,r_,s_ in((.8,15.4,1.5),(3.9,14.2,1.0),(5.1,10.4,.8)): e_.lathe([(0,.07),(s_*.45,.06),(s_*.7,0)],'PLAIN_1a1614_.6_.3',11,c=(r_*math.cos(a_),r_*math.sin(a_),2.95 if r_>13 else 1.5),cap=False)
c=P('COL_FIRE') if not arg('look') else P('COL_FIRE',o=(0,0,900)); c.lathe([(0,-470),(140,-462),(236,-446),(266,-404),(266,-372),(200,-386),(110,-378),(0,-376)],CI,20,cap=False)
# ---- heaps of suds, for the top of the Copper
for k in range(3):
    L(f'suds{k}'); q=P(f'SUDS{k}'); r0=(34,24,15)[k]; hh=(17,14,10)[k]; g=np.random.default_rng(50+k); B=[]
    n=(620,430,270)[k]
    W_=lambda a:1+.20*np.sin(a*3+k)+.10*np.sin(a*5+2*k)
    for i in range(n): # evenly over the heap, small ones between big ones
        t=math.sqrt((i+.5)/n)*1.02; a=i*2.399963+g.uniform(-.10,.10); s=min(1.2*g.uniform(.03,1)**-.42,(5.6,4.6,3.4)[k])*(1.15-.3*t); z=hh*.86*math.sqrt(max(0,1-(t*.99)**2))+g.uniform(-.5,.9)-.35*s; r=r0*t*float(W_(a)); B.append((r*math.cos(a),r*math.sin(a),z,s))
    B.sort(key=lambda b:-b[3])
    def f(X,Y,Z,B=B):
        a=np.arctan2(Y,X); w=r0*.97*W_(a); d=(np.sqrt((X/w)**2+(Y/w)**2+(np.maximum(Z,0)/hh/.86)**2)-1)*hh*.7
        for x,y,z,s in B: e=np.sqrt((X-x)**2+(Y-y)**2+(Z-z)**2)-s; d=smin(d,e,.18)
        return d
    flesh(q,f,(-r0*1.5,-r0*1.5,-7),(r0*1.5,r0*1.5,hh+9),(.72,.6,.42)[k],'PLAIN_e8dccb_.3_0_foam',(20000,14000,9000)[k],8.)
bigkit.ANG.update(hob=(.55,-.8,.42),suds0=(.6,-.8,.5),suds1=(.6,-.8,.5),suds2=(.6,-.8,.5))
finish('hob',2,20,26.)
