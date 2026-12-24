"""STAR: five arms, no front, no hurry. Fat or thin, five or eleven, plain as a biscuit or set with studs like a boiler door; walks on a thousand rubber feet."""
from kin import *
b=Brood('star','star',len=2.2,mouth=[0,0],axis='z',frame='arm',bare=['spine','lamp','gem','lace'])
b.bone('root',(0,0,.0),(0,0,.3))
def star(v,n,r0,L,w0,w1,hgt,pw=1.):
    nm=[]
    for i in range(n): a=i/n*2*pi; d=A(math.sin(a),math.cos(a),0); c=f'arm{v}_{i:02d}x'; nm.append(c); b.chain(c,[d*(r0*.6+(L-r0*.6)*j/4)+A(0,0,.05*(1-j/4)) for j in range(5)],'root')
    def dist(x,y,z):
        a=np.arctan2(x,y); s=2*pi/n; aa=(a+s/2)%s-s/2; r=np.hypot(x,y); u,q=r*np.cos(aa),r*np.sin(aa); t=np.clip(u/L,0,1); W=w0+(w1-w0)*t**pw; H=hgt*(1-.72*t**.9); fr=(q/W); d=(np.sqrt(fr**2+(np.where(z>0,z/H,z/(H*.32)))**2)-1)*np.minimum(W,H)*.8; d=np.maximum(d,u-L); d=smin(d,ell(x,y,z,(0,0,0),(r0,r0,hgt*1.05)),.07); g=np.exp(-(q/.016)**2)*(z<0)*(u>.08); return d+.022*g-.006*np.maximum(0,np.sin(u*46)*np.cos(q*46))*(z>.01)
    def w(p):
        a=np.arctan2(p[:,0],p[:,1])/(2*pi)*n; r=np.hypot(p[:,0],p[:,1]); k=ss(r0*.35,r0*.95,r); o={'root':1-k}; t=np.clip((r-r0*.6)/(L-r0*.6),0,.999)*4
        for i in range(n):
            m=np.clip(1-np.abs((a-i+n/2)%n-n/2)*1.4,0,1)
            for j in range(4): o[f'arm{v}_{i:02d}x_{j:02d}']=k*np.maximum(m,1e-3)*np.clip(1-np.abs(t-(j+.5)),.0,1)+(k*m*((j==0)&(t<.5))+k*m*((j==3)&(t>3.5)))*.5
        return o
    f=lambda x,y,z:dist(x,y,z); b.sculpt(f'arm@{v}:skin',f,(-L-.05,-L-.05,-.14),(L+.05,L+.05,hgt*1.1+.05),.0165 if n<8 else .0145,13000,False,w=w,st=lambda p:np.stack([np.clip(np.hypot(p[:,0],p[:,1])/L,0,1),np.clip(.5+p[:,2]*2.6,0,1)],1)); own(b,len(b.parts)-1); rg=np.random.default_rng(n)
    top=lambda u,q:hgt*(1-.72*min(1,u/L)**.9)*math.sqrt(max(.02,1-min(.96,(abs(q)/(w0+(w1-w0)*min(1,u/L)**pw)))**2))
    for i in range(n):
        a=i/n*2*pi; d=A(math.sin(a),math.cos(a),0); s=A(d[1],-d[0],0)
        for j in range(15): # feet, and studs above
            u=.16+(L-.24)*j/14
            for m_ in(-1,1): 
                p=d*u+s*m_*(w0+(w1-w0)*(u/L)**pw)*.42; b.at=p; b.tube(f'foot@{v}:string',path([p+A(0,0,-hgt*.2),p+s*m_*.03+A(0,0,-hgt*.2-.05),p+s*m_*.05+A(0,0,-hgt*.2-.10)],5),np.array([.012,.010,.009,.012,.018])*(1-.4*u/L),6,w,.3); b.at=None
        if v=='a':
            for j in range(11): u=.10+(L-.18)*j/10; b.at=d*u; b.spike('spine@a:horn',tuple(d*u+A(0,0,top(u,0)-.02)),tuple(d*u*1.02+A(0,0,top(u,0)+.15*(1-.5*u/L))),.026*(1-.4*u/L),(0,0,0),7,6,w,.5); [b.spike('spine@a:horn',tuple(d*u+s*m_*.62*w0*(1-.6*u/L)+A(0,0,top(u,.6*w0*(1-.6*u/L))-.02)),tuple(d*u+s*m_*(w0+.09)*(1-.5*u/L)+A(0,0,.09)),.018,(0,0,0),6,4,w,.4) for m_ in(-1,1)]; b.at=None
            for j in range(8): u=.14+(L-.2)*j/7; b.at=d*u; b.ball('gem@a:gem',tuple(d*u+A(0,0,top(u,0))),.040*(1-.5*u/L),10,6,w,.5,sq=(1,1,.7),ax=(0,0,1)); [b.ball('gem@a:gem',tuple(d*(u+.05)+s*m_*.45*w0*(1-.6*u/L)+A(0,0,top(u,.45*w0*(1-.6*u/L)))),.022*(1-.4*u/L),8,5,w,.4,ax=(0,0,1)) for m_ in(-1,1)]; b.at=None
            b.at=d*L; b.ball('lamp@a:lamp',tuple(d*(L-.01)+A(0,0,.03)),.034,9,6,w,.5); b.at=None
star('a',5,.36,1.10,.27,.055,.20,.85); star('b',5,.60,.86,.52,.12,.24,1.2); star('c',11,.42,1.06,.115,.030,.15,.9); star('d',5,.20,1.35,.075,.012,.085,.7)
P=[]; q=np.linspace(0,2*pi,121); b.sheet('lace@a:web',np.array([[A(math.sin(a),math.cos(a),0)*(.30+.62*r*(.75+.25*math.cos(a*5)))+A(0,0,.05-.05*r) for a in q] for r in np.linspace(0,1,12)]),.010,'root',.8); own(b,len(b.parts)-1); b.ball('mouth:gum',(0,0,-.05),.07,12,7,'root',.4); b.meta['foot']=-.13; b.breed(ao=.2)
