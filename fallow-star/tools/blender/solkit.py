"""Building kit for the rooms of the Solstice. Every wall is worked on in its own frame: x to the right as one looks at it, y into the wall, z up from the floor.
Two sets of light are baked apart: A, the working lamps, and B, the blue-white guide lights, so that the ship can have a day, a night, an alarm and a drive of her own"""
import os
from solform import *
from arch import PARTS,FURN,DOORS,ROOMS,rm,fu,tag_door,lamp
WH,WG,BG,CH,CK='cabin#dfe1de','cabin#c3c8c9','cabin#8f9ba3','cabin#41474e','cabin#262a2f'
PAD,PAD2='cloth#c3c8cb','cloth#46505a'; FL='rubberfloor#59616a'; ORG='PLAIN_c8622a_.42_0'; TEAL='PLAIN_2f7f86_.4_0'; YEL='paint#d6a52c'; REDP='PLAIN_a3180f_.40_0'
LA='EMIT_fff1dc_6'; LB='EMIT_9fd4ff_3'; GSET={LB,'EMIT_9fd4ff_6','EMIT_86ecff_3','EMIT_2f9a62_1.5','EMIT_eafff2_2.6'}
LCOL,GCOL=(1,.92,.80),(.55,.80,1.)
SCREENS=[]
def alight(c,e,l,w,rot=(0,0,0),col=LCOL,s='A'):
    o=light(c,e,col,l,'AREA',rot,w); o=o or bpy.data.objects[-1]; o['set']=s; return o
def wl(p,ax,x,y,z,rz=None):
    """frame of a wall: ax = the side of the room it closes"""
    return p.at(x,y,z,rz={'y+':0,'y-':pi,'x+':-pi/2,'x-':pi/2}[ax] if rz is None else rz)
def seat_(): pass
# ---------------------------------------------------------------- pieces for a bay of wall: from (x0,z0) to (x1,z1), front at y=-d
def plate(p,x0,x1,z0,z1,m,d=.045,b=.012,g=.008): p.box(((x0+x1)/2,-d/2+.01,(z0+z1)/2),(x1-x0-g*2,d+.02,z1-z0-g*2),m,b,1)
def screws(p,x0,x1,z0,z1,y,i=.05): [p.cyl((x,y,z),.008,.006,'steel',6,'y') for x in(x0+i,x1-i) for z in(z0+i,z1-i)]
def m_plain(p,x0,x1,z0,z1,m=WH,r=None): plate(p,x0,x1,z0,z1,m); screws(p,x0,x1,z0,z1,-.047)
def m_split(p,x0,x1,z0,z1,m=WH,r=None):
    c=x0+(x1-x0)*r.choice([.38,.5,.62]); plate(p,x0,c,z0,z1,m); plate(p,c,x1,z0,z1,WG); screws(p,x0,c,z0,z1,-.047); p.box(((c+x1)/2,-.05,(z0+z1)/2),((x1-c)*.5,.014,(z1-z0)*.4),BG,.006,1)
def m_vent(p,x0,x1,z0,z1,m=WH,r=None):
    plate(p,x0,x1,z0,z1,m); w,h=min(.7,(x1-x0)*.72),min(.34,(z1-z0)*.6); c=((x0+x1)/2,(z0+z1)/2); p.box((c[0],-.046,c[1]),(w,.012,h),'PLAIN_0b0d10_.9_0',.0); n=max(4,int(h/.045)); [p.box((c[0],-.056,c[1]-h/2+(i+.5)*h/n),(w-.02,.026,.010),'darkmetal',.0,1,rot=(.6,0,0)) for i in range(n)]
    for q in(-1,1): p.box((c[0],-.056,c[1]+q*(h/2+.008)),(w+.03,.02,.016),CH,.004,1); p.box((c[0]+q*(w/2+.008),-.056,c[1]),(.016,.02,h+.03),CH,.004,1)
def m_locker(p,x0,x1,z0,z1,m=WG,r=None):
    n=max(1,round((x1-x0)/.5)); w=(x1-x0)/n
    for i in range(n):
        a=x0+i*w; plate(p,a,a+w,z0,z1,m,.05,.016,.006); h=z1-z0; zc=z0+h*(.62 if z0<.8 else .22); p.box((a+w*.5,-.052,zc),(.15,.012,.055),CK,.004,1); p.box((a+w*.5,-.060,zc+.012),(.12,.014,.014),'steel',.004,1); p.box((a+w*.5,-.052,z0+h*.86),(w*.5,.004,.05),'PLAIN_e6e3d8_.6_0',.0); p.box((a+w*.5-.09,-.0545,z0+h*.86),(.03,.002,.034),(r or random).choice([ORG,TEAL,YEL.replace('paint#','PLAIN_')+'_.5_0',REDP]),0)
def m_pad(p,x0,x1,z0,z1,m=PAD,r=None,c=.42):
    n=max(1,round((x1-x0)/c)); w=(x1-x0)/n; k=max(1,round((z1-z0)/c)); h=(z1-z0)/k
    for i in range(n):
        for j in range(k):
            cx,cz=x0+(i+.5)*w,z0+(j+.5)*h; f=lambda u,v:(cx+(u-.5)*w*.985,-.012-.055*(max(0,1-abs(2*u-1)**3.2)*max(0,1-abs(2*v-1)**3.2))**.55,cz+(v-.5)*h*.985); p.grid(f,6,6,m)
    for i in range(1,n):
        for j in range(1,k): p.cyl((x0+i*w,-.016,z0+j*h),.013,.012,'steel',7,'y')
def m_pipes(p,x0,x1,z0,z1,m=None,r=None):
    r=r or random; p.box(((x0+x1)/2,.12,(z0+z1)/2),(x1-x0,.02,z1-z0),CK,0); [p.box((x,.05,(z0+z1)/2),(.03,.16,z1-z0),CH,.005,1) for x in(x0+.012,x1-.012)]; [p.box(((x0+x1)/2,.05,z),(x1-x0,.16,.03),CH,.005,1) for z in(z0+.012,z1-.012)]; x=x0+.09
    while x<x1-.06:
        q=r.choice([.018,.026,.034,.045]); mm=r.choice(['steel','rubber','PLAIN_c5763a_.4_0','PLAIN_a7b0b8_.35_0','PLAIN_8a3a22_.5_0','PLAIN_2f4a5c_.5_0',BG]); y=r.uniform(.03,.07); p.tube([(x,y,z0),(x,y,(z0+z1)/2),(x,y,z1)],q,mm,8); [p.box((x,y+.01,z0+(z1-z0)*k),(q*2.6,.05,.03),'darkmetal',.004,1) for k in(.22,.78)]
        if q>.03 and r.random()<.6: p.torus((x,y-.075,z0+(z1-z0)*r.uniform(.4,.6)),.055,.008,r.choice([REDP,'PLAIN_c08a2a_.5_0',TEAL]),18,6,'y'); p.cyl((x,y-.04,z0+(z1-z0)*.5),.014,.07,'steel',8,'y')
        x+=q*2+r.uniform(.02,.06)
    n=max(2,int((x1-x0)/.09)); [p.box((x0+(x1-x0)*(i+.5)/n,-.018,(z0+z1)/2),(.006,.006,z1-z0-.04),'steel',0) for i in range(n)]; [p.box(((x0+x1)/2,-.018,z),(x1-x0-.03,.008,.012),'steel',.002,1) for z in(z0+.03,(z0+z1)/2,z1-.03)]
def m_screen(p,x0,x1,z0,z1,name,m=WG,r=None):
    plate(p,x0,x1,z0,z1,m); w=min(x1-x0-.16,1.15); h=min(z1-z0-.22,w*.5625); w=min(w,h/.5625); scr(p,((x0+x1)/2,-.075,(z0+z1)/2+.03),w,h,name); SCREENS.append(name); [p.cyl(((x0+x1)/2+(i-2.5)*.05,-.055,z0+.055),.010,.012,['steel',ORG,TEAL][i%3],10,'y') for i in range(6)]
def m_breaker(p,x0,x1,z0,z1,m=WG,r=None):
    r=r or random; plate(p,x0,x1,z0,z1,m); w,h=x1-x0-.14,z1-z0-.14; p.box(((x0+x1)/2,-.05,(z0+z1)/2),(w,.02,h),CK,.006,1); n,k=max(3,int(w/.092)),max(2,int(h/.155))
    for i in range(n):
        for j in range(k): x,z=x0+.07+w*(i+.5)/n,z0+.07+h*(j+.5)/k; p.box((x,-.064,z),(.034,.012,.06),'PLAIN_16181b_.5_0',0); p.box((x,-.074,z+(.010 if r.random()<.85 else -.010)),(.016,.018,.020),'PLAIN_d9d5c8_.5_0' if r.random()<.9 else REDP,0); p.box((x,-.061,z+.042),(.03,.002,.010),'PLAIN_d8cfb8_.6_0',0)
def m_ext(p,x0,x1,z0,z1,m=None,r=None):
    """fire bottle in its niche"""
    c=(x0+x1)/2; plate(p,x0,x1,z0,z1,WH); p.box((c,-.048,(z0+z1)/2),(.34,.012,z1-z0-.10),CK,.01,1); p.lathe([(0,0),(.062,.0),(.072,.02),(.072,.40),(.05,.47),(.022,.49),(.022,.52)],REDP,20,c=(c,-.125,z0+.09)); p.box((c,-.125,z0+.64),(.05,.09,.05),'steel',.008,1); p.tube([(c+.02,-.14,z0+.63),(c+.09,-.15,z0+.56),(c+.085,-.13,z0+.30),(c+.08,-.13,z0+.16)],.011,'rubber',7,smoothn=4); [p.box((c,-.085,z0+z),(.18,.09,.022),'steel',.004,1) for z in(.18,.40)]; p.box((c,-.1985,z0+.30),(.09,.002,.12),'PLAIN_e6e3d8_.6_0',0)
def m_com(p,x0,x1,z0,z1,m=WH,r=None):
    """intercom, thermostat, a hook with a torch"""
    plate(p,x0,x1,z0,z1,m); c=(x0+x1)/2; z=(z0+z1)/2; p.box((c,-.058,z),(.20,.035,.30),CH,.012,3); [p.box((c+(i-2)*.026,-.0765,z+.06),(.010,.003,.10),'PLAIN_0b0d10_.9_0',0) for i in range(5)]; p.box((c,-.077,z-.035),(.12,.004,.030),'EMIT_9fe8b0_1',0); [p.cyl((c+(i-1)*.045,-.079,z-.10),.013,.010,[REDP,'PLAIN_d9d5c8_.5_0',TEAL][i],12,'y') for i in range(3)]
LOWER=[m_plain,m_split,m_vent,m_locker,m_pad,m_pipes,m_plain,m_locker]; UPPER=[m_plain,m_split,m_pad,m_vent,m_breaker,m_com,m_plain,m_pad,m_split]
DADO=1.02
def wall(p,W_,h,ops,seed=0,bay=1.35,style='std',fix=None,cor=.42,cove=True,rail=True,low=LOWER,up=UPPER,base=0.,ribs=True,upm=WH,free=()):
    """one wall W_ wide in its own frame (x from 0). ops: [(centre,width,height)] in wall x. fix: {bay number: (lower, upper)} or functions, free: stretches [(x0,x1)] kept plain because something stands there"""
    r=random.Random(seed); fix=fix or {}; ht=h-cor # where the cornice starts
    n=max(1,round(W_/bay)); w=W_/n; opn=[(c-a/2-.10,c+a/2+.10,hh) for c,a,hh in ops]
    def clear(a,b): return not any(a<q1-.01 and b>q0+.01 for q0,q1,_ in opn)
    # stretches between doors, each with bays of its own
    seg=[]; x=0.
    for q0,q1,hh in sorted(opn):
        if q0-x>.12: seg.append((x,q0))
        x=q1
    if W_-x>.12: seg.append((x,W_))
    k=0
    for a,b in seg:
        m_=max(1,round((b-a)/bay)); w=(b-a)/m_
        for i in range(m_):
            x0,x1=a+i*w,a+(i+1)*w; ri=.055 if ribs else 0.; X0,X1=x0+ri,x1-ri; plain=any(x0<f1 and x1>f0 for f0,f1 in free); lo,hi=fix.get(k,(None,None)); k+=1
            fl=lo or (m_plain if plain or w<.55 else r.choice(low)); fh=hi or (m_plain if w<.55 else r.choice(up)); 
            if X1-X0>.08: fl(p,X0,X1,base+.13,DADO-.05,**({} if lo else dict(m=WG if fl in(m_plain,m_split,m_vent) else (PAD2 if fl is m_pad else WG)))|{'r':r}); fh(p,X0,X1,DADO+.10,ht,**({} if hi else dict(m=PAD if fh is m_pad else WG if fh is m_breaker else upm))|{'r':r})
            if ribs and i>0: rib(p,x0,h,cor,base)
        p.box(((a+b)/2,.0,base+.065),(b-a,.07,.13),CK,0); p.box(((a+b)/2,-.030,base+.118),(b-a,.075,.026),CH,.006,1); p.box(((a+b)/2,-.040,base+.100),(b-a-.04,.018,.010),LB,0) # kick board with the guide light under its lip
        p.box(((a+b)/2,-.030,DADO+.025),(b-a,.085,.13),CH,.012,1); p.box(((a+b)/2,-.0745,DADO+.055),(b-a-.02,.004,.016),ORG,0); p.box(((a+b)/2,-.0745,DADO+.028),(b-a-.02,.004,.006),'PLAIN_d9d5c8_.5_0',0)
        if rail and b-a>.7: p.tube([(a+.12,-.072,DADO-.01),(a+.12,-.125,DADO-.01),(b-.12,-.125,DADO-.01),(b-.12,-.072,DADO-.01)],.016,'steel',9); [p.box((a+.12+(b-a-.24)*j/max(1,round((b-a)/1.2)),-.10,DADO-.01),(.025,.06,.035),'darkmetal',.005,1) for j in range(1,max(1,round((b-a)/1.2)))]
        if cor: cornice(p,a,b,h,cor,cove)
    for c,a,hh in ops: # over the door: lintel and what is left up to the cornice
        X0,X1=c-a/2-.10,c+a/2+.10
        if ht-hh>.12: plate(p,X0,X1,hh+.09,ht,upm)
        if cor and ht>=hh-.02: cornice(p,X0,X1,h,cor,cove)
        frame(p,c,a,hh,h,cor)
def cornice(p,a,b,h,cor,cove=True):
    L=b-a; c=(a+b)/2; s=cor*sqrt(2); p.box((c,-cor/2+.012,h-cor/2+.012),(L,.05,s),WG,.006,1,rot=(pi/4,0,0)); n=max(1,round(L/.7)); [p.box((a+(i+.5)*L/n,-cor/2-.012,h-cor/2-.012),(L/n*.82,.03,s*.42),WH,.010,2,rot=(pi/4,0,0)) for i in range(n)]
    if cove: p.box((c,-.030,h-cor-.012),(L,.05,.05),CH,.008,1); p.box((c,-.062,h-cor+.004),(L-.03,.022,.012),LB,0)
def rib(p,x,h,cor=.42,base=0.,d=.13,w=.11,m=CH):
    """frame of the ship showing between the panels: post, knee, and the light line in it"""
    P=[(-.0,base),(-d,base),(-d,h-cor-.04),(-d-cor*.98,h-.05),(-d-cor*.98-.05,h),(-.0,h)]
    q=p.poly([(y,z) for y,z in P],m,w,'x',.010)
    vs={v for f in q for v in f.verts}; bmesh.ops.translate(p.bm,verts=list(vs),vec=p.stack[-1].to_3x3()@V((x-w/2,0,0)))
    for z in(.32,DADO+.22,h-cor-.22): [p.cyl((x+s*w*.27,-d-.002,z),.010,.010,'steel',6,'y') for s in(-1,1)]
def frame(p,c,w,hh,h,cor):
    """door case: jambs with a seal, a lamp over them, chevrons at the foot"""
    for s in(-1,1): p.box((c+s*(w/2+.055),-.01,hh/2+.03),(.11,.30,hh+.06),CH,.015,1); p.box((c+s*(w/2+.006),-.01,hh/2),(.012,.10,hh),'rubber',.004,1); p.box((c+s*(w/2+.056),-.163,1.12),(.075,.012,.17),CK,.005,1); p.box((c+s*(w/2+.056),-.170,1.16),(.045,.006,.045),'EMIT_9fe8b0_1' if s>0 else 'EMIT_9fd4ff_3',0); [p.cyl((c+s*(w/2+.056),-.170,1.09-i*.03),.008,.008,'steel',10,'y') for i in range(2)]
    for s in(-1,1): [p.box((c+s*(w/2+.055),-.1615,.16+i*.085),(.10,.004,.034),YEL,0,rot=(0,s*.6,0)) for i in range(4)]
    p.box((c,-.01,hh+.045),(w+.24,.30,.09),CH,.015,1); p.box((c,-.166,hh+.045),(w*.5,.012,.030),LB,0)
def name(p,c,z,t,w=.7,h=.137,y=-.170): p.box((c,y+.008,z),(w+.05,.014,h+.05),CK,.005,1); p.box((c,y-.0005,z),(w,.003,h),'DECAL_'+t+'^',0,uvr=(0,0,1,1),face='-y')
def ceiling(p,x0,x1,y0,y1,z,along='y',n=None,e=34,lw=.34,pitch=2.2,panel=WG,seed=1,frames=True,lampl=1.25,lines=2):
    """deck head: cassettes, long lamps between them, a tray of cables and air ducts"""
    W_,D=x1-x0,y1-y0; r=random.Random(seed); L,B=(D,W_) if along=='y' else (W_,D); P=(lambda a,b,h:((x0+x1)/2+b,y0+a,z+h)) if along=='y' else (lambda a,b,h:(x0+a,(y0+y1)/2+b,z+h)); S_=(lambda a,b,h:(b,a,h)) if along=='y' else (lambda a,b,h:(a,b,h))
    k=max(1,round(L/pitch)); n=n or lines; off=[0.] if n==1 else [(i-(n-1)/2)*B/n*1.0 for i in range(n)]
    for i in range(k):
        a0,a1=L*i/k,L*(i+1)/k; c=(a0+a1)/2
        for o in off: # lamp: trough, prism, end caps
            l=min(lampl,a1-a0-.35); p.box(P(c,o,-.045),S_(l+.10,lw+.08,.09),CH,.02,1); p.box(P(c,o,-.093),S_(l,lw,.008),LA,0); [p.box(P(c-l/2+l*(j+1)/4,o,-.100),S_(.012,lw+.01,.014),WG,0) for j in range(3)]; alight(P(c,o,-.13),e,l if along=='x' else lw,lw if along=='x' else l)
        ed=sorted([-B/2]+[o+s*(lw/2+.06) for o in off for s in(-1,1)]+[B/2]) # cassettes between the lamps
        for q0,q1 in zip(ed[::2],ed[1::2]):
            if q1-q0<.15: continue
            m=max(1,round((q1-q0)/.9)); 
            for j in range(m):
                b0,b1=q0+(q1-q0)*j/m,q0+(q1-q0)*(j+1)/m; t=r.random(); p.box(P(c,(b0+b1)/2,-.018),S_(a1-a0-.17,b1-b0-.02,.036),panel if t<.7 else WH,.008,1)
                if t<.22: p.lathe([(.12,0),(.135,-.012),(.10,-.02),(.10,-.008),(.0,-.006)],CH,20,c=P(c,(b0+b1)/2,-.036)); [p.torus(P(c,(b0+b1)/2,-.046),q_,.006,'steel',16,4) for q_ in(.045,.085)]
                elif t<.40: p.box(P(c,(b0+b1)/2,-.040),S_(min(.9,a1-a0-.4),min(.32,b1-b0-.1),.012),CK,0); [p.box(P(c+(g-3)*.12,(b0+b1)/2,-.050),S_(.012,min(.32,b1-b0-.1),.024),'darkmetal',0,1) for g in range(7) if a1-a0>1.2]
                elif t<.48: p.lathe([(.022,0),(.022,-.03),(.012,-.045),(.028,-.055),(0,-.056)],'brass',12,c=P(c,(b0+b1)/2,-.036))
        if frames: p.box(P(a0+.0 if i else .055,0,-.055),S_(.11,B,.11),CH,.010,1)
    if frames: p.box(P(L-.055,0,-.055),S_(.11,B,.11),CH,.010,1)
    with p.look(((x0+x1)/2,(y0+y1)/2,z-1.)): p.grid(lambda u,v:(x0+(x1-x0)*u,y0+(y1-y0)*v,z+.008),2,2,CK,smooth=False) # tight behind the cassettes: no star and no sunbeam between them
def cable(p,a,b,z,n=5,w=.26,seed=2,m='grate'):
    """open tray along the ceiling"""
    A,B=V((*a,z)),V((*b,z)); d=(B-A).normalized(); s=V((d.y,-d.x,0)); r=random.Random(seed); c=(A+B)/2; ry=atan2(-d.x,d.y); L=(B-A).length; p.box(tuple(c),(w+.05,L,.012),m,0,rot=(0,0,ry)); [p.box(tuple(c+s*(k*(w/2+.02))+V((0,0,.03))),(.010,L,.06),'steel',0,rot=(0,0,ry)) for k in(-1,1)]
    for i in range(n): o=-w/2+w*(i+.5)/n; q=r.choice([.012,.016,.022]); p.tube([tuple(A+(B-A)*t+s*(o+r.uniform(-.008,.008))+V((0,0,.012+q))) for t in(0,.25,.5,.75,1)],q,r.choice(['rubber','PLAIN_8a3a22_.5_0','PLAIN_2f4a5c_.5_0','PLAIN_b8892f_.5_0','PLAIN_d2cdc0_.5_0']),6)
def floor(p,x0,x1,y0,y1,z,along='y',lane=1.3,m=FL,guide=True,edge='tread#aab2ba',nx=None):
    """deck: plates with a rubber lane in the middle"""
    with p.look(((x0+x1)/2,(y0+y1)/2,z+2)): p.grid(lambda u,v:(x0+(x1-x0)*u,y0+(y1-y0)*v,z),max(2,int((x1-x0)/1.2)),max(2,int((y1-y0)/1.2)),'cabin#59616a' if m==FL and (x1-x0 if along=='y' else y1-y0)>lane+1.6 else m,smooth=False)
    W_,D=x1-x0,y1-y0; cx,cy=(x0+x1)/2,(y0+y1)/2
    if along=='y' and W_>lane+.7:
        if W_>lane+1.6 and m==FL:
            with p.look((cx,cy,z+2)): p.grid(lambda u,v:(cx+(u-.5)*lane,y0+D*v,z+.007),1,max(2,int(D/1.2)),FL,smooth=False)
        for s in(-1,1): p.box((cx+s*(lane/2+.03),cy,z+.004),(.05,D,.014),'steel',.003,1); guide and p.box((cx+s*(lane/2+.03),cy,z+.0125),(.016,D-.1,.004),LB,0)
    elif along=='x' and D>lane+.7:
        if D>lane+1.6 and m==FL:
            with p.look((cx,cy,z+2)): p.grid(lambda u,v:(x0+W_*u,cy+(v-.5)*lane,z+.007),max(2,int(W_/1.2)),1,FL,smooth=False)
        for s in(-1,1): p.box((cx,cy+s*(lane/2+.03),z+.004),(W_,.05,.014),'steel',.003,1); guide and p.box((cx,cy+s*(lane/2+.03),z+.0125),(W_-.1,.016,.004),LB,0)
    p.colbox((cx,cy,z-.1),(W_+.3,D+.3,.2))
def glow(p,x0,x1,y0,y1,z,e=5.): # what the guide lights throw on the deck, for the bake
    W_,D=x1-x0,y1-y0; alight(((x0+x1)/2,(y0+y1)/2,z),e*max(W_,D)*.5,W_*.8,D*.8,col=GCOL,s='B')
CORNERS=[]
def corners(p,n,x0,x1,y0,y1,z0,z1,skip=''):
    """the shells behind two walls end 13.5 cm short of each other: a leaf across every corner, or a hair of space shows there and lets the sun in"""
    for sx,x in(('x-',x0),('x+',x1)):
        for sy,y in(('y-',y0),('y+',y1)):
            if sx in skip or sy in skip: continue
            a,b=(-1 if sx=='x-' else 1),(-1 if sy=='y-' else 1); q=((x+a*.15,y-b*.03),(x-a*.03,y+b*.15)); CORNERS.append((n,q,z0-.05,z1+.02,(-a,-b)))
            with p.look(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)): p.grid(lambda u,v:(q[0][0]+(q[1][0]-q[0][0])*u,q[0][1]+(q[1][1]-q[0][1])*u,z0-.05+(z1-z0+.07)*v),1,2,CK,smooth=False)
def cell(n,x0,x1,y0,y1,z0,h,doors=(),seed=0,along='y',e=34,lines=2,lane=1.3,fix={},free={},cor=.42,bay=1.35,pitch=2.2,skip='',fl=FL,low=LOWER,up=UPPER,guide=5.,ceil=True,lampl=1.25,upm=WH,floor_=True,col=True):
    """a whole room. doors: (side, centre, width, height) with the centre in ship coordinates"""
    p=rm(n); f=fu(n); z1=z0+h; ROOMS.append((x0,x1,y0,y1,z0-.02,z1))
    for s,c,w,hh in doors: q=.32; ROOMS.append({'x-':(x0-q,x0,c-w/2,c+w/2),'x+':(x1,x1+q,c-w/2,c+w/2),'y-':(c-w/2,c+w/2,y0-q,y0),'y+':(c-w/2,c+w/2,y1,y1+q)}[s]+(z0-.02,z0+hh))
    if floor_: floor(p,x0,x1,y0,y1,z0,along,lane,fl)
    if ceil: ceiling(p,x0+cor*.0,x1-cor*.0,y0,y1,z1,along,lines,e,seed=seed,pitch=pitch,lampl=lampl)
    if not ceil:
        with p.look(((x0+x1)/2,(y0+y1)/2,z0+h/2)): p.grid(lambda u,v:(x0+(x1-x0)*u,y0+(y1-y0)*v,z1+.01),2,2,CK,smooth=False)
    for s,L,o,c0,sg in(('y+',x1-x0,(x0,y1,z0),x0,1),('y-',x1-x0,(x1,y0,z0),x1,-1),('x+',y1-y0,(x1,y1,z0),y1,-1),('x-',y1-y0,(x0,y0,z0),y0,1)):
        if s in skip: continue
        op=[((c-c0)*sg,w,hh) for q,c,w,hh in doors if q==s]; fr=[tuple(sorted(((a-c0)*sg,(b-c0)*sg))) for a,b in free.get(s,())]
        with wl(p,s,*o):
            with p.look(lambda c_:(c_.x,-3.,c_.z)) if 0 else p.at(): wall(p,L,h,op,seed*7+ord(s[0])+ord(s[1]),bay,fix=fix.get(s),cor=cor,low=low,up=up,free=fr,upm=upm)
            # tight shell behind everything
            wallrect(p,'y',.135,0,L,0,h,[(c,w,0,hh) for c,w,hh in op],CK,.02); col and wallrect(p,'y',.0,0,L,0,h,[(c,w,0,hh) for c,w,hh in op],None,.12,.12)
            for c,w,hh in op: p.box((c,.10,-.012),(w+.02,.42,.034),'steel',.006,1); [p.box((c+(i-3)*w/7.5,.0,.0062),(.05,.12,.002),YEL,0,rot=(0,0,.6)) for i in range(7)]
    corners(p,n,x0,x1,y0,y1,z0,z1,skip)
    if col: p.colbox(((x0+x1)/2,(y0+y1)/2,z1+.1),(x1-x0,y1-y0,.2))
    guide and glow(p,x0+.1,x1-.1,y0+.1,y1-.1,z0+.16,guide); return p,f
def door(n,ax,pos,c,z0,w=1.2,h=2.1,m=WH,auto=2.4,win=True,label=None,big=False):
    """sliding leaf: ribbed shell with a slit of glass, orange bar and number. Seals show when it shuts"""
    org=(pos,c,z0) if ax=='x' else (c,pos,z0); p=Part('A_door_'+n,origin=org,rot=(0,0,-pi/2 if ax=='x' else 0)); DOORS.append((p,ax,w,auto))
    if win: gx=w*.5-.16; p.box((0,0,h*.29),(w,.07,h*.58),m,.012,1); p.box((0,0,h*.93),(w,.07,h*.14),m,.012,1); p.box((-gx/2-.08 if 0 else -(w/2-(w-gx)/4),0,h*.72),((w-gx)/2,.07,h*.28),m,.008,1); p.box((w/2-(w-gx)/4,0,h*.72),((w-gx)/2,.07,h*.28),m,.008,1); p.box((0,0,h*.72),(gx,.016,h*.28),'GLASS_door',0)
    else: p.box((0,0,h/2),(w,.07,h),m,.012,1)
    for s in(-1,1):
        p.box((0,s*.040,h*.30),(w*.78,.014,h*.40),WG,.010,1); [p.box((0,s*.048,h*(.16+.07*i)),(w*.66,.008,.022),BG,.004,1) for i in range(5)]; p.box((0,s*.0405,h*.545),(w-.02,.012,.060),CH,.004,1); p.box((0,s*.048,h*.545),(w-.02,.003,.020),ORG,0); p.box((s*0+w/2-.10,s*.05,1.08),(.03,.03,.30),'steel',.008,1); p.box((0,s*.037,h-.04),(w-.02,.010,.03),'rubber',.002,1)
        if win: [p.box((q*(gx/2+.012),s*.039,h*.72),(.024,.012,h*.28+.03),CH,.004,1) for q in(-1,1)]; [p.box((0,s*.039,h*.72+q*(h*.14+.004)),(gx+.04,.012,.024),CH,.004,1) for q in(-1,1)]
        if label:
            with p.at(rz=0 if s<0 else pi): p.box((0,-.0385,h*.91),(w*.62,.002,w*.62*.195),'DECAL_'+label,0,uvr=(0,0,1,1),face='-y')
    p.box((-w/2+.004,0,h/2),(.012,.075,h),'rubber',0); p.box((w/2-.004,0,h/2),(.012,.075,h),'rubber',0); return p
def finish_doors():
    out=[]
    for p,ax,w,auto in DOORS: o=p.build(); tag_door(o,ax,w,auto,1.9); out.append(o)
    return out
# ---------------------------------------------------------------- furniture that turns up in more than one room
def desk(p,x0,x1,d,z=.74,m=WG,top='PLAIN_2b3036_.38_0',legs=True): p.box(((x0+x1)/2,-d/2,z-.02),(x1-x0,d,.04),top,.012,3); p.box(((x0+x1)/2,-d+.012,z-.055),(x1-x0-.02,.02,.05),'steel',.004,1); p.box(((x0+x1)/2,-.10,z/2-.02),(x1-x0-.06,.18,z-.06),m,.01,1); legs and [p.box((x,-d*.55,z/2-.02),(.05,d*.86,z-.05),CH,.01,1) for x in(x0+.05,x1-.05)]
def console(p,w,names,h=1.18,seed=1,wing=False,keys=True):
    """operator's desk against a wall frame: sloped key panel, two or three displays over it, a lit shelf underneath"""
    r=random.Random(seed); prof=[(0,0),(-.16,0),(-.16,.08),(-.42,.10),(-.60,.66),(-.66,.70),(-.66,.755),(-.30,.86),(-.22,.90),(-.10,1.42),(0,1.46)]
    q=p.poly(prof,WG,w,'x',.008); vs={v for f in q for v in f.verts}; bmesh.ops.translate(p.bm,verts=list(vs),vec=p.stack[-1].to_3x3()@V((-w/2,0,0)))
    for s in(-1,1): q=p.poly([(y*1.02-.005 if y else y,z*1.012) for y,z in prof],CH,.05,'x',.008); vs={v for f in q for v in f.verts}; bmesh.ops.translate(p.bm,verts=list(vs),vec=p.stack[-1].to_3x3()@V((s*w/2-.025,0,0)))
    a=atan2(.105,.36)
    if keys:
        with p.at(0,-.48,.812,rx=a): # panel of keys, faders, a ball
            p.box((0,0,.0),(w-.12,.32,.014),CK,.006,1); x=-w/2+.10; k=0
            while x<w/2-.22:
                t=k%5; k+=1
                if t==0: [p.box((x+.022+i*.040,-.09+j*.040,.014),(.030,.030,.014),r.choice(['PLAIN_d9d5c8_.5_0','PLAIN_9aa4ab_.5_0','PLAIN_d9d5c8_.5_0',ORG,TEAL]),.004,1) for i in range(5) for j in range(5)]; x+=.24
                elif t==1: [(p.box((x+.02+i*.045,0,.008),(.010,.20,.004),'PLAIN_050607_.8_0',0),p.box((x+.02+i*.045,r.uniform(-.07,.07),.020),(.026,.036,.022),'PLAIN_16181b_.5_0' if i%2 else ORG,.004,1)) for i in range(4)]; x+=.21
                elif t==2: [p.cyl((x+.03+i*.065,-.06+j*.12,.018),.020,.026,'PLAIN_16181b_.45_0',14,'z',.004) for i in range(3) for j in range(2)]; [p.box((x+.03+i*.065,-.06+j*.12+.012,.032),(.003,.014,.002),'PLAIN_e8e4d8_.5_0',0) for i in range(3) for j in range(2)]; x+=.22
                elif t==3: p.box((x+.09,0,.010),(.17,.24,.010),'SCR_pad',0,uvr=(0,0,1,1),face='+z'); x+=.21
                else: p.lathe([(.05,0),(.052,.012),(.038,.018)],CH,20,c=(x+.06,-.03,.008)); p.lathe([(.034,.012),(.028,.030),(.016,.040),(0,.043)],'PLAIN_7a1f16_.25_0',18,c=(x+.06,-.03,.008)); [p.box((x+.03+i*.03,.09,.012),(.022,.030,.012),'PLAIN_d9d5c8_.5_0',.003,1) for i in range(3)]; x+=.14
        p.box((0,-.655,.735),(w-.08,.02,.020),LB,0)
    b=atan2(.12,.52); n=len(names); sw=(w-.14)/n
    for i,nm in enumerate(names):
        SCREENS.append(nm)
        with p.at(-w/2+.07+sw*(i+.5),-.165,1.165,rx=-b): hh=min(.46,(sw-.05)*.62); scr(p,(0,-.035,0),min(sw-.06,hh/.5625),min(hh,(sw-.06)*.5625) if 0 else hh,nm,bez=.022,m=CK)
def chair(n,c,rz=0,m=PAD2,high=True,pads=(-1,1)):
    """swivel seat on a floor rail: shell, five cushions, harness, arms with a pad each"""
    p=Part(n) if isinstance(n,str) else n
    if isinstance(n,str) and c==(0,0,0): p.twin=(m,high,tuple(pads))
    with p.at(*c,rz=rz):
        p.lathe([(.30,0),(.30,.02),(.10,.05),(.055,.07),(.055,.34),(.12,.40)],'darkmetal',24); p.box((0,.02,.43),(.52,.54,.07),CH,.03,3)
        g=lambda cx,cy,cz,w,d,h,rx=0.: p.box((cx,cy,cz),(w,d,h),m,min(w,d,h)*.38,3,rot=(rx,0,0))
        g(0,.13,.50,.46,.24,.11); g(0,-.10,.50,.46,.24,.12); [g(s*.225,.02,.525,.07,.46,.12) for s in(-1,1)]
        with p.at(0,-.24,.50,rx=.17):
            p.box((0,-.055,.42),(.54,.06,.92 if high else .62),WG,.028,3); g(0,.01,.14,.44,.09,.22); g(0,.012,.37,.44,.09,.22); g(0,.0,.58,.40,.085,.17); [g(s*.225,.035,.34,.06,.12,.56) for s in(-1,1)]
            if high: g(0,.01,.81,.30,.10,.19); [g(s*.17,.04,.81,.05,.12,.17) for s in(-1,1)]
            for s in(-1,1): p.tube([(s*.085,.06,.74 if high else .6),(s*.10,.075,.50),(s*.09,.075,.26),(s*.05,.10,.06)],.014,'PLAIN_9c3a1c_.85_0',6,smoothn=4); p.box((s*.10,.075,.44),(.05,.022,.05),'steel',.006,1)
        p.cyl((0,-.09,.585),.04,.03,'steel',16,'z',.006)
        for s in(-1,1): p.box((s*.33,.02,.68),(.085,.42,.045),CH,.018,3); p.box((s*.33,.02,.705),(.075,.34,.02),'PLAIN_24282d_.7_0',.008,1); p.box((s*.32,-.12,.55),(.04,.10,.24),'darkmetal',.012,1); s in pads and p.box((s*.33,.205,.712),(.07,.09,.012),'SCR_pad',0,uvr=(0,0,1,1),face='+z')
    return p
def crate(p,c,d,m='PLAIN_7d8790_.55_0',rz=0,lab=None):
    with p.at(*c,rz=rz):
        w,q,h=d; p.box((0,0,h/2),(w,q,h),m,.025,3); [p.box((s*(w/2-.03),0,h/2),(.05,q+.02,h+.012),CH,.008,1) for s in(-1,1)]; p.box((0,0,h*.80),(w+.006,q+.014,.014),CK,0); [p.box((s*w*.24,-q/2-.012,h*.78),(.06,.024,.07),'steel',.006,1) for s in(-1,1)]; [p.tube([(s*(w/2+.005),-.10,h*.55),(s*(w/2+.045),-.08,h*.55),(s*(w/2+.045),.08,h*.55),(s*(w/2+.005),.10,h*.55)],.009,'steel',6) for s in(-1,1)]
        lab and p.box((0,-q/2-.0145,h*.42),(min(w*.7,.5),.002,min(w*.7,.5)*.195),'DECAL_'+lab,0,uvr=(0,0,1,1),face='-y')
def straps(p,x0,x1,y,z,m='PLAIN_c08a2a_.8_0'): p.box(((x0+x1)/2,y,z),(x1-x0,.004,.045),m,0); p.box(((x0+x1)/2+.1,y-.01,z),(.08,.02,.06),'steel',.005,1)
def handles(p,P,r=.018,m='paint#d6a52c'): p.tube(P,r,m,9)
def smooth_all(): orient_all(); weigh([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('COL')])
def bake_two(A,U,name,size=2048,spp=int(os.environ.get('SPP',192)),vs=int(os.environ.get('VSPP',128))):
    """set B first (it takes the place of daylight), then set A"""
    for m in bpy.data.materials: m['set']='B' if m.name in GSET else 'A'
    bake_lit(A,U,name,size,(('day',0.,'B'),('lamp',0.,'A')),samples=spp,vsamples=vs,surf=True)
def shed(lim=.55,big=1.6):
    """small loose pieces leave the walls for the furniture of the same room: they carry their light in their corners, which frees the light map for what is large"""
    for R in list(PARTS):
        n=R.name[2:]; F=next((x for x in FURN if x.name=='F_'+n),None) or fu(n); bm=R.bm; bm.verts.ensure_lookup_table(); bm.faces.ensure_lookup_table(); bm.verts.index_update(); seen=bytearray(len(bm.verts)); mv=0; fixR=bm.faces.layers.int.get('fix'); mm={}; kill=[]
        for v0 in bm.verts:
            if seen[v0.index]: continue
            seen[v0.index]=1; st=[v0]; vs=[v0]; ok=True; lo=[1e9]*3; hi=[-1e9]*3
            while st:
                v=st.pop(); c=v.co
                for i in(0,1,2):
                    x=c[i]
                    if x<lo[i]: lo[i]=x
                    if x>hi[i]: hi[i]=x
                for e in v.link_edges:
                    if ok and e.calc_length()>lim: ok=False
                    o=e.other_vert(v)
                    if not seen[o.index]: seen[o.index]=1; st.append(o); vs.append(o)
            if not ok or max(hi[i]-lo[i] for i in(0,1,2))>big: continue
            fs={f for v in vs for f in v.link_faces}; new={}
            for v in vs: new[v]=F.bm.verts.new(v.co)
            fixF=F.bm.faces.layers.int['fix']; bvF=F.bm.faces.layers.int['bv']; bvR=bm.faces.layers.int['bv']
            for f in fs:
                try: g=F.bm.faces.new([new[v] for v in f.verts])
                except ValueError: continue
                k=mm.get(f.material_index)
                if k is None: k=mm[f.material_index]=F.mi(R.mats[f.material_index])
                g.material_index=k; g.smooth=f.smooth
                g[fixF]=f[fixR]; g[bvF]=f[bvR]
                for a,b in zip(f.loops,g.loops): b[F.uv].uv=a[R.uv].uv
            kill+=vs; mv+=1
        for v in kill: bm.verts.remove(v)
        print('EXPORT shed',n,mv,len(kill),'left',len(bm.verts))
def build_all():
    [L.remove(p) for L in(PARTS,FURN) for p in L[:] if not len(p.bm.faces)]
    return [p.build() for p in PARTS],[p.build() for p in FURN]
TW={}
def build_seats(L):
    """seats of one kind share a single mesh. Those with something added stay on their own"""
    out=[]
    for p in L:
        t=getattr(p,'twin',None); k=(t,len(p.bm.faces)) if t else None
        if k and k in TW: o=bpy.data.objects.new(p.name,TW[k].data); bpy.context.scene.collection.objects.link(o); o.location=p.origin; o.rotation_euler=p.rot; p.bm.free()
        else:
            o=p.build()
            if k: TW[k]=o
        out.append(o)
    return out
