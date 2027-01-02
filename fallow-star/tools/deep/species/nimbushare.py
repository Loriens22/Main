"""Nimbus Hare, thirty centimetres from nose to tail and as long again in the ear: 700 grams, most of it fur. Workshop unit: ten centimetres. Sits as it sits when nothing is the matter. The first paint coordinate is how long the fur is"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('nimbushare'); rg=np.random.default_rng(11)
b.bone('root',(0,-.62,.92),(0,-.62,1.25))
b.chain('back',[(0,-.98,.86),(0,-.44,1.06),(0,.14,1.12),(0,.66,1.16),(0,.98,1.50),(0,1.62,1.62)],'root')
b.bone('nose',(0,1.50,1.50),(0,1.86,1.50),'back_04'); b.bone('tail',(0,-1.14,.92),(0,-1.50,1.12),'back_00')
# ------------------------------------------------ trunk and head in one piece
def f(x,y,z):
    X=np.abs(x); d=ell(x,y,z,(0,-.55,.88),(.67,.72,.72)); d=smin(d,ell(x,y,z,(0,.02,.92),(.57,.66,.61)),.28); d=smin(d,ell(x,y,z,(0,.46,.88),(.46,.44,.56)),.22); d=smin(d,ell(x,y,z,(0,.68,.72),(.30,.28,.34)),.16) # the bib
    d=smin(d,rc(x,y,z,(0,.60,1.10),(0,.96,1.50),.36,.34),.20); h=ell(x,y,z,(0,1.12,1.64),(.425,.50,.41)); h=smin(h,ell(x,y,z,(0,1.48,1.50),(.235,.27,.205)),.17); h=smin(h,ell(X,y,z,(.20,1.34,1.44),(.19,.24,.18)),.12); h=smin(h,ell(X,y,z,(.085,1.66,1.455),(.105,.10,.090)),.05); h=smax(h,-ell(X,y,z,(.37,1.335,1.72),(.125,.165,.160)),.07); d=smin(d,h,.17)
    d=smax(d,-(np.hypot(x*1.,(z-1.392)*1.)+np.maximum(0,1.62-y)*.5-.018),.02); return d+.006*noise(x,y,z,3.1,4)
def furlen(V_):
    x,y,z=V_.T; X=np.abs(x); L=.62+.30*ss(.95,.45,z)*ss(1.0,.2,y)+.12*ss(.45,.75,y)*ss(1.05,.7,z); hd=ss(.86,1.20,y+.35*(z-1.4)); L=L*(1-hd)+hd*(.40-.16*ss(1.15,1.45,y)); L=L*(1-.72*ss(1.46,1.66,y)); e=np.sqrt(((X-.40)/.20)**2+((y-1.335)/.21)**2+((z-1.72)/.19)**2); L*=ss(.80,1.5,e)*.9+.10; return np.stack([np.clip(L,.03,1),np.clip((z-.1)/2.,0,1)],-1)
bw=b.along('back')
def skinw(v): o=bw(v); k=ss(1.44,1.66,v[:,1])*.75; o={n:a*(1-k) for n,a in o.items()}; o['nose']=k; return o
b.sculpt('skin',f,(-.9,-1.7,.05),(.9,1.95,2.2),.036,9000,True,st=furlen,w=skinw)
b.ball('tail',(0,-1.36,1.02),.27,18,12,'tail',1.,(1,1.02,1.),ax=(0,-.8,.5)); b.parts[-1]['st'][:,0]=.95
b.ball('nose',(0,1.742,1.515),.050,12,8,'node' if False else 'nose',1.6,(1.25,.75,.85),ax=(0,1,0)); b.parts[-1]['st'][:,0]=0.
n0=len(b.parts)
# ------------------------------------------------ eye, lid
EC=np.array([.300,1.330,1.715]); b.ball('eye',EC,.138,26,16,'back_04',2.4,ax=(.90,.40,.10)); b.bone('lid_R',EC,EC+[.0,.16,0],'back_04')
a=np.linspace(0,2*pi,27)[None]; v=np.linspace(0,1,8)[:,None]; d0=unit(np.array([.30,-.34,.89])); e1=unit(np.cross(d0,[0,1,0])); e2=np.cross(d0,e1); th=v*1.10; P=EC+.1465*(d0*np.cos(th)[...,None]+(e1*np.cos(a)[...,None]+e2*np.sin(a)[...,None])*np.sin(th)[...,None]); b.sheet('lid',P,.006,'lid_R',1.2,np.stack(np.broadcast_arrays(.05+0*v,v*np.ones_like(a)),-1))
# ------------------------------------------------ the ear: as long as the hare, a hand of it thin enough to let the sun through
K=[(.155,1.02,1.93),(.235,.92,2.45),(.40,.72,3.02),(.62,.40,3.46),(.80,.06,3.66)]; C=path(K,30); b.chain('ear_R',path(K,5),'back_04'); t=np.linspace(0,1,30)[:,None]; q=np.linspace(-1,1,15)[None]; T_=unit(np.gradient(C,axis=0)); fw=np.array([.25,.95,.1]); sd=unit(np.cross(T_,fw)); nr=np.cross(sd,T_); w_=(.085+.235*np.sin(np.clip(t*.90+.10,0,1)*pi)**.85)*(1-.10*t); rol=1.55*ss(.24,.0,t)+.72-.25*t
ang=q*rol; rr=w_/np.maximum(np.sin(np.minimum(rol,1.5)),.2)*np.minimum(1,1.2/rol)**.3; P=C[:,None]+(sd[:,None]*(np.sin(ang)*rr)[...,None])+(nr[:,None]*((1-np.cos(ang))*rr)[...,None]); b.sheet('ear',P,.034*(1-.75*np.abs(q)**2)*(1-.55*t)*np.ones_like(ang),b.along('ear_R'),1.3,np.stack(np.broadcast_arrays(np.abs(q),t),-1))
for g in range(7): z=1.44+.018*(g%3); p=np.array([.13+.02*(g%2),1.62-.03*(g//3),z]); d=np.array([.80+.05*g,.30-.10*(g//2),.34-.13*(g%4)]); b.spike('hair',p,p+unit(d)*rg.uniform(.50,.74),.0055,(0,0,-.05),3,6,'nose',.8,.5)
# ------------------------------------------------ hind leg: folded; the long foot lies flat
H=[(.40,-.80,.98),(.54,-.18,.70),(.52,-.78,.30),(.49,-.32,.115),(.48,.16,.095)]; b.chain('hind_R',H,'back_00')
def hl(x,y,z): d=ell(x,y,z,(.43,-.50,.74),(.29,.57,.53)); d=smin(d,rc(x,y,z,(.52,-.24,.62),H[2],.17,.135),.20); d=smin(d,rc(x,y,z,(.52,-.80,.20),(.49,-.30,.125),.135,.115),.10); d=smin(d,rc(x,y,z,(.49,-.30,.125),(.48,.10,.115),.115,.118),.05); q=np.abs(np.abs(x-.48)-.045)-.012; d=d+.016*ss(.02,.18,y)*ss(.022,.0,np.abs(np.abs(x-.48)-.035)); return np.maximum(d,-(z-.012))+.004*noise(x,y,z,4.,6)
def fl2(lo,hi,z0,z1): return lambda V_:np.stack([np.clip(lo+(hi-lo)*ss(z0,z1,V_[:,2]),0,1),np.clip(V_[:,2]/2,0,1)],-1)
b.sculpt('skin',hl,(.08,-1.20,-.02),(.92,.34,1.36),.034,2300,st=fl2(.20,.64,.12,.50),w=b.along('hind_R'))
[b.ball('pad',(.48+x,y,.022),r,10,6,'hind_R_03' if y>-.26 else 'hind_R_02',1.,(1,1.35,.35),ax=(0,0,-1)) for x,y,r in((0,-.64,.075),(0,-.22,.070),(-.055,.16,.036),(0,.185,.036),(.055,.16,.036))]
# ------------------------------------------------ fore leg
G=[(.26,.50,.92),(.30,.34,.52),(.265,.63,.20),(.26,.86,.075)]; b.chain('fore_R',G,'back_02')
def fl(x,y,z): d=ell(x,y,z,(.27,.44,.74),(.155,.22,.30)); d=smin(d,rc(x,y,z,G[1],G[2],.125,.092),.10); d=smin(d,rc(x,y,z,(.265,.60,.20),(.26,.76,.10),.092,.098),.07); d=d+.012*ss(.72,.84,y)*ss(.018,.0,np.abs(np.abs(x-.26)-.030)); return np.maximum(d,-(z-.008))+.003*noise(x,y,z,4.,8)
b.sculpt('skin',fl,(.02,.10,-.02),(.52,1.0,1.15),.030,1300,st=fl2(.16,.52,.16,.60),w=b.along('fore_R'))
b.ball('pad',(.26,.72,.018),.050,10,6,'fore_R_02',1.,(1,1.2,.35),ax=(0,0,-1)); [b.ball('pad',(.26+x,.835,.020),.026,8,5,'fore_R_02',1.,(1,1.3,.4),ax=(0,0,-1)) for x in(-.045,0,.045)]
mirror_bones(b); b.mirror(n0)
def paint(T):
    P,s,t=T.p,T.s,T.t; x,y,z=P.T; X=np.abs(x); med=fbm(P,2.6,5); big=fbm(P,1.1,3); fine=fbm(P,15,7,4); B=lambda q:np.broadcast_to(hx(q),(len(P),3)).copy()
    # under-fur: warm and pale below, a pearl sheen over the back, tips of the ears and the brow darker by a shade
    c=mix(B('efe4d6'),hx('fffaf2'),ss(-.4,.5,med)); c=lay(c,'d8d2e2',ss(1.15,1.75,z+.15*med)*ss(.9,.2,y)*.55); c=lay(c,'f4d8d4',ss(.45,.12,z)*.30); c=lay(c,'e6ccc6',ss(1.52,1.72,y)*.55); c=lay(c,'cfc4d6',np.exp(-(((X-.30)/.16)**2+((y-1.28)/.24)**2+((z-1.90)/.08)**2))*.45)
    mo=np.exp(-((X/.020)**2+((z-1.452)/.045)**2))*ss(1.66,1.72,y); c=lay(c,'8a5a62',mo*.8); c=lay(c,'7a6078',ss(1.22,1.02,np.sqrt(((X-.30)/.160)**2+((y-1.33)/.165)**2+((z-1.715)/.16)**2))*.75); h=.006*fine+.008*med; ro=np.full(len(h),.85,F); tr=np.full(len(h),.55,F); em=0*h
    e=T.is_('ear'); ve=ridged(np.stack([s*2.2,t*5.,0*s],1),1.5,31,4); k=mix(B('f3e6e0'),hx('e9b6b4'),ss(.75,.15,s)*ss(1.,.35,t)); k=lay(k,'c77f88',ss(.25,.7,ve)*.42*ss(.9,.3,s)); k=lay(k,'fff6ea',ss(.72,.95,s)); k=lay(k,'b9a9c6',ss(.80,1.,t)*.75); c[e]=k[e]; tr=np.where(e,.45+.55*ss(.35,.9,s)+.0*t,tr); tr=np.where(e,np.clip(tr*(1-.55*ss(.25,.7,ve)*ss(.95,.4,s)),0,1),tr); h=np.where(e,.006*ss(.25,.7,ve)+.0015*fine,h); ro=np.where(e,.72,ro)
    q=T.is_('nose'); c[q]=mix(B('c98a92'),hx('e8b0b0'),ss(-.3,.4,med))[q]; h=np.where(q,.004*fine-.012*np.exp(-((X-.030)/.010)**2),h); ro=np.where(q,.28,ro)
    i=T.is_('eye'); r=s; ec=B('16123a'); ec=lay(ec,'34348c',ss(.47,.38,r)*ss(.24,.32,r)*(.45+.35*np.sin(t*2*pi*41)**2)); ec=lay(ec,'6a5ad0',ss(.44,.38,r)*ss(.30,.36,r)*.40); ec=lay(ec,'050310',ss(.285,.255,r)); ec=lay(ec,'1c1428',ss(.50,.60,r)); c[i]=ec[i]; ro=np.where(i,.03,ro); h=np.where(i,0,h); tr=np.where(i,0,tr); em=np.where(i,ss(.38,.30,r)*ss(.19,.24,r)*.08,em)
    l=T.is_('lid'); c[l]=mix(B('e2cfc8'),hx('8a6a78'),ss(.86,1.,t))[l]; ro=np.where(l,.7,ro); u=T.is_('hair'); c[u]=hx('fbf6f0'); ro=np.where(u,.5,ro); h=np.where(u,0,h); p=T.is_('pad'); c[p]=mix(B('d79aa0'),hx('f0c4c0'),ss(-.3,.4,med))[p]; ro=np.where(p,.6,ro); h=np.where(p,.006*fine,h); return c,h,ro,em,tr
def coated(T):
    """the painting, and then how long the fur is on each part: the coat in the game (fur.ts) reads it from the first paint coordinate of the corners"""
    r=paint(T)
    for n in('eye','lid','nose','pad','hair'): b.st[b.id==b.pid(n),0]=0.
    e=b.id==b.pid('ear'); b.st[e,0]=.05+.11*ss(.66,.95,b.st[e,0]); return r
run(b,coated,[((4.2,5.2,2.6),(0,.1,1.6),44),((5.6,.2,1.9),(0,.0,1.7),44),((1.5,4.1,2.0),(0,1.0,1.9),50),((-3.4,-4.6,3.4),(0,0,1.5),44)],ao=.5,angle=62,light=dict(sky=(.55,.50,.62),sky_e=1.0))
