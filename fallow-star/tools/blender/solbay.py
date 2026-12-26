# pod bay of the Solstice; part of solm.py. Four stations in a row, a walkway on either side, a gallery above
p,f=rm('bay'),fu('bay'); BX=7.4; Y0,Y1=-31.,-2.6; WX,WY=4.55,3.10; HB=8.0; G0=5.7
ROOMS+=[(-BX,BX,Y0,Y1,BAY-1.9,BAY+HB)]
DK='tread#aab2ba'
def slab(x0,x1,y0,y1,z=BAY,m=DK,t=.10):
    with p.look(((x0+x1)/2,(y0+y1)/2,z+3)): p.grid(lambda u,v:(x0+(x1-x0)*u,y0+(y1-y0)*v,z),max(1,int((x1-x0)/1.1)),max(1,int((y1-y0)/1.1)),m,smooth=False)
    p.colbox(((x0+x1)/2,(y0+y1)/2,z-t/2),(x1-x0,y1-y0,t))
for s in(-1,1): slab(min(s*WX,s*BX),max(s*WX,s*BX),Y0,Y1)
ys=[Y1]+[q for c in PODY for q in(c+WY,c-WY)]+[Y0]
for a,b in zip(ys[::2],ys[1::2]): slab(-WX,WX,b,a)
with p.look((0,-16,BAY)): p.grid(lambda u,v:(-BX+2*BX*u,Y0+(Y1-Y0)*v,BAY+HB),2,2,CK,smooth=False)
p.colbox((0,(Y0+Y1)/2,BAY+HB+.1),(2*BX,Y1-Y0,.2))
# shafts down to the doors
for i,c in enumerate(PODY):
    zb=lambda x:-sqrt(CR*CR-x*x)+.22
    with p.look((0,c,-11.4)):
        for s in(-1,1): p.grid(lambda u,v:(s*WX,c-WY+2*WY*u,mixv(BAY,-12.16,v)),6,2,WG,smooth=False); p.grid(lambda u,v:(-WX+2*WX*u,c+s*WY,mixv(BAY,zb(-WX+2*WX*u),v)),24,3,WG,smooth=False)
    for s in(-1,1):
        p.box((s*(WX-.02),c,BAY-.03),(.16,2*WY+.1,.10),YEL,.01,1); p.box((0,c+s*(WY-.02),BAY-.03),(2*WX,.16,.10),YEL,.01,1); p.box((s*(WX-.03),c,BAY-.28),(.03,2*WY-.4,.05),LB,0); p.box((0,c+s*(WY-.03),BAY-.28),(2*WX-.4,.03,.05),LB,0)
        for k in range(5): p.box((s*(WX-.05),c-WY+2*WY*(k+.5)/5,-11.45),(.10,.14,1.35),CH,.01,1)
        for k in range(7): x=-WX+2*WX*(k+.5)/7; p.box((x,c+s*(WY-.05),(BAY+zb(x))/2),(.14,.10,BAY-zb(x)-.2),CH,.01,1)
        for k in(-1.7,1.7): p.cyl((s*(WX-.16),c+k,-11.75),.10,.55,'steel',14,'z'); p.cyl((s*(WX-.16),c+k,-11.35),.06,.5,'PLAIN_c9ced2_.15_1',12,'z') # rams of the doors
    p.colbox((0,c,-13.0),(2*WX,2*WY,.3)); alight((0,c,BAY-.3),14,7,4.5,col=GCOL,s='B')
    for k in range(18): # chevrons round the opening
        for s in(-1,1): p.box((s*(WX+.17),c-WY+2*WY*(k+.5)/18,BAY+.004),(.24,.12,.003),YEL if k%2 else CK,0,rot=(0,0,.5*s))
# rails round the shafts, with a gap for the bridge on the port side
def rl(a,b,z=BAY,h=1.05,col=True,m='steel'):
    A,B=V((*a,z)),V((*b,z)); L=(B-A).length; n=max(1,round(L/1.5)); d=(B-A)/n
    p.tube([tuple(A+V((0,0,h))),tuple(B+V((0,0,h)))],.024,YEL,9); p.tube([tuple(A+V((0,0,h*.55))),tuple(B+V((0,0,h*.55)))],.014,m,8); [p.tube([tuple(A+d*i),tuple(A+d*i+V((0,0,h)))],.018,m,8) for i in range(n+1)]; ax=atan2(B.y-A.y,B.x-A.x); p.box(tuple((A+B)/2+V((0,0,.07))),(L,.014,.13),YEL,0,rot=(0,0,ax)); col and p.colbox(tuple((A+B)/2+V((0,0,h/2))),(L,.06,h),rot=(0,0,ax))
GX,GY0,GY1=-WX-.10,1.50,2.85 # gate
for i,c in enumerate(PODY):
    rl((WX+.10,c-WY-.06),(WX+.10,c+WY+.06)); rl((-WX-.10,c-WY-.06),(-WX-.10,c+GY0-.03)); rl((-WX-.10,c+GY1+.03),(-WX-.10,c+WY+.06))
    for s in(-1,1): rl((-WX-.10,c+s*(WY+.06)),(WX+.10,c+s*(WY+.06)))
# walls: machinery below, the gallery above
def tier(ax,x,y,L,z,h,seed,ops=(),**k):
    with wl(p,ax,x,y,z): wall(p,L,h,list(ops),seed,bay=1.75,cor=0,cove=False,**k); wallrect(p,'y',.135,0,L,0,h,[(c,w,0,hh) for c,w,hh in ops],CK,.02); wallrect(p,'y',.0,0,L,0,h,[(c,w,0,hh) for c,w,hh in ops],None,.12,.12)
L=Y1-Y0; big=lambda q,a,b,c,d,r=None:m_plain(q,a,b,c,d,WG)
for ax,x,y in(('x-',-BX,Y0),('x+',BX,Y1)):
    tier(ax,x,y,L,BAY,3.0,201 if x<0 else 202,low=[m_plain,m_vent,m_locker,m_pipes,m_split],up=[m_plain,m_split,m_vent,m_breaker,m_plain]); tier(ax,x,y,L,LOW,3.2,203 if x<0 else 204,low=[m_plain,m_vent,m_locker],up=[m_plain,m_split,m_pad])
    with wl(p,ax,x,y,BAY): # strong frames all the way up, trunks of pipes between
        for k in range(17): p.box((L*k/16,-.10,HB/2),(.26,.34,HB),CH,.02,1); p.box((L*k/16,-.275,2.4),(.05,.012,3.6),LB if k%2 else ORG,0)
        for z,q,m in((3.35,.10,'PLAIN_c5763a_.4_0'),(3.62,.07,'PLAIN_a7b0b8_.35_0'),(3.84,.07,'PLAIN_4f8aa8_.4_0'),(4.06,.05,'rubber')): p.tube([(.1,-.20,z),(L-.1,-.20,z)],q,m,12); [p.cyl((L*(k+.5)/16,-.20,z),q*1.3,.10,'steel',12,'x') for k in range(16)]
tier('y+',-BX,Y1,2*BX,BAY,4.6,205,low=[m_plain,m_locker,m_split],up=[m_plain,m_split,m_vent]); tier('y+',-BX,Y1,2*BX,LOW,3.2,206,[(BX,1.5,2.1)],low=[m_plain,m_locker],up=[m_plain,m_split,m_com]); tier('y-',BX,Y0,2*BX,BAY,4.6,207,low=[m_plain,m_vent],up=[m_plain,m_split]); tier('y-',BX,Y0,2*BX,LOW,3.2,208,low=[m_plain,m_vent],up=[m_pad,m_split])
with wl(p,'y+',-BX,Y1,LOW): p.box((BX,.10,-.012),(1.52,.42,.034),'steel',.006,1)
# gallery
def deckp(x0,x1,y0,y1): # gratings on beams
    with p.look(((x0+x1)/2,(y0+y1)/2,LOW+3)): p.grid(lambda u,v:(x0+(x1-x0)*u,y0+(y1-y0)*v,LOW),max(1,int((x1-x0)/1.5)),max(1,int((y1-y0)/1.5)),DK,smooth=False)
    with p.look(((x0+x1)/2,(y0+y1)/2,LOW-3)): p.grid(lambda u,v:(x0+(x1-x0)*u,y0+(y1-y0)*v,LOW-.06),1,1,'darkmetal',smooth=False)
    p.colbox(((x0+x1)/2,(y0+y1)/2,LOW-.06),(x1-x0,y1-y0,.12))
FY=-4.5
for s in(-1,1): deckp(min(s*G0,s*BX),max(s*G0,s*BX),Y0,FY); p.box((s*G0,(Y0+FY)/2,LOW-.13),(.10,FY-Y0,.30),CH,.01,1); p.box((s*(G0-.055),(Y0+FY)/2,LOW-.05),(.012,FY-Y0-.1,.05),YEL,0); p.box((s*(G0-.055),(Y0+FY)/2,LOW-.20),(.012,FY-Y0-.1,.03),LB,0); rl((s*G0,Y0+.05),(s*G0,FY if s<0 else FY),LOW); [p.box((s*(G0+BX)/2,Y0+.9+1.775*k,LOW-.17),(BX-G0,.12,.22),CH,.01,1) for k in range(16)]; [p.box((s*(BX-.55),Y0+.9+1.775*k,LOW-.62),(1.25,.09,.09),CH,.01,1,rot=(0,s*.75,0)) for k in range(0,16,2)]
deckp(-BX,BX,FY,Y1); p.box((0,FY,LOW-.13),(2*G0,.10,.30),CH,.01,1); p.box((0,FY-.055,LOW-.05),(2*G0,.012,.05),YEL,0); SX0,SX1=4.66,5.60
rl((-G0,FY),(SX0,FY),LOW); p.colbox((SX1+.05,FY,LOW+.5),(.1,.06,1.0))
exec('''def stairs2(p,x0,x1,ya,za,yb,zb,m='tread#aab2ba'):
    n=round(abs(zb-za)/.2); d=(yb-ya)/n; h=(zb-za)/n
    for i in range(n):
        y=ya+d*(i+.5); z=za+h*i if h<0 else za+h*(i+1); p.box(((x0+x1)/2,y,z-.02),(x1-x0-.10,abs(d)+.02,.04),m,.004,1); q=1 if d>0 else -1; ed=y+d/2 if h<0 else y-d/2; p.box(((x0+x1)/2,ed,z-.012),(x1-x0-.12,.024,.026),YEL,.003,1); p.colbox(((x0+x1)/2,y,z-.12),(x1-x0,abs(d)+.02,.24))
    L=hypot(yb-ya,zb-za); a=atan2(zb-za,yb-ya)
    for x in(x0+.04,x1-.04): p.box((x,(ya+yb)/2,(za+zb)/2+.02),(.06,L+.1,.30),CH,.01,1,rot=(a if d>0 else a-pi,0,0))
    for x in(x0+.05,x1-.05): p.tube([(x,ya,za+1.0),(x,yb,zb+1.0)],.021,YEL,10); [p.tube([(x,ya+(yb-ya)*t,za+(zb-za)*t+.05),(x,ya+(yb-ya)*t,za+(zb-za)*t+1.0)],.015,'steel',8) for t in(.02,.2,.4,.6,.8,.98)]; p.tube([(x,ya,za+.55),(x,yb,zb+.55)],.012,'steel',8); p.colbox((x,(ya+yb)/2,(za+zb)/2+.6),(.05,L,.9),rot=(a if d>0 else a-pi,0,0))
''',globals())
stairs2(p,SX0,SX1,FY,LOW,FY-5.6,BAY)
# roof: beams, lamps, a rail for each crane
for i in range(9): y=Y1-.3-(Y1-Y0-.6)*i/8; p.box((0,y,BAY+HB-.22),(2*BX,.24,.42),CH,.02,1); p.box((0,y,BAY+HB-.44),(2*BX-.3,.36,.05),CH,.01,1)
for i in range(8):
    y=Y1-.3-(Y1-Y0-.6)*(i+.5)/8
    for x in(-3.6,3.6): p.box((x,y,BAY+HB-.16),(3.0,.62,.16),CH,.02,1); p.box((x,y,BAY+HB-.245),(2.86,.50,.012),LA,0); [p.box((x-1.43+2.86*(k+1)/5,y,BAY+HB-.252),(.014,.52,.014),WG,0) for k in range(4)]; alight((x,y,BAY+HB-.30),150,2.8,.5)
    [p.box((x,y,BAY+HB-.03),(1.5,2.6,.05),WG if (i+k)%3 else BG,.01,1) for k,x in enumerate((-6.2,-1.1,1.1,6.2))]
for s in(-1,1): p.box((s*2.2,(Y0+Y1)/2,BAY+HB-.60),(.18,Y1-Y0,.30),YEL,.015,1); p.box((s*2.2,(Y0+Y1)/2,BAY+HB-.77),(.30,Y1-Y0,.04),'steel',.006,1)
for s in(-1,1): [p.box((s*(G0+.3),Y0+1.7+3.55*k,LOW-.31),(.9,.24,.05),LA,0) for k in range(8)]; [alight((s*(G0+.3),Y0+1.7+3.55*k,LOW-.36),34,.9,.24) for k in range(8)]
# stations
PODZ=BAY+1.10 # axis of a pod as it hangs here
for i,c in enumerate(PODY):
    n=i+1; YM=c-.0
    # crane: a carriage on the two rails; its spreader goes down with the pod (parts of their own)
    p.box((0,YM,BAY+HB-1.02),(5.2,1.5,.42),YEL,.04,2); p.box((0,YM,BAY+HB-1.02),(5.24,.5,.30),CH,.02,1); [p.cyl((sx*2.2,YM+sy*.55,BAY+HB-.76),.12,.10,'steel',16,'x') for sx in(-1,1) for sy in(-1,1)]; [p.lathe([(.20,-.22),(.24,-.20),(.24,-.16),(.15,-.14),(.15,.14),(.24,.16),(.24,.20),(.20,.22)],'darkmetal',20,'x',c=(sx*1.35,YM+sy*.78,BAY+HB-1.10)) for sx in(-1,1) for sy in(-1,1)]; p.box((0,YM+.755,BAY+HB-1.02),(1.5,.006,.2925),f'DECAL_CRANE {n}',0,uvr=(0,0,1,1),face='+y')
    H=Part(f'A_hoist{n}',origin=(0,YM,PODZ+1.95)); MV_.append(H)
    for s in(-1,1): H.box((0,s*.78,1.20),(3.1,.14,.20),YEL,.02,1); H.box((s*1.35,0,1.20),(.14,1.7,.16),YEL,.02,1)
    for sx in(-1,1):
        for sy in(-1,1): # green slings to the four shackles, as in the picture
            a=V((sx*1.35,sy*.78,1.10)); b=V((sx*1.42,sy*.86,-.02)); [H.tube([tuple(a+V((q*.18,0,0))),tuple(b+V((0,0,.34)))],.011,'PLAIN_1f8f7c_.6_0',6) for q in(-1,1)]; H.torus(tuple(b+V((0,0,.32))),.05,.012,'steel',14,6,'y'); H.tube([tuple(b+V((0,0,.28))),tuple(b+V((0,0,.12)))],.014,CK,7); H.torus(tuple(b+V((0,0,.06))),.055,.013,'steel',14,6,'y'); H.cyl(tuple(a+V((0,0,.18))),.09,.14,'darkmetal',14,'y')
    W=Part(f'A_wire{n}',origin=(0,YM,BAY+HB-1.10)); MV_.append(W); [W.tube([(sx*1.35,sy*.78,0),(sx*1.35,sy*.78,-1.)],.012,'steel',6,cap=False) for sx in(-1,1) for sy in(-1,1)] # one metre long; the game stretches it
    # arms that hold the pod by its two wheel windows
    for s in(-1,1):
        C=Part(f'A_clamp{n}_{"s" if s>0 else "p"}',origin=(s*WX,c-.35,PODZ)); MV_.append(C); C.box((s*.55,0,-.30),(1.9,.34,.30),WG,.03,2); C.box((s*.55,.0,-.13),(1.7,.10,.05),ORG,.01,1); C.torus((-s*.62,0,0),1.02,.075,CH,30,8,'x',a0=pi*.62,a1=pi*2.38); [C.box((-s*.66,1.02*cos(a),1.02*sin(a)),(.16,.24,.24),'rubber',.03,2) for a in(-.35,-pi/2,-pi+.35)]; C.box((-s*.50,0,-.62),(.20,.20,.9),WG,.03,2); [C.cyl((s*.2+q*.5*s,.24,-.30),.05,.7,'steel',12,'x') for q in(0,)]; p.box((s*(WX+1.25),c-.35,PODZ-.30),(.9,.6,.6),CH,.04,2); p.box((s*(WX+1.25),c-.35,(BAY+PODZ-.6)/2),(.5,.44,PODZ-.6-BAY),CH,.03,1); p.colbox((s*(WX+1.25),c-.35,BAY+.75),(.9,.6,1.5))
    # access bridge: slides out from under the walkway
    b=Part(f'A_bridge{n}',origin=(-WX,c+(GY0+GY1)/2,BAY)); MV_.append(b); BL=2.95; b.box((BL/2-.1,0,-.05),(BL+.2,GY1-GY0,.08),CH,.01,1); b.box((BL/2-.1,0,-.006),(BL+.16,GY1-GY0-.10,.012),'grate',0); [b.box((BL/2-.1,s*(GY1-GY0)/2,-.02),(BL+.2,.05,.09),YEL,.008,1) for s in(-1,1)]; b.box((BL-.02,0,-.02),(.06,GY1-GY0,.07),'rubber',.02,2); b.tube([(.1,(GY1-GY0)/2-.03,.02),(.1,(GY1-GY0)/2-.03,1.0),(BL-.1,(GY1-GY0)/2-.03,1.0),(BL-.1,(GY1-GY0)/2-.03,.02)],.020,YEL,8); b.tube([(.1,(GY1-GY0)/2-.03,.52),(BL-.1,(GY1-GY0)/2-.03,.52)],.012,'steel',7); [b.box((BL/2,s*((GY1-GY0)/2-.028),.005),(BL-.2,.012,.012),LB,0) for s in(-1,1)]
    # safety gate
    g=Part(f'A_gate{n}',origin=(GX,c+GY0,BAY)); MV_.append(g); w=GY1-GY0; [g.tube([(0,.03,z),(0,w-.03,z)],.020 if z>1 else .013,m,8) for z,m in((1.08,REDP),(.60,'steel'),(.18,'steel'))]; [g.tube([(0,y,.12),(0,y,1.08)],.016,'steel',8) for y in(.03,w/2,w-.03)]; g.box((0,w/2,.84),(.02,.62,.28),'PLAIN_dfe2e0_.5_0',.004,1); g.box((-.0115,w/2,.84),(.002,.56,.1092),'DECAL_POD AWAY',0,uvr=(0,0,1,1),face='-x'); g.box((-.045,.09,1.0),(.05,.10,.12),CK,.01,1); g.box((-.072,.09,1.02),(.004,.05,.05),'EMIT_c08a2a_1',0)
    # preflight desk by the wall, number in large, lamp that tells the state
    with wl(f,'x-',-7.18,c+.55,BAY): console(f,2.0,(f'SCR_sol_pod{n}','SCR_sol_podsys'),seed=300+n); f.box((0,-.06,1.95),(1.9,.08,.62),CK,.02,2); f.box((0,-.104,1.95),(1.75,.004,.34),f'DECAL_POD 0{n}^',0,uvr=(0,0,1,1),face='-y'); f.colbox((0,-.33,.6),(2.0,.7,1.2)); K_.SCREENS+=[f'SCR_sol_pod{n}','SCR_sol_podsys']
    q=Part(f'S_pod{n}',origin=(-7.18+.70,c+2.0,BAY+1.15)); q.box((-.20,0,-.55),(.24,.24,1.10),WG,.02,1); q.box((-.20,0,.02),(.30,.30,.08),CK,.015,1); q.lathe([(.055,.06),(.06,.075),(.055,.10),(0,.115)],'EMIT_2f9a62_1.5',18,c=(-.20,0,0)); MV_.append(q); p.colbox((-6.68,c+2.0,BAY+.6),(.3,.3,1.2))
    with wl(p,'x-',-BX,c,LOW): p.box((-0,-.09,2.45),(3.4,.06,.80),CK,.02,1); p.box((0,-.122,2.45),(3.2,.004,.624),f'DECAL_STATION {n}^',0,uvr=(0,0,1,1),face='-y')
    with wl(p,'x+',BX,c,LOW): p.box((-0,-.09,2.45),(3.4,.06,.80),CK,.02,1); p.box((0,-.122,2.45),(3.2,.004,.624),f'DECAL_STATION {n}^',0,uvr=(0,0,1,1),face='-y')
    # hoses and power for the pod, on a post at the starboard side
    x=WX+.75; f.box((x,c+1.9,BAY+.55),(.5,.6,1.1),WG,.03,2); f.box((x-.253,c+1.9,BAY+.75),(.006,.44,.5),CH,.01,1); [(f.cyl((x-.27,c+1.75+.15*k,BAY+.85),.05,.05,m,14,'x'),f.tube([(x-.29,c+1.75+.15*k,BAY+.85),(x-.75,c+1.75+.13*k,BAY+.75),(x-1.2,c+1.6+.1*k,BAY+.35),(x-1.75,c+1.2+.06*k,BAY+.45)],.024,m,8,smoothn=5)) for k,m in enumerate(('PLAIN_c5763a_.4_0','PLAIN_4f8aa8_.4_0','rubber'))]; p.colbox((x,c+1.9,BAY+.55),(.5,.6,1.1))
    empty(f'P_podbay{n}',(0,c,PODZ)); empty(f'P_podgate{n}',(-WX-.7,c+2.17,BAY))
# control desk over the bay
with f.at(-2.4,FY+.75,LOW,rz=pi): console(f,2.8,('SCR_sol_bay','SCR_sol_bay2'),seed=330) if 0 else None
with f.at(-2.6,FY+.20,LOW,rz=0):
    f.box((0,.0,.45),(2.6,.36,.90),WG,.02,1); f.box((0,.06,.93),(2.7,.56,.05),CK,.012,1,rot=(.16,0,0)); [f.box((s*.66,.07,.964),(1.1,.40,.006),'SCR_sol_bay' if s<0 else 'SCR_sol_podsys',0,uvr=(0,0,1,1),face='+z',rot=(.16,0,0)) for s in(-1,1)]; f.colbox((0,.05,.5),(2.7,.5,1.0)); K_.SCREENS.append('SCR_sol_bay')
q=Part('S_bay',origin=(-1.0,FY+.22,LOW+1.0)); q.box((0,0,-.5),(.22,.22,1.0),WG,.02,1); q.box((0,0,.02),(.26,.26,.06),YEL,.01,1); q.lathe([(.07,.05),(.075,.07),(.06,.10),(0,.11)],REDP,20); MV_.append(q)
glow(p,-BX+.1,-WX,Y0+.1,Y1-.1,BAY+.16,3); glow(p,WX,BX-.1,Y0+.1,Y1-.1,BAY+.16,3); glow(p,-BX+.2,BX-.2,FY,Y1-.1,LOW+.16,4)
