"""CONCH: a house with one enormous foot. Spired, or spiked, or a turned cowrie as smooth as a spoon, or a moon; two eyes on stalks, a trunk that smells."""
from kin import *
b=Brood('conch','crawl',len=2.0,mouth=[.75,-.10],frame='body',bare=['garden','horn'])
b.bone('root',(0,0,0),(0,.3,0)); b.bone('head',(0,.42,-.02),(0,.75,.0),'root'); b.chain('foot',[(0,.20,-.12),(0,-.18,-.14),(0,-.55,-.15),(0,-.92,-.16)],'root')
def ft(x,y,z): d=ell(x,y,z,(0,-.08,-.17),(.27+.05*np.sin(y*7),.82,.085)); d=smin(d,ell(x,y,z,(0,.42,-.02),(.15,.24,.13)),.08); d=smin(d,rc(x,y,z,(0,.55,.0),(0,.86,-.05),.060,.042),.05); d=smax(d,-(z+.215),.02); return d-.004*np.sin(x*44+y*17)*np.sin(y*39-x*11)*(z>-.2)
fw=b.along('foot'); w=lambda v:{**{k:c*(1-ss(.30,.46,v[:,1]))*ss(.02,-.08,v[:,2]) for k,c in fw(v).items()},'head':ss(.30,.46,v[:,1]),'root':(1-ss(.30,.46,v[:,1]))*(1-ss(.02,-.08,v[:,2]))}
b.sculpt('body:skin',ft,(-.36,-.98,-.30),(.36,.98,.20),.0125,8000,True,w=w,st=lambda v:np.stack([np.clip((.9-v[:,1])/1.85,0,1),np.clip((v[:,2]+.24)/.4,0,1)],1)); n0=len(b.parts)
P=path([(.075,.56,.07),(.14,.66,.22),(.17,.72,.36)],12); b.at=P[0]; b.tube('eye:skin',P,np.linspace(.036,.024,12),9,'head',.6); b.ball('eye:eye',tuple(P[-1]+A(.005,.01,.03)),.044,16,10,'head',1.2,ax=(.4,.8,.3)); b.tube('eye:string',path([P[8],P[8]+A(.05,.08,.06),P[8]+A(.12,.18,.08)],7),np.linspace(.014,.004,7),6,'head',.4); b.at=None; rayfin(b,'hem@a:fin',[(.25+.02*math.sin(y*9),y,-.19) for y in np.linspace(.42,-.78,16)],[(1,.3-.05*i,-.05) for i in range(16)],lambda u:.10*(.5+.5*math.sin(u*pi)),.012,None,w,8,70,wave=.35,ripple=6.); lr(b,n0)
def spire(v,turns,r0,r1,h,wid,**k):
    """a turret: turns round an upright, leaning axis"""
    n=150; m=26; t=np.linspace(0,1,n); th=turns*2*pi*t; R=r0+(r1-r0)*t**k.get('gx',1.6); a=np.linspace(0,2*pi,m,endpoint=False); Sx=[]; zc=h*(1-t)**k.get('hx',1.1)
    for i in range(n):
        d=A(math.sin(th[i]),math.cos(th[i]),0); W=wid*(R[i]*1.05+.012); fl=1+k.get('flare',.5)*ss(.90,1.,t[i]); kn=1+k.get('knob',0)*max(0,math.sin(th[i]*k.get('kn',4)))**3; rb=1+k.get('rib',0)*abs(math.sin(th[i]*k.get('rn',12)))**2
        Sx.append([d*R[i]*.62+(d*math.cos(q)*W*fl*(kn if abs(q-1.1)<.7 else 1)+A(0,0,1)*math.sin(q)*W*1.25*(1+k.get('lip',0)*ss(.9,1,t[i])))*rb+A(0,0,zc[i]) for q in a])
    Sx=np.array(Sx); ca,sa=math.cos(-.95),math.sin(-.95); X=Sx.copy(); y,z=Sx[...,1].copy(),Sx[...,2].copy(); X[...,1]=y*ca+z*sa; X[...,2]=-y*sa*.55+z*ca*.85; X+=A(0,.02,.17); st=np.stack(np.broadcast_arrays((1-t)[:,None],(np.arange(m)/m)[None]),-1).reshape(-1,2); b.at=None; loft(b,f'shell@{v}:shell',X,'root',1.4,st); b.parts[-1]['b']=np.broadcast_to(A(0,0,.02),b.parts[-1]['v'].shape).copy()
    if k.get('spk'): 
        for i in range(int(n*.40),n-4,k.get('se',7)): q=X[i][3]; c=X[i].mean(0); d=unit(q-c); b.at=A(0,0,.02); b.spike(f'shell@{v}:horn',tuple(q-d*.03),tuple(q+d*k['spk']*t[i]**2),.030*t[i]+.008,(0,0,0),7,7,'root',.6); b.at=None
spire('a',6.2,.012,.40,1.20,.50,rib=.03,rn=10); spire('b',4.2,.02,.44,.78,.62,knob=.35,kn=4,spk=.42,se=9,flare=.9); spire('d',3.2,.05,.46,.34,.70,rib=.05,rn=22,flare=.25)
co=lambda x,y,z:smax(ell(x,y,z,(0,-.10,.22),(.36,.56,.33)),-ell(x,y,z,(0,-.05,-.12),(.07,.60,.10)),.04); b.sculpt('shell@c:shell',co,(-.45,-.75,-.15),(.45,.55,.62),.015,5000,True,w='root',st=lambda v:np.stack([np.clip((.5-v[:,1])/1.2,0,1),np.clip((v[:,2]+.1)/.65,0,1)],1)); b.parts[-1]['b']=np.broadcast_to(A(0,0,.02),b.parts[-1]['v'].shape).copy()
b.at=A(0,-.72,-.12); b.sheet('door:shell',np.array([[A(math.cos(q)*r*.17,-.74+math.sin(q)*r*.20,-.095+.02*(1-r)) for q in np.linspace(0,2*pi,25)] for r in np.linspace(.02,1,6)]),.018,'foot_02',.6); b.at=None
leaves(b,'garden@a:leaf',[(.12*math.sin(i*2.),-.12+.10*math.cos(i*1.4),.52) for i in range(12)],'root',10,.36,5,(.6,.5,.2),(0,0,1),.3); b.meta['foot']=-.21; b.breed(ao=.3)
