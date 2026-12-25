"""Errata, twenty-two units (some ninety metres): a bookworm. The back of it is a back: raised bands, and a title now and then, in gold. The skin is what it has read, a little stretched. Every segment is a book lying open, and it goes through the air by turning the pages. It reads with its glasses on, under a green eyeshade, with a red pencil; and when it is quite sure, the glasses go up, and the face comes apart in three, and the teeth are type"""
from giantkit import *
from PIL import ImageDraw,ImageFont
b=Beast('errata'); rr=np.random.default_rng(131); NS=24; SG=.9; Y0=-.62; YE=Y0-NS*SG
b.bone('root',(0,-.55,0),(0,.0,0)); b.bone('head',(0,-.35,.0),(0,1.0,.10),'root'); b.bone('spec',(0,.02,.52),(0,1.6,.44),'head'); b.bone('visor',(0,.55,.78),(0,1.5,.80),'head'); b.bone('jaw_R',(.62,.16,-.40),(.40,1.35,-.42),'head')
b.chain('sp',[(0,Y0-SG*i,0) for i in range(NS+1)],'root'); aw=b.along('sp')
def RB(y): # how thick, at y: rings, five to a segment
    q=(Y0-np.asarray(y,float))/SG; t=np.clip(q/NS,0,1); r=(.90+.16*ss(0,3,q)-.05*ss(8,14,q))*(1-ss(.70,1.0,t)*.72); f=q%1; return r*(1+.055*np.sin(np.pi*f)**.7+.010*np.cos(q*2*np.pi*5))
def bw(v): f=ss(Y0+.25,Y0-.35,v[:,1]); o={k:c*f for k,c in aw(v).items()}; o['root']=(1-f)*ss(.0,-.5,v[:,1]); o['head']=(1-f)*(1-ss(.0,-.5,v[:,1])); return o
ys=np.linspace(-.25,YE,430); b.tube('skin',np.stack([0*ys,ys,-.05*ss(-6,-20,ys)],-1),np.where(ys>Y0,.93,RB(ys)),44,bw,1.05)
for i in range(NS+1): # the bands, raised
    y=Y0-SG*i; r=float(RB(y))+.012; am=1.02; g=np.linspace(-am,am,25); Q=np.stack([r*np.sin(g),y+0*g,r*np.cos(g)-.05*ss(-6,-20,y)],-1); b.tube('band',Q,.062*(1-.5*i/NS)*np.interp(np.abs(g),[0,am*.86,am],[1,1,.5]),8,(lambda v,i=i:{f'sp_{min(i,NS-1):02d}':np.full(len(v),.5),(f'sp_{i-1:02d}' if i else 'root'):np.full(len(v),.5)}),1.0)
# ---- the head
def H_(x,y,z): return smin(ell(x,y,z,(0,.40,.10),(1.10,1.18,1.02)),ell(x,y,z,(0,-.35,.0),(.99,.62,.98)),.30)
def pl(x,y,z): return z-(-.36+.17*y)+.05*np.cos(x*3.2)
def J_(x,y,z): return smax(pl(x,y,z),.12-y+.35*np.abs(z+.4)*0,.04)
def C_(x,y,z): return smin(ell(x,y,z,(0,.55,-.34),(.84,.86,.36)),ell(x,y,z,(0,.0,-.26),(.50,.60,.38)),.12)
def upper(x,y,z):
    a=np.abs(x); d=H_(x,y,z); d=smin(d,ell(x,y,z,(0,1.56,.16),(.13,.12,.15)),.10); d=smin(d,ell(a,y,z,(.50,1.24,.40),(.42,.32,.40)),.12); d=smin(d,rc(a,y,z,(.20,1.52,-.06),(.62,1.24,-.14),.085,.06),.08); d=smax(d,-ell(a,y,z,(.48,1.50,.42),(.29,.24,.29)),.05)
    return smax(smax(d,-J_(x,y,z),.05),-C_(x,y,z),.06)
b.sculpt('face',lambda x,y,z:upper(x,y,z)+.016*noise(x,y,z,3.4,3)+.006*noise(x,y,z,9.,5),(-1.4,-1.1,-1.25),(1.4,1.9,1.35),.032,26000,False,w='head',dens=1.7)
def jaw(x,y,z): d=smax(smax(H_(x,y,z)-.015,J_(x,y,z)+.03,.05),-C_(x,y,z),.06); d=smin(d,smax(ell(x,y,z,(0,1.27,-.47),(.30,.19,.15)),J_(x,y,z)+.03,.05),.08); return smax(d,.012-x,.035)
def on(o,d,f,far=2.2):
    d=unit(d); lo,hi=np.zeros(len(d)),np.full(len(d),far)
    for _ in range(24): m=(lo+hi)/2; p=o+d*m[:,None]; i=f(p[:,0],p[:,1],p[:,2])<0; lo=np.where(i,m,lo); hi=np.where(i,hi,m)
    return o+d*lo[:,None]
def lip(th): # the mouth line, outside
    d=np.stack([np.sin(th),np.cos(th),0*th],-1); o=np.stack([0*th,.35+0*th,-.36+.17*(1.1)+0*th],-1); p=on(o,d,H_); p[:,2]=-.36+.17*p[:,1]-.05*np.cos(p[:,0]*3.2); return p
SL=[]
def slug(o,d,L_,w,f,par,ch): d=unit(d); f=unit(f-d*(f@d)); s_=np.cross(d,f); board(b,'slug',o-d*.08,o+d*L_,w,w*1.15,par,tuple(f),1.6,.0,3,3); SL.append((o,d,f,s_,L_,w,ch))
TXT='ERRATUMANDOTHERSTOPS'; th=np.linspace(-1.18,1.18,15); P=lip(th)
for i,(t,p) in enumerate(zip(th,P)): n=A(math.sin(t),math.cos(t),0); slug(p+n*(.030+.012*(i%2))+A(0,0,.02),A(0,0,-1)-n*.10,.24+.07*math.sin(i*2.7)+.10*(abs(i-7)==5),.118,n,'head',TXT[i%len(TXT)])
for i,t in enumerate(np.linspace(-.95,.95,10)): n=A(math.sin(t),math.cos(t),0); p=lip(np.array([t]))[0]; slug(p-n*.38+A(0,0,.05),A(0,-.25,-1),.18+.04*math.sin(i*3.1),.10,n,'head',TXT[(i*3+1)%len(TXT)])
t=np.linspace(-1.45,1.45,60); Q=lip(t); Q[:,2]+=.045; b.tube('lipp',Q,.055*np.interp(np.abs(t),[0,1.3,1.45],[1,.9,.3]),8,'head',1.2)
# spectacles; they go up on hinges behind the ears
LC=[A(sx*.50,1.66,.42) for sx in(1,-1)]; g=np.linspace(0,2*pi,49)
for sx,c in zip((1,-1),LC): ax=unit(A(sx*.20,1,.03)); u=unit(np.cross(ax,A(0,0,1))); v_=np.cross(u,ax); b.tube('gold',c+(u*np.cos(g)[:,None]+v_*np.sin(g)[:,None])*.415,.030,8,'spec',1.); b.tube('gold',path([c+A(sx*.41,-.04,.04),A(sx*1.02,1.25,.52),A(sx*1.19,.55,.56),A(sx*1.16,-.05,.50),A(sx*1.08,-.32,.22),A(sx*1.04,-.30,.02)],40),.026,7,'spec',1.); b.ball('gold',c+A(sx*.44,-.05,.04),.05,10,8,'spec',1.)
b.tube('gold',path([LC[0]+A(-.38,.03,.12),A(.05,1.80,.62),A(-.05,1.80,.62),LC[1]+A(.38,.03,.12)],20),.028,7,'spec',1.)
for sx,s_ in((1,'R'),(-1,'L')): # eyes, much enlarged by the glasses
    c=A(sx*.485,1.34,.42); ax=unit(A(sx*.12,1,-.02)); b.bone('eye_'+s_,tuple(c),tuple(c+ax*.2),'head'); b.ball('eye',c,.265,36,24,'eye_'+s_,3.,ax=ax)
    for nm_,sg in(('lidu_',1),('lidd_',-1)): b.bone(nm_+s_,tuple(c),tuple(c+A(0,.2,0)),'head'); t_=np.linspace(-1.5,1.5,25)[None]; ph=np.linspace(.62,1.60,9)[:,None]; f_=unit(np.cross(A(0,0,1),ax)); u_=np.cross(ax,f_); b.sheet('lid',c+(ax*(np.cos(ph)*np.ones_like(t_))[...,None]+(f_*np.sin(t_)[...,None]+u_*(sg*np.cos(t_))[...,None])*np.sin(ph)[...,None])*.288,.022,nm_+s_,2.)
    for i in range(17): o=A(sx*(.24+.036*i),1.50-.012*i,.72+.03*math.sin(i*.2)); b.spike('brow',o-A(0,.12,0),o+A(sx*(.01+.012*i),.20,-.05+.04*math.sin(i*2.1)),.024,(0,.0,-.05),5,4,'head',dens=.7)
# the eyeshade
t=np.linspace(-1.12,1.12,41); q=np.linspace(0,1,9)[:,None]; o=np.stack([1.02*np.sin(t),.42+1.00*np.cos(t),.84-.10*np.abs(np.sin(t))**2],-1); d=np.stack([.95*np.sin(t),np.cos(t),-.16+0*t],-1); W_=.74*np.cos(t*1.28)**.7+.03; b.sheet('visor',o[None]+d[None]*(q*W_[None])[...,None]+A(0,0,-.05)*(q**2)[...,None],.018,'visor',1.2,np.stack(np.broadcast_arrays(np.linspace(0,1,41)[None],q),-1)); b.tube('cord',o+d*W_[:,None]+A(0,0,-.05),.024,6,'visor',1.); g=np.linspace(0,2*pi,81); Q=np.stack([np.sin(g),np.cos(g)],-1); Pp=on(np.stack([0*g,.35+0*g,.80-.10*np.sin(g)**2],-1),np.stack([np.sin(g),np.cos(g),0*g],-1),H_); T3=np.stack([Pp*A(1.015,1.0,1)+A(0,0,h) for h in(-.07,-.035,0,.035,.07)]); b.sheet('strap',T3,.03,'head',1.1,np.stack(np.broadcast_arrays(np.linspace(0,1,81)[None],np.linspace(0,1,5)[:,None]),-1))
# a tongue, that marks the place
K=[(0,.15,-.42),(0,.55,-.38),(0,1.0,-.30),(0,1.46,-.205),(0,1.84,-.30),(0,2.14,-.56)]; b.chain('tong',K,'head'); Q=path(K,40); w_=np.interp(np.linspace(0,1,40),[0,.2,1],[.20,.16,.15]); x=np.linspace(-1,1,7); G=Q[:,None]+np.stack([x[None]*w_[:,None],np.where(np.arange(40)[:,None]>36,(-(1-np.abs(x[None]))*.28*(np.arange(40)[:,None]-36)/3),0.),.02*np.sin(x[None]*2+np.arange(40)[:,None]*.3)],-1); b.sheet('ribbon',G,.014,b.along('tong'),1.2,np.stack(np.broadcast_arrays((x[None]+1)/2,np.linspace(0,1,40)[:,None]),-1))
# ================================================================ in pairs
n0=len(b.parts); b.sculpt('jaw',lambda x,y,z:jaw(x,y,z)+.012*noise(x,y,z,4.,3),(-.06,-.1,-1.25),(1.3,1.9,.1),.030,9000,False,w='jaw_R',dens=1.6)
th=np.linspace(.09,1.15,7); P=lip(th)
for i,(t,p) in enumerate(zip(th,P)): n=A(math.sin(t),math.cos(t),0); slug(p-n*.22+A(0,0,-.09),A(0,.05,1),.20+.06*math.sin(i*2.1+1),.112,n,'jaw_R',TXT[(i*5+2)%len(TXT)])
for i in range(NS): # the pages
    y=Y0-SG*(i+.5); r=float(RB(y)); e=(ss(-1,2.5,i)*(1-.62*ss(15,23,i))); c=A(r*.94,y,-.04); b.bone(f'fr{i}_R',tuple(c),tuple(c+A(1.1*e,0,.1)),f'sp_{i:02d}')
for i in range(NS):
    y=Y0-SG*(i+.5); r=float(RB(y)); e=(ss(-1,2.5,i)*(1-.62*ss(15,23,i))); c=A(r*.94,y,-.04)
    for j in range(6):
        ph=(j-2.5)*.23; u=np.linspace(0,1,7)[:,None]; v=np.linspace(-.5,.5,5)[None]; L_=(1.42-.10*abs(j-2.5)+rr.uniform(-.05,.05))*e; hh=(1.02+rr.uniform(-.05,.05))*(.45+.55*e); a=ph*(.25+.95*u); cu=L_*u; x=c[0]+cu*np.cos(a)*1.0-.06*np.abs(v)*0; yy=c[1]+(j-2.5)*.055-cu*np.sin(a)-.10*u*u+.05*np.sin(v*4+j)*u; z=c[2]+v*hh*(.55+.45*u)+.18*u*u+.05*np.sin(u*5+j); G=np.stack(np.broadcast_arrays(x,yy,z),-1); wf=np.clip(.5+(yy.mean()-y)/SG*-1,0,1); k2=min(max(i+(1 if yy.mean()<y else -1),0),NS-1); m=min(.5,abs(yy.mean()-y)/SG)
        b.sheet('page',G,.010,(lambda v_,i=i,k2=k2,m=m:({f'fr{i}_R':np.full(len(v_),1.)} if k2==i else {f'fr{i}_R':np.full(len(v_),1-m),f'fr{k2}_R':np.full(len(v_),m)})),.30,np.stack(np.broadcast_arrays(u+(i*6+j),v+.5),-1))
for i in range(5,21,2): y=Y0-SG*(i+.5); r=float(RB(y)); Q=path([A(.42*r,y,-.80*r),A(.52*r,y,-1.02*r),A(.56*r,y,-1.20*r)],9); b.tube('pad',Q,np.array([.20,.21,.20,.18,.165,.17,.20,.21,.12])*r,14,f'sp_{i:02d}',.8)
# arms, small ones: black sateen over the cuffs
for k,(K,s_,cur) in enumerate(((((.70,-.50,-.62),(1.22,.10,-1.18),(.92,.92,-1.22)),.62,(.75,.95,.8)),(((.74,-1.35,-.62),(1.26,-1.10,-1.22),(.62,-.72,-1.50)),.50,(.35,.45,.4)),(((.74,-2.2,-.64),(1.24,-2.05,-1.24),(.58,-1.75,-1.54)),.48,(.35,.45,.4)))):
    b.chain(f'arm{k}_R',K,('root','sp_00','sp_01')[k]); w=b.along(f'arm{k}_R'); Q=path(K,40); t=np.linspace(0,1,40); s2=s_/.62; b.tube('sleeve',Q[:-3],(np.interp(t,[0,.12,.5,.85,1],[.15,.17,.15,.17,.13])*(1+.07*np.sin(t*70)))[:-3]*s2,14,w,1.); q=Q[15]; Tn,U,Wd=frames(Q); g=np.linspace(0,2*pi,25); [b.tube('gold',Q[j]+(U[j]*np.cos(g)[:,None]+Wd[j]*np.sin(g)[:,None])*.172*s2,.018,6,w,.8) for j in(13,)]; b.tube('cuff',Q[-6:],np.array([.13,.145,.15,.15,.145,.14])*s2,14,w,1.)
    d=unit(A(*K[2])-A(*K[1])); RH=turn_to(tuple(d+(A(-.25,.25,.05) if k==0 else A(0,0,0))),(-.8,-.1,.3) if k==0 else (-.3,.2,.95)); hand(b,f'hand{k}_R',RH,A(*K[2])+d*.02,s_,f'arm{k}_R_01',cur,part='hand',tris=4200,h=.0085,fat=1.0,knob=1.1,wrist=.14,dens=1.1); GR=(A(*K[2])+d*.02+RH@A(.02,-.13,-.52)*s_,RH) if k==0 else GR
# a quill behind each ear
K=[A(.86,-.05,.72),A(1.12,-.35,1.25),A(1.30,-.95,1.85),A(1.36,-1.75,2.25)]; b.chain('quil_R',[tuple(k) for k in K],'head'); w=b.along('quil_R'); Q=path(K,60); b.tube('quill',Q,np.interp(np.linspace(0,1,60),[0,.2,1],[.034,.030,.008]),7,w,1.); b.spike('gold',Q[0],Q[0]-unit(Q[2]-Q[0])*.34+A(0,.10,0),.040,(0,0,0),7,5,'quil_R_00',dens=1.); Tn=unit(np.gradient(Q,axis=0)); sd=unit(np.cross(Tn,A(.3,.2,.9)))
for sg in(-1,1): j=np.arange(14,60); t=(j-14)/45; W2=(.30*np.sin(np.pi*np.minimum(1,t*.92+.10))**.6)*(1-.25*(sg>0)); jag=1-.22*((np.sin(j*1.9)>.72)|(np.sin(j*.83+sg)>.90)); q=np.linspace(0,1,6)[None]; G=Q[j][:,None]+(sd[j]*sg)[:,None]*(q*(W2*jag)[:,None])[...,None]+Tn[j][:,None]*(q**1.4*.16)[...,None]; b.sheet('feather',G,.008,w,.9,np.stack(np.broadcast_arrays(q,t[:,None]*46),-1))
mirror_bones(b); b.mirror(n0)
SL+= [(o*A(-1,1,1),d*A(-1,1,1),f*A(-1,1,1),s_*A(-1,1,1)*-1,L_,w_,ch) for (o,d,f,s_,L_,w_,ch) in SL if o[2]<-.0 and d[2]>0]
# the red pencil; and in the other hand what it is correcting
hp=GR[0]; pd=unit(GR[1]@A(1,-.25,-.35)); pd=pd if pd[1]>0 else -pd; b.tube('pencil',path([hp-pd*.95,hp,hp+pd*.62],14),.048,6,'arm0_R_01',1.2,flat=None); b.spike('point',hp+pd*.62,hp+pd*.86,.050,(0,0,0),8,5,'arm0_R_01',dens=1.4,power=1.)
hp=GR[0]*A(-1,1,1); u=np.linspace(0,1,9)[:,None]; v=np.linspace(-1,1,7)[None]; G=np.stack(np.broadcast_arrays(hp[0]-.22+(v*.42),hp[1]+.02+.10*np.sin(u*3),hp[2]+1.22-1.34*u+.0*v),-1)+np.stack(np.broadcast_arrays(0*u,.12*v*v+.35*u*u,0*u),-1); b.sheet('galley',G,.010,'arm0_L_01',1.4,np.stack(np.broadcast_arrays((v+1)/2,u),-1))
# the tail: ribbons, silk, one red one gold
for k in range(2):
    K=[A((k-.5)*.16,YE+.1,-.05),A((k-.5)*.5,YE-1.0,-.10),A((k-.5)*.8,YE-2.1,-.05),A((k-.5)*.9,YE-3.3,.05),A((k-.5)*1.2,YE-4.5,.0),A((k-.5)*1.3,YE-5.6,-.1)]; b.chain(f'rib{k}',[tuple(q) for q in K],f'sp_{NS-1:02d}'); Q=path(K,60); x=np.linspace(-1,1,5); e=np.clip((np.arange(60)-55)/4,0,1)[:,None]; G=Q[:,None]+np.stack([x[None]*.17+0*e,(1-np.abs(x[None]))*.34*e,.05*np.sin(np.arange(60)[:,None]*.33+x[None])],-1); b.sheet('ribbon' if k==0 else 'gilt',G,.012,b.along(f'rib{k}'),.7,np.stack(np.broadcast_arrays((x[None]+1)/2,np.linspace(0,1,60)[:,None]),-1))
b.ball('gold',A(0,YE-.02,-.05),.30,20,12,f'sp_{NS-1:02d}',.9,ax=A(0,-1,0),sq=(1,1,.7))
# ================================================================ what it has read
BOOK="There was a house and everybody in it had gone to bed. That is how it begins. It is a good beginning and I had it on a Tuesday. In the second chapter somebody comes down again for a glass of water and does not put on the light, because one knows one's own stairs. There are thirteen. That night there were fourteen. I have looked for the page that explains it. I have been through the whole of this shelf and the one below and there is not such a page or I have already had it. The aunt says it is the wind. The aunt is on page forty and after that she is not in the book, and nobody remarks on it, and there is a place laid for her until the end. What is under the stairs is described twice. The first time it is brooms. I should like to draw the reader's attention to the word 'patient'. Then there is some weather. Then he finds the letter, which is in his own hand, and it says do not read any further. He reads further. They always do. For 'door' read 'mouth' throughout. For 'home' read 'here'. The last page is blank on both sides and I must say it was the best of all of them, it was like cream. "
def page_img(lines,chars,seed,gap=.0):
    r=random.Random(seed); t=(BOOK*30); im=Image.new('L',(chars*18,lines*34),0); d=ImageDraw.Draw(im); ft=ImageFont.load_default(31); k=r.randrange(400)
    for i in range(lines):
        x=6
        while x<chars*18-20:
            j=t.index(' ',k); wd=t[k:j]; k=j+1; 
            if r.random()<gap: wd=''.join(c if r.random()<.55 else ' ' for c in wd)
            d.text((x,i*34-3),wd,255,font=ft,stroke_width=0); x+=d.textlength(wd,font=ft)+9
            if k>len(BOOK)*28: k=0
    return np.asarray(im,F)/255
import random
SK=page_img(26,238,3,.12); GA=page_img(17,34,5,.0)
def smp(a,u,v): h,w=a.shape; return ndi.map_coordinates(a,[np.clip(v,0,1)*(h-1),np.clip(u,0,1)*(w-1)],order=1)
TT={2:'VOL. I',4:'THE END',7:'A HISTORY OF DUST',9:'WHO IS IT',11:'VOL. IX',13:'LETTERS',15:'APPENDIX',17:'THE STAIRS',19:'NOTES',21:'INDEX'}
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.8,3); med=fbm(P,2.6,5); fine=fbm(P,14.,7,4); n=len(P); em=np.zeros(n,F); tr=np.zeros(n,F); up=T.n[:,2]; ro=np.full(n,.6,F); h=np.zeros(n,F); x,y,z=P[:,0],P[:,1],P[:,2]
    base=mix(np.broadcast_to(hx('d8bf94'),(n,3)).astype(F),hx('f6e8c8'),np.clip(.5+.9*med+.3*fine,0,1)); base=lay(base,'a8743a',ss(.1,.6,big+.4*med)*.30); c=base.copy(); wr=ridged(P*A(1,2.2,1).astype(F),5.,9,3); c=lay(c,'8a6038',ss(.10,.02,wr)*.35); h=.010*ss(.0,.12,wr)+.004*fine; ro=.42+.15*med
    q=T.is_('skin'); th=np.arctan2(x,z); sg=(Y0-y)/SG; f=sg%1; k=np.floor(sg); W=med*.010+fbm(P,1.1,31)*.018; u=(Y0-y)/(NS*SG)+W*.05; v=(np.abs(th)-1.10)/(pi-1.10); v=np.where(x>0,v*.5,.5+v*.5)+W*.8; u2=np.where(x>0,1-u,u); tx=smp(SK,u2,np.where(x>0,v,v)); body=q&(np.abs(th)>1.10); k_=lay(c,'1c1410',np.clip(tx*1.35,0,1)*.90*ss(1.10,1.16,np.abs(th))*ss(-.3,.4,sg)); k_=lay(k_,'c88a48',ss(.13,.0,np.minimum(f,1-f))*.45); gut=ss(2.6,3.05,np.abs(th))*ss(.1,.5,fbm(P*A(1,.6,1).astype(F),1.3,33)+.25); k_=lay(k_,'4a2a18',gut*.55)
    # the back of it, bound: calf, gold lines, titles
    lm=ss(1.06,1.00,np.abs(th)+.02*med); lc=mix(np.broadcast_to(hx('4a1c14'),(n,3)).astype(F),hx('8a3a24'),np.clip(.45+.8*med+.4*fine,0,1)); lc=lay(lc,'1c0c08',ss(.12,.02,ridged(P,3.2,35,3))*.6); lc=lay(lc,'c89a70',ss(.25,.6,fbm(P,3.8,37))*.35); gd=np.zeros(n,F)
    for a_ in(.13,.17,.83,.87): gd=np.maximum(gd,ss(.014,.006,np.abs(f-a_)))
    gd=np.maximum(gd*ss(.98,.94,np.abs(th)),ss(.018,.008,np.abs(np.abs(th)-.95))); fl=ss(.05,.035,np.abs(np.hypot((f-.5)*SG,x)-.17))+ss(.06,.04,np.hypot((f-.5)*SG,x)); hast=np.isin(k,list(TT)); gd=np.where(hast,gd,np.maximum(gd,fl)); lb=hast*ss(.80,.77,np.abs(th))*ss(.20,.23,f)*ss(.80,.77,f); lc=lay(lc,'0e0c10',lb*.85)
    for kk,tt in TT.items(): m=q&(k==kk); ww=min(.66,.085*len(tt)); a0=words(th[m],f[m],tt,-ww,.36,ww,.66,2); gd[m]=np.maximum(gd[m],a0)
    gd=np.clip(gd,0,1)*(.55+.45*ss(-.3,.2,fine+.4*med)); lc=lay(lc,'e8b850',gd); k_=mix(k_,lc,lm); c[q]=k_[q]; h=np.where(q,h*(1-lm)-.006*tx*(1-lm)+lm*(.005*fine-.010*gd),h); ro=np.where(q,mix(ro[:,None],(.45-.18*gd)[:,None],lm)[:,0],ro); tr=np.where(q,.55*(1-lm),tr); em=np.where(q,.10*ss(.12,.0,np.minimum(f,1-f))*(1-lm)*ss(.4,1.2,-up+.6),em)
    q=T.is_('band'); k=mix(np.broadcast_to(hx('5a2418'),c.shape),hx('a04a2c'),np.clip(.5+med+.4*fine,0,1)); hat=(np.sin(np.arctan2(x,z)*70+y*30)>.45)*1.; k=lay(k,'f0c060',hat*.7); c[q]=k[q]; ro=np.where(q,.35,ro); h=np.where(q,.004*fine,h)
    q=T.is_('face')|T.is_('jaw')|T.is_('lid')|T.is_('lipp'); k=base.copy(); k=lay(k,'7a5030',ss(.12,.02,ridged(P*A(1.2,1,2).astype(F),3.0,39,3))*.55); fl_=ss(.60,.20,np.linalg.norm(np.stack([np.abs(x)-.62,y-1.2,z+.02],-1),axis=1)); k=lay(k,'c8604a',fl_*.45); u3=(np.arctan2(x,y-.35)+1.9)/3.8; v3=(1.0-z)/2.; ft=smp(SK[:34*13,:18*120],u3,v3+W*1.2)*T.is_('face')*ss(1.05,.75,y)*ss(.62,.45,z); k=lay(k,'2a1c14',ft*.55); inm=ss(.045,-.02,C_(x,y,z))*(T.is_('face')|T.is_('jaw')); mc=mix(np.broadcast_to(hx('5a0c10'),c.shape),hx('c8303a'),np.clip(.5+med+.5*fine,0,1)); mc=lay(mc,'180406',ss(.7,-.1,y)); mc=lay(mc,'2a0608',(np.sin(np.hypot(x,z+.3)*46)>.2)*.45); k=mix(k,mc,inm); so=ss(.36,.27,np.linalg.norm(np.stack([np.abs(x)-.485,(y-1.34)*.7,z-.42],-1),axis=1)); k=lay(k,'6a3a2c',so*.6); c[q]=k[q]; h=np.where(q,.012*ss(.0,.10,ridged(P*A(1.2,1,2).astype(F),3.0,39,3))+.004*fine-.02*inm*(np.sin(np.hypot(x,z+.3)*46)>.2),h); ro=np.where(q,mix((.45+.1*med)[:,None],np.full((n,1),.12,F),inm)[:,0],ro); tr=np.where(q,.5,tr); em=np.where(q,.16*inm*ss(.6,.0,y),em); q=T.is_('lipp'); c[q]=mix(np.broadcast_to(hx('7a2c2c'),c.shape),hx('c8706a'),np.clip(.5+med,0,1))[q]; ro=np.where(q,.25,ro)
    q=T.is_('eye'); a_=t*2*pi; r_=s; ir=mix(np.broadcast_to(hx('5a4a2a'),c.shape),hx('d8b45a'),np.clip(.5+.9*np.sin(a_*23+med*6)*.5+.5*(r_-.2)*4,0,1)); k=np.broadcast_to(hx('f0e8d4'),c.shape).copy(); k=lay(k,'c85a4a',ss(.08,.02,ridged(P,9.,41,3))*ss(.33,.55,r_)*.6); k=mix(k,ir,ss(.325,.31,r_)); k=lay(k,'2a1c0c',ss(.03,.0,np.abs(r_-.318))*.9); k=lay(k,'040303',ss(.135,.12,r_)); c[q]=k[q]; ro=np.where(q,.05,ro); h=np.where(q,0,h); tr=np.where(q,0,tr); em=np.where(q,.05*ss(.33,.2,r_)*ss(.12,.2,r_),em)
    q=T.is_('page'); fr=s%1; ln=(np.sin(t*2*pi*15)>-.1)*ss(.10,.13,fr)*ss(.94,.91,fr)*ss(.07,.10,t)*ss(.93,.90,t)*(fbm(np.stack([fr*9,t*40,np.floor(s)*3.],-1).astype(F),2.,43)>-.22); k=mix(np.broadcast_to(hx('ead9b4'),c.shape),hx('fff6de'),np.clip(.5+.8*med,0,1)); k=lay(k,'a87a44',ss(.45,.0,fr)*.40); k=lay(k,'3a2c22',ln*.62); k=lay(k,'b8822e',ss(.965,.985,fr)*.9+ss(.03,.015,np.minimum(t,1-t))*.9); k=lay(k,'7a4a24',ss(.36,.5,fbm(P,3.,45))*.5); c[q]=k[q]; ro=np.where(q,.72,ro); h=np.where(q,0,h); tr=np.where(q,.85,tr); em=np.where(q,.12*ss(.45,.0,fr),em)
    q=T.is_('galley'); a0=smp(GA,.0+(s-.10)/.80,(t-.07)/.86)*ss(.09,.11,s)*ss(.91,.89,s)*ss(.06,.08,t)*ss(.94,.92,t); fc=np.where(T.n[:,1]<.0,1.,.28); k=np.broadcast_to(hx('f4ecd8'),c.shape).copy(); k=lay(k,'1a1614',np.clip(a0*1.3,0,1)*.9*fc); rd=np.zeros(n,F)
    for x0,y0,x1 in((.2,.22,.5),(.55,.47,.86),(.12,.71,.4)): rd=np.maximum(rd,ss(.007,.003,np.abs(t-y0-.006*np.sin(s*60)))*(s>x0)*(s<x1)); rd=np.maximum(rd,ss(.010,.005,np.abs(np.hypot((s-x1-.02)*1.0,(t-y0+.03)*1.5)-.035)))
    k=lay(k,'c81820',rd*np.minimum(1,fc+.25)); c[q]=k[q]; h=np.where(q,0,h); ro=np.where(q,.7,ro); tr=np.where(q,.5,tr)
    q=T.is_('slug'); k=mix(np.broadcast_to(hx('5a5c60'),c.shape),hx('a8acb0'),np.clip(.5+med+.3*fine,0,1)); k=lay(k,'16120f',ss(.22,.27,t)*ss(.33,.28,t)*.8); k=lay(k,'2a0c0c',ss(.35,.0,t)*.5); lt=np.zeros(n,F)
    for (o,d,f_,s_,L_,w_,ch) in SL: rel=P-o.astype(F); a=rel@d; m=q&(a>-.1)&(a<L_+.03)&(np.abs(rel@s_)<w_*.62)&(np.abs(rel@f_)<w_*.8); u_=(rel[m]@s_)/w_; v_=(a[m]/L_); fr_=(T.n[m]@f_)>.5; vv=np.where(d[2]<0,v_,1-v_); lt[m]=words(-u_ if d[2]>0 else u_,vv,ch,-.36,(.42 if d[2]<0 else .10),.36,(.92 if d[2]<0 else .60),4)*fr_
    k=lay(k,'0c0a0a',lt*.95); c[q]=k[q]; h=np.where(q,-.012*lt,h); ro=np.where(q,.28+.2*lt,ro); tr=np.where(q,0,tr)
    q=T.is_('gold'); c[q]=lay(mix(np.broadcast_to(hx('8a6424'),c.shape),hx('f0c868'),np.clip(.55+.8*med,0,1)),'2a1c0c',ss(.1,.6,fbm(P,3.,47))*.4)[q]; ro=np.where(q,.24,ro); h=np.where(q,0,h); tr=np.where(q,0,tr)
    q=T.is_('visor'); c[q]=mix(np.broadcast_to(hx('0c5a34'),c.shape),hx('3cb86a'),np.clip(.4+.5*med+.5*t,0,1))[q]; ro=np.where(q,.10,ro); tr=np.where(q,.95,tr); em=np.where(q,.10,em); h=np.where(q,0,h); q=T.is_('cord')|T.is_('strap'); k,kh,kr=clothpaint(T,'14100e','3a322c',4.,49)[:3]; c[q]=k[q]; ro=np.where(q,.85,ro); tr=np.where(q,0,tr); h=np.where(q,kh*.5,h)
    q=T.is_('ribbon')|T.is_('gilt'); ba=np.where(T.is_('gilt')[:,None],hx('b8842a'),hx('b01822')).astype(F); k=ba*(.75+.45*np.clip(.5+.5*np.sin(t*300)+med,0,1))[:,None]; k=lay(k,'f0d090',ss(.05,.03,np.minimum(s,1-s))*.6); c[q]=k[q]; ro=np.where(q,.35,ro); tr=np.where(q,.6,tr); em=np.where(q,.08,em); h=np.where(q,0,h)
    q=T.is_('sleeve'); k,kh,kr=clothpaint(T,'16141a','383440',4.,51)[:3]; c[q]=k[q]; h=np.where(q,kh,h); ro=np.where(q,.38,ro); tr=np.where(q,0,tr); q=T.is_('cuff'); k,kh,kr=clothpaint(T,'f0ead8','c8b898',4.,53)[:3]; k=lay(k,'1a2440',ss(.15,.35,fbm(P,4.,55))*.7); c[q]=k[q]; h=np.where(q,kh,h)
    q=T.is_('hand')|T.is_('nail'); k=lay(base,'2a2030',ss(.62,.95,s)*T.is_('hand')*.65); c[q]=k[q]; q=T.is_('pencil'); k=np.broadcast_to(hx('b01c1c'),c.shape).copy(); k=lay(k,'e8b850',(np.abs(s-.08)<.03)*.9); c[q]=k[q]; ro=np.where(q,.25,ro); tr=np.where(q,0,tr); q=T.is_('point'); c[q]=mix(np.broadcast_to(hx('d8a868'),c.shape),hx('c01018'),ss(.55,.62,s))[q]; tr=np.where(q,0,tr)
    q=T.is_('quill'); c[q]=mix(np.broadcast_to(hx('e8dcc0'),c.shape),hx('fff8e8'),s)[q]; q=T.is_('feather'); bb=.5+.5*np.sin(t*2*pi*2.2+s*9); k=mix(np.broadcast_to(hx('c8beb0'),c.shape),hx('fffaf0'),np.clip(bb+.4*med,0,1)); k=lay(k,'4a5a7a',ss(.6,1.,s)*ss(.2,.5,fbm(P,2.,57)+.3)*.6); c[q]=k[q]; ro=np.where(q,.7,ro); tr=np.where(q,.8,tr); h=np.where(q,0,h); q=T.is_('brow'); c[q]=mix(np.broadcast_to(hx('8a7a68'),c.shape),hx('f4eee0'),s)[q]
    return c,h,ro,em,tr
run(b,paint,[((3.0,6.2,1.0),(0,.5,-.1),44),((-1.6,4.4,-.3),(0,.9,-.0),44),((-7.5,-4.0,-.5),(0,-6.5,-.1),46),((-13,4,9),(0,-10.5,0),46)],ao=1.0,bump=.7)
