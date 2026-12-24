"""Winder, 8 m tall here and shown at 48: comes to wind the clock. A long black coat of skin over a body that walks on its knuckles; the face is a clock key: two brass-coloured rings of bone, in each an eye hung on threads like a wheel, and between them a square barrel. The barrel is the mouth. It opens along its four edges."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('winder'); A=lambda *p:np.array(p,float); D=unit(A(0,.90,-.44)); U=unit(A(0,.44,.90)); X=A(1,0,0); H=A(0,1.98,6.62); L0=1.42
rg=np.random.default_rng(48)
# the body: hips, a bent back, shoulders, a neck that comes forward out of the collar
SP=[A(0,-.42,4.10),A(0,-.62,4.75),A(0,-.55,5.45),A(0,-.10,6.05),A(0,.45,6.38),A(0,1.10,6.62),A(0,1.80,6.62)]; RS=[.42,.40,.52,.60,.42,.24,.22]
def loc(x,y,z): q=np.stack([x-H[0],y-H[1],z-H[2]],-1); return q@X,q@D,q@U
def full(x,y,z):
    a=np.abs(x); d=np.full(x.shape,9.,F)
    for i in range(6): d=smin(d,rc(x*(.86 if i<4 else 1.),y,z,SP[i],SP[i+1],RS[i],RS[i+1]),.16)
    d=smin(d,rc(a,y,z,(.18,-.18,5.95),(.82,.18,5.98),.30,.24),.18); d=smin(d,rc(a,y,z,(.12,-.42,4.2),(.36,-.36,4.12),.30,.25),.15)
    d=smin(d,ell(a,y,z,(.40,-.60,5.72),(.26,.12,.44)),.08) # shoulder blades
    for k in range(9): # ribs under the skin, and the knobs of the back
        zz=5.95-.17*k; d=d+.022*np.exp(-((z-zz-.10*a+.16*(y+.3))/.035)**2)*ss(.12,.3,a)*ss(-.9,-.1,y); 
    for k in range(15): q=k/14*5.2; i=min(int(q),5); p=SP[i]+(SP[i+1]-SP[i])*(q-i); r=RS[i]+(RS[i+1]-RS[i])*(q-i); n_=unit(np.cross(SP[i+1]-SP[i],X)); n_=n_ if n_[1]*(-1)+n_[2]*.6>0 else -n_; c=p+n_*r*.98; d=smin(d,ell(x,y,z,c,(.055,.085,.085)),.05)
    for k in range(7): c=SP[4]+(SP[6]-SP[4])*(k/6.); d=d+.012*np.exp(-(((y-c[1])*.96+(z-c[2])*.1)/.030)**2)*(np.sqrt(x*x+(z-c[2])**2)<.6) # throat rings
    return d
b.bone('root',(0,-.42,4.10),(0,-.5,4.6)); b.chain('up',SP[1:5],'root'); b.chain('neck',[SP[4],SP[5],SP[6]],'up_02'); b.bone('head',H-D*.05,H+D*.5,'neck_01')
W0=env(b,{'root':.5,'up':.5,'neck':.35,'head':.25},6.)
b.sculpt('skin',lambda x,y,z:full(x,y,z)+.018*noise(x,y,z,2.6,3)+.008*np.abs(noise(x,y,z,8.,4)),(-1.25,-1.4,3.5),(1.25,2.15,7.15),.034,26000,True,w=W0)
# the face: the bow of the key
def bow(x,y,z):
    u,n,v=loc(x,y,z); a=np.abs(u); v=v-.10; n=n+.16*a*a*.8+.02; rr=np.sqrt((a-.66)**2+(v/1.04)**2); ring=np.abs(rr-.47)-.135; tip=smin(ring,np.sqrt((a/1.0)**2+(v/.9)**2)-.30,.10); tip=smin(tip,smax(np.abs(v)-.10-.05*np.cos(a*3),a-.5,.05),.08)
    ear=np.sqrt((a-.66)**2+((v-.62)/1.)**2)-.13; tip=smin(tip,ear,.06); lob=np.sqrt((a-1.27)**2+(v+.05)**2)-.10; tip=smin(tip,lob,.06)
    th=.075+.030*np.exp(-((rr-.47)/.05)**2)-.026*np.exp(-((rr-.555)/.018)**2)-.022*np.exp(-((rr-.385)/.016)**2)
    for k in range(16): an=k/16*2*pi; th=th+.020*np.exp(-(((a-.66)-.47*math.cos(an))**2+(v-.47*math.sin(an))**2)/.0011)
    scr=.012*np.exp(-((np.sin(a*9+np.sin(v*11)*1.2)*np.cos(v*8))/.18)**2)*(rr>.62); return smax(tip*.9,np.abs(n)-th-scr,.035)
b.sculpt('brass',bow,(-1.5,1.35,5.9),(1.5,2.35,7.6),.024,24000,True,w='head',dens=1.15)
n0=len(b.parts)
# an eye in each ring, hung on threads: it turns like a wheel, one tooth at a time
C=H+X*.66+U*.10-D*(.16*.44*.8+.02); b.bone('eye_R',C,C+D*.25,'head'); b.ball('eye',C+D*.03,.135,26,16,'eye_R',ax=tuple(D),dens=1.6)
for k in range(12):
    an=k/12*2*pi+.13; q=X*math.cos(an)+U*math.sin(an); q2=X*math.cos(an+.22)+U*math.sin(an+.22); pts=[C+q*.115,C+q*.20+D*.02,C+q2*.30-D*.01,C+q2*.37]; t=np.linspace(0,1,12); b.tube('thread',path(pts,12),.016*(1-.5*np.sin(t*pi)),6,'eye_R',.8)
b.tube('thread',[C+(X*math.cos(a_)+U*math.sin(a_))*.235 for a_ in np.linspace(0,2*pi,40)],.013,6,'eye_R',.8)
# the barrel: four long corners that come apart
def corner(k,j):
    a0=pi/4+k*pi/2; nm=f'jaw{j}_R'; B=H+D*.10; b.bone(nm,B+(X*math.cos(a0)+U*math.sin(a0))*.24,B+D*L0+(X*math.cos(a0)+U*math.sin(a0))*.2,'head')
    sq=lambda an:1/np.maximum(np.abs(np.cos(an)),np.abs(np.sin(an)))**.92; rows,cols=34,17; v=np.linspace(0,1,rows)[:,None]; u=np.linspace(-1,1,cols)[None]; an=a0+u*(pi/4-.012); r=(.265-.035*v+.030*np.exp(-((v-.03)/.04)**2)+.028*np.exp(-((v-.95)/.035)**2)+.016*np.exp(-((v-.80)/.02)**2)+.016*np.exp(-((v-.14)/.02)**2))*sq(an); P=B+D*(v*L0+.03*np.abs(u)**3*(v>.9))[...,None]+X*(r*np.cos(an))[...,None]+U*(r*np.sin(an))[...,None]; b.sheet('brass',P,.055*(1-.35*v)*np.ones_like(u),nm,1.1,np.stack(np.broadcast_arrays(np.abs(u),v),-1))
    for s in(-1,1): # teeth along both edges, meshing like a rack
        for i in range(17):
            q=.10+.052*i; an_=a0+s*(pi/4-.03); r_=(.235-.035*q)*sq(an_); p=B+D*q*L0+(X*math.cos(an_)+U*math.sin(an_))*r_; i_=-(X*math.cos(an_)+U*math.sin(an_)); side=(-X*math.sin(an_)+U*math.cos(an_))*s; l=.12*(1.1-.4*q)*(1+.25*math.sin(i*2.1+k)); b.spike('tooth',p,p+i_*l*.75+side*.03-D*l*.35,.021,D*.01,6,5,nm,.8,.7)
    for i in range(9): q=.16+.09*i; p=B+D*q*L0+(X*math.cos(a0)+U*math.sin(a0))*(.27-.035*q); i_=-(X*math.cos(a0)+U*math.sin(a0)); b.spike('tooth',p,p+i_*.15-D*.06,.024,k=6,n=4,w=nm,power=.8,dens=.7)
corner(0,0); corner(3,1)
# arms it walks on, and hands
AR=[A(.80,.18,5.98),A(1.30,-.10,4.02),A(1.22,.95,1.92),A(1.24,1.22,.40),A(1.24,1.50,.07)]; seglimb(b,'limb','leg0_R',AR,[.205,.150,.115,.095,.080],'up_02',k=18,cuff=.26,neck=.66,seed=3,bow=-.045)
LG=[A(.36,-.38,4.10),A(.66,.28,2.42),A(.60,-.72,.92),A(.62,-.62,.24),A(.62,-.38,.06)]; seglimb(b,'limb','leg1_R',LG,[.235,.165,.115,.095,.080],'root',k=18,cuff=.26,neck=.66,seed=5,bow=.05)
for i in range(5): # a watchmaker's fingers
    a=-.62+.31*i; o=A(math.sin(a),math.cos(a),0); c=AR[-1]+A(.05*math.sin(a),-.04,.03); L=1.02*(1-.16*abs(i-1.7)); K=[c,c+o*L*.30+A(0,0,.20),c+o*L*.62+A(0,0,.15),c+o*L*.90+A(0,0,-.05)]; nm=f'fg{i}_R'; b.chain(nm,K,'leg0_R_03'); Q=path(K,34); t=np.linspace(0,1,34); b.tube('hand',Q,.058*(1-.45*t)+.018*np.exp(-((t-.33)/.05)**2)+.015*np.exp(-((t-.68)/.05)**2),10,b.along(nm),1.1); e=Q[-1]; b.spike('tooth',e-o*.02,e+o*.20+A(0,0,-.03),.030,(0,0,.03),7,5,f'{nm}_02',.8,.9,flat=.55,up=(0,0,1))
toes(b,'limb','tooth',LG[-1]+A(0,-.02,.02),(0.1,1,0),4,.42,.062,'leg1_R_03',.55,drop=.05,cl=.35,arch=.22)
for i in range(16): # hairs on the shoulder and arm
    q=.05+.05*i; p=AR[0]+(AR[1]-AR[0])*q+A(.12,-.12,0); b.spike('tooth',p,p+A(.06,-.10,-.16)*(1+.3*math.sin(i*3)),.012,k=4,n=3,w='leg0_R_00',dens=.4)
mirror_bones(b); b.mirror(n0)
# down the throat: a square red pit with ridges
rows,cols=16,24; v=np.linspace(0,1,rows)[:,None]; an=np.linspace(0,2*pi,cols)[None]; sq=1/np.maximum(np.abs(np.cos(an)),np.abs(np.sin(an)))**.8; r=(.20*(1-.75*v**2)+.012*np.sin(v*40))*sq; P=H+D*(.34-.62*v)[...,None]+X*(r*np.cos(an))[...,None]+U*(r*np.sin(an))[...,None]; b.sheet('gum',P,.02*np.ones_like(r),'head',.8)
# the coat: skin that has been let out at the seams; a collar, two long tails, and cuffs
drape(b,'coat','coat','up_02',6.42,1.55,.50,1.28,10,6,17,.24,4.1,.030,44,177,cy=-.28,sq=(1.12,.92),fall=.62,gap=pi/2*.55,rot=-pi/2+pi,hem=.34)
v=np.linspace(0,1,14)[:,None]; u=np.linspace(-1,1,71)[None]; an=-pi/2+u*pi*.80; r=.46+.30*v**1.3+.03*np.sin(u*23)*v; P=np.stack(np.broadcast_arrays(r*np.cos(an)*1.05,-.02+.20*np.abs(u)**2+r*np.sin(an)*.95+.35*np.abs(u)**4*v,6.12+.52*np.sin(v*1.9)-.10*v*v+.16*(1-np.abs(u))*v+.03*np.sin(u*31)*v**3),-1); b.sheet('coat',P,.05*(1-.5*v)*np.ones_like(u),'up_02',.9,np.stack(np.broadcast_arrays(.5+u*.5,.2+.5*v),-1))
# at the hip a ring, and on it the keys to every other house
K0=A(.62,.05,4.05); a_=np.linspace(0,2*pi,30); b.bone('ring',K0,K0+A(0,0,-.35),'root'); b.tube('brass',np.stack([K0[0]+0*a_+.04*np.sin(a_*2),K0[1]+.26*np.sin(a_),K0[2]-.22-.26*np.cos(a_)],1),.020,7,'ring',.7)
for i in range(7):
    g=-.9+.30*i; p=K0+A(.05*(i%2),.26*math.sin(g),-.22-.26*math.cos(g)); nm=f'key{i}'; L=.62+.14*(i%3); q=p+A(.03*math.cos(i*2),.18*math.sin(g),-L); b.chain(nm,[p,q],'ring'); o=unit(q-p); s_=unit(np.cross(o,X)); b.tube('brass',np.stack([p+s_*.075*math.sin(t)+o*(.075-.075*math.cos(t)) for t in a_]),.017,6,nm+'_00',.7); b.tube('brass',path([p+o*.15,p+o*L*.6,q],10),.020,7,nm+'_00',.7)
    for j in range(2+i%2): e=q-o*(.03+.085*j); b.tube('brass',np.stack([e,e+s_*(.10+.03*((i+j)%2))]),.022,5,nm+'_00',.5,flat=.010)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.8,3); med=fbm(P,3.2,5); fine=fbm(P,13,7,4); mic=fbm(P,38,9,2); up=ss(.1,.8,T.n[:,2])
    c,h,ro=skinpaint(T,'2a2422','100d0d','574a40',2.0,11,1.2,1.); c=lay(c,'8f7a62',up*ss(-.1,.5,fine+med)*.55); c=lay(c,'5a3a34',ss(5.2,6.6,P[:,2])*ss(.2,.8,P[:,1])*.45); tr=.10*np.ones(len(h),F)
    lm=T.is_('limb'); fold=ridged(P*A(1,1,.30).astype(F)+med[:,None]*.05,7,51,5); el=np.exp(-((s-.98)/.10)**2)+np.exp(-((s-.02)/.10)**2); h=np.where(lm,.016*fold+.010*el*np.abs(np.sin(s*70))+.0022*fine,h); lc=lay(c,'0c0908',ss(.55,.20,fold)*.8); lc=lay(lc,'6e5a4c',ss(.70,.95,fold)*.55); lc=lay(lc,'8a5a4c',el*.35); lc=lay(lc,'8f7a62',up*.35+ss(.2,.7,fbm(P,1.6,57))*.25); c=np.where(lm[:,None],lc,c); ro=np.where(lm,.40+.25*(1-fold),ro)
    q=T.is_('brass'); wr=ridged(P,6,21,4); pol=ss(-.1,.45,med+.5*fine); bc=mix(np.broadcast_to(hx('6a4f26'),c.shape),hx('c79a4e'),pol); bc=lay(bc,'e9cf8e',ss(.68,.95,wr)*.55); pit=ss(.30,.10,cell(P,17,13)[0]); bc=lay(bc,'2a1f14',pit*.75); bc=lay(bc,'5f8f7a',ss(.05,.5,fbm(P,2.6,31)+.35*fine-.25*up)*.55); bc=lay(bc,'1f1812',ss(.30,.08,wr)*.55); c[q]=bc[q]; h=np.where(q,.0060*wr-.006*pit+.0025*fine+.0008*mic,h); ro=np.where(q,.24+.30*ss(.05,.5,fbm(P,2.6,31))+.1*pit,ro)
    k=T.is_('coat'); f=np.abs(((s*160+.8*med)%1)-.5)*2; cc=mix(np.broadcast_to(hx('17100f'),c.shape),hx('3b2826'),np.clip(.45+.8*med+.3*fine,0,1)); cc=lay(cc,'6b5148',ss(.7,1.,f)*.18); cc=lay(cc,'9a8468',up*ss(.75,.2,t)*ss(-.2,.4,fine+med)*.6); cc=lay(cc,'7c2f2a',ss(.90,1.,t)*.35); moth=ss(.13,.05,cell(P,2.4,41)[0])*ss(.4,.9,t); cc=lay(cc,'070505',moth); cc=lay(cc,'5b4538',ss(.25,.6,fbm(P*A(1,1,.25).astype(F),3,27))*.35); c[k]=cc[k]; h=np.where(k,.0035*f+.006*ridged(P*A(1,1,.3).astype(F),5,29,4)+.0012*fine,h); ro=np.where(k,.62-.12*f,ro); tr=np.where(k,.22,tr)
    g=T.is_('hand'); gc=mix(np.broadcast_to(hx('8a7868'),c.shape),hx('c9b8a0'),np.clip(.5+med+.3*fine,0,1)); gc=lay(gc,'3a2a26',ss(.55,.15,ridged(P*A(1,1,1).astype(F),11,33,4))*.6); gc=lay(gc,'4a3a34',ss(.25,.0,s)*.7); c[g]=gc[g]; h=np.where(g,.0030*ridged(P,13,33,4),h); ro=np.where(g,.42,ro); tr=np.where(g,.3,tr)
    e=T.is_('tooth'); ec=mix(np.broadcast_to(hx('4a3a22'),c.shape),hx('e0cfa4'),ss(.05,.6,s)); ec=lay(ec,'2a1c14',ss(.88,1.,s)*.4); c[e]=ec[e]; ro=np.where(e,.22,ro); r=T.is_('gum'); c[r]=mix(np.broadcast_to(hx('5a1512'),c.shape),hx('200606'),ss(.1,.9,t))[r]; ro=np.where(r,.12,ro); m=T.is_('thread'); c[m]=mix(np.broadcast_to(hx('7a2a20'),c.shape),hx('c98a5a'),np.clip(.5+med,0,1))[m]; ro=np.where(m,.2,ro); tr=np.where(m,.6,tr)
    em=0*h; c,h,ro=eyepaint(T,c,h,ro,'eye','e8c25a',.10,False,'3a1f10'); ey=T.is_('eye'); em=np.where(ey,ss(.40,.30,T.s)*ss(.08,.14,T.s)*.9,em); return c,h,ro,em,tr
run(b,paint,[((8.5,14.5,3.2),(0,.4,3.7),40),((1.7,6.2,5.6),(0,2.1,6.4),44),((-7.5,-10,5.),(0,0,3.9),42),((3.2,5.0,1.4),(1.0,1.2,1.3),40)],ao=1.0,light=dict(sky=(.13,.09,.07),sky_e=1.3))
