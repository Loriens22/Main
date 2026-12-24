"""FEATHER: a bouquet that walks about at night. Ten arms like ostrich plumes on a small stone button, with claws below to stand on; some are still on their stalks."""
from kin import *
b=Brood('feather','feather',len=2.4,mouth=[0,.2],axis='z',frame='body',bare=['stalk'])
b.bone('root',(0,0,0),(0,0,.3)); b.sculpt('body:shell',lambda x,y,z:smin(ell(x,y,z,(0,0,.02),(.13,.13,.10)),ell(x,y,z,(0,0,-.09),(.085,.085,.08)),.04)-.008*np.cos(np.arctan2(x,y)*10),(-.2,-.2,-.2),(.2,.2,.16),.0095,1800,w='root',st=lambda v:np.stack([np.clip(.5-v[:,2]*3,0,1),(np.arctan2(v[:,0],v[:,1])/(2*pi))%1],1))
def plume(v,n,L,up,pl,curl,nb=5,seg_=30,k=2):
    for i in range(n):
        a=(i+(.5 if i%2 else 0)*.4)/n*2*pi; d=A(math.sin(a),math.cos(a),0); p=d*.10+A(0,0,.04); pts=[p,p+d*L*.28+A(0,0,L*.22*up),p+d*L*.55+A(0,0,L*.60*up),p+d*L*(.66-curl*.2)+A(0,0,L*.92*up),p+d*L*(.60-curl*.55)+A(0,0,L*(1.0-curl*.12)*up)]; Q=path(pts,seg_); nm=f'arm{v}_{i:02d}x'; b.chain(nm,[Q[int(round(j*(seg_-1)/nb))] for j in range(nb+1)],'root'); w=b.along(nm); b.at=p; b.tube(f'arm@{v}:shell',Q,.022*(1-.80*np.linspace(0,1,seg_)),6,w,.6); s=unit(np.cross(d,A(0,0,1)))
        for j in range(3,seg_-1):
            T_=unit(Q[j+1]-Q[j-1]); l=pl*math.sin(min(1,(j/seg_)*.92+.10)*pi)**.6
            for m in(-1,1): e=unit(s*m+T_*.75); inn=unit(np.cross(T_,s)); b.sheet(f'arm@{v}:hair',np.array([[Q[j]+e*l*r+inn*(-.10*l*r*r)+T_*x*.012*(1-r*.7) for x in(-1,1)] for r in(0,.35,.7,1)]),.004,w,.35)
        b.at=None; auto(b,{nm:'arm'})
plume('a',10,1.25,.72,.17,.5); plume('b',20,1.05,.95,.13,1.,4,24); plume('c',10,1.55,.30,.24,.1)
for i in range(14): a=i/14*2*pi; d=A(math.sin(a),math.cos(a),0); p=d*.07+A(0,0,-.10); b.at=p; b.tube('claw@a:shell',path([p,p+d*.14+A(0,0,-.02),p+d*.24+A(0,0,-.14),p+d*.22+A(0,0,-.24)],12),.014*(1-.6*np.linspace(0,1,12))*(1+.18*np.abs(np.sin(np.linspace(0,1,12)*9*pi))),6,'root',.4); b.at=None
C=[(0,0,-.12-.32*i) for i in range(7)]; b.chain('stalk',C,'root'); b.at=A(0,0,-.12); Q=path(C,80); b.tube('stalk@a:shell',Q,.034*(1+.30*np.abs(np.sin(np.linspace(0,1,80)*26*pi))),9,b.along('stalk'),.8)
for i in range(4): z=-.5-.42*i; [b.tube('stalk@a:shell',path([(0,0,z),A(math.sin(a)*.10,math.cos(a)*.10,z+.05),A(math.sin(a)*.17,math.cos(a)*.17,z-.04)],7),np.linspace(.012,.004,7),5,b.along('stalk'),.3) for a in np.linspace(0,2*pi,6)[:-1]]
b.at=None; auto(b,{'stalk':'stalk'}); b.ball('mouth:gum',(0,0,.10),.05,10,6,'root',.4); b.meta['foot']=-.34; b.breed(ao=.15)
