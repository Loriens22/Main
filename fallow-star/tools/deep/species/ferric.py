"""Ferric Cathedral: a colony 2.2 m tall (shown at .2-3 m). Buttressed trunk that forks again and again like coral, iron-black and oxide red, combed tips, wet velvet on the inner sides, vesicles, live feelers that draw in when touched."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('ferric'); rg=np.random.default_rng(12); b.bone('root',(0,0,0),(0,0,.5)); SEG=[]; TIP=[]; TUB=[]
def grow(p,d,r,l,lv,br):
    p=np.array(p,float); n=2 if lv else 3
    for i in range(n): d=unit(d+rg.normal(0,.12,3)+[0,0,.10]); q=p+d*l/n; r2=r*(.90 if i<n-1 else .84); (SEG if lv<3 else TUB).append((p,q,r,r2,br)); p,r=q,r2
    if lv==5: TIP.append((p,d,r,br)); return
    k=2 if rg.uniform()<(.62 if lv else 0) else 3; a0=rg.uniform(0,6.28); u=unit(np.cross(d,[.3,.2,1.] if abs(d[2])<.95 else [1,0,0])); w=np.cross(d,u)
    for i in range(k): a=a0+2*pi*i/k+rg.uniform(-.35,.35); s_=rg.uniform(.40,.80)*(1 if lv else .85); grow(p,unit(d*math.cos(s_)+(u*math.cos(a)+w*math.sin(a))*math.sin(s_)),r*(.78 if k==2 else .72),l*rg.uniform(.66,.88),lv+1,br if lv else i)
grow((0,0,-.05),(0,0,1.),.150,.50,0,0)
for i in range(6): a=i*1.047+.3; SEG.append((np.array([.62*math.cos(a),.62*math.sin(a),-.04]),np.array([.20*math.cos(a),.20*math.sin(a),.16]),.030,.060,0)); SEG.append((np.array([.20*math.cos(a),.20*math.sin(a),.16]),np.array([.05*math.cos(a),.05*math.sin(a),.42]),.060,.070,0)) # buttress roots, true branches of the same solid
for i in range(7): # flying buttresses: arches from the floor up to the great branches
    a=i*.9+.7; k=SEG[3+i%6]; e=(k[0]+k[1])/2; s0=np.array([.55*math.cos(a),.55*math.sin(a),-.04]); Q=path([s0,s0*[.95,.95,1]+[0,0,.35],(s0+e)/2*[1.05,1.05,1]+[0,0,.30],e],9)
    for j in range(8): SEG.append((Q[j],Q[j+1],.034-.001*j,.034-.001*(j+1),k[4]))
NB=len(SEG)
def f(x,y,z):
    d=np.full(x.shape,9.,F)
    for p,q,r,r2,_ in SEG:
        lo=np.minimum(p,q)-r*2.4-.05; hi=np.maximum(p,q)+r*2.4+.05; m=(x>lo[0])&(x<hi[0])&(y>lo[1])&(y<hi[1])&(z>lo[2])&(z<hi[2])
        if m.any(): X,Y,Z=x[m],y[m],z[m]; d[m]=smin(d[m],rc(X,Y,Z,p,q,r,r2),min(.05,r*.7))
    m=d<.12; X,Y,Z=x[m],y[m],z[m]; d[m]=d[m]+.010*np.abs(noise(X,Y,Z*.5,16.,2))*1.-.006*np.maximum(noise(X,Y,Z,34.,5),0); return d
BR=[(np.mean([s[1] for s in SEG[3:] if s[4]==i],axis=0)) for i in range(3)]
for i in range(3): b.bone(f'br{i}',SEG[2][1],BR[i],'root')
def w(v): o={'root':ss(.75,.40,v[:,2])}; D=np.stack([np.min([np.linalg.norm(v-(p+q)/2,axis=1) for p,q,_,_,k in SEG[3:]+TUB if k==i],axis=0) for i in range(3)],1); K=1/np.maximum(D,.01)**6; K/=K.sum(1,keepdims=True); 
for_=None
def w(v):
    k=ss(.45,.85,v[:,2]); D=np.stack([np.min([np.linalg.norm(v-(p+q)/2,axis=1) for p,q,_,_,j in SEG[3:]+TUB if j==i],axis=0) for i in range(3)],1); K=1/np.maximum(D,.01)**6; K/=K.sum(1,keepdims=True); o={f'br{i}':K[:,i]*k for i in range(3)}; o['root']=1-k; return o
P_=np.array([t[0] for t in TIP]); lo=P_.min(0)-.18; hi=P_.max(0)+.18; lo[2]=-.08; lo[:2]=np.minimum(lo[:2],-.70); hi[:2]=np.maximum(hi[:2],.70); print('  size',np.round(hi-lo,2),len(TIP),'tips'); b.sculpt('iron',f,tuple(lo),tuple(hi),.0165,46000,w=w,keep=1)
for i,(p,q,r,r2,br) in enumerate(TUB): t=np.linspace(-.06,1.05,6); b.tube('iron',p+(q-p)*t[:,None],(r+(r2-r)*t)*(1+.10*np.sin(t*9+i)),9,f'br{br}',1.)
for i,(p,d,r,br) in enumerate(TIP): # combed tips: a fan of fingers, and live feelers between them
    u=unit(np.cross(d,[.3,.2,1.])); m=np.cross(d,u); nf=5
    for j in range(nf): a=(j/(nf-1)-.5)*2.2; e=unit(d*math.cos(a)+u*math.sin(a)); l=rg.uniform(.07,.12)*(1-.25*abs(a)); Q=path([p-d*.01,p+e*l*.55+m*.006,p+e*l+d*.03],7); b.tube('comb',Q,np.array([1.,.95,.9,.85,.8,.95,.6])*np.clip(r*.42,.006,.02),6,f'br{br}',.9)
    if i%2==0:
        if f'feel{br}_00' not in b.bi: b.chain(f'feel{br}',[BR[br],BR[br]+[0,0,.2],BR[br]+[0,0,.4]],f'br{br}')
        for j in range(3): a=rg.uniform(0,6.28); e=unit(d*.8+(u*math.cos(a)+m*math.sin(a))*.8); Q=path([p,p+e*.05,p+e*.10+[0,0,.02],p+e*.13+[0,0,.05]],9); b.tube('velvet',Q,np.linspace(.006,.0018,9),5,f'br{br}',.7)
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,1.8,3); med=fbm(P,7,5); fine=fbm(P,30,7,4); rid=ridged(P*np.array([1,1,.35],F),11,9,4); d1,d2,ci=cell(P,34,3); ves=ss(.40,.18,d1)*(ci>.6); inn=ss(.25,-.6,T.n[:,2]+.35*med); c=np.broadcast_to(hx('2a1a18'),(len(P),3)).copy(); c=lay(c,'7a2418',ss(-.2,.4,med+.5*big)*.8); c=lay(c,'b0562a',ss(.15,.6,fine+.5*med)*.55); c=lay(c,'8a6a3a',ss(.55,.95,rid)*.45); c=lay(c,'0f0c0e',ss(.45,.15,rid)*.7); c=lay(c,'8a1420',inn*.75); c=lay(c,'d04a48',inn*ss(.0,.5,fine)*.35); c=lay(c,'060506',ves*.8); hi_=ss(1.3,2.1,P[:,2]); c=lay(c,'c89a5a',hi_*ss(-.1,.5,med)*.35); h=.0060*rid-.0040*ves+.0016*fine+.0012*inn*fbm(P,110,11,2); ro=.42-.10*rid+.35*inn*0-.18*inn+.1*fine; tr=inn*.25
    q=T.is_('comb'); cc=mix(np.broadcast_to(hx('5a1c14'),c.shape),hx('e0a060'),ss(.3,1.,s)); cc=lay(cc,'2a1210',ss(.2,.6,med)*.4); c[q]=cc[q]; h=np.where(q,.0012*np.sin(s*70)+.0006*fine,h); ro=np.where(q,.3,ro); tr=np.where(q,.45*ss(.3,1.,s),tr); q=T.is_('velvet'); c[q]=mix(np.broadcast_to(hx('a02038'),c.shape),hx('ffb0a8'),ss(.4,1.,s))[q]; ro=np.where(q,.15,ro); tr=np.where(q,.7,tr); return c,h,ro,None,tr
run(b,paint,[((2.4,3.4,1.5),(0,0,.95),36),((1.1,1.5,1.9),(.1,.1,1.45),45),((-2.8,2.2,.5),(0,0,.95),38),((.5,.9,.45),(0,0,.45),40)],ao=.35,light=dict(sky=(.18,.14,.12),sky_e=1.4))
