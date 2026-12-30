// The portrait uses the same head rig at both scales. Head height 260, cheek plane y=168.
void ear(D x,D y,D side,D s,D ang){
 at(x,y,side*s,s,ang);
 path("M-9 5 C-5 -8 8 -23 14 -19 Q21 -15 17 7 Q15 16 4 23 Q-5 34 -11 29 Q-17 28 -14 18");
 grad(skin,skin2,{0,-8},{14,18},.9,1,.57);
 p("M-5 4 Q11 -22 14 -8 Q11 10 -3 16 L-9 22 L-4 11Z",skin2);
 p("M-7 2 Q1 -5 4 5 Q5 14 -9 20 Q-6 11 -7 2",skin3,0,.59);
 brush({-7,2},{1,-10},{11,-22},{14,-4},.72);
 brush({-10,22},{-7,15},{10,17},{12,0},.53);
 l("M-6 4 Q4 -3 4 10 M-7 5 Q-2 9 -7 13",.45,0x693932);
 glint({7,-9},{11,-17},{14,-12},{13,-2},2,white,.8);pop();
}
void iris(D wet,D look,D closeup,D glisten){
 // Blue-grey vitreous, separate limbus and three internal refraction bands.
 at(look,0,1,1);
 oval(0,0,13.9,20.7);
 grad(0x353038,0x6d7d98,{0,-15},{2,13},.79);
 oval(0,0,13.65,20.31);clip();
 path("M-15 3 C-15 -20 14 -21 15 3 L15 24 L-15 23Z");
 grad(0x50617c,0x9facc2,{0,-14},{0,21});
 path("M-13 4 C-9 -10 9 -9 13 4 L12 14 Q9 24 0 23 Q-13 23 -13 4Z");
 grad(0xa2acc0,0xd4d5d9,{0,-3},{0,22});
 glow(0,13,15,15,0xffefd5,.18);
 dot(-.3,15.5,6.8,6,0xefe1d7,0,-9,.89);
 if(closeup){brush({-13,-7},{-14,-20},{6,-28},{13,-7},.52,0x171621,.83);brush({-14,4},{-10,-14},{6,-9},{14,1},.49,0x232435,.73);}
 dot(-.5,-.2,2.71,6.31,0x4c586c,.44,-1);
 for(int i:{-1,1})for(int j=0;j<3;j++){
 V a{(5.5+j*1.16)*i,10-j*1.25};
 glint(a+V{-1.25*i,-1.},a,a+V{.8*i,.5},a+V{1.7*i,1.1},1.01,0xffeee9,.66*(1-wet));}
 if(wet>0){
 move({-14,2});cb({-10,-11},{-3,-9-5*wet},{2,-11});quad({9,-9},{14,2});to({16,-27});to({-15,-27});closep();
 fill(white,.23,wet);
 glint({-13,8},{-11,21},{-6,20},{10,20},.97,white,wet);}
 if(glisten>.01)dot(5,-13,1.7,2,white,0,17,glisten);
 pop();pop();
}
void eye(D pos,D y,D side,D foreshorten,D angleE,D drawAmt,D colorAmt,D lashed,D cheek,D wet,D look,D closeup,D glisten,D lid=1){
 if(foreshorten<.04||drawAmt<.006)return;
 at(pos,y,side*foreshorten,1,angleE);
 D d=drawAmt;
 glow(4,30,35,28,0xffa187,cheek*(closeup?.32:.32));
 glow(4,28,22,13,0xff9585,cheek*.154);
 for(int i=0;i<6;++i){
 D x=-7+3.68*i;brush({x,25.8},{x+1.1,27},{x+1.9,31},{x+3.8-i*.39,34.7-i*.41+1.4*sin(i*.78)},.32,0xbd6d63,.58*cheek);}
 // eyebrows
 D a=closeup;
 at(0,-48-13*a,1,1);
 p("M-17 -.1 Q-7 -7 23 9 Q-6 -3 -17 -.1",hair,.42,d);
 brush({-15,-.1},{12,0},{21,9},{25,11},.27,0,.32*d);
 p("M-17 1 Q-18 2 -19 8 Q-16 5 -4 .5",skin2,0,.75*d*(1-lashed));
 pop();
 if(lid<.18){p("M-19 2 Q0 11 18 3 L23 -2 L22 3 L28 1 Q24 7 17 7 Q4 14 -19 2",0x251a1e,.36);brush({4,10},{11,9},{19,8},{24,9},.58);pop();return;}
 at(0,0,1,lid);
 p("M-18 -26 Q-18 -39 11 -29 Q-6 -32 -17 -25",skin2,0,.74*d);
 brush({-18,-25},{-10,-32},{0,-33},{14,-28},.61,black,d);
 glint({-18,-26},{-14,-32},{-11,-33},{-6,-33},.71,white,.88*d);
 const char* whites="M-21 -8 C-18 -20 -4 -24 9 -20 Q25 -14 25 -2 Q20 21 3 21 Q-13 21 -17 15 Q-22 8 -21 -8Z";
 if(d>0){
 p("M21 -12 C13 -21 -6 -28 -19 -12 L-20 -8 Q-5 -26 21 -10 M21 10 Q11 26 -14 17 Q4 26 15 18",skin2,0,(1-colorAmt)*d);
 brush({-19,-10},{-21,-3},{-19,14},{-15,16},.53,black,d*(1-colorAmt));
 brush({-11,-14},{-16,-9},{-17,8},{-5,19},.57,black,d);
 brush({5,-19},{17,-13},{16,4},{10,14},.62,black,d);
 brush({2,20},{12,21},{22,11},{22,6},.5,black,d*.8);
 glint({-18,2},{-17,-14},{-13,-20},{-1,-22},1.07,white,(1-lashed)*d);}
 if(colorAmt>0){
 D ht=25-56*colorAmt;
 push();
 move({-21,ht});for(int i=-21;i<=23;i++)to({D(i),ht+1.54*sin(i*.43+T*.61)+.8*cos(i*.73)});to({38,32});to({-34,33});closep();cairo_clip(ctx);
 path(whites);grad(0xe5deda,0xfbf8f6,{0,-16},{0,12},0,1,.04);
 crop(whites);p("M-24 -21 L27 -25 L26 0 Q5 -22 -21 -12",0x907f82,0,.24);
 iris(wet,look,closeup,glisten);pop();
 if(colorAmt<.9){
 move({-21,ht+2});for(int i=-20;i<22;i++)to({D(i),ht+1.54*sin(i*.43+T*.61)+.8*cos(i*.73)});line(.46);
 glint({-16,ht+1},{-11,ht+3},{3,ht-3},{9,ht+1},.98,white,.97);}
 pop();}
 // upper lash, split outer lashes and tapered dry brush hatching
 path("M-21 -12 C-14 -29 7 -30 21 -17 Q25 -15 29 -18 Q28 -15 24 -14 L28 -10 L25 -11 L24 -2 Q17 -17 4 -19 Q-10 -23 -21 -12Z");
 grad(blend(skin,0x714d45,lashed),blend(skin,0x281f22,lashed),{-20,-13},{2,-24},.6,d,.03);
 brush({-22,-13},{-12,-33},{20,-26},{25,-9},.53,0,d);
 brush({-22,-18},{-9,-29},{7,-28},{14,-24},.54,0,d);
 brush({-19,-16},{-9,-25},{5,-23},{9,-21},.59,0x95766b,lashed*.66);
 brush({-21,-11},{-13,-23},{16,-24},{26,-6},.76,0,d);
 if(closeup>.3&&lashed>.4)for(int j=0;j<6;j++){
 D h=j*.69;brush({-21+sin(5*j),-12-h},{-13,-23-h},{8,-27-h},{22,-11-h/2},.23+j*.034,j%2?0x2a1b1f:0x715149,.54*lashed);}
 p("M1 -25 Q7 -25 10 -32 Q8 -27 6 -25 M15 -20 Q19 -20 24 -25 Q21 -21 20 -19",0x2b1c1e,.26,lashed);
 for(int i=0;i<5;i++){
 V a{7.+3*i,20.-.55*i*i};
 brush(a,a+V{.2,.2},a+V{.9,.8},a+V{1.42,1.38},.31,0,d*.87);}
 pop();pop();
}
const char *skull="M0 0 C60 -1 103 45 100 105 C100 141 86 164 78 191 C72 206 71 215 63 224 Q56 234 16 254 Q4 260 0 260 Q-4 260 -16 254 Q-56 234 -63 224 C-71 215 -72 205 -78 191 C-86 164 -100 141 -100 105 C-103 45 -60 -1 0 0Z";
void headOutline(D turn){
 D d=abs(turn);if(d<.002){path(skull);return;}
 int s=turn<0?-1:1;push();scale(s,1);
 move({0,0});cb({61,-1},{102,45},{100,105});
 cb({100,141},{86+13*d,164},{78+14*d,191});cb({72+25*d,214},{71+24*d,220},{63+27*d,224});
 V chin{55*d,260-7*d};
 cb({56+27*d,235},{8+59*d,260-10*d},chin);
 cb({-12+49*d,260-4*d},{-52+10*d,238},{-63+12*d,224});
 cb({-71+14*d,215},{-72+7*d,205},{-78+6*d,191});
 cb({-86,164},{-100-6*d,141},{-100-5*d,105});
 cb({-103-5*d,45},{-60,-1},{0,0});closep();pop();
}
void face(D turn=0,D mark=1,D macro=0,D flick=0,D lid=1){
 D d=abs(turn);
 for(int i:{-1,1})if(i*turn<.33)
 ear(i*(86-22*d*d)+turn*3,173+5*d,i,1+.21*d,-i*(6+10*d));
 headOutline(turn);grad(skin,skin2,{-19,131},{117,149},1.12,1,.82);
 headOutline(turn);clip();
 p("M-96 108 Q-82 182 -72 209 Q-89 150 -96 108",skinl,0,.8);
 if(d>.02){
 at(0,0,turn>0?1:-1,1);
 p("M-80 190 Q-80 148 -100 92 Q-112 166 -72 216",skin2,0,d*.32);
 pop();}
 glint({-85,59},{-71,29},{-54,20},{-28,10},4.1,white,.84);
 glint({-94,98},{-94,87},{-92,79},{-91,70},2.6,white,.74);
 glint({-80,170},{-72,208},{-69,226},{-39,238},1.5,white,.85);
 glint({-30,247},{-20,252},{-9,256},{-5,257},.9,white,.89);
 D cheek=macro?stepf(370,380):1;
 for(int side:{1,-1}){
 D sign=side*turn;
 D ax=side*(45+.66*macro)*sqrt(max(.02,1-.53*d*d))+turn*65;
 D ey=169+sign*6+3*d*d;
 D dr=macro?stepf(356,362):mark,u=macro?stepf(361+1.6*(side+1),370+1.6*(side+1)):mark;
 D lash=macro?stepf(367+(side+1),372+(side+1)):mark;
 D wet=macro?sm(T,377,371):0;
 eye(ax,ey,side,1-.27*sign-.32*d*d,turn*4,dr,u,lash,cheek,wet,turn*-6-1.1,macro,macro?sm(T,385,378)*stepf(373,376):.12,lid);
 }
 D nose=turn*88;
 at(nose,199+2*d);D show=macro?stepf(356,360):mark;
 dot(-3,-4.8,3.64,5.1,white,0,19,.78*show);
 dot(.0,.4,.43,1.07,0x251013,0,0,show);
 p("M0 -1 Q.6 -14 4 -5 Q7 1 2 1",skin2,0,.67*show*(macro?sm(T,381,370):.58));pop();
 at(turn*69,225,1-.27*d,1,turn*6);
 glow(0,1,19,5,0xe7b4ac,.26*show);
 for(int i:{1,-1}){at(0,0,i,1);
 brush({1,.19},{7,-.56},{11,-1.1},{15,-3.65},.57,0,show);
 glint({8,-1.3},{10,-1.8},{13,-3.5},{15,-3.8},.69,black,show);
 dot(14.7,-3.8,.58,.47,black,0,-20,show);
 if(macro&&F<377)brush({14,-4},{19,-8},{19,-2},{15,-1.8},.53,0,show*sm(T,377,372));
 pop();}
 dot(-2,2,1.55,.34,skinl,0,-4,show);pop();
 if(macro&&F>=373&&F<389){
 D x=key({{373,-109},{375,-72},{378,-10},{381,43},{384,73},{388,98}});
 D w=key({{373,5},{377,16},{381,17},{384,3},{388,.5}});
 glow(x,223,w*2.45,62,white,.51,27);
 glint({x-38,271},{x-28,239},{x+9,216},{x+30,186},w*1.5,white,.78);glint({x-38,270},{x-25,227},{x+3,212},{x+37,186},w*1.12,white,.78);
 glint({x-70,265},{x-23,244},{x-14,213},{x+5,200},2,white,.86);}
 pop();
}
void neck(D turn,D h=286){
 D k=turn*18;
 move({-28+k,218});cb({-28+k,250},{-25,h-14},{-31,h-3});quad({-38,h+5},{-68,h+10});
 quad({-1,h+34},{68,h+11});quad({35,h+4},{31,h-2});quad({26,h-21},{26+k,219});closep();fill(skin);
 move({-28+k,228});quad({-26+k,271},{-28,h-12});cb({-8,h+5},{18,h+15},{30,h+6});quad({25,h-21},{26+k,232});closep();fill(skin2,0,.87);
 move({-28+k,218});cb({-28+k,250},{-25,h-14},{-31,h-3});quad({-40,h+6},{-71,h+11});line(.93);
 move({27+k,218});quad({26,h-21},{31,h-2});quad({36,h+4},{70,h+11});line(.93);
}
void macroFace(){
 D chin=key({{353,347},{354,361},{357,377},{360,384},{366,390},{371,391},{380,392},{400,392}});
 D k=key({{353,1.2},{354,1.36},{357,1.67},{360,1.83},{363,1.92},{368,1.988},{378,1.995},{400,1.995}});
 at(135,chin-k*260,k,k);
 path("M-149 396 L-148 318 Q-142 296 -96 300 C-71 298 -39 293 -31 283 C-27 278 -29 248 -30 222 L30 222 Q27 279 31 283 C40 292 72 298 96 300 Q142 296 148 318 L149 396");
 fill(skin,.97);
 p("M-28 230 L29 226 Q26 273 30 284 Q37 292 60 296 C11 309 -4 313 -28 282",skin2,0,.84);
 face(0,1,1);
 pop();
}
