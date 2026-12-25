"""Making things that belong to somebody very large: stones, sawn balks, sculpted surfaces, and the bench that lays them out, looks at them, bakes and exports them."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from craftlib import *
import random; from mathutils import noise as mn; random.seed(11); reset(); ALL={}; SP=[400]; CUR=[None]; R=random.uniform
_bi=Part.__init__
def _reg(s,name,*a,**k): _bi(s,name,*a,**k); (ALL[CUR[0]][1].append(s) if CUR[0] and name!='tmp' else None)
Part.__init__=_reg
def L(name): i=len(ALL); e=empty('L_'+name,(i*SP[0],0,0)); ALL[name]=(e,[]); CUR[0]=name
def P(name,o=(0,0,0),rot=(0,0,0)): return Part(name,ALL[CUR[0]][0],o,rot)
def nz(x,y,z,s=1.,k=0.): return mn.noise(V((x*s+k,y*s+k*1.7,z*s-k)))
def rock(p,c,s,m='rock#8a8578@s5',seed=0,n=18,e=3.2,rot=(0,0,0),amp=.10): # a hand-picked stone: squarish, worn
    c=V(c); s=V(s); Q=Euler(rot).to_matrix()
    def f(u,v):
        a=u*2*pi; b=(v-.5)*pi; q=V((math.cos(b)*math.cos(a),math.cos(b)*math.sin(a),math.sin(b))); L_=(abs(q.x)**e+abs(q.y)**e+abs(q.z)**e)**(1/e); q=q/L_; q=q*(1+amp*nz(q.x,q.y,q.z,1.6,seed*3.1)+amp*.4*nz(q.x,q.y,q.z,5.,seed)); return tuple(c+Q@V((q.x*s.x,q.y*s.y,q.z*s.z)))
    p.grid(f,n,max(6,n//2+2),m,closed_u=True)
import numpy as np; from sculpt import march,to_mesh,co,faces,smin,smax,ell,rc,ss as sst,noise as sn
def flesh(p,f,lo,hi,h,m,tris,tile=None,mirror=False,mfn=None): # a sculpted surface, mapped from six sides
    v,t=march(f,lo,hi,h,mirror); ob=to_mesh("tmpf",v,t,tris); C=co(ob.data).copy(); T_=faces(ob.data).copy(); bpy.data.objects.remove(ob); base=m.split('#')[0].split('@')[0]; tl=tile or TILE.get(base,1.); M=p.stack[-1]; vs=[p.bm.verts.new(M@V(c)) for c in C.tolist()]; a,b,c=C[T_[:,0]],C[T_[:,1]],C[T_[:,2]]; n=np.cross(b-a,c-a); ax=np.abs(n).argmax(1); mid=(a+b+c)/3
    pos=C.tolist(); tri=T_.tolist(); ls=[m]*len(tri); ks=ax.tolist()
    if mfn: # paint ends on a line, not on the edge of whichever triangle was there
        N=np.zeros_like(C); [np.add.at(N,T_[:,e],n) for e in range(3)]; N/=np.maximum(np.linalg.norm(N,axis=1),1e-12)[:,None]
        lab=lambda c_,n_: mfn(c_,n_) or m
        LV=[lab(C[i],N[i]) for i in range(len(C))]; cut={}; out=[]; ls=[]; k2=[]
        def cross(i,j):
            k=(min(i,j),max(i,j))
            if k not in cut:
                a_,b_=k; lo_,hi_=0.,1.
                for _ in range(8):
                    q=(lo_+hi_)/2
                    if lab(C[a_]+(C[b_]-C[a_])*q,N[a_]+(N[b_]-N[a_])*q)==LV[a_]: lo_=q
                    else: hi_=q
                q=min(.94,max(.06,(lo_+hi_)/2)); c_=C[a_]+(C[b_]-C[a_])*q; pos.append(c_.tolist()); vs.append(p.bm.verts.new(M@V(c_))); cut[k]=len(vs)-1
            return cut[k]
        for (i,j,k),kx in zip(tri,ks):
            A_,B_,C2=LV[i],LV[j],LV[k]
            if A_==B_==C2: add=[((i,j,k),A_)]
            elif A_!=B_ and B_!=C2 and A_!=C2:
                x_,y_,z_=cross(i,j),cross(j,k),cross(k,i); c_=(np.array(pos[x_])+pos[y_]+pos[z_])/3; pos.append(c_.tolist()); vs.append(p.bm.verts.new(M@V(c_))); o=len(vs)-1
                add=[((i,x_,o),A_),((i,o,z_),A_),((j,y_,o),B_),((j,o,x_),B_),((k,z_,o),C2),((k,o,y_),C2)]
            else:
                while LV[i]!=LV[j]: i,j,k=j,k,i # k is the odd one out
                x_,y_=cross(j,k),cross(k,i); add=[((k,y_,x_),LV[k]),((i,j,x_),LV[i]),((i,x_,y_),LV[i])]
            for q,l in add: out.append(q); ls.append(l); k2.append(kx)
        tri,ks=out,k2
    for i,q in enumerate(tri):
        try: fc=p.bm.faces.new([vs[j] for j in q])
        except ValueError: continue
        fc.smooth=True; fc.material_index=p.mi(ls[i]); u_,w_=((1,2),(0,2),(0,1))[ks[i]]
        for l_,j in zip(fc.loops,q): l_[p.uv].uv=(pos[j][u_]/tl,pos[j][w_]/tl)
def beam(p,a,b,w,h,m,seed=0,n=10,up=(0,0,1),wob=.03): # a sawn balk that has been under water a long time
    a,b=V(a),V(b); d=(b-a); ln=d.length; d/=ln; up=(0,1,0) if abs(d.z)>.95 and up==(0,0,1) else up; s=d.cross(V(up)).normalized(); u=s.cross(d)
    def f(q,v):
        t=q*4; i=int(t)%4; k=t-int(t); C=[(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]; x=C[i][0]+(C[i+1][0]-C[i][0])*k; y=C[i][1]+(C[i+1][1]-C[i][1])*k; r=1-.07*(abs(x)*abs(y))**6; o=a+d*(ln*v); g=1+wob*nz(v*ln*.35,x,y,1.,seed)*2; return tuple(o+s*(x*w/2*r*g)+u*(y*h/2*r*g))
    p.grid(f,16,n,m,closed_u=True); p._ends=None
    for v,sg in((0,-1),(1,1)): # the sawn ends, cut to the same outline
        q=[V(f(i/16,v)) for i in range(16)]; T=p.stack[-1]; vs=[p.bm.verts.new(T@x) for x in(q if sg>0 else q[::-1])]; fc=p.bm.faces.new(vs); fc.material_index=p.mi(m); t=TILE.get(m.split('#')[0].split('@')[0],1); o=a+d*(ln*v); [l.__getitem__(p.uv).__setattr__('uv',((x-o).dot(s)/t,(x-o).dot(u)/t)) for l,x in zip(fc.loops,q if sg>0 else q[::-1])]
def turned(p,prof,m,c=(0,0,0),n=28): p.lathe(prof,m,n,c=c)
def finish(name,cols=4,samples=20,dist=3.0):
    sel=[a for a in sys.argv[1:] if a not in('look','big')]; bpy.context.view_layer.update()
    for n_,(e,ps) in ALL.items():
        if arg('look') and sel and n_ not in sel: continue
        for q in ps:
            if len(q.bm.faces): q.build(); q.ok=1
    bpy.context.view_layer.update()
    if arg('look'):
        from PIL import Image; T_='/tmp/claude-0/s/694743953794/scratchpad/'; I=[]
        for n_,(e,ps) in ALL.items():
            if sel and n_ not in sel: continue
            B=[o.matrix_world@V(c) for o in[q.obj for q in ps if getattr(q,'ok',0)] for c in o.bound_box]; lo=V([min(b[i] for b in B) for i in range(3)]); hi=V([max(b[i] for b in B) for i in range(3)]); c=(lo+hi)/2; d=(hi-lo).length; f=ANG.get(n_,(.62,-1.02,.34)); render(T_+f'tl_{n_}.jpg',(c.x+d*f[0],c.y+d*f[1],c.z+d*f[2]),tuple(c),45,(460,400),16,sun_e=3.0); I.append(Image.open(T_+f'tl_{n_}.jpg'))
        n=cols; W=Image.new('RGB',(n*460,-(-len(I)//n)*400)); [W.paste(m,(i%n*460,i//n*400)) for i,m in enumerate(I)]; W.save(T_+'tl.jpg',quality=88); print('RENDERED',len(I))
    else:
        for _,ps in ALL.values(): # what is only bumped into throws no shade
            for q in ps:
                if getattr(q,'ok',0) and q.name.startswith('COL'): q.obj.hide_render=True
        bake_ao([q.obj for _,ps in ALL.values() for q in ps if getattr(q,'ok',0) and not q.name.startswith(('GLASS','DECAL','COL'))],samples,dist); export(name)
ANG={}
