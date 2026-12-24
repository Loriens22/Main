"""BOOT: one of a pair. Goes in hops, toe down, heel down; the sole has come away in front and there are teeth where the nails were. A tongue, naturally. Tall, laced, wellington, or slipper."""
from dry import *
b=Dry('boot','boot',len=2.0,mouth=[.82,-.30],bare=['spur','lamp','bow'],frame='shaft')
b.bone('root',(0,-.10,-.10),(0,.30,-.12)); b.bone('head',(0,.20,-.18),(0,.88,-.26),'root'); b.bone('jaw',(0,.10,-.36),(0,.86,-.40),'root'); b.chain('shaft',[(0,-.30,.0),(0,-.32,.30),(0,-.33,.60),(0,-.33,.92)],'root'); wsf=b.along('shaft'); st=skst(.90,-.60,-.05)
W=lambda v:(lambda u,h:{**{a:c*u for a,c in wsf(v).items()},'root':(1-u)*(1-h),'head':(1-u)*h})(ss(.02,.22,v[:,2]),ss(.10,.42,v[:,1]))
def shaft(v,top,R,fold=0.,cls='skin',toe=1.,hol=.05):
    def f(x,y,z):
        foot=smin(ell(x,y,z,(0,.50,-.20),(.245*toe,.38,.185*toe)),ell(x,y,z,(0,-.25,-.18),(.205,.30,.24)),.12); foot=smin(foot,ell(x,y,z,(0,.12,-.10),(.20,.30,.20)),.10); foot=smax(foot,-(z+.335),.02)
        zz=np.clip(z,-.1,top); r=np.interp(zz,[-.1,.1,.4,top],[.19,.185,R*.94,R]); s=(np.hypot(x,(y+.31)*.86)-r)*.9; s=smax(s,z-top,.012); s=smax(s,-(z+.2),.02); d=smin(foot,s,.09); d=d-fold*np.sin(z*34+x*5+np.sin(y*9))*ss(.0,.15,z)*ss(top,top-.2,z); return smax(d,-smax(np.hypot(x,(y+.31)*.86)-(r-hol),-(z-.12),.03),.012)
    b.sculpt(f'shaft@{v}:{cls}',f,(-.42,-.72,-.42),(.42,1.0,top+.08),.0155,8500,True,w=W,st=st); own(b,len(b.parts)-1); b.tube(f'shaft@{v}:cloth',np.array([(math.sin(a)*R*1.0,-.31+math.cos(a)*R*1.16,top) for a in np.linspace(0,2*pi,41)]),.022,8,wsf,.4); own(b,len(b.parts)-1)
shaft('a',.92,.235,.004); shaft('b',.34,.20,.0); shaft('c',1.05,.265,.010,'shell',1.08); shaft('d',.12,.205,.0,'cloth',1.05)
b.sculpt('sole:horn',lambda x,y,z:smin(smax(ell(x,y,z,(0,.48,-.37),(.25,.43,.30)),np.abs(z+.375)-.028,.012),smax(ell(x,y,z,(0,-.24,-.37),(.20,.30,.30)),np.abs(z+.375)-.028,.012),.05)-.0,(-.35,-.62,-.46),(.35,1.0,-.28),.0135,2400,True,w=lambda v:(lambda k:{'root':1-k,'jaw':k})(ss(.08,.24,v[:,1])),st=st); own(b,len(b.parts)-1); b.sculpt('sole:horn',lambda x,y,z:smax(ell(x,y,z,(0,-.33,-.46),(.185,.20,.4)),np.abs(z+.455)-.060,.012),(-.3,-.62,-.55),(.3,-.05,-.36),.0145,700,True,w='root',st=st); own(b,len(b.parts)-1); n0=len(b.parts)
eye(b,(.115,.42,.02),.062,(.35,.75,.55),'head',.32,20,12)
for i in range(9): t=i/8; a=.12+1.35*t; x,y=math.sin(a)*.235,.48+math.cos(a)*.40; b.at=A(0,.5,-.34); b.spike('tooth:iron',(x,y,-.335),(x*.97,y+.01,-.335-.085*(1-.3*t)),.015,(0,0,0),6,4,'head',.25); b.spike('tooth:iron',(x*.96,y-.03,-.352),(x*.94,y-.02,-.352+.075*(1-.3*t)),.015,(0,0,0),6,4,'jaw',.25); b.at=None
LC=[('a',5,.55,.10),('b',3,.40,.10)]
for v_,m_,sl,dz in LC:
    for i in range(m_): t=i/4; p=A(.085-.01*t,.20-.36*t*sl,.055+dz*i); b.at=A(0,.05,.1); b.tube(f'shaft@{v_}:iron',np.array([p+A(.0,.018,0)+A(math.sin(a),0,math.cos(a))*.026 for a in np.linspace(0,2*pi,13)]),.008,5,W,.15); b.at=None
    zt=.055+dz*(m_-1)+.05; yt=.22-.36*(m_-1)/4*sl; b.at=A(0,.04,zt); P=path([(.02,yt,zt),(.16,yt+.07,zt+.08),(.24,yt+.11,zt-.08),(.10,yt+.09,zt-.16),(.02,yt+.03,zt-.02)],24); b.tube(f'shaft@{v_}:string',P,.013,6,wsf,.3); b.at=None
    X=path([(.02,yt+.03,zt-.02),(.10,yt+.16,zt-.14),(.16,.34,.04),(.20,.42,-.05)],20); b.chain(f'lc{v_}_R',[X[0],X[7],X[13],X[19]],'shaft_00'); b.at=X[0]; b.tube(f'shaft@{v_}:string',X,.013,6,b.along(f'lc{v_}_R'),.3); b.at=None
P=path([(.16,-.30,1.0),(.26,-.32,1.06),(.30,-.32,.90),(.23,-.31,.80)],18); b.at=P[0]; b.tube('shaft@a:cloth',P,.022,8,'shaft_02',.4); b.at=None; lr(b,n0)
for v_,m_,sl,dz in LC:
    for i in range(m_-1): t=i/4; b.at=A(0,.05,.1); [b.tube(f'shaft@{v_}:string',np.array([(s*.085,.20-.36*t*sl+.02,.055+dz*i),(0,.20-.36*(t+.12)*sl+.055,.105+dz*i),(-s*.080,.20-.36*(t+.25)*sl+.02,.155+dz*i)]),.013,6,W,.2) for s in(1,-1)]; b.at=None
b.chain('tng',[(0,.12,.10),(0,.10,.36),(0,.18,.58),(0,.36,.66)],'root'); X=path([(0,.16,.08),(0,.05,.36),(0,.10,.60),(0,.30,.68),(0,.42,.56)],20); b.at=A(0,.12,.10); b.sheet('tongue:gum',np.array([[q+A(x*(.085+.035*math.sin(i/19*pi*.9)),0,-.015*(1-x*x)) for x in np.linspace(-1,1,9)] for i,q in enumerate(X)]),.024,b.along('tng'),.7); b.at=None; auto(b,{'tng':'tongue'})
b.at=A(0,-.55,-.20); b.tube('spur@a:iron',path([(.20,-.30,-.18),(.16,-.56,-.17),(0,-.66,-.16),(-.16,-.56,-.17),(-.20,-.30,-.18)],22),.018,7,'root',.4); b.tube('spur@a:iron',np.array([(0,-.65,-.16),(0,-.82,-.12)]),.018,7,'root',.2); [b.spike('spur@a:iron',(0,-.84,-.11),(0,-.84+math.sin(a)*.12,-.11+math.cos(a)*.12),.018,(0,0,0),5,3,'root',.2) for a in np.linspace(0,2*pi,9)[:-1]]; b.at=None
for i in range(8): a=i/8*2*pi; b.ball('lamp@a:lamp',(math.sin(a)*.215,-.31+math.cos(a)*.25,.24),.022,8,5,wsf,.25); own(b,len(b.parts)-1)
b.at=A(0,.62,-.02); b.ball('bow@a:cloth',(0,.62,.0),.10,12,8,'head',.3); b.fur('bow@a:fur',len(b.parts)-1,300,.10,.010,lay=(0,0,1),stand=.95); b.at=None; b.meta['foot']=-.515; b.breed(ao=.3)
