"""Ferracaris depressa, built 1 m long and shown at 8-30 cm: a flat grazer of wet rock. Two head shields, seven lapping bands with rounded lobes, a skirt of side plates, glassy pink spines round the brim and a tail fan, seven pairs of pale jointed legs."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('ferracaris'); b.bone('root',(0,.05,.12),(0,.25,.12)); b.bone('head',(0,.22,.12),(0,.5,.08),'root'); b.chain('spine',[(0,.05,.12),(0,-.10,.12),(0,-.25,.115),(0,-.40,.10),(0,-.56,.08)],'root')
T=[(.47,.10,.03,.02,.07),(.36,.20,.05,.04,.085),(.1,.225,.07,.05,.09),(-.2,.20,.06,.045,.09),(-.42,.12,.035,.03,.08),(-.52,.03,.01,.01,.07)]; bw=env(b,{'root':.2,'spine':.18,'head':.18},6); b.sculpt('skin',lambda x,y,z:body(T,2.3)(x,y,z)+.0015*noise(x,y,z,40.,2),(-.3,-.56,0),(.3,.52,.2),.008,7000,True,w=bw)
S=dome([(.56,.13,.035,.055),(.48,.215,.075,.055),(.32,.275,.125,.052),(.08,.30,.155,.05),(-.18,.275,.142,.05),(-.40,.20,.105,.05),(-.56,.10,.05,.05),(-.66,.03,.015,.05)],1.05)
def lobe(y0,L,am,part,lift,rise,seed,cols=61,rows=12,lob=.30,curl=0.):
    """a lapping band whose sides are drawn out backwards into round lobes"""
    rg=np.random.default_rng(seed); u,v=np.meshgrid(np.linspace(-1,1,cols),np.linspace(0,1,rows)); aa=np.abs(u); e=1+lob*np.exp(-((aa-.80)/.17)**2)-.10*np.exp(-((aa-.52)/.10)**2)-.55*np.clip((aa-.90)/.10,0,1)**2+.03*np.sin(u*25+seed); y=y0-L*v*e-.03*aa**2*(1-v); P=S(am*u,np.maximum(y,-.69)); N=S.N(am*u,np.clip(y,-.63,.53)); h=lift+rise*v**1.5+.006*np.exp(-((aa-.80)/.15)**2)*v+.0035*np.sin(u*17+seed)*np.sin(v*5)-curl*v**3; P=P+N*h[...,None]; b.sheet(part,P,.0075*(1-.75*aa**8)*(1-.8*v**5),bw,1.2,np.stack([aa,v],-1))
for j in range(9): y=-.46+.088*j; lobe(y,.155,.93-.03*(j==0),'shell',.004,.012+.004*math.sin(j*2.1),j,lob=.34)
# side skirt: lower plates under the lobes
for j in range(7):
    y=-.36+.092*j
    for s in(-1,1): plate(b,'shell',S,s*1.08,y+.05,.17,.15,.010,-.006,.010,.004,.006,bw,1.9,.7,.05,j*3+int(s+1),12,11,1.,.45)
u,v=np.meshgrid(np.linspace(-1,1,65),np.linspace(0,1,18)) # head shields: the second lies on the first
for k,(y0,L,am,lf) in enumerate([(.555,.24,1.06,.004),(.455,.235,1.02,.014)]):
    aa=np.abs(u); y=y0-L*v*(1+.35*np.exp(-((aa-.82)/.18)**2)*v-.5*np.clip((aa-.92)/.08,0,1)**2)-.13*aa**2.4*(1-v)*(1 if k==0 else .45); P=S(u*am,y); P=P+S.N(u*am,np.clip(y,-.6,.52))*(lf+.012*v**1.5+.005*np.exp(-(u/.10)**2)*np.sin(v*pi)+.004*np.sin(u*11+k)*np.sin(v*6))[...,None]; b.sheet('shell',P,.008*(1-.7*aa**8)*(1-.75*v**5),bw,1.25,np.stack([aa,v],-1))
rg=np.random.default_rng(5)
for i in range(46): # glassy spines under the front brim
    a=-1.12+2.24*i/45; y=.555-.13*abs(a)**2.4; p=S(np.array(a),np.array(y)); l=.036+.022*rg.uniform()+.016*(abs(a)>.5); o=unit(np.array([a*.55,.75-.4*abs(a),-.75])); b.spike('glass',p+[0,-.008,.002],p+o*l,.0052,(0,.10*l,-.12*l),6,5,'head',.75,.9)
for s in(-1,1):
    for j in range(7):
        for q in range(4): y=-.40+.092*j+q*.021; p=S(np.array(s*1.12),np.array(y)); l=.022+.012*rg.uniform(); b.spike('glass',p,p+unit(np.array([s*.8,-.35,-.6]))*l,.0038,(0,0,-.08*l),5,4,bw,.75,.8)
for i in range(15): # tail fan: curved blades
    a=(i/14-.5)*2; d=unit(np.array([math.sin(a*1.15),-math.cos(a*1.15),.10])); r0=np.array([.05*a*2,-.52,.062]); L=.155*(1-.25*abs(a)); t=np.linspace(0,1,9)[:,None]; q=np.linspace(-1,1,5)[None]; sd=unit(np.cross(d,[0,0,1.])); w=(.013*np.sin(np.clip(t*.88+.12,0,1)*pi)**.8+.001); Q=r0+d*(L*t)[...,None]+np.array([0,0,1.])*(.045*t**2*(1-.3*abs(a))+.004*(1-q*q)*np.sin(t*pi))[...,None]*[[[1,1,1]]]+sd*(w*q)[...,None]; b.sheet('glass',Q,.0035*(1-.7*t)*np.ones_like(q),'spine_03',.9,np.stack(np.broadcast_arrays(t,np.abs(q)),-1))
n0=len(b.parts)
for i in range(7):
    y=.27-.092*i; x=.15+.035*math.sin((i+1)/8*pi); o=(.05-.018*i); P=[(x*.8,y,.075),(x+.100,y+o*.7,.062),(x+.150,y+o,-.040)]; seglimb(b,'leg',f'leg{i}_R',P,[.017,.0145,.0095],'root' if i<3 else f'spine_{min(3,(i-3))//1:02d}',9,.22,.70,.8,None,.8)
    q=[np.array(p) for p in P]; 
    for A,B_,r,nm in((q[0],q[1],.0165,f'leg{i}_R_00'),(q[1],q[2],.0150,f'leg{i}_R_01'),(q[1]*.45+q[2]*.55,q[2],.0125,f'leg{i}_R_01')): t=np.linspace(.25,.95,6); b.tube('leg',A+(B_-A)*t[:,None],r*(1+.28*np.sin((t-.25)/.7*pi)**2),9,nm,.8)
    b.spike('claw',q[2]+[0,0,.004],q[2]+[.010,.008,-.012],.0055,(0,0,.002),5,3,f'leg{i}_R_01',dens=.6)
for i,(x,l,o) in enumerate([(.045,.14,.02),(.085,.10,.05)]): feeler(b,'glass',f'ant{i}_R',[(x,.50,.055),(x+o,.55,.05),(x+o*2,.50+l,.045),(x+o*2.8,.50+l*1.35,.06)],.0045,.0010,'head',2,5,14,.7)
b.ball('eye',(.105,.462,.108),.0105,12,8,'head',ax=(.5,.5,.6),dens=.8)
for p in b.bones[:]:
    if '_R' in p[0]: b.bone(b.other(p[0]),p[1]*[-1,1,1],p[2]*[-1,1,1],b.other(p[3]) if p[3] else None)
b.mirror(n0)
def paint(T):
    c,h,ro=skinpaint(T,'8f7f78','4a3a3c','cdbcb0',5.,0,.5,.6); k,h2,r2=shellpaint(T,'66564e','241c22','b59c86','6a6440','8a4636',4.6,6,3,.35,.6,1.5); s,t=T.s,T.t; big=fbm(T.p,6,41); k=lay(k,'6a5468',ss(-.1,.5,big)*.55); mica=ss(.50,.62,cell(T.p,150,5)[2])*ss(.42,.2,cell(T.p,150,5)[0])*ss(0,.4,fbm(T.p,18,43)); k=lay(k,'d8b878',mica*.55); rim=np.maximum(ss(.80,1.,t),ss(.90,1.,s)); k=lay(k,'c98f8c',rim*.60); k=lay(k,'8fb0a4',ss(.6,1,t)*ss(.66,.80,s)*ss(1.,.9,s)*.45); r2=r2-.14; c,h,ro=put(T,'shell',c,h,ro,k,h2,r2)
    g=np.broadcast_to(hx('c98a94'),c.shape).copy(); g=lay(g,'f3dfe0',ss(.15,.9,s)); g=lay(g,'8a4250',ss(.22,0,s)*.7); gl=T.is_('glass'); c[gl]=g[gl]; h=np.where(gl,.0006*np.sin(t*9),h); ro=np.where(gl,.12,ro); l=skinpaint(T,'a99b8c','6b5a52','ddd2c0',6.,9,.5,.8); lc=lay(l[0],'70584e',ss(.8,1.,t)*.4); c,h,ro=put(T,'leg',c,h,ro,lc,l[1],l[2]); c,h,ro=clawpaint(T,'claw',c,h,ro,'b9a58c','4a372c'); c,h,ro=eyepaint(T,c,h,ro); tr=np.where(gl,.95,np.where(T.is_('shell'),rim*.8+.12,.35)); return c,h,ro,None,tr
run(b,paint,[((.75,1.05,.42),(.02,.06,.06),50),((1.1,-.25,.30),(0,-.02,.06),44),((.33,.98,.16),(.05,.42,.07),55),((-.05,.0,1.9),(0,-.03,.05),45)],size=1536,ao=.08,light=dict(sky=(.40,.46,.52),sky_e=1.0))
