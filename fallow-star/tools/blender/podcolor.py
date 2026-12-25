"""third part of pod.py: the enamel and its wear, drawn from the photographs"""
# ---- paint
S=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1)); mix=lambda A_,B_,t:A_+(np.asarray(B_,F32)-A_)*np.asarray(t,F32)[:,None]; C3=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],F32)
def fb(f,s,o=4): return sum(nz(x,y,z,f*2.03**i,s+i)*.5**i for i in range(o))/1.6
from concurrent.futures import ThreadPoolExecutor
[nz(x[:4],y[:4],z[:4],1.,s_) for s_ in range(1,46)]
with ThreadPoolExecutor(4) as T_: n1,n2,n3,n4,n5=[j_.result() for j_ in[T_.submit(fb,*q_) for q_ in((1.6,1),(4.5,11),(14,21),(48,31),(150,41,3))]]
up=nrm[:,2]; side=np.abs(up)<.5; along=np.where(np.abs(nrm[:,0])>.6,y,x); W=kd=='w'; Pl=kd=='p'; Ch=kd=='c'; Rl=kd=='r'
A=np.zeros((len(x),3),F32); h=np.zeros(len(x),F32); ro=np.full(len(x),.5,F32); me_=np.zeros(len(x),F32)
A[W]=C3('d3d7de'); A[Pl]=C3('2f3742'); A[Ch]=C3('12253c'); A[Ch&(np.abs(Y_)<1.03)]=C3('080b10'); A[Rl]=C3('e0dace')
wh=W|Rl; k=np.where(W,1,.35); flat=np.abs(up)>.75; wall=wh&~flat
# the walls have yellowed and carry the ghost of every hand; the top is cleaner and colder
A=np.where((W&~flat)[:,None],mix(A,C3('c0beb9'),.72+.28*n1),A); A=np.where((W&flat)[:,None],mix(A,C3('c8cacf'),S(-.05,.6,n1+.4*n2)*.5),A); A=np.where(wh[:,None],A*(1+.022*n2+.018*n3+.012*n4)[:,None],A)
run=nz(along*52,z*2.0,x*0,1.,61)*.55+nz(along*150,z*5,x*0,1.,63)*.45; low=side&(Z_<.36)
dirt=S(.80,.30,ao+.12*n3)*.55; dirt=np.maximum(dirt,side*S(.10,.80,run+.45*n2)*.20); dirt=np.maximum(dirt,low*S(.05,.75,n2+.45*n3+.3*n4)*.50); dirt=np.maximum(dirt,flat*S(.10,.70,n2*.8+.5*n3+.3*nz(x*2,y*14,z,1.,67))*.20)
A=np.where(wh[:,None],mix(A,C3('8f8878'),dirt*k),A); A=np.where(wh[:,None],mix(A,C3('a88f7c'),(low|side)*S(.35,.9,n2-.35*n1+.3*n3)*.26*k),A) # pinkish brown clouds
top=(up>.9)&(Z_>1.1); A=np.where((top&W)[:,None],mix(A,C3('b49f80'),S(.30,.85,nz(x*2.2+1.5*n1,y*17+x*4,z,1.,69)+.35*n3)*S(-.2,.5,n1+n2)*.44),A) # tea-coloured drag marks across the lid
fine=S(.45,.85,nz(along*230,z*22,x*0,1.,65)+.3*n4)*side*S(-.2,.6,n2+.2)*.22; A=np.where(wh[:,None],mix(A,C3('8f8a7e'),fine*k),A)
# hairline scratches, nearly level, black where they reach the board; short upright cracks
def lines(fa,fb_,s,thr,wp=0): q=nz(along*fa+7*n1+wp*2*n3,z*fb_+along*2*(~side)+wp*n4,np.where(side,along*0,y*fb_),1.,s); return S(thr,thr+.08,q)
gate=S(.10,.50,nz(x*7,y*7,z*7,1.,71)+.4*nz(x,y,z,19,72)); sx=lines(10,290,81,.87)*gate; sx=np.maximum(sx,lines(26,330,83,.88)*S(.25,.55,nz(x,y,z,11,73))); sd=np.where(side,lines(330,14,85,.94)*S(.45,.70,nz(x,y,z,9,74)),0); sx=np.maximum(sx,sd)*k
A=np.where(wh[:,None],mix(A,C3('302b26'),sx*.85),A); h-=np.where(wh,sx*.00025,0)
# never one colour for long: blotches a hand wide, smears along the boards, fainter scuffs of every length, pepper
g1=S(-.35,.75,.55*n3+.80*n4+.35*n5+.25*n2); A=np.where(wh[:,None],A*(1-.12*np.where(flat,.42,1)*k*g1)[:,None],A)
smear=S(.20,.85,nz(along*13+1.5*n3,z*150,np.where(side,0,y*60),1.,121)*.75+.55*n4)*S(-.20,.55,n2+.4*n1); A=np.where(W[:,None],mix(A,C3('877f71'),smear*np.where(flat,.10,.26)),A)
soft=np.maximum(lines(15,230,122,.77,3.),lines(44,310,123,.82,4.))*S(-.05,.45,nz(x*5,y*5,z*5,1.,124)+.45*n3); A=np.where(wh[:,None],mix(A,C3('5f584e'),soft*np.where(flat,.34,.62)*k),A)
drag=np.where(flat,S(.80,.90,nz((x*.93+y*.37)*5+2*n1,(y*.93-x*.37)*130+n2,z,1.,125))*S(.0,.5,nz(x*3,y*3,z,1.,126)+.4*n3),0); A=np.where(W[:,None],mix(A,C3('8b8478'),drag*.42),A)
pep=S(.74,.90,nz(x*210+n5,y*210+n4,z*210,1.,127))*S(-.05,.5,n2+.5*n3); A=np.where(W[:,None],mix(A,C3('4c463d'),pep*np.where(flat,.30,.55)),A)
rub=S(.52,.9,nz(x*3,y*9,z*9,1.,91)+.5*n4)*S(.3,.8,n2+.3); A=np.where(W[:,None],mix(A,C3('eaecf0'),rub*.35),A); A=np.where((W&low)[:,None],A*(.90+.05*n2)[:,None],A)
# worn corners: a broken hairline, wider in a few places, and black nicks beside it
warp0=.5*n4+.4*n5; hair=S(.0024,.0010,ed+.0013*n5+.0010*n4)*S(.12,.55,n3+.5*n2+.15*n5); wide=S(.0060,.0036,ed+.0030*n4+.0022*n5)*S(.64,.84,n3+.55*n2+.15*n4); nick=S(.82,.88,nz(x*110+warp0,y*170+warp0,z*190+warp0,1.,93)*.85+.45*n3)*S(.030,.010,ed)*S(.0,.4,n2+.3*n1); chip=np.maximum(np.maximum(hair*.85,wide),nick)*np.where(W,1,0)+np.where(Rl,S(.0022,.0006,ed+.001*n4)*S(.2,.6,n3)*.6,0)
warp=.5*n4+.4*n5; spot=S(.90,.97,nz(x*46+warp,y*78+warp,z*95+warp,1.,95)*.86+.30*nz(x,y,z,7,96))*np.where(W,1,0); chip=np.clip(np.maximum(chip,spot),0,1)
halo=S(.016,.0,ed+.008*n3)*W*S(-.3,.4,n2); A=mix(A,C3('a39a88'),halo*.28); under=mix(np.broadcast_to(C3('2a2621'),A.shape).copy(),C3('5f5140'),S(.1,.6,n4)*.6); A=A+(under-A)*chip[:,None]; h-=chip*.0005
# joints between the boards, and what holds them
def seam(d_,wd=.0028): return S(wd,wd*.35,np.abs(d_))
long_=(np.abs(nrm[:,1])>.9)&W; lowr=long_&(Z_<.36); j=lowr*np.maximum(np.maximum(seam((X_-1.378)*K+.0012*n4),seam((X_+.098)*K+.001*n4)),np.maximum(seam((X_+.465)*K+.001*n4)*(Z_>.07),seam((Z_-.075)*K)*(X_<-.465)*(X_>-.60)*.6)); cutf=(np.abs(nrm[:,0])>.5)&(np.abs(nrm[:,1])>.5)&W; endf=(np.abs(nrm[:,0])>.9)&W
j=np.maximum(j,(cutf|endf)*(Z_<.36)*seam((Z_-.115)*K+.0015*n3)*S(-.15,.25,nz(along*5,z*0,x*0,1.,97))*.85); j=np.maximum(j,(long_&(Z_>.79)&(Z_<ZS)&(X_<1.6))*seam((X_-.36)*K)*.55); top=(up>.95)&(Z_>1.1)&(part=='LID'); j=np.maximum(j,top*seam((Y_-.02)*K+.002*n3+.004*n1,.0012)*S(-.1,.4,nz(x*2,y*0,z*0,1.,98))*.5)
j=np.maximum(j,(np.abs(up)<.95)*0); A=mix(A,C3('211e1a'),j*.92); h-=j*.0014
nail=np.zeros(len(x),F32)
for ax,ay,az in((-2.167,.36,.55),(-2.167,-.33,.98),(-2.167,.42,.86),(2.332,.38,.97),(2.332,-.39,.97),(2.332,.31,.86),(2.332,-.30,.33),(2.332,.45,.30),(-1.72,.95,.24),(1.70,1,.86),(1.70,1,.93),(1.74,1,.83),(1.86,.97,1.0)): nail=np.maximum(nail,S(.0058,.0042,np.sqrt((x-ax*K)**2+(y-ay*K)**2+(z-(az+Z0)*K)**2)))
A=mix(A,C3('2a2620'),nail*W); h-=nail*W*.001
# inner edge of the rim: bare, rusting iron with a row of rivets
in_=np.full(len(x),9.,F32)
for i in range(8): a_,b_=np.array(P8[i]),np.array(P8[(i+1)%8]); t_=(b_-a_)/np.linalg.norm(b_-a_); in_=np.minimum(in_,(X_-a_[0])*-t_[1]+(Y_-a_[1])*t_[0])
rim=W&(up>.9)&(np.abs(Z_-ZS)<.006)&(part=='HULL'); ru=rim*S(.050,.056,in_+.004*n4); A=mix(A,mix(np.broadcast_to(C3('7a4423'),A.shape).copy(),C3('3b2415'),S(-.2,.5,n3+.4*n4)),ru); A=mix(A,C3('a9642c'),ru*S(.3,.7,n4+.3*n2)*.7); riv=ru*S(.0035,.0026,np.hypot(np.abs((X_*K*1000)%72-36)/1000,(in_-.072)*K)); A=mix(A,C3('b8b2a4'),riv); h+=riv*.0008
# blue-grey plates: scuffed, dusted brown, bright at the edges
sc_=S(.55,.95,nz(x*4,y*60+x*9,z*60,1.,101)*.7+.5*n4)*S(-.1,.6,n2); A=np.where((Pl&~flat)[:,None],C3('1f1e1f')*(1+.25*n3+.2*n4)[:,None],A); A=np.where((Pl&flat)[:,None],mix(A,C3('566270'),S(-.5,.6,n2+.5*n3)*.8),A); A=np.where(Pl[:,None],mix(A,C3('6d7783'),sc_*.5),A); A=np.where(Pl[:,None],mix(A,C3('4f4438'),S(.0,.7,n2+.4*n3)*.40),A); A=np.where(Pl[:,None],mix(A,C3('8d9296'),S(.0026,.0006,ed+.0016*n4)*S(-.2,.4,n3+.1)*.42),A); A=np.where(Pl[:,None],mix(A,C3('b9bcba'),S(.88,.95,nz(x*75,y*75,z*75,1.,105)*.8+.35*n3)*.7),A)
A=np.where(Ch[:,None],mix(A,C3('3f5164'),S(.5,.9,nz(x*5,y*40,z*80,1.,107)*.8+.4*n4)*.26),A); A=np.where(Ch[:,None],mix(A,C3('3b342b'),S(.2,.9,n2+.3*n3)*.14),A)
# quilted band: diamonds of a soft, tired cloth; the seams between its lengths; dust and rubbed places
Qt=kd=='q'
if Qt.any():
    xy=np.c_[X_,Y_][Qt]; Pq=np.array(inset(P8,.03)); s_=np.zeros(len(xy)); bd=np.full(len(xy),9.); acc=0.
    for i in range(8): a_,b_=Pq[i],Pq[(i+1)%8]; L_=np.linalg.norm(b_-a_); t_=(b_-a_)/L_; r_=xy-a_; al=np.clip(r_@t_,0,L_); d_=np.linalg.norm(r_-al[:,None]*t_,axis=1); c_=d_<bd; s_[c_]=acc+al[c_]; bd[c_]=d_[c_]; acc+=L_
    zq=Z_[Qt]; g=lambda a:a[Qt]; w1=nz(s_*3,zq*2,s_*0,1.,111); w2=nz(s_*9,zq*8,s_*0,1.,112); sag=.010*w1+.004*w2; u_=(s_+.010*w2)/.072; v_=(zq+sag)/.061; a1,a2=np.abs(np.sin(np.pi*(u_+v_))),np.abs(np.sin(np.pi*(u_-v_))); pil=(a1*a2)**.45; sti=np.minimum(a1,a2)
    cr=np.zeros(len(xy)); per_=acc
    for c0 in(.42,1.30,2.05,2.95,3.6,4.55,5.5,6.3,7.2,8.1,8.9,9.8): cr=np.maximum(cr,S(.012,.002,np.abs(s_-c0-.012*np.sin(zq*17+c0*9)))*(.45+.55*((c0*7)%1)))
    C_=np.broadcast_to(C3('1a2d3f'),(len(xy),3)).copy(); C_=mix(C_,C3('0e1922'),S(-.1,.6,w1+.4*w2)*.5); C_=mix(C_,C3('2d4a62'),pil*S(-.4,.9,-w1+.5*g(n3)+.3*g(n4))*.62); C_=mix(C_,C3('3a3229'),S(.25,.85,g(n2)+.3*g(n4)+.35*w2)*pil*.30); C_=mix(C_,C3('8d6c4a'),S(.62,.9,nz(s_*70,zq*16,s_*0,1.,113)*.7+.5*g(n4))*S(.35,.7,g(n2)+.2*w1)*.7); C_=C_*(.45+.55*S(.0,.30,sti))[:,None]; C_=mix(C_,C3('06080c'),cr*.85); C_=mix(C_,C3('06080c'),np.maximum(S(.392,.374,zq),S(.695,.718,zq))*.6)
    A[Qt]=C_; h[Qt]=.0036*pil+.004*w1-.004*cr+.0002*g(n5)
ro=np.where(wh,.47+.10*n3+.28*dirt+.30*chip+.12*sx-.10*rub,np.where(Pl,.44+.12*n3+.16*S(0,.7,n2),.40+.10*n3)); ro=ro+ru*.35; ro=np.where(Qt,.90-.05*n3,ro); ro=np.where(Ch,.60+.08*n3,ro); me_=np.where(Pl,S(.0026,.0006,ed+.0016*n4)*.5,0)
h+=np.where(Qt,0,1)*np.where(wh,.00005*n5+.00010*n4,.00004*n5); say('painted')
img=lambda a,k=1:(lambda o:(o.__setitem__(m,a),o)[1])(np.zeros((R,R,k) if k>1 else (R,R),F32)); nr=ndi.distance_transform_edt(~m,return_distances=False,return_indices=True); fill=lambda I:I[nr[0],nr[1]]
Hh=fill(img(h)); fd=fill(fid); gx=(np.roll(Hh,-1,1)-np.roll(Hh,1,1))*.5*R; gy=(np.roll(Hh,-1,0)-np.roll(Hh,1,0))*.5*R; Lm,Rm,Um,Dm=[np.roll(m,k_,a_) for k_,a_ in((1,1),(-1,1),(1,0),(-1,0))]; ins=ndi.binary_erosion(m,iterations=1); gx=np.where(ins,gx,0); gy=np.where(ins,gy,0)
nx=-gx/np.maximum(Tu[fd],1e-9); ny=-gy/np.maximum(Tv[fd],1e-9); lim=.8; kk=np.minimum(1,lim/np.maximum(np.hypot(nx,ny),1e-6)); nx,ny=nx*kk,ny*kk; l=np.sqrt(nx*nx+ny*ny+1); NN=np.stack([nx/l*.5+.5,ny/l*.5+.5,.5/l+.5],-1); AA=fill(img(np.clip(A,0,1),3)); OO=np.stack([np.ones((R,R),F32),fill(img(np.clip(ro,.08,1))),fill(img(np.clip(me_,0,1)))],-1)
# ---- the four small plates, drawn
from PIL import ImageDraw,ImageFont
def font(s):
    for q_ in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(q_): return ImageFont.truetype(q_,s)
    return ImageFont.load_default(s)
y1_=int(R*(1-LAB)); cw=R//4; SC=4; strip=Image.new('RGB',(R*SC//1,y1_*SC),(40,44,50)); dr=ImageDraw.Draw(strip); hgt=y1_*SC
def cell(i): return i*cw*SC,(i+1)*cw*SC
a0,a1=cell(0); dr.rectangle((a0,0,a1,hgt),fill=(96,100,104)); dr.rectangle((a0+18,14,a1-18,hgt-14),outline=(38,40,44),width=8); dr.text(((a0+a1)//2,hgt//2),'LONGACRE WORKS  FS-6  No 0417',font=font(int(hgt*.30)),fill=(30,31,34),anchor='mm')
a0,a1=cell(1); dr.rectangle((a0,0,a1,hgt),fill=(70,76,84)); dr.rectangle((a0+30,20,a1-30,hgt-20),outline=(150,154,158),width=10); dr.text(((a0+a1)//2,hgt//2),'LIFT  4 PERS.',font=font(int(hgt*.36)),fill=(168,170,172),anchor='mm')
a0,a1=cell(2); dr.rectangle((a0,0,a1,hgt),fill=(74,64,60)); n_=16; [dr.rounded_rectangle((a0+50+(a1-a0-100)*i_/n_,40+j_*(hgt-80)/2,a0+50+(a1-a0-100)*(i_+.62)/n_,40+(j_+.72)*(hgt-80)/2),6,fill=(14,14,16)) for i_ in range(n_) for j_ in range(2)]
a0,a1=cell(3); dr.rectangle((a0,0,a1,hgt),fill=(44,50,58)); [dr.rectangle((a0+60+i_*78,40,a0+100+i_*78,hgt*.50),fill=(226,222,212) if i_ else (190,60,44)) for i_ in range(11)]; dr.text((a0+60,hgt*.78),'KEEP CLEAR OF SLIDING LID',font=font(int(hgt*.27)),fill=(214,120,104),anchor='lm')
AA[:y1_]=np.asarray(strip.resize((R,y1_),Image.LANCZOS),F32)/255; NN[:y1_]=(.5,.5,1); OO[:y1_]=(1,.5,.25)
u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8)
for k_,I,ql in(('a',AA,86),('n',NN,84),('o',OO,80)):
    g_=Image.fromarray(u8(I)); g_=g_ if k_!='o' else g_.resize((R//2,R//2),Image.LANCZOS); g_.save(f'{TEX}/pod_{k_}.webp',quality=ql,method=5); g_.resize((g_.width//2,g_.height//2),Image.LANCZOS).save(f'{TEX}/lo/pod_{k_}.webp',quality=ql-4,method=5)
# expanded metal: black strands, holes one looks down through
n_=512; Xg,Yg=np.meshgrid((np.arange(n_)+.5)/n_,(np.arange(n_)+.5)/n_); q1=np.abs(((Xg*12+Yg*8)%1)-.5); q2=np.abs(((Xg*12-Yg*8)%1)-.5); wv=np.minimum(.5-q1,.5-q2); st=S(.17,.12,wv); hm=ndi.gaussian_filter(st,2,mode='wrap'); al=(.020+.34*st*(.75+.25*nz(Xg*30,Yg*30,Xg*0,1.,5)))[...,None]*np.array((1,1.0,1.0)); gx=(np.roll(hm,-1,1)-np.roll(hm,1,1))*3.; gy=(np.roll(hm,-1,0)-np.roll(hm,1,0))*3.; l=np.sqrt(gx*gx+gy*gy+1)
Image.fromarray(u8(al)).save(TEX+'/podmesh_a.webp',quality=80); Image.fromarray(u8(np.stack([-gx/l*.5+.5,-gy/l*.5+.5,.5/l+.5],-1))).save(TEX+'/podmesh_n.webp',quality=80); Image.fromarray(u8(np.stack([np.ones_like(st),.95-.55*st,st*.5],-1))).save(TEX+'/podmesh_o.webp',quality=80)
for k_ in 'ano': g_=Image.open(f'{TEX}/podmesh_{k_}.webp'); g_.resize((256,256),Image.LANCZOS).save(f'{TEX}/lo/podmesh_{k_}.webp',quality=78)
say('saved',{k_:os.path.getsize(f'{TEX}/pod_{k_}.webp')//1000 for k_ in 'ano'},'kB')
MATS.pop('pod',None); MATS.pop('podmesh',None); done=mat('pod'); mesh_=mat('podmesh')
for o in OB.values():
    for i_,mt in enumerate(o.data.materials):
        if mt and mt.name.startswith('pod@'): o.data.materials[i_]=done
        elif mt and mt.name.startswith('podmesh'): o.data.materials[i_]=mesh_
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'podlight.py')).read())
