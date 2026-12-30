import numpy as np
def hx(s): return [int(s[i:i+2],16)/255 for i in (0,2,4)]
M={}; ROWS=31; NC=64
_t=np.zeros((ROWS,NC,4),np.float32)
def add(name,lit,shade,tex=0.10,thr=0.47,hi='FFF6EE',hs=1.0,lw=(1.0,0.62,0.62,0.0),inner='1E1512',crease=0.2,dthr=1.0,soft=0.006,shw=1.0,deep=None,dt=-1.0,grad=0.05,outer='15100F',flag=0):
    i=len(M)+1; M[name]=i
    _t[0,i]=hx(lit)+[tex]; _t[1,i]=hx(shade)+[thr]; _t[2,i]=hx(hi)+[hs]; _t[3,i]=lw; _t[4,i]=hx(inner)+[crease]
    _t[5,i]=[dthr,flag,soft,shw]; _t[6,i]=(hx(deep) if deep else hx(shade))+[dt]; _t[7,i]=[grad,0,0,0]; _t[8,i]=hx(outer)+[0]
add('boot','C6A18C','9C7A67',tex=0.10,hi='FBE9DC',lw=(1.0,.7,.6,.0),crease=0.35,deep='8A6A59',dt=0.12,dthr=1.6)
add('bootin','97776A','856659',tex=0.10)
add('sole','7B5C4D','66493D',tex=0.12,lw=(1.0,.6,.6,.5))
add('skin','FAE5D7','F6CDB8',tex=0.018,hi='FFFFFF',lw=(1.0,.62,.6,.35),inner='4A2E27',crease=0.0,thr=0.40,grad=0.02)
add('short','F5EFE7','D9D0C6',tex=0.03,thr=0.36,inner='2B2420',lw=(1.0,.6,.6,.35),crease=0.1,grad=0.02)
add('coat','AAB3C0','8A929D',tex=0.09,hi='F4F8FC',thr=0.50,lw=(1.0,.65,.68,.45),crease=0.25,deep='757D88',dt=0.12)
add('lining','7B8289','6C737A',tex=0.09,thr=0.36,lw=(1.0,.65,.65,.4),crease=0.2)
add('belt','DB9A79','B77C62',tex=0.08,hi='F4C8AE',thr=0.42,lw=(1.0,.75,.7,.5),crease=0.4)
add('pouch','B4785F','95604B',tex=0.10,hi='E4B098',thr=0.45,lw=(1.0,.75,.7,.5),crease=0.4)
add('gold','E6C07A','C6935A',tex=0.05,hi='FFF6CF',thr=0.45,lw=(0.95,.7,.6,.5),crease=0.5,grad=0.25)
add('grip','F3E6D0','D9C6A8',tex=0.05,thr=0.42,lw=(1.0,.6,.5,.35),inner='6B5636')
add('scab','C07E62','9C614A',tex=0.09,hi='F0C4AA',thr=0.45,lw=(1.0,.7,.7,.5),crease=0.4)
add('scabl','CF8F75','A76B55',tex=0.09,hi='F0C4AA',thr=0.45,lw=(1.0,.7,.7,.5),crease=0.4)   # the same leather in the bright light of the turn
add('corset','775E52','634A41',tex=0.13,hi='D9A391',thr=0.42,lw=(1.0,.7,.7,.5),crease=0.3,deep='553E37',dt=0.08)
add('blouse','F5EFE7','D9D0C6',tex=0.03,thr=0.40,lw=(0.9,.55,.55,.4),crease=0.1,inner='2B2320',grad=0.02)
add('flyw','F1F6F9','DCE4EA',tex=0.02,hi='FFFFFF',thr=0.36,lw=(1.0,.6,.6,.0),inner='2B2320',grad=0.04); add('flym','F6F3EC','E2DFD8',tex=0.03,hi='FFFCF0',thr=0.36,lw=(1.0,.6,.6,.0),inner='2B2320',grad=0.04)      # small drops are cool white
add('flypt','F8F0E1','E6DAC6',tex=0.03,hi='FFFCF0',thr=0.36,lw=(1.0,.6,.6,.0),inner='2B2320',grad=0.04)   # paint flying off the turning figure
add('hair','F7E6CE','E7CDAE',tex=0.03,hi='FFFCF0',thr=0.36,lw=(1.0,.6,.6,.0),inner='4F3D2B',grad=0.06)
add('head','FAE5D7','F6CDB8',tex=0.012,hi='FFFFFF',lw=(1.0,.55,.45,.0),inner='3A2722',thr=0.36,grad=0.01,flag=2)
add('metal','C9CDD2','9AA0A8',tex=0.05)
add('eyelet','E0B468','B98B48',tex=0.03,lw=(.5,.5,.4,.3))
add('lace','B08E78','8D6E5B',tex=0.05,lw=(.55,.55,.4,.3))
add('goo_boot','C39C86','936F5C',tex=0.05,hi='FFFFFF',thr=0.62,lw=(1.0,.7,.7,.5),crease=0.2,deep='7D5C4B',dt=0.36)
add('goo_skin','FAE5D7','F3CBB7',tex=0.018,hi='FFFFFF',lw=(1.0,.6,.6,.4),inner='4A2E27',crease=0.1,thr=0.42,grad=0.02)
add('waist','A9A49E','97928C',tex=0.05,lw=(.8,.6,.6,.3))
add('hairm','F5E4CB','E7CDAE',tex=0.03,hi='FFFCF0',thr=0.36,lw=(1.0,.0,.0,.0),inner='4F3D2B',grad=0.06,flag=1)
add('hairs','E7CDAE','DDBF9C',tex=0.03,hi='FFFCF0',thr=0.36,lw=(1.0,.0,.0,.0),inner='4F3D2B',grad=0.04)
add('hairin','E9CFA8','D9BA8E',tex=0.03,lw=(1.0,.5,.5,.0),inner='4F3D2B')
add('spark','FFF3E2','FBE3CC',tex=0.0,thr=0.2,lw=(.55,.5,.5,0),hs=0)
add('goo_coat','A5AEBC','808995',tex=0.05,hi='FFFFFF',thr=0.58,lw=(1.0,.65,.68,.45),crease=0.15,deep='6C7682',dt=0.30)
add('goo_belt','DB9A79','B77458',tex=0.05,hi='FBE3D2',thr=0.60,lw=(1.0,.7,.7,.5),crease=0.2,deep='9A5E48',dt=0.36)
add('goo_pouch','A66B53','87543F',tex=0.05,hi='E9BBA2',thr=0.60,lw=(1.0,.7,.7,.5),crease=0.2,deep='704434',dt=0.36)
add('goo_gold','EBC468','CC9445',tex=0.02,hi='FFFBE6',thr=0.58,lw=(.9,.7,.6,.4),crease=0.2,deep='B27F30',dt=0.34,grad=.5)
add('goo_corset','785D4F','5C443B',tex=0.05,hi='D79E8B',thr=0.56,lw=(1.0,.7,.7,.4),crease=0.1,deep='4A352E',dt=0.30)
add('goo_white','FBF7EE','DDD5CA',tex=0.02,thr=0.50,lw=(1.0,.6,.6,.35),crease=0.1,inner='2B2420',grad=0.02)
add('goo_hair','F8E8D0','E7CDAE',tex=0.02,hi='FFFFF6',thr=0.46,lw=(1.0,.6,.6,.3),inner='4F3D2B',grad=0.06)
for _n in ('boot','skin','coat','belt','pouch','gold','corset','white','hair'):   # small flecks: thinner ink
    _i=M['goo_'+_n]; _j=len(M)+1; M['goo_'+_n+'_s']=_j; _t[:,_j]=_t[:,_i]; _t[3,_j]=(.42,.4,.4,0)
for _n in ('boot','skin','coat','lining','belt','scab','scabl','pouch','gold','grip','blouse','hairm','corset','short','flypt','flyw','flym'):   # contour drawings bring their own ink
    _i=M[_n]; _j=len(M)+1; M[_n+'_t']=_j; _t[:,_j]=_t[:,_i]; _t[3,_j]=(.40,0,0,0); _t[5,_j,1]=0
_t[0,M['coat_t']]=hx('AFB8C4')+[.07]; _t[0,M['scab_t']]=hx('A56E58')+[.08]; _t[1,M['scab_t']]=hx('8A5847')+[.45]
def params(bg, L=(-0.45,0.55,0.75), Hv=(-0.35,0.45,0.82), hthr=0.975, shadows=(), glow=(), ink=None):
    """bg: dict(y=horizon peak px, up=, dn=, wob=, k=strength, seed=)"""
    t=_t.copy()
    t[20,0]=[bg.get('y',1300),bg.get('up',500),bg.get('dn',260),bg.get('wob',140)]
    t[20,1]=[bg.get('k',1.0),bg.get('tail',0.),bg.get('p',0.),bg.get('seed',1.0)]
    t[20,8]=hx(bg.get('top','293A4B'))+[0]; t[20,9]=hx(bg.get('band','43586D'))+[0]; t[20,10]=hx(bg.get('floor','253446'))+[0]
    t[20,16]=list(L)+[0]; t[20,17]=list(Hv)+[hthr]
    if ink is not None: t[8,:,:3]=ink
    for i,(x,y,rx,ry,k,a,*e) in enumerate(shadows): t[21,i]=[x,y,rx,k]; t[22,i]=[a,ry,*(e+[0,0])[:2]]
    for i,(x,y,r,k,c) in enumerate(glow): t[23,i]=[x,y,r,k]; t[24,i]=(list(c)+[0])[:4]
    return t
