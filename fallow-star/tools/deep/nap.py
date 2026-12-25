"""Where Aldous Pipit has been put to sleep: half a walnut, with the other half for a lid, cotton wool, a pillow of his own, and a postage stamp to keep him warm. It hangs on two threads. Metres; the rim is at z=0, his head towards +y."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from bigkit import *
from sculpt import noise,ss,seg
random.seed(19); PARTS=[]
LA,LB,LC=2.02,1.46,1.34 # half length, half width, depth
SH='oldbone#c99257'; INN='oldbone#e6c491'; BO='brass#a87a3a'; BS='brass#e0b860'; HMP='hemp#e8dcc0'; COT='snow#fbf6ec'; TK='ticking#e9ebe8'; RED='hemp#c23a30'
C_=lambda h,r=.6:f'PLAIN_{h}_{r}_0'
def N(n,o=(0,0,0)): p=Part(n,origin=o); PARTS.append(p); return p
fb=lambda x,y,z:nz(x,y,z)*.6+nz(x*2.1+3,y*2.1,z*2.1)*.3+nz(x*4.3,y*4.3+5,z*4.3)*.14
rr=lambda t:max(0.,1-abs(t)**2.35)**.56
def shell(p,up,ox=0.):
    """one half. up=1 the lid"""
    sg=1 if up else -1; sd=7. if up else 0.
    def base(f,t,k): r=rr(t); return V((LB*k*r*math.sin(f),LA*(k if abs(t)<.999 else k)*t*(1+.045*ss(.8,1,abs(t))),sg*LC*k*r*math.cos(f)))
    def outer(u,v):
        f=(u-.5)*pi; t=(v-.5)*2*.99999; q=base(f,t,1.); r=rr(t)
        # furrows running from stalk to tip, that wander and join; and the two flat keels either side of the seam
        w=f*3.1+.9*nz(t*1.6,f*1.3,sd)+sd; a=abs(math.sin(w*1.7+1.3*nz(t*2.6+4,f*2,sd+3))); b_=abs(math.sin(w*3.9+2.*nz(t*4.1,f*3.1,sd+9))); d=-.085*(1-a)**2.2-.040*(1-b_)**3+.030*fb(q.x*2.2,q.y*2.2,q.z*2.2+sd); edge=ss(.36,.0,pi/2-abs(f)); d=d*(1-.8*edge)+.055*edge
        n=V((q.x/LB**2,q.y/LA**2*.7,q.z/LC**2)); n=n.normalized() if n.length>1e-6 else V((0,1 if t>0 else -1,0)); q=q+n*d*min(1,r*2.4+.2); return (q.x-ox,q.y,q.z if abs(f)<pi/2-.02 else 0.)
    def inner(u,v):
        f=(u-.5)*pi; t=(v-.5)*2*.99999; q=base(f,t,.915); d=.018*fb(q.x*3,q.y*3,q.z*3+sd); s=.03*ss(.10,.0,abs(f)); k=1-(d+s)/LB; return (q.x*k-ox,q.y,q.z*k if abs(f)<pi/2-.02 else 0.)
    p.grid(outer,96,110,SH,flip=not up,uvfn=lambda u,v:(u*3.4,v*3.2)); p.grid(inner,48,54,INN,flip=bool(up),uvfn=lambda u,v:(u*3.,v*3.))
    for s in(0,1): # the rim, sawn very neatly
        p.grid(lambda u,v:(lambda a,b_:(a[0]+(b_[0]-a[0])*u,a[1]+(b_[1]-a[1])*u,sg*-.004+sg*.012*math.sin(u*pi)*-1))(outer(s,v),inner(s,v)),3,110,'oldbone#f0d6a6',flip=(s==0)==bool(up),uvfn=lambda u,v:(u*.2,v*4))
# ================================================================ below
p=N('N_bed'); shell(p,0)
# cotton wool, in tufts, higher round the edge
def bed(x,y):
    d=min(1.,((x/(LB*.86))**2+(abs(y)/(LA*.92))**2.4)**.5); return -.46+.34*d**3.2+.07*abs(nz(x*3.1,y*3.1,1.))+.045*abs(nz(x*6.7,y*6.7,4.))+.018*nz(x*15,y*15,2.)
def wide(y,z0=.085): t_=y/(LA*.915); r_=rr(min(.9999,abs(t_)/1.03)); q=1-(z0/(LC*.915*max(r_,.075)))**2; return LB*.925*r_*max(q,0)**.5
def oval(u,v): a=u*2*pi; r=v**.8; y=LA*.925*math.sin(a); c=max(abs(math.cos(a)),1e-3); w=wide(y)/max((1-math.sin(a)**2)**.5,.02); return w*math.cos(a)*r,y*r
W2,Y0_,Y1_=.76,-1.16,.40
def body(x,y): # what lies under it: chest, hips, two legs, two feet turned out
    hw=.27+.04*ss(-.9,.2,y); ch=(.265*ss(-.40,.18,y)+.205*ss(.18,-.40,y)*ss(-1.02,-.86,y)); L_=ch*math.exp(-(abs(x)/hw)**3.4); leg=.045*math.exp(-(x/.055)**2)*ss(-.05,-.35,y)*ss(-1.0,-.8,y); toe=.270*math.exp(-(max(0,abs(x)-.15)/.10)**2-(abs(y+.95)/.16)**2.6)*(1-.24*math.exp(-(x/.055)**2)); return L_-leg+toe
def st(u,v,up=0.):
    x=(u-.5)*2*W2; y=Y0_+(Y1_-Y0_)*v; b_=body(x,y); h=max(bed(x,y)+.035,-.40+b_+.03); h=-.40+.05+b_*1.02+.05*math.exp(-((abs(x)-.40)/.12)**2)*0+.30*max(0,abs(x)-.42)**1.5+.03*nz(x*2.3,y*1.7,8.)+.012*nz(x*6,y*5,3.); h=max(h,bed(x,y)+.03); # perforations
    return (x,y,h+up)
# pulled about and pushed back: soft lumps that run into one another, bigger towards the rim
PF=[]
for i in range(150):
    a=i*2.39996+random.uniform(-.2,.2); k=(i/150)**.5; k=.52+.50*k if i%5 else k; y=LA*.88*k*math.sin(a); w_=wide(max(-LA*.9,min(LA*.9,y))); x=math.cos(a)*w_*min(1.,k*1.02)/max(.35,(1-min(.98,(y/(LA*.93)))**2)**.5)*1.; x=max(-w_*.93,min(w_*.93,x)); PF.append((x,y,random.uniform(.10,.20)*(.55+.55*k),k))
def wool(x,y):
    b0=bed(x,y); s=1.; K=26.
    for px,py,pr,k in PF:
        if (abs(x)<.44 and -1.1<y<1.2): f_=.35
        else: f_=1.
        d2=((x-px)**2+(y-py)**2)/pr**2
        if d2<2.2: s+=math.exp(K*f_*pr*.62*max(0.,1-d2/2.2)**1.5)-1
    q=math.log(s)/K; z=b0+q+.016*nz(x*9,y*9,5.)+.010*nz(x*23,y*23,7.); i_=min(W2+.05-abs(x),y-Y0_+.05,Y1_+.05-y) # and where the stamp lies it is pressed flat
    if i_>0: zs=st((max(-W2,min(W2,x))/W2+1)/2,(max(Y0_,min(Y1_,y))-Y0_)/(Y1_-Y0_))[2]-.035; z+=(min(z,zs)-z)*ss(0,.07,i_)
    return z
def wq(u,v): q=oval(u,max(.001,v*1.30-.30*v*v)); e=ss(.93,1.,v); k=1+.035*e; return (q[0]*k,q[1]*k,wool(*q)-.03*e)
p.grid(wq,190,96,COT,closed_u=True,uvfn=lambda u,v:(lambda q:(q[0]*1.7+q[2]*.9*math.cos(u*2*pi),q[1]*1.7+q[2]*.9*math.sin(u*2*pi)))(wq(u,v)))
# a pillow of his own: ticking, dented in the middle
def pil(u,v,s):
    x,y=(u-.5)*2,(v-.5)*2; e=(1-abs(x)**3.2)*(1-abs(y)**3.0); e=max(e,0)**.45; w=.52*(1-.10*(1-abs(x))*0-.05*y*y); h=.30*(1-.09*x*x); z=s*.115*e; z-=(.075*math.exp(-((x*w)/.17)**2-((y*h+.02)/.16)**2) if s>0 else 0); z+=.012*nz(x*3,y*3,s*4)*e; return (x*w,.93+y*h,-.335+.035+z)
for s in(1,-1): p.grid(lambda u,v:pil(u,v,s),40,26,TK,flip=s<0,uvfn=lambda u,v:(u*1.05,v*.62))
p.tube([pil(u,v,1) for u,v in[(i/14,0) for i in range(14)]+[(1,i/9) for i in range(9)]+[(1-i/14,1) for i in range(14)]+[(0,1-i/9) for i in range(9)]],.009,'cloth#5a7088',5,closed=True)
# hinge: three stitches of red thread; the hook on the other side
for k in(-.34,0,.34): p.tube([(-LB-.03,k,-.10),(-LB-.085,k+.03,-.02),(-LB-.085,k+.05,.05),(-LB-.02,k+.08,.10)],.016,RED,6,smoothn=3)
p.cyl((LB+.035,0,-.10),.030,.05,BS,12,'x'); 
# the cradle: a thread along the keel, up at both ends to a match that keeps them apart, and from the match to one knot. Nothing in the way of the lid
EY=LA*1.045+.10; MZ=2.72
p.tube([(0,EY*math.sin(a_),-LC*1.075*math.cos(a_)) for a_ in[(-.5+i/22)*pi for i in range(23)]],.026,HMP,7,smoothn=2)
for s in(-1,1):
    p.torus((0,s*EY,.02),.060,.018,BS,18,7,axis='x'); p.tube([(0,s*EY,.03),(.012,s*(EY+.02),1.4),(0,s*EY,MZ-.12)],.024,HMP,7,smoothn=4); [p.torus((0,s*EY,MZ+.05*k),.135,.022,HMP,16,6,axis='y') for k in(0,)]; p.tube([(0,s*EY,MZ+.10),(0,s*EY*.5,MZ+1.10),(0,0,MZ+2.12)],.024,HMP,7,smoothn=4)
    for k in range(4): p.torus((0,s*(EY+.035*(k-1.5)),MZ),.150,.020,HMP,16,6,axis='y')
p.box((0,-.05,MZ),(.20,2*EY+.62,.20),'wood#e8c890',.012,2)
p.grid(lambda u,v:(lambda a_,e:(.165*math.cos(e)*math.cos(a_)*(1+.10*nz(math.cos(a_)*2,math.sin(a_)*2,e*3)),EY+.42+.26*math.sin(e),.165*math.cos(e)*math.sin(a_)*(1+.10*nz(math.cos(a_)*3,math.sin(a_)*3,e*3))+MZ))(u*2*pi,(v-.5)*pi),26,16,'crust#b8322a',closed_u=True)
for i in range(3): p.torus((0,0,MZ+2.10+.055*i),.062,.030,HMP,16,7)
p.torus((0,0,MZ+2.44),.13,.022,BS,26,8,axis='y')
# a lamp on a bracket at his head: a bead of glass with something alive in it, turned low
LX,LY=1.62,1.02; p.tube([(1.20,LY,-.22),(1.42,LY,-.30),(LX,LY,-.20),(LX,LY,-.10)],.020,BO,7,smoothn=4)
def lp(prof,m,n): p.lathe(prof,m,n,c=(LX,LY,-.18),cap=False)
p.cyl((LX,LY,-.10),.060,.10,BO,18); lp([(.03,.13),(.080,.17),(.098,.24),(.075,.32),(.032,.355)],'GLASS_clear',22); lp([(0,.15),(.024,.17),(.033,.215),(.017,.27),(0,.30)],'EMIT_ffc070_9',12); lp([(.036,.35),(.044,.365),(.018,.395),(0,.40)],BO,16)
# ================================================================ the lid
q=N('A_lid',(-LB-.06,0,0)); shell(q,1,-LB-.06)
q.tube([(2*LB+.10,0,.06),(2*LB+.17,0,.03),(2*LB+.175,.0,-.06),(2*LB+.11,0,-.115)],.017,BS,8,smoothn=4)
# lined, because somebody thought of it: a quilted skirt of white cloth, buttoned in the middle
def lin(u,v): a=u*2*pi; t=v; f=t*1.36; x=LB*.88*math.sin(f)*math.cos(a); yy=LA*.90*math.sin(f)*math.sin(a); z=LC*.88*math.cos(f)*(1 if v<1 else 1); puff=.05*abs(math.sin(u*pi*14))*abs(math.sin(v*pi*4.)); k=1-puff; kk=rr(min(.99,abs(yy/LA)))/max(.25,(1-min(.98,abs(yy/LA))**2)**.5); return (x*k*min(1,kk)+LB+.06,yy*k,z*k)
q.grid(lin,112,30,'linen#fffaf0',closed_u=True,uvfn=lambda u,v:(u*5,v*1.6))
q.lathe([(0,-.05),(.05,-.05),(.07,-.02),(.06,.01),(0,.02)],BS,18,c=(LB+.06,0,LC*.86))
# ================================================================ the stamp, over somebody
def edge(u,v): # half circles bitten out of all four sides
    n,m=19,20; du=.030*abs(math.sin(u*pi*n)); dv=.030*abs(math.sin(v*pi*m)); x=u; y=v
    if v<.02: y=.0+dv*0+.022*(1-abs(math.sin(u*pi*n)))
    if v>.98: y=1-.022*(1-abs(math.sin(u*pi*n)))
    if u<.02: x=.022*(1-abs(math.sin(v*pi*m)))
    if u>.98: x=1-.022*(1-abs(math.sin(v*pi*m)))
    return x,y
s_=N('A_stamp',(0,.40,-.10)); O=(0,.40,-.10)
loc=lambda q:(q[0]-O[0],q[1]-O[1],q[2]-O[2])
s_.grid(lambda u,v:loc(st(*edge(u,v))),114,120,C_('f4ecd6','.85'),uvfn=lambda u,v:(u,v)); s_.grid(lambda u,v:loc(st(*edge(u,v),-.012)),76,80,C_('e6dcc0','.9'),flip=True)
s_.grid(lambda u,v:loc(st(.05+u*.90,.05+v*.90,.006)),70,84,'DECAL_@stamp',uvfn=lambda u,v:(u,v))
# ================================================================ beside the bed: a button on three threads, his boots, his cap, his goggles
b=N('N_shelf',(3.05,.2,-.35)); disc_=[(0,0),(.88,0),(1.0,.035),(1.05,.09),(1.03,.13),(.97,.145),(.90,.105),(0,.095)]
b.lathe(disc_,'PLAIN_d8cdb0_.35_0',52)
for a in range(4): b.cyl((.17*math.cos(a*pi/2+.78),.17*math.sin(a*pi/2+.78),.096),.055,.012,C_('2a2620','.8'),16)
for a in range(3):
    an=a*2*pi/3+.5; b.tube([(.96*math.cos(an),.96*math.sin(an),.02),(.97*math.cos(an),.97*math.sin(an),.30),(.10*math.cos(an),.10*math.sin(an),2.6),(0,0,3.1)],.014,HMP,6,smoothn=4)
def boot(p,x,y,rz): # laced flying boots, polished
    with p.at(x,y,.10,0,0,rz):
        LE='leather#7a4630'; f=lambda u,v:(lambda a,q:(q[2]*math.copysign(abs(math.cos(a))**.9,math.cos(a)),q[0]+q[3]*math.copysign(abs(math.sin(a))**.9,math.sin(a)),q[1]))(u*2*pi,at_(v))
        def at_(v):
            R_=[(.045,.012,.050,.140),(.045,.030,.052,.142),(.040,.060,.050,.128),(.018,.095,.046,.092),(.0,.135,.044,.062),(-.004,.20,.048,.060),(-.006,.28,.056,.064),(-.006,.345,.060,.068),(-.006,.350,.054,.062),(-.006,.30,.050,.058)]; k=v*(len(R_)-1); i=min(int(k),len(R_)-2); t=k-i; t=t*t*(3-2*t); return [R_[i][j]*(1-t)+R_[i+1][j]*t for j in range(4)]
        p.grid(f,30,44,LE,closed_u=True); p.grid(lambda u,v:(.054*math.cos(u*2*pi),.045+.146*math.sin(u*2*pi),v*.022),30,1,'rubber#3a3430',closed_u=True)
        for i in range(6):
            z=.118+.036*i; g=min((at_(j/80*.77) for j in range(81)),key=lambda q:abs(q[1]-z)); [p.tube([(-s*.026,g[0]+g[3]*.90,z-.010),(0,g[0]+g[3]+.003,z),(s*.026,g[0]+g[3]*.90,z+.010)],.0042,HMP,5) for s in(-1,1)]
        [p.tube([(0,.070,.32),(s*.03,.10,.33),(s*.05,.10,.30),(s*.02,.08,.31)],.0045,HMP,5,smoothn=3) for s in(-1,1)]
boot(b,-.62,-.30,.35); boot(b,-.46,-.40,.18)
with b.at(.52,-.22,.105,0,0,.7): # cap with ear flaps, and goggles pushed up
    LE='leather#6a4a34'; b.grid(lambda u,v:(lambda a,e:(.118*math.cos(e)*math.cos(a),.138*math.cos(e)*math.sin(a),.150*math.sin(e)*(1+.03*math.sin(a*3))))(u*2*pi,v*pi/2),40,14,LE,closed_u=True); b.torus((0,0,.012),.125,.013,'snow#d8c8a8',36,8)
    for s in(-1,1): b.lathe([(.034,0),(.046,.004),(.046,.030),(.036,.034)],BS,22,c=(s*.050,-.132,.085),axis='y') if False else b.torus((s*.050,-.128,.092),.036,.009,BS,24,8,axis='y'); b.cyl((s*.050,-.124,.092),.033,.006,'GLASS_visor',22,'y')
    b.tube([(-.085,-.105,.092),(-.128,-.02,.080),(-.10,.10,.080),(0,.146,.080),(.10,.10,.080),(.128,-.02,.080),(.085,-.105,.092)],.009,'rubber#3a3430',6,smoothn=4)
b.lathe([(0,.0),(.040,.0),(.044,.02),(.044,.085),(.040,.088),(.037,.080),(.037,.02),(0,.015)],'enamel#e8ecec',22,c=(.02,-.62,.095)); b.tube([(.063,-.62,.115),(.098,-.62,.125),(.098,-.62,.165),(.063,-.62,.170)],.006,'enamel#2a4a8a',6,smoothn=3); b.lathe([(0,.066),(.036,.066)],'PLAIN_5a3418_.25_0',20,c=(.02,-.62,.095))
# an egg cup. Empty. Clean
b.lathe([(0,0),(.034,.0),(.036,.008),(.012,.020),(.010,.040),(.026,.052),(.034,.080),(.031,.082),(.022,.058),(0,.050)],'enamel#f4f0e4',22,c=(.24,-.56,.095))
b.box((.60,.30,.110),(.20,.27,.030),'cloth#8a3a34',.006,2,rot=(0,0,.25)); front_=lambda *a:None
with b.at(.60,.30,.128,0,0,.25): b.grid(lambda u,v:((u-.5)*.15,(v-.5)*.05+.05,.0),2,1,'DECAL_CLOUDS^',uvfn=lambda u,v:(u,v))

for q_ in PARTS: q_.build()
if arg('look'):
    from PIL import Image; T='/tmp/claude-0/s/694743953794/scratchpad/'; L_=[]; lid=next(q for q in PARTS if q.name=='A_lid').obj
    for i,(cam,tg,ln,op) in enumerate([((6.6,-8.6,4.0),(.6,0,1.3),42,0),((4.4,-5.0,3.6),(.3,0,-.2),42,1),((2.2,-3.2,3.4),(0,0,-.3),45,1),((4.4,-1.9,.95),(3.05,.1,-.1),50,1)]):
        lid.rotation_euler=(0,-2.0 if op else 0,0); bpy.context.view_layer.update(); render(T+f'nap{i}.jpg',cam,tg,ln,(800,600),24); L_.append(Image.open(T+f'nap{i}.jpg'))
    W=Image.new('RGB',(1600,1200)); [W.paste(m,(i%2*800,i//2*600)) for i,m in enumerate(L_)]; W.save(T+'nap.jpg',quality=88); print('RENDERED')
else: bake_ao([p.obj for p in PARTS],24,.6); export('nap')
