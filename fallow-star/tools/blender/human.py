"""Anatomy for sculpt.py. A head is a dict of proportions; everything is derived from it. Chin at z=0 of head space, ears on y=0."""
from sculpt import *
Y0,Z0=.002,1.518
EY=(.0315,.0745,.1165); ER=.0121
DEF=dict(wide=1.,jaw=1.,nose=1.,nlen=1.,brow=1.,cheek=1.,lips=1.,age=0.,eye=1.,fem=0.,fat=0.,neck=1.)
class Head:
    def __init__(s,**k): s.k={**DEF,**{a:b for a,b in k.items() if a in DEF}}; s.beard=k.get('beard',0.); s.crop=k.get('crop',0.)
    # ---- the skin surface (head space)
    def core(s,x,y,z):
        """skull and big masses without eyes, lips, nose and ears: hair and beard grow on this"""
        k=s.k; f=k['fem']; j=k['jaw']; a=np.abs(x)/k['wide']
        d=ell(a,y,z,(0,-.010,.150),(.0745,.0945,.0815)); d=smin(d,ell(a,y,z,(0,.030+.003*f,.152),(.0615,.0625,.060)),.030)
        d=smin(d,ell(a,y,z,(0,.036,.086),(.0555+.004*k['fat'],.0545,.058)),.030); d=smin(d,ell(a,y,z,(0,.030,.046),(.0465*j+.006*k['fat'],.055,.037)),.026)
        d=smin(d,rc(a,y,z,(.0460*j+.004*k['fat'],.008,.046),(.012*j,.077,.014),.0175,.0150),.024); d=smin(d,rc(a,y,z,(.0560,.002,.098),(.0475*j,.006,.048),.0125,.0150),.026)
        d=smin(d,ell(a,y,z,(0,.0815-.003*f,.0145),(.0195*j-.004*f,.0175,.0150)),.014)
        d=smin(d,ell(a,y,z,(.0425,.0540,.0920+.003*f),(.0205,.0235,.0145)),.026); d=smin(d,rc(a,y,z,(.052,.040,.0960),(.0610,.004,.1010),.0075,.0065),.030); d=smin(d,ell(a,y,z,(.0440,.030,.1220),(.0245,.036,.030)),.030)
        d=smax(d,-ell(a,y,z,(.0640,.050,.060),(.012,.030,.020))-.0025*(k['cheek']-1)*4+.0050*k['fat'],.026)
        d=smin(d,ell(a,y,z,(.0290,.0420,.0680),(.0240-.002*f,.0330,.0300)),.026); d=smin(d,ell(a,y,z,(0,.0735,.0560),(.0290,.0305,.0305)),.016)
        n=k['neck']*(1-.085*f); d=smin(d,rc(a,y,z,(0,-.012,.034),(0,-.024,-.105),.0500*n,.0560*n),.022); d=smin(d,ell(a,y,z,(0,.035,.010),(.034,.040,.017+.008*k['fat'])),.022)
        d=smin(d,rc(a,y,z,(.0480*n,-.022,.056),(.0135,.0290*n,-.092),.0105,.0085),.013); d=smin(d,rc(a,y,z,(0,-.040,.075),(0,-.038,-.100),.0300,.0380*n),.030); d=smin(d,rc(a,y,z,(.018,-.040,.030),(.090,-.036,-.100),.0180,.0300),.030)
        if f<.5: d=smin(d,ell(a,y,z,(0,.0335,-.034),(.0075,.0088,.0135)),.014)
        return d
    def full(s,x,y,z):
        k=s.k; f=k['fem']; ag=k['age']; a=np.abs(x)/k['wide']; d=s.core(x,y,z)
        # brow ridge and eye sockets
        d=smin(d,rc(a,y,z,(.0110,.0860,.1330),(.0430,.0700,.1345),.0078*k['brow'],.0072),.016)
        d=smax(d,-ell(a,y,z,(.0325,.0960,.1170),(.0185,.0150,.0118)),.013)
        ex,ey,ez=EY; e=k['eye']
        # lids: a skin shell round the eyeball with an almond opening
        d=smin(d,np.sqrt((a-ex)**2+(y-ey)**2+(z-ez)**2)-(ER+.0014),.0055)
        d=smin(d,rc(a,y,z,(.0205,.0800,.1255),(.0445,.0725,.1235),.0036,.0034),.0075) # fold above the lid
        q=np.clip((a-ex)/.0150,-1,1); hu=(.0050*e*(1-np.abs(q)**2.2))*(1+.10*q); hl=-.0043*e*(1-np.abs(q)**2.4)*(1+.12*q); tilt=.0012*q
        cut=np.maximum(np.maximum(z-ez-tilt-hu,-(z-ez-tilt-hl))*.85,np.maximum(np.abs(a-ex)-.0148,ey+.0050-y)); d=np.maximum(d,-cut)
        if ag: d=smax(d,-rc(a,y,z,(.0210,.0885,.1040),(.0420,.0790,.1015),.0014,.0010)-.0016*(1-ag),.006)
        # nose
        n=k['nose']; L=.0800-.005*(k['nlen']-1)*8; d=smin(d,rc(a,y,z,(0,.0865,.1260),(0,.1085+.002*(n-1)*4,L+.006),.0058*n,.0078*n),.013); d=smin(d,ell(a,y,z,(0,.1105+.002*(n-1)*4,L),(.0098*n,.0105*n,.0088)),.008)
        d=smin(d,ell(a,y,z,(.0120*n,.1000,L-.0035),(.0068*n,.0105,.0072)),.0055); d=smin(d,rc(a,y,z,(0,.1090,L-.006),(0,.0980,L-.0095),.0034,.0036),.004)
        d=smax(d,-ell(a,y,z,(.0062*n,.1050,L-.0085),(.0036*n,.0062,.0042)),.0022); d=smax(d,-ell(a,y,z,(.0195*n,.0985,L-.001),(.0022,.0080,.0070))+.0004,.005) # nostril, alar crease
        # mouth: lips on a curved line, thin deep slit between them
        w=.0252; yl=.1072-22*a*a; t=np.sqrt(np.maximum(0,1-(a/w)**2)); zm=.0470+.0005*np.cos(np.minimum(a/w,1.3)*math.pi*1.7); ov=np.maximum(0,a-w)*1.5; lp=k['lips']
        cup=1-.16*np.exp(-(a/.0035)**2)+.05*np.exp(-((a-.008)/.004)**2); ru=.0058*t*cup*lp**.6; rl=.0068*t*lp**.6
        d=smin(d,np.sqrt((y-yl+.0060)**2+(z-zm-.0042*t*lp)**2)-ru+ov,.0040); d=smin(d,np.sqrt((y-yl+.0072)**2+(z-zm+.0052*t*lp)**2)-rl+ov,.0040)
        d=smax(d,-rc(a,y,z,(.0022,.1110,.0665),(.0030,.1100,.0560),.0018,.0022),.0040) # philtrum
        d=smax(d,-ell(a,y,z,(0,.1070,.0318),(.0170,.0075,.0045)),.0080)
        slit=np.maximum(np.maximum(np.abs(z-zm)-.00075,a-w*.93),yl-.0160-y); d=np.maximum(d,-slit)
        d=smax(d,-rc(a,y,z,(.0200,.1020,.0745),(.0315,.0850,.0440),.0012+.0012*ag,.0010+.0008*ag)+.0014*(1-ag)*(1+.6*f),.0065)
        # ears
        u=((a-.0665)*.34-(y-.002)*.940); h=((a-.0665)*.940+(y-.002)*.34); b=z-.0985-.10*u; ra=.0172*(.70+.30*ss(-.030,.008,b)); qe=np.sqrt(((u-.0125)/ra)**2+(b/.0315)**2); edge=(qe-1)*.0165
        plate=smax(edge,np.abs(h-.0035-.0045*qe*qe)-.0021,.0022); rim=np.sqrt(((qe-.93)*.0165)**2+(h-.0088)**2)-.0030*ss(-.030,-.012,b); anti=np.sqrt(((qe-.60)*.0165)**2+(h-.0062)**2)-.0021*ss(.004,.012,u)*ss(-.022,-.010,b)
        ear=smin(smin(plate,rim,.0030),anti,.0030); ear=smin(ear,ell(u,b,h,(-.0012,-.0040,.0045),(.0042,.0055,.0040)),.0030); ear=smin(ear,ell(u,b,h,(.0085,-.0275,.0062),(.0072,.0075,.0036)),.0040); ear=np.maximum(ear,edge-.004)
        ear=smax(ear,-ell(u,b,h,(.0070,-.0060,.0065),(.0060,.0085,.0050)),.0025)
        d=smin(d,ear,.0050)
        if ag: d=d+ag*(.00055*np.sin(z*760+a*22+noise(x,y,z,60,5)*1.6)*ss(.140,.150,z)*ss(.188,.172,z)*ss(.050,.030,a)*ss(.05,.07,y)+.0005*np.sin((a-.052)*900+z*60)*ss(.046,.052,a)*ss(.064,.056,a)*ss(.018,.0,np.abs(z-.114))*ss(.02,.04,y))
        return d
    def skin(s,x,y,z):
        """world space; the neck base is kept inside the collar"""
        yy,zz=y-Y0,z-Z0; d=s.full(x,yy,zz); g=noise(x,yy,zz*.4,330,7)*.5+noise(x,yy,zz*.5,150,8)*.5
        d=d-.0009*s.brow_mask(x,yy,zz)*(1+.6*g)
        if s.beard>0: d=d-s.beard*s.beard_mask(x,yy,zz)*(1+.35*g)*(1+.6*ss(.035,.005,zz)*ss(.05,.08,yy))
        if s.crop>0: d=d-s.crop*ss(-.001,.012,s.hair_mask(x,yy,zz,'buzz'))*(1+.25*g)
        n=s.k['neck']*(1-.09*s.k['fem']); r=np.sqrt((x/1.0)**2+((y+.022)*.95)**2)-(.0600*n+.004); r=r-4.*np.maximum(z-1.495-.10*np.maximum(-y,0),0); return smax(d,r,.006)
    def world(s,f): return lambda x,y,z:f(x,y-Y0,z-Z0)
    # ---- masks at vertices (head space)
    def paint(s,v,stub=0.,kind='short'):
        """returns flush/lip channel, hair-shadow channel"""
        k=s.k; x,y,z=[v[:,i].astype(np.float64) for i in(0,1,2)]; a=np.abs(x)/k['wide']; w=.0252; t=np.sqrt(np.maximum(0,1-(a/w)**2)); zm=.0470; lp=k['lips']; yl=.1072-22*a*a; g=lambda d,q:np.exp(-(d/q)**2)
        cup=1-.16*g(a,.0035); top=zm+.0044*t*lp+.0056*t*cup*lp**.6*.80; bot=zm-.0054*t*lp-.0064*t*lp**.6*.78
        lip=ss(-.0009,.0009,np.minimum(top-z,z-bot))*ss(.0272,.0245,a)*ss(yl-.0125,yl-.009,y)
        fl=.55*g(a-.042,.016)*g(z-.080,.018)*ss(.03,.05,y)+.50*g(a,.013)*g(z-.081,.010)*ss(.09,.10,y)+.55*ss(.074,.080,a)*ss(.02,-.01,np.abs(z-.1)-.03)+.45*g(a-.0335,.018)*g(z-.1165,.0095)*ss(.06,.08,y)+.28*g(a,.018)*g(z-.012,.010)*ss(.07,.09,y)
        red=np.clip(np.where(lip>.5,.5+.5*lip,np.minimum(fl,1)*.5+lip*.5),0,1)
        inside=(y<yl-.0095)&(np.abs(z-zm)<.0016)&(a<w)&(y>yl-.03)
        eb=s.brow_mask(x,y,z)*(.80-.22*k['fem']); hl=s.hair_mask(x,y,z,kind); ear=ss(.0015,.0045,s.core(x,y,z)-s.crop)*ss(.056,.062,a); hs=ss(-.005,.006,hl)*(.92 if kind=='buzz' else .8)*(1-ear) if kind else 0*x; bd=stub*np.clip(s.beard_mask(x,y,z)*1.15,0,1)*(1-ss(.0015,.0045,s.core(x,y,z)-s.beard*1.6)*ss(.056,.062,a))
        return red,np.clip(np.maximum(np.maximum(eb,hs),bd),0,1),inside
    def brow_mask(s,x,y,z):
        a=np.abs(x)/s.k['wide']; zc=.1315+.0055*np.sin(np.clip((a-.010)/.040,0,1)*math.pi*.80)-.004*ss(.040,.054,a); return ss(.0052,.0020,np.abs(z-zc))*ss(.009,.013,a)*ss(.055,.046,a)*ss(.04,.06,y)
    def beard_mask(s,x,y,z):
        a=np.abs(x)/s.k['wide']; up=np.interp(a,[0,.020,.030,.045,.060,.068],[.0665,.0665,.0600,.0590,.0780,.1080]); lo=np.interp(y,[-.02,.02,.05,.09],[.040,.010,-.016,-.012]); m=ss(-.004,.005,up-z)*ss(-.006,.010,z-lo)*ss(-.004,.012,y+.004); lipz=ss(1.,1.22,np.sqrt((a/.0275)**2+((z-.0468)/np.where(z>.0468,.0112,.0125))**2)); under=1-ss(.024,.030,z)*ss(.0385,.034,z)*ss(.016,.009,a)*0
        return m*lipz*under
    def hair_mask(s,x,y,z,kind):
        """>0 inside the hair area; metres-ish"""
        az=np.degrees(np.arctan2(np.abs(x),y)); T={'short':([0,18,34,44,56,68,80,92,104,125,180],[.196,.197,.190,.176,.158,.142,.112,.103,.088,.050,.036]),'buzz':([0,18,34,46,58,70,80,92,104,125,180],[.199,.201,.196,.180,.162,.146,.116,.108,.094,.056,.042]),'back':([0,16,32,46,58,70,82,94,106,125,180],[.197,.194,.184,.168,.150,.132,.102,.098,.082,.052,.030]),'curl':([0,18,34,46,58,70,82,94,106,125,180],[.194,.192,.182,.166,.150,.132,.100,.098,.080,.042,.020])}[kind]
        return z-np.interp(az,*T)+.0022*noise(x,y,z,170,9)
class Hand:
    """right hand hanging down: palm to -x, thumb to +y, fingers to -z, wrist at origin"""
    def __init__(s,f=1.): s.f=f; s.F=((.0335,.064,.0098),(.0115,.073,.0102),(-.0105,.068,.0098),(-.0310,.053,.0086))
    def joints(s,i):
        y,l,r=s.F[i]; k=(.003,y,-.0880+.006*abs(i-1.2)*.8); c=(.10,.34,.42) if i<3 else(.14,.40,.46); p=[k]; an=.0
        for ln,b in zip((l*.47,l*.29,l*.24),c): an+=b+.05*i; q=p[-1]; p.append((q[0]-math.sin(an)*ln,q[1]+(.0015-i*.0012),q[2]-math.cos(an)*ln))
        return p,r
    def f_(s,x,y,z):
        d=rc(x,y,z,(0,0,.060),(0,0,.004),.0265,.0235)*1.; d=smin(ell(x,y,z,(0,0,.030),(.0215,.0285,.060)),ell(x,y,z,(0,.0,-.002),(.0185,.0270,.022)),.012)
        for i in range(4):
            p,r=s.joints(i); d=smin(d,rc(x,y,z,(.0005,p[0][1]*.52,-.012),(p[0][0]-.0015,p[0][1],p[0][2]+.004),.0135,.0120),.012)
        d=smin(d,rc(x,y,z,(-.006,.014,-.018),(-.012,.034,-.048),.0145,.0135),.012); d=smin(d,rc(x,y,z,(-.007,-.022,-.022),(-.007,-.028,-.066),.0115,.0110),.012)
        d=smax(d,-ell(x,y,z,(-.0250,.002,-.056),(.0120,.020,.026)),.012)
        fg=None
        for i in range(4):
            p,r=s.joints(i); e=None
            for a,b,ra,rb in zip(p[:-1],p[1:],(r*1.02,r*.93,r*.86),(r*.93,r*.85,r*.72)): q=rc(x,y,z,a,b,ra,rb); e=q if e is None else smin(e,q,.0035)
            for q in p[1:3]: e=smin(e,ell(x,y,z,(q[0]+.0012,q[1],q[2]),(r*.90,r*.965,r*1.05)),.006)
            t=p[3]; n=(t[0]+r*.62,t[1],t[2]+.0045); e=smax(e,-ell(x,y,z,(n[0]+.0016,n[1],n[2]),(.0022,r*.62,.0068)),.0008)
            fg=e if fg is None else np.minimum(fg,e)
            d=smin(d,ell(x,y,z,(p[0][0]+.0050,p[0][1],p[0][2]),(.0078,.0082,.0105)),.009)
        d=smin(d,fg,.0060)
        T=[(-.010,.026,-.030),(-.0165,.0475,-.056),(-.0205,.0550,-.0800),(-.0245,.0580,-.0980)]
        for a,b,ra,rb in zip(T[:-1],T[1:],(.0145,.0112,.0104),(.0112,.0102,.0080)): d=smin(d,rc(x,y,z,a,b,ra,rb),.0060)
        return d
    def nails(s,x,y,z):
        m=np.zeros_like(x)
        for i in range(4): p,r=s.joints(i); t=p[3]; m=np.maximum(m,ss(1.15,.95,np.sqrt(((y-t[1])/(r*.62))**2+((z-t[2]-.0045)/.0068)**2))*ss(.0,.002,x-t[0]-r*.35))
        return m

# ---------- clothed body ----------
AR=((.178,-.02,1.415),(.232,-.035,1.145),(.262,.005,.895)); LG=((.09,0,.92),(.10,.012,.50),(.105,-.015,.09))
class Body:
    """one-piece garment surface: torso rings, limbs, tension folds, pockets. x>0 is the figure's right"""
    def __init__(s,sex='m',belly=0.,over=True,coat=False,seed=1,build=1.):
        s.f=sex=='f'; s.b=belly; s.over=over; s.coat=coat; s.sd=seed; f=s.f; k=.91 if f else 1.; hp=.171 if f else .163
        R=[(.780,-.006,hp-.004,.112),(.86,-.008,hp,.119),(.92,-.008,hp+.002,.121+belly*.2),(.985,-.006,(.156 if not f else .153),.115+belly*.8),(1.06,-.006,.147*k,.108+belly),(1.14,-.010,.147*k,.108+belly*.8),(1.23,-.014,.160*k,.115+belly*.35),(1.31,-.018,.170*k,.119),(1.38,-.022,.158*k,.108),(1.43,-.024,.118*k,.086),(1.47,-.022,.078,.070),(1.52,-.018,.066,.064)]
        from scipy.interpolate import PchipInterpolator as I
        R=np.array(R); s.fy,s.rx,s.ry=[I(R[:,0],R[:,i]) for i in(1,2,3)]; s.ar=(.93 if f else 1.)*build
    def torso(s,x,y,z):
        q=np.clip(z,.78,1.52); cy,rx,ry=[g(q).astype(F) for g in(s.fy,s.rx,s.ry)]; u,v=np.abs(x)/rx,np.abs(y-cy)/ry; e=2.35; n=(u**e+v**e)**(1/e); d=(n-1)*np.minimum(rx,ry)*(.55+.45*np.minimum(rx/ry,1)); a=np.abs(x)
        d=smin(d,ell(a,y,z,(.074,-.070,.905),(.080,.072,.082)),.05) # seat
        d=smin(d,ell(a,y,z,(.074,.062 if s.f else .040,1.295 if s.f else 1.325),(.066,.062,.060) if s.f else (.095,.056,.075)),.045 if s.f else .06) # chest
        d=smin(d,ell(a,y,z,(.085,-.085,1.33),(.070,.040,.090)),.05); d=smax(d,-ell(a,y,z,(0,-.142,1.18),(.020,.030,.18)),.03)
        d=smin(d,rc(a,y,z,(.036,-.036,1.492),(.160,-.026,1.408),.031*s.ar,.036*s.ar),.040)
        return d
    def arm(s,x,y,z):
        a=np.abs(x); A,B,C=AR; r=s.ar; d=rc(a,y,z,(.176,-.022,1.384),B,.0540*r,.0465*r); d=smin(d,ell(a,y,z,(.178,-.022,1.384),(.054*r,.060*r,.066)),.03); d=smin(d,rc(a,y,z,B,C,.0465*r,.0345*r),.02); return smin(d,ell(a,y,z,(.238,-.026,1.085),(.047*r,.049*r,.075)),.03)
    def leg(s,x,y,z):
        a=np.abs(x); A,B,C=LG; d=rc(a,y,z,(.092,.002,.90),B,.0905 if s.f else .0880,.0640); d=smin(d,rc(a,y,z,(.100,.008,.52),(.104,-.012,.12),  .0630,.0590),.03); return smin(d,ell(a,y,z,(.103,-.022,.37),(.060,.064,.13)),.03)
    def folds(s,x,y,z,dt,da,dl):
        """cloth tension: rings bunched at elbows, knees and ankles, rays from armpit and crotch, blousing over the belt"""
        a=np.abs(x); sd=s.sd+(x>0)*3.7; n=noise(x,y,z,11,s.sd); n2=noise(x,y,z,27,s.sd+1); rg=lambda p:(1-np.abs(np.sin(p)))**1.6; arm=ss(.02,-.006,da-np.minimum(dt,dl)); w=0*x
        t,L=seg(a,y,z,AR[0],AR[1]); u,L2=seg(a,y,z,AR[1],AR[2]); se=np.where(z>AR[1][2],(t-1)*L,u*L2); inn=.45+.55*ss(-.04,.04,y+.03)
        w+=arm*.0042*rg(se*88+n*2.6+sd+y*14)*np.exp(-(se/.085)**2)*inn; w+=arm*.0028*rg(se*120+n*2.2+y*9)*ss(.12,.21,se); w+=arm*.0022*rg(se*46+n*3+a*40+sd)*ss(-.05,-.14,se)*ss(-.27,-.20,se)
        r_=np.sqrt((a-.150)**2+(z-1.335)**2); an=np.arctan2(z-1.335,.150-a); fr=ss(.0,.05,np.abs(y+.02)); w+=(1-arm)*.0021*rg(an*3.4+n*2.4+sd)*ss(.030,.060,r_)*ss(.150,.070,r_)*fr
        r2=np.sqrt((a-.012)**2+(z-.845)**2); a2=np.arctan2(z-.845,a-.012); w+=ss(.03,.0,np.minimum(dl,dt))*.0026*rg(a2*3.2+n*2.2+sd)*ss(.030,.065,r2)*ss(.160,.080,r2)*ss(-.02,.03,y)*(1-arm)
        lg=ss(.86,.78,z)*(1-arm); w+=lg*.0040*rg(z*74+n*2.8+sd-y*16)*np.exp(-((z-.51)/.085)**2)*(.45+.55*ss(.05,-.03,y)); w+=lg*.0056*rg(z*98+n*2.4+sd+y*10)*np.exp(-((z-.185)/.075)**2); w+=lg*.0020*rg(z*30+n*3.4+a*26+sd)*ss(.36,.28,np.abs(z-.5)-.05)
        an3=np.arctan2(y,x); w+=(1-arm)*.0040*rg(an3*9+n*2.2+z*12)*np.exp(-((z-1.045)/.045)**2)+(1-arm)*.0026*rg(z*52+n*3.2+x*9)*np.exp(-((z-1.09)/.055)**2)*ss(.04,.10,a)
        return -w+.0016*n+.0009*n2-.0004
    def pock(s,x,y,z):
        """raised pockets, flaps, seams: returns thickness and accent mask"""
        a=np.abs(x); bx=lambda cx,cz,w,h,r=.006:np.maximum(np.abs(a-cx)-w+r,0)**2+np.maximum(np.abs(z-cz)-h+r,0)**2; sm=lambda q,r=.006:ss(.0015,-.0015,np.sqrt(q)-r); fr=ss(.02,.05,y); t=0*x
        t+=fr*(.0028*sm(bx(.082,1.318,.040,.042))+.0022*sm(bx(.082,1.345,.0415,.016))-.0012*sm(bx(.082,1.318,.0445,.0465))*0)
        if s.over: sd=ss(-.02,.02,a-.10)*ss(.88,.87,z); hz=lambda cz,h:ss(h+.0015,h-.0015,np.abs(z-cz)); yy=ss(.042,.039,np.abs(y-.004)); t+=sd*yy*(.0034*hz(.700,.068)+.0024*hz(.752,.020)); t-=.0016*ss(.0018,.0,np.abs(z-1.405))*ss(.03,.05,np.abs(y))*ss(.16,.14,a)
        return t
    def field(s,x,y,z):
        dt,da,dl=s.torso(x,y,z),s.arm(x,y,z),s.leg(x,y,z); cr=ss(.815,.850,z); d=np.where(z<.815,dl,smin(dt,dl,.035)*cr+dl*(1-cr)) ; k=ss(1.300,1.375,z)*.060+.004; h=np.maximum(k-np.abs(d-da),0)/k; d0=np.minimum(d,da)-h*h*h*k/6
        d0=d0+s.folds(x,y,z,dt,da,dl)-s.pock(x,y,z)
        if s.coat:
            q=np.clip(z,.50,1.46); fl=ss(1.05,.50,z); rx=s.rx(np.maximum(q,.80)).astype(F)+.020+.040*fl; ry=s.ry(np.maximum(q,.80)).astype(F)+.022+.038*fl; cy=s.fy(np.maximum(q,.80)).astype(F); an=np.arctan2(y,x); pl=1+fl*.05*np.sin(an*7+noise(x,y,z,5,3)*2); u,v=np.abs(x)/(rx*pl),np.abs(y-cy)/(ry*pl); n=(u**2.3+v**2.3)**(1/2.3); c=(n-1)*np.minimum(rx,ry)*.9; c=smin(c,ell(np.abs(x),y,z,(.074,.066,1.295),(.074,.066,.070)),.04); c=smin(c,rc(np.abs(x),y,z,(.045,-.034,1.505),(.160,-.026,1.430),.038,.048),.04); c=smin(c,da-.0065,ss(1.300,1.375,z)*.06+.004)+.0030*noise(x,y,z,13,8)*1.
            open_=np.maximum(.020+.055*fl+.030*ss(1.30,1.45,z)-np.abs(x),-y); c=np.maximum(c,open_); c=np.maximum(np.maximum(c,.500-z),z-1.490); inner=smin((n-1)*np.minimum(rx,ry)*.9+.007,da+.0005,.004); c=np.maximum(c,-inner*(z<1.0)-1e9*(z>=1.0)) if 0 else c
            s.ct=c; d0=np.minimum(d0,c)
        rn=np.sqrt(x*x+(y+.022)**2); d0=np.maximum(d0,-np.maximum(np.maximum(-(z-(1.428 if not s.over else 1.440)-np.abs(x)*1.15)*.66,-y),(.0445 if s.f else .0490)-rn)) if not s.coat else d0; d0=np.maximum(d0,z-1.485); d0=np.maximum(d0,.120-z); e=seg(np.abs(x),y,z,AR[1],AR[2])[0]; return np.maximum(d0,np.where((e>.8)&(np.abs(x)>.17),(e-.955)*.254,-1))
    def coatd(s,x,y,z): s.field(x,y,z); return s.ct
def weights(b,v):
    """two-bone weights from the undressed field"""
    x,y,z=[v[:,i].astype(np.float64) for i in range(3)]; a=np.abs(x); r=x>0; n=len(v); W=np.zeros((n,3)); q=np.clip(z,.78,1.52); u,w=a/b.rx(q),np.abs(y-b.fy(q))/b.ry(q); dt=((u**2.35+w**2.35)**(1/2.35)-1)*.13; da,dl=b.arm(x,y,z),b.leg(x,y,z); arm=(da<np.minimum(dt,dl)-.004)&(z<1.34)&(a>.15)|(a>.215)
    k=z>=1.02; W[:]=np.stack([0*z,0*z+1,ss(.94,1.06,z)*.5],1); m=(z>=1.02)&(z<1.10); W[m]=np.stack([0*z,0*z+1,.5+.5*ss(1.02,1.10,z)],1)[m]; m=(z>=1.10)&(z<1.40); W[m]=np.stack([0*z+1,0*z+2,ss(1.10,1.25,z)],1)[m]; m=z>=1.40; W[m]=np.stack([0*z+2,0*z+3,ss(1.44,1.52,z)*.85],1)[m]
    so=np.where(r,8,5); up=(z>1.30)&~arm; sh=ss(-.004,.050,dt+(a-.150)*.35); m=up&(sh>0)&(a>.09); W[m]=np.stack([0*z+2,so,sh],1)[m]; m=arm&(z>1.24); W[m]=np.stack([0*z+2,so,np.maximum(sh,ss(1.40,1.33,z))],1)[m]
    e=np.where(z>1.145,z-1.145,z-1.145); m=arm&(z<=1.24); W[m]=np.stack([so,so+1,1-ss(1.095,1.195,z)],1)[m]; m=arm&(z<1.0); W[m]=np.stack([so+1,so+2,1-ss(.880,.925,z)],1)[m]
    lo=np.where(r,14,11); m=(z<.98)&~arm; W[m]=np.stack([0*z,lo,(1-ss(.82,.98,z))*ss(-.004,.018,a)*.999],1)[m]; m=(z<.66)&~arm; W[m]=np.stack([lo,lo+1,1-ss(.43,.57,z)],1)[m]; m=(z<.27)&~arm; W[m]=np.stack([lo+1,lo+2,1-ss(.07,.13,z)],1)[m]; return W,arm
def boot(x,y,z):
    """work boot, right foot at x=.106, toe +y"""
    x=x-.106; d=rc(x,y,z,(0,-.014,.160),(0,-.012,.090),.0480,.0480); d=smin(d,rc(x,y,z,(0,-.034,.056),(0,.040,.064),.0430,.0420),.035); d=smin(d,rc(x,y,z,(.002,.045,.050),(.004,.116,.043),.0430,.0380),.03); d=smax(d,.020-z,.006)
    hw=.0100+.0085*ss(-.04,.08,y); d=smin(d,smax(np.sqrt((np.maximum(np.abs(x-.002)-hw,0))**2+(np.maximum(np.abs(y-.0385)-.0890,0))**2)-.0300,np.abs(z-.0125)-.0125,.004),.004); d=smax(d,-np.maximum(np.maximum(np.abs(y+.004)-.014,z-.009),0*x-1)-0,.003)
    d=d+.0012*noise(x,y,z,30,4)-.0014*ss(.004,.0,np.abs(y-.075+z*.25))*ss(.03,.05,z); return np.maximum(d,z-.170)
