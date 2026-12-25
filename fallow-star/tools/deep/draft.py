"""What is behind the head of the Draught: a length of floor, three metres of it at a time, forty-six times. draft.py [look]. +y is forward, z up; the origin is in the middle of it, at the hips; metres"""
from roomkit import *
SP[0]=900
B1='wood#a8855c@s2'; B2='planks@s2'; B3='wood#7a5a3c@s3'; B4='wood#c09a68@s1'; PT='paint#a8b0a0@s2'; NL='rustmetal@s0'; FL='felt#4a3c38@s1'; HRR='coir@s1'; PL='plaster@s2'; AM='EMIT_ffa838_2.2'
rr=random.Random(12)
def plank(p,x0,w,y0,y1,th,m,seed,jag=(1,1),uv=None): # a floorboard with broken ends, flat on z=0
    r=random.Random(seed); n=7; e=lambda y,s,k:[(x0-w/2+w*i/n,y+s*(r.uniform(-.05,.30) if k else 0)) for i in range(n+1)]
    a=e(y0,-1,jag[0]); b_=e(y1,1,jag[1])[::-1]; p.poly(a+b_,m,th,'z',bev=.03); q=Q_=None
def nail(p,x,y,z,s=1.): p.lathe([(0,-.05),(.15*s,-.05),(.17*s,.0),(.15*s,.05),(.07*s,.085),(0,.09)],NL,9,c=(x,y,z),rot=(rr.uniform(-.15,.15),rr.uniform(-.15,.15),0))
def knot(p,x,y,z,s,look=0): # a knot in the wood, that has opened
    for i,(R_,h,m) in enumerate(((1.18,.02,B3),(1.0,.055,WDK),(.82,.075,B3),(.66,.05,WDK))): p.torus((x,y,z+h*s),R_*s*.52,.085*s,m,22,6)
    p.lathe([(.36*s,.0),(.34*s,.05*s),(.24*s,.13*s),(.0,.17*s)],AM,20,c=(x,y,z)); p.box((x+look*s*.06,y,z+.150*s),(.085*s,.42*s,.05*s),BK,.02)
    for sg_ in(-1,1): p.grid(lambda u,v:(lambda a,q:(x+sg_*(.42*s*math.sin(a)*(1-.45*q)+.02),y+.46*s*math.cos(a)*(1-.10*q),z+.03*s+.17*s*math.sin(q*1.35)))(.25+u*(pi-.5),v),12,4,B3,smooth=True,flip=sg_>0) # lids of the same wood
A5=[-62,-32,0,32,62]
def shell(p,mats,seed,skip=(),L0=-1.95,L1=1.75,nails=True):
    r=random.Random(seed); out=[]
    for i,d in enumerate(A5):
        t=math.radians(d); c=(3.05*math.sin(t),0,-1.35+2.85*math.cos(t)); out.append((c,t))
        if i in skip: continue
        with p.at(c[0],0,c[2],0,t,0):
            with p.at(0,0,0,-.045,0,0): plank(p,0,1.50+r.uniform(-.05,.05),L0+r.uniform(-.2,.15),L1+r.uniform(-.1,.15),.24,mats[i%len(mats)],seed*7+i,(1,r.random()<.5)); [nail(p,sx*.45+r.uniform(-.06,.06),y+r.uniform(-.06,.06),.27,.8) for y in((1.35,-1.55) if nails else ()) for sx in(-1,1)]
    return out
def under(p,seed): # joists across, laths, plaster, and what hangs down
    r=random.Random(seed)
    for y in(-.95,.75): p.poly([(-2.95,-.95),(-2.5,.15),(-1.6,1.0),(0,1.42),(1.6,1.0),(2.5,.15),(2.95,-.95),(2.4,-1.05),(1.5,-.3),(0,-.05),(-1.5,-.3),(-2.4,-1.05)],WDK,.34,'y') if False else None; [beam(p,(-2.75,y,-.55),(2.75,y,-.55),.36,.62,WDK,seed+int(y*3),6),beam(p,(-2.7,y,-.6),(-1.2,y,1.0),.30,.34,B3,seed+2,4),beam(p,(2.7,y,-.6),(1.2,y,1.0),.30,.34,B3,seed+3,4)]
    for i in range(9): x=-2.3+i*.575; p.box((x,-.1,-.92+.05*math.sin(i*2)),(.36,3.3,.07),B4,0,rot=(0,r.uniform(-.1,.1),r.uniform(-.03,.03)))
    p.grid(lambda u,v:((u-.5)*4.4,(v-.5)*2.7+.2*math.sin(u*9),-1.06-.10*nz(u*4,v*3,seed,1.)-.10*math.sin(u*pi)),12,8,PL,smooth=True,flip=True)
    for i in range(7): x=r.uniform(-2.4,2.4); y=r.uniform(-1.4,1.4); l=r.uniform(.6,1.5); p.tube([(x,y,-1.0),(x+r.uniform(-.2,.2),y-.2,-1.0-l*.5),(x+r.uniform(-.3,.3),y-.5,-1.0-l)],.035,HRR,3,smoothn=2)
    for s in(-1,1): # felt down the sides, and the socket of a leg: a door-knob, brass
        p.grid(lambda u,v:(s*(2.62+.16*math.sin(v*pi)+.07*math.sin(u*21+v*3)),(u-.5)*3.4,-.25-1.15*v-.14*abs(math.sin(u*11+seed))*v),22,5,FL,smooth=True,flip=s<0); p.grid(lambda u,v:(s*(2.58+.16*math.sin(v*pi)+.07*math.sin(u*21+v*3)),(u-.5)*3.4,-.25-1.15*v-.14*abs(math.sin(u*11+seed))*v),22,5,FL,smooth=True,flip=s>0)
        with p.at(s*2.72,0,-.30,0,s*pi/2,0): p.lathe([(0,-.25),(.62,-.25),(.66,-.12),(.50,-.02),(.28,.03),(.26,.20),(.44,.34),(.47,.50),(.36,.64),(0,.68)],BR,20)
def dust(p,seed,n=5):
    r=random.Random(seed)
    for i in range(n): a=math.radians(r.uniform(-34,34)); rock(p,(3.2*math.sin(a),r.uniform(-1.4,1.2),-1.32+3.10*math.cos(a)),(r.uniform(.22,.5),r.uniform(.2,.45),r.uniform(.12,.22)),'felt#8a8078@s1',seed*3+i,9,1.4)
def crest(p,seed): # nails that have come up, bent back
    r=random.Random(seed)
    for sg_ in(-1,1):
        for y in(-1.1,.1,1.2):
            t=math.radians(sg_*47+r.uniform(-3,3)); x,z=3.22*math.sin(t),-1.35+3.02*math.cos(t); h=r.uniform(.55,.95); q=[(x,y,z-.1),(x+sg_*h*.35,y-.05,z+h*.45),(x+sg_*h*.55,y-.35,z+h*.72),(x+sg_*h*.55,y-.75,z+h*.70)]; p.tube(q,.055,NL,6,smoothn=3); p.lathe([(0,0),(.13,0),(.13,.06),(0,.07)],NL,8,'y',c=(q[-1][0],q[-1][1]-.04,q[-1][2]))
L('seg_a'); p=P('SEGA'); o=shell(p,[B1,B2,B1,B3,B1],1); under(p,1); crest(p,1); dust(p,1,4)
for i,y in((1,.25),(3,-.45)):
    c,t=o[i]
    with p.at(c[0],0,c[2],0,t,0): knot(p,.05,y,.26,.95,0)
L('seg_b'); p=P('SEGB'); o=shell(p,[B2,B1,B3,B1,B2],2); under(p,2); crest(p,2)
with p.at(0,0,o[2][0][2]): p.box((0,-.1,.28),(1.30,3.5,.035),'cloth#8a2430@s1',.01); [p.box((sx*.60,-.1,.302),(.07,3.5,.02),'cloth#d8a848@s0') for sx in(-1,1)]; [(p.cyl((0,y,.35),.05,1.75,BR,8,'x'),[p.lathe([(0,0),(.085,.03),(.10,.09),(.05,.16),(0,.18)],BR,8,'x',c=(sx*.88,y,.35),rot=(0,0,pi if sx<0 else 0)) for sx in(-1,1)]) for y in(-1.2,.9)] # the stair carpet, with the rods still in
for i,y in((0,.2),(4,.2)):
    c,t=o[i]
    with p.at(c[0],0,c[2],0,t,0): knot(p,0,y,.26,.70)
L('seg_c'); p=P('SEGC'); o=shell(p,[B1,B3,B1,B2,B3],3,skip=(2,)); under(p,3); crest(p,3); dust(p,3,2) # a trapdoor, with a light on under it
with p.at(0,0,o[2][0][2]): p.box((0,0,-.10),(1.30,3.0,.05),'EMIT_ffc070_1.5'); [p.box((sx*.70,0,.12),(.16,3.5,.26),WDK,.03) for sx in(-1,1)]; [p.box((0,sy*1.62,.12),(1.5,.18,.26),WDK,.03) for sy in(-1,1)]
with p.at(0,1.52,o[2][0][2]+.27,.085,0,0): [plank(p,-.40+.40*i,.38,-3.02,0,.14,B4 if i%2 else B2,40+i,(0,0)) for i in range(3)]; [p.box((0,y,.17),(1.16,.22,.07),B3,.02) for y in(-.45,-2.5)]; p.torus((0,-2.2,.26),.20,.035,BR,18,7,'z'); p.lathe([(0,0),(.12,0),(.12,.05),(0,.08)],BR,10,c=(0,-2.0,.20)); [p.box((sx*.36,-.08,.18),(.14,.42,.05),BR,.02) for sx in(-1,1)]
L('seg_d'); p=P('SEGD'); o=shell(p,[PT,B1,B2,B1,PT],4); under(p,4); crest(p,4); dust(p,4,3) # skirting on the sides of it, and somebody's front door in the skirting
for sx,i in((-1,0),(1,4)):
    c,t=o[i]
    with p.at(c[0],0,c[2],0,t,0):
        p.box((0,-.1,.29),(1.2,3.3,.06),PT,.02); s=sx
        with p.at(0,.25,.32,0,0,-s*pi/2): p.poly([(-.42,-.52),(.42,-.52),(.42,.1)]+[(.42*math.cos(a),.1+.42*math.sin(a)) for a in np.linspace(.3,pi-.3,9)]+[(-.42,.1)],BK,.012); p.poly([(-.30,-.52),(.30,-.52),(.30,.1)]+[(.30*math.cos(a),.1+.30*math.sin(a)) for a in np.linspace(.3,pi-.3,9)]+[(-.30,.1)],'EMIT_ffb050_1.8',.02); p.box((.14,-.22,.03),(.05,.62,.03),BK); p.box((-.46,-.20,.05),(.05,.64,.55),'paint#7a2a20@s0',.01)
c,t=o[2]
with p.at(c[0],0,c[2]): knot(p,-.1,-.3,.26,1.1)
L('seg_e'); p=P('SEGE'); o=shell(p,[B3,B2,B1,B1,B2],5); under(p,5); crest(p,5) # the wiring: a round box, and flex, cleated
with p.at(0,0,o[2][0][2]): p.lathe([(0,.26),(.52,.26),(.54,.40),(.46,.52),(.10,.56),(0,.56)],'boot#2a2220@s0',24,c=(0,.3,0)); p.lathe([(0,.55),(.09,.55),(.09,.62),(0,.62)],BR,8,c=(0,.3,0)); [p.tube([(x*.8,-1.9,.32),(x*.5,-1.0,.33),(x*.3,-.2,.38)],.07,HRR,7,smoothn=4) for x in(-.35,.35)]; p.tube([(.05,.8,.38),(.12,1.3,.33),(.0,1.9,.32)],.09,HRR,7,smoothn=4); [p.box((x,y,.32),(.34,.12,.12),IV,.03) for x,y in((-.23,-1.2),(.23,-1.2),(.06,1.35))]
for i,y in((1,-.4),(3,.5)):
    c,t=o[i]
    with p.at(c[0],0,c[2],0,t,0): knot(p,-.05,y,.26,.8)
L('tail'); p=P('TAIL'); o=shell(p,[B1,B3,B2,B1,B3],6,L0=-2.6); under(p,6); crest(p,6) # the back door: a flap for letters. It claps
with p.at(0,-2.35,.55,-.2,0,0): p.box((0,0,0),(1.9,.16,1.5),PT,.04); p.box((0,-.10,.10),(1.45,.10,.62),BR,.04); p.box((0,-.17,.10),(1.15,.05,.34),BR,.03,rot=(.35,0,0)); p.box((0,-.13,.10),(1.18,.04,.36),BK); word(p,'NO DRAUGHTS',(0,-.095,-.48),1.6,.30)
for i in range(60): x=-1.0+i*2/59; p.tube([(x,-2.3,-.25),(x+.02*math.sin(i),-2.5,-.9),(x*1.05+.04*math.sin(i*3),-2.7,-1.5-.1*math.sin(i*2.1))],.022,'hair#2a221c@s0',3)
# ---- the legs: banisters, along +z from the hip; a bent nail to stand on
def spindle(p,L_,r,m,flip=0): PR_=[(0,0),(.62,.0),(.70,.02),(.70,.10),(.46,.12),(.80,.15),(.92,.18),(.78,.21),(.42,.235),(.52,.27),(.86,.36),(.94,.44),(.80,.56),(.56,.68),(.44,.755),(.80,.785),(.88,.805),(.74,.83),(.40,.85),(.60,.88),(.60,.96),(.5,1.),(0,1.)]; p.lathe([(a*r,(1-h if flip else h)*L_) for a,h in(PR_[::-1] if flip else PR_)],m,14)
L('leg1'); p=P('LEG1'); spindle(p,3.3,.38,B4); p.lathe([(0,-.30),(.30,-.22),(.38,0),(.30,.22),(0,.30)],BR,14); p.torus((0,0,1.6),.36,.03,NL,18,5)
L('leg2'); p=P('LEG2'); spindle(p,3.9,.30,WR,1); p.lathe([(0,-.34),(.30,-.26),(.36,0),(.30,.26),(0,.34)],BR,14); p.tube([(0,0,3.8),(0,0,4.5),(0,-.05,4.9),(0,-.02,5.15)],.085,NL,8,smoothn=3); p.lathe([(.085,0),(.02,.32),(0,.40)],NL,8,c=(0,-.02,5.12)); p.torus((0,0,3.86),.17,.05,BR,14,6)
ANG.update({'seg_a':(.75,.8,.55),'seg_b':(.75,.8,.55),'seg_c':(-.55,.7,.8),'seg_d':(1.1,.35,.25),'seg_e':(.75,.8,.6),'tail':(-.55,-1.,.35),'leg1':(1.1,.3,.1),'leg2':(1.1,.3,.1)})
finish('draft',4)
