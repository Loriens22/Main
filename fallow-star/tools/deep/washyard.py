"""What the washing on Jupiter hangs from, is wrung in, boiled in, pressed with and pegged by. Metres, +Z up."""
from bigkit import *
import bigkit; pi=math.pi; bigkit.SP[0]=1500; PW='pegwood'; CI='castiron'; ST='steel'; BR='brass'; CO='copperk'; RP='hemp'
def smooth(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def ropeto(p,pts,r,pitch,m=RP,n=None): # three strands
    P_=[V(q) for q in pts]; L_=[0]
    for a,b in zip(P_,P_[1:]): L_.append(L_[-1]+(b-a).length)
    T=L_[-1]; n=n or max(8,int(T/(r*1.5)))
    def at(s): i=max(0,min(len(P_)-2,next((k for k in range(len(L_)-1) if L_[k+1]>=s),len(P_)-2))); return P_[i].lerp(P_[i+1],(s-L_[i])/max(1e-6,L_[i+1]-L_[i]))
    for k in range(3):
        q=[]
        for i in range(n+1): s=T*i/n; c=at(s); t=(at(min(T,s+.1))-at(max(0,s-.1))).normalized(); a=t.cross(V((0,0,1)) if abs(t.z)<.9 else V((0,1,0))).normalized(); b=a.cross(t); h=s/pitch*2*pi+k*2.094; q.append(tuple(c+a*math.cos(h)*r*.5+b*math.sin(h)*r*.5))
        p.tube(q,r*.56,m,8)
def scroll(p,c,r,w,m,s=1,turns=1.6,a0=0,ax='y'): # a curl of cast iron
    q=[]
    for i in range(40): t=i/39; a=a0+s*t*turns*2*pi; k=r*(1-.82*t); q.append((c[0]+k*math.cos(a),c[1],c[2]+k*math.sin(a)))
    p.tube(q,w,m,8); p.cyl(q[-1],w*1.9,w*2.6,m,16,'y',bev=w*.4)
# ------------------------------------------------------------------ the top of a clothes prop: a whole tree, forked, whittled where it bears
L('prop'); p=P('PROP'); BW='bark#a89a84'
def trunk(u,v): z=-420+420*v; a=2*pi*u; r=(11.5-.004*(z+420))*(1+.05*nz(math.cos(a),math.sin(a),z/34,1.)+.03*nz(math.cos(a)*3,math.sin(a)*3,z/12,1.)); r*=1-.16*smooth(-66,-58,z); return((r+0)*math.cos(a)+3*nz(0,0,z/150,1.,4),r*math.sin(a)+3*nz(5,0,z/150,1.,4),z-34)
p.grid(trunk,40,90,BW,closed_u=True,tile=16,mfn=lambda u,v:PW if v>.855 else BW)
for s in(-1,1):
    def tine(u,v,s=s): t=v; c=V((3*nz(0,0,-34/150,1.,4)+s*(3+21*math.sin(t*1.25)),3*nz(5,0,-34/150,1.,4)*(1-t),-46+66*t)); a=2*pi*u; r=(8.6-4.4*t)*(1+.06*nz(math.cos(a)*2,math.sin(a)*2,t*5+s,1.))*(1 if t<.94 else math.sqrt(max(.02,1-((t-.94)/.06)**2))); return(c.x+r*math.cos(a),c.y+r*math.sin(a),c.z+r*.4*math.cos(a)*-s)
    p.grid(tine,28,40,PW,closed_u=True)
flesh(p,lambda X,Y,Z:smin(np.sqrt((X-0)**2+Y**2+((Z+44)*.62)**2)-10.6,np.sqrt((X)**2+(Y)**2+(Z+30)**2)-9,5.),(-16,-14,-66),(16,14,-14),1.3,PW,5200,16)
for z in(-88,-96): p.lathe([(10.9,z-2.2),(12.0,z-2),(12.0,z+2),(10.9,z+2.2)],CI,40,c=(1.5*nz(0,0,-.6,1.,4),0,0),cap=False); [p.cyl((12*math.cos(a),12*math.sin(a),z),.9,1.6,CI,8,rot=(0,pi/2,a),bev=.2) for a in [2*pi*i/9 for i in range(9)]]
for i in range(5): p.torus((0,0,-70+i*2.6),11.3,1.3,RP,40,8)
ropeto(p,[(9,-8,-62),(13,-9,-80),(12.5,-9,-104),(14,-11,-131)],1.2,7)
for i in range(23): p.box((10.9*math.cos(.4),10.9*math.sin(.4),-112-i*3.4-(i//5)*2.4),(.5,4.6,.7),'PLAIN_3a2c1c_.9_0',0,rot=(0,0,.4+ (0 if i%5!=4 else .0))) # tallied: washdays
# ------------------------------------------------------------------ the Mangle: axis along y. two rollers, gap 46
L('mangle'); RR,GAP,HL=122.,46.,420.; p=P('FRAME')
for nm,sg_ in(('a',1),('b',-1)):
    q=P('A_roll_'+nm,o=(0,0,sg_*(RR+GAP/2)))
    def rl(u,v): a=2*pi*u; y=-HL+2*HL*v; r=RR*(1-.012*(2*v-1)**2+.006*nz(math.cos(a)*3,y/90,math.sin(a)*3,1.,sg_)); r-=3.2*max(0,1-abs(((a/2/pi*9+.25*nz(y/160,0,0,1.,2))%1)-.5)*24)*(.4+.6*(nz(y/70,a*2,0,1.)>-.1)); return(r*math.cos(a),y,r*math.sin(a))
    q.grid(rl,150,44,PW,closed_u=True,tile=42)
    for s in(-1,1): q.lathe([(RR*.995,s*HL),(RR*1.02,s*(HL+3)),(RR*1.02,s*(HL+14)),(RR*.80,s*(HL+15)),(RR*.74,s*(HL+9)),(RR*.36,s*(HL+9)),(RR*.30,s*(HL+20)),(26,s*(HL+20)),(24,s*(HL+70)),(0,s*(HL+70))],CI,56,'y',cap=False); [q.box(((RR*.56)*math.cos(a),s*(HL+12),(RR*.56)*math.sin(a)),(RR*.50,6,12),CI,2,1,rot=(0,-a,0)) for a in [2*pi*i/8 for i in range(8)]]; [q.cyl((RR*.90*math.cos(a),s*(HL+16),RR*.90*math.sin(a)),4,6,CI,8,'y',bev=.8) for a in [2*pi*i/16 for i in range(16)]]
    # toothed wheel at the near end
    g=[(lambda a,r:(r*math.cos(a),r*math.sin(a)))(2*pi*(i+f)/36,r) for i in range(36) for f,r in((0,138),(.18,152),(.36,152),(.54,138))]; q.poly([(x,z) for x,z in g],CI,26,'y') if 0 else None
    N_=36; out=[];
    for i in range(N_):
        for f,r in((.02,143),(.20,157),(.38,157),(.56,143)): a=2*pi*(i+f+(0 if sg_>0 else .5))/N_; out.append((r*math.cos(a),r*math.sin(a)))
    n=len(out)
    for y0,y1 in((-HL-62,-HL-36),):
        q.grid(lambda u,v:(out[int(round(u*n))%n][0],y0+(y1-y0)*v,out[int(round(u*n))%n][1]),n,1,CI,closed_u=True,smooth=False,flip=True)
        for y,fl in((y0,False),(y1,True)): q.grid(lambda u,v,y=y:(lambda o:(o[0]*(1-v)+122*o[0]/math.hypot(*o)*v,y,o[1]*(1-v)+122*o[1]/math.hypot(*o)*v))(out[int(round(u*n))%n]),n,1,CI,closed_u=True,smooth=False,flip=fl)
        q.lathe([(122,y0),(122,y0+8),(40,y0+8),(40,y0-4),(30,y0-6)],CI,48,'y',cap=False); q.lathe([(122,y1),(122,y1-8),(40,y1-8)],CI,48,'y',cap=False); [q.box((82*math.cos(a),(y0+y1)/2,82*math.sin(a)),(84,16,18),CI,3,1,rot=(0,-a,0)) for a in [2*pi*i/6 for i in range(6)]]
for s in(-1,1): # two side frames, and nobody spared the ornament
    y=s*(HL+96); T=44
    for sx in(-1,1):
        p.tube([(sx*172,y,330),(sx*178,y,150),(sx*170,y,0),(sx*184,y,-170),(sx*236,y,-380),(sx*300,y,-640),(sx*330,y,-990),(sx*322,y,-1372)],20,CI,14,smoothn=5); p.tube([(sx*150,y-14*s,320),(sx*154,y-14*s,150),(sx*148,y-14*s,0),(sx*160,y-14*s,-170),(sx*212,y-14*s,-380)],7,CI,8,smoothn=5)
        scroll(p,(sx*236,y,250),62,8,CI,sx,1.5,pi/2+ (0 if sx>0 else 0)); scroll(p,(sx*110,y,-330),58,8,CI,-sx,1.6,pi/2); scroll(p,(sx*250,y,-470),50,7,CI,sx,1.5,0 if sx<0 else pi); scroll(p,(sx*96,y,-520),46,7,CI,sx,1.5,pi/2)
        p.lathe([(26,-10),(34,-4),(34,6),(26,12)],CI,24,c=(sx*184,y,-172),cap=False); p.lathe([(24,-10),(32,-4),(32,6),(24,12)],CI,24,c=(sx*174,y,150),cap=False)
    for sx in(-1,1): # it stands on castors, and no two of them ever pointed the same way
        with p.at(sx*322,y,-1372,0,0,{(-1,-1):.5,(1,-1):-2.2,(-1,1):2.7,(1,1):-.35}[(sx,s)]):
            p.lathe([(19,34),(24,30),(24,14),(31,8),(36,0),(36,-14),(30,-20),(0,-20)],CI,36,cap=False); [p.cyl((28*math.cos(k*pi/2+.4),28*math.sin(k*pi/2+.4),7),4,5,CI,6,bev=.8) for k in range(4)]; p.lathe([(26,-20),(31,-23),(31,-29),(26,-32),(20,-32)],BR,36,cap=False)
            p.box((10,0,-39),(62,74,16),CI,6,3); [p.tube([(16,q*31,-38),(26,q*33,-54),(38,q*33,-74),(40,q*33,-88)],9.5,CI,14,smoothn=4) for q in(-1,1)]; [p.lathe([(17,-6),(19,0),(17,6),(7,8)],CI,24,'y',(40,q*33,-86),cap=False) for q in(-1,1)]
            p.cyl((40,0,-86),7,88,ST,18,'y',bev=2); [p.cyl((40,q*44,-86),11,7,ST,6,'y',bev=1.2) for q in(-1,1)]
            p.lathe([(60,-19),(61,-17),(61,17),(60,19),(45,19),(42,14),(42,-14),(45,-19),(60,-19)],PW,64,'y',(40,0,-86),cap=False,tile=42); p.lathe([(61,-20),(64,-19),(65,-15),(65,15),(64,19),(61,20)],CI,64,'y',(40,0,-86),cap=False)
            p.lathe([(8,-25),(17,-25),(20,-20),(20,20),(17,25),(8,25)],BR,32,'y',(40,0,-86),cap=False); [p.tube([(40+18*math.cos(k*pi/4),0,-86+18*math.sin(k*pi/4)),(40+44*math.cos(k*pi/4),0,-86+44*math.sin(k*pi/4))],6.5,CI,10) for k in range(8)]
    for z,h,x in((-236,34,190),(-640,30,300),(318,48,182)): p.box((0,y,z),(x*2,30,h),CI,7,2)
    p.box((0,y,-(RR+GAP/2)),(300,34,52),CI,8,2); p.lathe([(52,-20),(56,-14),(56,14),(52,20),(27,20),(27,-20),(52,-20)],BR,32,'y',(0,y,-(RR+GAP/2)),cap=False); p.box((0,y,RR+GAP/2),(300,34,46),CI,8,2); p.lathe([(52,-20),(56,-14),(56,14),(52,20),(27,20),(27,-20),(52,-20)],BR,32,'y',(0,y,RR+GAP/2),cap=False) # bearings
    p.cyl((0,y,268),15,150,ST,18); [p.torus((0,y,200+k*7),17,2.2,ST,22,6) for k in range(9)]; p.cyl((0,y,352),34,14,BR,28,bev=3); [p.tube([(0,y,360),(44*math.cos(a),y+44*math.sin(a),366)],5,BR,8) for a in(0,pi/2,pi,3*pi/2)]; [p.lathe([(0,8),(7,5),(8,0),(6,-6),(0,-8)],BR,14,c=(44*math.cos(a),y+44*math.sin(a),366),cap=False) for a in(0,pi/2,pi,3*pi/2)]
p.box((0,0,392),(120,2*(HL+130),58),CI,10,2); [p.box((sx*62,0,392),(6,2*(HL+120),44),CI,2) for sx in(-1,1)]; p.box((0,0,430),(150,2*(HL+140),16),CI,5,2)
for k in range(17): p.lathe([(0,38),(6,30),(3,24),(9,14),(11,4),(8,0)],CI,12,c=(0,-(HL+110)+k*(HL+110)/8,438),cap=False)
for sx in(-1,1): d=P('DECAL_THRESHER & DAUGHTERS'+('_e' if sx>0 else '_w')); d.grid(lambda u,v:(sx*66,sx*(u-.5)*640,368+48*v),20,2,'DECAL_THRESHER & DAUGHTERS',uvfn=lambda u,v:(u,v),flip=False)
p.grid(lambda u,v:(-150+(-1)*70*(math.cos(pi*v)),-HL-40+2*(HL+40)*u,-300-46*math.sin(pi*v)),30,16,'enamel#d8d4c6'); p.grid(lambda u,v:(-150-73*(math.cos(pi*v)),-HL-40+2*(HL+40)*u,-300-49*math.sin(pi*v)),30,16,'enamel#d8d4c6',flip=True); [p.tube([(-150-72*math.cos(pi*i/16),s*(HL+40),-300-47*math.sin(pi*i/16)) for i in range(17)],4,CI,8) for s in(-1,1)] # the tray for what comes out
c=P('A_crank',o=(0,-HL-150,RR+GAP/2)); c.torus((0,0,0),212,13,CI,72,12,'y'); [c.tube([(28*math.cos(a),0,28*math.sin(a)),(110*math.cos(a+.16),6,110*math.sin(a+.16)),(204*math.cos(a),0,204*math.sin(a))],10,CI,10,smoothn=5) for a in [2*pi*i/6 for i in range(6)]]; c.cyl((0,0,0),36,60,CI,28,'y',bev=6); c.tube([(0,20,0),(0,150,0)],20,ST,16); c.tube([(176,-10,0),(176,-34,0)],14,BR,14); c.lathe([(0,-150),(17,-146),(22,-120),(18,-84),(22,-52),(17,-34)],PW,24,'y',(176,0,0),cap=False)
# ------------------------------------------------------------------ the Copper
L('copper'); p=P('COPPER')
pf=[(0,-268),(90,-262),(180,-236),(252,-184),(298,-110),(318,-36),(326,0),(338,10),(350,8),(352,-4),(344,-10),(338,-6)]
p.lathe(pf,CO,96,cap=False); p.lathe([(0,-276),(92,-270),(184,-243),(259,-190),(306,-113),(327,-37),(335,-4)][::1],CO,96,cap=False)
for i in range(6): a0=2*pi*i/6+.3; p.tube([(r*math.cos(a0),r*math.sin(a0),z) for r,z in((92,-271),(186,-244),(261,-190),(308,-113),(329,-37),(336,-6))],5,CO,8,smoothn=3); [p.lathe([(0,3),(4,2),(5,0)],BR,8,c=((np.interp(t,[0,.25,.5,.75,1],[95,186,261,308,331])+5)*math.cos(a0+d),(np.interp(t,[0,.25,.5,.75,1],[95,186,261,308,331])+5)*math.sin(a0+d),np.interp(t,[0,.25,.5,.75,1],[-272,-246,-193,-114,-30])),rot=(0,pi/2-.2,a0),cap=False) for t in [k/16 for k in range(17)] for d in(-.035,.035)]
for a in(0,pi): # handles you could moor a ship to
    with p.at(340*math.cos(a),340*math.sin(a),-30,rz=a): p.box((6,0,0),(16,70,44),CO,6,2); [p.cyl((12,y,0),7,22,CO,14,'x',bev=2) for y in(-24,24)]; p.torus((24,0,-34),36,8,CI,40,12,'x')
p.lathe([(352,-60),(392,-66),(396,-96),(372,-104),(340,-98),(336,-64)],CI,96,cap=False)
for i in range(3): a=2*pi*i/3+.9; p.tube([(376*math.cos(a),376*math.sin(a),-84),(410*math.cos(a),410*math.sin(a),-220),(392*math.cos(a),392*math.sin(a),-420),(450*math.cos(a),450*math.sin(a),-640)],26,CI,14,smoothn=5)
# a brass fender between two of the legs, with a plate on it, for whatever is to be kept warm
FA0,FA1=1.22,2.67; fz=lambda a,r,z:(r*math.cos(a),r*math.sin(a),z)
for z,fl_ in((-478,False),(-486,True)): p.grid(lambda u,v:fz(FA0+(FA1-FA0)*u,296+94*v*(1-.16*math.sin(u*pi)),z),64,8,CI,flip=not fl_,tile=20)
for r0 in(296,): p.grid(lambda u,v:fz(FA0+(FA1-FA0)*u,r0,-478-8*v),64,1,CI,flip=True,tile=20)
p.grid(lambda u,v:fz(FA0+(FA1-FA0)*u,296+94*(1-.16*math.sin(u*pi)),-478-8*v),64,1,CI,tile=20)
for z,q in((-448,3.6),(-478,4.6)): p.tube([fz(FA0+(FA1-FA0)*i/40,300+94*(1-.16*math.sin(i/40*pi)),z) for i in range(41)],q,BR,14)
for i in range(13): a=FA0+(FA1-FA0)*(i+.5)/13; r=300+94*(1-.16*math.sin((i+.5)/13*pi)); p.lathe([(0,-478),(3.4,-477),(2.2,-470),(3.6,-463),(2.2,-456),(3.4,-450),(0,-444)],BR,16,c=fz(a,r,0),cap=False)
for a in(FA0,FA1): p.lathe([(0,-490),(9,-489),(10,-478),(6,-470),(7,-452),(10.5,-442),(9,-430),(0,-424)],BR,28,c=fz(a,396,0),cap=False)
L('posser'); p=P('POSSER') # the dolly: stirs, unattended
p.lathe([(0,430),(9,428),(12,420),(10.5,400),(10,60),(13,40),(20,22),(24,10)],PW,28,cap=False); p.tube([(-74,0,392),(74,0,392)],8.5,PW,16); [p.lathe([(0,6),(9,4),(9.5,-4),(0,-6)],PW,16,'x',(s*76,0,392),cap=False) for s in(-1,1)]
p.lathe([(24,12),(44,2),(72,-24),(84,-58),(86,-70),(80,-70),(68,-30),(40,-6),(20,0)],CO,48,cap=False); [p.cyl((58*math.cos(a),58*math.sin(a),-15),9,14,'PLAIN_20120a_.8_0',16,rot=(.75*math.sin(a),-.75*math.cos(a),0)) for a in [2*pi*i/7 for i in range(7)]]
L('soap'); p=P('SOAP'); flesh(p,lambda X,Y,Z:rc(np.stack([X,Y+0*X,Z+4*np.exp(-(X/40)**2-(Y/22)**2)],-1),(50,27,15),9) if 0 else (np.linalg.norm(np.maximum(np.abs(np.stack([X,Y,Z],-1))-np.array([46,22,9]),0),axis=-1)-8+3.4*np.exp(-(X/34)**2-(Y/17)**2)*(Z>0)+.9*np.sin(X*.21+Y*.1)*np.exp(-np.abs(np.abs(Y)-24)/6)),(-62,-36,-24),(62,36,24),1.7,'soap',9000,38)
d=P('DECAL_SUNDAY~_soap'); d.grid(lambda u,v:((u-.5)*62,(v-.5)*20,17.2-3.4*math.exp(-(((u-.5)*62)/34)**2-(((v-.5)*20)/17)**2)),20,10,'DECAL_SUNDAY~',uvfn=lambda u,v:(u,v))
# ------------------------------------------------------------------ the iron, which somebody has left on. point towards +Y
L('iron'); p=P('IRON')
def ol(t): # outline of the sole, 0..1
    a=2*pi*t; y=math.sin(a); x=math.cos(a); Y=62*y if y>0 else 46*sg_e(y,.5); X=(34*(1-max(0,y)**1.8)**.62)*sg_e(x,.55); return X,Y
def sg_e(v,e): return math.copysign(abs(v)**e,v)
def ring(z,k,dy=0): return lambda t:(ol(t)[0]*k,ol(t)[1]*k+dy,z)
Lv=[(0,1.0),(.8,1.015),(5,1.015),(6.5,1.0),(7,.96),(16,.92),(24,.80),(29,.62),(31,.40)]
p.grid(lambda u,v:(lambda i,f:tuple(V(ring(*Lv[i])(u)).lerp(V(ring(*Lv[i+1])(u)),f)))(min(len(Lv)-2,int(v*(len(Lv)-1))),v*(len(Lv)-1)-min(len(Lv)-2,int(v*(len(Lv)-1)))),72,16,CI,closed_u=True,mfn=lambda u,v:'sole' if v<.26 else CI); p.grid(lambda u,v:tuple(V(ring(31,.40)(u))*(1-v)+V((0,2,31.6))*v),72,2,CI,closed_u=True); p.grid(lambda u,v:tuple(V(ring(0,1.)(u))*(1-v)+V((0,2,0))*v),72,8,'sole',closed_u=True,flip=True)
E_=P('EMIT_rim'); E_.tube([ring(-.2,.985)(i/90) for i in range(90)],1.1,'EMIT_ff5a1c_2.6',8,closed=True); [E_.box((sx*(33.6-.3*abs(y)*.4 if y<20 else 27),y,3.2),(.8,4,1.2),'EMIT_ff7a28_2',.2) for sx in(-1,1) for y in(-30,-18,-6)]
for y in(-24,26): p.tube([(0,y,29),(0,y*1.02,44),(0,y*.96,58)],3.4,BR,14,smoothn=4); p.lathe([(7,28),(7.6,31),(5.2,34),(4,35)],BR,24,c=(0,y,0),cap=False)
p.lathe([(0,-40),(4.4,-39),(6.4,-32),(7.2,-12),(6.6,4),(7.4,18),(6.2,34),(4,41),(0,42)],PW,28,'y',(0,1,61),cap=False); [p.lathe([(6.6,y-1),(7.6,y-.6),(7.6,y+.6),(6.6,y+1)],BR,28,'y',(0,1,61),cap=False) for y in(-33,35)]
d=P('DECAL_NO. 7'); d.grid(lambda u,v:((u-.5)*26,-6+(v-.5)*11,31.9),2,2,'DECAL_NO. 7',uvfn=lambda u,v:(u,v)); [p.cyl((22*math.cos(a),-6+26*math.sin(a),26.3),1.6,2,BR,10,bev=.4) for a in(.8,2.3,3.9,5.5)]
# ------------------------------------------------------------------ the peg basket
L('basket'); p=P('BASKET'); BX,BY,BH=88,58,74
def bk(u,v,o=0.): a=2*pi*u; k=.80+.20*math.sin(v*pi*.56); n=52; w=1.9*math.sin(a*n/2+ (int(v*26)%2)*pi)*(1-.0*v); return((BX*k+w+o)*math.cos(a),(BY*k+w+o)*math.sin(a),-BH/2+BH*v+.9*math.sin(v*26*pi)*.0)
p.grid(lambda u,v:bk(u,v),208,26,'wicker',closed_u=True,tile=13); p.grid(lambda u,v:bk(u,v,-2.6),208,13,'wicker#c8b48c',closed_u=True,tile=13,flip=True); p.grid(lambda u,v:(BX*.80*math.cos(2*pi*u)*v,BY*.80*math.sin(2*pi*u)*v,-BH/2+1.5),60,8,'wicker',closed_u=True,uvfn=lambda u,v:(BX*.80*math.cos(2*pi*u)*v/13,BY*.80*math.sin(2*pi*u)*v/13)); p.grid(lambda u,v:(BX*.80*math.cos(2*pi*u)*v,BY*.80*math.sin(2*pi*u)*v,-BH/2-1.),60,8,'wicker',closed_u=True,flip=True,uvfn=lambda u,v:(BX*.80*math.cos(2*pi*u)*v/13,BY*.80*math.sin(2*pi*u)*v/13))
for k in range(26): z=k/26; p.tube([tuple(V(bk(i/104,z+.02))*1.0+V((1.1*math.cos(2*pi*i/104)*(1 if (i+k)%2 else -.6),1.1*math.sin(2*pi*i/104)*(1 if (i+k)%2 else -.6),0))) for i in range(104)],1.05,'wicker#b89a62',5,closed=True) if k%2==0 else None
for ph in(0,2.09,4.19): p.tube([((BX*1.0+2.6*math.cos(i*.46+ph))*math.cos(2*pi*i/123),(BY*1.0+2.6*math.cos(i*.46+ph))*math.sin(2*pi*i/123),BH/2+1.5+2.6*math.sin(i*.46+ph)) for i in range(123)],2.0,'wicker#b89a62',7,closed=True)
for ph in(0,2.09,4.19): p.tube([((BX*.99+0)*math.cos(pi*i/70),2.4*math.cos(i*.5+ph),BH/2-2+104*math.sin(pi*i/70)+2.4*math.sin(i*.5+ph)*.6) for i in range(71)],2.3,'wicker#b89a62',7)
ropeto(p,[(0,0,BH/2+104),(0,1,BH/2+190),(0,0,BH/2+330)],3.2,17); p.torus((0,0,BH/2+107),7,3.2,RP,22,8,'y')
# ------------------------------------------------------------------ the airer: a folding clothes-horse, opened and forgotten
L('airer'); p=P('AIRER'); AW,AH=210,330
for s in(-1,1):
    for x in(-AW,AW): beam(p,(x,s*96,-AH/2),(x,s*4,AH/2),15,9,PW,s*3+x,14,(1,0,0),.02)
    for k in range(5):
        t=.12+.80*k/4; y=s*(96+(4-96)*t); z=-AH/2+AH*t; p.lathe([(5.2,-AW),(5.4,-AW*.5),(5.0,0),(5.4,AW*.5),(5.2,AW)],PW,20,'x',(0,y,z),cap=False); [p.lathe([(0,0),(3.6,.4),(5.2,2),(5.6,6)],PW,18,'x',(q*(AW+8)-q*0-(0 if q>0 else 0),y,z),cap=False) for q in(1,)]
for x in(-AW,AW): p.cyl((x,0,AH/2-2),7,34,BR,18,'x',bev=1.5); [p.box((x,s*9,AH/2-10),(17,15,20),BR,1.5,1,rot=(s*.28,0,0)) for s in(-1,1)]; p.tube([(x,-52,0),(x,0,-6),(x,52,0)],1.6,RP,6,smoothn=5)
# ------------------------------------------------------------------ a wire hanger, and what caught on it
L('hanger'); p=P('HANGER'); HG=[(-68,0,0),(-60,0,-4.5),(60,0,-4.5),(68,0,0),(64,0,4),(10,0,30),(3,0,34),(0,0,40)]; p.tube([(-62,0,3.4),(-67,0,0),(-60,0,-4.2),(-30,0,-4.6),(30,0,-4.6),(60,0,-4.2),(67,0,0),(62,0,3.4),(12,0,27),(3.4,0,32),(1.6,0,38)],1.45,ST,12,smoothn=5); p.tube([(-62,0,3.4),(-12,0,27),(-3.4,0,32),(-1.6,0,38)],1.45,ST,12,smoothn=5); p.tube([(1.5*math.cos(a)*1.4,1.5*math.sin(a)*1.4,32+a*.62) for a in [i*.5 for i in range(38)]],1.0,ST,8); p.tube([(0,0,43),(0,0,56),(7,0,64),(17,0,64),(23,0,56),(19,0,47)],1.45,ST,12,smoothn=6)
L('wreck'); p=P('WRECK'); CV='canvas#c9b48a'; WD='wood#8a6238' # PIPIT: a basket, a hoop, and what is left of the gasbag. the size people are
def gb(u,v,o=0.): a=2*pi*u; e=.5; c,s=math.copysign(abs(math.cos(a))**e,math.cos(a)),math.copysign(abs(math.sin(a))**e,math.sin(a)); k=.90+.10*v; return((1.7*k+o+.02*math.sin(a*30))*c,(1.35*k+o+.02*math.sin(a*30))*s,-1.1+1.25*v)
p.grid(gb,120,14,'wicker#a88a58',closed_u=True,tile=.7); p.grid(lambda u,v:gb(u,v,-.07),60,8,'wicker#7a6440',closed_u=True,tile=.7,flip=True); p.box((0,0,-1.08),(3.1,2.4,.08),'planks#7a5c3a',.01); p.tube([gb(i/60,1,.0) for i in range(60)],.07,'leather#5a3a24',8,closed=True)
hp=[(1.5*math.cos(a),1.2*math.sin(a),2.5+.12*math.sin(a*2)) for a in [2*pi*i/30 for i in range(30)]]; p.tube(hp,.05,WD,8,closed=True); [p.tube([gb((i+.5)/8,1.),hp[int((i+.5)/8*30)]],.018,RP,5) for i in range(8)]
def bag(u,v): # collapsed over the wire and hanging down one side like a coat
    a=(u-.5)*2; w=4.6*math.sin(pi*min(.98,.12+.88*v))**.7+.5; x=a*w; dr=1-abs(a)**2; z=9.5-(7.6+3.4*(a>.3)*0)*v**1.2-3.0*v*abs(a)+(2.4*math.sin(a*7+v*3)+1.1*math.sin(a*15-v*9))*.22*(.3+v); y=1.6*math.cos(pi*v*.9)+.9*math.sin(a*9+v*5)*(.25+v*.5)+1.1*v*dr; return(x,y-1.4,z)
rip=lambda u,v:nz(u*7,v*4.5,1,1.)+.35*nz(u*21,v*14,3,1.)>.34 and .1<v<.95
p.grid(bag,150,130,CV,mfn=lambda u,v:None if rip(u,v) else ('canvas#a7472f' if int(u*10)%3==0 else CV),tile=2.2); p.grid(lambda u,v:(lambda q:(q[0],q[1]+.03,q[2]))(bag(u,v)),150,130,CV,mfn=lambda u,v:None if rip(u,v) else ('canvas#a7472f' if int(u*10)%3==0 else CV),flip=True,tile=2.2)
for k in range(9): p.tube([bag((k+.5)/9,i/20) for i in range(21)],.022,RP,5)
[p.tube([hp[i*3%30],tuple(V(bag((i+.5)/10,.72)))],.016,RP,5) for i in range(10)]; p.box((-.9,.5,-.72),(.9,.6,.62),WD,.02); p.box((-.9,.5,-.39),(.94,.64,.05),BR,.01); p.cyl((.9,-.6,-.75),.18,.6,'enamel#a8382c',18,bev=.02); p.box((.7,.7,-.95),(.5,.36,.12),'quilt#6a7a8a',.03,2)
for s in(-1,1): d=P('DECAL_PIPIT~_'+str(s)); d.grid(lambda u,v:((u-.5)*1.9*s,s*1.40,-.75+.5*v),8,2,'DECAL_PIPIT~',uvfn=lambda u,v:(u,v),flip=s>0)
bigkit.ANG.update(mangle=(.75,-.75,.25),copper=(.6,-.7,.45),posser=(.7,-.9,.2),iron=(.75,.75,.42),basket=(.6,-.8,.5),airer=(.55,-.95,.25),wreck=(.55,-1.0,.15),hanger=(.35,-1.,.2),prop=(.5,-1.1,.15),soap=(.5,-.7,.6))
finish('washyard',4,20,30.)
