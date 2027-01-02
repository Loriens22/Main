import * as THREE from 'three';
/** What a level, wet surface gives back. The picture of the moment before is kept at half size with the distance of every dot in it; a ray that leaves the water looks for the first thing it meets in there, and only where it finds nothing does the surface fall back on the painted outline of the city. */
export const mirror = { /** how many more pictures are wanted: every water that is drawn asks again */ want: 0, k: { value: 0 }, t: { value: null as THREE.Texture | null }, vp: { value: new THREE.Matrix4() }, org: new THREE.Vector3(), rt: null as THREE.WebGLRenderTarget | null };
export const mirrorUniforms = () => ({ uMrK: mirror.k, uMr: mirror.t, uMrVP: mirror.vp });
export const mirrorAsk = () => { mirror.want = 4; };
export const MIRROR = /*glsl*/`uniform float uMrK;uniform highp sampler2D uMr;uniform highp mat4 uMrVP;
vec4 mirrorAt(vec3 o,vec3 r,float j){if(uMrK<.5)return vec4(0.);ivec2 sz=textureSize(uMr,0);vec2 fs=vec2(sz);float t=.22+.2*j,pt=0.;vec2 u=vec2(0.);bool hit=false;
for(int i=0;i<26;i++){vec4 c=uMrVP*vec4(o+r*t,1.);if(c.w<.05)return vec4(0.);u=c.xy/c.w*.5+.5;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)return vec4(0.);float z=texelFetch(uMr,ivec2(u*fs),0).a,d=c.w-z;
if(d>0.&&d<(t-pt)*1.35+.25){float a=pt,b=t;for(int k=0;k<6;k++){float m=(a+b)*.5;vec4 q=uMrVP*vec4(o+r*m,1.);vec2 v=q.xy/q.w*.5+.5;float e=q.w-texelFetch(uMr,ivec2(v*fs),0).a;if(e>0.){b=m;u=v;}else a=m;}
/* something near that merely stands in front is no mirror image */vec4 q=uMrVP*vec4(o+r*b,1.);float e=q.w-texelFetch(uMr,ivec2(u*fs),0).a;if(e<.35+b*.06){hit=true;t=b;break;}}
pt=t;t=t*1.36+.06;}
if(!hit){/* nothing in the way: the sky itself, if it is in the picture */vec4 c=uMrVP*vec4(r,0.);if(c.w<=0.)return vec4(0.);u=c.xy/c.w*.5+.5;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.||texelFetch(uMr,ivec2(u*fs),0).a<1400.)return vec4(0.);}
vec2 b=min(u,1.-u);float f=smoothstep(0.,.07,b.x)*smoothstep(0.,.10,b.y);vec2 px=1./fs;vec3 s=textureLod(uMr,u,0.).rgb*.4+(textureLod(uMr,u+vec2(0.,px.y*1.5),0.).rgb+textureLod(uMr,u-vec2(0.,px.y*1.5),0.).rgb)*.3;return vec4(s,f);}
`;
/** the pass that keeps the picture */
export const KEEP = `varying vec2 v;uniform sampler2D t,d;uniform vec2 c;void main(){vec3 a=texture2D(t,v).rgb;if(!(dot(abs(a),vec3(1.))<1e6))a=vec3(0.);float z=texture2D(d,v).r;gl_FragColor=vec4(min(a,vec3(40.)),SKY(z)?60000.:min(c.x/(NZ(z)+c.y),60000.));}`;
