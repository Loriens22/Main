"""Skins of the Solstice: ceram (white ceramic armour, hairline joints, tiny print), etch (black glass with a machined relief)"""
from gen import *
from PIL import Image, ImageDraw, ImageFont
def ceram():
    # 12 m to the tile, 6 mm to the pixel: big quiet plates, with small ones where somebody has to get at something
    n=2048; D,I,R=panels(n,711,6,.10); r=rng(712); t=r.random(len(R))[I]; seam=ss(.00045,.0011,D); b=noise(n,2.2,713,1); f=noise(n,1.1,714,20); s2=noise(n,1.7,715,2,ay=.10)
    a=mix(col('dfe3e6'),col('eceeee'),t); a=mix(a,col('cfd6dd'),((t>.80)&(t<.93))*.75); a=mix(a,col('b4bcc4'),(t>=.955)*.85); a*=(.965+.05*b)[...,None]
    pts=[]
    for (x,y,w,h) in R:
        if w*h>.02 and r.random()<.55: continue
        for u in np.arange(.010,w-.006,.020): pts+=[(x+u,y+.0045),(x+u,y+h-.0045)]
        for u in np.arange(.020,h-.012,.020): pts+=[(x+.0045,y+u),(x+w-.0045,y+u)]
    d=1-ss(.7,1.1,dots(n,pts,.0009))
    # print: arrows, numbers, boxes, dotted leaders. None of it can be read from farther than an arm's length, all of it is missed when it is gone
    k=2; im=Image.new('RGBA',(n*k,n*k),(0,0,0,0)); q=ImageDraw.Draw(im); F=[ImageFont.load_default(size=z*k) for z in(9,12,17,26)]; W=['LIFT HERE','NO STEP','VENT','GND','HI VOLT','PURGE 2','RCS 4','ALIGN','PULL','LOX','SEAL 12','TORQUE 9','PORT 7','CAUTION','FILL','BUS A','BUS B','N2','HE','EVA PATH','KEEP CLEAR','DATUM','LOCK','OPEN','ACCESS','05','11','23','A4','C-7','STA 118','STA 204']
    for (x,y,w,h) in R:
        X,Y_=x*n*k,y*n*k; Ww,Hh=w*n*k,h*n*k
        for _ in range(int(r.integers(0,4))):
            if Ww<150 or Hh<110: break
            c=[(150,30,24,215),(38,44,54,235),(38,44,54,235),(38,44,54,235),(38,90,170,210),(214,120,30,220)][int(r.integers(0,6))]; px=X+r.uniform(20,max(21,Ww-130)); py=Y_+r.uniform(18,max(19,Hh-60)); o=r.integers(0,7)
            if o<3: q.text((px,py),W[int(r.integers(0,len(W)))],font=F[int(r.integers(0,3))],fill=c)
            elif o==3: q.rectangle((px,py,px+36,py+14),outline=c,width=3); q.line((px+36,py+7,px+90,py+7),fill=c,width=2); q.ellipse((px+88,py+3,px+96,py+11),fill=c)
            elif o==4: q.polygon([(px,py+22),(px+13,py),(px+26,py+22)],outline=c,width=3); q.text((px+34,py+4),W[int(r.integers(0,len(W)))],font=F[0],fill=c)
            elif o==5: [q.line((px+i*9,py,px+i*9+5,py+16),fill=c,width=3) for i in range(int(r.integers(4,11)))]
            else: q.ellipse((px,py,px+26,py+26),outline=c,width=3); q.line((px+13,py-5,px+13,py+31),fill=c,width=2); q.line((px-5,py+13,px+31,py+13),fill=c,width=2)
    im=np.asarray(im.resize((n,n),Image.LANCZOS)).astype(float)/255; pr=im[...,3]*(.72+.28*(f>.42)); a=mix(a,im[...,:3],pr)
    # ports flush with the skin
    P=[(x+w*r.uniform(.2,.8),y+h*r.uniform(.2,.8)) for (x,y,w,h) in R if w>.09 and h>.09 and r.random()<.6]; pd=dots(n,P,.0036); ring=ss(.78,.9,pd)*(1-ss(1.0,1.12,pd)); hole=1-ss(.55,.62,pd)
    a=mix(a,col('8f979f'),ring*.8); a=mix(a,col('15181c'),hole*.92)
    gr=np.clip(blur(1-seam,7)*1.2+blur(d,4)*.4,0,1)*ss(.35,.7,b); a=mix(a,col('8d877c'),gr*.34+ss(.62,.92,s2)*.10); a*=(.30+.70*seam)[...,None]*(1-.30*d)[...,None]; sc=scratches(n,170,716,1,.004,.03); a=mix(a,col('aab0b5'),sc*.45)
    save('ceram',a,seam*.34+(t-.5)*.05-hole*.25+ring*.06-d*.07+f*.006,np.clip(.20+.10*b+.16*((t>.80)&(t<.93))+.28*(t>=.955)+.22*gr+.12*sc+.10*pr,0,1),.0,ao=.55+.45*seam,ns=7,q=82)
def etch():
    # what lies behind the black panes of the neck: conduits, plates and discs milled out of one block, read only when light rakes over them
    n=1024; D,I,R=panels(n,721,9,.05); r=rng(722); t=r.random(len(R))[I]; X,Y=grid(n); h=ss(.002,.007,D)*(.35+.65*t)
    for _ in range(26): cx,cy,q=r.random(),r.random(),r.uniform(.02,.07); d=np.hypot((X-cx+.5)%1-.5,(Y-cy+.5)%1-.5)/q; h=np.where(d<1,.35+.25*np.floor(d*4)%2*.5+.3*(1-d),h)
    for _ in range(34): y,w=r.random(),r.uniform(.003,.007); e=np.abs((Y-y+.5)%1-.5)/w; lim=((X-r.random())%1)<r.uniform(.15,.6); h=np.maximum(h,np.where((e<1)&lim,.5+.5*np.sqrt(np.clip(1-e*e,0,1)),0))
    b=noise(n,1.8,723,2); a=mix(col('0b0d11'),col('2c3138'),h*.8+.2*b); a=mix(a,col('5a5140'),(t>.86)*.4*h); save('etch',a,h,.24+.22*b+.2*(1-h),.35,ao=.4+.6*h,ns=9,q=82)
def tread():
    # deck of the working spaces: four metre-wide steel plates to the tile, lozenge studs, a bare rim with screws, one plate slotted for the air
    n=1024; X,Y=grid(n); u=(X*2)%1; v=(Y*2)%1; ix=np.floor(X*2).astype(int); iy=np.floor(Y*2).astype(int); e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v)); seam=ss(.004,.011,e); fld=ss(.055,.066,e)
    q=22; gx,gy=u*q,v*q; cx,cy=np.floor(gx),np.floor(gy); a_=np.where((cx+cy)%2>0,1,-1); lx,ly=gx-cx-.5,gy-cy-.5; p_=(lx+a_*ly)*.7071; o_=(lx-a_*ly)*.7071; stud=(1-ss(.72,1.05,np.sqrt((p_/.52)**2+(o_/.15)**2)))*fld
    slot=(ix==1)&(iy==0); sy=np.abs((v*18)%1-.5); sl=(1-ss(.20,.27,sy))*fld*(1-ss(.0,.012,np.abs(np.abs(u-.5)-.0)-.42))*(1-(1-ss(.018,.026,np.abs(u-.5)))); stud=np.where(slot,0,stud); sl=np.where(slot,sl,0)
    pts=[((i+a)/2,(j+b)/2) for i in(0,1) for j in(0,1) for a in(.032,.5,.968) for b in(.032,.5,.968) if not(a==.5 and b==.5)]; d=dots(n,pts,.0068); scr=1-ss(.85,1.05,d); hx=1-ss(.40,.50,d)
    b=noise(n,1.8,733,2); f=noise(n,1.0,734,18); w=noise(n,2.4,735,1); t=np.array([.42,.56,.50,.47])[ix*2+iy]
    a=mix(col('7c838a'),col('a4aab0'),t); a*=(.93+.14*(b-.5)+.05*(f-.5))[...,None]; a=mix(a,col('d2d6d8'),stud*(.25+.55*ss(.45,.7,w))); gr=np.clip(blur((1-seam)+stud*.0,6)*1.3+ss(.50,.80,b)*.5*fld*(1-stud),0,1); a=mix(a,col('3d3a36'),gr*.42)
    a=mix(a,col('c3c8cc'),scr*.7); a=mix(a,col('15171a'),np.maximum(hx*.9,sl*.94)); a*=(.22+.78*seam)[...,None]; sc=scratches(n,120,736,1,.01,.06); a=mix(a,col('c9ced2'),sc*.35)
    save('tread',a,seam*.55+stud*.32-sl*.8+scr*.10-hx*.15,np.clip(.42+.16*b-.16*stud*ss(.4,.7,w)+.22*gr-.1*sc+.3*sl,0,1),.35,ao=(.5+.5*seam)*(1-.6*sl),ns=8,q=80)
def satin():
    # lacquered sheet: nearly nothing, but light on it is never quite still
    n=512; X,Y=grid(n); b=noise(n,1.9,741,1); f=noise(n,.9,742,3,ay=26); w=noise(n,2.2,743,2); a=np.ones((n,n,3))*.90; a*=(.965+.05*b+.03*(f-.5))[...,None]; sc=scratches(n,26,744,1,.01,.05); a=mix(a,np.ones(3)*.98,sc*.3)
    save('satin',a,f*.05+b*.12,np.clip(.27+.12*w+.08*(f-.5)+.1*sc,0,1),.10,ao=1.-.0*b,ns=2.5,q=80)
if __name__=='__main__':
    for k in sys.argv[1:] or ['ceram','etch']: globals()[k](); print(k)
    from lo import f as lo
    for k in sys.argv[1:] or ['ceram','etch']: [lo(f'{OUT}/{k}_{q}.webp') for q in 'ano']
