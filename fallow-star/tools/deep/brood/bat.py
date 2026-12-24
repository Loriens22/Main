"""BAT: an umbrella with a face. Leather on five ribs, a fur coat, ears it can hear furniture with, a leaf for a nose. Hangs things up; itself, for instance."""
from dry import *
b=Dry('bat','bat',len=1.3,mouth=[.50,-.05],jaw=1,bare=['leaf','lamp','thumb2','tail'],wings='wing')
T=[(.55,.030,.030,.030,-.02),(.50,.070,.070,.060,-.01),(.40,.115,.120,.095,.02),(.28,.125,.130,.110,.02),(.18,.120,.125,.120,.0),(.02,.165,.160,.165,-.01),(-.20,.170,.150,.170,-.02),(-.42,.125,.110,.125,-.03),(-.58,.045,.045,.05,-.05)]
o=fish(b,T,2.1,jaw=dict(y=.32,z=-.04,ang=.40,zm=lambda y:-.045-.01*np.clip((.55-y)/.2,0,1),wall=.018,deep=.035,tongue=(0,.42,-.07,.03,.07,.012)),neck=(.16,.24),root=.05,nsp=2,h=.0095,tris=8000,extra=lambda d,x,y,z:smax(d,-ell(np.abs(x),y,z,(.020,.560,.0),(.010,.014,.012)),.005)); n0=len(b.parts)
eye(b,(.080,.435,.075),.032,(.75,.7,.35),'head',.25,20,12); dent(b,o,7,.52,.16,.062,.036,.060,ra=.2,rb=.13)
def ear(v,base,up,face,R,L,fold,pt):
    base,up,face=A(*base),unit(A(*up)),unit(A(*face)); x=unit(np.cross(up,face)); nm=f'ear{v}_R'; b.at=base; b.chain(nm,[base,base+up*L*.5,base+up*L],'head'); r=np.linspace(0,1,15); u=np.linspace(-1,1,15); w=lambda q:R*(math.sin(min(1,q*.90+.10)*pi)**.6)*(1-pt*q); P=np.array([[base+up*L*q+x*(s*w(q))+face*(fold*w(q)*(s*s-.5))+up*(-.10*L*abs(s)*q) for s in u] for q in r]); b.sheet(f'ear@{v}:skin',P,np.linspace(.018,.006,15)[:,None],b.along(nm),1.,np.stack(np.broadcast_arrays(np.full((15,1),.15),np.linspace(.75,.9,15)[None]),-1)); 
    for i in range(5): q=.2+.14*i; b.tube(f'ear@{v}:skin',np.array([base+up*L*q+x*(s*w(q)*.8)+face*(fold*w(q)*(s*s-.5)+.012)+up*(-.10*L*abs(s)*q) for s in np.linspace(-1,1,9)]),.006,5,b.along(nm),.3)
    b.at=None; auto(b,{nm:'ear'})
ear('a',(.075,.33,.115),(.30,-.15,1),(.35,1,.1),.135,.46,.8,.45); ear('b',(.085,.32,.10),(.65,-.1,.8),(.2,1,.1),.12,.22,.7,.0); ear('c',(.055,.36,.12),(.12,-.45,1),(.5,1,.3),.070,.62,1.1,.5)
b.at=A(0,.53,.04)
S,E_,W_,D2,D3,D4,D5,HP=[A(*q) for q in((.13,.10,.03),(.44,-.12,.12),(.80,.14,.16),(1.36,.18,.12),(1.72,-.16,.06),(1.42,-.58,.02),(.94,-.74,.0),(.10,-.50,-.04))]
b.chain('wing_R',[S,E_,W_,W_*.45+D3*.55,D3],'root'); al=b.along('wing_R'); rays=[(S,HP),(E_,A(.46,-.72,.02)),(W_,D5),(W_,D4),(W_,D3),(W_,D2)]
def wv(x): k=ss(.02,.22,x[:,0]-.10); q=al(x); q={a:c*k for a,c in q.items()}; q['root']=q.get('root',0)+1-k; return q
def memb(v,scal,sag,rag=0):
    U=np.linspace(0,5,56); V_=np.linspace(0,1,17); P=[]
    for q in V_:
        row=[]
        for u in U: i=min(4,int(u)); f=u-i; (a0,c0),(a1,c1)=rays[i],rays[i+1]; e=q*(1-scal*math.sin(f*pi)*(1 if i else .7)-rag*abs(math.sin(u*17))*q**5); row.append((a0+(c0-a0)*e)*(1-f)+(a1+(c1-a1)*e)*f+A(0,0,-sag*math.sin(f*pi)*math.sin(q*pi*.85)))
        P.append(row)
    b.at=S; b.sheet(f'wing@{v}:fin',np.array(P),.006,wv,1.4,np.stack(np.broadcast_arrays((U/5)[None],V_[:,None]),-1)); b.at=None
memb('a',.17,.05); memb('b',.34,.07); memb('c',.10,.04,.13)
b.at=S; rr=lambda P,r0,r1,k=8:b.tube('arm:skin',path(P,14),np.linspace(r0,r1,14),k,wv,.6); rr([S-A(.05,0,0),S*.4+E_*.6,E_],.046,.030); rr([E_,E_*.5+W_*.5+A(0,.02,.0),W_],.034,.022)
for D in(D2,D3,D4,D5): M=W_*.5+D*.5+A(0,.03,.01); rr([W_,M,D],.015,.004,6); b.ball('arm:skin',tuple(M),.017,8,6,wv,.3)
b.spike('arm:horn',tuple(W_),tuple(W_+A(.04,.17,.03)),.022,(.04,0,.03),7,7,wv,.5); [b.spike('thumb2@a:horn',tuple(W_*(1-q)+D2*q),tuple(W_*(1-q)+D2*q+A(.02,.10,.02)),.012,(0,0,.01),6,5,wv,.4) for q in(.25,.5,.75)]; b.at=None; auto(b,{'wing_R':'wing'})
limb(b,'leg:skin','ft_R',[(.08,-.44,-.06),(.13,-.58,-.12),(.12,-.72,-.10)],(.034,.022,.016),'spine_01','leg',k=8); b.at=A(.08,-.44,-.06); toes(b,'leg:skin','leg:horn',(.12,-.72,-.10),(0,-1,-.3),5,.055,.010,'ft_R_01',.4,(0,0,-1),.3,6,2,.7,.5); b.at=None
lr(b,n0); b.at=A(0,.54,.02) # the leaf on its nose
P=np.array([[(x*.062*math.sin(min(1,q*.86+.12)*pi)**.7,.545-.05*q-.05*abs(x)*0+.02*(1-abs(x)),.01+.20*q) for x in np.linspace(-1,1,9)] for q in np.linspace(0,1,13)]); b.sheet('leaf@a:skin',P,.012,'head',.6); b.tube('leaf@a:skin',np.array([(math.sin(a)*.055,.540-.01*math.cos(a),.0+math.cos(a)*.045) for a in np.linspace(0,2*pi,17)]),.012,6,'head',.4); b.at=None
b.chain('tl',[(0,-.54,-.05),(0,-.74,-.08),(0,-.95,-.06)],'spine_01'); b.at=A(0,-.52,-.05); X=np.linspace(-1,1,15); b.sheet('tail@a:fin',np.array([[(x*(.13+.05*q),-.50-.48*q*(1-.35*x*x),-.05-.02*q) for x in X] for q in np.linspace(0,1,12)]),.006,b.along('tl'),.8,np.stack(np.broadcast_arrays(np.linspace(0,1,15)[None],np.linspace(0,1,12)[:,None]),-1)); b.tube('tail@a:skin',path([(0,-.50,-.05),(0,-.74,-.07),(0,-1.0,-.06)],10),np.linspace(.022,.005,10),7,b.along('tl'),.4); b.at=None; auto(b,{'tl':'tail'})
for i in range(5): b.ball('lamp@a:lamp',(0,.08-.12*i,o.bot(.08-.12*i)),.024,8,6,o.w,.4); own(b,len(b.parts)-1)
b.fur('fur@a:fur',0,2400,lambda q:np.interp(q[:,1],[-.6,-.2,.1,.35,.5],[.10,.10,.13,.07,.03]),.0085,lay=(0,-1,-.1),stand=.35,where=lambda c:np.clip((.52-c[:,1])/.1,0,1),clump=.10); b.fur('fur@b:fur',0,1700,lambda q:np.interp(q[:,1],[-.6,-.2,.1,.35,.5],[.12,.16,.26,.13,.03]),.0095,lay=(0,-.6,-.7),stand=.45,where=lambda c:np.clip((.46-c[:,1])/.1,0,1),clump=.2,seed=3); b.breed(ao=.25)
