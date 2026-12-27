"""look.py OUT.png names… : what a sound looks like. pitch up the side (40 Hz to 16 kHz), time along the bottom, 70 dB of range; the wave under it"""
import sys; from try_ import make; from dsp import *; import things
from PIL import Image,ImageDraw
def spec(x,w=240,h=150):
    x=x.mean(0) if x.ndim>1 else x; n=1024 if len(x)<SR*1.5 else 2048; hop=max(1,len(x)//w); p=np.concatenate([np.zeros(n//2),x,np.zeros(n)]); idx=np.arange(n)[None]+hop*np.arange(w)[:,None]; S=np.abs(np.fft.rfft(p[np.minimum(idx,len(p)-1)]*np.hanning(n),axis=1))**2; f=np.geomspace(40,16000,h+1); q=np.fft.rfftfreq(n,1/SR); c=np.concatenate([np.zeros((w,1)),np.cumsum(S,1)],1); lo=np.searchsorted(q,f[:-1]); hi=np.maximum(np.searchsorted(q,f[1:]),lo+1); hi=np.minimum(hi,c.shape[1]-1); lo=np.minimum(lo,hi-1); E=(c[:,hi]-c[:,lo])/(hi-lo); d=10*np.log10(E+1e-12); d=np.clip((d-d.max()+70)/70,0,1).T[::-1]; r=np.stack([np.clip(d*1.9-.35,0,1),np.clip(d*1.9-.95,0,1)+.0,np.clip(np.sin(d*3.1)*.75,0,1)*(d<.62)+np.clip(d*4-3,0,1)],2); im=Image.fromarray((r*255).astype(np.uint8)); W=Image.new('RGB',(w,h+34),(14,14,16)); W.paste(im,(0,0)); D=ImageDraw.Draw(W); m=norm(x); k=len(m)//w
    for i in range(w): s=m[i*k:(i+1)*k]; D.line([(i,h+17-15*s.max()),(i,h+17-15*s.min())],fill=(150,200,160))
    for F in(100,1000,10000): y=h*(1-np.log(F/40)/np.log(400)); D.line([(0,y),(5,y)],fill=(255,255,255))
    return W
if __name__=='__main__':
    L=sys.argv[2:]; C=6; I=[]
    for n in L:
        n,_,i=n.partition(':'); x=make(n,int(i or 0)); s=spec(x); ImageDraw.Draw(s).text((8,3),f'{n} {x.shape[1]/SR:.2f}s',fill=(255,255,255)); I.append(s)
    w,h=I[0].size; G=Image.new('RGB',(C*(w+4),(len(I)+C-1)//C*(h+4))); [G.paste(s,(i%C*(w+4),i//C*(h+4))) for i,s in enumerate(I)]; G.save(sys.argv[1])
