"""Skins of the washing on Jupiter, seen from between the threads: linen, knitting, towelling, ticking, hemp, peg-wood, boiled copper, the sole of an iron. python3 wash.py [names]"""
import sys; from multiprocessing import Pool
from lib import *
from giant import crack,grain
N=1024
def weave(k,seed,slub=.35): # plain weave: over one, under one, no two threads as thick
    r=rng(seed); wx=1+slub*(r.random(k)-.5); wy=1+slub*(r.random(k)-.5); cx=np.concatenate([[0],np.cumsum(wx)])/wx.sum(); cy=np.concatenate([[0],np.cumsum(wy)])/wy.sum(); t=(np.arange(N)+.5)/N; ix=np.searchsorted(cx,t)-1; iy=np.searchsorted(cy,t)-1; u=(t-cx[ix])/(cx[ix+1]-cx[ix]); v=(t-cy[iy])/(cy[iy+1]-cy[iy]); U,V_=np.meshgrid(u,v); I,J=np.meshgrid(ix,iy); over=((I+J)%2).astype(float)
    ux=np.abs(U-.5)*2; vy=np.abs(V_-.5)*2; warp=np.sqrt(np.clip(1-(ux/.92)**2,0,1)); weft=np.sqrt(np.clip(1-(vy/.92)**2,0,1)); hw=warp*(.45+.55*np.where(over>0,np.cos(np.clip(vy,0,1)*np.pi/2),-.3)); hf=weft*(.45+.55*np.where(over<1,np.cos(np.clip(ux,0,1)*np.pi/2),-.3)); top=hw>hf; h=np.maximum(hw,hf); idw=r.random(k)[I]; idf=r.random(k)[J]; ply=np.where(top,np.sin((U*3+V_*2.2)*2*np.pi),np.sin((V_*3+U*2.2)*2*np.pi)); return h,top,np.where(top,idw,idf),ply
def linen():
    h,top,i,p=weave(30,401); b=noise(N,2.2,402,1); f=noise(N,1.1,403,30); gap=1-ss(.0,.28,h); a=mix(col('b9b3a4'),col('f4f0e6'),h*.75+i*.18); a*=(1+.05*p*(h>.3))[...,None]; a=mix(a,col('5a5348'),gap*.75); a=mix(a,col('cdbf9e'),ss(.6,.85,b)*.25); a*=(.93+.14*f)[...,None]; save('linen',a,h*.9+p*.05*h+f*.03,.88-.08*h,0,ao=np.clip(.35+.75*h,0,1),ns=11)
def knit(): # stocking stitch: rows of Vs, each one going into the last
    kx,ky=9,12; X,Y=grid(N); r=rng(411); row=(Y*ky); H=np.zeros((N,N)); ID=np.zeros((N,N)); PL=np.zeros((N,N))
    for s in(-1,1):
        for dy in(-1,0,1):
            j=np.floor(row)+dy; v=row-j; u=(X*kx)%1-.5; # a leg leans from the bottom middle out to the top
            t=np.clip(v/1.35,0,1); cx=s*(.055+.235*np.sin(t*np.pi*.62)); wd=.225*np.sin(np.clip(t,0.02,.98)*np.pi)**.45; d=np.abs(u-cx)/np.maximum(wd,.02); q=np.sqrt(np.clip(1-d*d,0,1))*np.where((v>=0)&(v<=1.35),1,0)*(1-.35*t); m=q>H; H=np.where(m,q,H); ID=np.where(m,r.random((ky,kx))[(j.astype(int))%ky,np.floor(X*kx).astype(int)%kx],ID); PL=np.where(m,np.sin(((u-cx)*s*7+v*3.6)*2*np.pi),PL)
    f=noise(N,1.0,412,40); b=noise(N,2.1,413,1); a=mix(col('77736c'),col('eceae4'),H*.8+ID*.12); a*=(1+.10*PL*(H>.2))[...,None]; a=mix(a,col('2c2a28'),(1-ss(.0,.25,H))*.85); a=mix(a,col('ffffff'),ss(.66,.9,f)*.35); save('knit',a,H+PL*.07*H+f*.06,.95,0,ao=np.clip(.25+.9*H,0,1),ns=13)
def terry(): # towelling: loops, some of them pulled
    (d1,d2),i=worley(N,3400,421); t=rng(422).random(3400)[i]; r0=np.clip(1-d1/.75,0,1); h=np.sqrt(r0)*(.6+.4*t); lp=ss(.10,.32,r0)*(1-ss(.55,.9,r0)*.6); b=noise(N,2.2,423,1); f=noise(N,1.1,424,30); a=mix(col('8d897e'),col('f3efe4'),h*.8+f*.15); a=mix(a,col('5b574d'),(1-ss(0,.2,r0))*.7); a*=(.92+.14*b)[...,None]; save('terry',a,h*.8+lp*.25+f*.05,.97,0,ao=np.clip(.3+.8*h,0,1),ns=11)
def ticking(): # the stripe that mattresses and pillows have, whoever they belong to
    h,top,i,p=weave(40,431,.2); X,Y=grid(N); s=(X*5)%1; st=np.maximum.reduce([1-ss(.028,.034,np.abs(s-.5)),1-ss(.008,.012,np.abs(s-.40)),1-ss(.008,.012,np.abs(s-.60)),1-ss(.004,.008,np.abs(s-.34)),1-ss(.004,.008,np.abs(s-.66))]); b=noise(N,2.2,432,1); a=mix(col('b7ae97'),col('ece3ca'),h*.7+i*.2); a=mix(a,mix(col('26314d'),col('4a5b82'),h),st*(.72+.28*top)); a=mix(a,col('57503f'),(1-ss(0,.25,h))*.6); a=mix(a,col('b79a63'),ss(.64,.86,b)*.35); save('ticking',a,h*.8+p*.04,.9-.06*h,0,ao=np.clip(.4+.7*h,0,1),ns=9)
def hemp(): # yarns lying side by side along a strand, hairs standing off them
    X,Y=grid(N); k=11; w=noise(N,2.0,441,2)*.05; u=((X+w)*k)%1; j=np.floor((X+w)*k)%k; h=np.sqrt(np.clip(1-((u-.5)*2.05)**2,0,1)); r=rng(442).random(k)[j.astype(int)]; tw=np.sin((u*1.3+Y*17+r)*2*np.pi); f=noise(N,1.2,443,6,ay=.12); hair=scratches(N,900,444,1,.02,.09); b=noise(N,2.1,445,1); a=mix(col('5d4a30'),col('c4a878'),h*.55+f*.35+r*.15); a*=(1+.12*tw*h)[...,None]; a=mix(a,col('2a2117'),(1-ss(0,.3,h))*.8); a=mix(a,col('e3cfa4'),hair*.6); a=mix(a,col('6f7268'),ss(.62,.85,b)*.35); save('hemp',a,h*.8+tw*.10*h+f*.12+hair*.12,.92,0,ao=np.clip(.35+.75*h,0,1),ns=11)
def pegwood(): # beech, boiled a great many times
    g=grain(451); g2=grain(452,.5); b=noise(N,2.2,453,1); fl=1-ss(.35,.9,dots(N,rng(454).random((900,2))*[1,1],.0028)); cr,_=crack(455,26,.006,30,.18); f=noise(N,1.3,456,20); a=mix(col('a78d66'),col('ddc9a0'),g*.6+b*.3); a=mix(a,col('8a7050'),ss(.62,.80,g2)*.5); a=mix(a,col('6b5236'),fl*.45); a=mix(a,col('3a2c1c'),cr*.85); a=mix(a,col('8b8c84'),ss(.58,.85,noise(N,2.0,457,1))*.45); save('pegwood',a,g*.18+g2*.12+f*.06-cr*.6-fl*.1,.72+.12*f,0,ns=8)
def copperk(): # planished, scaled, and boiled dry at least once
    (d1,d2),i=worley(N,150,461); dish=ss(.0,1.1,d1); b=noise(N,2.1,462,1); f=noise(N,1.3,463,16); r=rng(464).random(150)[i]; sc=ss(.52,.70,noise(N,1.7,465,3)*.6+b*.4); run=ss(.60,.8,noise(N,1.6,466,2,ay=.08)); a=mix(col('8a4526'),col('c9774a'),dish*.35+f*.25+r*.3); a=mix(a,col('4a2a22'),ss(.55,.75,noise(N,1.9,467,2))*.5); a=mix(a,col('d9d3c4'),sc*.62); a=mix(a,col('5f8f7c'),run*.38); save('copperk',a,dish*-.35+sc*.22+f*.08,np.clip(.34+.10*f+.45*sc+.2*run,.05,1),np.clip(1-sc*.9-run*.6,0,1),ns=8)
def sole(): # an iron, underneath: polished by shirts, one scorch
    s=scratches(N,900,471,1,.10,.6,ang=np.pi/2); s2=scratches(N,120,472,1,.02,.12); b=noise(N,2.1,473,1); f=noise(N,1.3,474,20); sco=ss(.62,.74,noise(N,1.9,475,2)); a=mix(col('6d6f73'),col('b9bcc0'),b*.5+f*.2+s*.25); a=mix(a,col('b88a4a'),ss(.45,.62,noise(N,1.9,475,2))*.45); a=mix(a,col('3a2214'),sco*.85); save('sole',a,s*.10-s2*.12+sco*.25+f*.03,np.clip(.26+.12*f+.45*sco+.08*s,.05,1),np.clip(1-sco*.8,0,1),ns=5)
REG=dict(linen=linen,knit=knit,terry=terry,ticking=ticking,hemp=hemp,pegwood=pegwood,copperk=copperk,sole=sole)
def go(k): REG[k](); return k
if __name__=='__main__':
    with Pool(4) as p:
        for k in p.imap_unordered(go,sys.argv[1:] or list(REG)): print(k,flush=True)
