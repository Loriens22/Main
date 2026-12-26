"""Lumen Monolith, picture 19: a squat idol of dark slate, every face cut with square spirals, white eye and brow plates, a white block of a snout, a heavy square collar with lamps at its corners, fists like bricks, and a cube of glowing mint jelly set in the collar. 1.72 m high, body .52 m wide, cube .66 m."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from liftkit import *
b=Beast('monolith'); BW=.300; BD=.282
b.bone('root',(0,0,.20),(0,.1,.20)); b.bone('torso',(0,0,.20),(0,0,.60),'root'); b.bone('head',(0,0,.60),(0,0,1.0),'torso'); b.bone('collar',(0,0,.98),(0,0,1.20),'head'); b.bone('cube',(0,0,1.06),(0,0,1.72),'collar'); b.bone('snout',(0,.27,.74),(0,.44,.73),'head')
for s,m in(('R',1),('L',-1)): b.chain(f'leg_{s}',[(m*.135,0,.24),(m*.135,0,.10),(m*.135,.12,.03)],'root'); b.chain(f'arm_{s}',[(m*.29,0,.56),(m*.385,.02,.47),(m*.41,.10,.40)],'torso')
def chip(x,y,z,a=.010,f=9.): return a*np.clip(noise(x,y,z,f,3)-.15,0,1)
def f(x,y,z):
    ax=np.abs(x); c=chip(x,y,z,.030,8.)+chip(x,y,z,.012,23.); d=rb(x,y,z,(0,0,.375),(BW,BD,.200),.028); d=np.minimum(d,rb(x,y,z,(0,0,.782),(BW-.006,BD-.006,.205),.028)); d=np.minimum(d,rb(x,y,z,(0,0,.575),(BW-.026,BD-.024,.06),.01)) # two drums with a deep joint
    d=np.minimum(d,rb(ax,y,z,(.135,.010,.095),(.098,.130,.100),.026)); d=np.minimum(d,rb(ax,y,z,(.135,.150,.040),(.080,.040,.042),.018)) # feet
    d=np.minimum(d,rb(ax,y,z,(.335,.005,.500),(.080,.070,.060),.020)); d=np.minimum(d,rb(ax,y,z,(.412,.060,.455),(.074,.105,.130),.026)) # stub of an arm, fist
    for k in(-1,0,1): d=np.maximum(d,-rb(ax,y,z,(.412+.0*k,.060+.052*k,.335),(.10,.0065,.034),.004)) if k else np.maximum(d,-rb(ax,y,z,(.412,.060,.335),(.10,.0065,.034),.004))
    r=np.maximum(rb(x,y,z,(0,0,1.085),(.418,.410,.145),.026),-rb(x,y,z,(0,0,1.20),(.342,.342,.150),.012)); r=np.maximum(r,-rb(ax,np.abs(y),z,(.424,.0,1.085),(.022,.26,.030),.010)); r=np.maximum(r,-rb(ax,np.abs(y),z,(0,.416,1.085),(.27,.022,.030),.010)); r=np.maximum(r,.5*(z*-1+.945+.30*np.maximum(np.maximum(ax-BW,np.abs(y)-BD)-.02,0))) # collar: hollow for the cube, a groove all round, sloping underneath
    r=np.maximum(r,-np.maximum(rb(ax,y,z,(.0,.0,1.225),(.60,.075,.045),.010),.33-ax)); d=np.minimum(d,r) # notches where the picture steps
    return d+c*.55+.0024*noise(x,y,z,34.,5)
def w(v):
    x,y,z=v.T; ax=np.abs(x); o={}; a=ss(.292,.322,ax)*ss(.68,.64,z)*ss(.28,.30,z); k=ss(.325,.372,ax); col=ss(.945,.985,z)
    for s,m in(('R',x>0),('L',x<=0)): o[f'arm_{s}_00']=a*(1-k)*m; o[f'arm_{s}_01']=a*k*m; l=(1-a)*ss(.19,.17,z); q=ss(.085,.120,y); o[f'leg_{s}_00']=l*(1-q)*m; o[f'leg_{s}_01']=l*q*m
    r=(1-a)*ss(.17,.19,z); o['collar']=r*col; h=ss(.565,.585,z); o['head']=r*(1-col)*h; o['torso']=r*(1-col)*(1-h); return o
b.sculpt('stone',f,(-.54,-.54,-.03),(.54,.54,1.30),.0125,24000,True,w=w)
def cu(x,y,z): return rb(x,y,z,(0,0,1.395),(.330,.330,.330),.030)-.006*np.exp(-((np.abs(x)/.2)**2+((z-1.395)/.2)**2))+.0022*noise(x,y,z,7.,3)
b.sculpt('cube',cu,(-.36,-.36,1.03),(.36,.36,1.76),.0135,4200,True,w='cube',dens=.8)
# white plates of the face, set in with a dark joint: brows, eyes, cheeks; the snout stands out and has one dark nostril slot
for m in(1,-1):
    for (cx,cz,hx_,hz_,ty) in((.150,.905,.060,.030,0),(.080,.872,.036,.022,0),(.165,.795,.052,.042,1),(.120,.695,.030,.014,0)):
        def g(x,y,z,cx=cx,cz=cz,hx_=hx_,hz_=hz_,ty=ty):
            d=rb(x,y,z,(m*cx,.281,cz),(hx_,.016,hz_),.007); return np.maximum(d,-rb(x,y,z,(m*(cx+.004),.300,cz-.004),(.026,.014,.017),.004))+.0010*noise(x,y,z,40.,3) if ty else d+.0010*noise(x,y,z,40.,3)
        b.sculpt('white',g,(m*cx-.08,.245,cz-.07),(m*cx+.08,.32,cz+.07),.0048,420,w='head',dens=1.3)
    b.sculpt('eye',lambda x,y,z:rb(x,y,z,(m*.169,.2865,.791),(.024,.006,.015),.004),(m*.169-.04,.270,.765),(m*.169+.04,.305,.82),.0030,160,w='head',dens=1.4)
b.sculpt('white',lambda x,y,z:np.maximum(rb(x,y,z,(0,.343,.735),(.084,.088,.070),.012),-rb(x,y,z,(0,.434,.735),(.046,.026,.021),.004))+.0010*noise(x,y,z,30.,3),(-.11,.24,.64),(.11,.45,.83),.0055,1300,w='snout',dens=1.4)
for sx in(1,-1):
    for sy in(1,-1): b.sculpt('lamp',lambda x,y,z:np.minimum(rb(x,y,z,(sx*.388,sy*.406,1.085),(.034,.014,.022),.006),rb(x,y,z,(sx*.414,sy*.380,1.085),(.014,.034,.022),.006)),(sx*.40-.06,sy*.39-.06,1.05),(sx*.40+.06,sy*.39+.06,1.12),.0050,260,w='collar',dens=1.)
rg=np.random.default_rng(19)
# grass and lichen that has found its cracks: idols stand still for years
sk=b.parts[0]; p,n=onskin(sk,130,rg,lambda c,n:((c[:,2]<.16)*1.+(c[:,2]>1.19)*.9*(np.maximum(np.abs(c[:,0]),np.abs(c[:,1]))>.36))*(n[:,2]>.5)*(fbm(c.astype(F),5,3)>.02)); tuft(b,'grass',p-n*.003,unit(n+rg.normal(size=n.shape)*.3),rg.normal(size=n.shape),.035+.07*rg.uniform(size=130),.007+.006*rg.uniform(size=130),bend=.45,weight=follow(b,sk),dens=.5,rg=rg,rows=4)
def spiral(n,s_):
    Q=[(0,0)]; x=y=0; L=1; d=[(1,0),(0,1),(-1,0),(0,-1)]; i=0
    while len(Q)<=n: dx,dy=d[i%4]; x+=dx*L; y+=dy*L; Q.append((x,y)); i+=1; L+=(i%2==0)
    return np.array(Q,float)*s_
def pline(u,v,Q):
    m=np.full(u.shape,9.); 
    for a,b_ in zip(Q[:-1],Q[1:]): e=b_-a; t=np.clip(((u-a[0])*e[0]+(v-a[1])*e[1])/(e@e),0,1); m=np.minimum(m,np.maximum(np.abs(u-a[0]-e[0]*t),np.abs(v-a[1]-e[1]*t)))
    return m
def glyph(T):
    """distance to the carved line work on whatever face a texel lies"""
    P=T.p; n=T.n; x,y,z=P.T; m=np.full(len(z),9.); S6=spiral(6,.034); S5=spiral(5,.026)
    fr=np.abs(n[:,1])>.7; sd=np.abs(n[:,0])>.7; hd=(z>.60)&(z<.95); bd=(z>.18)&(z<.55); co=z>.95
    for face,u,sg in((fr,x,np.sign(y)),(sd,y,np.sign(x))):
        au=np.abs(u); k=face&bd&(np.abs(x)<.325); lo=pline(au-.140,z-.405,S6*1.12*[1,1]); lo=np.minimum(lo,np.maximum(np.abs(z-.235),au-.266)); lo=np.minimum(lo,np.maximum(np.abs((au%.052)-.026),np.abs(z-.215)-.018)); lo=np.minimum(lo,np.maximum(np.abs(z-.530),au-.258)); lo=np.minimum(lo,np.maximum(np.abs(au-.268),np.abs(z-.38)-.15)); lo=np.minimum(lo,np.maximum(au,np.abs(z-.38)-.10)); m[k]=lo[k]
        k=face&hd; hi=pline(au-.132,z-.765,S6*1.12*[1,-1]) if face is sd else np.minimum(pline(au-.240,z-.690,S5*.8),np.maximum(np.abs(z-.630),au-.262)); hi=np.minimum(hi,np.maximum(np.abs(z-.925),au-.258)); hi=np.minimum(hi,np.maximum(np.abs(au-.266),np.abs(z-.775)-.155)); m[k]=hi[k]
        k=face&(np.abs(x)>.325)&(z<.62); q=np.minimum(pline(y-.045,z-.470,S5*1.05),np.maximum(np.abs(z-.565),np.abs(y-.06)-.09)); m[k&sd]=q[k&sd]; k=face&co; cc=np.minimum(np.abs(z-1.150),np.abs(z-1.020)); cc=np.minimum(cc,np.maximum(np.abs((au%.112)-.056),np.abs(z-1.17)-.020)); m[k]=cc[k]
    k=(np.abs(n[:,2])>.7)&co&(z>1.17); q=np.maximum(np.abs(x),np.abs(y)*1.03); m[k]=np.minimum(np.abs(q-.356),np.abs(q-.400))[k]; k=(z<.18); m[k]=np.minimum(np.abs(z-.135),9)[k]; return m
def paint(T):
    P=T.p; x,y,z=P.T; one=(len(z),3); med=fbm(P,7,5); big=fbm(P,2.4,8); fine=fbm(P,70,7,4); mic=fbm(P,190,4,2); d1,d2,i=cell(P,26,5,.9); g=glyph(T)+.0016*fine; ln=ss(.0125,.0085,g)*ss(-.55,-.25,med+.35*fine); lip=np.exp(-((g-.0135)/.0030)**2); up=T.n[:,2]; cr=ridged(P,5,9,4); crack=ss(.90,.97,cr)
    c=mix(np.broadcast_to(hx('2b363d'),one),hx('43535a'),np.clip(.5+.7*med+.2*fine,0,1)); c=lay(c,'1d262c',ss(.1,-.4,big)*.55); c=mix(c,mix(np.broadcast_to(hx('4b7880'),one),hx('78aab0'),np.clip(.5+.8*fine+.3*med,0,1)),ln); c=lay(c,'8ab6b8',lip*.35*ss(-.3,.2,med)); c=lay(c,'0f1417',crack*.7); c=lay(c,'5e737a',ss(.25,.6,fbm(P,30,12))*.35)
    li=ss(.30,.10,cell(P,38,31,.95)[0])*ss(.10,.40,fbm(P,5,33)); c=lay(c,'69b3a0',li*.6); c=lay(c,'cfe0b0',ss(.24,.08,cell(P,60,35,.95)[0])*ss(.18,.42,fbm(P,4,37))*.6); c=lay(c,'3c5f45',ss(.22,.0,z+.08*med)*ss(-.1,.4,med)*.6); c=lay(c,'33503f',ss(.6,.9,up)*ss(.0,.35,med)*.5*(z>1.15)); c*=(1+.10*fine+.05*mic)[:,None]
    h=-.0075*ln+.0020*lip+.0032*med+.0014*fine+.0005*mic-.0040*crack+.0010*li; ro=np.clip(.70-.12*ln+.10*fine+.08*med,.3,1); lit=ln*np.exp(-((g)/.0045)**2); em=.10*lit; tr=0*h
    q=T.is_('cube'); cc=np.array([0,0,1.395],F); ed=edgeness(P,cc,(.330,.330,.330)); k=ss(.74,.95,ed+.05*med); v1,v2,vi=cell(P,14,41,.6); bl=ss(.05,.5,fbm(P,5.5,42)); jc=mix(np.broadcast_to(hx('3fe3b0'),one),hx('62f5c8'),np.clip(.4+.9*big+.3*(vi-.5),0,1)); jc=lay(jc,'2bc79c',bl*.35*(1-k)); jc=lay(jc,'b9fff0',k*.92); jc=lay(jc,'e8fffa',ss(.93,1.0,ed)*.7); bub=ss(.22,.08,cell(P,24,45,.95)[0])*(cell(P,24,45,.95)[2]>.72); jc=lay(jc,'d6fff2',bub*.8*(1-k)); c[q]=jc[q]; h=np.where(q,.0010*med+.0012*bub+.0008*ss(.0,.10,v2-v1),h); ro=np.where(q,.10+.10*k,ro); em=np.where(q,.50+.34*k+.20*bub-.12*bl,em); tr=np.where(q,.95,tr)
    q=T.is_('white'); wc=mix(np.broadcast_to(hx('b9cfc6'),one),hx('f2f8f0'),np.clip(.55+.6*med+.3*fine,0,1)); wc=lay(wc,'7fa39c',ss(.80,.95,ridged(P,17,51,3))*.4); wc=lay(wc,'2a3234',np.exp(-(((np.abs(x))/.049)**6+((z-.735)/.024)**6))*ss(.428,.420,y)*.96); wc=lay(wc,'88b5a8',np.exp(-((z-.675)/.016)**2)*(y>.32)*.5); c[q]=wc[q]; h=np.where(q,.0012*med+.0007*fine,h); ro=np.where(q,.42+.12*fine,ro); em=np.where(q,.03,em); tr=np.where(q,.15,tr)
    q=T.is_('eye'); c[q]=hx('10181b'); ro=np.where(q,.12,ro); em=np.where(q,.0,em); q=T.is_('lamp'); c[q]=mix(np.broadcast_to(hx('8ff4ff'),one),hx('d8ffff'),np.clip(.5+med,0,1))[q]; em=np.where(q,.95,em); ro=np.where(q,.18,ro); tr=np.where(q,.8,tr); q=T.is_('grass'); c[q]=mix(np.broadcast_to(hx('3f7a4c'),one),hx('a8d68a'),T.s)[q]; tr=np.where(q,.6,tr); return c,h,ro,em,tr
if __name__=='__main__': run(b,paint,[((2.0,3.2,2.25),(0,0,.90),36),((.25,2.0,.85),(0,0,.72),42),((3.2,.3,1.2),(0,0,.88),38),((-1.9,-2.2,1.1),(0,0,.88),40)],size=2048,ao=.6,angle=50,light=dict(sky=(.45,.52,.58),sky_e=.9,sun_e=3.8))
