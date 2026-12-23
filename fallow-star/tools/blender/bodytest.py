from kit import *; import time,human; from sculpt import *; from headtest_m import pl
reset(); t=time.time(); bpy.context.scene.render.engine='CYCLES'
for i,k in enumerate((dict(sex='m'),dict(sex='f',over=False),dict(sex='f',over=False,coat=True))):
    B=human.Body(**k,seed=i+2); v,tr=march(B.field,(-.34,-.20,.10),(.34,.22,1.52),.0032); v,tr=components(v,tr,1 if i<2 else 3); print('m',len(tr),round(time.time()-t,1),flush=True); o=to_mesh('b',v,tr,16000,B.field); o.data.materials.append(pl('c'+str(i),((.17,.24,.20),(.4,.2,.14),(.6,.58,.5))[i],.9)); o.location=(i*.75,0,0)
    f=human.Head().world(human.Head().full); v,tr=march(f,(-.12,-.125,1.44),(.12,.140,1.775),.002,True); v,tr=components(v,tr); o=to_mesh('h',v,tr,4000,f); o.data.materials.append(pl('s',(.55,.33,.24))); o.location=(i*.75,0,0)
v,tr=march(human.boot,(.02,-.10,-.005),(.19,.20,.22),.0025); print('boot',len(tr))
for i in range(3):
    for s in(-1,1): o=to_mesh('bt',v*np.array((s,1,1)),tr[:,::s],2500); o.data.materials.append(pl('bt',(.05,.04,.03),.5)); o.location=(i*.75,0,0)
S=SCR
render(S+'/ht0.jpg',(.75,4.6,1.15),(.75,0,.92),44,(1100,900),30,sun=(.75,.6,.6),sun_e=3,sky_e=.5)
render(S+'/ht1.jpg',(3.6,-2.6,1.25),(.75,0,.92),44,(700,900),30,sun=(.65,-.5,.6),sun_e=3,sky_e=.5)
print('done',round(time.time()-t,1))
