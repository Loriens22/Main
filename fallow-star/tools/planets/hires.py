"""High-resolution Earth and Milky Way (4096 x 2048).
Earth colour, relief and night lights are derived from public-domain NASA data (Blue Marble, SRTM/GTOPO topology, Black Marble) in ./src and
Natural Earth coastlines; cloud systems and the galaxy are procedural.  usage: python hires.py [earth] [clouds] [sky]"""
import sys, json, os, time, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import gen
gen.W,gen.H=W,H=4096,2048
lon=(np.arange(W,dtype=np.float32)+.5)/W*2*np.pi-np.pi; lat=np.pi/2-(np.arange(H,dtype=np.float32)+.5)/H*np.pi; LO,LA=np.meshgrid(lon.astype(np.float32),lat.astype(np.float32)); P=np.stack([np.cos(LA)*np.cos(LO),np.sin(LA),np.cos(LA)*np.sin(LO)]).astype(np.float32); gen.P=P; gen.LO=LO; gen.LA=LA
from gen import ndi, Image, ImageDraw, ss, col, mix, fbm, HERE, OUT
Image.MAX_IMAGE_PIXELS=None
rd=lambda f,m='RGB':np.asarray(Image.open(HERE+'/src/'+f).convert(m).resize((W,H),Image.LANCZOS),np.float32)/255
def out(n,a,q): im=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)); im.save(f'{OUT}/{n}.webp',quality=q,method=5); lo=OUT+'/../lo/planets'; os.makedirs(lo,exist_ok=True); im.resize((W//2,H//2),Image.LANCZOS).save(f'{lo}/{n}.webp',quality=q,method=5)
def coast():
    j=json.load(open(HERE+'/../../node_modules/world-atlas/land-10m.json' if os.path.exists(HERE+'/../../node_modules/world-atlas/land-10m.json') else HERE+'/../../node_modules/world-atlas/land-50m.json')); tr=j['transform']; arcs=[]
    for a in j['arcs']: q=np.cumsum(np.array(a,float),0); arcs.append(q*tr['scale']+tr['translate'])
    s=2; im=Image.new('L',(W*s,H*s),0); d=ImageDraw.Draw(im)
    def ring(r):
        q=np.concatenate([arcs[i] if i>=0 else arcs[~i][::-1] for i in r]).copy(); x=q[:,0]; dx=np.diff(x); x[1:]-=np.cumsum(np.round(dx/360))*360; return q # unwrap across the date line
    def draw(q,f):
        for o in (-360,0,360):
            if q[:,0].max()+o>-180 and q[:,0].min()+o<180: d.polygon([((x+o+180)/360*W*s,(90-y)/180*H*s) for x,y in q],fill=f)
    for g in j['objects']['land'].get('geometries',[j['objects']['land']]):
        for poly in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
            q=ring(poly[0])
            if abs(q[-1,0]-q[0,0])>300: q=np.concatenate([q,[[q[-1,0],-90],[q[0,0],-90]]]) # Antarctica closes over the pole
            draw(q,255); [draw(ring(h),0) for h in poly[1:]]
    return np.asarray(im.resize((W,H),Image.BOX),np.float32)/255
def earth():
    bm=rd('earth-blue-marble.jpg'); h=rd('earth-topology.png','L'); nt=rd('earth-night.jpg'); land=np.maximum(coast(),ss(-1.36,-1.42,LA))
    lum=bm.mean(-1); lake=ss(.0,.05,bm[...,2]-bm[...,0])*ss(.30,.20,lum)*land; lake=ndi.gaussian_filter(lake,.7); L=np.clip(land-lake*.95,0,1)
    # the ocean seen from orbit is one deep colour with bright shelves only where the water is really shallow
    shelf=ss(.24,.62,bm[...,1]+.25*bm[...,2])*(1-land); near=np.clip(ndi.gaussian_filter(land,(3,3),mode='wrap')*1.6,0,1); n=fbm(3,6,341,.55); sea=mix(np.ones((H,W,3),np.float32)*col('04102a'),col('0b2a4a'),np.clip(shelf*.55+(n-.5)*.35,0,1)); sea=mix(sea,col('1c6d78'),np.clip(near*shelf*1.3,0,1)*.7); ice=ss(.80,.93,bm.min(-1))*(1-land); sea=mix(sea,col('e6eef3'),np.clip(ice,0,1))
    g=bm.copy(); m=ndi.distance_transform_edt(land<.35,return_distances=False,return_indices=True); g=bm[m[0],m[1]] # no blue fringe under the coastline
    g=mix(g,g.mean(-1,keepdims=True)*np.array([1.10,1.0,.82],np.float32),.16) # a dry, dusty century
    a=mix(sea,g,ss(.3,.7,L)); out('earth',np.sqrt(np.clip(a,0,1))**2,90)
    lt=np.clip((nt[...,0]-.55*nt[...,2]-.03)*3.2,0,1)**1.2; hh=np.sqrt(h); out('earth_h',np.stack([hh,lt,L],-1),92)
def clouds():
    r=np.random.default_rng(11); q=P.copy(); band=np.zeros((H,W),np.float32); clear=np.zeros((H,W),np.float32)
    for hemi in (1,-1):
        for k in range(10):
            la=hemi*r.uniform(.62,1.05); lo=-np.pi+(k+r.uniform(-.3,.3))/10*2*np.pi; R=r.uniform(.11,.22); c=np.array([np.cos(la)*np.cos(lo),np.sin(la),np.cos(la)*np.sin(lo)]); e=np.array([-np.sin(lo),0,np.cos(lo)]); u=np.cross(c,e)*-1; x=P[0]*e[0]+P[2]*e[2]; y=P[0]*u[0]+P[1]*u[1]+P[2]*u[2]; f=P[0]*c[0]+P[1]*c[1]+P[2]*c[2]>0; a=np.hypot(x,y)/R; m=f&(a<3.4); am=a[m]
            tw=hemi*2.6*np.exp(-am*.95); ct,st=np.cos(tw),np.sin(tw); X,Y=x[m],y[m]; nx,ny=X*ct-Y*st,X*st+Y*ct
            for i in range(3): q[i][m]+=((nx-X)*e[i]+(ny-Y)*u[i]).astype(np.float32)
            ph=np.arctan2(Y,X)*hemi-1.9*np.log(am+.12)+r.uniform(0,6.28); arm=(.5+.5*np.cos(ph))**2.2; w=np.exp(-((am-.95)/.85)**2)+.8*np.exp(-(am/.34)**2); band[m]+=.34*arm*w; clear[m]+=.20*(1-arm)*np.exp(-((am-1.0)/.7)**2)
    for k in range(5): # tropical cyclones with an eye
        la=r.choice([1,-1])*r.uniform(.22,.36); lo=r.uniform(-np.pi,np.pi); s=np.sign(la); R=r.uniform(.035,.055); c=np.array([np.cos(la)*np.cos(lo),np.sin(la),np.cos(la)*np.sin(lo)]); e=np.array([-np.sin(lo),0,np.cos(lo)]); u=np.cross(c,e)*-1; x=P[0]*e[0]+P[2]*e[2]; y=P[0]*u[0]+P[1]*u[1]+P[2]*u[2]; f=P[0]*c[0]+P[1]*c[1]+P[2]*c[2]>0; a=np.hypot(x,y)/R; m=f&(a<4.5); am=a[m]; ph=np.arctan2(y[m],x[m])*s*2-3.4*np.log(am+.1); arm=.5+.5*np.cos(ph); band[m]+=(1.1*np.exp(-(am/.95)**2)+.55*arm**1.5*np.exp(-((am-1.4)/1.0)**2))*ss(.10,.20,am)-.9*np.exp(-(am/.10)**2); tw=s*3.2*np.exp(-am*.8); ct,st=np.cos(tw),np.sin(tw); X,Y=x[m],y[m]
        for i in range(3): q[i][m]+=((X*ct-Y*st-X)*e[i]+(X*st+Y*ct-Y)*u[i]).astype(np.float32)
    zon=q*np.array([1,1.7,1],np.float32)[:,None,None]; w=zon+.42*np.stack([fbm(2.6,5,361+i*7,p=zon)-.5 for i in range(3)]).astype(np.float32); big=fbm(2.1,4,352,.5,zon); c=fbm(4.2,9,370,.60,w); cu=fbm(26,6,377,.62,q+.02*np.stack([fbm(20,3,391+i*5,p=q)-.5 for i in range(3)]).astype(np.float32))
    al=np.abs(LA); clim=.13*np.exp(-((LA-.09)/.10)**2)*(.4+1.2*big)+.10*np.exp(-((al-.92)/.26)**2)-.11*np.exp(-((al-.42)/.17)**2)+.04*np.exp(-((al-1.25)/.15)**2)
    land=ndi.gaussian_filter(coast(),14,mode='wrap'); dry=land*np.exp(-((al-.40)/.16)**2)*.10
    v=c+(big-.5)*.62+clim+band*.42-clear*.30-dry; thick=ss(.485,.80,v)**.85; strat=ss(.43,.58,v)*ss(.44,.66,cu)*.62; pop=ss(.34,.50,v)*ss(.55,.74,cu)*.48; veil=ss(.44,.62,v+.25*(fbm(9,6,379,.62,w)-.5))*.30; thick=np.maximum(thick,veil); k=np.maximum(np.maximum(thick,strat),pop); k=np.clip(k*(1+(cu-.5)*.35),0,1); print('cover',k.mean()); out('earth_c',k,86)
def sky():
    # galactic coordinates: centre of the galaxy in the middle of the map
    r=np.abs(LA); w=P+.30*np.stack([fbm(2.2,5,390+i*11)-.5 for i in range(3)]).astype(np.float32); cl=fbm(4,8,395,.58,w); fil=fbm(3.4,8,381,.60,w,ridge=True); du=fbm(5.5,8,383,.6,w); lc=np.cos(LO/2)**2 # 1 toward the centre
    wid=.085+.075*lc**4; disk=np.exp(-(r/wid)**1.25)*(.20+.55*lc**1.5+.25*np.exp(-((LO-1.35)/.3)**2)); bulge=np.exp(-((LO/.30)**2+(LA/.17)**2)**.62)*1.05; b=(disk+bulge)*(.42+1.15*ss(.30,.72,cl))
    mid=.012*np.sin(LO*3+.6)+.02*(cl-.5); lane=np.exp(-np.abs((LA-mid)/(.030+.055*lc**2))**1.5); rift=np.exp(-((LA-.055-.10*(LO+.1))/.045)**2)*ss(-1.35,-1.1,LO)*ss(.22,-.05,LO)*.8; dust=np.clip((lane*.95+rift)*(.35+1.5*ss(.34,.66,du))+.55*ss(.25,.55,fil)*np.exp(-(r/.17)**2)*(.3+.7*lc)-.12,0,1.6); T=np.exp(-dust*2.7)
    warm=np.array([1.,.83,.62],np.float32); cool=np.array([.74,.82,1.],np.float32); tint=mix(np.ones((H,W,3),np.float32)*cool,warm,np.clip(lc**3*.95+.1,0,1)); red=np.stack([T**.72,T**.95,T**1.25],-1); a=b[...,None]*tint*red*.62
    neb=np.exp(-(r/.05)**2)*ss(.60,.78,fbm(17,6,400,.6))*(.35+.65*ss(.5,.8,fbm(4,3,407))); a+=neb[...,None]*np.array([.16,.035,.055],np.float32)*T[...,None]**.5; a+=.0028*(.7+.6*cl[...,None])*np.array([.8,.9,1.],np.float32)
    for lo,la,rr,k in ((-1.392,-.574,.045,.20),(-.997,-.773,.020,.16)): d=np.hypot((LO-lo)*np.cos(LA),LA-la)/rr; a+=(k*np.exp(-d**1.3)*(.4+1.2*ss(.3,.7,fbm(24,5,411))))[...,None]*np.array([.85,.92,1.],np.float32)
    rg=np.random.default_rng(3); N=420000; la=rg.laplace(0,.13,N); la=np.where(np.abs(la)<1.5,la,0); lo=rg.normal(0,1.2,N); lo=np.where(rg.random(N)<.5,lo,rg.uniform(-np.pi,np.pi,N)); lo=(lo+np.pi)%(2*np.pi)-np.pi; m=rg.random(N)**9; j=((np.pi/2-la)/np.pi*H).astype(int).clip(0,H-1); i=((lo+np.pi)/(2*np.pi)*W).astype(int)%W; tc=np.stack([rg.uniform(.8,1,N),rg.uniform(.82,1,N),rg.uniform(.75,1,N)],-1); np.add.at(a,(j,i),(((m*.50+.022)*(.25+.75*T[j,i])))[:,None]*tc); a[...]=a; out('sky',np.sqrt(np.clip(a,0,1)),88)
if __name__=='__main__':
    for k in sys.argv[1:] or ['earth','clouds','sky']: t=time.time(); globals()[k](); print(k,'%.0fs'%(time.time()-t),flush=True)
