"""WORM: a hundred oars and no captain. Rings with bristles in fans, scales in some like two rows of saucers, a mouth that turns inside out with four black hooks."""
from kin import *
b=Brood('worm','worm',len=4.0,mouth=[1.9,0],bare=['tusk','plume','jaw'])
n=30; ys=np.linspace(1.75,-2.05,n+1); r_=lambda t:.155*(math.sin(min(1,t*2.6+.45)*pi/2))*(1-.86*max(0,t-.35)**1.5/.65**1.5)
b.bone('root',(0,1.70,0),(0,1.9,0)); b.chain('spine',[(0,1.70-.31*i,0) for i in range(13)],'root'); sw=b.along('spine'); w=lambda v:{**{k:c*ss(1.76,1.62,v[:,1]) for k,c in sw(v).items()},'root':ss(1.62,1.76,v[:,1])}
Y=np.linspace(1.98,-2.12,260); a=np.linspace(0,2*pi,26,endpoint=False); S=[]; st=[]
for y in Y: t=(1.98-y)/4.1; R=r_(t)*(1-.0*t); seg_=abs(math.sin((y+2.05)/(3.8/n)*pi)); R=R*(.82+.20*seg_**.5)*(min(1,(1.99-y)/.06)**.5 if y>1.93 else 1); S.append([(math.cos(g)*R*1.12,y,math.sin(g)*R*.86) for g in a]); st.append(np.stack([np.full(26,t),np.arctan2(np.sin(a),np.abs(np.cos(a)))/pi+.5],1))
loft(b,'body:skin',np.array(S),w,1.2,np.vstack(st)); own(b,0); n0=len(b.parts)
for i,(x,z) in enumerate(((.05,.10),(.085,.055))): b.at=A(x,1.90,z); b.ball('eye:eye',(x,1.90,z),.020,10,7,'root',.6,ax=(.5,.6,.6)); b.at=None
for i,(x,z,L) in enumerate(((.05,.09,.34),(.10,.04,.42),(.10,-.03,.36),(.03,-.07,.18))): feel(b,'feel@a:string',f'fel_{i}_R',[(x,1.92,z),(x*2.4,1.92+L*.6,z*2),(x*3.6,1.92+L,z*2.4-.05)],.014,.004,'root',2,6,10); auto(b,{f'fel_{i}_R':'feel'})
rg=np.random.default_rng(1)
for i in range(n):
    y=(ys[i]+ys[i+1])/2; t=(1.98-y)/4.1; R=r_(t); L=.17*(1-.55*t)*(1 if i>1 else .6); p=A(R*1.0,y,-.01); nm=f'oar_{i:02d}x_R'; b.bone(nm,tuple(p),tuple(p+A(L,-.02,-.02)),f'spine_{min(11,max(0,int((1.70-y)/.31))):02d}' if y<1.7 else 'root'); b.grow(nm,p,'oar'); b.at=p; b.spike('oar:skin',tuple(p-A(.02,0,0)),tuple(p+A(L,-.02,-.03)),.050*(1-.5*t),(0,0,0),8,5,nm,.35,.6,flat=.5)
    for j in range(7): d=unit(A(1,-.35+.10*j,(j-3)*.16)); l=(.20+.05*rg.random())*(1-.5*t); b.spike('oar@a:hair',tuple(p+A(L*.6,0,0)),tuple(p+A(L*.6,0,0)+d*l),.0055,(0,0,.02),3,3,nm,.18)
    if i%1==0: q=p+A(-R*.35,0,R*.62); b.sheet('scale@a:shell',np.array([[q+A(.085*(x)+.02,.10*(yy)-.02,.018*(1-x*x)+.012*(1-yy)) *1. for x in np.linspace(-1,1,7)*math.sqrt(max(.02,1-yy*yy))] for yy in np.linspace(-.99,.99,7)])*A(1,1,1)*1.,.010,f'spine_{min(11,max(0,int((1.70-y)/.31))):02d}' if y<1.7 else 'root',.35)
    if i%2==0: b.tube('plume@a:gum',path([p+A(0,0,.02),p+A(.10,-.05,.14),p+A(.12,-.12,.26*(1-.4*t))],6),np.linspace(.016,.006,6),6,nm,.25); [b.tube('plume@a:gum',path([p+A(.05,-.03,.08),p+A(.05+.05*k,-.10,.16),p+A(.03+.07*k,-.16,.24)],5),np.linspace(.010,.004,5),4,nm,.2) for k in(0,1,2)]
    b.at=None
b.meta['bare'].append('scale'); b.at=A(0,1.95,0); [b.spike('jaw@a:horn',(math.sin(q)*.06,1.94,math.cos(q)*.06),(math.sin(q)*.05,2.24,math.cos(q)*.05),.036,(math.sin(q)*.09,0,math.cos(q)*.09),8,9,'root',.7) for q in(.7,1.6)]; b.spike('tusk@a:horn',(.05,1.95,.06),(.14,2.42,.22),.030,(0,.02,-.05),8,10,'root',.7); b.at=None; lr(b,n0); b.at=A(0,1.96,0); b.tube('jaw@a:gum',path([(0,1.92,0),(0,2.02,0),(0,2.08,0)],7),np.array([.09,.11,.12,.125,.12,.11,.10]),16,'root',.6); b.at=None; b.meta['foot']=-.16; b.breed(ao=.15)
