"""Mother Mould, 26 m across and 15 high: she has been sitting in the Compost for as long as there has been a Compost. Folds over folds like shawls, a face pushed into the front of them with the eyes shut, a crown of lit caps, and eight arms of root with good patient hands. She wants to know if you have eaten"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('mothermould'); rg=np.random.default_rng(91)
b.bone('root',(0,0,1.),(0,0,5.)); b.bone('body',(0,0,5.),(0,1.,9.),'root'); b.bone('head',(0,1.8,8.6),(0,4.2,10.4),'body'); b.bone('jaw',(0,3.0,8.3),(0,5.7,7.6),'head'); FZ=9.6
def folds(x,y,z,n,k,ph): q=np.arctan2(x,y); return .30*np.cos(z*k+1.1*np.sin(q*n+ph)+.6*np.sin(q*2.3+ph*2))
def f(x,y,z):
    r=np.sqrt((x/1.12)**2+(y+.8)**2); prof=12.2-1.02*np.clip(z,0,12)**1.0; prof=np.maximum(prof,.5); d=(r-prof-1.1*np.sin(np.arctan2(x,y+.8)*5+1.)*ss(7,0,z)*.8)*.66+folds(x,y,z,3,1.55,.4)*ss(10.,7.,z)*1.7; d=np.maximum(d,-z); d=smin(d,ell(x,y,z,(0,2.0,9.4),(4.2,3.9,4.3)),1.5); a=np.abs(x)
    d=smin(d,ell(a,y,z,(1.75,4.9,9.5),(1.45,1.1,1.15)),.7); d=smin(d,ell(x,y,z,(0,5.9,9.35),(.75,1.0,.95)),.55); d=smin(d,ell(a,y,z,(.55,6.15,8.95),(.45,.55,.40)),.3); d=smin(d,rc(a,y,z,(.35,5.7,11.35),(2.6,4.6,11.15),.50,.38),.5); d=smax(d,-ell(a,y,z,(1.60,6.05,10.40),(.92,.60,.42)),.35); d=smax(d,-ell(a,y,z,(1.60,6.15,10.38),(.66,.75,.62)),.12); d=smin(d,ell(x,y,z,(0,5.0,7.0),(1.7,1.2,.85)),.6); d=smin(d,rc(a,y,z,(.1,5.95,8.18),(1.7,5.35,8.30),.34,.22),.2); d=smin(d,rc(a,y,z,(.1,5.85,7.72),(1.55,5.3,8.0),.36,.20),.2); my=7.95+.10*a*a*.5; d=smax(d,-np.maximum(np.maximum(np.abs(z-my)-.09,a-2.1),3.6-y),.12)
    return d+.035*np.sin(a*0+z*8+2*np.sin(x*1.3))*ss(1.2,.4,np.abs(np.hypot(a-1.6,(z-10.4)*1.4)-1.15))
def W(v):
    z=v[:,2]; h=ss(7.0,8.6,z+.25*(v[:,1]-2)); bd=ss(2.5,6.,z)*(1-h); my=7.95+.05*v[:,0]**2; jw=h*ss(.05,-.15,z-my)*ss(3.4,4.6,v[:,1]); return {'root':1-h-bd,'body':bd,'head':h-jw,'jaw':jw}
b.sculpt('skin',lambda x,y,z:f(x,y,z)+.16*noise(x,y,z,.55,3)+.06*np.abs(noise(x,y,z,1.7,5)),(-14.5,-14.5,-.1),(14.5,12.5,14.6),.33,36000,False,w=W)
# shawls: thin sheets like bracket fungus, hung in rows
for r in range(6):
    z0=1.6+r*1.18; n=13-r
    for i in range(n):
        a=(i+.5*(r%2))/n*2*pi+rg.normal(0,.06); 
        if abs((a+pi)%(2*pi)-pi)<.52 and r>3: continue
        R0=float(max(.5,12.2-1.02*z0))*.94; c=A(R0*1.12*math.sin(a),-.8+R0*math.cos(a),z0); o=unit(A(math.sin(a)*1.05,math.cos(a),0)); sd=A(o[1],-o[0],0); v=np.linspace(0,1,9)[:,None]; u=np.linspace(-1,1,21)[None]; L=2.4*rg.uniform(.8,1.2); Wd=3.0-.22*r; rr=np.sqrt(np.clip(1-(u*.98)**2,0,1))**.7; PP=c+sd*(u*Wd*(.75+.25*v))[...,None]+o*(v*L*rr-.4)[...,None]+A(0,0,1)*(-.75*v**1.7*rr+.16*np.sin(u*13+r+i)*v+.25*np.cos(u*2))[...,None]; b.sheet('shelf',PP,.34*(1-.75*v**2)*np.ones_like(u),'root' if z0<3.5 else 'body',.9,np.stack(np.broadcast_arrays((u+1)/2,v),-1))
# crown
for i in range(26):
    a=i*2.39996; q=(i+.5)/26; r=3.9*math.sqrt(q); p=A(r*math.cos(a),1.6+r*.95*math.sin(a),12.9-.16*r*r*.75); 
    if p[1]>4.6 and p[2]<11.8: continue
    L=rg.uniform(1.4,3.4)*(1.25-.5*q); lean=A(p[0]*.10,(p[1]-1.6)*.10,1); e=p+unit(lean)*L; b.tube('stalk',path([p-A(0,0,.6),p+unit(lean)*L*.5+rg.normal(0,.1,3),e],10),.24*(1-.35*np.linspace(0,1,10)),9,'head',.7); m_=rg.uniform(.75,1.45); prof=[(.03,.62),(.40,.56),(.78,.30),(1.,-.06),(.98,-.16),(.60,.02),(.16,.05)]; aa=np.linspace(0,2*pi,23)[:-1]; X_=unit(np.cross(lean,[.1,1,0])); Y_=np.cross(unit(lean),X_); S_=np.array([[e+(X_*math.cos(t)+Y_*math.sin(t))*m_*max(r_,.02)*(1+.05*math.sin(t*5+i))+unit(lean)*m_*z_ for t in aa] for r_,z_ in prof]); loft(b,'cap',S_,'head',1.)
for i in range(130): # mould: pins with a bead
    a=rg.uniform(0,2*pi); q=rg.uniform(2.6,8.5); R0=max(.5,12.2-1.02*q); p=A(R0*1.05*math.sin(a),-.8+R0*.94*math.cos(a),q+.2); 
    if q>6.6 and math.cos(a)>.5: continue
    o=unit(A(math.sin(a),math.cos(a),1.1)); l=rg.uniform(.5,1.3); b.tube('pin',path([p-o*.4,p+o*l*.6,p+o*l+A(0,0,-.05)],6),.035,4,'root' if q<3.5 else 'body',.4); b.ball('bead',p+o*l,.115,8,6,'root' if q<3.5 else 'body',.5)
n0=len(b.parts)
for i in range(15): x=.12+.10*i; b.spike('tooth',(x,5.72-.16*x*x*.8,8.02+.05*x*x),(x*1.02,5.80-.16*x*x*.8,7.72+.05*x*x),.075,(0,.05,0),6,3,'head',.55,.7)
b.bone('lid_R',(1.6,5.74,10.38),(1.6,6.4,10.38),'head'); b.ball('eye',(1.60,5.74,10.38),.60,24,16,'head',1.1,ax=(.12,1,-.05)); u=np.linspace(-1.5,1.5,19); v=np.linspace(-.35,1.5,12); PP=np.array([[A(1.60,5.74,10.38)+.68*A(math.sin(a)*math.cos(q*.8),math.cos(a)*math.cos(q*.9),-math.sin(q)+.10)*(1+.012*math.sin(q*22)) for a in u] for q in v]); b.sheet('lid',PP,.06,'lid_R',1.1,np.stack(np.broadcast_arrays(np.linspace(0,1,19)[None],np.linspace(0,1,12)[:,None]),-1)); [b.spike('lash',A(1.60,5.74,10.38)+.70*A(math.sin(a)*.3,math.cos(a)*.1,-.92),A(1.60,5.74,10.38)+A(math.sin(a)*.62,.55*math.cos(a)+.25,-1.12),.035,(0,0,0),5,3,'lid_R',.6,.6) for a in np.linspace(-1.2,1.2,9)]
for k,(a,z0,up) in enumerate([(.62,5.2,3.6),(1.15,4.0,2.6),(1.75,4.6,4.4),(2.45,3.6,3.0)]): # arms of root, elbows out, hands ready
    R0=12.2-1.02*z0; p=A(R0*1.08*math.sin(a),-.8+R0*.95*math.cos(a),z0); o=unit(A(math.sin(a),math.cos(a),0)); K=[p-o*1.0,p+o*2.8+A(0,0,up*.6),p+o*5.6+A(-o[1]*.0,.9,up*.75),p+o*7.2+A(-o[0]*1.2,2.2,up*.15),p+o*7.4+A(-o[0]*2.2,3.0,-.2)]; nm=f'arm{k}_R'; b.chain(nm,K,'body'); Q=path(K,44); t=np.linspace(0,1,44); al=b.along(nm); [b.tube('bark',Q+np.stack([np.cos(t*7+j*2.1),np.sin(t*7+j*2.1),np.cos(t*6+j)],1)*(.30*(1-.6*t))[:,None],.36*(1-.50*t),9,al,.9) for j in range(3)]; w=A(*K[-1]); D=unit(A(*K[-1])-A(*K[-2])); X_=unit(np.cross(D,[0,0,1.])); Y_=np.cross(X_,D); b.sculpt('bark',lambda x,y,z,w=w,D=D:ell(x,y,z,tuple(w+D*.55),(.85,.85,.62))+.05*noise(x,y,z,2.,3),tuple(w+D*.55-1.2),tuple(w+D*.55+1.2),.12,900,False,w=f'{nm}_03',dens=.9)
    for i in range(5): q=(i-2)*.36 if i else -1.25; d=unit(D+X_*q*.9); s0=w+D*.7+X_*q*.8; L=[1.4,2.1,2.4,2.2,1.7][i]; fn=f'fg{k}{i}_R'; KK=[s0,s0+d*L*.42+Y_*.14,s0+d*L*.76-Y_*.05,s0+d*L-Y_*.42]; b.chain(fn,KK,f'{nm}_03'); qq=path(KK,18); tt=np.linspace(0,1,18); b.tube('bark',qq,.24*(1-.45*tt)*(1+.18*np.exp(-((tt-.42)/.06)**2)+.16*np.exp(-((tt-.76)/.06)**2)),8,b.along(fn),.8)
mirror_bones(b); b.mirror(n0)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.16,5); med=fbm(P,.55,7); m2=fbm(P,1.6,8); fin=fbm(P,5.,9,4); Wr=ridged(P,1.1,11,4); c=mix(np.broadcast_to(hx('8a6248'),(len(P),3)),hx('d8b48e'),np.clip(.45+.8*med+.2*fin,0,1)); c=lay(c,'4a2e22',ss(.42,.12,Wr)*.55); c=lay(c,'6f7a5a',ss(.10,.45,big+.35*m2)*ss(7.,3.,P[:,2])*.7); c=lay(c,'3a2418',ss(3.2,.0,P[:,2]+1.5*med)*.7); d1,_,ci=cell(P,.75,13); bl=ss(.42,.25,d1+.15*fin)*(ci>.58)*ss(8.6,7.2,P[:,2]); c=lay(c,'e8ece4',bl*.8); c=lay(c,'7aa8a0',ss(.24,.12,d1)*(ci>.58)*ss(8.6,7.2,P[:,2])*.8); fc=ss(3.4,5.0,P[:,1])*ss(7.2,8.4,P[:,2]); c=lay(c,'e8a088',fc*ss(.0,.6,med+.3)*.4); c=lay(c,'8a3a3a',np.exp(-((P[:,2]-7.95-.05*P[:,0]**2)/.38)**2)*fc*.65); h=.07*(Wr-.5)+.018*fin+.03*bl*np.abs(fbm(P,9.,23,2)); ro=.55-.1*Wr+.3*bl-.18*fc; em=0*h; tr=.32+.2*fc
    m=T.is_('shelf'); zb=np.abs((t*5+.4*med)%1-.5)*2; sc=mix(np.broadcast_to(hx('7a3a1e'),c.shape),hx('e0a060'),np.clip(zb*.7+.3*med+.1,0,1)); sc=lay(sc,'fff0d0',ss(.86,.98,t)); sc=lay(sc,'f0dcc0',ss(.0,-.4,T.n[:,2])); c[m]=sc[m]; h=np.where(m,.03*zb+.01*fin,h); ro=np.where(m,.6,ro); tr=np.where(m,.55*ss(.4,1,t)+.1,tr); em=np.where(m,.05*ss(.9,1.,t),em)
    m=T.is_('cap'); und=ss(-.0,-.35,T.n[:,2]); gl=np.abs(np.sin(s*2*pi*30)); cc=mix(np.broadcast_to(hx('c04a1c'),c.shape),hx('ffa040'),np.clip(.5+m2,0,1)); cc=cc+(mix(np.broadcast_to(hx('d06a20'),c.shape),hx('ffe0a0'),gl)-cc)*und[:,None]; d3,_,_=cell(P,1.9,29); cc=lay(cc,'ffe8c8',ss(.30,.22,d3)*(1-und)*.8); c[m]=cc[m]; em=np.where(m,.08+.55*und*gl,em); h=np.where(m,.02*und*gl,h); ro=np.where(m,.32,ro); tr=np.where(m,.7,tr)
    q=stempaint(T,'f0dcc0','b8977a','fff4e4',.6,5); m=T.is_('stalk'); c[m]=q[0][m]; h=np.where(m,q[1],h); tr=np.where(m,.5,tr); q=barkpaint(T,'7a5a40','2e2018','b89a74','6a7a3a',None,.45,15); m=T.is_('bark'); c[m]=q[0][m]; h=np.where(m,q[1],h); ro=np.where(m,q[2],ro); tr=np.where(m,.05,tr)
    m=T.is_('lid'); lc=mix(np.broadcast_to(hx('b88068'),c.shape),hx('e8b89a'),np.clip(.5+m2,0,1)); lc=lay(lc,'7a3a34',ss(.90,1.,t)*.7+.35*np.abs(np.sin(t*40))**4); c[m]=lc[m]; tr=np.where(m,.5,tr); ro=np.where(m,.4,ro)
    for n,k,e,r_ in(('pin','e8e0d0',0,.6),('bead','ffb040',.5,.2),('tooth','e8d8b0',0,.3),('lash','2a1810',0,.6)): m=T.is_(n); c[m]=hx(k); em=np.where(m,e,em); ro=np.where(m,r_,ro); h=np.where(m,0,h)
    c,h,ro=eyepaint(T,c,h,ro,'eye',iris='ffb038',pupil=.12); m=T.is_('eye'); em=np.where(m,.35*ss(.36,.3,s)*ss(.12,.15,s),em); return c,h,ro,em,tr
run(b,paint,[((26,34,17),(0,1,6.4),42),((3,25,12),(0,4,9.2),34),((-30,-26,22),(0,0,6),44)],size=2048,ao=3.,light=dict(sky=(.19,.17,.15),sky_e=1.6))
