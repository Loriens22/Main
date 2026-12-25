"""What Errata leaves: the hole it goes in and out by, and the one book it does not care for, stood up like a tent. gnaw.py [look]. -y is the front, z up"""
from roomkit import *
SP[0]=600
r=random.Random(5)
L('hole'); p=P('NHOLE') # laid on the front of a case; the middle of it is the origin
def ring(R0,R1,y0,y1,m,k,sd,lob=9,am=.10):
    p.grid(lambda u,v:(lambda a,q:(q*math.sin(a),y0+(y1-y0)*v+.05*math.sin(a*17+sd),q*math.cos(a)))(u*2*pi,(R0+(R1-R0)*v)*(1+am*(.5*math.sin(u*2*pi*lob+sd)+.3*math.sin(u*2*pi*23+sd*2)+.3*math.sin(u*2*pi*5+sd*3)))),k,3,m,smooth=True,closed_u=True)
LY=[(5.95,5.35,-.36,-1.12,'slip#e6d6b0@s1'),(5.5,5.0,-1.12,-.84,'slip#d8c394@s1'),(5.10,4.6,-1.0,-.70,'slip#b89a68@s1'),(4.72,4.2,-.86,-.58,'newsprint#c0a878@s1'),(4.35,3.8,-.74,-.46,'newsprint#7a5c38@s1'),(3.95,3.3,-.62,-.36,'newsprint#4a3420@s1'),(3.5,2.6,-.50,-.30,'newsprint#22160c@s1')]
for i,(a,b_,y0,y1,m) in enumerate(LY): ring(a,b_,y0,y1,m,96,i*1.7,9+i,.05+.012*i)
p.grid(lambda u,v:((3.2+2.35*v)*math.sin(u*2*pi),-.30-.10*v,(3.2+2.35*v)*math.cos(u*2*pi)),48,2,'newsprint#4a3824@s1',closed_u=True); p.poly([(3.7*math.cos(a),3.7*math.sin(a)) for a in np.linspace(0,2*pi,40)[:-1]],BK,.04,'y') if False else None
p.grid(lambda u,v:(3.7*v*math.sin(u*2*pi),-.28,3.7*v*math.cos(u*2*pi)),40,2,BK,closed_u=True)
for i in range(46): # leaves of paper that stick out round the edge
    a=r.uniform(0,2*pi); q=r.uniform(4.6,5.8); w=r.uniform(.25,.6); l=r.uniform(.5,1.3); c=(q*math.sin(a),-.9,q*math.cos(a)); t=(math.cos(a),0,-math.sin(a)); o=(math.sin(a)*r.uniform(-.3,.9),-r.uniform(.3,1.),math.cos(a)*r.uniform(-.3,.9)); p.grid(lambda u,v:(c[0]+t[0]*(u-.5)*w*2+o[0]*l*v,c[1]+o[1]*l*v+.12*math.sin(v*4+i),c[2]+t[2]*(u-.5)*w*2+o[2]*l*v-.25*v*v),2,4,r.choice(('newsprint@s1','slip#e6d6b0@s1','slip#d0b888@s1')),smooth=True)
for i in range(16): a=-pi/2+r.uniform(-1.0,1.0)*1.1; q=5.6; rock(p,(q*math.cos(a)*1.0,-.7-r.uniform(0,.5),-5.75+r.uniform(-.1,.25)),(r.uniform(.3,.8),r.uniform(.25,.5),r.uniform(.15,.4)),'slip#c8ac78@s1',i+3,7,1.3)
for i in range(9): x=r.uniform(-4,4); z=-5.9-r.uniform(0,3.5); p.tube([(x+.25*math.cos(k*.9),-.75-.05*k,z+.25*math.sin(k*.9)-.12*k) for k in range(9)],.05,'slip#e8d8b0@s1',4,smoothn=2)
L('dict'); p=P('DICT') # on its fore-edge, open; one can get in under it
LN,HT,A_=34.,19.,.60
for s in(-1,1):
    with p.at(0,0,HT*math.cos(A_)+.9,s*A_,0,0):
        cl='cloth#1c2c4a@s1'; p.box((0,s*1.9,-HT/2),(LN+1.4,.7,HT+.6),cl,.22,3); p.box((0,s*.85,-HT/2+.1),(LN,1.5,HT-.9),'slip#e8dcc0@s1',.05); [p.box((LN/2*q*1.001,s*.85,-HT/2+.1),(.05,1.35,HT-1.1),'newsprint@s1') for q in(-1,1)]
        for x0 in(-LN/2+.8,LN/2-.8): p.box((x0,s*2.28,-HT/2),(.25,.1,HT-1.2),GD)
        for z0 in(-1.2,-HT+1.0): p.box((0,s*2.28,z0),(LN-1.4,.1,.25),GD)
        p.colbox((0,s*1.3,-HT/2),(LN+1.4,2.2,HT+.6))
        # the inside: columns of it, set small
        for k in range(3): p.grid(lambda u,v:((u-.5)*(LN/3-1.4)+(k-1)*LN/3,s*(.02+.03*math.sin(u*9+v*5)),-1.4-v*(HT-3.0)),4,4,'newsprint@s1',flip=s>0)
        for i in range(26): x=-LN/2+LN*(i+.5)/26; p.cyl((x,s*.55,-HT+.55),.55,.5,'leather#2a1a14@s1',10,'y') if i%2 else None; 
for sg_ in(-1,1): pass
p.grid(lambda u,v:((u-.5)*(LN+1.4),2.9*math.sin((v-.5)*2.3),HT*math.cos(A_)+.55+2.0*math.cos((v-.5)*2.3)),6,14,'cloth#1c2c4a@s1',smooth=True); [p.tube([(x,2.95*math.sin(g),HT*math.cos(A_)+.55+2.05*math.cos(g)) for g in np.linspace(-1.1,1.1,12)],.26,'cloth#223454@s1',8) for x in(-13,-7,7,13)]
word(p,'DICTIONARY',(0,0,HT*math.cos(A_)+2.62),13.5,3.0,axis='z') if True else None
for s in(-1,1):
    with p.at(0,0,HT*math.cos(A_)+.9,s*A_,0,0): 
        for k,ch in enumerate(('A TO Z',)): (word(p,ch,(0,-2.36,-HT*.42),12.,4.6) if s<0 else face4(p,[(6,2.36,-HT*.42-2.3),(-6,2.36,-HT*.42-2.3),(-6,2.36,-HT*.42+2.3),(6,2.36,-HT*.42+2.3)],'DECAL_'+ch))
p.tube([(-9,0,HT*math.cos(A_)-.4),(-9.4,.4,HT*.45),(-9.1,-.5,3.2),(-8.2,-.3,.35),(-6.,.5,.18)],.0+.10,'cloth#a81c24@s0',6,smoothn=4)
for i in range(7): lying(p,-22+i*.0+r.uniform(-.6,.6),r.uniform(-1,1),i*1.5,1.45,9.4-i*.5,6.4,r.uniform(-.4,.4),None,r.randrange(8)) if i<3 else None
ANG.update({'hole':(.25,-1.3,.2),'dict':(.75,-.9,.35)}); finish('gnaw',2,16,6.0)
