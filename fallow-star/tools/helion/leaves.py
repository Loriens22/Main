"""The leaves of AURELIA's trees: a sheet of 4 x 2 twigs, painted leaf by leaf with veins, light and shade. -> public/tex/card_city.webp"""
import numpy as np, math, sys
from PIL import Image, ImageDraw, ImageFilter
S=512; K=2; N=S*K; r=np.random.default_rng(5); sheet=Image.new('RGBA',(S*4,S*2),(0,0,0,0))
def rot(P,a): c,s=math.cos(a),math.sin(a); return P@np.array([[c,s],[-s,c]])
def shape(kind,n=26):
    t=np.linspace(0,1,n)
    if kind=='oval': w=.30*np.sin(np.pi*t**.8)**.9
    elif kind=='lance': w=.16*np.sin(np.pi*t**.9)
    elif kind=='heart': w=.42*np.sin(np.pi*t**.55)**.9*(1-.25*t)
    else: w=.3*np.sin(np.pi*t)
    if kind=='heart': w*=1+.10*np.abs(np.sin(t*18))
    if kind=='palm':
        P=[]; 
        for i,(a,l) in enumerate(((-2.1,.45),(-1.2,.78),(-.42,.95),(.42,1.),(1.2,.78),(2.1,.45))): pass
        ang=[-2.2,-1.05,0,1.05,2.2]; ln=[.42,.78,1.,.78,.42]; P=[(0,0)]
        for i,(a,l) in enumerate(zip(ang,ln)):
            P+= [((l*.46)*math.cos(a-.30)+.10,(l*.46)*math.sin(a-.30)),((l*.80)*math.cos(a-.10)+.10,(l*.80)*math.sin(a-.10)),(l*math.cos(a)+.10,l*math.sin(a)),((l*.80)*math.cos(a+.10)+.10,(l*.80)*math.sin(a+.10)),((l*.46)*math.cos(a+.30)+.10,(l*.46)*math.sin(a+.30))]
            if i<4: b=(a+ang[i+1])/2; P.append((.27*math.cos(b)+.10,.27*math.sin(b)))
        return np.array(P)
    return np.vstack([np.stack([t,w],-1),np.stack([t[::-1],-w[::-1]],-1)])
def leaf(im,p,a,l,kind,c,sh=1.,vein=.22):
    P=rot(shape(kind)*l,a)+p; d=ImageDraw.Draw(im); c=np.array(c,float)*sh*(1+r.uniform(-.14,.14)); f=lambda k:tuple(int(max(0,min(255,x*k))) for x in c)+(255,); d.polygon([tuple(q) for q in P],fill=f(1.))
    if kind!='palm':
        h=len(P)//2; d.polygon([tuple(q) for q in np.vstack([P[:h],P[h-1:h],P[:1]])],fill=f(.84)); e=np.array([math.cos(a),math.sin(a)]); n=np.array([-e[1],e[0]]); d.line([tuple(p),tuple(p+e*l*.96)],fill=f(1+vein*1.6),width=max(1,int(l*.030)))
        for t in np.linspace(.18,.8,6):
            for s in(-1,1): q=p+e*l*t; d.line([tuple(q),tuple(q+(e*.55+n*s*.62)*l*.20*math.sin(math.pi*t)**.6)],fill=f(1+vein*.7),width=max(1,int(l*.013)))
    else:
        for b in(-2.2,-1.05,0,1.05,2.2): q=p+rot(np.array([[.1*l,0]]),a)[0]; w=.8*l*(1 if abs(b)<.1 else .78 if abs(b)<1.5 else .4); d.line([tuple(q),tuple(q+np.array([math.cos(a+b),math.sin(a+b)])*w)],fill=f(1.3),width=max(1,int(l*.018)))
def twig(im,p,a,L,w,c=(92,74,52)):
    P=[np.array(p,float)]; A=a
    for i in range(12): A+=r.uniform(-.09,.09); P.append(P[-1]+np.array([math.cos(A),math.sin(A)])*L/12)
    d=ImageDraw.Draw(im)
    for i in range(12): d.line([tuple(P[i]),tuple(P[i+1])],fill=c+(255,),width=max(1,int(w*(1-i/14))))
    return np.array(P),A
def cell(i,fn):
    im=Image.new('RGBA',(N,N),(0,0,0,0)); fn(im); im=im.resize((S,S),Image.LANCZOS); sheet.paste(im,((i%4)*S,(i//4)*S))
def spray(kind,cols,n,l,side=5,gap=1.,ln=.92):
    def f(im):
        P,A=twig(im,(N*.5,N*.985),-math.pi/2,N*ln*.92,N*.014); tw=[(P,1.)]
        for k in range(side): i=2+int(k*9/side); s=1 if k%2 else -1; Q,_=twig(im,P[i],-math.pi/2+s*r.uniform(.55,.95),N*(.42-.024*i),N*.008); tw.append((Q,.8))
        L=[]
        for Q,q in tw:
            for t in np.linspace(.12,1,int(n*q)): j=min(11,int(t*12)); o=Q[j]+(Q[j+1]-Q[j])*(t*12-j if j<12 else 0); a=math.atan2(*(Q[j+1]-Q[j])[::-1]); L.append((o,a,t))
        r.shuffle(L)
        for z,(o,a,t) in enumerate(L):
            for s in(-1,1): b=a+s*r.uniform(.5,1.15); leaf(im,o,b,N*l*r.uniform(.7,1.1)*(1-.25*t),kind,cols[r.integers(len(cols))],.62+.5*z/len(L))
    return f
G=[(94,124,52),(80,112,44),(112,138,60),(70,98,40)]; Y=[(168,170,58),(186,180,66),(146,158,54),(198,182,72)]; R=[(150,48,30),(172,64,34),(128,36,28),(190,88,44)]; P_=[(62,92,46),(52,80,40),(76,104,52)]; B=[(66,104,44),(84,122,54),(56,90,38)]
cell(0,spray('heart',G,11,.165,6)); cell(2,spray('palm',R,9,.13,6))
def locust(im):
    P,A=twig(im,(N*.5,N*.985),-math.pi/2,N*.9,N*.012)
    for k in range(9):
        i=1+k; s=1 if k%2 else -1; Q,_=twig(im,P[min(i,12)],-math.pi/2+s*r.uniform(.7,1.1),N*.40*(1-.05*k),N*.005,(150,150,80)); c=Y[r.integers(4)]
        for t in np.linspace(.12,1,12): j=min(11,int(t*12)); o=Q[j]; a=math.atan2(*(Q[j+1]-Q[j])[::-1]); [leaf(im,o,a+q*1.15,N*.058*(1-.35*t),'oval',c,.75+.35*r.random(),.1) for q in(-1,1)]
cell(1,locust); cell(3,spray('oval',P_,12,.105,6)); cell(4,spray('oval',B,17,.075,8))
def grass(im):
    d=ImageDraw.Draw(im)
    for i in range(120):
        x=N*(.5+r.normal()*.13); L=N*r.uniform(.35,.95); b=r.uniform(-.5,.5)+(x/N-.5)*1.4; c=np.array([(118,140,62),(150,152,78),(92,122,54),(176,164,98)][r.integers(4)])*r.uniform(.6,1.1); P=[(x+b*L*.55*t*t,N-L*t*(1-.12*abs(b)*t)) for t in np.linspace(0,1,14)]
        for j in range(13): d.line([P[j],P[j+1]],fill=tuple(int(k) for k in c*(.6+.4*j/13))+(255,),width=max(1,int(N*.0075*(1-j/14))))
        if i%7==0:
            for j in range(9,14): d.ellipse([P[j][0]-N*.007,P[j][1]-N*.012,P[j][0]+N*.007,P[j][1]+N*.012],fill=(206,190,140,255))
cell(5,grass)
def flowers(im):
    d=ImageDraw.Draw(im)
    for i in range(46):
        x=N*(.5+r.normal()*.17); L=N*r.uniform(.3,.86); b=r.uniform(-.35,.35); P=[(x+b*L*.5*t*t,N-L*t) for t in np.linspace(0,1,10)]; d.line(P,fill=(84,112,52,255),width=int(N*.005))
        for t in(.25,.45): j=int(t*10); leaf(im,np.array(P[j]),-math.pi/2+r.choice([-1,1])*r.uniform(.5,1.),N*.11,'lance',(86,118,56),r.uniform(.7,1.05))
        c=[(236,232,222),(206,178,226),(240,206,120),(232,236,240)][r.integers(4)]; q=np.array(P[-1]); R0=N*r.uniform(.022,.036)
        for k in range(8): a=k*math.pi/4+r.random()*.2; e=q+np.array([math.cos(a),math.sin(a)*.8])*R0*.75; d.ellipse([e[0]-R0*.55,e[1]-R0*.42,e[0]+R0*.55,e[1]+R0*.42],fill=tuple(int(z*r.uniform(.82,1.)) for z in c)+(255,))
        d.ellipse([q[0]-R0*.35,q[1]-R0*.3,q[0]+R0*.35,q[1]+R0*.3],fill=(206,152,40,255))
cell(6,flowers)
def ivy(im):
    for k in range(7):
        P,A=twig(im,(N*(.14+.12*k),2),math.pi/2+r.uniform(-.12,.12),N*r.uniform(.55,.97),N*.006,(96,86,58))
        for t in np.linspace(.02,1,17): j=min(11,int(t*12)); leaf(im,P[j]+r.uniform(-1,1,2)*N*.01,math.pi/2+r.uniform(-1.5,1.5),N*.075*r.uniform(.7,1.15)*(1-.3*t),'heart',B[r.integers(3)],r.uniform(.6,1.1))
cell(7,ivy)
# colour runs out under the edge so that small copies do not get a dark rim
a=np.asarray(sheet).astype(float); al=a[...,3:]/255; c=a[...,:3]*al; bl=np.asarray(Image.fromarray(np.uint8(c)).filter(ImageFilter.GaussianBlur(9))).astype(float); ba=np.asarray(Image.fromarray(np.uint8(al[...,0]*255)).filter(ImageFilter.GaussianBlur(9))).astype(float)[...,None]/255; fill=bl/np.maximum(ba,.02); out=np.where(al>.5,a[...,:3],np.clip(fill,0,255)); Image.fromarray(np.uint8(np.concatenate([out,a[...,3:]],-1))).save(sys.argv[1],quality=90,method=6,exact=True); Image.composite(sheet,Image.new('RGBA',sheet.size,(70,80,96,255)),sheet).convert('RGB').resize((1024,512)).save(sys.argv[2])
