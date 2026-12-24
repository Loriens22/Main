"""Chorus Hunter, 3.1 m: pack hunter of the channels. Long snout, rows of light pores along brow and jaw, a comb of glowing gill slits, ribbed crest, long serrated flippers, thin curved flukes."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('chorus'); T=[(1.56,.022,.018,.014,-.010),(1.50,.052,.036,.030,-.008),(1.32,.092,.062,.052,.005),(1.05,.150,.100,.090,.028),(.75,.212,.150,.140,.045),(.48,.248,.185,.182,.045),(.2,.262,.205,.212,.035),(-.1,.262,.212,.212,.035),(-.42,.232,.200,.185,.050),(-.8,.158,.150,.130,.080),(-1.12,.085,.090,.080,.105),(-1.36,.044,.050,.042,.110),(-1.52,.014,.016,.014,.108)]; ax=lambda y:float(curve(T,np.array([y]),4)[0]); wd=lambda y:float(curve(T,np.array([y]),1)[0]); hg=lambda y:float(curve(T,np.array([y]),2)[0]); base=body(T,2.15)
BR=path([(.020,1.53,.018),(.060,1.36,.056),(.108,1.12,.098),(.158,.88,.140),(.180,.70,.155),(.160,.55,.180)],40); JW=path([(.022,1.525,-.026),(.074,1.36,-.026),(.128,1.12,-.040),(.182,.86,-.062),(.215,.68,-.050)],40)
GL=[path([(.262-.003*k,.655-.048*k,.075),(.292-.002*k,.628-.048*k,.0),(.268,.640-.048*k,-.085),(.205,.675-.048*k,-.150)],10) for k in range(10)]
def full(x,y,z):
    a=np.abs(x); d=base(x,y,z)
    for i in range(0,38,3): r=.0125*math.sin(pi*(i+4)/46)+.004; d=smin(d,rc(a,y,z,BR[i],BR[min(i+3,39)],r,r),.022)
    d=smin(d,ell(a,y,z,(.170,.80,.055),(.045,.13,.055)),.05); d=smax(d,-ell(a,y,z,(.213,.835,.058),(.020,.038,.026)),.010); d=smin(d,ell(a,y,z,(.18,.42,-.05),(.09,.20,.11)),.08)
    for G in GL: 
        for i in range(9): d=smax(d,-rc(a,y,z,G[i],G[i+1],.0085,.0085),.008)
    for k in range(6): d=d+.0035*np.exp(-((a-(.02+.032*k))/.006)**2)*ss(-.05,-.10,z)*ss(.35,.7,y)*ss(1.25,1.0,y)
    return smin(d,ell(a,y,z,(.225,.26,-.075),(.085,.15,.085)),.07)
zm=lambda y:-.006+.020*np.sin((y-.86)*5.2)*ss(.86,1.,y)-.060*ss(1.15,.86,y)+.012*ss(1.40,1.54,y)
g,low,jaw=mouth(full,.86,-.062,.085,zm,wall=.034,deep=.045,k=.03); b.bone('root',(0,.12,.04),(0,.45,.045)); b.bone('head',(0,.55,.045),(0,1.5,.0),'root'); b.bone('jaw',(0,.86,-.062),(0,1.5,-.06),'head'); b.chain('spine',[(0,y,ax(y)) for y in(.12,-.18,-.48,-.78,-1.06,-1.30,-1.52)],'root')
bw=lambda v:{**{k:a*(1-ss(.36,.68,v[:,1])) for k,a in b.along('spine')(v).items()},'head':ss(.36,.68,v[:,1])*(1-jaw(v)),'jaw':ss(.36,.68,v[:,1])*jaw(v)}
b.sculpt('skin',g,(-.36,-1.56,-.32),(.36,1.62,.32),.0095,36000,True,st=lambda v:np.stack([(1.58-v[:,1])/3.1,np.arctan2(v[:,0],v[:,2]-curve(T,v[:,1],4))/6.2832+.5],1),w=bw)
n0=len(b.parts)
for i in range(20): y=1.50-.026*i; x=wd(y)-.014; l=.022*(1+.5*(i%2)); q=np.array((x,y,float(zm(np.array(y)))+.006)); b.spike('tooth',q,q+[-.002,-.006,-l],.0048,(0,.003,0),5,4,'head',dens=.6); q=np.array((x*.92,y-.013,float(zm(np.array(y)))-.010)); b.spike('tooth',low(q),low(q+[0,-.006,l]),.0046,(0,.003,0),5,4,'jaw',dens=.6)
b.ball('eye',(.208,.835,.058),.0215,18,12,'head',ax=(.93,.36,.05)); fl=lambda v:(.36*np.sin(np.pi*np.clip(v*.76+.18,0,1))**.75*(1-.28*v)+.02)*np.sqrt(max(0,1-v**5))+.002
flipper(b,'fin',(.245,.27,-.095),(.86,-.24,-.42),(-.1,-1,-.12),1.28,fl,.075,'fin_R',44,20,.44,-.05,nb=3,parent='root',scal=11); flipper(b,'fin',(.17,-.52,-.07),(.80,-.32,-.52),(-.1,-1,-.12),.62,lambda v:fl(v)*.55,.036,'pel_R',26,14,.45,0,nb=2,parent='spine_02',scal=6); flipper(b,'fluke',(.028,-1.42,.108),(.86,-.50,.02),(-.25,-1,0),.92,lambda v:(.24*(1-v)**.75+.09*np.sin(np.pi*v)+.01)*np.sqrt(max(0,1-v**6))+.002,.036,'fluke_R',30,14,.60,.12,nb=2,parent='spine_05',lead=.12)
mirror_bones(b); b.mirror(n0); v=np.linspace(0,1,84)[:,None]; u=np.linspace(0,1,9)[None]; y=.22-1.36*v; Tz=np.array([[ax(a)+hg(a)] for a in y[:,0]]); H=.125*(np.sin(np.clip(v*.94+.03,0,1)*pi)**.7)*(.70+.55*np.exp(-((v-.40)/.10)**2)+.10*np.sin(v*34*pi/2)); Pc=np.stack(np.broadcast_arrays(0*u,y-.10*u*u*(.3+v),Tz-.012+H*u),-1); b.sheet('crest',Pc,.018*(1-.85*u)*np.ones_like(v)+.001,bw,.9,np.stack(np.broadcast_arrays(v,u),-1))
def paint(T):
    from scipy.spatial import cKDTree
    P=T.p; A=np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],1); s,t=T.s,T.t; big=fbm(P,1.7,3); med=fbm(P,6,5); fine=fbm(P,28,7,4); q=P+np.stack([med,fbm(P,6,8),fbm(P,6,9)],1)*.05; d1,d2,ci=cell(q*np.array([1,.55,1],F),7.5,3); net=ss(.13,.0,d2-d1); ln=ridged(P*np.array([3.4,.30,3.4],F)+med[:,None]*.05,3.4,11,4); c=np.broadcast_to(hx('232d3a'),(len(P),3)).copy(); c=lay(c,'3a3550',ss(0,.5,big)*.55); c=lay(c,'5d7288',net*.42*ss(-.4,.4,med)); c=lay(c,'6f7f92',ss(.62,.95,ln)*.45); un=ss(.0,-.75,T.n[:,2]); c=lay(c,'55524e',un*.55); c=lay(c,'0d1118',ss(.45,.15,ln)*.5); gw=np.abs(np.sin(A[:,0]*98))*ss(-.05,-.12,P[:,2])*ss(.3,.6,P[:,1]); c=lay(c,'10151c',(1-gw)*ss(-.05,-.12,P[:,2])*ss(.3,.6,P[:,1])*.5); h=.0045*ln+.0018*net+.0010*fine; ro=.24+.10*(1-ln)+.04*med; em=0*h; tr=0*h
    por=0*h
    for L,n,r in((BR,26,.0085),(JW,26,.0070),(BR+[.012,.0,-.016],20,.0045)):
        i=np.linspace(1,37,n).astype(int); X=L[i]; k=cKDTree(X).query(A,k=1); rr=r*(1.15-.55*(k[1]/n)); por=np.maximum(por,np.exp(-(k[0]/rr)**2)); ring=np.exp(-((k[0]-rr*1.7)/(rr*.5))**2); c=lay(c,'0a0c10',ring*.55*T.is_('skin'))
    sk=T.is_('skin'); por=por*sk; gd=np.min([cKDTree(path(G,40)).query(A,k=1)[0] for G in GL],axis=0); gi=np.exp(-(gd/.0125)**2)*sk; c=lay(c,'7a6a58',np.exp(-(gd/.026)**2)*.35*sk); c=lay(c,'48c8c0',gi); c=lay(c,'ffcf8c',np.clip(por*1.3,0,1)); em=np.maximum(por,.62*gi); h=h-.002*por
    d=full(*P.T.astype(F)); y=P[:,1]-.86; z=P[:,2]+.062; cs,sn=math.cos(.085),math.sin(.085); d2_=full(P[:,0].astype(F),(.86+y*cs-z*sn).astype(F),(-.062+y*sn+z*cs).astype(F)); ins=sk&(P[:,1]>.84)&(np.minimum(np.abs(d),np.abs(d2_))>.013)&(np.maximum(d,d2_)<.02); c[ins]=(hx('5a2c30')*(.7+.5*np.clip(.5+med,0,1))[:,None])[ins]; ro=np.where(ins,.16,ro); em=np.where(ins,0,em)
    f=T.is_('fin')|T.is_('fluke'); v_=veilpaint(T,'26323f','7f93a6','3a4654',13,.7,3,True,.07); c[f]=v_[0][f]; h=np.where(f,v_[1]*1.2,h); ro=np.where(f,.20,ro); tr=np.where(f,v_[3]*.8*ss(.1,.5,t),tr); k=T.is_('crest'); rb=.5+.5*np.cos(s*34*pi); cc=mix(np.broadcast_to(hx('2a303c'),c.shape),hx('8a8078'),rb*.55); cc=lay(cc,'c09a6a',ss(.8,1,t)*.35); c[k]=cc[k]; h=np.where(k,.0045*rb,h); tr=np.where(k,.5*ss(.2,.9,t),tr)
    k=T.is_('tooth'); c[k]=hx('d8ceb8'); ro=np.where(k,.2,ro); tr=np.where(k,.3,tr); c,h,ro=eyepaint(T,c,h,ro,'eye','6a5a44',.18,False,'14161a'); return c,h,ro,em,tr
run(b,paint,[((2.5,3.0,.35),(0,.35,-.05),42),((3.6,-1.4,1.3),(0,-.15,0),40),((1.05,1.75,.42),(.03,.85,.02),50),((.1,.05,5.2),(0,-.1,0),40)],ao=.35,light=dict(sky=(.05,.13,.18),sky_e=1.5))
