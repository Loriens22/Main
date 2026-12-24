"""light focused by a moving water surface: photons through a tiling wave field, summed on the ground"""
from lib import *
n=512; k=900; h=noise(n,3.4,7,2,14)-.5; h=h/np.abs(h).max(); y,x=np.mgrid[0:n*4,0:n*4]/4.
gx=ndi.map_coordinates((np.roll(h,-1,1)-np.roll(h,1,1)),[y%n,x%n],order=1,mode='wrap'); gy=ndi.map_coordinates((np.roll(h,-1,0)-np.roll(h,1,0)),[y%n,x%n],order=1,mode='wrap')
X=((x+gx*k)%n).ravel(); Y=((y+gy*k)%n).ravel(); H,_,_=np.histogram2d(Y,X,bins=n,range=[[0,n],[0,n]]); H=blur(H/16.,.8); print(H.mean(),H.max(),np.percentile(H,[5,50,95,99])); Image.fromarray((np.clip((H/7.)**.5,0,1)*255).astype('uint8')).save(OUT+'/caustic.webp',quality=90)
