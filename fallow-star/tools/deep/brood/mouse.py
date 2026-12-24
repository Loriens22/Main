"""MOUSE: small feet and an opinion. Fur, four legs, a long nose that arrives first; ears like saucers or leaves, a bare tail, a brush, a plume; bristles, or quills nobody has mentioned."""
from dry import *
b=Dry('mouse','run',len=2.2,mouth=[1.02,-.10],legs=4,bare=['quill','horn','lamp','tusk'],tails='tail')
T=[(1.05,.028,.026,.030,-.055),(1.00,.052,.050,.050,-.05),(.90,.095,.090,.080,-.03),(.76,.150,.150,.120,.0),(.60,.180,.180,.150,.02),(.44,.185,.185,.175,.02),(.22,.215,.215,.215,.01),(-.08,.265,.275,.235,.01),(-.36,.285,.305,.240,.01),(-.62,.235,.255,.215,.0),(-.82,.130,.150,.145,-.02),(-.94,.030,.05,.05,-.03)]
def ex(d,x,y,z):
    a=np.abs(x); d=smin(d,ell(a,y,z,(.17,.33,-.09),(.075,.12,.15)),.08); d=smin(d,ell(a,y,z,(.19,-.46,-.05),(.115,.22,.21)),.09); d=smin(d,ell(x,y,z,(0,1.055,-.035),(.036,.030,.028)),.012); return smax(d,-ell(a,y,z,(.020,1.078,-.040),(.010,.014,.009)),.005)
o=fish(b,T,2.1,jaw=dict(y=.80,z=-.075,ang=.26,zm=lambda y:-.078-.02*np.clip((1.04-y)/.25,0,1),wall=.02,deep=.035,tongue=(0,.90,-.10,.035,.09,.012)),brow=(.115,.72,.075,.06,.09,.07),extra=ex,neck=(.50,.62),root=.20,nsp=4,h=.0125,tris=10000,nk=None); n0=len(b.parts)
eye(b,(.128,.735,.085),.050,(.85,.45,.35),'head',.22,24,14); [b.spike('whisker:string',(.05,.985,-.055+.012*i),(.30+.02*i,.98+.10*math.sin(i*2),-.16+.075*i),.0045,(.02,.03,.03),4,5,'head',.3) for i in range(6)]
# teeth: two above
b.spike('tooth:tooth',(.012,1.015,-.070),(.010,1.030,-.135),.015,(0,.012,0),6,5,'head',.4,flat=.6)
# ears: saucers, leaves, spoons
def ear(v,R,base,d,up,fold=.30,pt=0.):
    base,d,up=A(*base),unit(A(*d)),unit(A(*up)); x=unit(np.cross(up,d)); P=[]
    for i in range(13):
        r=i/12; row=[]
        for j in range(17): u=-1+2*j/16; w=R*math.sin(min(1,r*.93+.05)*pi)**.55*(1-pt*r**1.5); row.append(base+up*(R*(2.0+pt*1.4)*r)+x*(u*w)+d*(fold*R*(u*u*1.0-.45)*math.sin(min(1,r*1.2+.1)*pi/2)))
        P.append(row)
    P=np.array(P); b.at=base; nm=f'ear{v}_R'; b.chain(nm,[base,base+up*R*(1.0+pt*.7),base+up*R*(2.0+pt*1.4)],'head'); b.sheet(f'ear@{v}:skin',P,np.linspace(.022,.007,13)[:,None],b.along(nm),1.,np.stack(np.broadcast_arrays(.22+0*np.linspace(0,1,13)[:,None],np.linspace(.8,.95,17)[None]),-1)); b.at=None; auto(b,{nm:'ear'})
ear('a',.150,(.105,.565,.165),(.55,.75,.1),(.55,-.12,.95)); ear('b',.105,(.085,.565,.175),(.7,.7,.0),(.30,-.25,1),.45,.9); ear('c',.085,(.13,.56,.15),(.45,.9,.2),(1.,-.45,.25),.4,.4)
# legs
quad(b,{'leg_0_R':([(.165,.36,-.10),(.205,.28,-.24),(.195,.36,-.38),(.200,.43,-.47)],(.072,.050,.034,.030),'root'),'leg_1_R':([(.190,-.42,-.06),(.255,-.24,-.20),(.250,-.52,-.35),(.255,-.38,-.47)],(.125,.080,.040,.032),'spine_01')},k=11)
for i,(c,l) in enumerate([((.200,.43,-.455),.085),((.255,-.38,-.455),.110)]): b.at=A(*[(.165,.36,-.10),(.190,-.42,-.06)][i]); toes(b,'leg@a:skin','leg@a:horn',c,(.12,1,0),4,l,.020,f'leg_{i}_R_02',.55,(0,0,-1),.12,7,3,.45,.6,.25); b.at=None
def tl(v,L,r0,r1,rise=.0,n=7,cls='skin',rings=0): Y=np.linspace(0,1,n+1); P=[A(0,-.86-L*t,-.03+rise*math.sin(t*pi*.8)-.10*t*(1-t)*4*(rise<=0)) for t in Y]; nm='tail'+v; b.chain(nm,P,'spine_03'); q=np.linspace(0,1,44); b.at=A(0,-.84,-.03); b.tube(f'tail@{v}:{cls}',path(P,44),(r0+(r1-r0)*q**.8)*(1+rings*.10*np.abs(np.sin(q*70))),10,b.along(nm),.8); b.at=None; auto(b,{nm:'tail'}); return len(b.parts)-1
n1=len(b.parts); lr(b,n0)
i=tl('a',1.55,.046,.007,.12,7,rings=1); i=tl('b',.95,.045,.030,.42,5); b.at=A(0,-.84,-.03); b.fur('tail@b:fur',i,900,.30,.011,lay=(0,-1,.10),stand=.42,curl=.1,w='same'); b.at=None; i=tl('c',.60,.050,.034,.62,4); b.at=A(0,-.84,-.03); b.fur('tail@c:fur',i,620,.22,.010,lay=(0,-.6,.6),stand=.65,w='same'); b.at=None; i=tl('d',.20,.05,.03,.05,2); b.at=A(0,-.84,-.03); b.fur('tail@d:fur',i,300,.13,.011,lay=(0,-.6,.3),stand=.7,w='same'); b.at=None
notface=lambda c:np.clip((1.0-c[:,1])/.3,0,1)*np.where((np.abs(c[:,0])>.07)&(c[:,1]>.65)&(c[:,2]>.02),.2,1.)
ln=lambda q:np.interp(q[:,1],[-.9,-.4,.2,.6,.95],[.17,.17,.13,.075,.03])
b.fur('fur@a:fur',0,3000,lambda q:ln(q)*.80,.0105,lay=(0,-1,-.25),stand=.26,where=notface,clump=.10); b.fur('fur@b:fur',0,2900,lambda q:ln(q)*1.9,.0115,lay=(0,-1,-.55),stand=.30,where=notface,clump=.25,sag=.18,seed=2); b.fur('fur@c:fur',0,2200,lambda q:ln(q)*.45,.0095,lay=(0,-1,-.2),stand=.75,where=notface,wild=.8,seed=3)
b.fur('quill@a:horn',0,190,lambda q:np.interp(q[:,1],[-.9,-.5,.1,.45],[.44,.52,.34,.16]),.013,lay=(0,-1,.35),stand=.46,wild=.3,curl=.05,seg=2,where=lambda c:(c[:,2]>.05)*(c[:,1]<.45),seed=5); [q.pop('al') for q in b.parts if b.pn[q['id']]=='quill@a:horn']
for s in(1,-1): b.at=A(s*.05,.66,.16); b.tube('horn@a:horn',path([(s*.055,.66,.15),(s*.09,.62,.30),(s*.15,.50,.40),(s*.21,.42,.36)],16),np.linspace(.034,.006,16),9,'head',.7); b.at=A(s*.05,.98,-.09); b.spike('tusk@a:tooth',(s*.045,.97,-.075),(s*.085,1.09,.02),.018,(s*.01,.04,-.04),7,8,'head',.7); b.at=None
for i in range(6):
    for s in(1,-1): y=.30-.2*i; b.ball('lamp@a:lamp',(s*(o.wid(y)+.0),y,o.mid(y)+.02),.022,8,5,'root',.4); own(b,len(b.parts)-1)
b.meta['foot']=-.475; b.breed(ao=.3)
