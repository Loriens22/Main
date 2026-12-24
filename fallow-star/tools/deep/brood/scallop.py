"""SCALLOP: false teeth with ambitions. Two ribbed fans on a hinge, a curtain of feelers, forty blue eyes in a row; claps itself backwards through the water."""
from kin import *
b=Brood('scallop','clap',len=1.6,mouth=[.70,0],frame='body',bare=['spine','weed'])
b.bone('root',(0,-.62,0),(0,-.2,0)); b.bone('lidu',(0,-.60,.02),(0,.4,.10),'root'); b.bone('lidd',(0,-.60,-.02),(0,.4,-.10),'root')
def valve(v,sg,rib,nr,scal,spn=0):
    n,m=30,121; r=np.linspace(0,1,n)[:,None]; a=np.linspace(-1.28,1.28,m)[None]; R=1.34*(.86+.14*np.cos(a*1.15))*(1+scal*np.abs(np.cos(a*nr/2.56*pi))*r**4); X=np.sin(a)*R*r*.98; Y=-.62+np.cos(a)*R*r; H=(.30*np.sin(np.clip(r*.93+.07,0,1)*pi)**.72*(1-.35*(a/1.28)**2)*(1-.55*r**3)+.012)+rib*np.abs(np.cos(a*nr/2.56*pi))**.8*r*(1-.3*r)+.008*np.sin(r*40); P=np.stack([X,Y,sg*(H+.045*r)],-1); b.sheet(f'{v}:shell',P,.030,'lidu' if sg>0 else 'lidd',1.1,np.stack(np.broadcast_arrays(1-r,(a/1.28+1)/2),-1)); own(b,len(b.parts)-1)
    q=np.array([[(x,-.66+.17*t*(1-.1*abs(x)),sg*(.05+.02*t)) for x in np.linspace(-.42,.42,15)] for t in np.linspace(0,1,5)]); b.sheet(f'{v}:shell',q,.026,'lidu' if sg>0 else 'lidd',.6); own(b,len(b.parts)-1)
valve('body',1,.030,18,.05); valve('body',-1,.030,18,.05); valve('wave@b',1,.085,9,.16); valve('wave@b',-1,.085,9,.16); b.meta['bare'].append('wave')
b.at=A(0,.1,0); b.sculpt('gut:gum',lambda x,y,z:smin(ell(x,y,z,(0,-.10,0),(.17,.17,.15)),ell(x,y,z,(0,.10,-.02),(.52,.34,.07))+.012*np.sin(x*28),.06),(-.6,-.35,-.2),(.6,.5,.2),.02,1500,w='root'); b.at=None
for sg,nm in((1,'lidu'),(-1,'lidd')):
    A_=np.linspace(-1.12,1.12,30); R_=[(math.sin(a)*1.20,-.62+math.cos(a)*1.20,sg*.085) for a in A_]; rayfin(b,'mantle:web',R_,[(math.sin(a)*.4,math.cos(a)*.4,-sg*.9) for a in A_],lambda u:.085,.010,None,nm,6,90,wave=.25,ripple=14.)
    for i in range(20): a=-1.05+2.1*i/19; q=A(math.sin(a)*1.225,-.62+math.cos(a)*1.225,sg*.075); b.at=q; b.ball('eye:eye',tuple(q),.022,9,6,nm,.45,ax=(math.sin(a),math.cos(a),.1)); b.at=None
    for i in range(46): a=-1.12+2.24*i/45; q=A(math.sin(a)*1.20,-.62+math.cos(a)*1.20,sg*.07); d=A(math.sin(a),math.cos(a),0); L=.13+.10*math.sin(i*2.3)**2; b.at=q; b.tube('feel@a:hair',path([q,q+d*L*.6+A(0,0,-sg*.02),q+d*L+A(.02*math.sin(i),0,-sg*.06)],6),np.linspace(.010,.003,6),5,nm,.25); b.at=None
for i in range(26): a=-1.0+2.0*(i%9)/8; r=.35+.30*(i//9)+.05*(i%2); q=A(math.sin(a)*1.3*r,-.62+math.cos(a)*1.3*r,.30*math.sin(min(1,r*.93+.07)*pi)**.72+.03); b.spike('spine@a:horn',tuple(q),tuple(q+A(math.sin(a)*.12,math.cos(a)*.10,.26)),.022,(0,0,0),7,6,'lidu',.6); own(b,len(b.parts)-1)
leaves(b,'weed@a:leaf',[(.35*math.sin(i*2.1),-.05+.3*math.cos(i*1.3),.30) for i in range(14)],'lidu',9,.36,3,(.7,.6,.2),(0,-.3,1),.28); b.breed(ao=.25)
