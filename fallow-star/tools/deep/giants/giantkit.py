"""What the giants of Tarn have in common: hands, wood, cloth and old skin, made to be seen from very near."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
A=lambda *p:np.array(p,float)
def rot(ax,a): ax=unit(A(*ax)); c,s=math.cos(a),math.sin(a); x,y,z=ax; return np.array([[c+x*x*(1-c),x*y*(1-c)-z*s,x*z*(1-c)+y*s],[y*x*(1-c)+z*s,c+y*y*(1-c),y*z*(1-c)-x*s],[z*x*(1-c)-y*s,z*y*(1-c)+x*s,c+z*z*(1-c)]])
def turn_to(d,pal):
    """a frame for a hand: fingers along d, palm facing pal"""
    z=-unit(A(*d)); y=-unit(A(*pal)-z*A(*pal).dot(z)); x=np.cross(y,z); return np.stack([x,y,z],1)
FING=[((.135,-.47),(.05,-1),(.235,.15,.105),.056),((.035,-.49),(.01,-1),(.265,.17,.115),.058),((-.065,-.47),(-.03,-1),(.24,.16,.11),.054),((-.150,-.42),(-.09,-1),(.185,.12,.095),.047)]
def hand(b,name,R,t,s,parent,curl=(.25,.35,.3),part='skin',nail='nail',tris=22000,h=.0125,fat=1.,knob=1.,spread=1.,long=1.,claw=0.,dens=1.2,wrist=.115,thumb=1.):
    """a right hand (mirror it for a left one): wrist at t, turned by R, s long. Fingers hang down -z, the palm looks towards -y, the thumb is at +x. Chains NAMEf0..3 and NAMEth"""
    J=[]
    for i,((x,z),d,L,r) in enumerate(FING):
        p=A(x,0,z); D=unit(A(d[0]*spread,0,d[1])); K=[p]; a=0
        for j,l in enumerate(L): a+=curl[j]*(1+.08*i); Dc=D*math.cos(a)+A(0,-1,0)*math.sin(a); p=p+Dc*l*long; K.append(p)
        J.append((K,r*fat))
    T=[A(.085,-.03,-.10),A(.215*thumb,-.10,-.27),A(.275*thumb,-.165,-.42*long),A(.295*thumb,-.21,-.55*long)]
    def f(x,y,z):
        d=rc(x,y,z,(0,0,.10),(0,0,-.05),wrist*fat,wrist*fat*.98)
        for i,(K,r) in enumerate(J):
            w=(.075,.012,-.10) if i==0 else (.03,.018,-.08) if i==1 else (-.02,.016,-.08) if i==2 else (-.07,.008,-.10); d=smin(d,rc(x,y,z,w,tuple(K[0]),.075*fat,.066*fat),.07)
        d=smin(d,ell(x,y,z,(.085,-.055,-.20),(.085*fat,.075*fat,.15)),.06); d=smin(d,ell(x,y,z,(-.095,-.045,-.22),(.06*fat,.062*fat,.17)),.06); d=smax(d,-ell(x,y,z,(.005,-.175,-.27),(.10,.10,.17)),.07)
        for K,r in J:
            g=rc(x,y,z,tuple(K[0]),tuple(K[1]),r*1.04,r*.93)
            for j in(1,2): g=smin(g,rc(x,y,z,tuple(K[j]),tuple(K[j+1]),r*(.95-.10*(j-1)),r*(.86-.12*(j-1))),.012)
            for j in(0,1,2): g=smin(g,ell(x,y,z,tuple(K[j]+A(0,.014*knob,0)),(r*(1.03+.05*knob),r*(1.0+.10*knob),r*1.1)),.03)
            d=smin(d,g,.032)
        g=rc(x,y,z,tuple(T[0]),tuple(T[1]),.082*fat,.066*fat)
        for j in(1,2): g=smin(g,rc(x,y,z,tuple(T[j]),tuple(T[j+1]),(.064-.006*(j-1))*fat,(.057-.010*(j-1))*fat),.015)
        return smin(d,g,.05)
    al=np.concatenate([np.array(K) for K,_ in J]+[np.array(T)]); lo=al.min(0)-.10*fat; hi=al.max(0)+.10*fat; hi[2]=.13+wrist*fat; lo[0]-=.03; hi[1]=max(hi[1],.13*fat); lo[1]=min(lo[1],-.17*fat); n0=len(b.parts); b.sculpt(part,lambda x,y,z:f(x,y,z)+.0035*noise(x,y,z,9.,3),tuple(lo),tuple(hi),h,tris,False,w=None,dens=dens,st=lambda v:np.stack([np.clip(-v[:,2]/1.05,0,1),np.clip((v[:,1]+.15)/.3,0,1)],-1))
    for K,r in J+[(T,.050*fat)]: # nails
        e=K[-1]; d=unit(K[-1]-K[-2]); bk=A(0,1,0) if K is not T else A(.55,.75,0)
        for q in range(0 if K is not T else 2,3): dq=unit(K[q+1]-K[q]); bk=unit(bk-dq*dq.dot(bk)) # the back of the finger, carried round however far it is curled
        sd=np.cross(d,bk); u=np.linspace(-1,1,9)[None]; v=np.linspace(0,1,9)[:,None]; L_=r*(1.38+3.4*claw); P=e+d*(v*L_-r*.62)[...,None]+sd*(u*r*.66*(1-.55*claw*v))[...,None]+bk*(r*(.86-.24*u*u-.42*(1-claw)*v**2.4-.9*claw*v**2))[...,None]; b.sheet(nail,P,r*.10,None,1.6,np.stack(np.broadcast_arrays(np.abs(u),v),-1))
    hb=b.bone(name,t+R@A(0,0,.10)*s,t+R@A(0,0,-.40)*s,parent); rad={name:.13*s}
    for i,(K,r) in enumerate(J): b.chain(f'{name}f{i}',[tuple(t+R@k*s) for k in K],name); rad[f'{name}f{i}']=.05*s
    b.chain(f'{name}th',[tuple(t+R@k*s) for k in T],name); rad[f'{name}th']=.06*s; w=env(b,rad,7.)
    b.__dict__.setdefault('tips',{})[name]=[t+R@K[-1]*s for K,_ in J]+[t+R@T[-1]*s]
    for p in b.parts[n0:]: p['v']=(p['v']*s)@R.T+t; p['n']=p['n']@R.T; p['w']=w
    return w
def oldskin(T,base='c9a48c',f=1.,seed=0,vein=1.,red=1.,wr=1.,liver=1.):
    """the skin of somebody who has worked with her hands: creases, veins under it, spots on it, pores. s: 0 at the wrist or hip .. 1 at the tips"""
    P=T.p*f; big=fbm(P,.8,seed+1); med=fbm(P,3.,seed+3); fine=fbm(P,14.,seed+5,4); c1=ridged(P+med[:,None]*.06,4.2,seed+7,4); c2=ridged(P*A(1,1,2.2).astype(F),11.,seed+9,3); v=ridged(P*A(1.2,1.2,.45).astype(F)+big[:,None]*.35,1.5,seed+11,2); d1,d2,ci=cell(P,26,seed+13); net=ss(.02,.25,d2-d1); vv=ss(.86,.965,v)*vein*ss(-.35,.2,med+.2)
    c=np.broadcast_to(hx(base),(len(P),3)).copy(); c=lay(c,'e6c9b2',ss(.0,.6,big+.3*med)*.45); c=lay(c,'a8705c',ss(.0,-.6,big+.4*med)*.35); c=lay(c,'8f5a4e',ss(.55,.2,c1)*.30*wr); c=lay(c,'5f7f9a',vv*.62); c=lay(c,'7a5236',ss(.30,.12,cell(P,5.,seed+15)[0])*ss(.1,.4,med)*.45*liver); c=lay(c,'c96a58',red*ss(.2,.7,fbm(P,1.6,seed+17)+.25*med)*.35); c*=(.94+.12*fine)[:,None]
    return c,(.0050*c1*wr+.0024*c2*wr+.0010*net+.010*vv+.0008*fine)/f,.42+.10*med-.05*net
def crust(T,c,h,ro,mask,f=1.,seed=0,col='d8d0bd',moss='4f5f34'):
    """barnacles and weed, where mask says"""
    P=T.p*f; d1,d2,ci=cell(P,5.2,seed+21); m=mask*ss(-.1,.25,fbm(P,1.3,seed+23)+.35*mask-.1); on=(ci>.35)*m; cone=ss(.42,.20,d1)*on; hol=ss(.13,.06,d1)*on; c=lay(c,moss,ss(.05,.5,fbm(P,2.2,seed+25)+.35*mask)*mask*.75); c=lay(c,col,cone*.95); c=lay(c,'1a1512',hol*.95); c=lay(c,'9a8f7a',cone*(np.abs(np.sin(T.p[:,2]*f*40+ci*20))>.8)*.4); return c,h+(.030*cone-.03*hol)/f,np.where(cone>.4,.7,ro)
def woodpaint(T,base='6b5238',dark='2a1d12',light='a8906a',f=1.,seed=0,ax=0,paint=None,wear=.5):
    """a sawn board, along the direction s runs across and t along; or by place, along axis ax"""
    P=T.p*f; k=[1.6,1.6,1.6]; k[ax]=.10; Q=P*np.array(k,F); med=fbm(P,1.2,seed+1); g=ridged(Q+med[:,None]*.05,5.,seed+3,4); fi=fbm(Q,24.,seed+5,3); c=mix(np.broadcast_to(hx(base),(len(P),3)),hx(light),np.clip(.35+.6*med+.5*fi,0,1)); c=lay(c,dark,ss(.5,.15,g)*.75); h=(.02*g+.006*fi)/f; ro=.72+.1*fi
    if paint: m=ss(-wear,-wear+.12,-(g-.5)*.8+fbm(P,2.6,seed+7)*.9+.15); pc=np.broadcast_to(hx(paint),c.shape)*(.85+.25*med)[:,None]; c=mix(c,pc,m); h=h+.008*m/f; ro=np.where(m>.5,.45,ro)
    return c,h,ro
def clothpaint(T,base,dark,f=1.,seed=0,weave=60.,dirt='5a4a34',stripe=None,sn=9.,uv=True):
    P=T.p*f; big=fbm(P,.7,seed+1); med=fbm(P,2.6,seed+3); a,b_=(T.s*weave,T.t*weave) if uv else (P[:,0]*weave,P[:,2]*weave); w=np.sin(a*2*pi)*.5+np.sin(b_*2*pi)*.5; cr=ridged(P,1.6,seed+5,3); c=mix(np.broadcast_to(hx(base),(len(P),3)),hx(dark),np.clip(.25-.6*big-.3*med,0,1)); c=lay(c,dirt,ss(.1,.7,med-.3*big)*.4); c*=(.93+.07*w)[:,None]; c=lay(c,dark,ss(.4,.1,cr)*.25)
    if stripe: c=lay(c,stripe,(np.abs(((T.s*sn)%1)-.5)<.16)*.8)
    return c,(.007*cr+.0012*w)/f,.86+0*w
def words(u,v,text,x0,y0,x1,y1,bold=0):
    """painted lettering: u to the right, v downwards, the text fills the box. returns 0..1"""
    from PIL import ImageDraw,ImageFont
    im=Image.new('L',(130*len(text)+400,220),0); d=ImageDraw.Draw(im); ft=ImageFont.load_default(150); d.text((60,20),text,255,font=ft,stroke_width=bold); bb=im.getbbox(); a=np.asarray(im.crop(bb),F)/255; h,w=a.shape; x=(np.asarray(u)-x0)/(x1-x0)*w; y=(np.asarray(v)-y0)/(y1-y0)*h; ok=(x>=0)&(x<w-1)&(y>=0)&(y<h-1); o=np.zeros(len(x),F); o[ok]=ndi.map_coordinates(a,[y[ok],x[ok]],order=1); return o
def board(b,part,a,c,w,h,par,up=(0,0,1),dens=1.,wob=.02,seed=0,n=8):
    """a sawn length of timber from a to c, w wide, h thick. s across, t along"""
    a,c=A(*a),A(*c); d=unit(c-a); L=np.linalg.norm(c-a); u=unit(A(*up)-d*d.dot(A(*up))); s_=np.cross(d,u); t=np.linspace(0,1,n); r=np.random.default_rng(seed); ph=r.uniform(0,6,4); q=np.array([(-1,-1),(-.55,-1),(0,-1),(.55,-1),(1,-1),(1,1),(.55,1),(0,1),(-.55,1),(-1,1)],float); S=np.stack([a+d*L*k+s_[None]*(q[:,:1]*w/2*(1+wob*math.sin(k*9+ph[0])))+u[None]*(q[:,1:]*h/2*(1+wob*2*math.sin(k*7+ph[1])))+s_*wob*w*math.sin(k*4+ph[2]) for k in t]); x,y=np.meshgrid(np.r_[0,.1,.25,.4,.5,.5,.6,.75,.9,1.],t); return loft(b,part,S,par,dens,np.vstack([np.stack([x,y],-1).reshape(-1,2)]))
def wheel(b,part,c,R,ax,par,spokes=12,w=.35,iron='iron',hub=.22):
    """a cart wheel: felloes, spokes, hub, tyre"""
    c=A(*c); ax=unit(A(*ax)); u=unit(np.cross(ax,A(0,0,1) if abs(ax[2])<.9 else A(0,1,0))); v=np.cross(ax,u); a=np.linspace(0,2*pi,97); ring_=lambda r,z:c+u*(np.cos(a)*r)[:,None]+v*(np.sin(a)*r)[:,None]+ax*z
    b.sheet(part,np.stack([ring_(R*.86,-w/2),ring_(R*.97,-w/2),ring_(R*.975,0),ring_(R*.97,w/2),ring_(R*.86,w/2),ring_(R*.85,0),ring_(R*.86,-w/2)]),.02,par,.8,np.stack(np.broadcast_arrays(np.linspace(0,1,7)[:,None],a[None]*3),-1)); b.sheet(iron,np.stack([ring_(R*.97,-w*.52),ring_(R*1.0,-w*.52),ring_(R*1.0,w*.52),ring_(R*.97,w*.52)]),.03,par,.7,np.stack(np.broadcast_arrays(np.linspace(0,1,4)[:,None],a[None]/(2*pi)),-1))
    for i in range(spokes): e=2*pi*i/spokes; d=u*math.cos(e)+v*math.sin(e); b.tube(part,np.stack([c+d*R*k for k in(hub*.8,.3,.5,.7,.88)]),R*np.array([.05,.042,.034,.036,.042]),8,par,.7)
    H=np.array([(R*hub*.55,-w*1.1),(R*hub*.8,-w*.9),(R*hub,-w*.3),(R*hub,w*.3),(R*hub*.8,w*.9),(R*hub*.55,w*1.25),(R*hub*.3,w*1.35)]); an=np.linspace(0,2*pi,33); b.sheet(part,np.stack([c+u*(np.cos(an)*r)[:,None]+v*(np.sin(an)*r)[:,None]+ax*z for r,z in H]),.02,par,.8,np.stack(np.broadcast_arrays(np.linspace(0,1,7)[:,None],an[None]/(2*pi)),-1)); b.ball(iron,c+ax*w*1.3,R*hub*.34,14,8,par,.8,ax=ax)
def lantern(b,c,s,par,dens=1.4):
    """a storm lantern hanging from c"""
    c=A(*c); b.tube('iron',path([c,c-A(0,0,.35*s),c-A(0,0,.6*s)],5),.03*s,6,par,.6); a=np.linspace(0,2*pi,17); 
    for r0,z0,r1,z1 in((.10,-.62,.42,-.82),(.42,-.82,.40,-.92),(.40,-1.92,.46,-1.98),(.46,-1.98,.46,-2.10)): b.sheet('iron',np.stack([np.stack([c[0]+r*s*np.cos(a),c[1]+r*s*np.sin(a),c[2]+z*s+0*a],-1) for r,z in((r0,z0),((r0+r1)/2,(z0+z1)/2),(r1,z1))]),.03*s,par,dens*.6)
    for i in range(6): e=i*pi/3; b.tube('iron',path([c+A(.40*s*math.cos(e),.40*s*math.sin(e),-.9*s),c+A(.45*s*math.cos(e),.45*s*math.sin(e),-1.4*s),c+A(.40*s*math.cos(e),.40*s*math.sin(e),-1.95*s)],7),.022*s,5,par,.5)
    b.ball('glow',c-A(0,0,1.42*s),.33*s,18,12,par,dens,sq=(1,1,1.35))
def ironpaint(T,f=1.,seed=0,base='2e2a28',rust='7a4022',paint=None):
    P=T.p*f; med=fbm(P,2.,seed+1); fi=fbm(P,12.,seed+3,4); m=ss(-.15,.4,med+.5*fi); c=mix(np.broadcast_to(hx(base),(len(P),3)),hx(rust),m*.9); c=lay(c,'b8703a',ss(.3,.7,fi+.4*med)*.5); h=(.006*fi+.006*m)/f; ro=.5+.35*m
    if paint: k=ss(.10,.02,med+.35*fi-.06); c=mix(c,np.broadcast_to(hx(paint),c.shape)*(.9+.2*fi)[:,None],k); h=h+.006*k/f; ro=np.where(k>.5,.35,ro)
    return c,h,ro
import scipy.ndimage as ndi
