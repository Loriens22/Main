"""carve(o, boxes): nothing of the outside may stand in a room. The skin is cut along the room's box and what is inside the box goes. Import it after kit or solform"""
import bmesh
def carve(o,boxes):
    bm=bmesh.new(); bm.from_mesh(o.data); n0=len(bm.faces)
    for x0,x1,y0,y1,z0,z1 in boxes:
        def near(f): P=[v.co for v in f.verts]; return min(p.x for p in P)<x1 and max(p.x for p in P)>x0 and min(p.y for p in P)<y1 and max(p.y for p in P)>y0 and min(p.z for p in P)<z1 and max(p.z for p in P)>z0
        for ax,v in((0,x0),(0,x1),(1,y0),(1,y1),(2,z0),(2,z1)):
            F=[f for f in bm.faces if near(f) and min(q.co[ax] for q in f.verts)<v-1e-4 and max(q.co[ax] for q in f.verts)>v+1e-4]
            if F: n=[0,0,0]; n[ax]=1; c=[0,0,0]; c[ax]=v; G={*F,*(e for f in F for e in f.edges),*(q for f in F for q in f.verts)}; bmesh.ops.bisect_plane(bm,geom=list(G),plane_co=c,plane_no=n,dist=1e-5)
        K=[f for f in bm.faces if x0<=(c:=f.calc_center_median()).x<=x1 and y0<=c.y<=y1 and z0<=c.z<=z1]; bmesh.ops.delete(bm,geom=K,context='FACES')
    n1=len(bm.faces); bm.to_mesh(o.data); bm.free(); print('EXPORT carve',o.name,n0,'->',n1)
