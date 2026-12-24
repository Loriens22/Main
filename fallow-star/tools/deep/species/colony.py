"""Floating Colony: one float of the great community, built 3 units across (floats of 4-90 m drift side by side). A cauliflower of modules, ashen above, rust below, pits that glow like embers from chemistry, a beard of branching roots."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('colony'); rg=np.random.default_rng(31); b.bone('root',(0,0,0),(0,0,.4)); BL=[(0,0,.05,.80),(.72,.10,.12,.62),(-.62,-.12,.02,.58),(1.20,-.05,.05,.38),(-1.10,.10,-.10,.36),(.28,.52,.05,.50),(-.25,-.55,.0,.46),(.10,-.10,.45,.55),(.62,-.45,-.02,.40),(-.55,.48,.02,.38)]
for i in range(80): # smaller lobes on the big ones
    k=BL[rg.integers(0,10)]; u=unit(rg.normal(0,1,3)*[1,1,.8]+[0,0,.35]); r=k[3]*rg.uniform(.20,.42); BL.append((*(np.array(k[:3])+u*k[3]*.86*[1,1,.72]),r))
def f(x,y,z):
    d=np.full(x.shape,9.,F)
    for i,(cx,cy,cz,r) in enumerate(BL):
        m=(np.abs(x-cx)<r+.35)&(np.abs(y-cy)<r+.35)&(np.abs(z-cz)<r+.35)
        if m.any(): d[m]=smin(d[m],np.sqrt((x[m]-cx)**2+(y[m]-cy)**2+((z[m]-cz)*1.3)**2)-r,.05 if i>9 else .16)
    m=d<.30; X,Y,Z=x[m],y[m],z[m]; q=np.stack([X,Y,Z],1); d1,d2,_=cell(q,7.0,5); e1,e2,_=cell(q,16.,9); pit=ss(.35,.12,cell(q,4.2,21)[0])*(cell(q,4.2,21)[2]>.60)*ss(.45,-.05,Z); d[m]=d[m]-.075*(1-d1)*ss(-.6,.1,Z)-.045*(1-d1)-.024*(1-e1)+.17*pit; return np.maximum(d,-.62-z+.10*noise(x,y,z,3.,7))
b.sculpt('mass',f,(-1.85,-1.45,-.85),(1.95,1.45,1.35),.026,60000,w='root')
from bpy import data as _d
for i in range(34): # roots that fork
    a=rg.uniform(0,6.28); r=math.sqrt(rg.uniform())*1.; p=np.array([.95*r*math.cos(a)+.05,.62*r*math.sin(a),-.42]); L=.7+1.5*rg.uniform(); d=np.array([.25*math.cos(a),.25*math.sin(a),-1.]); K=[p+[0,0,.22],p,p+d*L*.35+rg.normal(0,.05,3),p+d*L*.7+rg.normal(0,.10,3),p+d*L+rg.normal(0,.14,3)]; Q=path(K,22); n=f'rt{i%12}'
    if i<12: b.chain(n,path(K[1:],5),'root')
    w=b.along(f'rt{i}') if i<12 else None
    def ww(v,p=p,L=L,n=n): # a neighbour's bones, by how far down the root it is
        t=np.clip(-(v[:,2]-p[2])/L,0,1)*4; o={'root':ss(.6,.0,t)}; 
        for j in range(4): o[f'{n}_{j:02d}']=np.clip(1-np.abs(t-j-.5),0,1)*(1-o['root'])+1e-5
        return o
    b.tube('root_',Q,.034*(1-np.linspace(0,1,22))**.7*(1+.25*np.sin(np.linspace(0,9,22)*5+i))+.0028,7,ww,.9)
    for j in range(3): k=6+int(rg.uniform()*12); e=unit(rg.normal(0,1,3)*[1,1,.3]+[0,0,-.9]); l=L*.30*rg.uniform(.5,1.2); b.tube('root_',path([Q[k],Q[k]+e*l*.5+rg.normal(0,.02,3),Q[k]+e*l+[0,0,-.06]],9),np.linspace(.013,.0022,9),5,ww,.7)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,1.3,3); med=fbm(P,5,5); fine=fbm(P,21,7,4); d1,d2,ci=cell(P,7.0,5); e1,e2,_=cell(P,16.,9); g1,g2,gi=cell(P,42,13); up=ss(-.25,.55,T.n[:,2]+.25*big); c=mix(np.broadcast_to(hx('3a1c12'),(len(P),3)),hx('6e5a4e'),up); c=lay(c,'a08a78',up*ss(.6,.15,e1)*.55); c=lay(c,'8a3a1a',(1-up)*ss(-.1,.5,med)*.6); c=lay(c,'120a08',ss(.55,.85,d1)*.7); c=lay(c,'1c100c',ss(.10,.0,g2-g1)*.35); h=.012*(1-g1)+.004*fine; ro=.78+.1*fine
    q1,_,qi=cell(P,4.2,21); pit=ss(.42,.10,q1+.10*med+.12*fine)*(qi>.60)*ss(.55,-.02,P[:,2])*T.is_('mass'); crack=ss(.10,.0,e2-e1)*ss(.45,-.2,P[:,2]+.4*big)*ss(-.05,.45,med+.3*big)*T.is_('mass'); em=np.clip(pit*(.45+.75*ss(-.3,.5,fine+med))+crack*.95,0,1); c=lay(c,'ff8a34',em*.9); c=lay(c,'ffd08a',ss(.7,1.,em)*.6); r=T.is_('root_'); rc_=mix(np.broadcast_to(hx('4a2014'),c.shape),hx('b86a42'),ss(.2,1.,s)); rc_=lay(rc_,'1a0c08',ss(.1,.6,med)*.5); c[r]=rc_[r]; em=np.where(r,ss(.45,.8,fbm(P,9,33)+.3*fine)*.7*(1-s),em); tr=np.where(r,.4*s,0*h); ro=np.where(r,.5,ro); return c,h,ro,em,tr
run(b,paint,[((3.6,4.0,-.5),(0,0,-.15),40),((-3.4,3.2,1.9),(0,0,.05),40),((1.4,1.9,-.55),(.1,.3,-.12),50),((0,5.8,-1.2),(0,0,-.5),40)],ao=.45,light=dict(sky=(.16,.15,.16),sky_e=1.4))
