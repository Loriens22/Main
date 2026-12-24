"""Mimic Crawler, 2.6 m across: an eight-armed hunter that looks like broken rock. Heavy brow over a slit eye, mantle and arms roofed with keeled flakes, pale suckers in two rows, hooks towards the tips, a claw at every end."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('mimic'); b.bone('root',(0,0,.36),(0,.2,.36)); b.bone('head',(0,.14,.40),(0,.50,.46),'root'); b.chain('mantle',[(0,.02,.40),(0,-.24,.47),(0,-.50,.46),(0,-.74,.38)],'root')
AR=[] # rest shape: arms out over the ground, the front ones reaching
for i,(an,l,h) in enumerate([(36,1.38,.46),(74,1.25,.44),(110,1.25,.42),(150,1.30,.44)]):
    a=math.radians(an); d=np.array([math.sin(a),math.cos(a),0]); s_=np.array([math.cos(a),-math.sin(a),0]); c0=np.array([.0,.17,.19]); AR.append([c0+d*.13,c0+d*.34*l+[0,0,h*.36],c0+d*.62*l+[0,0,h*.18]+s_*.05,c0+d*.88*l+[0,0,-.06]+s_*.02,c0+d*1.10*l+[0,0,-.155]-s_*.09,c0+d*1.26*l+[0,0,-.135]-s_*.24])
AP=[path(p,40) for p in AR]; ARD=lambda t:(.105*(1-t)**.75+.022)*(1+.10*np.exp(-((t-.05)/.08)**2))
def f(x,y,z):
    a=np.abs(x); d=ell(x,y,z,(0,-.30,.44),(.255,.46,.215)); d=smin(d,ell(x,y,z,(0,.12,.36),(.20,.26,.20)),.10); d=smin(d,ell(x,y,z,(0,.36,.47),(.150,.19,.165)),.09); d=smin(d,ell(x,y,z,(0,.49,.34),(.085,.10,.15)),.08); d=smin(d,ell(a,y,z,(.125,.43,.545),(.075,.10,.048)),.045); d=smin(d,ell(a,y,z,(.138,.445,.480),(.062,.068,.060)),.03); d=smax(d,-ell(a,y,z,(.188,.470,.480),(.042,.052,.040)),.012); d=smax(d,-rc(a,y,z,(.07,.56,.36),(.10,.53,.24),.008,.006),.02)
    for P in AP: 
        for i in range(0,8,2): t=i/39; d=smin(d,rc(a,y,z,P[i],P[i+2],float(ARD(t))*.98,float(ARD((i+2)/39))*.95),.055)
    d=smin(d,rc(a,y,z,(.16,.02,.24),(.20,.14,.20),.045,.030),.03); return d+.008*noise(x,y,z,11.,3)
hw=env(b,{'root':.25,'head':.20,'mantle':.24})
for i,P in enumerate(AR): b.chain(f'arm{i}_R',path(P,8),'root')
n0=len(b.parts)
def bodyw(v):
    R={'root':.26,'head':.19,'mantle':.25}; 
    for i in range(4): R[f'arm{i}_R_00']=.105; R[f'arm{i}_L_00']=.105
    return env(b,R,6)(v)
mirror_bones(b); b.sculpt('skin',f,(-.75,-.82,.0),(.75,.72,.80),.014,22000,True,w=bodyw); n0=len(b.parts)
for i,P in enumerate(AP):
    t=np.linspace(0,1,40); R=ARD(t); w=b.along(f'arm{i}_R'); T_,U,W=frames(P); b.tube('arm',P[4:],(R*.94)[4:],14,w,1.15)
    k=9
    for j in range(k): t0=.06+.80*(j/k)**.9; t1=t0+1.5*.86/k*(1-.25*j/k); scute(b,'flake',P,R,t0,min(t1,.95),w,1.55,.24,.20,.05,.16,th=.010,rows=8,cols=17,dens=1.25)
    rg=np.random.default_rng(i)
    for j in range(15): # suckers and hooks on the lower side
        t=.14+.80*j/15; q=t*39; P0=np.array([np.interp(q,range(40),P[:,k]) for k in range(3)]); u=np.array([np.interp(q,range(40),U[:,k]) for k in range(3)]); s_=np.array([np.interp(q,range(40),W[:,k]) for k in range(3)]); r=float(ARD(t))
        for sd in(-1,1):
            o=unit(-u*.86+s_*sd*.55); p=P0+o*r*.86; rr=.30*r+.002; z=np.array([0,.55,.95,1.05,.72,.55])*rr*1.0; b.tube('cup',p+o*z[:,None],np.array([.62,.80,1.05,.92,.62,.10])*rr,9,w,.8)
            if t>.42 and (j+(sd>0))%2: h=o+unit(P[min(int(q)+2,39)]-P[int(q)])*-.5; b.spike('hook',p+o*rr*.7,p+unit(h)*r*1.15,rr*.42,unit(P[min(int(q)+2,39)]-P[int(q)])*.25*r,6,5,w,.8,.7)
    e=P[-1]; d=unit(P[-1]-P[-4]); b.spike('hook',e-d*.03,e+d*.17+[0,0,-.03],.021,(0,0,.018),8,7,w,.8,1.); b.spike('hook',e-d*.06+[0,0,.0],e+d*.07+[0,0,-.055],.012,(0,0,.008),6,5,w,.8,.8)
b.ball('eye',(.171,.466,.480),.046,20,14,'head',ax=(.80,.60,-.05)); scute(b,'flake',path([(.085,.26,.515),(.160,.38,.535),(.172,.545,.500)],12),np.full(12,.058),.0,.9,'head',.95,.10,.30,.10,.35,up=(.55,.15,.85),th=.012,dens=1.3)
b.mirror(n0); S=dome([(.46,.10,.09,.53),(.34,.15,.12,.53),(.18,.20,.20,.42),(-.05,.25,.235,.39),(-.30,.285,.265,.40),(-.55,.22,.22,.41),(-.76,.07,.07,.42),(-.92,.02,.02,.42)]); rg=np.random.default_rng(2)
for j,y in enumerate([-.52,-.36,-.20,-.04,.12,.24]):
    g=1-.35*abs(y+.1)
    for a0,da in((.95,.22),(-.95,.22),(.62,.25),(-.62,.25),(.24,.24),(-.24,.24)):
        q=rg.uniform(-1,1,4); L=.27*g*(1+.2*q[0])*(.62 if y>.2 else 1); plate(b,'flake',S,a0+.06*q[1]+(.12 if j%2 else -.05)*np.sign(a0)*.7,y+.03*q[2],da*1.1,L,.028,.004+.006*(1-abs(a0)),.030,.055*(1+.5*q[3]),.010,hw,1.3,.75,.14,j*11+int(a0*20),14,11,1.2,.42)
for i in range(120): # bristles at the free edges
    a=rg.uniform(-1,1); y=rg.uniform(-.75,.3); p=S(np.array(a),np.array(y)); n=S.N(np.array(a),np.array(y)); l=rg.uniform(.02,.05); b.spike('hook',p+n*.02,p+n*(.03+l)+[0,-.02,0],.0022,k=3,n=2,w=hw,dens=.5)
def paint(T):
    P=T.p; q=P+np.stack([fbm(P,5,3),fbm(P,5,4),fbm(P,5,5)],1)*.05; d1,d2,ci=cell(q,13,3); e1,e2,_=cell(q,29,4); net=np.maximum(ss(.10,.0,d2-d1),.7*ss(.10,.0,e2-e1)*ss(-.1,.3,fbm(P,4,9))); big=fbm(P,2.4,11); med=fbm(P,9,13)
    c,h,ro=skinpaint(T,'2c2a2a','0d0e12','6e5a44',2.6,0,2.2,2.2); k,h2,r2=shellpaint(T,'2f2d2e','0c0d11','7f6b52',None,'4c3424',2.6,5,3,.55,.35,2.0); k=lay(k,'23344a',ss(.1,.6,big)*.55); k=lay(k,'c9a877',net*.55*ss(-.5,.3,med)); h2=h2+.0016*net; r2=r2-.04; c=lay(c,'c0a078',net*.45); c=lay(c,'24364c',ss(.15,.6,big)*.45); c=lay(c,'8a7a6c',ss(.30,.50,P[:,1])*T.is_('skin')*.16); c,h,ro=put(T,'flake',c,h,ro,k,h2,r2)
    un=ss(.25,-.55,T.n[:,2]); a=skinpaint(T,'3a2f2c','14110f','83684c',2.8,7,1.,1.4); ac=lay(a[0],'8a5058',un*.70); ac=lay(ac,'c9a877',net*.4*(1-un)); c,h,ro=put(T,'arm',c,h,ro,ac,a[1],a[2]); cu=np.broadcast_to(hx('c9a9a0'),c.shape).copy(); cu=lay(cu,'8a4e52',ss(.55,.95,T.s)); cu=lay(cu,'f0ddd0',ss(.30,.45,T.s)*ss(.65,.5,T.s)*.7); c,h,ro=put(T,'cup',c,h,ro,cu,0*h,0*h+.18); c,h,ro=clawpaint(T,'hook',c,h,ro,'8a6a4e','e8dcc4',.2,.9)
    c,h,ro=eyepaint(T,c,h,ro,'eye','a39066',.13,True,'2a2620'); return c,h,ro,None,np.where(T.is_('cup'),.7,np.where(T.is_('hook'),.3,np.where(T.is_('arm'),.25*un,0.)))
run(b,paint,[((1.9,2.4,1.0),(.05,.15,.25),46),((2.7,-1.2,1.3),(0,-.05,.25),42),((.62,1.45,.62),(.04,.38,.42),52),((-.2,.0,4.6),(0,.1,.25),42)],ao=.4,light=dict(sky=(.10,.18,.24),sky_e=1.4))
