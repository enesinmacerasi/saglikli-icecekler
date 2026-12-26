"""ICECEK MOTORU - Saglikli Icecekler Reels konsepti (Enes, 25 Aralik 2026).
Her icecek bir tarif dosyasidir: tarif/<ad>.json. Bkz. REHBER.txt.
  TARIF=tarif/yesil.json REEL_SC=... python3 icecek.py k kare.png 1 5 9     (kontrol kareleri)
  python3 uret.py tarif/yesil.json [sc.json] cikti.mp4                      (tam video)
Sahneler: kanca, bastan (kancasiz tarifte ikisi de 0 sn), <malzemeler>, sivi, cek, sus, ozet, <kapanis...>, kaydet"""
import sys,os,json,pickle,subprocess
BU=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(BU,'..','balon'))
from motor import *
import motor
V_=os.path.join(BU,'varlik')+'/'
def mk_(n): z=np.load(V_+n+'.npz');return {k:z[k].astype(np.float32)/20 for k in z.files}
I3=np.eye(3);FPS=30
TR=json.load(open(os.environ['TARIF']));ML=TR['malzemeler'];nI=len(ML);KP=TR['kapanis'];nK=len(KP);FOTO=TR.get('taban')=='yesil_foto'
SC=json.load(open(os.environ['REEL_SC'])) if os.environ.get('REEL_SC') else TR['sc'];NS=6+nI+nK+1
assert len(SC)==NS,f'{NS} sahne olmali, {len(SC)} geldi'
KUT=os.path.join(BU,'kutuphane')+'/'
s0=[a for a,_ in SC];DUR=SC[-1][1];NF=round(DUR*FPS)
if FOTO: b4=cv2.imread(V_+'b4.jpg');b=cv2.imread(V_+'b.png');M=mk_('M');Ma=mk_('M_a');Mc=mk_('M_c')
K=1080/792;Y0=1920-1024*K
def alfa(m,q=4,sert=.55,ofs=-.35):
  u=cv2.resize(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0),None,fx=q,fy=q,interpolation=cv2.INTER_CUBIC);return (np.clip((u+ofs*2)*sert+.5,0,1)*255).astype(np.uint8)
class K_: pass
def kes(im4,m,ox=0,oy=0,temiz=True,grade=None):
  a=alfa(m)
  if temiz:
    k,l,st,_=cv2.connectedComponentsWithStats((a>127).astype(np.uint8));i=1+np.argmax(st[1:,4]);a[cv2.dilate((l==i).astype(np.uint8),np.ones((9,9)))==0]=0
  ys,xs=np.where(a>8);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;c=im4[y0:y1,x0:x1].copy();a=a[y0:y1,x0:x1]
  if grade is not None: c=grade(c)
  c=cv2.copyMakeBorder(c,6,6,6,6,cv2.BORDER_REPLICATE);a=cv2.copyMakeBorder(a,6,6,6,6,cv2.BORDER_CONSTANT);o=K_();r=np.dstack([c,a]);o.f=T(r);o.r=r
  o.w=(x1-x0+12)/4*K;o.h=(y1-y0+12)/4*K;o.x=((x0+x1)/8+ox)*K;o.y=((y0+y1)/8+oy)*K+Y0
  sm=cv2.resize(r,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);p=60;q=cv2.copyMakeBorder(sm,p,p,p,p,cv2.BORDER_CONSTANT);qa=q[...,3:].astype(np.float32)/255;pr=q[...,:3]*qa
  o.bl=[]
  for s in(5,14):
    A=cv2.GaussianBlur(qa,(0,0),s);C=cv2.GaussianBlur(pr,(0,0),s)/np.maximum(A[...,None],1e-3);t=T(np.dstack([C.clip(0,255).astype(np.uint8),(A*255).astype(np.uint8)]));t.kw=q.shape[1]/sm.shape[1];t.kh=q.shape[0]/sm.shape[0];o.bl.append(t)
  t=T(shadow(sm));t.kw=(sm.shape[1]+120)/sm.shape[1];t.kh=(sm.shape[0]+120)/sm.shape[0];o.s=t;return o
def gr(sat,mul,gam=1.):
  def f(c):
    h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV).astype(np.float32);kab=(h[...,0]<21)|(h[...,0]>170);h[...,1]*=np.where(kab,sat*.62,sat);h[...,2]*=np.where(kab,.62,1.);c=cv2.cvtColor(h.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)/255;return ((c**gam*np.float32(mul)).clip(0,1)*255).astype(np.uint8)
  return f
def paket(r,gen):
  """RGBA kesim -> sahne nesnesi, gen: ekrandaki genislik (px)"""
  ys,xs=np.where(r[...,3]>8);r=r[ys.min():ys.max()+1,xs.min():xs.max()+1];mx=max(r.shape[:2])
  if mx>1100: r=cv2.resize(r,None,fx=1100/mx,fy=1100/mx,interpolation=cv2.INTER_AREA)
  r=cv2.copyMakeBorder(r,6,6,6,6,cv2.BORDER_CONSTANT);o=K_();o.r=r;o.f=T(r);o.w=float(gen);o.h=gen*r.shape[0]/r.shape[1];o.x=o.y=0
  q0=max(1.,r.shape[1]/max(60,gen*.75));sm=cv2.resize(r,None,fx=1/q0,fy=1/q0,interpolation=cv2.INTER_AREA);p=60;q=cv2.copyMakeBorder(sm,p,p,p,p,cv2.BORDER_CONSTANT);qa=q[...,3:].astype(np.float32)/255;pr=q[...,:3]*qa;o.bl=[]
  for s in(5,14):
    A=cv2.GaussianBlur(qa,(0,0),s);C=cv2.GaussianBlur(pr,(0,0),s)/np.maximum(A[...,None],1e-3);t=T(np.dstack([C.clip(0,255).astype(np.uint8),(A*255).astype(np.uint8)]));t.kw=q.shape[1]/sm.shape[1];t.kh=q.shape[0]/sm.shape[0];o.bl.append(t)
  t=T(shadow(sm));t.kw=(sm.shape[1]+120)/sm.shape[1];t.kh=(sm.shape[0]+120)/sm.shape[0];o.s=t;return o
def png(ad): 
  r=cv2.imread(KUT+ad+'.png',-1);assert r is not None and r.shape[2]==4,'kesim yok: kutuphane/'+ad+'.png'
  h=cv2.cvtColor(r[...,:3],cv2.COLOR_BGR2HSV).astype(np.float32);h[...,1]*=TR.get('doygunluk',1.18);h[...,2]*=1.05;return np.dstack([cv2.cvtColor(h.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR),r[...,3]])
def bgr(c): return tuple(int(v) for v in c[::-1])
if FOTO:
  _y,_x=slice(4*902,4*926),slice(4*332,4*376);_p=b4[_y,_x];_m=(_p.max(2)<62).astype(np.uint8);_m=cv2.dilate(_m,np.ones((9,9)));b4y=b4.copy();b4y[_y,_x]=cv2.inpaint(_p,_m,7,cv2.INPAINT_TELEA)
  O={n:kes(b4y,M[n]) for n in('elma','kiwisol','kiwitam','kiwi','lime','salata','dilim1','dilim2','dilim3','yap1','yap2','yap4','yap5')}
  g_=np.maximum.reduce([M['bardak'],M['nane'],M['pipet']]);O['bardak']=kes(b4,g_,temiz=False)
  O['ELMA']=kes(cv2.imread(V_+'a_elma4.png'),Ma['elma2'][404:648,742:980],grade=gr(1.0,(.80,.93,.82),1.12));O['KIWI']=kes(cv2.imread(V_+'c_kiwi4.png'),Mc['kiwi3'][392:536,596:763],grade=gr(.92,(.82,.90,.80),1.12))
  UC=['lime','elma','yap5','kiwitam','salata','kiwisol','kiwi','dilim3','dilim2','dilim1','yap4','yap1','yap2']
  Z={'lime':-60,'elma':-80,'yap5':-20,'kiwitam':20,'salata':60,'kiwisol':120,'kiwi':130,'dilim3':140,'dilim2':150,'dilim1':160,'yap4':190,'yap1':200,'yap2':170}
  # zemin
  _gm=(np.maximum.reduce([M['bardak'],M['nane'],M['pipet']])>-2).astype(np.uint8);_gm=cv2.dilate(_gm,np.ones((41,41)));_gm[610:]=0
  _y,_x=np.mgrid[0:1024,0:792].astype(np.float32);_ok=(_gm==0)&(_y<560);
  for n in M: _ok&=~(cv2.dilate((M[n]>-2).astype(np.uint8),np.ones((9,9)))>0)
  _X=np.stack([np.ones_like(_x),_x/792,_y/1024,(_x/792)**2,(_y/1024)**2,_x*_y/792/1024],-1);DUV=np.stack([(_X@np.linalg.lstsq(_X[_ok],b[_ok][:,c].astype(np.float32),rcond=None)[0]) for c in range(3)],-1).clip(0,255)
  _w=cv2.GaussianBlur(_gm.astype(np.float32),(0,0),4)[...,None];_w=np.maximum(_w,(_gm>0)[...,None]*1.);_tex=cv2.GaussianBlur(np.random.default_rng(5).normal(0,1,(1024,792)).astype(np.float32),(0,0),9)[...,None]*22
  _u=lambda im,q:cv2.resize(im,(792*q,1024*q),interpolation=cv2.INTER_CUBIC)
  DUVn=(DUV+_tex).clip(0,255);_w4=_u(_w,4)[...,None];b4d=(b4*(1-_w4)+_u(DUVn,4)*_w4).clip(0,255).astype(np.uint8);b_d=(b*(1-_w)+DUVn*_w).astype(np.uint8)
  hol=np.zeros(b.shape[:2],np.uint8)
  for n in UC: hol|=(M[n]>-1.5).astype(np.uint8)
  hol=cv2.dilate(hol,np.ones((7,7)));bi=cv2.inpaint(b_d,hol,5,cv2.INPAINT_TELEA);bi=np.where(hol[...,None]>0,cv2.GaussianBlur(bi,(0,0),5),b_d)
  base=cv2.resize(b4d,(1080*2,round(1024*K*2)),interpolation=cv2.INTER_AREA);hh=cv2.resize(hol*255,(base.shape[1],base.shape[0]))[...,None]/255.;base=(base*(1-hh)+cv2.resize(bi,(base.shape[1],base.shape[0]),interpolation=cv2.INTER_CUBIC)*hh).astype(np.uint8)
  duv=cv2.GaussianBlur(b_d[:110],(0,0),9);ust_=cv2.resize(duv[::-1],(1080,int(Y0)+2),interpolation=cv2.INTER_CUBIC);ust_=cv2.GaussianBlur(ust_,(0,0),30)
  tam=np.zeros((1920,1080,3),np.uint8);tb=cv2.resize(base,(1080,round(1024*K)),interpolation=cv2.INTER_AREA);n0=1920-tb.shape[0];tam[:n0+1]=ust_[:n0+1];tam[n0:]=tb
  w=np.linspace(0,1,70)[:,None,None];tam[n0:n0+70]=(cv2.resize(ust_[-1:],(1080,70))*(1-w)+tam[n0:n0+70]*w).astype(np.uint8)
  pad=300;TB=cv2.copyMakeBorder(tam,pad,pad,pad,pad,cv2.BORDER_REFLECT)
else:
  O={};UC=[];Z={};b=None
  dv=np.float32(bgr(TR.get('duvar',[128,140,144])));_y,_x=np.mgrid[0:1920,0:1080].astype(np.float32)
  _l=.34+.86*np.exp(-(((_x-380)/760)**2+((_y-760)/980)**2));_n=cv2.resize(cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(480,270)).astype(np.float32),(0,0),12),(1080,1920),interpolation=cv2.INTER_CUBIC)
  tam=dv*(_l*(1+.9*_n))[...,None]
  _h=1500+14*np.sin(_x/300);_m=1/(1+np.exp(-(_y-_h)/26));_g=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(1920,1080)).astype(np.float32),(0,0),sigmaX=70,sigmaY=2.2);_g/=_g.std()
  ms=np.float32(bgr(TR.get('masa_renk',[96,74,56])))*((.95-.5*np.clip((_y-1500)/420,0,1))*(1+.10*_g))[...,None];tam=tam*(1-_m[...,None])+ms*_m[...,None]
  _gk=np.zeros((1920,1080),np.float32)
  def _golge(x,y,w,h,k):
    global _gk
    g=np.exp(-(((_x-x)/w)**2+((_y-y)/h)**2));_gk=1-(1-_gk)*(1-k*g)
  _golge(547,1692,230,34,.75)
  for i_,m_ in enumerate(TR['masa']):
    ad='m%d'%i_;o=paket(png(m_['kes']),m_['gen']);o.x,o.y=m_['x'],m_['y'];o.rz=m_.get('rz',0);O[ad]=o;UC.append(ad);Z[ad]=m_.get('z',0);_golge(o.x,o.y+o.h*.42,o.w*.50,max(20,o.h*.13),.70)
  tam=(tam*(1-_gk[...,None])).clip(0,255).astype(np.uint8)
  DUVn=None
pad=300;TB=cv2.copyMakeBorder(tam,pad,pad,pad,pad,cv2.BORDER_REFLECT)
def tex3(im): return T(np.dstack([im,np.full(im.shape[:2],255,np.uint8)]))
BASE=tex3(TB);BB=tex3(cv2.GaussianBlur(cv2.resize(TB,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),4))
# studyo zemini: duvarin rengi
yy,xx=np.mgrid[0:480,0:270].astype(np.float32);dc=np.float32(b[60:200,30:200].reshape(-1,3).mean(0)) if FOTO else dv;L_=1.12*np.exp(-(((xx-100)/210)**2+((yy-170)/300)**2))+.30
st=(dc*L_[...,None]).clip(0,255);ns=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(480,270)).astype(np.float32),(0,0),14);st=(st*(1+ns[...,None]*1.1)).clip(0,255);STD=cv2.resize(st,(OW,OH),interpolation=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8)
GR=np.random.default_rng(3).normal(0,3.2,(OH+64,OW+64)).astype(np.float32);GP=cv2.merge([GR.clip(0,20).astype(np.uint8)]*3);GN=cv2.merge([(-GR).clip(0,20).astype(np.uint8)]*3)
v_=np.clip(1.06-.42*np.hypot((np.linspace(-1,1,OW)[None]),np.linspace(-1,1,OH)[:,None])**2.4,0,1);VG=cv2.merge([(v_*255).astype(np.uint8)]*3)
def yz(t,gen=None,boy=None,renk=(250,250,246)):
  y=yazi(t,230,renk);s=gen/y.W if gen else boy/y.H;y.W*=s;y.H*=s;return y
C0=np.array([540.,960.])
def kat(o,z,dx=0,dy=0,dz=0,rx=0,ry=0,rz=0,s=1):
  """fotograftaki yerinde, z derinliginde (temel kamerada birebir oturur)"""
  k=(F-z)/F;return (C0[0]+(o.x-C0[0])*k+dx,C0[1]+(o.y-C0[1])*k+dy,z+dz,rx,ry,rz,s*k)
def ciz(fr,cam,o,p,al=1.,bl=0,sh=1.,golge=0):
  x,y,z,rx,ry,rz,s=p;rot=R(rx,ry,rz)
  if golge: t=o.s;draw(fr,cam,t,quad(o.w*s*t.kw,o.h*s*t.kh,R(0,0,rz),(x+46*s,y+70*s,z-20)),golge*al)
  if bl==0: draw(fr,cam,o.f,quad(o.w*s,o.h*s,rot,(x,y,z)),al,sh)
  else: t=o.bl[bl-1];draw(fr,cam,t,quad(o.w*s*t.kw,o.h*s*t.kh,rot,(x,y,z)),al,sh)
HC=Cam(540,960,0,1)
def yaz(fr,y,x,yy_,t,a,b_,yon=0,cam=None):
  if not a<t<b_+.2: return
  k=out((t-a)/.38);g=inn((t-b_)/.2);draw(fr,cam or HC,y,quad(y.W*(1+.10*(1-k)),y.H*(1+.10*(1-k)),I3,(x+yon*700*(1-k),yy_+(0 if yon else 110*(1-k))-60*g,0)),cl((t-a)/.14)*(1-g))
rg=np.random.default_rng(8);BUR={n:(rg.uniform(-1,1),rg.uniform(-1,1),rg.uniform(-1,1)) for n in UC}
def foto(fr,cam,t,pat=0,net=None,k=0,metin=None,bardak=None,kb=None):
  """tum fotograf; pat: 0..1 dagilma; net: netlenen katmanlar, k: bulanma"""
  c=np.array([[-pad,-pad,-260],[1080+pad,-pad,-260],[1080+pad,1920+pad,-260],[-pad,1920+pad,-260]],float);q=(F+260)/F;c[:,:2]=C0+(c[:,:2]-C0)*q;draw(fr,cam,BASE,c)
  if k>0: draw(fr,cam,BB,c,k)
  if metin: metin()
  sal=.006*sin(t*1.7)
  if bardak: bardak(fr,cam)
  elif not FOTO: bardak_ciz(t,cl(k) if kb is None else kb)(fr,cam)
  else:
    p=kat(O['bardak'],0);kk=k if kb is None else kb
    if kk<1: ciz(fr,cam,O['bardak'],p)
    if kk>0: ciz(fr,cam,O['bardak'],p,kk,1)
    bugu(fr,cam,t,1-kk)
  for n in UC:
    o=O[n];a,b_,c_=BUR[n];v=np.array([o.x-560,(o.y-1650)*1.0-260]);v=v/np.hypot(*v);u=pat*(1+.35*a);p=kat(o,Z[n],v[0]*900*u,v[1]*1000*u-250*u,1150*u*(.6+.4*abs(c_)),a*2.2*u,b_*2.6*u,c_*2.0*u+(sal if n.startswith('yap') else 0)+getattr(o,'rz',0))
    f=net is None or n in net
    if k<1 or f: ciz(fr,cam,o,p,1,0,1-.0*k)
    if k>0 and not f: ciz(fr,cam,o,p,k,1)

# kivi yuzu (dilim)
def yap(rgba,sx):
  o=K_();ys,xs=np.where(rgba[...,3]>8);r=rgba[max(0,ys.min()-5):ys.max()+6,max(0,xs.min()-5):xs.max()+6];o.r=r;o.f=T(r);o.w=r.shape[1]*sx;o.h=r.shape[0]*sx;o.x=o.y=0
  sm=cv2.copyMakeBorder(cv2.resize(r,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),60,60,60,60,cv2.BORDER_CONSTANT);a=cv2.GaussianBlur(sm[...,3],(0,0),16);t=T(np.dstack([np.zeros(a.shape+(3,),np.uint8),a]));t.kw=sm.shape[1]/(sm.shape[1]-120);t.kh=sm.shape[0]/(sm.shape[0]-120);o.s=t;return o
def kenar(o,c): r=o.r.copy();r[...,:3]=c;o.e=T(r);return o
def yarimla(o,yan):
  r=o.r.copy();h,w=r.shape[:2];x=np.arange(w)[None]-(w*.52+(np.arange(h)[:,None]-h/2)*.10);r[...,3]=(r[...,3]*(cl_(x if yan>0 else -x))).astype(np.uint8);q=yap(r,o.w/w);xs=np.where(r[...,3].max(0)>8)[0];q.ox=((xs.min()+xs.max())/2-w/2)*o.w/w;return q
def cl_(v): return np.clip(v/2+.5,0,1)
def dilimle(fr,cam,o,p,kal,al=1,golge=0):
  x,y,z,rx,ry,rz,s=p;rot=R(rx,ry,rz);n=max(2,int(kal/3))
  if golge: draw(fr,cam,o.s,quad(o.w*s*o.s.kw,o.h*s*o.s.kh,R(0,0,rz),(x+40,y+64,z-60)),golge*al)
  sg=1 if rot[2,2]>0 else -1
  for i in range(n,0,-1): draw(fr,cam,o.e,quad(o.w*s,o.h*s,rot,(x,y,z),-sg*kal*i/n),al,.75+.25*(1-i/n))
  draw(fr,cam,o.f,quad(o.w*s,o.h*s,rot,(x,y,z)),al,.82+.18*abs(rot[2,2]))
if FOTO:
  O['nane']=kes(b4,M['nane'],temiz=False);O['pipet']=kes(b4,M['pipet'],temiz=False)
  _yk=cv2.imread(V_+'c_yarim4.png');_my=mk_('M_y')['yarim'][350:480,728:930];_by,_bx=np.mgrid[350:480,728:930];_my=np.where(((_bx-755)/53.)**2+((_by-435)/49.)**2<1,-9,_my).astype(np.float32);O['YARIM']=kes(_yk,_my,grade=gr(.92,(.84,.93,.84),1.10))
  _r=O['KIWI'].r;_h=cv2.cvtColor(_r[...,:3],cv2.COLOR_BGR2HSV);_g=((_h[...,0]>24)&(_h[...,0]<50)&(_h[...,1]>70)&(_h[...,2]>70)&(_r[...,3]>200)).astype(np.uint8);_g=cv2.morphologyEx(_g,cv2.MORPH_OPEN,np.ones((9,9)));_k,_l,_s,_=cv2.connectedComponentsWithStats(_g);_c,_=cv2.findContours((_l==1+np.argmax(_s[1:,4])).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);_e=cv2.fitEllipse(cv2.convexHull(max(_c,key=len)));_m=np.zeros(_g.shape,np.uint8);cv2.ellipse(_m,(_e[0],(_e[1][0]*.97,_e[1][1]*.97),_e[2]),255,-1,cv2.LINE_AA)
  _d=_r.copy();_d[...,3]=np.minimum(_d[...,3],_m);O['DILIM']=yap(_d,K/4)
  SUS=[('pipet',.5,1.4),('nane',-.35,1.4)]
else:
  SUS=[]
  def pipet():
    h,w=1500,92;x=np.linspace(-1,1,w)[None];y=np.arange(h)[:,None];sh=.62+.38*np.sqrt(np.clip(1-(x+.25)**2,0,1));c1,c2=np.float32(bgr(TR.get('pipet',[222,206,178]))),np.float32((238,242,244));sr=(np.sin((y+x*34)/38.)>0)[...,None];im=np.where(sr,c1,c2)*sh[...,None];a=np.full((h,w),255,np.uint8);yy_=np.arange(h)[:,None];a[(yy_<16*np.sqrt(np.clip(1-x**2,0,1))*-1+16).repeat(1,1)]=0;r_=np.dstack([im.clip(0,255).astype(np.uint8),a]);M_=cv2.getRotationMatrix2D((400,900),-17,1);M_[:,2]+=0
    big=np.zeros((1900,1100,4),np.uint8);big[180:180+h,460:460+w]=r_;M_=cv2.getRotationMatrix2D((506,930),-17,1);return cv2.warpAffine(big,M_,(1100,1900),flags=cv2.INTER_AREA)
  _p=paket(pipet(),168);_yb=(398*K+Y0);_p.x=640;_p.y=_yb-_p.h/2+6;O['pipet']=_p;SUS.append(('pipet',.5,1.4))
  for i_,m_ in enumerate(TR.get('sus',[])): o=paket(png(m_['kes']),m_['gen']);o.x,o.y=m_['x'],m_['y'];o.rz=m_.get('rz',0);O['s%d'%i_]=o;SUS.append(('s%d'%i_,-.35 if i_%2==0 else .3,1.4))
for m_ in ML:                                                       # malzeme kesimleri: butun, dilim, yarim
  m_['o']={}
  for k_ in('butun','dilim','yarim','parca'):
    v=m_.get(k_)
    if not v: continue
    ad_=v if FOTO and v in O else 'k_'+v
    if ad_ not in O: O[ad_]=paket(png(v),600.)
    m_['o'][k_]=O[ad_]
  for v in m_.get('cesit',[])+[q[0] for q in m_['dusen']]:
    if v not in O and 'k_'+v not in O and v[:3] not in('e1_','e2_'): O['k_'+v]=paket(png(v),600.)
  if m_['olay']=='bol': e1,e2=yarimla(m_['o']['butun'],-1),yarimla(m_['o']['butun'],1);m_['o']['e1'],m_['o']['e2']=e1,e2;O['e1_'+m_['butun']],O['e2_'+m_['butun']]=e1,e2
  if m_['olay']=='dilim': kenar(m_['o']['dilim'],bgr(m_.get('kabuk',[62,70,28])))
# --- su damlasi
def damla(q=96):
  y,x=np.mgrid[0:q,0:q].astype(np.float32);u=(x-q/2+.5)/(q*.46);v=(y-q/2+.5)/(q*.46);r=np.hypot(u,v);a=np.clip((1-r)*q*.23,0,1);z=np.sqrt(np.clip(1-r*r,0,1));koyu=np.clip((r-.55)/.45,0,1)**1.6*np.clip(.75-.55*v,0,1);par=np.clip(1-((u+.34)**2+(v+.40)**2)*26,0,1)**.6;alt=np.clip(v*.9+.1-abs(u)*.3,0,1)*np.clip((r-.35)/.5,0,1)*.75
  A=np.clip(.10+.62*koyu+par+alt*.7,0,1)*a;c=np.clip(par*255+alt*225,0,255)[...,None]*np.ones(3);c=np.where((par+alt)[...,None]>.05,c/np.maximum(.01,np.clip(koyu*.62+.1+par+alt*.7,0,1))[...,None],np.float32([44,60,48]));return np.dstack([c.clip(0,255).astype(np.uint8),(A*255).astype(np.uint8)])
DM=T(damla())
def dm(fr,cam,x,y,z,d,al=1,uz=1,ac=0): draw(fr,cam,DM,quad(d,d*uz,R(0,0,ac),(x,y,z)),al)
io_=lambda v:v*v*(3-2*v)
# --- bardak tuvali: x 130..680, y 10..880 (fotograf pikseli), QG kat
GX,GY,GW,GH_,QG=130,-230,550,1110,2.2;CW,CH=int(GW*QG),int(GH_*QG)
SOL=[(326,225),(528,241),(565,250),(687,266),(855,289)];SAG=[(326,577),(524,566),(565,555),(674,550),(819,541),(855,525)]
sol=lambda y,d=0:np.interp(y,*zip(*SOL))+d
sag=lambda y,d=0:np.interp(y,*zip(*SAG))-d
_ys=np.linspace(334,855,120)
def polim(d,alt=0):
  p=[(sol(y,d),y) for y in _ys if y<855-alt]+[(sag(y,d),y) for y in _ys[::-1] if y<855-alt];m=np.zeros((CH,CW),np.uint8);cv2.fillPoly(m,[((np.array(p)-[GX,GY])*QG*16).astype(np.int32)],255,cv2.LINE_AA,4);return m
DIS=polim(0);cv2.ellipse(DIS,(int((401-GX)*QG),int((334-GY)*QG)),(int(176*QG),int(9*QG)),0,0,360,255,-1,cv2.LINE_AA);IC=polim(7,10);_kr=lambda im4:cv2.warpAffine(im4,np.float32([[QG/4,0,-GX*QG],[0,QG/4,-GY*QG]]),(CW,CH),flags=cv2.INTER_AREA)
ORJ=_kr(b4) if FOTO else None;yy_c=(np.arange(CH)/QG+GY)[:,None]
if FOTO: _yd=_u(DUVn,1);ARK=cv2.warpAffine(_yd.astype(np.uint8),np.float32([[QG,0,-GX*QG],[0,QG,-GY*QG]]),(CW,CH),flags=cv2.INTER_CUBIC).astype(np.float32)
else: ARK=cv2.warpAffine(cv2.GaussianBlur(tam,(0,0),16),np.float32([[QG/K,0,-GX*QG],[0,QG/K,(-Y0/K-GY)*QG]]),(CW,CH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
_t=io_(np.clip((yy_c-590)/130,0,1))[...,None];
if FOTO: ARK=ARK*(1-_t)+np.float32([104,112,112])*(1.02-.55*np.clip((yy_c-650)/200,0,1))[...,None]*_t
_di=cv2.distanceTransform((DIS>127).astype(np.uint8),cv2.DIST_L2,5)/QG;SHD=1-(.50*np.clip((yy_c-345)/60,.25,1))*np.exp(-_di/4.5)-.16*np.exp(-_di/26);SHD*=1-.22*np.clip((yy_c-835)/18,0,1)
if FOTO:
  _o=ORJ.astype(np.float32);_mx=_o.max(2);_sat=(_mx-_o.min(2))/np.maximum(_mx,1);_v=cv2.GaussianBlur(_mx,(0,0),1.2);_hp=np.clip(_v-cv2.GaussianBlur(_mx,(0,0),16),0,255);_ed=np.exp(-_di/9)+.0
  YAN=np.clip((.42-_sat)/.22,0,1)*np.clip((_mx-55)/60,0,1)*np.clip((yy_c-408)/22,0,1);YAN=cv2.GaussianBlur(YAN,(0,0),1.6)*(DIS/255.)
  PRL=(YAN*.70*_mx+_hp*np.clip(_ed,0,1)*1.6*np.clip((yy_c-412)/25,0,1))*(DIS/255.);
else: PRL=np.zeros((CH,CW),np.float32)
# yuz cizgileri (facet) ve agiz halkasi
fz=np.zeros((CH,CW),np.float32)
def egri(p,k,g): cv2.polylines(fz,[((np.array(p,float)-[GX,GY])*QG*16).astype(np.int32)],False,g,max(1,int(k*QG)),cv2.LINE_AA,4)
for x0,x1 in((243,322),(322,418),(418,505),(505,564)): egri([(x0+(x1-x0)*q,556-24*sin(pi*q)**.6) for q in np.linspace(0,1,30)],1.8,20)
for x0,x1 in((322,330),(418,417),(505,494)): egri([(x0,560),(x1,846)],2.4,9)
egri([(sol(y,10),y) for y in range(350,840,8)],3.2,54);egri([(sag(y,16),y) for y in range(350,820,8)],7,34)
if not FOTO:
  egri([(sag(y,30),y) for y in range(420,520,6)],15,58);egri([(sag(y,26),y) for y in range(585,800,6)],11,40);egri([(sol(y,24),y) for y in range(430,520,6)],8,40);egri([(sol(y,20),y) for y in range(590,780,6)],5,34);fz=cv2.GaussianBlur(fz,(0,0),3)
fz=cv2.GaussianBlur(fz,(0,0),2.6);hr=np.zeros((CH,CW),np.float32);fz,_tmp=fz,hr
for ry_,k,g,oy in((9,2.2,150,333),(9,1.2,235,331.5),(5.5,1.0,120,338)): 
  fz2=np.zeros((CH,CW),np.float32);cv2.ellipse(fz2,(int((401-GX)*QG),int((oy-GY)*QG)),(int(175.5*QG),int(ry_*QG)),0,0,360,g,max(1,int(k*QG)),cv2.LINE_AA);hr=np.maximum(hr,cv2.GaussianBlur(fz2,(0,0),1.2))
hr*=.55+.45*np.abs(np.linspace(-1,1,CW))[None]**.7;PRL=np.clip(PRL+fz+hr*.85,0,235);PR3=cv2.merge([(PRL*q).clip(0,255).astype(np.uint8) for q in(1.0,.99,.95)])
BOS=(ARK*SHD[...,None]*.94).clip(0,255).astype(np.uint8);TUV=np.zeros((CH,CW,3),np.uint8);TUV[:]=BOS
ALD=np.maximum(DIS,(hr*1.6).clip(0,255).astype(np.uint8))
if FOTO:
  SMO=ORJ.copy()                                                      # gercek smoothie dokusu, sol alti tamamla
  _oc=np.zeros((1024,792),np.uint8)
  for n in('kiwitam','kiwi','kiwisol','yap1','yap2','yap5','dilim1','elma','salata','lime','nane','pipet'): _oc|=(M[n]>-3).astype(np.uint8)
  _oc=_kr(cv2.resize(cv2.dilate(_oc,np.ones((9,9)))*255,(3168,4096)));_sm=cv2.inpaint(cv2.resize(SMO,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(cv2.resize(_oc,None,fx=.25,fy=.25)>20).astype(np.uint8),5,cv2.INPAINT_TELEA);_a=cv2.GaussianBlur(_oc,(0,0),3)[...,None]/255.;SMO=(SMO*(1-_a)+cv2.resize(cv2.GaussianBlur(_sm,(0,0),2),(CW,CH),interpolation=cv2.INTER_CUBIC)*_a).astype(np.uint8)
  _ust=_kr(b4)[int((392-GY)*QG):int((410-GY)*QG)];SMO[:int((398-GY)*QG)]=cv2.resize(cv2.blur(SMO[int((398-GY)*QG):int((402-GY)*QG)],(61,1)),(CW,int((398-GY)*QG)))
else:                                                               # icecek dokusu: renk + puf + tanecik + kopuk
  _q=np.random.default_rng(21);_c=np.float32(bgr(TR['renk']));_xs=(np.arange(CW)/QG+GX)[None];_ya=np.clip(yy_c,335,854);_ms=(np.interp(_ya[:,0],*zip(*SOL))+np.interp(_ya[:,0],*zip(*SAG)))[:,None]/2;_yr=(np.interp(_ya[:,0],*zip(*SAG))-np.interp(_ya[:,0],*zip(*SOL)))[:,None]/2;_u1=(_xs-_ms)/_yr
  _is=.60+.46*np.exp(-((_u1+.28)/.52)**2)+.10*np.exp(-((_u1-.72)/.12)**2)-.16*np.clip((yy_c-560)/290,0,1)
  _is=_is*np.where(yy_c>556-24*np.abs(np.sin((_xs-243)/84*pi)),.95,1.)
  _no=sum(k*cv2.resize(_q.normal(0,1,(int(CH/z)+2,int(CW/z)+2)).astype(np.float32),(CW,CH),interpolation=cv2.INTER_CUBIC) for z,k in((60,.018),(14,.020),(4,.030),(2,.030)))
  _im=_c*(_is+_no)[...,None]
  def _tan(n,lo,hi,kat_,al):
    m=np.zeros((CH,CW),np.uint8)
    for _ in range(n): cv2.circle(m,(int(_q.uniform(0,CW)*8),int(_q.uniform((392-GY)*QG,CH)*8)),int(_q.uniform(lo,hi)*8),255,-1,cv2.LINE_AA,3)
    return cv2.GaussianBlur(m,(0,0),.7)[...,None]/255.*al,kat_
  for m,kt in(_tan(900,.8,2.2,1.35,.7),_tan(700,.8,2.4,.55,.7),_tan(260,1.6,3.6,1.22,.55)): _im=_im*(1-m)+_im*kt*m
  if TR.get('cekirdek'): m,_=_tan(int(TR['cekirdek'].get('adet',240)),1.2,2.8,1,.9);_im=_im*(1-m)+np.float32(bgr(TR['cekirdek']['renk']))*m
  _kp=np.exp(-((yy_c-398)/9.)**2)*.34;_im=_im*(1+_kp[...,None])+18*_kp[...,None]
  m,_=_tan(1,1,1,1,1);m=np.zeros((CH,CW),np.uint8)
  for _ in range(420): cv2.circle(m,(int(_q.uniform(0,CW)*8),int((_q.normal(400,6)-GY)*QG*8)),int(_q.uniform(1.5,6)*8),int(_q.uniform(90,220)),1,cv2.LINE_AA,3)
  _im=_im+m[...,None]*.22
  SMO=_im.clip(0,255).astype(np.uint8)
SMR=np.empty_like(SMO)
for _i in range(CH):
  _q=min(max(_i/QG+GY,398),850);_a0=(sol(_q,14)-GX)*QG;_a1=(sag(_q,40)-GX)*QG;_tx=np.abs((np.arange(CW)/CW*2)%2-1);SMR[_i]=SMO[_i,(_a0+_tx*(_a1-_a0)).astype(int)]
gurultu=np.random.default_rng(9)
def karis(a,b_,m): m3=cv2.merge([m]*3);return cv2.add(cv2.multiply(a,255-m3,scale=1/255),cv2.multiply(b_,m3,scale=1/255))
def seviye(y,t,dal,kop=0):
  xs=np.arange(CW)/QG+GX;yl=y+dal*(np.sin(xs*.045+t*9)+.6*np.sin(xs*.09-t*13)+.35*np.sin(xs*.21+t*17));m=np.clip((yy_c-yl[None])*QG/2+.5,0,1);return (m*255).astype(np.uint8),yl
# --- parcalar ve fizik
s0i=lambda i:s0[2+i]
PC=[];_rp=np.random.default_rng(12)
def ekle(t0,L):
  for i,(n,r,s) in enumerate(L): PC.append(dict(n=n,r=r,s=s,t=t0+i*.085,x=401+_rp.uniform(-70,70),rz=_rp.uniform(-3,3),w=_rp.uniform(-5,5),rx=_rp.uniform(-.7,.7),ry=_rp.uniform(-.7,.7)))
KES=[SC[2+i][0]+min(1.24,.5*(SC[2+i][1]-SC[2+i][0])) for i in range(nI)]
_ad=lambda n:'k_'+n if 'k_'+n in O else n
for i_,m_ in enumerate(ML): ekle(KES[i_]-.46,[(_ad(n),r_,g_/O[_ad(n)].w) for n,r_,g_ in m_['dusen']])
tSU=s0[2+nI];tCK=s0[3+nI];tSS=s0[4+nI];tOZ=s0[5+nI]
def fizik():
  n=len(PC);P=np.array([[p['x'],-230-30*(i%2)] for i,p in enumerate(PC)],float);Q=P.copy();Rr=np.array([p['r'] for p in PC])*.86;T0=np.array([p['t'] for p in PC]);A=np.array([p['rz'] for p in PC]);W=np.array([p['w'] for p in PC]);out_=np.zeros((NF+1,n,3));dt=1/FPS/6
  for f in range(NF+1):
    for s in range(6):
      t=(f+s/6)/FPS;ak=t>=T0;sy=855-(855-430)*io((t-tSU-.35)/1.25);V=(P-Q);V*=.9985;V=np.clip(V,-9,9);dal_=(P[:,1]>sy)&(t>tSU);V[dal_]*=.985;N_=P+V;N_[:,1]+=np.where(dal_,-120*dt*dt*np.sin(t*2+np.arange(n)),2300*dt*dt);Q=np.where(ak[:,None],P,Q);P=np.where(ak[:,None],N_,P)
      if t>tCK: P[:,0]+=np.where(ak,.0,0)
      for _ in range(3):
        d=P[:,None]-P[None];D=np.hypot(d[...,0],d[...,1])+np.eye(n)*1e6;ov=np.clip((Rr[:,None]+Rr[None])*.80-D,0,None)*((ak&(P[:,1]>330))[:,None]&(ak&(P[:,1]>330))[None]);P+=(d/D[...,None]*ov[...,None]*.24).sum(1);y=P[:,1];ic=y>300
        P[:,0]=np.where(ak&ic,np.clip(P[:,0],sol(y,8)+Rr*.88,sag(y,8)-Rr*.88),P[:,0]);P[:,1]=np.where(ak,np.minimum(P[:,1],846-Rr*.8),P[:,1])
      hz=np.hypot(*(P-Q).T);A=A+np.where(ak,W*dt*np.clip(hz/3,0,1),0)
    out_[f]=np.concatenate([P,A[:,None]],1)
  return out_
import hashlib
_hf='/tmp/_fz_'+hashlib.md5(json.dumps([SC,PC,'v4']).encode()).hexdigest()[:8]+'.npy'
if not os.path.exists(_hf): np.save(_hf+f'{os.getpid()}.npy',fizik());os.replace(_hf+f'{os.getpid()}.npy',_hf)
FZ=np.load(_hf)
class Duz:                                                          # tuval icin dik izdusum
  R=np.eye(3)
  def pr(s,X): Z=np.full(len(X),F);return np.stack([(X[:,0]-GX)*QG,(X[:,1]-GY)*QG,X[:,2]],1),Z
  o=(0.,0.)
def cdraw(im,tex,w,h,rot,x,y,al=1,sh=1):
  global_S=motor.OW,motor.OH;motor.OW,motor.OH=CW,CH;c=Duz();q=quad(w,h,rot,(x,y,0));draw(im,c,tex,q,al,sh);motor.OW,motor.OH=global_S
_bub=[(_rp.uniform(-1,1),_rp.uniform(0,1),_rp.uniform(3,11),_rp.uniform(.35,.9)) for _ in range(46)]
_dd=[(_rp.uniform(0,1),_rp.uniform(400,830),_rp.uniform(4,13)) for _ in range(75)]
def bardak_tuval(t):
  """bosalma, parcalar, su, cekme -> RGBA tuval"""
  im=TUV.copy();a1,b1=SC[1];f=min(NF-1,int(t*FPS));u=t*FPS-f;P=FZ[f]*(1-u)+FZ[f+1]*u;ust=np.zeros((CH,CW,3),np.uint8);ck=cl((t-tCK)/(tSS-tCK));don=cl((t-tCK)/.25)
  ic=im.copy();fr_a=np.zeros((CH,CW),np.uint8)
  dis=[]
  if t<b1+.2:                                                       # yesil icecek iner
    y=392+(860-392)*io((t-a1-.02)/.95);m,yl=seviye(y,t,2.5*cl((t-a1)/.1));film=(cl((yy_c-392)/10*0+1) if 0 else 0)
    ic=karis(ic,SMO,m);k_=.36*(1-io((t-a1-.35)/.9));ic=cv2.addWeighted(ic,1,cv2.multiply(cv2.subtract(SMO,ic),(k_,)*4),1,0) if k_>.02 else ic
    kp=np.exp(-((yy_c-yl[None]-3)/4.)**2)*.55;ic=cv2.add(ic,cv2.merge([(kp*c).astype(np.uint8) for c in(40,120,96)]))
  goster=t>=KES[0] and ck<.8
  if goster:
    kat_=ic
    for i,p in sorted(enumerate(PC),key=lambda q:(q[0]*7)%5):
      if t<p['t']: continue
      x,y,a=P[i];o=O[p['n']];s=p['s']/K*1.0;der=.78+.22*((i*7)%5)/4
      if don>0: ph=i*1.7+(t-tCK)*(6+26*ck);w_=(sag(y)-sol(y))/2-34;x=x+((sol(y)+sag(y))/2+w_*sin(ph)-x)*don;y=y+18*sin(ph*1.3+i)*don;a+=(t-tCK)*8*don
      rx,ry=p['rx'],p['ry'];rot=R(rx,ry,a);hed=kat_ if y>300 else dis
      if y>250: cdraw(kat_,o.f,o.w*s,o.h*s,rot,x,y,1,der)
      if y<=360: dis.append((o,o.w*s,o.h*s,rot,x,y,der))
  if t>tSU+.2 and ck<1:                                             # su
    y=850-(850-430)*io((t-tSU-.35)/1.25);dal=2.6*cl((t-tSU)/.3)*(1-.6*cl((t-tSU-1.4)/.4))+9*don;m,yl=seviye(y,t,dal)
    kay=cv2.remap(ic,(np.arange(CW,dtype=np.float32)[None]+7*np.sin(np.arange(CH,dtype=np.float32)[:,None]*.022+t*6)).astype(np.float32),np.repeat((np.arange(CH,dtype=np.float32)[:,None]+3*np.sin(np.arange(CH)[:,None]*.05-t*7)).astype(np.float32),CW,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    su=cv2.addWeighted(kay,.18,np.full_like(kay,(226,234,238)),.80,0) if SUT else cv2.addWeighted(kay,.90,np.full_like(kay,(196,206,190)),.13,0);ic=karis(ic,su,m);cz=np.exp(-((yy_c-yl[None])/1.6)**2)*96+np.exp(-((yy_c-yl[None]+7)/1.3)**2)*46+np.exp(-((yy_c-yl[None]-6)/4.)**2)*34;ic=cv2.add(ic,cv2.merge([(cz).clip(0,255).astype(np.uint8)]*3))
    for bx,by,bd,bs in _bub:
      yb_=852-((t-tSU)*bs*260+by*420)%430
      if yb_>y+8 and t>tSU+.5: xb=(sol(yb_)+sag(yb_))/2+bx*((sag(yb_)-sol(yb_))/2-22)+5*sin(t*7+by*9);cdraw(ic,DM,bd,bd,I3,xb,yb_,.8)
  if t>=tCK:                                                        # cek: donme bulanikligi -> gercek smoothie
    kk=int(1+ck**.8*420)|1;bl=cv2.blur(ic,(kk,1+2*int(9*ck)));ye=ck**1.1;bl=cv2.addWeighted(bl,1-.75*ye,cv2.multiply(bl,TINT),.75*ye,0);ic=cv2.addWeighted(ic,1-cl(ck*5),bl,cl(ck*5),0)
    g=io((ck-.42)/.5)
    if g>0:
      ka=int((1-io((ck-.7)/.3))*900*(t-tCK))%CW;kb_=int(1+(1-io((ck-.7)/.3))*160)|1;sm=np.roll(SMR,int(1500*(t-tCK))%CW,1);sm=np.hstack([sm[:,-100:],sm,sm[:,:100]]);sm=cv2.blur(sm,(kb_,1))[:,100:-100];_e=io((ck-.72)/.26);sm=cv2.addWeighted(sm,1-_e,SMO,_e,0);y=392+6*(1-g);m,yl=seviye(y,t,8*(1-io((ck-.75)/.25)));ic=cv2.addWeighted(ic,1-g,karis(TUV,sm,m),g,0)
  if t>=tSS: ic=karis(TUV,SMO,seviye(392,t,0)[0])
  im=karis(im,ic,IC);im=cv2.multiply(im,cv2.merge([((.62+.38*np.clip(SHD+.12,0,1))*255).astype(np.uint8)]*3),scale=1/255) if t>=KES[0] and t<tSS else im
  im=cv2.add(im,PR3);al=ALD.copy();out4=np.zeros((CH,CW,4),np.uint8);out4[...,:3]=cv2.multiply(im,cv2.merge([al]*3),scale=1/255);out4[...,3]=al
  if dis or tSU+.1<t<tSU+1.65:                                       # agizdan yukarisi
    u4=np.zeros((CH,CW,3),np.uint8);ua=np.zeros((CH,CW,3),np.uint8);bem=T(np.full((8,8,4),255,np.uint8))
    for o,w,h,rot,x,y,d_ in dis:
      cdraw(u4,o.f,w,h,rot,x,y,1,d_);z=T.__new__(T);z.w,z.h=o.f.w,o.f.h;z.m=[cv2.merge([m[...,3]]*4) for m in o.f.m[1:4]] or o.f.m;z.w,z.h=z.m[0].shape[1]*1.,z.m[0].shape[0]*1.;cdraw(ua,z,w,h,rot,x,y,1)
    if tSU+.1<t<tSU+1.65:                                           # akan su
      y0_=0;y1_=min(860,-230+3000*(t-tSU-.1)**2*1.0+0) ;yu=-230+(t-tSU-1.3)*2600 if t>tSU+1.3 else -999;sy=850-(850-430)*io((t-tSU-.35)/1.25);y1_=min(y1_,sy+16)
      yv=np.arange(CH)/QG+GY;xc=401+2.2*np.sin(yv*.012-t*9);hw=(25-12*np.clip((yv+230)/900,0,1)**.7+1.8*np.sin(yv*.021-t*22)+1.0*np.sin(yv*.05-t*37));hw=hw*np.sqrt(np.clip((y1_-yv)/55,0.02,1))*np.sqrt(np.clip((yv-yu)/70,0.02,1));xx_=np.arange(CW)[None]/QG+GX;uu=(xx_-xc[:,None])/hw[:,None];ma=np.clip((1-np.abs(uu))*hw[:,None]*QG*.5,0,1)*((yv>yu)&(yv<y1_))[:,None]
      par=np.clip(1-((uu+.45)/.16)**2,0,1)*235+np.clip(1-((uu-.55)/.12)**2,0,1)*190+np.clip(np.sin(yv*.035-t*30)[:,None]*np.cos(uu*2.2+yv[:,None]*.02)-.45,0,1)*np.clip(1-abs(uu),0,1)*300;koy=np.clip(np.abs(uu)-.72,0,1)*2.2;sa=np.clip(.16+koy*.75+par/255,0,1)*ma;sc_=(par+60*(1-koy)).clip(0,255)*ma
      if SUT: sa=np.clip(.9+koy*.1,0,1)*ma;sc_=(222+.12*par-40*koy).clip(0,255)*ma
      ye_=(yv>326)[:,None];f3=out4[...,:3].astype(np.float32);f3=f3*(1-(sa*ye_)[...,None]*.9)+(sc_*ye_)[...,None]*.9;out4[...,:3]=f3.clip(0,255).astype(np.uint8);v3=cv2.merge([(sc_*~ye_*1.).astype(np.uint8)]*3);u4=cv2.add(cv2.multiply(u4,cv2.merge([((1-sa*~ye_)*255).astype(np.uint8)]*3),scale=1/255),v3);ua=np.maximum(ua,cv2.merge([(sa*~ye_*255).astype(np.uint8)]*3))
    dm_=255-cv2.merge([al]*3) if 1 else 0;gec=np.clip((345-yy_c)/14,0,1);g3=cv2.merge([(gec*255).astype(np.uint8)*np.ones((1,CW),np.uint8)]*3);u4=cv2.multiply(u4,g3,scale=1/255);ua=cv2.multiply(ua,g3,scale=1/255)
    hr3=cv2.merge([(255-(hr*.8).clip(0,200)).astype(np.uint8)]*3);u4=cv2.multiply(u4,hr3,scale=1/255);ua=cv2.multiply(ua,hr3,scale=1/255);out4[...,:3]=cv2.add(cv2.multiply(out4[...,:3],255-ua,scale=1/255),u4);out4[...,3]=np.maximum(out4[...,3],ua[...,0])
  t4=T.__new__(T);t4.h,t4.w=CH,CW;t4.m=[out4]
  for _ in range(2): t4.m.append(cv2.resize(t4.m[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
  return t4
def bardak_ciz(t,bul=0):
  def f(fr,cam):
    t4=bardak_tuval(t)
    if bul>0:
      q=t4.m[1];q2=cv2.addWeighted(q,1-bul,cv2.GaussianBlur(q,(0,0),7.5),bul,0);t5=T.__new__(T);t5.w,t5.h=t4.w,t4.h;t5.m=[q2,q2,cv2.resize(q2,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)];t5.w,t5.h=q2.shape[1],q2.shape[0];t5.m=[q2,cv2.resize(q2,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)];t4=t5
    if 1:pass
    x0,y0=GX*K,GY*K+Y0;w,h=GW*K,GH_*K;draw(fr,cam,t4,np.array([[x0,y0,0],[x0+w,y0,0],[x0+w,y0+h,0],[x0,y0+h,0]]))
    g=inn((t-SC[1][0]+.05)/.42) if t<SC[1][0]+.5 else 1
    if g<1 and (not FOTO or t>=SC[1][0]-.05):
      for n,a,rr_ in SUS: o=O[n];ciz(fr,cam,o,(o.x+a*300*g,o.y-1300*g,120*g,0,0,a*g*rr_+getattr(o,'rz',0),1),1,1 if bul>.6 else 0)
    if t>=tSS-.05:
      for i_,(n,a,rr_) in enumerate(SUS):
        o=O[n];k=(t-tSS-.16*i_)/.34
        if k>0: q=1-cl(k);z=-14*abs(sin((k-1)*5))*exp(-(k-1)*4) if k>1 else 0;ciz(fr,cam,o,(o.x+a*180*q,o.y-900*q*q+z,0,0,0,a*1.2*q+getattr(o,'rz',0),1),1,1 if bul>.6 else 0)
    if FOTO and t>tSS+.45: ciz(fr,cam,O['bardak'],kat(O['bardak'],0),io((t-tSS-.45)/.4))
    if t<SC[1][0]: bugu(fr,cam,t,1-bul);return
    bugu(fr,cam,t,cl((t-tSU-1.2)/.8)*(1-bul))
  return f
def bugu(fr,cam,t,al):
  if al<=.02: return
  for i,(u,y,d) in enumerate(_dd):
    ka=0
    if i%9==0: ka=((t*.22+u)%1)**2*260;d=d*1.15
    yy_=y+ka
    if yy_>845: continue
    x=sol(yy_,14)+(sag(yy_,14)-sol(yy_,14))*(.5+.5*sin((u-.5)*pi)*1.0);dm(fr,cam,x*K,yy_*K+Y0,6,d*K,al*.95*cl((845-yy_)/30),1.18)
def renkli(c,g=1.):
  """sahne isigi: studyo zemini + yandan isik"""
  z=STD.astype(np.float32)/255;lum=z.mean(2,keepdims=True);return ((lum**g)*np.float32(c)*1.0).clip(0,255).astype(np.uint8)
ZM=[renkli(bgr(m_['isik']),m_.get('kontrast',1.2)) for m_ in ML]
VU=tuple(TR.get('vurgu',[186,236,104]));LM=VU;KK=tuple(TR.get('uyari',[255,178,92]))
def sig(t,mx,boy,renk=(250,250,246)): 
  y=yz(t,None,boy,renk)
  if y.W>mx: q=mx/y.W;y.W*=q;y.H*=q
  return y
SUT=bool(TR['sivi'].get('sut'));TINT=tuple(min(1.2,c/255*1.25) for c in bgr(TR['renk']))+(1,) if SUT else (.35,.92,.55,1)   # sut / kefir: opak beyaz akis
KANCA=bool(TR.get('kanca'))   # Enes 26 Ara: kancasiz tarifte ilk iki sahne 0 sn, video direkt ilk malzemeyle acilir
if KANCA: H1=sig(TR['kanca'][0],960,250);H2=sig(TR['kanca'][1],960,230,VU)
HB=yz('BAŞTAN YAPALIM',960)
AW=[tuple(m_['yazi']) for m_ in ML]+[tuple(TR['sivi'].get('yazi',['AZICIK DA','SU EKLE'])),('ŞİMDİ','ÇEK')];AY=[(yz(a,None,100),sig(c,980,215 if len(c)>9 else 240)) for a,c in AW]
# --- degerler: USDA; gunluk oran = AB/TGK beslenme referans degerleri
DEG=[dict(m_['deger']) for m_ in ML]
_yc={}
def yzc(t,gen=None,boy=None,renk=(250,250,246)):
  k=(t,gen,boy,renk)
  if k not in _yc: _yc[k]=yz(t,gen,boy,renk)
  return _yc[k]
def dik(c): return T(np.full((16,16,4),tuple(c)+(255,),np.uint8))
SEG1=dik(VU[::-1]);SEG0=dik((70,78,74))
def puan(fr,t,i):
  d=DEG[i];a=KES[i]+.55;b_=SC[2+i][1]-.12
  if not a<t<b_+.2: return
  u=t-a;k=back(u/.42);g=inn((t-b_)/.2);al=cl(u/.08)*(1-g);v=int(round(d['n']*out(u/.62)));tm=yzc(f"{d['on']}{d['n']}{d['son']}",None,215,LM);y_=yzc(f"{d['on']}{v}{d['son']}",None,215,LM)
  s=(.35+.65*k)*(1+.05*exp(-max(0,u-.62)*9)*(u>.62));yy_=1230+(290-1230)*k-70*g
  draw(fr,HC,y_,quad(y_.W*tm.H/max(1,y_.H)*0+y_.W*s,y_.H*s,R(0,.10*sin(t*2.4),0),(540,yy_,0)),al)
  ku=out((u-.22)/.3)
  if u>.22:
    l=yzc(d['ad'],None,118);draw(fr,HC,l,quad(l.W,l.H,I3,(540,490+60*(1-ku)-50*g,0)),cl((u-.22)/.14)*(1-g))
    if d['bar'] is not None:
      n=20;w=760/n;dol=d['bar']*n*out((u-.28)/.65)
      for q in range(n): x=160+w*(q+.5);draw(fr,HC,SEG0,quad(w-7,26,I3,(x,602-40*g,0)),.75*ku*(1-g));f=cl(dol-q);(f>.02) and draw(fr,HC,SEG1,quad((w-7)*f,26,I3,(x-(w-7)*(1-f)/2,602-40*g,0)),ku*(1-g))
    if u>.42: m=yzc(d['alt'],min(860,30*len(d['alt'])));y0=678 if d['bar'] is not None else 612;draw(fr,HC,m,quad(m.W,m.H,I3,(540,y0+30*(1-out((u-.42)/.3))-30*g,0)),cl((u-.42)/.15)*(1-g))
OZ=[tuple(q) for q in TR['ozet']]
def ozet(fr,t,a,b_):
  yaz(fr,yzc('BİR BARDAKTA YAKLAŞIK',760),540,235,t,a+.05,b_-.2)
  for i,(x,y) in enumerate(OZ):
    t0=a+.30+i*.26
    if t0<t<b_:
      k=out((t-t0)/.34);g=inn((t-b_+.2)/.2);n=yzc(x,None,118,LM);l=yzc(y,None,88);yy_=400+i*(165 if len(OZ)<4 else 138);al=cl((t-t0)/.12)*(1-g);draw(fr,HC,n,quad(n.W,n.H,I3,(500-n.W/2-240*(1-k),yy_,0)),al);q=min(1,455/l.W);draw(fr,HC,l,quad(l.W*q,l.H*q,I3,(545+l.W*q/2+240*(1-k),yy_,0)),al)
def kapanis(fr,t,i):
  k_=KP[i];a=s0[6+nI+i];b_=SC[6+nI+i][1]
  yaz(fr,k_['y1'],540,290,t,a+.05,b_-.2);yaz(fr,k_['y2'],540,290+k_['y1'].H/2+42+k_['y2'].H/2,t,a+.28,b_-.2)
  if k_['y3']: yaz(fr,k_['y3'],540,290+k_['y1'].H/2+42+k_['y2'].H+36+k_['y3'].H/2,t,a+.75,b_-.2)
for k_ in KP: q=k_['yazi'];k_['y1']=sig(q[0],880,150);k_['y2']=sig(q[1],980,190,KK if k_.get('uyari') else VU);k_['y3']=sig(q[2],860,84) if len(q)>2 else None
K1=yz('KAYDET',860);K2=sig(TR.get('son','MARKETTE LAZIM OLUR'),900,120,VU)
SP=[(rg.uniform(0,2*pi),rg.uniform(.35,1),rg.uniform(10,44),rg.uniform(-1,1),rg.uniform(0,.12)) for _ in range(80)]
def sicra(fr,t,t0,cx,cy,g=1.,n=60,yer=2300):
  u=t-t0
  if not 0<u<1.1: return
  for a,v,d,z,g0 in SP[:n]:
    q=u-g0
    if q<=0: continue
    h=1250*v*g*(1-exp(-q*3.2))/3.2*2.2;x=cx+cos(a)*h;y=cy+sin(a)*h*.9-260*q*g+.5*yer*q*q;ac=np.arctan2(sin(a)*v*1250-260+yer*q,cos(a)*v*1250)+pi/2;dm(fr,HC,x,y,z*380,d*(1+.2*z),cl(1.3-q*1.1),1+.9*exp(-q*4),ac)
def cizgi(fr,t,t0,x0,y0,x1,y1):
  u=(t-t0)/.16
  if not 0<u<1.9: return
  a,b2=cl(u*1.3-.3) if u<1 else cl(u-.6)*1.0,cl(u*1.6);a=min(a,b2);p=lambda k:np.array([x0+(x1-x0)*k,y0+(y1-y0)*k]);A_,B_=p(max(0,cl((u-.5)))),p(cl(u*1.5));n=np.array([-(y1-y0),x1-x0],float);n/=np.hypot(*n);m=(A_+B_)/2;w=9*(1-cl(u-.9));l=np.zeros_like(fr);cv2.fillPoly(l,[np.array([A_,m+n*w,B_,m-n*w]).astype(np.int32)],(255,255,255),cv2.LINE_AA);q=cv2.resize(cv2.GaussianBlur(cv2.resize(l,None,fx=.25,fy=.25),(0,0),5),(OW,OH));cv2.add(fr,l,fr);cv2.add(fr,q,fr)
def olay(t,i):
  """malzemenin basina gelen: yaprak, yagmur, dilim, bol, dogra"""
  m_=ML[i];tip=m_['olay'];q_=m_['o'];a=SC[2+i][0];k0=KES[i];u=t-a;fr=ZM[i].copy();g=inn((t-k0+.16)/.26);y1,y2=AY[i];yaz(fr,y1,540,300,t,a-.12 if i else a,k0+3);yaz(fr,y2,540,300+72+y2.H/2,t,a-.05 if i else a+.05,k0+3)
  yk=out(u/.42);bo=float(m_.get('boy',1))
  if tip=='yaprak':                                                 # yakindan cekilis + yikama
    s=1+4.2*(1-yk);L=m_.get('demet') or [[m_['butun'],*q] for q in((-240,-190,420,.4),(150,330,400,-.35),(-190,150,520,-.5),(190,-120,500,.3),(20,90,620,2.35))]
    for j,(n,x,y,gn,r) in enumerate(L): o=O['k_'+n] if 'k_'+n in O else O[n];ciz(fr,HC,o,(540+x*s*(1+.12*u),1220+y*s*(1+.12*u)+1500*g,60*j,.35*sin(t*2+j),.4*sin(t*1.7+j*2),r+.25*u*(-1)**j,gn*bo/o.w*s),1,0,1,.4*yk)
    sicra(fr,t,a+.26,540,1220,1.0,80)
  if tip=='yagmur':                                                 # kucuk meyveler ustten yagar, bir an asili kalir
    for j,(x,y,gn,r) in enumerate(((-250,-150,300,.3),(230,-210,280,-.6),(-60,-40,390,.1),(260,110,330,.9),(-270,190,340,-.4),(30,270,360,.5),(-20,-300,250,1.2),(290,360,240,-1),(-300,430,250,.7))):
      ce=m_.get('cesit');o=O['k_'+ce[j%len(ce)]] if ce else q_['dilim'] if 'dilim' in q_ and j%3==2 else q_['butun'];k=back((u+.05-.035*j)/.5);ciz(fr,HC,o,(540+x*(1+.10*u),1200+y*(1+.10*u)-1700*(1-k)+1500*g*(1+.08*j),70*(j%4),.35*sin(t*2+j),.4*sin(t*1.8+j*2),r+1.1*u*(-1)**j+(1-k)*3,gn*bo/o.w),1,0,1,.34)
    sicra(fr,t,a+.38,540,1200,1.0,70)
  if tip=='dilim':                                                  # icinden cekil, dilim dilim ayril
    s=1+3.8*(1-yk);tk=a+.50;ay=back((t-tk)/.42);o=q_['butun'];d=q_['dilim'];kl=m_.get('kalinlik',34)
    if t<tk+.02: ciz(fr,HC,o,(540,1200,0,.06*sin(t*3),.1*sin(t*2),.12-.5*(1-yk),780*bo/max(o.w,o.h)*s),1,0,1,.4*yk)
    else:
      for j in range(5): v=j-2;dilimle(fr,HC,d,(530+v*122*ay,1200-v*46*ay+1300*g*(1+.1*j),(2-j)*-70*ay,.05,-.62*ay+.05*sin(t*3+j),.12+.10*v*ay+g*(j-2),700*bo/max(d.w,d.h)*(1-.24*ay)),kl*ay+3,1,.34)
    cizgi(fr,t,tk-.12,980,820,120,1560);sicra(fr,t,tk,540,1200,.75,46)
  if tip=='bol':                                                    # duser, ikiye bolunur, ici gorunur
    o=q_['butun'];s=880*bo/max(o.w,o.h);tk=a+.52;k=cl(u/.30);y=1200-1500*(1-k)**2 if k<1 else 1200-70*abs(sin((u-.30)*11))*exp(-(u-.30)*9);ay=back((t-tk)/.40)
    if t<tk+.02: ciz(fr,HC,o,(540,y,0,.05,.12*sin(t*3),.05-.9*(1-k),s),1,0,1,.4)
    else:
      ya=q_['yarim'];ciz(fr,HC,ya,(540,1235+1300*g,140*ay,.06*sin(t*3),.12*sin(t*2.4),-.10+g*1.5,(760*bo/max(ya.w,ya.h))*(.75+.25*ay)),cl(ay*3),0,1,.4)
      for e,sg in((q_['e1'],-1),(q_['e2'],1)): ciz(fr,HC,e,(540+e.ox*s+sg*((205 if sg<0 else 262)*ay*(1 if FOTO else 1.35)+900*g),1200-60*ay+500*g,190 if FOTO else -60,0,sg*.35*ay,sg*(.38*ay+g),s),1,0,1,.3)
    cizgi(fr,t,tk-.12,640,760,440,1640);sicra(fr,t,tk,540,1180,.95,64)
  if tip=='butun':                                                  # tek kahraman: duser, seker, doner (ici/dilimi olmayan malzeme)
    o=q_['butun'];s=920*bo/max(o.w,o.h);k=cl(u/.30);y=1210-1500*(1-k)**2 if k<1 else 1210-90*abs(sin((u-.30)*9))*exp(-(u-.30)*6)
    ciz(fr,HC,o,(540,y+1400*g,0,.10*sin(t*2.6),.55*sin((u-.30)*3.2)*(k>=1),m_.get('rz',0)+.9*(1-k)+.22*u,s*(1+.10*u)),1,0,1,.4);sicra(fr,t,a+.30,540,1330,1.0,74)
  if tip=='dogra':                                                  # tak tak tak
    o=q_['butun'];d=q_['dilim'];s=830*bo/o.w;gx=(1-out(u/.30))*1100;vur=0;sola=m_.get('kenar_x',14)
    for j in range(4):
      tj=a+.34+j*.17;q=(t-tj)
      if q>0: vur+=16*exp(-q*22);e=out(q/.45);ciz(fr,HC,d,(470-e*(330-85*j)-30*q,1240+(-330+215*j)*e+1300*g*(1+.1*j),90+40*j,.5*sin(q*4+j)*e,.6*e-.3*j*e,-.35+(1.2-.7*j)*e+g*2,(330+150*e)*m_.get('dilim_boy',1)/max(d.w,d.h)),1,0,1,.34)
    ciz(fr,HC,o,(1080-o.w*s/2+sola+gx+vur+1200*g+40*cl(u),1240,0,0,0,m_.get('rz',0),s),1,0,1,.36)
    for j in range(4): sicra(fr,t,a+.34+j*.17,400,1240,.85,14)
  return fr
def kamG(t):
  """bardak sahneleri: her sahnede biraz farkli aci"""
  K_c=[(0,(540,960,1.045,0,0)),(SC[1][0]-.1,1.0,(547,1150,1.22,.05,0),io)]
  for i in range(nI): a=KES[i]-.05;L=[(547,1010,1.28,-.10,.02),(556,1050,1.40,.10,.0),(538,1020,1.32,-.07,.03),(548,1045,1.38,.08,.01)][i%4];K_c+=[(a,.001,(L[0],L[1]-40,L[2]*1.10,L[3]*1.5,L[4]),cl),(a,1.0,L,out),(a+1.0,2.0,(L[0],L[1]+18,L[2]*1.05,-L[3]*.4,L[4]),io)]
  K_c+=[(tSU-.02,.5,(547,1120,1.40,-.06,.02),io),(tSU+.5,1.4,(547,1150,1.52,.07,.0),io),(tCK,.3,(547,1165,1.56,0,0),io),(tCK+.6,1.4,(547,1130,1.42,0,.02),io),(tSS-.05,1.0,(540,960,1.045,.02,.01),io)]
  v=kf(t,[(0,K_c[0][1])]+K_c[1:]);sx=sy=0
  for p in PC:
    q=t-p['t']-.42
    if 0<q<.4: d=4.5*exp(-q*16);sx+=d*sin(q*90);sy+=d*cos(q*80)
  if tCK<t<tSS: d=5*sin(cl((t-tCK)/(tSS-tCK))*pi);sx+=d*sin(t*97);sy+=d*cos(t*113)
  return Cam(v[0]+6*sin(t),v[1],0,v[2],v[3],v[4],0,sx,sy)
ISIK=[tuple(1+.28*(v/max(1,sum(m_['isik'])/3)-1) for v in bgr(m_['isik'])) for m_ in ML]
def render(t):
  A=s0
  if KANCA and t<A[1]:
    cam=Cam(540+10*sin(t*1.1),960,0,1.045+.09*io(t/A[1]),.035*sin(t*1.2),.012);fr=STD.copy()
    def mt(): yaz(fr,H1,540,430,t,-1,A[1]-.22);yaz(fr,H2,540,655,t,1.0,A[1]-.16)
    foto(fr,cam,t,0,None,0,mt)
  elif t<tSS+.9 and not any(SC[2+i][0]<=t<KES[i] for i in range(nI)):
    fr=STD.copy();cam=kamG(t);i=max([-1]+[j for j in range(nI) if t>=KES[j]])
    def mt():
      if KANCA and t<SC[2][0]: yaz(fr,HB,540,560,t,A[1]+.05,SC[2][0]+1,0,None)
      for j in range(nI):
        if KES[j]<=t<KES[j]+.7: yaz(fr,AY[j][0],540,250,t,-9,KES[j]+.42);yaz(fr,AY[j][1],540,250+72+AY[j][1].H/2,t,-9,KES[j]+.42)
      yaz(fr,AY[nI][0],540,250,t,tSU+.05,tCK-.15);yaz(fr,AY[nI][1],540,250+72+AY[nI][1].H/2,t,tSU+.12,tCK-.15);yaz(fr,AY[nI+1][0],540,250,t,tCK+.05,tSS-.2);yaz(fr,AY[nI+1][1],540,250+72+AY[nI+1][1].H/2,t,tCK+.12,tSS-.2)
    foto(fr,cam,t,0,None,0,mt,bardak_ciz(t))
    if 0<=i and t<tSU: k=1-io((t-tSU+.2)/.2);c=ISIK[i];fr=cv2.multiply(fr,tuple(1+(q-1)*k for q in c)+(1,));puan(fr,t,i)
  elif t<tSS: i=[j for j in range(nI) if SC[2+j][0]<=t<KES[j]][0];fr=olay(t,i)
  else:
    tKY=s0[-1];KM=[(425,1190,1.34,1),(655,1300,1.34,1),(548,1040,1.24,0),(655,1190,1.30,1),(425,1300,1.36,1)];K_c=[(0,(540,960,1.045,0)),(tOZ-.05,1.0,KM[0],io)]+[(s0[6+nI+i]-.15,.9,KM[1+i%4],io) for i in range(nK)]+[(tKY-.15,.9,(540,960,1.07,0),io)]
    x,y,z,k=kf(t,[(0,K_c[0][1])]+K_c[1:]);cam=Cam(x+10*sin(t),y+8*cos(t*.8),0,z,.05*sin(t*.9),.015*sin(t*.7));i=max([-1]+[j for j in range(nK) if t>=s0[6+nI+j]-.1]);sag_=i>=0 and KM[1+i%4][0]>600;net=[n for n in UC if (O[n].x>560)==sag_];fr=STD.copy();foto(fr,cam,t,0,net,cl(k))
    pr=.34*(io((t-tOZ)/.5)*(1-io((t-tKY)/.6)))
    if pr>0: d=np.linspace(1,0,900)**1.2;ov=np.clip(1-pr*2.0*np.concatenate([d,np.zeros(OH-900)]),.25,1);fr=cv2.multiply(fr,cv2.merge([np.repeat((ov*255).astype(np.uint8)[:,None],OW,1)]*3),scale=1/255)
    ozet(fr,t,tOZ,SC[5+nI][1])
    for i in range(nK): kapanis(fr,t,i)
    yaz(fr,K1,540,330,t,tKY+.1,DUR+1);yaz(fr,K2,540,590,t,tKY+.4,DUR+1)
  i=int(t*FPS)*37;ox,oy=i%61,(i*3)%59;fr=cv2.multiply(fr,VG,scale=1/255);return cv2.subtract(cv2.add(fr,GP[oy:oy+OH,ox:ox+OW]),GN[oy:oy+OH,ox:ox+OW])
def hizli(t): return any(SC[2+i][0]<=t<KES[i] for i in range(nI)) or any(KES[i]<=t<KES[i]+.95 for i in range(nI)) or SC[1][0]<=t<SC[1][0]+.5 or tCK<=t<tSS+.55
def frame(i):
  t=i/FPS
  if hizli(t):
    n=4;acc=None
    for s in range(n): f=render(t+s/n*.45/FPS).astype(np.uint16);acc=f if acc is None else cv2.add(acc,f)
    return cv2.convertScaleAbs(acc,alpha=1/n)
  return render(t)
if __name__=='__main__':
  if sys.argv[1]=='k': cv2.imwrite(sys.argv[2],np.hstack([cv2.resize(frame(round(float(t)*FPS)),None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA) for t in sys.argv[3:]]))
  else:
    a,c,p=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','23','-preset','veryfast','-threads','1',p],stdin=subprocess.PIPE)
    for i in range(a,c): ff.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
    ff.stdin.close();assert ff.wait()==0
