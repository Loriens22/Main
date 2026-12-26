"""Bloomback Grazer, pictures 15 and 22: a mossy green block on four short dark legs with a flat dark face set on the front, eyes low and wide apart, a long pink tongue hanging out, and a meadow on its back with three yellow flowers on red-brown stalks. 1.2 m long, 1.1 m high at the back."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from liftkit import *
b=Beast('bloomback'); H=.34; C=(0,-.04,H+.385); B=(.50,.60,.385); HC=(0,.640,H+.40); HB=(.375,.105,.355)
b.bone('root',(0,-.2,H+.05),(0,.1,H+.05)); b.bone('body',(0,-.45,H+.38),(0,.35,H+.38),'root'); b.bone('head',(0,.50,H+.42),(0,.76,H+.40),'body'); b.bone('jaw',(0,.60,H+.13),(0,.76,H+.10),'head')
LEGS=[(.335,.36),(.335,-.42)]
def f(x,y,z):
    ax=np.abs(x); d=rb(x,y,z,C,B,.150); d=d-.030*np.exp(-((ax/.30)**2+((y+.05)/.42)**2))*ss(H+.55,H+.80,z)  # back swells a little
    d=smin(d,ell(x,y,z,(0,-.06,H+.06),(.40,.50,.11)),.10); d=smin(d,ell(x,y,z,(0,-.62,H+.30),(.11,.07,.16)),.08) # belly, rump
    h=rb(x,y,z,HC,HB,.075); h=smin(h,ell(ax,y,z,(.20,.725,H+.235),(.13,.055,.075)),.05); h=smin(h,ell(x,y,z,(0,.742,H+.15),(.20,.060,.085)),.05) # cheeks, muzzle
    h=smin(h,ell(ax,y,z,(.215,.738,H+.395),(.115,.030,.030)),.04); h=smax(h,-rb(ax,y,z,(.235,.775,H+.325),(.088,.045,.036),.028),.018); h=smax(h,-ell(ax,y,z,(.055,.800,H+.185),(.020,.020,.011)),.012) # brow, socket, nostril
    h=smax(h,-rb(x,y,z,(0,.79,H+.092),(.150,.10,.013),.012),.012); d=smin(d,h,.045)
    for lx,ly in LEGS:
        l=rb(ax,y,z,(lx,ly,.19),(.098,.105,.20),.050); l=smin(l,ell(ax,y,z,(lx,ly,H+.02),(.15,.16,.11)),.09)
        for k in(-1,0,1): l=smin(l,rc(ax,y,z,(lx+k*.060,ly+.080,.045),(lx+k*.078,ly+.135,.026),.040,.026),.022)
        d=smin(d,l,.06)
    return d+.012*noise(x,y,z,5.,2)*ss(.10,.3,z)+.005*noise(x,y,z,16.,4)+.0022*noise(x,y,z,42.,6)
def w(v):
    x,y,z=v.T; R=x>0; o={}; leg=ss(H+.12,H-.02,z)*np.maximum(np.exp(-(((np.abs(x)-.335)/.19)**4+((y-.36)/.21)**4)),np.exp(-(((np.abs(x)-.335)/.19)**4+((y+.42)/.21)**4))); mid=ss(.215,.13,z); lo=ss(.085,.045,z)
    for s,m in(('R',R),('L',~R)):
        for k,q in(('f',y>0),('h',y<=0)): o[f'leg{k}_{s}_00']=leg*(1-mid)*m*q; o[f'leg{k}_{s}_01']=leg*mid*(1-lo)*m*q; o[f'leg{k}_{s}_02']=leg*lo*m*q
    r=1-leg; h=ss(.50,.60,y)*ss(.46,.40,np.abs(x))*ss(H+.0,H+.04,z); j=h*ss(H+.105,H+.085,z)*ss(.62,.70,y); o['jaw']=r*j; o['head']=r*h*(1-j)/np.maximum(1-0*j,1e-6); u=ss(H+.05,H+.28,z); o['body']=r*(1-h)*u; o['root']=r*(1-h)*(1-u); return o
for s,m in(('R',1),('L',-1)):
    for k,(lx,ly) in(('f',LEGS[0]),('h',LEGS[1])): b.chain(f'leg{k}_{s}',[(m*lx,ly,H+.06),(m*lx,ly+(.012 if k=='f' else -.012),.175),(m*lx,ly,.065),(m*lx,ly+.12,.02)],'root')
    b.bone(f'eye_{s}',(m*.235,.70,H+.325),(m*.235,.76,H+.325),'head')
sk=b.sculpt('skin',f,(-.66,-.86,-.04),(.66,.95,1.35),.0145,17000,True,w=w)
for s,m in(('R',1),('L',-1)): b.sculpt('eye',lambda x,y,z:rb(x,y,z,(m*.235,.735,H+.325),(.090,.022,.040),.020),(m*.235-.12,.68,H+.26),(m*.235+.12,.79,H+.39),.0040,700,w=f'eye_{s}',dens=1.4)
# tongue: out of the mouth and down, with a groove
TG=path([(0,.690,H+.098),(0,.775,H+.094),(0,.822,H+.050),(0,.828,H-.060),(0,.818,H-.170),(0,.812,H-.255)],34); b.chain('tongue',path(TG,6),'jaw'); t=np.linspace(0,1,34); u=np.linspace(-1,1,15); wd=.100*(1-.14*t)*np.where(t>.9,np.sqrt(np.clip(1-((t-.9)/.1)**2,.02,1)),1); P=np.zeros((34,15,3)); D_=unit(np.gradient(TG,axis=0)); Nn=np.stack([0*t,-D_[:,2],D_[:,1]],1)
P[:]=TG[:,None]; P[...,0]+=u[None]*wd[:,None]; P+=Nn[:,None]*((-.020*np.exp(-(u/.22)**2)+.010*(1-u**2)+.0*u)[None,:,None]*np.ones((34,1,1))); b.sheet('tongue',P,(.030*(1-.35*t))[:,None]*(1-.72*np.abs(u)**3)[None],b.along('tongue'),1.2,np.stack(np.broadcast_arrays((u[None]+1)/2,t[:,None]),-1))
rg=np.random.default_rng(22); fw=follow(b,sk)
# ---- pelt: short moss blades all over, a shaggy hem that hangs over the legs, a comb on the brow, tall grass on the back
def okbody(c,n): return (c[:,2]>H+.10)*(c[:,1]<.56)*(1.+1.0*(n[:,2]>.6))
p,n=onskin(sk,2300,rg,okbody); lie=np.stack([0*p[:,0]+.12*rg.normal(size=len(p)),-.35+.2*rg.normal(size=len(p)),-1.+0*p[:,0]],1); top=n[:,2]>.55; lie[top]=np.stack([rg.normal(size=top.sum())*.7,-.6+rg.normal(size=top.sum())*.6,0*p[top,0]],1); b0=len(b.parts)
tuft(b,'pelt',p-n*.006,unit(n+rg.normal(size=n.shape)*.18),lie,.050+.045*rg.uniform(size=len(p)),.024+.012*rg.uniform(size=len(p)),bend=.62,weight=fw,dens=.40,rg=rg,rows=4)
p,n=onskin(sk,1050,rg,lambda c,n:(c[:,2]>H+.72)*(n[:,2]>.5)*(c[:,1]<.54)); tuft(b,'grass',p-n*.008,unit(n+rg.normal(size=n.shape)*.22),rg.normal(size=n.shape),.085+.10*rg.uniform(size=len(p))**2,.013+.007*rg.uniform(size=len(p)),bend=.40,weight=fw,dens=.40,rg=rg,rows=4)
a=rg.uniform(0,2*pi,620); hx_=np.sign(np.cos(a))*np.minimum(np.abs(np.cos(a))**.35,1)*.498; hy_=np.sign(np.sin(a))*np.minimum(np.abs(np.sin(a))**.35,1)*.60-.04; ok=~((hy_>.45)&(np.abs(hx_)<.44)); q=np.stack([hx_,hy_,H+.10+.10*rg.uniform(size=620)],1)[ok]; nn=unit(np.stack([hx_/.5*np.abs(np.cos(a))**.5,(hy_+.04)/.6*np.abs(np.sin(a))**.5,0*a],1)+1e-6)[ok]
tuft(b,'hem',q,nn,np.tile([0,0,-1.],(len(q),1))+rg.normal(size=(len(q),3))*.10,.13+.12*rg.uniform(size=len(q)),.036+.018*rg.uniform(size=len(q)),bend=.88,weight=lambda v:{'root':ss(H+.12,H-.02,v[:,2])*.6+.0,'body':1-ss(H+.12,H-.02,v[:,2])*.6},dens=.45,rg=rg,rows=5)
p,n=onskin(sk,300,rg,lambda c,n:(c[:,1]>.60)*(c[:,2]>H+.62)*1.); tuft(b,'comb',p-n*.005,unit(n+[0,.2,.5]),np.tile([0,.55,-1.],(len(p),1))+rg.normal(size=(len(p),3))*.15,.085+.10*rg.uniform(size=len(p)),.026+.010*rg.uniform(size=len(p)),bend=.70,weight='head',dens=.45,rg=rg,rows=5)
# ---- three flowers. Four long petals with a notch, four short ones between them, a dark warm middle; leaves at the foot
FL=[(-.215,.115,.36,.185,.10),(.175,-.215,.42,.195,.7),(-.105,-.395,.38,.190,.35)]; top=H+.765
for i,(fx,fy,L,R,ph) in enumerate(FL):
    n0=f'stem{i}'; K=path([(fx,fy,top-.05),(fx+.012,fy-.01,top+L*.35),(fx-.008,fy+.012,top+L*.70),(fx,fy+.004,top+L)],18); b.chain(n0,path(K,4),'body'); t=np.linspace(0,1,18); b.tube('stem',K,.0185*(1-.35*t)+.004*np.sin(t*40)*.3+.007*ss(.90,1,t)+.010*ss(.12,0,t),9,b.along(n0),.8); c=np.array([fx,fy,top+L]); last=f'{n0}_02'
    b.ball('disc',c+[0,0,.014],(.042,.042,.026),16,8,last,1.3,ax=(0,0,1)) if False else b.sculpt('disc',lambda x,y,z:ell(x,y,z,c+[0,0,.012],(.044,.044,.024))+.0016*noise(x,y,z,140.,3),c-[.06,.06,.03],c+[.06,.06,.05],.0036,900,w=last,dens=1.4)
    for k in range(4):
        an=ph+k*pi/2; e=np.array([math.cos(an),math.sin(an),0]); s_=np.array([-math.sin(an),math.cos(an),0]); pb=b.bone(f'petal{i}_{k}',c+e*.028+[0,0,.006],c+e*R+[0,0,.03],last)
        for sub,(da,RR,W0) in enumerate(((0,R,.062),(pi/4,R*.62,.040))):
            e2=np.array([math.cos(an+da),math.sin(an+da),0]); s2=np.array([-math.sin(an+da),math.cos(an+da),0]); v=np.linspace(0,1,12)[:,None]; q=np.linspace(-1,1,9)[None]; wd=W0*np.sin(np.clip(v*.80+.12,0,1)*pi)**.75*(1+.25*v); notch=.10*np.exp(-(q/.35)**2)*ss(.75,1,v)*(1-sub); r=.030+(RR-.030)*(v-notch*v); zz=.006+.040*v*v-.055*v**4+.018*q*q*(1-v)+.006*np.sin(q*9)*v; G=c+e2*r[...,None]+s2*(q*wd)[...,None]+np.array([0,0,1.])*(zz-.004*sub)[...,None]
            b.sheet('petal',G,.0032*np.ones_like(zz),pb,1.2,np.stack(np.broadcast_arrays((q+1)/2,v),-1))
    for k in range(3):
        an=ph+1+k*2.1; e=np.array([math.cos(an),math.sin(an),0]); s_=np.array([-math.sin(an),math.cos(an),0]); v=np.linspace(0,1,9)[:,None]; q=np.linspace(-1,1,5)[None]; L2=.13+.03*k; G=np.array([fx,fy,top+.02+.05*k])+e*(L2*v)[...,None]+s_*(q*.030*np.sin(np.clip(v*.92+.08,0,1)*pi))[...,None]+np.array([0,0,1.])*(.075*v-.10*v*v+.010*q*q)[...,None]; b.sheet('leaf',G,.0028*np.ones((9,5)),f'{n0}_00',.8,np.stack(np.broadcast_arrays((q+1)/2,v),-1))
# little things of the meadow on its back: cushions of moss, buttons of lichen
p,n=onskin(sk,46,rg,lambda c,n:(c[:,2]>H+.72)*(n[:,2]>.7)*(c[:,1]<.45)); 
for q,m in zip(p,n): r=.016+.030*rg.uniform()**2; b.ball('moss',q-m*r*.3,r,9,6,'body',.6,sq=(1,1,.7),ax=(0,0,1))
def paint(T):
    P=T.p; z=P[:,2]; x,y=P[:,0],P[:,1]; med=fbm(P,7,5); big=fbm(P,2.6,8); fine=fbm(P,46,7,4); one=(len(z),3); s,t=T.s,T.t; g,si=scales(P,34,5,.8,.12)
    c=mix(np.broadcast_to(hx('2f6b4c'),one),hx('4f9468'),np.clip(ss(-.4,.6,med)+.0,0,1)); c=lay(c,'44606a',ss(.18,.42,big)*.55); c=lay(c,'6fae7a',ss(.4,.9,T.n[:,2])*.45); low=ss(H+.20,H+.02,z+.09*med); c=lay(c,'3a2c40',low*.75)
    hd=ss(.555,.61,y)*ss(.455,.40,np.abs(x)); hc=mix(np.broadcast_to(hx('2c4238'),one),hx('425a50'),np.clip(ss(-.4,.6,med)+.2*fine,0,1)); st=np.abs(((np.abs(x)*11+.5*med)%1)-.5); hc=lay(hc,'4b2f49',ss(.10,.03,st)*ss(H+.40,H+.60,z)*.8); hc=lay(hc,'3f8a62',ss(.32,.44,st)*ss(H+.44,H+.62,z)*.7); hc=lay(hc,'5d6f68',np.exp(-((x/.17)**2+((z-H-.15)/.08)**2))*.7); pk=cell(P,95,14,.9)[0]; hc=lay(hc,'6f8a72',ss(.30,.08,pk)*(big>-.1)*.5); hc=lay(hc,'20302a',ss(.65,.9,ridged(P*np.array([1,1,1.6],F),13,31,4))*.45); c=mix(c,hc,hd)
    leg=ss(H+.06,H-.05,z); lc=mix(np.broadcast_to(hx('2e4340'),one),hx('46605a'),ss(-.4,.6,med)); lc=lay(lc,'4a3044',ss(.05,.35,fbm(P*np.array([1,1,.4],F),12,21))*.75); lc=lay(lc,'1d2826',ss(.075,.02,z)*.8); c=mix(c,lc,leg); wr=ridged(P*np.array([1,1,2.4],F),17,12,4); h=.0030*wr*np.maximum(leg,hd*.45)+.0024*g*(1-hd)+.0010*fine+.0020*med; c*=(1+.09*fine+.10*(wr-.6)*np.maximum(leg,hd))[:,None]; c=lay(c,'141d18',(1-g)*.3*(1-hd)); ro=.72-.18*hd+.08*fine-.18*np.exp(-((x/.14)**2+((z-H-.16)/.06)**2))*hd; em=0*h; tr=.08+0*h
    p=T.is_('pelt'); pc=mix(np.broadcast_to(hx('245a3e'),one),hx('63a873'),np.clip(s*.8+.35*(t-.5)+.25*med,0,1)); pc=lay(pc,'4a6b72',ss(.16,.40,big)*.55*(1-.3*s)); pc=lay(pc,'8cc27e',(t>.86)*.45*s); pc=lay(pc,'43304a',ss(H+.26,H+.10,z+.12*med)*.75); c[p]=pc[p]
    p=T.is_('grass'); gc=mix(np.broadcast_to(hx('2c6d47'),one),hx('86c983'),np.clip(s**1.2+.3*(t-.5),0,1)); gc=lay(gc,'5f8f9a',(t<.16)*.5); gc=lay(gc,'c3dd8a',(t>.93)*s*.6); c[p]=gc[p]
    p=T.is_('hem'); ec=mix(np.broadcast_to(hx('3d7c55'),one),hx('47304c'),ss(.45,.95,s+.3*(t-.5))); ec=lay(ec,'2a5a44',(t<.4)*.5); c[p]=ec[p]; p=T.is_('comb'); kc=mix(np.broadcast_to(hx('2f5f49'),one),hx('5aa074'),s); kc=lay(kc,'52324e',(t<.42)*.85); c[p]=kc[p]
    hair=T.is_('pelt')|T.is_('grass')|T.is_('hem')|T.is_('comb'); h=np.where(hair,.0012*np.cos((s*0+t)*40)*0+.0006*fine,h); ro=np.where(hair,.62,ro); tr=np.where(hair,.55+.25*s,tr)
    e=T.is_('eye'); ax=np.abs(x); u=(ax-.282)/.036; v_=(z-H-.325)/.040; rr=np.sqrt(u*u+v_*v_); ec=mix(np.broadcast_to(hx('f1f3ea'),one),hx('c9b7a8'),ss(.185,.150,ax)*.8+ss(.022,.040,np.abs(z-H-.325))*.35); ir=ss(1.12,.98,rr); fib=np.abs(np.sin(np.arctan2(v_,u)*17+2*med)); ic=mix(np.broadcast_to(hx('2a3fa8'),one),hx('8fb4ff'),np.clip(ss(.45,.95,rr)*.55+.35*fib*ss(.4,.7,rr),0,1)); ec=mix(ec,ic,ir); ec=lay(ec,'101a4a',np.exp(-((rr-1.02)/.09)**2)*.8); ec=lay(ec,'070912',ss(1.06,.92,np.sqrt((u/.62)**2+(v_/.34)**2))); c[e]=ec[e]; h=np.where(e,0,h); ro=np.where(e,.05,ro); tr=np.where(e,0,tr)
    p=T.is_('tongue'); tc=mix(np.broadcast_to(hx('d98ea6'),one),hx('b45f7e'),np.clip(ss(.2,1,t)*.6+.4*med,0,1)); tc=lay(tc,'8e3f5c',np.exp(-((s-.5)/.045)**2)*.6*ss(.95,.8,t)); tc=lay(tc,'f0b9c8',ss(.35,.5,np.abs(s-.5))*.4); pap=cell(P,170,4,.9)[0]; c[p]=tc[p]; h=np.where(p,.0012*(1-ss(.0,.45,pap)),h); ro=np.where(p,.22,ro); tr=np.where(p,.55,tr)
    p=T.is_('stem'); sc=mix(np.broadcast_to(hx('4b2620'),one),hx('7d4a3a'),np.clip(.5+.7*fbm(P*np.array([1,1,.2],F),70,3),0,1)); sc=lay(sc,'4d7a50',ss(.14,.0,s)*.7); c[p]=sc[p]; h=np.where(p,.0008*ridged(P*np.array([1,1,.2],F),60,3,3),h); ro=np.where(p,.6,ro)
    p=T.is_('petal'); q=np.abs(s-.5)*2; pc=mix(np.broadcast_to(hx('f6b84a'),one),hx('fff3a0'),ss(.12,.65,t)); pc=lay(pc,'fffbd8',ss(.75,1,t)*.6); vn=np.abs(np.sin((s-.5)*26+0*t)); pc=lay(pc,'e79a2e',ss(.25,.0,vn)*.35*ss(1,.3,t)); pc=lay(pc,'a5452a',ss(.10,.0,t)*.8); c[p]=pc[p]; h=np.where(p,.0006*vn,h); ro=np.where(p,.48,ro); tr=np.where(p,.85,tr); em=np.where(p,.03,em); void=q
    p=T.is_('disc'); f1,f2,fi=cell(P,230,9,.6); dc=mix(np.broadcast_to(hx('3e1d18'),one),hx('8a4a2c'),ss(.5,.1,f1)); dc=lay(dc,'e8a640',(fi>.72)*ss(.35,.1,f1)*.8); c[p]=dc[p]; h=np.where(p,.0020*ss(.55,.1,f1),h); ro=np.where(p,.7,ro)
    p=T.is_('leaf'); lc=mix(np.broadcast_to(hx('2f6e45'),one),hx('74b86c'),ss(.0,1,t)); lc=lay(lc,'a9d98a',np.exp(-((s-.5)/.05)**2)*.6); c[p]=lc[p]; h=np.where(p,.0006*np.abs(np.sin(t*40+np.abs(s-.5)*20)),h); ro=np.where(p,.5,ro); tr=np.where(p,.7,tr); p=T.is_('moss'); mc=mix(np.broadcast_to(hx('4a8a4c'),one),hx('b9d66e'),np.clip(ss(-.4,.6,fbm(P,60,3))+.2,0,1)); mc=lay(mc,'e8d9a0',(big>.25)*.5); c[p]=mc[p]; h=np.where(p,.0016*fbm(P,110,4),h); ro=np.where(p,.85,ro); return c,h,ro,em,tr
if __name__=='__main__': run(b,paint,[((1.9,2.8,1.85),(0,0,.72),36),((.5,2.4,.80),(0,.3,.66),44),((3.0,.2,.9),(0,0,.80),38),((1.0,.9,2.2),(-.05,-.1,1.15),40)],size=2048,ao=.55,angle=62,light=dict(sky=(.55,.55,.6),sky_e=.9,sun_e=3.6))
