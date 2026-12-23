"""carrion crow, 47 cm from bill to tail, 92 cm across the wings. A perched bird with folded wings (A_sit, A_head) and a flying one (A_fly) with wings in two joints. Faces +Y, feet on the ground"""
import sys,math; from kit import *; reset()
BK='PLAIN_101218_.46_0_live'; BL='PLAIN_14161d_.34_0_live'; DK='PLAIN_0b0c0f_.62_0_live'; LG='PLAIN_1b1a1c_.6_0_live'; BILL='PLAIN_17171a_.30_0_live'; EYE='PLAIN_050404_.05_0_live'
def cat(P,t):
    t=max(0,min(.9999,t))*(len(P)-1); i=int(t); f=t-i; a,b,c,d=[P[max(0,min(len(P)-1,i+k))] for k in(-1,0,1,2)]; return [.5*((2*b[j])+(c[j]-a[j])*f+(2*a[j]-5*b[j]+4*c[j]-d[j])*f*f+(3*b[j]-a[j]-3*c[j]+d[j])*f**3) for j in range(len(b))]
def loft(p,S,m,nu=22,nv=26):
    """S: (y,z,half width,half height) along the bird"""
    def f(u,v): y,z,w,h=cat(S,v); a=u*2*pi; r=1+.018*math.sin(a*9+v*41)*(1-abs(2*v-1)); return(math.cos(a)*max(w,.0004)*r,y,z+math.sin(a)*max(h,.0004)*r)
    p.grid(f,nu,nv,m,closed_u=True)
def feather(p,a,d,n,L,w,m,bend=0.,tip=.35,thick=.0016):
    """flat vane from a along d, face normal n; the two sides are drawn separately, a hair apart"""
    a,d,n=V(a),V(d).normalized(),V(n).normalized(); s=d.cross(n).normalized(); n=s.cross(d)
    for k in(1,-1):
        def f(u,v,k=k): q=v; ww=w*(min(1,.45+q*3.2) if q<.17 else 1)*(1 if q<1-tip else math.sqrt(max(0,1-((q-1+tip)/tip)**2))); e=(u*2-1); return tuple(a+d*(q*L)+s*(e*ww)+n*(-bend*q*q*L+.10*ww*(1-e*e)+k*thick*.5))
        g=lambda u,v:f(u,1-(1-v)**1.7) # rows crowd towards the round tip
        p.grid(g,4,10,m,flip=k<0)
def bill(p,y,z,L=.058,r=.0135):
    p.grid(lambda u,v:(math.cos(u*2*pi)*r*.62*(1-v)**.62,y+L*v,z+.004-.010*v*v+math.sin(u*2*pi)*r*(1-v)**.62*(.95 if math.sin(u*2*pi)>0 else .55)),14,12,BILL,closed_u=True)
def headparts(p,y,z,pitch=0,neck=((-.074,-.074,.030,.030),(-.056,-.050,.0365,.0345))):
    with p.at(0,y,z,rx=pitch):
        loft(p,[*neck,(-.040,-.028,.0355,.0315),(-.022,-.012,.0335,.032),(.004,.004,.0315,.0310),(.026,.006,.0255,.0245),(.040,.004,.0165,.0165),(.047,.003,.008,.009)],BK,20,16); bill(p,.036,.002); [p.lathe([(.0001,.0052),(.0035,.0042),(.0050,.0015),(.0052,-.002)],EYE,12,c=(s*.0262,.0235,.0095),rot=(0,s*pi/2,0)) for s in(-1,1)]
# ---- perched
s=Part('A_sit')
loft(s,[(-.118,.150,.010,.007),(-.090,.160,.028,.021),(-.045,.176,.046,.041),(.002,.190,.0555,.0545),(.045,.208,.0565,.0560),(.080,.232,.0480,.0470),(.103,.258,.0370,.0360),(.112,.275,.030,.028)],BK)
for i in range(7): k=i-3; feather(s,(k*.0055,-.085,.156-abs(k)*.0010),(k*.030,-1,-.36),(k*.05,-.33,1),.165-abs(k)*.006,.0150,DK if i%2 else BK,.03,.25)
for q in(-1,1):
    def wing(u,v,q=q): # folded wing lying along the flank, from the shoulder to the crossed tips over the tail
        y=.074-.185*v; top=.222-.052*v-.006*math.sin(v*pi); w=(.030+.040*math.sin(min(1,v*1.35+.12)*pi*.80))*(1-.35*v); a=-.18+u*1.0; b=.0575*(1-.30*v**2)*(.46+.54*math.sin(min(1,v*4.2)*pi/2)); return(q*(b*math.cos(a*1.05)+.004),y,top-w*(u*1.75-.35)+.010*math.sin(a*2))
    s.grid(wing,12,20,BL,flip=q>0); s.grid(lambda u,v,q=q:tuple(c-d for c,d in zip(wing(u,v),(q*.006,0,.001))),12,20,DK,flip=q<0)
    for i in range(6): v=i/5; feather(s,(q*(.052-.010*v),-.030-.012*i,.190-.0085*i+.004),(-q*(.10+.05*v),-1,-.34-.03*i),(q*1.,-.12,.55),.120+.028*(1-abs(v-.45)),.0125,BL if i%2 else DK,.02,.4)
    for r in range(3):
        for i in range(5-r): feather(s,(q*(.0585-.0015*r),.050-.030*i-.016*r,.226-.015*r-.0105*i),(-q*.03,-1,-.42),(q*1.,.05,.50),.046,.0120,BK if (i+r)%2 else BL,.05,.6)
    # legs: feathered thigh, bare shank, three toes forward and one back
    loft_=[(-.004,.150,.021,.020),(.000,.128,.016,.016),(-.006,.108,.0095,.010),(-.010,.098,.005,.005)]
    s.grid(lambda u,v,q=q:(lambda c:(q*.028+math.cos(u*2*pi)*c[2],c[0]+math.sin(u*2*pi)*c[3],c[1]))(cat(loft_,v)),12,8,BK,closed_u=True)
    s._sweep([(V((q*.028,-.010,.100)),.0036),(V((q*.029,-.004,.055)),.0032),(V((q*.030,.001,.010)),.0036)],LG,8,False,M.Identity(4))
    for a,L in((.42,.036),(0,.044),(-.42,.036),(pi,.030)): d=(math.sin(a+q*.15),math.cos(a+q*.15)); s._sweep([(V((q*.030,.001,.009)),.0036),(V((q*.030+d[0]*L*.5,.001+d[1]*L*.5,.0085)),.0032),(V((q*.030+d[0]*L*.9,.001+d[1]*L*.9,.0040)),.0024),(V((q*.030+d[0]*L*1.12,.001+d[1]*L*1.12,.0008)),.0006)],LG,6,False,M.Identity(4))
h=Part('A_head',origin=(0,.108,.278)); headparts(h,.024,.030)
# ---- flying: body level, legs tucked in, tail fanned
X=1.2; f=Part('A_fly',origin=(X,0,0))
loft(f,[(-.135,.006,.012,.008),(-.095,.006,.030,.020),(-.040,.002,.047,.038),(.015,0,.0535,.0480),(.060,.002,.0490,.0450),(.095,.008,.0375,.0350),(.120,.014,.030,.028)],BK); headparts(f,.148,.020,-.12,((-.080,-.026,.036,.033),(-.058,-.020,.0365,.0335)))
for i in range(9): k=i-4; feather(f,(k*.006,-.105,.008-abs(k)*.0008),(k*.115,-1,-.02),(0,0,1),.172-abs(k)*.007,.0160,DK if i%2 else BK,.02,.25)
for q in(-1,1): loftl=[(V((q*.020,-.060,-.030)),.010),(V((q*.020,-.100,-.030)),.006),(V((q*.018,-.130,-.022)),.0035)]; f._sweep(loftl,DK,8,False,M.Identity(4))
def wingparts(n,q):
    a=Part(f'A_w{n}1',origin=(X+q*.040,.045,.018)); SP=.185 # shoulder to wrist
    a.grid(lambda u,v:(lambda c:(q*(-.012+(SP+.018)*v),c+math.cos(u*2*pi)*(.021-.006*v),math.sin(u*2*pi)*(.0125-.004*v)))(.010+.034*math.sin(v*pi*.62)),14,10,BK,closed_u=True)
    for i in range(10): v=(i+.4)/10; feather(a,(q*SP*v,.018+.020*math.sin(v*2),-.001),(q*(-.10+.22*v),-1,-.05),(0,0,1),.158-.012*abs(v-.4),.0165,DK if i%2 else BK,.10,.30)
    for r in range(2):
        for i in range(9): v=(i+.5)/9; feather(a,(q*SP*v,.028+.020*math.sin(v*2)-.018*r,.0085-.0025*r),(q*.05,-1,-.10),(0,0,1),.062+.012*r,.0145,BL if (i+r)%2 else BK,.10,.55)
    b=Part(f'A_w{n}2',origin=(X+q*(.040+SP),.080,.018))
    b.grid(lambda u,v:(q*(-.006+.120*v),-.030*v+math.cos(u*2*pi)*(.0155-.012*v),math.sin(u*2*pi)*(.0095-.007*v)),12,8,BK,closed_u=True)
    for i in range(10): # primaries spread like fingers towards the tip
        v=i/9; an=.10+1.18*v**1.15; feather(b,(q*(.004+.112*v),-.006-.022*v,-.001-.0004*i),(q*math.sin(an),-math.cos(an),.02+.10*v),(0,0,1),.165+.092*math.sin(v*pi*.80),.0150-.0025*v,DK if i%2 else BK,-.06*v,.30)
    for i in range(8): v=(i+.4)/8; an=.10+.80*v; feather(b,(q*(.002+.108*v),.004-.026*v,.0065),(q*math.sin(an),-math.cos(an),-.06),(0,0,1),.070-.010*v,.0125,BL if i%2 else BK,.08,.55)
    return [a,b]
P=[s,h,f]+wingparts('l',-1)+wingparts('r',1); O=[p.build(50) for p in P]
if 'shot' in sys.argv:
    import os; D=os.environ.get('SCR','.'); O[1].location=O[1].location
    render(D+'/crow1.jpg',(.62,.52,.42),(0,0,.17),50,(760,560),24,sky_e=1.4); render(D+'/crow2.jpg',(X+.75,.65,.75),(X,0,0),45,(760,560),24,sky_e=1.4)
else: export('crow')
