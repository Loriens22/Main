import * as THREE from 'three';
import { G } from '../../core/globals';
import { SKY_U } from './cumuli';
/** THE DOOR. A round dark thing three hundred metres in radius that stands in the sky over the sea, and over the cloud. Rings of light lie one behind the other in it as if one looked down a well; the nearer one comes the more of the other side can be seen at the bottom */
export class DarkDoor {
  mesh: THREE.Mesh; private mat: THREE.ShaderMaterial;
  constructor() {
    const g = new THREE.CircleGeometry(1.012, 128); this.mat = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, side: THREE.DoubleSide, toneMapped: false, uniforms: { ...SKY_U, uOrg: G.uOrg }, vertexShader: `uniform vec3 uDo,uDx,uDy;uniform vec4 uDr;uniform vec3 uOrg;out vec2 p;out vec3 w;void main(){p=position.xy;w=uDo+(uDx*p.x+uDy*p.y)*uDr.x;gl_Position=projectionMatrix*viewMatrix*vec4(w-uOrg,1.);}`,
      fragmentShader: `precision highp sampler3D;layout(location=0) out vec4 o0;in vec2 p;in vec3 w;uniform sampler3D uL;uniform float uSide,uDt;uniform vec3 uDn,uDx,uDy,uCam,uAh,uAz;uniform vec4 uDr;float sm(float a,float b,float x){float t=clamp((x-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}
      void main(){float r=length(p);if(r>1.012)discard;vec3 V=w-uCam;float ds=length(V);V/=ds;float n=max(abs(dot(V,uDn)),.12);vec2 sl=vec2(dot(V,uDx),dot(V,uDy))/n;
        float cr=step(.5,uSide),aw=uDr.w,nr=sm(1500.,120.,ds);vec3 a=mix(vec3(.004,.030,.040),vec3(.0022,.0105,.034),cr);/* the air in front of it */
        vec3 S=mix(a*.5,a*1.5,sm(.2,1.,r));vec3 lt=mix(vec3(.35,1.05,1.12),vec3(1.25,1.02,.82),cr),far=mix(vec3(1.10,.80,.86),vec3(.12,.62,.86),cr);float T=1.;
        /* rings down the well: each deeper one is smaller, dimmer and turns the other way */ for(int i=0;i<9;i++){float k=float(i),z=(.10+k*.26+k*k*.05);vec2 q=p+sl*z*.36;float R=.955-.012*k,l=length(q);if(i>0&&l>R+.09)continue;vec2 d=q/max(l,.001);float tw=uDt*.010*(mod(k,2.)<.5?1.:-1.)*(1.+k*.3);d=vec2(d.x*cos(tw)-d.y*sin(tw),d.x*sin(tw)+d.y*cos(tw));float f=texture(uL,vec3(d*.8+k*.17,l*1.6+k*.31)).r,g=texture(uL,vec3(d*2.3,l*4.+k*.7)).g;float e=abs(l-R+.05*(f-.5));float ln=exp(-e*mix(70.,34.,sm(0.,8.,k)))*(.35+.9*g)*sm(.25,.62,f);
          float dim=exp(-k*.46)*(.05+.95*max(nr,aw));S+=mix(lt,far,sm(1.,8.,k))*ln*dim*.55*uDr.z;/* veils between them */S+=mix(lt,far,sm(2.,8.,k))*sm(.45,.95,f)*sm(R,R*.2,abs(l-R*.55))*.010*dim*(1.+3.*aw);}
        /* specks that hang in it */ {vec2 q=(p+sl*.9)*23.;vec2 c=floor(q),fr=fract(q)-.5;float h=fract(sin(dot(c,vec2(12.98,78.23)))*43758.5);vec2 o=(vec2(h,fract(h*91.7))-.5)*.7;float s=sm(.10,.0,length(fr-o))*step(.86,h);S+=lt*s*(.10+.5*nr)*(.6+.4*sin(uDt*(1.+3.*h)+h*50.));}
        /* the bottom of it: light from the other side */ {vec2 q=p+sl*1.55;float l=length(q);S+=far*(exp(-l*l*9.)*(.55*nr*nr+1.6*aw)+exp(-l*l*2.2)*.16*aw);}
        /* its edge: bent light, brightest where it is thinnest */ S+=lt*(pow(sm(.72,1.,r),4.)*mix(.30,.50,cr)+pow(sm(.955,1.,r),2.)*mix(1.5,1.0,cr))*uDr.z*(.75+.25*aw);
        float hz=exp(-ds/42000.);o0=vec4(mix(mix(uAh,uAz,.35),S,hz),1.);if(!(dot(o0.rgb,vec3(1.))<1e4))o0=vec4(0.,0.,0.,1.);}` });
    this.mesh = new THREE.Mesh(g, this.mat); this.mesh.frustumCulled = false; this.mesh.name = 'door'; this.mesh.castShadow = this.mesh.receiveShadow = false; this.mesh.userData.keep = true;
  }
  dispose() { this.mesh.removeFromParent(); this.mesh.geometry.dispose(); this.mat.dispose(); }
}
