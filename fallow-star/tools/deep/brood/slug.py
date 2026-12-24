"""SLUG: a sweet that crawls. Frilled hem, two feelers like rabbit ears, a bunch of gills behind; or a back full of bright fingers, or folds like a dress on the floor."""
from kin import *
b=Brood('slug','slug',len=2.1,mouth=[.95,-.05],bare=['tail','spot'])
T=[(1.0,.07,.05,.06,.02),(.93,.16,.10,.09,.02),(.75,.235,.17,.12,.02),(.45,.28,.235,.13,.02),(.05,.30,.26,.135,.02),(-.38,.265,.225,.13,.02),(-.72,.18,.155,.115,.01),(-.96,.085,.08,.09,.0),(-1.10,.02,.03,.05,-.03)]
def ex(d,x,y,z): return smax(d,-(z+.105),.04)-.007*np.sin(y*31+np.sin(x*22)*1.4)*np.sin(x*27)*ss(-.05,.1,z)
o=fish(b,T,2.1,extra=ex,neck=(.55,.80),root=.35,nsp=6,h=.0118,tris=12000)
n0=len(b.parts); b.ball('eye:eye',(.105,.905,.085),.016,10,7,'head',.8,ax=(.7,.5,.5))
P=path([(.075,.74,.15),(.10,.77,.28),(.13,.76,.40),(.145,.72,.50)],18); C=[P[0],P[8],P[17]]; b.chain('ear_R',C,'head'); w_=b.along('ear_R'); t=np.linspace(0,1,18); b.at=P[0]; b.tube('ear@a:skin',P,(.038+.018*np.sin(t*pi)+.010*np.abs(np.sin(t*13*pi))*(t>.4))*(1-.6*t**5),12,w_,.9); q=path([(.075,.74,.15),(.12,.80,.34),(.17,.80,.50)],14); b.tube('ear@b:skin',q,np.linspace(.040,.018,14),10,w_,.9)
for i in range(9): r=.30+.68*i/9; p=q[int(r*13)]; [b.tube('ear@b:string',path([p,p+A(s*.05,.03,.05),p+A(s*.10,.01,.10)],6),np.linspace(.010,.003,6),5,w_,.4) for s in(1,-1)]
b.at=None; auto(b,{'ear_R':'ear'}); Y=np.linspace(.96,-1.08,28); rayfin(b,'hem@a:fin',[(o.wid(y)*.93,y,-.045) for y in Y],[(1,.5-1.1*i/27,-.10) for i in range(28)],lambda u:.105*(.6+.4*math.sin(u*pi)),.012,None,o.w,9,120,wave=.42,ripple=9.,edge=.02); rayfin(b,'hem@b:fin',[(o.wid(y)*.93,y,-.03) for y in Y],[(1,.5-1.1*i/27,.10) for i in range(28)],lambda u:.30*(.35+.65*math.sin(u*pi)),.011,None,o.w,14,140,wave=.55,ripple=8.,edge=.04)
rg=np.random.default_rng(3); 
for i in range(9): # a skin thrown into folds, from shoulder to tail
    y=.62-.165*i; a0=.15; H=.24*(.6+.4*math.sin(i/8*pi)); q=[(math.sin(a)*o.wid(y)*.96,y+.05*math.sin(a*5+i),o.mid(y)+(o.top(y)-o.mid(y))*math.cos(a)*.97) for a in np.linspace(-1.45,1.45,3)]
for i in range(60): # bright fingers
    y=.62-1.55*(i%15)/14; a=(.35+.30*(i//15))+.10*(i%2); x=math.sin(a)*o.wid(y)*.95; z=o.mid(y)+(o.top(y)-o.mid(y))*math.cos(a)*.97; d=unit(A(math.sin(a)*1.2,-.45+rg.normal()*.15,math.cos(a)+.3)); L=(.20+.17*rg.random())*(1-.35*abs(y)); p=A(x,y,z); b.at=p; P=path([p,p+d*L*.5+A(0,0,.01),p+d*L+A(0,-.03,.05)],9); tt=np.linspace(0,1,9); b.tube('finger@a:lamp' if False else 'back@b:skin',P,.026*(.55+.75*np.sin(np.clip(tt*1.1,0,1)*pi)**.8),8,o.w,.45); b.ball('back@b:lamp',tuple(P[-1]),.013,7,5,o.w,.4); b.at=None
for i in range(26): # or neat warts in rows
    y=.60-.10*(i//2); x=(.10+.05*(i%2)); a=.42+.42*(i%2); p=A(math.sin(a)*o.wid(y)*.97,y,o.mid(y)+(o.top(y)-o.mid(y))*math.cos(a)); b.ball('back@c:gem',tuple(p),.026+.008*math.sin(i),9,6,o.w,.5,sq=(1,1,1.2)); own(b,len(b.parts)-1)
lr(b,n0); 
for i in range(9): # the bunch of gills
    a=(i-4)/4*1.15; p=A(.02*(i-4),-.55,o.top(-.55)-.02); d=unit(A(math.sin(a)*1.1,-.35,math.cos(a))); L=.34; b.at=A(0,-.55,o.top(-.55)); P=path([p,p+d*L*.55,p+d*L+A(math.sin(a)*.08,-.06,-.02)],12); b.tube('back@a:string',P,np.linspace(.016,.004,12),6,o.w,.5); sd=unit(np.cross(d,[0,1,.3]))
    for j in range(3,12): l=.11*math.sin(j/12*pi)+.02; [b.tube('back@a:string',path([P[j],P[j]+sd*s*l*.6+d*l*.4,P[j]+sd*s*l+d*l],4),np.linspace(.008,.003,4),4,o.w,.25) for s in(1,-1)]
    b.at=None
Y=np.linspace(.55,-.80,12); R_=[(0,y,o.top(y)*.985) for y in Y]; rayfin(b,'back@d:fin',R_,[(0,.25-1.0*i/11,1) for i in range(12)],lambda u:.38*(.35+.65*math.sin(u*pi)),.012,None,o.w,16,110,wave=.55,ripple=7.,edge=.05); b.meta['foot']=-.10; b.breed(ao=.2)
