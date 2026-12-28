/** what one sees when looking from a place in the city in some direction: haze, the light above, the outline of the houses */
export const CITY_SKY = /*glsl*/`vec3 cityUp(vec3 p){vec3 q=p-uArk.xyz;/* on the leaning band up is towards its own middle line */float t=dot(q,uArkM);vec3 b=q-t*uArkM;float l=length(b);if(abs(t)<175.&&abs(l-4350.)<110.)return -b/l;q-=dot(q,uArkX.xyz)*uArkX.xyz;return length(q)>60.?-normalize(q):-uArkO;}
vec3 citySun(vec3 up){vec3 k=uArkX.xyz,o=normalize(k*dot(up,k)-up);float c=dot(uArkO,o),s=dot(k,cross(uArkO,o));vec3 v=uArkD;return v*c+cross(k,v)*s+k*dot(k,v)*(1.-c);}
vec3 citySee(vec3 r,vec3 up,float s,float soft){float u=dot(r,up);float az=atan(dot(r,uArkX.xyz),dot(r,cross(up,uArkX.xyz)));vec3 sky=uArkA.rgb*mix(1.15,1.75,smoothstep(-.1,.7,u));float k=az*7.3+s*3.,i=floor(k),h=.05+.42*m1(vec2(i,floor(s*9.)))*m1(vec2(i,3.7)),k2=az*17.+s*5.,i2=floor(k2),h2=.03+.22*m1(vec2(i2,floor(s*5.)+7.));float a=smoothstep(h+soft,h-soft,u),b=smoothstep(h2+soft,h2-soft,u);
 float t1=.42+.5*m1(vec2(i,9.)),t2=.30+.45*m1(vec2(i2,5.));float win=.82+.18*step(.5,fract(u*46.+i))*(1.-min(1.,soft*30.));vec3 w=uArkA.rgb*vec3(.98,1.,1.01);vec3 c=mix(sky,w*t1*win,a*.92);c=mix(c,w*t2,b*.95);c=mix(c,uArkA.rgb*.34,smoothstep(.0,-.05,u));
 /* lamps in those houses when it is dark */ c+=uNi*vec3(1.,.78,.5)*.22*max(a,b)*step(.8,m1(floor(vec2(az*160.,u*90.))));return c;}
`;
