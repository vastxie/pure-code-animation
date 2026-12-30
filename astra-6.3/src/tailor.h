// Adventurer rig. Belt crossing is world (0,0). All dimensions in rig units.
void thigh(D side,D kick,D back,D lean=0){
 bool bent=side<0;
 if(bent){
 Loft leg{{{92,-63,60},{142,-62,59},{213,-54+lean*.28,53},{300,-44+lean*.75,40},{348,-45+lean,36},{377,-59+lean,38},{426,-94+lean+kick*.6,40},{488,-117+lean+kick,32}}};
 leg.draw(skin,skin2,.38,1,.23);
 at(lean,0);
 if(back<.55){
 glow(-45,350,42,52,0xf6b7ad,.33);
 brush({-53,356},{-49,358},{-51,377},{-56,385},.5,skin3);
 glow(-81,420,33,79,skin2,.96,26);}
 else l("M-68 360 Q-61 354 -51 361 M-47 361 Q-30 357 -19 364",.39,skin3);
 pop();
 }else{
 Loft leg{{{92,65,58},{143,63,56},{202,58+lean*.25,53},{298,39+lean*.77,38},{350,33+lean,34},{382,35+lean,33},{425,37+lean+.5*kick,36},{487,30+lean+kick,31}}};
 leg.draw(skin,skin2,.45,1,.18);
 at(lean,0);glow(33,349,40,43,0xfab2a5,.3);
 if(back<.55){brush({10,337},{9,349},{12,367},{19,379},1,skin3);
 glow(37,410,32,73,skin2,.63);}
 else l("M5 353 Q9 350 22 354 M36 354 Q51 350 62 364",.44,skin3);
 pop();}
}
void legs(D separation=1,D lift=0,D face=0,D back=0,D feet=1){
 for(int i:{1,-1}){
 D z=face*i,lean=face*34*(i==-1?1:-.5),kick=(i==-1?1:0)*lift*(F>=450?58:111);
 at((1-separation)*(-i*68)+z*18,0,1,i<0?1-lift*.17:1);
 D x=i<0?-108+lean+kick:31+lean,y=i<0?451-18*lift:471;
 D q=i<0?1.55:1.55;
 auto leg=[&](){thigh(i,kick,back,lean);};
 if(feet==0){leg();pop();continue;}
 D angle1=(i==-1?11-lift*(F>451?13:35):1)+face*13;
 at(x,y,1,1,angle1);
 at(0,0,q,q);
 shoe(i<0?1:-1,abs(face)*.84+(i<0?.13:-.108),i<0?-7:0,back,0);shaft(0,0,0,back);
 hole(i<0?8:-3,13,back);
 pop();pop();leg();
 at(x,y,q,q,angle1);
 cuff(i<0?8:-3,13,i,15*lift,back,0,0);
 if(back>.5&&i<0&&lift>.17){oval(10,195,22,41,-9);fill(0x654739,.9);l("M-11 176 Q7 180 27 171",.54);}
 pop();pop();}
}
void shorts(D turn=0,D back=0){
 p("M-90 -39 Q-114 -3 -126 48 Q-131 66 -124 71 L-130 111 Q-74 129 -4 131 L-3 106 L4 104 L5 131 Q55 137 128 113 L125 76 Q126 63 120 56 Q122 17 88 -40Z",ivory,1);
 p("M-88 -26 Q-120 -7 -122 63 L-125 75 Q-116 78 -110 88 Q-112 39 -76 -6 M-4 127 L-7 103 Q-35 78 -60 75 L-37 79 L-57 67 L-3 93 Q39 73 93 64 Q62 68 6 105 L8 130 M113 24 L121 69 L108 89 Q117 52 95 38",ivshade);
 if(back<.5){
 brush({-2,105},{31,94},{61,72},{100,67},.53);
 brush({-7,101},{-19,92},{-37,81},{-65,74},.57);
 brush({-32,105},{-12,101},{-8,96},{9,96},.45,ivdeep);
 l("M-1 9 Q-3 69 1 80 M-106 -3 L-116 22 Q-99 38 -68 25",.4);
 p("M-108 52 Q-96 43 -74 45 Q-103 49 -110 63 M39 100 L86 89 Q81 97 39 100",ivshade);
 }else{
 l("M0 -19 C-5 34 16 74 0 102 M-4 103 Q-23 77 -52 66 M10 104 Q39 75 70 64",.46);
 p("M-9 96 Q-60 69 -94 72 L-70 75 L-110 75 Q-44 90 -9 96 M23 94 Q89 73 103 83 Q63 94 23 94",ivshade);}
 p("M-94 -42 Q-19 -39 93 -45 L103 -14 Q-2 -7 -108 -13Z",ivory,.68);
 p("M-95 -43 Q-15 -62 93 -46 Q23 -34 -95 -43Z",ivdeep,.79);
}
void stitch(D v,D lo,D hi,D dir){dash(3.5,2.25);move({lo,v});quad({(hi+lo)*.5,v+dir},{hi,v});line(.33,0,.77);nodash();}
void pouch(D build=1,D swing=0){
 at(0,0,1,1,swing);
 if(build<.68){D r=.43+build;scale(r);dot(0,-4,41,49,bag,.86);coils(0,10,-27,39,bag,bags,25,T*.4,1,.63);glow(-15,-24,14,20,0xffc09a,.65);pop();return;}
 p("M-34 -55 Q-42 -58 -42 -44 L-44 -9 Q-36 3 -26 -8 L-21 -51 L18 -51 Q15 -62 29 -60 L38 -50 L32 -19 L-31 15Z",bags,.85);
 path("M-45 -40 L39 -42 L41 21 Q41 45 24 46 L-23 48 Q-48 48 -47 26Z");grad(bag,bags,{-37,-25},{44,30},1,1,.6);
 p("M-36 -21 L32 -24 L29 14 Q29 35 16 36 L-17 37 Q-36 37 -36 22Z",bag,.8);
 p("M-36 -22 L32 -24 L31 -5 L-36 1",bags,0,.71);
 dash(3.4,2);l("M-32 -10 L-32 19 Q-32 32 -16 32 L16 31 Q25 31 25 15 L26 -18",.38,0,.78);nodash();
 at(-1,-13,1,1,(1-build)*68);
 path("M-44 -24 Q-41 -37 -28 -37 L32 -39 Q41 -39 41 -32 L40 -11 Q40 -5 31 -5 L-40 -1 Q-50 -1 -44 -24Z");
 grad(0xb67865,bag,{-35,-37},{6,-2},.91);
 dash(3,2);l("M-42 -12 Q-40 -31 -26 -32 L32 -34 M-37 -6 L30 -10 Q35 -10 35 -16",.35);nodash();
 dot(-2,-14,4,3.5,gold,.72);dot(-3,-15,1.5,1,white);
 glint({-41,-23},{-41,-37},{-20,-35},{3,-36},2.4,0xffc6b4,.67);
 pop();pop();
}
void sword(D build=1,D tilt=-14,D molten=0){
 // Guard is pivot. Positive tilt throws the scabbard to the left.
 if(build<=0)return;at(0,0,1,1,tilt);
 D s=sm(build,0,.88);
 at(0,5,.58+.42*s,s);
 p("M-17 -3 Q-14 188 -7 341 L1 404 Q11 349 13 203 L17 -3Z",bag,1);
 p("M5 12 Q0 182 2 354 Q13 250 16 11",bags,0,.48);
 p("M-7 330 Q1 351 8 327 L1 404 Q-4 385 -7 330",gold,.9);
 glint({-13,35},{-11,70},{-12,160},{-8,235},3.2,0xffc2a1,.7);
 brush({-8,65},{-10,152},{-3,260},{-5,300},.38,bags);
 p("M-21 -1 L19 0 L22 53 Q4 46 -6 60 L-19 59Z",belt2,.97);
 p("M-22 -3 Q6 5 20 0 L22 16 Q1 24 -22 12Z",belt,.81);
 l("M-17 18 L-14 55 L-8 55",.45,0xf7c09e);
 pop();
 if(build<.52){paint({1,-2},{-7,-41},{0,-69},{-1,-84*build/.52},20,gold,golds,.25,.96);
 paint({0,7},{35,109},{-22,178},{7,s*423},16,belt2,bags,.1,.67);pop();return;}
 D u=sm(build,.5,.86);at(0,0,.84+.16*u,.54+.46*u);
 path("M-11 0 Q-9 -28 -10 -112 L10 -111 Q8 -80 11 0Z");grad(0xffedca,0xd9b78d,{-8,-22},{15,-18},.87,1,.42);
 for(int j=0;j<8;++j){at(0,-15-j*11.4);brush({-9,-5},{-3,-3},{4,-4},{10,-9},.47,0x7a5142);pop();}
 box(-12,-17,24,16,3);fill(gold,.73);
 oval(0,-117,16,17);grad(goldl,gold,{-16,-129},{8,-107},1);
 dot(0,-117,8.5,9,0x533c30,.82);
 dot(1,-117,6.6,8.3,0x303c4d);
 glint({-13,-111},{-18,-127},{-7,-135},{3,-131},2.3,white);
 path("M-44 -12 Q-41 -19 -37 -13 L-35 -10 L-13 -11 Q-4 -14 9 -11 L37 -10 Q41 -18 44 -13 L45 0 Q42 6 38 1 L37 -2 Q5 -1 -2 2 L-36 -1 Q-42 5 -44 0Z");
 grad(goldl,gold,{-28,-13},{-28,1},.95,1,.2);
 glint({-38,-8},{-13,-11},{2,-11},{22,-8},2,white);
 if(molten>0){glow(0,-108,65,68,0xffcf4d,.53*molten);coils(0,-10,-103,15,gold,golds,20,T,.7*molten,.96);star(5,-126,24,molten);}
 pop();pop();
}
void buckle(D u=1,D spark=0){
 if(u<=0)return;
 if(u<.7){
 at(0,0,.27+1.28*u,.27+1.28*u);
 oval(0,0,38,42);grad(goldl,golds,{-19,-23},{23,23},1);
 paint({-31,9},{-20,-45},{35,-35},{26,16},15,gold,golds,-.16,.93);
 glow(4,-9,63,62,0xffcc4b,.55);star(-20,-26,20);pop();return;}
 box(-27,-29,43,58,8);grad(goldl,gold,{-26,-23},{5,-22},1,1,.21);
 p("M-6 -19 L20 -19 L20 19 L-7 19Z",belt2,.75);
 p("M-3 -16 L16 -16 L16 16 L-3 16",belt);
 box(-11,-2,11,4,1.8);fill(gold,.6);
 box(15,-28,11,57,3);grad(goldl,gold,{16,-26},{23,26},.87);
 l("M-21 22 L-22 -19 Q-22 -25 -16 -25 L8 -25",.5,white,.94);
 if(spark>.01){glow(-8,-13,72,72,0xffd652,.67*spark);star(-16,-24,33,spark);}
}
void strap(int id,D fraction,D wet,D twist,D yaw){
 if(fraction<.01)return;
 V a,b,c,d;
 if(id){a={-107,-48-14*yaw};b={-36,-26-23*yaw};c={76,48+12*yaw};d={150,74+18*yaw};}
 else{a={-123,58-11*yaw};b={-59,58+8*yaw};c={54,5+9*yaw};d={113,-47+17*yaw};}
 b.y+=twist;c.y+=twist;
 if(F>136&&!id){d.x-=9+20*yaw;d.y+=12*yaw;}
 if(F>=157&&F<=184&&id){a.x-=6*stepf(161,179);b.y-=14*stepf(157,171);}
 if(id&&fraction>.13){
 move(a+V{8,-18});quad({a.x-11,a.y-33},{a.x-17,a.y+24});
 quad({a.x-15,a.y+39},{a.x-4,a.y+14});to(a+V{12,13});closep();fill(belts,.8);}
 if(!id&&fraction>.94){
 move(d+V{-10,-18});quad({d.x-3,d.y-31},{d.x+9,d.y+18});
 quad({d.x+7,d.y+23},{d.x-10,d.y+17});closep();fill(belts,.84);}
 
 Sweep sw;sw.sample(50,[&](D t){D f=t*fraction;return pair{bez(a,b,c,d,f),19.9+2*sin(f*pi)};});
 push();trans(1,7);sw.band();fill(0x4d2921,0,.18);pop();
 sw.band();grad(belt,belt2,a,d,1,1,.76);
 sw.band();clip();
 sw.band(.98,.81);fill(0x773329,0,.12);
 sw.band(.15,-.91,.05,.11,.96);fill(0xffc7a6,0,.38);
 for(int i:{1,-1}){dash(4.7,3.1);sw.band(.83*i,.83*i,.01,.98);line(.33,0,.81);nodash();}
 pop();
 if(id){for(D f:{.34,.62})if(f<fraction){V p=bez(a,b,c,d,f);dot(p.x,p.y,2.35,2.5,0x814d41,.6);dot(p.x-.5,p.y+.4,.85,.94,gold);}}
 if(wet>.01){
 V v=bez(a,b,c,d,fraction);D dir=angle(v-bez(a,b,c,d,max(.0,fraction-.05)));
 at(v,1,1,dir);if(F<=115)rot((116-T)*16); for(int i:{-1,1,0}){
 D x=wet*(19+i*9+8*cos(T*.87+i*2));
 D y=i*10.+(i?2:-4)*sin(T*.68);
 paint({-31,y-2},{-15,y+7*cos(T+i)},{x*wet,y-4},{(x+9)*wet,y+2},(11+2*cos(i*2.6))*wet,belt,belt2,.01,.68,.38*wet);
 if(F>115)glint({-42,y+1},{-18,y+3},{-12,y-1},{x-2,y},wet*2.6,0xf6bc9d,.44);
 if(F>115)brush({-34,y+1},{0,y+9},{x-2,y+13},{x+5,y+2},.49,0x6d342b,.63*wet);}
 pop();}
}
void straps(D build,D yaw,D swordan,D bagrot=0,D twist=0,D glitter=0,bool behind=false){
 D t=sm(build,0,4);
 strap(0,sm(build,.3,3.1),sm(build,3.55,2),twist,yaw);
 strap(1,sm(build,0,2.5),sm(build,2.85,1.6),twist,yaw);
 D bx=74+20*yaw,by=38+11*yaw+twist*.43;
 if(build>4.2){for(int i:{0,1}){
 at(bx+34+18*i,by+8+9*i,1,1,17);box(-6,-24,14,49,3);fill(i?belt2:belt,.93);
 l("M-3 -21 L-3 19",.3,0xffd3b5);pop();}}
 at(bx,by,1,1,19+6*yaw);buckle(sm(build,2.63,4.46),glitter);pop();
 if(build>4.37){
 at(-105+38*yaw,60+yaw*16,1,1,-6);pouch(sm(build,4.35,6.4),bagrot);pop();}
 if(F==276)return;
 at(141+29*yaw-((F>=149&&F<=184)?49*yaw:0),35+29*yaw);if(behind){rect(-115,-150,230,230);cairo_clip(ctx);}sword(sm(build,4.48,6.84),swordan,sm(build,6.98,5.8));pop();
}
void corset(D yaw,D build=1){
 if(build<.005)return;
 D wet=sm(build,.83,.676);
 if(build<.72){
 D top=-13-243*build;
 push();move({-46,top});cb({-34,top-16},{48,top-13},{56,top+1});quad({89,top+110},{98,83});to({-104,86});quad({-72,top+45},{-46,top});closep();cairo_clip(ctx);
 p("M-90 16 Q-53 -100 -98 -188 L89 -205 Q67 -82 97 10 L0 65Z",cors,.85);pop();
 int n=max(1,int(-top/29));for(int j=0;j<=n;j++)spiral(0,j*top/n,78+6*sin(j+.46*T),min(35.,-top*.48),T*.47+1.5*j,cors,corss,.72,-6);
 if(build>.08)paint({-74,top+18},{-73,top-6},{-49,top-2},{47+28*sin(T*.42),top-26},11,cors,corss,.22,.52,.73);
 return;}
 const char*shape="M-83 -23 L-72 -46 Q-69 -58 -66 -70 Q-71 -72 -66 -79 L-67 -87 Q-61 -89 -65 -102 L-86 -155 Q-91 -169 -74 -181 C-53 -173 -19 -180 6 -184 Q17 -190 29 -184 L58 -188 Q67 -184 68 -179 L84 -169 C87 -131 69 -93 75 -61 L100 -2 L-2 46Z";
 path(shape);grad(0x796057,corss,{-86,-120},{103,-98},1,1,.57);
 crop(shape);
 D cx=19+((F>=149&&F<=184)?35:54)*yaw;
 for(int j:{-2,-1,0,1,2}){
 D baseX=cx+j*46-(j<0?8:0);
 D dx=(j<0?1:-1)*(j?10:0);
 at(baseX,0);
 auto seam=[&](D x){move({x-dx*.35,-201});cb({x+dx,-118},{x+dx*2,-67},{x-dx,34});};
 seam(1);to({10,44});cb({dx*2+6,-60},{dx+5,-129},{3-dx*.35,-201});fill(corss,0,.51);
 seam(-1);line(.58);seam(5);line(.41);
 dash(4,1.8);seam(-4);line(.27);nodash();
 pop();}
 p("M-72 -98 Q-62 -92 -31 -90 L-66 -90 Q-53 -82 -39 -81 Q-56 -80 -66 -83 M-71 -74 Q-66 -79 -33 -73 Q-55 -71 -62 -65 L-55 -72",corss,.16);
 brush({-68,-74},{-61,-76},{-46,-73},{-36,-69},.63);
 glint({-79,-169},{-76,-173},{-76,-167},{-66,-140},3,corsl,.94);
 glint({-83,-13},{-75,-33},{-70,-42},{-67,-55},3,corsl,.85);
 path(shape);line(3.2,corss,.48);
 if(wet>.01){
 cairo_push_group(ctx);for(int j=0;j<6;++j)spiral(0,-11-29*j,81,32,T*.4+1.68*j,cors,corss,wet*.74,-6);
 cairo_pop_group_to_source(ctx);cairo_paint_with_alpha(ctx,wet);}
 pop();
 for(int j=0;j<4;++j){D y=-155+j*37;
 at(cx,y,1.0-abs(yaw)*.17,1,-1);
 for(int side:{-1,1}){
 dot(side*10,-6,2.5,3,gold,.65);dot(side*10,14,2.5,3,gold,.65);}
 for(int side:{-1,1}){V a{side*10.,-6},b{-side*10.,14};
 if(wet>.3)b.y-=wet*22;
 stroke(a,b,2.85);stroke(a,b,1.5,0xb2917e,1);}
 pop();}
}
