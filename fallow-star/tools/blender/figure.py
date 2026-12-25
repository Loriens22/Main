"""Builds a finished person from human.py fields: painted skin, eyes, hair cards, one-piece garment, collar, boots, hands.
Vertex data: Col = (ambient light, flush/lip, hair shadow); W = (bone0, bone1, mix, 1-face weight)."""
from kit import *; import kit
from sculpt import *; import human
from human import Head,Hand,Body,Y0,Z0,EY,ER
OUT={}
def reg(group,o,W,paint=None): OUT.setdefault(group,[]).append((o,W,paint)); return o
def lin(name,fn,n,m): pass
def raw(group,name,v,t,uv,mats,idx,nrm,W,paint=None):
    """mesh from arrays; uv per triangle corner"""
    me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',np.asarray(v,F).ravel()); t=np.asarray(t,np.int32); me.loops.add(len(t)*3); me.loops.foreach_set('vertex_index',t.ravel()); me.polygons.add(len(t)); me.polygons.foreach_set('loop_start',np.arange(len(t),dtype=np.int32)*3); me.update(calc_edges=True)
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.polygons.foreach_set('use_smooth',np.ones(len(t),bool)); dress(o,mats,np.broadcast_to(np.asarray(idx),(len(t),)),np.asarray(uv)); me.normals_split_custom_set_from_vertices(np.asarray(nrm,np.float64).tolist()); return reg(group,o,W,paint)
def wh(v,fw=None): z=v[:,2]; return np.stack([0*z+3,0*z+4,ss(1.49,1.56,z),1-(0*z if fw is None else fw)],1)
# ---------- head ----------
def head(H,skin,lip,hair,eye,style,stub=0.):
    f=H.skin; v,t=march(f,(-.115,-.115,1.420),(.115,.140,1.770),.00105,True); v,t=components(v,t); o=to_mesh('HEAD',v,t,14500,f); me=o.data; c=co(me); T=faces(me); h=c-np.array((0,Y0,Z0)); kind={'short':'short','buzz':'buzz','bun':'back','tail':'back','curl':'curl'}[style]
    red,hs,ins=H.paint(h,stub,kind); az=np.arctan2(c[:,0],c[:,1]-Y0); u=wrap(az[T])*.085; uv=np.stack([u,c[:,2][T]],2)/TILE['skin']; dress(o,[f'FACE_{skin}_{lip}_{hair}'],np.zeros(len(T)),uv)
    a=np.abs(h[:,0])/H.k['wide']; y,z=h[:,1],h[:,2]; ex,ey,ez=EY; r=np.sqrt((a-ex)**2+(y-ey)**2+(z-ez)**2); q=(a-ex)/.0150; lid=ss(.0195,.0150,r)*ss(.0158,.0138,np.abs(a-ex))*ss(ey+.001,ey+.005,y)*ss(-.0008,.0012,z-ez-.0012*q)*ss(.0125,.0068,z-ez)
    zm=.0470; near=ss(.0285,.0200,a)*ss(.055,.080,y); sharp=(z<zm).astype(float); soft=ss(.060,.030,z); jaw=(soft*(1-near)+sharp*near)*ss(-.036,-.004,z+np.minimum(y-.055,0)*.35)*ss(-.004,.034,y)*ss(.066,.050,a)
    fw=np.where(z>.085,lid,jaw); reg('HEAD',o,wh(c,fw),(red,hs,ins))
    # eyes: front caps with uv in units of the eyeball radius
    for s in(-1,1):
        C=np.array((s*ex*H.k['wide'],ey+Y0,ez+Z0)); nr,na=9,24; V_=[C+np.array((0,ER+.0006,0))]; UV=[(0,0)]; N=[(0,1,0)]
        for i in range(1,nr+1):
            th=1.45*i/nr
            for j in range(na): b=j/na*2*math.pi; d=np.array((math.sin(th)*math.cos(b),math.cos(th),math.sin(th)*math.sin(b))); bulge=.0006*max(0,1-(math.sin(th)/.52)**2); V_.append(C+d*(ER+bulge)); UV.append((-d[0],d[2])); N.append(d)
        Tt=[(0,1+j,1+(j+1)%na) for j in range(na)]+[q_ for i in range(nr-1) for j in range(na) for q_ in((1+i*na+j,1+(i+1)*na+j,1+(i+1)*na+(j+1)%na),(1+i*na+j,1+(i+1)*na+(j+1)%na,1+i*na+(j+1)%na))]
        V_=np.array(V_); Tt=np.array(Tt)[:,::-1]; UV=np.array(UV); raw('HEAD','HEAD_eye',V_,Tt,UV[Tt],[f'EYE_{eye}'],0,N,wh(V_),'eye')
    return o
# ---------- hair ----------
class Cards:
    def __init__(s,seed): s.r=np.random.default_rng(seed); s.v=[];s.t=[];s.uv=[];s.n=[];s.k=0;s.fw=[];s.dk=[]
    def add(s,P,N,D,w,fw=0.,flat=.75,dark=(.62,1.),col=None):
        """P (n,seg,3) centre lines, N surface normals, D side directions; w (seg,) half widths"""
        n,m,_=P.shape; r=s.r; var=r.integers(0,4,n) if col is None else np.full(n,col); L=P-D*w[None,:,None]; R=P+D*w[None,:,None]; V=np.stack([L,R],2).reshape(-1,3); s.v.append(V); NN=np.stack([N*1.-D*(1-flat),N+D*(1-flat)],2).reshape(-1,3); s.n.append(NN/np.linalg.norm(NN,axis=1,keepdims=True)); fl=r.random(n)<.5; tv=np.linspace(0,1,m); tu=1-tv; base=np.arange(n)[:,None]*m*2+np.arange(m-1)[None]*2+s.k; q=np.stack([base,base+1,base+3,base,base+3,base+2],-1).reshape(-1,3); s.t.append(q)
        uu=np.empty((n,m,2)); uu[:,:,0]=((var+np.where(fl,.02,.98))/4)[:,None]; uu[:,:,1]=((var+np.where(fl,.98,.02))/4)[:,None]; UV=np.stack([uu,np.broadcast_to(tu[None,:,None],uu.shape)],-1).reshape(-1,2); s.uv.append(UV); s.fw.append(np.full(len(V),fw)); s.dk.append(np.broadcast_to((dark[0]+(dark[1]-dark[0])*tv)[None,:,None],(n,m,2)).reshape(-1)*np.repeat(r.uniform(.82,1.,n),m*2)); s.k+=len(V)
    def done(s,group,name,mat_,Wf):
        v,t,uv,n=np.concatenate(s.v),np.concatenate(s.t),np.concatenate(s.uv),np.concatenate(s.n); raw(group,name,v,t,uv[t],[mat_],0,n,Wf(v,np.concatenate(s.fw)),np.concatenate(s.dk)); return len(t)
def grow(H,roots,flow,length,seg,lift,r,wob=.12):
    """trace strands over the scalp. flow(p,n,k)->direction; lift(s)->height"""
    f=lambda x,y,z:H.core(x,y,z); p=project(f,roots,lift(0)); n=len(p); L=np.broadcast_to(length,(n,)); P=[p]; NN=[normals(f,p,1e-3)]; jit=r.normal(0,wob,(n,3))
    for k in range(1,seg):
        nn=NN[-1]; d=flow(P[-1],nn,k)+jit; d-=nn*(d*nn).sum(1,keepdims=True); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; q=P[-1]+d*(L/(seg-1))[:,None]; q=project(f,q,lift(k/(seg-1)),2); P.append(q); NN.append(normals(f,q,1e-3))
    P=np.stack(P,1); N=np.stack(NN,1); d=np.gradient(P,axis=1); D=np.cross(d,N); D/=np.linalg.norm(D,axis=2,keepdims=True)+1e-9; return P,N,D
def scatter(H,mask,n,r,up=.0,bias=None):
    f=lambda x,y,z:H.core(x,y,z); o=[]; k=0
    while k<n:
        d=r.normal(size=(n*4,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); p=project(f,np.array((0,0,.12))+d*np.array((.075,.095,.10)),0,4); m=mask(p); m=m&(np.abs(f(p[:,0],p[:,1],p[:,2]))<.002)
        if bias is not None: m&=r.random(len(p))<bias(p)
        o.append(p[m]); k+=int(m.sum())
    return np.concatenate(o)[:n]
def cap_(H,cap,style,color,kind):
    O=np.array((0,Y0,Z0)); v,t=march(cap,(-.115,-.135,1.52),(.115,.125,1.80),.0022); v,t=components(v,t,1); o=to_mesh('HEAD_cap',v,t,dict(buzz=2600,curl=7000).get(style,3600),cap); c=co(o.data); T=faces(o.data); h=c-O
    if kind=='back': a_=np.arctan2(h[:,0],h[:,2]-.12); s_=h[:,1]
    else: a_=np.arctan2(h[:,0],h[:,1]); s_=h[:,2]
    dress(o,[f'hair#{color}'],np.zeros(len(T)),np.stack([wrap(a_[T])*.09,-s_[T]],2)/TILE['hair']); reg('HEAD',o,wh(c),'cap')
def hair(H,style,color,seed,hat=False,dens=1.):
    r=np.random.default_rng(seed); M_=f'HAIR_{color}'; O=np.array((0,Y0,Z0)); kind={'short':'short','buzz':'buzz','bun':'back','tail':'back','curl':'curl'}[style]; mk=lambda p,o=0.:(H.hair_mask(p[:,0],p[:,1],p[:,2],kind)>o)&((p[:,2]<.172) if hat else True)
    th=dict(short=.0060,buzz=.0022,bun=.0058,tail=.0062,curl=.0200)[style]
    def cap(x,y,z):
        x_,y_,z_=x,y-Y0,z-Z0; m=H.hair_mask(x_,y_,z_,kind); c=H.core(x_,y_,z_); t=th*ss(-.002,.018,m); az=np.arctan2(x_,y_)
        if style=='curl': t=t+.0062*noise(x_,y_,z_,95,2)*ss(0,.02,m)+.0035*noise(x_,y_,z_,210,3)*ss(0,.02,m)
        elif style!='buzz': t=t+((.0030*noise(x_*1.,y_*.45,z_*.35,120,2)+.0014*noise(x_,y_*.4,z_*.3,300,6)) if kind=='short' else (.0012*noise(np.arctan2(x_,z_-.12)*.10,y_*.12,0*z_,190,2)+.0007*noise(np.arctan2(x_,z_-.12)*.10,y_*.12,0*z_,420,5)))*ss(0,.02,m)
        d=np.maximum(c-t,-m*.8); 
        if hat: d=np.maximum(d,z_-.176)
        return np.maximum(d,-(c+.004))
    if style!='buzz': cap_(H,cap,style,color,kind)
    C=Cards(seed); TG=np.array((0,-.104,.158 if style=='bun' else .092)); sd=r.choice((-1,1))
    if style=='short':
        def flow(p,n,k): top=ss(.165,.200,p[:,2])[:,None]; s=np.sign(p[:,:1]+.018*sd); return top*(np.array((0.,-.62,.10))+s*np.array((.65,0,0)))+(1-top)*np.array((0,-.42,-1.))
        R=scatter(H,mk,int(620*dens),r); L=.018+.026*ss(.150,.205,R[:,2]); P,N,D=grow(H,R,flow,L,5,lambda s:.0030+.0085*math.sin(min(s,.8)*2),r,.16); C.add(P+O,N,D,np.array((.0062,.0074,.0070,.0055,.0030)))
        R=scatter(H,lambda p:mk(p)&~mk(p,.012),int(300*dens),r); P,N,D=grow(H,R,flow,.016,4,lambda s:.0010+.0050*s,r,.2); C.add(P+O,N,D,np.array((.0050,.0056,.0046,.0024)))
    elif kind=='back':
        fl=lambda p,n,k:(TG-p)/np.linalg.norm(TG-p,axis=1,keepdims=True)
        R=scatter(H,mk,int(430*dens),r); L=np.minimum(np.linalg.norm(R-TG,axis=1)*1.08,.15); P,N,D=grow(H,R,fl,L,7,lambda s:.0050+.0048*math.sin(s*math.pi),r,.06); C.add(P+O,N,D,np.array((.0055,.0075,.0080,.0080,.0072,.0060,.0035)))
        R=scatter(H,lambda p:mk(p)&~mk(p,.010)&(p[:,1]>-.03),int(260*dens),r); L=np.minimum(np.linalg.norm(R-TG,axis=1)*.8,.10); P,N,D=grow(H,R,fl,L,6,lambda s:.0006+.0075*min(1,s*2.2),r,.07); C.add(P+O,N,D,np.array((.0050,.0062,.0068,.0066,.0052,.0030)))
        if style=='bun':
            bc=np.array((0,-.128,.166)); rr=np.array((.036,.029,.034)); bf=lambda x,y,z:ell(x,y,z,bc+O,rr)+.0024*np.sin(np.arctan2(z-bc[2]-O[2],x)*3+np.sqrt((x)**2+(z-bc[2]-O[2])**2)*230)+.001*noise(x,y,z,120,4); v,t=march(bf,bc+O-.045,bc+O+.045,.0024); o=to_mesh('HEAD_bun',v,t,1300,bf); c=co(o.data); T=faces(o.data); q=c-O-bc; dress(o,[f'hair#{color}'],np.zeros(len(T)),np.stack([np.linalg.norm(q,axis=1)[T]*1.,wrap(np.arctan2(q[:,2],q[:,0])[T])*.03],2)/TILE['hair']); reg('HEAD',o,wh(c),'cap')
            n=90; a=r.uniform(0,6.28,n); rad=r.uniform(.25,1.,n); s=np.linspace(0,1.7,6)[None]; A=a[:,None]+s; e=np.sqrt(1-(rad*.97)**2)[:,None]; P=np.stack([rr[0]*rad[:,None]*np.cos(A),-rr[1]*e*np.ones_like(A)*1.03,rr[2]*rad[:,None]*np.sin(A)],2)*1.05; N=P/rr**2; N/=np.linalg.norm(N,axis=2,keepdims=True); d=np.gradient(P,axis=1); D=np.cross(d,N); D/=np.linalg.norm(D,axis=2,keepdims=True); C.add(P+bc+O,N,D,np.array((.004,.007,.008,.008,.007,.004)))
        else:
            path=np.array(((0,-.096,.094),(0,-.115,.076),(0,-.124,.030),(0,-.131,-.028),(0,-.142,-.090),(0,-.144,-.142),(0,-.139,-.182))); w=np.array((.014,.022,.029,.031,.028,.019,.005)); n=150; a=r.uniform(0,6.28,n); q=r.uniform(.55,1.05,n); s=np.linspace(0,1,7); off=np.stack([np.cos(a)[:,None]*w*1.15,np.sin(a)[:,None]*w*.72,0*a[:,None]*w],2)*q[:,None,None]; tw=(r.normal(0,.0035,(n,1,3))*s[None,:,None]); P=path[None]+off+tw; N=np.stack([np.cos(a),np.sin(a),0*a],1)[:,None]*np.ones((1,7,1)); d=np.gradient(P,axis=1); D=np.cross(d,N); D/=np.linalg.norm(D,axis=2,keepdims=True); C.add(P+O,N,D,np.array((.004,.008,.0095,.0100,.0095,.0075,.0035)))
            tb=lambda x,y,z:tail_core(x,y-Y0,z-Z0,path,w*.80); v,t=march(tb,(-.05,-.20,1.33),(.05,-.07,1.63),.0034); o=to_mesh('HEAD_tail',v,t,900,tb); c=co(o.data); T=faces(o.data); dress(o,[f'hair#{color}'],np.zeros(len(T)),np.stack([wrap(np.arctan2(c[:,0],c[:,1]+.145)[T])*.03,-c[:,2][T]],2)/TILE['hair']); reg('HEAD',o,tail_w(c),'cap')
    elif style=='curl':
        R=scatter(H,mk,int(620*dens),r); n=len(R); f=lambda x,y,z:H.core(x,y,z); nn=normals(f,R,1e-3); a=r.normal(size=(n,3)); a-=nn*(a*nn).sum(1,keepdims=True); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(nn,a); s=np.linspace(0,1,6); ph=r.uniform(0,6.28,n)[:,None]; ln=r.uniform(.026,.040,n)[:,None]; co_=.0058; P=R[:,None]+nn[:,None]*(ln*s)[...,None]+a[:,None]*(co_*np.sin(ph+s*7.5)-co_*np.sin(ph))[...,None]+b[:,None]*(co_*np.cos(ph+s*7.5)-co_*np.cos(ph))[...,None]; N=np.repeat(nn[:,None],6,1); d=np.gradient(P,axis=1); D=np.cross(d,r.normal(size=(n,1,3))); D/=np.linalg.norm(D,axis=2,keepdims=True); C.add(P+O,N,D,np.array((.0055,.0075,.0085,.0085,.0075,.0050)),dark=(.45,1.))
    # brows and lashes
    B=Cards(seed+2)
    for s in(-1,1):
        ex,ey,ez=EY; n=26; q=np.linspace(-.93,.93,n)+r.normal(0,.01,n); hu=(.0050*H.k['eye']*(1-np.abs(q)**2.2))*(1+.10*q)+.0012*q; dz=hu; dx=q*.0150; R_=ER+.0014; yy=np.sqrt(np.maximum(R_**2-np.minimum(dx**2+dz**2,(R_*.97)**2),0)); p=np.stack([s*(ex+dx)*H.k['wide'],ey+yy,ez+dz],1); d=np.stack([s*q*.45,.80+0*q,.35+.25*(1-np.abs(q))],1); d/=np.linalg.norm(d,axis=1,keepdims=True); u=np.stack([0*q,-.3+0*q,1+0*q],1); st=np.linspace(0,1,3); ln=.0042*(1 if not H.k['fem'] else 1.45); P=p[:,None]+d[:,None]*(ln*st)[None,:,None]+u[:,None]*(ln*.35*st**2)[None,:,None]; N=np.repeat(np.stack([0*q,1+0*q,.4+0*q],1)[:,None],3,1); D=np.repeat(np.stack([0*q+1,0*q,0*q],1)[:,None],3,1); B.add(P+O,N,D,np.array((.0007,.0007,.0004)),fw=1.,flat=1.,dark=(.25,.3))
    B.done('HEAD','HEAD_brow','HAIR_1a1410',lambda v,fw:wh(v,fw))
    if style=='buzz': return
    if C.k: print('  hair cards',C.done('HEAD','HEAD_hair',M_,(lambda v,fw:tail_w(v)) if style=='tail' else (lambda v,fw:wh(v))))
def tail_core(x,y,z,P,w):
    d=None
    for a,b,ra,rb in zip(P[:-1],P[1:],w[:-1],w[1:]): q=rc(x,(y),z,a,b,ra,rb); d=q if d is None else np.minimum(d,q)
    return d
def tail_w(v): W=wh(v); m=(v[:,2]<1.56)&(v[:,1]<-.115); k=ss(1.36,1.56,v[:,2]); W[m]=np.stack([0*k+2,0*k+4,k,0*k+1],1)[m]; return W
def beard_w(H,v):
    h=v-np.array((0,Y0,Z0)); a=np.abs(h[:,0]); y,z=h[:,1],h[:,2]; jaw=ss(.052,.034,z)*ss(-.036,-.004,z+np.minimum(y-.055,0)*.35)*ss(-.004,.034,y)*ss(.066,.050,a); return wh(v,jaw)
# ---------- garment ----------
TILE['ticking']=.23
def garment(B,top,bot,acc,over,plaid,coat,fab=None):
    v,t=march(B.field,(-.345,-.235,.095),(.345,.245,1.51),.0032); v,t=components(v,t,2 if coat else 1); o=to_mesh('torso',v,t,19000 if coat else 14500,B.field,[((0,0,1.4055),(0,0,1))] if over else ()); me=o.data; c=co(me); T=faces(me); W,arm=human.weights(B,c); x,y,z=c.T; fc=c[T].mean(1); fa=arm[T].sum(1)>1; X,Y,Z=fc.T; A=np.abs(X); leg=(Z<.84)&~fa; cm=np.zeros(len(T),bool)
    if coat: d=B.coatd(x,y,z); cv=np.abs(d)<.0016; cm=cv[T].sum(1)>1; lo=cv&(z<.96)&~arm; W[lo]=np.stack([0*z,np.where(x>0,14,11),ss(1.0,.62,z)*.42],1)[lo]
    TA,LA=.052,.066; uv=np.zeros((len(T),3,2)); a=np.abs(x); A0,B0,C0=human.AR; cx=np.interp(z,[.895,1.145,1.415],[.262,.232,.178]); cy=np.interp(z,[.895,1.145,1.415],[.005,-.035,-.02]); ua=np.arctan2((a-cx),(y-cy)); ub=np.arctan2(x,y+.01); lx=np.interp(z,[.09,.5,.92],[.105,.10,.09]); ul=np.arctan2(a-lx,y)
    for m,an,r_ in((~fa&~leg,ub,.150),(fa,ua,TA),(leg,ul,LA)): uv[m,:,0]=wrap(an[T[m]])*r_
    uv[:,:,1]=z[T]; tm=(fab or ('plaid' if plaid else 'cloth'))+'#'+top; mats=[tm,(fab or ('denim' if plaid else 'cloth'))+'#'+bot,'cloth#'+acc]; idx=np.zeros(len(T),int)
    if not over: idx[(Z<.985)&~fa]=1
    if coat: idx[(Z<.985)&~fa]=1; mats.append('cloth#'+coat); idx[cm]=3
    if over: idx[Z>1.4055]=2
    tl=np.array([TILE.get(m.split('#')[0],1.) for m in mats]); uv/=tl[idx][:,None,None]; dress(o,mats,idx,uv); reg('torso',o,np.concatenate([W,np.ones((len(W),1))],1)); return tm
def front(B,x,z,s=1,off=0.):
    """point on the garment front (s=1) or back at x,z"""
    y=np.linspace(.02,.24,220)*s; d=B.field(np.full(220,x,F),y.astype(F),np.full(220,z,F)); i=np.nonzero(d>off)[0]; return float(y[i[0]]) if len(i) else .1*s
def badges(P,B,acc):
    """round mission patches on both sleeves. They are sewn to the sleeve, so they bend with the arm (sleeve() below), and look away from it"""
    for s in(-1,1):
        ring=lambda u,v,k=0.:(lambda a,r:tuple(project(B.field,[[s*.245,-.022+r*math.cos(a),1.318+r*math.sin(a)]],.0010+.0012*ss(1.,.86,v)+.0014,6)[0]))(u*2*pi*s,v*.034)
        P.grid(ring,26,5,None,closed_u=True,flip=False,mfn=lambda u,v:'cloth#'+(acc if v>.80 else '2f3a44' if v>.34 else 'd8cfb8'))
def outward(o):
    """a patch built before its sleeve cannot know which side is out"""
    me=o.data; me.update(); bad=[p.index for p in me.polygons if p.normal.x*p.center.x<0]
    if bad: bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.reverse_faces(bm,faces=[bm.faces[i] for i in bad]); bm.to_mesh(me); bm.free()
sleeve=lambda B:lambda c:human.weights(B,c.astype(F))[0]
def trim(P,B,top,acc,over,plaid,coat,fem,tm):
    """sewn-on parts: collar, zip, belt, buttons"""
    ct='cloth#'+coat if coat else tm; nx,ny=(.0600,.0640) if not fem else(.0545,.0590); cy=-.022; gap=.78 if not coat else 1.05; hs=.006 if coat else 0
    def col(u,v,k):
        a=pi/2+gap*.5+(2*pi-gap)*u; w=min(u,1-u); pt=ss(.13,.0,w); prof=[(-.001,1.452),(.0015,1.480),(.0035,1.503),(.0085,1.511),(.0150,1.506),(.0225,1.486-.010*pt),(.0285+.006*pt,1.468-.026*pt)]; pr=np.array(prof); q=np.linspace(0,1,len(prof)); r=float(np.interp(v,q,pr[:,0])*.5+(np.interp(max(v-.07,0),q,pr[:,0])+np.interp(min(v+.07,1),q,pr[:,0]))*.25)+k+hs; z=float(np.interp(v,q,pr[:,1])*.5+(np.interp(max(v-.07,0),q,pr[:,1])+np.interp(min(v+.07,1),q,pr[:,1]))*.25); bk=ss(.0,-.9,math.sin(a)); return((nx+r)*math.cos(a)*(1+.0*pt),cy+(ny+r)*math.sin(a)+.004*pt,z+.010*bk-.012*(1-bk)*ss(.25,.0,w))
    P.grid(lambda u,v:col(u,v,.0),56,16,ct,flip=False); P.grid(lambda u,v:col(u,v,-.0022),56,16,ct,flip=True)
    if over: # flag strip and name tape follow the cloth
        P.grid(lambda u,v:tuple(project(B.field,[[.048+.068*(1-u),.15,1.3835+.017*v]],.0034,6)[0]),12,3,'cloth#d8cfb8'); P.grid(lambda u,v:tuple(project(B.field,[[.053+.050*(1-u),.15,1.3895+.005*v]],.0040,6)[0]),10,1,'cloth#2f3a44')
    zs=np.linspace(.965 if over else 1.0,1.437 if over else 1.430,26); fy=[front(B,0,z_)+.0006 for z_ in zs]; fy=np.convolve(np.pad(fy,2,'edge'),np.ones(5)/5,'valid')
    if over: P.grid(lambda u,v:((u-.5)*.022,float(np.interp(v,np.linspace(0,1,26),fy))+.0014*math.sin(u*pi)+.0004,zs[0]+(zs[-1]-zs[0])*v),4,30,ct,flip=True); P.grid(lambda u,v:((u-.5)*.0075,float(np.interp(v,np.linspace(0,1,26),fy))+.0026+.0008*math.sin(u*pi),zs[0]+(zs[-1]-zs[0])*v),3,30,'steel',flip=True); P.box((0,fy[-3]+.006,1.396),(.006,.003,.024),'steel',.001)
    elif not coat or 1:
        P.grid(lambda u,v:((u-.5)*.032,float(np.interp(v,np.linspace(0,1,26),fy))+.0022*math.sin(u*pi)**.3,zs[0]+(zs[-1]-zs[0])*v),6,30,tm,flip=True)
        for z_ in np.arange(1.03,1.43,.074): P.cyl((0,float(np.interp(z_,zs,fy))+.0034,z_),.0055,.0022,'PLAIN_d8cfbd_.35_0',12,'y')
    if tm.startswith('ticking'): # night things: a cord, tied in a bow a long time ago
        fy_=lambda x,z:front(B,x,z)+.004
        for s in(-1,1): P.tube([(0,fy_(0,.982)+.003,.982),(s*.012,fy_(s*.012,.988)+.008,.990),(s*.026,fy_(s*.026,.984)+.008,.982),(s*.018,fy_(s*.018,.972)+.007,.970),(0,fy_(0,.980)+.004,.980)],.0022,'hemp#efe8d8',6,smoothn=4); P.tube([(0,fy_(0,.980)+.003,.980),(s*.010,fy_(s*.010,.962)+.005,.962),(s*.017,fy_(s*.017,.930)+.004,.930),(s*.015,fy_(s*.015,.892)+.004,.890)],.0020,'hemp#efe8d8',6,smoothn=4)
    elif not over: # belt with loops and buckle
        ring=[]; 
        for i in range(44):
            a=i/44*2*pi; c_,s_=math.cos(a),math.sin(a); rr=np.linspace(.07,.24,160); d=np.minimum(B.torso((rr*c_).astype(F),(rr*s_-.006).astype(F),np.full(160,.985,F)),1); k=np.nonzero(d>0)[0][0]; ring.append((rr[k]+.0035)); 
        ring=np.array(ring); g=lambda u:float(np.interp((u%1)*44,np.arange(45),np.append(ring,ring[0]))); P.grid(lambda u,v:((g(u)+.0032*math.sin(v*pi)**.4)*math.cos(u*2*pi),-.006+(g(u)+.0032*math.sin(v*pi)**.4)*math.sin(u*2*pi),.966+.038*v),66,5,'PLAIN_3a281a_.45_0',closed_u=True); fb=-.006+g(.25)
        P.box((0,fb+.005,.985),(.052,.005,.044),'steel',.0018,2); P.box((0,fb+.0062,.985),(.036,.005,.029),'PLAIN_2a1c12_.5_0',.001)
        for a in(.6,1.15,1.99,2.54,4.0,4.71,5.4): q=g(a/2/pi)+.006; P.box((q*math.cos(a),-.006+q*math.sin(a),.985),(.013,.005,.050),'denim#4a5a70' if plaid else 'PLAIN_2c2c2c_.9_0',.001,rot=(0,0,a-pi/2))
def boots(col,W=None):
    f=human.boot; v,t=march(f,(.03,-.10,-.003),(.18,.18,.18),.0026)
    for s in(-1,1):
        o=to_mesh('leg',v*np.array((s,1,1)),t[:,::s],2300,lambda x,y,z:f(x*s,y,z),[((0,0,.0235),(0,0,1))]); c=co(o.data); T=faces(o.data); fc=c[T].mean(1); uv=np.stack([c[:,1][T],c[:,2][T]],2)/.35; dress(o,[f'knit#{col[1:]}']*2 if col[0]=='@' else [f'boot#{col}','rubber'],(fc[:,2]<.0235).astype(int),uv); z,y=c[:,2],c[:,1]; W=np.stack([0*z+(15 if s>0 else 12),0*z+(16 if s>0 else 13),1-ss(.085,.150,z),0*z+1],1); reg('torso',o,W)
def laces(P,s):
    for i in range(5):
        z0=.152-.018*i; y0=.030+.0165*i+(.004 if i>1 else 0)
        for k in(-1,1): P.tube([tuple(project(lambda x,y,z:human.boot(x,y,z),[[.106+k*.022*(1-2*q),y0+.03,z0-.012*q]],.0016)[0]*np.array((s,1,1))) for q in(0,.25,.5,.75,1)],.0016,'PLAIN_8a7a58_.9_0',5)
def hands(skin,fem,glove=None,wr=None):
    H=Hand(); sc=.93 if fem else 1.; inf=.0040 if glove else 0.; f0=lambda x,y,z:H.f_(x,y,z)-inf; v,t=march(f0,(-.075,-.065,-.195),(.045,.095,.056),.00125); wr=np.array(wr or(.264,.006,.888))
    for s in(1,-1):
        o=to_mesh('arm',v*np.array((s,1,1)),t[:,::s],3000,lambda x,y,z:f0(x*s,y,z)); me=o.data; c=co(me); T=faces(me); q=c.astype(np.float64)*np.array((s,1,1)); a=np.arctan2(q[:,0],q[:,1]); uv=np.stack([wrap(a[T])*.03,c[:,2][T]],2); na=H.nails(*q.T); an=-.06*s
        w=c*sc*np.array((1,1,1)); w=np.stack([w[:,0]*math.cos(an)+w[:,2]*math.sin(an)*-1*0+w[:,0]*0+w[:,2]*math.sin(-an)*1,w[:,1],w[:,2]],1)+wr*np.array((s,1,1)); me.vertices.foreach_set('co',w.astype(F).ravel()); me.update()
        if glove: idx=(q[T].mean(1)[:,0]<-.004).astype(int); dress(o,[f'suitfab#{glove}','rubber'],idx,uv/TILE['suitfab']); pt=None
        else: dress(o,[f'FACE_{skin}_e8c0a8_2a211c'],np.zeros(len(T)),uv/TILE['skin']); kn=np.zeros(len(q)); 
        if not glove:
            for i in range(4):
                p,r=H.joints(i)
                for e in p[:3]: kn=np.maximum(kn,.42*np.exp(-np.sum((q-np.array((e[0]+.007,e[1],e[2])))**2,1)/.0075**2))
            pt=(np.where(na>.5,.5+.42*na,np.clip(kn+.18*ss(-.02,-.07,q[:,2])*ss(.0,-.01,q[:,0]),0,1)*.5),0*kn,np.zeros(len(q),bool))
        z=w[:,2]; W=np.stack([0*z+(9 if s>0 else 6),0*z+(10 if s>0 else 7),1-ss(.880,.925,z),0*z+1],1); reg('arm',o,W,pt)
def hat(col):
    O=(0,Y0,Z0)
    def f(x,y,z):
        x_,y_,z_=x,y-Y0,z-Z0; c=ell(x_,y_,z_,(0,-.008,.158),(.0855,.1075,.0905)); d=np.maximum(np.maximum(c,-(c+.0035)),.158+.10*np.maximum(y_-.02,0)*0-z_); d=d-.0007*(1-np.abs(np.sin(np.arctan2(x_,y_)*3)))**12
        r=np.sqrt((x_/.078)**2+((y_-.080)/.098)**2); br=np.maximum(np.maximum((r-1)*.08,np.abs(z_-(.170-1.9*x_*x_*1.6-.16*(y_-.085)))-.0019),-(c)-.0006); br=np.maximum(br,.02-y_); return np.minimum(smin(d,br,.003),np.sqrt(x_**2+(y_+.008)**2+(z_-.249)**2)-.007)
    v,t=march(f,(-.10,-.125,1.60),(.10,.19,1.79),.0021); v,t=components(v,t); o=to_mesh('HEAD_hat',v,t,3600,f); c=co(o.data); T=faces(o.data); dress(o,[f'cloth#{col}'],np.zeros(len(T)),np.stack([wrap(np.arctan2(c[:,0],c[:,1])[T])*.09,c[:,2][T]+c[:,1][T]*.7],2)/TILE['cloth']); reg('HEAD',o,wh(c))
def glasses(P,H):
    m='PLAIN_1d1a17_.25_0'; w=H.k['wide']
    for s in(-1,1): c=V((s*.0335*w,.0955+Y0,.1155+Z0)); P.torus(tuple(c),.0205,.0013,m,28,6,'y'); P.tube([tuple(c+V((s*.0195,-.001,.004))),(s*.0705,.060,.1200+Z0),(s*.0745,.010,.1230+Z0),(s*.0735,-.012,.1050+Z0)],.0014,m,6); P.cyl(tuple(c),.0195,.0008,'GLASS_x',22,'y')
    P.tube([(-.0130*w,.0968+Y0,.1200+Z0),(0,.1010+Y0,.1230+Z0),(.0130*w,.0968+Y0,.1200+Z0)],.0014,m,6)
def finish(name,scale,parts,extra=()):
    """kit parts (with weight functions) are oriented and tinted first, then everything is joined per group"""
    for o,f in parts:
        me=o.data; c=co(me).astype(np.float64); W=f(c); reg('HEAD' if o.name.startswith('HEAD') else 'torso',o,np.concatenate([W[:,:3],np.ones((len(W),1))],1) if W.shape[1]==3 else W)
    kit._ORI[0]=True; al=[o for g in OUT.values() for o,_,_ in g]
    for o in al:
        me=o.data
        while me.color_attributes: me.color_attributes.remove(me.color_attributes[0])
        me.color_attributes.new('Col','BYTE_COLOR','CORNER')
    solid=[o for o in al if not any(k in o.name for k in('_hair','_beard','_brow','_eye'))]; hid=[o for o in al if o not in solid]
    for o in hid: o.hide_render=True
    bake_ao(solid,24,.22); res=[]
    for g,L in OUT.items():
        for o,W,pt in L:
            me=o.data; n=len(me.loops); li=np.empty(n,np.int32); me.loops.foreach_get('vertex_index',li); ca=me.color_attributes['Col']; c=np.ones(n*4,F); ca.data.foreach_get('color',c); c=c.reshape(-1,4)
            if isinstance(pt,tuple): red,hs,ins=pt; c[:,1]=red[li]; c[:,2]=hs[li]; c[ins[li],0]=0
            elif isinstance(pt,np.ndarray): c[:,0]=pt[li]; c[:,1]=c[:,2]=0
            elif isinstance(pt,str) and pt=='eye': c[:,:3]=1
            else: c[:,1]=c[:,0]; c[:,2]=c[:,0]
            c[:,3]=1; ca.data.foreach_set('color',c.astype(F).ravel()); wa=me.color_attributes.new('W','FLOAT_COLOR','CORNER'); q=W[li].astype(np.float64).copy(); q[:,0]/=255; q[:,1]/=255; q[:,2]=np.round(q[:,2]*255)/255; wa.data.foreach_set('color',q.astype(F).ravel()); me.color_attributes.active_color_index=0; o.hide_render=False
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o,_,_ in L]; bpy.context.view_layer.objects.active=L[0][0]
        if len(L)>1: bpy.ops.object.join()
        o=bpy.context.view_layer.objects.active; o.name=g; o['scale']=scale; res.append(o); print('  ',g,len(o.data.polygons),[m.name for m in o.data.materials])
    return res

def suit_gloves(col='6a6254'):
    """pressure gloves from the same hand, inflated; returned ready for the suit's own bake"""
    OUT.clear(); hands(None,False,glove=col,wr=(.279,.006,.888)); L=[]
    for o,W,_ in OUT['arm']:
        me=o.data; li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',li); me.color_attributes.new('Col','BYTE_COLOR','CORNER'); wa=me.color_attributes.new('W','FLOAT_COLOR','CORNER'); q=W[li].astype(np.float64); q[:,0]/=255; q[:,1]/=255; q[:,2]=np.round(q[:,2]*255)/255; wa.data.foreach_set('color',q.astype(F).ravel()); me.color_attributes.active_color_index=0; o.name='arm_glove'; L.append(o)
    return L
