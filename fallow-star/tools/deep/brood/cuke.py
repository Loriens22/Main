"""CUKE: a pig made of water, on stilts made of water. Grazes the mud in companies, all facing the same way; feelers like mops, horns that are really legs, or a whole sail."""
from kin import *
b=Brood('cuke','stroll',len=1.9,mouth=[.85,-.15],legs=8,bare=['sail','hoops'])
T=[(.92,.09,.08,.09,-.04),(.84,.19,.15,.15,-.02),(.62,.29,.255,.21,.0),(.25,.335,.31,.235,.0),(-.20,.335,.315,.235,.0),(-.60,.27,.25,.20,.0),(-.84,.17,.15,.13,-.02),(-.95,.06,.06,.06,-.03)]
o=fish(b,T,2.05,extra=lambda d,x,y,z:d-.010*np.sin(y*19)*np.sin(x*15+z*13)-.012*np.exp(-(np.abs(np.sin(y*7.5))/.25)**2),neck=(.50,.70),root=.35,nsp=4,h=.0125,tris=12000); b.tube('gut:gum',path([(0,.72,-.05),(.08,.35,.02),(-.08,-.05,.0),(.06,-.45,.03),(0,-.80,-.02)],30),.045,9,o.w,.6); own(b,len(b.parts)-1); n0=len(b.parts)
for i in range(5): y=.55-.29*i; p=A(.22,y,-.12); limb(b,'leg@a:skin' if False else 'leg@a:gum',f'leg_{i}_R',[p,p+A(.10,.02,-.16),p+A(.13,.03,-.34),p+A(.14,.05,-.46)],(.062,.050,.040,.034),'root' if y>.35 else f'spine_{min(3,int((.35-y)/.325)):02d}','leg',k=11,cuff=.05,neck=.95)
for i in range(5):
    a=.25+.62*i; p=A(math.sin(a)*.07,.90,-.06-math.cos(a)*.06); d=unit(A(math.sin(a)*.9,.75,-math.cos(a)*.55-.35)); L=.24; b.at=p; P=path([p,p+d*L*.6,p+d*L+A(0,0,-.04)],8); b.tube('feel@a:gum',P,np.linspace(.024,.017,8),8,'head',.5); s=unit(np.cross(d,[0,0,1])); [b.tube('feel@a:hair',path([P[-1],P[-1]+(d*math.cos(q)+s*math.sin(q))*.05+A(0,0,-.02),P[-1]+(d*math.cos(q)+s*math.sin(q))*.10+A(0,0,-.07)],5),np.linspace(.011,.004,5),5,'head',.3) for q in np.linspace(-1.3,1.3,6)]; b.at=None
for i,(y,x,L) in enumerate([(.48,.16,.62),(.26,.18,.70),(-.42,.15,.80)]): p=A(x,y,o.top(y)*.86); feel(b,'horn@a:gum',f'hrn_{i}_R',[p,p+A(.06,-.02,L*.4),p+A(.13,-.10,L*.8),p+A(.16,-.22,L)],.036,.010,o.w and ('root' if y>.35 else f'spine_{min(3,int((.35-y)/.325)):02d}'),3,8,18); b.parts[-1]['b']=np.broadcast_to(p,b.parts[-1]['v'].shape).copy(); auto(b,{f'hrn_{i}_R':'horn'})
rayfin(b,'skirt@a:fin',[(o.wid(y)*.90,y,-.10) for y in np.linspace(.75,-.85,20)],[(1,.1,-.25)]*20,lambda u:.22*(.4+.6*math.sin(u*pi)),.012,None,o.w,10,90,wave=.35,ripple=5.); b.meta['bare'].append('skirt'); lr(b,n0)
back(b,o,'sail@a:fin',.55,-.70,lambda u:.80*(.20+.80*math.sin(u*pi*.8+.45)),(.35,1),(-.8,.8),12,.016,22,54,wave=.06,spiny=.2)
for i in range(7): y=.60-.21*i; a=np.linspace(0,2*pi,41); P=[(math.sin(q)*o.wid(y)*1.02,y,o.mid(y)+math.cos(q)*(o.top(y)-o.bot(y))/2*1.03+.03) for q in a]; b.tube('hoops@a:lamp',P,.014,6,o.w,.4); own(b,len(b.parts)-1)
b.meta['foot']=-.60; b.breed(ao=.2)
