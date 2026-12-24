"""The Long Acre: an allotment that got up and left. Nine hundred metres of stalk with a cloche hung every twenty-four, each a different bed, every one with its lamp lit. These are the pieces; colossi strings them together."""
from bigkit import *
IR='PLAIN_4a5a50_.55_.7'; BR='brass#c8b070@s1'; TC='slip#b8623e@s2'; SO='soil#4a3626@s1'; W_='wood#8a7250@s2'; LF='felt#9ccc74'; LD='felt#78a85c'; LB='felt#a8d4c4'; TW='coir#b8a070'; ST='skin#c08a80@s1'; rnd_=random.Random(7); U=rnd_.uniform
def leaf(p,o,d,up,L_,W,m,curl=.25,cup=.2,tip=1.,nu=5,nv=6,wav=.0):
    d=V(d).normalized(); up=V(up); s=d.cross(up); s=s.normalized() if s.length>1e-4 else V((1,0,0)); n=s.cross(d); o=V(o); ph=U(0,6)
    def f(u,v): x=(u-.5)*2; w=W*((math.sin(min(1,v*1.18+.04)*pi)**.75 if tip else math.sin(min(1,.06+v*.80)*pi)**.6)+.02); return tuple(o+d*(L_*v)+s*(x*w)+n*(-curl*L_*v*v+cup*w*x*x+wav*w*math.sin(x*7+v*9+ph)*abs(x)))
    p.grid(f,nu,nv,m); p.grid(lambda u,v:tuple(V(f(u,v))-n*.03),nu,nv,m,flip=True)
def vine(p,q,m,r=.07,n=9,L_=.9,lm=LF): p.tube(q,r,m,5); [leaf(p,q[i],(U(-1,1),U(-1,1),U(-.5,.6)),(0,0,1),L_*U(.7,1.2),L_*.42,lm,.3,.15,nu=4,nv=5) for i in range(1,len(q)-1,max(1,len(q)//n))]
def tag(p,c,t,w=2.2,h=.7,yaw=0.):
    with p.look((c[0]+math.sin(yaw),c[1]-math.cos(yaw),c[2])) if False else p.at(*c,rz=yaw): p.box((0,0,0),(w,.08,h),'PLAIN_e8dcc0_.8_0',.03); p.box((0,-.05,0),(w*.92,.004,h*.8),'DECAL_'+t+'~',face='y-') if False else p.box((0,-.045,0),(w*.92,.006,h*.8),'DECAL_'+t+'~')
# ---------------------------------------------------------------- the stalk
L('stem'); p=P('STEM'); f=lambda a,y:1.15*(1+.10*math.sin(y*.9+a)+.07*math.sin(a*3+y*1.7)+.05*nz(math.cos(a),y*.5,math.sin(a),2.2))*(1+.35*math.exp(-(y/1.6)**2)); p.grid(lambda u,v:(lambda a,y:(f(a,y)*math.cos(a),y,f(a,y)*math.sin(a)))(u*2*pi,-12.4+24.8*v),22,64,ST,closed_u=True)
for k in range(26): y=-11.5+k*.92; a=k*2.4; r=f(a,y); c=(r*math.cos(a)*.98,y,r*math.sin(a)*.98); p.lathe([(0,.0),(.30,.02),(.34,.14),(.20,.26),(0,.24)],'skin#e0b0a0',9,c=c,rot=(0,0,0)) if False else rock(p,c,(.30,.34,.30),'skin#d8a498',k,8,2.2)
q=[(1.35*math.cos(t*2.2),-12+24*t/10.,1.35*math.sin(t*2.2)) for t in np.linspace(0,10,60)]; vine(p,q,LD,.10,22,1.9,LF); q=[(1.42*math.cos(-t*1.4+1),-12+24*t/10.,1.42*math.sin(-t*1.4+1)) for t in np.linspace(0,10,50)]; p.tube(q,.07,'PLAIN_a81c20_.8_0',5)
p.torus((0,0,0),1.75,.22,BR,28,8,axis='y'); [p.torus((0,y,0),1.45,.10,IR,22,6,axis='y') for y in(-6,6)]
for y,s in((-8.,1),(-3.4,-1),(4.4,1),(9.4,-1)): b0=(s*1.1,y,.5); vine(p,[b0,(s*2.6,y+.3,1.5),(s*3.9,y+.2,1.2),(s*4.8,y,-.2)],LD,.09,3,2.4,LF); rock(p,(s*4.9,y,-.9),(.45,.45,.85),'PLAIN_c8402c_.3_0',int(y*3),10,2.2)
# ---------------------------------------------------------------- the glass
def cage(name,tray):
    L(name); p=P('CAGE'); PR_=[(8.0,-16.0),(8.05,-13.5),(7.85,-10.5),(7.2,-7.6),(5.9,-5.2),(4.1,-3.7),(2.2,-2.9),(1.0,-2.6)]; pr=lambda t:(np.interp(t,np.linspace(0,1,8),[a for a,_ in PR_]),np.interp(t,np.linspace(0,1,8),[b for _,b in PR_]))
    for i in range(10): a=i*pi/5; p.tube([(pr(t)[0]*1.01*math.cos(a),pr(t)[0]*1.01*math.sin(a),pr(t)[1]) for t in np.linspace(0,1,22)],.13,IR,7)
    for t,r in((.0,.26),(.27,.13),(.55,.12),(1.,.2)): p.torus((0,0,pr(t)[1]),pr(t)[0]*1.01,r,IR,48,7)
    p.lathe([(1.0,-2.7),(1.3,-2.5),(.7,-2.2),(.6,-1.8),(1.0,-1.5),(1.05,-1.2),(.5,-.9),(.4,0)],BR,20); g=P('GLASSB'); g.lathe([pr(t) for t in np.linspace(0,1,20)],'GLASS_clear',44,cap=False)
    # the lamp on its hook
    p.tube([(0,0,-2.8),(.1,0,-3.8),(0,0,-4.6)],.09,IR,6); p.lathe([(.25,-4.5),(1.5,-5.1),(1.75,-5.5),(1.6,-5.5),(.3,-4.8)],'enamel#4a6a58@s1',22); p.lathe([(0,-6.4),(.42,-6.2),(.55,-5.8),(.4,-5.3),(0,-5.1)],'EMIT_ffd890_9',14)
    if tray:
        p.lathe([(7.4,-16.4),(8.7,-16.2),(9.0,-16.7),(8.8,-17.3),(8.2,-17.5),(7.0,-19.6),(6.6,-20.0),(0,-20.1)],TC,48); p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),-16.5+.35*nz(r*math.cos(a)*.5,r*math.sin(a)*.5,1,1.3)+.25*math.cos(r*2.2*.8)))(u*2*pi,7.9*(1-v)+.02),40,14,SO,closed_u=True,flip=True)
        for i in range(14): a=U(0,6.28); q0=(8.7*math.cos(a),8.7*math.sin(a),-16.4); vine(p,[q0,(9.4*math.cos(a+.05),9.4*math.sin(a+.05),-17.4),(9.5*math.cos(a-.04),9.5*math.sin(a-.04),-18.8-U(0,1.5)),(9.2*math.cos(a),9.2*math.sin(a),-20.5-U(0,2.4))],LD,.06,4,1.1,[LF,LD][i%2])
    else: p.torus((0,0,-16.0),8.1,.34,BR,48,8); tag(p,(0,-8.45,-15.2),'1_SUBMARINE',4.6,1.3); tag(p,(0,-8.45,-16.5),'(DWARF)',2.6,.9)
cage('bell',True); cage('pot',False)
# ---------------------------------------------------------------- what is grown
def cabbage(p,c,r,m=LB,seed=0):
    c=V(c)
    for k in range(17): a=k*2.4+seed; t=k/17; e=1.35-1.15*t; d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))) if t<.0 else V((math.cos(a)*math.sin(e),math.sin(a)*math.sin(e),math.cos(e))); leaf(p,tuple(c+V((math.cos(a),math.sin(a),0))*r*.12),tuple(d),(0,0,1),r*(1.15-.35*t),r*(.62-.2*t),m if k%3 else LF,-.30-.35*t,.35,nu=7,nv=7,wav=.07,tip=0)
    rock(p,tuple(c+V((0,0,r*.42))),(r*.42,r*.42,r*.40),'EMIT_c8f0a0_.6',seed,10,2.2)
L('crop1'); p=P('CROP'); [cabbage(p,(x,y,-16.4),1.75+.3*math.sin(i*3),[LB,'felt#a07aa0',LF][i%3],i) for i,(x,y) in enumerate(((0,0),(4.,.6),(-3.9,1.),(1.6,3.9),(-1.9,4.6),(2.1,-3.8),(-2.2,-3.7),(5.4,-3.2),(-5.4,-2.4),(5.0,4.0)))]; p.tube([(6.4,-1,-16.5),(6.3,-1,-12.6)],.1,W_,6); tag(p,(6.3,-1.15,-12.9),'JANUARY_KING',2.8,.8)
L('crop2'); p=P('CROP'); # beans, up nine poles
for i in range(9):
    a=i*2*pi/9; b0=V((5.0*math.cos(a),5.0*math.sin(a),-16.6)); t0=V((.5*math.cos(a+.3),.5*math.sin(a+.3),-6.9)); p.tube([tuple(b0),tuple((b0+t0)/2+V((U(-.1,.1),U(-.1,.1),0))),tuple(t0)],.12,W_,6); q=[tuple(b0+(t0-b0)*t+V((math.cos(t*20+i),math.sin(t*20+i),0))*.22) for t in np.linspace(.02,.95,34)]; vine(p,q,LD,.05,12,1.35,LF)
    for k in range(6): t=U(.2,.9); c=b0+(t0-b0)*t; o=V((math.cos(a+U(-.8,.8)),math.sin(a+U(-.8,.8)),0)); (p.tube([tuple(c+o*.2),tuple(c+o*.55-V((0,0,.8))),tuple(c+o*.6-V((0,0,1.9)))],.13,'felt#8ab04a',5) if k%2 else [leaf(p,tuple(c+o*.35+V((0,0,.25*j))),(o.x+U(-.5,.5),o.y+U(-.5,.5),.3),(0,0,1),.55,.26,'EMIT_e84a30_.5',.4,.3,nu=3,nv=4) for j in range(3)])
p.torus((0,0,-7.0),.62,.10,TW,18,5); p.lathe([(0,-16.4),(1.3,-16.4),(1.45,-14.3),(1.35,-14.2),(1.2,-16.0),(0,-16.0)],'steel#8aa0a0@s2',22,c=(0,.4,0)); p.tube([(1.2,.4,-15.9),(2.4,.4,-15.0),(3.2,.4,-13.9)],.16,'steel#8aa0a0@s2',8); p.lathe([(0,0),(.55,0),(.5,.2),(.15,.5)],'steel#8aa0a0@s2',14,c=(3.2,.4,-13.9)); p.torus((-.2,.4,-13.6),.9,.10,'steel#8aa0a0@s2',18,6,axis='y')
L('crop3'); p=P('CROP'); # sunflowers. They follow whatever is brightest
for i,(x,y,h) in enumerate(((0,0,8.6),(3.6,1.8,7.0),(-3.5,2.2,7.6),(1.8,-3.6,6.2),(-2.6,-3.3,6.8),(5.2,-1.6,5.2),(-5.4,-.6,5.6))):
    a=math.atan2(y,x) if i else -1.4; o=V((math.cos(a),math.sin(a),0)); t0=V((x,y,-16.6)); t1=t0+V((0,0,h))+o*.8; p.tube([tuple(t0),tuple(t0+V((0,0,h*.6))-o*.25),tuple(t1-o*.4+V((0,0,.2))),tuple(t1)],.17,LD,7); [leaf(p,tuple(t0+V((0,0,h*k))),(math.cos(k*9+i),math.sin(k*9+i),.35),(0,0,1),2.2*(1.1-k*.6),1.0*(1.1-k*.6),LF,.45,.1,nu=5,nv=6) for k in(.2,.35,.5,.65,.8)]; n=(o+V((0,0,.25))).normalized(); s=n.cross(V((0,0,1))).normalized(); u=s.cross(n); R0=1.15-.05*i
    for ring in range(2): [leaf(p,tuple(t1+n*(.12+.06*ring)+(s*math.cos(e)+u*math.sin(e))*R0*.8),tuple((s*math.cos(e)+u*math.sin(e))+n*(.25+.3*ring)),tuple(n),1.15-.2*ring,.27,'PLAIN_f0b428_.7_0' if ring else 'PLAIN_d88a18_.7_0',.25,.3,nu=4,nv=5) for e in np.linspace(0,2*pi,17,endpoint=False)+ring*.18]
    p.grid(lambda uu,v:(lambda e,r:tuple(t1+(s*math.cos(e)+u*math.sin(e))*r+n*(.30-.12*(r/R0)**2+.04*math.sin(e*13+r*20)*math.sin(r*22))))(uu*2*pi,R0*(1-v)),28,9,'terry#4a2c16',closed_u=True); p.grid(lambda uu,v:(lambda e,r:tuple(t1+(s*math.cos(e)+u*math.sin(e))*r-n*(.08+.2*(1-(r/R0)**2))))(uu*2*pi,R0*(1-v)),18,5,LD,closed_u=True,flip=True)
    if i==0: rock(p,tuple(t1+n*.28),(.50,.50,.50),'PLAIN_f4efe2_.12_0',2,16,2.); rock(p,tuple(t1+n*.62),(.25,.25,.20),'PLAIN_2a5a7a_.1_0',3,12,2.); rock(p,tuple(t1+n*.78),(.12,.12,.10),'PLAIN_060606_.05_0',4,10,2.)
L('crop4'); p=P('CROP'); WH='paint#e8e4d4@s2'
for k in range(4): z=-15.4+2.05*k; w=4.4-.32*k; [p.box((0,s*w/2,z),(w+.25,.22,1.95),WH,.05,rot=(s*.13,0,0)) for s in(-1,1)]; [p.box((s*w/2,0,z),(.22,w+.2,1.95),WH,.05,rot=(0,-s*.13,0)) for s in(-1,1)]
p.box((0,0,-8.25),(3.9,4.1,.25),'steel#8a9a98@s3',.05); [p.box((s*1.05,0,-7.75),(2.5,4.7,.18),'steel#8a9a98@s3',.05,rot=(0,s*.42,0)) for s in(-1,1)]; [p.box((x,y,-16.5),(.4,.4,1.2),W_,.05) for x in(-1.8,1.8) for y in(-1.8,1.8)]; p.box((0,-2.36,-15.9),(2.2,.12,.42),'EMIT_ffc050_5',.02); p.box((0,-2.9,-16.25),(3.0,1.2,.15),WH,.03)
for i in range(46): a=U(0,6.28); r=U(2.6,7.0); z=U(-15.5,-6.5); rock(p,(r*math.cos(a),r*math.sin(a),z),(.10,.16,.10),'EMIT_ffc860_3' if i%3 else 'PLAIN_2a1a10_.5_0',i,6,2.)
for i in range(16): a=U(0,6.28); r=U(4.4,7.2); q0=(r*math.cos(a),r*math.sin(a),-16.5); h=U(1.6,3.4); p.tube([q0,(q0[0]+U(-.2,.2),q0[1]+U(-.2,.2),-16.5+h)],.06,LD,5); [leaf(p,(q0[0],q0[1],-16.5+h),(math.cos(e),math.sin(e),.5),(0,0,1),.62,.2,['PLAIN_9a6ad0_.7_0','PLAIN_e8e0f0_.7_0','PLAIN_e87aa0_.7_0'][i%3],.4,.2,nu=3,nv=4) for e in np.linspace(0,2*pi,7,endpoint=False)]
L('crop5'); p=P('CROP'); # tea, laid for two
p.lathe([(0,-11.8),(3.0,-11.8),(3.1,-12.0),(3.0,-12.15),(.4,-12.3),(.32,-14.),(.5,-15.4),(1.5,-16.2),(1.6,-16.5),(0,-16.5)],'steel#c8d0c8@s2',36); p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),-11.72 if r<3.05 else -11.72-(r-3.05)*1.6+.1*math.sin(a*11)*(r-3.0)))(u*2*pi,4.3*v+.01),66,16,'linen#f0e8dc@s1')
for s in(-1,1):
    with p.at(s*5.0,.2,-16.5,0,0,-s*pi/2+.15*s): [p.tube([(x,y,0),(x*.9,y*.9,3.0)],.11,'steel#c8d0c8@s2',6) for x in(-1,1) for y in(-1,1)]; p.lathe([(0,3.0),(1.35,3.0),(1.45,3.15),(1.3,3.3),(0,3.25)],'terry#a83a3a@s1',22); p.tube([(-1.1,1.0,3.1),(-1.25,1.45,5.4),(0,1.75,6.9),(1.25,1.45,5.4),(1.1,1.0,3.1)],.12,'steel#c8d0c8@s2',7,smoothn=2); [p.tube([(x,1.1,3.2),(x*.9,1.55,5.8)],.06,'steel#c8d0c8@s2',5) for x in(-.6,-.2,.2,.6)]
    p.lathe([(0,0),(.75,.02),(.85,.10),(.3,.08),(.28,.12),(.42,.2),(.62,.62),(.64,.78),(.58,.78),(.5,.4),(0,.3)],'PLAIN_f2ece0_.15_0',22,c=(s*1.75,.5,-11.68)); p.torus((s*1.75+.72,.5,-11.2),.2,.05,'PLAIN_f2ece0_.15_0',12,5,axis='y')
p.lathe([(0,0),(.85,.0),(1.2,.45),(1.15,1.0),(.6,1.5),(.62,1.6),(.2,1.8),(.22,1.98),(0,2.02)],'PLAIN_7a2a2a_.2_0',26,c=(0,-1.0,-11.68)); p.tube([(1.0,-1.0,-11.1),(1.7,-1.0,-10.9),(1.95,-1.0,-10.2)],.14,'PLAIN_7a2a2a_.2_0',7); p.torus((-1.35,-1.0,-10.9),.45,.09,'PLAIN_7a2a2a_.2_0',14,5,axis='y'); p.lathe([(0,0),(.35,0),(.35,.1),(.12,.2),(.12,1.4),(0,1.5)],'PLAIN_f0e8d0_.4_0',12,c=(0,1.3,-11.68)); p.lathe([(0,1.45),(.16,1.7),(.1,2.1),(0,2.4)],'EMIT_ffc060_9',9,c=(0,1.3,-11.68)); [rock(p,(U(-6,6),U(-6,6)*.6+(4.5 if i%2 else -4.5),-16.4),(.5,.5,.35),'PLAIN_c8b8a0_.7_0',i,8) for i in range(12)]
L('crop6'); p=P('CROP'); # an apple tree, trained; one swing
def limb_(a,d,L_,r,k):
    a=V(a); d=V(d).normalized(); b=a+d*L_; p.tube([tuple(a),tuple(a+d*L_*.5+V((U(-.1,.1),U(-.1,.1),U(0,.12)))*L_),tuple(b)],r,'bark#8a7860@s1',9)
    if k: [limb_(tuple(a+d*L_*(.55+.45*j/2)),tuple(d*.7+V((U(-1,1),U(-1,1),U(-.1,.55)))),L_*U(.55,.75),r*.62,k-1) for j in range(3)]
    else: [leaf(p,tuple(a+d*L_*U(.2,1)),(U(-1,1),U(-1,1),U(-.4,.6)),(0,0,1),U(.7,1.05),.34,LF if j%2 else LD,.25,.15,nu=3,nv=4) for j in range(7)]; (rock(p,tuple(b-V((0,0,.3))),(.36,.36,.34),'PLAIN_c83028_.25_0' if U(0,1)<.7 else 'EMIT_ff6a40_1.4',int(U(0,99)),9,2.1) if U(0,1)<.55 else None)
limb_((0,0,-16.7),(.08,.05,1),4.6,.55,3); [p.tube([(3.0+x,1.0,-9.6),(3.0+x,1.0,-14.6)],.05,TW,5) for x in(-.8,.8)]; p.box((3.0,1.0,-14.7),(2.0,.8,.14),W_,.03)
# ---------------------------------------------------------------- lines let down
L('lines'); p=P('LINES')
for i in range(12):
    a=i*2*pi/12+U(-.12,.12); r=U(7.2,8.8); x,y=r*math.cos(a),r*math.sin(a); l=U(16,40); z1=-19-l; p.tube([(x,y,-17.5+(z1+17.5)*t) for t in np.linspace(0,1,14)],.055,'PLAIN_c8d8c8_.4_0',4); k=i%6
    with p.at(x,y,z1,0,0,U(0,6)):
        if k==0: p.tube([(0,0,0),(0,0,-2.0)],.12,W_,7); p.tube([(-.5,0,-3.3),(-.5,0,-2.3),(0,0,-2.0),(.5,0,-2.3),(.5,0,-3.3)],.08,'steel#9aa8a0@s1',6); p.tube([(0,0,-2.0),(0,0,-3.4)],.08,'steel#9aa8a0@s1',6)
        elif k==1: p.tube([(0,0,0),(0,0,-1.6)],.13,W_,7); p.grid(lambda u,v:((u-.5)*1.1*math.sin(min(1,(1-v)*1.6)*pi/2),.35*((u-.5)*2)**2-.2,-1.7-2.0*v),7,8,'steel#9aa8a0@s1'); p.grid(lambda u,v:((u-.5)*1.1*math.sin(min(1,(1-v)*1.6)*pi/2),.35*((u-.5)*2)**2-.14,-1.7-2.0*v),7,8,'steel#9aa8a0@s1',flip=True)
        elif k in(2,4): p.lathe([(0,-1.9),(.45,-1.6),(.62,-1.0),(.45,-.4),(.12,-.1),(0,0)],'EMIT_c8ffb0_3' if k==2 else 'EMIT_ffd080_3',12); p.torus((0,0,-1.0),.64,.05,IR,16,5); p.torus((0,0,-1.0),.64,.05,IR,16,5,axis='x')
        elif k==3: p.tube([(0,0,0),(0,0,-1.2),(.15,0,-2.2),(.7,0,-2.6),(1.1,0,-2.0),(.95,0,-1.6)],.09,'steel#9aa8a0@s1',7,smoothn=2); [leaf(p,(0,0,-1.0-.12*j),(math.cos(j*2.4),math.sin(j*2.4),-.8),(0,0,1),1.0,.13,'PLAIN_d83a5a_.6_0',.2,.1,nu=3,nv=4) for j in range(9)]
        else: p.lathe([(0,-2.6),(.9,-2.6),(1.15,-1.0),(1.25,-1.0),(1.2,-.75),(1.0,-.75),(.8,-2.3),(0,-2.3)],TC,20); cabbage(p,(0,0,-.95),.8,LF,i)
# ---------------------------------------------------------------- and the last one out
L('gateend'); p=P('GATE'); [p.box((x,0,-6.0),(.8,.8,13),W_,.08) for x in(-6.2,6.2)]; [p.lathe([(0,0),(.7,0),(.55,.4),(.2,.5),(.5,1.0),(.35,1.5),(0,1.6)],W_,12,c=(x,0,.5)) for x in(-6.2,6.2)]; [p.box((-5.2+1.15*i,.1*math.sin(i),-6.6),(.8,.22,8.2+1.6*math.sin(i/9*pi)),'paint#d8d4c4@s2',.05) for i in range(10)]; [p.box((0,.35,z),(11.6,.35,.8),W_,.05) for z in(-9.2,-4.2)]; beam(p,(-5.2,.4,-9.0),(5.2,.4,-4.4),.7,.3,W_,3); tag(p,(0,-.35,-5.2),'PLEASE_SHUT',6.4,1.2); tag(p,(0,-.35,-6.7),'THE_GATE',5.0,1.2); p.tube([(0,4,0),(0,1.5,.2),(-6.2,0,.2)],.3,ST,8,smoothn=2); p.tube([(0,4,0),(0,1.5,.2),(6.2,0,.2)],.3,ST,8,smoothn=2); p.lathe([(0,-1.9),(.5,-1.6),(.7,-1.0),(.4,-.2),(0,0)],'EMIT_ff7a50_8',14,c=(0,0,1.9)); [vine(p,[(x*6.2,-.5,-11),(x*6.7,-.6,-7),(x*5.8,-.5,-3),(x*6.4,.2,.4)],LD,.09,12,1.4,LF) for x in(-1,1)]
finish('acre',5)
