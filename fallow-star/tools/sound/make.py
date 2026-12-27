"""make.py [names…] : works everything out, brings it to its loudness, packs it as mp3 into public/snd/<pack>.bin and writes src/core/bank.json. Needs numpy, scipy, lameenc (PYTHONPATH). With names: only those are made anew, the rest comes from the cache"""
import sys,os,json,zlib,hashlib,pickle; from multiprocessing import Pool; from try_ import make; from dsp import *; import things,lameenc
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,'../../public/snd'); CACHE=os.environ.get('SNDCACHE',os.path.join(H,'.cache')); PRE,POST=.12,.18
def mp3(x,rate):
    e=lameenc.Encoder(); e.set_bit_rate(rate); e.set_in_sample_rate(SR); e.set_channels(x.shape[0]); e.set_quality(2); e.silence(); i=(np.clip(x,-1,1)*32767).astype('<i2').T.reshape(-1); return e.encode(i.tobytes())+e.flush()
def one(a):
    n,i=a; b=things.BANK[n]; x=make(n,i); loop=b.get('loop'); x=x-x.mean(1,keepdims=True)
    if not loop: x=np.stack([hp(c,28) for c in x])
    if not loop: # nothing after the last thing one can hear
        e=np.abs(x).max(0); k=np.nonzero(e>e.max()*.0011)[0]; x=x[:,:min(x.shape[1],k[-1]+N(.02))]; m=min(N(.012),x.shape[1]); x[:,-m:]*=np.linspace(1,0,m)
    x=x/np.abs(x).max()*.84; L=loud(x,b['win']); g=10**((b['lev']-L)/20); d=x.shape[1]/SR; bright=(np.abs(np.fft.rfft(x.mean(0)))**2); f=np.fft.rfftfreq(x.shape[1],1/SR); hi=bright[f>5000].sum()/bright.sum(); r=(112 if loop else 96) if hi>.004 else 80 if hi>.0004 else 64; r=int(r*(1.35 if x.shape[0]==2 else 1)); r=min([64,80,96,112,128,160],key=lambda q:abs(q-r))
    if loop: x=np.concatenate([x[:,-N(PRE):],x,x[:,:N(POST)]],1)
    return n,i,mp3(x,r),round(float(g),4),round(d,4),x.shape[0]
def key(n,i): src=things.BANK[n]; return hashlib.md5((open(os.path.join(H,'dsp.py')).read()+n+str(i)).encode()).hexdigest()[:12]
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); os.makedirs(CACHE,exist_ok=True); only=sys.argv[1:]; J=[(n,i) for n,b in things.BANK.items() for i in range(b['n'])]; p=lambda a:os.path.join(CACHE,f'{a[0]}.{a[1]}.pkl'); todo=[a for a in J if not os.path.exists(p(a)) or a[0] in only or 'all' in only]
    with Pool(int(os.environ.get('JOBS','3'))) as P:
        for r in P.imap_unordered(one,todo): pickle.dump(r,open(p(r[:2]),'wb'))
    ix={}; packs={}
    for a in J:
        n,i,m,g,d,c=pickle.load(open(p(a),'rb')); b=things.BANK[n]; q=packs.setdefault(b['pack'],bytearray()); e=ix.setdefault(n,{'p':b['pack'],'v':[]}); e['v'].append([len(q),len(m),g,d]); q+=m
        if b.get('loop'): e['l']=1
        if 'midi' in b: e['m']=b['midi']
    for k,q in packs.items(): h=zlib.crc32(bytes(q)); open(os.path.join(OUT,k+'.bin'),'wb').write(q); print(k,round(len(q)/1e6,2),'MB')
    json.dump({'v':{k:format(zlib.crc32(bytes(q)),'08x') for k,q in packs.items()},'pre':PRE,'s':ix},open(os.path.join(H,'../../src/core/bank.json'),'w'),separators=(',',':')); print(len(ix),'sounds',len(J),'takes')
