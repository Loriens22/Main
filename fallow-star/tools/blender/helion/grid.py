"""A power collector of the Aurelia Grid, picture 12: a spine with two wings of sixty slats each, turned a little further from slat to slat so that the whole wing winds like a screw; at one end two great wheels and the dish that sends the beam, at the other a small ring and a thick stepped drum.
The spine runs along +y (game -z): dish at the front, drum behind. 420 m long. grid.py [shot] -> raw/hel_grid.glb"""
from hk import *
reset(); OUT=[]
W='MEGA_dfe3e4_.42_.08_w'; W2='MEGA_c3c9cc_.5_.15_w'; H='MEGA_a9b0b3_.52_.35_h'; D='MEGA_2b3034_.6_.5_d'; D2='MEGA_454c52_.55_.5_d'; S='PLAIN_c9d2d8_.28_.75'; P='SOLA_1b3a78'; PB='PLAIN_20262c_.6_.4'; GOLD='PLAIN_c89a4a_.3_.85'; RED='EMIT_ff3a22_9'; CYA='EMIT_9fe2ff_3'; AMB='EMIT_ffd08a_6'
FWD=Rx(-pi/2) # z of a turned thing -> +y
def sat(q):
    b=Big(f'SAT{q}',4); n=40 if q==0 else 16 if q==1 else 8
    # the spine: a dark tube in a cage of four silver bars
    b.rod((0,-150,0),(0,138,0),3.4,D,n if q==0 else 8)
    if q<2:
        T=np.arange(4)*pi/2+pi/4; X=np.arange(-146,139,9.5 if q==0 else 28.4)
        for a in T: b.rod((5.4*math.cos(a),-150,5.4*math.sin(a)),(5.4*math.cos(a),138,5.4*math.sin(a)),.5,S,6)
        for i in range(len(X)-1): p=np.array([(5.4*math.cos(a),X[i],5.4*math.sin(a)) for a in T]); r=p+A(0,X[1]-X[0],0); b.rods(p,np.roll(r,1 if i%2 else -1,0),.22,S,4); b.rods(p,np.roll(p,1,0),.28,S,4)
    # wings: slats, each 96 m long and 3.4 wide in a silver frame
    N=60 if q<2 else 20; L=96.; w=3.4 if q<2 else 10.4; Y=np.linspace(-128,118,N)
    for i,y in enumerate(Y):
        u=(y+128)/246; tw=math.radians(-62+128*u); ln=L*(.80+.20*math.sin(pi*min(1,max(0,u*1.04)))); d=A(math.cos(tw),0,math.sin(tw)); m=nrm(A(-math.sin(tw)*.96,.28,math.cos(tw)*.96)); s_=np.cross(m,d); R=np.stack([d,s_,m],1)
        for sg in(1,-1):
            c=A(0,y,0)+d*sg*(9+ln/2)
            b.boxes([c+m*.0],[(ln,w,.16)],PB,R=[R],skip=((2,1),)); f=[c+d*(-ln/2)-s_*w/2+m*.085,c+d*ln/2-s_*w/2+m*.085,c+d*ln/2+s_*w/2+m*.085,c-d*ln/2+s_*w/2+m*.085]; b.add(f,[[0,1,2,3]],[(0,0),(ln,0),(ln,w),(0,w)],P)
            if q==0:
                b.boxes([c+s_*w/2*k for k in(1,-1)]+[c+d*ln/2*k for k in(1,-1)]+[c+d*ln*k for k in(-.25,0,.25)],[(ln,.18,.34)]*2+[(.2,w,.34)]*2+[(.12,w,.22)]*3,S,R=[R]*7); b.rod(A(0,y,0)+d*sg*3,A(0,y,0)+d*sg*9.2,.34,S,6); b.boxes([A(0,y,0)+d*sg*8.4],[(1.5,1.3,1.)],D2,R=[R]); 
            elif q==1: b.boxes([c+s_*w/2*k for k in(1,-1)],[(ln,.2,.3)]*2,S,R=[R]*2)
        if q==0: b.lathe([(3.4,-.9),(4.5,-.9),(4.5,.9),(3.4,.9)],W2,20,(0,y,0),FWD)
    if q==0: # two long rails tie the tips of the slats together, winding with them
        for sg in(1,-1):
            for e in(.22,.62,.985):
                Q=[]
                for y in Y: u=(y+128)/246; tw=math.radians(-62+128*u); ln=L*(.80+.20*math.sin(pi*min(1,max(0,u*1.04)))); Q.append(A(math.cos(tw),0,math.sin(tw))*sg*(9+ln*e)+A(0,y,0)-A(-math.sin(tw),0,math.cos(tw))*.7)
                Q=np.array(Q); b.rods(Q[:-1],Q[1:],.26,S,5)
    # the front: two wheels with spokes, then the dish
    for y,Ro,ro in((150,44,3.4),(172,52,4.2)):
        b.lathe([(Ro-ro,-ro*.8),(Ro+ro*.2,-ro),(Ro+ro,-ro*.3),(Ro+ro,ro*.3),(Ro+ro*.2,ro),(Ro-ro,ro*.8),(Ro-ro,-ro*.8)],W,n*2,(0,y,0),FWD,mats=[W2,W,D2,W,W2,D])
        k=12 if q==0 else 6; a=np.arange(k)*2*pi/k; b.rods(np.stack([np.cos(a)*7,np.full(k,y),np.sin(a)*7],-1),np.stack([np.cos(a)*(Ro-ro),np.full(k,y),np.sin(a)*(Ro-ro)],-1),.75,S,6)
        if q==0:
            b.boxes(np.stack([np.cos(a+.13)*(Ro+ro+.6),np.full(k,y),np.sin(a+.13)*(Ro+ro+.6)],-1),[(2.4,5,6)],D2,R=[Ry(-x-.13) for x in a],bev=.3); b.boxes(np.stack([np.cos(a+.39)*(Ro+ro),np.full(k,y),np.sin(a+.39)*(Ro+ro)],-1),[(.7,1.2,3.)],CYA,R=[Ry(-x-.39) for x in a])
    a=np.arange(12)*pi/6; b.rods(np.stack([np.cos(a)*44,np.full(12,150),np.sin(a)*44],-1),np.stack([np.cos(a+.26)*52,np.full(12,172),np.sin(a+.26)*52],-1),.8,S,6 if q==0 else 3)
    b.lathe([(6,132),(13,138),(16,146),(16,164),(12,170),(12,184),(20,190),(20,196)],W2,n,(0,0,0),FWD,mats=[D2,H,H,W2,D2,W2,W])
    b.lathe([(20,196),(40,201),(58,210),(70,222),(71.5,222),(71.5,219),(59,207),(41,197.5),(20,192)][::-1],W,n*2,(0,0,0),FWD,mats=[H,H,H,W2,W2,W,W,W]); b.lathe([(0,198),(9,198),(11,203),(8,214),(3,222),(0,224)],GOLD,n,(0,0,0),FWD); b.lathe([(0,224.2),(2.4,224.2)],AMB,16,(0,0,0),FWD,flip=True)
    for i in range(4): a=i*pi/2+.6; b.rod((66*math.cos(a),219,66*math.sin(a)),(3*math.cos(a),236,3*math.sin(a)),.6,S,6)
    b.lathe([(0,233),(5,233),(6,236),(4,240),(0,241)],W2,16 if q==0 else 8,(0,0,0),FWD)
    if q==0:
        for i in range(24): a=i*pi/12; b.boxes([(math.cos(a)*50,206.5,math.sin(a)*50)],[(28,1.0,.5)],D2,R=[Ry(-a)@Rz(.42)])
    # the back: a ring and the drum in steps
    b.lathe([(24,-2),(28,-2.4),(30,0),(28,2.4),(24,2),(24,-2)],W,n,(0,-146,0),FWD); a=np.arange(6)*pi/3; b.rods(np.stack([np.cos(a)*5,np.full(6,-146),np.sin(a)*5],-1),np.stack([np.cos(a)*24,np.full(6,-146),np.sin(a)*24],-1),.6,S,6)
    b.lathe([(7,-150),(18,-153),(22,-158),(22,-168),(27,-170),(27,-190),(24,-192),(24,-196),(28,-198),(28,-214),(20,-222),(12,-224),(12,-232),(0,-233)],H,n,(0,0,0),FWD,flip=True,mats=[D2,W2,W,D2,H,W2,D,W2,H,W2,D2,D,D2])
    if q==0:
        for i in range(8): a=i*pi/4; R=Ry(-a); b.boxes([R@A(28,-180,0),R@A(29,-206,0)],[(3,15,7),(3,11,8)],W2,R=[R,R],bev=.7); b.boxes([R@A(30.6,-206,0)],[(.4,6,3)],CYA if i%2 else D2,R=[R]); b.rod(R@A(18,-224,0),R@A(22,-240,0),2.2,D2,10,r2=3.6)
        for a in(.3,pi+.3): R=Ry(-a); b.boxes([R@A(62,-182,0)],[(64,26,.7)],'PLAIN_e4e8ea_.35_.1',R=[R]); b.boxes([R@A(62,-182,z) for z in np.linspace(-.6,.6,2)],[(64,.8,.5)],S,R=[R]*2); b.boxes([R@A(94.6,-182,0)],[(1,1,1)],RED,R=[R])
    b.boxes([(0,242.4,0),(0,-234,0)],[(1.6,1.6,1.6)],RED)
    OUT.append(b.build())
for q in(0,1,2): sat(q)
if arg('shot'):
    for o in OUT: o.hide_render=o.name!='SAT0'
    render(f'{os.environ["SCR"]}/hgrid.jpg',(330,420,170),(0,20,0),40,(1200,800),14,sun=(.6,.5,.5),sun_e=5,sky_e=.2,sky=(.3,.36,.42))
else: bake_ao(OUT,20,20); export('hel_grid',OUT)
