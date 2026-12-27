"""What grows knee-high on Verdantis, each in three grades like the giants (0 a few steps away, 1 across the clearing, 2 a speck). verdflora.py [look [names]]"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); vg=open(os.path.join(HERE,'verdgiants.py')).read(); exec(vg.split("from sculpt import march,normals,smax,ss,noise\nT3=")[0].replace("TX={","TX={'VDBUB':'',").replace("f=TX[m]","f=TX[m]")); from sculpt import march,normals,smax,ss,noise
def grass(K,q,seed,n,H,sp,lean):
    r=np.random.default_rng(seed); n=[n*9//4,n,4][q]; so=(np.array([0,0,-H*.8]),.6)
    for i in range(n): a=i*2.4+r.normal(0,.3); o=A2(a); l=sp*math.sqrt((i+.4)/n); h=H*r.uniform(.70,1.12); d=unit(o*l*lean+Zu); leaf(K,o*l*.45*H-Zu*.02,d,unit(np.cross(np.cross(o,Zu),d))*-1,h,H*([.21,.34,.62][q])*r.uniform(.7,1.3),3,[(5,3),(3,2),(2,2)][q],-r.uniform(.05,1.15),.06,.5,r.uniform(-.8,.8),soft=so)
def finger(K,q,seed,n,H,sp):
    """a cushion of short blunt fingers, yellow-green; the tips shine by themselves"""
    r=np.random.default_rng(seed)
    for i in range([n,n*3//5,max(4,n//5)][q]):
        a=i*2.4+r.normal(0,.2); k=math.sqrt((i+.4)/n); o=A2(a); h=H*r.uniform(.6,1.1)*(1.15-.5*k); R=H*r.uniform(.055,.085)*[1,1.25,2.2][q]; m=[9,5,3][q]; nth=[8,5,3][q]; t=np.sin(np.linspace(0,pi/2,m)); le=o*k*r.uniform(.15,.55); C=o*sp*k+(le*h*(t**1.5)[:,None])+Zu*(h*t*.97)[:,None]-Zu*.02; pr=(.78+.34*np.sin(t*2.6))*np.sqrt(np.clip(1-t**7,0,1)); pr[-1]=.05; th=np.linspace(0,2*pi,nth+1); T=unit(np.gradient(C,axis=0)); e=unit(np.cross(T,[.2,.9,.1])); b=np.cross(T,e); P=C[:,None]+(R*pr)[:,None,None]*(e[:,None]*np.cos(th)[None,:,None]+b[:,None]*np.sin(th)[None,:,None]); K.grid('VDLEAF',P,LU(5,np.broadcast_to(th/2/pi,(m,nth+1)),np.broadcast_to(t[:,None],(m,nth+1))),np.broadcast_to((t*.25)[:,None],(m,nth+1)),np.broadcast_to((.2+.8*t)[:,None],(m,nth+1)),wrap=True)
def bean(K,q,seed,n,R):
    """twin-lobed amber fruit, lying about their stalk"""
    r=np.random.default_rng(seed)
    for i in range([n,n,max(2,n//2)][q]):
        a=i*2.4+r.normal(0,.4); o=A2(a); l=R*r.uniform(.75,1.2); dist=R*1.25*math.sqrt(i)*r.uniform(.85,1.1); d=unit(A2(a+r.uniform(-1.4,1.4))*r.uniform(.3,1.)+Zu*r.uniform(.15,1.1)); m,nth=[(16,15),(7,8),(4,5)][q]; t=np.sin(np.linspace(-pi/2,pi/2,m)); x=t*l*1.42; rr=l*np.sqrt(np.clip(1-t**2,0,1))**.82*(.66+.42*np.clip(np.abs(t)*1.5,0,1)**1.6)*(1+.10*t); rr[0]=rr[-1]=l*.01; bend=.18*l*np.cos(t*pi); e=unit(np.cross(d,[.2,.3,.9])); b=np.cross(d,e); C=o*dist+Zu*(l*(.60+.55*max(0,d[2])))+d*x[:,None]+e*bend[:,None]; th=np.linspace(0,2*pi,nth+1); P=C[:,None]+rr[:,None,None]*(e*np.cos(th)[None,:,None]+b*np.sin(th)[None,:,None]); K.grid('VDFRUIT',P,np.stack([np.broadcast_to(th/2/pi*2,(m,nth+1)),np.broadcast_to((t*.9)[:,None],(m,nth+1))],-1),.05,.75,wrap=True)
        if q==0: twig(K,bez(o*dist*.2-Zu*.02,C[1],o*dist*.5+Zu*l*.8,4),l*.09,l*.06,0,4)
    if q<2: [leaf(K,A2(j*2.4+1)*R*.4,unit(A2(j*2.4+1)*r.uniform(.6,1.2)+Zu),unit(Zu*.8-A2(j*2.4+1)),R*r.uniform(1.8,2.6),R*1.0,2,[(5,3),(3,2)][q],r.uniform(.6,1.2),-.1,.4,0) for j in range([6,3][q])]
def bubble(K,q,seed,n,H):
    """a thin stalk with two bubbles on it, the small one on top"""
    r=np.random.default_rng(seed)
    for i in range([n,n,max(1,n//2)][q]):
        a=i*2.4; o=A2(a); h=H*r.uniform(.55,1.1); p=o*H*.26*math.sqrt(i); T=p+A2(a+1)*h*r.uniform(.0,.16)+Zu*h; 
        if q<2: twig(K,bez(p-Zu*.02,T,p+Zu*h*.6,5 if q==0 else 3),.022*H,.014*H,0,[5,3][q],.2)
        R=H*r.uniform(.15,.23)
        for k,(z,s) in enumerate(((0,1.),(1.42,.70)) if q<2 else ((.6,1.35),)):
            m,nth=[(11,14),(6,8),(3,4)][q]; v=np.linspace(-pi/2,pi/2,m); th=np.linspace(0,2*pi,nth+1); c=T+Zu*(R*.7+z*R); P=c+R*s*np.stack([np.cos(v)[:,None]*np.cos(th),np.cos(v)[:,None]*np.sin(th),np.broadcast_to(np.sin(v)[:,None]*.95,(m,nth+1))],-1); K.grid('VDBUB',P,np.stack([np.broadcast_to(th/2/pi,(m,nth+1)),np.broadcast_to(v[:,None]/pi+.5,(m,nth+1))],-1),.5,.6+.4*k,wrap=True)
def caps(K,q,seed,n,H,sp,wide):
    """lamps of the sporebeds"""
    r=np.random.default_rng(seed)
    for i in range([n,n*2//3,max(3,n//5)][q]):
        a=i*2.4+r.normal(0,.3); o=A2(a); k=math.sqrt((i+.3)/n); h=H*r.uniform(.45,1.1)*(1.1-.35*k); p=o*sp*k; T=p+o*h*r.uniform(-.05,.20)+Zu*h; R=H*wide*r.uniform(.6,1.15)*[1,1.15,2.][q]
        if q<2: twig(K,bez(p-Zu*.01,T,p+Zu*h*.65,4 if q==0 else 2),.018*H+.002,.012*H+.0015,1,[4,3][q],.5)
        m,nth=[(5,9),(3,6),(2,4)][q]; pr=[(.02,.42),(.45,.34),(.82,.10),(1.,-.22),(.88,-.34)] if q==0 else [(.02,.42),(.8,.12),(1.,-.28)] if q==1 else [(.02,.4),(1.,-.2)]; th=np.linspace(0,2*pi,nth+1); P=np.stack([T+np.stack([np.cos(th)*x*R,np.sin(th)*x*R,0*th+y*R],-1) for x,y in pr]); K.grid('VDLEAF',P,LU(4,np.broadcast_to(th/2/pi*.96+.02,(m,nth+1)),np.broadcast_to(np.linspace(.35,.98,m)[:,None],(m,nth+1))),.35,.9,wrap=True)
def window(K,q,seed,n,H):
    r=np.random.default_rng(seed)
    for i in range([n,n,3][q]): a=i*2.4; o=A2(a); C=bez(o*.02,o*H*.22*r.uniform(.6,1.2)+Zu*H*r.uniform(.35,.8),Zu*H*.4,4 if q==0 else 2); twig(K,C,.016*H,.008*H,1,[5,3,3][q]) if q<2 else None; pane(K,q,C[-1],unit(o*r.uniform(.6,1.2)+Zu*.5),Zu,H*r.uniform(.5,.8),H*r.uniform(.28,.40),r.uniform(.6,1.2),r)
def thistle(K,q,seed,n,H): r=np.random.default_rng(seed); tuft(K,q,np.zeros(3)-Zu*.02,Zu,H,[n,n//2,4][q],1.15,r,[1.6,2.3,3.6][q],(np.array([0,0,-H*.5]),.5),(.05,.35),.5)
def pads(K,q,seed,n,R):
    """rafts of floating pads, each with a turned-up rim and a cut"""
    r=np.random.default_rng(seed)
    for i in range([n,n,max(2,n//2)][q]):
        a=i*2.4; c=A2(a)*R*1.75*math.sqrt(i)*r.uniform(.9,1.15); s=R*r.uniform(.55,1.15); m,nu=[(7,25),(3,11),(2,7)][q]; u=np.linspace(-1,1,nu)[None]; v=np.linspace(.02,1,m)[:,None]; an=u*(pi-.12)+a*3; z=.012+s*.16*np.clip((v-.80)/.20,0,1)**1.5+.004*np.cos(u*40)*(q==0)+i*.002; P=np.stack([c[0]+np.cos(an)*v*s,c[1]+np.sin(an)*v*s,z+0*u],-1); K.grid('VDSHELL',P,np.stack([u*.9+.5+0*v,.35+.64*v+0*u],-1),0.,.4+.4*v+0*u)
        if q==0 and i%3==1: caps(K,1,seed+i,3,R*.9,R*.12,.22); 
def knee(K,q,seed,n,H):
    """roots that come up for air"""
    r=np.random.default_rng(seed)
    for i in range([n,n,max(2,n//2)][q]): a=i*2.4; p=A2(a)*H*.9*math.sqrt(i)*r.uniform(.8,1.2); h=H*r.uniform(.4,1.1); m,nth=[(9,9),(4,5),(3,3)][q]; t=np.linspace(0,1,m); C=p+A2(a+1)*h*.12*np.sin(t*3)[:,None]+Zu*(h*t-.08)[:,None]; pr=(1-.42*t)*(1+.32*np.exp(-((t-.86)/.12)**2))*np.sqrt(np.clip(1.02-t**9,0,1)); K.tube('VDBARK',C,lambda i_,th,pr=pr,h=h:h*.17*pr[i_]*(1+(.12*np.cos(th*3+i_) if q==0 else 0)),nth,tile=.55)
def cushion(K,q,seed,R,h):
    a,b=[(18,9),(9,4),(5,3)][q]; th=np.linspace(0,2*pi,a+1); v=np.linspace(-.25,pi/2,b); n_=1+.22*nz((np.cos(v)[:,None]*np.cos(th)).ravel(),(np.cos(v)[:,None]*np.sin(th)).ravel(),np.repeat(np.sin(v),a+1),1.7,seed).reshape(b,a+1); P=np.stack([np.cos(v)[:,None]*np.cos(th)*R*n_,np.cos(v)[:,None]*np.sin(th)*R*n_,np.sin(v)[:,None]*h*n_],-1); K.grid('VDROCK',P,P[...,:2],1.,0.,wrap=True)
    r=np.random.default_rng(seed)
    if q==0:
        for i in range(16): a=i*2.4; o=A2(a)*R*.8*math.sqrt((i+.5)/16); leaf(K,o+Zu*h*.7,unit(o*.6+Zu),A2(a),h*r.uniform(.5,1.),h*.34,3,(3,2),.3,.05,.4)
def crosier(K,q,seed,n,H):
    r=np.random.default_rng(seed)
    for i in range([n,n//2+1,3][q]): a=i*2.4+r.normal(0,.2); o=A2(a); leaf(K,o*.03,unit(o*r.uniform(.5,1.1)+Zu),unit(Zu*.8-o),H*r.uniform(.8,1.15),H*.36*([1,1.4,2.][q]),2,[(7,3),(3,2),(2,2)][q],r.uniform(.7,1.3),-.12,.45,r.normal(0,.2))
    if q<2: # young ones still rolled
        for i in range(4 if q==0 else 2):
            a=i*2.1+.7; o=A2(a); m=[20,8][q]; u=np.linspace(0,1,m); h=H*r.uniform(.45,.85); rr=.13*h*(1-u)**1.1+.012*h; an=pi-u*2.6*pi; c=o*h*.12+Zu*h+o*rr[0]; sp=c+o*(rr*np.cos(an))[:,None]+Zu*(rr*np.sin(an))[:,None]; C=np.concatenate([bez(o*.02,sp[0],o*h*.02+Zu*h*.5,4)[:-1],sp]); twig(K,C,.030*h,.006*h,3,[6,3][q],.4)
def dead(K,q,seed,L):
    """a rib of a fallen frond"""
    r=np.random.default_rng(seed); m=[14,5,3][q]; t=np.linspace(-.5,.5,m); C=np.stack([t*L,.10*L*np.sin(t*3),.07*L*(1-(t*2)**2)*r.uniform(.4,1.)+.02],1); K.tube('VDBARK',C,lambda i,th:.030*L*(1-.55*(t[i]+.5)),[8,5,3][q],tile=.7)
    for i in range([22,8,0][q]): u=(i+.5)/[22,8,1][q]-.5; p=np.array([np.interp(u,t,C[:,j]) for j in range(3)]); z=1 if i%2 else -1; leaf(K,p,unit([.55,z,r.uniform(-.15,.35)]),Zu,L*.20*r.uniform(.6,1.1)*(1.1-abs(u)),L*.045,0 if i%3 else 1,[(4,2),(2,2)][q],r.uniform(.2,.9),0,.2,r.normal(0,.5),sw=.05)
SET={'grass_a':(grass,(1,9,.50,.42,.9)),'grass_b':(grass,(2,8,.92,.36,.7)),'grass_c':(grass,(3,10,.26,.75,1.1)),'finger_a':(finger,(4,34,.30,.20)),'finger_b':(finger,(5,20,.19,.13)),'bean_a':(bean,(6,8,.17)),'bean_b':(bean,(7,4,.12)),'bubble_a':(bubble,(8,4,.50)),'bubble_b':(bubble,(9,3,.30)),'caps_a':(caps,(10,30,.26,.26,.15)),'caps_b':(caps,(11,14,.46,.22,.13)),'caps_c':(caps,(12,40,.12,.34,.22)),'win_a':(window,(13,7,.80)),'win_b':(window,(14,5,.48)),'thist_a':(thistle,(15,15,.55)),'thist_b':(thistle,(16,11,.95)),'pad_a':(pads,(17,7,.40)),'pad_b':(pads,(18,5,.24)),'knee_a':(knee,(19,8,.55)),'knee_b':(knee,(20,6,.30)),'moss_a':(cushion,(21,.55,.26)),'curl_a':(crosier,(22,10,.85)),'curl_b':(crosier,(23,8,.50)),'shell_s':(shells,(24,((.2,.16,.52,.45,.2),(2.3,.22,.38,.7,-.3),(4.2,.20,.44,.6,.2)))),'dead_a':(dead,(25,2.3))}
solid=lambda nm:None
src=open(os.path.join(HERE,'lyragiants.py')).read()
rest=src[src.index("if 'look' in ARG:"):].replace("obs.append((f'{nm}_c',)+solid(nm).mesh(f'{nm}_c',(i%10*140.,i//10*140.,0))); i+=1","pass").replace('lygiants.glb','vdflora.glb').replace(",20,5.)",",20,.35)").replace("['pale_a','cap_a','weep_a']","list(SET)").replace("'isle' in n","False").replace("min(3,len(I))","min(5,len(I))").replace("w/gi","w/vf").replace("(.75,.25,.28,1)","(.03,.07,.06,1)").replace("(.45,.72,.86),1.1","(.50,.80,.76),.9").replace("640","480").replace("-.05*R if not up","(.8*R if n[:3] in('pad','dea') or 'top' in ARG else .12*R) if not up")
exec(rest)
