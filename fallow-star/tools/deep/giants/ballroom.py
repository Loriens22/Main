"""The Ballroom, fifteen units across (two hundred and twenty metres): a jellyfish that has swallowed a chandelier, or grown one. A dome of clear glass in panes, ribbed in gold; a ring of forty candles; drops of crystal that ring when it breathes; a parquet floor of flesh with a hole in the middle, through which one may come in; under it, tier on tier of skirts. It breathes in three-four time."""
from giantkit import *
b=Beast('ballroom'); b.bone('root',(0,0,0),(0,0,1.5)); NG=16
R0,HB=7.4,6.6
prof=lambda v:(R0*np.sin(np.clip(v,0,1)*pi*.5)**.82*(1-.05*np.clip((v-.85)/.15,0,1)),HB*np.cos(np.clip(v,0,1)*pi*.5)**1.05)
for g in range(NG): a=2*pi*(g+.5)/NG; C=[A(prof(q)[0]*math.cos(a),prof(q)[0]*math.sin(a),float(prof(q)[1])) for q in(.18,.45,.72,1.0)]; b.chain(f'rib{g}',C,'root')
def bellw(P):
    a=(np.arctan2(P[:,1],P[:,0])/(2*pi)*NG-.5)%NG; i=np.floor(a).astype(int); f=a-i; f=f*f*(3-2*f); z=np.clip(P[:,2]/HB,0,1); v=np.arccos(z**(1/1.05))/(pi/2); q=np.clip((v-.18)/.82,0,.999)*3; top=ss(.10,.34,v); o={'root':1-top}
    for g in range(NG):
        c=(i==g)*(1-f)+(((i+1)%NG)==g)*f
        for m in range(3): o[f'rib{g}_{m:02d}']=c*top*np.clip(1-np.abs(np.clip(q-.5,0,2)-m),0,1)
    return o
def rimw(P): 
    a=(np.arctan2(P[:,1],P[:,0])/(2*pi)*NG-.5)%NG; i=np.floor(a).astype(int); f=a-i; return {f'rib{g}_02':(i==g)*(1-f)+(((i+1)%NG)==g)*f for g in range(NG)}
cols=193; an=np.linspace(0,2*pi,cols)[None]; v=np.linspace(.015,1,54)[:,None]; r,z=prof(v); lob=1+.018*np.abs(np.cos(an*NG/2))*ss(.1,.8,v); scal=.42*np.abs(np.sin(an*NG/2))**1.5*ss(.88,1,v); b.sheet('glass',np.stack([r*lob*np.cos(an),r*lob*np.sin(an),z-scal+0*an],-1),.10,bellw,1.,np.stack(np.broadcast_arrays(an/(2*pi),v),-1))
for g in range(NG): # gilt ribs, with a bead where each pane meets the next
    a=2*pi*g/NG; q=np.linspace(.05,1,30); r,z=prof(q); P=np.stack([r*1.018*math.cos(a),r*1.018*math.sin(a),z+.02],-1) if 0 else np.stack([r*1.012*math.cos(a),r*1.012*math.sin(a),z+.02],-1); b.tube('gold',P,.085*(1+.35*np.abs(np.sin(q*22))),7,bellw,.7)
    for m,qq in enumerate((.32,.62,.985)): r_,z_=prof(qq); b.ball('gold',(r_*1.02*math.cos(a),r_*1.02*math.sin(a),z_+.02),.17+.05*m,12,8,bellw,.8)
for qq in(.32,.62,.985): r_,z_=prof(qq); e=np.linspace(0,2*pi,129); b.tube('gold',np.stack([r_*(1.012+.018*np.abs(np.cos(e*NG/2))*float(ss(.1,.8,np.array(qq))))*np.cos(e),r_*(1.012+.018*np.abs(np.cos(e*NG/2))*float(ss(.1,.8,np.array(qq))))*np.sin(e),0*e+z_-(.42*np.abs(np.sin(e*NG/2))**1.5*.9 if qq>.9 else 0)],-1),.085,6,bellw,.5)
b.tube('gold',np.stack([A(0,0,q) for q in(HB-.2,HB+.2,HB+.5,HB+.75,HB+1.0,HB+1.3,HB+1.7)]),np.array([.7,.62,.30,.42,.26,.12,.03]),20,'root',1.); 
# the chandelier: a stem, three tiers of arms, candles
b.chain('stem',[(0,0,HB-.2),(0,0,4.6),(0,0,3.0)],'root'); b.tube('gold',np.stack([A(0,0,q) for q in np.linspace(HB-.2,2.7,30)]),.11*(1+.8*np.abs(np.sin(np.linspace(0,13,30)))**6+.3*np.sin(np.linspace(0,40,30))**2),14,b.along('stem'),.9); b.ball('crystal',(0,0,2.45),.42,22,14,'stem_01',1.2)
def drops(p,w,L,s=1.):
    for k in range(L): c=A(*p)-A(0,0,(.16+.20*k)*s); b.ball('crystal',c,(.055+.02*(k==L-1))*s,8,6,w,.7,sq=(1,1,1.35))
fl=[]
for tier,(rr,zz,n,ph) in enumerate(((3.6,3.5,16,0),(2.6,4.35,12,.2),(1.6,5.05,8,.1))):
    e=np.linspace(0,2*pi,97); nm=f'tier{tier}'; b.bone(nm,(0,0,zz),(0,0,zz+.5),'stem_00' if tier else 'stem_01'); b.tube('gold',np.stack([rr*np.cos(e),rr*np.sin(e),0*e+zz-.25],-1),.055,7,nm,.6)
    for i in range(n):
        a=2*pi*i/n+ph; d=A(math.cos(a),math.sin(a),0); K=[d*.10+A(0,0,zz-.55),d*rr*.35+A(0,0,zz-.95),d*rr*.75+A(0,0,zz-.62),d*rr+A(0,0,zz-.20)]; b.tube('gold',path(K,18),.052*(1+.3*np.sin(np.linspace(0,12,18))),7,nm,.7); p=d*rr+A(0,0,zz-.18); b.lathe_=None
        b.tube('gold',np.stack([p,p+A(0,0,.05),p+A(0,0,.10),p+A(0,0,.13)]),np.array([.05,.20,.24,.20]),14,nm,.8); b.tube('wax',np.stack([p+A(0,0,.12+.62*q) for q in(0,.3,.6,.9,1.)]),np.array([.105,.10,.098,.10,.085]),12,nm,.9); t=np.linspace(0,1,9); b.tube('flame',np.stack([p+A(.02*np.sin(q*4),0,.78+.46*q) for q in t]),.085*np.sin(np.clip(t*.92+.08,0,1)*pi)**.8*(1-.45*t)+.004,9,nm,1.,st0=0,st1=1); drops(p-A(0,0,.05),nm,3 if tier==0 else 2,1.15)
        if i%2==0: q2=d*rr; c2=A(math.cos(a+2*pi/n),math.sin(a+2*pi/n),0)*rr; mid=(q2+c2)/2; [b.ball('crystal',(q2*(1-k)+c2*k)+A(0,0,zz-.35-.42*math.sin(k*pi)),.06,8,6,nm,.7) for k in np.linspace(.06,.94,9)]
# the floor: parquet, and a well in the middle with a balustrade
e=np.linspace(0,2*pi,161)[None]; q=np.linspace(0,1,30)[:,None]; FR=2.3+4.55*q; FZ=.10-.16*q+.22*np.exp(-(q/.05)**2)+.05*np.sin(e*8)*q; b.sheet('floor',np.stack([FR*np.cos(e),FR*np.sin(e),FZ*np.ones_like(e)],-1),.16,lambda P:{k:c*ss(4.5,6.6,np.hypot(P[:,0],P[:,1])) for k,c in rimw(P).items()}|{'root':1-ss(4.5,6.6,np.hypot(P[:,0],P[:,1]))},1.,np.stack(np.broadcast_arrays(e/(2*pi),q),-1))
for i in range(40): a=2*pi*i/40; b.tube('gold',np.stack([A(2.42*math.cos(a),2.42*math.sin(a),.30+.62*k) for k in(0,.2,.45,.7,1.)]),np.array([.05,.075,.04,.07,.05]),7,'root',.6)
e1=np.linspace(0,2*pi,97); b.tube('gold',np.stack([2.42*np.cos(e1),2.42*np.sin(e1),0*e1+.95],-1),.075,8,'root',.6)
# skirts: four tiers of gauze that hang from the rim and from the well
for k,(r0,r1,z0,z1,pl,ds) in enumerate(((7.25,8.6,-.05,-3.2,32,.10),(5.2,5.9,-.05,-5.4,26,.13),(3.4,3.9,-.05,-7.8,20,.15),(2.35,1.7,.0,-10.4,14,.18))):
    if k==0:
        A_=np.linspace(0,2*pi,193)[None]; vv=np.linspace(0,1,24)[:,None]; rr=r0+(r1-r0)*vv; rr=rr*(1+ds*np.cos(pl*A_)*ss(0,.5,vv)*.5); zz=z0+(z1-z0)*vv*(1-.14*np.abs(np.sin(A_*NG/2)))+.12*np.sin(A_*pl*.5)*vv**3; 
        for g in range(NG): a=2*pi*(g+.5)/NG; b.chain(f'sa{g}',[A((r0+(r1-r0)*m/4)*math.cos(a),(r0+(r1-r0)*m/4)*math.sin(a),z0+(z1-z0)*m/4) for m in range(5)],f'rib{g}_02')
        def sw(P):
            a=(np.arctan2(P[:,1],P[:,0])/(2*pi)*NG-.5)%NG; i=np.floor(a).astype(int); f=a-i; q=np.clip((z0-P[:,2])/(z0-z1),0,.999)*4; o={}
            for g in range(NG):
                c=(i==g)*(1-f)+(((i+1)%NG)==g)*f
                for m in range(4): o[f'sa{g}_{m:02d}']=c*np.clip(1-np.abs(np.clip(q-.5,0,3)-m),0,1)
            return o
        b.sheet('gauze',np.stack([rr*np.cos(A_),rr*np.sin(A_),zz+0*A_],-1),.03,sw,.8,np.stack(np.broadcast_arrays(A_/(2*pi),vv),-1))
    else: drape(b,'gauze',f's{k}_','root',z0,z1,r0,r1,8,5,pl,ds,k*1.7,.03,34,193,fall=1.2,hem=.22,dens=.8)
# strings of beads and stinging cords, from the rim
rg=np.random.default_rng(8)
for i in range(32):
    g=i//2; a=2*pi*(i+.5)/32; d=A(math.cos(a),math.sin(a),0); L=rg.uniform(8,13.5); p=d*7.15+A(0,0,-.35); C=[p,p+d*.5-A(0,0,L*.3),p+d*.4-A(0,0,L*.65),p+d*.1-A(0,0,L)]; nm=f'cord{i}'; b.chain(nm,path(C,6),f'rib{g}_02'); w=b.along(nm); Q=path(C,40); t=np.linspace(0,1,40); b.tube('cord',Q,.045*(1-.5*t)*(1+.5*np.abs(np.sin(t*70))),5,w,.5); [b.ball('crystal' if i%2 else 'spark',Q[k],.075 if i%2 else .06,8,6,w,.6) for k in range(4,40,7 if i%2 else 5)]
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.35,3); med=fbm(P,1.3,5); fine=fbm(P,8,7,4); em=np.zeros(len(P),F); n=len(P); h=.002*fine; ro=np.full(n,.12,F); tr=np.zeros(n,F); c=np.broadcast_to(hx('b8dce6'),(n,3)).copy(); u=(s*NG)%1; e=np.minimum(u,1-u)
    pan=np.minimum(e*2,np.minimum(np.abs(t-.32),np.abs(t-.62))*6); pu,pv=(u-.5)*2.6,((t-.62)/.34-.48)*2.3; ov=np.hypot(pu,pv*.86); an_=np.arctan2(pv,pu); fl_=np.maximum.reduce([ss(.035,.0,np.abs(ov-.98)),ss(.03,.0,np.abs(ov-.86)),ss(.045,.0,np.abs(ov-.46-.12*np.cos(an_*8))),ss(.04,.0,np.abs(ov-.22-.05*np.cos(an_*5))),ss(.10,.05,ov)])*(t>.63)*(t<.975); c=mix(c,np.broadcast_to(hx('f0dcc0'),c.shape),ss(.6,1.,t)*.5+.2*big); c=lay(c,'fff4e0',fl_*.8); h=h+.02*fl_; q=T.is_('glass'); tr=np.where(q,np.where(fl_>.4,.78,.97),tr); em=np.where(q,fl_*.045+.02*ss(.8,1.,t),em)
    q=T.is_('gold'); gc=mix(np.broadcast_to(hx('b8842c'),c.shape),hx('f6dc8a'),np.clip(.5+.8*med+.4*fine,0,1)); gc=lay(gc,'5a3a14',ss(.1,-.5,med)*.6); c[q]=gc[q]; ro=np.where(q,.24,ro); em=np.where(q,.025,em); q=T.is_('crystal'); c[q]=mix(np.broadcast_to(hx('dff2ff'),c.shape),hx('ffe8c8'),np.clip(.5+med*2,0,1))[q]; tr=np.where(q,.70,tr); em=np.where(q,.16*ss(.3,.9,np.abs(np.sin(s*9+t*12.6))),em); ro=np.where(q,.05,ro); q=T.is_('wax'); c[q]=mix(np.broadcast_to(hx('f2e6c4'),c.shape),hx('ffd68a'),ss(.4,1.,s))[q]; em=np.where(q,.10*ss(.3,1.,s),em); ro=np.where(q,.4,ro)
    q=T.is_('flame'); c[q]=mix(np.broadcast_to(hx('ff9a34'),c.shape),hx('fff0b8'),ss(.0,.5,s)*ss(1.05,.6,s))[q]; em=np.where(q,1.,em)
    q=T.is_('floor'); X_,Y_=P[:,0]*1.9,P[:,1]*1.9; hb=np.floor(X_)+np.floor(Y_); d1=np.where(hb%2<1,X_*3,Y_*3); pc=mix(np.broadcast_to(hx('6a2f1e'),c.shape),hx('d09a62'),np.clip(.5+.5*np.sin(np.floor(d1)*7.7+hb*3.1)+.3*fine,0,1)); pc=lay(pc,'2a120c',(np.abs((d1%1)-.5)>.45)*.8); rad=np.hypot(P[:,0],P[:,1]); th=np.arctan2(P[:,1],P[:,0]); star=ss(.08,.02,np.abs(rad-3.6-.55*np.cos(th*16)))+ss(.06,.02,np.abs(rad-6.2)); pc=lay(pc,'f4deb0',np.clip(star,0,1)*.9); c[q]=pc[q]; tr=np.where(q,.25,tr); ro=np.where(q,.14,ro); h=np.where(q,.004*(np.abs((d1%1)-.5)>.45)*-1,h)
    q=T.is_('gauze'); th=s*2*pi; gc=mix(np.broadcast_to(hx('f0b8c4'),c.shape),hx('fff2e6'),np.clip(.4+.6*np.sin(th*8+t*3)+.4*med,0,1)); gc=lay(gc,'c86a8a',ss(.7,1.,t)*.6); dot=((s*150)%1-.5)**2+(((t*18)+.5*np.floor(s*150))%1-.5)**2; lace=ss(.86,.88,t)*(np.sin(s*2*pi*96)*np.sin(t*90)>.1); gc=lay(gc,'fff8ee',ss(.07,.03,dot)*.7+lace*.7); c[q]=gc[q]; tr=np.where(q,np.where((dot<.05)|(lace>0),.74,.93),tr); ro=np.where(q,.5,ro); em=np.where(q,.035*ss(.05,.03,dot)+.05*ss(.97,1.,t),em)
    q=T.is_('cord'); c[q]=mix(np.broadcast_to(hx('e8a8c0'),c.shape),hx('fff0d8'),.5+.5*np.sin(s*220))[q]; tr=np.where(q,.5,tr); em=np.where(q,.10*(np.sin(s*220)>.6),em); q=T.is_('spark'); c[q]=hx('ffc87a'); em=np.where(q,.9,em); return c,h,ro,em,tr
run(b,paint,[((17,21,3),(0,0,-1.5),32),((5.4,3.9,1.6),(-1.5,-.6,3.3),24),((9,-13,-9),(0,0,-1.),36),((0,2.5,17),(0,0,2),34)],ao=0,light=dict(sky=(.10,.09,.12),sky_e=1.5))
