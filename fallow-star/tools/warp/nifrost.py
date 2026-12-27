"""Frost flowers of Nivalith: feathers of ice that grow out of new, clear ice in still nights. Each feather is a rib with barbs, and on the barbs smaller barbs, all real surfaces. nifrost.py [look] -> raw/nifrost.glb
Corner colours: R shade, G towards the tip, B thinness. z up, metres."""
import sys,os,math; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
import numpy as np, bpy, kit
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'); pi=math.pi; unit=lambda v:v/max(1e-9,np.linalg.norm(v))
class Sheet_:
    def __init__(s): s.V=[]; s.T=[]; s.N=[]; s.C=[]
    def tri(s,P,n,c):
        if np.dot(np.cross(P[1]-P[0],P[2]-P[0]),n)<0: P=[P[0],P[2],P[1]]; c=[c[0],c[2],c[1]]
        b=len(s.V); s.V+=P; s.T.append((b,b+1,b+2)); s.N+=[n]*3; s.C+=c
    def quad(s,a,b,c,d,n,ca,cb,cc,cd): s.tri([a,b,c],n,[ca,cb,cc]); s.tri([a,c,d],n,[ca,cc,cd])
def feather(S,r,o,az,tilt,L,bend,g,R0):
    """o foot, az where it leans, tilt from upright, L length, bend outwards; g grade; R0 radius of the flower for the shade"""
    out=np.array([math.cos(az),math.sin(az),0.]); up=np.array([0,0,1.]); side=np.array([-out[1],out[0],0.]); tw=r.normal()*.25; side=unit(side+up*tw); n=[12,7,3][g]; P=[o]; D=[]; a=tilt
    for i in range(n): d=unit(up*math.cos(a)+out*math.sin(a)); D.append(d); P.append(P[-1]+d*L/n); a+=bend/n
    D.append(D[-1]); w=lambda t:(math.sin(pi*min(1,t*.86+.12))**.8)*L*.30; col=lambda p,t,e:[min(1,max(.25,.30+.9*p[2]/(L*.7)+.25*np.linalg.norm(p[:2])/R0)),t,.45+.55*e,1]; nr=[unit(np.cross(side,d)) for d in D]
    if g==2:
        for i in range(n): t0,t1=i/n,(i+1)/n; a0,a1=w(t0)*.42,w(t1)*.42*(i<n-1); S.quad(P[i]-side*a0,P[i]+side*a0,P[i+1]+side*a1,P[i+1]-side*a1,nr[i],col(P[i],t0,.6),col(P[i],t0,.6),col(P[i+1],t1,1),col(P[i+1],t1,1))
        return
    for i in range(n): t0,t1=i/n,(i+1)/n; h0,h1=L*.016*(1-t0*.8),L*.016*(1-t1*.8); S.quad(P[i]-side*h0,P[i]+side*h0,P[i+1]+side*h1,P[i+1]-side*h1,nr[i],col(P[i],t0,.2),col(P[i],t0,.2),col(P[i+1],t1,.3),col(P[i+1],t1,.3))
    m=[17,9][g]
    for j in range(m):
        t=(j+.6)/m; k=min(n-1,int(t*n)); f=t*n-k; p=P[k]*(1-f)+P[k+1]*f; d=D[k]; l=w(t)*r.uniform(.8,1.15); nn=nr[k]
        for s in(-1,1):
            q=unit(side*s*.80+d*.62+nn*r.normal()*.10); e=p+q*l; ww=L*(.020 if g==0 else .040)*(1-.4*t); wd=unit(np.cross(nn,q)); m1=p+q*l*.42; c0,c1,c2=col(p,t,.3),col(m1,t,.6),col(e,t,1.)
            S.tri([p,m1+wd*ww,e],nn,[c0,c1,c2]); S.tri([p,e,m1-wd*ww],nn,[c0,c2,c1])
            if g==0:
                for u in(.30,.50,.68,.84):
                    b=p+q*l*u
                    for z in(-1,1): v=unit(q*.62+wd*z*.80); ll=l*.30*(1-u*.55); S.tri([b-q*ww*.45,b+q*ww*.45,b+v*ll],nn,[c1,c1,c2])
def flower(seed,N,R,H,flat,g):
    r=np.random.default_rng(seed); S=Sheet_(); use=N if g<2 else max(6,int(N*.62))
    for i in range(N):
        q=math.sqrt((i+.5)/N); az=i*2.39996+r.normal()*.25; o=np.array([math.cos(az),math.sin(az),0.])*R*.30*q-np.array([0,0,.012]); tl=(.10+1.05*q**1.3)*flat+r.normal()*.06; L=H*(1-.35*q)*r.uniform(.72,1.15); b=r.uniform(.35,.95)*(1 if q>.3 else .5)
        if i<use: feather(S,r,o,az,tl,L,b,g,R)
        else: r.random(40)
    return S
def comb(seed,g):
    """a row of tall feathers along a hair crack"""
    r=np.random.default_rng(seed); S=Sheet_(); N=15
    for i in range(N):
        u=(i-(N-1)/2)*.085+r.normal()*.015; h=.50*math.exp(-(u/.42)**2)*r.uniform(.75,1.2)+.10; feather(S,r,np.array([u,.03*math.sin(u*7)+r.normal()*.008,-.015]),pi/2*(1 if i%2 else -1)+r.normal()*.5,.10+abs(r.normal())*.22,h,r.uniform(.2,.6),g,.6)
    return S
K={'frost_a':lambda g:flower(5,24,.24,.21,1.,g),'frost_b':lambda g:flower(11,15,.12,.105,1.1,g),'frost_c':lambda g:comb(17,g),'frost_d':lambda g:flower(23,34,.34,.34,.92,g)}
if __name__=='__main__':
    kit.reset(); mt=bpy.data.materials.new('NIFRO'); x=0
    for nm,f in K.items():
        c=[]
        for g in range(3):
            S=f(g); V=np.array(S.V,np.float32); T=np.array(S.T,np.int32); c.append(len(T)); me=bpy.data.meshes.new(f'{nm}_{g}'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(len(T)*3); me.loops.foreach_set('vertex_index',T.ravel()); me.polygons.add(len(T)); me.polygons.foreach_set('loop_start',np.arange(len(T),dtype=np.int32)*3); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(T),bool)); L=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); L.data.foreach_set('color',np.array(S.C,np.float32)[T.ravel()].ravel()); me.normals_split_custom_set(np.array(S.N)[T.ravel()].tolist()); me.materials.append(mt); o=bpy.data.objects.new(f'{nm}_{g}',me); bpy.context.scene.collection.objects.link(o)
        print(nm,c,V.min(0).round(2),V.max(0).round(2))
    if 'look' in sys.argv:
        b=mt.node_tree.nodes.get('Principled BSDF') if mt.use_nodes else None
        for i,n in enumerate(K): 
            for g in range(3): o=bpy.data.objects[f'{n}_{g}']; o.location=(i*.95-1.4,g*.8,0)
        kit.render(os.environ.get('SCR','/tmp')+'/nifrost.jpg',(-.2,-2.3,1.25),(-.1,.55,.12),46,samples=24,res=(1400,760))
    else: bpy.ops.export_scene.gltf(filepath=os.path.join(ROOT,'raw/nifrost.glb'),export_format='GLB',export_yup=True,export_texcoords=False,export_normals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_materials='EXPORT',export_image_format='NONE'); print(round(os.path.getsize(os.path.join(ROOT,'raw/nifrost.glb'))/1e6,2),'MB')
