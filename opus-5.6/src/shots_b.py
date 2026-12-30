from common import *; from parts_coat import *
# ============================================================ SHOT 3 : shorts and coat cloth, orbit from behind (f76-112)
def s3_cam(f):
    kk=lambda *a:float(key(f,*a))
    yaw=kk((76,180),(80,180),(87,178),(90,143),(93,114),(96,62),(100,60),(104,60),(112,60)); pit=kk((76,-9),(84,-6),(90,-8),(96,-8),(112,-7))
    ppu=kk((76,2250),(80,2230),(84,2330),(87,2400),(90,2600),(93,2850),(96,2870),(100,2780),(112,2770)); sx=kk((76,290),(80,282),(84,272),(87,270),(90,284),(93,302),(96,250),(100,238),(104,228),(112,226)); sy=kk((76,-60),(77,64),(78,143),(79,197),(80,246),(81,284),(82,317),(84,363),(87,415),(90,440),(93,455),(96,492),(100,520),(104,528),(112,526))
    return fit((0,0,.80),yaw,pit,1.6,ppu,sx,sy)
S3P=dict(hL=(.072,.0,.86),kL=(.078,-.030,.50),aL=(.086,.05,.070),hR=(-.072,.0,.86),kR=(-.078,-.050,.50),aR=(-.128,.075,.100))
def shot3(f):
    from timing import hold,nudge; from s3 import body3,bg3; from stage import Stage; from shots_c import INK6,typed_cam; from mats import M
    G=Geo(); cam=typed_cam(f); s=Stage(G,cam); s.ink=INK6; h=hold(f); s.off=nudge(h); body3(s,h); P=params(bg3(f),L=(-.42,.48,.77),ink=INK6); P[0,M['boot_t'],3]=.045
    return G,cam,P,dict(sh_center=(0,0,1.),sh_rad=.6,lw=5.2,shadows=False)
def edge_hl(G,xf,z0,slope,off,ths,w=.044):
    """soft vertical sheen patches on leather"""
    for th0,dw in ths:
        t=np.linspace(th0-dw,th0+dw,6); z=z0+slope*np.sin(t); p=ring(t,z,off+.0040); G.xf,old=xf,G.xf; up=np.array([0,0,w*.40]); G.ovgrid(np.stack([p-up,p+up]),(.955,.735,.60),a=np.tile(np.array([0,.55,.8,.8,.5,0]),(2,1)),bias=.004); G.xf=old
def belts_full(G,X,seed=0,hol1=(-1.0,-.42),hol2=(-1.0,.62)):
    r2=belt(G,BELT2['z0'],BELT2['slope'],X,off=BELT2['off'],holes=()); edge_hl(G,X,BELT2['z0'],BELT2['slope'],BELT2['off'],((1.05,.10),))
    r1=belt(G,BELT1['z0'],BELT1['slope'],X,off=BELT1['off'],holes=hol1); edge_hl(G,X,BELT1['z0'],BELT1['slope'],BELT1['off'],((-1.22,.09),))
    return r1,r2
def at_belt(r,th,out=0.,dz=0.):
    t,p,nn,W=r; i=int(np.argmin(np.abs(t-th))); c,Rf=frame_at(p,nn,W,i)
    if Rf[2,1]<0: Rf=Rf@np.diag([-1,-1,1.])
    return c+Rf[:,2]*out+np.array([0,0,dz]),Rf
def buckle_set(G,X,r1,th=.42):
    c,Rf=at_belt(r1,th,.001); Rf2=Rf.copy(); buckle(G,c,Rf2,X,s=.98)
    # loose tail loops after the buckle
    G.group()
    for k,(dt,w_) in enumerate(((.42,.050),(.53,.052),(.63,.050))):
        t,p,nn,W=r1; i=int(np.argmin(np.abs(t-(th+dt)))); j=i+4; G.xf,old=X,G.xf; G.strap(p[i-1:j+2]+nn[i-1:j+2]*(.0035+.0015*(k%2)),nn[i-1:j+2],w_,.007,M['belt'],line=G.piece()); G.xf=old
def pouch_set(G,X,r2,th=-.94,s=1.2,dz=-.032):
    c,Rf=at_belt(r2,th,.012,dz); Rp=np.stack([nrm(np.cross([0,0,1.],Rf[:,2])),[0,0,1.],nrm(Rf[:,2]*[1,1,0])],1); pouch(G,c,Rp@RZ(-3),X,s=s)
def sword_R(tilt,yaw=0,fwd=0.): return RZ(yaw)@RX(fwd)@RY(tilt)@np.stack([[1,0,0],[0,0,1],[0,-1,0]],1).astype(float)
def s4_cam(f):
    kk=lambda *a:float(key(f,*a))
    ppu=kk((113,7300),(114,7300),(117,7000),(120,7000),(122,6000),(124,4800),(126,3950),(129,3400),(132,3080),(135,2970),(137,2880),(140,2800),(148,2750))
    sx=kk((113,800),(114,770),(117,560),(120,170),(122,120),(124,108),(126,165),(129,200),(132,244),(135,270),(137,300),(140,316),(148,320)); sy=kk((113,600),(114,585),(117,500),(120,410),(124,392),(126,392),(129,402),(132,414),(135,410),(137,400),(148,410))
    return fit((0,-.082,.935),kk((113,-24),(117,-10),(120,2),(126,4),(148,3)),kk((113,10),(120,9),(148,7)),1.35,ppu,sx,sy)
def tipgoo(G,cam,p,T,W,Nn,w=.044,L=.05,seed=0,phase=0.,mat='goo_belt',n=3,jag=.4,line=None):
    rs=np.random.RandomState(seed+int(phase)); ch=[]; hl=[]; gv=[]
    for i in range(n):
        o=(i-(n-1)/2)/n*w*.95; l=L*rs.uniform(1-jag,1.1); r=w/n*.62; a=p+W*o-T*.030+Nn*.0005; b=p+W*(o*1.0+rs.uniform(-.2,.2)*w*.15)+T*l*.6+Nn*.004; c=p+W*(o*1.05+rs.uniform(-.2,.2)*w*.2)+T*l+Nn*.003
        ch.append(np.array([[*a,r*.8],[*b,r*.95],[*c,r*.85]])); hl.append(np.array([lerp(a,b,.7)+W*r*.3+Nn*.02,b+W*r*.35+Nn*.02,c+W*r*.35-T*r*.1+Nn*.02]))
        if i: gv.append(np.array([a-W*r*.95+T*.012+Nn*.02,b-W*r*.95+Nn*.02,c-W*r*.9-T*.012+Nn*.02]))
    goo_sdf(G,cam,ch,.006,mat,.0018,grooves=gv,hls=hl,noise=.0003,phase=phase,gloss=0,hlw=11.,hc=(1,.90,.80),line=line)
def shot4(f):
    from timing import hold,nudge; from s4 import body4,bg4,GLOW; from stage import Stage; from shots_c import INK6,typed_cam
    G=Geo(); cam=typed_cam(); s=Stage(G,cam); s.ink=INK6; h=hold(f); s.off=nudge(h); body4(s,h)
    return G,cam,params(bg4(f),L=(-.42,.48,.77),ink=INK6,glow=GLOW.get(h,())),dict(sh_center=(0,0,1.),sh_rad=.6,lw=6.2 if h<128 else 4.6,shadows=False)

def s5_cam(f):
    kk=lambda *a:float(key(f,*a))
    sx=kk((149,300),(152,272),(156,262),(160,270),(164,274),(168,340),(170,364),(174,400),(184,404)); sy=kk((149,448),(150,492),(151,524),(152,550),(153,571),(154,588),(155,602),(156,611),(157,614),(160,658),(164,716),(168,726),(170,733),(174,742),(184,748))
    return fit((0,-.082,.935),kk((149,8),(160,8),(164,6),(166,-8),(168,-24),(170,-32),(174,-41),(184,-44)),kk((149,8),(156,6),(164,2.5),(174,.5),(184,.5)),1.35,kk((149,3300),(156,3300),(164,3380),(184,3420)),sx,sy)
def outfit_low(G,X,pose,buck=True,pch=True,spread=.36,coat=True,vox=.0026,sw=None,swL=.44,skirt_kw=None):
    """shorts, belts, buckle, pouch, coat skirt - shared by the full body shots"""
    hL,kL,hR,kR=pose; shorts(G,hL,kL,hR,kR,X,vox=vox); r1,r2=belts_full(G,X)
    if buck: buckle_set(G,X,r1)
    if pch: pouch_set(G,X,r2)
    if sw is not None: sword(G,sw[0],sw[1],s=.98,L=swL)
    return r1,r2
def shot5(f):
    from timing import hold,nudge; from s5 import body5,bg5; from stage import Stage; from shots_c import INK6,typed_cam
    G=Geo(); cam=typed_cam(f); s=Stage(G,cam); s.ink=INK6; s.off=nudge(hold(f)); body5(s,hold(f))
    return G,cam,params(bg5(f),L=(-.42,.48,.77),ink=INK6),dict(sh_center=(0,0,1.),sh_rad=.6,lw=4.6,shadows=False)
