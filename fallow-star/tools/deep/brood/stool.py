"""STOOL: three legs and a seat that looks at you from underneath. Follows people about. A cushion, a tray, a bell, a cheese; some have a fourth leg and are ashamed of it."""
from kin import *
b=Brood('stool','tripod',len=1.5,mouth=[0,-.05],axis='z',frame='seat',legs=3,bare=['skirt','lamp','crack'])
b.bone('root',(0,0,.0),(0,0,.4)); st_=lambda v:np.stack([np.clip(np.hypot(v[:,0],v[:,1])/.55,0,1),(np.arctan2(v[:,0],v[:,1])/(2*pi))%1],1)
def top(v,f,lo,hi,h,tr,cls='skin'): b.sculpt(f'seat@{v}:{cls}',f,lo,hi,h,tr,w='root',st=st_); own(b,len(b.parts)-1)
R=lambda x,y:np.hypot(x,y)
top('a',lambda x,y,z:smax(ell(x,y,z,(0,0,.02),(.52,.52,.13)),-(z+.03),.05)+.010*np.sin(R(x,y)*60)*(z>.05)-.03*np.exp(-((R(x,y)-.43)/.05)**2)*(z>.03)+.03*np.exp(-((R(x,y))/.22)**2)*(z>0),(-.6,-.6,-.12),(.6,.6,.24),.0135,6000)
top('b',lambda x,y,z:ell(x,y,z,(0,0,.09),(.50,.50,.21))+.05*np.exp(-(R(x,y)/.08)**2)*(z>0)+.016*np.abs(np.cos(np.arctan2(x,y)*4))**12*ss(.05,.2,R(x,y)),(-.6,-.6,-.2),(.6,.6,.36),.0135,6500)
top('c',lambda x,y,z:smax(ell(x,y,z,(0,0,-.02),(.60,.60,.62)),-(z+.05),.04)-.012*np.sin(z*46),(-.7,-.7,-.12),(.7,.7,.68),.018,7000)
top('d',lambda x,y,z:smax(smax(ell(x,y,z,(0,0,.10),(.62,.62,.12)),-ell(x,y,z,(0,0,.24),(.56,.56,.16)),.02),-(z+.05),.02),(-.7,-.7,-.1),(.7,.7,.30),.0145,6000)
n0=len(b.parts)
for k in range(3): # eyes underneath, looking outwards
    a=(k+.5)/3*2*pi; d=A(math.sin(a),math.cos(a),0); c=d*.27+A(0,0,-.045); b.at=c; b.tube('eye:skin',path([c+A(0,0,.06),c,c+A(0,0,-.05)+d*.03],6),np.array([.085,.082,.075,.07,.066,.06]),14,'root',.5); b.ball('eye:eye',tuple(c+A(0,0,-.075)+d*.035),.058,18,11,'root',1.1,ax=tuple(unit(d+A(0,0,-.45)))); b.at=None
def leg(i,a,s=''):
    d=A(math.sin(a),math.cos(a),0); p=d*.34+A(0,0,-.03); P=[p,p+d*.13+A(0,0,-.30),p+d*.20+A(0,0,-.62),p+d*.25+A(0,0,-.92)]; nm=f'leg_{i}{s}'; b.chain(nm,P,'root'); w=b.along(nm); b.at=p; Q=path(P,40); t=np.linspace(0,1,40); tr=np.interp(t,[0,.06,.12,.18,.24,.30,.42,.5,.56,.62,.70,.8,.9,.96,1],[.07,.075,.052,.066,.045,.060,.072,.066,.044,.060,.042,.048,.036,.050,.044]); b.tube('leg@a:skin',Q,tr,16,w,.9); b.tube('leg@b:shell',Q,.040*(1+.35*np.exp(-((t-.36)/.03)**2)+.35*np.exp(-((t-.68)/.03)**2))*(1-.35*t),12,w,.8); cp=np.array([Q[j]+(unit(np.cross(d,A(0,0,1)))*math.cos(j*1.25)+d*math.sin(j*1.25))*.03 for j in range(40)]); b.tube('leg@c:skin',cp,.040*(1-.3*t),10,w,.8)
    for q in(-.6,0,.6): e=A(math.sin(a+q),math.cos(a+q),0); b.spike('leg@b:horn',tuple(Q[-1]+A(0,0,.02)),tuple(Q[-1]+e*.12+A(0,0,-.045)),.022,(0,0,.03),7,5,w,.4)
    b.ball('leg@a:skin',tuple(Q[-1]+A(0,0,-.005)),.055,12,7,w,.4,sq=(1.1,1.1,.55)); b.at=None; auto(b,{nm:'leg'})
for i in range(3): leg(i,i/3*2*pi+pi/3*0)
rayfin(b,'skirt@a:web',[(math.sin(a)*.47,math.cos(a)*.47,-.01) for a in np.linspace(0,2*pi,61)],[(math.sin(a)*.35,math.cos(a)*.35,-1) for a in np.linspace(0,2*pi,61)],lambda u:.30+.04*math.cos(u*2*pi*12),.010,None,'root',12,150,wave=.22,ripple=20.)
for i in range(9): a=i/9*2*pi; b.ball('lamp@a:lamp',(math.sin(a)*.51,math.cos(a)*.51,.03),.026,9,6,'root',.5); own(b,len(b.parts)-1)
b.at=A(0,0,-.05); b.tube('mouth:gum',np.array([(math.sin(a)*.085,math.cos(a)*.085,-.045) for a in np.linspace(0,2*pi,25)]),.024,8,'root',.5); [b.spike('mouth:tooth',(math.sin(a)*.085,math.cos(a)*.085,-.05),(math.sin(a)*.03,math.cos(a)*.03,-.10),.014,(0,0,0),6,4,'root',.3) for a in np.linspace(0,2*pi,13)[:-1]]; b.at=None; b.meta['foot']=-.97; b.breed(ao=.25)
