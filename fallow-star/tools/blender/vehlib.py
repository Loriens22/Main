from props import *
def wheel(p,R=.39,w=.24,rim=.22,m='paint#cfcabb',tread='block',lugs=5,n=26):
    """axis X, outer face +X, centred at origin"""
    h=w/2; p.lathe([(rim,-h*.82),(rim+.012,-h*.95),(R*.80,-h*1.06),(R*.93,-h*.98),(R*.985,-h*.86),(R*.992,-h*.5),(R,0),(R*.992,h*.5),(R*.985,h*.86),(R*.93,h*.98),(R*.80,h*1.06),(rim+.012,h*.95),(rim,h*.82)],'rubber',40,'x',cap=False)
    if tread=='block':
        for i in range(n):
            a=2*pi*i/n
            for k,x in enumerate((-.72,-.25,.25,.72)): t=a+(k%2)*pi/n; p.box((x*h*.95,math.cos(t)*R*.998,math.sin(t)*R*.998),(h*.40,2*pi*R/n*.62,.022),'rubber',.004,1,rot=(t-pi/2+pi,0,0) if 0 else (t-pi/2,0,0))
    else: # agricultural chevrons
        for i in range(n):
            for s in(-1,1): t=2*pi*(i+(s>0)*.5)/n; p.box((s*h*.48,math.cos(t)*(R+.02),math.sin(t)*(R+.02)),(h*1.05,.055*R/.8,.075*R/.8),'rubber',.008,1,rot=(t-pi/2,0,s*.62))
    p.lathe([(rim,-h*.8),(rim-.012,-h*.75),(rim-.02,-h*.2),(rim-.03,h*.1),(rim-.02,h*.62),(rim-.005,h*.8),(rim+.01,h*.86)],m,32,'x',cap=False); p.lathe([(rim-.025,h*.12),(rim*.72,h*.3),(rim*.5,h*.42),(rim*.34,h*.36),(rim*.3,h*.62),(rim*.2,h*.7),(0,h*.7)],m,32,'x',cap=False); p.lathe([(rim-.025,h*.1),(rim*.4,h*.2),(0,h*.2)],'darkmetal',24,'x',cap=False)
    for i in range(lugs): a=2*pi*i/lugs; p.cyl((h*.44,math.cos(a)*rim*.42,math.sin(a)*rim*.42),rim*.05,.03,'steel',6,'x')
    for i in range(8): a=2*pi*(i+.5)/8; p.cyl((h*.255,math.cos(a)*rim*.78,math.sin(a)*rim*.78),rim*.10,.012,'darkmetal',12,'x')
def side(p,ys,zb,zt,xf,m,nv=8,flip=False,tile=None):
    """curved body side: columns at ys, from zb(y) to zt(y), x=xf(y,z)"""
    n=len(ys)-1
    def f(u,v): y=ys[round(u*n)]; z=zb(y)+(zt(y)-zb(y))*v; return(xf(y,z),y,z)
    p.grid(f,n,nv,m,flip=not flip,tile=tile)
def arch_ys(y0,y1,arches,step=.16,fine=16):
    Y=set(); 
    for c,r in arches: Y|={round(c-r*math.cos(pi*i/fine),5) for i in range(fine+1)}
    k=int((y1-y0)/step); 
    for i in range(k+1):
        y=y0+(y1-y0)*i/k
        if all(abs(y-c)>r+.03 for c,r in arches): Y.add(round(y,5))
    return sorted(Y|{y0,y1})
def arch_z(base,arches): 
    def f(y):
        z=base(y) if callable(base) else base
        for c,r,h in arches:
            if abs(y-c)<=r+1e-6: z=max(z,h+math.sqrt(max(0,r*r-(y-c)**2)))
        return z
    return f
def steering(p,R=.2):
    p.torus((0,0,0),R,.014,'rubber',32,8); p.cyl((0,0,-.02),.05,.05,'darkmetal',16,bev=.01); [p.tube([(0,0,-.015),(math.cos(a)*R,math.sin(a)*R,0)],.011,'steel',6) for a in(-pi/2,pi/6,5*pi/6)]
def headlamp(p,c,r=.09,em='EMIT_fff2d8_5',tag=None):
    with p.at(*c): p.lathe([(r+.018,-.03),(r+.02,.01),(r,.02)],'steel',24,'y',cap=False); p.lathe([(r,.012),(r*.8,.028),(0,.036)],'GLASS_lamp',24,'y',cap=False); p.lathe([(r*.98,.0),(r*.6,-.03),(0,-.04)],em,20,'y',cap=False)
