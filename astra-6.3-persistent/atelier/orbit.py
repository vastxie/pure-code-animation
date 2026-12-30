"""The suspended sabre and costume details come out from under
the turning cloak. The equipment can swing independently of the hips."""
from .gust import *
from . import steel,tack,carousel
from .bearing import lattice
from .tailor import cloth_edges
from .satchel import hide
from .maelstrom import treacle
from .tempo import form
from .gather import pleats

def oblique_bag(j):
    # At the far end of the turn the gusset becomes visible, the
    # two belt loops hide and the flap recedes in depth.
    if not j:
        hide('744 1051 C742 1092 737 1153 754 1180 Q765 1192 797 1184',
             '744 1051 Q769 1038 783 1078 Q827 1152 798 1184',
             shade=['735 1058 L779 1061 Q742 1140 793 1187 L745 1189Z','758 1119 Q774 1177 821 1163 L791 1192 747 1167Z'],
             ink=['749 1092 Q751 1162 773 1176','761 1124 Q767 1175 787 1180'],
             base='985d4e',col=.15,dim='774239',sp=.018,w=.923,haze=1.265,proj=False)
        hide('754 1074 Q760 1121 780 1156 Q784 1165 804 1165',
             '754 1074 L782 1083 Q819 1148 804 1165',
             shade=['750 1089 L803 1115 779 1122Z'],
             ink=['764 1106 Q772 1153 784 1156 L806 1158'],base='a36757',dim='7a4239',sp=.019,col=.13,w=.804,haze=1.15,proj=False)
        hide('752 1049 L761 1095 Q763 1122 783 1118 L802 1118',
             '752 1049 Q775 1057 785 1077 L802 1118',
             shade=['769 1046 L768 1091 804 1111 804 1058Z'],
             ink=['771 1091 L789 1108','777 1088 L795 1094'],base='af705f',dim='885146',sp=.023,col=.21,w=.842,haze=1.19,proj=False)
    else:
        hide('383 980 C367 981 366 1014 367 1046 Q367 1056 383 1056',
             '383 980 Q399 982 405 1022 L398 1053 383 1056',
             shade=['369 975 Q385 974 387 998 L375 1058 364 1056Z'],
             ink=['384 981 C380 990 377 1011 375 1053','380 997 Q390 999 396 1004'],
             base='925b4e',dim='703b33',sp=.01,col=.11,w=.851,haze=1.37,proj=False)

def sideout():
    # One leg is occluded by the other. Only the last panels show.
    cloth_edges('716 1048 L580 1186',
                '716 1048 Q758 1079 777 1158 L780 1221',
                '580 1186 Q649 1209 722 1207 Q738 1189 743 1188 Q751 1194 759 1194 L763 1207 777 1216 780 1221',
                shade=['702 1056 L752 1173 753 1188 748 1189 733 1133 706 1193 676 1195Z'],
                marks=['733 1106 Q735 1161 745 1186','750 1172 Q755 1199 766 1199'],
                col='fbf5ed',sh='e1d6cc',k=.896,edge=.935,gain=.106,gloss=.011,haze=1.73,depth=.53)
    line('720 1207 L741 1189 Q743 1187 760 1195 L763 1207 Q785 1217 770 1222',.912,'26151a')
    oblique_bag(0)

def glimpse(j):
    if j==3:
        treacle('412 817 L402 877 Q397 926 386 948 L407 978',
                '412 817 L471 833 473 959 407 978',
                ['412 832 L429 884 399 932 381 904Z'],['410 858 L407 947'],
                k=.868,base='785d52',dim='513830',gain=.19,blur=1.86)
        tack.strap('388 929 L430 925','388 929 L377 971 398 986 437 987',low=['376 962 L421 970 410 996 376 980Z'],thread=0,w=.823,color='ce937a')
    elif j==4:
        # Weight transfers to the nearer leg; the two upper thighs
        # are hidden again below the rising edge of the cape.
        form('398 1040 Q392 1096 399 1209',
             '398 1040 L481 1043 484 1210 399 1209',
             ['394 1054 L443 1111 Q467 1133 459 1178 L506 1098 401 1021Z'],
             col='fbe7dc',shade='efc0b3',width=.934,haze=2.11)
        form('460 1077 Q460 1179 483 1230',
             '460 1077 L562 1040 578 1211 483 1230',
             ['450 1039 L454 1123 472 1094 540 1094 538 1060Z'],
             col='fae6db',shade='eec0b3',width=.915,haze=2.68)
        oblique_bag(1)
        cloth_edges('449 961 Q384 974 391 1065','449 961 L563 986 Q590 995 590 1054',
              '391 1065 Q412 1087 454 1088 L459 1093 Q466 1087 478 1087 Q524 1081 590 1054',
              shade=['388 1005 L487 1048 468 1060 451 1055 419 1034Z','506 969 L448 993 554 1065 592 1057 581 970Z'],
              marks=[('399 1035 Q431 1053 455 1057 L454 1090',.849),'434 1050 L416 1035','453 1058 L479 1042','464 1056 L493 1049'],
              col='fbf6ee',sh='e4dacf',k=.906,edge=.968,gain=.112,gloss=.017,haze=1.54,depth=.71)
        p=treacle('414 748 C392 756 416 851 399 932 L454 1009',
                  '414 748 Q499 742 564 761 Q549 875 587 940 L454 1009',
                  ['378 755 L411 777 Q427 834 408 932 L387 919Z','534 748 L552 864 509 930 554 973 617 904 588 742Z'],
                  [('409 766 Q417 894 403 935',.707),('428 758 L421 916',.689),
                   ('455 764 Q442 834 446 896 L453 974',.761),('462 767 Q452 850 460 901 L471 968',.713),
                   ('500 768 Q463 861 500 930',.769),'511 777 Q493 837 510 891','422 944 L430 961'],
                  k=.941,base='72554d',dim='4f3832',gain=.139,blur=1.482,shine=.007)
        with clip(p):
            soft(431,840,46,115,'9c7968',.163,2.01)
            for y in [787,822,858,894]:
                d=(y-780)*.054
                for x1,x2 in [(418,430),(430,418)]:
                    path=bez([x1-d,y],[424-d,y+9],[x2-d-1,y+17])
                    for x0,y0 in [path[0],path[-1]]:
                        oval(x0,y0,1.26,2.82,'644133',.503,'271316')
                    line(path,1.43,'2d1515')
                    stroke(path,.437,'896050',.66)
        turnback('503 937 L507 1001 579 1048',
                 '503 937 L593 913 579 1048',[],['512 998 L547 983'],w=(.684,None),col='747983')
        # lower belt crosses the facing, clasp is foreshortened
        tack.strap('391 968 Q461 933 566 896','391 968 L395 1006 Q495 975 581 942 566 896',
            low=['375 984 Q463 972 528 926 L592 934 455 1002 385 1015Z'],thread=0,w=.961,color='d4977d')
        tack.strap('395 914 Q410 973 543 1007','395 914 Q380 948 416 998 Q479 1057 546 1053 L543 1007',
            low=['396 943 L390 978 413 998Z','473 973 L569 1013 546 1062 462 1044Z'],thread=0,w=.945,color='dc9d81')
        tack.clasp(448,1010,.587,.58,12,True,.831)

def arms(j,front=False):
    # The guard crosses to the near side between exposures 272 and 274.
    if not front:
        if j==0:sideout()
        if j==1:
            with clip('294 943 L561 938 561 1160 312 1191 294 1188Z'):
                steel.case((531,975),(111,1377),1.419,dim=.07,bend=1.77,roll=.248)
        if j>=3:glimpse(j)
    if j<2 or ((j>=3)!=front):return
    hub,pt,pom,posts,scale,ch,tilt,bend=[
       ((418,981),(134,1395),(473,895),[(382,982),(454,977)],1.272,1.31,-2,3.82),
       ((375,973),(452,1451),(352,861),[(333,999),(409,948)],1.328,1.666,-5,-2.11),
       ((494,984),(754,1403),(430,873),[(455,1010),(530,943)],1.461,1.26,16,2.24)][j-2]
    steel.case(hub,pt,scale,w=.914,bend=bend,chape=ch,roll=.18,brass=.967,dim=.031,plain=True)
    steel.handle(hub,pom,[.977,1.151,1.192][j-2],yaw=.883,lip=.126,tilt=tilt,flip=-1,w=.926,n=8)
    steel.guard(hub,posts,[.943,1.227,1.239][j-2],w=.987,plain=True)

def costume(j):
    from . import yoke,whip
    lining_away(j)
    prance.shoes(j)
    yoke.distant(j)
    if j>2:yoke.shoulderblades(j)
    if j==4:whip.forestall()
    arms(j)
    if j>2:yoke.chemisette(j)
    leeward(j)
    if j==2:
        # Tip has swung out from the corner of the cloak.
        with clip('76 1180 L352 1180 362 1450 61 1450Z'):
            arms(j)
    arms(j,True)
    if j==3:whip.edgeon()
    yoke.topper(j)
    if j!=3:whip.over(j)

def passing(t):
    j=(t-268)//2
    with pen([2.865,2.837,2.858,2.818,2.847][j]):
        costume(j)
        from . import ripple
        if t==269:ripple.appearing()
        elif j==1:ripple.drawing_out()
        elif j==2:ripple.reverse_arc()
        elif j==3:ripple.hook()
        elif j==4:ripple.loop()
