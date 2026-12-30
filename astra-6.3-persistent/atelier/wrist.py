"""Foreshortened hands and loose bell cuffs of the last pose. The
middle, ring and little fingers are behind the plane of the metacarpals.
Two rigid transforms, then a second set of joint flexions in their frame.
"""
from .waves import *
from . import spin as silks

def lower_fingers(e):
    # Wrist expansion, projection of the first joint of the index and
    # swing of each finger as the hand lowers and the thumb draws in.
    p=step(461,476,e)
    dx=keys(e,{461:-2,464:2,467:3,470:0,476:0})
    u,v=keys(e,{461:(-3,0),464:(-4,5),467:(-1,2),470:(-1,1),473:(0,0)})
    with X(x=u,y=v):
        # Master pose uses coordinates in the last frame, the palm is
        # nearly parallel to the line of sight.
        shadow='e3ad9b'
        rings=[
            [[315,1016,7],[301,1029,6],[294,1044,5.7],[299,1061,4.3]],
            [[313,1016,7],[291,1031,6],[281,1046,6.1],[279,1064,5.3],[274,1073,3.6]],
            [[301,1025,6.5],[281,1040,6.1],[270,1056,5.2],[257,1066,3.6]]]
        spreading=[
            [[314,1015,7],[303,1029,6],[292,1042,5.7],[284,1053,4.2]],
            [[313,1017,7],[294,1031,6],[287,1042,6],[279,1051,5],[272,1057,3.7]],
            [[304,1027,6],[290,1037,5.9],[279,1052,5.5],[267,1064,3.7]]]
        for j,(a,b) in enumerate(zip(spreading,rings)):
            path=mix(a,b,p)
            with solid('f6d9c9',shadow,w=.85,gain=.34,edge=.1,bias=-.13):
                pipe(path,.9,n=52,m=39)
        with solid(WARM,PINK,w=.89,gain=.31,bias=-.1,edge=.09,relax=1.4):
            # The plane from carpus to knuckle is tilted away from
            # camera, and is shallower than it is across the wrist.
            a='329 977 Q327 998 305 1009 Q267 1033 263 1045 Q258 1052 251 1057 Q247 1061 254 1061'
            b='358 992 C346 1015 350 1022 333 1028 C316 1027 291 1028 278 1044 Q265 1060 254 1061'
            loft_edges(a,b,.91,n=107,m=69)
            path=mix([[340,1000,10.6],[339,1024,9.9],[326,1037,7.3],[314,1052,4.9]],
                     [[340,1001,11],[340,1021,9.4],[327,1038,7.7],[317,1058,4.5]],p)
            pipe(path,1.13,k=8.1,n=81,m=49)
        with on_surface():
            field('312 1008 L356 1021 377 1007 320 958Z',PINK,.86)
            soft(300,1028,34,17,'ffcfbf',.44)
            flick('284 1029 Q294 1020 312 1017',5,'fffcf8',.59)
            stroke('322 1021 Q330 1025 324 1035',.59,'ba826f')
            stroke('310 1008 Q331 1013 348 1019',.49,'d69b88',.68)

def cuff_near(e):
    x,y,roll=keys(e,{458:(236,927,16),461:(273,947,22),464:(301,976,15),
            467:(315,993,9),470:(324,1000,5),473:(331,1005,2),
            476:(334,1007,1),480:(334,1008,-.8),487:(333,1008,0)})
    with X(x,y,a=roll,pivot=(333,1008)):
        # Inner lip of the bell. Separate from the fluted shell.
        a='283 994 Q290 1001 310 1003 Q322 989 337 1002 Q353 997 381 1018 Q395 1031 385 1042'
        b='283 994 C275 1005 305 1022 324 1031 Q344 1044 364 1045 Q372 1047 369 1041 Q377 1045 385 1042'
        lock(a,b,.79,.95,col='737881',shade='4d5460',glint=0,gain=.38,band=.25,light=(.5,.6))
        with X(333,1008,a=-roll*.12,pivot=(333,1008)):
            lower_fingers(e)
        a='283 994 C295 984 315 968 341 954 C375 948 393 994 389 1036 Q387 1042 382 1043'
        b='283 994 C294 992 308 1009 310 1002 Q308 994 316 995 Q327 998 341 1006 Q347 1008 343 1013 Q346 1018 355 1016 Q375 1019 363 1026 Q363 1030 372 1031 Q389 1033 382 1043'
        silks.fabric(a,b,.62,turn=-.26,w=.94,
              folds=[('333 965 Q324 978 309 989',-4),('357 963 Q361 1002 354 1012',-6),
                  ('369 982 Q381 1000 380 1030',4)],
              kinks=['360 968 Q370 985 390 989 L390 1003 357 972Z','309 995 Q312 987 331 1000 L320 1013Z'])
        # A slack roll of fabric wrapped around the seam, close to
        # the underside when the wrist comes to rest.
        a='303 976 C290 944 309 935 337 938 Q365 939 402 978 Q424 1001 389 1018'
        b='303 976 C330 956 340 969 373 992 Q385 1001 389 1018'
        silks.fabric(a,b,.48,turn=.74,w=.98,folds=[('309 964 Q322 951 344 969',3.8)],
                 kinks=['372 989 Q385 995 400 991 Q408 998 394 1019 L378 1016Z'])

def falling_fingers(e):
    g=step(464,475,e)
    # Tips lead on the way into the sweep. The little finger is visible
    # at the far edge under the index finger by the time the arm stops.
    paths=[
      ([[737,998,7.5],[749,1023,6],[740,1049,4.1]], [[741,1008,7.4],[745,1033,6],[740,1050,4.1]]),
      ([[738,1005,6.8],[760,1023,6.7],[766,1041,5.6],[765,1055,4]],
       [[745,1009,6.8],[759,1036,5.8],[758,1055,5.5],[758,1064,4.7]]),
      ([[746,1004,7.1],[765,1017,6.1],[775,1035,5.7],[783,1049,4]],
       [[748,1010,7],[769,1033,6.7],[769,1055,5.8],[773,1067,4.1]]),
      ([[748,1003,7.3],[770,1008,5.9],[795,1017,4]],
       [[745,1003,7],[771,1014,6.8],[797,1030,3.9]])]
    for p,q in paths:
        with solid('f4d1c2','d39b8d',w=.88,edge=.1,gain=.38,bias=-.14):
            pipe(mix(p,q,g),.93,n=61,m=49)
    with solid('f7d7c6',PINK,w=.9,gain=.39,bias=-.14,edge=.13):
        a='721 997 Q735 1004 745 1024 Q766 1024 776 1031 Q798 1056 803 1052'
        b='752 982 C740 1001 765 1006 774 1014 Q789 1031 801 1046 Q805 1049 803 1052'
        loft_edges(a,b,1.01,n=103,m=67)
        pipe([[724,1004,10],[732,1023,8.7],[747,1037,6.6],[754,1049,4.7]],1.12,k=7,n=73,m=59)
    with on_surface():
        field('708 971 L776 981 759 1006 731 1026 706 1021Z','eab9a8')
        stroke('755 996 Q748 1007 744 1026',.84)
        stroke('744 1023 L783 1030',.62)
def cuff_far(e):
    x,y,roll=keys(e,{461:(805,957,-32),464:(775,984,-23),
                467:(762,997,-13),470:(751,1001,-5),473:(749,1004,-2),487:(747,1006,0)})
    with X(x,y,a=roll,pivot=(747,1006)):
        falling_fingers(e)
        a='693 1026 Q686 980 684 950 Q695 928 720 939 C762 929 750 962 764 969 Q780 979 766 992'
        b='693 1026 C704 1049 712 1029 740 1021 Q748 1019 748 1009 Q758 996 766 992'
        silks.fabric(a,b,.7,turn=.46,w=.9,folds=[('715 965 Q729 1006 741 1010',-4),('730 965 Q742 990 757 997',-4)],
             kinks=['673 937 L757 946 Q721 984 735 1021 L698 1031Z'])
        a='690 987 Q685 951 705 930 Q720 920 741 926 C761 929 772 950 762 965'
        b='690 987 Q700 985 709 975 Q733 958 762 965'
        silks.fabric(a,b,.69,turn=.44,w=.97,folds=[('710 944 Q733 940 753 959',7)])
