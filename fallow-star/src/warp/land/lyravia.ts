import * as THREE from 'three';
import type { World } from '../../space/surface';
import { land, cover, danger } from './lyramap';
/** what the ground shader of Lyravia is told every frame: footprints that glow (x, z, strength, reach), night, season, time */
export const LY = { uStep: { value: Array.from({ length: 14 }, () => new THREE.Vector4(0, 0, 0, 1)) }, uNt: { value: 0 }, uSeas: { value: .5 }, uLt: { value: 0 }, uSty: { value: 0 }, uBs: { value: 0 } };
export const LYRAVIA: World = {
  macro: { g: 'upland', s: 900, k: .30, cs: 260, ck: .8, st: ['7a4a44', 'e0a88c'] }, layers: ['ly_pink', 'ly_teal', 'ly_rock', 'ly_silt'], scale: [3.4, 2.7, 6, 3.2], tint: [[1.18, 1.0, 1.02], [1.05, 1.05, 1.05], [1.05, .98, .98], [1, 1, 1]], h: land, splat: (x, z, h, ny, w) => cover(x, z, h, ny, w), danger, land: async s => (await import('./lyraland')).lyraLand(s),
  atmo: { Rg: 7100e3, H: 62e3, HR: 8600, betaR: [2.9e-6, 1.42e-5, 2.5e-5], HM: 2600, betaM: [1.6e-6, 6.6e-6, 6.2e-6], absorb: [2.6, 1.05, 1.12], g: .42, sun: [21, 18.4, 16.4], sunSize: .0001, ground: [.55, .26, .28], cloud: { cover: .22, base: 1250, top: 1520, dens: 3, col: [1, .985, .98], scale: 2.7, speed: 7 }, stars: 1, night: [.026, .014, .062], day: [.20, 1.20, .96, .20, .58, 1.16] },
  fog: [.00007, .0011], rocks: [['rock', 5, 60, .05, .35], ['rock', 26, 260, .3, 1.7]], air: 'ok', dust: [.86, .42, .46], tri: .80, rough: .95, sample: ['Petal-crust soil', 'Halcite shard', 'Rust-bed silica'], snd: ['wind', .10],
  pars: 'uniform vec4 uStep[14];uniform float uNt,uSeas,uLt,uSty,uBs;vec3 gGl=vec3(0.);',
  uni: LY,
  after: `{float nA=texture(gA,vec3(WP.xz*.0031+.2,1.)).a,nB=texture(gA,vec3(WP.zx*.0127,0.)).a;float se=smoothstep(.25,.75,uSeas+(nA-.5)*.9);
    /* the red-dwarf seasons: pigments move from salmon to magenta and back, never everywhere at once */ vec3 pk=mix(vec3(1.06,.98,.92),vec3(.96,.86,1.12),se);diffuseColor.rgb*=mix(vec3(1.),pk,w[0]);float iB=smoothstep(860.,560.,length((WP.xz+vec2(60.,1720.))*vec2(.9,1.)));diffuseColor.rgb*=mix(vec3(1.),mix(vec3(1.02,.62,.86),vec3(.62,.44,.52),smoothstep(.985,.90,vWN.y)),iB*(1.-w[3]));{/* the steps of the bowl and the hills go on being seen when the mesh is too coarse to have them */ float S=mix(1.5,1.35,iB),q=(WP.y+uBs)/S,f=fract(q),fw=max(fwidth(q),1e-4);float ln=smoothstep(.50-fw,.62+fw,f)*smoothstep(1.02,.94-fw*.5,f);ln=mix(ln,.42,smoothstep(.45,1.4,fw));float sl=smoothstep(.995,.95,vWN.y)*smoothstep(26.,70.,dist)*max(iB,smoothstep(820.,1050.,WP.x)*.8);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.60,.12,.29)*(.6+.8*nB),iB*.55*smoothstep(50.,170.,dist)*(1.-w[3])*smoothstep(.3,.6,nA+.1));diffuseColor.rgb*=1.-ln*sl*.62*(1.-w[3]);}
    /* blue mats on the teal, straw patches in the pink */ float bl=smoothstep(.52,.66,nB+(nA-.5)*.6)*w[1];diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(1.1,1.35,1.75)+vec3(.02,.05,.08),bl*.6);diffuseColor.rgb*=mix(1.,.62+.76*nB,.55);
    float gm=smoothstep(.02,.16,AA.g-AA.r)*smoothstep(.22,.55,AA.g)*(1.-smoothstep(25.,140.,dist));gGl=vec3(.10,.95,.85)*gm*uNt*.9*(.55+.45*sin(uLt*.7+WP.x*.35+WP.z*.27))*(.35+.65*w[1]);
    /* where something has trodden, the mat lights up and fades from the middle outwards */ for(int i=0;i<14;i++){vec4 q=uStep[i];if(q.z<.01)continue;float d=length(WP.xz-q.xy),e=q.w*(1.35-q.z);float r=exp(-pow((d-e*.72)/(.10+e*.22),2.))+exp(-d*d*9.)*q.z;gGl+=mix(vec3(1.,.36,.62),vec3(.16,1.,.86),clamp(w[1]+.35,0.,1.))*r*q.z*q.z*(.10+uNt*.9)*(.35+1.3*AA.a);}}`,
  glow: 'totalEmissiveRadiance+=gGl;',
};
