"""Deferred cel-shading renderer (GLSL on Blender's headless GPU module).
G-buffer -> shadow map -> ink edge detection -> toon composite -> 2x downsample."""
import gpu, numpy as np, zlib, struct, math
from gpu.types import (GPUShaderCreateInfo, GPUStageInterfaceInfo, GPUTexture, GPUFrameBuffer,
                       GPUVertFormat, GPUVertBuf, GPUIndexBuf, GPUBatch, Buffer)
gpu.init()
OW, OH = 1080, 1920
SS = 2
W, H = OW*SS, OH*SS
SHM = 3072

# ------------------------------------------------------------------ shaders
def _mk(name, vin, iface, fout, vs, fs, push=(), samplers=()):
    ci = GPUShaderCreateInfo()
    for i, (t, n) in enumerate(vin): ci.vertex_in(i, t, n)
    if iface:
        si = GPUStageInterfaceInfo(name + "_if")
        for q, t, n in iface: getattr(si, q)(t, n)
        ci.vertex_out(si)
    for i, (t, n) in enumerate(fout): ci.fragment_out(i, t, n)
    for t, n in push: ci.push_constant(t, n)
    for i, (t, n) in enumerate(samplers): ci.sampler(i, t, n)
    ci.vertex_source(vs); ci.fragment_source(fs)
    return gpu.shader.create_from_info(ci)

NOISE = """
float h21(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.0-2.0*f);
 return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y); }
float fbm(vec2 p){ float a=0.5,s=0.0; for(int i=0;i<5;i++){ s+=a*vn(p); p=mat2(1.6,1.2,-1.2,1.6)*p+7.3; a*=0.5;} return s/0.96875; }
"""

SOLID_VS = """
void main(){ gl_Position = VP*vec4(pos,1.0); vN=nor; vW=pos; vA=a0; vT=a1; fA=a0; }
"""
SOLID_FS = """
void main(){
  vec3 n = normalize(vN);
  float back = gl_FrontFacing ? 0.0 : 1.0;
  vec3 v = normalize(eye.xyz - vW);
  vec3 nc = mat3(V)*n;
  if(back>0.5) nc=-nc;
  float d = dot(vW-eye.xyz, fwd.xyz);
  // shadow
  vec4 ls = LVP*vec4(vW + n*(back>0.5?-1.0:1.0)*eye.w,1.0);
  vec2 suv = ls.xy*0.5+0.5; float sz = ls.z;
  float vis=0.0;
  if(fwd.w>0.5){
    for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++){
      float sd = texture(shm, suv+vec2(i,j)*0.0006).r;
      vis += (sz - 0.0012 > sd) ? 0.0 : 1.0; }
    vis/=9.0;
  } else vis=1.0;
  g0 = vec4(nc, d);
  g1 = vec4(back>0.5?fA.y:fA.x, fA.z, vA.w, vT.w);
  g2 = vec4(vT.rgb*0.5, vis);
}
"""
SHADOW_FS = "void main(){ o = vec4(gl_FragCoord.z*2.0-1.0,0,0,1); }"
SHADOW_VS = "void main(){ gl_Position = VP*vec4(pos,1.0); }"

OV_VS = "void main(){ gl_Position=vec4(pos.xy,0.0,1.0); vC=col; vS=ac; vD=pos.z; }"
OV_FS = """
void main(){
  float sd = texelFetch(tg0, ivec2(gl_FragCoord.xy),0).w;
  if(vD > sd + vS.z) discard;
  float c = clamp(vS.y*(1.0-abs(vS.x))+0.5,0.0,1.0)*vC.a;
  o = vec4(vC.rgb*c, c); o1 = vec4(vS.z>1.5e6 ? c : 0.0);      // bias 2e6: paint in the air, hides the ink of what lies behind it
}"""

QUAD_VS = "void main(){ gl_Position=vec4(pos.xy,0.0,1.0); uv=pos.xy*0.5+0.5; }"

EDGE_FS = """
vec4 P(int r,int m){ return texelFetch(tpar, ivec2(m,r),0); }
void test(ivec2 p, ivec2 dir, inout vec3 best){
  ivec2 lim=textureSize(tg0,0)-1;
  ivec2 q=clamp(p+dir,ivec2(0),lim), pm=clamp(p-dir,ivec2(0),lim), qq=clamp(p+2*dir,ivec2(0),lim);
  vec4 a0=texelFetch(tg0,p,0), b0=texelFetch(tg0,q,0);
  vec4 a1=texelFetch(tg1,p,0), b1=texelFetch(tg1,q,0);
  if(a1.y<0.5) a0.w=1e6; if(b1.y<0.5) b0.w=1e6;
  float w=0.0, inner=0.0; float mat = a0.w<b0.w ? a1.x : b1.x;
  int m=int(mat+0.5);
  vec4 lw=P(3,m); // x silhouette, y piece, z occlusion, w crease
  vec4 l2=P(4,m); // rgb inner line colour, w crease threshold
  float da=a0.w, db=b0.w;
  if(abs(a1.y-b1.y)>0.5){
    float ga=floor(a1.y/64.0+0.001), gb=floor(b1.y/64.0+0.001);
    if(a1.y<0.5||b1.y<0.5) w=lw.x; else if(ga!=gb) w=lw.x*0.8; else { w=lw.y; inner=1.0; }
    int mo=int((a0.w<b0.w ? b1.x : a1.x)+0.5); float fa=P(5,m).y;      // fringe over the forehead: only its hand-drawn contours carry ink
    if(fa>0.5 && fa<1.5 && P(5,mo).y>1.5) w=0.0;
  } else if(a1.y>0.5){
    vec4 c0=texelFetch(tg0,pm,0), d0=texelFetch(tg0,qq,0);
    vec4 c1=texelFetch(tg1,pm,0), d1=texelFetch(tg1,qq,0);
    float cc = (abs(c1.y-a1.y)<0.5)? c0.w : 2.0*da-db;
    float dd = (abs(d1.y-b1.y)<0.5)? d0.w : 2.0*db-da;
    float s1 = da + (da-cc), s2 = db + (db-dd);
    float jump = abs(da-db); 
    float e = min(abs(db - s1), abs(da - s2));
    e = min(e, jump);
    float thr = P(5,m).x*glob.x;
    float t = smoothstep(thr, thr*3.0, e);
    w = lw.z*t; inner=1.0;
    if(lw.w>0.0){
      float nd = min(dot(a0.xyz,b0.xyz), dot(c0.xyz,d0.xyz));
      float k = 1.0-smoothstep(l2.w-0.25, l2.w, nd);
      if(abs(c1.y-a1.y)<0.5 && abs(d1.y-b1.y)<0.5) w=max(w, lw.w*k);
    }
  }
  if(w>best.x) best=vec3(w, mat/255.0, inner);
}
void main(){ ivec2 p=ivec2(gl_FragCoord.xy); vec3 b=vec3(0);
  test(p,ivec2(1,0),b); test(p,ivec2(0,1),b);
  o=vec4(b,1.0); }
"""

COMP_FS = NOISE + """
vec4 P(int r,int m){ return texelFetch(tpar, ivec2(m,r),0); }
float bgt=1.0;      // paper texture of the backdrop at this pixel
vec3 background(vec2 px){ // px in 1080x1920, y down
  vec4 b0=P(20,0), b1=P(20,1), b2=P(20,2), b3=P(20,3), b4=P(20,4);
  float seed=b1.w;
  vec3 top=P(20,8).rgb, band=P(20,9).rgb, flo=P(20,10).rgb;
  float y=px.y;
  float cl=fbm(vec2(px.x/420.0+seed*3.1, px.y/210.0+seed));
  float cl2=fbm(vec2(px.x/130.0-seed, px.y/90.0+seed*2.0));
  float yy=y+(cl-0.5)*b0.w*1.6+(cl2-0.5)*b0.w*0.6;
  if(b1.z>0.0){ float ws=fbm(vec2((px.x-px.y)*0.0050+seed*1.7,(px.x+px.y)*0.0084-seed)); yy=mix(y, yy+(ws-0.5)*b1.y*1.75, smoothstep(0.0,0.8,(b0.x-y)/b1.y)); }      // slanting wisps along the upper edge of the haze
  float up=b1.y>0.0? exp(-pow(max(b0.x-yy,0.0)/b1.y,b1.z>0.0?b1.z:1.4)) : 1.0-smoothstep(0.0,1.0,(b0.x-yy)/b0.y);
  float dn=1.0-smoothstep(0.0,1.0,(y+(cl2-0.5)*30.0-b0.x)/b0.z);
  float k = b1.z>0.0? up*dn : (yy<b0.x? up: dn);
  vec3 basec = mix(top, flo, smoothstep(b0.x, b0.x+b0.z*1.1, y));
  k *= b1.z>0.0? 0.86+0.28*cl : 0.72+0.56*cl;
  vec3 c=mix(basec, band, clamp(k*b1.x,0.0,1.12));
  // cloth/paper weave + brush mottling
  float m1=fbm(px/26.0+seed*5.0), m2=vn(px*vec2(0.42,0.16)+seed)+vn(px*vec2(0.13,0.45)-seed);
  float m3=fbm(px/90.0-seed*2.0);
  float d1=fbm(vec2(px.x*0.9+px.y*0.5, px.y*0.35-px.x*0.2)/9.0+seed);
  bgt=1.0+(m1-0.5)*0.10+(m2-1.0)*0.040+(m3-0.5)*0.09+(d1-0.5)*0.07; c*=bgt;
  c+=vec3(-0.002,0.0,0.006)*(m3-0.5)*2.0;
  if(b1.z>0.0) c+=vec3(0.016,-0.005,0.004)*(fbm(px/210.0+seed*4.0)-0.5);      // patches leaning to violet or to teal
  // contact shadows
  for(int i=0;i<3;i++){ vec4 e=P(21,i); if(e.w>0.0){
     vec4 e2=P(22,i);
     vec2 q=(px-e.xy); q=vec2(q.x*cos(e2.x)+q.y*sin(e2.x), -q.x*sin(e2.x)+q.y*cos(e2.x))/vec2(e.z,e2.y);
     q.y/=max(1.0-e2.w*q.x,0.15);      // e2.z = where the edge begins to melt, e2.w = the shadow narrows along its axis
     float r=(e2.z>0.0? pow(pow(abs(q.x),2.8)+pow(abs(q.y),2.8),1.0/2.8) : length(q))+(cl2-0.5)*(e2.z>0.0?0.18:0.35); c*=1.0-e.w*(1.0-smoothstep(e2.z>0.0?e2.z:0.45,1.05,r)); } }
  return c;
}
void main(){
  ivec2 ip=ivec2(gl_FragCoord.xy);
  vec2 px=vec2(gl_FragCoord.x, glob.y-gl_FragCoord.y)/glob.z;
  vec4 g0=texelFetch(tg0,ip,0), g1=texelFetch(tg1,ip,0), g2=texelFetch(tg2,ip,0);
  vec3 col;
  float seed=P(20,1).w, mot=1.0;
  if(g1.y<0.5){ col=background(px); }
  else {
    int m=int(g1.x+0.5);
    vec4 lit=P(0,m), sha=P(1,m), hil=P(2,m), p5=P(5,m), dee=P(6,m);
    vec3 n=normalize(g0.xyz);
    vec3 L=normalize(P(20,16).xyz);
    float nl=dot(n,L)*0.5+0.5;
    float vis=smoothstep(0.35,0.65,g2.a);
    float wob=(fbm(px/38.0+seed)-0.5)*0.05;
    float e=p5.z;
    float s=smoothstep(sha.a-e, sha.a+e, nl+g1.z+wob);
    s=min(s, mix(1.0,vis,p5.w));
    vec3 li=lit.rgb, sh=sha.rgb;
    col=mix(sh, li, s);
    float dk=smoothstep(dee.a+0.012, dee.a-0.012, nl+g1.z+wob);
    col=mix(col, dee.rgb, dk);
    // soft gradient inside tones
    col*=1.0+(nl-0.6)*P(7,m).x;
    // watercolour mottling
    float t1=fbm(px/15.0+seed*2.0), t2=fbm(px/3.2+seed), t3=fbm(px/70.0+seed*4.0);
    float amp=lit.a*mix(1.35,1.0,s);
    mot=1.0+amp*((t1-0.5)*1.0+(t2-0.5)*0.75+(t3-0.5)*0.9); col*=mot;      // painted shade shapes share the paper texture of the material below
    col*=g2.rgb*2.0;
    // glossy paint highlight
    if(g1.w>0.001){
      vec3 Hh=normalize(P(20,17).xyz);
      float sp=dot(n,Hh);
      float hthr=P(20,17).w;
      float hk=smoothstep(hthr,hthr+0.012,sp+wob*0.3)*g1.w;
      float halo=smoothstep(hthr-0.13,hthr,sp)*g1.w*0.35;
      col=mix(col, mix(li,hil.rgb,0.6), halo*hil.a);
      col=mix(col, hil.rgb, clamp(hk,0.0,1.0)*hil.a);
    }
  }
  vec4 ov=texelFetch(tov,ip,0);
  col=col*(1.0-ov.a)+ov.rgb*mot;
  // palette: small corrections round typed colours (rows 26/27 and 28/29, blended by row 30), found for the colour without its paper texture
  { float tx=(g1.y<0.5)?mix(bgt,mot,ov.a):mot; vec3 q=col/tx, dg=vec3(0.0);
    for(int k=0;k<2;k++){ float u=P(30,0)[k]; if(u<=0.0) continue; vec3 d=vec3(0.0); float n=0.0;
      for(int i=0;i<30;i++){ vec4 g=P(26+2*k,i); if(g.w<=0.0) break; vec3 e=q-g.rgb; float w=exp(-dot(e,e)*g.w); d+=w*P(27+2*k,i).rgb; n+=w; }
      dg+=u*d/max(n,1.0); }
    col+=dg*tx; }
  // ink
  float cov=0.0; vec3 ink=vec3(0.07,0.055,0.05);
  float wmod=(0.82+0.42*fbm(px/46.0+seed*9.0))*texture(tfld,px/vec2(1080.0,1920.0)).r;      // tfld: pen pressure along the silhouettes
  ivec2 lim=textureSize(tedge,0)-1;
  int R=int(glob.w*glob.x+1.5);
  float bestm=0.0, besti=0.0;
  for(int j=-R;j<=R;j++) for(int i=-R;i<=R;i++){
    vec3 ed=texelFetch(tedge, clamp(ip+ivec2(i,j),ivec2(0),lim),0).xyz;
    if(ed.x>0.0){ float r=ed.x*glob.w*wmod; float c=clamp(r+0.5-length(vec2(i,j)),0.0,1.0)*clamp(ed.x*6.0,0.0,1.0);
      if(c>cov){cov=c;bestm=ed.y;besti=ed.z;} }
  }
  if(cov>0.0){ int mm=int(bestm*255.0+0.5); vec3 ic=P(4,mm).rgb; ink=mix(P(8,mm).rgb, ic, besti); 
     col=mix(col,ink,cov*0.96*(1.0-texelFetch(tcv,ip,0).r)); }
  // glow
  float hk=0.0; vec3 hc=vec3(0.0);
  for(int i=0;i<8;i++){ vec4 g=P(23,i); if(g.w>0.0){ vec4 gc=P(24,i); float r=length(px-g.xy);
     if(gc.w>0.0){ float k=exp(-max(r-g.z,0.0)/gc.w)*g.w; if(k>hk){ hk=k; hc=gc.rgb; } }      // halo round a disc: on the backdrop only
     else { r/=g.z; float k=exp(-r*r*2.2)*g.w*(0.12+0.88*smoothstep(0.12,0.32,max(col.r,max(col.g,col.b)))); col=1.0-(1.0-col)*(1.0-gc.rgb*k); } } }
  if(hk>0.0) col=1.0-(1.0-col)*(1.0-hc*hk*((g1.y<0.5)?1.0:0.10));
  // overall paper grain
  col*=1.0+(vn(px*0.9+seed)-0.5)*0.012;
  o=vec4(clamp(col,0.0,1.0),1.0);
}
"""
# 2x downsample with a soft lens: gaussian of .7 output pixels (the drawings of the reference have the same edge width); inks close to black sink a little
DOWN_FS = """
void main(){ ivec2 b=ivec2(gl_FragCoord.xy)*2, m=textureSize(tsrc,0)-1; vec3 c=vec3(0.0); float n=0.0;
  for(int j=-4;j<=5;j++) for(int i=-4;i<=5;i++){ vec2 d=vec2(i,j)-0.5; float w=exp(-0.5*dot(d,d)/2.21); vec3 q=texelFetch(tsrc,clamp(b+ivec2(i,j),ivec2(0),m),0).rgb;
    float l=max(q.r,max(q.g,q.b)); if(l<ip.x) q*=pow(max(l,1e-4)/ip.x,ip.y); c+=w*q; n+=w; }
  o=vec4(c/n,1.0); }
"""

class Renderer:
    def __init__(s):
        s.sh_solid = _mk("solid", [('VEC3','pos'),('VEC3','nor'),('VEC4','a0'),('VEC4','a1')],
            [('smooth','VEC3','vN'),('smooth','VEC3','vW'),('smooth','VEC4','vA'),('smooth','VEC4','vT'),('flat','VEC4','fA')],
            [('VEC4','g0'),('VEC4','g1'),('VEC4','g2')], SOLID_VS, SOLID_FS,
            push=[('MAT4','VP'),('MAT4','V'),('MAT4','LVP'),('VEC4','eye'),('VEC4','fwd')], samplers=[('FLOAT_2D','shm')])
        s.sh_shadow = _mk("shadow", [('VEC3','pos')], [], [('VEC4','o')], SHADOW_VS, SHADOW_FS, push=[('MAT4','VP')])
        s.sh_ov = _mk("ov", [('VEC3','pos'),('VEC4','col'),('VEC3','ac')],
            [('smooth','VEC4','vC'),('no_perspective','VEC3','vS'),('smooth','FLOAT','vD')], [('VEC4','o'),('VEC4','o1')], OV_VS, OV_FS, samplers=[('FLOAT_2D','tg0')])
        q = [('VEC2','pos')]; uvi=[('smooth','VEC2','uv')]
        s.sh_edge = _mk("edge", q, uvi, [('VEC4','o')], QUAD_VS, EDGE_FS, push=[('VEC4','glob')],
                        samplers=[('FLOAT_2D','tg0'),('FLOAT_2D','tg1'),('FLOAT_2D','tpar')])
        s.sh_comp = _mk("comp", q, uvi, [('VEC4','o')], QUAD_VS, COMP_FS, push=[('VEC4','glob')],
                        samplers=[('FLOAT_2D','tg0'),('FLOAT_2D','tg1'),('FLOAT_2D','tg2'),('FLOAT_2D','tov'),('FLOAT_2D','tedge'),('FLOAT_2D','tpar'),('FLOAT_2D','tcv'),('FLOAT_2D','tfld')])
        s.sh_down = _mk("down", q, uvi, [('VEC4','o')], QUAD_VS, DOWN_FS, push=[('VEC4','ip')], samplers=[('FLOAT_2D','tsrc')]); s.ink=(.133,0.)      # inks darker than ink[0] sink by the power ink[1]
        T = lambda f, sz=(W,H): GPUTexture(sz, format=f)
        s.g0,s.g1,s.g2 = T('RGBA32F'),T('RGBA32F'),T('RGBA8')
        s.dep = T('DEPTH_COMPONENT32F')
        s.fb = GPUFrameBuffer(depth_slot=s.dep, color_slots=[s.g0,s.g1,s.g2])
        s.tsh = T('R32F',(SHM,SHM)); s.dsh=T('DEPTH_COMPONENT32F',(SHM,SHM))
        s.fbsh = GPUFrameBuffer(depth_slot=s.dsh, color_slots=[s.tsh])
        s.tov = T('RGBA16F'); s.tcv = T('RGBA16F'); s.fbov=GPUFrameBuffer(color_slots=[s.tov,s.tcv])
        s.ted = T('RGBA16F'); s.fbed=GPUFrameBuffer(color_slots=[s.ted])
        s.tc = T('RGBA16F'); s.fbc=GPUFrameBuffer(color_slots=[s.tc])
        s.out = T('RGBA8',(OW,OH)); s.fbo=GPUFrameBuffer(color_slots=[s.out])
        f=GPUVertFormat(); f.attr_add(id='pos',comp_type='F32',len=2,fetch_mode='FLOAT')
        vb=GPUVertBuf(f,3); vb.attr_fill('pos',np.array([[-1,-1],[3,-1],[-1,3]],np.float32))
        s.quad=GPUBatch(type='TRIS',buf=vb)

    def batch(s, fmt, arrs, F):
        f=GPUVertFormat()
        for (n,l) in fmt: f.attr_add(id=n,comp_type='F32',len=l,fetch_mode='FLOAT')
        vb=GPUVertBuf(f,len(arrs[0]))
        for (n,l),a in zip(fmt,arrs): vb.attr_fill(n, np.ascontiguousarray(a,np.float32))
        ib=GPUIndexBuf(type='TRIS',seq=np.ascontiguousarray(F,np.int32))
        return GPUBatch(type='TRIS',buf=vb,elem=ib)

    def render(s, scene, cam, par, lw=4.2, dthr=0.004, shadows=True, sh_center=(0,0,0.8), sh_rad=1.3, sh_off=0.004):
        """scene: Geo; cam: Camera; par: (rows,ncol,4) float param table"""
        V,F,N,A0,A1,cast = scene.collect()
        pt=GPUTexture((par.shape[1],par.shape[0]),format='RGBA32F',data=Buffer('FLOAT',par.size,par.astype(np.float32).ravel()))
        L = cam.cam_to_world_dir(par[20,16,:3])
        LVP = ortho_light(L, np.array(sh_center,float), sh_rad)
        gs=gpu.state
        gs.face_culling_set('NONE')
        if len(V):
            sb=s.batch([('pos',3)],[V], F[cast])
            with s.fbsh.bind():
                gs.active_framebuffer_get().clear(color=(1,1,1,1),depth=1.0)
                gs.viewport_set(0,0,SHM,SHM)
                gs.depth_test_set('LESS_EQUAL'); gs.depth_mask_set(True); gs.blend_set('NONE')
                s.sh_shadow.bind(); s.sh_shadow.uniform_float('VP',mat(LVP)); sb.draw(s.sh_shadow)
        with s.fb.bind():
            fb=gs.active_framebuffer_get(); fb.clear(color=(0,0,0,0),depth=1.0)
            gs.viewport_set(0,0,W,H)
            # far depth for background
            if len(V):
                gs.depth_test_set('LESS_EQUAL'); gs.depth_mask_set(True); gs.blend_set('NONE')
                sh=s.sh_solid; sh.bind()
                sh.uniform_float('VP',mat(cam.VP)); sh.uniform_float('V',mat(cam.V)); sh.uniform_float('LVP',mat(LVP))
                sh.uniform_float('eye',(*cam.eye,sh_off)); sh.uniform_float('fwd',(*cam.f,1.0 if shadows else 0.0))
                sh.uniform_sampler('shm',s.tsh)
                b=s.batch([('pos',3),('nor',3),('a0',4),('a1',4)],[V,N,A0,A1],F); b.draw(sh)
        gs.depth_test_set('NONE'); gs.depth_mask_set(False)
        glob=(dthr,float(H),float(SS),lw)
        with s.fbed.bind():
            gs.viewport_set(0,0,W,H)
            sh=s.sh_edge; sh.bind(); sh.uniform_float('glob',glob)
            sh.uniform_sampler('tg0',s.g0); sh.uniform_sampler('tg1',s.g1); sh.uniform_sampler('tpar',pt); s.quad.draw(sh)
        P,C,S,OF = scene.collect_overlay(cam)
        with s.fbov.bind():
            gs.active_framebuffer_get().clear(color=(0,0,0,0)); gs.viewport_set(0,0,W,H)
            if len(P):
                gs.blend_set('ALPHA_PREMULT'); sh=s.sh_ov; sh.bind(); sh.uniform_sampler('tg0',s.g0)
                b=s.batch([('pos',3),('col',4),('ac',3)],[P,C,S],OF); b.draw(sh); gs.blend_set('NONE')
        with s.fbc.bind():
            gs.viewport_set(0,0,W,H)
            fd=getattr(scene,'field',None); fd=np.ones((2,2),np.float32) if fd is None else fd; tf=GPUTexture((fd.shape[1],fd.shape[0]),format='R32F',data=Buffer('FLOAT',fd.size,fd.astype(np.float32).ravel())); tf.filter_mode(True); tf.extend_mode('EXTEND')
            sh=s.sh_comp; sh.bind(); sh.uniform_float('glob',(float(max(1.,fd.max())),*glob[1:])); sh.uniform_sampler('tfld',tf)
            for n,t in (('tg0',s.g0),('tg1',s.g1),('tg2',s.g2),('tov',s.tov),('tedge',s.ted),('tpar',pt),('tcv',s.tcv)): sh.uniform_sampler(n,t)
            s.quad.draw(sh)
        with s.fbo.bind():
            gs.viewport_set(0,0,OW,OH)
            s.sh_down.bind(); s.tc.filter_mode(True); s.sh_down.uniform_sampler('tsrc',s.tc); s.sh_down.uniform_float('ip',(max(s.ink[0],1e-3),s.ink[1],0.,0.)); s.quad.draw(s.sh_down)
            buf=gs.active_framebuffer_get().read_color(0,0,OW,OH,4,0,'UBYTE')
        im=np.array(buf,dtype=np.uint8).reshape(OH,OW,4)[::-1,:,:3]
        return im

def mat(m):
    from mathutils import Matrix
    return Matrix([list(map(float,r)) for r in m])

def ortho_light(L, c, r):
    L=L/np.linalg.norm(L); up=np.array([0,0,1.]) if abs(L[2])<0.95 else np.array([0,1.,0])
    x=np.cross(up,L); x/=np.linalg.norm(x); y=np.cross(L,x)
    V=np.eye(4); V[0,:3]=x; V[1,:3]=y; V[2,:3]=L
    V[:3,3]=-V[:3,:3]@(c+L*r*2)
    P=np.diag([1/r,1/r,-1/(2*r),1.]); P[2,3]=-1.0
    # view z in [-4r,0] -> ndc [-1,1]
    return P@V

class Camera:
    def __init__(s, eye, target, fov=30., roll=0., near=0.02, far=60., shift=(0,0)):
        """fov = vertical field of view in degrees; roll in degrees"""
        s.eye=np.array(eye,float); t=np.array(target,float)
        f=t-s.eye; f/=np.linalg.norm(f); up=np.array([0,0,1.])
        if abs(f[2])>0.999: up=np.array([0,1.,0])
        r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f)
        a=math.radians(roll); r,u=r*math.cos(a)+u*math.sin(a), u*math.cos(a)-r*math.sin(a)
        s.f,s.r,s.u=f,r,u
        V=np.eye(4); V[0,:3]=r; V[1,:3]=u; V[2,:3]=-f; V[:3,3]=-V[:3,:3]@s.eye; s.V=V
        s.k=1/math.tan(math.radians(fov)/2); asp=OW/OH
        P=np.zeros((4,4)); P[0,0]=s.k/asp; P[1,1]=s.k; P[2,2]=-(far+near)/(far-near); P[2,3]=-2*far*near/(far-near); P[3,2]=-1
        P[0,2]=shift[0]; P[1,2]=shift[1]
        s.P=P; s.VP=P@V; s.shift=shift; s.asp=asp
    def cam_to_world_dir(s,d): return s.r*d[0]+s.u*d[1]-s.f*d[2]
    def project(s,p):
        """-> ndc x, ndc y, linear depth"""
        p=np.asarray(p,float); q=p-s.eye; x=q@s.r; y=q@s.u; d=np.maximum(q@s.f,1e-4)
        return np.stack([s.P[0,0]*x/d-s.shift[0], s.P[1,1]*y/d-s.shift[1], d],-1)
    def pix(s,p):
        """-> pixel coords in the 1080x1920 frame"""
        q=s.project(p); return np.stack([(q[...,0]+1)*OW/2,(1-q[...,1])*OH/2,q[...,2]],-1)
    def unpix(s,x,y,d):
        """screen pixel (1080x1920) at linear depth d -> world"""
        x,y,d=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float),np.asarray(d,float))
        nx=x/OW*2-1+s.shift[0]; ny=1-y/OH*2+s.shift[1]
        return s.eye+(s.r*(nx/s.P[0,0]*d)[...,None]+s.u*(ny/s.P[1,1]*d)[...,None]+s.f*d[...,None])
    def px_size(s,d): return d*2/(s.P[1,1]*OH)

def save_png(path, im):
    h,w=im.shape[:2]; raw=np.concatenate([np.zeros((h,1),np.uint8),im.reshape(h,-1)],1).tobytes()
    ch=lambda t,d: struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw,1))+ch(b'IEND',b''))
