"""ANEM: a flower with opinions about meat. Pillar, disc, hundreds of fingers: thin, or bulbed like onions, or a carpet, or two lips like a trap; walks when nobody is looking."""
from kin import *
b=Brood('anem','rooted',len=2.2,mouth=[0,.9],axis='z',frame='body',bare=['frill','lamp'],rim=8)
b.bone('root',(0,0,0),(0,0,.4)); b.chain('stem',[(0,0,.0),(0,0,.40),(0,0,.80)],'root'); K=8; [b.chain(f'rim_{i:02d}x',[A(math.sin(i/K*2*pi)*.34,math.cos(i/K*2*pi)*.34,.86),A(math.sin(i/K*2*pi)*.60,math.cos(i/K*2*pi)*.60,1.15),A(math.sin(i/K*2*pi)*.85,math.cos(i/K*2*pi)*.85,1.42)],'stem_01') for i in range(K)]
sw=b.along('stem'); bowl(b,'body:skin',[(.10,.80),(.30,.86),(.46,.88),(.50,.82),(.42,.62),(.36,.38),(.40,.14),(.54,.02),(.62,-.06)],[(.05,.60),(.20,.3),(.40,-.04),(.62,-.06)],lambda v:sw(v),k=84,rib=0.,wob=.02)
def finger(v,n,L,r,bulb,r0,r1,k=6):
    G=(3-5**.5)*pi
    for i in range(n):
        t=(i+.5)/n; R=r0+(r1-r0)*t**.6; a=i*G; d=A(math.sin(a),math.cos(a),0); p=d*R+A(0,0,.86-.03*t); up=1.25-1.0*t; l=L*(.75+.35*math.sin(i*1.7)**2); q=(a/(2*pi)*K)%K; c=int(q+.5)%K; e=unit(d*(.45+.9*t)+A(0,0,up)); P=path([p-A(0,0,.02),p+e*l*.45,p+e*l*.8+A(0,0,-.05*t),p+e*l+A(.04*math.sin(i),.04*math.cos(i),-.10*t)],8); f=np.linspace(0,1,8); R_=r*(1-.55*f)*(1+(bulb*np.exp(-((f-.86)/.10)**2) if bulb else 0)); dl=np.linspace(0,1,8)
        b.at=p; b.tube(f'finger@{v}:gum',P,R_,k,(lambda c:lambda x:{f'rim_{c:02d}x_00':ss(1.25,.95,x[:,2])*.9+.001,f'rim_{c:02d}x_01':1.001-ss(1.25,.95,x[:,2])*.9})(c),.4); (bulb or i%5==0) and b.ball(f'finger@{v}:lamp',tuple(P[-1]),r*(.62 if not bulb else 1.2),7,5,f'rim_{c:02d}x_01',.3); b.at=None
finger('a',150,.62,.026,0,.12,.47); finger('b',84,.55,.030,1.5,.10,.47,8); finger('c',330,.17,.024,.5,.06,.49,5)
for sg in(1,-1): # the trap
    a=np.linspace(-1.35,1.35,30); d=A(0,sg,0); X=np.array([[A(math.sin(q)*.62*(.25+.75*r_),sg*(.08+.62*r_*math.cos(q*.55)),.84+.42*r_+.10*r_*math.cos(q*2)) for q in a] for r_ in np.linspace(0,1,12)]); b.at=A(0,0,.85); b.sheet('finger@d:skin',X,.035,f'rim_{0 if sg>0 else 4:02d}x_00',.9); [b.spike('finger@d:tooth',tuple(X[-1][j]),tuple(X[-1][j]+A(math.sin(a[j])*.05,-sg*.10,.24)),.018,(0,sg*.05,0),6,5,f'rim_{0 if sg>0 else 4:02d}x_00',.35) for j in range(1,29)]; b.at=None
rayfin(b,'frill@a:fin',[(math.sin(a)*.46,math.cos(a)*.46,.86) for a in np.linspace(0,2*pi,49)],[(math.sin(a)*.95,math.cos(a)*.95,.45) for a in np.linspace(0,2*pi,49)],lambda u:.34+.06*math.cos(u*2*pi*8),.012,None,'stem_01',12,120,wave=.30,ripple=22.)
for i in range(12): a=i/12*2*pi; b.at=A(0,0,.6); b.ball('lamp@a:lamp',(math.sin(a)*.43,math.cos(a)*.43,.62),.030,9,6,'stem_01',.5); b.at=None
b.ball('mouth:gum',(0,0,.84),.10,14,8,'stem_01',.6,sq=(1.3,.7,.35)); b.breed(ao=.25)
