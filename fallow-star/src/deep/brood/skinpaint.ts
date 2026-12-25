/** The painter: what every species wears. Runs once per species on the graphics card, over the unfolded skin; nothing of it is downloaded.
 *  In: place on the body (P, in body lengths), along and across (s,t), kind of part. Out: colour + light of its own; normal + roughness + how much light comes through. */
export const PAINT_VERT = /*glsl*/`in vec3 aPl;in vec4 aBk;out vec3 vP;out vec3 vN;out vec4 vK;flat out int vC;uniform float uLen;
void main(){vP=position/uLen;vN=normal;vK=aBk;vC=int(aBk.a*255.+.5);gl_Position=vec4(uv*2.-1.,0.,1.);}`;
export const PAINT_FRAG = /*glsl*/`precision highp float;precision highp int;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;layout(location=2) out vec4 o2;in vec3 vP;in vec3 vN;in vec4 vK;flat in int vC;
uniform vec3 uC[7];/* flank, back, belly, mark, second mark, eye, light */
uniform vec4 uPat[3];/* kind, scale, amount, hardness */uniform vec4 uRel;/* kind, scale, height, wear */uniform vec4 uGlo;/* layout, count, amount, hue shift */uniform vec4 uFin;/* rays, fork, edge, marks carried on */uniform vec4 uEye;/* pupil kind, size, rings, glow */uniform vec4 uSur;/* roughness, light through, silt, age */uniform float uSeed,uGrow;uniform vec3 uAx;/* counter shade: strength, middle, softness */
const float PI=3.14159265;
uvec3 pcg(uvec3 v){v=v*1664525u+1013904223u;v.x+=v.y*v.z;v.y+=v.z*v.x;v.z+=v.x*v.y;v^=v>>16u;v.x+=v.y*v.z;v.y+=v.z*v.x;v.z+=v.x*v.y;return v;}
vec3 h3(vec3 p){return vec3(pcg(uvec3(ivec3(floor(p))+ivec3(1000))))*(1./4294967295.);}
float h1(float x){return h3(vec3(x*17.3,x*3.1+5.,uSeed)).x;}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);
 vec4 a=vec4(h3(i).x,h3(i+vec3(1,0,0)).x,h3(i+vec3(0,1,0)).x,h3(i+vec3(1,1,0)).x),b=vec4(h3(i+vec3(0,0,1)).x,h3(i+vec3(1,0,1)).x,h3(i+vec3(0,1,1)).x,h3(i+vec3(1,1,1)).x);vec4 c=mix(a,b,f.z);vec2 d=mix(c.xy,c.zw,f.y);return mix(d.x,d.y,f.x)*2.-1.;}
float fb(vec3 p,int n){float a=.5,s=0.;for(int i=0;i<n;i++){s+=a*vn(p);p=p*2.03+vec3(17.1,3.7,9.2);a*=.5;}return s;}
/* nearest seeds: distance to the first, to the edge between two, a number of its own */
vec3 vo(vec3 p,float j){vec3 i=floor(p);float a=9.,b=9.,id=0.;for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)for(int z=-1;z<2;z++){vec3 g=i+vec3(x,y,z),r=h3(g+uSeed);vec3 q=g+mix(vec3(.5),r,j)-p;float d=dot(q,q);if(d<a){b=a;a=d;id=r.z;}else if(d<b)b=d;}return vec3(sqrt(a),sqrt(b)-sqrt(a),id);}
vec4 vof(vec3 p,float j,out vec3 off){vec3 i=floor(p);float a=9.;vec3 id=vec3(0.);for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)for(int z=-1;z<2;z++){vec3 g=i+vec3(x,y,z),r=h3(g+uSeed);vec3 q=g+mix(vec3(.5),r,j)-p;float d=dot(q,q);if(d<a){a=d;id=r;off=-q;}}return vec4(sqrt(a),id);}
vec3 tanu(vec3 n){vec3 u=cross(n,abs(n.y)<.9?vec3(0,1,0):vec3(1,0,0));return normalize(u);}
vec2 vo2(vec2 p,float j,out vec2 c){vec2 i=floor(p);float a=9.,b=9.;for(int x=-1;x<2;x++)for(int y=-1;y<2;y++){vec2 g=i+vec2(x,y);vec2 q=g+mix(vec2(.5),h3(vec3(g,uSeed)).xy,j)-p;float d=dot(q,q);if(d<a){b=a;a=d;c=g;}else if(d<b)b=d;}return vec2(sqrt(a),sqrt(b)-sqrt(a));}
float bd(float x,float w){float f=abs(fract(x)-.5)*2.;return smoothstep(w,w*.6,f);}/* a line in the middle of each step */
float ed(float x,float h){float w=mix(.5,.03,h);return smoothstep(-w,w,x);}
/* 0..1: where the mark is. st: along, across; P: place */
float pat(int k,float f,float hd,vec3 P,vec2 st,float se){
 vec3 q=P*f+se*7.;vec3 w=q+.55*vec3(fb(q*.9+3.,3),fb(q*.9+11.,3),fb(q*.9+23.,3));vec2 uv=vec2(st.x*f*1.6,st.y*f*.8);
 if(k==1){vec3 v=vo(q*1.6,.7);return ed(.34+.12*(v.z-.5)-v.x,hd);}/* spots */
 if(k==2){vec3 v=vo(q*1.3,.75);float r=v.x+.06*fb(q*3.,2);return ed(.40-r,hd)*(1.-ed(.21-r,hd)*(.75+.25*step(.5,v.z)));}/* rosettes */
 if(k==3){float x=uv.x*2.+.35*fb(q*.7,3);return ed(sin(x*PI)*.5+.12*fb(q*3.,2),hd);}/* bands round the body */
 if(k==4){float x=uv.y*3.2+.12*fb(q*.6,3);return ed(sin(x*2.*PI)*.5-.1,hd);}/* lines along it */
 if(k==5){vec3 v=vo(w*1.25,.85);return ed(.10-v.y,hd);}/* a net */
 if(k==6){return ed(fb(w*.8+fb(w*1.3,3)*1.4,5)*1.4,hd*.7);}/* marble */
 if(k==7){float x=uv.x*3.2+1.4*sin(st.y*7.+fb(q*.5,2)*3.)*.35+.6*fb(q*.55,3);return ed(sin(x*PI)*.6-.7*smoothstep(.62,.35,st.y)+.1*fb(q*4.,2),hd);}/* mackerel */
 if(k==8){float a=0.;for(int i=0;i<3;i++){vec2 c=vec2(.30+.22*float(i)+.05*h1(float(i)+se),.62+.12*h1(float(i)+se+4.));vec2 d=(st-c)*vec2(2.6,1.);float r=length(d)*(5.+2.*f*.1);a=max(a,ed(.62-r,hd)*(1.-ed(.40-r,hd))+ed(.24-r,hd));}return a;}/* eyes that are not eyes */
 if(k==9){float x=uv.x*3.+.9*fb(q*vec3(.6,1.6,.6),3);float a=abs(sin(x*PI));return ed(.34+.35*fb(q*1.3+5.,2)-a,hd)*smoothstep(.12,.35,st.y);}/* tiger */
 if(k==10){float a=fb(q*1.2,2);vec3 g=q*2.2+a*1.5;float x=sin(g.x+2.*sin(g.y*.9+g.z*.5))+sin(g.y*1.1+2.*sin(g.z*.8+g.x*.4))+sin(g.z+2.*sin(g.x*.7+g.y*.3));return ed(x*.35,hd);}/* maze */
 if(k==11){vec3 v=vo(q*5.,.9);return ed(.16*(.4+v.z)-v.x,hd);}/* freckles */
 if(k==12){return clamp(st.x+.10*fb(q,3),0.,1.);}/* from head to tail */
 if(k==13){vec2 g=vec2(uv.x*2.2,uv.y*4.4);float a=step(.5,fract(g.x)),b=step(.5,fract(g.y));float th=.5+.5*sin((g.x+g.y)*60.);return .5*a+.5*b-.12*th*abs(a-b);}/* gingham */
 if(k==14){vec2 c;vec2 v=vo2(vec2(uv.x*2.2,uv.y*4.),.15,c);float r=v.x*2.,a=atan(fract(uv.y*4.)-.5,fract(uv.x*2.2)-.5);float pe=.62+.18*cos(a*6.);float l=ed(.07-abs(r-pe),hd)+ed(.05-abs(r-.34),hd)+ed(.16-r,hd)+ed(.035-v.y,hd);return clamp(l,0.,1.);}/* lace */
 if(k==15){vec3 N=normalize(vN),U=tanu(N),V=cross(N,U),of;vec4 v=vof(q*1.15,.75,of);float x=dot(of,U),y=dot(of,V),R=length(vec2(x,y))/(.30+.16*v.y),an=atan(y,x)+v.z*6.283;float big2=step(.38,v.w);float n5=5.+floor(v.y*3.99);float pe=abs(cos(an*n5*.5));float ot=.62+.38*pow(pe,.55);float fl=ed((ot-R)*.5,.86);float vein=1.-.55*smoothstep(.10,.0,abs(R-ot+.07))*0.;float inn=ed((.23-R)*.5,.9);float ring=ed((.05-abs(R-.30))*.6,.9);float shade=.62+.38*smoothstep(.25,1.,R/ot)*(.6+.4*pe);float edge2=smoothstep(.13,.02,abs(R-ot));float f1=big2*max(fl*max(shade,edge2),inn)*(1.-ring);
  /* stems with leaves run between */float s0=fb(w*.62+4.,3);float st1=ed(.022-abs(s0),.9);float lf=ed(.075*pow(max(0.,sin(s0*0.+(q.x+q.y*1.7+q.z)*7.)),2.)-abs(s0-.035*sign(sin((q.x+q.y*1.7+q.z)*3.5))),.92);float free=1.-big2*ed((ot*1.12-R)*.5,.9);vec3 v3=vo(q*5.5,.9);float dots=ed((.10-v3.x)*.6,.9)*step(.72,v3.z)*.8;return clamp(max(f1,free*max(max(st1,lf*.85),dots)),0.,1.);}/* painted china */
 if(k==16){float g=fb(q*vec3(3.,.45,3.),3);return .5+.5*sin((g*5.+length(q.xz)*1.4)*PI);}/* wood */
 if(k==17){vec2 g=vec2(uv.x*1.3,uv.y*2.6);vec2 c=floor(g),e=abs(fract(g)-.5);return h3(vec3(c,se+2.)).x*step(max(e.x,e.y),.485);}/* patches */
 if(k==18){vec2 g=vec2(uv.x*5.,uv.y*10.);float d=g.x+g.y,e=g.x-g.y;return ed(.10-abs(fract(d)-.5),hd)*step(.3,fract(e*2.))*.5+ed(.10-abs(fract(e)-.5),hd)*step(.3,fract(d*2.))*.5;}/* stitches */
 if(k==19){vec2 g=vec2(uv.x*3.,uv.y*22.);float ln=step(.35,fract(g.y));float wd=step(.18,h3(vec3(floor(g.x*7.+h3(vec3(floor(g.y),1.,2.)).x*9.),floor(g.y),3.)).x);float le=step(.28,h3(vec3(floor(g.x*46.),floor(g.y),5.)).x);return ln*wd*le;}/* newsprint */
 if(k==20){float r=fb(q*.7,3);return ed(.42*st.y-.18+.25*r,hd);}/* a saddle over the back */
 if(k==21){float a=0.;for(int i=0;i<4;i++){float c=.16+.21*float(i)+.03*h1(se+float(i));a=max(a,ed(.036+.012*fb(q*3.,2)-abs(st.x-c),hd));}return a;}/* four rings */
 if(k==22){vec3 v=vo(q*vec3(2.6,1.1,2.6),.6);return ed(.30-v.x,hd)*(.5+.5*v.z);}/* streaks */
 if(k==23){float x=st.x*f*2.+st.y*f*1.1;return ed(sin(x*PI)*.5,hd);}/* barber's pole */
 if(k==24){vec2 g=vec2(uv.x*1.1,uv.y*2.2);g.x+=.5*mod(floor(g.y),2.);vec2 e=(fract(g)-.5)*vec2(1.,.86);float a=atan(e.x,e.y),r=length(e);float o=.36+.07*cos(a*2.)+.035*cos(a*8.),in1=.20+.05*cos(a*6.);float m=ed((o-r)*.9,hd)*(1.-ed((.05-abs(r-in1-.05)),hd))*(1.-ed(.045-r,hd));vec2 b2=abs(fract(g+.5)-.5);float og=ed(.022-abs(b2.x+b2.y*.9-.47+.05*cos(b2.y*12.)),hd);return clamp(m+og,0.,1.);}/* damask, off a wall */
 if(k==25){float x=uv.x*2.6+abs(fract(uv.y*2.)-.5)*1.5+.05*fb(q,2);return ed(sin(x*PI)*.5,hd);}/* chevrons */
 if(k==26){vec2 g=vec2(uv.x*1.5,uv.y*3.);vec2 a=step(.55,fract(g)),l=step(abs(fract(g)-.27),vec2(.035));float tw=.5+.5*sin((st.x+st.y)*f*90.);return clamp(.42*a.x+.42*a.y+.8*max(l.x,l.y)*(.6+.4*tw),0.,1.);}/* tartan */
 if(k==27){vec2 g=vec2(uv.x*2.+uv.y*3.4,uv.x*2.-uv.y*3.4);float c=mod(floor(g.x)+floor(g.y),2.);vec2 e=abs(fract(g)-.5);return c*step(max(e.x,e.y),.47);}/* harlequin */
 if(k==28){vec3 v=vo(q*.55,.8);return ed(sin(v.x*26.+fb(q*.8,2))*.5,hd);}/* watered silk */
 if(k==29){vec3 v=vo(w*1.5,.95),v2=vo(w*3.7,.95);return max(ed(.05-v.y,hd),.55*ed(.035-v2.y,hd));}/* old varnish */
 if(k==30){float x=(P.x+P.z*.83)*f*1.7;float c=floor(x),r=h1(c+se),e=abs(fract(x)-.5);float len=.95-.75*r*r-.25*e*e*4.;return ed((st.y-len)*.8+.04*fb(q*2.,2),hd);}/* it has run */
 if(k==31){vec3 v=vo(q*.62,.35);float r=v.x;return clamp(ed(sin(r*22.+.6*fb(q*2.,2))*.5-.15,hd)*smoothstep(.05,.16,v.y)+ed(.10-r,hd),0.,1.);}/* tortoiseshell */
 return 0.;}
/* skin that can be felt */
vec3 w1(vec3 q){return q*.9+.25*vec3(fb(q*.7,2),fb(q*.7+9.,2),fb(q*.7+19.,2));}
float rel(int k,float f,vec3 P,vec2 st){vec3 q=P*f;
 if(k==1){vec2 g=vec2(st.x*f*1.5,st.y*f*1.05);float r=floor(g.x);g.y+=.5*mod(r,2.);vec2 e=fract(g)-vec2(0.,.5);float d=length(e*vec2(.85,1.15));vec2 e2=fract(g+vec2(1.,.5))-vec2(1.,.5);return max(smoothstep(1.02,.2,d)*(1.-e.x*.6)*.8,.0)-.35*smoothstep(.10,.0,abs(d-.80));}/* scales */
 if(k==2){vec3 v=vo(q*3.4,.8);return smoothstep(.6,.1,v.x)*.6;}/* shagreen */
 if(k==3){vec3 v=vo(q*1.2,.9);float b=smoothstep(.42*(.4+v.z),.0,v.x);return b*b*1.4+.25*fb(q*3.,3);}/* warts */
 if(k==4){float a=fb(q*vec3(1.,2.4,1.)+fb(q*.7,2),4);return -1.3*pow(1.-abs(a),6.)+.3*a;}/* wrinkles */
 if(k==5){vec3 v=vo(q*.85,.55);return smoothstep(.02,.13,v.y)*(.7+.3*smoothstep(.6,.0,v.x))+.10*fb(q*5.,3);}/* plates */
 if(k==6){vec2 g=vec2(st.x*f*2.,st.y*f*2.2);float c=floor(g.y);float y=fract(g.y)-.5;float x=fract(g.x+abs(y)*.9)-.5;return smoothstep(.5,.12,abs(x))*smoothstep(.52,.25,abs(y))*.9;}/* knitted */
 if(k==7){vec2 g=vec2(st.x*f*.75+st.y*f*.55,st.x*f*.75-st.y*f*.55);vec2 e=abs(fract(g)-.5);float d=min(.5-e.x,.5-e.y);return pow(smoothstep(0.,.42,d),.6)-.25*smoothstep(.03,.0,d);}/* quilted */
 if(k==8){vec3 v=vo(q*1.5,1.);float r=v.x/(.25+.35*v.z);return v.z>.45?smoothstep(1.,.62,r)-1.1*smoothstep(.45,.20,r):0.;}/* barnacles */
 if(k==9){return .5+.5*sin(st.x*f*4.*PI)+.12*fb(q*4.,2);}/* ribs */
 if(k==10){vec3 v=vo(q*1.4+.4*fb(q,2),1.);return -smoothstep(.028,.0,v.y)*.22;}/* a cracked glaze */
 if(k==11){float a=fb(q*vec3(5.,.6,5.),3);return a*.9;}/* grain */
 if(k==12){vec3 v=vo(q*2.2,.9);return smoothstep(.5,.0,v.x)*.9;}/* beads */
 if(k==13){vec3 g=q*vec3(6.5,6.5,.95)+.9*fb(q*.55,3);float a=fb(g,3);vec3 v=vo(q*vec3(1.9,1.9,.75)+.4*fb(q,2),.95);return .9*a+.75*smoothstep(.62,.0,v.x);}/* fur */
 if(k==14){float a=fb(q*vec3(1.7,.20,1.7)+3.,3);return 1.3*smoothstep(-.12,.42,a)+.12*fb(q*1.1,2);}/* wax that has run */
 if(k==15){vec3 of;vec4 v=vof(q*.95,.9,of);return dot(of,normalize(v.yzw-.5+1e-3))*2.4;}/* facets */
 if(k==16){vec2 g=vec2(st.x*f*1.05,st.y*f*.92);g.y+=.5*mod(floor(g.x),2.);vec2 e=fract(g)-vec2(0.,.5);float d=length(e*vec2(.72,1.5+e.x*.9));float ba=.5+.5*sin((e.x*2.-abs(e.y)*3.)*38.);return smoothstep(1.,.25,d)*(1.-e.x*.75)*(.86+.14*ba)+.22*smoothstep(.05,.0,abs(e.y))*(1.-e.x);}/* feathers */
 if(k==17){vec3 of;vec4 v=vof(w1(q),.95,of);vec3 v2=vo(w1(q)*1.02,.95);return dot(of,normalize(v.yzw-.5+1e-3))*1.0+.6*smoothstep(.07,.0,v2.y);}/* paper that has been crumpled and smoothed out */
 return .10*fb(q*3.,3);}
void main(){vec3 P=vP,N=normalize(vN);float ao=vK.r;vec2 st=vK.gb;int C=vC;vec3 p0=P*9.+uSeed*3.;float big=fb(p0*.35,3),med=fb(p0*1.2,4),fine=fb(p0*6.,4),mic=vn(p0*42.);
 vec3 col=uC[0];float h=0.,ro=uSur.x,tr=uSur.y*.25,em=0.;vec3 ec=uC[6];float hs=.0022*uRel.z;
 float sh=smoothstep(uAx.y-uAx.z,uAx.y+uAx.z,st.y+.10*big);
 float m0=uPat[0].x>.5?pat(int(uPat[0].x),uPat[0].y,uPat[0].w,P,st,uSeed)*uPat[0].z:0.;float m1=uPat[1].x>.5?pat(int(uPat[1].x),uPat[1].y,uPat[1].w,P,st,uSeed+3.3)*uPat[1].z:0.;
 float al=vK.r;if(C==16)ao=1.;
 if(C==0||C==9||C==10||C==7){/* skin, shell, cloth, glass */
  col=mix(uC[0],uC[1],sh*uAx.x);col=mix(col,uC[2],(1.-smoothstep(uAx.y-.45,uAx.y-.45+uAx.z*1.6+.02,st.y+.06*big))*uAx.x);col*=1.+.22*med+.12*fine;col=mix(col,uC[3],m0);col=mix(col,uC[4],m1);
  float r=rel(int(uRel.x),uRel.y,P,st);h+=hs*r;col*=1.+.26*(r-.4)*min(1.,uRel.z);
  if(C==9){float g=st.y*26.+med*.8;float l=bd(g,.5)*uGrow;h+=.0009*l;col*=1.-.12*uGrow+.2*l;ro*=.75;}
  if(C==7){tr=mix(.96,.55,clamp(m0*.5+.4*smoothstep(.4,.8,med+.5),0.,1.));ro=.10;}else tr=uSur.y*(.35+.4*smoothstep(.3,-.3,med));
  {vec3 pv=vo(P*70.,.9);float pz=smoothstep(.10,.34,med+.5*big+.35*step(st.x,.30)*float(C==0));float po=smoothstep(.17*(.4+pv.z),.02,pv.x)*pz*step(.35,pv.z);h-=.00075*po;col*=1.-.38*po;float ne=fb(P*26.+uSeed,3);float nt=pow(1.-min(1.,abs(ne)*9.),4.);col=mix(col,mix(uC[2],vec3(.45,.12,.12),.5),nt*.13*uSur.y);
   for(int i=0;i<3;i++){float a=h1(float(i)+3.)*6.28,c=h1(float(i)+9.);vec3 d=vec3(sin(a)*.4,cos(a),sin(a));vec3 e=P-vec3(0.,(h1(float(i)+20.)-.5)*.12,(c-.5)*.7);float al=dot(e,normalize(d)),ac=dot(e,normalize(cross(d,vec3(1.,.2,0.))))+.004*fine;float sc=exp(-pow(ac/.0016,2.))*smoothstep(.055,.03,abs(al))*step(.45,uRel.w+.3*c);h-=.0011*sc;col=mix(col,uC[2]*1.05,sc*.55);}}
  ro=clamp(ro+.14*fine+.10*med-.12*m0*0.,.05,1.);
  /* years: rubbed places pale, folds dark */col=mix(col,col*1.35+.03,uRel.w*smoothstep(.1,.6,fine+r*.6-.25)*.6);h+=.00012*mic*(1.-smoothstep(0.,.2,.2-ro));
 }else if(C==1||C==14){/* fins, webs */
  float n=uFin.x;float q=st.x*n+.12*med;float a=abs(fract(q)-.5)*2.;float r1=exp(-pow((1.-a)/.16,2.));float a2=abs(fract(q*2.)-.5)*2.;float r2=exp(-pow((1.-a2)/.2,2.))*smoothstep(.30,.5,st.y);float a4=abs(fract(q*4.)-.5)*2.;float r4=exp(-pow((1.-a4)/.26,2.))*smoothstep(.62,.8,st.y)*.8;float ray=max(r1,uFin.y*max(r2,r4))*smoothstep(1.02,.8,st.y);float cr=exp(-pow((fract(st.y*38.+med*2.)-.5)/.12,2.))*.22;
  col=mix(uC[0],uC[1],.35+.3*med);col=mix(col,uC[3],m0*uFin.w);col=mix(col,uC[4],m1*uFin.w);col=mix(col,mix(col,uC[1],.6)*.8,ray*.7);col=mix(col,uC[4],smoothstep(1.-uFin.z,1.,st.y+.05*med)*step(.001,uFin.z));col*=.85+.25*fine;h+=(ray*.0022+cr*.0005)*1.;tr=clamp(smoothstep(0.,.22,st.y)*(1.-.62*ray)*(.55+uSur.y*.6),.05,.98);ro=.24+.14*(1.-ray)+.05*fine;
 }else if(C==2){/* eye */
  float r=st.x*2.;float a=st.y*2.*PI;int k=int(uEye.x);float pr=uEye.y;vec2 e=vec2(cos(a),sin(a))*r;float d;if(k==1)d=length(e*vec2(1.,3.4));else if(k==2)d=length(e*vec2(3.4,1.));else if(k==3){float w=e.x;d=length(vec2(w,(e.y+.12*cos(w*9.))*3.))*1.;}else if(k==4)d=max(abs(e.x),abs(e.y))*1.15;else if(k==5)d=abs(r-.34)*2.6;else if(k==6)d=r*(1.+.22*cos(a*5.));else d=r;
  float pu=smoothstep(pr+.03,pr-.02,d);float ir=1.-smoothstep(.80,.92,r);float fib=vn(vec3(a*14.,r*3.,uSeed))*.5+vn(vec3(a*41.,r*5.,uSeed+4.))*.35;col=uC[5]*(.75+.5*fib+.35*smoothstep(.75,.35,r));if(uEye.z>0.)col*=.8+.35*sin(r*uEye.z*6.28);col=mix(vec3(.72,.69,.62)*(.9+.2*med),col,ir);col=mix(col,uC[5]*.18,smoothstep(.10,.0,abs(r-.84)));col=mix(col,vec3(.006),pu);ro=.045;h=0.;tr=.1;em=uEye.w*ir*(1.-pu)*(.6+.4*fib);ec=uC[5];
 }else if(C==16){/* fur: the colour of the skin it stands on, dark below, pale at the ends; vK.r runs along the hair */
  col=mix(uC[0],uC[1],sh*uAx.x);col=mix(col,uC[2],(1.-smoothstep(uAx.y-.45,uAx.y-.45+uAx.z*1.6+.02,st.y+.06*big))*uAx.x);col*=1.+.22*med;col=mix(col,uC[3],m0*.92);col=mix(col,uC[4],m1*.92);float k1=h3(vec3(floor(P*90.))).x;col*=mix(.34,1.18,smoothstep(-.05,.75,al))*(.82+.36*k1);col=mix(col,col*1.5+uC[2]*.06,smoothstep(.72,1.,al)*.55);ro=.62-.12*al;tr=.25+.5*al;h=.0004*al;
 }else if(C==17){/* a feather: st.x along, st.y across */
  float a=(st.y-.5)*2.;col=mix(uC[0],uC[1],.45+.4*med);col=mix(col,uC[2],.30*smoothstep(.35,.0,st.x));float br=bd(st.x*max(3.,uPat[0].y*.55)+.10*med+.25*abs(a),.52)*step(.5,uPat[0].x)*uPat[0].z;col=mix(col,uC[3],br*.9);float tip=smoothstep(.80,.93,st.x+.10*(1.-abs(a)));col=mix(col,uPat[1].x>.5?uC[4]:uC[3],tip*.85);float bb=.5+.5*sin((st.x*1.6-abs(a)*.8)*210.);col*=.80+.24*bb+.14*med;float sp=smoothstep(.06,.03,abs(fract(st.x*7.+a*.6+h1(3.))-.5))*step(.66,vn(vec3(st.x*9.,a*2.,uSeed)))*smoothstep(.3,.8,abs(a));col*=1.-.55*sp;float sf=exp(-pow(a/.09,2.));col=mix(col,mix(uC[4],vec3(.72,.62,.46),.6),sf*.8);h=.0011*sf+.0003*bb;tr=(.35+.4*abs(a))*(1.-sf);ro=.50-.1*sf;
 }else if(C==18){/* the wing of a moth or a butterfly: st.x out along it, st.y from its front edge to its back */
  vec2 u=st;float wob=.035*fb(vec3(u*6.,uSeed),3)+.018*sin(u.x*31.+uSeed*9.);float n=2.+floor(uPat[0].y*.28);float dd=1.-pow(1.-smoothstep(.0,1.,max(u.x,u.y*.92)),1.);float e=max(u.x,smoothstep(.0,1.,u.y)*.98)+wob;col=mix(uC[1],uC[0],smoothstep(.02,.38,e+.08*med));col=mix(col,uC[2],smoothstep(.35,.75,e)*.35);
  float bnd=ed(sin((e*n+.12*sin(u.y*9.+uSeed*5.))*2.*PI)*.5-.12,.72)*smoothstep(.10,.22,e);col=mix(col,uC[3],bnd*(.35+.6*uPat[0].z)*step(.5,uPat[0].x));if(uPat[1].x>.5)col=mix(col,uC[4],m1*.8);
  float ey=0.;vec2 c0=vec2(.62+.10*h1(1.7),.46+.12*h1(2.9)),c1=vec2(.30+.08*h1(4.1),.70+.08*h1(5.3));for(int i=0;i<2;i++){vec2 c=i==0?c0:c1;float R=(i==0?.150+.05*h1(7.1):.085+.04*h1(8.3));if(i==1&&h1(9.7)<.4)continue;vec2 q2=(u-c)*vec2(1.25,1.)/R;float r=length(q2)+.03*vn(vec3(u*30.,2.));if(r<1.15){vec3 o=uC[3];o=mix(o,uC[4],ed((.86-r),.95));o=mix(o,uC[3]*.5,ed(.66-r,.95));o=mix(o,uC[5],ed(.50-r,.95));o=mix(o,vec3(.012,.010,.016),ed(.32-r,.95));float gl=ed(.10-length(q2-vec2(-.12,-.14)),.9);o=mix(o,vec3(.95),gl);col=mix(col,o,ed(1.02-r,.9));ey=max(ey,ed(.50-r,.9)*(1.-ed(.32-r,.9))+gl);}}
  float hm=smoothstep(.925,.955,e);col=mix(col,mix(uC[4],uC[3],step(.5,fract(u.x*9.+u.y*15.))),hm*.85);float vx=abs(fract(u.y*6.+.25*sin(u.x*3.))-.5);float ve=smoothstep(.055,.0,abs(vx-.5+.44))*smoothstep(.02,.2,u.x);h=.0010*ve;col*=1.-.22*ve;float pw=h3(vec3(u*vec2(420.,300.),uSeed)).x;col*=.80+.38*pw;tr=.30+.25*(1.-ve);ro=.72;h+=.00012*pw;if(uGlo.x==6.||uGlo.x==7.||uGlo.x==1.){em=ey*uGlo.z;ec=uC[6];}else if(uGlo.x==9.||uGlo.x==5.)em=hm*uGlo.z*.8;
 }else if(C==3){/* tooth */float s=st.x;col=mix(vec3(.55,.42,.27),vec3(.86,.81,.68),smoothstep(0.,.55,s));col=mix(col,vec3(.9,.9,.85),smoothstep(.7,1.,s)*.6);col*=.92+.16*fine;h=.0006*vn(vec3(st.y*20.,s*2.,1.));ro=.26;tr=.45;
 }else if(C==4){/* gum */col=mix(vec3(.30,.07,.07),uC[4]*.6,.25)*(1.+.35*med);h=.0012*fine;ro=.24;tr=.5;
 }else if(C==5){/* horn */float s=st.x;col=mix(uC[1]*.6,uC[4],smoothstep(.15,.95,s));col*=.8+.3*vn(vec3(st.y*18.,s*3.,2.))+.12*fine;h=.0011*bd(s*24.+.3*med,.6);col*=1.-.25*bd(s*24.+.3*med,.5);ro=.34;tr=.15;
 }else if(C==6){/* lamp */col=uC[6];em=(.75+.25*med)*(.55+.45*smoothstep(.0,.6,st.x));ro=.2;tr=.9;
 }else if(C==8||C==12){/* hair, feelers */col=mix(uC[1],uC[4],st.x);col*=.92+.12*bd(st.x*uFin.x*1.4,.4);h=.0003*bd(st.x*uFin.x*1.4,.4);tr=.45;ro=.36;em+=uGlo.x==9.?smoothstep(.75,.98,st.x)*uGlo.z:0.;
 }else if(C==11){col=uC[4];float f=abs(vn(P*60.));col*=.8+.5*f;ro=.06;tr=.8;
 }else if(C==13){float v1=exp(-pow(abs(st.x-.5)/.03,2.)),v2=exp(-pow((abs(fract(st.y*9.-abs(st.x-.5)*3.)-.5)-.0)/.09,2.));col=mix(uC[0],uC[1],.5+.5*med);col=mix(col,uC[4],max(v1,v2*.6));col=mix(col,uC[3],smoothstep(.55,.9,fb(p0*1.7,3)+.35*st.y));h=.0016*max(v1,v2);tr=.7;ro=.42;
 }else{/* iron */float ru=smoothstep(-.05,.35,fb(p0*1.4,4)+.3*fine);col=mix(uC[4],vec3(.30,.125,.055)*(1.+.5*fine),ru);h=.0016*ru*(.5+fine);ro=.34+.5*ru;tr=0.;}
 /* light of its own */int G=int(uGlo.x);if(G>0&&(C==0||C==1||C==7||C==9||C==10||C==14||C==16)){float n=uGlo.y,g=0.;float bodyish=C==1||C==14?0.:1.;
  if(G==1){float x=st.x*n;float d=length(vec2((fract(x)-.5)/n*1.,(st.y-.46-.03*sin(st.x*5.))*.30));g=smoothstep(.0085,.0035,d)*step(.06,st.x)*step(st.x,.95)*bodyish;}/* a lit row down the side */
  else if(G==2){vec3 v=vo(P*n,.95);g=smoothstep(.13*(.4+v.z),.03,v.x)*(.4+.6*v.z);}/* stars */
  else if(G==3){vec3 v=vo(P*vec3(1.,1.,.4)*n,.5);g=smoothstep(.25,.08,v.x)*smoothstep(.34,.16,st.y)*bodyish;}/* a lit belly */
  else if(G==4){vec3 w=P*n*.55+2.;w+=.5*vec3(fb(w,2),fb(w+7.,2),fb(w+13.,2));float v=fb(w,3),v2=fb(w*2.7+4.,3);float a=pow(1.-min(1.,abs(v)*9.),4.);g=max(a,.55*pow(1.-min(1.,abs(v2)*8.),5.)*smoothstep(.55,.0,abs(v)));}/* veins */
  else if(G==5){g=(C==1||C==14)?smoothstep(.86,1.,st.y):0.;}/* hems */
  else if(G==6)g=m0;/* its marks */else if(G==7){g=smoothstep(.10,.03,abs(fract(st.x*n)-.5))*bodyish;}/* rings */
  else if(G==8){float a=max(smoothstep(.03,.0,abs(st.y-.40)),smoothstep(.02,.0,abs(st.y-.62)))*bodyish;g=a;}/* two lines */
  else if(G==10)g=m1;else if(G==11){float q=st.x*uFin.x;g=(C==1)?exp(-pow((1.-abs(fract(q)-.5)*2.)/.12,2.)):0.;}/* the rays of its fins */
  else if(G==12){vec2 c;vec2 v=vo2(vec2(st.x*n*.6,st.y*n*.3),.0,c);float on=step(.45,h3(vec3(c,uSeed+7.)).x);g=smoothstep(.36,.26,max(abs(fract(st.x*n*.6)-.5),abs(fract(st.y*n*.3)-.5)))*on*bodyish;}/* windows, some lit */
  g*=uGlo.z;em=max(em,g);col=mix(col,ec*.9+.05,g*.65);}
 /* what lies on it */col=mix(col,vec3(.40,.38,.31),uSur.z*smoothstep(.25,.95,N.y)*smoothstep(-.25,.45,fine+med)*.8);col*=mix(1.,.5+.5*ao,.35);
 if(em>.01)col=mix(col,ec,min(1.,em)*.8);
 /* how long a texel is on the animal, both ways: the next pass makes bumps of the heights */vec3 px=dFdx(vP),py=dFdy(vP);
 o0=vec4(pow(clamp(col,0.,1.),vec3(1./2.2)),clamp(em,0.,1.));o1=vec4(clamp(ro,.03,1.),clamp(tr,0.,1.),uRel.w*0.,1.);o2=vec4(h*64.,max(length(px),1e-6)*64.,max(length(py),1e-6)*64.,1.);}`;
/** second pass: heights become a normal map, and every piece grows a little over its own edge. rg = normal, b = roughness, a = light through */
export const LAY_FRAG = /*glsl*/`precision highp float;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;uniform sampler2D a,b,k;uniform float uB;
void main(){ivec2 m=textureSize(a,0)-1,p=ivec2(gl_FragCoord.xy);vec4 C=texelFetch(k,p,0);if(C.a<.5){bool hit=false;for(int q=1;q<9&&!hit;q++)for(int i=0;i<8;i++){vec2 d=vec2(cos(float(i)*.7854),sin(float(i)*.7854));ivec2 t=clamp(p+ivec2(round(d*float(q))),ivec2(0),m);vec4 e=texelFetch(k,t,0);if(e.a>.5){p=t;C=e;hit=true;break;}}if(!hit){/* far from anything painted: the mean of what is painted round about, from the smaller copies. Skins thinned out for the distance reach over places like this */vec2 w=(vec2(p)+.5)/vec2(m+1);for(int l=3;l<12;l++){vec4 e=textureLod(b,w,float(l));if(e.a>.04){vec4 c=textureLod(a,w,float(l))/e.a;o0=vec4(c.rgb,c.a*.6);o1=vec4(.5,.5,e.rg/e.a);return;}}o0=vec4(.3,.3,.3,0.);o1=vec4(.5,.5,.5,.2);return;}}
 vec4 L=texelFetch(k,clamp(p-ivec2(1,0),ivec2(0),m),0),R=texelFetch(k,clamp(p+ivec2(1,0),ivec2(0),m),0),D=texelFetch(k,clamp(p-ivec2(0,1),ivec2(0),m),0),U=texelFetch(k,clamp(p+ivec2(0,1),ivec2(0),m),0);
 float gx=((R.a>.5?R.r:C.r)-(L.a>.5?L.r:C.r))/max(1.,step(.5,R.a)+step(.5,L.a)),gy=((U.a>.5?U.r:C.r)-(D.a>.5?D.r:C.r))/max(1.,step(.5,U.a)+step(.5,D.a));vec2 g=-vec2(gx/C.g,gy/C.b)*uB;float l=length(g);g*=min(1.,1.5/max(l,1e-5));vec3 n=normalize(vec3(g,1.));vec4 q=texelFetch(b,p,0);o0=texelFetch(a,p,0);o1=vec4(n.xy*.5+.5,q.r,q.g);}`;
export const PATS = ['', 'spot', 'rosette', 'band', 'line', 'net', 'marble', 'mackerel', 'eyes', 'tiger', 'maze', 'freckle', 'fade', 'gingham', 'lace', 'china', 'wood', 'patch', 'stitch', 'news', 'saddle', 'ring', 'streak', 'barber', 'damask', 'chevron', 'tartan', 'dice', 'moire', 'crackle', 'drip', 'tort'];
export const RELS = ['', 'scale', 'shagreen', 'wart', 'wrinkle', 'plate', 'knit', 'quilt', 'barnacle', 'rib', 'glaze', 'grain', 'bead', 'fur', 'wax', 'facet', 'plume', 'crumple'];
export const GLOWS = ['', 'row', 'stars', 'belly', 'veins', 'hem', 'marks', 'rings', 'lines', 'tips', 'marks2', 'rays', 'windows'];
export const PUPILS = ['round', 'slot', 'slit', 'wave', 'square', 'ring', 'star'];
