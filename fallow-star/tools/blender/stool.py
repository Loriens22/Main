"""folding camp stool: two crossed frames of alloy tube, a canvas seat, rubber feet. Origin on the floor, sitter faces +Y"""
import sys,math; from kit import *; reset()
f=Part('stool'); W,H,D=.42,.455,.36; t=.0125; AL='steel'; CV='canvas#6a5a42'
for s,x in((1,W/2-.022),(-1,W/2)): # inner and outer frame, crossing at the middle
    y0,y1=-s*D/2,s*D/2; c=[(-x,y1,H-.012),(-x,y0,.03),(-x+.03,y0,.012),(x-.03,y0,.012),(x,y0,.03),(x,y1,H-.012)]
    f.tube(c,t,AL,14,smoothn=3); f.tube([(-x,y1,H-.012),(x,y1,H-.012)],t,AL,14)
    for q in(-1,1): f.box((q*(x-.05),y0,.008),(.06,.032,.016),'rubber',.005,2)
for q in(-1,1): f.cyl((q*(W/2-.011),0,H/2),.016,.05,'darkmetal',16,'x',.003); f.cyl((q*(W/2+.018),0,H/2),.009,.008,'steel',6,'x',.001)
def seat(u,v): # cloth hangs in a shallow trough between the two top bars
    a=v*2-1; return((u-.5)*(W-.07),a*(D/2+.012),H-.004-.030*(1-a*a)-.012*(1-(2*u-1)**2)*(1-a*a))
f.grid(seat,14,18,CV); f.grid(lambda u,v:tuple(c-(0,0,.004)[i] for i,c in enumerate(seat(u,v))),14,18,CV,flip=True)
for s in(-1,1): f.grid(lambda u,v,s=s:((u-.5)*(W-.07),s*(D/2)+.0165*math.sin(v*2*pi)*s,H-.012+.0165*math.cos(v*2*pi)),14,16,CV,closed_v=True) if False else f.tube([(-(W-.07)/2,s*D/2,H-.012),((W-.07)/2,s*D/2,H-.012)],.0165,CV,14); [f.box((x,s*(D/2-.035),H-.0195),(.012,.03,.003),'canvas#4a4030',.001) for x in(-.14,-.05,.05,.14)]
f.build(40)
# folding donning stand: a yoke that holds the hard torso under the arms while somebody rises into it from below
g=Part('stand'); Y=-.46; YL='paint#b98a2e'
for s in(-1,1):
    g.tube([(s*.06,Y,.018),(s*.30,Y,.018),(s*.36,Y+.06,.018),(s*.36,.06,.018)],.016,AL,14,smoothn=3); g.cyl((s*.36,.06,.018),.0175,.03,'rubber',16,'y',.004); g.cyl((s*.36,Y+.10,.009),.022,.016,'rubber',16,'z',.003)
    g.tube([(s*.035,Y,1.30),(s*.24,Y,1.30),(s*.285,Y+.05,1.30),(s*.285,-.05,1.285),(s*.262,.05,1.283)],.013,AL,14,smoothn=3); g.tube([(s*.285,-.22,1.2925),(s*.262,.045,1.284)],.0195,'rubber',14); g.tube([(s*.022,Y,1.02),(s*.20,Y,1.285)],.009,AL,10)
    g.box((s*.24,Y,1.30),(.03,.036,.036),YL,.004,2)
g.box((0,Y,.02),(.15,.07,.036),YL,.006,2); g.cyl((0,Y,.55),.021,1.05,AL,20,'z',.003); g.cyl((0,Y,1.14),.016,.40,'darkmetal',18,'z',.002); g.box((0,Y,1.06),(.055,.055,.05),YL,.006,2); g.cyl((.046,Y,1.06),.017,.03,'rubber',18,'x',.004); g.box((0,Y,1.30),(.085,.045,.045),YL,.006,2)
for z in(.30,.42): g.box((0,Y+.0215,z),(.03,.003,.05),'cabin#cfc8b6',.001,1)
g.build(40)
if 'shot' in sys.argv: import os; orient_all(); render(os.environ.get('SCR','.')+'/stool.jpg',(1.9,1.9,1.3),(0,-.2,.62),40,(700,560),24,sky_e=1.2)
else: orient_all(); bake_ao([o for o in bpy.data.objects if o.type=='MESH'],24,.3) if 'bake_ao' in globals() else None; export('stool')
