"""Ground covers of Nivalith: ice (clear, scoured, with hair cracks), firn (packed frost in wind-cut plates), obs (obsidian: shell-shaped breaks), sand (silica, thin-crested ripples), salt (frozen plates in polygons). Same two pictures each as lyraground.py"""
from cinderground import *
def scallop(n,seed,wx,wy):
    """dished faces with sharp edges between them"""
    d1,d2,ci=cells(n,seed); return bend(d1,wx,wy),bend(d2,wx,wy),mc(ci,[(Y*N+wy*N)%N,(X*N+wx*N)%N],order=0,mode='grid-wrap')
def ice():
    a=noise(3,201,4); m=noise(9,202,4); f=noise(80,203,3); wx,wy=.020*a+.006*m,.020*noise(3,204,4)+.006*noise(9,205,4); d1,d2,ci=scallop(150,206,wx,wy); g=d2-d1; dish=ss(0,.7,g); k1,k2,_=scallop(24,207,.030*m,.030*noise(8,208,4)); hair=np.exp(-((k2-k1)/.010)**2)*ss(-.2,.3,noise(4,209,4)); q1,q2,_=scallop(90,210,.02*m,.02*a); hair2=np.exp(-((q2-q1)/.016)**2)*ss(.05,.5,noise(4,211,4)); sc=np.abs(noise(6,212,4,.55,9.)); scr=ss(.72,1.0,sc)*ss(-.1,.4,m)
    spec=ss(.62,1.0,noise(170,213,2))*ss(-.1,.5,noise(5,214,4)); fr=ss(.18,.62,noise(4,215,5)+.25*noise(40,216,3)) # frost breathed on it
    h=.30*dish+.12*a+.06*m-.10*hair-.05*hair2+.05*spec+.02*f; c=mix(hx('10212c')[None,None],hx('24495c'),np.clip(.45+.35*a+.25*m+.2*(ci-.5),0,1)); c=mix(c,hx('b8d2e2')[None,None],np.clip(hair*.85+hair2*.55+scr*.12,0,1)); c=mix(c,hx('cfdbe8')[None,None],np.clip(spec*.6+fr*.42,0,1))
    save('ni_ice',c,gf(h,.6,mode='wrap'),np.clip(.10+.30*fr+.35*spec+.35*hair+.10*scr+.03*f,.05,.9),4.)
def firn():
    a=noise(3,221,4); m=noise(9,222,4); f=noise(110,223,3); w=noise(5,224,5,.55,3.2); w2=noise(14,225,4,.55,3.0); pl=ss(-.03,.05,w+.25*w2); pl2=ss(.22,.29,w+.35*w2); gr=noise(230,226,2); u=(Y*26+.7*a+.35*m)*6.283; rib=np.sin(u)*.5+.5
    h=.34*pl+.22*pl2+.10*rib*(.4+.6*(1-pl))+.12*a+.06*m+.045*f+.03*gr; ed=np.clip(gf(pl,1.2,mode='wrap')-gf(pl,6,mode='wrap'),-1,1); c=mix(hx('a9b6d2')[None,None],hx('eef1f8'),np.clip(.42+.28*pl+.25*pl2+.18*m+.10*f+.5*ed,0,1)); c=mix(c,hx('8f9cc4')[None,None],ss(.05,-.3,ed)*.35); c=mix(c,hx('d9cfe6')[None,None],ss(.1,.6,a)*.3)
    p=Pile(c*(1+.05*gr)[...,None],h); r=np.random.default_rng(22)
    for i in range(900): # splinters of frost
        x,y=r.uniform(size=2); s=.004+.010*r.uniform()**2; p.put(x,y,r.uniform(0,6.28),s,s*.22,float(h[int(y*N),int(x*N)])+.03+.02*r.uniform(),hx('c4cfe6'),hx('ffffff'),.18,'leaf',tilt=1.2,rib=.9)
    p.r=np.where(p.r==.85,np.clip(.74+.10*f-.18*ss(.4,.9,gr),.2,.98),p.r); save('ni_firn',p.c,gf(p.h,.40,mode='wrap'),p.r,9.)
def obs():
    a=noise(3,241,4); m=noise(8,242,4); f=noise(70,243,3); wx,wy=.030*a+.008*m,.030*noise(3,244,4)+.008*noise(8,245,4); d1,d2,ci=scallop(30,246,wx,wy); g=d2-d1; e1,e2,ei=scallop(210,247,.012*m,.012*a); g2=e2-e1; on=ss(-.1,.35,noise(4,248,4))
    # each break is a dish with waves that run out from where it was struck
    wave=np.sin((d1*9.5+ci*6+.5*m)*6.283)*.5+.5; dish=(1-np.clip(d1,0,1.2)**2*.7); cr=ss(0,.05,g); h=.55*(ci-.5)+.42*dish+.045*wave*ss(.1,.7,d1)+.16*cr+on*(.16*(ei-.5)+.10*ss(0,.2,g2))+.05*m+.012*f
    c=mix(hx('0a0710')[None,None],hx('2c1c3e'),np.clip(.35+.55*(ci-.5)+.30*a+.22*m,0,1)); c=mix(c,hx('5a4678')[None,None],ss(.10,.0,g)*cr*.55); c=mix(c,hx('3a2c50')[None,None],wave*.18); sn=ss(.70,.92,noise(16,249,4)+.35*noise(60,250,3))*ss(-.2,.3,a); c=mix(c,hx('9a90ac')[None,None],sn*.75); c=mix(c,hx('08060c')[None,None],(1-cr)*.7); dust=ss(.25,.7,noise(6,251,5)+.3*(1-dish)); c=mix(c,hx('77718e')[None,None],dust*.34)
    p=Pile(c*(1+.06*f)[...,None],h); p.r[:]=np.clip(.13+.10*(1-cr)+.45*sn+.38*dust+.05*f+.10*on*(1-ss(0,.2,g2)),.06,.95); grit(p,h,460,252,.002,.011,[('140e1c','4a3a62'),('0c0912','2a2038'),('6a6480','aaa4c0'),('3c2a58','8a6ac0')],.03,.22); save('ni_obs',p.c,gf(p.h,.40,mode='wrap'),p.r,8.)
def sand():
    a=noise(3,261,4); m=noise(9,262,4); f=noise(95,263,3); g=noise(240,264,2); u=Y*17+.55*a+.22*m; t=u%1; w=np.where(t<.68,t/.68,(1-t)/.32)**1.6; u2=Y*52+X*6+1.5*a+.8*m; w2=(1-np.abs((u2%1)*2-1))**1.4; lee=ss(.68,.74,t)*ss(1.,.90,t)
    h=.40*w+.06*w2*(1-w)+.14*m+.05*f+.05*g; c=mix(hx('a79aa8')[None,None],hx('e6dcd8'),np.clip(.34+.42*w+.20*m+.12*f+.10*g,0,1)); c=mix(c,hx('857a94')[None,None],lee*.42); c=mix(c,hx('f4eeea')[None,None],ss(.8,1.,w)*.45); c=mix(c,hx('c9b2ae')[None,None],ss(.1,.6,a)*.25)
    p=Pile(c*(1+.09*g+.05*f)[...,None],h); grit(p,h,1100,265,.0014,.006,[('d8d0d6','ffffff'),('8a7c92','c4b6c4'),('5c5068','988ca8'),('e8e2ee','ffffff')],.03,.30); p.r=np.where(p.r==.85,np.clip(.80+.07*f-.12*ss(.5,1.1,g),.2,1),p.r); save('ni_sand',p.c,gf(p.h,.42,mode='wrap'),p.r,8.)
def salt():
    a=noise(3,281,4); m=noise(8,282,4); f=noise(90,283,3); wx,wy=.018*m+.004*noise(24,284,3),.018*noise(8,285,4)+.004*noise(24,286,3); d1,d2,ci=scallop(26,287,wx,wy); g=d2-d1; rim=np.exp(-(g/.085)**2); cr=1-np.exp(-(g/.014)**2); e1,e2,ei=scallop(260,288,.010*m,.010*a); g2=e2-e1; c2=ss(0,.10,g2); fl=ss(.25,.62,noise(13,289,4)+.5*rim); tl=(ci-.5)
    h=.42*rim+.12*tl+.06*c2+.09*m+.05*f*fl+.10*fl-.18*(1-cr); c=mix(hx('8a8fb2')[None,None],hx('d9dcec'),np.clip(.36+.45*rim+.22*tl+.25*m+.22*fl,0,1)); c=mix(c,hx('5d6a98')[None,None],(1-fl)*ss(.5,.0,rim)*.55); c=mix(c,hx('ffffff')[None,None],ss(.55,.95,rim+.25*f)*.7); c=mix(c,hx('3c4468')[None,None],(1-cr)*.7); c=mix(c,hx('c7b4d4')[None,None],ss(.15,.65,a)*.30)
    p=Pile(c*(1+.05*f)[...,None],h); p.r[:]=np.clip(.22+.42*fl+.22*rim+.06*f,.10,.95); r=np.random.default_rng(29)
    for i in range(2400): # flowers of frost along the seams
        x,y=r.uniform(size=2); k=rim[int(y*N),int(x*N)]
        if r.uniform()>.06+.94*k: continue
        s=.005+.017*r.uniform()**2; p.put(x,y,r.uniform(0,6.28),s,s*.24,float(h[int(y*N),int(x*N)])+.05+.03*r.uniform(),hx('bcc6e0'),hx('ffffff'),.18,'leaf',tilt=1.6,rib=.9)
    save('ni_salt',p.c,gf(p.h,.35,mode='wrap'),p.r,8.)
if __name__=='__main__':
    for k in sys.argv[1:] or['ice','firn','obs','sand','salt']: globals()[k]()
