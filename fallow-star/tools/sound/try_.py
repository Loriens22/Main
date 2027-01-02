import sys,zlib,time; from dsp import *; import dsp,things,beds,deepthings,citythings,kerathings,serathings
names=sys.argv[1:] or list(things.BANK); 
def make(n,i):
    b=things.BANK[n]; dsp.seed(zlib.crc32(f'{n}/{i}'.encode())); return np.atleast_2d(b['f']())
if __name__=='__main__':
    tot=0; t0=time.time()
    for n in names:
        b=things.BANK[n]
        try: x=make(n,0)
        except Exception as e: print(n,'ERR',repr(e)[:200]); continue
        d=x.shape[1]/SR; tot+=d*b['n']*x.shape[0]; bad='' if np.isfinite(x).all() else 'NAN'; print(f"{n:12} {d:5.2f}s x{b['n']} ch{x.shape[0]} raw {loud(x,b['win']):6.1f} pk {np.abs(x).max():5.2f} {bad}")
    print('seconds of sound',round(tot,1),'made in',round(time.time()-t0,1))
