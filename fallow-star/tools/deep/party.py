"""A birthday party on a lawn, laid by somebody very large for somebody who is going to be. One metre here is two centimetres there. The cake can be driven up on to. Origin of each on the ground."""
from roomkit import *
SP[0]=320; C1='PLAIN_c43a34_.8_0'; C2='PLAIN_f0e8d8_.85_0'; C3='PLAIN_dc8a80_.82_0'; IC='PLAIN_f6d6dc_.38_0'; IW='PLAIN_f8f2e8_.42_0'; CK='PLAIN_c08a4e_.92_0'; CH_='PLAIN_e8eef0_.12_0'; HU=['d8404a','f0c040','3a7ab0','5aa05a','e07a3a','9a5aa8','48a8a8']
smooth3=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
# ================ the cloth
L('cloth'); ANG['cloth']=(.5,-.8,.55); p=P('CLOTH'); W_=84
def lie(x,y): r=max(abs(x),abs(y))/(W_/2); return .34+.10*math.sin(x*.21+y*.13)+.07*math.sin(y*.33-x*.08+1)+.30*max(0,math.sin((x*.6+y*.8)*.16))**6+.42*max(0,math.sin((x*.8-y*.5)*.11+2))**9-.18*smooth3(.93,1,r)
def cl(u,v):
    x,y=(u-.5)*W_,(v-.5)*W_; k=(x+y)/(W_/2)-1.62; z=lie(x,y)
    if k>0: x-=k*W_*.5*.92; y-=k*W_*.5*.92; z+=.55+.5*min(1,k*8)*math.exp(-k*3) # a corner blown over
    return(x+.12*math.sin(y*.9),y+.12*math.sin(x*.8),z)
gm=lambda u,v:(C1 if (int(u*28)%2 and int(v*28)%2) else C3 if (int(u*28)%2 or int(v*28)%2) else C2)
p.grid(cl,112,112,'x',mfn=gm,smooth=True); p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-(.10 if (u+v-1)*2<1.62 else -.12)))(cl(u,v)),84,84,'x',mfn=lambda u,v:C3 if (int(u*28)+int(v*28))%2 else C2,flip=True,smooth=True)
for e in range(4): # a fringe
    for i in range(0,120):
        t=(i+.5)/120; a={0:(t,0),1:(1,t),2:(t,1),3:(0,t)}[e]; q=cl(*a); d={0:(0,-1),1:(1,0),2:(0,1),3:(-1,0)}[e]
        if a[0]+a[1]>1.78: continue
        p.tube([q,(q[0]+d[0]*.9+R(-.1,.1),q[1]+d[1]*.9+R(-.1,.1),.16),(q[0]+d[0]*1.7+R(-.3,.3),q[1]+d[1]*1.7+R(-.3,.3),.10)],.085,C2,4)
# where somebody is kneeling: the cloth pulled into it from all round
k=P('A_knees',(0,0,60)) # up out of the way, or its shadow is baked into the cloth; the game puts it where it goes
for s in(-1,1): k.grid(lambda u,v,s=s:(lambda a,r:(s*8.2+r*math.cos(a),r*1.25*math.sin(a),.30+(.95*math.exp(-((r-6.6)/1.5)**2)-.0)*(1+.35*math.sin(a*9+s)+.22*math.sin(a*17))*(1-smooth3(9,12,r))+.10*math.sin(a*14)*smooth3(5,7,r)*(1-smooth3(8,12,r))))(u*2*pi,3.0+9.0*v),96,16,C3,closed_u=True,flip=True,mfn=lambda u,v:C1 if int(u*24)%2 and int(v*5)%2 else C3 if int(u*24)%2 or int(v*5)%2 else C2)
# ================ the cake, and the way up it
L('gateau'); ANG['gateau']=(.75,-1.05,.5); c=P('CAKE'); Rk=13.2; T0=8.4
c.lathe([(0,0),(9.5,0),(9.2,.5),(12,.75),(17.0,1.05),(17.6,1.45),(17.0,1.42),(12,1.15),(0,1.15)],CH_,72); [c.torus((0,0,1.42),17.25,.10,'PLAIN_d8a838_.25_1',72,5)]
def side(u,v): a=u*2*pi; r=Rk-.05*math.sin(a*40)*0-.16*math.sin(v*pi*3)**2; return(r*math.cos(a),r*math.sin(a),1.15+v*(T0-1.35))
c.grid(side,96,18,CK,closed_u=True,mfn=lambda u,v:'PLAIN_f4e2b8_.6_0' if .46<v<.55 else 'PLAIN_a82a38_.3_0' if .40<v<=.46 else CK)
drip=lambda a:1.2+1.5*abs(math.sin(a*5.5))**1.5+1.1*abs(math.sin(a*8.5+1))**4+.5*math.sin(a*3)
GAP=lambda a:abs(math.atan2(math.sin(a+pi/2),math.cos(a+pi/2)))<.235 # the ramp comes in here
def ice(u,v): # over the top, over the edge, and down
    a=u*2*pi; d=drip(a); s_=v*(Rk+.6+d)
    if s_<Rk-.4: r=s_; z=T0+.10*math.cos(r*.35)*(r<11)+.03*math.sin(a*7)*r/Rk
    elif s_<Rk+.6: t=(s_-Rk+.4)/1.0*pi/2; r=Rk-.4+.78*math.sin(t); z=T0-.78*(1-math.cos(t))
    else: q=(s_-Rk-.6)/d; r=Rk+.38+.10*math.sin(q*pi); z=T0-.78-q*d
    return(r*math.cos(a),r*math.sin(a),z)
c.grid(ice,150,34,IC,closed_u=True); [c.lathe([(0,-.16),(.2,-.1),(.26,.1),(.16,.34),(0,.5)],IC,8,c=((Rk+.40)*math.cos(a),(Rk+.40)*math.sin(a),T0-.72-drip(a))) for a in [i*2*pi/33 for i in range(33)] if drip(a)>2.0]
def rosette(p,x,y,z,r,m):
    for k in range(3): p.lathe([(0,0),(r*(1-k*.27),0),(r*(1.06-k*.29),r*.20),(r*(.80-k*.24),r*.40),(0,r*.42)],m,11,c=(x,y,z+k*r*.36),rot=(0,0,k*.4))
    p.lathe([(0,0),(r*.20,0),(0,r*.42)],m,8,c=(x,y,z+r*1.10))
for i in range(30):
    a=i*2*pi/30
    if GAP(a): continue
    rosette(c,(Rk-1.05)*math.cos(a),(Rk-1.05)*math.sin(a),T0-.06,.98,IW if i%2 else 'PLAIN_f0b8c4_.38_0'); 
    if i%2: c.lathe([(0,-.42),(.36,-.22),(.42,0),(.36,.22),(0,.42)],'PLAIN_b0182c_.08_0',14,c=((Rk-1.05)*math.cos(a),(Rk-1.05)*math.sin(a),T0+1.42)); c.tube([((Rk-1.05)*math.cos(a),(Rk-1.05)*math.sin(a),T0+1.8),((Rk-1.4)*math.cos(a+.03),(Rk-1.4)*math.sin(a+.03),T0+2.7)],.05,'PLAIN_4a6a2a_.6_0',5)
for i in range(44): a=i*2*pi/44; c.lathe([(0,0),(.62,.06),(.66,.34),(.36,.66),(0,.80)],IW,9,c=((Rk+.30)*math.cos(a),(Rk+.30)*math.sin(a),1.12))
# a seven, piped, and the places for seven candles with a frill round each
c.tube([(-3.0,2.7,T0+.20),(2.7,3.0,T0+.20),(2.4,2.2,T0+.20),(.4,-.8,T0+.20),(-.9,-3.6,T0+.20)],.42,'PLAIN_d8404a_.35_0',10,smoothn=4); c.tube([(-1.4,.2,T0+.20),(2.0,.5,T0+.20)],.30,'PLAIN_d8404a_.35_0',9,smoothn=2)
rs=random.Random(4)
for i in range(150):
    a,r=rs.random()*6.28,rs.random()**.5*11; x,y=r*math.cos(a),r*math.sin(a); z=T0+.10*math.cos(r*.35)+.06; q=rs.random()*3.14; c.tube([(x-.22*math.cos(q),y-.22*math.sin(q),z),(x+.22*math.cos(q),y+.22*math.sin(q),z)],.075,f'PLAIN_{HU[i%7]}_.35_0',5)
CA=[(8.6*math.cos(pi/2+i*2*pi/7),8.6*math.sin(pi/2+i*2*pi/7)) for i in range(7)] # none of them stands in the way in
for x,y in CA: c.lathe([(.42,.55),(.40,.10),(.78,.06),(.84,.30),(.60,.42),(.46,.30)],IW,16,c=(x,y,T0-.02),cap=False); [c.lathe([(0,0),(.17,.06),(.15,.24),(0,.30)],'PLAIN_f0b8c4_.38_0',7,c=(x+.80*math.cos(a),y+.80*math.sin(a),T0+.02)) for a in[j*2*pi/9 for j in range(9)]]
c.colbox((0,0,.75),(24,24,1.5)); ck=P('COLM_top'); ck.lathe([(0,0),(17.4,0),(17.4,1.42),(Rk+.35,1.42),(Rk+.35,T0-.5),(Rk-.2,T0),(0,T0+.05)],C2,40)
# the way up: a slope off a toy garage, striped, that somebody has set there for us
r_=P('RAMP',(0,-Rk+.5,0)); LR=27; HR=T0+.10; wr=5.4; am=math.atan2(HR,LR)
def slp(u,v): return((u-.5)*wr,-LR*(1-v),HR*v+.02)
r_.grid(slp,4,40,'x',mfn=lambda u,v:'PLAIN_e8e0cc_.6_0' if int(v*20)%2 else 'PLAIN_c43a34_.6_0'); r_.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-.5*min(1,v*5+.03)))(slp(u,v)),4,12,WD2,flip=True)
for s in(-1,1):
    r_.grid(lambda u,v,s=s:(s*wr/2,-LR*(1-u),HR*u+.02-.5*min(1,u*5+.03)*(1-v)),20,1,WD2,flip=s<0); r_.tube([(s*(wr/2+.05),-LR*(1-i/20),HR*i/20+.45*min(1,i/3)+.02) for i in range(21)],.18,'paint#2f5a94@s0',8); [r_.box((s*(wr/2+.05),-LR*(1-i/20),HR*i/20+.18),(.16,.16,.5*min(1,i/3)+.02),'paint#2f5a94@s0',.03) for i in range(3,20,3)]; [r_.box((s*(wr/2-.5),-LR*(1-t),HR*t/2-.2),(.55,.55,HR*t-.4),WD2,.06) for t in(.35,.65,.92)]
    r_.box((s*(wr/2-.5),-LR*.215,2.4),(.25,.25,.1),ST,.02) if 0 else None
[r_.box((0,-LR*(1-t),HR*t+.045),(wr*.9,.10,.07),WD,.02) for t in[(i+.5)/20 for i in range(20)]]
cm=P('COLM_ramp',(0,-Rk+.5,0)); cm.grid(slp,2,10,C2); cm.grid(lambda u,v:(lambda q:(q[0],q[1],-.3))(slp(u,v)),2,2,C2,flip=True); [cm.grid(lambda u,v,s=s:(s*(wr/2+.05),-LR*(1-u),(HR*u+.5)*v-.3*(1-v)),12,1,C2,flip=f) for s in(-1,1) for f in(False,True)]; cm.grid(lambda u,v:((u-.5)*wr,0,HR*v),2,1,C2); cm.grid(lambda u,v:((u-.5)*wr,0,HR*v),2,1,C2,flip=True)
# the candles, once they are in: one each, flame apart
def candle(p,x,y,z,hue,h=2.3,r=.105):
    p.grid(lambda u,v:(lambda a,k:(x+k*math.cos(a),y+k*math.sin(a),z+v*h))(u*2*pi,r*(1+.16*math.cos((u*2*pi+v*9)*3))),24,44,'x',closed_u=True,cut=True,mfn=lambda u,v:f'PLAIN_{hue}_.35_0' if math.cos((u*2*pi+v*9)*3)<-.1 else 'PLAIN_f4eee2_.35_0'); p.lathe([(0,h+.02),(r*.98,h)],'PLAIN_f4eee2_.3_0',16,c=(x,y,z)); p.tube([(x,y,z+h),(x+.004,y,z+h+.08),(x+.018,y,z+h+.14)],.012,'PLAIN_1a1410_.9_0',5)
for i,(x,y) in enumerate(CA): q=P(f'N_candle{i}',(x,y,T0+.02)); candle(q,0,0,0,HU[i])
L('flame'); q=P('FLAME'); q.lathe([(0,0),(.05,.03),(.085,.11),(.080,.21),(.040,.36),(.011,.49),(0,.52)],'EMIT_ffb850_9',16); q.lathe([(0,-.005),(.03,.02),(.034,.06),(0,.10)],'EMIT_6a8aff_2',10)
# ================ hats, plates, lemonade, crackers
L('hat'); p=P('HAT'); hc=lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),.15+10*v))(u*2*pi,3.5*(1-v)+.10)
p.grid(hc,56,24,'x',closed_u=True,cut=True,mfn=lambda u,v:[f'PLAIN_{h}_.5_0' for h in('d8404a','f4ecd8','3a7ab0','f0c040')][int(u*12+v*3)%4]); p.grid(lambda u,v:(lambda q:(q[0]*.985,q[1]*.985,q[2]))(hc(u,v)),32,8,C2,closed_u=True,flip=True)
for i in range(30): a=i*2*pi/30; p.lathe([(0,-.30),(.32,-.12),(.32,.12),(0,.30)],C2,8,c=(3.62*math.cos(a),3.62*math.sin(a),.30))
for i in range(60): a,b_=R(0,6.28),R(-1.5,1.5); d=V((math.cos(a)*math.cos(b_),math.sin(a)*math.cos(b_),math.sin(b_))); p.tube([(0,0,10.3),tuple(V((0,0,10.3))+d*1.15)],.11,[f'PLAIN_{h}_.9_0' for h in('f0c040','d8404a','f4ecd8')][i%3],4)
p.tube([(3.5,0,.3),(4.2,.6,.12),(3.4,2.2,.08),(.4,3.9,.08),(-3.0,2.6,.08),(-3.5,.2,.3)],.05,'PLAIN_f4ecd8_.8_0',5,smoothn=5)
L('lemonade'); p=P('GLASS_beaker'); p.lathe([(0,.35),(2.4,.35),(2.9,9.6),(3.05,9.7),(3.05,9.9),(2.75,.10),(2.6,0),(0,0)],'GLASS_clear',44,cap=False); q=P('DRINK'); q.lathe([(0,.42),(2.32,.42),(2.76,7.6),(0,7.62)],'ICE_f0d860',40); q.tube([(-1.6,0,.8),(1.3,.4,8.6),(2.3,.5,11.0),(4.0,.4,12.0)],.26,'PLAIN_f4ecd8_.4_0',9,smoothn=4); [q.torus((-1.6+2.9*t,.4*t,.8+7.8*t),.27,.05,C1,10,4) for t in np.linspace(.1,1,14)]; [q.lathe([(0,-.12),(.13,0),(0,.12)],'PLAIN_fffbe0_.05_0',7,c=(R(-2,2),R(-2,2),R(5,7.7))) for _ in range(26)]; q.colbox((0,0,5),(4.8,4.8,10))
with q.at(-2.0,.2,8.1,ry=.5): q.lathe([(0,-.14),(1.35,-.14),(1.4,0),(1.35,.14),(0,.14)],'PLAIN_f0d040_.4_0',22,'x'); q.lathe([(0,.15),(1.12,.15),(1.12,.16)],'PLAIN_f8f0c0_.3_0',20,'x'); [q.tube([(.17,0,0),(.17,1.05*math.cos(a),1.05*math.sin(a))],.03,'PLAIN_fffce8_.4_0',4) for a in[i*pi/4 for i in range(8)]]
L('plates'); p=P('PLATES')
for i in range(5): z=.34*i; ox,oy=R(-.4,.4),R(-.4,.4); p.lathe([(0,z),(3.8,z),(5.0,z+.72),(5.7,z+.80),(5.7,z+.90),(5.0,z+.84),(3.8,z+.14),(0,z+.14)],[C2,'PLAIN_3a7ab0_.6_0','PLAIN_f0c040_.6_0'][i%3],40,c=(ox,oy,0)); 
[p.box((R(-1.5,1.5),R(-1.5,1.5),1.72),(.7,.7,.45),CK,.08,1,rot=(0,0,R(0,3))) for _ in range(0)]; p.colbox((0,0,.8),(8,8,1.6))
for i in range(5): # napkins folded into boats
    with p.at(8+i*.0,-6+i*3.1,0,rz=.4*i): p.poly([(0,1.9),(1.5,0),(-1.5,0)],C1 if i%2 else 'PLAIN_3a7ab0_.8_0',.12,axis='y'); p.poly([(-1.3,.8),(1.3,.8),(1.9,0),(-1.9,0)],C2,.42,axis='y')
L('cracker'); p=P('CRACKER')
with p.at(0,0,1.6): 
    p.grid(lambda u,v:(lambda x,a:(lambda r:(x,r*math.cos(a),r*math.sin(a)))(1.55*(1-.70*math.exp(-((abs(x)-4.2)/.55)**2))+.16*(abs(x)>4.6)*math.sin(a*14)*(abs(x)-4.4)/2))((v-.5)*14,u*2*pi),64,52,'x',closed_u=True,flip=True,mfn=lambda u,v:'PLAIN_d8a838_.25_1' if abs(abs((v-.5)*14)-2.9)<.25 or abs(abs((v-.5)*14)-6.7)<.4 else 'PLAIN_a8283a_.28_0' if abs((v-.5)*14)<4.2 else 'PLAIN_2f7a5a_.3_0'); [p.torus((s*4.2,0,0),.55,.14,'PLAIN_d8a838_.25_1',18,6,'x') for s in(-1,1)]; p.lathe([(0,0),(1.0,0),(1.05,.05),(0,.08)],C2,24,'y',c=(0,-1.52,0),rot=(0,0,pi)); word(p,'PULL~',(0,-1.63,0),2.4,.6)
p.colbox((0,0,1.5),(13,2.6,3))
# ================ seven balloons, tied to a stone
L('balloons'); p=P('STONE'); rock(p,(0,0,1.1),(2.2,1.8,1.3),'rock#8a8578@s0',3,20)
[p.torus((0,0,.9+.2*i),2.0,.05,C2,24,4,rot=(.2*i-.2,.1,0)) for i in range(3)]
for i in range(7):
    a=i*2*pi/7; d=[7,4,8,3,7.5,5,1][i]; H=[34,43,38,50,31,40,57][i]; b=P(f'A_balloon{i}',(0,0,2.2)); q=V((d*math.cos(a),d*math.sin(a),H)); r=4.1
    def bl(u,v,q=q,r=r): t=v*pi; k=r*math.sin(t)*(1 if t<pi/2 else 1-.20*((t-pi/2)/(pi/2))**2); z=r*1.16*math.cos(t) if t<pi/2 else -r*1.34*math.sin(t-pi/2); return(q.x+k*math.cos(u*2*pi),q.y+k*math.sin(u*2*pi),q.z+z)
    b.grid(bl,36,26,f'PLAIN_{HU[i]}_.10_0',closed_u=True,flip=True,smooth=True); b.lathe([(0,.1),(.18,.0),(.45,-.42),(.40,-.45),(0,-.1)],f'PLAIN_{HU[i]}_.3_0',12,c=(q.x,q.y,q.z-r*1.34)); b.tube([tuple(V((0,0,0)).lerp(V((q.x,q.y,q.z-r*1.34-.3)),t)+V((0,0,-1.6*math.sin(t*pi)))) for t in np.linspace(0,1,9)],.05,C2,4)
# ================ a present, that comes apart
L('present'); ANG['present']=(.7,-1.2,.4); X,Y,Z=10.6,6.0,9.3; PB='PLAIN_2f5a94_.35_0'; GS='PLAIN_f0c850_.25_1'; RD_='PLAIN_c22c44_.28_0'
def panel(nm,o,w,h,fr): # one side of the paper: hinged at its foot, or at the back for the lid
    p=P('A_wrap'+nm,o); e1,e2,n_=fr
    pt=lambda x,y,k=0:tuple(V(e1)*x+V(e2)*y+V(n_)*k)
    p.grid(lambda u,v:pt((u-.5)*w,v*h,.04+.05*math.sin(u*9+v*5)*math.sin(v*pi)*math.sin(u*pi)),14,12,PB); p.grid(lambda u,v:pt((u-.5)*w,v*h,-.02+.05*math.sin(u*9+v*5)*math.sin(v*pi)*math.sin(u*pi)),14,12,C2,flip=True)
    rr=random.Random(ord(nm[0])*7)
    for i in range(int(w*h/2.6)):
        x,y=(rr.random()-.5)*(w-.8),.4+rr.random()*(h-.8); r=.20+.16*rr.random(); a0=rr.random()*3; T=p.stack[-1]; vs=[p.bm.verts.new(T@V(pt(x+r*(1 if j%2==0 else .42)*math.cos(a0+j*pi/5),y+r*(1 if j%2==0 else .42)*math.sin(a0+j*pi/5),.11))) for j in range(10)]; fc=p.bm.faces.new(vs); fc.material_index=p.mi(GS)
    p.grid(lambda u,v:pt((u-.5)*1.05,v*h,.13),1,8,RD_); 
    if nm in 'NSU': p.grid(lambda u,v:pt((u-.5)*w,h*.5+(v-.5)*(0 if nm!='U' else 1.05),.135),8,1,RD_) if nm=='U' else None
panel('S',(0,-Y/2,0),X,Z,((1,0,0),(0,0,1),(0,-1,0))); panel('N',(0,Y/2,0),X,Z,((-1,0,0),(0,0,1),(0,1,0))); panel('E',(X/2,0,0),Y,Z,((0,1,0),(0,0,1),(1,0,0))); panel('W',(-X/2,0,0),Y,Z,((0,-1,0),(0,0,1),(-1,0,0))); panel('U',(0,-Y/2,Z),X,Y,((1,0,0),(0,1,0),(0,0,1)))
bw=P('A_bow',(0,0,Z+.1))
for k in range(8):
    a=k*2*pi/8+.2*(k%2); ln=3.0 if k%2 else 2.3; up=1.2 if k%2 else 2.2
    def lp(u,v,a=a,ln=ln,up=up): t=u*2*pi; r_=ln*(1-math.cos(t))/2; z=.1+up*math.sin(t)*.62*(.6+.4*math.sin(u*pi))+up*.55*(1-math.cos(t))/2; o=(v-.5)*1.05*(.35+.65*math.sin(max(.03,min(.97,u))*pi)); return(r_*math.cos(a)-o*math.sin(a),r_*math.sin(a)+o*math.cos(a),z)
    bw.grid(lp,20,3,RD_,smooth=True); bw.grid(lp,20,3,RD_,flip=True,smooth=True)
bw.lathe([(0,.1),(.7,.2),(.85,.9),(.5,1.6),(0,1.8)],RD_,18); [(bw.grid(tl,14,2,RD_,smooth=True),bw.grid(tl,14,2,RD_,flip=True,smooth=True)) for a in(-1.2,-1.9) for tl in[lambda u,v,a=a:(4.6*u*math.cos(a)-(v-.5)*1.0*math.sin(a),4.6*u*math.sin(a)*.62+(v-.5)*1.0*math.cos(a),.25+.4*math.sin(u*8)*(1-u)-.0)]]
tg=P('A_tag',(2.6,-Y/2-.2,Z*.72)); tg.box((0,-.12,-1.2),(3.4,.05,2.0),C2,.02,1,rot=(0,.12,0)); word(tg,'TO YOU~',(0,-.16,-.9),2.6,.52); word(tg,'FROM ALL OF US~',(.05,-.16,-1.6),3.0,.42); tg.tube([(0,0,2.6),(.2,-.1,1.2),(0,-.1,-.3)],.05,RD_,5,smoothn=3)
bx=P('COL_present'); bx.box((0,0,Z/2),(X,Y,Z),C2)
# ================ poles and flags, sweets, streamers
L('pole'); p=P('POLE'); p.grid(lambda u,v:(.42*math.cos(u*2*pi),.42*math.sin(u*2*pi),30*v),18,60,'x',closed_u=True,cut=True,mfn=lambda u,v:C2 if (u*2+v*16)%1<.5 else C1); p.lathe([(0,30),(.5,30),(.6,30.5),(.35,31),(0,31.2)],'PLAIN_d8a838_.25_1',16); p.colbox((0,0,8),(1,1,16)); p.lathe([(0,0),(1.3,0),(1.2,.5),(.5,.9),(.42,1.2)],WD2,20)
[p.tube([(0,0,28.4),(1.2*s,0,29.2),(2.2*s,0,28.6),(2.3*s,0,27.4)],.10,'PLAIN_2a2420_.5_0',6,smoothn=4) for s in(1,)]; lm=P('LAMPION',(2.3,0,24.9)); lm.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),2.5*v))(u*2*pi,1.25*math.sin(max(.10,min(.90,v))*pi)**.6*(1+.035*math.cos(v*pi*22))),28,40,'EMIT_ffb868_1.7',closed_u=True,smooth=True); [lm.torus((0,0,z),.42,.09,'PLAIN_2a2420_.5_0',18,5) for z in(.12,2.42)]; lm.tube([(0,0,-.0),(0,0,-1.4)],.06,'PLAIN_c43a34_.8_0',4)
L('bunting'); p=P('FLAGS'); sag=5.0; LN=40
cv=lambda t:V(((t-.5)*LN,0,-sag*(1-(2*t-1)**2))); p.tube([tuple(cv(t)) for t in np.linspace(0,1,41)],.07,C2,5,cap=False)
for i in range(13):
    t0,t1=(i+.10)/13,(i+.90)/13; a,b_=cv(t0),cv(t1); m=(a+b_)/2; h=3.3; sw=.35*math.sin(i*2.1)
    f=lambda u,v,a=a,b_=b_,m=m,sw=sw:tuple((a*(1-u)+b_*u)*(1-v)+(m+V((0,sw,-h)))*v+V((0,.18*math.sin(u*pi*2+i)*v*(1-v)*3,0))); p.grid(f,6,6,f'PLAIN_{HU[i%7]}_.85_0'); p.grid(f,6,6,f'PLAIN_{HU[i%7]}_.85_0',flip=True)
for i in range(4):
    L('sweet'+str(i)); p=P('SWEET')
    with p.at(0,0,.75,rz=.4): p.lathe([(0,-1.0),(.62,-.75),(.76,0),(.62,.75),(0,1.0)],f'PLAIN_{HU[i*2%7]}_.10_0',18,'x'); [p.grid(lambda u,v,s=s:(s*(.95+1.1*v),(.10+.75*v)*math.cos(u*2*pi)*(1+.25*math.sin(u*2*pi*7)*v),(.10+.60*v)*math.sin(u*2*pi)*(1+.25*math.sin(u*2*pi*7)*v)),42,4,f'PLAIN_{HU[i*2%7]}_.10_0',closed_u=True,flip=f) for s in(-1,1) for f in(False,True)]
finish('party',4,20,6.0)
