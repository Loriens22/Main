"""Skins of Lyravia's giants. bark, stalk, cap: tiles, u round the stem, v up it (NAME_a colour, NAME_n normal xy + own light, NAME_o hollow light, roughness, let-through).
lace: a sheet of four cards side by side, each hanging from its upper edge: crown plate, crown fringe, weeping veil, cap fringe (alpha in _a)."""
import sys,os; sys.argv,A_=[sys.argv[0],'none'],sys.argv[1:]
import numpy as np
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lyraground.py')).read().split("w=sys.argv[1:]")[0])
from scipy.ndimage import distance_transform_edt as edt
def out(name,c,h,ro,em=None,tr=None,k=9.,al=None,wrap='wrap',aoK=1.,q=86):
    H,W=h.shape; em=np.zeros_like(h) if em is None else em; tr=np.zeros_like(h) if tr is None else tr; gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; l=1/np.sqrt(gx*gx+gy*gy+1); n=np.stack([-gx*l*.5+.5,-gy*l*.5+.5,np.clip(em,0,1)],-1); ao=np.clip(1-aoK*(np.clip(gf(h,5,mode=wrap)-h,0,1)*2.2+np.clip(gf(h,20,mode=wrap)-h,0,1)*1.6),.15,1); a=np.clip(c,0,1)
    if al is not None: a=np.concatenate([a,al[...,None]],-1)
    for s,I in(('a',a),('n',n),('o',np.stack([ao,np.clip(ro,0,1),np.clip(tr,0,1)],-1))):
        im=Image.fromarray((np.clip(I,0,1)*255+.5).astype(np.uint8)); im.save(f'{R}/{name}_{s}.webp',quality=q,method=6,exact=s=='a' and al is not None); im.resize((W//2,H//2),Image.LANCZOS).save(f'{R}/lo/{name}_{s}.webp',quality=84,method=6,exact=s=='a' and al is not None)
    print(name,'ok',[round(os.path.getsize(f'{R}/{name}_{s}.webp')/1e6,2) for s in 'ano'],flush=True)
def ropes(n,seed,sway,tw=0.):
    """strands running up the stem, wandering and dividing: distance to the nearest gap, and which strand"""
    w=noise(2,seed,4,.5,3.)*sway; x=(X+w*.05+tw*Y)*n; i=np.floor(x)%n; r=np.random.default_rng(seed); wd=r.uniform(.25,.5,n)[i.astype(int)]; t=np.abs(x%1-.5)*2; return 1-t,r.uniform(size=n)[i.astype(int)]
def bark():
    big=noise(3,51,4); med=noise(8,52,5,.55,2.5); fine=noise(50,53,3,.5,4.); a,ia=ropes(7,54,1.5); b,ib=ropes(19,55,1.2); f=np.sqrt(np.clip(a,0,1)); g=np.sqrt(np.clip(b,0,1)); d1,d2,ci=cells(900,56,.4); sc=ss(.0,.14,d2-d1); h=.45*f+.24*g*(.6+.4*ia)+.10*med+.07*fine+.10*sc
    c=mix(hx('0c2324')[None,None],hx('1f4b49'),np.clip(.15+.7*g*f+.3*med+.3*(ib-.5),0,1)); c=mix(c,hx('356e68')[None,None],ss(.55,1.,f)*ss(.0,.6,med+.3*fine)*.55); c=mix(c,hx('071314')[None,None],(1-ss(.0,.22,a))*.75); c=mix(c,hx('0a1a1c')[None,None],(1-sc)*.45)
    li=ss(.50,.20,cells(420,57,.8)[0]+.22*noise(26,157,3))*ss(.05,.5,noise(4,58,4)); c=mix(c,hx('a9c9c0')[None,None],li*.62); h+=li*.05; e1,e2,ei=cells(520,59,.6); po=ss(.17,.07,e1)*(ei>.62)*ss(-.1,.3,noise(3,60,3)); h-=po*.12; c=mix(c,hx('5fe8d8')[None,None],po*.6)
    out('lybark',c*(1+.10*fine)[...,None],h,.82-.18*li+.05*fine-.3*po,po*.9,None,9.)
def stalk():
    big=noise(3,61,4); med=noise(8,62,5,.55,2.); fine=noise(60,63,3); a,ia=ropes(5,64,1.1); b,ib=ropes(16,65,.8); r=np.random.default_rng(66); y=(Y*13+.5*med+.35*big+.9*(ia-.5))%13; k=np.floor(y).astype(int)%13; t=y%1; led=ss(0,.12,t)*ss(1.,.82,t); tone=r.uniform(size=13)[k]; f=np.clip(a,0,1)**.5; g=np.clip(b,0,1)**.5; d1,d2,ci=cells(1300,67); cr=ss(0,.12,d2-d1); h=.42*f+.16*g+.22*led+.12*tone+.07*med+.05*fine+.05*cr
    c=mix(hx('3a1820')[None,None],hx('8a3f40'),np.clip(.1+.55*g*f+.3*tone+.3*med+.2*(ib-.5),0,1)); c=mix(c,hx('c0695a')[None,None],ss(.80,.98,t)*ss(-.3,.5,med)*.55); c=mix(c,hx('1c0a11')[None,None],np.clip((1-ss(0,.2,a))*.8+(1-led)*.45,0,1)); c=mix(c,hx('6a3a63')[None,None],ss(.1,.8,big)*.35)
    m=ss(.48,.18,cells(520,68)[0]+.22*noise(28,168,3))*ss(.1,.55,noise(4,69,4)); c=mix(c,hx('d98a92')[None,None],m*.55); h+=m*.04; e1,e2,ei=cells(260,70); po=ss(.12,.05,e1)*(ei>.70); c=mix(c,hx('ffc9a0')[None,None],po*.7); out('lystalk',c*(1+.12*fine+.08*(ci-.5))[...,None],h,.84+.06*fine-.1*m,po*.7,None,10.)
def cap():
    big=noise(3,71,4); med=noise(8,72,5); fine=noise(60,73,3); d1,d2,ci=cells(150,74); cr=ss(.02,.16,d2-d1); e1,e2,ei=cells(1500,75); c2=ss(.02,.18,e2-e1); h=.40*cr+.20*c2+.14*med+.06*fine+.10*ci; c=mix(hx('8c2c3a')[None,None],hx('d8606a'),np.clip(.4+.45*med+.4*(ci-.5)+.25*(ei-.5),0,1)); c=mix(c,hx('f6a9a4')[None,None],ss(.55,.95,cr*(1-d1*.6))*.35); c=mix(c,hx('4a1626')[None,None],(1-cr)*.7); c=mix(c,hx('6e2434')[None,None],(1-c2)*.35); w=ss(.46,.16,cells(340,76)[0]+.24*noise(24,176,3))*ss(.0,.4,noise(5,77,3)); c=mix(c,hx('ffe3da')[None,None],w*.75); h+=w*.10
    out('lycap',c*(1+.08*fine)[...,None],h,.55+.15*med*.5+.1*fine,None,None,8.)
def lace():
    """4096 wide would be waste: four cards of 512 x 1024"""
    global N,X,Y; N=1024; W,H=512,1024; r=np.random.default_rng(81); cols=[]; 
    def pts_edges(n,dens,seed,asp=.5):
        rr=np.random.default_rng(seed); p=[]; 
        while len(p)<n:
            q=rr.uniform(0,1,2); 
            if rr.uniform()<dens(q[0],q[1]): p.append((q[0]*asp,q[1]))
        p=np.array(p); K=cKDTree(p); y,x=np.mgrid[0:H,0:W]; xy=np.stack([(x.ravel()+.5)/W*asp,(y.ravel()+.5)/H],1); wob=gf(rr.normal(size=(H,W)),9); wob/=wob.std(); wo2=gf(rr.normal(size=(H,W)),9); wo2/=wo2.std(); xy+=np.stack([wob.ravel(),wo2.ravel()],1)*.0045; d,i=K.query(xy,k=3); return [(d[:,j]).reshape(H,W) for j in range(3)],rr.uniform(size=n)[i[:,0]].reshape(H,W)
    y,x=np.mgrid[0:H,0:W]; u=(x+.5)/W; v=(y+.5)/H; nz=lambda f,s,k=4:(lambda q:q/q.std())(sum(gf(np.random.default_rng(s+i).normal(size=(H,W)),H/(f*2**i)/3.2)/ (lambda z:z.std())(gf(np.random.default_rng(s+i).normal(size=(H,W)),H/(f*2**i)/3.2))*.5**i for i in range(k)))*.42
    def net(seed,edge,holes=1.,scale=1.):
        """a net of three sizes; edge(u,v)->0..1 how near the rim (holes grow, threads thin out)"""
        E=np.clip(edge,0,1); (a0,a1,a2),ia=pts_edges(int(150*scale),lambda p,q:1.,seed); (b0,b1,b2),ib=pts_edges(int(900*scale),lambda p,q:1.,seed+1); (c0,c1,c2),ic=pts_edges(int(4200*scale),lambda p,q:1.,seed+2); t1=(a1-a0)*H; t2=(b1-b0)*H; t3=(c1-c0)*H; w1=15-7*E; w2=9.5-5.5*E*holes; w3=5.2-3.6*E*holes; rope=np.maximum.reduce([np.clip(1-t1/w1,0,1)**.6,np.clip(1-t2/w2,0,1)**.7*.8,np.clip(1-t3/w3,0,1)*.62]); web=ss(.62,.30,E+.34*(ib-.5)*holes+.25*nz(5,seed+7)); return rope,web,ia,ib
    def card(k,c0,c1,c2,rim,seed,holes=1.,hang=None):
        al_rim=rim>0; E=1-np.clip(rim/.30,0,1); rope,web,ia,ib=net(seed,E,holes); fill=web*.9; body=np.maximum(rope,fill*.38); al=((rope>.10)|(fill>.45))&al_rim; al=al.astype(F); h=rope*.55+fill*.18+.06*nz(30,seed+9)
        if hang is not None: hm,hh=hang; al=np.maximum(al,hm); h=np.maximum(h,hh*.6); body=np.maximum(body,hh)
        c=mix(hx(c0)[None,None],hx(c1),np.clip(body*1.15+.12*nz(12,seed+11),0,1)); c=mix(c,hx(c2)[None,None],ss(.55,1.,body)*.6); sp=np.random.default_rng(seed+13).uniform(size=(H//4,W//4)).repeat(4,0).repeat(4,1); c*= (.86+.28*gf(sp,1.2))[...,None]; return c,al,h,body
    def strands(seed,n,l0,l1,w0,w1,top=0.,bead=.0):
        rr=np.random.default_rng(seed); m=np.zeros((H,W),F); hh=np.zeros((H,W),F); vv=(np.arange(H)+.5)/H
        for i in range(n):
            L=l0+(l1-l0)*rr.uniform()**1.3; x0=rr.uniform(.03,.97)*W; a1,a2,p1,p2=rr.uniform(2,9),rr.uniform(1,4),rr.uniform(0,6),rr.uniform(0,6); t=np.clip((vv-top)/L,0,1.01); xc=x0+(a1*np.sin(vv*7+p1)+a2*np.sin(vv*19+p2))*t*1.6; w=(w0+(w1-w0)*t)*rr.uniform(.6,1.4)*(1+bead*np.maximum(0,np.sin(vv*rr.uniform(90,150)+p1))**3); w=np.where((t<=1)&(vv>=top-.02),w,0); xs=np.arange(W)[None]; d=np.abs(xs-xc[:,None]); k=np.clip(1-d/np.maximum(w[:,None],1e-3),0,1)*(w[:,None]>0); m=np.maximum(m,(k>.02)); hh=np.maximum(hh,np.sqrt(k)*(.5+.5*rr.uniform()))
        return m.astype(F),hh
    ax=np.abs(u*2-1); sc=lambda n,d,s:d*np.abs(np.sin(u*np.pi*n+s))**.6
    # 0 crown plate: scalloped round the lower rim
    rim=np.minimum(.90+.06*np.sin(u*9)-sc(4,.0,0)+sc(5,.055,.3)-v-(ax**3)*.34,(1.0-ax)*1.2+.0); P0=card(0,'5d8f8b','d9e8e2','ffffff',np.minimum(rim,(1-ax)*.9+.02),90,1.)
    s1=strands(91,64,.35,.98,4.2,1.2,.02,.9); rim=.42+.10*np.sin(u*7+1)+sc(4,.10,1.)-v; P1=card(1,'5d8f8b','d3e4de','ffffff',np.where(True,rim,rim),92,1.2,s1)
    s2=strands(93,84,.45,1.0,5.5,1.4,.0,1.4); rim=.60+.14*np.sin(u*5+2)+sc(3,.14,.5)-v; P2=card(2,'2f8fb4','a9e6f6','f2feff',rim,94,1.3,s2)
    s3=strands(95,70,.25,.95,4.6,1.,.0,.5); rim=.20+.05*np.sin(u*8)-v; P3=card(3,'b98a8a','f3ddd2','fffaf2',rim,96,1.3,s3)
    c=np.concatenate([p[0] for p in(P0,P1,P2,P3)],1); al=np.concatenate([p[1] for p in(P0,P1,P2,P3)],1); h=np.concatenate([p[2] for p in(P0,P1,P2,P3)],1); bd=np.concatenate([p[3] for p in(P0,P1,P2,P3)],1)
    # what is cut away takes the colour of its surroundings, or a dark line shows round every thread
    i=edt(al<.5,return_distances=False,return_indices=True); c=c[i[0],i[1]]; h0=h.copy(); h=np.where(al>.5,h,h[i[0],i[1]]*.6); em=np.zeros_like(h); em[:,W*2:W*3]=.55*np.clip(bd[:,W*2:W*3],0,1)**2; em[:,:W*2]=.10*np.clip(bd[:,:W*2],0,1)**2; tr=np.clip(1.1-bd*.55,0,1); soft=np.clip(gf(al,.8),0,1); out('card_lylace',c,gf(h,.7),.62+0*h,em,tr,6.,soft,'nearest',.8,84); void=h0
for k in (A_ or ['bark','stalk','cap','lace']): globals()[k]()
if A_: pass
I=[Image.open(f'{R}/{n}_a.webp') for n in('lybark','lystalk','lycap')]; L=Image.open(f'{R}/card_lylace_a.webp'); W=Image.new('RGB',(3072,2048),(58,98,120)); [W.paste(i.convert('RGB'),(1024*k,0)) for k,i in enumerate(I)]; W.paste(L,(0,1024),L.split()[3]); W.resize((1536,1024)).save('/tmp/claude-0/s/694743953794/scratchpad/w/ltx.jpg',quality=88)
