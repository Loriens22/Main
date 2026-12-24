"""Skins of the house under Mars: bristle, wool, damask, newsprint, black iron, brass, boot leather, soap, bathroom tile, agate, gypsum, bread and rind. python3 house.py [names]"""
import sys; from multiprocessing import Pool
from lib import *
from giant import crack,grain
from PIL import Image,ImageDraw,ImageFont
N=1024
def coir(): # a doormat: tufts of stiff fibre, standing up, trodden flat in places
    X,Y=grid(N); (d1,d2),i=worley(N,5200,201); t=rng(202).random(5200)[i]; h=np.clip(1-d1/.62,0,1)**.6; f=noise(N,1.0,203,40); y,x=np.mgrid[0:N,0:N]; sw=noise(N,2.2,204,2); worn=ss(.55,.75,noise(N,2.2,205,1)); a=mix(col('4c3419'),col('a87b42'),h*.55+t*.35+f*.15); a*=(.28+.72*h)[...,None]; a=mix(a,col('9c5a3a'),ss(.5,.8,sw)*.35*h+worn*.25); save('coir',a,h*(.8+.4*t)*(1-.4*worn)+f*.12,.92,0,ns=22,ao=.25+.75*ss(.05,.6,h))
def felt(): # coat wool: matted, bobbled, moth-eaten
    f=noise(N,1.05,211,26); b=noise(N,2.1,212,1); X,Y=grid(N); tw=.5+.5*np.sin((X*150+Y*150)*2*np.pi+noise(N,2,213,4)*5); r=rng(214); bob=1-ss(.35,1.,dots(N,r.random((420,2)),.0055)); hole=1-ss(.7,1.05,dots(N,r.random((9,2)),.012)+(noise(N,1.6,215,8)-.5)*.8); a=mix(col('5e5e60'),col('a5a49e'),f*.5+tw*.22+b*.25); a=mix(a,col('c4c0b4'),bob*.45); a=mix(a,col('141210'),hole*.95); d=ss(.55,.8,noise(N,1.9,216,2)); a=mix(a,col('8a5a40'),d*.35); save('felt',a,tw*.14+f*.22+bob*.45-hole*.5,.96,0,ns=12,tint=1-np.clip(hole+d*.35,0,1))
def damask(): # the pattern repeats. It has eyes in it, if you look, and if you do not
    X,Y=grid(N); k=3; u=(X*k)%1-.5; v=(Y*k)%1-.5; sh=((np.floor(X*k)%1)); u2=((X*k+.5)%1)-.5; v2=((Y*k+.5)%1)-.5
    def motif(u,v):
        r=np.hypot(u,v*.8); a=np.arctan2(v,u); lid=np.abs(v)-(.085*np.clip(1-(u/.20)**2,0,1)); eye=1-ss(-.004,.010,lid); iris=1-ss(.050,.058,np.hypot(u,v)); pup=1-ss(.022,.028,np.hypot(u*2.2,v*.8)); leaf=1-ss(-.01,.012,np.abs(r-.31-.055*np.cos(a*8))-.020*(1.2+np.cos(a*8))); leaf2=1-ss(-.01,.01,np.abs(r-.22-.03*np.cos(a*6+np.pi))-.010); stem=1-ss(.006,.012,np.abs(u-.03*np.sin(v*18))+100*(np.abs(v)<.12)); lash=(1-ss(.10,.30,np.abs(np.sin(a*9))))*ss(.0,.01,lid)*(1-ss(.05,.075,lid)); return np.clip(eye-iris*.75+pup+0,0,1),np.clip(leaf+leaf2+stem*.8+lash*.7,0,1)
    e1,l1=motif(u,v); e2,l2=motif(u2,v2); p=np.clip(np.maximum(e1,e2)+np.maximum(l1,l2),0,1); f=noise(N,1.3,221,10); b=noise(N,2.2,222,1); st=ndi.gaussian_filter1d(noise(N,1.5,223,4),50,axis=0,mode='wrap'); damp=ss(.52,.66,st*.6+b*.4); seam=1-ss(.0015,.003,np.abs(X-.5)); wear=ss(.62,.8,noise(N,1.7,224,5)); a=mix(col('5a6a4c'),col('6f7f5c'),f); a=mix(a,col('b9ab78'),p*(.80-.55*wear)); a=mix(a,col('4a3a26'),damp*.55); a=mix(a,col('c9c2ac'),ss(.78,.9,noise(N,1.5,225,7))*.7); a=mix(a,col('2a2a20'),seam*.7); save('damask',a*(.92+.12*f)[...,None],p*.22+f*.06-seam*.2+damp*.05*noise(N,1.3,226,14),.62-.22*p*(1-wear)+.2*damp,.0,ns=9)
def newsprint(): # yellowed; four columns; nothing in it can be read, thank God
    r=rng(231); im=Image.new('L',(N,N),0); d=ImageDraw.Draw(im); y=20
    for c in range(4):
        x0=int(c*N/4)+14; x1=int((c+1)*N/4)-14; y=16
        while y<N-20:
            if r.random()<.06:
                h=int(r.integers(18,34)); x=x0
                while x<x1-12: w=int(r.integers(10,34)); d.rectangle([x,y,min(x+w,x1),y+h-6],fill=235); x+=w+9
                y+=h+8; continue
            if r.random()<.02: h=int(r.integers(70,130)); d.rectangle([x0,y,x1,y+h],fill=130); y+=h+12; continue
            x=x0
            while x<x1-4: w=int(r.integers(4,18)); d.rectangle([x,y,min(x+w,x1),y+4],fill=int(r.integers(150,225))); x+=w+4
            y+=9
        d.line([int((c+1)*N/4),10,int((c+1)*N/4),N-10],fill=90)
    k=np.asarray(im)/255.; ph=ss(.45,.55,noise(N,1.4,232,6)); k=np.where((k>.5)&(k<.52),ph*.8,k); f=noise(N,1.3,233,12); b=noise(N,2.2,234,1); fold=1-ss(.002,.006,np.minimum(np.abs(np.mgrid[0:N,0:N][0]/N-.5),np.abs(np.mgrid[0:N,0:N][1]/N-.5))); a=mix(col('b7a06c'),col('d3c294'),b*.7+f*.3); a=mix(a,col('2c2620'),blur(k,.7)*.78); a=mix(a,col('7c5a34'),ss(.6,.8,noise(N,1.9,235,2))*.5+fold*.4); save('newsprint',a,f*.12+b*.2-fold*.3,.9,0,ns=7)
def castiron(): # blackleaded for a hundred years and then left
    b=noise(N,2.1,241,1); f=noise(N,1.3,242,18); pit=1-ss(.4,1.,dots(N,rng(243).random((1900,2)),.0028)); ru=ss(.56,.72,b*.5+noise(N,1.5,244,5)*.5); a=mix(col('17181a'),col('33353a'),f*.6+b*.3); a=mix(a,mix(col('4a2414'),col('9a4a22'),f),ru*.85); a=mix(a,col('0c0b0b'),pit*.6); a=mix(a,col('8f5d44'),ss(.72,.9,noise(N,1.8,245,3))*.35); save('castiron',a,f*.16-pit*.3+ru*f*.2+b*.1,.38+.45*ru+.12*f,.75*(1-ru)+.05,ns=10,tint=1-ru*.85)
def brass():
    b=noise(N,2.1,251,1); f=noise(N,1.3,252,14); s=scratches(N,260,253,1,.02,.16); d=ss(.50,.70,noise(N,1.6,254,3)*.6+b*.4); a=mix(col('a67c34'),col('caa258'),f*.4+b*.5); a=mix(a,col('4a3418'),d*.75); a=mix(a,col('5f8a74'),ss(.70,.84,noise(N,1.5,255,8))*d*.8); a=mix(a,col('e2c078'),s*.4*(1-d)); save('brass',a,f*.05-s*.06-d*.04,.24+.34*d+.1*f,.92*(1-.5*d),ns=5)
def leather(): # a boot that has been resoled
    (d1,d2),i=worley(N,3800,261); pore=1-ss(0,.10,d2-d1); cr,_=crack(262,240,.030,50,.35); f=noise(N,1.3,263,10); b=noise(N,2.2,264,1); a=mix(col('3a2417'),col('6a4429'),b*.6+f*.3); a=mix(a,col('1c120c'),pore*.35+cr*.7); a=mix(a,col('a06a44'),ss(.6,.82,noise(N,1.7,265,4))*.35); a=mix(a,col('b08a72'),ss(.70,.86,noise(N,1.9,266,3))*.4); save('leather',a,.5-pore*.12-cr*.35+f*.06,.42+.3*cr+.2*f,0,ns=13,tint=1-np.clip(cr*.6+pore*.2,0,1))
def soap():
    b=noise(N,2.3,271,1); f=noise(N,1.4,272,8); cr,_=crack(273,60,.012,90,.5); X,Y=grid(N); lay=.5+.5*np.sin((Y*7+(b-.5)*1.5)*2*np.pi); a=mix(col('c7b58a'),col('e2d7b4'),b*.6+lay*.25); a=mix(a,col('8a6e44'),cr*.8); a=mix(a,col('efe9d6'),ss(.6,.8,f)*.35); save('soap',a,lay*.08+b*.2-cr*.35+f*.05,.30+.22*f+.3*cr,0,ns=8,tint=1-cr)
def tileold(): # twenty-three times a bathroom tile; the grout has gone to salt
    X,Y=grid(N); k=4; u=np.abs((X*k)%1-.5); v=np.abs((Y*k)%1-.5); e=.5-np.maximum(u,v); id_=rng(281).random((k,k))[(Y*k).astype(int)%k,(X*k).astype(int)%k]; g=1-ss(.018,.030,e); bev=ss(.03,.06,e); cr,_=crack(282,1500,.018,20); f=noise(N,1.4,283,10); st=ndi.gaussian_filter1d(noise(N,1.5,284,3),60,axis=0,mode='wrap'); s=ss(.54,.72,st); a=mix(col('b9c6bd'),col('d8ded2'),id_*.7+f*.2); a=mix(a,col('6b5a44'),cr*.30*(id_>.4)); a=mix(a,col('8a4a2a'),s*.5); a=mix(a,mix(col('d9cfc0'),col('8a7a6a'),f),g); br=(id_>.93); a=mix(a,col('6a4a3a'),br*(1-g)*.9); save('tileold',a,bev*.5*(1-br)+g*f*.3+f*.02,.10+.6*g+.3*s+.6*br*(1-g),0,ns=10,tint=1-np.clip(g+s*.5+br,0,1))
def agate(): # bands round nothing, laid down one winter at a time
    a1=blur(noise(N,3.0,291,1),26); a2=blur(noise(N,2.4,292,2),9); q=(a1-a1.min())/(a1.max()-a1.min())+a2*.10; w=blur(noise(N,1.6,293,10),3)*.03; t=((q+w)*30); b=t%1; id_=rng(294).random(64)[np.floor(t).astype(int)%64]; e=np.minimum(b,1-b); pal=[col(c) for c in('c9b8a8','7a3a26','a8523a','dcd0c2','5a2e2a','8e8a94','b98a5a','3f3a44')]; P=np.array(pal); a=P[(id_*7.99).astype(int)]; a2_=P[(rng(295).random(64)[np.floor(t).astype(int)%64]*7.99).astype(int)]; a=mix(a,a2_,b*.35); a=mix(a,col('efe6dc'),(1-ss(.02,.07,e))*.6); fz=noise(N,1.2,296,30); a=a*(.92+.14*fz)[...,None]; cr,_=crack(297,26,.008,80); a=mix(a,col('e6ded6'),cr*.6); save('agate',a,b*.03-cr*.1,.07+.10*fz+.3*cr,0,ns=4)
def selen(): # gypsum, in blades: silk along its length
    f=noise(N,1.3,301,3,ax=.03) if False else noise(N,1.3,301,3,ay=.03); g=noise(N,1.5,302,2,ay=.05); cl,_=crack(303,70,.010,20,.25); b=noise(N,2.2,304,1); v=ss(.62,.80,noise(N,1.7,305,3)); a=mix(col('b8c2bb'),col('eef0e6'),f*.55+g*.35); a=mix(a,col('fbfaf0'),cl*.7); a=mix(a,col('b5754e'),v*.38); save('selen',a,f*.12+g*.1-cl*.25,.09+.16*f+.25*v+.2*cl,0,ns=6)
def crust(): # bread, or a stone that has been left near bread
    (d1,d2),i=worley(N,460,311); h=np.clip(1-d1/.8,0,1); f=noise(N,1.3,312,12); b=noise(N,2.2,313,1); po=1-ss(.4,1.,dots(N,rng(314).random((700,2)),.005)); a=mix(col('6a3c1c'),col('c08a4c'),b*.45+f*.35+h*.2); a=mix(a,col('2c160a'),ss(.62,.8,noise(N,1.7,315,3))*.7+po*.5); a=mix(a,col('e2d3ae'),ss(.72,.86,noise(N,1.6,316,6))*.6); save('crust',a,h*.25+f*.2-po*.4,.8,0,ns=14)
def slate(): # a school slate, wiped with a sleeve
    b=noise(N,2.1,321,1,ay=.4); f=noise(N,1.4,322,8,ay=.1); sm=ss(.45,.8,noise(N,1.8,323,2,ay=.35)); s=scratches(N,160,324,1,.03,.3); a=mix(col('22262a'),col('3a4146'),b*.6+f*.3); a=mix(a,col('8f938e'),sm*.30+s*.18); save('slate',a,f*.12-s*.08,.72+.12*f,0,ns=6)
REG=dict(coir=coir,felt=felt,damask=damask,newsprint=newsprint,castiron=castiron,brass=brass,leather=leather,soap=soap,tileold=tileold,agate=agate,selen=selen,crust=crust,slate=slate)
def go(k): REG[k](); return k
if __name__=='__main__':
    with Pool(4) as p:
        for k in p.imap_unordered(go,sys.argv[1:] or list(REG)): print(k,flush=True)
