"""SOLSTICE, rooms forward of the pressure wall at y 14: spine, bridge, astrometry, field operations, both stairs, both locks, ring access.
python sola.py [bake] [shot vX]"""
from solkit import *
import solkit as K_
reset(); M0=-1.6; UP=2.4; LOW=-5.8
scrn=lambda nm:(lambda p,a,b,c,d,r=None:m_screen(p,a,b,c,d,nm))
fx=lambda f,**k:(lambda p,a,b,c,d,r=None:f(p,a,b,c,d,**k,r=r))
# ================================================================ spine: two lengths of it, parted by the pressure wall at y 34
def spine(n,y0,y1,doors,seed,fix={},holds=True):
    p,f=cell(n,-1.6,1.6,y0,y1,M0,2.9,doors,seed,'y',30,1,1.5,fix,cor=.46,bay=1.45,pitch=1.45,lampl=1.0,low=[m_plain,m_split,m_vent,m_locker,m_pipes,m_locker,m_plain],up=[m_plain,m_split,m_pad,m_vent,m_breaker,m_plain,m_split,m_com],guide=4)
    cable(p,(-.86,y0+.1),(-.86,y1-.1),M0+2.9-.30,6,.24,seed); cable(p,(.86,y0+.1),(.86,y1-.1),M0+2.9-.30,5,.24,seed+1)
    for s in(-1,1): # a pipe with couplings and valves along each knee
        x=s*1.02; p.tube([(x,y0+.05,1.02),(x,y1-.05,1.02)],.034,['PLAIN_a7b0b8_.35_0','PLAIN_c5763a_.4_0'][s>0],10); y=y0+.9
        while y<y1-.6: p.cyl((x,y,1.02),.050,.09,'steel',14,'y',.008); y+=2.9
    k=int((y1-y0)/3.2) # arrows let into the deck, bow and stern
    for i in range(k): y=y0+(i+.5)*(y1-y0)/k; [p.poly([(sx*.38+q*.0,y+.10*d),(sx*.38-.055,y-.04*d),(sx*.38+.055,y-.04*d)],'EMIT_9fd4ff_3',.003) for sx,d,q in((1,1,0),(-1,-1,0))]; bmesh.ops.translate(p.bm,verts=list({v for F_ in list(p.bm.faces)[-10:] for v in F_.verts}),vec=(0,0,M0+.004))
    return p,f
def frnum(p,x,y,z,ax,t,s=1): p.box((x,y,z),(.003,.30,.0585) if ax=='x' else (.30,.003,.0585),'DECAL_'+t+'^',0,uvr=(0,0,1,1),face=('+x' if s>0 else '-x') if ax=='x' else ('+y' if s>0 else '-y'))
SA,FA=spine('spa',34.15,49.85,[('y+',0,1.3,2.1),('x-',43.5,1.2,2.1),('x+',39.3,1.2,2.1),('y-',0,1.5,2.1)],11)
SB,FB=spine('spb',14.15,33.85,[('y+',0,1.5,2.1),('x-',31.,1.3,2.1),('x+',31.,1.3,2.1),('x-',22.5,1.2,2.1),('x+',16.6-.0,1.2,2.1),('y-',0,1.5,2.1)],12)
for a,ax,x,y in(('astro','y',50.,0),('spm','y',34.,0),('spf','y',14.,0)): door(a,'y',x,y,M0,1.3 if a=='astro' else 1.5,2.1,label={'astro':'ASTROMETRY','spm':'PRESSURE 34','spf':'PRESSURE 14'}[a],m=WH if a=='astro' else 'cabin#d7a24a')
door('ops','x',-1.75,43.5,M0,label='FIELD OPS'); door('stf','x',1.75,39.3,M0,label='BRIDGE STAIR'); door('lockp','x',-1.75,31.,M0,1.3,label='PORT LOCK'); door('locks','x',1.75,31.,M0,1.3,label='SUIT LOCK'); door('ringl','x',-1.75,22.5,M0,label='RING ACCESS'); door('stl','x',1.75,16.6,M0,label='LOWER DECK')
# ================================================================ stairs
def stairs(p,x0,x1,ya,za,yb,zb,m='tread#aab2ba'):
    """steps from (ya,za) to (yb,zb) with stringers, nosings that glow and two rails"""
    n=max(2,round(abs(zb-za)/.195)); d=(yb-ya)/n; h=(zb-za)/n
    for i in range(n): # tread i lies at za+h*(i+1)
        y=ya+d*(i+.5); z=za+h*(i+1) if h>0 else za+h*i; p.box(((x0+x1)/2,y,z-.02),(x1-x0-.10,abs(d)+.02,.04),m,.004,1); e=y-d/2 if h>0 else y+d/2; q=1 if d>0 else -1; ed=e+(.012*q if h>0 else -.012*q); p.box(((x0+x1)/2,ed,z-.012),(x1-x0-.12,.024,.026),YEL,.003,1); p.box(((x0+x1)/2,ed-(.013*q if h>0 else -.013*q),z-.030),(x1-x0-.3,.004,.008),LB,0); p.colbox(((x0+x1)/2,y,z-.12),(x1-x0,abs(d)+.02,.24))
    L=hypot(yb-ya,zb-za); a=atan2(zb-za,yb-ya)
    for x in(x0+.04,x1-.04): p.box((x,(ya+yb)/2,(za+zb)/2+.02),(.06,L+.1,.34),CH,.01,1,rot=(a,0,0) if d>0 else (a,0,0))
    for x in(x0+.05,x1-.05): p.tube([(x,ya,za+.95),(x,ya+(yb-ya)*.5,(za+zb)/2+.95+abs(h)*.5),(x,yb,zb+.95)],.021,'steel',10); [p.tube([(x,ya+(yb-ya)*t,za+(zb-za)*t+.05),(x,ya+(yb-ya)*t,za+(zb-za)*t+.95)],.015,'steel',8) for t in(.02,.26,.5,.74,.98)]; p.tube([(x,ya,za+.5),(x,yb,zb+.5)],.012,'steel',8)
def well(n,x0,x1,y0,y1,z0,h,doors,seed,plat,**k):
    p,f=cell(n,x0,x1,y0,y1,z0,h,doors,seed,'y',30,1,cor=.40,floor_=False,**k); return p,f
# up to the bridge. Doors at two levels: the wall towards the spine starts at the main deck, the one to the bridge has its door 4 m up
p,f=rm('stf'),fu('stf'); X0,X1,Y0,Y1=1.9,6.4,38.,49.85; H=6.6; ROOMS+=[(X0,X1,Y0,Y1,M0-.02,M0+H)]
floor(p,X0,X1,Y0,46.,M0,'y',1.4); floor(p,X0,X1,46.,Y1,UP,'y',1.4); p.box(((X0+X1)/2,45.99,UP-.14),(X1-X0,.10,.28),CH,.01,1); p.box(((X0+X1)/2,45.93,UP-.05),(X1-X0,.03,.10),YEL,.004,1)
ceiling(p,X0,X1,Y0,Y1,M0+H,'y',1,46,seed=4,pitch=2.4)
corners(p,'stf',X0,X1,Y0,Y1,M0,M0+H)
# below the landing: the deck goes on to the wall, with a deck head of its own, a lamp and the emergency stores
floor(p,X0,X1,46.,Y1,M0,'y',1.4); ceiling(p,X0,X1,46.05,Y1,UP-.27,'y',1,30,seed=8,pitch=1.9)
with wl(p,'y+',X0,Y1,M0): L=X1-X0; wall(p,L,UP-.27-M0,[],26,cor=.36,low=[m_locker,m_vent,m_locker],up=[m_breaker,m_plain,m_pipes]); wallrect(p,'y',.135,0,L,0,UP-M0-.02,[],CK,.02); wallrect(p,'y',.0,0,L,0,UP-M0-.02,[],None,.12,.12)
with wl(p,'y-',X1,Y0,M0): wall(p,X1-X0,H,[],21,1.5,cor=.4,fix={1:(None,scrn('SCR_sol_plan'))},upm=WH) if 0 else None
def tall(p,ax,x,y,z,L,H,ops,seed,z2=None,**k):
    """wall two storeys high: the ordinary one, a belt, and pads above"""
    with wl(p,ax,x,y,z): wall(p,L,2.9,ops,seed,cor=0,cove=False,ribs=True,**k); p.box((L/2,-.05,2.94),(L,.12,.10),CH,.012,2); p.box((L/2,-.115,2.94),(L-.04,.006,.022),LB,0); n=max(1,round(L/1.3)); [m_pad(p,i*L/n+.05,(i+1)*L/n-.05,3.04,H-.06,PAD,None,.72) if (i+seed)%3 else m_plain(p,i*L/n+.05,(i+1)*L/n-.05,3.04,H-.06,WG) for i in range(n)]; [p.box((i*L/n,-.05,(3.0+H)/2),(.10,.14,H-3.0),CH,.01,2) for i in range(1,n)]; wallrect(p,'y',.135,0,L,0,H,[(c,w,0,hh) for c,w,hh in ops],CK,.02); wallrect(p,'y',.0,0,L,0,H,[(c,w,0,hh) for c,w,hh in ops],None,.12,.12)
tall(p,'x-',X0,Y0,M0,Y1-Y0,H,[(39.3-Y0,1.2,2.1)],22); tall(p,'x+',X1,Y1,M0,Y1-Y0,H,[],23); tall(p,'y-',X1,Y0,M0,X1-X0,H,[],24,fix={1:(None,scrn('SCR_sol_plan'))})
with wl(p,'y+',X0,Y1,UP): wall(p,X1-X0,H-4.0,[(4.15-X0,1.2,2.1)],25,cor=.3); wallrect(p,'y',.135,0,X1-X0,0,H-4.0,[(4.15-X0,1.2,0,2.1)],CK,.02); wallrect(p,'y',.0,0,X1-X0,0,H-4,[(4.15-X0,1.2,0,2.1)],None,.12,.12); p.box((4.15-X0,.10,-.012),(1.22,.42,.034),'steel',.006,1)
stairs(p,2.1,4.3,40.4,M0,46.,UP); glow(p,X0+.1,X1-.1,Y0+.1,40.4,M0+.16,5); glow(p,X0+.1,X1-.1,46.1,Y1-.1,UP+.16,5); [handles(p,[(4.40,45.95,UP),(4.40,45.95,UP+1.0),(X1-.12,45.95,UP+1.0),(X1-.12,45.95,UP)],.02,'steel'),p.tube([(4.40,45.95,UP+.52),(X1-.12,45.95,UP+.52)],.013,'steel',8)]; p.colbox(((4.40+X1)/2,45.95,UP+.5),(X1-4.4,.06,1.0))
m_r=random.Random(5); crate(f,(5.55,42.2,M0),(1.1,.8,.7),lab='SPARES 2'); crate(f,(5.6,43.3,M0),(.8,.8,.5),'PLAIN_a86a34_.55_0',.1); crate(f,(5.5,42.2,M0+.7),(.8,.6,.45),'PLAIN_5d7f86_.55_0',-.1,'FILTERS'); straps(f,5.0,6.1,41.78,M0+.5)
crate(f,(2.75,48.9,M0),(1.1,1.2,.8),lab='EMERGENCY 1'); crate(f,(2.75,48.9,M0+.8),(.9,.9,.5),'PLAIN_a86a34_.55_0',.06,'SEAL KITS'); crate(f,(2.6,47.5,M0),(.8,.9,.7),'PLAIN_5d7f86_.55_0',-.04,'LAMPS'); crate(f,(5.7,48.9,M0),(1.0,1.2,1.0),lab='EMERGENCY 2'); [f.lathe([(0,0),(.14,0),(.15,.03),(.15,1.05),(.09,1.20),(.035,1.22),(.035,1.30)],['PLAIN_d9d5c8_.5_0',TEAL,'PLAIN_a86a34_.5_0'][i],20,c=(6.12,47.95-.38*i,M0)) for i in range(3)]; f.box((6.28,47.57,M0+.72),(.03,1.2,.06),'steel',.006,1)
door('bridge','y',50.,4.15,UP,label='BRIDGE')
# down to the stores
p,f=rm('stl'),fu('stl'); X0,X1,Y0,Y1=1.9,6.5,9.4,17.6; H=7.0; ROOMS+=[(X0,X1,Y0,Y1,LOW-.02,LOW+H)]
floor(p,X0,X1,Y0,Y1,LOW,'y',1.4); floor(p,X0,X1,15.75,Y1,M0,'y',1.3); p.box(((X0+X1)/2,15.77,M0-.12),(X1-X0,.08,.24),CH,.01,1); ceiling(p,X0,X1,Y0,Y1,LOW+H,'y',1,46,seed=6,pitch=2.4)
corners(p,'stl',X0,X1,Y0,Y1,LOW,LOW+H)
tall(p,'x+',X1,Y1,LOW,Y1-Y0,H,[],31); tall(p,'y+',X0,Y1,LOW,X1-X0,H,[],33)
with wl(p,'x-',X0,Y0,LOW): # door high up on this side
    L=Y1-Y0; c=16.6-Y0; wall(p,L,2.9,[],34,cor=0,cove=False); n=5; [m_pad(p,i*L/n+.05,(i+1)*L/n-.05,3.04,H-.06,PAD,None,.72) for i in range(n) if (i+1)*L/n<c-.6]; [p.box((i*L/n,-.05,(3.0+H)/2),(.10,.14,H-3.0),CH,.01,2) for i in range(1,n)]; p.box((L/2,-.05,2.94),(L,.12,.10),CH,.012,2); frame(p,c,1.2,0,H,0) if 0 else None; wallrect(p,'y',.135,0,L,0,H,[(c,1.2,4.2,6.3)],CK,.02); wallrect(p,'y',.0,0,L,0,H,[(c,1.2,4.2,6.3)],None,.12,.12)
    with p.at(0,0,4.2): frame(p,c,1.2,2.1,2.8,0); plate(p,c-.7,c+.7,2.2,2.74,WH); p.box((c,.10,-.012),(1.22,.42,.034),'steel',.006,1)
    plate(p,c-1.0,c-.62-.10,4.3,H-.06,WG)
with wl(p,'y-',X1,Y0,LOW): L=X1-X0; wall(p,L,2.9,[(X1-4.2,1.3,2.1)],35,cor=0,cove=False); m_pad(p,.05,L-.05,3.04,H-.06,PAD,None,.72); wallrect(p,'y',.135,0,L,0,H,[(X1-4.2,1.3,0,2.1)],CK,.02); wallrect(p,'y',.0,0,L,0,H,[(X1-4.2,1.3,0,2.1)],None,.12,.12); p.box((X1-4.2,.10,-.012),(1.3,.42,.034),'steel',.006,1)
stairs(p,2.1,4.3,15.75,M0,10.9-.45,LOW+.195); [p.tube([(4.40,15.80,M0+z),(X1-.12,15.80,M0+z)],r_,'steel',9) for z,r_ in((1.0,.02),(.52,.013))]; [p.tube([(x,15.80,M0),(x,15.80,M0+1.0)],.017,'steel',8) for x in(4.40,5.4,X1-.12)]; p.colbox(((4.40+X1)/2,15.80,M0+.5),(X1-4.4,.06,1.0)); glow(p,X0+.1,X1-.1,Y0+.1,Y1-.1,LOW+.16,5)
crate(f,(5.7,12.4,LOW),(1.0,1.2,.8),lab='RATIONS 14'); crate(f,(5.75,12.3,LOW+.8),(.8,.9,.5),'PLAIN_a86a34_.55_0',.08,'TOOLS'); crate(f,(5.8,13.7,LOW),(.8,.8,.8),'PLAIN_5d7f86_.55_0'); [f.lathe([(0,0),(.16,0),(.17,.03),(.17,1.15),(.10,1.32),(.04,1.34),(.04,1.42)],['PLAIN_d9d5c8_.5_0',TEAL,'PLAIN_a86a34_.5_0'][i%3],20,c=(5.35+.42*i,15.0,LOW)) for i in range(3)]; f.box((5.75,15.15,LOW+.7),(1.4,.03,.06),'steel',.006,1)
# ================================================================ astrometry
STAR='SCR_sol_map'
p,f=cell('astro',-6.5,6.5,50.15,63.,M0,3.1,[('y-',0,1.3,2.1)],41,'y',26,2,cor=.40,skip='y+',fix={'x-':{2:(None,scrn('SCR_sol_route')),5:(None,scrn('SCR_sol_binary'))},'x+':{2:(None,scrn('SCR_sol_target')),5:(None,scrn('SCR_sol_transfer'))}},free={'x-':[(52,60)],'x+':[(52,60)]},up=[m_plain,m_pad,m_split,m_pad])
# the wall towards the bow is one bent display from deck head to desk height
R_=9.2; an=atan2(5.9,7.0); f.grid(lambda u,v:(R_*sin((u-.5)*2*an)*.98,54.05+R_*cos((u-.5)*2*an)*.93,M0+.62+2.12*v),48,2,STAR,uvfn=lambda u,v:(u,v)); SCREENS.append(STAR)
for z,h,m in((M0+.56,.12,CH),(M0+2.80,.12,CH)): p.grid(lambda u,v:(R_*sin((u-.5)*2*an)*.98,54.05+R_*cos((u-.5)*2*an)*.93-.06+.0*v,z-h/2+h*v),48,1,m); p.grid(lambda u,v:(R_*sin((u-.5)*2*an)*.98,54.05+R_*cos((u-.5)*2*an)*.93-.06+.30*v,z+(h/2 if z<M0+1 else -h/2)),48,1,m)
p.grid(lambda u,v:(R_*sin((u-.5)*2*an)*.98,54.05+R_*cos((u-.5)*2*an)*.93-.02,M0+.52*v),48,1,WG); p.grid(lambda u,v:(R_*sin((u-.5)*2*an)*.98,54.05+R_*cos((u-.5)*2*an)*.93-.05,M0+.10+.02*v),48,1,LB); p.grid(lambda u,v:(R_*sin((u-.5)*2*an)*.98,54.05+R_*cos((u-.5)*2*an)*.93+.02,M0+2.80+.32*v),48,1,WG)
for i in range(13): a=(i/12-.5)*2*an; p.box((R_*sin(a)*.98,54.05+R_*cos(a)*.93-.045,M0+.27),(.05,.05,.52),CH,.008,1,rot=(0,0,-a))
[p.colbox((R_*sin(a)*.98,54.05+R_*cos(a)*.93+.10,M0+1.55),(1.35,.2,3.1),rot=(0,0,-a)) for a in[(i/9-.5)*2*an for i in range(10)]]
# between the ends of the display and the side walls: a closed corner post with a vent and a light line
for sd in(-1,1):
    x0_,y_=5.72,54.05+R_*cos(an)*.93+.02; xc=sd*(x0_+6.5)/2; w_=6.5-x0_; p.box((xc,y_+.03,M0+1.55),(w_,.06,3.1),WG,.006,1); p.box((sd*x0_,y_-.03,M0+1.55),(.09,.12,3.1),CH,.012,2); p.box((sd*6.44,y_-.03,M0+1.55),(.09,.12,3.1),CH,.012,2); p.box((sd*(x0_+.075),y_-.004,M0+1.70),(.014,.01,2.1),LB,0)
    p.box((xc+sd*.03,y_-.008,M0+1.72),(.46,.016,1.5),WH,.006,1); [p.box((xc+sd*.03,y_-.018,M0+.30+.045*i),(.44,.022,.014),'darkmetal',0,1,rot=(.5,0,0)) for i in range(11)]; [p.box((xc+sd*.03,y_-.010,M0+zz),(.48,.02,.03),CH,.004,1) for zz in(.94,2.50)]
    p.colbox((xc,y_+.05,M0+1.55),(w_,.2,3.1))
# chart table with its projector
p.lathe([(.86,0),(.86,.06),(.62,.10),(.52,.18),(.52,.62),(.70,.74),(1.12,.80),(1.18,.83),(1.18,.90),(1.12,.93),(.98,.93)],CH,48,c=(0,57.2,M0)); p.lathe([(.98,.925),(.94,.915),(0,.915)],'PLAIN_0a0d12_.08_0',48,c=(0,57.2,M0),cap=False); p.torus((0,57.2,M0+.934),1.05,.016,LB,56,6); p.torus((0,57.2,M0+.930),.40,.010,LB,40,5); [p.box((.80*cos(a),57.2+.80*sin(a),M0+.45),(.05,.34,.5),WG,.012,2,rot=(0,0,a)) for a in[i*pi/3 for i in range(6)]]; [p.box((1.08*cos(a),57.2+1.08*sin(a),M0+.945),(.11,.22,.014),'SCR_pad',0,uvr=(0,0,1,1),face='+z',rot=(0,0,a)) for a in[i*pi/2+pi/4 for i in range(4)]]
p.lathe([(1.0,0),(1.0,-.10),(.90,-.16),(.30,-.18),(.24,-.30),(0,-.31)],CH,40,c=(0,57.2,M0+3.1)); p.torus((0,57.2,M0+2.97),.95,.012,LB,48,5); [p.cyl((.6*cos(a),57.2+.6*sin(a),M0+2.90),.05,.06,'PLAIN_0a0d12_.08_0',14) for a in[i*pi/3 for i in range(6)]]
CH_=[]
for sd in(-1,1):
    for y,nm in((53.6,('SCR_sol_eph','SCR_sol_orbit')),(56.9,('SCR_sol_dist','SCR_sol_margin'))):
        with wl(f,'x-' if sd<0 else 'x+',sd*6.42,y,M0): console(f,2.5,nm,seed=int(y)+sd)
        CH_.append(chair(f'A_seat_as{len(CH_)}',(0,0,0))); CH_[-1].origin=V((sd*5.0,y,M0)); CH_[-1].rot=(0,0,-sd*pi/2)
# brass orrery on a shelf by the door: somebody's own
with f.at(-4.3,50.62,M0): f.box((0,0,.42),(.9,.5,.84),WG,.02,2); f.box((0,0,.86),(.96,.56,.04),CH,.01,2); f.lathe([(.15,.88),(.15,.90),(.03,.93),(.018,1.05),(.018,1.38)],'brass',20); [f.torus((0,0,z),r,.004,'brass',40,5) for r,z in((.12,1.10),(.19,1.16),(.27,1.22),(.36,1.28))]; [f.lathe([(q*sin(pi*i/8),-q*cos(pi*i/8)) for i in range(9)],m,14,c=(r*cos(a),r*sin(a),z)) for r,z,a,q,m in((.12,1.10,.6,.018,'PLAIN_16244a_.3_0'),(.19,1.16,2.2,.026,'PLAIN_c9b8d4_.3_0'),(.27,1.22,4.0,.023,'PLAIN_1f93b0_.3_0'),(.36,1.28,5.3,.018,'PLAIN_dfe3f2_.3_0'))]; [f.lathe([(q*sin(pi*i/8),-q*cos(pi*i/8)) for i in range(9)],'PLAIN_d2622a_.35_0',16,c=(x,0,1.02+z)) for x,q,z in((-.035,.030,.42),(.045,.020,.42))]
# ================================================================ field operations
p,f=cell('ops',-8.2,-1.9,38.,49.,M0,3.0,[('x+',43.5,1.2,2.1)],51,'y',28,2,cor=.40,fix={'x+':{1:(None,scrn('SCR_sol_env')),6:(None,scrn('SCR_sol_sym'))},'y+':{1:(None,scrn('SCR_sol_strain')),3:(None,scrn('SCR_sol_path'))}},free={'x-':[(38.6,48.4)],'y+':[(-7,-3)]})
f.grid(lambda u,v:(-8.02+.10*sin(u*pi),39.4+6.4*0+8.2*u,M0+1.42+1.12*v),20,1,'SCR_sol_field',uvfn=lambda u,v:(1-u,v)) if 0 else None
with wl(f,'x-',-8.12,43.5,M0): # wall display over a run of three desks
    f.box((0,-.05,2.02),(5.2,.08,1.30),CK,.02,2); f.box((0,-.095,2.02),(5.0,.006,1.17),'SCR_sol_field',0,uvr=(0,0,1,1),face='-y'); SCREENS.append('SCR_sol_field'); [f.box((0,-.10,2.02+s*.62),(5.1,.02,.03),LB if s<0 else CH,0) for s in(-1,1)]
for i,nm in enumerate((('SCR_sol_ringf','SCR_sol_stab'),('SCR_sol_warp','SCR_sol_env'),('SCR_sol_ringa','SCR_sol_stab'))):
    with wl(f,'x-',-6.75,40.3+3.2*i,M0): console(f,2.7,nm,seed=61+i)
    c=chair(f'A_seat_op{i}',(0,0,0)); c.origin=V((-5.35,40.3+3.2*i,M0)); c.rot=(0,0,pi/2); CH_.append(c)
# the ship in small on a plinth, with rings that light up like her own
with f.at(-3.1,40.0,M0):
    f.lathe([(.42,0),(.42,.05),(.34,.08),(.30,.80),(.40,.90),(.40,.94),(.0,.94)],WG,32); f.torus((0,0,.945),.37,.008,LB,40,5); f.cyl((0,0,1.02),.012,.16,'steel',10); q=1/95.
    f.lathe([(0,-86*q),(7.6*q,-86*q),(6.4*q,-76*q),(9.7*q,-70*q),(9.7*q,-46*q),(13*q,-42*q),(13*q,10*q),(9.7*q,14*q),(9.7*q,36*q),(7*q,54*q),(0,76*q)],'PLAIN_e2e6e8_.3_0',28,'y',c=(0,0,1.24)); f.lathe([(0,-5*q),(14*q,-4.5*q),(23.4*q,-1.6*q),(23.4*q,-1.2*q),(17*q,1*q),(0,1*q)],'PLAIN_e2e6e8_.3_0',40,c=(0,57*q,1.24))
    for y in(22,-61): f.lathe([((30.5 if i in(0,3) else 36)*q,(y+(-6 if i<2 else 6))*q) for i in(0,1,2,3,0)],'PLAIN_dfe4e8_.3_0',56,'y',c=(0,0,1.24),cap=False); f.torus((0,(y+4.6)*q,1.24),35.6*q,.0022,REDP,56,5,'y'); f.torus((0,y*q,1.24),30.3*q,.0035,'EMIT_86ecff_3',56,5,'y'); [f.cyl((20*q*cos(a),y*q,1.24+20*q*sin(a)),.012,20*q,'PLAIN_dfe4e8_.3_0',8,'z',rot=(0,pi/2-a,0)) for a in(pi/2,7*pi/6,11*pi/6)]
    for s in(-1,1): [f.cyl((s*19*q,-15*q,1.24+z*5.1*q),4.6*q,42*q,'PLAIN_dfe4e8_.3_0',14,'y',.02) for z in(-1,1)]
desk(f,-4.9,-2.2,.7) if 0 else None
with wl(f,'y+',-5.6,48.92,M0): desk(f,-1.5,1.5,.75); f.box((-.9,-.35,.79),(.42,.30,.05),CH,.008,2); f.lathe([(.035,.74),(.040,.76),(.042,.84),(.036,.84),(.034,.765),(0,.76)],'PLAIN_c8622a_.4_0',18,c=(.4,-.4,0)); f.torus((.448,-.4,.80),.022,.005,'PLAIN_c8622a_.4_0',14,6,'y'); [f.box((.85+.03*i,-.30,.74+.012*i+.006),(.22,.30,.011),['PLAIN_d9d5c8_.7_0','PLAIN_9aa4ab_.7_0','PLAIN_2f4a5c_.7_0'][i],.001,rot=(0,0,.1*i)) for i in range(3)]; f.tube([(1.25,-.18,.74),(1.25,-.18,1.12),(1.15,-.30,1.22),(1.0,-.36,1.18)],.010,'steel',8,smoothn=4); f.lathe([(.03,.0),(.07,-.09)],CH,16,c=(1.0,-.36,1.19),rot=(.4,.3,0)); f.lathe([(0,-.05),(.045,-.075)],LA,12,c=(1.0,-.36,1.19),rot=(.4,.3,0))
c=chair('A_seat_op3',(0,0,0)); c.origin=V((-5.7,47.55,M0)); CH_.append(c)
# ================================================================ locks
def lock(n,sd,seed):
    s='x-' if sd<0 else 'x+'; o='x+' if sd<0 else 'x-'; xa,xb=(-8.7,-1.9) if sd<0 else (1.9,8.7); pc=K_.math.asin(-.38/NR)
    p,f=cell(n,xa,xb,28.5,33.5,M0,2.8,[(o,31.,1.3,2.1)],seed,'x',26,1,1.5,cor=.36,skip=s,fix={'y+':{0:(None,scrn('SCR_sol_lock')),3:(m_ext,m_com)} if sd<0 else {4:(None,scrn('SCR_sol_lock')),1:(m_ext,m_com)}},lampl=1.0)
    # outer bulkhead: flat wall with the lying oval in it, tunnel to the hull and the seal
    X=sd*8.7; PW,PL,PZ=2.42,3.7,-.38
    def hole(u,v):
        y,z=28.5+5*u,M0+2.8*v; w,l=PW/2,PL/2; q=max(0,abs(y-31.)-(l-w)); return None if hypot(z-PZ,q)<w else WG
    p.grid(lambda u,v:(X,28.5+5*u,M0+2.8*v),50,28,WG,smooth=False,mfn=hole,cut=True); ol=[(a,b) for a,b in rrect(PL,PW,PW/2,10)]
    def ov(k,x): return [(x,31.+a*k,PZ+b*k) for a,b in ol]
    n_=len(ol); NRx=lambda b:sqrt(NR*NR-(PZ+b)**2)
    p.grid(lambda u,v:(mixv(X,sd*(NRx(ol[int(round(u*n_))%n_][1])-.10),v),31.+ol[int(round(u*n_))%n_][0],PZ+ol[int(round(u*n_))%n_][1]),n_,3,WH,smooth=False); p.tube(ov(1.045,X-sd*.02),.07,CH,8,closed=True); p.tube(ov(1.10,X-sd*.02),.022,YEL,6,closed=True); p.tube([(sd*(NRx(b*.96)-.16),31.+a*.985,PZ+b*.96) for a,b in ol],.045,'rubber',8,closed=True); p.tube([(X+sd*.45,31.+a*.985,PZ+b*.985) for a,b in ol],.016,LB,6,closed=True)
    p.box((X+sd*.45,31.,M0+.005),(.92,2.6,.012),'steel',.002,1); p.colbox((X+sd*.45,31.,M0-.09),(1.2,3.6,.2)); [p.box((X+sd*.45,31+(i-5)*.24,M0+.0125),(.7,.05,.002),YEL,0) for i in range(11)]
    for q0,q1 in((28.5,29.15),(32.85,33.5)): p.colbox((X+sd*.45,(q0+q1)/2,M0+1.4),(.9,q1-q0,2.8))
    p.colbox((X+sd*.45,31.,1.1),(.9,5,.5)); p.box((X-sd*.05,31.,M0+2.62),(.06,1.5,.20),CK,.01,2); [p.box((X-sd*.085,31+(i-1)*.46,M0+2.62),(.012,.36,.11),['EMIT_2f9a62_1.5','EMIT_c08a2a_1','EMIT_a3180f_1'][i],.0) for i in range(3)]
    for y in(28.95,33.05): handles(p,[(X-sd*.02,y,M0+.7),(X-sd*.13,y,M0+.75),(X-sd*.13,y,M0+1.9),(X-sd*.02,y,M0+1.95)],.02)
    # pressure gauge and the lever that lets the air across
    with wl(f,s,X-sd*.02,33.05 if 0 else 29.0,M0): pass
    a=Part('S_lock_'+('p' if sd<0 else 's'),origin=(X-sd*.10,28.92,M0+1.32)); a.box((0,0,0),(.05,.12,.12),CH,.01,2); a.cyl((-sd*.03,0,0),.034,.03,REDP,18,'x',.004); SW.append(a)
    with p.at(X-sd*.03,28.92,M0+1.62): p.cyl((0,0,0),.085,.05,CH,24,'x',.008); p.cyl((-sd*.027,0,0),.072,.004,'PLAIN_e8e4d8_.5_0',24,'x'); p.box((-sd*.031,.015,.018),(.003,.055,.005),REDP,0,rot=(.8,0,0)); p.cyl((-sd*.032,0,0),.008,.006,CK,10,'x')
    return p,f
SW=[]
p,f=lock('lockp',-1,71)
for y,sg in((28.72,1),(33.28,-1)): # benches with nets over them
    f.box((-4.6,y,M0+.46),(2.2,.40,.06),PAD2,.02,3); [f.box((-4.6+i*.9,y,M0+.22),(.05,.34,.44),CH,.01,2) for i in(-1,0,1)]; f.box((-4.6,y,M0+.10),(2.1,.36,.03),'grate',0)
p,f=lock('locks',1,72)
for i in range(4): # suits hang here; the suits themselves are put in by the game
    x=2.75+1.15*i
    with wl(p,'y-',x,28.56,M0): p.box((0,-.02,1.12),(.98,.05,2.14),WG,.02,2); [p.box((s*.50,-.24,1.12),(.05,.48,2.14),CH,.012,2) for s in(-1,1)]; p.box((0,-.24,2.20),(1.05,.48,.06),CH,.012,2); p.box((0,-.24,.05),(1.05,.48,.10),CH,.012,2); p.box((0,-.05,1.55),(.55,.05,.12),PAD2,.02,3); p.box((0,-.455,2.20),(.7,.008,.022),LB,0); p.box((0,-.487,2.205),(.32,.003,.0625),f'DECAL_SUIT {i+1}^',0,uvr=(0,0,1,1),face='-y')
    empty(f'P_suit{i}',(x,28.86,M0+.10))
f.box((5.0,33.22,M0+.46),(3.0,.46,.06),PAD2,.02,3); [f.box((5.0+i*1.3,33.24,M0+.22),(.05,.38,.44),CH,.01,2) for i in(-1,0,1)]; [f.lathe([(.12,0),(.15,.06),(.155,.16),(.12,.25),(0,.29)],'PLAIN_e2e4e2_.3_0',20,c=(4.0+.5*i,33.24,M0+.49)) for i in range(3)]
# ================================================================ ring access: a lobby with weight, a ladder, a tube without
p,f=cell('ringl',-6.,-1.9,19.5,25.5,M0,3.4,[('x+',22.5,1.2,2.1)],81,'y',28,1,cor=.40,fix={'y+':{1:(None,scrn('SCR_sol_ringf'))},'x-':{1:(None,scrn('SCR_sol_ringa')),3:(m_breaker,m_pipes)},'y-':{0:(m_ext,m_com)}},ceil=False)
c0=(-4.4,22.,M0+3.4)
def lid_(u,v):
    x,y=-6+4.1*u,19.5+6*v; return None if hypot(x-c0[0],y-c0[1])<1.02 else WG
with p.look((-4,22,0)): p.grid(lambda u,v:(-6+4.1*u,19.5+6*v,M0+3.4),28,40,WG,smooth=False,mfn=lid_,cut=True)
[p.colbox(((a+b)/2,(c+d)/2,M0+3.5),(b-a,d-c,.2)) for a,b,c,d in((-6,-5.42,19.5,25.5),(-3.38,-1.9,19.5,25.5),(-5.42,-3.38,19.5,20.98),(-5.42,-3.38,23.02,25.5))]
for y in(20.3,24.7): p.box((-3.95,y,M0+3.35),(1.6,.42,.09),CH,.02,2); p.box((-3.95,y,M0+3.301),(1.5,.34,.008),LA,0); alight((-3.95,y,M0+3.26),40,1.5,.34)
p.torus((c0[0],c0[1],M0+3.39),1.06,.07,YEL,40,8); p.torus((c0[0],c0[1],M0+3.37),.99,.02,LB,40,6)
for s in(-1,1): p.tube([(-5.25,22+s*.26,M0+.1),(-5.25,22+s*.26,M0+3.9),(-5.2,22+s*.26,M0+5.4)],.024,'steel',9)
for i in range(16): p.tube([(-5.25,21.74,M0+.32+.30*i),(-5.25,22.26,M0+.32+.30*i)],.015,'steel',8)
[p.box((-5.6,22+s*.26,M0+z),(.72,.05,.05),'darkmetal',.01,1) for s in(-1,1) for z in(.6,2.0,3.0)]
name(p,0,0,'x') if 0 else None
p.box((-4.4,19.62,M0+2.62),(2.2,.02,.43),'DECAL_NO WEIGHT ABOVE THIS RING^',0,uvr=(0,0,1,1),face='+y'); crate(f,(-2.7,24.9,M0),(.9,.8,.6),lab='COIL TOOLS'); crate(f,(-2.75,20.1,M0),(.9,.7,.5),'PLAIN_a86a34_.55_0')
# the tube: up through the neck, along the strut, into the ring
T=rm('tube'); TF=fu('tube')
PT=[(-4.4,22.,1.8),(-4.4,22.,3.2),(-3.9,22.,4.9),(-2.4,22.,6.6),(-.7,22.,7.9),(0,22.,9.3),(0,22.,11.),(0,22.,16.),(0,22.,22.),(0,22.,28.),(0,22.,31.2)]
def crv(P,k):
    Q=[]; P=[V(q) for q in P]; n=len(P)
    for i in range(n-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]; Q+=[.5*((2*b)+(c-a)*(j/k)+(2*a-5*b+4*c-d)*(j/k)**2+(3*b-a-3*c+d)*(j/k)**3) for j in range(k)]
    return Q+[P[-1]]
CV=crv(PT,5); TR_=.94; ln=[0.]
for a,b in zip(CV,CV[1:]): ln.append(ln[-1]+(b-a).length)
def ring_at(i,r,n=24):
    d=(CV[min(i+1,len(CV)-1)]-CV[max(i-1,0)]).normalized(); e=V((0,1,0)); q=d.cross(e).normalized(); return [CV[i]+(e*cos(2*pi*j/n)+q*sin(2*pi*j/n))*r for j in range(n)],d,e,q
RG=[ring_at(i,TR_)[0] for i in range(len(CV))]
with T.look(lambda c:min(CV,key=lambda q:(q-V(c)).length)): T.grid(lambda u,v:tuple(RG[int(round(v*(len(CV)-1)))][int(round(u*24))%24]),24,len(CV)-1,None or WG,closed_u=True,mfn=lambda u,v:WH if int(u*24)%6 in(0,1,2) else PAD2 if int(u*24)%12<6 else WG)
acc=0.
for i in range(1,len(CV)-1):
    if ln[i]-acc<1.55: continue
    acc=ln[i]; P_,d,e,q=ring_at(i,TR_-.03); T.tube([tuple(x) for x in P_],.045,CH,7,closed=True); T.tube([tuple(x) for x in ring_at(i,TR_-.085)[0]],.012,LB if int(acc/1.55)%2 else LA,6,closed=True); alight(tuple(CV[i]),16 if int(acc/1.55)%2==0 else 0.01,.5,.5); alight(tuple(CV[i]),7,.5,.5,col=GCOL,s='B')
    for s in(-1,1): h=CV[i]+q*s*(TR_-.12)+d*.5; TF.tube([tuple(h-d*.22+q*s*.12),tuple(h-d*.18),tuple(h+d*.18),tuple(h+d*.22+q*s*.12)],.017,YEL,8)
for k_,m in((.9,'PLAIN_c5763a_.4_0'),(1.15,'PLAIN_a7b0b8_.35_0'),(1.35,'rubber')): T.tube([tuple(CV[i]+(ring_at(i,1)[2]*cos(k_)+ring_at(i,1)[3]*sin(k_))*(TR_-.06)) for i in range(len(CV))],.035,m,7)
# inside the ring: a gallery along the coils, sixty degrees to either side of the strut
G0,G1=pi/2-1.02,pi/2+1.02; RM=33.1; HW,HR_=1.25,1.15 # half width along the axis, half height along the radius
def gp(a,x,r): return (r*cos(a),22.+x,r*sin(a))
sec=[(-HW,-HR_+.35),(-HW,HR_-.35),(-HW+.35,HR_),(HW-.35,HR_),(HW,HR_-.35),(HW,-HR_+.35),(HW-.35,-HR_),(-HW+.35,-HR_)]
def sc(u): k=(u%1)*8; i=int(k); a,b=sec[i%8],sec[(i+1)%8]; t=k-i; return mixv(a[0],b[0],t),mixv(a[1],b[1],t)
def gm(u,v):
    a=G0+(G1-G0)*v; x,r=sc(u)
    if r<-HR_+.02 and hypot((a-pi/2)*(RM-HR_),x)<.93: return None # where the tube comes in
    i=int(u*8)%8; return (WG,CH,WH,CH,WG,CH,FL,CH)[i]
with T.look(lambda c:gp(atan2(c.z,c.x),0,RM)): T.grid(lambda u,v:(lambda a,q:gp(a,q[0],RM+q[1]))(G0+(G1-G0)*v,sc(u)),64,150,WG,mfn=gm,cut=True,smooth=False,closed_u=False)
for a in(G0,G1): q=[gp(a,x,RM+r) for x,r in sec]; F_=T.bm.faces.new([T.bm.verts.new(x) for x in q]); F_.material_index=T.mi(CH); s=1 if a==G0 else -1; T.lathe([(.62,0),(.62,.06),(.50,.09),(0,.09)],YEL,32,c=gp(a,0,RM),rot=(0,pi/2-a+(-pi/2 if s>0 else pi/2),0)); T.torus(gp(a+s*.0035,0,RM),.34,.022,REDP,28,7,rot=(0,pi/2-a+pi/2,0))
nb=26
for i in range(nb+1): # frames, coil housings, their plates and lamps
    a=G0+(G1-G0)*i/nb
    if hypot((a-pi/2)*32,0)>1.0: T.tube([gp(a,x*.985,RM+r*.985) for x,r in sec],.06,CH,6,closed=True)
    if i==nb: break
    b=a+(G1-G0)/nb/2; near=abs((b-pi/2)*32)<1.2
    with T.at(*gp(b,0,RM),ry=pi/2-b): # local z away from the hub, y along the ship
        for s in(-1,1):
            if i%2: T.lathe([(.30,0),(.42,.02),(.46,.12),(.40,.20),(.40,.30),(.30,.34),(0,.34)],'PLAIN_c5763a_.35_0' if i%4==1 else BG,28,c=(0,s*HW,.05),rot=(s*pi/2,0,0)); T.torus((0,s*(HW-.21),.05),.43,.012,'EMIT_86ecff_3',32,6,'y'); [T.tube([(x,s*(HW-.10),.55),(x,s*(HW-.05),.80)],.02,'rubber',7) for x in(-.18,0,.18)]
            else: T.box((0,s*(HW-.03),.05),(1.2,.08,1.0),WH,.02,2); T.box((0,s*(HW-.075),.18),(.7,.02,.45),CK,.01,2); T.box((0,s*(HW-.088),.18),(.62,.004,.35),'SCR_sol_coil',0,uvr=(0,0,1,1),face='-y' if s>0 else '+y'); [T.cyl((.35-.1*j,s*(HW-.08),-.22),.018,.02,[REDP,TEAL,ORG,'steel'][j],12,'y') for j in range(4)]
        T.box((0,0,HR_-.03),(1.0,.5,.05),CH,.01,2); T.box((0,0,HR_-.058),(.9,.36,.008),LA if i%2 else LB,0)
        if not near:
            T.box((0,0,-HR_+.012),(1.4,.9,.02),'grate',0); [T.box((0,s*.75,-HR_+.02),(1.45,.05,.03),YEL,.004,1) for s in(-1,1)]
        for s in(-1,1): TF.tube([(-.55,s*(HW-.10),-.62),(-.50,s*(HW-.20),-.62),(.50,s*(HW-.20),-.62),(.55,s*(HW-.10),-.62)],.018,YEL,8)
    i%2 and alight(gp(b,0,RM+HR_-.12),22,.9,.36,rot=(0,-(b-pi/2),0)); alight(gp(b,0,RM),7,.5,.5,col=GCOL,s='B') if i%2==0 else None
# ================================================================ the bridge
B=rm('bridge'); BF=fu('bridge'); OFF=.32; ZF=UP
fr=lambda s,t,o=OFF:front(s,t,o); bk=lambda sd,t,y,o=OFF:back(sd,t,y,o); TF0=.205
sv=lambda u:sin((u-.5)*pi)
def bm_(u,v): # skin above the panes
    t=mixv(TBROW,.985,v); s=sv(u); x,y,z=front(s,t); return None if eye(x,y,.10) else (WG if int(v*6)%2 else WH)
eyec=lambda c:(0,56,4.2)
with B.look((0,56,4.0)):
    B.grid(lambda u,v:fr(sv(u),mixv(TBROW,.985,v)),84,48,WG,mfn=bm_,cut=True); B.grid(lambda u,v:fr(sv(u),mixv(TF0,TSILL,v)),72,5,WG)
    for sd in(-1,1):
        def mm(u,v,sd=sd):
            t=mixv(TF0,.985,v); y=50.15+3.85*u; q=back(sd,t,y)
            if paneb(t,y): return None
            if t>TBROW and eye(q[0],y,.10): return None
            return WG if int(v*9)%2 else WH
        B.grid(lambda u,v:bk(sd,mixv(TF0,.985,v),50.15+3.85*u),16,60,WG,mfn=mm,cut=True)
    # depth of the panes: sill, brow, and the slanting ends
    B.grid(lambda u,v:fr(sv(u),TSILL,OFF*v),84,2,CH); B.grid(lambda u,v:fr(sv(u),TBROW,OFF*v),84,2,CH)
    for sd in(-1,1): B.grid(lambda u,v:bk(sd,TSILL+.012,50.4+3.6*u,OFF*v),10,2,CH); B.grid(lambda u,v:bk(sd,TBROW-.012,52.1+1.9*u,OFF*v),8,2,CH); B.grid(lambda u,v:bk(sd,mixv(TSILL+.012,TBROW-.012,u),50.4+u*1.7,OFF*v),8,2,CH)
B.tube([fr(sv(i/84),TSILL,OFF+.01) for i in range(85)],.045,CH,7); B.tube([fr(sv(i/84),TBROW,OFF+.02) for i in range(85)],.06,CH,7); B.tube([fr(sv(i/84),TBROW+.02,OFF+.075) for i in range(85)],.016,LB,6)
for sd in(-1,1): B.tube([bk(sd,TBROW+.02,50.2+3.8*i/10,OFF+.075) for i in range(11)],.016,LB,6); B.tube([bk(sd,TBROW,50.2+3.8*i/10,OFF+.02) for i in range(11)],.06,CH,7); B.tube([bk(sd,TSILL,50.2+3.8*i/10,OFF+.01) for i in range(11)],.045,CH,7)
def mull(s,o):
    sk=.05*(1 if s>0 else -1); a,b,c=(V(front(s,TSILL,o)),V(front(s-sk*.4,(TSILL+TBROW)/2,o)),V(front(s-sk,TBROW,o))); return [tuple(a*(1-u)*(1-2*u)+b*4*u*(1-u)+c*u*(2*u-1)) for u in[i/6 for i in range(7)]]
for s in(-.965,-.80,-.50,-.17,.17,.50,.80,.965):
    m0,m1=mull(s,.04),mull(s,OFF+.02); B.grid(lambda u,v:tuple(mixv(a,b,v) for a,b in zip(m0[int(round(u*6))],m1[int(round(u*6))])),6,1,CH); B.tube(m1,.055,CH,8); B.tube(mull(s,OFF+.075),.012,'rubber',6)
# eyes: collars round the upper panes
def eyepl(sd,a,g,off):
    (cx,cy),(ax,ay),L,Wd=EYE; l=hypot(ax,ay); ax,ay=-ax/l,ay/l; u=cos(a); w=sin(a); su=math.copysign(abs(u)**.8,u); ww=(1-su*su)**1.2*(1-.18*su)*math.copysign(1,w) if abs(u)<.99999 else 0.; U,Vv=su*(L+g),ww*(Wd+g)+(g*.5*math.copysign(1,w) if g and abs(u)<.98 else 0); x=cx+U*ax+Vv*ay; y=cy+U*ay-Vv*ax; lo,hi=TBROW,1.
    for _ in range(24):
        t=(lo+hi)/2; z,W_,Y=lev(t)
        if y>=54: a_=mixv(1.45,2.15,sst(.30,.60,t)); b_=mixv(1.12,2.0,sst(.30,.60,t)); X=W_*max(0,1-min(1,max(0,(y-54)/max(1e-6,Y-54)))**b_)**(1/a_)
        else: X=back(1,t,y)[0]
        if X>x: lo=t
        else: hi=t
    z=lev(lo)[0] if y>=54 else back(1,lo,y)[2]; return (sd*(x-off*.35),y-off*.2,z-off)
for sd in(-1,1): m=40; B.grid(lambda u,v:eyepl(sd,u*2*pi,.06,OFF*1.1*v),m,2,CH); B.tube([eyepl(sd,2*pi*i/m,.06,OFF*1.1) for i in range(m)],.045,CH,7,closed=True)
# frames of the shell, padding between them
for s in(-.92,-.62,-.32,0,.32,.62,.92): pts=[fr(s*(1-.0*i),mixv(TBROW,.97,i/14),OFF+.03) for i in range(15)]; [B.tube(q,.05,CH,7) for q in [[x for x in pts if not eye(x[0],x[1],.16)]] if len(q)>8] if s in(-.92,0,.92) else None
for y in(51.6,54.0):
    for sd in(-1,1): B.tube([bk(sd,mixv(TBROW,.985,i/16),y,OFF+.03) for i in range(17)],.055,CH,7); B.tube([bk(sd,mixv(TF0,TSILL-.0,i/4),y,OFF+.03) for i in range(5)],.055,CH,7)
# after bulkhead
with B.look((0,56,4)):
    def rb(u,v):
        x=-8+16*u; z=ZF+5*v; t0=float(np.interp(z,[lev(i/60)[0] for i in range(61)],[i/60 for i in range(61)])); w=abs(back(1,min(.985,t0),50.15,OFF)[0]) if z<7.0 else 0
        if abs(x)>w+.05: return None
        return None if abs(x-4.15)<.60 and z<ZF+2.1 else WG if z<ZF+3 else PAD
    B.grid(lambda u,v:(-8+16*u,50.19,ZF+5*v),96,40,WG,smooth=False,mfn=rb,cut=True)
B.colbox((-2.2,50.05,ZF+1.8),(11.5,.28,3.6)); B.colbox((6.3,50.05,ZF+1.8),(3.1,.28,3.6)); B.colbox((4.15,50.05,ZF+2.9),(1.3,.28,1.6))
with wl(B,'y+',0,50.15,ZF,rz=pi):
    frame(B,-4.15,1.2,2.1,3,0); B.box((-4.15,.10,-.012),(1.22,.42,.034),'steel',.006,1)
    for i,nm in enumerate(('SCR_sol_status','SCR_sol_power')): B.box((1.15-2.55*i*-1-.0 if 0 else (.6+2.45*i),-.06,1.72),(2.25,.10,1.30),CH,.02,2); BF.stack=B.stack[:]; BF.box((.6+2.45*i,-.1135,1.74),(2.1,.006,1.18),nm,0,uvr=(0,0,1,1),face='-y'); SCREENS.append(nm)
    BF.stack=[M.Identity(4)]
    m_locker(B,-3.35,-1.0,.13,.98); m_vent(B,-.95,.8,.13,.98); m_locker(B,.85,4.6,.13,.98); m_breaker(B,-3.35,-1.95,1.12,2.3); m_com(B,-1.9,-1.35,1.12,2.0); B.box((.6,-.03,1.045),(8.0,.085,.12),CH,.012,2); B.box((.6,-.0745,1.06),(8.0,.004,.016),ORG,0); m_ext(B,-6.3,-5.6,.13,1.0); m_plain(B,-6.6,-4.95,1.12,2.4); B.box((-.0,-.05,2.62),(11.4,.12,.10),CH,.012,2); B.box((0,-.112,2.60),(11.2,.006,.022),LB,0)
# deck
fe=lambda s:front(s,TF0,OFF+.02); EA0,EB0=5.95,9.75
with B.look((0,56,ZF+2)):
    B.grid(lambda u,v:(lambda F:(mixv(7.85*(2*u-1),F[0],v),mixv(50.19,F[1],v),ZF))(fe(2*u-1)),40,30,'cabin#59616a',smooth=False)
def lane(P,w,m=FL,h=.022): # raised walkway along a line of points
    P=[V((*q,0)) for q in P]; n=len(P)-1
    def e(i,s): d=(P[min(i+1,n)]-P[max(i-1,0)]).normalized(); return P[i]+V((-d.y,d.x,0))*s*w/2
    with B.look((0,56,ZF+9)): B.grid(lambda u,v:(lambda q:(q.x,q.y,ZF+h))(e(int(round(v*n)),1-2*u)),4,n,m,smooth=False)
    for s in(-1,1): B.tube([(q.x,q.y,ZF+h-.004) for q in[e(i,s) for i in range(n+1)]],.020,'steel',7); B.tube([(q.x,q.y,ZF+h+.004) for q in[e(i,s*.955) for i in range(n+1)]],.010,LB,6)
lane([(4.15,50.3),(4.13,51.2),(3.85,52.3),(3.2,53.4),(2.35,54.4),(1.35,55.45)],1.25); lane([(0,58.62),(0,59.2),(-.0,60.),(0,60.6)],1.5) if 0 else None
for sd in(-1,1): lane([(sd*1.25,58.35),(sd*1.62,59.2),(sd*1.62,60.2),(sd*1.35,61.0)],1.0)
lane([(-1.3,55.55),(-2.3,54.6),(-3.6,53.6),(-4.9,53.0)],1.0)
for i in range(5): # gratings with light and pipes under them
    a=pi*(.16+.17*i); x,y=(EA0-1.05)*cos(a)*1.0,54.+(EB0-1.05)*sin(a); B.box((x,y,ZF+.006),(1.5,.55,.014),'steel',.004,1,rot=(0,0,atan2(EB0*cos(a),-EA0*sin(a)))); B.box((x,y,ZF+.013),(1.38,.45,.008),'grate',0,rot=(0,0,atan2(EB0*cos(a),-EA0*sin(a))))
B.colbox((0,58,ZF-.1),(17,18,.2)); B.tube([(lambda F:(F[0]*.985,min(F[1],63.4),ZF+.03))(fe(sv(i/60))) for i in range(61)],.02,LB,6)
B.lathe([(1.75,0),(1.75,.10),(1.72,.115),(1.44,.12),(1.42,.215),(1.39,.23),(0,.23)],FL,48,c=(0,57.0,ZF)); B.torus((0,57.0,ZF+.108),1.70,.012,LB,56,5); B.torus((0,57.0,ZF+.222),1.405,.012,YEL,56,5); B.colbox((0,57,ZF+.055),(3.0,3.0,.11)); B.colbox((0,57,ZF+.115),(2.4,2.4,.23))
# flight console: a bow from side to side under the panes
EA,EB=5.95,9.75
def ein(s,z,o=0.): # inner edge of the desk
    a=(s+1)/2*pi; return (-(EA-o)*cos(a),54.0+(EB-o)*sin(a),z)
def eo(s,o=0.): a=(s+1)/2*pi; return front(-cos(a),TSILL-.004,OFF-.02)
S0,S1=-.80,.80; us=lambda u:S0+(S1-S0)*u
with BF.look((0,57,ZF+4)):
    BF.grid(lambda u,v:tuple(mixv(a,b,v) for a,b in zip(ein(us(u),ZF+.80),eo(us(u)))),64,8,'PLAIN_24282d_.62_0') # glare shield
    BF.grid(lambda u,v:tuple(mixv(a,b,v) for a,b in zip(ein(us(u),ZF+.70,.10),ein(us(u),ZF+.80))),64,1,CH)
with BF.look((0,57,ZF+.4)): BF.grid(lambda u,v:tuple(mixv(a,b,v) for a,b in zip(ein(us(u),ZF+.02,-.45),ein(us(u),ZF+.70,-.02))),64,3,WG); BF.grid(lambda u,v:tuple(mixv(a,b,v) for a,b in zip(ein(us(u),ZF+.70,-.02),ein(us(u),ZF+.70,.10))),64,1,CK)
BF.tube([ein(us(i/64),ZF+.735,.10) for i in range(65)],.030,CH,8); BF.tube([ein(us(i/64),ZF+.695,.055) for i in range(65)],.010,LB,6)
for s in(S0,S1): a=ein(s,ZF),eo(s); BF.box((mixv(a[0][0],a[1][0],.5),mixv(a[0][1],a[1][1],.5),ZF+.42),(abs(a[1][0]-a[0][0])+.3,.10,.90),CH,.02,2)
[BF.colbox((ein(s,0,-.45)[0],ein(s,0,-.45)[1],ZF+.5),(.95,.95,1.0)) for s in[S0+(S1-S0)*i/18 for i in range(19)]]
def desk_at(s,o=-.32,z=0.):
    """frame standing on the desk at s, facing the room"""
    x,y,_=ein(s,0,o); a=(s+1)/2*pi; n=atan2(EB*cos(a),EA*sin(a)); return x,y,ZF+.80+z,-(-n) # turns with the bow
NM=['SCR_sol_eng','SCR_sol_nav','SCR_sol_pfd','SCR_sol_warp','SCR_sol_mfd','SCR_sol_radar','SCR_sol_fuel']; W7=[-.60,-.42,-.235,0,.235,.42,.60]
for nm,s in zip(NM,W7): # displays on the desk, bent towards those who sit there
    x,y,z,n=desk_at(s,-.36 if s else -.42); big=1.18 if s else 1.36; SCREENS.append(nm)
    with BF.at(x,y,z,rz=n): BF.box((0,.09,.06),(.5,.16,.16),CH,.03,3); 
    with BF.at(x,y,z+.36,rz=n):
        with BF.at(rx=-.20): scr(BF,(0,0,0),big,big*.5625,nm,bez=.03,m=CK); BF.box((0,.05,0),(big*.82,.08,big*.42),CH,.03,3)
# keys and levers along the front of the desk
r=random.Random(3)
for i in range(26):
    s=S0+.04+(S1-S0-.08)*i/25; x,y,z,n=desk_at(s,-.13,.012)
    with BF.at(x,y,z,rz=n,rx=.07):
        BF.box((0,0,.004),(.50,.20,.012),CK,.004,1); k=i%4
        if k==0: [BF.box((-.18+.04*a,-.06+.04*b,.016),(.030,.030,.012),r.choice(['PLAIN_d9d5c8_.5_0','PLAIN_9aa4ab_.5_0',ORG,'PLAIN_d9d5c8_.5_0']),.003,1) for a in range(10) for b in range(4)]
        elif k==1: [BF.cyl((-.18+.075*a,0,.020),.024,.026,'PLAIN_16181b_.45_0',16,'z',.004) for a in range(6)]; [BF.box((-.18+.075*a,.013,.034),(.003,.016,.002),'PLAIN_e8e4d8_.5_0',0) for a in range(6)]; [BF.box((-.18+.04*a,-.066,.014),(.026,.018,.010),TEAL if a%3 else REDP,.002,1) for a in range(10)]
        elif k==2: BF.box((0,0,.012),(.40,.15,.006),'SCR_pad',0,uvr=(0,0,1,1),face='+z')
        else: [(BF.box((-.18+.06*a,0,.0105),(.008,.15,.002),'PLAIN_050607_.8_0',0),BF.box((-.18+.06*a,r.uniform(-.05,.05),.020),(.034,.030,.020),'PLAIN_16181b_.5_0' if a%2 else ORG,.004,1)) for a in range(7)]
# between the pilots: throttle quadrant and the drive lever under its guard
with BF.at(0,62.35,ZF): BF.box((0,0,.33),(.46,1.05,.66),WG,.03,3); BF.box((0,0,.675),(.50,1.10,.05),CH,.015,2); BF.box((0,0,.703),(.40,.98,.010),CK,.004,1); [BF.box((x,.10,.7095),(.016,.42,.003),'PLAIN_050607_.8_0',0) for x in(-.13,-.05,.05,.13)]; BF.box((0,-.33,.712),(.34,.24,.006),'SCR_sol_quad',0,uvr=(0,0,1,1),face='+z'); BF.colbox((0,0,.36),(.5,1.1,.74))
SCREENS.append('SCR_sol_quad')
LV=[]
for n_,x,m in(('thr',-.09,CK),('warp',.09,REDP)):
    q=Part('A_lever_'+n_,origin=(x,62.45,ZF+.69)); q.box((0,0,.10),(.018,.034,.20),'steel',.004,2); q.box((0,0,.215),(.10,.045,.045),m,.014,4); q.cyl((0,0,.0),.035,.05,'steel',16,'x'); LV.append(q)
SEATS=[]
def pseat(n,x,y,z,rz,pads=(-1,1)): q=chair(n,(0,0,0),pads=pads); q.origin=V((x,y,z)); q.rot=(0,0,rz); SEATS.append(q); return q
pseat('A_seat_pilot',-1.12,61.75,ZF,0,(-1,)); pseat('A_seat_copilot',1.12,61.75,ZF,0,(-1,)); cap=pseat('A_seat_captain',0,56.8,ZF+.23,0)
for s in(-1,1): cap.box((s*.44,.16,.74),(.16,.52,.05),CH,.02,3); cap.box((s*.44,.24,.770),(.13,.26,.008),'SCR_pad',0,uvr=(0,0,1,1),face='+z'); [cap.cyl((s*.44+(i-1)*.036,.03,.772),.010,.012,[REDP,TEAL,ORG][i],12) for i in range(3)]; cap.box((s*.44,-.02,.60),(.05,.12,.26),'darkmetal',.012,2)
for s in(-1,1): # stick and hand grip at the pilots' right hands
    q=Part('A_stick_'+('p' if s<0 else 'c'),origin=(s*1.12+.33,61.93,ZF+.715)); q.lathe([(.030,0),(.022,.02),(.016,.05),(.020,.08),(.023,.13),(.019,.17),(0,.18)],'rubber',16); q.box((0,-.018,.165),(.03,.03,.02),CK,.006,2); q.cyl((0,-.03,.17),.006,.01,REDP,10,'y'); LV.append(q)
# stations along the sides, a projector ahead of the captain, panels of switches overhead
for sd,nm,y in((-1,('SCR_sol_route','SCR_sol_orbit'),52.75),(1,('SCR_sol_life','SCR_sol_power'),52.75)):
    with wl(BF,'x-' if sd<0 else 'x+',sd*7.35,y,ZF): console(BF,2.35,nm,seed=90+sd)
    pseat('A_seat_'+('nav' if sd<0 else 'eng'),sd*5.85,y,ZF,-sd*pi/2); BF.colbox((sd*7.0,y,ZF+.6),(.75,2.4,1.2))
B.lathe([(.50,0),(.50,.05),(.34,.09),(.26,.16),(.26,.66),(.44,.78),(.62,.82),(.64,.85),(.64,.90),(.58,.92),(.52,.92)],CH,40,c=(0,59.55,ZF)); B.lathe([(.52,.915),(.50,.905),(0,.905)],'PLAIN_0a0d12_.08_0',40,c=(0,59.55,ZF),cap=False); B.torus((0,59.55,ZF+.922),.55,.010,LB,48,5); B.colbox((0,59.55,ZF+.45),(1.0,1.0,.9))
with BF.at(0,61.6,ZF+2.62,rx=-.22): # overhead
    BF.box((0,0,.05),(2.5,1.0,.10),CH,.03,3); BF.box((0,0,-.006),(2.4,.92,.012),CK,.004,1)
    for i in range(24):
        for j in range(6):
            x,y=-1.12+.0975*i,-.36+.135*j
            if j in(1,4): BF.box((x,y,-.018),(.05,.022,.012),['EMIT_9fe8b0_1','EMIT_9fd4ff_3','EMIT_c08a2a_1','PLAIN_2a2d31_.5_0','PLAIN_2a2d31_.5_0'][(i*7+j)%5],0)
            else: BF.cyl((x,y,-.018),.011,.012,'steel',8); BF.tube([(x,y,-.02),(x,y+.010*(1 if (i*5+j)%7 else -1),-.050)],.0045,'steel',6)
    [BF.box((0,-.36+.135*j-.066,-.0135),(2.3,.003,.002),'PLAIN_d8cfb8_.6_0',0) for j in range(1,6)]; [BF.tube([(s*1.1,0,.10),(s*1.25,.1,.62)],.03,'steel',8) for s in(-1,1)]
for sd,nm,y,x,a in((-1,('SCR_sol_mission','SCR_sol_crew'),55.35,-4.35,.62),(1,('SCR_sol_comms','SCR_sol_radar'),55.35,4.55,-.62)):
    with BF.at(x,y,ZF,rz=a): console(BF,1.9,nm,h=1.18,seed=95+sd); BF.box((0,.03,.60),(1.9,.05,1.20),WG,.012,2); m_ in() if 0 else None
    d=V((sin(a),-cos(a),0))*1.25; pseat('A_seat_'+('mis' if sd<0 else 'com'),x+d.x,y+d.y,ZF,a); BF.colbox((x+sin(a)*.33,y-cos(a)*.33,ZF+.6),(1.9,.75,1.2),rot=(0,0,a))
HR=[(2.05*cos(a),57+2.05*sin(a)) for a in[pi*(1.30-.0)+pi*.40*i/16 for i in range(17)]] # rail behind the captain
B.tube([(x,y,ZF+.98) for x,y in HR],.030,PAD2,10); B.tube([(x,y,ZF+.52) for x,y in HR],.013,'steel',8); [B.tube([(HR[i][0],HR[i][1],ZF),(HR[i][0],HR[i][1],ZF+.97)],.018,'steel',8) for i in(0,5,11,16)]; [B.lathe([(.05,0),(.05,.012),(.02,.03)],CH,14,c=(HR[i][0],HR[i][1],ZF)) for i in(0,5,11,16)]; [B.colbox((HR[i][0],HR[i][1],ZF+.5),(.42,.10,1.0),rot=(0,0,atan2(HR[i][1]-57,HR[i][0])+pi/2)) for i in range(0,17,2)]
HZ=ZF+3.30 # the halo
B.lathe([(2.02,0),(2.02,.14),(2.10,.20),(2.42,.20),(2.50,.14),(2.50,0),(2.46,-.03),(2.06,-.03),(2.02,0)],CH,72,c=(0,57,HZ),cap=False); B.lathe([(2.12,-.036),(2.40,-.036)],LA,72,c=(0,57,HZ),cap=False,smooth=False); B.lathe([(2.505,.045),(2.505,.085)],LB,72,c=(0,57,HZ),cap=False); [B.box((2.26*cos(a),57+2.26*sin(a),HZ-.034),(.32,.016,.014),WG,0,rot=(0,0,a)) for a in[i*pi/12 for i in range(24)]]
for a in[pi/6+i*pi/3 for i in range(6)]: B.tube([(2.26*cos(a),57+2.26*sin(a),HZ+.18),(1.7*cos(a),57+1.7*sin(a),HZ+1.25)],.020,'steel',8); B.cyl((2.26*cos(a),57+2.26*sin(a),HZ+.21),.045,.05,'darkmetal',12)
B.lathe([(.40,0),(.46,.05),(.46,.22),(.36,.30),(.36,.75)],CH,32,c=(0,57,HZ+.55)); B.lathe([(0,-.01),(.30,-.01),(.38,.0)],'PLAIN_0a0d12_.08_0',32,c=(0,57,HZ+.55)); B.torus((0,57,HZ+.56),.33,.010,LB,40,6); [B.tube([(.44*cos(a),57+.44*sin(a),HZ+.70),(1.2*cos(a),57+1.2*sin(a),HZ+.62),(2.05*cos(a),57+2.05*sin(a),HZ+.16)],.024,['PLAIN_c5763a_.4_0','rubber','PLAIN_a7b0b8_.35_0'][i%3],7,smoothn=4) for i,a in enumerate([.2+j*pi/4.5 for j in range(9)])]
for i in range(10): a=2*pi*i/10; alight((2.26*cos(a),57+2.26*sin(a),HZ-.07),15,.5,.28,rot=(0,0,a))
# lamps: warm, narrow, only where hands work; one bow of light over the after half
for x,y,z,e,l,w in((-1.12,61.2,ZF+3.2,30,.5,.3),(1.12,61.2,ZF+3.2,30,.5,.3),(-5.9,52.7,ZF+2.62,34,.3,1.5),(5.9,52.7,ZF+2.62,34,.3,1.5),(0,51.9,ZF+3.75,90,4.2,.34),(-2.6,58.6,ZF+3.7,34,.34,1.3),(2.6,58.6,ZF+3.7,34,.34,1.3)): B.box((x,y,z+.05),(l+.1,w+.1,.09),CH,.02,2); B.box((x,y,z),(l,w,.012),LA,0); alight((x,y,z-.04),e,l,w)
for x,y in((-3.6,60.),(3.6,60.),(0,64.2),(-6.4,55),(6.4,55),(0,51.4)): alight((x,y,ZF+.25),9,1.4,1.4,col=GCOL,s='B'); alight((x*.8,y,ZF+3.0),7,1.2,1.2,col=GCOL,s='B')
# ================================================================ anchors, build, bake
for n,l in(('P_br_pilot',(-1.12,61.75,ZF)),('P_br_captain',(0,56.8,ZF+.23)),('P_holo_bridge',(0,59.55,ZF+.93)),('P_holo_map',(0,57.2,M0+.95)),('P_lock_p',(-6.,31.,M0)),('P_lock_s',(6.,31.,M0)),('P_ladder0',(-4.7,22.,M0)),('P_tube_top',(0,22.,32.6)),('P_model',(-3.1,40.0,M0+1.24))): empty(n,l)
if arg('bake') or arg('shed'): shed()
A,U=build_all(); MV=finish_doors()+build_seats(CH_+SEATS)+[p.build() for p in LV+SW]
for o in A+U: print('EXPORT',o.name,sum(len(f.vertices)-2 for f in o.data.polygons)) if arg('tris') else None
print('EXPORT screens',sorted(set(SCREENS)))
if not arg('nocol'): build_cols('COL_a')
smooth_all()
if arg('bake'): bake_two(A,U,'sola',int(os.environ.get('LMS',2048)),int(os.environ.get('SPP',24)),int(os.environ.get('VS',24))); bake_ao(list({o.data.name:o for o in MV}.values()),8,.8)
VW={'sp':((0,48.5,0),(0,36,-.35),18),'br':((0,51.2,4.6),(0,62.5,3.7),16),'br2':((2.9,60.6,4.3),(-3.5,54,3.4),16),'as':((-4.6,51.2,.35),(2.5,60,-.45),16),'op':((-2.5,48.2,.3),(-7.2,41,-.5),16),'st':((5.6,39.0,.6),(3.4,47.5,1.9),16),'lp':((-2.6,29.4,.2),(-8.7,31.6,-.5),15),'ls':((8.0,32.8,.2),(3.0,29.2,-.4),15),'rl':((-2.4,24.9,.3),(-5.2,21.4,.2),15),'rg':((8.*.0+gp(1.25,0,33.2)[0],22.,gp(1.25,0,33.2)[2]),gp(1.75,0,32.8),16),'sl':((5.6,16.6,-.1),(3.2,10.2,-4.6),15),'pl':((-1.12,61.45,3.62),(.6,66,3.15),17)}
if arg('shot'):
    for n in GSET: pass
    for k,(c,l,le) in VW.items():
        if arg('v'+k) or arg('vall'): render(os.environ['SCR']+f'/sa_{k}.jpg',c,l,le,(800,500),int(os.environ.get('RS',24)),sky=(.01,.012,.02),sky_e=.2,sun_e=0,expo=float(os.environ.get('EX','.6')))
if not arg('noexp'): export('sola')
