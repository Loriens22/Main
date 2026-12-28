"""Ground covers of Vespera: slab (black basalt that froze in ropes and plates), ash (rust-red ash in ripples with cinders), rock (heads of basalt columns and broken faces), pale (porous ivory stone grown in rings), glass (obsidian in curved chips). Same two pictures each as lyraground.py"""
from cinderground import *
def slab():
    a=noise(3,201,4); b=noise(3,202,4); m=noise(8,203,4); f=noise(64,204,3); ff=noise(150,205,2); wx,wy=.030*m+.008*noise(20,206,3),.030*noise(8,207,4)+.008*noise(20,208,3)
    d1,d2,ci=cells(15,209); g=bend(d2-d1,wx,wy); ci=mc(ci,[(Y*N+wy*N)%N,(X*N+wx*N)%N],order=0,mode='grid-wrap'); cr=ss(.0,.050,g); lip=np.exp(-((g-.10)/.06)**2)
    # each plate has ropes of its own, bowed the way it was dragged
    an=ci*6.283; u=(X*np.cos(an)+Y*np.sin(an)); ro=ridge((np.round(np.cos(an)*7)*X+np.round(np.sin(an)*7)*Y)*1.+.85*a+.35*m+ci*3)**1.4; fi=ridge((np.round(np.cos(an)*19)*X+np.round(np.sin(an)*19)*Y)+1.3*a+.6*noise(26,210,3))**1.7; e1,e2,ei=cells(900,211); ves=ss(.34,.16,e1)*(ei>.60)*ss(-.3,.4,b+.3*m); h1,h2,hi=cells(260,212); c2=1-(1-ss(.0,.07,bend(h2-h1,wx*.6,wy*.6)))*ss(-.1,.5,noise(6,213,4))
    h=.30*cr+.14*lip+.17*ro+.10*fi+.16*(ci-.5)+.10*m-.13*ves+.07*c2+.035*f+.012*ff
    c=mix(hx('15110f')[None,None],hx('3d3532'),np.clip(.22+.42*ro+.30*fi+.28*m+.2*(ci-.5),0,1)); c=mix(c,hx('5a4a44')[None,None],ss(.72,1.0,h/h.max())*.45); c=mix(c,hx('0b0808')[None,None],np.maximum(1-cr,(1-c2)*.7)*.75); c=mix(c,hx('090706')[None,None],ves*.8); c=mix(c,hx('6e3220')[None,None],ss(.20,.75,noise(5,214,5)+.5*(1-lip)*.4)*.42); c=mix(c,hx('8c4630')[None,None],ss(.10,.02,g)*ss(-.1,.4,b)*.35)
    p=Pile(c*(1+.12*f+.06*ff)[...,None],h); p.r[:]=np.clip(.58-.20*fi-.10*ro+.18*(1-cr)+.10*f+.12*ves,.2,.97); grit(p,h,700,215,.0018,.009,[('1c1716','5a4c46'),('4c2418','8a4a34'),('2a2422','72625a'),('6a3222','a45c42')],.02,.75); save('ve_slab',p.c,gf(p.h,.45,mode='wrap'),p.r,11.)
def ash():
    a=noise(3,221,4); m=noise(8,222,4); f=noise(80,223,3); ff=noise(190,224,2); w=Y*9+1.15*a+.45*m+.10*noise(24,225,3); q=w%1; rp=np.where(q<.70,(q/.70)**1.3,((1-q)/.30)**1.05); amp=ss(-.55,.35,noise(4,226,4)); w2=(X*4+Y*21)+1.6*a+.8*m; rp2=ridge(w2)**1.5
    h=.34*rp*amp+.07*rp2*(1-.5*amp)+.12*m+.05*f+.03*ff; c=mix(hx('4a1c12')[None,None],hx('93432c'),np.clip(.40+.36*(rp-.5)*amp+.36*m+.28*f,0,1)); c=mix(c,hx('b8694a')[None,None],ss(.70,1.,rp*amp+.15*f)*.40); c=mix(c,hx('211311')[None,None],ss(.25,.0,rp)*amp*.45); c=mix(c,hx('2c1c1a')[None,None],ss(.15,.65,noise(5,227,5))*.55)
    p=Pile(c*(1+.10*f+.10*ff)[...,None],h); p.r[:]=np.clip(.90+.05*f,.6,1); r=np.random.default_rng(31); n0=noise(5,227,5)
    for i in range(5200): # cinders gather in the troughs
        x,y=r.uniform(size=2); iy,ix=int(y*N),int(x*N)
        if r.uniform()>.25+.75*(rp[iy,ix]<.35)+.4*(n0[iy,ix]>.2): continue
        s=.0014+.0075*r.uniform()**4; t=r.uniform(); k0,k1=[('181312','54463f'),('2c1a16','6e3c2c'),('5a2a1c','a4563a'),('8f8070','cdbfa8')][0 if t<.55 else 1 if t<.80 else 2 if t<.975 else 3]; p.put(x,y,r.uniform(0,6.28),s*r.uniform(1,1.5),s,float(h[iy,ix])+.02,hx(k0),hx(k1),.8,'dot')
    save('ve_ash',p.c,gf(p.h,.40,mode='wrap'),p.r,8.)
def rock():
    big=noise(3,231,4); med=noise(8,232,5); fine=noise(70,233,3); st=noise(20,234,4,.55,4.); wx,wy=.022*med+.006*noise(24,235,3),.022*noise(8,236,5)+.006*noise(24,237,3)
    # broken faces: big chips with straight edges, a second set across them, glassy skins on some
    d1,d2,ci=cells(26,238,.8); g=bend(d2-d1,wx,wy); lab=mc(ci,[(Y*N+wy*N)%N,(X*N+wx*N)%N],order=0,mode='grid-wrap'); e1,e2,ei=cells(230,239,.75); g2=bend(e2-e1,wx*.6,wy*.6); l2=mc(ei,[(Y*N+wy*.6*N)%N,(X*N+wx*.6*N)%N],order=0,mode='grid-wrap'); cr=ss(.0,.045,g); c2=1-(1-ss(.0,.08,g2))*ss(-.3,.3,noise(6,240,4)); an=lab*6.283; sl=ridge(np.round(np.cos(an)*3)*X+np.round(np.sin(an)*3)*Y+lab*5+.10*med); an2=l2*6.283; s2=ridge(np.round(np.cos(an2)*9)*X+np.round(np.sin(an2)*9)*Y+l2*7+.08*med); hk=ridge(d1*3.2+.3*med)**4
    h=.30*sl+.17*cr+.12*s2*(.5+.5*c2)+.06*c2+.14*(lab-.5)+.06*(l2-.5)+.10*med+.05*st+.035*fine+.02*hk
    c=mix(hx('1b1615')[None,None],hx('564a46'),np.clip(.34+.34*(sl-.5)+.30*med+.24*(lab-.5)+.16*(l2-.5),0,1)); c=mix(c,hx('77635a')[None,None],ss(.10,.02,np.abs(g-.07))*.28); c=mix(c,hx('0a0707')[None,None],(1-cr)*.70); c=mix(c,hx('0f0b0a')[None,None],(1-c2)*.45); c=mix(c,hx('6b2a1a')[None,None],ss(.15,.7,st+.5*big)*.44); c=mix(c,hx('9a4a30')[None,None],ss(.55,.95,st+.4*med)*.30); c=c*(1+.12*fine)[...,None]
    save('ve_rock',c,gf(h,.45,mode='wrap'),np.clip(.60+.10*fine-.30*(lab>.72)*(.5+.5*sl)+.14*(1-c2)+.10*(1-cr),.16,.97),10.)
def pale():
    a=noise(3,251,4); m=noise(8,252,4); f=noise(70,253,3); wx,wy=.024*m,.024*noise(8,254,4); d1,d2,ci=cells(20,255); g=bend(d2-d1,wx,wy); lab=mc(ci,[(Y*N+wy*N)%N,(X*N+wx*N)%N],order=0,mode='grid-wrap'); q=bend(d1,wx,wy); ring=ridge(q*4.2+lab*3+.25*m)**1.4; ring2=ridge(q*15+lab*5+.7*m); cr=ss(.0,.05,g); e1,e2,ei=cells(1500,256); por=ss(.46,.24,e1)*(ei>.45)*ss(-.45,.25,noise(5,257,4)+.4*(ring-.5)); b1,b2,bi=cells(190,258); por2=ss(.36,.14,b1)*(bi>.74)
    h=.24*cr+.16*ring+.05*ring2+.12*(lab-.5)+.12*m-.17*por-.26*por2+.03*f; c=mix(hx('8a7a66')[None,None],hx('d9ccb2'),np.clip(.45+.30*(ring-.5)+.30*m+.25*(lab-.5)+.12*ring2,0,1)); c=mix(c,hx('efe5cf')[None,None],ss(.62,.95,h/h.max())*.45); c=mix(c,hx('4a3428')[None,None],np.clip(np.maximum(por*.75,por2*.9)+(1-cr)*.7,0,1)*.85); c=mix(c,hx('a4644a')[None,None],ss(.15,.7,a+.3*f)*.40); c=mix(c,hx('6b6058')[None,None],ss(.2,.7,noise(6,259,4))*.30)
    save('ve_pale',c*(1+.07*f)[...,None],gf(h,.45,mode='wrap'),np.clip(.62+.12*por+.08*f-.10*ring,.25,.95),9.)
def glass():
    a=noise(3,271,4); m=noise(9,272,4); f=noise(60,273,3); wx,wy=.016*m,.016*noise(9,274,4); d1,d2,ci=cells(70,275); g=bend(d2-d1,wx,wy); q=bend(d2,wx,wy); lab=mc(ci,[(Y*N+wy*N)%N,(X*N+wx*N)%N],order=0,mode='grid-wrap'); con=ridge(q*6.5+lab*4+.25*m)*ss(.55,1.1,q)*ss(-.3,.4,noise(5,279,4)); cr=ss(.0,.045,g); flow=np.sin((3*a+1.2*m+Y*5)*6.283); an=lab*6.283; dish=ridge(np.round(np.cos(an)*3)*X+np.round(np.sin(an)*3)*Y+lab*6); r=np.random.default_rng(8)
    h=.26*dish+.10*con+.18*cr+.14*(lab-.5)+.05*m+.02*flow+.006*f; c=mix(hx('070607')[None,None],hx('2b2526'),np.clip(.25+.35*dish+.25*con+.12*flow,0,1)); c=mix(c,hx('4a1510')[None,None],ss(.25,.8,a+.3*(lab-.5))*.55); c=mix(c,hx('5e5452')[None,None],ss(.10,.03,g)*cr*.45); c=mix(c,hx('030303')[None,None],(1-cr)*.7); dull=ss(.25,.75,noise(6,276,4)); c=mix(c,hx('4c3a34')[None,None],dull*.45)
    p=Pile(c,h); p.r[:]=np.clip(.10+.08*con+.40*(1-cr)+.45*dull+.03*f,.05,.95); grit(p,h,420,277,.0015,.008,[('0c0a0b','4a4244'),('2c100c','6a2a1e'),('3a322f','7c6e68')],.02,.35); save('ve_glass',p.c,gf(p.h,.4,mode='wrap'),p.r,8.)
if __name__=='__main__':
    for n in sys.argv[1:] or ['slab','ash','rock','pale','glass']: globals()[n]()
