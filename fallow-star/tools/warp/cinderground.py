"""Ground covers of Cindervale: slab (dark wrinkled crust, wet between the folds), glass (cherry-red glass in curved plates), rock (layered wall rock), salt (mineral crust in polygons with crystals), ash (rose dust with grit). Same two pictures each as lyraground.py"""
from lyraground import *
from scipy.ndimage import map_coordinates as mc
def bend(a,dx,dy): return mc(a,[(Y*N+dy*N)%N,(X*N+dx*N)%N],order=1,mode='grid-wrap')
def ridge(q): return 1-np.abs((q%1)*2-1)
def grit(p,h,n,seed,s0,s1,pal,z=.05,rough=.6):
    r=np.random.default_rng(seed)
    for i in range(n): x,y=r.uniform(size=2); s=s0+(s1-s0)*r.uniform()**3; q=pal[int(r.integers(0,len(pal)))]; p.put(x,y,r.uniform(0,6.28),s*r.uniform(1.,1.6),s,float(h[int(y*N),int(x*N)])+z,hx(q[0]),hx(q[1]),rough,'dot')
def slab():
    a=noise(3,101,4); b=noise(3,102,4); m=noise(8,103,4); f=noise(60,104,3); ff=noise(150,105,2)
    # skins of melt, pushed together into ropes: folds that follow one another round the lobes
    u=Y*7+.95*a+.30*m; v=X*3+.9*b; ro=ridge(u*2+.28*noise(14,106,3))**1.3; fi=ridge(u*9+1.2*a+.6*noise(26,107,3))**1.6; fi2=ridge((u*5+v*4)*2.3+.9*noise(20,108,3))**1.8
    d1,d2,ci=cells(26,109); lobe=ss(.0,.42,d2-d1); e1,e2,ei=cells(420,110); cr=ss(.0,.09,e2-e1); fold=.5+.5*np.sin(ci*40)
    h=.42*lobe+.20*ro*(.5+.5*fold)+.13*fi+.09*fi2+.07*cr+.10*m+.030*f+.012*ff; h=gf(h,.7,mode='wrap')
    c=mix(hx('17110f')[None,None],hx('3f2f2b'),np.clip(.25+.55*ro*.6+.35*fi+.30*m,0,1)); c=mix(c,hx('6d3a28')[None,None],ss(.35,.0,lobe)*.55*ss(-.3,.3,b)); c=mix(c,hx('54413d')[None,None],ss(.55,.95,h/h.max())*.45); c=mix(c,hx('0a0808')[None,None],(1-cr)*.55); c=mix(c,hx('7a5a52')[None,None],ss(.35,.8,noise(22,111,3))*.18)
    p=Pile(c*(1+.10*f+.06*ff)[...,None],h); p.r[:]=np.clip(.60-.28*fi-.16*ro+.20*(1-lobe)+.08*f,.16,.95); grit(p,h,520,112,.002,.008,[('2a201e','6a5650'),('1c1615','4a3a36'),('6a3a2c','a86a50'),('807470','b8aca6')],.02,.7)
    save('ci_slab',p.c,gf(p.h,.45,mode='wrap'),p.r,11.)
def glass():
    a=noise(3,121,4); b=noise(3,128,4); m=noise(9,122,4); n=noise(22,129,3); f=noise(70,123,3); wx,wy=.022*a+.010*m+.0035*n,.022*b+.010*noise(9,130,4)+.0035*noise(22,131,3); d1,d2,ci=cells(46,124); g=bend(d2-d1,wx,wy); d1=bend(d1,wx,wy); ci=mc(ci,[(Y*N+wy*N)%N,(X*N+wx*N)%N],order=0,mode='grid-wrap'); e1,e2,ei=cells(560,125); g2=bend(e2-e1,.012*m,.012*n); r=np.random.default_rng(6); k=ci*977%1
    # curved plates of glass: flow lines frozen in, hairline cracks, seams where the brine creeps up
    cr=ss(.015,.085,g); part=ss(.35,.75,noise(5,132,4)+.6*(k-.4)); c2=1-(1-ss(.0,.06,g2))*part; flow=np.sin((3.2*a+1.1*m+Y*4+.35*n)*6.283*(1.4+k)); fl2=ridge(2.6*b+.8*m+X*3+.2*n)**3; dish=ss(.0,.55,g)
    h=.40*cr+.10*dish+.030*flow+.05*fl2*(1-part)+.16*k+.07*m+.045*c2+.008*f; edge=ss(.26,.03,g)*cr; dull=ss(.15,.70,noise(6,126,4)+.25*n)
    c=mix(hx('260806')[None,None],hx('74190f'),np.clip(.30+.45*(k-.5)+.30*m+.32*a+.14*flow+.25*fl2*(1-part),0,1)); c=mix(c,hx('a83a1e')[None,None],edge*(.35+.4*k)); c=mix(c,hx('d8764a')[None,None],ss(.12,.02,g)*cr*.45); c=mix(c,hx('100505')[None,None],(1-cr)*.85); c=mix(c,hx('3a0e0a')[None,None],(1-c2)*.6); c=mix(c,hx('54352f')[None,None],dull*.62)
    p=Pile(c*(1+.07*f)[...,None],h); p.r[:]=np.clip(.15+.12*(1-c2)+.45*(1-cr)+.10*edge+.42*dull+.04*f,.07,.95); grit(p,h,520,127,.002,.010,[('5a1812','b04426'),('2a0a08','6a1c12'),('8a3a22','c88058'),('30201e','5c4844')],.03,.30)
    for i in range(300):
        x,y=r.uniform(size=2); s=.0012+.0026*r.uniform()**2; p.put(x,y,0,s,s,float(h[int(y*N),int(x*N)])+.004,hx('c85a34'),hx('f0a878'),.14,'dot')
    save('ci_glass',p.c,gf(p.h,.35,mode='wrap'),p.r,7.)
def rock():
    big=noise(3,141,4); lay=noise(5,142,5,.55,.10); med=noise(8,143,5); med2=noise(10,148,4); fine=noise(70,144,3); st=noise(22,145,4,.55,5.); hf=noise(26,149,3)
    y=Y*7+.62*big+.20*med+.04*hf; b=y%1; idx=np.floor(y).astype(int)%7; r=np.random.default_rng(3); tone=r.uniform(size=7)[idx]; bd=ss(.0,.10,b)*ss(1.,.72,b); wx,wy=.030*med+.006*hf,.022*med2+.006*noise(26,150,3)
    d1,d2,ci=cells(34,146,.62); g=bend(d2-d1,wx,wy); ci=mc(ci,[(Y*N+wy*N)%N,(X*N+wx*N)%N],order=0,mode='grid-wrap'); on=ss(-.35,.25,noise(7,151,4)); cr=1-(1-ss(.0,.050,g))*on; g1,g2,gi=cells(760,147,.7); c2=1-(1-ss(.0,.09,bend(g2-g1,wx*.5,wy*.5)))*ss(-.2,.4,noise(9,152,3)); gi=mc(gi,[(Y*N+wy*.5*N)%N,(X*N+wx*.5*N)%N],order=0,mode='grid-wrap'); tl=(ci-.5)*on; pl=((Y*7+ci*3)*4.6+.5*med)%1
    h=.24*bd+.22*tone+.20*cr+.13*tl+.09*(gi-.5)*(.4+.6*on)+.16*med+.12*lay+.08*st+.05*c2+.035*fine+.05*pl*(tone>.45)
    c=mix(hx('2f2628')[None,None],hx('72605c'),np.clip(.40+.42*(tone-.5)+.36*lay+.26*med+.10*tl+.12*(gi-.5),0,1)); c=mix(c,hx('8f6a5c')[None,None],ss(.55,.95,tone+.5*med)*.36); c=mix(c,hx('4e4654')[None,None],ss(.1,.7,big)*.35); c=mix(c,hx('150f10')[None,None],(1-cr)*.55); c=mix(c,hx('1c1516')[None,None],(1-bd)*.42); c=mix(c,hx('a08a82')[None,None],ss(.55,.90,b)*ss(1.,.93,b)*ss(-.1,.5,med)*.28); c=mix(c,hx('8a3b24')[None,None],ss(.30,.75,st+.4*lay)*.32); c=c*(1+.10*fine+.05*(gi-.5))[...,None]
    save('ci_rock',c,gf(h,.45,mode='wrap'),np.clip(.62+.10*fine-.10*cr+.12*(1-c2)-.12*ss(.4,.9,med),.2,.98),9.)
def salt():
    a=noise(3,161,4); m=noise(8,162,4); f=noise(90,163,3); wx,wy=.016*m+.004*noise(24,166,3),.016*noise(8,167,4)+.004*noise(24,168,3); d1,d2,ci=cells(70,164); d1,d2=bend(d1,wx,wy),bend(d2,wx,wy); ci=mc(ci,[(Y*N+wy*N)%N,(X*N+wx*N)%N],order=0,mode='grid-wrap'); e1,e2,ei=cells(620,165); g=d2-d1; rim=np.exp(-(g/.10)**2); cr=1-np.exp(-(g/.022)**2); c2=ss(.0,.10,e2-e1); blis=ss(.55,.15,e1)*(ei>.55)
    h=.36*rim+.14*(1-ss(.0,.5,g))*.4+.10*(ci-.5)+.09*blis+.06*c2+.10*m+.045*f-.16*(1-cr)
    c=mix(hx('948791')[None,None],hx('ddd2d8'),np.clip(.45+.40*rim+.25*(ci-.5)+.30*m+.20*blis,0,1)); c=mix(c,hx('c88a74')[None,None],ss(.10,.65,a+.3*(ci-.5))*.45*(1-.5*rim)); c=mix(c,hx('b9b4d6')[None,None],ss(.10,.65,-a)*.40); c=mix(c,hx('6b4a48')[None,None],(1-cr)*.75); c=mix(c,hx('fffafa')[None,None],ss(.5,.95,rim+.3*f)*.6)
    p=Pile(c*(1+.05*f)[...,None],h); p.r[:]=np.clip(.62-.22*blis-.15*rim+.10*f,.2,.95); r=np.random.default_rng(9)
    for i in range(2300): # needles of salt, standing out of the seams
        x,y=r.uniform(size=2); k=rim[int(y*N),int(x*N)]
        if r.uniform()>.15+.85*k: continue
        s=.006+.018*r.uniform()**2; p.put(x,y,r.uniform(0,6.28),s,s*.20,float(h[int(y*N),int(x*N)])+.05+.03*r.uniform(),hx('c9bcc8'),hx('ffffff'),.16,'leaf',tilt=1.6,rib=.9)
    save('ci_salt',p.c,gf(p.h,.35,mode='wrap'),p.r,8.)
def ash():
    a=noise(3,181,4); m=noise(9,182,4); f=noise(90,183,3); w=np.sin((Y*20+.70*a+.25*m)*6.283)*.5+.5; w2=np.sin((Y*61+1.8*a+.7*m)*6.283)*.5+.5; h=.30*w**1.4+.07*w2+.16*m+.05*f; c=mix(hx('5b3a33')[None,None],hx('a57163'),np.clip(.30+.40*w+.30*m+.10*f,0,1)); c=mix(c,hx('2e2322')[None,None],ss(.25,.7,noise(13,184,4))*.45); c=mix(c,hx('c79a88')[None,None],w**4*.30)
    p=Pile(c*(1+.10*f)[...,None],h); grit(p,h,1500,185,.002,.012,[('2a2020','5f4c48'),('43302c','8a675c'),('6a2a1c','b0563a'),('8a7c7a','c4b6b0'),('1c1616','443836')],.05,.72); p.r=np.where(p.r==.85,np.clip(.90+.05*f,0,1),p.r); save('ci_ash',p.c,gf(p.h,.40,mode='wrap'),p.r,8.)
if __name__=='__main__':
    for k in sys.argv[1:] or['slab','glass','rock','salt','ash']: globals()[k]()
