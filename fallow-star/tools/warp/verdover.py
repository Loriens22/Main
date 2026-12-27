"""What has grown over the things people left on Verdantis: the shelter, the rover that stayed, the posts. Fitted to their shapes (tools/blender/wdprops.py, vdprops.py). Three grades each. verdover.py [look [names]]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); vf=open(os.path.join(HERE,'verdflora.py')).read(); exec(vf.split("SET={'grass_a'")[0])
def creep(K,q,C,r0,r1,tile=.9,k=1.):
    """a root that lies on something: thick where it comes from the ground, thin at its end"""
    C=np.asarray(C,float); n=len(C); K.tube('VDBARK',C,lambda i,th:(r0+(r1-r0)*(i/(n-1))**.8)*(1+(.13*np.cos(th*3+i*.6)+.06*np.cos(th*7-i) if q==0 else 0))*(1+.18*math.exp(-(((i/(n-1)*7)%1-.5)/.12)**2) if q==0 else 1),[10,5,3][q],tile=tile)
def path(P,m):
    from scipy.interpolate import CubicSpline as CS; P=np.asarray(P,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); return CS(L/L[-1],P)(np.linspace(0,1,m))
def beard(K,q,p,l,r,n=2,leaves=True):
    """strands that hang down"""
    for i in range(n if q<2 else 1):
        a=r.uniform(0,6.28); L=l*r.uniform(.6,1.1); e=p+A2(a)*r.uniform(0,.05); C=np.stack([e,e+[r.normal(0,.02),r.normal(0,.02),-L*.5],e+[r.normal(0,.03),r.normal(0,.03),-L]]); twig(K,C,.009 if q==0 else .014,.003,2,[4,3,3][q],.15); K.P[-1]=K.P[-1][:5]+(np.linspace(0,.7,3).repeat(len(K.P[-1][5])//3),)+K.P[-1][6:]
        if leaves and q<2:
            for j in range([7,3][q]): u=(j+.7)/[7,3][q]; b=j*2.4; leaf(K,e+(C[-1]-e)*u,unit(A2(b)*.8-Zu*.6),A2(b),L*r.uniform(.14,.24)+.03,.035 if q==0 else .06,1 if j%2 else 2,[(3,2),(2,2)][q],.4,.05,.45,r.normal(0,.3),sw=.3+.4*u)
D,H=1.18,2.42; PR=np.array([(2.35,-.10),(1.75,-.02),(1.30,.18),(1.30,.70),(1.27,1.45),(.91,2.08),(.20,2.46),(-.45,2.50),(-1.10,2.54)]); PL=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(PR,axis=0),axis=1))]); PL/=PL[-1]
def roof(t,off=0.): t=np.asarray(t,float); y,z=np.interp(t,PL,PR[:,0]),np.interp(t,PL,PR[:,1]); y2,z2=np.interp(np.clip(t+.02,0,1),PL,PR[:,0]),np.interp(np.clip(t+.02,0,1),PL,PR[:,1]); y1,z1=np.interp(np.clip(t-.02,0,1),PL,PR[:,0]),np.interp(np.clip(t-.02,0,1),PL,PR[:,1]); dy,dz=y2-y1,z2-z1; l=np.hypot(dy,dz); return y+dz/l*off,z-dy/l*off
def cover(K,q,seed):
    """over the shelter: they come out of the ground behind it, go up the back wall and look over the edge of the roof"""
    r=np.random.default_rng(seed); ends=[]
    for i,(x0,x1,te,r0) in enumerate([(-1.75,-1.15,1.0,.085),(-.95,-1.62,1.0,.060),(-.30,.15,.86,.075),(.55,.95,1.0,.090),(1.30,.62,.72,.055),(1.85,1.72,.93,.070),(-1.35,-.60,.78,.050)]):
        m=[44,14,6][q]; t=np.linspace(0,te,m); rr=r0+(.018-r0)*(t/te)**.8; y,z=roof(t,0.); y,z=[a+b for a,b in zip((y,z),(0,0))]; Y,Z=np.array([roof(tt,.035+.75*R) for tt,R in zip(t,rr)]).T; X=x0+(x1-x0)*(t/te)**1.3+.13*np.sin(t*9+seed+i*2)+.05*np.sin(t*23+i); Z[0]-=.3; C=np.stack([X,Y,Z],1); creep(K,q,C,r0,.018,1.1); ends.append((C,te,rr))
        for j in range([4,2,0][q]): # side roots
            k=int(m*r.uniform(.25,.8)); s=1 if (i+j)%2 else -1; n=[14,6][q]; u=np.linspace(0,1,n); tt=np.clip(t[k]+u*r.uniform(.10,.24),0,1); Y,Z=np.array([roof(a,.030) for a in tt]).T; xx=X[k]+s*r.uniform(.25,.60)*np.sin(u*1.45)+.03*np.sin(u*13+j); creep(K,q,np.stack([np.clip(xx,-1.96,1.96),Y,Z],1),rr[k]*.55,.008,.6)
        if te==1.: # over the edge
            p=C[-1]; e=p+[r.normal(0,.05),-.10,-.02]; g=path([p,e,e+[.02,-.02,-r.uniform(.25,.42)],e+[-.01,.02,-r.uniform(.55,.80)]],[12,5,3][q]); creep(K,q,g,.020,.006,.5); [beard(K,q,g[int(len(g)*a)],.34,r,1) for a in((.35,.65,.95) if q<2 else (.6,))]
    for i in range([13,9,4][q]): # moss in the lee of the roots, thicker where the water runs
        x=-1.75+3.5*((i*.618)%1); t=.50+.48*((i*.377)%1); y,z=roof(t,.01); S=r.uniform(.14,.34); M=Kit(); cushion(M,q,seed+i,S,S*.42); 
        for p in M.P: K.P.append((p[0],p[1]+np.array([x,float(y),float(z)-.02]))+p[2:])
    for i in range([16,9,4][q]): # ferns and blades on the roof and behind
        c=ends[i%len(ends)]; k=int(len(c[0])*r.uniform(.42,.96)); p=c[0][k]; tuft(K,q,p+Zu*.01,unit(Zu+[r.normal(0,.25),r.normal(0,.25),0]),r.uniform(.14,.34),[7,4,2][q],.9,r,[1.7,2.3,3.6][q],None,(.05,.40),.5,2 if i%3 else 0)
    for i in range([5,3,1][q]): # little lamps along the front edge
        M=Kit(); caps(M,q,seed+40+i,[12,8,5][q],.17,.10,.20); x=[-1.5,-.72,.32,1.12,1.70][i]; y,z=roof(.90+.05*(i%2),.01)
        for p in M.P: K.P.append((p[0],p[1]+np.array([x,float(y),float(z)]))+p[2:])
    for i in range([9,5,2][q]): beard(K,q,np.array([-1.85+.47*i if q==0 else -1.8+.9*i,-1.12,2.50]),r.uniform(.18,.5),r,2)
    # brackets on the left cheek, one above another, and a root round the corner post
    for i in range([5,4,2][q]): R=.13+.05*((i*3)%4)/3; shell(K,q,np.array([-1.97,.62-.30*(i%3)+.05*i,.32+.17*i]),unit([-1.,.1,.28]),unit([.1,.15,1.]),R,.20,1.5,seed+i,False)
    m=[34,10,5][q]; t=np.linspace(0,1,m); a=t*9.5+.8; creep(K,q,np.stack([-1.95+.075*np.cos(a)*(1+1.5*(1-t)**6),-1.085+.075*np.sin(a)*(1+1.5*(1-t)**6),-.12+2.45*t],1),.042,.012,.6)
    for i in range([6,3,0][q]): a=i*2.4; tuft(K,q,np.array([-2.15+.3*math.cos(a),1.35-.55*i+.1,.0]),Zu,r.uniform(.25,.5),[7,4][q],.8,r,[1.6,2.3][q],None,(.03,.4),.5,2 if i%2 else 0)
deck=lambda x,y:.665+.115*x+.085*y
def rovergrown(K,q,seed):
    """over NIMBUS 2: it has not moved for a long time, and it has been taken for a stone"""
    r=np.random.default_rng(seed); up=.035
    R_=[([(-1.55,.35,-.15),(-1.0,.30,.16),(-.68,.20,.44),(-.45,.16,.64),(-.10,.10,None),(.30,.22,None),(.50,.34,None),(.74,.46,.40),(1.15,.62,.02),(1.5,.7,-.2)],.085,.030),
        ([(-1.35,-.75,-.15),(-.92,-.66,.18),(-.72,-.60,.40),(-.50,-.42,.62),(-.20,-.30,None),(.12,-.18,None),(.34,.0,None),(.40,.25,None),(.33,.52,None),(.20,.76,.60),(.10,.98,.18),(.0,1.3,-.12)],.070,.022),
        ([(1.45,-.30,-.15),(.98,-.22,.20),(.72,-.10,.52),(.46,-.02,.74),(.22,.02,None),(-.04,.30,None),(-.30,.52,None),(-.46,.70,.52),(-.62,.95,.12),(-.7,1.2,-.1)],.062,.020),
        ([(.95,-1.25,-.12),(.74,-.98,.20),(.62,-.80,.42),(.44,-.60,.70),(.30,-.44,None),(.05,-.50,None),(-.14,-.44,None)],.045,.010),
        ([(-1.1,1.15,-.12),(-.86,.90,.18),(-.66,.66,.42),(-.48,.50,.60),(-.30,.38,None),(-.28,.10,None),(-.36,-.20,None)],.050,.012)]
    for i,(P,a,b) in enumerate(R_):
        P=[(x,y,deck(x,y)+up+a*.35 if z is None else z) for x,y,z in P]; C=path(P,[40,14,7][q]); creep(K,q,C,a,b,.9)
        for j in range([3,2,0][q]): k=int(len(C)*r.uniform(.35,.8)); s=1 if j%2 else -1; e=C[k]+[r.normal(0,.12),s*r.uniform(.2,.38),0]; e[2]=max(deck(e[0],e[1])+.012,.0) if abs(e[0])<.44 and abs(e[1])<.70 else C[k][2]-.22; md=(C[k]+e)/2+[0,0,.02]; creep(K,q,path([C[k],md,e],[8,4][q]),a*.36,.006,.5)
        if q<2: [tuft(K,q,C[int(len(C)*u)]+Zu*.01,unit(Zu+[r.normal(0,.3),r.normal(0,.3),0]),r.uniform(.12,.26),[6,4][q],.9,r,[1.7,2.3][q],None,(.05,.4),.5,2 if j%2 else 0) for j,u in enumerate((.32,.55,.78))]
    for i,(x,y,S) in enumerate([(-.22,.30,.26),(.16,.06,.17),(.04,-.42,.14),(-.12,.58,.19),(.33,-.22,.12),(-.34,-.08,.13)][:[6,5,3][q]]):
        M=Kit(); cushion(M,q,seed+i,S,S*.46)
        for p in M.P: K.P.append((p[0],p[1]+np.array([x,y,deck(x,y)-.01]))+p[2:])
    def lay(fn,args,x,y,z=None):
        M=Kit(); fn(M,q,*args)
        for p in M.P: K.P.append((p[0],p[1]+np.array([x,y,deck(x,y)+.01 if z is None else z]))+p[2:])
    lay(crosier,(seed+3,5,.42),.30,.50,.99); lay(caps,(seed+4,16,.15,.13,.22),-.26,.12,deck(-.26,.12)+.09); lay(caps,(seed+5,12,.20,.12,.16),.10,.60,deck(.1,.6)+.04); lay(finger,(seed+6,16,.13,.10),.34,-.40); lay(bubble,(seed+7,3,.26),-.36,.48,deck(-.36,.48)+.02); lay(finger,(seed+8,20,.17,.14),-.98,-.30,.0); lay(caps,(seed+9,18,.22,.20,.15),-1.0,.72,.0)
    if q<2: [beard(K,q,np.array([x,y,deck(x,y)-.03]),.26,r,2) for x,y in((-.46,.3),(-.46,-.2),(.46,.1),(.30,-.72),(-.1,-.72),(.1,.74),(-.3,.74))]
    if q<2: [tuft(K,q,np.array([x,y,-.02]),Zu,l,[8,5][q],.8,r,[1.5,2.2][q],None,(.03,.4),.5,c) for x,y,l,c in((-1.02,-.02,.44,0),(.98,.30,.38,2),(.92,-.62,.5,0),(-.55,1.02,.42,2),(.5,1.02,.34,0),(-.62,-1.0,.36,2))]
def climber(K,q,seed,h,R):
    """round a post"""
    r=np.random.default_rng(seed); n=[40,12,5][q]; t=np.linspace(0,1,n); 
    for k in range([3,2,1][q]): a=t*(6.5+2*k)*(1 if k%2 else -1)+k*2.1+seed; z=-.10+h*(1-.22*k)*t; w=R+.020+.30*(1-t)**7; creep(K,q,np.stack([w*np.cos(a),w*np.sin(a),z],1),.022-.004*k,.006,.5)
    for i in range([7,4,2][q]): u=r.uniform(.05,.95); a=r.uniform(0,6.28); tuft(K,q,A2(a)*(R+.03)+Zu*h*u,unit(A2(a)+Zu*.8),r.uniform(.08,.16),[5,3,2][q],.8,r,[1.7,2.3,3.4][q],None,(.05,.4),.5,2 if i%2 else 0)
    [tuft(K,q,A2(i*2.4)*(R+.10),unit(A2(i*2.4)*.5+Zu),r.uniform(.18,.34),[6,4,2][q],.8,r,[1.6,2.3,3.6][q],None,(.03,.4),.5,0 if i%3 else 2) for i in range([5,3,1][q])]
SET={'over_a':(cover,(3,)),'over_b':(rovergrown,(5,)),'over_c':(climber,(7,.72,.030)),'over_d':(climber,(9,2.3,.055))}
solid=lambda nm:None
src=open(os.path.join(HERE,'lyragiants.py')).read()
rest=src[src.index("if 'look' in ARG:"):].replace("obs.append((f'{nm}_c',)+solid(nm).mesh(f'{nm}_c',(i%10*140.,i//10*140.,0))); i+=1","pass").replace('lygiants.glb','vdover.glb').replace(",20,5.)",",20,.35)").replace("['pale_a','cap_a','weep_a']","list(SET)").replace("'isle' in n","False").replace("min(3,len(I))","min(4,len(I))").replace("w/gi","w/vo").replace("(.75,.25,.28,1)","(.10,.16,.15,1)").replace("(.45,.72,.86),1.1","(.60,.85,.82),1.2").replace("640","720")
exec(rest)
