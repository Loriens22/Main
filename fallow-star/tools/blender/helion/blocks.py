"""The blocks of AURELIA, pictures 02 to 08: eighteen kinds, each in three grades, 84 x 100 m. blocks.py [shot N] [only N,N] -> raw/hel_blocks.glb, src/helion/blocks.json (trees)"""
from hh import *
import json
reset(); OUT=[]; BOOK={}
X0,X1,Y0,Y1=-42,42,-50,50
def helix(b,q,c,r,z0,z1,turns,a0,w,d,m,n,rr_=None):
    t=np.linspace(0,1,n); a=a0+turns*2*pi*t; R=r if rr_ is None else np.array([rr_(k) for k in t]); O=np.stack([c[0]+np.cos(a)*R,c[1]+np.sin(a)*R,z0+(z1-z0)*t],-1); o=np.stack([np.cos(a),np.sin(a),a*0],-1); f=nrm(np.gradient(O,axis=0)); s=nrm(np.cross(f,o)); h=np.cross(s,f)
    b.sweep([(-w/2,0),(-w/2*.8,d),(w/2*.8,d),(w/2,0)],O,s,h,m,flip=False)
def b_twins(b,q):
    # two dark slabs with white blades, bound by bridges, on a shopping plinth with a garden on top
    G=basin(b,X0,X1,Y0,Y1); P=cham(70,84,5); shop(b,q,P,5.,2.4,8.,(0,2,4,6)); wall(b,P,5,17,F3); ledges(b,P,[5.1,8.8,12.6,16.9] if q==0 else [5.1,16.9] if q==1 else [],.5,.5,W); crown(b,q,P,17,kit=False,top=PV); BOOKC(('prism',off(P,-2.4),0,5),('prism',P,5,18))
    for c,h,a in(((-15,14),236,0),((15,-12),203,0)):
        T=cham(18,38,3.2,c); wall(b,T,17,h,F2); fl=FL[F2]; ks=np.arange(5,int(h/fl))*fl
        if q<2:
            ledges(b,T,ks[::(1 if q==0 else 4)],.10,.30,DK,bottom=False); fins(b,T,17,h+5,W,1.5,.22 if q==0 else .5,.75,2 if q==0 else 4,sides=(0,2,4,6)); fins(b,T,17,h+2,DK,1.5,.12,.35,1,sides=(1,3,5,7)) if q==0 else None
            for s in(-1,1): b.boxes([(c[0]+s*9.25,c[1],(17+h+9)/2)],[(1.5,7.2,h-8)],W,bev=.3 if q==0 else 0); b.boxes([(c[0]+s*10.02,c[1],z) for z in np.arange(26,h,7.8)] if q==0 else [],[(.1,3.2,1.4)],CYA)
            for z in(h*.45,h*.72): ledges(b,T,[z],1.1,3.0,W2)
        crown(b,q,T,h,4.5,seed=int(h)); 
    for z in(74.1,120.9,167.7):
        b.boxes([(0,1,z+2.1)],[(13,8,.7)],W,skip=((0,1),(0,-1))); b.boxes([(0,1,z+6.2)],[(13,8,.7)],W,skip=((0,1),(0,-1))); 
        for s in(-1,1): b.add([(-6.5*s,1-4*s*-1*-1,z+2.4),(6.5*s,1-4*s,z+2.4),(6.5*s,1-4*s,z+5.9),(-6.5*s,1-4*s,z+5.9)],[[0,1,2,3]],[(0,3.9),(13,3.9),(13,7.8),(0,7.8)],F1)
        if q==0: b.rods([(-6,y,z+1.7) for y in(-2.5,4.5)]+[(6,y,z+1.7) for y in(-2.5,4.5)],[(0,y,z-3) for y in(-2.5,4.5)]*2,.22,MT,8)
    for c,s_ in(((-18,-26),(26,20)),((18,26),(26,18))): bed(b,q,rr(*s_,4,3,c),17.0,.7); [tree(c[0]+x,c[1]+y,17.6,k,s) for x,y,k,s in((-8,-5,1,.8),(0,4,0,.6),(8,-3,1,.7),(4,-6,4,1),(-4,6,4,1))]
def b_hextwin(b,q):
    # two towers in a white honeycomb
    G=basin(b,X0,X1,Y0,Y1); L=[((-17,-20),172),((17,22),204)]
    for (c,h) in L:
        T=rect(22,22,c); I=off(T,-1.5); shop(b,q,off(T,1.),5.6,1.6,8.,(0,1,2,3)); wall(b,I,5.6,h,F2); BOOKC(('prism',off(T,-.6),0,5.6),('prism',off(T,.4),5,9)); a=6.6 if q==0 else 6.6; dy=a*math.sqrt(3)/2; t=np.arange(6)*pi/3+pi/6; rad=a/math.sqrt(3); e2=np.stack([np.cos(t),np.sin(t)],-1)
        for i in range(4):
            p,r=T[i],T[(i+1)%4]; e=nrm(r-p); o=A(e[1],-e[0]); C=[]
            for j in range(int((h-9)/dy)+1):
                for k in range(-2,3):
                    x=(k+.5*(j%2))*a
                    if abs(x)<11.01: C.append((x,9+j*dy))
            C=np.array(C); E=A(*e,0); Zz=A(0,0,1); Oo=A(*o,0); M0=A(*((p+r)/2),0)
            def pt(cx,s,d): v=C[:,None]+e2[None]*rad*s; v[:,:,0]=np.clip(v[:,:,0],-11,11); return M0+v[:,:,:1]*E+v[:,:,1:]*Zz+Oo*d
            n=len(C); J=np.arange(6); K=(J+1)%6
            if q==2:
                continue
            f1=pt(C,1.0,.35); f2=pt(C,.80,.62); f3=pt(C,.72,.30); f4=pt(C,.70,-1.2); lay=[f1,f2,f3,f4] if q==0 else [f1,f2,f4]; V_=np.concatenate(lay,1).reshape(-1,3); N=len(lay); fs=np.concatenate([np.stack([l*6+J,l*6+K,(l+1)*6+K,(l+1)*6+J],-1) for l in range(N-1)]); f=(fs[None]+(np.arange(n)*6*N)[:,None,None]).reshape(-1,4); uv=np.stack([(V_-M0)@E,V_[:,2]],-1); b.add(V_,f,uv,W)
        if q==2: wall(b,off(T,.3),5,h,'BLD_dfe3e4_86a9b8_6.6_5.7_p')
        b.rods([(*x,5.) for x in T],[(*x,h+3) for x in T],.75,W,8 if q==0 else 5) if q<2 else None; slab(b,off(T,.6),5.2,6.0,W); slab(b,off(T,.7),h-1,h+1.6,W,top=RF); plant(b,q,T,h+1.6,int(h))
    b.boxes([(0,1,h_) for h_ in(60,98)],[(16,7,4.4)],F1,R=[Rz(math.atan2(42,34)*0)]*2) if False else None
    bed(b,q,rr(24,34,5,3,(-20,24)),.16); bed(b,q,rr(24,34,5,3,(20,-24)),.16)
    for c in((-20,24),(20,-24)):
        for i,(x,y,k,s) in enumerate(((-6,-10,0,1.),(5,-4,1,1.),(-5,3,2,1.1),(6,9,0,.9),(-4,12,1,.9),(0,-14,4,1.4),(8,3,4,1.2))): tree(c[0]+x,c[1]+y,.6,k,s)
        if q==0: bench(b,c[0]-14,c[1]-4,.16,pi/2); bench(b,c[0]-14,c[1]+6,.16,pi/2)
def b_braid(b,q):
    # a tower in a braid of white stone
    G=basin(b,X0,X1,Y0,Y1); n=(36,20,12)[q]; h=252; R=lambda t:15.5+3.2*math.cos(t*2*pi*1.5)*(1-t*.5)-t*3.; Z=np.linspace(5.4,h,(30,12,5)[q]); 
    S=[ell(R((z-5)/h),R((z-5)/h),n) for z in Z]; 
    for i in range(len(Z)-1): wall(b,S[i],Z[i],Z[i+1],F2,S[i+1],True)
    if q<2:
        k=np.arange(2,int(h/3.9))*3.9; k=k[::1 if q==0 else 4]
        for z in k: ledges(b,ell(R((z-5)/h),R((z-5)/h),n),[z],.18,.34,DK if q else W2,bottom=False)
        for j in range(6):
            for s in(1,-1): helix(b,q,(0,0),0,3,h+7,s*.62,j*pi/3+(0 if s>0 else pi/6*0),3.0 if s>0 else 2.6,1.5 if s>0 else 1.25,CC if s>0 else W,(61,25)[q],lambda t:R(t)+.15)
    else: wall(b,ell(17,17,6),5,h,'BLD_c9c2b4_86a9b8_4.5_7.8_p',ell(13,13,6))
    crown(b,q,ell(R(1)+1.3,R(1)+1.3,n),h,6.,W,.8,seed=3); shop(b,q,ell(20,20,16 if q==0 else 8),5.4,2.0,5.,()); slab(b,ell(21,21,(48,20,8)[q]),5.4,6.3,W,smooth=q<2); BOOKC(('prism',ell(18,18,20),0,6.3)); 
    if q==0:
        for a in(0,pi/2,pi,-pi/2): door(b,A(math.cos(a)*18.,math.sin(a)*18.,.16),A(-math.sin(a),math.cos(a)),A(math.cos(a),math.sin(a)))
    for i in range(4):
        a=pi/4+i*pi/2; c=A(math.cos(a),math.sin(a))*A(29,36); P=ell(10,14,20 if q==0 else 10,c,a*0,2.6)
        if i%2: pool(b,q,P,.16); 
        else:
            bed(b,q,P,.16,.6)
            for x,y,k,s in((-4,-7,1,1),(3,-2,2,1.1),(-3,5,0,1),(4,9,1,.8)): tree(c[0]+x,c[1]+y,.7,k,s)
        if q==0: 
            for g in(-1,1): bench(b,c[0]*.62+g*2,c[1]*.70,.16,a+pi/2)
def b_check(b,q):
    # a round tower whose bays stand out by turns, and a crescent of lower houses round it
    G=basin(b,X0,X1,Y0,Y1); n=(32,16,10)[q]; h=172; T=ell(15.2,15.2,n,(0,-8)); wall(b,T,5,h,F3,None,True); fl=3.6
    if q<2:
        K=16; lv=np.arange(2,int(h/fl)-1,2 if q==0 else 2); C=[];S=[];Rr=[]
        for z in lv:
            for i in range(K):
                if (i+z//2)%2: continue
                a=(i+.5)*2*pi/K; C.append((math.cos(a)*15.9,-8+math.sin(a)*15.9,(z+1)*fl)); S.append((5.7,2.0,fl*1.86)); Rr.append(np.stack([A(-math.sin(a),math.cos(a),0),A(-math.cos(a),-math.sin(a),0),A(0,0,1)],1))
        b.boxes(C,np.array(S),W,R=Rr,bev=.12 if q==0 else 0,skip=((1,1),)); C=np.array(C); Rn=np.array(Rr); 
        if q==0: # the pane in each box
            for c,r in zip(C,Rn): e=r[:,0]*2.35; u=r[:,2]*2.6; o=-r[:,1]*1.02; b.add([c+o-e-u,c+o+e-u,c+o+e+u,c+o-e+u],[[0,1,2,3]],[(0,c[2]-2.6),(4.7,c[2]-2.6),(4.7,c[2]+2.6),(0,c[2]+2.6)],F2)
        ledges(b,ell(15.2,15.2,n,(0,-8)),np.arange(2,int(h/fl))*fl if q==0 else np.arange(4,int(h/fl),4)*fl,.25,.3,W2)
    crown(b,q,ell(16.6,16.6,n,(0,-8)),h,3.,W,.6,seed=8); shop(b,q,ell(18.5,18.5,16 if q==0 else 8,(0,-8)),5,2.,6.,()); slab(b,ell(19,19,n,(0,-8)),4.9,5.6,W,smooth=q<2); BOOKC(('prism',ell(16.5,16.5,18,(0,-8)),0,5.6))
    if q==0: door(b,A(0,-8-16.5,.16),A(1,0),A(0,-1))
    # crescent
    m=(24,12,6)[q]; a=np.linspace(.12*pi,.88*pi,m+1); O=np.stack([np.cos(a)*39,-4+np.sin(a)*50],-1); I=np.stack([np.cos(a)*27,-4+np.sin(a)*37],-1); P=np.vstack([O,I[::-1]]); wall(b,P,5,23,F4); wall(b,off(P,-1.6),.16,5,FS); ring(b,off(P,-1.6),P,5,W2,True) if q<2 else None; crown(b,q,P,23,1.2,CC,.35,LW,kit=False); BOOKC(('prism',off(P,-1.6),0,5))
    if q<2: ledges(b,P,np.arange(5,23,3.6 if q==0 else 9),.45,.35,CC)
    if q==0:
        for i in range(1,m,3): c=(O[i]+I[i])/2; b.boxes([(c[0],c[1],24.4)],[(3,3,2.6)],W2,R=[Rz(a[i])],bev=.1)
    for i in range(2,m-1,(3 if q==0 else 2)) if q<2 else (): c=O[i]*.42+I[i]*.58; tree(c[0],c[1],23,3 if i%2 else 1,.45)
    for x in(-26,-13,13,26): tree(x,-36,.16,1,1.); 
    pool(b,q,ell(9,4,20 if q==0 else 8,(0,-38)),.16)
    if q==0:
        for x in(-20,20): bench(b,x,-41,.16,0); lamp(b,q,x,-46,.16,-pi/2)
def b_spire(b,q):
    # the stepped needle, 330 m
    G=basin(b,X0,X1,Y0,Y1); st=[(5,40,34),(40,86,29),(86,140,24),(140,196,19),(196,240,14),(240,270,9.5)]; shop(b,q,cham(36,36,6),5,2.2,7.5,(0,2,4,6)); BOOKC(('prism',cham(31.6,31.6,5),0,5.4))
    for i,(z0,z1,w) in enumerate(st):
        T=cham(w,w,w*.17); m=F5 if w>12 else F2; wall(b,T,z0,z1,m); 
        if q<2: fins(b,T,z0,z1+3.5,W if i%2==0 else CC,2.4,.55 if q==0 else .8,1.0,1 if q==0 else 2,sides=(0,2,4,6)); ledges(b,T,np.arange(math.ceil(z0/3.6),int(z1/3.6)+1)[::(1 if q==0 else 5)]*3.6,.16,.45,DK if q==0 else W2,bottom=False)
        crown(b,q,T,z1,2.2,W,.4,kit=False)
        if q<2:
            for sx in(-1,1):
                for sy in(-1,1): c=(sx*w*.40,sy*w*.40); b.boxes([(c[0],c[1],(z0+z1)/2+5)],[(w*.15,w*.15,z1-z0+10)],W,R=[Rz(pi/4)],bev=.25 if q==0 else 0); b.boxes([(c[0],c[1],z1+10.4)],[(w*.05,w*.05,1.)],WRM if i%2 else RED)
    if q<2:
        for r,z0,z1 in((3.6,270,284),(2.6,284,296)): b.lathe([(r,z0),(r,z1),(r*.7,z1+1)],W,8 if q==0 else 6); 
        b.boxes([(math.cos(a)*3.7,math.sin(a)*3.7,277) for a in np.arange(8)*pi/4],[(.3,.6,13)],WRM,R=[Rz(a) for a in np.arange(8)*pi/4])
    b.rod((0,0,290),(0,0,332),1.3,W,8 if q==0 else 4,.12); b.boxes([(0,0,332)],[(.7,.7,.7)],RED)
    for sx in(-1,1):
        P=rr(17,84,4,3,(sx*31,0)); bed(b,q,P,.16,.55)
        for i,y in enumerate(np.linspace(-36,36,7)): tree(sx*31+(-3 if i%2 else 3),y,.6,3 if i%2 else 0,.95 if i%2 else .8); tree(sx*31+4,y+5,.6,4,1.2)
        if q==0: [bench(b,sx*20.6,y,.16,sx*pi/2) for y in(-32,-26,26,32)]
    pool(b,q,rr(22,12,2,3,(0,36)),.16); pool(b,q,rr(22,12,2,3,(0,-36)),.16)
def b_rib(b,q):
    # the ribbed pavilion of picture 03 in a garden with water
    G=basin(b,X0,X1,Y0,Y1,m=PD); O=ell(41.4,49.4,40 if q==0 else 14,p=4.5); 
    n=(18,18,10)[q]; k=(17,8,5)[q]; t=np.linspace(-.42*pi,.46*pi,k); r=20*np.cos(t)**.8+4.2; z=17+17.5*np.sin(t); r[0]=17
    b.lathe(np.column_stack([r-1.6,z]),F2,36 if q==0 else 16 if q==1 else 8,sharp=False)
    if q<2:
        for i in range(n):
            a=i*2*pi/n; O_=np.stack([np.cos(a)*r,np.sin(a)*r,z],-1); s=np.tile(A(-math.sin(a),math.cos(a),0),(k,1)); f=nrm(np.gradient(O_,axis=0)); h=np.cross(f,s)*-1; h=h*np.sign((h@A(math.cos(a),math.sin(a),0)).sum()); w=1.9*(np.maximum(r,3)/24)**.6
            P=[(1,-1.9),(1,.3),(.55,1.0),(-.55,1.0),(-1,.3),(-1,-1.9)]; X=O_[:,None]+s[:,None]*(A(*[p[0] for p in P])[None,:,None]*w[:,None,None])+h[:,None]*A(*[p[1] for p in P])[None,:,None]
            L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(O_,axis=0),axis=1))]); [b.sheet(X[:,j:j+2],W,np.stack(np.broadcast_arrays(L[:,None],A(j,j+1)[None]*1.2),-1),True,flip=True) for j in range(5)]
        b.lathe([(6.2,33.2),(7.0,33.6),(7.0,35.4),(5.8,35.8),(5.4,34.6),(0,34.4)],W,28 if q==0 else 12)
    b.lathe([(24.5,.16),(24.5,.7),(21.5,.7),(21.5,1.2),(17,1.2)],PV,48 if q==0 else 12); BOOKC(('prism',ell(24.5,24.5,24),0,.7),('prism',ell(21.5,21.5,24),0,1.2),('prism',ell(17.4,17.4,24),0,9))
    if q==0:
        for a in(0,pi/2,pi,-pi/2): door(b,A(math.cos(a)*17.4,math.sin(a)*17.4,1.2),A(-math.sin(a),math.cos(a)),A(math.cos(a),math.sin(a)),4.6,4.,False)
    for i in range(4):
        a=pi/4+i*pi/2; m=9; th=np.linspace(a-.62,a+.62,m); In=np.stack([np.cos(th)*29,np.sin(th)*29],-1); Ou=np.stack([np.clip(np.cos(th)*70,-38,38),np.clip(np.sin(th)*70,-46,46)],-1); P=dd(np.vstack([In[::-1],Ou])); P=P if area(P)>0 else P[::-1]
        if i in(0,2): bed(b,q,P,.16,.45)
        else: bed(b,q,P,.16,.45)
        for u,v,kk,s in((.35,.3,0,1.1),(.55,.7,1,1.),(.75,.35,2,1.2),(.8,.6,0,.9),(.5,.5,4,1.5),(.65,.15,3,.8),(.62,.88,3,.8)): c=(In[int(v*(m-1))]*(1-u)+Ou[int(v*(m-1))]*u); tree(c[0],c[1],.6,kk,s)
    if q==0:
        for i in range(12): a=i*pi/6+.26; lamp(b,q,math.cos(a)*26.6,math.sin(a)*26.6,.16,a) if i%3!=1 else bench(b,math.cos(a)*27.,math.sin(a)*27.,.16,a-pi/2)
def b_dome(b,q):
    # a turquoise dome on a drum with a colonnade
    G=basin(b,X0,X1,Y0,Y1); T='MEGA_4fa79c_.38_.25_w'; n=(48,20,10)[q]; k=(12,6,3)[q]; wall(b,ell(31,31,n),.16,5,FS,None,True); wall(b,ell(31,31,n),5,14.4,F5,None,True); BOOKC(('prism',ell(31,31,28),0,8)); slab(b,ell(36,36,n),13.4,15.2,W,smooth=q<2)
    if q<2: posts(b,ell(35,35,24 if q==0 else 12),.16,13.4,W,20,.62,14 if q==0 else 6); ledges(b,ell(31,31,n),[5,9.3],.4,.5,W)
    t=np.linspace(0,pi/2*.94,k+1); r=30*np.cos(t); z=17.4+31*np.sin(t); b.lathe([(31.4,15.2),(31.4,17.4),(30,17.4)],W,n); b.lathe(np.column_stack([r,z]),T,n,sharp=False)
    if q<2:
        N=24 if q==0 else 12
        for i in range(N):
            a=i*2*pi/N; O_=np.stack([np.cos(a)*r,np.sin(a)*r,z],-1); s=np.tile(A(-math.sin(a),math.cos(a),0),(k+1,1)); h=np.stack([np.cos(a)*np.cos(t),np.sin(a)*np.cos(t),np.sin(t)],-1); b.sweep([(.42,-.1),(.42,.5),(-.42,.5),(-.42,-.1)],O_,s,h,W,flip=True)
        b.boxes([(math.cos(a)*31.5,math.sin(a)*31.5,16.2) for a in np.arange(N)*2*pi/N+.1],[(.2,1.2,.9)],WRM,R=[Rz(a) for a in np.arange(N)*2*pi/N+.1])
        for j in range(2,k-1,3): ledges(b,ell(r[j],r[j],n),[z[j]],.35,.3,W,bottom=False)
    zt=z[-1]; b.lathe([(4.4,zt-.6),(4.4,zt+4.6),(5.2,zt+4.6),(5.2,zt+5.4),(2.4,zt+8),(0,zt+9)],W,16 if q==0 else 8); b.rod((0,0,zt+8),(0,0,zt+17),.35,MT,6,.05)
    if q==0:
        b.boxes([(math.cos(a)*4.45,math.sin(a)*4.45,zt+2.4) for a in np.arange(12)*pi/6],[(.15,1.3,3.4)],WRM,R=[Rz(a) for a in np.arange(12)*pi/6])
        for a in(0,pi/2,pi,-pi/2): door(b,A(math.cos(a)*31,math.sin(a)*31,.16),A(-math.sin(a),math.cos(a)),A(math.cos(a),math.sin(a)),4.6,4.2,False)
    for sx in(-1,1):
        for sy in(-1,1): c=(sx*31,sy*39); bed(b,q,rr(15,15,5,4,c),.16,.5); tree(*c,.6,0 if sx*sy>0 else 1,1.15); tree(c[0]-3,c[1]+4,.6,4,1.3); tree(c[0]+4,c[1]-3,.6,4,1.1)
        if q==0: [bench(b,sx*38.6,y,.16,sx*pi/2) for y in(-20,-10,10,20)]; [lamp(b,q,sx*39.6,y,.16,0 if sx<0 else pi) for y in(-25,0,25)]
def b_sails(b,q):
    # two sails with white ribs on an island in a pool, pictures 02 and 09
    G=basin(b,X0,X1,Y0,Y1); pool(b,q,cham(76,90,14),.16,.6,W); I=cham(46,64,12); wall(b,I,-.4,.9,CC); b.poly(np.column_stack([I,np.full(8,.9)]),PV); BOOKC(('prism',I,-1,.9)); b.boxes([(0,s*39,.72) for s in(-1,1)],[(9,17,.36)],W); BOOKC(('box',(0,39,.6),(9,17,.6),0),('box',(0,-39,.6),(9,17,.6),0)); [rail(b,A((sx*4.4,s*31.5),(sx*4.4,s*46.5)),.9,closed=False) for s in(-1,1) for sx in(-1,1)] if q==0 else None
    for (cx,cy),h,fl_ in(((-9,10),196,1),((10,-12),148,-1)):
        k=(27,10,5)[q]; u=np.linspace(0,1,k); half=10.5*(1-u**2.4)+.4; dep=26*(1-u**1.7)+1.2; Z=2+(h-2)*u; m=(9,6,4)[q]; v=np.linspace(-1,1,m) # belly forward
        bel=np.stack([np.stack([cx+half*vv,cy-fl_*(dep*.55*(1-vv*vv*.9)-dep*.1),Z],-1) for vv in v],1); L=np.linspace(0,round(22/1.5)*1.5,m); uv=np.stack(np.broadcast_arrays(L[None],Z[:,None]),-1); b.sheet(np.transpose(bel,(1,0,2)),F2,np.transpose(uv,(1,0,2)),True,flip=fl_<0)
        bk=cy+fl_*dep*.42; spine=np.stack([np.full(k,cx),bk,Z],-1)
        for sd in(-1,1): e=bel[:,0 if sd<0 else -1]; b.sheet(np.stack([spine,e] if sd*fl_<0 else [e,spine],0),F6,np.stack([np.stack([np.zeros(k),Z],-1),np.stack([np.full(k,16.),Z],-1)] if sd*fl_<0 else [np.stack([np.full(k,16.),Z],-1),np.stack([np.zeros(k),Z],-1)],0),True,flip=False)
        if q<2:
            for sd in(0,-1): e=bel[:,sd]; b.rods(e[:-1],e[1:],.75,W,8 if q==0 else 5)
            b.rods(spine[:-1],spine[1:],1.05,W,8 if q==0 else 5)
            for j in range(1,k-1,1): # the ribs across the belly
                a=bel[j]*1.; a[:,1]-=fl_*.35; b.rods(a[:-1],a[1:],.30,W,5); 
                if j%3==0 and q==0: b.rods([spine[j]]*2,[bel[j,0],bel[j,-1]],.4,W,6)
        b.rod(spine[-1]-A(0,0,4),spine[-1]+A(0,0,22),.6,W,8 if q==0 else 4,.12); b.boxes([spine[-1]+A(0,0,22)],[(.6,.6,.6)],RED)
        F_=A([cx-11,cy-fl_*2],[cx+11,cy-fl_*2],[cx+3,cy+fl_*11],[cx-3,cy+fl_*11]); F_=F_ if area(F_)>0 else F_[::-1]; BOOKC(('prism',np.array([(cx-10.9,cy+1.6*fl_),(cx-6,cy-11*fl_),(cx+6,cy-11*fl_),(cx+10.9,cy+1.6*fl_),(cx+1.5,cy+11*fl_),(cx-1.5,cy+11*fl_)][::fl_]),0,8))
        if q==0: door(b,A(cx,cy-fl_*13.6,.9),A(fl_,0),A(0,-fl_),4.4,3.6)
    for x,y,k_,s in((-19,-24,1,1),(-19,-14,2,1.1),(19,24,1,1),(19,13,2,1.1),(0,27,4,1.4),(0,-29,4,1.4)): tree(x,y,.9,k_,s)
    if q==0:
        for x in(-39.6,39.6): [bench(b,x,y,.16,pi/2 if x>0 else -pi/2) for y in(-24,-8,8,24)]
def b_spiral(b,q):
    # two round houses wound into each other, picture 02 on the right: a green ramp that climbs their roofs
    G=basin(b,X0,X1,Y0,Y1)
    for (c,R,h,a0) in(((-6,-10),30,24,0),((14,28),17,18,pi)):
        n=(64,24,10)[q]; a=np.linspace(0,2*pi,n+1); up=h*(.45+.55*np.linspace(0,1,n+1)); Ro=R; Ri=R*.55; o=np.stack([np.cos(a+a0),np.sin(a+a0)],-1)
        def cyl(r,z0,z1,m,fl=False): P=np.stack([np.column_stack([o*r+c,np.full(n+1,z0) if np.isscalar(z0) else z0]),np.column_stack([o*r+c,z1])],1); L=a/(2*pi)*max(8,round(2*pi*r/3.2))*3.2; b.sheet(P,m,np.stack([np.column_stack([L,P[:,0,2]]),np.column_stack([L,P[:,1,2]])],1),True,flip=fl)
        cyl(Ro,5,up,F3); cyl(Ro-1.8,.16,np.full(n+1,5.),FS); cyl(Ri,.16,up,F4,True); T=np.stack([np.column_stack([o*(Ri+.6)+c,up]),np.column_stack([o*(Ro-.6)+c,up])],1); b.sheet(T,LW if R>20 else PV,np.stack([T[:,0,:2],T[:,1,:2]],1),True,flip=True); 
        e=A(math.cos(a0),math.sin(a0),0); b.add([A(*c,0)+e*Ri+A(0,0,up[0]),A(*c,0)+e*Ro+A(0,0,up[0]),A(*c,0)+e*Ro+A(0,0,up[-1]),A(*c,0)+e*Ri+A(0,0,up[-1])],[[0,1,2,3]],[(0,0),(12.8,0),(12.8,13),(0,13)],F1)
        if q<2:
            for r in(Ri,Ro): O_=np.column_stack([o*r+c,up]); N_=np.column_stack([o,a*0]); b.sweep([(.7,-.5),(.7,1.1),(-.7,1.1),(-.7,-.5)],O_,N_,np.tile(A(0,0,1),(n+1,1)),W,flip=False,closed=True)
            for z in(5.,8.6,12.2,15.8,19.4) if q==0 else (5.,12.2):
                j=up>z+.6; 
                if j.sum()>2: O_=np.column_stack([o*Ro+c,np.full(n+1,z)])[j]; b.sweep([(.6,-.2),(.6,.25),(-.1,.25),(-.1,-.2)],O_,np.column_stack([o,a*0])[j],np.tile(A(0,0,1),(j.sum(),1)),W,flip=False,closed=True)
        r8=np.vstack([o[:-1:max(1,n//16)]*(Ro-1.8)+c]); BOOKC(('prism',r8,0,5)); ring(b,ell(Ro-1.8,Ro-1.8,n,c),ell(Ro,Ro,n,c),5,W2,True) if q<2 else None
        for i in range(2,n-1,(5 if q==0 else 3)) if q<2 else (): p=o[i]*(Ri+Ro)/2+c; tree(p[0],p[1],up[i],[1,4,2,4][i%4],.55 if i%2==0 else 1.)
        if q==0: door(b,A(c[0]-(Ro-1.8)*math.cos(a0),c[1],.16),A(0,-math.cos(a0)),A(-math.cos(a0),0))
    for x,y,k_ in((-34,40,0),(-26,43,1),(-34,28,2),(34,-42,0),(36,-30,1),(26,-45,2),(34,2,3),(38,8,3)): tree(x,y,.16,k_,1.)
def b_terr(b,q):
    # stacked floors with balconies all round, picture 05
    G=basin(b,X0,X1,Y0,Y1); P0=rr(74,40,5,4 if q==0 else 1,(0,-26)); shop(b,q,P0,5,2.2,8,()); wall(b,P0,5,12,F6); crown(b,q,P0,12,kit=False,top=PV); BOOKC(('prism',off(P0,-2.2),0,5),('prism',P0,5,13)); ledges(b,P0,[5.1,11.9],.5,.5,W) if q<2 else None
    if q==0: [door(b,A(x,-26+s*17.8,.16),A(-s,0),A(0,s)) for x in(-18,18) for s in(1,-1)]
    for c,w,d,h in(((-20,-26),26,24,132),((20,-24),26,26,97),((0,26),30,24,64)):
        z0=12 if c[1]<0 else 5; T=rr(w,d,4,(4,2,1)[q],c); C_=off(T,-1.8); wall(b,C_,z0,h,F1); n=int((h-z0)/3.6); zs=z0+np.arange(1,n+1)*3.6
        if z0==5: shop(b,q,T,5,2.,7,()); BOOKC(('prism',off(T,-2),0,5)); door(b,A(c[0],c[1]-d/2+2,.16),A(1,0),A(0,-1)) if q==0 else None
        if q==0:
            for i,z in enumerate(zs): 
                s=1. if i%5 else 1.6; X=off(T,(.0 if i%2 else .7)*s); ledges(b,X,[z],0.,.34,W,1.9); a=np.column_stack([np.vstack([X,X[:1]]),np.full(len(X)+1,z+.17)]); b.sheet(np.stack([a+A(0,0,.05),a+A(0,0,1.0)],1),GL,smooth=False); b.rods(a[:-1]+A(0,0,1.05),a[1:]+A(0,0,1.05),.03,MT,4)
                if i%2==0: k=b.r.integers(0,len(X),4); b.boxes([(*(X[j]*.93+A(*c)*.07),z+.45) for j in k],[(1.7,.8,.55)],VG,bev=.1)
            for sx in(-1,1): b.boxes([(c[0]+sx*(w/2-.9),c[1],(z0+h)/2)],[(1.9,.3,h-z0)],CC); b.boxes([(c[0],c[1]+sx*(d/2-.9),(z0+h)/2)],[(.3,1.9,h-z0)],CC)
        elif q==1: ledges(b,T,zs[::2],0.3,.9,W,1.9)
        else: wall(b,T,z0,h,'BLD_dfe3e4_9ab4bd_3.2_3.6_b')
        crown(b,q,C_,h,1.6,seed=int(h)); slab(b,off(T,.4),h-1.2,h-.2,W) if q<2 else None
    P=rr(24,24,5,3,(-28,28)); bed(b,q,P,.16,.5); P=rr(20,30,5,3,(30,28)); pool(b,q,P,.16)
    for x,y,k_,s in((-34,22,0,1),(-24,32,1,1),(-32,36,2,1.1),(-22,21,4,1.4),(18,42,1,.9),(-12,44,1,.9),(-34,-26,3,.6),(34,-26,3,.6),(0,-26,1,.8),(0,-34,4,1.3)): tree(x,y,12.1 if y<-20 and y>-40 else .6 if x<-20 else .16,k_,s)
def b_round(b,q):
    # the round house with an open roof court, and the low one at the water with its broad brim, picture 05
    G=basin(b,X0,X1,Y0,Y1); n=(48,20,10)[q]; c=(-6,-20); O=ell(30,25,n,c); I=ell(17.5,14,n,c); shop(b,q,ell(30,25,20 if q==0 else 8,c),5,2,6,()); wall(b,O,5,40,F3,None,True); wall(b,I[::-1],26,40.,F1,None,True); ring(b,I,O,40,W); b.poly(np.column_stack([I,np.full(n,26.)]),PV); pool(b,q,ell(10,7.5,n//2,c),26,.5,W); BOOKC(('prism',ell(28,23,24,c),0,6))
    if q<2:
        ledges(b,O,np.arange(5,38,3.6 if q==0 else 9),.5,.42,CC); O_=np.column_stack([np.vstack([O,O[:1]]),np.full(n+1,40.)]); t=np.arange(n+1)/n*2*pi; N_=nrm(np.stack([np.cos(t)/30,np.sin(t)/25,t*0],-1)); b.sweep([(.8,-1.5),(2.2,.6),(1.6,1.3),(-9.,2.6),(-10.6,2.0),(-10.6,.2)],O_,N_,np.tile(A(0,0,1),(n+1,1)),W,flip=False)
        k=16 if q==0 else 8; b.boxes([(c[0]+math.cos(a)*24,c[1]+math.sin(a)*19.8,42.2) for a in np.arange(k)*2*pi/k],[(5,.6,.25)],CYA,R=[Rz(a) for a in np.arange(k)*2*pi/k])
        if q==0: fins(b,ell(30,25,24,c),5,38.5,CC,8,.5,.8,1)
    if q==0: [door(b,A(c[0]+math.cos(a)*28,c[1]+math.sin(a)*23,.16),nrm(A(-math.sin(a)*28,math.cos(a)*23)),nrm(A(math.cos(a)/28,math.sin(a)/23))) for a in(-pi/2,pi/2,0)]
    # the low house
    B=A([-34,14],[30,10],[37,24],[28,40],[-10,44],[-34,34]); shop(b,q,B,5,1.8,8,(0,3)); BOOKC(('prism',off(B,-1.8),0,5)); wall(b,B,5,12.5,F1); ledges(b,B,[5.,8.9],.4,.4,W) if q<2 else None; R1=off(B,3.4); R2=off(B,3.0); Q=off(B,-4); slab(b,R1,12.5,13.3,W,W); 
    k=len(B); b.add(np.vstack([np.column_stack([R2,np.full(k,13.3)]),np.column_stack([Q,np.full(k,15.6)])]),[[i,(i+1)%k,(i+1)%k+k,i+k] for i in range(k)],np.vstack([R2,Q]),W2); b.poly(np.column_stack([Q,np.full(k,15.6)]),W)
    a=A(4,26,15.6); p=[a+A(-11,-6,0),a+A(11,-6,0),a+A(11,6,0),a+A(-11,6,0),a+A(4,0,9.5)]; b.add(p,[[0,1,4],[1,2,4],[2,3,4],[3,0,4]],[(0,0),(22,0),(22,12),(0,12),(15,11)],F2); b.rods([p[i] for i in range(4)]*2,[p[4]]*4+[p[(i+1)%4] for i in range(4)],.18,W,6 if q==0 else 4) if q<2 else None
    if q==0:
        for x,y in((-30,10.4),(-22,9.8),(-14,9.2),(-6,8.6)): b.lathe([(.06,0),(.06,2.4)],MT,6,(x,y,.16)); b.lathe([(1.7,2.1),(.2,2.75),(0,2.8)],W,10,(x,y,.16),sharp=False); b.lathe([(.5,.72),(0,.74)],W2,10,(x,y,.16),flip=False); BOOKC(('box',(x,y,.6),(.9,.9,1.),0))
    for x,y,k_,s in((37,-40,0,1),(37,-28,1,1.),(37,-14,1,1),(37,0,2,1),(-38,8,1,1),(-39,-40,2,1),(33,46,1,.9),(20,47,1,.9),(6,48,4,1.2)): tree(x,y,.16,k_,s)
def b_glass(b,q):
    # three slim towers of glass
    G=basin(b,X0,X1,Y0,Y1)
    for c,w,d,h,m,a in(((-22,-26),22,24,282,F2,0),((20,-8),20,20,214,F1,0),((-14,26),26,18,156,F2,0)):
        T=cham(w,d,w*.12,c); Q=cham(w*.86,d*.86,w*.22,c); shop(b,q,off(T,.8),5,1.8,7,(0,2,4,6)); BOOKC(('prism',off(T,-1),0,5)); tower(b,q,T,5,h,m,Q,led=(.09,.26,1),lm=DK if m==F2 else W,fin=(.07,.28,1),fm=DK if m==F2 else W,seed=int(h),every1=4)
        if q<2:
            for f in(.33,.66): z=round(h*f/3.9)*3.9; X=T*(1-f)+Q*f; ledges(b,X,[z],.7,4.2,W2 if m==F1 else DK); 
            for i in(0,2,4,6): b.boxes([(*((T[i]+T[(i+1)%8])/2*(1-t)+(Q[i]+Q[(i+1)%8])/2*t),5+(h-5)*t) for t in np.linspace(.04,.97,(24 if q==0 else 8))],[(.4,.4,.5)],CYA)
    for z in(66.3,109.2): p,r=A(-11.4,-20,z),A(10.6,-12,z); u=nrm(r-p); s=nrm(np.cross(A(0,0,1),u)); R=np.stack([u,s,A(0,0,1)],1); L=np.linalg.norm(r-p); b.boxes([(p+r)/2+A(0,0,1.95)],[(L,4.4,3.9)],F1,R=[R]); b.boxes([(p+r)/2+A(0,0,k) for k in(-.2,4.1)],[(L,5.2,.45)],W,R=[R]*2)
    bed(b,q,rr(26,26,6,4,(24,32)),.16,.55); pool(b,q,rr(22,14,3,3,(24,-38)),.16)
    for x,y,k_,s in((18,26,0,1.1),(30,26,1,1),(28,38,2,1.2),(17,39,1,1),(24,32,4,1.5),(-38,2,1,1),(-38,-6,1,1),(38,8,0,.9),(4,46,1,1),(-2,-46,1,1)): tree(x,y,.6 if x>10 and y>20 and y<44 else .16,k_,s)
    if q==0: [bench(b,x,17.4,.16,0) for x in(18,24,30)]; [lamp(b,q,39,y,.16,pi) for y in(-40,-20,20)]
def b_resi(b,q):
    # homes round a court
    G=basin(b,X0,X1,Y0,Y1); H=[(rect(78,16,(0,-39)),30.8),(rect(16,60,(31,1)),41.),(rect(78,16,(0,41)),24.),(rect(16,42,(-31,-2)),51.2)]
    for i,(P,h) in enumerate(H):
        wall(b,P,.16,5,FS if i in(0,2) else F4,v0=0); wall(b,P,5,h,F4); BOOKC(('prism',P,0,6)); crown(b,q,P,h,1.1,CC,.35,LW if i%2==0 else RF,seed=i,kit=i%2==1,dens=.6); n=int((h-5)/3.4)
        if q<2: ledges(b,P,[5.] if q else [5.,h-.6],.35,.5,W)
        if q==0:
            for s in(0,2) if i%2==0 else (1,3): # balconies
                p,r=P[s],P[(s+1)%4]; e=nrm(r-p); o=A(e[1],-e[0]); L=np.linalg.norm(r-p); R=np.stack([A(*e,0),A(-o[0],-o[1],0),A(0,0,1)],1); ks=np.arange(4.8,L-3,6.4); C=[A(*(p+e*k+o*.85),5+j*3.4+.1) for k in ks for j in range(n) if (int(k/6.4)+j)%2==0 or s in(0,1)]; b.boxes(C,[(4.4,1.7,.2)],W,R=[R]*len(C)); b.boxes([c+A(*o*.82,.55) for c in C],[(4.4,.05,.95)],GL,R=[R]*len(C)); b.boxes([c+A(*o*.82,1.08) for c in C],[(4.45,.07,.06)],MT,R=[R]*len(C)); k=b.r.permutation(len(C))[:len(C)//3]; b.boxes([C[j]+A(*e*1.3,.4)+A(*o*.5,0) for j in k],[(1.1,.5,.55)],VG,R=[R]*len(k),bev=.08)
                [door(b,A(*(p+e*L*t),.16),e,o,2.4,2.8) for t in(.25,.75)]
            if i%2==0: b.boxes([(x,P[0][1]+8,h+.9) for x in np.arange(-30,31,6)],[(4.6,3.4,.12)],SOL,R=[Rx(.35)]*11)
    bed(b,q,rr(38,34,8,4,(0,2)),.16,.4); 
    for x,y,k_,s in((-12,-8,0,1.1),(10,-6,1,1),(12,10,2,1.2),(-10,12,1,1),(0,2,4,1.5),(-14,2,4,1.2),(4,14,0,.8),(-3,-12,2,.9),(-30,-39,1,.4),(-10,-39,2,.5),(12,-39,1,.4),(30,41,1,.4),(4,41,2,.5),(-24,41,1,.4)): tree(x,y,.6 if abs(y)<30 else (30.8 if y<0 else 24.),k_,s)
    if q==0: [bench(b,x,-18,.16,0) for x in(-10,0,10)]; [bench(b,x,22,.16,pi) for x in(-10,0,10)]; [lamp(b,q,x,y,.16,0) for x,y in((-21,-17),(21,-17),(-21,23),(21,23))]
def b_office(b,q):
    # an arcade round a glass-roofed court, nine floors
    G=basin(b,X0,X1,Y0,Y1); P=cham(80,94,9); I=cham(38,48,6); shop(b,q,P,5.4,3.4,8,(0,2,4,6)); BOOKC(('prism',off(P,-3.4),0,5.4)); wall(b,P,5.4,37.4,F5); ring(b,I,P,37.4,RF); 
    if q<2:
        ledges(b,P,[5.6,19.8,37.0],.9,.7,CC); fins(b,P,5.4,37.2,CC,2.4,.75,.9,1 if q==0 else 2); wall(b,off(P,.9),37.4,38.6,CC); ring(b,off(P,.3),off(P,.9),38.6,CC); wall(b,off(P,.3)[::-1],37.4,38.6,CC)
        k=9 if q==0 else 5; t=np.linspace(-1,1,k); O_=[np.stack([19*t,np.full(k,y),38.2+7*(1-t*t)],-1) for y in np.linspace(-24,24,13 if q==0 else 5)]; [b.rods(o[:-1],o[1:],.22,W,6 if q==0 else 4) for o in O_]; X=np.stack(O_,0); b.sheet(np.transpose(X,(1,0,2)),F1,np.stack(np.broadcast_arrays(np.linspace(0,39,k)[:,None],np.linspace(0,46.8,X.shape[0])[None]),-1),True)
    else: b.boxes([(0,0,40)],[(38,48,5)],F1)
    wall(b,I,37.4,38.6,W); r=np.random.default_rng(5)
    if q==0: b.boxes(np.column_stack([np.where(r.random(14)<.5,-1,1)*r.uniform(24,34,14),r.uniform(-38,38,14),np.full(14,38.6)]),np.column_stack([r.uniform(2,6,14),r.uniform(2,6,14),np.full(14,2.4)]),H2,bev=.1); b.boxes([(0,y,37.8+1) for y in(-36,-32,32,36)],[(40,2.6,.12)],SOL,R=[Rx(.4)]*4)
    elif q==1: b.boxes([(s*29,y,39) for s in(-1,1) for y in(-24,12)],[(7,16,3.2)],H2)
def b_blade(b,q):
    # the long blade with gardens cut into it, picture 06
    G=basin(b,X0,X1,Y0,Y1); h=302; Z=[5.4,78,86,152,160,226,234,h]; sc=lambda z:1-.34*(z/h)**1.6; n=(40,20,10)[q]; O=lambda z,s=1.: ell(30*sc(z)*s,14.5*sc(z)*s,n,(2*(z/h)*3,0),0,1.75)
    for i in range(7):
        z0,z1=Z[i],Z[i+1]
        if i%2: wall(b,O(z0,.72),z0,z1,F1,O(z1,.72),True); slab(b,O(z0),z0-.6,z0+.5,W,LW,smooth=q<2); slab(b,O(z1),z1-.4,z1+.6,W,smooth=q<2); [tree(O(z0,.86)[j][0],O(z0,.86)[j][1],z0+.5,1 if j%2 else 2,.62) for j in range(0,n,max(1,n//8))]; rail(b,O(z0,.99),z0+.5) if q==0 else None; continue
        k=(3,2,1)[q]; zz=np.linspace(z0,z1,k+1); [wall(b,O(zz[j]),zz[j],zz[j+1],F2,O(zz[j+1]),True) for j in range(k)]
        if q<2: 
            ks=np.arange(math.ceil(z0/3.9),int(z1/3.9)+1)[::1 if q==0 else 5]*3.9; [ledges(b,O(z),[z],.14,.3,DK,bottom=False) for z in ks]
            for e in(0,n//2): # the two sharp edges in white
                T_=np.linspace(z0,z1+(14 if i==6 else 0),4 if q==0 else 2); X=[A(*O(min(z,h))[e],z) for z in T_]; b.rods(X[:-1],X[1:],.9,W,8 if q==0 else 5)
            if q==0:
                for e in range(2,n,3): b.boxes([A(*((O(z0)[e]+O(z1)[e])/2*1.0),(z0+z1)/2)],[(.16,.16,z1-z0)],W2) if False else None
    crown(b,q,O(h),h,3.5,W,.6,seed=7); shop(b,q,ell(31,16,20 if q==0 else 8,p=2.),5.4,2,6,()); slab(b,ell(33,18,n,p=2.),5.2,6,W,smooth=q<2); BOOKC(('prism',ell(29,14,20),0,6)); q==0 and [door(b,A(0,s*14,.16),A(-s,0),A(0,s),4.4,3.6) for s in(1,-1)]
    for sy in(-1,1):
        bed(b,q,rr(74,18,5,3,(0,sy*37)),.16,.5)
        for i,x in enumerate(np.linspace(-31,31,8)): tree(x,sy*(37+(3 if i%2 else -3)),.6,[0,1,2,1][i%4],1.); tree(x+4,sy*37,.6,4,1.1)
        if q==0: [bench(b,x,sy*26.4,.16,pi if sy<0 else 0) for x in(-24,-12,12,24)]; [lamp(b,q,x,sy*25,.16,pi/2*sy) for x in(-30,0,30)]
def b_park(b,q):
    # a park: hills, winding paths, a pond, a round kiosk
    P=basin(b,X0,X1,Y0,Y1,m=LW); n=(40,18,8)[q]; t=np.linspace(0,1,n+1)
    for O_ in(np.stack([-40+80*t,-30+22*np.sin(t*5.2)+18*t],-1),np.stack([12*np.sin(t*6.)+4,-48+96*t],-1)):
        d=nrm(np.gradient(O_,axis=0)); s=np.stack([-d[:,1],d[:,0]],-1); X=np.stack([np.column_stack([O_+s*1.7,np.full(n+1,.19)]),np.column_stack([O_-s*1.7,np.full(n+1,.19)])],1); L=t*90; b.sheet(X,PV,np.stack([np.column_stack([L,L*0]),np.column_stack([L,L*0+3.4])],1),True)
    pool(b,q,ell(15,10,32 if q==0 else 12,(-20,22),.3),.16,.4); c=(22,-26); b.lathe([(6,.16),(6,.42)],PV,24 if q==0 else 10,(*c,0)); b.disc((*c,.42),6,WD,24 if q==0 else 10); BOOKC(('prism',ell(6,6,20,c),0,.42))
    if q<2:
        [b.rod((c[0]+math.cos(a)*5.3,c[1]+math.sin(a)*5.3,.42),(c[0]+math.cos(a)*5.3,c[1]+math.sin(a)*5.3,3.6),.12,W,8) for a in np.arange(8)*pi/4]; b.lathe([(6.6,3.4),(6.9,3.6),(4,5.0),(1,5.6),(0,6.4)],'MEGA_4fa79c_.38_.25_w',24 if q==0 else 10,(*c,0),sharp=False); b.disc((*c,3.45),6.6,WD,24 if q==0 else 10,R=Rx(pi))
        [BOOKC(('box',(c[0]+math.cos(a)*5.3,c[1]+math.sin(a)*5.3,2),(.24,.24,3.4),0)) for a in np.arange(8)*pi/4] if q==0 else None
    r=np.random.default_rng(4); 
    for i in range(26):
        x,y=r.uniform(-38,38),r.uniform(-46,46)
        if abs(y-(-30+22*math.sin((x+40)/80*5.2)+18*(x+40)/80))<4 or abs(x-12*math.sin((y+48)/96*6)-4)<4 or math.hypot((x+20)/17,(y-22)/12)<1.1 or math.hypot(x-22,y+26)<9: continue
        tree(x,y,.16,int(r.choice([0,0,1,1,2,3])),r.uniform(.85,1.35)); tree(x+r.uniform(-3,3),y+r.uniform(-3,3),.16,4,r.uniform(1,1.8))
    if q==0:
        for i in range(5,n,7): d=nrm(np.gradient(O_,axis=0))[i]; s=A(-d[1],d[0]); a=math.atan2(d[1],d[0]); bench(b,*(O_[i]+s*2.6),.16,a+pi if False else a); lamp(b,q,*(O_[i]-s*2.4),.16,a+pi/2)
def b_hexter(b,q):
    # stepped six-sided terraces with woods and blue water, picture 02
    G=basin(b,X0,X1,Y0,Y1); L=[(46,8,(0,0)),(38,15,(-3,4)),(30,22,(-6,8)),(21,29,(-9,12)),(12,36,(-12,16))]; sq=A(.90,1.06); prev=.16
    for i,(r,z,c) in enumerate(L):
        P=ngon(6,r,(0,0),0)*sq+A(*c)*.8; P=np.clip(P,(X0+.6,Y0+.6),(X1-.6,Y1-.6)); I=off(P,-2.2)
        if i==0: shop(b,q,P,5,2.2,7,(0,1,2,3,4,5)); BOOKC(('prism',off(P,-2.2),0,5),('prism',P,5,z+1))
        else: wall(b,I,prev,z-1.6,F1); q<2 and ring(b,I,P,z-1.6,W2,True)
        wall(b,P,z-1.6 if i else 5,z+.9,W); 
        J=off(P,-.5); ring(b,J,P,z+.9,W); wall(b,J[::-1],z-.2,z+.9,W) if q<2 else None; b.poly(np.column_stack([J,np.full(6,z)]),LW if i%2==0 else PV)
        if i<4:
            P2=ngon(6,L[i+1][0],(0,0),0)*sq+A(*L[i+1][2])*.8
            for k in range(6):
                m0=(J[k]+J[(k+1)%6])/2; m1=(P2[k]+P2[(k+1)%6])/2; g=np.linalg.norm(m0-m1)
                if g<5: continue
                e=nrm(J[(k+1)%6]-J[k]); w=np.linalg.norm(J[(k+1)%6]-J[k])
                if i==1 and k in(4,5,0): X=np.array([m0-e*w*.36-(m0-m1)/g*1.2,m0+e*w*.36-(m0-m1)/g*1.2,m0+e*w*.30-(m0-m1)/g*(g*.42),m0-e*w*.30-(m0-m1)/g*(g*.42)]); X=X if area(X)>0 else X[::-1]; pool(b,q,X,z,.3,W,.4)
                else:
                    for j in np.linspace(-.38,.38,5): c2=m0*.62+m1*.38+e*w*j; tree(c2[0],c2[1],z,[0,1,0,2,3][int(j*10)%5],.72+.2*math.sin(j*30)); tree(c2[0]+1.5,c2[1]+1,z,4,1.2)
        prev=z
    b.boxes([(-9.6,12.8,40)],[(9,8,8)],F1); slab(b,rect(12,11,(-9.6,12.8)),44,44.7,W)
def b_tech(b,q):
    # where the air and the water are made: tanks, coolers, a stack, pipes behind a pale wall
    G=basin(b,X0,X1,Y0,Y1,m=RF); P=cham(80,94,6); wall(b,P,.16,9,W2); wall(b,off(P,-.8)[::-1],.16,9,D); ring(b,off(P,-.8),P,9,W); BOOKC(('prism',P,0,9)); q<2 and ledges(b,P,[1.2,8.4],.3,.7,CC); b.poly(np.column_stack([off(P,-.8),np.full(8,1.)]),D)
    if q==0: fins(b,P,1.5,8,CC,8,.6,.5); [door(b,A(0,s*47,.16),A(-s,0),A(0,s),4,3.6,False) for s in(1,-1)]
    n=(28,14,8)[q]
    for x,y,r,h in((-24,-28,11,24),(-24,0,11,24),(-24,28,11,24)): b.lathe([(r,0),(r,h-3),(r*.72,h),(0,h+1)],W2,n,(x,y,0),sharp=q<2); q<2 and [b.lathe([(r+.05,z),(r+.35,z+.2),(r+.35,z+.8),(r+.05,z+1)],D,n,(x,y,0)) for z in(4,11,18)]
    for x,y in((8,-30),(28,-30)): b.lathe([(8.5,0),(6.4,16),(6.2,22),(7.4,30),(6.8,30),(5.6,22)],CC,n,(x,y,0),sharp=False)
    b.boxes([(16,6,11),(20,32,8)],[(34,26,22),(30,18,16)],H2,bev=.4 if q==0 else 0); b.rod((-4,40,0),(-4,40,74),2.4,W,n//2+4,1.8); b.boxes([(-4,40,74)],[(1,1,1)],RED)
    if q<2:
        b.boxes([(x,y,24) for x in(6,16,26) for y in(-1,12)],[(6,8,4)],D,bev=.2); b.rods([(-13,y,z) for y in(-26,0,26) for z in(3,6)],[(-1,y,z) for y in(-26,0,26) for z in(3,6)],.9,MT,10 if q==0 else 6); b.rods([(-6,-40,z) for z in(3,6,12)],[(-6,38,z) for z in(3,6,12)],[1.1,.9,.6],MT,10 if q==0 else 6); r=np.random.default_rng(9); k=40 if q==0 else 12; b.boxes(np.column_stack([r.uniform(-8,36,k),r.uniform(-18,42,k),np.full(k,3.)]),np.column_stack([r.uniform(1,5,k),r.uniform(1,4,k),np.full(k,5.)]),D,bev=.12); b.boxes([(16,-7.2,z) for z in(6,10,14,18)],[(30,.2,.5)],CYA)
KINDS=[('twins',b_twins),('hextwin',b_hextwin),('braid',b_braid),('check',b_check),('spire',b_spire),('rib',b_rib),('dome',b_dome),('sails',b_sails),('spiral',b_spiral),('terr',b_terr),('round',b_round),('glass',b_glass),('resi',b_resi),('office',b_office),('blade',b_blade),('park',b_park),('hexter',b_hexter),('tech',b_tech)]
CO=[]; BOOKC=lambda *a: CO.extend(a)
ONLY=next(([int(x) for x in a[5:].split(',')] for a in sys.argv if a.startswith('only=')),range(len(KINDS)))
BO=[]
for i in ONLY:
    nm,fn=KINDS[i]
    for q in(0,1,2):
        TREES.clear(); CO.clear(); (LAMPS.clear(),SEATS.clear()) if q==0 else None; b=Big(f'B{i:02d}_{q}',i*7+1); fn(b,q); 
        if q==0: T0=[list(t) for t in TREES]; col=[c for c in b.cols]+list(CO)+[('prism',rr(84,100,3.,3),-1.,.16)]
        else:
            b.cols=[]; lumps(b,q,[t for j,t in enumerate(T0) if q==1 or (j%2==0)])
        b.cols=[]; o=b.build(); BO.append(o)
        if q==0: OUT.append(cmesh(f'B{i:02d}',col)); BOOK[nm]={'t':T0,'l':[list(l) for l in LAMPS],'s':[list(l) for l in SEATS if l[2]<1.3]}
OUT+=BO
s=arg('shot')
if s:
    for o in OUT: o.location.x=0
    for i in ONLY:
        for o in OUT: o.hide_render=not o.name.startswith(f'B{i:02d}_0')
        render(SCR+f'/blk{i:02d}.jpg',(150,-190,95),(0,0,70),30,(640,560),24,sun=(50,0,35),sun_e=3.2,sky=(.55,.68,.80),sky_e=1.0)
else:
    json.dump(BOOK,open(os.path.join(os.path.dirname(__file__),'../../../src/helion/blocks.json'),'w'),separators=(',',':')); bake_ao([o for o in BO if o.name.endswith('_0') or o.name.endswith('_1')],32,14.); export('hel_blocks',OUT)
