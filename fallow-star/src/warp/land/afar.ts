/** Land seen from the air. On foot the haze ends the view after a kilometre or two; from a pod one looks down on a hundred. The ground out there is a coarse sheet, so everything smaller than its cells is worked out for each point of the picture:
 *  folds and wrinkles at all sizes down to that of a pixel, and where the lowest ground lies under brine or water. None of this runs while the eye is near the ground. */
export const AFAR = /*glsl*/`vec2 afG(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);float a=fract((q.x+q.y)*q.z)*6.2831853;return vec2(cos(a),sin(a));}
/* gradient noise about 0, with its slope */
vec3 afN(vec2 p){vec2 i=floor(p),f=p-i,u=f*f*f*(f*(f*6.-15.)+10.),d=30.*f*f*(f*(f-2.)+1.);vec2 ga=afG(i),gb=afG(i+vec2(1,0)),gc=afG(i+vec2(0,1)),gd=afG(i+vec2(1,1));float a=dot(ga,f),b=dot(gb,f-vec2(1,0)),c=dot(gc,f-vec2(0,1)),e=dot(gd,f-vec2(1,1));
  return vec3(a+u.x*(b-a)+u.y*(c-a)+u.x*u.y*(a-b-c+e),ga+u.x*(gb-ga)+u.y*(gc-ga)+u.x*u.y*(ga-gb-gc+gd)+d*(u.yx*(a-b-c+e)+vec2(b,c)-a));}
/* how the ground folds: slope in xy, height about 0 in z, broad patches about 0 in w. sz: size of the widest fold in metres, st: how long the folds are drawn out, fp: size of a pixel on the ground */
vec4 afar(vec2 p,float sz,float st,float fp){vec3 q=afN(p/(sz*5.1)+3.7),q1=afN(p/(sz*3.3)+19.2);vec2 W=p+vec2(q.x,q1.x)*sz*2.2;vec2 s=vec2(0.);float h=0.,f=1./sz,a=1.;vec2 k2=vec2(1./st,1.);mat2 M=mat2(.94,.342,-.342,.94);
  for(int i=0;i<8;i++){float k=smoothstep(.55,.16,fp*f);if(k<=0.)break;vec3 n=afN(M*W*f*k2+float(i)*7.3);float v=n.x*1.7,rd=1.-abs(v);vec2 g=(-1.7*sign(v)*smoothstep(0.,.07,abs(v))*(n.yz*k2))*M;s+=g*k*(i<2?.7:1.);h+=(rd-.62)*a*k;a*=.55;f*=1.97;W+=(q.yz*.12+n.yz*.16)/f;M=mat2(.83,-.558,.558,.83)*M;k2=mix(k2,vec2(1.),.28);}
  return vec4(s,h,q.x*.62+q1.x*.5);}`;
/** what a world gives to have land beyond the detailed square */
export interface Wide { /** height out there; only broad shapes, a cell is a few hundred metres */ h: (x: number, z: number) => number; /** cells round and outwards */ grid: [number, number]; }
