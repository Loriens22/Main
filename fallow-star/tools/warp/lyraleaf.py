"""Leaves of Lyravia: one sheet, eight columns of 256 x 1024, root at the bottom. 0 rose feather, 1 seeding plume, 2 coral fan, 3 broad leaf, 4 neon frond, 5 teal fern, 6 blue glass leaf, 7 four plain strips for stems"""
import sys,os; A_=sys.argv[1:]; sys.argv=[sys.argv[0]]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lyratex.py')).read().split("for k in (A_ or")[0])
W,H=256,1024; yy,xx=np.mgrid[0:H,0:W].astype(F)
class Card:
    def __init__(s): s.c=np.zeros((H,W,3),F); s.a=np.zeros((H,W),F); s.h=np.zeros((H,W),F); s.e=np.zeros((H,W),F); s.t=np.zeros((H,W),F)
    def stroke(s,P,w,c0,c1,h0=.3,h1=.5,e0=0.,e1=0.,tr=.6,k=1.,round_=.5):
        """a tapering line through P (x px, y px from the root up)"""
        P=np.asarray(P,float); n=len(P); w=np.broadcast_to(np.asarray(w,float),(n,)); c0,c1=hx(c0) if isinstance(c0,str) else c0,hx(c1) if isinstance(c1,str) else c1
        for i in range(n-1):
            a,b=P[i],P[i+1]; m=max(w[i],w[i+1])+2; x0,x1=int(max(0,min(a[0],b[0])-m)),int(min(W,max(a[0],b[0])+m+1)); y0,y1=int(max(0,H-max(a[1],b[1])-m)),int(min(H,H-min(a[1],b[1])+m+1))
            if x0>=x1 or y0>=y1: continue
            X_=xx[y0:y1,x0:x1]-a[0]; Y_=(H-yy[y0:y1,x0:x1])-a[1]; d=b-a; L=max(d@d,1e-6); t=np.clip((X_*d[0]+Y_*d[1])/L,0,1); r=np.hypot(X_-d[0]*t,Y_-d[1]*t); ww=w[i]+(w[i+1]-w[i])*t; q=1-r/np.maximum(ww,.35); u=(i+t)/(n-1); z=(h0+(h1-h0)*u)*k+np.sqrt(np.clip(q,0,1))*round_*min(1,m/14); on=(q>0)&(z>s.h[y0:y1,x0:x1]*(s.a[y0:y1,x0:x1]>.3)); al=np.clip(q*np.maximum(ww,.6)+.3,0,1); col=(c0+(c1-c0)*u[...,None])*(.72+.34*np.sqrt(np.clip(q,0,1)))[...,None]
            for A,v in((s.h,z),(s.e,e0+(e1-e0)*u),(s.t,tr+0*u)): A[y0:y1,x0:x1][on]=v[on]
            s.c[y0:y1,x0:x1][on]=col[on]; s.a[y0:y1,x0:x1]=np.maximum(s.a[y0:y1,x0:x1],al*(q>0))
def curve(a,ang,L,bend,n=7): # from a, heading ang (0 = up), bending on the way
    t=np.linspace(0,1,n); an=ang+bend*t; st=L/(n-1); p=np.concatenate([[[0,0]],np.cumsum(np.stack([np.sin(an[:-1]),np.cos(an[:-1])],1)*st,0)]); return np.array(a,float)+p
rn=np.random.default_rng(7); J=lambda s=1.: rn.normal()*s
def feather(seed,seedy):
    K=Card(); r=np.random.default_rng(seed); m=curve((W/2,2),0,H*.965,.05 if seedy else -.04,14); m[:,0]=W/2+(m[:,0]-W/2)*.5+5*np.sin(np.linspace(0,5,14)); at=lambda t:np.array([np.interp(t,np.linspace(0,1,14),m[:,j]) for j in(0,1)]); n=46 if not seedy else 30
    for i in range(n*2):
        t=.07+.90*(i//2)/n; s_=1 if i%2 else -1; L=(118 if not seedy else 96)*np.sin(np.clip(t*1.04,0,1)*pi_)**.55*(1.05-.35*t)*r.uniform(.78,1.12); a=s_*(1.05-.45*t+r.normal()*.08); C=curve(at(t),a,L,-s_*r.uniform(.45,.95),7); q=r.uniform(-.05,.08); K.stroke(C,np.linspace(4.6,1.0,7),hx('c65a6c')+q,hx('ffd9d2')+q,.15+.2*(i%3)/3,.32,0,0,.9)
        for k in range(9): # barbs of the barb
            u=.15+.09*k; p=np.array([np.interp(u,np.linspace(0,1,7),C[:,j]) for j in(0,1)]); K.stroke(curve(p,a-s_*(.9 if k%2 else -.55)*1.,r.uniform(9,20)*(1.1-u*.6),s_*-.3,4),np.linspace(2.0,.8,4),hx('df7f8a')+q,hx('ffe9e2')+q,.1,.2,0,0,1.)
        if seedy and t>.35: e=C[-1]; K.stroke([e-[0,3],e+[0,5]],[5.5,4],'ffeccd','fffdf0',.6,.7,.35,.5,.6)
    K.stroke(m,np.linspace(6.5,1.6,14),'8f3f50','f5b8b4',.5,.6,0,0,.3); return K
pi_=math.pi
def fan():
    K=Card(); r=np.random.default_rng(3)
    def go(p,a,w,L,d):
        C=curve(p,a,L,r.normal(0,.25),6); u0,u1=1-d/6,1-(d-1)/6; ca,cb=hx('8c1d55'),hx('ff9ccb'); K.stroke(C,np.linspace(w,w*.74,6),ca+(cb-ca)*u0**1.4,ca+(cb-ca)*u1**1.4,.3+.05*d,.3+.05*(d-1),.0,.18*(d==1),.55,1.,.8)
        if d==1: K.stroke([C[-1]-[0,2],C[-1]+[0,2]],[w*.95,w*.9],'ff9ccb','ffe6f2',.6,.6,.3,.45,.6)
        else:
            for k in range(3 if d in(5,3) else 2): b=(k-(1 if d in(5,3) else .5))*r.uniform(.26,.42)+r.normal(0,.05); go(C[-1 if k!=1 else -2],a*.45+b-(C[-1][0]-W/2)/W*.55,w*.70,L*r.uniform(.72,.90),d-1)
    for x,a in((114,-.05),(144,.06)): go((x,0),a,17,250,5)
    return K
def broad():
    K=Card(); r=np.random.default_rng(5); v=(H-yy)/H; prof=np.clip(np.sin(np.clip((v-.10)/.90,0,1)**.78*pi_),0,1)**.62; ser=1-.045*(((v*17)%1)); hw=118*prof*ser; hw=np.where(v<.10,7,np.maximum(hw,7*(v<.14))); x=xx-W/2-6*np.sin(v*3); q=np.abs(x)/np.maximum(hw,1e-3); on=(q<1)&(v<.995); vein=np.abs(((v*13-np.abs(x)/118*3.4)%1)-.5)*2; ve=np.clip((vein-.80)/.2,0,1); mid=np.clip(1-np.abs(x)/5.5,0,1); n1=noise(14,201,4)[:H,:W]; n2_=noise(60,202,3)[:H,:W]; sub=np.clip((np.abs((((v*52+np.abs(x)/22)%1)-.5)*2)-.72)/.28,0,1)
    c=mix(hx('4f8a4a')[None,None],hx('c9cf45'),np.clip(v*1.05+.25*n1,0,1)); c=mix(c,hx('f1ee86')[None,None],np.clip(ve*.8+mid*.9+sub*.22,0,1)*.75); c=mix(c,hx('2f6e55')[None,None],ss(.75,1.,q)*.55); c=mix(c,hx('d9864a')[None,None],ss(.35,.9,n1)*ss(.6,1.,q)*.7); K.c=c*(1+.10*n2_)[...,None]; K.a=on.astype(F); K.h=.35+.25*(1-q**2)*0-.22*ve-.20*mid+.10*np.cos(vein*pi_)*-1*.5+.03*n2_-.06*sub; K.t=np.where(on,.9-.5*np.maximum(ve,mid),0); K.e=.12*np.maximum(ve*.8,mid)*on; return K
def neon():
    K=Card(); r=np.random.default_rng(9); m=curve((W/2,2),0,H*.94,.10,14); m[:,0]=W/2+(m[:,0]-W/2)*.4; at=lambda t:np.array([np.interp(t,np.linspace(0,1,14),m[:,j]) for j in(0,1)])
    for i in range(34):
        t=.12+.84*(i//2)/17; s_=1 if i%2 else -1; L=104*np.sin(np.clip(t,0,1)*pi_)**.5*(1.08-.4*t); C=curve(at(t),s_*(1.12-.35*t),L,-s_*.5,7); w=np.array([3,9,13.5,15,13,8,2.])*(1.05-.35*t); K.stroke(C,w,'0f6a8c','37d6ea',.2+.1*(i%2),.35,.10,.55,.8); K.stroke(C,np.linspace(2.6,1.2,7),'9ffcff','eaffff',.7,.75,.8,1.,.5)
        for k in range(2,6): K.stroke([C[k]+[J(4),J(4)],C[k]+[J(4),J(4)]],[2.2,2.2],'d8ffff','ffffff',.8,.8,1.,1.,.5)
    K.stroke(m,np.linspace(7,2,14),'0b3f55','6af0ff',.6,.7,.1,.7,.3); return K
def fern():
    K=Card(); r=np.random.default_rng(12); m=curve((W/2,2),0,H*.96,-.06,14); m[:,0]=W/2+(m[:,0]-W/2)*.5; at=lambda t:np.array([np.interp(t,np.linspace(0,1,14),m[:,j]) for j in(0,1)])
    for i in range(52):
        t=.10+.87*(i//2)/26; s_=1 if i%2 else -1; L=116*np.sin(np.clip(t*.98+.02,0,1)*pi_)**.7*(1.15-.5*t); a=s_*(1.25-.4*t); C=curve(at(t),a,L,-s_*.35,8); q=r.uniform(-.03,.03); K.stroke(C,np.linspace(2.6,1.,8),hx('0f3a38')+q,hx('5fb8a4')+q,.45,.5,0,.05,.4)
        for k in range(1,8):
            for z in(-1,1): K.stroke(curve(C[k-1],a+z*.95,L*.24*(1.1-k/9),-z*.4,4),np.array([3.4,5.,3.6,.8])*(1.15-k/11),hx('134846')+q,hx('3f9684')+q,.2,.3,0,0,.8)
    K.stroke(m,np.linspace(6,1.6,14),'0b2b2a','4aa393',.6,.6,0,0,.3); return K
def blue():
    K=Card(); v=(H-yy)/H; x=xx-W/2; hw=74*np.clip(np.sin(np.clip(v*.94+.05,0,1)**1.15*pi_),0,1)**.7+2; q=np.abs(x)/hw; on=(q<1)&(v<.985); n1=noise(9,205,4)[:H,:W]; n2_=noise(50,206,3)[:H,:W]; d1,d2,ci=cells(1500,207); b=ss(.40,.12,d1[:H,:W])*(ci[:H,:W]>.45); c=mix(hx('1d4fa6')[None,None],hx('7fd6f6'),np.clip(v*.8+.25*(1-q**2)+.2*n1,0,1)); c=mix(c,hx('e2fbff')[None,None],b*.8); c=mix(c,hx('c3b6ff')[None,None],ss(.7,1.,q)*.5); K.c=c; K.a=on.astype(F); K.h=.3+.28*np.sqrt(np.clip(1-q*q,0,1))+.10*b+.02*n2_; K.e=on*(.10+.55*b*v+.25*ss(.8,1.,v)); K.t=on*.85; return K
def strips():
    K=Card(); v=(H-yy)/H; k=np.floor(xx/64).astype(int); f=(xx%64)/64; n1=noise(12,209,4)[:H,:W]; n2_=noise(70,210,3)[:H,:W]; pal=[('7c1a4c','ff9ccb'),('0f3432','3f8f80'),('1f63b8','c9f6ff'),('4b7d3a','dcdc66')]; c=np.zeros((H,W,3),F)
    for i,(a,b) in enumerate(pal): c=np.where((k==i)[...,None],mix(hx(a)[None,None],hx(b),np.clip(v+.16*n1,0,1)),c)
    K.c=c*(1+.10*n2_-.18*np.abs(np.sin(f*pi_*4))**4)[...,None]; K.a+=1; K.h=.3+.08*n1+.05*n2_-.10*np.abs(np.sin(f*pi_*4))**4; K.e=np.where(k==0,.30*ss(.7,1.,v),np.where(k==2,.20+.7*ss(.3,1.,v),0)); K.t+=.35; return K
C=[feather(1,False),feather(2,True),fan(),broad(),neon(),fern(),blue(),strips()]; c,al,h,em,tr=[np.concatenate([getattr(k,n) for k in C],1) for n in 'cahet']; i=edt(al<.45,return_distances=False,return_indices=True); c=c[i[0],i[1]]; h=np.where(al>.45,h,h[i[0],i[1]]*.8)
out('card_lyleaf',c,gf(h,.8),np.where(em>.1,.35,.62)+0*h,em,tr,5.,al,'nearest',.9,86)
L=Image.open(f'{R}/card_lyleaf_a.webp'); W_=Image.new('RGB',(2048,1024),(58,78,90)); W_.paste(L,(0,0),L.split()[3]); W_.resize((1536,768)).save('/tmp/claude-0/s/694743953794/scratchpad/w/leaf.jpg',quality=90)
