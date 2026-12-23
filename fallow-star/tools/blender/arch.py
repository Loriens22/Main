"""Interior architecture toolkit shared by Longacre and the outposts: framed rooms, sliding doors, ribs, trays, lamps."""
from props import *
import math
PARTS=[];FURN=[];DOORS=[]
ST=dict(wall='paint#d2ccb8',dado='paint#75847a',stripe='paint#c08a3a',floor='confloor',ceil='concrete',beam='paint#cfc8b4',trim='paint#4a5350',light='EMIT_fff0d8_7',lcol=(1,.90,.76))
def rm(n): p=Part('R_'+n); PARTS.append(p); return p
def fu(n): p=Part('F_'+n); FURN.append(p); return p
def lamp(p,x,y,z,l=1.5,ax='x',e=60,st=ST,w=.26):
    """recessed trough lamp plus matching bake light"""
    d=(l,w,.07) if ax=='x' else (w,l,.07); p.box((x,y,z-.035),d,st['trim'],.012,2); q=(l-.08,w-.08,.02) if ax=='x' else (w-.08,l-.08,.02); p.box((x,y,z-.074),q,st['light'],0)
    if ax=='x': [p.box((x+(i-1)*l/3,y,z-.085),(.012,w-.05,.02),st['trim']) for i in range(3)]
    else: [p.box((x,y+(i-1)*l/3,z-.085),(w-.05,.012,.02),st['trim']) for i in range(3)]
    light((x,y,z-.12),e,st['lcol'],l if ax=='x' else w,'AREA',(0,0,0),w if ax=='x' else l)
def exitsign(f,C,ax,sg):
    """lit emergency exit box: running figure, doorway and arrow"""
    G_='EMIT_2f9a62_1.5'; W_='EMIT_eafff2_2.6'; f.box(C,(.06,.48,.17) if ax=='x' else (.48,.06,.17),'cabin#c9c5b6',.008,2); o=sg*.031; B=(lambda a,b,h=0:(C[0]+o+sg*h,C[1]+sg*a,C[2]+b)) if ax=='x' else (lambda a,b,h=0:(C[0]-sg*a,C[1]+o+sg*h,C[2]+b)) # a to the right as you look at it
    D=(lambda a,b,t=.002:(t,a,b)) if ax=='x' else (lambda a,b,t=.002:(a,t,b)); Q=(lambda a:(sg*a,0,0)) if ax=='x' else (lambda a:(0,sg*a,0)); f.box(B(0,0),D(.45,.14),G_)
    def bar(x,y,L,w,a): f.box(B(x,y,.002),D(L,w),W_,rot=Q(a)) # a: angle in the plane of the sign, seen from the front
    x=-.06; f.cyl(B(x+.022,.047,.002),.0115,.002,W_,14,ax); bar(x+.004,.012,.052,.019,1.18); bar(x+.030,.020,.036,.0085,-.55); bar(x+.050,.018,.020,.0080,.75); bar(x-.018,.022,.034,.0085,.35); bar(x-.036,.008,.022,.0080,1.2); bar(x+.010,-.022,.038,.0110,-.75); bar(x+.018,-.047,.030,.0100,1.25); bar(x-.018,-.026,.040,.0110,.80); bar(x-.044,-.040,.030,.0095,.05)
    bar(.055,.0,.008,.112,0); bar(.115,.0,.008,.112,0); bar(.085,.054,.068,.008,0); bar(-.155,.0,.075,.013,0); bar(-.180,.013,.038,.012,.70); bar(-.180,-.013,.038,.012,-.70)
ROOMS=[] # the space inside every room and its doorways, for carve()
def room(n,x0,x1,y0,y1,z0,h,doors=(),st=ST,bay=2.4,grid=(2,2),e=55,lamps=True,tray=True,dado=1.15,th=.14,beams=True,lax='x',ll=1.5,col=True,skip=''):
    """doors: (side 'x-','x+','y-','y+', centre, width, height)"""
    p=rm(n); f=fu(n); z1=z0+h; W,D=x1-x0,y1-y0; ROOMS.append((x0,x1,y0,y1,z0-.02,z1))
    for s,c,w,hh in doors: q=.36; ROOMS.append({'x-':(x0-q,x0,c-w/2,c+w/2),'x+':(x1,x1+q,c-w/2,c+w/2),'y-':(c-w/2,c+w/2,y0-q,y0),'y+':(c-w/2,c+w/2,y1,y1+q)}[s]+(z0-.02,z0+hh))
    with p.look(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)): p.grid(lambda u,v:(x0+W*u,y0+D*v,z0),max(2,int(W/2)),max(2,int(D/2)),st['floor'],smooth=False); p.grid(lambda u,v:(x0+W*u,y0+D*v,z1),max(2,int(W/2)),max(2,int(D/2)),st['ceil'],smooth=False,flip=True)
    if 'sill' in st: # plates under the doors, one from either side
        for s,c,w,hh in doors: q=.2; u=.004 if '-' in s else .007; X0,X1,Y0,Y1={'x-':(x0-q,x0,c-w/2,c+w/2),'x+':(x1,x1+q,c-w/2,c+w/2),'y-':(c-w/2,c+w/2,y0-q,y0),'y+':(c-w/2,c+w/2,y1,y1+q)}[s]; p.box(((X0+X1)/2,(Y0+Y1)/2,z0+u-.05),(X1-X0+.02,Y1-Y0+.02,.1),st['sill'],.003,1)
    if col: p.colbox(((x0+x1)/2,(y0+y1)/2,z0-.1),(W+.4,D+.4,.2)); p.colbox(((x0+x1)/2,(y0+y1)/2,z1+.1),(W,D,.2))
    for s,ax,pos,a0,a1,sg in(('x-','x',x0,y0,y1,1),('x+','x',x1,y0,y1,-1),('y-','y',y0,x0,x1,1),('y+','y',y1,x0,x1,-1)):
        if s in skip: continue
        op=[(c,w,z0,z0+hh) for q,c,w,hh in doors if q==s]; o=-sg*th/2
        zd=z0+dado; wallrect(p,ax,pos+o,a0-th*0,a1,zd,z1,op,st['wall'],th,.3 if col else None); wallrect(p,ax,pos+o+sg*.012,a0,a1,z0,zd,op,st['dado'],th,.3 if col else None); wallrect(p,ax,pos+sg*.02,a0,a1,zd-.03,zd+.05,op,st['stripe'],.03); wallrect(p,ax,pos+sg*.025,a0,a1,z0,z0+.12,op,st['trim'],.04)
        n_=max(1,round((a1-a0)/bay))
        for i in range(n_+1):
            a=a0+(a1-a0)*i/n_
            if any(abs(a-c)<w/2+.12 for c,w,_,_ in op): continue
            C=(pos+sg*.06,a,z0+h/2) if ax=='x' else (a,pos+sg*.06,z0+h/2); d=(.12,.2,h) if ax=='x' else (.2,.12,h); p.box(C,d,st['beam'],.012,2)
            for q in(.35,h-.4): C2=(pos+sg*.125,a,z0+q) if ax=='x' else (a,pos+sg*.125,z0+q); [p.cyl((C2[0],C2[1]+(k if ax=='x' else 0),C2[2]) if ax=='x' else (C2[0]+k,C2[1],C2[2]),.014,.02,'steel',6,ax) for k in(-.06,.06)]
        for c,w,a,b in op: # jambs
            for k in(-1,1): C=(pos+o,c+k*(w/2+.03),(a+b)/2) if ax=='x' else (c+k*(w/2+.03),pos+o,(a+b)/2); d=(th+.12,.08,b-a+.06) if ax=='x' else (.08,th+.12,b-a+.06); p.box(C,d,st['trim'],.012,2)
            C=(pos+o,c,b+.03) if ax=='x' else (c,pos+o,b+.03); d=(th+.12,w+.14,.08) if ax=='x' else (w+.14,th+.12,.08); p.box(C,d,st['trim'],.012,2); C=(pos+sg*.14,c,b+.24) if ax=='x' else (c,pos+sg*.14,b+.24); exitsign(f,C,ax,sg)
    if beams:
        k=max(1,round(D/bay))
        for i in range(k+1): y=y0+D*i/k; p.box(((x0+x1)/2,min(max(y,y0+.1),y1-.1),z1-.11),(W,.18,.22),st['beam'],.012,2)
    if tray:
        y=x0+.45; p.box((y,(y0+y1)/2,z1-.42),(.34,D,.015),'grate'); [p.box((y+s*.17,(y0+y1)/2,z1-.39),(.012,D,.07),'steel') for s in(-1,1)]; r=random.Random(n)
        for i in range(6): p.tube([(y-.13+i*.05,y0,z1-.39),(y-.13+i*.05+r.uniform(-.01,.01),(y0+y1)/2,z1-.385),(y-.13+i*.05,y1,z1-.39)],r.choice([.012,.018,.022]),r.choice(['rubber','PLAIN_8a3a22_.5_0','PLAIN_2f4a5c_.5_0','PLAIN_b8892f_.5_0']),6)
        pipe_run(p,[(x1-.3,y0,z1-.34),(x1-.3,y1,z1-.34)],.055,'paint#8f9a90'); pipe_run(p,[(x1-.47,y0,z1-.36),(x1-.47,y1,z1-.36)],.035,'paint#a55a35')
    if lamps:
        for i in range(grid[0]):
            for j in range(grid[1]): # a lamp that would sit inside a ceiling beam hangs under it instead
                lx,ly=x0+W*(i+.5)/grid[0],y0+D*(j+.5)/grid[1]; h_=(ll/2 if lax=='y' else .13)+.11; k=max(1,round(D/bay)); low=beams and any(abs(ly-(y0+D*q/k))<h_ for q in range(k+1)); lamp(f,lx,ly,z1-(.225 if low else .02),ll,lax,e,st)
                if low:
                    print('  lamp under a beam',n,round(lx,2),round(ly,2)); [f.box((lx+(s*ll*.40 if lax=='x' else 0),ly+(s*ll*.40 if lax=='y' else 0),z1-.115),(.030,.18,.225) if lax=='x' else (.14,.030,.225),st['trim'],.004,1) for s in(-1,1)]
    return p,f
def sdoor(n,ax,pos,c,z0,w=1.3,h=2.2,m='paint#5d6b63',auto=2.6,win=True,stripe='paint#c08a3a'):
    """single leaf pocket door; slides along its wall and opens for whoever approaches"""
    org=(pos,c,z0) if ax=='x' else (c,pos,z0); p=Part('A_door_'+n,origin=org); DOORS.append(p); D=(lambda a,b,t:(t,a,b)) if ax=='x' else (lambda a,b,t:(a,t,b)); P=(lambda a,b,o=0:(o,a,b)) if ax=='x' else (lambda a,b,o=0:(a,o,b))
    if win:
        p.box(P(0,h*.31),D(w,h*.62,.06),m,.01,2); p.box(P(0,h*.93),D(w,h*.14,.06),m,.01,2); [p.box(P(s*(w/2-.2),h*.74),D(.4,h*.26,.06),m,.01,2) for s in(-1,1)]; p.box(P(0,h*.74),D(w-.75,h*.25,.02),'GLASS_dark')
    else: p.box(P(0,h/2),D(w,h,.07),m,.012,2)
    for s in(-1,1):
        p.box(P(0,h*.42,s*.034),D(w-.04,.07,.006),stripe); p.box(P(w/2-.14,1.02,s*.045),D(.03,.3,.04),'steel',.01,2); [p.box(P(0,z,s*.036),D(w-.12,.03,.012),'steel',.004) for z in(.12,h-.1)]
    return p
def tag_door(o,ax,w,auto=2.4,speed=1.7,amt=None,snd='press'):
    o['slide']=amt if amt is not None else w*.98; o['sx']=1 if ax=='y' else 0; o['sz']=-1 if ax=='x' else 0; o['auto']=auto; o['speed']=speed; o['snd']=snd
def sign(p,c,w,h,scr,ax='y',s=-1):
    d=(w,.03,h) if ax=='y' else (.03,w,h); p.box(c,(d[0]+(.04 if ax=='y' else 0),d[1]+(.04 if ax=='x' else 0),h+.04),'darkmetal',.006,2); k=.018*s; q=(c[0],c[1]+k,c[2]) if ax=='y' else (c[0]+k,c[1],c[2]); p.box(q,(w,.004,h) if ax=='y' else (.004,w,h),scr,0,uvr=(0,0,1,1),face={('y',-1):'-y',('y',1):'+y',('x',1):'+x',('x',-1):'-x'}[(ax,s)])
