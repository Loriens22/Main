"""What grows knee-high on Lyravia, cut from the leaf sheet: each in three grades like the giants (0 a few steps away, 1 across the clearing, 2 a speck). lyraflora.py [look [names]]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(HERE,'lyragiants.py')).read(); exec(src.split("def fl_(")[0].replace("MATS=['LYBARK'","MATS=['LYLEAF','LYBARK'").replace("'LYLACE':'card_lylace'","'LYLACE':'card_lylace','LYLEAF':'card_lyleaf'").replace("if m=='LYLACE'","if m in('LYLACE','LYLEAF')"))
LU=lambda k,u,v:np.stack([(k+.02+np.clip(u,0,1)*.96)/8,np.clip(v,0,1)*.996+.002],-1)
def leaf(K,p,d,up,L,Wd,col,q,curl=.4,cup=.12,glow=.5,tw=0.,v=(0,1),sw=None,soft=None,wav=0.):
    """a leaf rooted at p, setting out along d and bending away from `up`; Wd is the width of the whole column on the sheet"""
    nr,nc=q; d=unit(np.asarray(d,float)); up=np.asarray(up,float); up=unit(up-d*np.dot(up,d)+1e-9); sd=np.cross(d,up); t=np.linspace(0,1,nr)[:,None]; x=np.linspace(-1,1,nc)[None]; c=curl if abs(curl)>1e-3 else 1e-3; C=np.asarray(p,float)+L*(d*np.sin(t*c)/c-up*(1-np.cos(t*c))/c); nn=unit(up*np.cos(t*c)+d*np.sin(t*c)); a=tw*t; S_=sd*np.cos(a)+nn*np.sin(a); N_=nn*np.cos(a)-sd*np.sin(a); P=C[:,None]+S_[:,None]*(Wd*.5*x)[...,None]+N_[:,None]*(cup*Wd*x*x+wav*Wd*np.sin(t*9+x*2)*np.abs(x))[...,None]
    h=np.clip(P[...,2],0,None); K.grid('LYLEAF',P,LU(col,(x+1)/2+0*t,v[0]+(v[1]-v[0])*t+0*x),np.clip(h/1.2,0,1)**1.3 if sw is None else sw+0*t*x,glow,soft=soft)
def stem(K,C,r0,r1,strip,q,glow=.2,v=(0,1)):
    C=np.asarray(C,float); n=len(C); th=np.linspace(0,2*pi,q+1); T=unit(np.gradient(C,axis=0)); e=np.array([.2,1.,.1]); E=[]
    for i in range(n): e=unit(e-T[i]*np.dot(e,T[i])); E.append(e)
    E=np.array(E); B_=np.cross(T,E); t=np.linspace(0,1,n); r=np.array(r0)+(r1-r0)*t if np.ndim(r0)==0 else np.asarray(r0); P=C[:,None]+r[:,None,None]*(E[:,None]*np.cos(th)[None,:,None]+B_[:,None]*np.sin(th)[None,:,None]); u=(7+(strip+.12+.76*np.linspace(0,1,q+1))/4)/8; K.grid('LYLEAF',P,np.stack([np.broadcast_to(u,(n,q+1)),np.broadcast_to((v[0]+(v[1]-v[0])*t)[:,None],(n,q+1))],-1),np.clip(P[...,2]/1.2,0,1)**1.3,glow,wrap=True)
bez=lambda a,b,c,n:(lambda t:(1-t)**2*np.asarray(a,float)+2*t*(1-t)*np.asarray(c,float)+t*t*np.asarray(b,float))(np.linspace(0,1,n)[:,None])
def feather(K,q,seed,n,H,sp,cols,W=.30):
    r=np.random.default_rng(seed); n=[n,max(4,n//2),3][q]; g=[(6,3),(3,2),(2,2)][q]; so=(np.array([0,0,-H*.6]),.55)
    for i in range(n): a=i*2.4+r.normal(0,.2); l=sp*(.25+.75*math.sqrt((i+.5)/n)); h=H*r.uniform(.72,1.12)*(1.15-.35*l/sp); o=A2(a); leaf(K,o*.05*math.sqrt(i)*H,unit(o*l+Zu),o*-1+Zu*.2 if False else unit(np.cross(np.cross(o,Zu),unit(o*l+Zu)))*-1,h,H*W*(1. if q==0 else 1.55 if q==1 else 2.2)*r.uniform(.85,1.2),cols[i%len(cols)],g,-r.uniform(.35,.95),.10,.55,r.uniform(-.7,.7),soft=so)
def coral(K,q,seed,n,H):
    r=np.random.default_rng(seed)
    if q==0:
        def go(p,d,w,L,k):
            e=p+d*L; C=bez(p,e,p+d*L*.5+r.normal(0,.05*L,3),4 if k>2 else 3); u=1-k/4.; stem(K,C,w,w*.76,0,5 if k>2 else 4,.6,(u*.95,min(1,(u+.25)*.95)))
            if k==1: stem(K,np.stack([e-d*w*.3,e+d*w*.7,e+d*w*1.3]),np.array([w*.95,w*1.10,w*.25]),0,0,4,1.,(.95,1.)); return
            for j in range(2 if k<4 else 3): a=r.uniform(0,6.28) if j==0 else a+2*pi/(2 if k<4 else 3)+r.normal(0,.3); f=unit(np.cross(d,[.3,.2,.9])); b=np.cross(d,f); go(e-d*w*.2,unit(d+(f*math.cos(a)+b*math.sin(a))*r.uniform(.42,.72)+Zu*.22),w*.72,L*r.uniform(.68,.92),k-1)
        for i in range(n): a=i*2.4; go(A2(a)*.10*H*math.sqrt(i)-Zu*.03,unit(A2(a)*r.uniform(.1,.45)+Zu),H*.050*r.uniform(.8,1.15),H*.27*r.uniform(.8,1.15),4)
    else:
        for i in range([0,4,2][q]): a=i*pi/([0,4,2][q])+r.normal(0,.2); o=A2(a); leaf(K,o*0-Zu*.02,unit(o*r.uniform(-.25,.25)+Zu),np.array([-o[1],o[0],0]),H*r.uniform(1.,1.25),H*.80,2,(3,2) if q==1 else (2,2),r.uniform(-.2,.2),.05,.6)
def broad(K,q,seed,st,H,nl):
    r=np.random.default_rng(seed); st=[st,st,1][q]
    for i in range(st):
        a=i*2.4+seed; h=H*(1-.22*i)*r.uniform(.9,1.05); T=A2(a)*h*.20*(st>1)+Zu*h; 
        if q<2: stem(K,bez(A2(a)*.05*i,T,A2(a+.6)*h*.12+Zu*h*.55,6 if q==0 else 3),.030*H*.8,.012*H,1,6 if q==0 else 3,.1)
        for lv in range(2 if q==0 and st<3 else 1):
            m=[nl,nl-1,3][q]; z=T-Zu*h*.26*lv
            for j in range(m): b=j*2*pi/m+lv*.5+r.normal(0,.12); o=A2(b); leaf(K,z,unit(o+Zu*r.uniform(.25,.60)),Zu,H*r.uniform(.44,.60)*(1.15 if lv else 1),H*.42*(1 if q<2 else 1.35),3,[(7,5),(3,3),(2,2)][q],r.uniform(.75,1.35),-.13,.55,r.normal(0,.10),wav=.03 if q==0 else 0)
    if q==0: # young leaves still rolled
        for j in range(3): leaf(K,T,unit(A2(j*2.1)*.35+Zu),A2(j*2.1),H*.24,H*.13,3,(4,3),-.3,.55,.6)
def neon(K,q,seed,n,H,fl):
    r=np.random.default_rng(seed); n_=[n,max(3,n//2),2][q]
    for i in range(n_): a=i*2.4; o=A2(a); leaf(K,o*.03,unit(o*r.uniform(.35,.95)+Zu),unit(Zu*.7-o),H*r.uniform(.75,1.1),H*.30*([1,1.4,2.][q]),4,[(6,3),(3,2),(2,2)][q],r.uniform(.5,1.1),-.10,1.,r.normal(0,.3))
    for i in range(fl if q==0 else fl//2 if q==1 else 0): # heads of light
        a=i*2.4+1; T=A2(a)*H*r.uniform(.1,.35)+Zu*H*r.uniform(.8,1.25); 
        if q==0: stem(K,bez((0,0,0),T,A2(a)*.02+Zu*T[2]*.6,4),.008*H+.002,.005*H+.001,2,3,.3)
        for j in range(6 if q==0 else 2): b=j*2*pi/6; leaf(K,T,unit(A2(b)+Zu*r.uniform(.1,1.3)),Zu,H*.15,H*.13,6,(3,2) if q==0 else (2,2),-.5,.25,1.,0.,(.35,1.))
def fern(K,q,seed,n,H):
    r=np.random.default_rng(seed)
    for i in range([n,n//2,3][q]): a=i*2.4+r.normal(0,.2); o=A2(a); leaf(K,o*.03,unit(o*r.uniform(.5,1.1)+Zu),unit(Zu*.8-o),H*r.uniform(.8,1.15),H*.34*([1,1.4,2.][q]),5,[(7,3),(3,2),(2,2)][q],r.uniform(.7,1.4),-.12,.35,r.normal(0,.25))
def blue(K,q,seed,n,H,op):
    r=np.random.default_rng(seed)
    for i in range([n,n//2,3][q]): a=i*2.4; o=A2(a); k=1-.45*i/n; leaf(K,o*.05*H,unit(o*op*(.35+.9*i/n)+Zu),unit(Zu-o),H*k*r.uniform(.85,1.12)*(1.1 if i<n*.5 else .95),H*.27*([1,1.5,2.1][q]),6,[(5,3),(3,2),(2,2)][q],r.uniform(-.5,.2),.30,1.)
def lamp(K,q,seed,H,nb):
    """Shepherd's lamp: a crook with a skin of light hanging from it"""
    r=np.random.default_rng(seed)
    for i in range(nb):
        a=i*2.4+seed; o=A2(a); h=H*(1-.2*i); m=[14,5,3][q]; t=np.linspace(0,1,m); C=o[None]*(h*.05+h*.30*np.clip(t-.55,0,1)[:,None]**1.4*2.4)+Zu[None]*(h*(1.0*np.sin(np.clip(t*1.42,0,1.95)*pi/2)-.13*np.clip(t-.82,0,1)/.18))[:,None]; stem(K,C,.020*h+.006,.007*h+.002,1,[7,3,3][q],.1); e=C[-1]; R=.085*h+.02
        a_=np.linspace(0,2*pi,[13,6,4][q]); pr=[(.12,.05),(.62,-.25),(1.,-1.05),(.96,-1.7),(.55,-2.2),(.05,-2.35)] if q==0 else [(.1,.0),(1.,-1.1),(.1,-2.3)]; P=np.stack([np.stack([e[0]+np.cos(a_)*x*R*(1+.07*np.cos(a_*6)),e[1]+np.sin(a_)*x*R*(1+.07*np.cos(a_*6)),e[2]+y*R+0*a_],-1) for x,y in pr]); K.grid('LYLEAF',P,np.stack([np.broadcast_to((7+(2+.1+.8*np.linspace(0,1,len(a_)))/4)/8,P.shape[:2]),np.broadcast_to(np.linspace(.25,.98,len(pr))[:,None],P.shape[:2])],-1),np.clip(P[...,2]/1.2,0,1)**1.3,1.,wrap=True)
        if q==0: [leaf(K,e-Zu*R*2.1+A2(j*2.1)*R*.3,unit(A2(j*2.1)*.25-Zu),A2(j*2.1),R*3.,R*.9,0,(4,2),.3,.1,.8) for j in range(3)]
    if q<2: fern(K,q,seed+3,5,H*.42)
def puff(K,q,seed,H,n):
    r=np.random.default_rng(seed)
    for i in range([n,n,2][q]):
        a=i*2.4; T=A2(a)*H*.16*math.sqrt(i)+Zu*H*r.uniform(.7,1.); 
        if q<2: stem(K,bez(A2(a)*.03,T,A2(a+.8)*H*.05+Zu*H*.5,6 if q==0 else 3),.012*H,.008*H,0,5 if q==0 else 3,.1)
        for j in range([14,4,1][q]): u=(j+.5)/14*2-1 if q==0 else (j+.5)/4*2-1; d=np.array([math.sqrt(max(0,1-u*u))*math.cos(j*2.4),math.sqrt(max(0,1-u*u))*math.sin(j*2.4),u]) if q<2 else Zu; leaf(K,T-(d*0 if q<2 else Zu*H*.12),d,unit(np.cross(d,[.4,.1,.3])),H*(.17 if q<2 else .3),H*(.12 if q==0 else .2 if q==1 else .3),1,(3,2) if q==0 else (2,2),.4,.2,.8,0.,(.42,.98),soft=(T,.7))
SET={'feather_a':(feather,(1,15,.66,.58,(0,0,0,1),.44)),'feather_b':(feather,(2,12,1.02,.42,(1,0,1),.32)),'feather_c':(feather,(3,17,.40,.95,(0,),.50)),'coral_a':(coral,(4,4,.86)),'coral_b':(coral,(5,3,.52)),'broad_a':(broad,(6,3,1.35,6)),'broad_b':(broad,(7,1,.78,5)),'neon_a':(neon,(8,7,.52,7)),'neon_b':(neon,(9,12,.95,0)),'fern_a':(fern,(10,11,.80)),'fern_b':(fern,(11,8,1.35)),'blue_a':(blue,(12,13,.30,1.)),'blue_b':(blue,(13,9,.58,.35)),'lamp_a':(lamp,(14,1.9,2)),'lamp_b':(lamp,(15,.95,3)),'puff_a':(puff,(16,.75,4))}
solid=lambda nm:None
rest=src[src.index("if 'look' in ARG:"):].replace("obs.append((f'{nm}_c',)+solid(nm).mesh(f'{nm}_c',(i%10*140.,i//10*140.,0))); i+=1","pass").replace('lygiants.glb','lyflora.glb').replace(",20,5.)",",20,.35)").replace("['pale_a','cap_a','weep_a']","list(SET)").replace("gp.location=(0,0,lo[2]-hi[2]*2 if 'isle' in n else 0)","gp.location=(0,0,0)").replace("min(3,len(I))","min(4,len(I))").replace("w/gi","w/fl")
exec(rest)
