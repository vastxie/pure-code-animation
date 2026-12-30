// A small, orthographic cel renderer. World units after camera transform are
// in 1080-wide gate coordinates. z increases toward lens. No texture loader.
#include <cmath>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <array>
using namespace std;
namespace {
using byte3=uint8_t;
constexpr float FARZ=-1e10f;
int W,H;
float S;
byte3 *film;
struct C{
    float r,g,b;
    C(float x,float y,float z):r(x),g(y),b(z){}
    C(int hex):r((hex>>16)&255),g((hex>>8)&255),b(hex&255){}
    C operator*(float a)const{return {r*a,g*a,b*a};}
    C operator+(C a)const{return {r+a.r,g+a.g,b+a.b};}
};
inline C mix(C a,C b,float f){return a*(1-f)+b*f;}
inline float sat(float x){return min(max(x,0.f),1.f);}
inline float ss(float a,float b,float x){float u=sat((x-a)/(b-a));return u*u*(3-2*u);}
inline int bytec(float x){return int(min(255.f,max(x+0.5f,0.f)));}
inline void paint(int p,C c,float a){
    auto q=film+p*3;
    if(a<0.999f)c=mix(C(q[0],q[1],q[2]),c,a);
    q[0]=bytec(c.r); q[1]=bytec(c.g); q[2]=bytec(c.b);
}
struct Clip {int lo,hi; vector<vector<pair<int,int>>> lines;};
vector<Clip> clips;
inline bool valid(int x,int y){
    if(clips.empty())return true;
    auto &c=clips.back();
    if(y<c.lo||y>=c.hi)return false;
    for(auto ab:c.lines[y-c.lo]){
        if(x<ab.first)return false;
        if(x<ab.second)return true;
    }
    return false;
}
template<class Fn> inline void spans(int y,int l,int r, Fn fn){
    if(r<=l)return;
    if(clips.empty()){fn(l,r);return;}
    auto &c=clips.back();
    if(y<c.lo||y>=c.hi)return;
    for(auto ab:c.lines[y-c.lo]){
        if(r<=ab.first)return;
        if(l<ab.second)fn(max(l,ab.first),min(r,ab.second));
    }
}
struct Box {int l=999999,t=999999,r=0,b=0;
    bool empty()const{return r<=l||b<=t;}
    void extend(Box v){if(v.empty())return;l=min(l,v.l);t=min(t,v.t);r=max(r,v.r);b=max(b,v.b);}
};
struct P{float x,y,z;};
struct MeshBuffer{
    vector<float> z;
    Box box;
    void reset(){
        if(z.size()!=W*H){z.assign(W*H,FARZ);}
        else if(!box.empty()){
            for(int y=box.t;y<box.b;y++)fill(z.begin()+y*W+box.l,z.begin()+y*W+box.r,FARZ);
        }
        box=Box{};
    }
    // linear depth inside an orthographic triangle
    void tri(P a,P b,P c){
        int x0=max(0,int(ceilf(min({a.x,b.x,c.x})))), x1=min(W,int(floorf(max({a.x,b.x,c.x})))+1);
        int y0=max(0,int(ceilf(min({a.y,b.y,c.y})))), y1=min(H,int(floorf(max({a.y,b.y,c.y})))+1);
        if(x0>=x1||y0>=y1)return;
        float bx=b.x-a.x,by=b.y-a.y,cx=c.x-a.x,cy=c.y-a.y;
        float det=bx*cy-by*cx;
        if(fabs(det)<1e-8f)return;
        float inv=1/det;
        bx*=inv;by*=inv;cx*=inv;cy*=inv;
        box.extend({x0,y0,x1,y1});
        for(int y=y0;y<y1;y++){
            float dy=y-a.y;
            float *p=z.data()+y*W;
            for(int x=x0;x<x1;x++){
                float dx=x-a.x, u=dx*cy-dy*cx, v=dy*bx-dx*by;
                if(u>=-0.00001f&&v>=-0.00001f&&u+v<=1.00001f)p[x]=max(p[x],a.z+(b.z-a.z)*u+(c.z-a.z)*v);
            }
        }
    }
};
MeshBuffer zb,aux;
void dot(float x,float y,float r,C col,float alpha){
    float rad=r+0.5f;
    int t=max(0,int(ceilf(y-rad))),b=min(H,int(floorf(y+rad))+1);
    for(int j=t;j<b;j++){
        float dy=j-y,d2=rad*rad-dy*dy;
        if(d2<=0)continue;
        float dx=sqrtf(d2);
        spans(j,max(0,int(ceilf(x-dx))),min(W,int(floorf(x+dx))+1),[&](int l,int h){
            for(int i=l;i<h;i++)paint(j*W+i,col,alpha*sat(rad-sqrtf((i-x)*(i-x)+dy*dy)));
        });
    }
}
struct Sample {int x,y; float r,a;};
}
extern "C"{
void start(int w,int h,float s,byte3* img){
    film=img;W=w;H=h;S=s;
    clips.clear();
    if(!zb.z.empty()){zb.box={0,0,W,H};aux.box=zb.box;}
}
// Closed contour, winding fill. Clip volumes are intersections of existing
// projected shapes with a newly projected surface, constructed at draw time.
void region(int n,const float* xy,int col,float alpha,int doclip){
    if(n<2 && !doclip)return;
    int yl=H,yh=0;
    for(int i=0;i<n;i++){
        int iy=int(ceilf(xy[i*2+1]*S-.5f));
        yl=min(yl,iy);yh=max(yh,iy);
    }
    yl=max(yl,0);yh=max(yl,min(H,yh));
    vector<vector<pair<float,int>>> crossings(yh-yl);
    for(int i=0,j=n-1;i<n;j=i++){
        float x=xy[2*i]*S-.5f,y=xy[2*i+1]*S-.5f;
        float a=xy[2*j]*S-.5f,b=xy[2*j+1]*S-.5f;
        if(y==b)continue;
        int wind=y<b?1:-1;
        if(wind<0){swap(y,b);swap(x,a);}
        float grad=(a-x)/(b-y);
        int end=min(yh,int(ceilf(b)));
        for(int iy=max(yl,int(ceilf(y)));iy<end;iy++)crossings[iy-yl].emplace_back(x+(iy-y)*grad,wind);
    }
    Clip out;
    if(doclip){out.lo=yl;out.hi=yh;out.lines.resize(yh-yl);}
    C c(col);
    int cr=bytec(c.r),cg=bytec(c.g),cb=bytec(c.b);
    for(int y=yl;y<yh;y++){
        auto &line=crossings[y-yl];
        sort(line.begin(),line.end());
        int wind=0,first=0;
        for(auto t:line){
            int xx=int(ceilf(t.first));
            if(wind==0)first=xx;
            wind+=t.second;
            if(wind==0)spans(y,max(first,0),min(xx,W),[&](int l,int r){
                if(doclip)out.lines[y-yl].emplace_back(l,r);
                else if(alpha>=.9999f){
                    auto p=film+3*(y*W+l);
                    for(int i=l;i<r;i++,p+=3){p[0]=cr;p[1]=cg;p[2]=cb;}
                }else for(int i=l;i<r;i++)paint(y*W+i,c,alpha);
            });
        }
    }
    if(doclip)clips.push_back(std::move(out));
}
void unclip(){clips.pop_back();}
// Stencil for markings painted directly on the visible surface of the last
// object. Intersect the object coverage (from our rasterizer) and clip stack.
void surfaceStencil(){
    Clip out{};
    auto b=zb.box;
    if(!b.empty()){
        out.lo=b.t;out.hi=b.b;out.lines.resize(b.b-b.t);
        for(int y=b.t;y<b.b;y++){
            auto base=y*W;
            spans(y,b.l,b.r,[&](int l,int r){
                int a=l;
                for(int x=l;x<=r;x++){
                    if(x==r||zb.z[base+x]<-1e8){
                        if(x>a)out.lines[y-b.t].emplace_back(a,x);
                        a=x+1;
                    }
                }
            });
        }
    }
    clips.push_back(std::move(out));
}
// Tapered ink along a space curve. Last component is local diameter.
void nib(int n,const float* xyr,int col,float alpha){
    C c(col);
    for(int i=1;i<n;i++){
        auto p=xyr+3*i;
        float x0=p[-3]*S-.5f,y0=p[-2]*S-.5f,r0=p[-1]*S*.5f;
        float x1=p[0]*S-.5f,y1=p[1]*S-.5f,r1=p[2]*S*.5f;
        float dx=x1-x0,dy=y1-y0,maxr=max(r1,r0)+.5f;
        float inv=1/max(.00000001f,dx*dx+dy*dy);
        int l=max(0,int(ceilf(min(x0,x1)-maxr))),r=min(W,int(floorf(max(x0,x1)+maxr))+1);
        if(l>=r)continue;
        int t=max(0,int(ceilf(min(y0,y1)-maxr))),b=min(H,int(floorf(max(y0,y1)+maxr))+1);
        for(int y=t;y<b;y++){
            int xl=l,xr=r;
            if(abs(dy)>maxr){
                float ax=x0+(y-y0)*dx/dy,rd=maxr*(1+abs(dx/dy));
                xl=max(xl,int(ceilf(ax-rd)));xr=min(xr,int(floorf(ax+rd))+1);
            }
            spans(y,xl,xr,[&](int ll,int rr){
                for(int x=ll;x<rr;x++){
                    float u=sat(((x-x0)*dx+(y-y0)*dy)*inv),rad=r0+u*(r1-r0);
                    float a=x-x0-dx*u,b=y-y0-dy*u,d=a*a+b*b;
                    if(d<(rad+.5f)*(rad+.5f))paint(y*W+x,c,alpha*sat(rad+.5f-sqrtf(d))*sat(2*rad+.15f));
                }
            });
        }
    }
}
void soft(float cx,float cy,float ax,float ay,float bx,float by,int rgb,float a,float sharp){
    cx=cx*S-.5f;cy=cy*S-.5f;ax*=S;ay*=S;bx*=S;by*=S;
    float dx=sqrtf(ax*ax+bx*bx),dy=sqrtf(ay*ay+by*by);
    float det=ax*by-ay*bx;
    if(abs(det)<.00001f)return;
    ax/=det;ay/=det;bx/=det;by/=det;
    int l=max(0,int(ceilf(cx-dx))),r=min(W,int(floorf(cx+dx))+1),t=max(0,int(ceilf(cy-dy))),b=min(H,int(floorf(cy+dy))+1);
    C col(rgb);
    for(int y=t;y<b;y++)spans(y,l,r,[&](int ll,int rr){
        for(int x=ll;x<rr;x++){
            float u=(x-cx)*by-(y-cy)*bx,v=(y-cy)*ax-(x-cx)*ay;
            float f=1-u*u-v*v;
            if(f>0)paint(y*W+x,col,a*(sharp==2?f*f:powf(f,sharp)));
        }
    });
}
void clearZ(){zb.reset();}
void surface(int nr,int nc,P* pts,float k){
    auto &m=k>0?aux:zb;
    if(k>0)m.reset();
    for(int j=0;j<nr*nc;j++){pts[j].x=pts[j].x*S-.5f;pts[j].y=pts[j].y*S-.5f;pts[j].z*=S;}
    for(int i=0;i<nr-1;i++)for(int j=0;j<nc-1;j++){
        auto p=pts+i*nc+j;
        m.tri(p[0],p[1],p[nc]);m.tri(p[1],p[nc+1],p[nc]);
    }
    if(k>0&&!m.box.empty()){
        k*=S;
        Box b=m.box;
        zb.box.extend(b);
        for(int y=b.t;y<b.b;y++)for(int x=b.l;x<b.r;x++){
            int p=y*W+x; float a=zb.z[p],d=aux.z[p],e=max(0.f,k-abs(a-d));
            zb.z[p]=max(a,d)+e*e*.25f/k;
        }
    }
}
// Height derivatives from visible surfaces. Separate paint, cloth and enamel
// parameters let the same geometry lose its wet specular as it sets.
// Projected surface-tension filter. A normalized convolution on the
// front surface rounds the meniscus between intersecting wet sweeps.
void relax(float radius) {
    if (radius<=0||zb.box.empty()) return;
    Box b=zb.box;
    int w=b.r-b.l,h=b.b-b.t,n=w*h;
    int R=std::max(1,int(S*radius*.66f));
    std::vector<float> v(n),a(n),tmp(n),tm(n);
    for(int y=0;y<h;y++)for(int x=0;x<w;x++){
        int p=(y+b.t)*W+x+b.l;
        if(zb.z[p]>-1.e8f){v[y*w+x]=zb.z[p];a[y*w+x]=1;}
    }
    auto pass=[&](int width,int height){
        for(int y=0;y<height;y++){
            double z=0,c=0;
            int base=y*width;
            for(int i=-R;i<width;i++){
                if(i+R<width){z+=v[base+i+R];c+=a[base+i+R];}
                if(i<0)continue;
                if(i>R){z-=v[base+i-R-1];c-=a[base+i-R-1];}
                tmp[i*height+y]=z/(2*R+1);
                tm[i*height+y]=c/(2*R+1);
            }
        }
        v.swap(tmp);a.swap(tm);
    };
    pass(w,h);pass(h,w);
    pass(w,h);pass(h,w);
    for(int y=0;y<h;y++)for(int x=0;x<w;x++){
        int k=y*w+x,p=(y+b.t)*W+x+b.l;
        if(a[k]>.001 && zb.z[p]>-1.e8f){
            float f=ss(.41f,.93f,a[k]);
            zb.z[p]=zb.z[p]*(1-f)+v[k]/a[k]*f;
        }
    }
}
void expose(int base,int shadow,int hi,int outline,float diameter,float gain,float gloss,float edge,float edgeDepth,float shine,float fileAlpha,float lightx,float lighty,float flatness,float penMod){
    if(zb.box.empty())return;
    auto b=zb.box;
    vector<Sample> lines;
    C c(base),sh(shadow),spec(hi),ink(outline);
    auto z=zb.z.data();
    float d=diameter*S*.5f;
    float lz=sqrtf(max(.01f,1-lightx*lightx-lighty*lighty));
    int h=max(1,int(2.0f*S+.5f));
    for(int y=b.t;y<b.b;y++)spans(y,b.l,b.r,[&](int l,int r){
        for(int x=l;x<r;x++){
            int p=y*W+x; float a=z[p]; if(a<=FARZ+1)continue;
            float left=x?z[p-1]:a,right=x<W-1?z[p+1]:a,up=y?z[p-W]:a,down=y<H-1?z[p+W]:a;
            float low=min(min(left,right),min(up,down));
            float step=a-low;
            bool rim=low<-1.e8f;
            if(d>0 && (rim || (edge>0&&step>edgeDepth*S))){
                float k=rim?1:edge*(.35f+.65f*ss(edgeDepth*S,edgeDepth*4*S,step));
                if(penMod>0)k*=1.f+penMod*(.54f*sinf(x/S*.044f+y/S*.03f)+.46f*sinf(y/S*.09f));
                lines.push_back({x,y,d*k,min(1.f,k*4.f)});
            }
            if(gain<.0001f && gloss<.0001f){paint(p,c,fileAlpha);continue;}
            auto fetch=[&](int i){float u=z[i];return u<FARZ*.5f?a-2*h:u;};
            float lft=x>=h?fetch(p-h):a, rgt=x+h<W?fetch(p+h):a, top=y>=h?fetch(p-h*W):a, bot=y+h<H?fetch(p+h*W):a;
            float dx=(lft-rgt)/(2*h),dy=(top-bot)/(2*h);
            float il=1.f/sqrtf(1+dx*dx+dy*dy);
            float nx=dx*il,ny=dy*il,nz=il;
            float ndl=nx*lightx+ny*lighty+nz*lz;
            float ao=sat(.30f*((lft+rgt+top+bot-4*a)/h-.15f));
            float term=.13f*ss(.96f,-.2f,ndl)+.12f*ss(.64f,.30f,ndl)+.68f*ss(.15f+flatness,.09f+flatness,ndl)+ao*.38f;
            C clr=mix(c,sh,sat(term*gain));
            if(gloss>0){
                // Elliptical softboxes in half-vector space.
                float hx=nx-(lightx*.72f+shine),hy=ny-lighty*.70f;
                float rr=(hx*hx*12.f+hy*hy*4.6f)/(max(nz,.15f)+.1f);
                float ax=nx-.57f+shine*.5f,ay=ny+.50f;
                float sec=ax*ax*30+ay*ay*9;
                float specular=.20f*ss(1.4f,.35f,rr)+.77f*ss(.35f,.215f,rr)+.35f*ss(.32f,.18f,sec);
                specular+=.16f*ss(.20f,.10f,nz)*ss(.15f,.45f,ndl);
                clr=mix(clr,spec,sat(specular*gloss));
            }
            paint(p,clr,fileAlpha);
        }
    });
    for(auto o:lines)dot(o.x,o.y,o.r,ink,fileAlpha*o.a);
}
}
