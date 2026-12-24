"""LANTERN: paper with a light in it and nobody holding the string. Round, tall, folded like a star, or built like a small house; it goes from room to room to see who is still up."""
from dry import *
b=Dry('lantern','lantern',len=2.0,mouth=[0,-.5],axis='z',frame='shade',bare=['bow','wing'],glass=0)
b.bone('root',(0,0,0),(0,0,.4)); 
def shade(v,prof,k,sq=0,pl=0.,wob=0.):
    S=[]
    for i,(z,r) in enumerate(prof):
        row=[]
        for j in range(k): a=j/k*2*pi; q=1/max(abs(math.cos(((a+pi/sq)%(2*pi/sq))-pi/sq))/math.cos(pi/sq),.01) if sq else 1; row.append((math.sin(a)*r*q*(1+pl*math.cos(a*24)),math.cos(a)*r*q*(1+pl*math.cos(a*24)),z+wob*math.sin(a*3)))
        S.append(row)
    S=np.array(S); st=np.stack(np.broadcast_arrays(np.linspace(0,1,len(prof))[:,None],((np.arange(k)/k)*2%1)[None]),-1).reshape(-1,2); loft(b,f'shade@{v}:cloth',S,'root',1.,st,False); own(b,len(b.parts)-1)
n=45; z=np.linspace(.62,-.62,n); shade('a',[(q,.60*math.sqrt(max(.02,1-(q/.70)**2))*(1+.035*math.cos(i*pi))) for i,q in enumerate(z)],48)
shade('b',[(q,(.36+.05*math.cos(q*5))*(1+.028*math.cos(i*pi))) for i,q in enumerate(np.linspace(.86,-.80,59))],40)
shade('c',[(q,(.62-.62*abs(q)/.86*.9)+.05) for q in np.linspace(.80,-.80,33)],80,5,.0); shade('d',[(.80,.10),(.62,.20),(.40,.60),(.36,.60),(.35,.44),(-.55,.40),(-.56,.46),(-.62,.46),(-.62,.10)],64,4)
for v,zt,zb,r in(('a',.62,-.62,.22),('b',.86,-.80,.32),('c',.80,-.80,.07),('d',.80,-.62,.30)):
    for zz in(zt,zb): b.tube(f'rim@{v}:iron',np.array([(math.sin(a)*r,math.cos(a)*r,zz) for a in np.linspace(0,2*pi,33)]),.020,7,'root',.4); own(b,len(b.parts)-1)
b.at=A(0,0,.0); b.ball('flame:lamp',(0,0,.03),.105,16,12,'root',1.,sq=(1,1,2.1),ax=(0,0,1)); b.tube('flame:horn',np.array([(0,0,-.55),(0,0,-.30),(0,0,-.18)]),np.array([.09,.085,.08]),14,'root',.5); b.at=None
n0=len(b.parts)
for v,y,z,r in(('a',.560,.08,.070),('b',.365,.30,.060),('c',.545,.06,.062),('d',.415,.06,.066)): eye(b,(.150,y,z),r,(.18,1,.0),'root',.35,20,12,f'eye@{v}:eye')
b.at=A(.40,.30,0); P=np.array([[A(.42+.62*u,.10-.55*q*(.3+.7*math.sin(min(1,u+.15)*pi*.85)),.10+.20*u-.10*q) for u in np.linspace(0,1,15)] for q in np.linspace(0,1,10)]); b.chain('erf_R',[(.42,.0,.10),(.72,-.05,.20),(1.04,-.1,.28)],'root'); b.sheet('wing@a:fin',P,.006,b.along('erf_R'),.9,np.stack(np.broadcast_arrays(np.linspace(0,1,15)[None],np.linspace(0,1,10)[:,None]),-1)); b.at=None; auto(b,{'erf_R':'wing'}); lr(b,n0)
b.chain('tas',[(0,0,-.70),(0,0,-.98),(0,0,-1.28),(0,0,-1.60)],'root'); wt=b.along('tas'); b.at=A(0,0,-.62); b.tube('tail@a:string',np.array([(0,0,-.60),(0,0,-.98)]),.013,6,wt,.4); b.ball('tail@a:gem',(0,0,-1.0),.062,14,10,wt,.5); rg=np.random.default_rng(3)
for i in range(46): a=rg.uniform(0,2*pi); r=.045*math.sqrt(rg.random()); b.spike('tail@a:string',(math.sin(a)*r,math.cos(a)*r,-1.03),(math.sin(a)*r*2.0,math.cos(a)*r*2.0,-1.52-.10*rg.random()),.008,(0,0,0),4,4,wt,.2)
for i in range(6): a=i/6*2*pi; X=path([(math.sin(a)*.20,math.cos(a)*.20,-.60),(math.sin(a)*.26,math.cos(a)*.26,-.95),(math.sin(a+.4)*.20,math.cos(a+.4)*.20,-1.30),(math.sin(a+.9)*.24,math.cos(a+.9)*.24,-1.66)],18); e=A(math.cos(a),-math.sin(a),0); b.sheet('tail@b:cloth',np.array([[q+e*x*.045+A(0,0,-.03*abs(x)*(j==17)) for x in np.linspace(-1,1,5)] for j,q in enumerate(X)]),.005,wt,.6)
for i in range(3): b.ball('tail@c:lamp',(0,0,-.82-.26*i),.070-.012*i,12,8,wt,.5); b.tube('tail@c:string',np.array([(0,0,-.60-.26*i),(0,0,-.78-.26*i)]),.010,5,wt,.2)
b.at=A(0,0,.80); b.tube('hook:iron',np.array([(math.sin(a)*.13,0,.93+math.cos(a)*.13) for a in np.linspace(-2.6,2.6,21)]),.015,7,'root',.4); b.at=None; auto(b,{'tas':'tail'})
for i in range(9): a=i/9*2*pi; b.at=A(0,0,.80); leaves(b,'bow@a:cloth',[(math.sin(a)*.10,math.cos(a)*.10,.84)],'root',3,.34,i,(1.,1.,.5),(math.sin(a),math.cos(a),.3),.34); b.at=None
b.breed(ao=.15)
