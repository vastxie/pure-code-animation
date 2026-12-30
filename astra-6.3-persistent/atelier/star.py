"""Head rig in full figure scale. Neutral pose is the last cel. It
takes an independent cue for the gaze, fringe and the two side curls."""
from .fringe import *
from .timing import pose,pano
from . import figure as costume

# Origin is in the middle of the pointed chin. Eyes lead the hips on
# the way out of the turn. Profile poses use a different cheek shell.
CHIN={452:(516,558),454:(530,562),456:(552,561),458:(562,562),
      461:(568,564),464:(559,565),467:(552,566),470:(550,566),
      473:(547,567),476:(545,567),478:(545,567),480:(546,567),
      482:(547,567),484:(547,567),487:(547,567)}
def face_anchor(t):
    return keys(t,CHIN)
def face_space(t):
    x,y=face_anchor(t)
    # Small orientation changes as the weight comes onto the right foot
    sx,sy,a=keys(t,{452:(1.04,1.,-1),454:(1.025,1.,2),456:(1.01,1.,1),458:(1.,1.,-2),
                    461:(1.,1.,-1.7),464:(1.,.998,-1.9),467:(1.,1.,-1.5),470:(1.,1.,1.),473:(1.,1.,.4),476:(1.,1.,1.),487:(1.,1.,0)})
    return X(x,y,sx,sy,a,pivot=(547,567))
def smallface(t):
    v=keys(t,{452:-.66,454:-.17,456:.1,458:.26,461:.35,464:.28,467:.18,470:.04,476:.01,487:0})
    # Tilt and depth of the far eye, increasing as the nose turns off center.
    def yaw_cheek(q):
        u,y,z=q.T
        w=lift_zone((573-y)/126)
        return xyz(u-v*27*w,y,z)
    l='541 343 C445 340 421 403 461 491 Q477 534 494 544 Q521 560 547 567'
    r='541 343 C626 334 647 411 618 491 Q610 533 589 546 C576 555 553 566 547 567'
    with warp(yaw_cheek):
        frontal_ear(480,505,.333+.026*v,.266,-7,.83)
        frontal_ear(604,506,-.257+.037*v,.25,3,.83)
        edge=join(l,curve(r)[::-1])
        def features(q,v,a):
            x,y,z=q.transpose((2,0,1))
            u=np.abs(x-549)
            relief=np.exp(-(u/16)**2-((y-505)/30)**2)*19-np.exp(-((u-48)/23)**2-((y-472)/23)**2)*9
            return xyz(x,y,z+relief*np.maximum(0,np.cos(a)))
        with clip(edge):
            field(edge,WARM)
            with solid(WARM,PINK,w=0,edge=.03,gain=.16,light=(-.7,-.13),bias=-.18):
                loft_edges(l,r,.91,n=128,m=91,bend=features)
            field('448 498 Q503 454 512 410 Q521 438 539 461 Q550 467 548 464 Q566 477 579 464 Q586 447 582 420 Q602 462 625 485 L652 288 424 297Z',PINK,.55)
            soft(515,522,69,27,'ffbca7',.19)
        line(l,[.96,1.,.96,.99,.92,.8,.76,.91,.93,.99,.96])
        line(r,[.93,.95,.97,.97,.94,.83,.79,.93,.89,.94,.98])
    # Adjust iris ellipses separately. Fine iris rim still has a blue
    # middle, pale lower crescent, lifted lash and a specular reflection.
    with pen(G.pen*.51):
        for j in range(2):
            s=1 if not j else -1
            x=501 if not j else 589
            x=x+v*(3+3*s)
            y=484 if not j else 485
            sx=(.126 if not j else .1175)*(1+.095*s*v)
            sy=.126
            a=(-2+5*v) if not j else (5+6*v)
            xm=1 if not j else -1
            with X(x-3*s*v,y,sx*xm,sy,a,pivot=(185,836)):
                blush(j,.79,.33)
                sclera(365)
                with pen(G.pen*.93):
                    silver_iris(396,j,drift=-7-5*s*v)
                # The lower reflection shrinks as the key lamp becomes a
                # small fraction of the cornea in the full-figure view.
                with clip(IRIS):
                    soft(189,917,102,90,'728398',.55,1.45)
                    oval(188-5*s*v,835,21.7,48,'444f63',.19,'324054',a=.84)
                soft(198,994,70,26,'fff3df',.23)
                sable()
                eyelid_shadow(396)
                with X(y=-21):eyebrow()
        with X(554+2*v,512,.115,.114,1,pivot=(540,1084)):
            nose(sparkle=.85)
            oval(540,1084,10,14,INK,angle=10)
        with X(549+1.7*v,535,.116,.106,pivot=(540,1288)):
            smile()

def small_curls(t):
    # Distance from the cheek of each curl. On the first two poses the
    # ends are swept almost horizontal by the turn.
    key=min(487,t)
    dx,dy,rx,ry=keys(key,{
        452:(-62,-42,-12,-7),454:(-87,-15,-14,2),456:(-68,-30,-21,3),
        458:(-61,8,-11,4),461:(-10,-1,-1,5),464:(4,-1,14,9),467:(-3,4,21,4),
        470:(-6,3,13,1),473:(-3,-1,-7,-4),476:(1,-1,-2,2),487:(0,0,0,0)})
    # Left and right spirals tuck back under the helix.
    for j in (0,1):
        v=1 if not j else -1
        x,y=(441,473) if not j else (632,477)
        d,h=(dx,dy) if not j else (-rx,ry)
        d+=keys(t,{452:9,456:3,458:1,461:3,467:0})*v
        if t<461 and not j:continue
        with X(x,y,v,1):
            def swing(q):
                u,Y,z=q.T
                c=lift_zone((Y+20)/114)
                return xyz(u+c*d,Y+c*h,z)
            with warp(swing):
                a='5 -66 C-19 -17 -12 45 7 73 Q38 111 38 81'
                b='-2 -69 C-55 99 20 111 30 101 Q40 97 38 81'
                lock(a,b,[.03,.3,.53,.55,.73,.81,.81,.79],[.01,.3,.63,.81,.87,.92,.87,.81],
                    band=.48,glint=.41,gain=.18,roll=.57)
                stroke('-3 36 Q-1 77 27 90',.43,SEPIA,.84)
                flick('0 33 Q-7 78 23 93',6,FAWN,.63)
def forecap(t):
    # Continuous shell for the side of the head underneath the bangs.
    l='531 305 C458 296 407 359 396 446 Q392 524 451 511 L548 452'
    r='531 305 C632 293 664 396 663 488 Q658 517 621 519 L548 452'
    with clip(join(l,curve(r)[::-1])):
        field(join(l,curve(r)[::-1]),SILK)
        with solid(SILK,'d7b795',w=0,edge=0,bias=-.23,gain=.36):
            loft_edges(l,r,.88,n=93,m=77)
        field('583 308 C641 338 642 466 631 514 L697 498 623 325Z',FAWN,.57)
        flick('407 411 Q433 319 509 310',12,HILITE,.84)
    line(l,[1.01,1.04,.98,1.,.29,.01,.01,.01,.01,.01,.01,.01])
    line(r,[.98,1.04,1.,.97,.94,.01,.01,.01,.01,.01,.01])
def little_fringe(t):
    # Root placement. A single outline is shared between the masses on
    # either side so that the camera can approach the face.
    def lean(p):
        x,y,z=p.T
        k=keys(t,{452:-17,454:-6,456:13,458:19,461:11,464:9,467:3,470:1,473:0,487:0})
        return xyz(x+k*lift_zone((500-y)/157),y,z)
    with warp(lean):
        l='546 321 C491 287 407 339 431 481 Q441 464 460 478 Q484 430 541 403'
        r='546 322 Q648 318 649 476 Q638 457 628 485 Q602 430 541 403'
        lock(l,r,None,None,gain=.19,band=.31,glint=.21)
        a='543 324 C480 306 386 390 438 484'
        b='543 324 Q543 421 443 475 Q437 480 438 484'
        lock(a,b,None,[.01,.09,.19,.33,.47,.69,.65,.86],gain=.11,glint=.28,band=.29)
        # Forelock oscillation is measured from the fringe's point of
        # rest. All the roots go to the same point near the cowlick.
        data={
        452:(-39,12,-43,-42),454:(-29,4,-38,-28),456:(-14,6,-34,-17),
        458:(-9,7,-21,0),461:(7,-1,5,-4),464:(12,-8,9,-7),467:(9,0,12,1),
        470:(4,0,5,1),473:(-4,0,-4,0),476:(-3,0,-2,0),487:(0,0,0,0)}
        f,g,h,i=keys(t,data)
        def slip(q):
            u,y,z=q.T
            w=lift_zone((y-353)/108)
            a=lift_zone((u-480)/117)
            return xyz(u+(f*(1-a)+h*a)*w,y+(g*(1-a)+i*a)*w,z)
        with warp(slip):
            lock('499 359 C455 372 441 425 440 479',
                 '499 359 Q483 428 461 476 Q446 469 440 479',None,-.53,band=.39,glint=.37)
            lock('535 343 C477 358 485 445 465 463',
                 '535 343 C507 391 535 417 465 463',
                  [.02,.21,.28,.34,.56,.77],[.03,.27,.51,.78,.88,.77],
                  gain=.19,glint=.36,band=.37,marks=['471 451 Q483 398 498 378'])
            lock('557 335 Q575 406 621 481','557 335 C632 349 680 491 621 481',
                [.04,.22,.49,.58,.74,.81],[-0.,.21,.52,.63,.75,.81],glint=.44,band=.66,roll=.49,
                marks=['622 477 Q634 394 578 359','626 467 Q643 466 642 403'])
            lock('536 342 C514 366 502 435 537 466','536 342 C574 371 519 420 537 466',
                 [.04,.35,.47,.62,.77,.81],[.01,.26,.41,.51,.56,.71],
                 glint=.34,band=.36,gain=.21)
            lock('548 348 C527 408 520 461 562 467 Q559 463 560 458 L574 466',
                 '548 348 C582 349 587 436 574 466',[.02,.09,.34,.66,.77,.8,.78],[.02,.18,.34,.57,.68,.71],glint=.33,band=.34,roll=.41,
                 marks=['567 461 Q555 447 550 373','574 448 Q568 455 573 465'])
            if t<=458:
                lock('564 354 C594 383 568 451 513 460',
                     '564 354 Q598 453 513 460',-.56,-.71,glint=.51,band=.37)
                hairs(['481 434 Q470 459 449 468','485 439 Q478 456 454 461','484 454 Q501 458 506 439'])
            if t==464:
                lock('531 343 Q561 414 544 455','531 343 Q591 411 544 455',-.44,-.71,glint=.27,band=.41)
                lock('553 349 Q613 401 572 459','553 349 Q626 405 572 459',-.58,-.58,glint=.28,band=.42)
            with clip('429 374 Q503 242 608 345 L627 380 542 397Z'):soft(536,344,79,28,SILK,.92,1.04)
        hairs(['473 347 Q520 306 541 326','543 323 Q596 308 641 398','504 318 Q521 314 536 322',
              '443 469 Q430 408 471 354','430 475 C424 430 449 382 479 352'])
        for x,y,angle in [(429,383,41),(437,379,36),(460,391,26),(470,387,29),(501,385,15),(520,389,15),(536,391,-6),(547,389,-8),(598,376,-24)]:
            with X(x,y,1,1,angle):
                flick('0 -12 L0 9',7,'fff9f0',.68)
        if t>458:
            with pen(G.pen*.46):
                for x,sy in ((502,.12),(589,-.12)):
                    with X(x,484,sy,.13,pivot=(185,836)),opacity(.61):eyebrow()
    if t<461:
        l,r=keys(t,{452:(383,569),454:(386,546),456:(384,535),458:(420,579)})
        lock('478 364 C392 481 391 623 450 572',bez((478,364),(500,493),(l,r),(450,572)),[-0.,.25,.47,.6,.66,.72,.56],-.6,glint=.46,band=.42)
    # spring-back of the antenna at rest, tip underdamped
    hair_spring(t)
def hair_spring(t):
    keyframes={
    452:('544 327 C553 274 427 338 458 225','544 327 C530 281 402 306 458 225'),
    454:('544 327 C560 222 441 305 422 254','544 327 C538 267 430 328 422 254'),
    456:('548 325 C586 243 473 239 443 287 Q428 303 416 302','548 325 C552 263 483 260 450 289 Q430 307 416 302'),
    458:('547 324 C609 246 474 203 449 283','547 324 C557 248 476 233 449 283'),
    461:('548 325 C618 215 493 190 465 260','548 325 C580 250 506 214 465 260'),
    464:('545 324 C635 269 545 181 478 236','545 324 C589 261 543 208 478 236'),
    467:('542 324 C624 259 533 198 468 222','542 324 C567 271 509 211 468 222'),
    470:('542 324 C594 262 506 207 437 259','542 324 C557 270 501 230 437 259'),
    473:('542 324 C594 228 481 215 453 273','542 324 C565 246 475 229 453 273'),
    476:('542 324 C612 237 463 214 450 275','542 324 C566 261 476 242 450 275'),
    487:('542 324 C624 249 465 211 451 281','542 324 C565 255 476 245 451 281')}
    a,b=rail(t,keyframes,0),rail(t,keyframes,1)
    lock(a,b,[.23,.91,1.,1.,.96,.94,.91,.92],[.36,.85,.89,.86,.86,.94,.97,.84],glint=.21,band=.27,gain=.16)
def idol(t):
    with face_space(t):
        forecap(t)
        smallface(t)
        small_curls(t)
        little_fringe(t)
