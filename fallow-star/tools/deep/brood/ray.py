"""RAY: a cloth that swims. Two wings with a spine between them, gill slits below, a whip with a barb; horns on the head, or a frill, or lamps down the back."""
from kin import *
b=Brood('ray','ray',len=3.4,mouth=[.95,-.06],bare=['horn','thorn','lamp','frill'])
b.bone('root',(0,.35,0),(0,.65,0)); b.bone('head',(0,.65,0),(0,1.02,0),'root'); b.chain('spine',[(0,.35,0),(0,.0,0),(0,-.38,0),(0,-.72,0)],'root'); b.chain('whip',[(0,-.72-.32*i,.0+.012*i) for i in range(8)],'spine_02'); b.chain('wing_#',[(.20,.22,.02),(.55,.18,.01),(.92,.08,0),(1.25,-.10,0),(1.55,-.36,0)],'root',True)
lead=curve([(0,1.05),(.12,1.00),(.25,.84),(.5,.72),(.85,.55),(1.2,.24),(1.5,-.16),(1.66,-.44)],np.linspace(0,1.66,60)) if False else None
LE=lambda x:float(np.interp(x,[0,.10,.18,.26,.5,.85,1.2,1.5,1.66],[1.04,1.02,.93,.84,.74,.56,.25,-.15,-.46])); TE=lambda x:float(np.interp(x,[0,.10,.18,.26,.5,.85,1.2,1.5,1.66],[-.84,-.82,-.74,-.62,-.46,-.36,-.38,-.46,-.52])); TH=lambda x:float(np.interp(x,[0,.10,.2,.35,.6,1.,1.4,1.66],[.26,.25,.21,.13,.075,.040,.018,.006]))
def surf(sg):
    X=np.concatenate([-(1.66*np.linspace(1,0,46)**1.25),1.66*np.linspace(0,1,46)[1:]**1.25]); C=np.linspace(0,1,40); R=[]
    for c in C:
        r=[]
        for x in X:
            a=abs(x); y=LE(a)+(TE(a)-LE(a))*c; prof=(math.sin(pi*min(1,max(0,c))**.62))**.75; hump=math.exp(-(a/.15)**2)*.10*math.exp(-((c-.30)/.26)**2); eyeb=math.exp(-(((a-.155)/.06)**2+((y-.70)/.10)**2))*.06; z=(TH(a)*prof*(.62 if sg>0 else .38)+(hump+eyeb if sg>0 else 0))*sg; r.append((x,y,z+.02*a*a))
        R.append(r)
    return np.array(R)
U_,L_=surf(1),surf(-1); m,n=U_.shape[:2]
def wfl(v):
    a=np.abs(v[:,0]); o={}; k=ss(.14,.42,a); body_=1-k; y=v[:,1]; hd=ss(.58,.74,y)*body_; sp=b.along('spine')(v); t=ss(.40,.25,y)*body_; o['root']=body_-hd-t*(1-hd); o['root']=np.maximum(o['root'],0); o['head']=hd; [o.__setitem__(q,c*t*(1-hd)) for q,c in sp.items()]
    for s,m_ in(('L',v[:,0]<0),('R',v[:,0]>=0)):
        X=[.35,.72,1.08,1.40]; W=[ss(X[1]+.18,X[1]-.18,a),0,0,0]; W[1]=ss(X[1]-.18,X[1]+.18,a)*ss(X[2]+.18,X[2]-.18,a); W[2]=ss(X[2]-.18,X[2]+.18,a)*ss(X[3]+.16,X[3]-.16,a); W[3]=ss(X[3]-.16,X[3]+.16,a)
        for i in range(4): o[f'wing_{s}_{i:02d}']=W[i]*k*m_
    return o
st=lambda S:np.stack(np.broadcast_arrays(np.linspace(0,1,m)[:,None],np.zeros((1,n))),-1)
stU=np.stack([np.broadcast_to(np.linspace(0,1,m)[:,None],(m,n)),1-.5*np.broadcast_to(np.abs(U_[0,:,0])[None]/1.66,(m,n))],-1).reshape(-1,2); stL=stU.copy(); stL[:,1]=1-stL[:,1]
q=np.arange(m*n).reshape(m,n); t=np.concatenate([np.stack([q[:-1,:-1],q[:-1,1:],q[1:,1:]],-1).reshape(-1,3),np.stack([q[:-1,:-1],q[1:,1:],q[1:,:-1]],-1).reshape(-1,3)]); V=np.vstack([U_.reshape(-1,3),L_.reshape(-1,3)]); fz=vnormals(U_.reshape(-1,3),t)[:,2].mean()
f=np.vstack([t if fz>0 else t[:,::-1],(t[:,::-1] if fz>0 else t)+m*n]); e=lambda a:a; edge=np.concatenate([q[0,:],q[1:,-1],q[-1,-2::-1],q[-2:0:-1,0]]); e2=np.roll(edge,-1); rim=np.vstack([np.stack([edge,edge+m*n,e2+m*n],1),np.stack([edge,e2+m*n,e2],1)]); f=np.vstack([f,rim if fz<0 else rim[:,::-1]])
b.add('body:skin',V,f,None,np.vstack([stU,stL]),wfl,1.); n0=len(b.parts); eye(b,(.175,.735,.178),.040,(.85,.35,.40),'head',.34,20,12)
paired(b,'horn@a:skin',(.17,.96,-.02),(.16,.95,-.20),(-.9,.1,0),.36,lambda v:.12*(1-.35*v),.030,'hrn_R','head',rows=14,cols=12,sweep=0.,nb=2); auto(b,{'hrn_R':'horn'})
for i in range(9): y=.60-.13*i; b.ball('lamp@a:lamp',(.105*(1-.05*i),y,.145-.008*abs(i-2)),.016,10,7,'root' if y>.3 else f'spine_{min(2,int((.35-y)/.37)):02d}',.8)
lr(b,n0)
for i in range(11): y=.50-.12*i; z=.155*max(.15,1-max(0,(.1-y))*.9); b.spike('thorn@a:horn',(0,y,z-.01),(0,y-.10,z+.17*(1-.05*i)),.018,(0,-.02,.01),7,6,wfl,.8)
rayfin(b,'frill@a:fin',[(x,TE(abs(x))+.01,0) for x in np.linspace(-1.2,1.2,25)],[(x*.15,-1,0) for x in np.linspace(-1.2,1.2,25)],lambda u:.20*(.6+.4*math.sin(u*pi)),.007,None,wfl,9,90,wave=.35,ripple=11.)
P=path([(0,-.70,.0),(0,-1.3,.01),(0,-2.0,.05),(0,-2.96,.084)],50); w_=b.along('whip'); b.tube('tail@a:skin',P,np.interp(np.linspace(0,1,50),[0,.1,.5,1],[.060,.036,.018,.004]),12,w_,.8); b.parts[-1]['b']=b.parts[-1]['v'].copy(); b.spike('tail@a:horn',(0,-1.10,.03),(0,-1.52,.11),.018,(0,0,.02),7,8,w_,.7); b.parts[-1]['b']=b.parts[-1]['v'].copy()
P=path([(0,-.70,.0),(0,-1.1,.01),(0,-1.5,.02),(0,-1.9,.03)],26); b.tube('tail@b:skin',P,np.linspace(.060,.022,26),12,w_,.8); b.parts[-1]['b']=b.parts[-1]['v'].copy(); rayfin(b,'tail@b:fin',[(0,-1.86,.045),(0,-1.90,.03),(0,-1.86,.012)],[(0,-.55,.8),(0,-1,0),(0,-.55,-.8)],lambda u:.40*(.4+.6*abs(2*u-1)),.010,None,w_,12,22); b.ball('tail@a:lamp',(0,-2.99,.086),.02,8,6,'whip_06') if False else None
b.meta['spineEnd']='whip'; b.breed(ao=.3)
