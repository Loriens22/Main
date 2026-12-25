"""Jack, fifteen units with everything out (seventy-five metres). A tin box with his name round it, a letter to a side; a handle; fifty metres of spring; and on the end of that a jumping spider's face in porcelain, eight eyes, two of them very large, and four arms in white gloves that do not know what to do with themselves. Everything that goes up and down is a bone of its own under the root, so that the spring can be shut."""
from giantkit import *
b=Beast('jack'); rr=np.random.default_rng(71); H=1.6; ZB,ZT,N_=.45,10.4,10; b.bone('root',(0,0,.2),(0,.5,.2))
for i in range(N_): z=ZB+(ZT-ZB)*i/N_; b.bone(f'spr{i}',(0,0,z),(0,0,z+(ZT-ZB)/N_),'root')
b.bone('top',(0,0,ZT),(0,0,ZT+.4),'root'); b.chain('chest',[(0,0,ZT+.4),(0,.02,ZT+1.2),(0,.06,ZT+2.0)],'top'); HC=A(0,.18,ZT+3.46); b.bone('neck',(0,.06,ZT+2.0),(0,.10,ZT+2.62),'chest_01'); b.bone('head',(0,.10,ZT+2.62),(0,.10,ZT+3.4),'neck'); b.tube('china',path([A(0,.06,ZT+2.0),A(0,.10,ZT+2.5),A(0,.12,ZT+3.0)],10),np.interp(np.linspace(0,1,10),[0,.6,1],[.30,.26,.34]),18,'neck',1.)
def sw(v):
    t=(v[:,2]-ZB)/(ZT-ZB)*N_-.5; o={}
    for i in range(N_): k=np.clip(1-np.abs(t-i),0,1); k=np.where((i==0)&(t<0),1,k); k=np.where((i==N_-1)&(t>N_-1),1,k); o[f'spr{i}']=k
    return o
cw=b.along('chest')
def bw(v): f=ss(ZT+.55,ZT+.25,v[:,2]); o={k:c*(1-f) for k,c in cw(v).items()}; o['top']=o.get('top',0)+f; return o
# ---- the spring
q=np.linspace(0,1,680); a=q*2*pi*15.5; r_=.92*np.interp(q,[0,.02,.05,.88,.95,1],[.9,1,1,.98,.62,.50]); zz=ZB+(ZT+.12-ZB)*np.interp(q,[0,.045,.96,1],[0,.012,.985,1]); b.tube('steel',np.stack([r_*np.cos(a),r_*np.sin(a),zz],-1),.105,9,sw,.42)
# ---- the box: four sides, a letter to each; corner posts, feet, felt; a lid with a hook; a handle
def quad(part,o,u,v,nu,nv,par,dens,th=.05,dent=0.,seed=0,ofs=0):
    o,u,v=A(*o),A(*u),A(*v); s=np.linspace(0,1,nu); t=np.linspace(0,1,nv); n=unit(np.cross(u,v)); P=o+u*s[None,:,None]+v*t[:,None,None]
    if dent: P=P+n*(dent*(np.sin(s*7+seed)[None]*np.sin(t*5+seed*2)[:,None]*np.sin(s*pi)[None]*np.sin(t*pi)[:,None]))[...,None]
    b.sheet(part,P,th,par,dens,np.stack(np.broadcast_arrays(s[None],t[:,None]),-1))
for i,(c,u) in enumerate((((1,1),(-1,0)),((1,-1),(0,1)),((-1,-1),(1,0)),((-1,1),(0,-1)))): # front, right, back, left; s runs to the right as one reads it
    quad(f'tin{i}',(c[0]*H,c[1]*H,.18),(u[0]*2*H,u[1]*2*H,0),(0,0,2*H-.18),25,25,'root',.72,.05,.05,i*1.7); quad('felt',(c[0]*(H-.07),c[1]*(H-.07),.24),(u[0]*2*(H-.07),u[1]*2*(H-.07),0),(0,0,2*H-.28),9,9,'root',.30,.02)
quad('felt',(-H,-H,.24),(2*H,0,0),(0,2*H,0),9,9,'root',.3,.03); quad('steel',(H,-H,.16),(-2*H,0,0),(0,2*H,0),5,5,'root',.25,.04)
for x in(-1,1):
    for y in(-1,1): b.tube('brass',path([A(x*H,y*H,.10),A(x*H,y*H,1.6),A(x*H,y*H,3.2)],12),.085,10,'root',.8); b.ball('brass',A(x*(H-.02),y*(H-.02),.07),.20,18,10,'root',.9,sq=(1,1,.8)); b.ball('brass',A(x*H,y*H,3.22),.12,14,9,'root',.9)
for z in(.18,3.2): L_=[A(H,H,z),A(-H,H,z),A(-H,-H,z),A(H,-H,z),A(H,H,z)]; [b.tube('brass',path([L_[i],(L_[i]+L_[i+1])/2,L_[i+1]],12),.055,8,'root',.7) for i in range(4)]
for i in range(4):
    for j in range(11): e=-1+2*(j+.5)/11; p=[A(e*H,H+.03,3.06),A(H+.03,e*H,3.06),A(e*H,-H-.03,3.06),A(-H-.03,e*H,3.06)][i]; b.ball('brass',p,.034,8,5,'root',.7)
b.bone('lid',(0,-H-.02,3.24),(0,H,3.24),'root'); quad('lidtop',(H,H,3.34),(-2*H,0,0),(0,-2*H,0),25,25,'lid',.72,.05,.03,5.); quad('lidin',(-H,H,3.27),(2*H,0,0),(0,-2*H,0),13,13,'lid',.5,.02); L_=[A(H,H,3.30),A(-H,H,3.30),A(-H,-H,3.30),A(H,-H,3.30),A(H,H,3.30)]; [b.tube('brass',path([L_[i],(L_[i]+L_[i+1])/2,L_[i+1]],12),.075,9,'lid',.7) for i in range(4)]
for x in(-.9,.9): b.tube('brass',path([A(x-.28,-H-.05,3.24),A(x,-H-.05,3.24),A(x+.28,-H-.05,3.24)],8),.10,10,'root',.8)
b.tube('brass',path([A(0,H+.02,3.30),A(0,H+.16,3.26),A(0,H+.17,3.05),A(0,H+.07,2.96)],14),.035,7,'lid',.9); b.ball('brass',A(0,H+.05,2.94),.085,12,8,'root',.9)
CR=A(H+.05,.0,1.45); b.bone('crank',tuple(CR),tuple(CR+A(.4,0,0)),'root'); an=np.linspace(0,2*pi,37); disc=lambda part,c,pr,par,d_=1.: b.sheet(part,np.stack([np.stack([c[0]+h+0*an,c[1]+r*np.cos(an),c[2]+r*np.sin(an)],-1) for r,h in pr]),.02,par,d_,np.stack(np.broadcast_arrays(np.linspace(0,1,len(pr))[:,None],an[None]/(2*pi)),-1)); disc('brass',CR,((.46,-.03),(.46,.03),(.40,.06),(.20,.07),(.16,.12),(.13,.40),(.02,.42)),'root'); b.tube('brass',path([CR+A(.36,0,0),CR+A(.46,0,-.10),CR+A(.46,0,-.62),CR+A(.46,0,-1.0)],16),np.interp(np.linspace(0,1,16),[0,.5,1],[.10,.075,.09]),10,'crank',.9,flat=np.full(16,.065)); disc('knob',CR+A(.50,0,-1.0),((.03,-.02),(.10,.0),(.09,.10),(.155,.28),(.175,.48),(.13,.64),(.02,.70)),'crank',1.1)
# ---- the coat
def coat(x,y,z): z=z-ZT; d=ell(x,y,z,(0,0,.95),(.86,.72,1.05)); d=smin(d,ell(x,y,z,(0,.0,1.75),(.80,.56,.52)),.25); d=smin(d,rc(x,y,z,(0,.04,2.0),(0,.10,2.4),.33,.26),.12); return d
b.sculpt('coat',lambda x,y,z:coat(x,y,z)+.02*noise(x,y,z,3.,3),(-1.1,-1.,ZT-.3),(1.1,1.,ZT+2.8),.036,15000,False,w=bw,dens=1.05,st=lambda v:np.stack([np.arctan2(v[:,0],v[:,1])/(2*pi)+.5,(v[:,2]-ZT)/2.4],-1))
g=np.linspace(0,2*pi,97); 
for r0,r1,z0,z1,nf in((.74,1.18,.42,-.42,11),(.70,1.02,.60,.02,9)): v=np.linspace(0,1,10)[:,None]; w_=1+.12*np.sin(g*nf)[None]*v; b.sheet('skirt',np.stack([(r0+(r1-r0)*v)*w_*np.sin(g)[None],(r0+(r1-r0)*v)*w_*np.cos(g)[None]*.88,ZT+z0+(z1-z0)*v-.18*v*np.abs(((g*nf/(2*pi))%1)-.5)[None]*2],-1),.02,bw,.95,np.stack(np.broadcast_arrays(g[None]/(2*pi),v),-1))
for i,z in enumerate((.62,1.08,1.54)): # three pompoms
    c=A(0,.74-.06*i,ZT+z); 
    for j in range(80): d=unit(rr.normal(size=3)+A(0,.8,0)); b.spike('pom',c,c+d*rr.uniform(.15,.19),.016,(0,0,0),4,2,bw,dens=.6,power=.4)
# ruff, three tiers, goffered
for r1,z0,z1,nf,sd in((1.22,2.16,2.02,17,0),(1.06,2.24,2.28,15,1),(.86,2.32,2.56,13,2)): v=np.linspace(0,1,9)[:,None]; g=np.linspace(0,2*pi,nf*12+1); r=.30+(r1-.30)*v; b.sheet('ruff',np.stack([r*np.sin(g)[None],.08+r*np.cos(g)[None],ZT+z0+(z1-z0)*v+.13*np.sin(g*nf+sd)[None]*v**.8],-1),.016,'neck',1.15,np.stack(np.broadcast_arrays(g[None]/(2*pi)*nf,v),-1))
# ---- the head. White china; the jaw is let in, like a ventriloquist's
EY=[((.300,.665,.150),(.20,.97,.02),.235,'e0'),((.665,.375,.215),(.80,.59,.06),.150,'e1'),((.135,.690,.475),(.16,.92,.34),.085,'e2'),((.490,.545,.470),(.50,.78,.36),.076,'e3')]
def face(x,y,z):
    a=np.abs(x); d=ell(x,y,z,(0,0,.04),(.80,.76,.90)); d=smin(d,ell(a,y,z,(.38,.50,-.24),(.25,.24,.22)),.14); d=smin(d,ell(x,y,z,(0,.46,-.62),(.34,.30,.26)),.16); d=smin(d,rc(a,y,z,(.10,.69,.42),(.50,.54,.46),.065,.04),.09)
    for c,ax,r,_ in EY: ax=unit(A(*ax)); c=A(*c); d=smin(d,ell(a,y,z,tuple(c-ax*.02),(r*1.18,)*3),.05); d=smax(d,-ell(a,y,z,tuple(c+ax*.16*r),(r*1.03,)*3),.012)
    return d
JX,JZ0,JZ1=.31,-.40,-1.2; box_=lambda x,y,z,g=0.:np.maximum(np.maximum(np.abs(x)-JX+g,np.maximum(z-JZ0+g,JZ1-z)),.10-y+g)
hf=lambda x,y,z:np.maximum(face(x-HC[0],y-HC[1],z-HC[2]),-box_(x-HC[0],y-HC[1],z-HC[2])); jf=lambda x,y,z:np.maximum(face(x-HC[0],y-HC[1],z-HC[2]),box_(x-HC[0],y-HC[1],z-HC[2],.014))
rel=lambda v:np.stack([v[:,0]-HC[0],v[:,2]-HC[2]],-1)
b.sculpt('china',hf,tuple(HC-A(1.,1.,1.15)),tuple(HC+A(1.,1.1,1.1)),.021,30000,False,w='head',dens=2.3,st=rel); b.bone('jaw',tuple(HC+A(0,.12,-.42)),tuple(HC+A(0,.8,-.6)),'head'); b.sculpt('china',jf,tuple(HC+A(-.45,.0,-1.1)),tuple(HC+A(.45,1.1,-.3)),.017,7000,False,w='jaw',dens=2.6,st=rel)
b.ball('throat',HC+A(0,.22,-.48),.27,18,12,'head',1.,sq=(1.05,1.1,.9))
for i in range(6): x=-.215+.086*i; b.ball('tooth',HC+A(x,.70-.35*x*x,-.425),.045,12,8,'head',1.6,sq=(.95,.6,1.35)); b.ball('tooth',HC+A(x,.665-.35*x*x,-.435),.040,12,8,'jaw',1.6,sq=(.95,.6,1.1))
b.ball('nose',HC+A(0,.90,-.06),.165,24,16,'head',1.8)
n0=len(b.parts)
for c,ax,r,nm in EY:
    c=HC+A(*c); ax=unit(A(*ax)); b.bone(nm+'_R',tuple(c),tuple(c+ax*r),'head'); b.ball('eye'+nm[1],c,r,34 if r>.1 else 20,22 if r>.1 else 14,nm+'_R',2.6 if r>.1 else 2.2,ax=ax)
    if nm in('e0','e1'):
        f_=unit(np.cross(A(0,0,1),ax)); uu=np.cross(ax,f_)
        for nl,sg in(('lidu',1),('lidd',-1)): b.bone(f'{nl}{nm[1]}_R',tuple(c),tuple(c+A(0,0,r)),'head'); th=np.linspace(-1.5,1.5,21)[None]; ph=np.linspace(.86,1.56,8)[:,None]; b.sheet('china',c+(ax*(np.cos(ph)*np.ones_like(th))[...,None]+(f_*np.sin(th)[...,None]+uu*(sg*np.cos(th))[...,None])*np.sin(ph)[...,None])*r*1.055,.012,f'{nl}{nm[1]}_R',1.8,np.stack(np.broadcast_arrays(9+0*th,ph),-1))
        if nm=='e0':
            for i in range(7): g_=-1.0+2.0*i/6; o=c+(ax*math.cos(.88)+(f_*math.sin(g_)+uu*math.cos(g_))*math.sin(.88))*r*1.07; b.spike('lash',o,o+unit(ax*.7+(f_*math.sin(g_)*1.2+uu*math.cos(g_)))*.15,.011,tuple(uu*.025),5,4,'lidu0_R',dens=.8)
# ---- arms: two pairs, puffed sleeves gathered at the wrist, white gloves
for i,(sh,el,wr,R_) in enumerate(((A(.62,.10,ZT+1.86),A(1.55,.40,ZT+1.30),A(1.95,1.35,ZT+1.62),turn_to((.25,.75,.62),(-.55,.75,-.2))),(A(.66,.10,ZT+1.15),A(1.45,.18,ZT+.42),A(1.30,1.15,ZT+.10),turn_to((-.12,.95,.10),(-.85,.15,-.35))))):
    nm=f'arm{i}_R'; b.chain(nm,[tuple(sh),tuple(el),tuple(wr)],'chest_01' if i==0 else 'chest_00'); w=b.along(nm); Q=path([sh,(sh+el)/2+A(.05,0,.06),el,(el+wr)/2+A(.06,-.02,.0),wr],56); t=np.linspace(0,1,56); rd=np.interp(t,[0,.10,.22,.36,.46,.54,.70,.86,.93,1],[.24,.34,.38,.28,.17,.18,.30,.34,.17,.13]); b.tube('sleeve',Q,rd*(1+.035*np.sin(t*70)),24,w,.95,st0=0,st1=1)
    T_=unit(wr-Q[-5]); u_=unit(np.cross(T_,A(0,0,1))); v_=np.cross(T_,u_); g=np.linspace(0,2*pi,73); b.sheet('ruff',np.stack([wr-T_*.06+T_*(.20*k)+(u_*np.cos(g)[:,None]+v_*np.sin(g)[:,None])*(.13+.22*k)+T_*(.05*np.sin(g*9))[:,None]*k for k in np.linspace(0,1,6)]),.012,f'hand{i}_R',1.1,np.stack(np.broadcast_arrays(g[None]/(2*pi)*9,np.linspace(0,1,6)[:,None]),-1)); hand(b,f'hand{i}_R',R_,wr+unit(R_@A(0,0,-1))*.10,.98,f'arm{i}_R_01',curl=(.12,.28,.30) if i==0 else (.30,.45,.4),part='glove',nail='glove',tris=11000,h=.017,fat=1.22,knob=.0,spread=1.5,dens=1.25,wrist=.12)
mirror_bones(b); b.mirror(n0)
# ---- the cap: a band and three horns with bells
g=np.linspace(0,2*pi,73); b.sheet('band',np.stack([HC+A(0,-.03,0)+np.stack([r*np.sin(g),r*np.cos(g)*.96,z+0*g+.05*np.cos(g)],-1) for r,z in((.62,.60),(.71,.60),(.71,.80),(.62,.86))]),.02,'head',1.2,np.stack(np.broadcast_arrays(np.linspace(0,1,4)[:,None],g[None]/(2*pi)),-1))
for i,(K,sg) in enumerate((([(0,-.06,.76),(.62,.0,1.12),(1.30,.05,1.02),(1.62,.10,.45)],1),([(0,-.06,.76),(-.62,.0,1.12),(-1.30,.05,1.02),(-1.62,.10,.45)],-1),([(0,-.06,.76),(0,-.42,1.25),(0,-1.10,1.42),(0,-1.70,1.02)],0))):
    K=[tuple(HC+A(*k)) for k in K]; nm=f'cap{i}'; b.chain(nm,K,'head'); Q=path(K,34); t=np.linspace(0,1,34); b.tube(f'cap{i}',Q,np.interp(t,[0,.12,.35,.7,1],[.54,.55,.38,.20,.05])*(1+.03*np.sin(t*40)),22,b.along(nm),1.05); e=Q[-1]; b.ball('gold',e-A(0,0,.13),.17,20,14,nm+'_02',1.4); b.tube('gold',np.stack([e+A(0,0,-.13)+A(.175*math.cos(x),.175*math.sin(x),0) for x in np.linspace(0,2*pi,25)]),.022,6,nm+'_02',1.)
C5=['c23a30','e8b83a','3a6a8a','e8e0cc','3f7a4a','8a4a78']
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.7,3); med=fbm(P,2.4,5); fine=fbm(P,13.,7,4); n=len(P); em=np.zeros(n,F); tr=np.zeros(n,F); c=np.broadcast_to(hx('808080'),(n,3)).copy(); h=.002*fine; ro=np.full(n,.6,F)
    # printed tin
    for i in range(4):
        q=T.is_(f'tin{i}')
        if not q.any(): continue
        x,y=s-.5,t-.5; r=np.hypot(x,y); an=np.arctan2(y,x); ray=(np.floor(an/(2*pi)*24)%2)>0; A0,B0=[('c43a2c','e9dfc4'),('2f5f86','e9dfc4'),('c98a2a','e9dfc4'),('3d7449','e9dfc4')][i]; k=np.where(ray[:,None],hx(A0),hx(B0)); k=lay(k,B0,ss(.335,.330,r)); k=lay(k,A0,ss(.315,.310,r)*ss(.285,.290,r)); L_=words(s,1-t,'JACK'[i],.375,.335,.625,.665,5); L2=words(s+.012,1-t-.012,'JACK'[i],.375,.335,.625,.665,5); k=lay(k,'1c2430',L2); k=lay(k,A0,L_*(np.abs(((x+y)*46)%1-.5)<.36)*.0+L_); edge=np.maximum(np.abs(x),np.abs(y)); k=lay(k,'22405a' if i!=1 else '8a2a24',ss(.415,.418,edge)); st=((s*12)%1-.5)**2+((t*12)%1-.5)**2; k=lay(k,'f0d890',ss(.415,.418,edge)*ss(.10,.06,st+.05*np.sin(np.arctan2((t*12)%1-.5,(s*12)%1-.5)*5))); k=lay(k,'e9dfc4',ss(.40,.404,edge)*ss(.419,.415,edge))
        ch=ss(.14,.30,fbm(P,3.4,21+i)*.6+ridged(P,1.7,23,3)*.35-.18+.30*ss(.40,.5,edge)); rs=ss(.3,.75,ch); k=lay(k,'8f959a',ss(.05,.4,ch)*.9); k=lay(k,'6e3c1e',rs*.9); scr=ss(.965,.985,ridged(P*A(1,1,4).astype(F),2.2,27,2)); k=lay(k,'aab0b4',scr*.7); k=lay(k,'3a2c1c',ss(.1,.7,big+.4*med)*.22); c[q]=k[q]; h=np.where(q,-.004*ch+.003*L_+.001*fine-.002*scr,h); ro=np.where(q,.26+.45*rs+.12*ch,ro)
    q=T.is_('lidtop'); x,y=s-.5,t-.5; r=np.hypot(x,y); k=np.where(((np.floor(np.arctan2(y,x)/(2*pi)*24)%2)>0)[:,None],hx('22405a'),hx('e9dfc4')); k=lay(k,'c43a2c',ss(.36,.355,r)); k=lay(k,'f0e6c8',words(s,t,'OPENS',.27,.33,.73,.47,4)+words(s,t,'BY ITSELF',.24,.53,.76,.65,4)); ch=ss(.14,.30,fbm(P,3.4,31)*.6+ridged(P,1.7,33,3)*.35-.16); k=lay(k,'8f959a',ss(.05,.4,ch)*.9); k=lay(k,'6e3c1e',ss(.3,.8,ch)*.9); c[q]=k[q]; ro=np.where(q,.28+.4*ch,ro); h=np.where(q,-.004*ch,h)
    q=T.is_('felt')|T.is_('lidin'); k=mix(np.broadcast_to(hx('6a1218'),c.shape),hx('a8242a'),np.clip(.45+.6*med+.3*fine,0,1)); wt=words(1-s,t,'THERE',.22,.40,.78,.60,4)*T.is_('lidin'); k=lay(k,'e8c878',wt); c[q]=k[q]; h=np.where(q,.004*fine+.004*wt,h); ro=np.where(q,.95,ro)
    q=T.is_('steel'); k=mix(np.broadcast_to(hx('8a9098'),c.shape),hx('c8ccd0'),np.clip(.5+med,0,1)); rs=ss(.12,.5,fbm(P,1.5,41)+.35*fine); k=lay(k,'7a4422',rs*.85); c[q]=k[q]; h=np.where(q,.002*rs*fine,h); ro=np.where(q,.22+.5*rs,ro); q=T.is_('brass')|T.is_('gold'); k=mix(np.broadcast_to(hx('8a5f1e'),c.shape),hx('e6bc62'),np.clip(.5+.8*med,0,1)); k=lay(k,'3a5a48',ss(.3,.8,med-.3*T.n[:,2])*.35*T.is_('brass')); c[q]=k[q]; ro=np.where(q,.2+.15*fine,ro); h=np.where(q,.0015*fine,h); q=T.is_('knob'); c[q]=lay(mix(np.broadcast_to(hx('9a2a20'),c.shape),hx('c8402e'),np.clip(.5+med,0,1)),'c8a070',ss(.1,.4,med+.3*fine)*.8)[q]; ro=np.where(q,.35,ro)
    # the coat: lozenges, each its own stuff, whip-stitched
    q=T.is_('coat')|T.is_('skirt')|T.is_('sleeve'); sl=T.is_('sleeve'); sk=T.is_('skirt'); an=np.where(sl,t*5,np.where(sk,s*14,s*14)); v=np.where(sl,s*11,np.where(sk,t*2.2,t*6.5)); a_,b_=an+v,an-v; ia,ib=np.floor(a_),np.floor(b_); fa,fb=a_-ia,b_-ib; e=np.minimum(np.minimum(fa,1-fa),np.minimum(fb,1-fb)); pid=((ia*7+ib*13+(ia*ib)*3)%6).astype(int); k=np.stack([hx(x) for x in C5])[pid]; pt=((ia*3+ib*5)%4); w1=np.sin(fa*2*pi*6); w2=np.sin(fb*2*pi*6); k=np.where((pt==1)[:,None]&(w1>.3)[:,None],k*.62,k); k=np.where((pt==2)[:,None]&((w1*w2)>.35)[:,None],np.minimum(k*1.5+.1,1),k); k=np.where((pt==3)[:,None]&(np.minimum(np.abs(w1),np.abs(w2))<.12)[:,None],k*.55,k); k=k*(.80+.25*med+.10*fine)[:,None]; stc=(e<.060)*(np.sin((a_+b_*1.0+fa*0)*pi*9)>.1); k=lay(k,'1a1412',ss(.028,.012,e)*.8); k=lay(k,'e8dcb8',stc*(e>.030)*.85); k=lay(k,'4a3a2a',ss(.1,.8,big+.4*med)*.35); c[q]=k[q]; h=np.where(q,.012*ss(0,.10,e)+.004*stc+.002*np.sin(fa*180)*np.sin(fb*180)+.006*med,h); ro=np.where(q,.88,ro); tr=np.where(q,.15,tr)
    q=T.is_('ruff'); k=mix(np.broadcast_to(hx('f2ece0'),c.shape),hx('c8bfae'),np.clip(.2+.7*med,0,1)); k=lay(k,'b8322c',ss(.93,.95,t)*.9); lh=np.hypot(((s*4)%1-.5),((t*9)%1-.5)); k=lay(k,'8a8074',ss(.22,.17,lh)*ss(.68,.70,t)*ss(.92,.90,t)*.7); c[q]=k[q]; h=np.where(q,.002*np.sin(t*300),h); ro=np.where(q,.8,ro); tr=np.where(q,.5,tr); q=T.is_('pom'); c[q]=mix(np.broadcast_to(hx('b8281e'),c.shape),hx('f0604a'),s)[q]; ro=np.where(q,.9,ro); h=np.where(q,0,h); tr=np.where(q,.5,tr)
    # china. Crazed all over; cheeks, brows, a tear; broken once, and mended with gold
    q=T.is_('china'); X=P-HC.astype(F); ax=np.abs(X[:,0]); y,z=X[:,1],X[:,2]; k=mix(np.broadcast_to(hx('f4eee2'),c.shape),hx('ddd2bf'),np.clip(.25+.6*med+.3*big,0,1)); fr=y>.05; ck=ss(.27,.06,np.sqrt((ax-.50)**2+(z+.22)**2))*fr; k=lay(k,'e0604e',ck*.75)
    k=lay(k,'2c5f8a',ss(.02,.0,np.abs(ax-.30)/.62+np.abs(z-.16)/2.6-.27)*fr*(z>.1)*.0); lo=np.maximum(np.abs(ax-.30)/.085,0)+np.abs(z-.16)/.56; k=lay(k,'2f5f86',ss(1.02,.98,lo)*fr*.92); k=lay(k,'c43a2c',ss(.022,.012,np.abs(lo-1.06)*.10)*fr*.8*(lo>1)); br=np.abs(z-(.565+.035*np.sin((ax-.10)*6.2)))-.022*np.clip(1-((ax-.33)/.24)**2,0,1); k=lay(k,'221a18',ss(.008,-.004,br)*(ax>.09)*(ax<.57)*fr)
    mouth=np.abs(z+.445-.23*ax*ax*3.2)-.080*np.clip(1-(ax/.47)**2,0,1); k=lay(k,'b81e22',ss(.010,-.006,mouth)*(ax<.47)*fr*(y>.3)); k=lay(k,'7a1014',ss(.012,.004,np.hypot(ax-.475,z+.275))*0+ss(.045,.035,np.hypot(ax-.48,z+.285))*fr*.9); tear=np.hypot((X[:,0]+.36)*2.2,(z+.20)+.0)-.075*np.clip((.0-z)*3,.2,1.1); k=lay(k,'4a9ac0',ss(.012,0,tear)*fr*(z<-.08)*.9)
    d1,d2,ci=cell(P,11,51); cz=ss(.05,.01,d2-d1); k=lay(k,'8a745a',cz*.42); cr=np.abs(X[:,0]-.22-.16*np.sin(z*5.2)-.07*np.sin(z*13+1)-.02*fine)+np.maximum(0,.05-z)*.6; k=lay(k,'d8a848',ss(.020,.012,cr)*fr*(z>.0)); lidq=q&(s>8); k=np.where(lidq[:,None],mix(np.broadcast_to(hx('2f5f86'),c.shape),hx('4a86b0'),np.clip(.5+med,0,1)),k); c[q]=k[q]; h=np.where(q,-.0016*cz+.004*ss(.020,.012,cr)*fr*(z>0),h); ro=np.where(q,.10+.10*np.clip(med,0,1)+.12*cz,ro); tr=np.where(q,.12,tr)
    q=T.is_('tooth'); c[q]=lay(np.broadcast_to(hx('efe4c8'),c.shape),'9a7a4a',ss(.0,.6,med)*.35)[q]; ro=np.where(q,.12,ro); h=np.where(q,0,h); q=T.is_('throat'); c[q]=hx('1a0406'); ro=np.where(q,.4,ro); q=T.is_('nose'); k=mix(np.broadcast_to(hx('b01c1c'),c.shape),hx('dc3a2e'),np.clip(.5+med,0,1)); d1,d2,ci=cell(P,20,53); k=lay(k,'f4eee2',ss(.55,.8,fbm(P,4.,55)+.3)*.8); c[q]=k[q]; ro=np.where(q,.08,ro); h=np.where(q,-.001*ss(.05,.01,d2-d1),h); q=T.is_('lash'); c[q]=hx('140e0c'); ro=np.where(q,.5,ro)
    c,h,ro=eyepaint(T,c,h,ro,'eye0','4a8a5a',.13,False,'f2ead8'); 
    for i in(1,2,3): q=T.is_(f'eye{i}'); k=np.broadcast_to(hx('08080c'),c.shape).copy(); k=lay(k,'5a7a3a',ss(.5,.2,s)*.6); k=lay(k,'08080c',ss(.26,.22,s)); c[q]=k[q]; ro=np.where(q,.04,ro); h=np.where(q,0,h)
    q=T.is_('eye0'); em=np.where(q,.06*ss(.45,.2,s),em)
    q=T.is_('glove'); k=mix(np.broadcast_to(hx('f0ebe0'),c.shape),hx('b8ae9c'),np.clip(.12+.8*med,0,1)); k=lay(k,'6a5c4a',ss(.35,.9,s)*ss(-.1,.5,med+.3*fine)*.55); c[q]=k[q]; h=np.where(q,.0025*np.sin(P[:,0]*220)*np.sin(P[:,2]*220)+.006*med,h); ro=np.where(q,.9,ro); tr=np.where(q,.25,tr)
    for i,(A0,B0) in enumerate((('c23a30','e8b83a'),('3a6a8a','e8e0cc'),('3f7a4a','e8b83a'))): q=T.is_(f'cap{i}'); k=np.where((np.sin(t*2*pi*5)>0)[:,None],hx(A0),hx(B0))*(.8+.3*med)[:,None]; sm=ss(.10,.04,np.abs(np.sin(t*2*pi*5))); k=lay(k,'1a1412',sm*.7); c[q]=k[q]; h=np.where(q,-.008*sm+.002*np.sin(s*500),h); ro=np.where(q,.85,ro); tr=np.where(q,.2,tr)
    q=T.is_('band'); k=np.where((np.sin(t*2*pi*18)>0)[:,None],hx('1c2430'),hx('e8e0cc')); c[q]=k[q]; ro=np.where(q,.85,ro); return c,h,ro,em,tr
run(b,paint,[((12,22,10.5),(0,0,7.6),42),((1.6,5.6,ZT+3.3),(0,0,ZT+2.9),44),((5.5,7.5,4.4),(0,0,1.7),36),((4.6,5.2,ZT+2.2),(.7,.5,ZT+1.4),44)],ao=.7,bump=.6)
