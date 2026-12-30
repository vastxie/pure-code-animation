#include "ink.h"
#include "paint.h"
#include "boots.h"
#include "tailor.h"
#include "growth.h"
#include "blouse.h"
#include "silk.h"
#include "hands.h"
#include "face.h"
#include "upper.h"
#include "spray.h"
#include "hair.h"
#include "quarterturn.h"
#include "figure.h"
#include "sculpt.h"
int exposure(int f){
 // Animation on twos with full-rate dolly moves and staggered holds.
 if(f==1)return 0;
 if(f>=32&&f<40)return f<35?32:36;
 if(f>=67&&f<76)return f<70?67:72;
 if(f>=106&&f<113)return f<109?106:110;
 if(f==148)return 146;
 if(f>=178&&f<=184)return f<182?179:182;
 if(f>=202&&f<=208)return f<205?202:205;
 if(f==256)return 254;
 if(f>=257&&f<260)return 258;
 if(f>=300&&f<=304)return 300;
 if(f>=342&&f<=352)return f<345?342:(f<349?345:349);
 if(f>=386&&f<401)return 387;
 if(f==436)return 435;
 if(f==419||f==421||f==423)return f-1;
 if(f>=487)return 490;
 for(auto range:{pair{6,15},pair{22,31},pair{46,65},pair{94,105},pair{122,125},pair{142,147},pair{158,175},pair{186,201},pair{226,231},pair{234,237},pair{240,255},pair{260,299},pair{330,341},pair{364,375},pair{424,435},pair{476,485}})if(f>=range.first&&f<=range.second)return f&~1;
 return f;}
void draw(){
 sky();
 if(F<76)lower();
 else if(F<113)makeShorts();
 else if(F<185)waistCam();
 else if(F<209)bodiceShot();
 else if(F<233)waveShot();
 else if(F<257)handShot();
 else if(F>=353&&F<401)macroFace();
 else if(F>=401&&F<437)hairShot();
 else if(F<305)figure(false);
 else if(F>=437)figure(true);
 else sculpt();
}
int main(int argc,char**argv){
 if(argc<3)return 1;
 W=atoi(argv[1]);H=W*16/9;
 for(int i=2;i<argc;++i){
 F=exposure(atoi(argv[i]));T=F;pen=F>=257&&F<305?1.01:(F>=437?.91:1.15);
 auto s=cairo_image_surface_create(CAIRO_FORMAT_RGB24,W,H);
 ctx=cairo_create(s);scale(W/270.);
 cairo_set_line_cap(ctx,CAIRO_LINE_CAP_ROUND);cairo_set_line_join(ctx,CAIRO_LINE_JOIN_ROUND);cairo_set_tolerance(ctx,.135);
 draw();cairo_surface_flush(s);
 if(cairo_status(ctx)!=CAIRO_STATUS_SUCCESS){fprintf(stderr,"Error at %d: %s\n",F,cairo_status_to_string(cairo_status(ctx)));return 2;}
 fwrite(cairo_image_surface_get_data(s),1,W*H*4,stdout);
 cairo_destroy(ctx);cairo_surface_destroy(s);
 }
}
