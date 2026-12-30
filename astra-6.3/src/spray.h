// Swept locks in the upswing. Width follows the local tangent and
// tends quadratically to zero at each tip.
void tuft(V a,V b,V c,V d,D r,D phase=0,D flare=0){
 Sweep s;s.sample(76,[&](D t){
 D w=r*(.47+.56*sin(pi*t))*(1-pow(t,2.2));
 V v=bez(a,b,c,d,t);
 v.x+=sin(t*2*pi+phase)*sq(sin(t*pi))*flare;
 return pair{v,w};});
 s.band();grad(hair,hairs,c,a,.7,1,.66);
 s.band(.98,.37,.14,.95,.71);fill(hairs,0,.74);
 s.band(.45,.405,.04,.86,1);fill(0x856348,0,.57);
 s.band(-.78,-.49,.24,.63,1);fill(white,0,.46);
}
// A rising ribbon changes from a single wet point to a spiralling comb
// and then rolls off the crown, leaving room for the parting and the fringe.
void billow(D turn){
 D u=stepf(410,416),v=stepf(416,423),r=stepf(420,426);
 D sh=key({{410,0},{412,24},{416,19},{418,-9},{420,31},{424,12}});
 if(F<418){
 D lean=21*cos((T-409)*.79);
 for(int i:{-1,1}){
 at(0,0,i*(.92+u*.92),.91+.09*u);
 D rise=87+113*u+i*11;
 move({2,31});cb({48,-44},{72,-rise+75},{78,-rise});cb({79,-rise+76},{146,92},{84,170});quad({41,197},{2,31});
 grad(hair,hairs,{68,-22},{7,159},.79,1,.56);
 for(int j=0;j<3;j++){
 D h=rise*(1.32-j*.37);
 tuft({50.-j*7,124.+j*15},{138.+j*10,61.-j*3},{62.+j*31,-h+51},{36+23.*j,-h},20+j*2,j+T*.35,10.);
 }
 D w=45*u+5;
 paint({88,113},{132+w*.42,60},{76+w*.82,-94},{117+u*14,-104-u*118},4+2*u,hair,hairs,-.12,.85,.54);
 if(u>.4){
 path("M69 -104 C106 -200 44 -310 83 -327 C99 -332 106 -313 102 -298 C102 -321 79 -322 79 -304 C77 -279 116 -191 69 -104");
 grad(hair,hairs,{100,-225},{86,-92},.7);}
 pop();}
 D height=key({{410,.93},{411,1.02},{412,1.16},{414,1.28},{416,1.17},{417,1.01}});
 at(sh*.42,0,.73+.76*u,height);
 D wind=sin(T*.93)*18;
 move({-72,53});cb({-132,-117},{88+wind,-123},{9,-231});
 cb({-21,-292},{-72+lean,-375},{57+lean,-458});
 cb({-25+lean,-348},{-33+lean,-333},{25,-244});
 cb({76+wind,-157},{143+wind,-80},{61,81});closep();
 grad(hair,hairs,{-33,-52},{120,-40},.83,1,.38);
 glint({-26,2},{-63,-112},{63+wind,-121},{29,-205},10,hairl,.7);
 glint({18,-232},{-31,-287},{-53+lean,-398},{57+lean,-458},5,hairl,.88);
 for(int j=-2;j<3;j++){
 D q=j*.5,edge=abs(q),h=(100+170*u)*(1.28-edge*.54);
 V z{q*(34+14*u)+6,-h-17};
 tuft({46*q,28+63*edge},{109*q+14,2-64*u},{80*q+24+lean,-64-37*u},z,29+15*u,j*.29+T*.27,12+4*u);}
 pop();
 tuft({-77,72},{-36,-75},{75+42*u,-133},{11,-254-118*u},24+30*u,T*.33,14);
 for(int j=0;j<11;j++){
 D ang=j*2.4+T*.48;
 D y=-128-uhash(j+3)*235;
 D x=(55+63*u+22*sin(ang))*(j%2?1:-1);
 dot(x,y,1.4+2.7*uhash(j+35),2.3+6*uhash(j+12),hair,.64,17*sin(ang));}
 return;}
 for(int i:{-1,1}){
 at(0,0,i,1);
 D shift=turn*i*28,wide=key({{418,176},{420,234},{422,314},{424,388},{426,434}})+shift;
 D fall=key({{418,0},{420,22},{422,79},{424,139},{426,258}});
 D top=key({{418,365},{420,266},{422,141},{424,59},{426,-17}})+19*i;
 // broad, curved silhouette, overlapping waves on the lower edge
 move({-6,24});cb({85,-68},{wide+14,44+fall},{wide+64,-100+fall});
 cb({wide+109,119+fall},{wide-58,289+fall},{52,215});quad({-4,179},{-6,24});
 grad(hair,hairs,{143,28},{97,244+fall},.78,1,.48);
 for(int j=0;j<5;j++){
 D t=j/4.,dy=fall+(203-176*t);
 V a{9+45*t,165-139*t},b{147+60*r,317-192*t+fall*.54};
 V c{wide+87*t,dy+102},d{wide+15+25*t,dy-87-t*101};
 tuft(a,b,c,d,45-10*t,i*.3+t*.74+T*.13,16-6*t);
 }
 tuft({58,136},{121,184+fall},{218+v*63,332+fall},{251+77*v,104+fall},31,1.6,10);
 D q=stepf(418,422);
 if(F<=422){
 D xx=-17+q*119+i*(9+sh*.42);
 V a{21,32},b{65+120*q,112-q*15},c{163+82*q,-172+52*q},d{xx,-top+79};
 // The sweep thins to a brush hair and curls over the top.
 move(a);cb(b,c,d);
 cb({xx-56,-top+36},{xx+44,-top-76},{xx+79,-top+32});
 cb({xx+42,-top-36},{xx-16,-top+34},{xx+25,-top+72});
 cb(c+V{143,27},b+V{-21,114},a);closep();
 grad(hair,hairs,{130,4},{170,128},.8,1,.57);
 brush({31,41},b+V{11,60},c+V{69,26},d+V{5,0},.79,0x745242);
 glint({24,35},b+V{11,7},c+V{21,9},d,7,hairl,.59);
 tuft({-8,22},{122+49*q,112},{231+36*q,-54},{xx+26,-top*.78},46,1.5,11);
 if(F<=420)tuft({14,30},{104+48*q,3},{12,-top*.62},{51+q*56,-top*.45},20,1.1,14);
 if(F==418)tuft({-11,53},{146,19},{82,-223},{-83,-391.},25,i*.42,38);
 }else if(F==424){
 paint({57,47},{219,89},{276,-123},{172,-93},8,hair,hairs,-.5,.84,.62);}
 pop();}
}

