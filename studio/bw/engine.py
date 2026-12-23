"""Blockworld renderer v2 (branch studio-v2): texture array (face decals, signs, detail textures), styled captions, grade per style.
Blockworld renderer. Based on the Soni Prompts roblox-story-shorts engine (see studio/skills/third_party/roblox_story_shorts/CREDITS.md).
Y up, right handed. Changes: lazy moderngl import, bigger instance buffers, font search path, caption toggle."""
import os,sys,random,subprocess as sp,collections,json,bisect,time

import numpy as np
from math import sin,cos,pi,tan,sqrt,atan2,exp
from functools import lru_cache
from contextlib import contextmanager
from PIL import Image,ImageFont,ImageDraw,ImageFilter
V=lambda *a:np.array(a,'f')
def unit(v):return v/(np.linalg.norm(v)+1.e-9)
def lim(f):return max(0.,min(1.,f))
def smooth(t):
 t=lim(t);return t*t*(3-2*t)
def mix(a,b,t):return np.array(a)*(1-t)+np.array(b)*t
def view(eye,at):
 z=unit(np.array(eye)-at);x=unit(np.cross((0.,1.,0.),z));y=np.cross(z,x)
 q=np.eye(4);q[:3,:3]=[x,y,z];q[:3,3]=-q[:3,:3]@eye
 return q
@lru_cache(1024)
def rot(ay=0,ax=0,az=0):
 a,b,c,d,e,f=cos(ay),sin(ay),cos(ax),sin(ax),cos(az),sin(az)
 return V((a*e+b*d*f,-a*f+b*d*e,b*c),(c*f,c*e,-d),(-b*e+a*d*f,b*f+a*d*e,a*c))
@lru_cache(None)
def color(h):
 if type(h)!=str:return h
 return tuple(i/255 for i in bytes.fromhex(h))
FX=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fx.json')))   # particle types + model sources (data)
FX_MODELS=FX.get('models',{})
STRIDE=84   # bytes per instance: ori3 sz3 X3 Y3 Z3 tint4 lay1 flag1
LAYERS={}   # texture name -> layer in the texture array (filled by tex.py before worlds are built)
def layer(name):
 return float(LAYERS.get(name,-1)) if isinstance(name,str) else float(name)
class Batch:
 def __init__(self):
  self.data=collections.defaultdict(list);self.o=V(0,0,0);self.r=rot();self.s=1;self.m=-1.;self.f=0.;self.spots=[]
 @contextmanager
 def flag(self,v):
  '''Instance flag for every part drawn inside: 1 = character (rim light, outline mask), 2+r = floor with reflectivity r (0..1).'''
  a=self.f;self.f=float(v)
  try:yield
  finally:self.f=a
 def spot(self,kind,x,y,z,**kw):
  '''Particle source in local pose space (smoke from a chimney, embers from a candle). kind = a particle type (fx.json).'''
  p=self.o+self.r@V(x*self.s,y*self.s,z*self.s);self.spots.append(dict(kw,type=kind,at=[float(v) for v in p]))
 @contextmanager
 def mat(self,name):
  '''Detail texture (wood, brick, plaster...) for every part drawn inside this block.'''
  a=self.m;self.m=layer(name)
  try:yield
  finally:self.m=a
 @contextmanager
 def pose(self,x=0,y=0,z=0,yaw=0,ax=0,az=0,scale=1):
  a,b,c=self.o,self.r,self.s
  self.o=a+b@V(x*c,y*c,z*c);self.r=b@rot(yaw,ax,az);self.s*=scale
  try:yield
  finally:self.o,self.r,self.s=a,b,c
 def put(self,k,x,y,z,w,h,d,col,glow=0,yaw=0,ax=0,az=0,tex=None):
  r,s=self.r,self.s;p=self.o+r@V(x*s,y*s,z*s)
  if yaw or ax or az:r=r@rot(yaw,ax,az)
  self.data[k].append((*p,w*s,h*s,d*s,*r[:,0],*r[:,1],*r[:,2],*color(col),glow,self.m if tex is None else layer(tex),self.f))
 def b(self,*a,**kw):self.put('box',*a,**kw)
 def s_(self,*a,**kw):self.put('soft',*a,**kw)
 def q(self,*a,**kw):self.put('cube',*a,**kw)
 def ball(self,*a,**kw):self.put('ball',*a,**kw)
 def cyl(self,*a,**kw):self.put('cyl',*a,**kw)
 def cone(self,*a,**kw):self.put('cone',*a,**kw)
 def star(self,*a,**kw):self.put('star',*a,**kw)
 def model(self,name,x,y,z,s=1.,col='ffffff',glow=0,yaw=0,ax=0,az=0):
  '''A CC0 3D model from kit/models.py ('pack/name'), uniform scale s, base on y.'''
  self.put('m:'+name,x,y,z,s,s,s,col,glow,yaw,ax,az,tex=-1)
  for key,fx in FX_MODELS.items():   # data-driven particle sources on models (fx.json "models")
   if key in name:
    with self.pose(x,y,z,yaw,ax,az,scale=s):self.spot(fx['type'],*fx.get('off',(0,1,0)),**{k:v for k,v in fx.items() if k not in('type','off')})
 def decal(self,x,y,z,w,h,name,col='ffffff',glow=0,yaw=0,ax=0,az=0):
  '''Flat textured card facing +Z (faces, signs, prints). Alpha-cut.'''
  self.put('quad',x,y,z,w,h,.01,col,glow,yaw,ax,az,tex=name)
 def freeze(self):return {k:np.asarray(v,'f') for k,v in self.data.items() if len(v)}
def mesh(k):
 rows=[]
 def tri(a,b,c,ns=None):
  if ns is None:ns=[unit(np.cross(b-a,c-a))]*3
  rows.extend([(*q,*n)for q,n in zip([a,b,c],ns)])
 def quad(a,b,c,d):tri(a,b,c);tri(a,c,d)
 if k in ['box','cube']:
  # Edge bevels represented by face-offset directions in the vertex shader
  for i in range(3):
   for sign in (-1,1):
    n=np.eye(3)[i]*sign;u=np.roll(n,1);v=np.roll(n,2)
    for a,b in [(1,1),(-1,1),(-1,-1),(1,1),(-1,-1),(1,-1)]:rows.append((*((n+u*a+v*b)*.5),*n))
    if k=='cube':continue
    for j in (-1,1):
     for f,g in [(1,n),(-1,n),(-1,j*u),(1,n),(-1,j*u),(1,j*u)]:rows.append((*((n+j*u+f*v)*.5),*g))
  if k=='box':
   for i in (-1,1):
    for j in (-1,1):
     for l in (-1,1):
      for n in np.diag([i,j,l]):rows.append((i*.5,j*.5,l*.5,*n))
 if k in ['cyl','cone','ball','star']:
  N={'star':10,'ball':12,'cyl':18,'cone':9}[k]
  for i in range(N):
   a=i*pi*2/N;b=(i+1)*pi*2/N
   if k=='star':
    def point(j,t):
     r=.5 if j%2==0 else .221
     return V(sin(t)*r,cos(t)*r,0)
    u=point(i,a);v=point(i+1,b);z=V(0,0,.5)
    tri(z,u+z,v+z);tri(-z,u-z,v-z);quad(u+z,u-z,v-z,v+z)
   if k=='ball':
    def sph(t,h):return V(cos(t)*cos(h),sin(h),sin(t)*cos(h))*.5
    for j in range(-4,4):
     u=j*pi/8;v=u+pi/8
     p=[sph(a,u),sph(a,v),sph(b,v),sph(b,u)]
     for idx in [(0,1,2),(0,2,3)]:
      ps=[p[r] for r in idx];n=unit(sum(ps));tri(*ps,[unit(n+.75*g) for g in ps])
   if k in ['cyl','cone']:
    y=V(0,.5,0);u=V(cos(a),0,sin(a))*.5;v=V(cos(b),0,sin(b))*.5
    tri(-y,u-y,v-y)
    if k=='cone':tri(u-y,y,v-y)
    else:quad(u-y,u+y,v+y,v-y);tri(y,v+y,u+y)
 if k=='soft':
  # subdivided cube, vertices packed toward the edges; the vertex shader rounds it per instance (exact normals)
  g=[.5*np.sign(t)*abs(t)**.55 for t in np.linspace(-1,1,11)]
  for i in range(3):
   for sign in (-1,1):
    n=np.eye(3)[i]*sign;u=np.roll(n,1);v=np.roll(n,2)
    for a in range(10):
     for c in range(10):
      P=[n*.5+u*g[a]+v*g[c],n*.5+u*g[a+1]+v*g[c],n*.5+u*g[a+1]+v*g[c+1],n*.5+u*g[a]+v*g[c+1]]
      if sign*np.dot(np.cross(u,v),n)<0:P=P[::-1]
      for idx in (0,1,2,0,2,3):rows.append((*P[idx],*n))
 if k=='quad':
  for a,b in [(1,1),(-1,1),(-1,-1),(1,1),(-1,-1),(1,-1)]:rows.append((a*.5,b*.5,0,0,0,1))
 if k=='peak':
  def hill(i,j):
   u=i*pi/11;v=j/9
   r=(1-v)*(.48+.07*cos(5*u)+.069*sin(8*u+.7)+.043*cos(13*u+3*v))
   return V(r*cos(u)+.138*v,v-.5+.12*sin(7*u+v)*sin(pi*v),r*sin(u)+.088*v)
  for i in range(22):
   for j in range(9):
    quad(hill(i,j),hill(i,j+1),hill(i+1,j+1),hill(i+1,j))
 a=np.array(rows,'f');return np.c_[a,np.ones((len(a),3),'f')]   # + vertex colour (white for primitives)
vs=r'''#version 330
in vec3 in_p,in_n,in_c,ori,sz,X,Y,Z;
in vec4 tint;
in float lay,flg;
out vec3 vc;
uniform mat4 vp, sunVP;
uniform int bevel;
uniform float roundness;
out vec3 wp,N,coord,lc;flat out vec3 dims;flat out float L;flat out float F;
out vec4 cc;
void main(){
 mat3 R=mat3(X,Y,Z);
 float b=bevel==1?min(.039,.084*min(sz.x,min(sz.y,sz.z))):0.;
 vec3 nn=in_n,lp=in_p*(sz-2.*b)+b*in_n;
 if(roundness>0.){float r=roundness*min(sz.x,min(sz.y,sz.z));vec3 q=in_p*sz,core=sz*.5-r,c=clamp(q,-core,core);nn=normalize(q-c+in_n*1e-5);lp=c+r*nn;}
 wp=ori+R*lp;
 N=R*nn;cc=tint;coord=in_p;dims=sz;L=lay;vc=in_c;F=flg;
 lc=(sunVP*vec4(wp,1.)).xyz*.5+.5;
 gl_Position=vp*vec4(wp,1.);
}'''
fs=r'''#version 330
in vec3 wp,N,coord,lc,vc;flat in vec3 dims;flat in float L;flat in float F;
in vec4 cc;
uniform vec3 eye,key,amb,sun,L0,C0,L1,C1,L2,C2,fog;
uniform vec3 PL[24],PC[24];uniform float PR[24];uniform int NL;
uniform float gloss,hdr;
uniform float mist,detail;
uniform int isquad;
uniform sampler2DShadow shadowTex;
uniform sampler2DArray atlas;
// look pass (all off by default = the old look): lamp term, surface detail, roughness, character rim, emissive, floor reflection
uniform float lampk,surf,bump,surfscale;
uniform int userough;uniform float RL[64];uniform float rplastic,rchar,rvar,speck;
uniform float rimk,rimpow;uniform vec3 rimc;
uniform float emitk,emitmask;
uniform int mirror;uniform float reflk;uniform sampler2D reflTex;uniform vec2 rsize;
layout(location=0) out vec4 px;
layout(location=1) out vec4 aux;
float hash(vec3 p){p=fract(p*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float fleck3(vec3 p){
 vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 vec2 a=vec2(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x));
 i.z+=1.;
 vec2 b=vec2(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x));
 return mix(mix(a.x,a.y,f.y),mix(b.x,b.y,f.y),f.z);
}
float fbm(vec3 p){return .5*fleck3(p)+.3*fleck3(p*2.03+17.1)+.2*fleck3(p*4.07+31.7);}
vec3 plight(vec3 pos,vec3 col,float R,vec3 n,vec3 v,float sh,float sk){
 // UE4-style windowed inverse-square point light + Blinn-Phong highlight (shininess/strength from gloss or roughness)
 vec3 l=pos-wp;float d2=dot(l,l);float d=sqrt(d2);l/=d;
 float win=pow(clamp(1.-pow(d/R,4.),0.,1.),2.);
 float att=win/(d2*.35+1.);
 float ndl=max(dot(n,l),0.);
 float spec=pow(max(dot(n,normalize(l+v)),0.),sh)*sk;
 return col*att*(ndl+spec*ndl);
}
vec3 lamp(vec3 pos,vec3 col,vec3 n){
 vec3 l=pos-wp;
 float r2=dot(l,l)+.14;
 return col*(.18+.82*max(0.,dot(normalize(l),n)))/(1.+.48*r2);
}
void main(){
 vec4 dec=vec4(1.);
 if(isquad==1){dec=texture(atlas,vec3(coord.x+.5,.5-coord.y,L));if(dec.a<.5)discard;}
 if(mirror==1 && (wp.y<-.03 || F>1.5))discard;   // reflection pass: nothing below the floor plane, not the mirror floor itself
 vec3 n=normalize(N),v=eye-wp;
 float dist=length(v);
 v/=dist;
 if(dot(n,v)<-.005)n=-n;
 vec3 n0=n;
 bool ischar=F>.5&&F<1.5;
 // procedural surface detail on large surfaces (walls, floors, ground): world-space fbm colour + derived bump normal
 float big=0.,nz=.5;
 if((surf>0.||bump>0.) && isquad==0 && !ischar){
  big=smoothstep(1.2,3.5,max(dims.x,max(dims.y,dims.z)))*(n.y<-.5?.35:1.);   // ceilings: grazing lamp light exaggerates detail
  if(big>0.){
   vec3 q=wp*surfscale;nz=fbm(q);
   if(bump>0.){
    vec3 t1=normalize(cross(n,abs(n.y)<.9?vec3(0,1,0):vec3(1,0,0))),t2=cross(n,t1);
    vec3 qb=wp*surfscale*6.;float h0=fbm(qb),e=.3;
    float ha=fbm(qb+t1*e),hb=fbm(qb+t2*e);
    n=normalize(n-bump*big*.35*((ha-h0)*t1+(hb-h0)*t2)/e);
   }
  }
 }
 // roughness: per material (detail texture layer), characters, plain plastic; varied by noise so floors get uneven highlights
 float rough=.5,sh=mix(8.,90.,gloss),sk=gloss*1.6;
 if(userough==1){
  int li=int(L+.5);
  rough=ischar?rchar:((L>-.5&&isquad==0&&li<64)?RL[li]:rplastic);
  rough=clamp(rough+rvar*((fbm(wp*1.3+3.)-.5)*1.6+(hash(dims*7.31+cc.rgb*3.7)-.5)*.5),.06,1.);
  float s_=1.-rough;
  sh=mix(5.,180.,s_*s_);sk=speck*s_*s_*2.2;
 }
 float nd=max(dot(n,sun),0.);
 float shadow=1.;
 if(max(abs(lc.x-.5),abs(lc.y-.5))<.499 && lc.z<1.){
  vec3 c=lc-vec3(0,0,.00024+.00048*(1.-nd));vec2 e=vec2(.00042,0.);
  shadow=.25*(texture(shadowTex,c+e.xxy)+texture(shadowTex,c-e.xxy)+texture(shadowTex,c+e.xyy)+texture(shadowTex,c-e.xyy));
 }
 vec3 lights=amb*(.83+.17*n.y)+key*nd*(.13+.87*shadow);
 lights+=lampk*(lamp(L0,C0,n)+lamp(L1,C1,n)+lamp(L2,C2,n));
 for(int i=0;i<NL;i++)lights+=plight(PL[i],PC[i],PR[i],n,v,sh,sk);
 vec3 base=cc.rgb*dec.rgb*vc;
 vec3 p=coord*dims;
 if(isquad==0 && L>-.5){   // triplanar detail texture (greyscale, mean .5) tinted by the part colour
  vec3 an=abs(normalize(N));vec3 q=wp*.55;
  float g=an.x>an.y&&an.x>an.z?texture(atlas,vec3(q.zy,L)).r:(an.y>an.z?texture(atlas,vec3(q.xz,L)).r:texture(atlas,vec3(q.xy,L)).r);
  base*=mix(1.,.45+1.1*g,detail);
 }
 if(big>0. && surf>0.)base*=1.+surf*big*((nz-.5)*1.1+(fleck3(wp*surfscale*9.)-.5)*.3);
 float grain=fleck3(p*63.)-.5;
 if(cc.w<-.8){
   if(cc.w< -2.5){
    float cap=smoothstep(.207,.239,coord.y+.092*fleck3(wp*.37));
    base=mix(base,vec3(.83,.925,1.),cap);
   }else if(cc.w< -1.5){
    float twig=fleck3(wp*2.4)*.63+fleck3(wp*7.)*.37;
    base*=.64+.67*smoothstep(.20,.74,twig)+.15*grain;
   }else{
    float g=fleck3(p*(dims.x>dims.y?vec3(2.,32.,24.):vec3(25.,1.7,24.)));
    base*=.82+.31*g+.11*grain;
   }
 }else if(cc.w<.2 && isquad==0 && L<-.5){
   base*=.983+.108*grain+.056*(fleck3(p*12.)-.5);
 }
 vec3 col=base*lights;
 float fres=pow(1.-max(dot(n,v),0.),4.);
 col+=fres*vec3(.051,.083,.13)*(.36+.65*max(0.,n.y));
 col+=.081*normalize(lights+.01)*max(0.,dot(normalize(vec3(-.85,.52,-.33)),n))*shadow;
 float rim=pow(1.-clamp(dot(n,v),0.,1.),3.);
 col+=rim*(.035+max(n.y,0.)*.115)*vec3(.45,.82,1.)+.11*key*pow(max(0.,dot(n,normalize(sun+v))),24.)*shadow;
 if(userough==1)col+=sk*.2*key*pow(max(0.,dot(n,normalize(sun+v))),sh)*shadow;
 else col+=gloss*.35*key*pow(max(0.,dot(n,normalize(sun+v))),60.)*shadow;
 if(ischar && rimk>0.){   // fresnel rim on characters, colour from key + fill, strongest on the upper body
  float fr=pow(1.-clamp(dot(n,v),0.,1.),rimpow);
  col+=rimk*fr*rimc*(.6+.4*max(n.y,0.));
 }
 // emissive: glow keeps the part's own colour; on cards (signs) only the bright texels glow, so dark backgrounds don't wash grey
 float gm=1.;
 if(emitmask>0. && isquad==1)gm=mix(1.,smoothstep(.18,.6,max(dec.r,max(dec.g,dec.b))),emitmask);
 float ge=clamp(cc.w,0.,1.);
 col=mix(col,base*(1.+max(0.,cc.w-1.)*.45),ge*gm);
 // planar floor reflection (mirror pass texture), faded by roughness and fresnel
 if(mirror==0 && reflk>0. && F>1.5 && n0.y>.9 && abs(wp.y)<.08){
  float fr=.04+.96*pow(1.-max(dot(n0,v),0.),5.);
  float r=userough==1?rough:.45;
  vec3 rc=textureLod(reflTex,gl_FragCoord.xy/rsize+(n.xz-n0.xz)*.04,.5+r*4.5).rgb;
  float amt=clamp(reflk*(F-2.)*(1.-r)*(.35+.65*fr)*1.6,0.,.85);
  col=mix(col,rc,amt);
 }
 if(hdr<.5){col=clamp(col,0.,1.9);
 col=min(col,vec3(.77))+(.26-.26*exp(-3.84*max(col-.77,vec3(0.))));}
 else col=min(col*(1.+max(0.,cc.w-.5)*3.*emitk*gm),vec3(24.));   // HDR: glowing parts stay bright for bloom
 col=mix(col,fog,1.-exp(-mist*dist));
 px=vec4(col,max(0.,cc.w-.90)*gm);
 aux=vec4(ischar?1.:0.,ge*gm,0.,1.);
}'''
quadvs='''#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0,1);}'''
skyfs='''#version 330
in vec2 uv;
out vec4 px;
uniform mat4 inv;
uniform vec3 eye,fog,skyn,skyd,moonc;
uniform float day,t;
layout(location=1) out vec4 aux;
float h(vec2 v){vec3 p=fract(v.xyx*vec3(.1031,.1030,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float noise(vec2 v){vec2 f=fract(v),b=floor(v);f=f*f*(3.-2.*f);return mix(mix(h(b),h(b+vec2(1,0)),f.x),mix(h(b+vec2(0,1)),h(b+1.),f.x),f.y);}
void main(){
 vec4 w=inv*vec4(uv*2.-1.,1.,1.);vec3 d=normalize(w.xyz/w.w-eye);
 float e=clamp(d.y,0.,1.);
 vec3 c=mix(fog,mix(skyn,skyd,day),1.-exp(-e*6.4));
 vec2 s=vec2(atan(d.x,-d.z),asin(d.y));
 vec2 g=s*73.;float k=h(floor(g));
 float st=smoothstep(.091,.0,length(fract(g)-.17-.64*vec2(k,h(floor(g)+34.))))*step(.855,k)*(.7+.28*sin(k*422.+t*2.));
 c+=st*(1.-day)*smoothstep(0.,.23,e);
 float f=noise(s*5.+t*.006)*.56+noise(s*13.+t*.01)*.28+noise(s*33.)*.16;
 c+=smoothstep(.43,.84,f)*mix(vec3(.055,.064,.125),vec3(.45,.30,.17),day)*smoothstep(.01,.21,e)*(1.-smoothstep(.76,.998,e));
 float r=length(d-normalize(vec3(-.43,.301,-1.)));
 c+=moonc*(1.-smoothstep(.034,.036,r)+.31*exp(-9.*r)+.25*exp(-26.*r));
 px=vec4(c,0.);aux=vec4(0.);
}'''
# Screen-space ambient occlusion at half resolution: view-space positions from the depth buffer, normal from depth,
# 12 spiral taps in a world-space radius (Alchemy-style obscurance), then a depth-aware separable blur.
LINZ='''uniform vec2 proj;
float linz(float d){float z=d*2.-1.;return 2.*.05*222.27/(222.27+.05-z*(222.27-.05));}
vec3 vpos(sampler2D zt,vec2 u){float z=linz(textureLod(zt,u,0).r);vec2 nd=u*2.-1.;return vec3(nd.x*z/proj.x,nd.y*z/proj.y,-z);}
'''
aofs='''#version 330
in vec2 uv;
uniform sampler2D Zbuf;
uniform float radius,bias,power;
uniform vec2 ztexel;
out vec4 px;
'''+LINZ+'''
void main(){
 float d=textureLod(Zbuf,uv,0).r;
 if(d>.99999){px=vec4(1.);return;}
 vec3 P=vpos(Zbuf,uv);
 vec3 a=vpos(Zbuf,uv+vec2(ztexel.x,0)),b=vpos(Zbuf,uv-vec2(ztexel.x,0)),c=vpos(Zbuf,uv+vec2(0,ztexel.y)),e=vpos(Zbuf,uv-vec2(0,ztexel.y));
 vec3 dx=abs(a.z-P.z)<abs(P.z-b.z)?a-P:P-b,dy=abs(c.z-P.z)<abs(P.z-e.z)?c-P:P-e;
 vec3 n=normalize(cross(dx,dy));if(dot(n,-P)<0.)n=-n;
 float z=-P.z;
 vec2 rs=radius*proj/(2.*z);   // radius in uv units
 float sc=clamp(1.,3.*ztexel.x/rs.x,1e3);rs*=sc;  // keep at least ~3 texels
 float noise=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
 float occ=0.;
 for(int i=0;i<12;i++){
  float ang=(float(i)+noise)*2.39996,r=sqrt((float(i)+.5)/12.);
  vec2 o=vec2(cos(ang),sin(ang))*r*rs;
  vec3 v=vpos(Zbuf,uv+o)-P;float vv=dot(v,v);
  float R2=radius*radius*sc*sc;
  occ+=max(0.,dot(n,v)-bias*z*.02)/(vv+.01*R2)*max(0.,1.-vv/(1.5*R2));
 }
 float ao=max(0.,1.-2.*radius*sc*occ/12.*1.2);
 px=vec4(pow(ao,power));
}'''
blurfs='''#version 330
in vec2 uv;
uniform sampler2D src,Zbuf;
uniform vec2 dir;
out vec4 px;
'''+LINZ+'''
void main(){
 float zc=linz(textureLod(Zbuf,uv,0).r),acc=0.,wt=0.;
 for(int i=-4;i<=4;i++){
  vec2 u=uv+dir*float(i);
  float zs=linz(textureLod(Zbuf,u,0).r);
  float w=exp(-float(i*i)/10.)*exp(-abs(zs-zc)/(.04*zc+.02));
  acc+=textureLod(src,u,0).r*w;wt+=w;
 }
 px=vec4(acc/wt);
}'''
# Particles: camera-facing quads, colour precomputed per particle (lit dust, emissive fireflies/sparks, smoke),
# premultiplied blend (alpha 0 = additive, alpha > 0 = soft occluding smoke). Depth-tested, no depth writes.
partvs='''#version 330
in vec2 corner;
in vec3 ppos;in vec4 pcol;in float psize;
uniform mat4 vp;uniform vec3 camR,camU;
out vec2 q;out vec4 col;
void main(){q=corner;col=pcol;gl_Position=vp*vec4(ppos+(camR*corner.x+camU*corner.y)*psize,1.);}'''
partfs='''#version 330
in vec2 q;in vec4 col;
layout(location=0) out vec4 px;
layout(location=1) out vec4 aux;
void main(){float r=dot(q,q);if(r>1.)discard;float a=exp(-r*3.)*(1.-r);px=vec4(col.rgb*a,col.a*a);aux=vec4(0.);}'''
postfs=r'''#version 330
in vec2 uv;
uniform sampler2D pic,caption,Zbuf,aoTex,auxTex;
uniform vec2 csize;
uniform float ssao,outline,outw,emhue;uniform vec3 outc;
uniform float fade,flash,cy,sat,gain,lift,vig,hdr,focus,aperture,expo,bloomk,tmap;
uniform vec3 warm;
out vec4 px;
void main(){
 vec2 u=vec2(uv.x,1.-uv.y),p=1./vec2(textureSize(pic,0));
 vec3 c=textureLod(pic,u,0).rgb;
 if(aperture>0.){   // depth of field: circle of confusion from the depth buffer, golden-angle gather on mips
  float zc=.05/(1.000225-textureLod(Zbuf,u,0).r);
  float coc=clamp(aperture*abs(1.-focus/zc),0.,1.);
  if(coc>.02){
   vec3 acc=vec3(0.);float wt=0.;float rad=coc*.045;
   for(int i=0;i<24;i++){
    float a=float(i)*2.39996,r=sqrt((float(i)+.5)/24.);
    vec2 o=vec2(cos(a),sin(a))*r*rad*vec2(1.,.5625);
    float zs=.05/(1.000225-textureLod(Zbuf,u+o,0).r);
    float cs=clamp(aperture*abs(1.-focus/zs),0.,1.);
    float w=zs<zc?1.:smoothstep(0.,.6,cs);   // nearer blurred stuff bleeds over, sharp stuff behind doesn't
    acc+=textureLod(pic,u+o,1.5+coc*2.5).rgb*w;wt+=w;
   }
   c=mix(c,acc/max(wt,1e-3),smoothstep(.02,.25,coc));
  }
 }
 vec3 n=textureLod(pic,u+vec2(0,p.y),0).rgb,s=textureLod(pic,u-vec2(0,p.y),0).rgb;
 vec3 w=textureLod(pic,u-vec2(p.x,0),0).rgb,e=textureLod(pic,u+vec2(p.x,0),0).rgb;
 vec3 l=vec3(.27,.59,.14);
 vec2 gd=vec2(dot(n-s,l),dot(w-e,l));
 if(length(gd)>.10){
  vec2 q=normalize(gd)*p*.55;
  c=mix(c,.5*(textureLod(pic,u+q,0).rgb+textureLod(pic,u-q,0).rgb),.62);
 }
 float fd=textureLod(Zbuf,u,0).r;
 if(ssao>0.){   // half-res blurred SSAO; glowing pixels are not darkened
  float ao=textureLod(aoTex,u,0).r,m=max(c.r,max(c.g,c.b));
  c*=mix(1.,ao,ssao*(1.-smoothstep(1.,3.,m)));
 }else if(fd<.99985){
  float z=.05/(1.000225-fd),occ=0.;
  vec2 ray=vec2(.75,.66);
  for(int i=0;i<12;i++){
   vec2 offset=ray*vec2(1.778,1.)*(float(i)+2.)*.0045;
   float l=textureLod(Zbuf,u+offset,0).r;
   float r=textureLod(Zbuf,u-offset,0).r;
   float dl=(fd-l)/(1.000225-l),dr=(fd-r)/(1.000225-r);
   float ww=float(i+2)*.0045;
   float o=(dl/max(ww,abs(dl)))*(1.-smoothstep(.014,.115,abs(dl)))+(dr/max(ww,abs(dr)))*(1.-smoothstep(.014,.115,abs(dr)));
   occ+=max(0.,o);
   ray=mat2(-.739,.674,-.674,-.739)*ray;
  }
  c*=1.-min(.36,.048*occ);
 }
 vec4 a=textureLod(pic,u,3.5),b=textureLod(pic,u,5.5);
 if(hdr>.5){   // HDR bloom from everything brighter than 1, wide mip chain (halo around lamps)
  vec3 b1=textureLod(pic,u,2.).rgb,b2=textureLod(pic,u,3.5).rgb,b3=textureLod(pic,u,5.).rgb,b4=textureLod(pic,u,6.5).rgb;
  c+=bloomk*(max(b1-1.6,0.)*.35+max(b2-1.3,0.)*.45+max(b3-1.1,0.)*.5+max(b4-1.,0.)*.5);
  c*=expo;
  if(tmap>.5){   // AgX (minimal, Wrensch fit): warm pools roll off to cream white instead of clipping orange
   const mat3 ins=mat3(.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104);
   const mat3 outs=mat3(1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116);
   c=ins*max(c,0.);c=clamp((log2(max(c,1e-10))+12.47393)/16.500999,0.,1.);
   vec3 x2=c*c,x4=x2*x2;c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232;
   c=outs*c;c=clamp(c,0.,1.);   // already display-encoded
  }else{
  vec3 ca=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);   // ACES fitted (Narkowicz)
  if(emhue>0.){   // emissive pixels: tonemap the brightest channel and keep the hue, so signs/lamps stay saturated
   float m=max(c.r,max(c.g,c.b)),tm=(m*(2.51*m+.03))/(m*(2.43*m+.59)+.14);
   float w=emhue*smoothstep(.05,.5,textureLod(auxTex,u,1.).g);
   ca=mix(ca,c*(tm/max(m,1e-4)),w);
  }
  c=pow(clamp(ca,0.,1.),vec3(1./1.15));}
 }else{
 c+=a.rgb*a.a*.41+b.a*b.rgb*.48;
 c+=max(a.rgb-.82,0.)*.23;}
 c*=1.04-vig*dot(uv-.5,uv-.5);
 c=mix(vec3(dot(l,c)),c,sat);
 c=(c*gain+lift)*warm;
 c+=vec3(.007,.014,.042)*exp(-6.*c);
 if(outline>0. && textureLod(auxTex,u,0).r<.5){   // highlight outline: character mask dilated by outw px, only where the character is in front
  float hit=0.;
  for(int i=0;i<12;i++){
   float a=float(i)*.5236;
   for(int k=1;k<=2;k++){
    vec2 o=vec2(cos(a),sin(a))*p*outw*float(k)*.5;
    if(textureLod(auxTex,u+o,0).r>.5 && textureLod(Zbuf,u+o,0).r<fd)hit+=1.;
   }
  }
  c=mix(c,outc,outline*smoothstep(0.,4.,hit));
 }
 c=clamp(c*fade+flash*vec3(.72,.89,1.),0.,1.);
 if(csize.y>.001){
 vec2 tc=(uv-vec2(.5,cy))/csize+.5;
 if(max(abs(tc.x-.5),abs(tc.y-.5))<.499){
 vec4 word=textureLod(caption,tc,log2(float(textureSize(caption,0).x)*p.x/csize.x));c=mix(c,word.rgb,word.a);}
 }
 px=vec4(c,1.);
}'''
def writeM(p,k,m):p[k].write(np.ascontiguousarray(m.T,'f').tobytes())
class Engine:
 def __init__(self,width,layers=None,look=None):
  '''layers: list of PIL RGBA images (512x512) for the texture array; look: grade + caption style.'''
  import moderngl as gl
  self.gl=gl
  self.W=width;self.H=width*16//9
  try: self.ctx=c=gl.create_standalone_context(require=330)
  except Exception: self.ctx=c=gl.create_standalone_context(require=330,backend='egl')
  self.p=c.program(vertex_shader=vs,fragment_shader=fs)
  self.sh=c.program(vertex_shader=vs,fragment_shader='#version 330\nvoid main(){}')
  self.sky=c.program(vertex_shader=quadvs,fragment_shader=skyfs)
  self.post=c.program(vertex_shader=quadvs,fragment_shader=postfs)
  self.skyva=c.vertex_array(self.sky,[]);self.postva=c.vertex_array(self.post,[])
  self.aop=c.program(vertex_shader=quadvs,fragment_shader=aofs);self.blur=c.program(vertex_shader=quadvs,fragment_shader=blurfs)
  self.aova=c.vertex_array(self.aop,[]);self.blurva=c.vertex_array(self.blur,[])
  self.part=c.program(vertex_shader=partvs,fragment_shader=partfs)
  self.pcorner=c.buffer(np.array([-1,-1,1,-1,1,1,-1,-1,1,1,-1,1],'f'));self.pinst=c.buffer(reserve=32*20000,dynamic=True)
  self.partva=c.vertex_array(self.part,[(self.pcorner,'2f','corner'),(self.pinst,'3f 4f 1f /i','ppos','pcol','psize')])
  self.vs={};self.vbs={}
  for k in ['cube','box','ball','star','cyl','cone','peak','quad','soft']:
   v=c.buffer(mesh(k));ib=self.vbs[k]=c.buffer(reserve=STRIDE*400000,dynamic=True)
   self.vs[k]=[c.vertex_array(p,[(v,'3f 3f 3f','in_p','in_n','in_c'),(ib,'3f 3f 3f 3f 3f 4f 1f 1f /i','ori','sz','X','Y','Z','tint','lay','flg')],skip_errors=True)for p in [self.p,self.sh]]
  imgs=layers or [Image.new('RGBA',(512,512),(128,128,128,255))]
  data=b''.join(im.convert('RGBA').resize((512,512)).tobytes() for im in imgs)
  self.atlas=c.texture_array((512,512,len(imgs)),4,data);self.atlas.build_mipmaps();self.atlas.anisotropy=8.
  self.p['atlas'].value=4;self.p['detail'].value=.8
  self.look=dict(cy=.63,sat=1.143,gain=1.119,lift=-.046,warm=(1.,1.,1.),vig=.36,caption={});self.look.update(look or {})
  size=(self.W,self.H);self.hdr=bool(self.look.get('hdr',0));self.pic=c.texture(size,4,dtype='f2' if self.hdr else 'f1');self.depth=c.depth_texture(size);self.depth.compare_func="";self.depth.repeat_x=self.depth.repeat_y=False
  self.aux=c.texture(size,4,dtype='f1')   # r = character mask, g = emissive share (for outline / hue-keeping tonemap)
  self.scene=c.framebuffer([self.pic,self.aux],self.depth);self.result=c.simple_framebuffer(size,components=4)
  half=(self.W//2,self.H//2)
  self.aot=[c.texture(half,1,dtype='f1') for _ in range(2)];self.aofb=[c.framebuffer([t]) for t in self.aot]
  for t_ in self.aot+[self.aux]:t_.repeat_x=t_.repeat_y=False
  self.refl=None
  if float(self.look.get('reflect',0))>0:
   self.refl=c.texture(half,4,dtype='f2');self.refl.repeat_x=self.refl.repeat_y=False
   self.rfb=c.framebuffer([self.refl],c.depth_texture(half))
  self.dummy=c.texture((1,1),4)
  self._set(self.p,'reflTex',7);self._set(self.post,'aoTex',5);self._set(self.post,'auxTex',6);self._set(self.blur,'src',5)
  self._set(self.aop,'Zbuf',3);self._set(self.blur,'Zbuf',3)
  self.timing=collections.defaultdict(float)
  self.shadow=c.depth_texture((1536,1536));self.shadow.repeat_x=self.shadow.repeat_y=False;self.sf=c.framebuffer(depth_attachment=self.shadow)
  self.p['shadowTex'].value=1;self.post['Zbuf'].value=3;self.post['pic'].value=0;self.post['caption'].value=2
  self.word=None;self.ctex=None
 @staticmethod
 def _set(prog,k,v):
  if prog.get(k,None) is not None:prog[k].value=v
 def lk(self,k,d):return self.look.get(k,d)
 def title(self,w):
  '''w: caption chunk; a word wrapped in *stars* takes the highlight colour. Style from look['caption'].'''
  if not w:return
  if self.word==w:return
  self.word=w
  st=self.look.get('caption',{})
  fonts=[os.path.join(os.path.dirname(__file__),'fonts',st.get('font','Poppins-ExtraBold.ttf')),os.path.join(os.path.dirname(__file__),'fonts','Poppins-ExtraBold.ttf'),'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','DejaVuSans-Bold.ttf']
  for family in fonts:
   try:
    f=ImageFont.truetype(family,st.get('px',108))
    break
   except OSError: pass
  else: raise OSError('Supply a caption font or use --clean')
  words=w.split();lines=[[]];maxw=st.get('max_width',900)
  for wd in words:
   test=' '.join(x.strip('*') for x in lines[-1]+[wd])
   if lines[-1] and f.getlength(test)>maxw:lines.append([])
   lines[-1].append(wd)
  sp=f.getlength(' ');lh=int(st.get('px',108)*1.08)
  W=int(max(sum(f.getlength(x.strip('*')) for x in ln)+sp*(len(ln)-1) for ln in lines))+100;H=lh*len(lines)+90
  im=Image.new('RGBA',(W,H))
  sw=st.get('stroke',10);fill=st.get('fill','#E4FF04');hi=st.get('highlight',fill);sc=st.get('stroke_color','#080808')
  for pass_ in (0,1):
   d=ImageDraw.Draw(im)
   for li,ln in enumerate(lines):
    lw=sum(f.getlength(x.strip('*')) for x in ln)+sp*(len(ln)-1);x0=(W-lw)/2;y0=40+li*lh
    for wd in ln:
     txt=wd.strip('*');col=hi if wd.startswith('*') else fill
     if pass_==0:d.text((x0,y0+9),txt,font=f,fill='black',stroke_width=sw+4,stroke_fill='black')
     else:d.text((x0,y0),txt,font=f,fill=col,stroke_width=sw,stroke_fill=sc)
     x0+=f.getlength(txt)+sp
   if pass_==0:im=im.filter(ImageFilter.GaussianBlur(st.get('shadow',6)))
  if self.ctex:self.ctex.release()
  self.ctex=self.ctx.texture(im.size,4,im.tobytes());self.ctex.build_mipmaps();self.ctex.use(2)
 def rnd(self,k):
  return float(self.look.get('round',.3)) if k=='soft' else 0.
 def emitters(self,fixed,dy,at,style):
  '''Every glowing part (glow >= .6) is also a point light: the Roblox look of light pools around lamps, pumpkins, screens.
  Shot/world lights come first; then the 24 brightest-nearest emitters around the camera target.'''
  out=[(np.array(style[f'L{i}']),np.array(style[f'C{i}'])*float(self.look.get('shot_light_k',.7)),12.) for i in range(3) if f'L{i}' in style and f'C{i}' in style]
  if not self.look.get('emit',1):return out
  cand=[]
  for src in (fixed,dy):
   for k,a in src.items():
    if not len(a) or k=='quad':continue
    m=a[:,18]>=.6
    if not m.any():continue
    sel=a[m]
    area=float(self.look.get('emit_area',0))
    for r in sel:
     size=float(max(r[3],r[4],r[5]))
     if area>0:   # light from the glowing area (two largest sides), so long thin signs/strips don't act as floodlights
      d3=sorted((float(r[3]),float(r[4]),float(r[5])));size=size*(1-area)+area*sqrt(d3[1]*d3[2])
     if size<.04:continue
     pos=r[:3];power=min(3.,.6+1.2*size)
     if area>0:power=power*(1-area)+area*min(3.,(.25+1.6*size)*min(float(r[18]),3.)/1.5)   # power ~ glowing area x glow level
     col=r[15:18]*power*float(self.look.get('emit_k',1.))
     dist=float(np.linalg.norm(pos-at))
     cand.append((dist/(.3+size),pos,col,4.+10.*min(size,1.5)))
  cand.sort(key=lambda x:x[0])
  # merge emitters closer than .6 so strings of lights don't use up all slots
  cap=min(24,int(self.look.get('emit_max',24)))
  for _,pos,col,R in cand:
   if len(out)>=cap:break
   for o in out:
    if np.linalg.norm(o[0]-pos)<.6:o[1][:]=o[1]+col*.5;break
   else:out.append((np.array(pos),np.array(col),R))
  return out
 def particles(self,systems,t,eye,at,pl,amb,mist):
  """Particle systems (fx.json types) -> rows [x,y,z, r,g,b,a, size]. Stateless: every particle is a function of time and its index,
  so frames render in any order. 'field' systems fill a box around the camera target (dust motes, fireflies); 'source' systems
  stream from a point (smoke from chimneys/pots, embers/sparks from flames). Colour: own glow + light from the scene's point lights."""
  k=float(self.lk('particles',0))
  if k<=0 or not systems:return None
  import zlib
  rows=[]
  P=np.array([x[0] for x in pl],'f').reshape(-1,3);C=np.array([x[1] for x in pl],'f').reshape(-1,3);R=np.array([x[2] for x in pl],'f')
  for si,sd in enumerate(systems):
   T=dict(FX['types'].get(sd.get('type'),{}));T.update(sd)
   n=int(round(T.get('n',40)*k))
   if n<=0:continue
   rng=np.random.default_rng(zlib.crc32(json.dumps([T.get('type'),T.get('at'),si]).encode()))
   u=rng.random((n,10)).astype('f')
   sz=np.array(T.get('size',[.03,.05]),'f');col=np.array(T.get('color',[1,1,1]),'f')
   if T.get('mode','field')=='field':
    box=np.array(T.get('box',[8,3,8]),'f');cen=np.array(T.get('at',at),'f')
    c0=cen-box/2;c0[1]=float(T.get('y0',cen[1]-box[1]/2 if 'at' in T else .2))
    wob=float(T.get('wobble',.1))
    base=u[:,:3]*box*5.+np.array(T.get('drift',[0,0,0]),'f')*t
    base+=wob*np.sin(t*(.25+.5*u[:,3:6])+u[:,6:9]*6.283)
    pos=c0+np.mod(base-c0,box)
    edge=np.minimum.reduce([np.minimum(pos[:,j]-c0[j],c0[j]+box[j]-pos[:,j])/(.15*box[j]) for j in range(3)])
    fade=np.clip(edge,0,1)   # fade at the box walls so wrapping never pops
    size=sz[0]+(sz[1]-sz[0])*u[:,9]
    if T.get('blink'):fade=fade*np.clip(np.sin(t*T['blink']*(.6+.8*u[:,3])+u[:,7]*6.283)*1.6+.4,0,1)
   else:
    src=np.array(T['at'],'f');lo,hi=T.get('life',[2,4]);life=lo+(hi-lo)*u[:,0]
    age=np.mod(t/life+u[:,1],1.)[:,None];sec=age*life[:,None]
    rad=float(T.get('radius',.1));spread=float(T.get('spread',.2))
    start=src+np.c_[(u[:,2]-.5)*2*rad,np.zeros(n,'f'),(u[:,3]-.5)*2*rad]
    vel=np.array(T.get('vel',[0,.5,0]),'f')+np.c_[(u[:,4]-.5)*spread,(u[:,5]-.5)*spread*.5,(u[:,6]-.5)*spread]
    pos=start+vel*sec+np.array(T.get('wind',[0,0,0]),'f')*sec**1.5+.06*np.sin(sec*2.+u[:,7:10]*6.283)
    a=age[:,0];size=sz[0]+(sz[1]-sz[0])*a
    fade=np.clip(a/.12,0,1)*(1-a)**1.5
   dist=np.sqrt(((pos-np.array(eye,'f'))**2).sum(1));fog=np.exp(-mist*dist)
   lit=np.tile(np.array(amb,'f')*.25,(n,1))
   for j in range(len(P)):
    d2=((pos-P[j])**2).sum(1);d=np.sqrt(d2)
    win=np.clip(1-(d/R[j])**4,0,1)**2;lit+=C[j]*(win/(d2*.35+1))[:,None]
   fade=fade*np.clip((dist-.8)/1.6,0,1)   # nothing pops right in front of the lens
   alpha=float(T.get('alpha',0))*fade
   rgb=col*(float(T.get('glow',0))+float(T.get('lit',1))*lit)*(fade*fog)[:,None]
   if T.get('alpha',0):rgb=rgb*float(T['alpha'])
   rows.append(np.c_[pos,rgb,alpha,size].astype('f'))
  return np.concatenate(rows)[:20000] if rows else None
 def render(self,fixed,dy,cam,style,t,word,scale,fade=1,flash=0):
  c=self.ctx;p=self.p;t0=time.perf_counter()
  counts={}
  for k in sorted(set(fixed)|set(dy)):
   if k not in self.vs:   # first use of a 3D model: upload its mesh once
    from kit import models
    v=c.buffer(models.load(k[2:]));ib=self.vbs[k]=c.buffer(reserve=STRIDE*20000,dynamic=True)
    self.vs[k]=[c.vertex_array(pp,[(v,'3f 3f 3f','in_p','in_n','in_c'),(ib,'3f 3f 3f 3f 3f 4f 1f 1f /i','ori','sz','X','Y','Z','tint','lay','flg')],skip_errors=True)for pp in [self.p,self.sh]]
   offset=0
   if k in fixed:
    a=fixed[k];self.vbs[k].write(a);offset=a.nbytes
   if k in dy:
    a=dy[k];self.vbs[k].write(a,offset=offset);offset+=a.nbytes
   counts[k]=offset//STRIDE
  eye,at,fov=cam;eye=np.array(eye);at=np.array(at)
  f=1/tan(fov*pi/360)
  bank=style.get('bank',0.)*pi/180
  M=np.eye(4);M[:3,:3]=rot(0,0,bank)
  VW=M@view(eye,at)
  vp=V((f*16/9,0,0,0),(0,f,0,0),(0,0,-1.00045,-.10002),(0,0,-1,0))@VW
  sun=unit(np.array(style['sun']))
  rad=style['rad'];center=np.array(style.get('center',at))
  sm=np.diag([1/rad,1/rad,-1/100,1.]);sm[2,3]=-1
  sv=sm@view(center+sun*100,center)
  self.sf.use();self.sf.clear(depth=1)
  c.enable(self.gl.DEPTH_TEST);writeM(self.sh,'vp',sv)
  c.polygon_offset=(1.,1.)
  for k,n in counts.items():
   if k=='quad':continue
   self.sh['bevel'].value=int(k=='box');self.sh['roundness'].value=self.rnd(k);self.vs[k][1].render(instances=n)
  c.polygon_offset=(0,0);self.shadow.use(1)
  # --- lighting from the mood, shaped by the look (dark nights/interiors: near-black ambient, fewer stronger emitters)
  lk=self.look;day=float(style.get('day',1.));nw=1.-smooth((day-.15)/.4);indoor=bool(style.get('indoor'))
  ambm=float(lk.get('amb_k',1.))*(1+(float(lk.get('amb_night',1.))-1)*nw)*(float(lk.get('amb_indoor',1.)) if indoor else 1.)
  keym=float(lk.get('key_k',1.))*(1+(float(lk.get('key_night',1.))-1)*nw)*(float(lk.get('key_indoor',1.)) if indoor else 1.)
  amb=tuple(float(x)*ambm for x in style.get('amb',(0.,0.,0.)));key=tuple(float(x)*keym for x in style.get('key',(0.,0.,0.)))
  for k in ['mist','fog','L0','L1','L2','C0','C1','C2']:p[k].value=style.get(k,(0.,0.,0.))
  p['amb'].value=amb;p['key'].value=key;p['sun'].value=tuple(sun)
  pl=self.emitters(fixed,dy,at,style)
  p['NL'].value=len(pl)
  if pl:
   p['PL'].value=[tuple(map(float,x[0])) for x in pl]+[(0.,0.,0.)]*(24-len(pl));p['PC'].value=[tuple(map(float,x[1])) for x in pl]+[(0.,0.,0.)]*(24-len(pl));p['PR'].value=[float(x[2]) for x in pl]+[1.]*(24-len(pl))
  p['gloss'].value=float(lk.get('gloss',0.));p['hdr'].value=float(self.hdr)
  S_=self._set
  S_(p,'lampk',float(lk.get('shot_lamp',1.)))
  S_(p,'surf',float(lk.get('surface',0.)));S_(p,'bump',float(lk.get('bump',0.)));S_(p,'surfscale',float(lk.get('surface_scale',.35)))
  ur=int(bool(lk.get('rough',0)));S_(p,'userough',ur)
  if ur:
   rt=dict(FX.get('rough',{}));rt.update(lk.get('rough_tex',{}) or {})
   RLv=[float(lk.get('rough_plastic',.45))]*64
   for name,li in LAYERS.items():
    if li<64 and name in rt:RLv[li]=float(rt[name])
   S_(p,'RL',RLv);S_(p,'rplastic',float(lk.get('rough_plastic',.45)));S_(p,'rchar',float(lk.get('rough_char',.4)));S_(p,'rvar',float(lk.get('rough_var',.25)));S_(p,'speck',float(lk.get('spec',1.)))
  rk=float(lk.get('rim',0.));S_(p,'rimk',rk)
  if rk>0:
   w=float(lk.get('rim_key',.65));rc=np.array(key)*w+np.array(amb)*(1-w)+np.array([.05,.05,.06]);rc=rc/max(1e-3,rc.max())
   S_(p,'rimc',tuple(map(float,rc)));S_(p,'rimpow',float(lk.get('rim_pow',3.)))
  S_(p,'emitk',float(lk.get('emit_gain',1.)));S_(p,'emitmask',float(lk.get('emit_mask',0.)))
  refk=float(lk.get('reflect',0.))
  floors=refk>0 and self.refl is not None and eye[1]>.05 and any(len(a) and a.shape[1]>20 and (a[:,20]>1.5).any() for src in (fixed,dy) for a in src.values())
  S_(p,'reflk',refk if floors else 0.);S_(p,'rsize',(float(self.W),float(self.H)))
  self.atlas.use(4);self.timing['shadow+setup']+=time.perf_counter()-t0;t1=time.perf_counter()
  def sky(vpx,eyex):
   writeM(self.sky,'inv',np.linalg.inv(vpx));self.sky['eye'].value=tuple(eyex)
   self.sky['t'].value=t;self.sky['day'].value=style['day'];self.sky['fog'].value=style['fog'];self.sky['skyn'].value=tuple(style.get('sky',(.008,.018,.131)));self.sky['skyd'].value=tuple(style.get('sky_day',(.06,.51,.98)));self.sky['moonc'].value=tuple(style.get('moon',(.65,.84,1.)));self.skyva.render(vertices=3)
  def geometry(vpx,eyex,mirror):
   writeM(p,'vp',vpx);writeM(p,'sunVP',sv);p['eye'].value=tuple(map(float,eyex));S_(p,'mirror',mirror)
   c.enable(self.gl.DEPTH_TEST)
   for k,n in counts.items():p['bevel'].value=int(k=='box');p['roundness'].value=self.rnd(k);p['isquad'].value=int(k=='quad');self.vs[k][0].render(instances=n)
  if floors:   # planar reflection: the scene mirrored about y=0 at half resolution, mip-blurred by roughness when sampled
   Sm=np.diag([1.,-1.,1.,1.]);em=eye*np.array([1,-1,1])
   self.dummy.use(7);self.rfb.use();self.rfb.clear(depth=1);c.disable(self.gl.DEPTH_TEST)
   sky(vp@Sm,em);geometry(vp@Sm,em,1)
   self.refl.build_mipmaps();self.refl.use(7)
   self.timing['reflection']+=time.perf_counter()-t1;t1=time.perf_counter()
  self.scene.use();self.scene.clear(depth=1)
  c.disable(self.gl.DEPTH_TEST)
  sky(vp,eye);geometry(vp,eye,0)
  self.timing['scene']+=time.perf_counter()-t1;t1=time.perf_counter()
  parts=self.particles(style.get('particles',[]),t,eye,at,pl,amb,float(style.get('mist',0.)))
  if parts is not None and len(parts):
   self.pinst.write(parts.tobytes());writeM(self.part,'vp',vp)
   self.part['camR'].value=tuple(map(float,VW[0,:3]));self.part['camU'].value=tuple(map(float,VW[1,:3]))
   c.enable(self.gl.BLEND);c.blend_func=(self.gl.ONE,self.gl.ONE_MINUS_SRC_ALPHA);self.scene.depth_mask=False
   self.partva.render(instances=len(parts))
   self.scene.depth_mask=True;c.disable(self.gl.BLEND)
   self.timing['particles']+=time.perf_counter()-t1;t1=time.perf_counter()
  c.disable(self.gl.DEPTH_TEST)
  ssao=float(lk.get('ssao',0.))
  if ssao>0:   # half-res SSAO + depth-aware separable blur
   self.depth.use(3);pr=(float(f*16/9),float(f))
   for prog in (self.aop,self.blur):S_(prog,'proj',pr)
   S_(self.aop,'radius',float(lk.get('ssao_radius',.5)));S_(self.aop,'bias',float(lk.get('ssao_bias',.5)));S_(self.aop,'power',float(lk.get('ssao_power',1.2)))
   S_(self.aop,'ztexel',(2./self.W,2./self.H))
   self.aofb[0].use();self.aova.render(vertices=3)
   self.aot[0].use(5);self.aofb[1].use();S_(self.blur,'dir',(2./self.W,0.));self.blurva.render(vertices=3)
   self.aot[1].use(5);self.aofb[0].use();S_(self.blur,'dir',(0.,2./self.H));self.blurva.render(vertices=3)
   self.aot[0].use(5)
   self.timing['ssao']+=time.perf_counter()-t1;t1=time.perf_counter()
  self.result.use();c.disable(self.gl.DEPTH_TEST);self.pic.build_mipmaps(max_level=6);self.pic.use(0);self.depth.use(3)
  self.aux.build_mipmaps(max_level=2);self.aux.use(6)
  self.title(word)
  if not word:size=(0.,0.)
  else:
   w,h=self.ctex.size;sc=min(scale,950/w);size=(w/1080*sc,h/1920*sc)
  self.post['csize'].value=size;self.post['fade'].value=fade;self.post['flash'].value=flash
  lk=dict(self.look);lk.update(style.get('grade',{}))
  for k in ('cy','sat','gain','lift','vig'):self.post[k].value=float(lk[k])
  expo=float(lk.get('exposure',1.))*(float(lk.get('exposure_indoor',1.)) if indoor else 1.)*(1+(float(lk.get('exposure_night',1.))-1)*nw)*float(style.get('exposure',1.))
  ae=float(lk.get('auto_exposure',0.))
  if ae>0 and self.hdr:   # exposure control: meter the frame (log-average luminance, emitters clipped) toward a key per mood
   lv=min(5,int(np.log2(min(self.W,self.H)))-3);w_,h_=max(1,self.W>>lv),max(1,self.H>>lv)
   im=np.frombuffer(self.pic.read(level=lv),'f2').astype('f').reshape(h_,w_,4)[...,:3]
   lum=np.clip(im@np.array([.2126,.7152,.0722],'f'),1e-3,2.)
   avg=float(np.exp(np.log(lum).mean()))
   target=float(lk.get('ae_key',.18))*(1+(float(lk.get('ae_key_night',lk.get('ae_key',.18)))/float(lk.get('ae_key',.18))-1)*nw)*(float(lk.get('ae_indoor',1.)) if indoor else 1.)
   gain=float(np.clip((target/avg)**ae,float(lk.get('ae_min',.35)),float(lk.get('ae_max',2.5))))
   last=getattr(self,'_ae',None)
   if last is not None and 0<t-last[0]<.1:gain=last[1]+(gain-last[1])*float(lk.get('ae_speed',.08))   # adapt smoothly within a shot
   self._ae=(t,gain);expo*=gain;self.timing['ae_gain_sum']+=gain
  self.post['hdr'].value=float(self.hdr);self.post['expo'].value=expo;self.post['bloomk'].value=float(lk.get('bloom',1.));self.post['tmap'].value=float(lk.get('tonemap','agx')=='agx')
  dof=lk.get('dof',0.)*style.get('dof',1.);self.post['aperture'].value=float(dof)
  self.post['focus'].value=float(style.get('focus',np.linalg.norm(np.array(at)-np.array(eye))))
  self.post['warm'].value=tuple(lk['warm'])
  S_(self.post,'ssao',ssao);S_(self.post,'emhue',float(lk.get('emit_hue',0.)))
  S_(self.post,'outline',float(lk.get('outline',0.)));S_(self.post,'outw',float(lk.get('outline_px',3.)));S_(self.post,'outc',tuple(map(float,lk.get('outline_color',(1.,1.,1.)))))
  self.postva.render(vertices=3)
  out=self.result.read(components=4)
  self.timing['post']+=time.perf_counter()-t1;self.timing['frames']+=1;self.timing['total']+=time.perf_counter()-t0
  return out
