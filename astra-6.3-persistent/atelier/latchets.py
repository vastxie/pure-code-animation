"""Construction insert. The laces press into soft ochre eyelets, grow
in short passes, then rest in front of a narrow continuous leather lap."""
from .paint import *
from .hand import lift_zone

def eye(x,y,ch=1,w=1,turn=-8):
    with X(x,y,w*ch*1.264,w*1.137,turn):
        p=ellipse(.1,.22,10.53,11.12)
        oval(.61,3.22,13.3,14.61,'4c291e',a=.224)
        field(p,'eac78f')
        with clip(p):
            with solid('fce4b1','cb9458','fffadd',gain=.488,bias=-.317,w=0,edge=0,gloss=.326):
                tube(ellipse(.1,-.3,7.32,8.19),4.34,.97,m=57)
            field(p,'ffe9ba',.67)
            oval(1.17,-.4,4.97,5.42,'694335',.386,'361606')
            flick('-9 -1 Q-8 -10 1 -9',4.76,'fffbed',.947)
        line(p,[.708,.71,.761,.706,.744,.698,.732,.689,.717,.731,.803,.797],'180905',loop=True)

def cord(p,bend=-6,w=1,level=1,taper=0):
    p=curve(p)
    if len(p)==2:
        d=unit(p[1]-p[0])
        p=bez(p[0],mix(p[0],p[1],.5)+perp(d)*bend,p[1],n=79)
    else:p=redist(p,83)
    p=at(p,np.linspace(.015 if taper>=0 else 0.,.985 if taper<=0 else 1.,len(p)))
    t=lin(len(p))
    v=lift_zone(t/.26) if taper<0 else lift_zone((1-t)/.244) if taper else 1.
    width=w*(5.923+.103*np.sin(t*6.56+.87)+.091*np.sin(t*13.1-.98))
    if taper:width*=.69+.31*v
    c=dye('785043','ab8a7d',level)
    with X(1.8,2.8):
        line(p[8:-8],[2.15*w,3.38*w,3.24*w,2.34*w],'421c12',.158)
    with solid(c,'87655d',w=.683,light=(-.41,-.68),edge=0,gain=.24,bias=-.32,ink='170807'):
        tube(p,width,.91,m=53,cap=(True,True))
    with on_surface():
        if level>.74:
            flick(offset(p,-3.14)[6:-15],1.73,'d8b9a9',.372*level)
        if taper:
            a=p if taper>0 else p[::-1]
            flick(a[-45:],11.3*w,'725043',.712)
    if taper:
        a=p if taper>0 else p[::-1]
        stroke(offset(a,width*.922)[26:71],.436,'1b0808')

def pleat(e):
    from .girdles import rails
    from .maelstrom import gleam
    j=step(172,182,e)
    # The reflection is interrupted twice on the canvas binding, once
    # at the upper turn and once on either side of the pinched pleat.
    one,two,three,four,five,six,seven=rails(e,{
        172:('357 142 Q365 139 373 143 L378 204 Q373 211 361 182 Q344 155 357 142Z',
             '372 214 L392 280','396 297 Q399 310 404 318',
             '404 390 Q417 385 440 383','399 439 Q431 420 474 424',
             '414 485 Q439 482 477 494',
             '413 490 Q394 565 363 626 L343 638 365 651 380 616 421 491Z'),
        174:('357 140 Q375 125 385 143 Q375 153 375 192 Q348 163 357 140Z',
             '380 208 L389 241','411 288 Q421 327 428 346',
             '419 398 Q429 390 446 383','417 437 Q437 430 463 430',
             '418 489 Q441 486 469 495',
             '426 496 Q398 594 368 635 L349 640 376 652 391 618 435 491Z'),
        176:('357 139 Q366 131 379 134 Q372 148 376 170 Q353 158 357 139Z',
             '376 174 L388 222','412 302 Q421 329 429 350',
             '421 400 Q438 393 448 388','417 436 Q434 429 449 432',
             '426 494 Q450 489 465 499',
             '433 501 Q401 599 377 634 L360 639 377 648 395 610 441 498Z'),
        179:('357 139 Q363 131 378 132 Q371 141 375 155 Q357 157 357 139Z',
             '372 163 L384 201','415 305 Q424 337 429 355',
             '421 397 Q436 389 445 389','416 442 Q426 436 436 436',
             '426 503 Q440 497 458 499',
             '438 507 Q393 628 376 637 L361 641 378 649 394 616 443 499Z'),
        182:('356 140 Q362 130 378 131 Q371 139 378 153 Q359 154 356 140Z',
             '371 164 L381 204','417 310 Q424 336 433 356',
             '415 396 Q433 383 445 388','414 444 Q426 438 439 438',
             '426 510 Q442 505 453 505',
             '439 508 Q393 634 376 639 L360 640 378 650 392 622 445 499Z')
    },n=69)
    with defocus(1.34):
        field(one,'d9a697',.942)
        if e==172:
            flick('344 153 Q370 131 409 129',6.27,'ddaca2',.907)
            flick('367 161 L357 171',10.8,'916656',.611)
        if e<=174:
            p=blendcurve('288 111 Q327 100 352 104 Q405 64 478 92','338 109 Q400 96 433 98',step(172,174,e))
            gleam(p,[1.,5.,5.6,6.1,7.8,6.,1.],.865)
        else:gleam(bez((337,111),(352,108),(403,105)),[3.,7.6,6.5,4.,1.],.859)
        gleam(two,[1.,4.6,5.5,4.5,1.],.93)
        gleam(three,[.1,4.84,5.21,4.92,.75],.932)
        gleam(four,[8.,15.,18.,13.,5.],.867)
        gleam(five,[3.,10.,11.,10.,1.] if e<=174 else [4.,9.,10.,6.,2.],.897)
        if e<=174:
            gleam(five[25:]+[-2.,13.],[2.,8.,10.,7.,2.],.91)
        gleam(six,[6.,12.,13.,10.,3.],.896)
        field(seven,'d7a496',.91)
        if e==172:stroke('414 518 Q393 596 362 637',.514,'673d30')
    p=keys(e,{172:(418.,418.,376.,653.),174:(434.,421.,380.,651.),182:(446.,421.,381.,646.)})
    with X(p[0],p[1]):
        line('-76 13 Q-48 -1 -25 -2 L-3 -2',[.25,.483,.668,.71,.668,.493,.279],'1f0e0b')
        stroke('-66 60 Q-33 44 -9 58',.481,'1e110b')
        stroke('-65 60 L-40 60',.376,'26120f')
        stroke('-26 50 Q36 48 77 73',.603,'21110d')
        stroke('-72 25 Q-41 16 -12 7',.811,'261311')
        line('-4 -46 Q1 -31 -4 -18 Q-10 -11 1 8',[.56,.817,.65,.71,.724,.34],'290f12')
        stroke('-6 42 Q2 55 -4 67',.536,'250c0d')
    stroke(bez((p[0]-3,p[1]+75),(p[0]-12,551),(p[2],p[3])),.594,'180b0b')
