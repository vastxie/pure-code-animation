"""Long counter-swing on the last beat. Three levels of locks pass
behind the shoulders. The set of controls over the occiput hardly
moves, then the ends descend past the hands and the width shrinks."""
from .heliotrope import *
from .sway import edge
from .bearing import lattice
from .fleece import wire

CHALK='fbedD2'
INSIDE='e3c9aa'
APRICOT='e8ceb0'
BROWN='4e382d'
EDGE='1b1117'
INKY='0c070f'

def plume(l,r,s=(),m=(),shine=(),*,w=(.944,.911),tone=CHALK,d=.177,st=1.861):
    return silk(l,r,s,m,shine,w,base=tone,gain=d,gloss=.019,drift=st)

def core(e):
    # The nape and lower layer of hair are in penumbra, but never
    # black. A warmer bounced light is visible beside the white sleeves.
    lean=keys(e,{470:1.,473:.291,476:.097,478:.043,480:.013,482:0.})
    with X(536+lean*2,540,1+lean*.019,1,a=.21*lean,pivot=(536,540)):
        p=plume('546 350 C388 352 421 519 378 684 Q363 747 346 790 Q271 956 434 974 L572 954',
            '546 350 C665 387 622 536 675 699 Q775 847 698 952 Q626 962 572 954',
            ['355 496 Q407 627 343 748 L390 732 433 532Z',
             '554 460 Q559 562 606 630 L645 720 703 790 726 850 664 424Z',
             ('450 496 Q486 503 429 694',24.4,.714),
             ('581 462 Q585 590 645 692',19.6,.571),
             ('422 641 Q329 831 391 885',17.3,.608)],
            [('428 443 C462 561 373 638 357 759',.551,BROWN,.74),
             ('456 458 Q470 567 410 676',.743,BROWN,.669),
             ('483 523 Q500 567 458 608',.812,BROWN,.749),
             ('588 520 Q583 603 649 683',.786,BROWN,.656),
             ('598 510 Q605 626 661 684',.583,BROWN,.594),
             ('565 538 Q575 605 614 627',.681,BROWN,.756)],
              [],w=(None,None),tone='e6cdaf',d=.313,st=2.071)
        with clip(p):
            soft(521,505,178,124,'c7a489',.517,1.515,-7)
            soft(462,611,103,53,'c8a589',.247,1.928,-34)
            soft(599,590,108,87,'c6916d',.128,1.63,-22)

def lower_l(e):
    # Independent points of the fringe beneath the outside left loop.
    if e==470:return
    r=keys(e,{473:1,476:.356,478:.112,480:.055,482:0})
    bind=[(388,723),(423,693),(457,827),(344,902),(409,945),(282,998),
          (316,1084),(368,1101),(421,1118),(486,1017)]
    to=A(bind)+r*A([(-2,1),(4,3),(1,-1),(7,4),(-3,-4),(-14,-8),
                    (-5,-2),(-5,3),(-5,-8),(-2,-15)])
    with lattice(bind,to,1,slope=(-28,7),softness=.0019):
        p=plume('296 761 C344 853 279 930 320 1035 C344 1051 339 1090 312 1081 C322 1093 363 1095 368 1054 Q371 1062 389 1070 C406 1078 397 1121 367 1101 C385 1123 428 1109 422 1074 C442 1085 449 1122 417 1120 C451 1124 467 1098 457 997',
          '296 761 C390 627 389 569 457 593 C450 639 508 807 436 945 Q432 974 457 997',
          ['316 885 Q338 951 312 998 L325 1048 346 1057 320 1017 Q357 969 362 899Z',
           '375 648 Q344 744 292 799 L306 858 337 736Z',
           '409 820 Q403 941 445 984 L447 1057 428 1010 404 992Z',
           '384 1042 Q409 1057 436 1100 L451 1144 428 1098Z',
           ('394 591 Q357 712 323 754',15.1)],
          [('383 1032 Q395 1044 403 1065',.487,BROWN,.733),
           ('395 1009 Q405 1051 434 1064',.639,'8b624b',.746),
           ('410 696 Q312 781 351 855',.479,BROWN,.678)],
          [],w=(edge(.12,.86,1.01,.917,2.171),None),tone='ebd0b1',d=.193)
        with clip(p):
            soft(343,1076,47,59,'fff6dd',.288,1.661)
            soft(379,1075,67,73,'fce9c5',.235,1.282,-24)
        # The dark side of a second curl crosses behind the narrow sleeve.
        plume('436 521 Q411 668 304 741 C251 779 252 922 320 958 Q408 1013 280 1042',
              '436 521 Q470 709 391 821 C325 926 409 970 280 1042',
              ['270 778 Q354 759 351 837 Q335 854 381 884 L363 960 322 880Z',
               '359 757 Q349 829 368 852 L338 840 327 817Z',
               ('357 779 Q323 836 355 854',9.1)],
              [('371 723 Q280 792 350 852',.741,'77513c',.697),
               ('383 743 Q337 793 348 850',.491,BROWN,.51)],
              [],tone=INSIDE,d=.156,w=(None,edge(.041,.571,.706,.867,1.484)))
        # Small tuft visible in the opening between the knuckles and
        # the outermost loop.
        plume('282 877 C263 955 258 1015 282 1043',
              '282 877 Q400 954 304 977 Q269 988 282 1043',
              ['257 954 Q291 968 303 1001 L286 1031 318 1020 347 974Z'],[],[],
              w=(None,edge(.057,.536,.884,.933,1.73)),tone='e6ceaf',d=.214)

def lower_r(e):
    # Narrow curl behind the lower hand. Its far end continues the
    # arc below the falling sleeve as the lap of the cape slips down.
    if e<=470:return
    r=keys(e,{473:1,476:.39,478:.175,480:.089,482:0})
    with X(718+16*r,1030-6*r,1+.18*r,1.,a=-2*r,pivot=(718,1030)):
        p=plume('648 738 C741 842 657 947 690 1058 Q706 1109 749 1079 C732 1094 691 1072 743 1031 Q796 991 765 930',
             '648 738 Q666 835 765 930',
             ['669 863 Q706 937 702 998 L728 1047 751 1025 731 964Z','697 1039 Q692 1077 715 1098 L677 1095Z'],
             [('692 982 Q700 1042 726 1045',.528,BROWN,.595)],
             [],w=(edge(.027,.736,.921,.85,1.53),None),tone='e7cdae',d=.184)

def closing(e):
    core(e)
    lower_l(e)
    lower_r(e)
    from .winter import west
    from .summer import east
    west(e)
    east(e)
