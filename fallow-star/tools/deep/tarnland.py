"""Things that somebody very large left on the floor of the Low Field, and a few that we did. Metres. Everything of the giant's is twenty-three times what it would be in a kitchen. L_<name> holds one landmark; parts called N_... are not solid; A_... move."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from craftlib import *
import random; from mathutils import noise as mn; random.seed(11); reset(); ALL={}; CUR=[None]; R=random.uniform
W_='drowned@s4'; W2='drowned#cdbb98@s3'; IR='rustmetal@s4'; BR='verdigris@s4'; EN='enamel@s4'; EB='enamel#2f5488@s2'; BO='oldbone@s6'; CP='PLAIN_a8663a_.34_1'; DK='darkmetal'; ST='steel'
_bi=Part.__init__
def _reg(s,name,*a,**k): _bi(s,name,*a,**k); (ALL[CUR[0]][1].append(s) if CUR[0] and name!='tmp' else None)
Part.__init__=_reg
def L(name): i=len(ALL); e=empty('L_'+name,(i*400,0,0)); ALL[name]=(e,[]); CUR[0]=name
def P(name,o=(0,0,0),rot=(0,0,0)): return Part(name,ALL[CUR[0]][0],o,rot)
def nz(x,y,z,s=1.,k=0.): return mn.noise(V((x*s+k,y*s+k*1.7,z*s-k)))
def rock(p,c,s,m='rock#8a8578@s5',seed=0,n=18,e=3.2,rot=(0,0,0),amp=.10): # a hand-picked stone: squarish, worn
    c=V(c); s=V(s); Q=Euler(rot).to_matrix()
    def f(u,v):
        a=u*2*pi; b=(v-.5)*pi; q=V((math.cos(b)*math.cos(a),math.cos(b)*math.sin(a),math.sin(b))); L_=(abs(q.x)**e+abs(q.y)**e+abs(q.z)**e)**(1/e); q=q/L_; q=q*(1+amp*nz(q.x,q.y,q.z,1.6,seed*3.1)+amp*.4*nz(q.x,q.y,q.z,5.,seed)); return tuple(c+Q@V((q.x*s.x,q.y*s.y,q.z*s.z)))
    with p.look(tuple(c)): p.grid(f,n,max(6,n//2+2),m,closed_u=True,flip=False)
import numpy as np; from sculpt import march,to_mesh,co,faces,smin,smax,ell,rc,ss as sst,noise as sn
def flesh(p,f,lo,hi,h,m,tris,tile=None,mirror=False,mfn=None): # a sculpted surface, mapped from six sides
    v,t=march(f,lo,hi,h,mirror); ob=to_mesh("tmpf",v,t,tris); C=co(ob.data).copy(); T_=faces(ob.data).copy(); bpy.data.objects.remove(ob); base=m.split('#')[0].split('@')[0]; tl=tile or TILE.get(base,1.); M=p.stack[-1]; vs=[p.bm.verts.new(M@V(c)) for c in C.tolist()]; a,b,c=C[T_[:,0]],C[T_[:,1]],C[T_[:,2]]; n=np.cross(b-a,c-a); ax=np.abs(n).argmax(1); mid=(a+b+c)/3
    for i,q in enumerate(T_.tolist()):
        try: fc=p.bm.faces.new([vs[j] for j in q])
        except ValueError: continue
        fc.smooth=True; fc.material_index=p.mi(mfn(mid[i],n[i]) if mfn else m); k=ax[i]; u_,w_=((1,2),(0,2),(0,1))[k]
        for l_,j in zip(fc.loops,q): l_[p.uv].uv=(C[j][u_]/tl,C[j][w_]/tl)
def beam(p,a,b,w,h,m,seed=0,n=10,up=(0,0,1),wob=.03): # a sawn balk that has been under water a long time
    a,b=V(a),V(b); d=(b-a); ln=d.length; d/=ln; s=d.cross(V(up)).normalized(); u=s.cross(d)
    def f(q,v):
        t=q*4; i=int(t)%4; k=t-int(t); C=[(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]; x=C[i][0]+(C[i+1][0]-C[i][0])*k; y=C[i][1]+(C[i+1][1]-C[i][1])*k; r=1-.07*(abs(x)*abs(y))**6; o=a+d*(ln*v); g=1+wob*nz(v*ln*.35,x,y,1.,seed)*2; return tuple(o+s*(x*w/2*r*g)+u*(y*h/2*r*g))
    p.grid(f,16,n,m,closed_u=True); p._ends=None
    for v,sg in((0,-1),(1,1)):
        o=a+d*(ln*v); q=[o+s*x*w/2+u*y*h/2 for x,y in((-.9,-.9),(.9,-.9),(.9,.9),(-.9,.9))]; T=p.stack[-1]; vs=[p.bm.verts.new(T@x) for x in(q if sg>0 else q[::-1])]; fc=p.bm.faces.new(vs); fc.material_index=p.mi(m); t=TILE.get(m.split('#')[0].split('@')[0],1); [l.__getitem__(p.uv).__setattr__('uv',(i%3/3*w/t,i//2*h/t)) for i,l in enumerate(fc.loops)]
def turned(p,prof,m,c=(0,0,0),n=28): p.lathe(prof,m,n,c=c)
# ---------------------------------------------------------------- the slip under Oyelaran Station. World axes; origin where the boat lies
L('slip'); p=P('SLIP')
for sx in(-1,1):
    for sy in(-1,1):
        t0=V((sx*9.0,sy*11.5,6.6)); b0=V((sx*15.5,sy*18.5,-25)); p.tube([tuple(b0),tuple(t0),(sx*8.6,sy*11.1,9.5)],.62,'concrete#8d9488@s4',14); [p.torus(tuple(b0.lerp(t0,k)),.66,.10,IR,18,8,rot=(sy*.21,-sx*.20,0)) for k in(.25,.5,.75,.93)]; rock(p,(b0.x,b0.y,-23.4),(2.6,2.6,1.6),'concrete#7d8478@s5',sx+sy*2)
    for k in(.30,.68):
        a=V((sx*15.5,-18.5,-25)).lerp(V((sx*9,-11.5,6.6)),k); b=V((sx*15.5,18.5,-25)).lerp(V((sx*9,11.5,6.6)),min(1,k+.26)); p.tube([tuple(a),tuple(b)],.20,IR,8); a2=V((a.x,-a.y,a.z)); b2=V((b.x,-b.y,b.z)); p.tube([tuple(a2),tuple(b2)],.20,IR,8)
for sy in(-1,1): a=V((15.5,18.5*sy,-25)).lerp(V((9,11.5*sy,6.6)),.40); b=V((-15.5,18.5*sy,-25)).lerp(V((-9,11.5*sy,6.6)),.74); p.tube([tuple(a),tuple(b)],.20,IR,8); p.tube([(-a.x,a.y,a.z),(-b.x,b.y,b.z)],.20,IR,8)
def deck(x0,x1,y0,y1): p.box(((x0+x1)/2,(y0+y1)/2,6.55),(x1-x0,y1-y0,.9),'hull#6f7a74@s2',.06,2)
deck(-10,-3.6,-13,13); deck(3.6,10,-13,13); deck(-3.6,3.6,-13,-7.2); deck(-3.6,3.6,7.2,13)
for x in(-8.4,-5.2,5.2,8.4): p.box((x,0,6.0),(.28,25.4,.34),IR,.03,1)
for y in(-11,-8.2,8.2,11): p.box((0,y,5.96),(19.4,.28,.34),IR,.03,1)
q=[(-3.55,-7.15),(3.55,-7.15),(3.55,7.15),(-3.55,7.15)]; [p.tube([(*q[i],6.10),(*q[(i+1)%4],6.10)],.13,'paint#d9a21f',10) for i in range(4)]; [p.box((s*3.50,y,6.42),(.06,1.5,.10),'EMIT_ffd9a0_7') for s in(-1,1) for y in(-5.4,-1.8,1.8,5.4)]
for s in(-1,1): # cradle: two padded rails on four rods
    p.box((s*1.62,0,-1.28),(.26,6.2,.30),'paint#d9a21f',.05,3); p.box((s*1.44,0,-1.10),(.16,5.8,.26),'rubber',.06,3,rot=(0,s*.6,0)); [p.tube([(s*1.66,y,-1.2),(s*2.6,y*1.05,2.6),(s*3.3,y*1.1,6.2)],.055,ST,8) for y in(-2.7,2.7)]; [p.box((s*1.66,y,-1.1),(.34,.30,.42),DK,.04,2) for y in(-2.7,2.7)]
for y in(-2.7,2.7): p.box((0,y,-1.62),(3.4,.24,.30),'paint#d9a21f',.04,2)
for i in range(4): s=-1 if i%2 else 1; p.torus((s*3.75,(-4.2 if i<2 else 4.2),4.6),.62,.24,'rubber',26,12,'x'); p.tube([(s*3.75,(-4.2 if i<2 else 4.2),5.2),(s*3.7,(-4.2 if i<2 else 4.2),6.1)],.03,'PLAIN_8a7a52_.9_0',6)
[p.tube([(4.6,y,-3.5),(4.6,y,6.2)],.035,'paint#d9a21f',8) for y in(-6.0,-5.4)]; [p.tube([(4.6,-6.0,-3.3+i*.32),(4.6,-5.4,-3.3+i*.32)],.022,'paint#d9a21f',6) for i in range(30)]; p.tube([(4.6,-5.7,5.6),(3.9,-5.7,6.2)],.03,ST,6)
p.box((-4.3,-5.8,3.4),(.10,2.4,1.5),'PLAIN_2c3a34_.8_0',.03,2); [p.box((-4.24,-6.75+.17*(i%5)+(i//5)*.95-(0),3.75-(i//10)*.55),(.012,.035,.34),'PLAIN_e8e4d4_.9_0',0,1,rot=(R(-.08,.08),0,0)) for i in range(17) if i%5!=4]; [p.box((-4.24,-6.5+(k%2)*.95,3.75-(k//2)*.55),(.012,.75,.035),'PLAIN_e8e4d4_.9_0',0,1,rot=(.35,0,0)) for k in range(3)]; [p.tube([(-4.3,y,4.1),(-4.3,y,6.1)],.02,ST,6) for y in(-6.8,-4.8)]
for s in(-1,1): # floodlights
    with p.at(s*4.4,6.6,4.9,rx=.9,ry=s*.35): p.lathe([(.12,.30),(.30,.18),(.36,-.12),(.32,-.12),(.0,.16)],DK,20,cap=False); p.lathe([(0,-.02),(.31,-.08)],'EMIT_ffe6bc_14',20,cap=False)
    p.tube([(s*4.4,6.7,5.2),(s*4.4,6.8,6.1)],.04,ST,8)
c=P('N_cable',(0,0,0)); c.tube([(0,0,1.8),(0,0,9)],.035,ST,8); c.torus((0,0,1.9),.12,.03,ST,16,8,'x')
# ---------------------------------------------------------------- TEAL, bitten exactly in half
L('teal'); prof=[(.02,-3.42),(.34,-3.28),(.62,-2.66),(.86,-2.20),(1.06,-1.72),(1.19,-1.20),(1.25,-.62),(1.26,0),(1.26,.95),(1.245,1.30)]; from numpy import interp; rr=lambda y:float(interp(y,[a for _,a in prof],[a for a,_ in prof]))
TL='paint#2f8088@s4'
def cut(a,side): t=abs(math.sin(a*4.5+.3)); return .10*side+(-.42 if side>0 else .42)*0+side*(.05+.34*t**.6)+.08*math.sin(a*11)
def half(p,side):
    end=1.30 if side>0 else -3.42
    def f(u,v,o=0.):
        a=u*2*pi; y0=cut(a,side); y=y0+(end-y0)*v; r=rr(y)-o; lip=(1-min(1,v*9))**2; r+=lip*(.20*math.sin(a*4.5+.3)**2-.10); dn=.13*math.exp(-(math.hypot((a-2.75)*1.25,y-.95)/.34)**2) if side>0 else 0. # the dent by the left lamp
        return((r-dn)*math.cos(a),y,(r-dn)*math.sin(a))
    p.grid(lambda u,v:f(u,v),72,30,TL,closed_u=True,flip=side>0); p.grid(lambda u,v:f(u,v,.05),72,24,'cabin#6a6a60',closed_u=True,flip=side<0); p.grid(lambda u,v:f(u,0,.05*v),72,1,'PLAIN_9aa0a0_.35_.9',closed_u=True,flip=side<0)
    for y in((.55,1.05) if side>0 else(-.75,-1.45,-2.2)): p.lathe([(rr(y)-.05,y-.05),(rr(y)-.13,y-.03),(rr(y)-.13,y+.03),(rr(y)-.05,y+.05)],DK,40,'y',cap=False)
    for i in range(9): # torn wires and pipes
        a=i*.7+side; r=1.02; y0=side*.25; q=side*R(.4,1.0); p.tube([(r*math.cos(a),y0+side*.8,r*math.sin(a)),(r*.96*math.cos(a),y0,r*.96*math.sin(a)),(r*.8*math.cos(a+.1),y0-q*.5,r*.8*math.sin(a+.1)-.1),(r*.7*math.cos(a+.2),y0-q*.8,r*.7*math.sin(a+.2)-.35)],[.018,.012,.022][i%3],['PLAIN_a8261c_.5_0',CP,'rubber'][i%3],6,smoothn=4)
p=P('FRONT',(0,3.2,1.0),(.20,.34,.35)); half(p,1); p.lathe([(1.245,1.26),(1.36,1.28),(1.385,1.34),(1.385,1.50),(1.35,1.56),(1.17,1.58),(1.15,1.50),(1.15,1.28)],'hull#dcd8cb@s3',44,'y',cap=False); p.lathe([(1.15,1.54),(1.02,1.98),(.98,1.93),(1.11,1.52)],'GLASS_clear',30,'y',cap=False,a0=.4,a1=3.6)
for s in(-1,1): p.lathe([(.0,.0),(.17,.0),(.19,.10),(.15,.20),(.0,.18)],'hull#dcd8cb@s2',18,'y',c=(s*.92,1.40,.98)); p.lathe([(0,.21),(.14,.20)],'PLAIN_1a1c1c_.15_0',18,'y',c=(s*.92,1.40,.98),cap=False)
p.box((0,.55,-.62),(.62,.60,.12),'canvas#7a4a32',.05,3); p.box((0,.22,-.25),(.60,.12,.72),'canvas#7a4a32',.05,3,rot=(-.2,0,0)); p.box((0,1.12,-.18),(1.3,.18,.42),'cabin#4a4a44',.04,2,rot=(.5,0,0)); [p.cyl((-.45+.15*i,1.03,-.10),.045,.02,'PLAIN_dcd6c4_.4_0',14,'y') for i in range(7)]; [p.tube([(s*.18,.95,-.42),(s*.18,.86,-.16)],.018,DK,8) for s in(-1,1)]; p.box((-.42,.60,-.86),(.40,.44,.22),DK,.03,2)
p=P('BACK',(1.2,-4.4,.95),(-.16,-.5,-.55)); half(p,-1); [p.lathe([(0,-1.98),(.30,-1.84),(.44,-1.35),(.445,-.45),(.30,-.30),(.0,-.26)],TL,26,'y',c=(s*1.36,-.6,-.50)) for s in(-1,1)]
for s in(-1,1):
    with p.at(s*.62,-3.05,0): p.torus((0,0,0),.40,.045,'hull#dcd8cb@s3',26,8,'y'); p.cyl((0,0,0),.07,.22,DK,12,'y'); [p.box((.19*math.cos(b),0,.19*math.sin(b)),(.32,.03,.10),CP,.008,1,rot=(.5,-b,0)) for b in(.3,2.4,4.5)]
p.box((0,-1.2,1.22),(.6,.7,.22),'hull#dcd8cb@s3',.06,3); p.tube([(0,-1.5,1.2),(.25,-1.55,1.7),(.75,-1.6,1.95)],.028,DK,8,smoothn=4)
p=P('BITS'); [(p.grid(lambda u,v,k=k:((u-.5)*.9*(1-.2*math.sin(v*9+k)),(v-.5)*.7*(1-.2*math.cos(u*8+k)),.10+.12*math.sin(u*4+k)),8,8,[TL,'cabin#6a6a60','hull#dcd8cb@s3'][k%3]), p.grid(lambda u,v,k=k:((u-.5)*.9*(1-.2*math.sin(v*9+k)),(v-.5)*.7*(1-.2*math.cos(u*8+k)),.085+.12*math.sin(u*4+k)),8,8,DK,flip=True)) for k in(0,)]
for k,(x,y) in enumerate(((2.6,.8),(-1.6,-.5),(-2.4,3.8),(3.6,-1.8),(.4,-.2),(-3.4,-3.2))):
    with p.at(x,y,.0,rz=k*1.1,rx=.1*k-.2): p.grid(lambda u,v,k=k:((u-.5)*.9*(1-.2*math.sin(v*9+k)),(v-.5)*.7*(1-.2*math.cos(u*8+k)),.10+.12*math.sin(u*4+k)),8,8,[TL,'cabin#6a6a60','hull#dcd8cb@s3'][k%3]); p.grid(lambda u,v,k=k:((u-.5)*.9*(1-.2*math.sin(v*9+k)),(v-.5)*.7*(1-.2*math.cos(u*8+k)),.085+.12*math.sin(u*4+k)),8,8,DK,flip=True)
# ---------------------------------------------------------------- the kettle with a mended spout. Enamel, nine metres
L('kettle'); p=P('KETTLE'); rock(p,(0,0,-.9),(6.2,5.4,1.1),'rock#6a665c@s5',3,34)
p.lathe([(0,.15),(3.05,.15),(3.35,.32),(3.55,.75),(3.62,1.5),(3.52,2.6),(3.22,3.7),(2.72,4.6),(2.15,5.2),(1.98,5.35),(1.98,5.55),(2.06,5.62)],EN,72,cap=False); p.lathe([(3.36,.30),(3.44,.36),(3.62,.80),(3.68,1.05),(3.66,1.10),(3.60,1.0)],EB,72,cap=False); p.torus((0,0,5.60),2.02,.085,EB,72,10)
p.lathe([(2.02,5.60),(1.95,5.72),(1.6,5.98),(1.0,6.22),(.40,6.33),(0,6.35)],EN,60); p.torus((0,0,5.70),1.95,.05,EB,60,8); p.lathe([(.16,6.32),(.18,6.46),(.34,6.62),(.40,6.80),(.32,6.98),(.14,7.06),(0,7.07)],W2,28)
def sp(u,v,o=0.): # the spout, a goose neck
    A=[(3.0,1.15),(4.1,1.6),(4.8,2.7),(5.05,3.9),(5.55,4.8),(6.25,5.15)]; k=v*5; i=min(4,int(k)); f=k-i; g=lambda j:A[max(0,min(5,j))]; q=[.5*((2*g(i)[c])+(-g(i-1)[c]+g(i+1)[c])*f+(2*g(i-1)[c]-5*g(i)[c]+4*g(i+1)[c]-g(i+2)[c])*f*f+(-g(i-1)[c]+3*g(i)[c]-3*g(i+1)[c]+g(i+2)[c])*f**3) for c in(0,1)]; q2=[(g(i+1)[c]-g(i)[c]) for c in(0,1)]; ln=math.hypot(*q2); tx,tz=q2[0]/ln,q2[1]/ln; r=1.0-.62*v**.7-o+.10*max(0,v-.93)*10*.6; a=u*2*pi; return(q[0]-tz*r*math.cos(a)*(1.15-.15*v),r*math.sin(a)*.92,q[1]+tx*r*math.cos(a)*(1.15-.15*v))
p.grid(sp,40,40,EN,closed_u=True); p.grid(lambda u,v:sp(u,.35+.65*v,.05),40,20,'PLAIN_2a2622_.7_0',closed_u=True,flip=True); p.grid(lambda u,v:sp(u,1,.05*v),40,1,EB,closed_u=True)
p.grid(lambda u,v:sp(u,.50+.20*v,-.045),40,8,'PLAIN_9a6a3e_.42_.9',closed_u=True); [p.grid(lambda u,v,k=k:sp(u,k+.012*v,-.075),40,1,'PLAIN_9a6a3e_.42_.9',closed_u=True) for k in(.50,.69)] # the mend: a sleeve of sheet copper
for k in(.525,.675): [p.lathe([(.055,0),(.045,.03),(0,.045)],CP,8,c=sp((i+.5)/16,k,-.045),rot=(0,0,0)) for i in range(16)]
p.tube([sp(.02,.50+.2*t/12,-.085-.02*math.sin(t*2.1)) for t in range(13)],.05,'PLAIN_b8b4a8_.35_.9',8) # the solder has run
for s in(-1,1): p.box((0,s*3.02,4.45),(.62,.22,.95),EN,.09,3,rot=(s*.42,0,0)); p.cyl((0,s*3.02,4.70),.13,.50,IR,14,'y')
hd=[(0,-3.02,4.7),(0,-3.35,5.7),(0,-3.15,7.1),(0,-2.2,8.3),(0,-1.25,8.85),(0,0,9.0),(0,1.25,8.85),(0,2.2,8.3),(0,3.15,7.1),(0,3.35,5.7),(0,3.02,4.7)]; p.tube(hd,.105,IR,12,smoothn=5); p.lathe([(.12,-1.15),(.24,-1.05),(.30,-.6),(.27,0),(.30,.6),(.24,1.05),(.12,1.15)],W2,24,'y',c=(0,0,8.98)); p.cyl((0,0,.0),3.0,.3,'PLAIN_2a2622_.8_0',40)
# ---------------------------------------------------------------- a five-barred gate, with no wall behind it worth the name
L('gate'); p=P('POSTS'); GW=27.; GH=15.
for x,h in((-.0,21.),(GW+3.2,18.5)): beam(p,(x,0,-9),(x,0,h),2.1,2.1,W_,x+1,26,(0,1,0),.05); p.grid(lambda u,v,x=x,h=h:(x+1.08*(1-v)*(1 if u<.25 or u>=.75 else -1)*(1 if (u*4)%1<2 else 1)*(1),1.08*(1-v)*(1 if u<.5 else -1),h-.02+.85*v),4,3,W_,closed_u=True,smooth=False)
for z in(3.2,12.0): p.box((1.35,-.2,z),(1.3,.5,.7),IR,.08,2); p.cyl((1.75,-.45,z),.28,1.5,IR,16)
p.box((GW+2.3,-1.15,8.1),(.9,.5,1.9),IR,.08,2); p.tube([(GW+1.95,-1.2,8.5),(GW+1.1,-1.3,8.7),(GW+1.0,-1.3,8.2)],.16,IR,10,smoothn=4)
for i in range(5): rock(p,(-3.4-2.6*i,R(-.5,.5),-1.5+R(-.3,.3)),(1.7,1.9,2.2-.25*i),seed=i+5); rock(p,(GW+6.4+2.6*i,R(-.5,.5),-1.5),(1.7,1.8,2.2-.25*i),seed=i+15)
g=P('A_gate',(1.75,-.45,0)); zs=(1.4,4.3,7.2,10.1,13.2); [beam(g,(.2,0,z),(GW-1.6,0,z),.55,1.15,W_,i+30,24) for i,z in enumerate(zs)]; [beam(g,(x,-.02,.7),(x,-.02,14.4),.85,1.05,W_,i+40,16,(1,0,0)) for i,x in enumerate((.5,GW-1.9))]; beam(g,(1.0,.42,1.2),(GW*.52,.42,13.2),.42,.95,W_,51,20); beam(g,(GW-2.2,.42,1.2),(GW*.52,.42,13.2),.42,.95,W_,52,20); beam(g,(GW*.52,-.40,.9),(GW*.52,-.40,13.8),.42,.95,W_,53,16,(1,0,0))
for z in(3.2,12.0): g.box((3.0,-.36,z),(6.2,.16,.75),IR,.05,2); [g.lathe([(.22,0),(.18,.13),(0,.18)],IR,10,c=(.9+1.35*k,-.44,z),rot=(pi/2,0,0)) for k in range(4)]; g.cyl((0,0,z),.42,1.0,IR,18)
for z in zs: [g.lathe([(.18,0),(.15,.10),(0,.14)],IR,10,c=(x,-.56,z),rot=(pi/2,0,0)) for x in(.5,GW-1.9,GW*.52)]
n=P('N_loop',(GW+1.0,-1.3,8.2)); n.tube([(0,0,0),(-.9,-.3,-1.6),(-1.6,.1,-3.4),(-1.0,.5,-3.6),(-.3,.1,-1.7),(0,0,-.1)],.14,'PLAIN_8a7a52_.9_0',8,smoothn=6)
# ---------------------------------------------------------------- one boot, the left, outside the door, on a mat
L('boot'); p=P('BOOT'); RBR='rubberold#55624a@s4'
def bt(u,v,o=0.):
    a=u*2*pi; ca,sa=math.cos(a),math.sin(a)
    if v<.42: # foot to ankle
        k=v/.42; z=.55+2.35*k; ln=3.0*(1-k**2.2*.62); w=1.12+.10*math.sin(k*3)-.10*k; cy=1.35*(1-k**1.6); x=(w-o)*ca*(1+.06*sa); y=cy+(ln*(1.0 if sa>0 else .55+.12*k)-o)*sa*(1-.10*k*abs(sa)); z+=(.55*max(0,sa)**2*(k<1)*(1-k)*k*2)
    else:
        k=(v-.42)/.58; z=2.9+5.6*k; w=1.02+.34*k**1.3; fold=.10*math.sin(z*2.6+sa*1.2)*math.exp(-((k-.12)/.16)**2); x=(w-o+fold)*ca; y=.0+(1.14+.30*k**1.3-o+fold)*sa-.10*k
    return(x-.16*max(0,sa)*(v<.42)*(1-v/.42),y,z)
p.grid(bt,56,60,RBR,closed_u=True); p.grid(lambda u,v:bt(u,.40+.60*v,.12),56,30,'canvas#a89a78',closed_u=True,flip=True); p.grid(lambda u,v:bt(u,1,.12*v),56,1,RBR,closed_u=True); p.torus((0,-.10,8.5),1.42,.14,'PLAIN_b8a878_.7_0',48,10); p.lathe([(.0,3.4),(1.05,3.4)],'PLAIN_1a1c18_.9_0',30,cap=False)
def sole(u,v): a=u*2*pi; sa=math.sin(a); ca=math.cos(a); w=1.24-.16*math.exp(-((sa+.1)/.3)**2)*0; y=1.35+(3.12 if sa>0 else 1.78)*sa; wst=1-.22*math.exp(-((y-.35)/.8)**2); return(w*ca*wst-.16*max(0,sa),y,.02+.62*v)
p.grid(sole,56,3,'rubber#6a6a5c@s4',closed_u=True); [p.box((-.10,-.25+.42*i,.02),(2.2,.20,.22),'rubber#6a6a5c@s4',.05,2) for i in range(11)]; p.grid(lambda u,v:tuple(V(sole(u,1))*(1-v)+V((-.05,1.3,.64))*v),56,2,'rubber#6a6a5c@s4',closed_u=True)
for s in(-1,1): p.tube([(s*1.40,-.15,7.2),(s*1.62,-.15,8.2),(s*1.50,-.15,8.8),(s*1.28,-.15,8.2),(s*1.22,-.15,7.4)],.11,'rubberold#55624a',8,smoothn=5)
def mat_(u,v): x=(u-.5)*15.5; y=(v-.5)*9.4+1.0; return(x,y,-.10+.16*nz(x,y,0,.35,4)+.10*math.sin(x*3.4)*.5)
p.grid(mat_,80,44,'wicker#8a7a5c@s5',smooth=True); [p.tube([(s*7.75,1.0+(-4.6+.42*i),-.05),(s*8.35,1.0+(-4.6+.42*i)+R(-.2,.2),-.12),(s*8.8,1.0+(-4.6+.42*i)+R(-.3,.3),-.25)],.09,'PLAIN_7a6a48_.9_0',6) for s in(-1,1) for i in range(23)]
# ---------------------------------------------------------------- a table laid for one, and the chair pushed back
L('table'); p=P('TABLE'); H=17.2; TX,TY=13.,8.2
for i in range(6): beam(p,(-TX,-TY+1.38+2.73*i,H-.45),(TX,-TY+1.38+2.73*i+R(-.05,.05),H-.45),2.68,.88,W2,60+i,30,wob=.012)
for sy in(-1,1): beam(p,(-TX+1.8,sy*(TY-1.4),H-2.0),(TX-1.8,sy*(TY-1.4),H-2.0),.55,2.1,W2,70+sy,20)
for sx in(-1,1): beam(p,(sx*(TX-1.6),-TY+1.4,H-2.0),(sx*(TX-1.6),TY-1.4,H-2.0),.55,2.1,W2,74+sx,16)
lg=[(.62,-9),(.62,0),(.80,.5),(.95,1.4),(.72,2.0),(.98,2.5),(.78,3.0),(.74,5.),(.92,8.),(1.05,10.4),(.92,11.5),(.72,12.0),(1.02,12.5),(.74,13.),(1.05,13.4),(1.05,16.4)]
for sx in(-1,1):
    for sy in(-1,1): turned(p,lg,W2,(sx*(TX-1.6),sy*(TY-1.5),0))
q=P('PLATE',(-1.2,-3.6,H)); q.lathe([(0,.10),(1.75,.10),(1.95,.16),(2.25,.36),(2.95,.52),(3.02,.55),(3.0,.62),(2.92,.60),(2.22,.46),(1.9,.26),(1.7,.20),(0,.19)],'slip',80,cap=False); [q.torus((0,0,z),r,.022,'PLAIN_3f6186_.2_0',80,6) for z,r in((.605,2.90),(.555,2.72))]
q=P('CUP',(3.6,1.0,H)); q.lathe([(0,.10),(.62,.0),(.66,.10),(.78,.5),(.98,1.2),(1.08,2.0),(1.10,2.14),(1.03,2.16),(1.0,2.0),(.9,1.2),(.70,.55),(.5,.25),(0,.2)],'slip',48,cap=False); q.tube([(1.02,0,1.75),(1.5,0,1.95),(1.85,0,1.55),(1.75,0,1.0),(1.35,0,.72),(.88,0,.72)],.13,'slip',12,smoothn=6); q.torus((0,0,2.02),1.085,.022,'PLAIN_3f6186_.2_0',48,6); q.torus((.4,-2.9,.005),1.0,.03,'PLAIN_4a3422_.8_0',48,6) # and the ring it leaves
p=P('CHAIR',(-1.6,-17.5,0),(0,0,.38)); S_=10.4
for i in range(5): beam(p,(-4.6+.05*i,-4.3+2.05*i,S_-.35),(4.6-.05*i,-4.3+2.05*i,S_-.35),1.98,.7,W2,80+i,14,wob=.015)
for sx in(-1,1): turned(p,[(.40,-9),(.42,0),(.60,1.4),(.44,2.2),(.62,3.2),(.55,6),(.62,9.8)],W2,(sx*3.9,3.7,0),20); p.tube([(sx*3.9,-3.8,-9),(sx*3.9,-3.8,0),(sx*3.95,-3.9,S_),(sx*4.05,-4.7,15.5),(sx*4.15,-5.9,21.4)],[.48,.52,.60,.52,.42][1],W2,14,smoothn=5); p.tube([(sx*3.9,-3.8,3.4),(sx*3.9,3.7,3.4)],.27,W2,10)
p.tube([(-3.9,3.7,4.6),(3.9,3.7,4.6)],.27,W2,10); p.tube([(-3.9,-3.8,5.0),(3.9,-3.8,5.0)],.27,W2,10)
for k,z in enumerate((13.2,16.2,19.4)): y=-4.25-.9*((z-S_)/11)**1.4*1.9+.3; p.grid(lambda u,v,z=z,y=y:((u-.5)*8.0,y-.75*(1-(2*u-1)**2)*.6+.02,z+(v-.5)*1.7+.32*(1-(2*u-1)**2)*(v)),24,6,W2,flip=True); p.grid(lambda u,v,z=z,y=y:((u-.5)*8.0,y+.34-.75*(1-(2*u-1)**2)*.6,z+(v-.5)*1.7+.32*(1-(2*u-1)**2)*v),24,6,W2); [p.grid(lambda u,v,z=z,y=y,e=e:((u-.5)*8.0,y+.34*v-.75*(1-(2*u-1)**2)*.6,z+(e-.5)*1.7+.32*(1-(2*u-1)**2)*e),24,2,W2,flip=not e) for e in(0,1)]
# ---------------------------------------------------------------- a cowbell on a crook
L('cowbell'); p=P('POST'); p.tube([(0,0,-7),(0,.1,0),(.05,.15,7),(0,.2,13.2),(1.0,.2,15.8),(3.1,.2,16.1),(4.3,.2,14.9),(4.3,.2,13.9)],.62,W_,16,smoothn=6); [rock(p,(1.8*math.cos(a),1.8*math.sin(a),-.2),(1.1,1.0,.95),seed=i) for i,a in enumerate((.2,1.4,2.7,3.9,5.1))]
p=P('A_cowbell',(4.3,.2,13.7))
def cb(u,v,o=0.): a=u*2*pi; k=v; w=1.0+1.05*k**.8; d=.75+.65*k; e=.62; c,s=math.cos(a),math.sin(a); return((w-o)*math.copysign(abs(c)**e,c),(d-o)*math.copysign(abs(s)**e,s),-2.0-3.6*k)
p.grid(cb,48,18,BR,closed_u=True,flip=True,tile=11.); p.grid(lambda u,v:cb(u,v,.10),48,18,'PLAIN_2a2018_.6_.4',closed_u=True); p.grid(lambda u,v:cb(u,1,.10*v),48,1,BR,closed_u=True,flip=True); p.grid(lambda u,v:tuple(V(cb(u,0))*(1-v)+V((0,0,-1.86))*v),48,3,BR,closed_u=True); [p.lathe([(.11,0),(.09,.07),(0,.10)],BR,8,c=(s*(1.05+1.05*(k/6)**.8),0,-2.0-3.6*k/6),rot=(0,s*pi/2,0)) for s in(-1,1) for k in range(1,6)]
p.tube([(-.45,0,-1.95),(-.5,0,-1.2),(0,0,-.95),(.5,0,-1.2),(.45,0,-1.95)],.14,IR,10,smoothn=5); p.grid(lambda u,v:(.55*math.sin(v*2*pi)*.6,(u-.5)*.75,-.55+.62*math.cos(v*2*pi)),4,24,'PLAIN_4a2f1e_.7_0'); p.grid(lambda u,v:(.62*math.sin(v*2*pi)*.6,(u-.5)*.75,-.55+.70*math.cos(v*2*pi)),4,24,'PLAIN_5a3a26_.7_0',flip=True); p.tube([(0,0,-2.0),(.1,0,-4.4)],.09,IR,8); p.lathe([(0,-6.0),(.35,-5.85),(.46,-5.5),(.30,-5.1),(0,-4.95)],IR,18,c=(.1,0,0))
# ---------------------------------------------------------------- a shelter a Rift Architect has built, with what is in it
L('nest'); p=P('NEST'); k=0
for lay in range(7):
    r=2.75-.09*lay; n=11-lay//3; z=.22+.40*lay
    for i in range(n):
        a=-.95+(2*pi-1.55)*(i+.5*(lay%2))/n+.38
        if a>2*pi-1.55-.6 or (lay<4 and abs((a%(2*pi))-5.75)<.42): continue
        k+=1; rock(p,(r*math.cos(a),r*math.sin(a),z),(.60+R(-.06,.10),.40,.215),['rock#8a8578@s4','rock#74706a@s4','rock#9a8e7a@s4'][k%3],k,12,4.0,(0,R(-.05,.05),a+pi/2+R(-.12,.12)),.13)
for i in range(5): a=.2+i*1.15; rock(p,(1.25*math.cos(a)*1.1,1.25*math.sin(a)*1.1,3.05+.08*(i%2)),(1.55,.62,.17),'rock#7d786c@s5',40+i,14,4.,(0,0,a+.5),.12)
rock(p,(0,0,3.34),(1.35,1.1,.17),'rock#8a8578@s6',50,16,4.); [p.grid(lambda u,v,a=a,z=z:((2.95+.03*math.sin(v*20))*math.cos(a+(u-.5)*.34*math.sin(max(.05,v)*pi)**.5),(2.95+.10*math.sin(u*pi))*math.sin(a+(u-.5)*.34*math.sin(max(.05,v)*pi)**.5),z+.75*v),8,8,'PLAIN_8fb0a8_.18_.3') for a,z in((.9,.5),(2.0,1.2),(3.1,.6),(4.2,1.3))]
for i in range(9): a=i*.7; r=.62*(i%3!=0); p.lathe([(.17*math.sin(b),.23-.23*math.cos(b)) for b in[pi*j/10 for j in range(11)]],['PLAIN_c9b89a_.35_0','PLAIN_b8a488_.35_0'][i%2],16,c=(r*math.cos(a)-.2,r*math.sin(a)+.1,.12)); p.lathe([(.05,.455),(0,.465)],'EMIT_ffb878_2.5',10,c=(r*math.cos(a)-.2,r*math.sin(a)+.1,.0),cap=False)
p.lathe([(0,.05),(1.0,.08),(1.35,.24),(1.45,.12),(1.45,-.3)],'sand#8a8474',30,c=(-.2,.1,0),cap=False)
# ---------------------------------------------------------------- Lost Property: one heap to a colour
HC=dict(red='a8261c',orange='d8641e',yellow='d9a21f',green='3f7a4a',blue='2f5f9a',violet='6a4a86',white='dcd8cb')
for ci,(nm,hx_) in enumerate((('a','a8261c'),('b','2f5f9a'))): # the other five are these two in other paint
    L('hoard_'+nm); p=P('HEAP'); random.seed(100+ci); M_=[f'paint#{hx_}@s3',f'PLAIN_{hx_}_.45_0',f'hull#{hx_}@s3',f'rubberold#{hx_}@s3']
    p.grid(lambda u,v:((4.3*v+.25*math.sin(u*40))*math.cos(u*2*pi),(4.3*v+.25*math.sin(u*31))*math.sin(u*2*pi)*.82,1.75*(1-v**1.5)+.22*nz(v*4*math.cos(u*6.283),v*4*math.sin(u*6.283),0,1.3,ci)*(1-v)-.25*v**4),48,14,f'gravel#{hx_}@s3',closed_u=True)
    for i in range(92):
        t=(i+.5)/92; a=2.39996*i; r=4.3*math.sqrt(t); z=1.75*(1-(r/4.3)**1.5)+.10; c=(r*math.cos(a),r*math.sin(a)*.82,z+R(-.10,.12)); m=M_[i%4]; k=(i*7+ci)%11; s=R(.75,1.35); rt=(R(-1.,1.),R(-1.,1.),R(0,6.28))
        with p.at(*c,*rt,sc=s):
            if k==0: p.lathe([(0,-.35),(.14,-.34),(.16,-.28),(.16,.05),(.12,.16),(.05,.22),(.05,.36),(.065,.37),(.065,.40),(0,.40)],m,18)
            elif k==1: p.box((0,0,0),(.62,.42,.36),m,.03,2); p.box((0,0,.18),(.66,.46,.05),DK,.01,1)
            elif k==2: p.torus((0,0,0),.36,.09,m,24,10)
            elif k==3: p.lathe([(.36*math.sin(b),-.36*math.cos(b)) for b in[pi*j/10 for j in range(11)]],m,22); p.torus((0,0,.40),.07,.02,DK,12,6,'x')
            elif k==4: p.lathe([(.0,.0),(.20,.0),(.30,.40),(.33,.42),(.33,.46),(.29,.45),(.19,.04),(0,.04)],m,22,cap=False); p.tube([(-.31,0,.42),(-.28,0,.74),(0,0,.88),(.28,0,.74),(.31,0,.42)],.012,ST,6,smoothn=5)
            elif k==5: p.tube([(-.7,0,0),(-.2,0,.05),(.2,.05,0),(.7,0,.05)],.075,m,12)
            elif k==6: p.lathe([(0,0),(.22,.0),(.34,.06),(.36,.08),(.34,.09),(.22,.03),(0,.03)],m,26,cap=False)
            elif k==7: p.box((0,0,0),(.34,.05,.62),m,.02,2); p.box((0,.01,.42),(.05,.05,.35),m,.015,2)
            elif k==8: p.lathe([(.085,.0),(.095,.3),(.115,.5),(.10,.5),(.09,.3)],m,14,cap=False); p.box((0,.09,-.02),(.16,.36,.14),m,.06,4)
            elif k==9: p.cyl((0,0,0),.30,.10,m,20,bev=.02); [p.box((.31*math.cos(b),.31*math.sin(b),0),(.08,.06,.10),m,.01,1,rot=(0,0,b)) for b in[j*pi/6 for j in range(12)]]; p.cyl((0,0,.08),.07,.2,DK,12)
            else: p.grid(lambda u,v:((u-.5)*.9,(v-.5)*.6,.12*math.sin(u*5+i)+.08*math.cos(v*6)),8,6,m); p.grid(lambda u,v:((u-.5)*.9,(v-.5)*.6,-.02+.12*math.sin(u*5+i)+.08*math.cos(v*6)),8,6,m,flip=True)
random.seed(12)
# ---------------------------------------------------------------- the hearth broom: eleven metres, bound by a left hand
L('broom'); p=P('BROOM'); p.lathe([(0,10.9),(.20,10.85),(.30,10.6),(.24,10.2),(.17,9.9),(.24,9.2),(.29,7.6),(.24,5.8),(.30,5.0),(.42,4.7),(.40,4.2)],W2,26,cap=False); n=P('N_loop'); n.tube([(.0,0,10.35),(.3,.05,11.2),(.05,.1,11.9),(-.3,.05,11.2),(0,0,10.35)],.05,'PLAIN_7a5a3a_.9_0',8,smoothn=6); random.seed(3)
for i in range(230): a=2.39996*i; q=math.sqrt((i+.5)/230); r0=.38*q; r1=1.75*q+.1; x0,y0=r0*math.cos(a),r0*math.sin(a)*.7; x1,y1=r1*math.cos(a),r1*math.sin(a)*.42; ln=R(-.2,.5); b_=R(-.25,.25); p.tube([(x0,y0,4.9),(x0*1.05,y0*1.05,3.9),(x0*.5+x1*.5+b_,y0*.5+y1*.5,2.1),(x1+b_*1.6,y1+b_,ln)],.052,['PLAIN_5a4630_.5_0','PLAIN_6a5236_.5_0','PLAIN_4a3a28_.5_0'][i%3],5)
for j,z in enumerate((4.55,4.15,3.75)): [p.torus((0,0,z-.055*k),.45+.03*(j)+.006*(k%2),.032,CP,30,6) for k in range(4)]; p.tube([(.40,.12,z-.1),(.62,.28,z+.02),(.72,.20,z+.18),(.60,.10,z+.10),(.66,.24,z-.04)],.026,CP,6,smoothn=4)
# ---------------------------------------------------------------- the door to the Larder, ajar
L('door'); p=P('WALL'); DW,DH=19.,43.; random.seed(5)
for i in range(31):
    x=-46+3.06*i; h=math.sqrt(max(0,49**2-x*x)); 
    if abs(x)<DW/2+1.2: beam(p,(x,0,DH-20),(x,0,max(DH-18,h)),3.0,1.5,W_,90+i,10,(0,1,0))
    else: beam(p,(x,0,-h),(x,0,h),3.0,1.5,W_,90+i,22,(0,1,0))
for s in(-1,1): beam(p,(s*(DW/2+1.1),-1.1,-22),(s*(DW/2+1.1),-1.1,DH-19.5),2.4,1.4,W_,130+s,24,(0,1,0))
beam(p,(-DW/2-3.0,-1.15,DH-19.6),(DW/2+3.0,-1.15,DH-19.6),1.4,2.4,W_,133,18); beam(p,(-DW/2,-.2,-21.6),(DW/2,-.2,-21.6),4.0,1.2,'rock#7d786c@s6',134,14); beam(p,(-46,-1.2,8),(-DW/2-2.4,-1.2,8),1.0,2.2,W_,135,12); beam(p,(DW/2+2.4,-1.2,8),(46,-1.2,8),1.0,2.2,W_,136,12)
d=P('A_door',(-DW/2,-1.0,-21)); random.seed(6)
for i in range(7): beam(d,(1.4+2.70*i,.55,0.4),(1.4+2.70*i,.55,DH+.2),2.64,.95,W2,140+i,26,(0,1,0),.012)
for z in(6.,21.,36.): beam(d,(.6,1.35,z),(DW-.6,1.35,z),.8,2.3,W2,150+z,14)
beam(d,(1.6,1.35,7.2),(DW-1.6,1.35,19.8),.75,2.0,W2,155,16); beam(d,(1.6,1.35,22.2),(DW-1.6,1.35,34.8),.75,2.0,W2,156,16)
for z in(6.,36.): d.poly([(0,z-1.0),(9.5,z-.55),(12.6,z-.9),(13.8,z),(12.6,z+.9),(9.5,z+.55),(0,z+1.0)],IR,.32,'y',.05) if False else [d.box((x,-.08,z),(2.9,.30,1.7-.09*x),IR,.06,2) for x in(1.4,4.2,7.0,9.8)]; [d.lathe([(.26,0),(.22,.16),(0,.24)],IR,10,c=(1.2+2.7*k,-.24,z),rot=(pi/2,0,0)) for k in range(4)]; d.cyl((0,-.1,z),.6,2.4,IR,18)
d.tube([(DW-3.2,-.3,23.4),(DW-3.2,-1.7,22.9),(DW-3.2,-1.9,20.6),(DW-3.2,-1.5,18.6),(DW-3.2,-.3,18.2)],.30,IR,12,smoothn=5); d.box((DW-3.2,-.05,20.8),(1.8,.3,6.6),IR,.12,3); d.lathe([(0,-.02),(.85,.0),(.95,.12),(.85,.2),(.4,.2)],IR,24,c=(DW-3.2,-.2,15.6),rot=(pi/2,0,0)); d.lathe([(0,.215),(.42,.215)],'PLAIN_060504_1_0',20,c=(DW-3.2,-.2,15.8),rot=(pi/2,0,0),cap=False); d.box((DW-3.2,-.42,14.9),(.42,.02,1.3),'PLAIN_060504_1_0')
# ---------------------------------------------------------------- one shelf, and the marks of all that once stood on it
L('shelf'); p=P('SHELF'); beam(p,(-19,0,-.55),(19,0,-.55),5.6,1.1,W2,160,30,wob=.012)
for x in(-13.5,0,13.5): beam(p,(x,2.4,-1.2),(x,2.4,-9.5),1.2,.9,W_,165+x,10,(0,1,0)); beam(p,(x,2.0,-8.6),(x,-2.1,-1.5),1.1,.9,W_,166+x,10,(1,0,0))
beam(p,(-19,3.0,1.6),(19,3.0,1.6),.7,3.4,W2,170,20,wob=.012)
for i,x in enumerate((-16.,-12.2,-8.6,-4.4,3.9,7.8,11.9,15.9)): r=[1.5,1.3,1.6,1.4,1.6,1.3,1.5,1.4][i]; p.torus((x,-.3+.4*(i%3-1),.012),r,.045,'PLAIN_3a2a1c_.9_0',48,6)
[p.tube([(x,3.0-.4,1.6),(x,2.1,1.6),(x,1.9,1.25),(x,2.05,1.0)],.10,IR,8,smoothn=4) for x in(-10,-3,4,11)]
# ---------------------------------------------------------------- the yard: what gets laid out by length
random.seed(8); BN=[]
def bone(name,f): L('yard_'+name); p=P('B'); f(p)
def femur(p,l=1.):
    flesh(p,lambda x,y,z:smin(smin(smin(rc(x,y,z,(0,-.40,.07),(0,.38,.09),.050,.055),ell(x,y,z,(-.07,-.43,.075),(.075,.07,.07)),.05),ell(x,y,z,(.075,-.42,.075),(.07,.07,.07)),.05),smin(ell(x,y,z,(.085,.43,.10),(.075,.07,.075)),ell(x,y,z,(-.06,.38,.085),(.06,.09,.06)),.06),.06)+.006*sn(x,y,z,9.,3),(-.2,-.52,-.02),(.2,.52,.2),.016,BO,1500); return
    p.grid(lambda u,v:((.055+.075*math.exp(-((v-.03)/.09)**2)+.085*math.exp(-((v-.97)/.09)**2))*math.cos(u*2*pi)*(1+.35*(abs(v-.5)*2)**8),(v-.5),.09+(.055+.05*math.exp(-((v-.03)/.09)**2)+.06*math.exp(-((v-.97)/.09)**2))*math.sin(u*2*pi)+.03*math.sin(v*pi)),20,36,BO,closed_u=True)
bone('femur',femur)
bone('rib',lambda p:p.tube([(0,-.5,.03),(.10,-.32,.05),(.16,-.05,.06),(.13,.25,.05),(.02,.5,.03)],.026,BO,8,smoothn=5))
def vert(p): p.lathe([(0,-.16),(.17,-.15),(.13,-.05),(.13,.05),(.17,.15),(0,.16)],BO,20,'y',c=(0,0,.18)); p.box((0,0,.42),(.06,.20,.34),BO,.025,2,rot=(.3,0,0)); [p.box((s*.27,0,.2),(.34,.16,.05),BO,.02,2,rot=(0,-s*.2,0)) for s in(-1,1)]
bone('vert',vert)
bone('fin',lambda p:[p.tube([(0,-.5,.05),((i-2)*.05,-.1,.06),((i-2)*.13,.28,.05),((i-2)*.17,.5-.03*abs(i-2),.03)],.020,BO,7,smoothn=4) for i in range(5)])
bone('jaw',lambda p:[p.tube([(s*.02,-.45,.05),(s*.18,-.1,.06),(s*.20,.3,.08),(s*.19,.5,.16)],.035,BO,8,smoothn=5) for s in(-1,1)] and [p.lathe([(.02,0),(0,.075)],BO,6,c=(s*(.05+.14*k),-.40+.62*k,.08)) for s in(-1,1) for k in[i/9 for i in range(10)]])
bone('rail',lambda p:[p.box((0,0,z),(w,1,h),IR,.0) for z,w,h in((.012,.13,.022),(.075,.022,.11),(.135,.07,.032))])
bone('mast',lambda p:[p.tube([(0,-.5,.035),(0,.5,.035)],.035,'paint#dcd8cb@s4',10),p.tube([(-.10,.28,.03),(.10,.28,.03)],.012,ST,6),p.torus((0,.46,.035),.05,.010,ST,12,6,'y')])
bone('oar',lambda p:[p.tube([(0,-.5,.03),(0,.2,.03)],.022,W_,8),p.box((0,.35,.03),(.13,.32,.022),W_,.012,2)])
# ---------------------------------------------------------------- him. A metre eighty, hands folded, a flat stone under his head
L('kofi'); p=P('KOFI'); SU='suitfab#c9c2b0@s4'; OG='suitfab#b8683a@s4'; rock(p,(0,.92,-.02),(.34,.24,.10),'rock#8a8578@s4',61,18,4.)
def limb(q,rs,m=SU,k=14): p._sweep([(V(a),r) for a,r in zip(q,rs)],p and m,k,False,__import__('mathutils').Matrix.Identity(4),True)
def suit(x,y,z):
    a=np.abs(x); d=ell(x,y,z,(0,.42,.185),(.235,.27,.145)); d=smin(d,ell(x,y,z,(0,.10,.165),(.195,.20,.125)),.10); d=smin(d,ell(x,y,z,(0,-.08,.165),(.20,.15,.125)),.08); d=smin(d,rc(a,y,z,(.11,-.06,.155),(.115,-.42,.165),.112,.088),.07); d=smin(d,rc(a,y,z,(.115,-.42,.165),(.115,-.84,.125),.086,.074),.04); d=smin(d,rc(a,y,z,(.215,.53,.20),(.325,.27,.165),.088,.068),.07); d=smin(d,rc(a,y,z,(.325,.27,.165),(.12,.20,.325),.068,.052),.05); d=smin(d,rc(x,y,z,(0,.62,.19),(0,.70,.20),.13,.13),.05)
    for yy in(-.20,-.34,-.50,-.66,.02,.16): d=d-.005*np.exp(-((y-yy-.03*np.sin(x*20))/.022)**2)*(z>.05)
    return d+.004*sn(x,y,z,14.,3)+.0025*np.abs(sn(x,y,z,30.,4))
flesh(p,suit,(-.45,-.92,-.02),(.45,.82,.42),.017,SU,9000,.55)
p.box((0,.34,.31),(.26,.22,.07),'hull#cfcabb@s3',.02,2); p.lathe([(.17,-.04),(.185,-.02),(.185,.03),(.16,.04)],ST,26,'y',c=(0,.64,.19),cap=False)
p.lathe([(.18*math.sin(a),-.18*math.cos(a)) for a in[pi*i/14 for i in range(15)]],'hull#dcd8cb@s3',28,c=(0,.80,.23)); p.grid(lambda u,v:(.165*math.sin((u-.5)*2.0)*math.cos((v-.5)*1.5),.80-.03+.0*u+.165*math.sin((v-.5)*1.5),.245+.165*math.cos((u-.5)*2.0)*math.cos((v-.5)*1.5)),14,12,'PLAIN_141618_.12_.2')
for s in(-1,1):
    flesh(p,lambda x,y,z,s=s:smin(rc(x,y,z,(s*.115,-.82,.115),(s*.125,-.93,.105),.082,.080),rc(x,y,z,(s*.125,-.94,.10),(s*.165,-.965,.245),.078,.055),.06),(-.28 if s<0 else .02,-1.06,-.02),(-.02 if s<0 else .28,-.70,.34),.013,'rubberold#5a5a50',1400,.7); p.torus((s*.116,-.42,.165),.090,.010,OG,24,6,'y'); p.torus((s*.13,.205,.318),.056,.010,ST,18,6,'x')
HANDS=lambda x,y,z:np.minimum.reduce([smin(ell(x,y,z,(.055,.225,.352),(.060,.050,.026)),ell(x,y,z,(-.045,.24,.372),(.060,.050,.026)),.02)]+[rc(x,y,z,(.03,.195+.024*i,.358),(-.075,.200+.026*i,.352-.006*abs(i-1.5)),.0135,.011) for i in range(4)]+[rc(x,y,z,(-.02,.212+.024*i,.384),(.078,.205+.026*i,.372-.006*abs(i-1.5)),.0135,.011) for i in range(4)])
flesh(p,HANDS,(-.16,.12,.28),(.16,.36,.43),.0075,'rubberold#7a6650',2600,.5)
# ---------------------------------------------------------------- the pail in the Well, on a rope that goes up out of sight
L('pail'); p=P('PAIL'); ZN='enamel#98a3a2@s4'; p.lathe([(0,-6.6),(2.35,-6.6),(2.45,-6.4),(2.52,-6.0),(3.25,-.6),(3.42,-.45),(3.42,-.2),(3.28,-.05),(3.12,-.2),(3.08,-.7),(2.36,-6.2),(0,-6.25)],ZN,56,cap=False); [p.torus((0,0,z),r,.07,ZN,56,8) for z,r in((-1.9,3.09),(-4.6,2.73))]; [p.box((s*3.35,0,-.9),(.30,1.0,1.5),IR,.08,2) for s in(-1,1)]; p.tube([(-3.5,0,-.7),(-3.45,0,1.6),(-2.3,0,3.5),(-.6,0,4.3),(.6,0,4.3),(2.3,0,3.5),(3.45,0,1.6),(3.5,0,-.7)],.17,IR,10,smoothn=6)
n=P('N_rope'); n._sweep([(V((.5*math.sin(z*.05),.4*math.cos(z*.043)-.4,4.4+z)),.34*(1+.10*math.sin(z*2.9))) for z in[i*1.2 for i in range(260)]],'PLAIN_7a6c4c_.95_0',8,False,__import__('mathutils').Matrix.Identity(4),True); n.torus((0,0,4.35),.55,.30,'PLAIN_7a6c4c_.95_0',18,8,'x'); n.lathe([(.34,4.9),(.62,5.4),(.66,6.2),(.40,6.8)],'PLAIN_7a6c4c_.95_0',14,cap=False)
# ---------------------------------------------------------------- an orchard ladder and a basket half full
L('ladder'); p=P('LADDER'); LH=52.
for s in(-1,1): beam(p,(s*5.6,-9.0,-4),(s*1.5,1.2,LH),1.0,1.25,W_,180+s,34,(1,0,0))
for i in range(13): t=(i+1.)/14; z=-4+(LH+4)*t; x=5.6+(1.5-5.6)*t; y=-9.0+10.2*t; p.tube([(-x-.9,y,z),(0,y,z-.12),(x+.9,y,z)],.42,W_,10,smoothn=2)
beam(p,(0,17.,-4),(0,1.4,LH-1),1.0,1.1,W_,184,30,(1,0,0)); p.cyl((0,1.3,LH-.6),.55,4.6,IR,16,'x')
q=P('BASKET',(3.8,-6.9,20.6)); q.lathe([(0,-4.8),(1.9,-4.8),(2.35,-4.2),(2.95,-1.2),(3.0,-.2)],'wicker@s4',44,cap=False); q.lathe([(2.8,-.3),(2.7,-1.4),(2.2,-4.0),(0,-4.4)],'wicker',44,cap=False); q.torus((0,0,-.1),2.95,.24,'wicker',44,10); q.tube([(-2.95,0,-.1),(-2.6,0,2.4),(-1.2,0,4.0),(0,0,4.35),(1.2,0,4.0),(2.6,0,2.4),(2.95,0,-.1)],.22,'wicker',10,smoothn=6)
random.seed(4)
for i in range(13): a=2.4*i; r=1.95*math.sqrt((i+.5)/13); z=-1.4+R(-.2,.3)+.5*(1-r/2); q.lathe([(.78*math.sin(b),-.78*math.cos(b)) for b in[pi*j/12 for j in range(13)]],'GLASS_clear',22,c=(r*math.cos(a),r*math.sin(a),z),cap=False); q.lathe([(.22*math.sin(b),-.14*math.cos(b)) for b in[pi*j/6 for j in range(7)]],['PLAIN_dfe8ea_.9_0','EMIT_bfeaff_1.6','EMIT_ffcfa0_1.2'][i%3],10,c=(r*math.cos(a)+.1,r*math.sin(a),z+.15))
# ---------------------------------------------------------------- a stool, and something to milk into
L('stool'); p=P('STOOL'); p.lathe([(0,6.0),(2.9,6.0),(3.2,6.15),(3.3,6.5),(3.2,6.85),(2.6,6.95),(0,6.72)],W2,48); [p.tube([(1.7*math.cos(a),1.7*math.sin(a),6.2),(3.0*math.cos(a),3.0*math.sin(a),0),(3.4*math.cos(a),3.4*math.sin(a),-2.4)],.42,W2,14) for a in(.4,2.5,4.6)]
q=P('PAIL',(6.4,3.8,0)); q.lathe([(0,.0),(1.9,.0),(2.0,.2),(2.7,4.6),(2.84,4.7),(2.84,4.95),(2.7,5.05),(2.56,4.9),(2.5,4.4),(1.85,.5),(0,.4)],ZN,48,cap=False); q.torus((0,0,3.4),2.53,.06,ZN,48,8); q.lathe([(0,3.3),(2.34,3.3)],'EMIT_dfeef0_.12',36,cap=False); q.tube([(-2.85,0,4.3),(-3.3,0,3.4),(-3.6,0,1.6),(-3.55,0,.5)],.13,IR,8,smoothn=4)
# ---------------------------------------------------------------- one bay of fence: a post and two wires to the next
L('fence'); p=P('POST'); beam(p,(0,0,-6),(.25,.1,9.6),1.25,1.35,W_,190,18,(0,1,0),.08); [p.tube([(.7,0,z-.2),(1.0,0,z),(.7,0,z+.2)],.07,IR,6,smoothn=3) for z in(4.4,8.0)]
n=P('N_wire'); [n.tube([(.8+25.5*t,.0,z-1.1*4*t*(1-t)*(1+.2*k)) for t in[i/14 for i in range(15)]],.055,IR,5) for k,z in enumerate((4.4,8.0))]
for k,t in enumerate((.18,.31,.52,.66,.85)): x=.8+25.5*t; z=8.0-1.32*4*t*(1-t); [n.tube([(x+.05*j,0,z),(x+.05*j+R(-.3,.3),R(-.2,.2),z-R(.5,1.6)),(x+R(-.4,.4),R(-.3,.3),z-R(1.4,3.2))],.05,['PLAIN_4a5a3a_.6_0','PLAIN_6a4a3a_.6_0'][j%2],5) for j in range(4)]
# ---------------------------------------------------------------- Grandfather: skull, one vertebra, one pair of ribs, one tail bone; laid out by the game along the slope
L('gf_skull'); p=P('SKULL')
def sk(x,y,z): # a long wedge, broad behind; two great hollows, cheek arches one can swim through
    a=np.abs(x); z=z-3.; d=ell(x,y,z,(0,-10,3.2),(10.5,13.5,8.4)); d=smin(d,ell(x,y,z,(0,6,1.8),(7.4,15,5.2)),4.); d=smin(d,rc(x,y,z,(0,14,1.2),(0,27,.2),4.2,1.7),3.); d=smin(d,ell(a,y,z,(7.6,-1.5,6.0),(3.6,6.5,2.2)),2.2)
    d=smax(d,-ell(a,y,z,(8.2,1.6,3.6),(4.0,4.4,3.0)),1.0); d=smax(d,-ell(a,y,z,(8.6,-12.5,3.6),(3.4,5.6,4.2)),1.2); d=smax(d,-ell(a,y,z,(1.8,18.5,3.8),(1.1,3.8,2.2)),.8); d=smax(d,-(z+3.2+.08*(y+22)*(y<0)),1.); d=smax(d,-ell(x,y,z,(0,-6,-3.6),(6.2,14,4.6)),1.2); d=smax(d,-ell(x,y,z,(0,-23.5,1.),(2.4,4.,2.4)),.8)
    d=smin(d,rc(a,y,z,(9.6,6.0,-.6),(11.8,-3.,-.9),1.0,.85),.9); d=smin(d,rc(a,y,z,(11.8,-3.,-.9),(10.4,-14.,1.2),.85,1.25),.9); d=smin(d,rc(x,y,z,(0,-21,8.),(0,-2,11.2),.7,.5),2.0)
    return d+.35*sn(x,y,z,.16,3)+.14*sn(x,y,z,.45,4)-.22*np.exp(-(sn(x,y,z,.10,9)/.030)**2)
flesh(p,sk,(-15,-26,-2.5),(15,31,16),.46,BO,26000,9.); [p.lathe([(.40*(1-.4*k),.3),(.34*(1-.4*k),-1.0),(0,-2.9+1.4*k)],BO,10,c=(s*float(interp(k,[0,1],[6.4,1.6])),4.+21*k,.6+.4*k)) for s in(-1,1) for k in[i/14 for i in range(15)] if (i:=int(k*14)) not in(4,11)]
def jaw_(x,y,z): a=np.abs(x); d=smin(rc(a,y,z,(11.6,-13,1.0),(8.4,6,-1.2),1.3,1.25),rc(a,y,z,(8.4,6,-1.2),(.9,28.5,-1.6),1.25,1.0),.8); d=smin(d,ell(a,y,z,(11.8,-13.5,1.8),(1.2,3.0,2.6)),1.2); return d+.18*sn(x,y,z,.35,6)
with p.at(6.5,3.0,-1.2,rz=.16,ry=.08): flesh(p,jaw_,(-14,-18,-4),(14,31,5),.42,BO,9000,9.); [p.lathe([(.30,-.3),(.24,.8),(0,2.0-.8*k)],BO,10,c=(s*float(interp(k,[0,1],[8.2,1.4])),6.5+20.5*k,-.4)) for s in(-1,1) for k in[i/12 for i in range(13)]]
L('gf_vert'); p=P('VERT'); vb=lambda x,y,z:smax(smin(smin(smin(smax(np.hypot(x,z-2.4)-2.5-.075*y*y,np.abs(y)-4.05,.35),smax(rc(np.abs(x),y,z,(1.2,-.2,3.4),(8.6,-1.4,2.6),1.15,.55),-9.,.1),.9),smax(np.maximum(np.abs(x)-.62+.02*z,np.abs(y+1.2+.30*(z-4))-2.3+.13*(z-4)),z-12.,.6),.8),ell(np.abs(x),y,z,(2.4,3.2,5.0),(.9,2.4,1.0)),.8),-(np.hypot(x,z-5.35)-1.0),.4)+.12*sn(x,y,z,.5,3)+.05*np.abs(sn(x,y,z,1.4,4))
flesh(p,vb,(-9.8,-5.4,-1.4),(9.8,6.4,12.4),.30,BO,7000,9.)
L('gf_ribs'); p=P('RIBS')
for s in(-1,1):
    p.lathe([(0,-1.6),(1.6,-1.2),(1.9,0),(1.6,1.2),(0,1.6)],BO,16,c=(s*2.6,0,2.6))
    q=[V((s*2.6,0,2.6)),V((s*10,-1.5,7)),V((s*19.5,-3.5,14)),V((s*23.5,-5.5,24)),V((s*20.,-7,34)),V((s*11.5,-8,41))]; Q=[]
    for i in range(5):
        a_,b_,c_,d_=q[max(0,i-1)],q[i],q[i+1],q[min(5,i+2)]
        for j in range(7): t=j/7; Q.append(.5*((2*b_)+(c_-a_)*t+(2*a_-5*b_+4*c_-d_)*t*t+(3*b_-a_-3*c_+d_)*t**3))
    Q.append(q[-1]); p._sweep([(x,(1.55*(1-i/len(Q))**.55+.28)*(1+.05*math.sin(i*1.9+s))) for i,x in enumerate(Q)],BO,14,False,__import__('mathutils').Matrix.Identity(4),True)
# ---------------------------------------------------------------- done
sel=[a for a in sys.argv[1:] if a!='look']; bpy.context.view_layer.update()
for n_,(e,ps) in ALL.items(): [q.build() for q in ps]
bpy.context.view_layer.update()
if arg('look'):
    from PIL import Image; T_='/tmp/claude-0/s/694743953794/scratchpad/'; I=[]
    for n_,(e,ps) in ALL.items():
        if sel and n_ not in sel: continue
        if n_.startswith('hoard') and n_!='hoard_a' and not sel: continue
        B=[o.matrix_world@V(c) for o in[q.obj for q in ps if not q.name.startswith('N_rope')] for c in o.bound_box]; lo=V([min(b[i] for b in B) for i in range(3)]); hi=V([max(b[i] for b in B) for i in range(3)]); c=(lo+hi)/2; d=(hi-lo).length; big=(hi-lo); render(T_+f'tl_{n_}.jpg',(c.x+d*.62,c.y-d*1.02,c.z+d*.34),tuple(c),45,(460,340),16,sun_e=3.0); I.append(Image.open(T_+f'tl_{n_}.jpg'))
    n=4; W=Image.new('RGB',(n*460,-(-len(I)//n)*340)); [W.paste(m,(i%n*460,i//n*340)) for i,m in enumerate(I)]; W.save(T_+'tl.jpg',quality=88); print('RENDERED',len(I))
else: bake_ao([q.obj for _,ps in ALL.values() for q in ps],20,3.0); export('tarnland')
