"""Chorus Warden of Vespera. It keeps the doors. Higher than two people, white skirts of armour one over the other, shoulders in three lobes, two crests like the arms of a lyre and never the same length, and in its chest a row of stone pipes: when it calls, the floor answers. It sees with two dozen dim lenses that grew in a spiral."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from kerakit import *
b=Beast('choruswarden'); rg=np.random.default_rng(363)
b.bone('root',(0,0,2.1),(0,.3,2.1)); b.bone('shell',(0,-.05,1.20),(0,0,2.60),'root'); b.bone('chest',(0,0,2.60),(0,.10,3.35),'shell'); b.bone('neck',(0,.10,3.35),(0,.26,3.72),'chest'); b.bone('head',(0,.26,3.72),(0,.42,4.30),'neck')
SO=[((.76,.24,2.92),.21),((.52,-.42,1.92),.17)]
def torso(x,y,z):
    d=egg(x,y,z,(0,-.05,1.95),(.80,.74,.86),1.22); d=smin(d,ell(x,y,z,(0,-.03,1.14),(.46,.43,.22)),.20); d=smax(d,.985-z,.06); d=smin(d,egg(x,y,z,(0,.02,2.86),(.66,.52,.52),1.),.30); d=smin(d,rc(x,y,z,(0,.10,3.20),(0,.27,3.76),.30,.185),.30); ax=np.abs(x)
    for k,(cx,cy,cz,rr) in enumerate(((.62,.06,3.10,.32),(.80,.02,2.92,.27),(.90,-.03,2.70,.20))): d=smin(d,ell(ax,y,z,(cx,cy,cz),(rr,rr*1.05,rr*.86)),.07)
    for c,r in SO: q=np.sqrt((ax-c[0])**2+(y-c[1])**2+(z-c[2])**2); d=smin(d,np.maximum(q-r*1.45,d-.07),.06); d=smax(d,-(q-r),.03)
    d=smax(d,-ell(x,y,z,(0,.62,2.98),(.40,.20,.50)),.05); return d+.020*noise(x,y,z,1.8,3)+.007*noise(x,y,z,5.,5) # a hollow in the chest for the pipes
fw_=lambda v:(lambda n,c:{'neck':n,'chest':(1-n)*c,'shell':(1-n)*(1-c)})(ss(3.25,3.60,v[:,2]),ss(2.35,2.85,v[:,2]))
sk=b.sculpt('shell',torso,(-1.20,-.95,.92),(1.20,.90,3.80),.0330,17000,False,w=fw_,dens=.80)
HC=(.0,.36,3.98); hd0=lambda x,y,z:smin(egg(x,y,z,HC,(.335,.355,.36),1.05,-.22),egg(x,y,z,(0,.28,3.70),(.20,.20,.18),1.),.12)
def hd1(x,y,z): d=hd0(x,y,z); d=smin(d,ell(x,y,z,(0,.12,4.20),(.26,.22,.16)),.12); return d+.010*noise(x,y,z,3.6,7)+.004*noise(x,y,z,11.,9)
LN=[]
for i in range(25): # a sunflower's arithmetic, off the middle
    a=i*2.39996+.7; r=.042*math.sqrt(i+.4)*(1+.012*i); u,v=.035+r*math.cos(a),r*math.sin(a)*1.12-.01; p=on(hd1,(u,.36+.36,3.99+v),off=-.004); LN.append((p,(.024 if i%5==0 else .0155)*(1-.006*i)+.004*(i==0)*3))
hd=pits(hd1,[(p,r*1.18,0) for p,r in LN],.010); b.sculpt('head',hd,(-.46,-.16,3.52),(.46,.82,4.46),.0150,13000,False,w='head',dens=1.1)
for p,r in LN: n=normals(hd1,np.array([p]))[0]; b.ball('eye',p-n*r*.34,r*1.02,12,8,'head',2.0,ax=n)
# crests: two broken fans of stone that run from the brow over the back of the head, leaning outward, the left one lower and with a piece missing
for s,m,H in(('R',1,.78),('L',-1,.60)):
    b.bone(f'crest_{s}',(m*.12,.12,4.24),(m*.34,-.30,4.24+H),'head'); n=30; rb=np.linspace(0,1,n); 
    foot_=path([(m*.10,.60,4.17),(m*.155,.36,4.31),(m*.175,.08,4.30),(m*.165,-.10,4.12),(m*.13,-.13,3.88)],n); an=np.radians(np.linspace(62,218,n)); ln=H*(.34+.66*np.sin(np.clip(rb*1.10+.10,0,1)*pi)**.8)*(1+.10*np.sin(rb*41)+.07*np.sin(rb*17+m)); ln=ln*(1-.42*np.exp(-((rb-(.40 if m<0 else .74))/.045)**2)); D=np.stack([m*(.26+.16*np.sin(rb*pi)),np.cos(an),np.sin(an)],1); D=unit(D); v=np.linspace(0,1,13)[None]; sd=unit(np.cross(D,np.gradient(foot_,axis=0))); teeth=(np.arange(n)%3==0)*1.; ln=ln*(1+.13*teeth-.05)
    P=foot_[:,None]-D[:,None]*.05+D[:,None]*(ln[:,None]*v)[...,None]+sd[:,None]*(.07*np.sin(v*pi)*m+.022*np.cos(rb*n*pi*.66)[:,None]*(1-.5*v))[...,None]; P[:,:,1]-=.16*v**2*H; b.sheet('crest',P,(.070*(1-.80*v**.8)*(1+.35*np.cos(rb*n*pi*.66)[:,None]))*np.ones((n,13)),f'crest_{s}',1.,np.stack(np.broadcast_arrays(rb[:,None],v),-1))
# skirts of armour
for k,(z0,n,L,rs,lf) in enumerate(((1.42,10,.42,.07,.015),(1.78,11,.46,.09,.03),(2.16,11,.48,.10,.045),(2.52,10,.44,.09,.055))): around(b,'plate',torso,z0,n,L,'shell' if k<3 else fw_,seed=40+k,off=.5*(k%2),lift=lf,rise=rs,keel=.030,th=.040,rag=.035,point=2.3,over=1.45,rows=11,cols=11,c=(0,-.03),skip=(0,) if k==3 else ())
for s,m in(('R',1),('L',-1)): # three lobes on each shoulder carry a shield of their own
    for k,(c,r,L) in enumerate((((.62,.06,3.10),.34,.36),((.83,.02,2.94),.29,.32),((.94,-.03,2.71),.215,.27))):
        cc=np.array(c)*[m,1,1]; f_=lambda x,y,z,cc=cc,r=r:np.sqrt((x-cc[0])**2+(y-cc[1])**2+((z-cc[2])/.9)**2)-r
        for j in range(5): scale_(b,'plate',f_,(m*pi/2)+(j-2)*.62*(1+.05*rg.normal()),cc[2]+r*.72-.02*abs(j-2),.42,L*(1-.08*abs(j-2)),fw_,.008,.035,.030,seed=70+k*7+j+(m>0)*50,c=(cc[0],cc[1]),rows=9,cols=9,point=2.2,rag=.04)
# the pipes: nine tubes, longest in the middle, open above
for i in range(9):
    u=(i-4)/4; L=.78-.36*abs(u)**1.4+.05*math.sin(i*2.3); r=.040-.010*abs(u); x=u*.300; y=.440+.085*(1-u*u); z0=2.62-.05*math.cos(u*2); t=np.linspace(0,1,16); Q=np.stack([x+.012*np.sin(t*4+i),y+.045*np.sin(t*pi)+.0*t,z0+L*t],1); a=np.linspace(0,2*pi,13); 
    prof=[(r*.7,0),(r*1.02,.04),(r*.92,.10),(r*.95,.60),(r*.92,.90),(r*1.16,.95),(r*1.18,.985),(r*1.05,1.0),(r*.80,.985),(r*.66,.90),(r*.55,.72)]; P=np.stack([np.stack([np.interp(q,t,Q[:,0])+np.cos(a)*R_,np.interp(q,t,Q[:,1])+np.sin(a)*R_,np.full(13,np.interp(q,t,Q[:,2]))],-1) for R_,q in prof]); b.sheet('pipe',P,.002,'chest',1.3,np.stack(np.broadcast_arrays(np.linspace(0,1,len(prof))[:,None],a[None]/(2*pi)),-1))
    b.ball('core',(np.interp(.72,t,Q[:,0]),np.interp(.72,t,Q[:,1]),np.interp(.72,t,Q[:,2])),r*.6,8,5,'chest',.6)
for s,m in(('R',1),('L',-1)):
    j=.06*rg.normal(size=3); K=[np.array(k)*[m,1,1] for k in[(.72,.22,2.92),(1.50,.55,2.62),(1.62,1.12,1.42),(1.30,1.36,.34)]]; K[1]=K[1]+j; Q,R=cords(b,'cord',f'legf_{s}',K,(.190,.110),'chest',5,1.3,56,8,1.,seed=81+m,cuff=((.12,.34,1.45),(.40,.62,1.40),(.68,.90,1.42)))
    c=K[3]+np.array([0,.05,-.13]) # a fist like a mallet
    def fist(x,y,z,c=c): d=rbt(x,y,z,tuple(c),(.215,.235,.185),.10,rz=.2*m); d=d+.030*noise(x,y,z,5.,13)+.012*noise(x,y,z,13.,14); return smax(smax(d,-(np.abs(x-c[0]-.07)-.016+.2*np.maximum(0,c[1]+.02-y)),.03),-(np.abs(x-c[0]+.09)-.014+.2*np.maximum(0,c[1]+.02-y)),.03)
    b.sculpt('fist',fist,tuple(c-[.36,.38,.30]),tuple(c+[.36,.38,.32]),.0200,3400,False,w=f'legf_{s}_02',dens=1.)
    K=[np.array(k)*[m,1,1] for k in[(.50,-.38,1.92),(1.06,-.80,2.08),(1.22,-1.14,1.02),(1.10,-1.20,.075)]]; Q,R=cords(b,'cord',f'legh_{s}',K,(.155,.070),'shell',4,1.4,50,8,1.,seed=91+m,cuff=((.14,.36,1.5),(.46,.70,1.45))); foot(b,K[3]*[1,1,0],K[3]-K[0],f'legh_{s}_02',3,.36,.055)
    b.ball('sock',np.array([m*.72,.22,2.92]),.20,14,9,'chest',.7); b.ball('sock',np.array([m*.50,-.38,1.92]),.165,14,9,'shell',.7)
fw=follow(b,sk); p,n=onskin(sk,170,rg,lambda c,n:((c[:,2]>3.42)*(c[:,2]<3.66))*1.)
for q,m in zip(p,n): d=unit(m+np.array([0,.1,-.5])+rg.normal(size=3)*.2); b.spike('hair',q-m*.004,q+d*(.10+.20*rg.uniform()),.0055,(0,0,-.03),4,4,w=fw,power=.6,dens=.5)
def paint(T):
    P=T.p; x,y,z=P.T; an=np.arctan2(x,y); one=(len(z),3); rust=lambda c,seed,k=1.:lay(lay(c,'7e2a1c',ss(.18,.42,fbm(P,1.9,seed)+.30*fbm(P,7,seed+1))*.75*k),'a8482a',ss(.35,.60,fbm(P,1.9,seed)+.35*fbm(P,16,seed+2))*.5*k)
    A=list(shell(T,363,.72,[bandk(T,3.42,.06,(.20,-.25),3,.20,.6)],[np.abs(z-2.30-.12*np.sin(an*2+1))+9*(np.abs(an)<.5)],.35,.55,(1.,4.4))); A[0]=rust(A[0],51,.6)
    B=list(shell(T,366,.95,[ss(.90,.985,T.t+.05*fbm(P,8,3))*.8*(noise(np.sin(an)*2,np.cos(an)*2,z*1.1,1.7,8)>.05)],[],.22,.75,(1.,3.6),rings=T.t*.5)); B[0]=rust(B[0],55); B[0]=lay(B[0],'54382e',ss(.10,.0,T.t)*.7); A=put5(T,'plate',A,B)
    H=list(shell(T,369,1.05,[bandk(T,3.70,.05,(.5,.1),31,.10,.8)],[],.30,.25,(3.0,4.5))); H[0]=rust(H[0],59,.5); A=put5(T,'head',A,H)
    C=list(shell(T,372,1.1,[],[],.10,.2,(4.,6.),rings=T.t*1.6)); rb_=.5+.5*np.cos(T.s*29*pi*.66); C[0]=lay(C[0],'6a5142',(1-rb_)**2*.55); C[0]=lay(C[0],'7a1c16',ss(.45,1.,T.t+.16*fbm(P,7,5))*.85); C[0]=lay(C[0],'2c1210',ss(.90,1.02,T.t+.05*fbm(P,15,6))*.7); C[1]=C[1]+.006*rb_; A=put5(T,'crest',A,C); A=put5(T,'cuff',A,shell(T,375,1.2,[],[],.18,.5,(0,3.4),rings=T.t*.6))
    A=put5(T,'cord sock',A,cordpaint(T,364,.6)); A=put5(T,'knot',A,cordpaint(T,365,.7)); F_=list(shell(T,377,1.0,[],[],.45,1.,(0,.7))); F_[0]=lay(F_[0],'3b211c',ss(.42,.05,z)*.75); A=put5(T,'fist toe',A,F_)
    t=T.s; q=mix(np.broadcast_to(hx('bba98c'),one),hx('8a5b44'),ss(.35,.0,t)); q=lay(q,'efe3c8',ss(.55,.72,t)*.6); q=lay(q,'1a0705',ss(.80,.90,t)); A=put5(T,'pipe',A,[q,.0025*np.sin(z*160)*(t<.5)+.002*fbm(P,20,3),.45+0*t,.30*ss(.86,1.,t),.1+0*t]); m=T.is_('core'); A[0][m]=hx('ff6a1c'); A[1][m]=0; A[2][m]=.4; A[3][m]=.85; A[4][m]=.6
    m=T.is_('hair'); A[0][m]=mix(np.broadcast_to(hx('24100f'),one),hx('8d5a3a'),T.s)[m]; A[1][m]=0; A[3][m]=0; A=lens(T,A,col='d9791c'); m=T.is_('eye'); A[3][m]*=.55; return A
if __name__=='__main__': run(b,paint,[((4.9,7.6,3.0),(0,.1,2.45),31),((1.1,3.1,4.05),(0,.3,3.75),40),((-7.6,2.0,2.4),(0,0,2.45),31),((1.6,3.4,2.5),(.2,.3,2.75),38)],size=2048,ao=.7,angle=60,light=dict(sky=(.35,.10,.07),sky_e=.9,sun=(-.45,.55,.7),sun_e=4.5,name='kr'))
