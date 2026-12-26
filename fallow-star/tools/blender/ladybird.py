"""LADYBIRD, the landing pod (four of them, numbers 01-04), pictures 27 and 28. x along the cylinder, +y front, z up, origin on the axis.
python ladybird.py [ao] [bake] [shot v0 v1 ..]"""
from math import *; from field import *; from solform import rrect,circ,cyls,patch,rim,line,strip,word,dense
reset(); rn=random.Random(27)
RH,XO,XW,XE=1.38,2.10,3.04,3.44   # hull radius; end of the orange at the top, of the white, of the dome
WD=1.385; YL=1.72; RL=1.50; RG=1.40       # white shell; front lip: place, outer radius, opening
Z0=-1.10; ZL=-1.14; ZT=-1.95; GRD=-3.62   # cabin floor, ledge, underside of the tray, ground
OR='satin#d9481d'; WT='satin#f0f2f4'; TG='cabin#3b4046'; LG='satin#bcc2c8'; CHR='PLAIN_e2e8ec_.09_1'; ALU='PLAIN_c4cacf_.26_1'; BLK='PLAIN_0b0c0e_.45_0'; HOLE='PLAIN_050607_.85_0'; GRF='PLAIN_33363b_.38_0'; GOLD='PLAIN_b4792a_.30_1'; SEAM='PLAIN_3a120a_.6_0'; SEAMW='PLAIN_5b6066_.6_0'; RED='PLAIN_a3180f_.38_0'; DRD='PLAIN_6e130d_.40_0'
ARC='EMIT_f4f8ff_5'; WARM='EMIT_ffd9a0_6'
EX=[]; MVX=[]
def P_(n,**k): p=Part(n,**k); EX.append(p); return p
# ================================================================ the fields
def orange(x,y,z):
    c=L2(y,z)-RH; r=L2(x,z); rf=RL+.17*np.clip((1.62-y)/1.15,0,1)**1.4
    boss=smax(smax(r-rf,y-YL,.045),-y-.1,.3); b=smin(c,boss,.26)
    hood=smax(rbox(x,y+.12,z-1.12,1.46,.98,.50,.20),L2(x*.22,y*.45,z+.55)-2.24,.08); b=smin(b,hood,.10)
    ax,ay=np.abs(x),np.abs(y); h=cone(ax,ay,z,(1.62,.86,1.50),(1.72,.98,.25),.205,.40); b=smin(b,smax(h,z-1.50,.03),.16)
    back=smax(L2(x,z-.10)-.98,-y-1.60,.05); back=smax(back,y-.1,.3); b=smin(b,back,.22)
    top=smax(b,ZL-z,.02); chin=smax(smax(r-RL,y-YL,.045),1.0-y,.05); return np.maximum(np.minimum(top,chin),ax-2.42)
def xb(z): t=np.clip((.9-z)/2.02,0,1); return XO+.17*t*t*(3-2*t)            # where the colours meet: the orange widens to the ground
def opening(x,y,z): return np.maximum(L2(x,z)-RG,1.18-y)          # the front window's hole
def backhole(x,y,z): return np.maximum(L2(x,z-.10)-.74,y+1.30)
def tray(x,y,z):
    b=rbox(x,y-.02,z-(ZL+ZT)/2,2.05,1.37,(ZL-ZT)/2,.07); r=L2(x,z); ch=smax(smax(r-2.02,np.abs(y-.90)-.70,.05),z-ZL,.02); b=smin(b,ch,.10); ax,ay=np.abs(x),np.abs(y)
    slot=rbox(ax-1.66,y-.65,z+1.50,.36,.90,.115,.02); well=np.maximum(L2(ax-.90,ay-.66)-.37,z+1.66); return np.maximum(np.maximum(b,-slot),-well)
def rwhite(x): t=np.clip((np.abs(x)-2.62)/(XW-2.62),0,1); return WD-.105*t**2.2
def white(x,y,z): return L2(y,z)-rwhite(x)
def dome(r,R=1.20,h=.20): return h*(1-(np.minimum(r,R)/R)**2)
# ================================================================ a window like a wheel
def smx(a,b,k): h=max(k-abs(a-b),0)/k; return max(a,b)+h*h*k*.25
def wheel(p,S,R,rh,r1,r2,ha,g,mo,me,mi,th=.07,n0=0.,N=8,k=.10,gas=BLK,gl=None,seg=44,hg=None):
    """S(a,b,h) places a point of the disc; rh..R the frame, r1..r2 the openings, ha their half angle, g the bar that stays beside them"""
    w=pi/N; sh,ch=sin(ha),cos(ha); c=(r1+r2)*.52
    def d2(a,b): r=hypot(a,b); s=lambda q:-(a*sh-q*b*ch)+g; return smx(smx(s(1),s(-1),k),smx(r1-r,r-r2,k),k)
    def hit(f,q,hi):
        lo=0.
        for _ in range(26):
            m=(lo+hi)/2
            if f(c+m*cos(q),m*sin(q))<0: lo=m
            else: hi=m
        return lo
    def sec(a,b): r=hypot(a,b); t=abs(math.atan2(b,a)); return max(rh-r,r-R,r*sin(t-w))
    A=[2*pi*i/seg for i in range(seg)]; cor=[math.atan2(s*q*sin(w),q*cos(w)-c)%(2*pi) for q in(rh,R) for s in(-1,1)]; A=sorted([a for a in A if min(abs(a-b) for b in cor)>.03]+cor); H=[(hit(d2,q,1.5),hit(sec,q,2.5),q) for q in A]; n=len(H)
    for i in range(N):
        ph=n0+i*2*w; X=lambda a,b,h:S(a*cos(ph)-b*sin(ph),a*sin(ph)+b*cos(ph),h); e=.012
        rows=[(1.,0,0.),(.66,0,0.),(.33,0,0.),(0.,e,0.),(0.,.0035,-.0035),(0.,0,-e),(0.,0,-th+e),(0.,.0035,-th+.0035),(0.,e,-th),(.5,0,-th),(1.,0,-th)]
        def f(u,v): j=int(round(u*n))%n; a,b,q=H[j]; t,o,h=rows[int(round(v*(len(rows)-1)))]; a=min(a+o,b); l=a+(b-a)*t; return X(c+l*cos(q),l*sin(q),h)
        p.grid(f,n,len(rows)-1,mo,closed_u=True,mfn=lambda u,v:mo if v*(len(rows)-1)<4 else me if v*(len(rows)-1)<7 else mi)
        gas and p.tube([X(c+(a-.006)*cos(q),(a-.006)*sin(q),-th*.5) for a,b,q in H],.011,gas,6,closed=True)
    if gl:
        m=lambda u,v:S(u*(R-.03)*cos(2*pi*v),u*(R-.03)*sin(2*pi*v),-th*.55); gl.grid(m,7,48,'GLASS_dark_pod')
def ring(p,S,prof,m,n=96,a0=0.,a1=2*pi):
    """body of revolution about the middle of S; prof = (r,h)"""
    cl=abs(a1-a0-2*pi)<1e-6; p.grid(lambda u,v:(lambda q:S(q[0]*cos(a0+(a1-a0)*u),q[0]*sin(a0+(a1-a0)*u),q[1]))(prof[int(round(v*(len(prof)-1)))]),n,len(prof)-1,m,closed_u=cl)
def rounded(p,q,r=.012): # helper: profile of a bar p (r0,r1,h0,h1) with round corners, closed
    r0,r1,h0,h1=p; O=[]
    for cx,cy,a in((r1-r,h1-r,0),(r0+r,h1-r,pi/2),(r0+r,h0+r,pi),(r1-r,h0+r,1.5*pi)): O+=[(cx+r*cos(a+pi/2*i/q),cy+r*sin(a+pi/2*i/q)) for i in range(q+1)]
    return O+[O[0]]
# ================================================================ orange body and grey tray
Vo,Fo=mesh(orange,(-2.5,-1.8,-1.7),(2.5,1.9,1.95),.050,.50); Vo,Fo,_=cut(Vo,Fo,opening); Vo,Fo,_=cut(Vo,Fo,backhole); Vo,Fo,_=cut(Vo,Fo,lambda x,y,z:xb(z)-.002-np.abs(x)); print('line orange',len(Fo),flush=True)
lay('X_hull',[(Vo,Fo,OR)],orange)
Vt,Ft=mesh(tray,(-2.35,-1.5,-2.15),(2.35,1.75,-1.05),.045,.42); inner=lambda x,y,z:np.minimum(np.maximum(np.abs(np.abs(x)-1.66)-.35,np.abs(z+1.50)-.105),np.maximum(L2(np.abs(x)-.90,np.abs(y)-.66)-.36,z+1.68)); Vt,Fa,Fb=cut(Vt,Ft,lambda x,y,z:inner(x,y,z)); print('line tray',len(Ft),flush=True)
lay('X_tray',[(Vt,Fa,TG),(Vt,Fb,'PLAIN_16181b_.6_0')],tray)
# ================================================================ white ends
PH=(2.58,rad(37),.36)                                              # porthole: x, angle over the horizon, radius
DX0,DX1,DZ0,DZ1,DR=-3.05,-2.19,-1.12,.90,.13                        # door outline in x and z, corner radius
def slant(z): t=np.clip((.9-z)/2.02,0,1); return -DX1+.15*t*t*(3-2*t)       # the door's inner edge follows the colour border
def wx(x,z): return DX0+(x-DX0)/(DX1-DX0)*(-slant(z)-DX0)
def port_(x,y,z): a=np.arctan2(z,y)-PH[1]; return np.maximum(L2(x-PH[0],a*WD)-PH[2],-y)
def door_(x,y,z): u=DX0+(x-DX0)*(DX1-DX0)/(-slant(z)-DX0); return np.maximum(rrect2(u-(DX0+DX1)/2,z-(DZ0+DZ1)/2,(DX1-DX0)/2,(DZ1-DZ0)/2,DR),-y)
def shell_(sd,nx=20,na=132):
    X=np.concatenate([np.linspace(XO-.02,2.62,8),np.linspace(2.62,XW,nx-7)[1:]]); a=np.linspace(0,2*pi,na,endpoint=False); P=np.array([(sd*x,rwhite(x)*cos(q),rwhite(x)*sin(q)) for x in X for q in a]); n=len(a); F=[]
    for i in range(len(X)-1):
        for j in range(n): k=(j+1)%n; q=[i*n+j,i*n+k,(i+1)*n+k,(i+1)*n+j]; q=q[::-1] if sd>0 else q; F+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]
    F=np.array(F); c=P[F]; nn=np.cross(c[:,1]-c[:,0],c[:,2]-c[:,0]); out=c.mean(1)*np.array([0,1,1]); w=(nn*out).sum(1)<0; F[w]=F[w][:,::-1]; return P,F
ok_=lambda x,y,z:np.abs(x)-xb(z); Pl,Fl=shell_(1); Pl,Fl,_=cut(Pl,Fl,ok_); Pl,Fl,_=cut(Pl,Fl,port_); Pr,Fr=shell_(-1); Pr,Fr,_=cut(Pr,Fr,ok_); Pr,Fr,Fd=cut(Pr,Fr,door_)
lay('X_ends',[(Pl,Fl,WT),(Pr,Fr,WT)],white)
W=P_('X_trim')
SE=lambda sd:(lambda a,b,h:(sd*(XE-.20+float(dome(hypot(a,b)))+h),a*sd,b))   # end wheel: a runs so that the outside is seen the right way round
for sd in(-1,1):
    S=lambda a,b,h,sd=sd:(sd*(XW+h),a*sd,b)
    ring(W,S,[(1.281,-.03),(1.281,.0),(1.268,.006),(1.262,.012)],BLK)
    ring(W,S,[(1.262,.012),(1.300,.016),(1.312,.028),(1.312,.075),(1.306,.084)],GRF); ring(W,S,[(1.306,.084),(1.312,.092),(1.306,.150),(1.288,.186),(1.262,.200),(1.236,.196),(1.226,.180),(1.226,.140)],CHR)
    ring(W,S,[(1.226,.150),(1.198,.150)],BLK); wheel(W,SE(sd),1.20,.375,.50,1.105,rad(22.5),.082,WT,BLK,'satin#dadcd9',.07,n0=rad(22.5),k=.16,gl=(GE:=P_('GLASS_e'+'mp'[sd>0])))
    ring(W,SE(sd),[(.300,-.05),(.300,.008),(.312,.018),(.350,.018),(.372,.004),(.380,-.004)],'PLAIN_8f979e_.24_1',64); ring(W,SE(sd),[(.300,-.05),(.296,-.02),(.288,-.03)],BLK,48)
# front window: frame of graphite in a polished ring
SF=lambda a,b,h:(a,YL-.10+float(dome(hypot(a,b),1.36,.10))+h,b)    # looked at from the front a runs to the left
SFb=lambda a,b,h:(-a,YL-.10+float(dome(hypot(a,b),1.36,.10))+h,b)
wheel(W,SFb,1.362,.41,.565,1.215,rad(18.2),.030,GRF,BLK,'satin#4a5057',.07,n0=rad(90),k=.16,gl=(GF:=P_('GLASS_f')))
ring(W,SFb,[(.392,-.05),(.392,.004),(.402,.010),(.416,.010),(.424,.002)],RED,72); ring(W,SFb,[(.394,-.05),(.388,-.022),(.380,-.034)],BLK,60)
R_=lambda a,b,h:(-a,YL+h,b)
ring(W,R_,[(1.352,-.12),(1.352,-.045),(1.360,-.030),(1.372,-.026)],BLK,112); ring(W,R_,[(1.372,-.028),(1.380,.012),(1.400,.034),(1.430,.036),(1.452,.022),(1.462,.0),(1.462,-.03)],CHR,128)
ring(W,R_,[(1.462,-.004),(1.476,-.004),(1.480,-.02)],BLK,112)
ring(W,SFb,[(1.268,.006),(1.268,.012),(1.324,.012),(1.324,.006)],ARC,60,rad(222),rad(318)); [W.box(SFb(1.296*cos(rad(q)),1.296*sin(rad(q)),.008),(.10,.014,.018),BLK,.004,1,rot=(0,rad(q)-pi/2,0)) for q in(221,319)]
# chin: light band under the window that runs on as the edge of the ledge
q0=math.asin(-ZL/1.62); RC=lambda a,b,h:(-a,YL+h,min(b,ZL+.004)); ring(W,RC,[(1.505,-.10),(1.505,-.052),(1.512,-.046),(1.700,-.095),(1.716,-.104),(1.720,-.12),(1.720,-.20)],LG,96,pi+q0-.12,2*pi-q0+.12)
W.poly([(-.055,-.05),(.055,-.05),(0,.05)],DRD,.012,'y',.002) if False else None
W.grid(lambda u,v:(-(.052*(1-v))*(2*u-1),YL-.058-.049*(.45+.36*v)+.006,-1.66+.092*v),2,2,DRD)
for sd in(-1,1): W.box((sd*(1.24+3.02)/2,1.385,ZL-.012),(1.80,.05,.034),LG,.012,3)
# ledge in front of the hull, on it one gets in; a plate that slides out under it
LD=P_('X_ledge'); LD.box((0,1.10,ZL-.012),(6.02,.58,.030),'darkmetal',.006,1)
for sd in(-1,1):
    LD.box((sd*2.16,1.10,ZL+.006),(1.66,.54,.010),'tread#aab0b5' if os.path.exists(TEX+'/tread_a.webp') else 'grate',.002,1); [LD.box((sd*x,1.06,ZL-.060),(.05,.54,.066),TG,.01,1) for x in(2.20,2.90)]
    LD.box((sd*3.015,1.10,ZL-.012),(.03,.58,.05),LG,.01,2)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lady_ext.py')).read())
if arg('in') or arg('bake') or arg('export'): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lady_int.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lady_end.py')).read())
