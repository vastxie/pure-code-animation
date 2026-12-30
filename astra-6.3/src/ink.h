// Local cel renderer. World coordinates are in rig units, film gate is 270 x 480.
#pragma once
#include <cairo.h>
#include <vector>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <algorithm>
#include <cstdint>
#include <initializer_list>
using std::clamp; using std::min; using std::max; using std::vector; using std::abs; using std::pair; using std::initializer_list; using std::reverse; using std::swap;
using D=double;
const D pi=M_PI, rad=pi/180;
D sat(D x){return clamp(x,0.,1.);}
D smooth(D x){x=sat(x);return x*x*(3-2*x);}
D remap(D x,D a,D b){return sat((x-a)/(b-a));}
D sm(D x,D a,D b){return smooth((x-a)/(b-a));}
template<class T>T mix(T a,T b,D t){return a+(b-a)*t;}
D sq(D x){return x*x;}
struct V{
 D x=0,y=0;
 V operator+(V b)const{return {x+b.x,y+b.y};}
 V operator-(V b)const{return {x-b.x,y-b.y};}
 V operator*(D f)const{return {x*f,y*f};}
 D len()const{return hypot(x,y);}
 V unit()const{return *this*(1/max(.0001,len()));}
 V perp()const{return {-y,x};}
 V rot(D d)const{D u=rad*d;return {x*cos(u)-y*sin(u),x*sin(u)+y*cos(u)};}
};
V polar(D r,D a){return V{r,0}.rot(a);}
D angle(V p){return atan2(p.y,p.x)/rad;}
struct XYZ{D x,y,z;
 XYZ yaw(D d)const{D a=d*rad;return {cos(a)*x+sin(a)*z,y,cos(a)*z-sin(a)*x};}
 V view(D el=0,D dist=1e6)const{D a=el*rad,k=dist/(dist-z*cos(a)+y*sin(a));return {x*k,(y*cos(a)+z*sin(a))*k};}
};
using List=vector<V>;
using Key=initializer_list<pair<D,D>>;
int F,W,H;
D T; // Time in frames
D key(Key k,D time=T,D ease=.0){
 auto a=k.begin(); if(time<=a->first)return a->second;
 for(auto b=a+1;b!=k.end();a++,b++)if(time<=b->first){D u=(time-a->first)/(b->first-a->first); return mix(a->second,b->second,mix(u,smooth(u),ease));}
 return a->second;
}
D stepf(D a,D b){return sm(T,a,b);}
D uhash(uint32_t x){x^=x>>16;x*=0x85ebca6b;x^=x>>13;x*=0xc2b2ae35;x^=x>>16;return x*(1./4294967296.);}
D noise(D x,D y){int i=floor(x),j=floor(y);D u=smooth(x-i),v=smooth(y-j);uint32_t ix=i+73981u*j;
 return mix(mix(uhash(ix),uhash(ix+1),u),mix(uhash(ix+73981),uhash(ix+73982),u),v)-.5;}
using C=unsigned;
const C none=0xffffffff,black=0x130d14,white=0xfffdfa,
skin=0xfbe7dc,skin2=0xf0cabc,skin3=0xe5b5a5,skinl=0xfff8f0,
boot=0xc9a796,boot2=0xa68274,boot3=0x856559,bootl=0xf8ddcb,
ivory=0xfaf6ef,ivshade=0xe1d5cb,ivdeep=0xbdaea3,
blue=0xb8c0ce,blues=0x9199a6,blue2=0x747d89,blue3=0x626872,bluel=0xf2f5fc,
belt=0xda9580,belt2=0xb67461,belts=0x935644,
bag=0xa86c5b,bags=0x804d42,gold=0xf1c77d,golds=0xc4914f,goldl=0xfff1b8,
cors=0x70534c,corss=0x553c36,corsl=0xa0776a,
hair=0xfcead1,hairs=0xe6caad,haird=0xc59e7d,hairl=0xfff8ee;
C blend(C a,C b,D f){f=sat(f);C r=0;for(int i:{0,8,16})r|=(int(mix(D((a>>i)&255),D((b>>i)&255),f)+.5)<<i);return r;}
D R(C c){return (c>>16&255)/255.;}D G(C c){return (c>>8&255)/255.;}D B(C c){return (c&255)/255.;}
cairo_t *ctx;
D pen=1.15; C ink=black;
void push(){cairo_save(ctx);}
void pop(){cairo_restore(ctx);}
void trans(D x,D y){cairo_translate(ctx,x,y);}
void trans(V p){trans(p.x,p.y);}
void rot(D d){cairo_rotate(ctx,d*rad);}
void scale(D x,D y){cairo_scale(ctx,abs(x)<.00001?.00001:x,abs(y)<.00001?.00001:y);}
void scale(D x){scale(x,x);}
void at(D x,D y,D sx=1,D sy=1,D deg=0){push();trans(x,y);rot(deg);scale(sx,sy);}
void at(V p,D sx=1,D sy=1,D deg=0){at(p.x,p.y,sx,sy,deg);}
void src(C c,D a=1){cairo_set_source_rgba(ctx,R(c),G(c),B(c),sat(a));}
void stop(cairo_pattern_t*p,D u,C c,D opacity=1){cairo_pattern_add_color_stop_rgba(p,u,R(c),G(c),B(c),opacity);}
D magnify(){cairo_matrix_t m;cairo_get_matrix(ctx,&m);return sqrt(abs(m.xx*m.yy-m.xy*m.yx))*270/W;}
D pw(D base=1){D m=magnify();return base*pen*(.65+.11*min(2.,m))/(m+.0001);}
void line(D w=1,C c=0,D a=1){if(w<=0||a<=0){cairo_new_path(ctx);return;}src(c?c:ink,a);cairo_set_line_width(ctx,pw(w));cairo_stroke(ctx);}
void fill(C col,D w=0,D opacity=1,C c=0){if(col!=none){src(col,opacity);cairo_fill_preserve(ctx);}line(w,c,opacity);}
void grad(C a,C b,V p,V q,D w=0,D op=1.,D shelf=.0){auto g=cairo_pattern_create_linear(p.x,p.y,q.x,q.y);stop(g,0,a,op);if(shelf>0)stop(g,shelf,a,op);stop(g,1,b,op);cairo_set_source(ctx,g);cairo_pattern_destroy(g);cairo_fill_preserve(ctx);line(w,0,op);}
void move(V p){cairo_move_to(ctx,p.x,p.y);}
void to(V p){cairo_line_to(ctx,p.x,p.y);}
void cb(V a,V b,V c){cairo_curve_to(ctx,a.x,a.y,b.x,b.y,c.x,c.y);}
void quad(V a,V b){V p;cairo_get_current_point(ctx,&p.x,&p.y);cb(mix(p,a,2./3),mix(b,a,2./3),b);}
void closep(){cairo_close_path(ctx);}
void clip(){push();cairo_clip(ctx);}
void rect(D x,D y,D w,D h){cairo_rectangle(ctx,x,y,w,h);}
void oval(D x,D y,D rx,D ry,D d=0){at(x,y,rx,ry,d);cairo_new_sub_path(ctx);cairo_arc(ctx,0,0,1,0,pi*2);closep();pop();}
void dot(D x,D y,D rx,D ry,C c,D w=0,D d=0,D a=1){oval(x,y,rx,ry,d);fill(c,w,a);}
void glow(D x,D y,D rx,D ry,C col,D a=1,D deg=0){at(x,y,rx,ry,deg);auto p=cairo_pattern_create_radial(0,0,0,0,0,1);stop(p,0,col,a);stop(p,.5,col,a*.43);stop(p,1,col,0);cairo_set_source(ctx,p);rect(-1,-1,2,2);cairo_fill(ctx);cairo_pattern_destroy(p);pop();}
void box(D x,D y,D w,D h,D r){move({x+r,y});to({x+w-r,y});quad({x+w,y},{x+w,y+r});to({x+w,y+h-r});quad({x+w,y+h},{x+w-r,y+h});to({x+r,y+h});quad({x,y+h},{x,y+h-r});to({x,y+r});quad({x,y},{x+r,y});closep();}
void path(const char *s){
 char m='M';auto num=[&](){while(*s==' '||*s==',')s++;char*e;double x=strtod(s,&e);if(e==s){fprintf(stderr,"bad path %s\n",s);abort();}s=e;return x;};
 auto pt=[&](){D x=num(),y=num();return V{x,y};};
 while(*s){if(*s==' '||*s==','){s++;continue;}if(isalpha(*s))m=*s++;
 if(m=='Z'||m=='z'){closep();m='M';continue;}
 V a=pt();if(m=='M'){move(a);m='L';}else if(m=='L')to(a);else if(m=='Q'){V b=pt();quad(a,b);}else if(m=='C'){V b=pt(),c=pt();cb(a,b,c);}else abort();}
}
void p(const char*s,C c,D w=0,D a=1,C l=0){path(s);fill(c,w,a,l);}
void l(const char*s,D w=.52,C c=0,D a=.9){path(s);line(w,c,a);}
void crop(const char*s){path(s);clip();}
void dash(D a=1.8,D b=1.4){D d[]={a,b};cairo_set_dash(ctx,d,2,0);}
void nodash(){cairo_set_dash(ctx,nullptr,0,0);}
void poly(const List&a,bool closed=false,D tension=1,bool first=true){
 int n=a.size();if(n==0)return;
 auto ix=[&](int i){return a[closed?(i+n)%n:clamp(i,0,n-1)];};
 if(first)move(a[0]);else to(a[0]);
 for(int i=0;i<n-1+closed;++i){
 V v=ix(i),u=ix(i+1);D s=tension/6;cb(v+(u-ix(i-1))*s,u+(v-ix(i+2))*s,u);}
 if(closed)closep();
}
V bez(V a,V b,V c,V d,D f){D u=1-f;return a*(u*u*u)+b*(3*u*u*f)+c*(3*u*f*f)+d*(f*f*f);}
void brush(V a,V b,V c,V d,D w=.7,C col=0,D alpha=.85){
 V n=(c-a).perp().unit()*(pw(w)*.7),m=(d-b).perp().unit()*(pw(w)*.7);
 move(a);cb(b+n,c+m,d);cb(c-m,b-n,a);fill(col?col:ink,0,alpha);
}
void stroke(V a,V b,D w=.6,C col=0,D alpha=.9){move(a);to(b);line(w,col,alpha);}
void glint(V a,V b,V c,V d,D sz,C col=white,D alpha=.8){brush(a,b,c,d,sz/pw(),col,alpha);}
void star(D x,D y,D r,D a=1){glow(x,y,2*r,2*r,0xffdc60,.52*a);at(x,y,r,r);p("M0 -1 Q.025 -.04 .74 0 Q.02 .03 0 1 Q-.03 .02 -.75 0 Q-.03 -.04 0 -1",white,0,a);pop();}
// Parametric swept tube in view coordinates. Profile changes are interpolated along the spine.
struct Sweep{
 List spine,left,right;vector<D> width;
 template<class Func> void sample(int n,Func f){for(int i=0;i<=n;++i){auto [pt,w]=f((D)i/n);spine.push_back(pt);width.push_back(w);}
 for(int i=0;i<=n;++i){V u=(spine[min(n,i+1)]-spine[max(i-1,0)]).unit().perp()*width[i];left.push_back(spine[i]+u);right.push_back(spine[i]-u);}}
 void band(D a=1,D b=-1,D from=0,D end=1,D tip=0){
 int n=spine.size()-1,f=round(from*n),e=round(end*n);
 auto pt=[&](int i,D side){D k=sin(pi*(i-f)/max(1,e-f));return mix(spine[i],left[i],mix(side,(a+b)*.5,(1-k)*tip));};
 move(pt(f,a));for(int i=f+1;i<=e;i++)to(pt(i,a));for(int i=e;i>=f;i--)to(pt(i,b));closep();}
};
void paint(V a,V b,V c,V d,D r,C col,C shade,D taper=.55,D spec=.85,D w=.75){
 if(r<=.04)return;
 Sweep sw;sw.sample(42,[&](D u){D z=pi*u,t=(1-cos(z))*.5;return pair{bez(a,b,c,d,t),r*sin(z)*(1+taper*(2*t-1))};});
 sw.band();fill(col,w);sw.band(.99,.57,0,1,.55);fill(shade,0,.84);
 sw.band(.56,.28,.4,.96,1);fill(shade,0,.28);
 sw.band(-.9,-.26,.32,.93,1);fill(white,0,spec*.88);
 sw.band(-.35,.0,.78,.94,1);fill(white,0,spec*.55);
}
void drop(D x,D y,D len,D r,D d,C col,C shade,D spec=.9){
 at(x,y,1,1,d);paint({-len*.72,len*.09},{-len*.18,0},{len*.13,0},{len*.33,0},r,col,shade,.85,spec,.53);pop();
}
void orbit(D cx,D cy,D rx,D ry,D tilt,D phase,D arc,D sz,C col,C shade,int count=14){
 at(cx,cy,rx/abs(rx),1,tilt);
 for(int i=0;i<count;++i){D u=(i+uhash(i+5)*.6)/count,a=(phase+arc*u)*rad,k=.93+.1*uhash(i*3+19),m=sz*pow(uhash(i*13+3),2.5)+.16;
  drop(abs(rx)*cos(a)*k,ry*sin(a)*k,m*5.7,m*.5,angle({-abs(rx)*sin(a),ry*cos(a)})+(arc<0?180:0),col,shade);}
 pop();
}
// Analytic tangency of the projected elliptical cross sections of a 3D loft.
// Y is down, camera looking along -Z. The normal determines cel break and rim.
struct Ring{D y,x,rx,rz=0,z=0,yaw=0,tilt=0;};
struct Loft{
 List a,b,light,shade,rim,detail;
 Loft(initializer_list<Ring> rings,D az=0,D lightx=-.48,D zf=1e5){
 for(auto h:rings){D rz=h.rz?h.rz:h.rx*.91,th=(az+h.yaw)*rad;
 D s=sin(th),c=cos(th),t=atan2(rz*s,h.rx*c);
 auto v=[&](D u){XYZ q=XYZ{h.rx*cos(u),0,rz*sin(u)}.yaw(az+h.yaw);
  q.x+=h.x;q.y=h.y+h.tilt*cos(u);q.z+=h.z;return q.view(0,zf);};
 D k=atan2(h.rx,rz);
 a.push_back(v(t+pi));b.push_back(v(t));light.push_back(v(t+pi-.47));shade.push_back(v(t+k*(.48-lightx*.33)));rim.push_back(v(t+pi-.24));detail.push_back(v(t+pi-.57));}}
 void surface(){poly(a);List r=b;reverse(r.begin(),r.end());poly(r,false,1,false);closep();}
 void strip(List q,List end,C color,D alpha){poly(q);reverse(end.begin(),end.end());poly(end,false,1,false);closep();fill(color,0,alpha);}
 void draw(C col,C sh,D level=.72,D w=1,D shine=0){
 surface();fill(col);strip(b,shade,sh,level);if(shine>0)strip(light,rim,white,shine);
 poly(a);line(w);poly(b);line(w);
 }
};
void sky(){
 // Custom octave noise, horizon falloff and soft scattered light.
 const int n=405,h=720;vector<uint32_t> pix(n*h);
 D base=key({{0,139},{39,180},{40,221},{75,214},{76,396},{112,398},{113,355},{148,367},{149,360},{184,354},{185,378},{208,380},{209,355},{232,352},{233,355},{256,344},{257,332},{304,331},{305,263},{352,367},{353,343},{400,346},{401,373},{436,362},{437,357},{496,330}});
 D speed=F*.22+int(F/36)*12;
 for(int j=0;j<h;j++){D y=j/1.5,fall=exp(-sq((y-base)/77)),v=exp(-sq((y-base)/34)),floor=sm(y,base,base+79);
 for(int i=0;i<n;++i){D x=i/1.5,xx=x+speed,yy=y-base*.42;
 D q=(noise(xx*.022,yy*.022)*10+noise(xx*.054,yy*.054)*7+noise(xx*.117,yy*.117)*6+noise(xx*.23,yy*.23)*4+noise(xx*.6,yy*.6)*3)*(.55+fall*.76);
 D u=1.8-2.9*sq((x-135)/135.)-2.3*sq((y-245)/245.);
 D f=q+u,cr=44+12*fall+5*v-4*floor+f,cg=58+15*fall+6*v-6*floor+f,cb=75+18*fall+8*v-6*floor+f;
 pix[j*n+i]=0xff000000u+((int)cr<<16)+((int)cg<<8)+(int)cb;}}
 auto s=cairo_image_surface_create_for_data((unsigned char*)pix.data(),CAIRO_FORMAT_RGB24,n,h,n*4);
 push();scale(270./n);cairo_set_source_surface(ctx,s,0,0);cairo_pattern_set_extend(cairo_get_source(ctx),CAIRO_EXTEND_PAD);cairo_paint(ctx);pop();cairo_surface_destroy(s);
}
