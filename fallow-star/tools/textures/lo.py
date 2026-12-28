# half-resolution set for phones, and halves the ORM maps of the full set
import glob,os,sys; from PIL import Image; from multiprocessing import Pool
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../public/tex'); os.makedirs(T+'/lo',exist_ok=True)
def f(p):
    k=os.path.basename(p); im=Image.open(p); w,h=im.size
    if k.startswith('card_'): return
    if k.endswith('_o.webp') and not k.startswith('g_') and w>=1024 and 'console' not in k: im=im.resize((w//2,h//2),Image.LANCZOS); im.save(p,quality=84); w,h=im.size; im.resize((max(256,w//2),max(256,h//2)),Image.LANCZOS).save(f'{T}/lo/{k}',quality=82); return
    im.resize((w//2,h//2),Image.LANCZOS).save(f'{T}/lo/{k}',quality=82,**({'exact':True} if im.mode=='RGBA' else {}))
def g(p):
    o=f'{T}/lo/planets/{os.path.basename(p)}'
    if os.path.exists(o): return
    im=Image.open(p); w,h=im.size; im.resize((w//2,h//2),Image.LANCZOS).save(o,quality=82); print(o)
if __name__=='__main__':
    # planet maps: tex/planets -> tex/lo/planets, half size, only those that are not there yet
    for p in sorted(glob.glob(T+'/planets/*.webp')): g(p)
    # the materials: ONCE for a fresh set only, since it halves the ORM maps where they stand (lo.py all)
    if 'all' in sys.argv:
        with Pool(4) as p: list(p.imap_unordered(f,glob.glob(T+'/*.webp')))
