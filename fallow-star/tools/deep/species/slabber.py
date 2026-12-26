"""Cerulean Slabber, picture 21: a low teal block that hugs the ground, a thick slanted plate hung over its forehead, a dark line of a mouth that turns up at the corners, small eyes far back on the sides, a pale blunt snout, square front paws with pale caps, and a lime-green foot that ripples along the ground. 1.15 m long, .84 m high."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from liftkit import *
b=Beast('slabber'); C=(0,-.03,.46); B=(.475,.545,.375); HP=(0,.600,.565); HH=(.300,.110,.300); TI=-.46
b.bone('root',(0,-.1,.12),(0,.1,.12)); b.bone('body',(0,-.35,.45),(0,.25,.45),'root'); b.bone('head',(0,.42,.80),(0,.66,.46),'body'); b.bone('snout',(0,.48,.30),(0,.66,.29),'body')
def plate(x,y,z): return rbt(x,y,z,HP,HH,.060,rx=TI)
def shell(x,y,z):
    ax=np.abs(x); d=rb(x,y,z,C,B,.125); return d-.030*np.exp(-((ax/.33)**2+((y+.06)/.42)**2))*ss(.55,.85,z)-.016*np.exp(-(((y+.06)/.40)**2+((z-.50)/.24)**2))*ss(.38,.47,ax)
def f(x,y,z):
    ax=np.abs(x); d=shell(x,y,z)
    an=np.arctan2(y,x); fl=.030*np.sin(an*17+1.2*np.sin(an*5))*ss(.16,.0,z); g=rb(x,y,z,(0,-.02,.095),(.535,.600,.100),.085)-fl*.6; d=smin(d,g,.055) # the foot
    line=np.maximum(np.abs(z-(.318+.030*np.clip((ax-.30)/.17,0,1)**2*0+.055*ss(.24,.12,y)*ss(.09,.13,y)))-.011,.10-y); d=smax(d,-np.maximum(line,-(shell(x,y,z)+.030)),.014)  # mouth
    d=smin(d,rb(x,y,z,(0,.560,.395),(.165,.120,.082),.045),.035); d=smax(d,-ell(ax,y,z,(.070,.690,.425),(.026,.026,.015)),.012) # snout
    p=smin(plate(x,y,z),rbt(x,y,z,(0,.470,.800),(.255,.11,.070),.05,rx=-.12),.07); d=smin(d,p,.028)
    for q,(px,py) in enumerate(((.560,.270),(.545,-.330))):
        s_=1. if q==0 else .78; l=rb(ax,y,z,(px,py,.155*s_),(.115*s_,.135*s_,.160*s_),.050); 
        if q==0:
            for k in(-1,0,1): l=smin(l,ell(ax,y,z,(px+k*.070,py+.135,.060),(.034,.045,.040)),.025)
        d=smin(d,l,.05)
    d=smax(d,-rb(ax,y,z,(.505,-.060,.520),(.030,.070,.052),.026),.016); d=smin(d,ell(ax,y,z,(.490,-.060,.590),(.024,.095,.022)),.02)
    return d+.006*noise(x,y,z,7.,2)+.0030*noise(x,y,z,19.,4)
def w(v):
    x,y,z=v.T; ax=np.abs(x); R=x>0; o={}; pl=ss(.05,-.03,np.minimum(plate(x,y,z),rbt(x,y,z,(0,.470,.800),(.255,.11,.070),.05,rx=-.12)))*ss(.40,.52,y+.0*z)*ss(.27,.33,z); sn=np.exp(-(((ax)/.20)**6+((z-.395)/.115)**6))*ss(.52,.58,y)*(1-pl)
    lf=ss(.44,.52,ax)*np.exp(-((y-.275)/.185)**6)*ss(.36,.27,z); lh=ss(.44,.52,ax)*np.exp(-((y+.33)/.155)**6)*ss(.30,.22,z); r=(1-pl)*(1-sn)
    for s,m in(('R',R),('L',~R)): o[f'legf_{s}_00']=r*lf*m; o[f'legh_{s}_00']=r*lh*m
    r=r*(1-lf)*(1-lh); sk=ss(.20,.05,z); a=(np.arctan2(y+.02,x)/(2*pi)*10)%10; i=np.floor(a).astype(int); t=a-i; t=t*t*(3-2*t)
    for j in range(10): o[f'foot{j}']=r*sk*((i==j)*(1-t)+(((i+1)%10)==j)*t)
    u=ss(.15,.40,z)*r*(1-sk); o['head']=pl; o['snout']=(1-pl)*sn; o['body']=u; o['root']=r*(1-sk)-u; return o
for j in range(10): a=2*pi*j/10; e=np.array([math.cos(a)*.52,math.sin(a)*.58,0]); b.bone(f'foot{j}',e*.75+[0,0,.12],e+[0,0,.05],'root')
for s,m in(('R',1),('L',-1)): b.chain(f'legf_{s}',[(m*.40,.27,.28),(m*.57,.29,.05)],'root'); b.chain(f'legh_{s}',[(m*.40,-.33,.24),(m*.55,-.33,.05)],'root'); b.bone(f'eye_{s}',(m*.46,-.06,.52),(m*.52,-.06,.52),'body')
sk=b.sculpt('skin',f,(-.76,-.76,-.04),(.76,.90,1.02),.0135,19000,True,w=w)
for s,m in(('R',1),('L',-1)): b.sculpt('eye',lambda x,y,z:rb(x,y,z,(m*.484,-.060,.520),(.017,.070,.047),.016),(m*.484-.04,-.16,.45),(m*.484+.04,.04,.59),.0036,700,w=f'eye_{s}',dens=1.4)
rg=np.random.default_rng(6)
# water weed that has settled at the back edge of the shell, and shells of small lodgers on the sides
p,n=onskin(sk,170,rg,lambda c,n:(c[:,1]<-.30)*(c[:,2]>.62)*(n[:,2]>.35)*(fbm(c.astype(F),5,3)>-.05)); tuft(b,'weed',p-n*.004,unit(n+rg.normal(size=n.shape)*.3),np.tile([0,-1.,-.4],(len(p),1))+rg.normal(size=(len(p),3))*.3,.05+.09*rg.uniform(size=len(p)),.012+.008*rg.uniform(size=len(p)),bend=.65,weight='body',dens=.5,rg=rg,rows=5)
p,n=onskin(sk,34,rg,lambda c,n:(c[:,2]>.24)*(c[:,2]<.80)*(np.abs(n[:,2])<.6)*(c[:,1]<.30)*(np.abs(c[:,1]+.06)>.12)*(fbm(c.astype(F),4,9)>0))
for q,m in zip(p,n): r=.010+.016*rg.uniform()**2; b.ball('bead',q,r,10,6,'body',.8,sq=(1,.55,1),ax=m)
def paint(T):
    P=T.p; x,y,z=P.T; ax=np.abs(x); one=(len(z),3); med=fbm(P,7,5); big=fbm(P,2.4,8); fine=fbm(P,70,7,3); ed=edgeness(P,C,B); up=T.n[:,2]; d1,d2,i=cell(P,5.2,3,.8); seam=ss(.0,.07,d2-d1); g,si=scales(P,30,5,.8,.14); g3,s3=scales(P,85,6,.8,.14)
    head=ss(.45,.55,y)*ss(.03,-.02,np.minimum(plate(x,y,z),rbt(x,y,z,(0,.470,.800),(.255,.11,.070),.05,rx=-.12))-.012); hl=rbt(x,y,z,HP,HH,.06,rx=TI)
    c=mix(np.broadcast_to(hx('2b9aa4'),one),hx('3fc3c6'),np.clip(ss(-.4,.6,med)*.7+.3*i,0,1)); c=lay(c,'1f7580',ss(.30,.6,np.abs(T.n[:,0]))*.45*(1-ss(.72,.88,ed))); t_=ss(.55,.85,up); pane=ss(.52,.66,ed+.16*(i-.5)+.10*big); c=lay(c,'86dcc6',t_*(.25+.70*pane)); c=lay(c,'35c1c8',t_*(1-pane)*.55); c=lay(c,'9fe6d6',ss(.86,.97,ed+.06*med)*.5*ss(.4,.7,z)); c=lay(c,'cfeaf6',ss(.93,1.0,ed+.10*(i-.4))*ss(.68,.80,z)*(i>.45)*.75)
    c=lay(c,'25707c',(1-seam)*.55*(1-head)); hc=mix(np.broadcast_to(hx('2fa3a9'),one),hx('4ccfcd'),np.clip(ss(-.3,.6,med)+.0,0,1)); hc=lay(hc,'8fdfc9',ss(.25,.7,up)*.8); hc=lay(hc,'d3ecf8',ss(.55,.85,up)*np.exp(-(((ax-.0)/.19)**4))*.55); hc=lay(hc,'237f8b',ss(.18,.27,ax)*ss(.5,.1,up)*.35); wr=ridged(P*np.array([1,1.6,1.6],F),7,12,4); hc=lay(hc,'1d6a76',ss(.72,.95,wr)*.35); c=mix(c,hc,head)
    lo=ss(.27,.17,z+.05*big+.035*(si-.5)); gc=mix(np.broadcast_to(hx('3fb45c'),one),hx('56d24e'),np.clip(ss(-.4,.5,med)+.3*(si-.5),0,1)); gc=lay(gc,'2c8a4c',ss(.05,.0,z)*.6); gc=lay(gc,'a8ec7a',ss(.4,.8,fbm(P,13,17))*.5); c=mix(c,gc,lo*(1-head)); paw=ss(.50,.56,ax)*np.exp(-((y-.27)/.19)**6)*ss(.40,.30,z); c=lay(c,'d4ecf5',paw*ss(.5,.8,up)*.9); c=lay(c,'8fd9e6',paw*ss(.17,.25,z)*.5*(1-ss(.5,.8,up)))
    sn=ss(.55,.62,y)*np.exp(-((x/.185)**8+((z-.395)/.10)**8))*(1-head); c=lay(c,'b9def0',sn*.9); c=lay(c,'e9a9b4',sn*np.exp(-((z-.36)/.03)**2)*.35); mo=np.exp(-((z-(.318+.055*ss(.24,.12,y)*ss(.09,.13,y)))/.016)**2)*ss(.085,.12,y)*(1-head)*(1-paw*.8); c=lay(c,'2a1512',mo*.95)
    dots=ss(.26,.12,cell(P,16,21,.95)[0])*(cell(P,16,21,.95)[2]>.55); c=lay(c,'14606c',dots*.45*(1-lo)*(1-sn)*(up<.6)); c=lay(c,'c6f4e6',ss(.22,.10,cell(P,26,25,.95)[0])*(cell(P,26,25,.95)[2]>.72)*.5*(1-lo)); c*=(1+.06*fine+.06*(s3-.5))[:,None]; al=ss(.12,.5,fbm(P,4,41))*ss(.3,.8,up)*ss(.1,-.4,y); c=lay(c,'4f9a4a',al*.5)
    h=.0060*seam*(1-head)*(1-lo)+.0016*g*(1-head*.6)+.0008*g3+.0030*(1-ss(.7,.95,wr))*head+.0016*med+.0005*fine; ro=np.clip(.26+.10*(1-g)+.10*med+.14*al+.05*lo,.06,1); em=0*h+.02*lo; tr=.16+.35*lo+.15*sn
    e=T.is_('eye'); v_=(z-.520)/.047; u=(y+.060)/.070; ec=mix(np.broadcast_to(hx('d9d4cc'),one),hx('1c100d'),ss(-.02,.12,u-.05*med)); ec=lay(ec,'5a3a2c',np.exp(-(((u-.45)/.28)**2+(v_/.6)**2))*.8); ec=lay(ec,'060303',np.exp(-(((u-.45)/.13)**2+(v_/.75)**2)**2)); c[e]=ec[e]; h=np.where(e,0,h); ro=np.where(e,.04,ro); tr=np.where(e,0,tr); em=np.where(e,0,em)
    q=T.is_('weed'); wc=mix(np.broadcast_to(hx('2f6f3a'),one),hx('9ccf6a'),T.s); c[q]=wc[q]; ro=np.where(q,.35,ro); tr=np.where(q,.7,tr); h=np.where(q,.0004*fine,h); q=T.is_('bead'); bc=mix(np.broadcast_to(hx('d9efe6'),one),hx('8fb8b0'),T.s); c[q]=bc[q]; ro=np.where(q,.4,ro); h=np.where(q,.001*np.cos(T.t*2*pi*9),h); return c,h,ro,em,tr
if __name__=='__main__': run(b,paint,[((1.6,2.0,1.35),(0,.05,.42),40),((.35,2.3,.75),(0,.2,.45),42),((2.6,.0,.6),(0,0,.42),40),((-1.7,-1.4,1.2),(0,-.1,.42),42)],size=2048,ao=.5,angle=62,light=dict(sky=(.5,.6,.62),sky_e=1.0,sun_e=3.8))
