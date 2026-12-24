"""GEODE: a stone that has thought better of it. Cracked along one side with all its silver showing, on six short legs; teeth of quartz, plates of mica, a rose of gypsum, or cubes like dropped sugar."""
from dry import *
b=Dry('geode','crab',len=1.7,mouth=[.50,-.02],legs=6,bare=['lamp','moss','eye2'],frame='body')
b.bone('root',(0,0,0),(0,.3,0)); rg=np.random.default_rng(11); st=skst(.62,-.62); SD=[unit(rg.normal(0,1,3)) for _ in range(26)]; OF=[.50+.08*rg.random() for _ in range(26)]
def rock(x,y,z,s=1.):
    d=ell(x,y,z,(0,0,.06),(.60*s,.60*s,.47*s)); 
    for n,o_ in zip(SD,OF): d=smax(d,(x*n[0]+y*n[1]+(z-.06)*1.25*n[2])-o_*s*1.02,.012)
    return d+.010*np.sin(x*23+y*7)*np.sin(y*21-z*9)*np.sin(z*19+x*5)
cut=lambda x,y,z:(z-.10)*.82-(y-.02)*.42-.0
b.sculpt('body:shell',lambda x,y,z:smax(smax(rock(x,y,z),-ell(x,y,z,(0,.10,.32),(.44,.44,.34)),.02),cut(x,y,z)-.20+.02*np.sin(x*17)+.018*np.sin(y*23),.015),(-.7,-.7,-.46),(.7,.7,.62),.0145,9000,False,w='root',st=st); own(b,0)
b.sculpt('gut:gem',lambda x,y,z:ell(x,y,z,(0,.10,.25),(.40,.40,.29))+.010*np.sin(x*60)*np.sin(y*57)*np.sin(z*61),(-.5,-.4,-.1),(.5,.6,.32),.016,1800,False,w='root'); own(b,1)
def crys(part,c,d,L,r,k=6,cap=.30,cls='gem',tw=0.):
    d=unit(d); c=A(*c); u=unit(np.cross(d,[.3,.2,1])); w_=np.cross(d,u); S=np.array([[c+d*L*t+(u*math.cos(a+tw)+w_*math.sin(a+tw))*r*q for a in np.linspace(0,2*pi,k,endpoint=False)] for t,q in((-.08,.92),(1-cap,1.),(1.,.04))]); v=[];f=[]
    for i in range(2):
        for j in range(k): a_,b_,c_,d_=S[i,j],S[i,(j+1)%k],S[i+1,(j+1)%k],S[i+1,j]; m=len(v); v+=[a_,b_,c_,d_]; f+=[(m,m+1,m+2),(m,m+2,m+3)]
    v=np.array(v); f=np.array(f); cc=c+d*L*.5; n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); 
    if np.einsum('ij,ij->i',n,v[f].mean(1)-cc).sum()<0: f=f[:,::-1]
    st_=np.stack([np.clip((v-c)@d/L,0,1),np.full(len(v),.3+.5*rg.random())],1); b.add(f'{part}:{cls}',v,f,None,st_,'root',.45)
def inside(v,n,L,r,k,cap):
    for i in range(n):
        a=rg.uniform(0,2*pi); e=math.acos(1-rg.random()*.80); D=A(math.sin(e)*math.cos(a),math.sin(e)*math.sin(a),-math.cos(e)); c=A(0,.10,.25)+D*A(.40,.40,.29); 
        if cut(*c)>.17: continue
        d=unit(-D+rg.normal(0,.25,3)+A(0,.1,.35)); q=.5+.8*rg.random()**2; b.at=c; crys(f'crystal@{v}',c,d,L*q,r*q,k,cap); b.at=None
inside('a',120,.24,.034,6,.32); inside('b',70,.34,.060,6,.04); inside('d',90,.10,.062,4,.02)
b.at=A(0,.10,.05)
for i in range(46): # a rose
    r=.05+.34*math.sqrt(i/46); a=i*2.4; c=A(math.cos(a)*r*.7,.10+math.sin(a)*r*.7,.02+.10*(1-r)); d=unit(A(math.cos(a)*(.4+r),math.sin(a)*(.4+r),1.1-r*1.2)); x=unit(np.cross(d,A(0,0,1)+1e-3)); H=.30; b.sheet('crystal@c:gem',np.array([[c+d*H*q+x*s*.13*math.sin(min(1,q*.75+.25)*pi)**.5 for s in np.linspace(-1,1,5)] for q in np.linspace(0,1,5)]),.014,'root',.4)
b.at=None; n0=len(b.parts); stalkeye(b,(.16,.50,.10),(.25,.8,.35),.10,.052,'root'); [b.ball('eye2@a:eye',(x,y,z),.030,12,8,'root',.4,ax=(x,y,.3)) for x,y,z in((.30,.46,.02),(.38,.36,-.02))]
prof=[(0,0),(.20,.03),(.52,.16),(.80,-.10),(1.0,-.28)]
legs3(b,[((.34,.34,-.16),.70,.52,(.075,.078,.058,.042,.014),prof),((.44,.0,-.17),.0,.52,(.080,.082,.060,.044,.014),prof),((.34,-.34,-.16),-.75,.54,(.078,.080,.060,.044,.014),prof)],part='leg:shell',k=8,spikes=2,sp=.10); lr(b,n0)
for i in range(16): a=i/16*2*pi; r=.52; c=A(math.sin(a)*r,math.cos(a)*r,.02+.05*math.sin(i*2)); b.ball('lamp@a:lamp',tuple(c*1.06),.022,8,5,'root',.3); own(b,len(b.parts)-1)
for i in range(16): a=rg.uniform(0,2*pi); c=A(math.sin(a)*.52,math.cos(a)*.52-.05,.06); leaves(b,'moss@a:leaf',[tuple(c)],'root',7,.20,i,(.8,.8,.3),(math.sin(a)*.5,math.cos(a)*.5,1),.22)
b.meta['foot']=-.47; b.breed(ao=.35)
