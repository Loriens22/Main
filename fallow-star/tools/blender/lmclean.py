# lmclean.py SRC DST names... : Open Image Denoise lightmap filter over baked maps, then dilates chart edges so seams do not go dark
import sys,os,ctypes; import numpy as np; from PIL import Image; from scipy import ndimage as nd
import pyoidn as oi
SCALE=4.0
def clean(a):
    """a: HxWx3 linear irradiance"""
    a=np.ascontiguousarray(a.astype(np.float32)); m=a.max(-1)>.0012; m=nd.binary_closing(m,iterations=1)|m
    d,i=nd.distance_transform_edt(~m,return_indices=True); f=a[i[0],i[1]]; f=np.where((d<=5)[...,None],f,a); f=np.ascontiguousarray(f.astype(np.float32))
    o=oidn(f); o=np.where((d<=3.2)[...,None],o,0); return np.maximum(o,0)
def oidn(f):
    h,w,_=f.shape; out=np.zeros_like(f); D=oi.Device(); D.commit(); F=oi.Filter(D,oi.OIDN_FILTER_TYPE_RT_LIGHTMAP) if True else None
    F.set_image(oi.OIDN_IMAGE_COLOR,f,oi.OIDN_FORMAT_FLOAT3,w,h); F.set_image(oi.OIDN_IMAGE_OUTPUT,out,oi.OIDN_FORMAT_FLOAT3,w,h); F.commit(); F.execute(); return out
if __name__=='__main__':
    src,dst=sys.argv[1:3]
    for n in sys.argv[3:]:
        im=Image.open(f'{src}/{n}.webp').convert('RGB')
        if im.size[0]<8: continue
        e=np.asarray(im).astype(np.float32)/255; a=clean(e*e*SCALE); o=np.sqrt(np.clip(a/SCALE,0,1)); r=np.random.default_rng(1).random(o.shape)-.5
        Image.fromarray(np.clip(o*255+.5+r*.0,0,255).astype(np.uint8)).save(f'{dst}/{n}.webp',quality=93,method=6); print(n,im.size,os.path.getsize(f'{src}/{n}.webp')//1024,'->',os.path.getsize(f'{dst}/{n}.webp')//1024,'KB',flush=True)
