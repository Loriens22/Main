"""Pocket Lint, 2.2 units across: what comes out of a pocket, and then goes looking for another one. Blue-grey fluff, felted in the middle, with everything in it that was in the pocket: a button, a length of red thread, the corner of a ticket, a crumb. It has no face. It has charge."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('lint'); A=lambda *p:np.array(p,float); rg=np.random.default_rng(8)
def core(x,y,z): d=ell(x,y,z,(0,0,0),(.78,.92,.66)); d=smin(d,ell(x,y,z,(.42,-.38,.12),(.44,.42,.40)),.3); d=smin(d,ell(x,y,z,(-.36,.44,-.10),(.46,.40,.42)),.3); d=smin(d,ell(x,y,z,(-.30,-.50,.22),(.36,.40,.33)),.3); return d+.13*noise(x,y,z,1.5,3)+.07*np.abs(noise(x,y,z,3.6,5))+.035*np.abs(noise(x,y,z,9.,7))
b.bone('root',(0,-.15,0),(0,.25,0)); LB=[('lobe_00',A(.55,-.42,.15)),('lobe_01',A(-.50,.52,-.12)),('lobe_02',A(-.38,-.62,.28)),('lobe_03',A(.45,.45,.20)),('lobe_04',A(0,0,.75)),('lobe_05',A(.1,-.05,-.72))]
for n,p in LB: b.bone(n,p*.25,p,'root')
def w(v):
    o={'root':np.full(len(v),.35)}; r=np.linalg.norm(v,axis=1)
    for n,p in LB: q=np.clip((v@unit(p))/np.maximum(r,1e-6),0,1)**3; o[n]=q*ss(.15,.6,r)*1.4
    z=sum(o.values()); return {k:a/z for k,a in o.items()}
b.sculpt('felt',core,(-1.35,-1.45,-1.2),(1.35,1.45,1.2),.036,15000,False,w=w)
from sculpt import normals
def surf(d):
    t=np.linspace(2.0,.1,200); p=d*t[:,None]; f=core(*p.astype(F).T); i=np.argmax(f<0); return p[i]
for i in range(430): # fibres, combed by nothing
    y=1-2*(i+.5)/430; a=i*2.39996; q=math.sqrt(1-y*y); d=A(q*math.cos(a),y,q*math.sin(a)); p=surf(d); u=unit(np.cross(d,rg.normal(size=3))); k=rg.uniform(.20,.62)*(1.6 if i%11==0 else 1); n=9; t=np.linspace(0,1,n); cu=rg.uniform(2,7); ph=rg.uniform(0,6); w2=np.cross(d,u); Q=p-d*.05+d*(k*np.sin(t*1.5)*.8)[:,None]+u*(k*.55*(t**1.5)*np.sin(t*cu+ph))[:,None]+w2*(k*.45*(t**1.3)*np.cos(t*cu*1.2+ph))[:,None]; b.tube('hair',Q,.0125*(1-.6*t),3,lambda v,W=w(p[None]):{a:np.full(len(v),c[0]) for a,c in W.items()},.35)
for j in range(9): # long loose threads all round it
    P=[]; a=rg.uniform(0,6.28); ax=unit(rg.normal(size=3)); u=unit(np.cross(ax,[.3,.2,1])); v_=np.cross(ax,u); 
    for k in range(26): q=a+k*.22; d=unit(u*math.cos(q)+v_*math.sin(q)+ax*.5*math.sin(k*.4+j)); P.append(surf(d)+d*(.04+.10*abs(math.sin(k*.5+j))))
    b.tube('red' if j==0 else 'blue' if j==1 else 'hair',path(P,70),.020 if j<2 else .013,5,w,.6)
# the things that were in the pocket
def frame(d): p=surf(unit(d)); n=unit(d); u=unit(np.cross(n,[.2,.3,1])); return p,n,u,np.cross(n,u)
p,n,u,v_=frame(A(.7,.55,.35)); m=48; R_=[(.0,.015),(.13,.015),(.155,.02),(.165,.045),(.21,.055),(.235,.03),(.235,-.03),(.0,-.04)]; an=np.linspace(0,2*pi,m); G=np.stack([[p+n*(.02+h_)+(u*math.cos(a)+v_*math.sin(a))*r for a in an] for r,h_ in R_]); b.sheet('button',G,.004,'lobe_03',1.3,np.stack(np.meshgrid(an/(2*pi),np.linspace(0,1,len(R_))),-1))
for q in range(4): a=q*pi/2+.4; b.ball('hole',p+n*.034+(u*math.cos(a)+v_*math.sin(a))*.055,.022,10,6,'lobe_03',.6,ax=n)
p,n,u,v_=frame(A(-.8,-.2,.45)); g=np.linspace(-1,1,14); GX,GY=np.meshgrid(g,np.linspace(-1,1,10)); TK=p[None,None]+(u*(GX*.30)[...,None])+(v_*(GY*.17)[...,None])+n*((.06+.10*(GX*.6+.3)**2+.03*np.sin(GY*3))[...,None]); b.sheet('ticket',TK,.006,'lobe_02',1.4,np.stack([(GX+1)/2,(GY+1)/2],-1))
for q in range(5): d=unit(rg.normal(size=3)); b.sculpt('crumb',lambda x,y,z,c=surf(d)+d*.02,s=rg.uniform(.05,.10):ell(x,y,z,c,(s,s*.8,s*.7))+.02*noise(x,y,z,14.,q),*(tuple(surf(d)-.16),tuple(surf(d)+.16)),.018,500,False,w='root',dens=.8)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,1.2,3); med=fbm(P,4,5); fine=fbm(P,17,7,4); fib=ridged(P*np.array([1,1.4,1],F)+med[:,None]*.12,14,11,4); fib2=ridged(P[:,[1,2,0]]*np.array([1,2.,1],F)-med[:,None]*.1,23,13,3); f_=np.maximum(fib,fib2); c=mix(np.broadcast_to(hx('5a6470'),(len(P),3)),hx('a7b2bd'),np.clip(.25+.75*f_+.35*big,0,1)); c=lay(c,'d6dadb',ss(.82,.97,f_)*.55); c=lay(c,'3a4250',ss(.45,.15,f_)*.6); c=lay(c,'8c7a78',ss(.15,.6,fbm(P,2.2,17))*.4); c=lay(c,'c4574e',ss(.93,.985,fib2)*ss(.0,.4,fbm(P,3.,29))*.6); h=.020*f_+.006*fine; ro=np.full(len(h),.96,F); tr=np.full(len(h),.30,F)
    k=T.is_('hair'); c[k]=mix(np.broadcast_to(hx('7f8b98'),c.shape),hx('e3e7e8'),np.clip(.5+big+.3*t,0,1))[k]; tr=np.where(k,.75,tr); k=T.is_('red'); c[k]=hx('b8352c'); k=T.is_('blue'); c[k]=hx('2f4f7d'); k=T.is_('button'); c[k]=mix(np.broadcast_to(hx('6d2f22'),c.shape),hx('a5563c'),np.clip(.5+med+.5*fine,0,1))[k]; ro=np.where(k,.22,ro); h=np.where(k,.0008*fine,h); k=T.is_('hole'); c[k]=hx('15100e'); k=T.is_('crumb'); c[k]=mix(np.broadcast_to(hx('a77b43'),c.shape),hx('e2c083'),np.clip(.5+med*2,0,1))[k]; h=np.where(k,.012*fine,h)
    k=T.is_('ticket'); pr=((np.abs(((t*9)%1)-.5)<.22)&(s>.12)&(s<.80)&(np.sin(s*140+np.floor(t*9)*7)>-.2))|((np.abs(s-.88)<.02)); pc=mix(np.broadcast_to(hx('d9b9a6'),c.shape),hx('efdccb'),np.clip(.5+med+.4*fine,0,1)); pc=lay(pc,'4a2a2e',pr*.75); c[k]=pc[k]; h=np.where(k,.002*fine,h); tr=np.where(k,.5,tr); return c,h,ro,None,tr
run(b,paint,[((2.6,3.4,1.6),(0,0,0),46),((2.0,1.3,1.0),(.3,.3,.15),52),((-2.6,-1.2,1.5),(-.2,0,.1),46),((0,-3.8,-1.),(0,0,0),46)],ao=.5,angle=66,size=1024,light=dict(sky=(.62,.60,.56),sky_e=.9))
