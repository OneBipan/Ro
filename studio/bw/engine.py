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
LAYERS={}   # texture name -> layer in the texture array (filled by tex.py before worlds are built)
def layer(name):
 return float(LAYERS.get(name,-1)) if isinstance(name,str) else float(name)
class Batch:
 def __init__(self):
  self.data=collections.defaultdict(list);self.o=V(0,0,0);self.r=rot();self.s=1;self.m=-1.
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
  self.data[k].append((*p,w*s,h*s,d*s,*r[:,0],*r[:,1],*r[:,2],*color(col),glow,self.m if tex is None else layer(tex)))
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
in float lay;
out vec3 vc;
uniform mat4 vp, sunVP;
uniform int bevel;
uniform float roundness;
out vec3 wp,N,coord,lc;flat out vec3 dims;flat out float L;
out vec4 cc;
void main(){
 mat3 R=mat3(X,Y,Z);
 float b=bevel==1?min(.039,.084*min(sz.x,min(sz.y,sz.z))):0.;
 vec3 nn=in_n,lp=in_p*(sz-2.*b)+b*in_n;
 if(roundness>0.){float r=roundness*min(sz.x,min(sz.y,sz.z));vec3 q=in_p*sz,core=sz*.5-r,c=clamp(q,-core,core);nn=normalize(q-c+in_n*1e-5);lp=c+r*nn;}
 wp=ori+R*lp;
 N=R*nn;cc=tint;coord=in_p;dims=sz;L=lay;vc=in_c;
 lc=(sunVP*vec4(wp,1.)).xyz*.5+.5;
 gl_Position=vp*vec4(wp,1.);
}'''
fs=r'''#version 330
in vec3 wp,N,coord,lc,vc;flat in vec3 dims;flat in float L;
in vec4 cc;
uniform vec3 eye,key,amb,sun,L0,C0,L1,C1,L2,C2,fog;
uniform vec3 PL[24],PC[24];uniform float PR[24];uniform int NL;
uniform float gloss,hdr;
uniform float mist,detail;
uniform int isquad;
uniform sampler2DShadow shadowTex;
uniform sampler2DArray atlas;
out vec4 px;
float hash(vec3 p){p=fract(p*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float fleck3(vec3 p){
 vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 vec2 a=vec2(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x));
 i.z+=1.;
 vec2 b=vec2(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x));
 return mix(mix(a.x,a.y,f.y),mix(b.x,b.y,f.y),f.z);
}
vec3 plight(vec3 pos,vec3 col,float R,vec3 n,vec3 v){
 // UE4-style windowed inverse-square point light + Blinn-Phong plastic highlight
 vec3 l=pos-wp;float d2=dot(l,l);float d=sqrt(d2);l/=d;
 float win=pow(clamp(1.-pow(d/R,4.),0.,1.),2.);
 float att=win/(d2*.35+1.);
 float ndl=max(dot(n,l),0.);
 float spec=pow(max(dot(n,normalize(l+v)),0.),mix(8.,90.,gloss))*gloss*1.6;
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
 vec3 n=normalize(N),v=eye-wp;
 float dist=length(v);
 v/=dist;
 if(dot(n,v)<-.005)n=-n;
 float nd=max(dot(n,sun),0.);
 float shadow=1.;
 if(max(abs(lc.x-.5),abs(lc.y-.5))<.499 && lc.z<1.){
  vec3 c=lc-vec3(0,0,.00024+.00048*(1.-nd));vec2 e=vec2(.00042,0.);
  shadow=.25*(texture(shadowTex,c+e.xxy)+texture(shadowTex,c-e.xxy)+texture(shadowTex,c+e.xyy)+texture(shadowTex,c-e.xyy));
 }
 vec3 lights=amb*(.83+.17*n.y)+key*nd*(.13+.87*shadow);
 lights+=lamp(L0,C0,n)+lamp(L1,C1,n)+lamp(L2,C2,n);
 for(int i=0;i<NL;i++)lights+=plight(PL[i],PC[i],PR[i],n,v);
 vec3 base=cc.rgb*dec.rgb*vc;
 vec3 p=coord*dims;
 if(isquad==0 && L>-.5){   // triplanar detail texture (greyscale, mean .5) tinted by the part colour
  vec3 an=abs(normalize(N));vec3 q=wp*.55;
  float g=an.x>an.y&&an.x>an.z?texture(atlas,vec3(q.zy,L)).r:(an.y>an.z?texture(atlas,vec3(q.xz,L)).r:texture(atlas,vec3(q.xy,L)).r);
  base*=mix(1.,.45+1.1*g,detail);
 }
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
 col+=gloss*.35*key*pow(max(0.,dot(n,normalize(sun+v))),60.)*shadow;
 col=mix(col,base*(1.+max(0.,cc.w-1.)*.45),clamp(cc.w,0.,1.));
 if(hdr<.5){col=clamp(col,0.,1.9);
 col=min(col,vec3(.77))+(.26-.26*exp(-3.84*max(col-.77,vec3(0.))));}
 else col=min(col*(1.+max(0.,cc.w-.5)*3.),vec3(24.));   // HDR: glowing parts stay bright for bloom
 col=mix(col,fog,1.-exp(-mist*dist));
 px=vec4(col,max(0.,cc.w-.90));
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
 px=vec4(c,0.);
}'''
postfs=r'''#version 330
in vec2 uv;
uniform sampler2D pic,caption,Zbuf;
uniform vec2 csize;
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
 if(fd<.99985){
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
  c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);   // ACES fitted (Narkowicz)
  c=pow(clamp(c,0.,1.),vec3(1./1.15));}
 }else{
 c+=a.rgb*a.a*.41+b.a*b.rgb*.48;
 c+=max(a.rgb-.82,0.)*.23;}
 c*=1.04-vig*dot(uv-.5,uv-.5);
 c=mix(vec3(dot(l,c)),c,sat);
 c=(c*gain+lift)*warm;
 c+=vec3(.007,.014,.042)*exp(-6.*c);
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
  self.vs={};self.vbs={}
  for k in ['cube','box','ball','star','cyl','cone','peak','quad','soft']:
   v=c.buffer(mesh(k));ib=self.vbs[k]=c.buffer(reserve=80*400000,dynamic=True)
   self.vs[k]=[c.vertex_array(p,[(v,'3f 3f 3f','in_p','in_n','in_c'),(ib,'3f 3f 3f 3f 3f 4f 1f /i','ori','sz','X','Y','Z','tint','lay')],skip_errors=True)for p in [self.p,self.sh]]
  imgs=layers or [Image.new('RGBA',(512,512),(128,128,128,255))]
  data=b''.join(im.convert('RGBA').resize((512,512)).tobytes() for im in imgs)
  self.atlas=c.texture_array((512,512,len(imgs)),4,data);self.atlas.build_mipmaps();self.atlas.anisotropy=8.
  self.p['atlas'].value=4;self.p['detail'].value=.8
  self.look=dict(cy=.63,sat=1.143,gain=1.119,lift=-.046,warm=(1.,1.,1.),vig=.36,caption={});self.look.update(look or {})
  size=(self.W,self.H);self.hdr=bool(self.look.get('hdr',0));self.pic=c.texture(size,4,dtype='f2' if self.hdr else 'f1');self.depth=c.depth_texture(size);self.depth.compare_func="";self.depth.repeat_x=self.depth.repeat_y=False
  self.scene=c.framebuffer([self.pic],self.depth);self.result=c.simple_framebuffer(size,components=4)
  self.shadow=c.depth_texture((1536,1536));self.shadow.repeat_x=self.shadow.repeat_y=False;self.sf=c.framebuffer(depth_attachment=self.shadow)
  self.p['shadowTex'].value=1;self.post['Zbuf'].value=3;self.post['pic'].value=0;self.post['caption'].value=2
  self.word=None;self.ctex=None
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
    for r in sel:
     size=float(max(r[3],r[4],r[5]))
     if size<.04:continue
     pos=r[:3];col=r[15:18]*min(3.,.6+1.2*size)*float(self.look.get('emit_k',1.))
     dist=float(np.linalg.norm(pos-at))
     cand.append((dist/(.3+size),pos,col,4.+10.*min(size,1.5)))
  cand.sort(key=lambda x:x[0])
  # merge emitters closer than .6 so strings of lights don't use up all slots
  for _,pos,col,R in cand:
   if len(out)>=24:break
   for o in out:
    if np.linalg.norm(o[0]-pos)<.6:o[1][:]=o[1]+col*.5;break
   else:out.append((np.array(pos),np.array(col),R))
  return out
 def render(self,fixed,dy,cam,style,t,word,scale,fade=1,flash=0):
  c=self.ctx;p=self.p
  counts={}
  for k in sorted(set(fixed)|set(dy)):
   if k not in self.vs:   # first use of a 3D model: upload its mesh once
    from kit import models
    v=c.buffer(models.load(k[2:]));ib=self.vbs[k]=c.buffer(reserve=80*20000,dynamic=True)
    self.vs[k]=[c.vertex_array(pp,[(v,'3f 3f 3f','in_p','in_n','in_c'),(ib,'3f 3f 3f 3f 3f 4f 1f /i','ori','sz','X','Y','Z','tint','lay')],skip_errors=True)for pp in [self.p,self.sh]]
   offset=0
   if k in fixed:
    a=fixed[k];self.vbs[k].write(a);offset=a.nbytes
   if k in dy:
    a=dy[k];self.vbs[k].write(a,offset=offset);offset+=a.nbytes
   counts[k]=offset//80
  eye,at,fov=cam;eye=np.array(eye);at=np.array(at)
  f=1/tan(fov*pi/360)
  bank=style.get('bank',0.)*pi/180
  M=np.eye(4);M[:3,:3]=rot(0,0,bank)
  vp=V((f*16/9,0,0,0),(0,f,0,0),(0,0,-1.00045,-.10002),(0,0,-1,0))@M@view(eye,at)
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
  self.scene.use();self.scene.clear(depth=1)
  c.disable(self.gl.DEPTH_TEST)
  writeM(self.sky,'inv',np.linalg.inv(vp));self.sky['eye'].value=tuple(eye)
  self.sky['t'].value=t;self.sky['day'].value=style['day'];self.sky['fog'].value=style['fog'];self.sky['skyn'].value=tuple(style.get('sky',(.008,.018,.131)));self.sky['skyd'].value=tuple(style.get('sky_day',(.06,.51,.98)));self.sky['moonc'].value=tuple(style.get('moon',(.65,.84,1.)));self.skyva.render(vertices=3)
  writeM(p,'vp',vp);writeM(p,'sunVP',sv);p['eye'].value=tuple(eye);p['sun'].value=tuple(sun)
  for k in ['amb','key','mist','fog','L0','L1','L2','C0','C1','C2']:p[k].value=style.get(k,(0.,0.,0.))
  for k in ('amb','key'):p[k].value=tuple(float(x)*float(self.look.get(k+'_k',1.)) for x in style.get(k,(0.,0.,0.)))
  pl=self.emitters(fixed,dy,at,style)
  p['NL'].value=len(pl)
  if pl:
   p['PL'].value=[tuple(map(float,x[0])) for x in pl]+[(0.,0.,0.)]*(24-len(pl));p['PC'].value=[tuple(map(float,x[1])) for x in pl]+[(0.,0.,0.)]*(24-len(pl));p['PR'].value=[float(x[2]) for x in pl]+[1.]*(24-len(pl))
  p['gloss'].value=float(self.look.get('gloss',0.));p['hdr'].value=float(self.hdr)
  c.enable(self.gl.DEPTH_TEST)
  self.atlas.use(4)
  for k,n in counts.items():p['bevel'].value=int(k=='box');p['roundness'].value=self.rnd(k);p['isquad'].value=int(k=='quad');self.vs[k][0].render(instances=n)
  self.result.use();c.disable(self.gl.DEPTH_TEST);self.pic.build_mipmaps(max_level=6);self.pic.use(0);self.depth.use(3)
  self.title(word)
  if not word:size=(0.,0.)
  else:
   w,h=self.ctex.size;sc=min(scale,950/w);size=(w/1080*sc,h/1920*sc)
  self.post['csize'].value=size;self.post['fade'].value=fade;self.post['flash'].value=flash
  lk=dict(self.look);lk.update(style.get('grade',{}))
  for k in ('cy','sat','gain','lift','vig'):self.post[k].value=float(lk[k])
  self.post['hdr'].value=float(self.hdr);self.post['expo'].value=float(lk.get('exposure',1.));self.post['bloomk'].value=float(lk.get('bloom',1.));self.post['tmap'].value=float(lk.get('tonemap','agx')=='agx')
  dof=lk.get('dof',0.)*style.get('dof',1.);self.post['aperture'].value=float(dof)
  self.post['focus'].value=float(style.get('focus',np.linalg.norm(np.array(at)-np.array(eye))))
  self.post['warm'].value=tuple(lk['warm'])
  self.postva.render(vertices=3)
  return self.result.read(components=4)
