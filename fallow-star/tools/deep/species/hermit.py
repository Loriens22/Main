"""Red Dune Hermit, built 1 m long and shown at 15-45 cm: a domed rust-red shell of three overlapping pairs of plates with dust lying on it, folded mouth plates under the brim, six ringed legs that end in one point."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('hermit'); T=[(.44,.16,.10,.05,.24),(.30,.25,.14,.09,.24),(0,.30,.16,.11,.24),(-.28,.24,.12,.09,.24),(-.44,.12,.06,.05,.24),(-.48,.03,.02,.02,.24)]; base=body(T,2.3); b.bone('root',(0,0,.26),(0,.2,.26)); b.bone('head',(0,.30,.24),(0,.50,.20),'root'); b.chain('spine',[(0,0,.26),(0,-.25,.26),(0,-.5,.24)],'root')
def f(x,y,z):
    a=np.abs(x); d=base(x,y,z); d=smin(d,ell(x,y,z,(0,.42,.205),(.145,.12,.085)),.03)
    for k,(cx,cy,cz,rx,ry,rz) in enumerate([(.035,.515,.20,.045,.045,.085),(.085,.49,.20,.040,.05,.080),(.128,.455,.205,.034,.05,.070)]): tz=np.clip((cz+rz-z)/(2*rz),0,1); d=smin(d,ell(a,y,z,(cx-.012*tz,cy,cz),(rx*1.05,ry*1.1,rz*1.12))+.022*tz*tz+.006*np.exp(-((a-cx-.01*np.sin(z*60))/.005)**2),.004) # folded mouth plates
    return d+.004*noise(x,y,z,14.,3)
hw=env(b,{'root':.3,'spine':.3,'head':.16}); b.sculpt('skin',f,(-.4,-.55,.05),(.4,.62,.5),.0105,14000,True,w=hw)
S=dome([(.60,.20,.12,.21),(.54,.30,.22,.20),(.38,.40,.33,.19),(.12,.455,.395,.185),(-.12,.45,.39,.185),(-.36,.36,.30,.19),(-.52,.22,.17,.20),(-.62,.06,.05,.21)],.92)
u,v=np.meshgrid(np.linspace(-1,1,71),np.linspace(0,1,20)); aa=np.abs(u) # an inner lining to the shell, so nothing shows through the seams
P=S(u*1.02,.575-1.16*v-.10*aa**3*(1-v)+.10*aa**3*v); b.sheet('lin',P,.012,hw,.7,np.stack([aa,v],-1))
for j,(y,L,lf) in enumerate([(-.10,.48,.006),(.20,.50,.014),(.555,.50,.022)]):
    for s_ in(-1,1): # each plate runs from the crest to the brim, lower corner drawn back
        U=np.linspace(0,1,34)[None]; Vv=np.linspace(0,1,24)[:,None]; U_,V_=np.broadcast_arrays(U,Vv); e=1+.16*np.exp(-((U_-.70)/.22)**2)-.25*np.clip((U_-.88)/.12,0,1)**2+.10*np.exp(-(U_/.10)**2)+.012*np.sin(U_*23+j); yy=y-L*V_*e-(.13*U_**3*(1-V_) if j==2 else .05*U_*(1-V_)); a=s_*(U_*1.045-.012); Pn=S(a,np.clip(yy,-.615,.595)); h=lf+.020*V_**2+.012*np.exp(-(U_/.05)**2)+.006*np.sin(U_*8+j)*np.sin(V_*5+s_)+.010*np.exp(-((U_-.42)/.03)**2)*V_*(j==2); Pn=Pn+S.N(a,np.clip(yy,-.6,.56))*h[...,None]; b.sheet('shell',Pn,.016*(1-.6*U_**8)*(1-.7*V_**6),hw,1.3,np.stack([U_,V_],-1))
n0=len(b.parts)
LP=[[(.20,.30,.21),(.36,.46,.175),(.42,.56,.0)],[(.25,.02,.21),(.45,.06,.175),(.52,.09,.0)],[(.20,-.25,.21),(.38,-.38,.170),(.45,-.46,.0)]]
for i,q in enumerate(LP):
    b.chain(f'leg{i}_R',q,'root' if i<2 else 'spine_00'); q=[np.array(p) for p in q]
    for A,B_,r0,r1,nm,n in((q[0],q[1],.070,.066,f'leg{i}_R_00',4),(q[1]+(q[1]-q[2])*.08,q[2],.066,.012,f'leg{i}_R_01',6)):
        for m in range(n):
            t0,t1=m/n,(m+1.35)/n; t=np.linspace(t0,min(t1,1.),6); R=np.interp(t,[0,1],[r0,r1])*(.86+.24*((t-t0)/(t1-t0))**1.5); b.tube('ring',A+(B_-A)*t[:,None],R,14,nm,1.)
        for e in range(12): a_=rg_=e*2.4; t=.12+.8*(e/12); d=unit(B_-A); u_=unit(np.cross(d,[.3,.2,1])); w_=np.cross(d,u_); D=u_*math.cos(a_)+w_*math.sin(a_); o=A+(B_-A)*t; r=np.interp(t,[0,1],[r0,r1]); b.spike('thorn',o+D*r*.95,o+D*r*1.28+d*.022,.0065,k=4,n=2,w=nm,dens=.6)
    b.spike('claw',q[2]+[0,0,.05],q[2]+[.004,.006,-.012],.0165,k=8,n=5,w=f'leg{i}_R_01',dens=.8)
mirror_bones(b); b.mirror(n0); b.ball('eye',(.112,.455,.262),.011,10,7,'head',ax=(.6,.7,.3)); b.ball('eye',(-.112,.455,.262),.011,10,7,'head',ax=(-.6,.7,.3))
def paint(T):
    P=T.p; s,t=T.s,T.t; med=fbm(P,8,3); fine=fbm(P,40,5,3); c,h,ro=skinpaint(T,'5a3024','24120e','8a5038',3.,0,1.4,1.2); k,h2,r2=shellpaint(T,'6e2a1e','2a0f0c','a85838',None,'3a1a18',3.,8,3,.5,.25,1.6); k=lay(k,'2c1816',ss(-.1,.5,fbm(P,2.2,7))*.6); gr=cell(P,95,9); dust=ss(-.25,.5,T.n[:,2]-.45+.7*med+.6*ss(.12,.0,s)+.35*ss(.8,1,t)); g=np.clip(1-(gr[0]/.6)**2,0,1); m=dust*ss(.15,.5,g+.35*fine); k=mix(k,np.where((gr[2]>.5)[:,None],hx('b5562e'),hx('8a3c20')),m*.85); h2=h2+.0032*g*m; r2=.52+.35*m-.10*ss(.6,.95,s); c,h,ro=put(T,'shell',c,h,ro,k,h2,r2); l=shellpaint(T,'7a4a38','2e1812','a87858',None,None,4.,4,7,.5,.2,1.4); d2=ss(.0,.8,T.n[:,2]+med)*.55; c,h,ro=put(T,'ring',c,h,ro,lay(l[0],'a04c2a',d2),l[1],l[2]+.25); c,h,ro=put(T,'thorn claw',c,h,ro,lay(np.broadcast_to(hx('6a3a2a'),c.shape).copy(),'c89a78',ss(.3,1,s)),0*h,0*h+.45); c[T.is_('lin')]=hx('1c0d0a'); c,h,ro=eyepaint(T,c,h,ro); return c,h,np.clip(ro+.10*(1-T.is_('eye')),.04,1),None,0*h
run(b,paint,[((1.05,1.55,.55),(.02,.08,.22),48),((1.75,-.35,.75),(0,-.02,.22),44),((.30,1.25,.30),(0,.42,.22),48),((-.05,.0,2.4),(0,0,.2),45)],size=1536,ao=.2,light=dict(sky=(.55,.40,.32),sky_e=1.0))
