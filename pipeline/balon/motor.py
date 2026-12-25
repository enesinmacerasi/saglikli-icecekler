"""Balon motoru: sohbet balonlarini 3 boyutlu ucurur (25 Aralik 2026)."""
import cv2,numpy as np,json,os,sys,subprocess,ctypes
from math import sin,cos,pi,exp
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
HERE=os.path.dirname(os.path.abspath(__file__))
OW,OH=1080,1920;S=1.;F=2400.;FPS=30;PW,PH=1080,1920
NEON=(96,245,200);DGR=(31,48,22);INK=(24,38,18)
class T:
  def __init__(s,rgba,solid=None):
    a=rgba[...,3:].astype(np.float32)/255; s.h,s.w=rgba.shape[:2]
    p=np.dstack([(rgba[...,:3]*a).astype(np.uint8),rgba[...,3]]); s.m=[p]
    while min(s.m[-1].shape[:2])>24: s.m.append(cv2.resize(s.m[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
def solid(rgba,c): r=rgba.copy(); r[...,:3]=c; return r
def shadow(rgba):
  a=cv2.copyMakeBorder(rgba[...,3],60,60,60,60,cv2.BORDER_CONSTANT); a=cv2.GaussianBlur(a,(0,0),20)
  return np.dstack([np.zeros(a.shape+(3,),np.uint8),a])
def cl(x): return 0. if x<0 else 1. if x>1 else x
def io(x): x=cl(x); return x*x*x*(x*(6*x-15)+10)
def out(x): return 1-(1-cl(x))**4
def back(x): x=cl(x)-1; return 1+2.2*x**3+1.2*x*x
def inn(x): return cl(x)**3
def R(rx,ry,rz):
  a,b,c=cos(rx),cos(ry),cos(rz);d,e,f=sin(rx),sin(ry),sin(rz)
  X=np.array([[1,0,0],[0,a,-d],[0,d,a]]);Y=np.array([[b,0,e],[0,1,0],[-e,0,b]]);Z=np.array([[c,-f,0],[f,c,0],[0,0,1]])
  return Y@X@Z
def kf(t,K):
  v=np.array(K[0][1],float)
  for (t0,d,val,e) in K[1:]:
    if t>t0: v=v+(np.array(val,float)-v)*e((t-t0)/d)
  return v
class Cam:
  def __init__(s,x,y,z,zoom,yaw=0,pitch=0,roll=0,ox=0,oy=0): s.p=np.array([x,y,z]);s.D=F/zoom;s.R=R(0,0,roll)@R(pitch,0,0)@R(0,yaw,0);s.o=(OW/2+ox,OH/2+oy)
  def pr(s,X):
    q=(X-s.p)@s.R.T; Z=s.D-q[:,2]; return q,Z
def draw(fr,cam,tex,C,al=1.,shade=1.,blur=0):
  """C: 4 world corners"""
  q,Z=cam.pr(C)
  if Z.min()<160 or al<=.004: return
  sc=S*F/Z; pts=np.stack([cam.o[0]+q[:,0]*sc,cam.o[1]+q[:,1]*sc],1)
  x0,y0=np.floor(pts.min(0)-2-blur*3).astype(int);x1,y1=np.ceil(pts.max(0)+2+blur*3).astype(int)
  x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,OW),min(y1,OH)
  if x1-x0<2 or y1-y0<2: return
  pw=max(np.hypot(*(pts[1]-pts[0])),np.hypot(*(pts[2]-pts[3])),1); ph=max(np.hypot(*(pts[3]-pts[0])),1)
  k=0;r=min(tex.w/pw,tex.h/ph)
  while r>1.7 and k<len(tex.m)-1: r/=2;k+=1
  m=tex.m[k];h,w=m.shape[:2]
  M=cv2.getPerspectiveTransform(np.float32([[-.5,-.5],[w-.5,-.5],[w-.5,h-.5],[-.5,h-.5]]),np.float32(pts-[x0,y0]-.5))
  o=cv2.warpPerspective(m,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
  if blur>.6: o=cv2.GaussianBlur(o,(0,0),blur)
  if al<1 or shade!=1: o=cv2.multiply(o,(al*shade,al*shade,al*shade,al))
  roi=fr[y0:y1,x0:x1]; ia=cv2.cvtColor(255-o[...,3],cv2.COLOR_GRAY2BGR)
  fr[y0:y1,x0:x1]=cv2.add(cv2.multiply(roi,ia,scale=1/255),o[...,:3])
def quad(w,h,rot,pos,off=0):
  c=np.array([[-w/2,-h/2,off],[w/2,-h/2,off],[w/2,h/2,off],[-w/2,h/2,off]]); return c@rot.T+np.array(pos)
def slab(L,cam,b,p,th=22,w=None,h=None,extra=None):
  """queue thick bubble; p=(x,y,z,rx,ry,rz,s,al)"""
  x,y,z,rx,ry,rz,s,al=p
  if al<.01:return
  q=b.get('q',1); W=b['f'].w/q*s; H=b['f'].h/q*s
  rot=R(rx,ry,rz); dep=float(cam.pr(np.array([[x,y,z]]))[1][0]); lift=cl((abs(rx)+abs(ry)+abs(rz))*4+abs(z)/200)
  n=(cam.R@rot)[:,2]; sh=.80+.20*max(0,n[2]) - .10*n[0]*lift; sh=min(1,sh) if lift>0 else 1
  bl=0 if dep>1000 else (1000-dep)/60
  if dep>3300: bl=min(6,(dep-3300)/260)
  L.append((dep,b,W,H,rot,(x,y,z),al,sh,bl,th*s*lift))
def flush(fr,L,cam):
  for dep,b,W,H,rot,pos,al,sh,bl,th in sorted(L,key=lambda a:-a[0]):
    if th>1:
      n=max(2,min(6,int(th/3.5)))
      for i in range(n,0,-1): draw(fr,cam,b['e'],quad(W,H,rot,pos,-th*i/n),al,sh*(1-.25*i/n),bl)
    draw(fr,cam,b['f'],quad(W,H,rot,pos),al,sh,bl)
yy,xx=np.mgrid[0:OH//4+1,0:OW//4].astype(np.float32); yy*=4;xx*=4
def bg(cam,z,n,rings,amb,cen):
  """n: 0 light..1 dark as radius wave"""
  h=np.float32([[0,0,z],[PW,0,z],[PW,PH,z],[0,PH,z]]).astype(float); q,Z=cam.pr(h); Z=np.maximum(Z,50); sc=S*F/Z
  pts=np.float32(np.stack([cam.o[0]+q[:,0]*sc,cam.o[1]+q[:,1]*sc],1))-np.float32(.5); half=sc.mean()<.62; k=.5 if half else 1
  M=cv2.getPerspectiveTransform(np.float32([[0,0],[PW*k,0],[PW*k,PH*k],[0,PH*k]])-np.float32(.5),pts)
  fl=cv2.INTER_LINEAR
  if n<=0: return cv2.warpPerspective(plate2 if half else plate,M,(OW,OH),flags=fl,borderMode=cv2.BORDER_WRAP)
  d=cv2.warpPerspective(doo2 if half else doo,M,(OW,OH),flags=fl,borderMode=cv2.BORDER_WRAP)
  r=np.hypot(xx-cen[0],yy-cen[1]); gain=np.full(r.shape,.11*amb,np.float32)+.34*amb*np.exp(-(r/620)**2)
  for rad,wd_,st in rings: gain+=st*np.exp(-((r-rad)/wd_)**2)*np.where(r<rad,1,1)
  gn=cv2.resize(np.clip(gain*255,0,255).astype(np.uint8),(OW,OH),interpolation=cv2.INTER_LINEAR)
  g1=cv2.multiply(d,gn,scale=1/255); vg=np.clip(26*np.exp(-(r/900)**2)*amb+ sum(st*22*np.exp(-((r-rad)/(wd_*1.8))**2) for rad,wd_,st in rings),0,90)
  vg=cv2.resize(vg.astype(np.uint8),(OW,OH),interpolation=cv2.INTER_LINEAR); 
  v3=[cv2.addWeighted(vg,a,g1,c,b0) for a,c,b0 in((.40,.42,17),(.90,1.0,26),(.70,.82,13))]; dk=cv2.merge(v3)
  if n>=1: return dk
  li=cv2.warpPerspective(plate2 if half else plate,M,(OW,OH),flags=fl,borderMode=cv2.BORDER_WRAP)
  rad=n*2700; m=np.clip((rad-r)/160,0,1); m=cv2.resize((m*255).astype(np.uint8),(OW,OH)); m3=cv2.merge([m]*3)
  return cv2.add(cv2.multiply(dk,m3,scale=1/255),cv2.multiply(li,255-m3,scale=1/255))

# --- desenli zemin (sayfanin kendi cizimleri)
def desen():
  q=2;im=Image.new('L',(PW*q,PH*q),0);d=ImageDraw.Draw(im);rg=np.random.default_rng(11);L=3*q+1
  def ic(k,s):
    I=Image.new('L',(220*q,220*q),0);D=ImageDraw.Draw(I);c=110*q;r=s*q;ln=lambda *p:D.line(p,255,L,joint='curve')
    if k==0:
      D.ellipse([c-r,c-r,c+r,c+r],outline=255,width=L);D.ellipse([c-r*.78,c-r*.78,c+r*.78,c+r*.78],outline=255,width=L)
      for a in range(8): ln((c+r*.14*cos(a*pi/4),c+r*.14*sin(a*pi/4)),(c+r*.66*cos(a*pi/4),c+r*.66*sin(a*pi/4)))
    if k==1:
      P=[(c+r*.62*sin(u)*(sin(u/2)**1.4),c-r*.9*cos(u)) for u in np.linspace(0,2*pi,40)];ln(*[tuple(map(float,p)) for p in P])
    if k==2:
      ln((c-r*.55,c),(c+r*.55,c))
      for g in(-1,1): D.rounded_rectangle([min(c+g*r*.55,c+g*r*.8),c-r*.55,max(c+g*r*.55,c+g*r*.8),c+r*.55],r*.1,outline=255,width=L);D.rounded_rectangle([min(c+g*r*.8,c+g*r),c-r*.32,max(c+g*r*.8,c+g*r),c+r*.32],r*.08,outline=255,width=L)
    if k==3:
      D.rounded_rectangle([c-r*.4,c-r*.5,c+r*.4,c+r],r*.16,outline=255,width=L);D.rounded_rectangle([c-r*.28,c-r*.76,c+r*.28,c-r*.5],r*.06,outline=255,width=L);D.rounded_rectangle([c-r*.12,c-r,c+r*.12,c-r*.76],r*.05,outline=255,width=L);ln((c-r*.4,c+r*.1),(c+r*.4,c+r*.1))
    if k==4:
      a=[(c-r*.8,c+r*.8),(c-r*.7,c-r*.1),(c,c-r*.75),(c+r*.85,c-r*.85),(c+r*.75,c),(c+r*.1,c+r*.7),(c-r*.8,c+r*.8),(c+r*.4,c-r*.4)];ln(*a)
    if k==5: ln((c+r*.2,c-r),(c-r*.5,c+r*.12),(c-r*.02,c+r*.12),(c-r*.2,c+r),(c+r*.5,c-r*.18),(c+r*.04,c-r*.18),(c+r*.2,c-r))
    if k==6:
      D.polygon([(c-r*.6,c-r*.9),(c+r*.6,c-r*.9),(c+r*.42,c+r*.9),(c-r*.42,c+r*.9)],outline=255,width=L);ln((c-r*.52,c-r*.25),(c+r*.52,c-r*.25));ln((c+r*.1,c-r*.25),(c+r*.4,c-r*1.3))
    if k==7: D.ellipse([c-r*.3,c-r*.3,c+r*.3,c+r*.3],outline=255,width=L)
    return I.rotate(float(rg.uniform(-38,38)),resample=Image.BICUBIC)
  pts=[];a=np.zeros((PH*q,PW*q),np.uint8)
  for tur,(rad,n) in enumerate(((46,900),(30,1500),(13,2600))):
    for _ in range(n):
      x,y=rg.uniform(0,PW),rg.uniform(0,PH)
      if all(np.hypot(min(abs(x-u),PW-abs(x-u)),min(abs(y-v),PH-abs(y-v)))>rad+w+9 for u,v,w in pts):
        pts.append((x,y,rad));I=np.array(ic(int(rg.integers(0,7)) if tur<2 else 7,rad*.92));h=I.shape[0]//2
        yy_=(np.arange(-h,h)+int(y*q))%(PH*q);xx_=(np.arange(-h,h)+int(x*q))%(PW*q);a[np.ix_(yy_,xx_)]=np.maximum(a[np.ix_(yy_,xx_)],I)
  return cv2.resize(a,(PW,PH),interpolation=cv2.INTER_AREA)
_c='/tmp/_balon_desen.png'
if not os.path.exists(_c): cv2.imwrite(_c+f'.{os.getpid()}.png',desen());os.replace(_c+f'.{os.getpid()}.png',_c)
doo=cv2.imread(_c,0);doo2=cv2.resize(doo,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
_k=(doo.astype(np.float32)/255*.30)[...,None];plate=(np.float32(NEON)*(1-_k)+np.float32((40,150,95))*_k).astype(np.uint8);plate2=cv2.resize(plate,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
# --- yazi ve balonlar
from fontTools.ttLib import TTFont
_cm=set(TTFont(HERE+'/latin400.ttf').getBestCmap());_f={}
def fnt(k,s):
  if(k,s) not in _f: _f[k,s]=ImageFont.truetype(f'{HERE}/{k}.ttf',s)
  return _f[k,s]
def dtext(d,x,y,t,s,fill):
  for c in t:
    f=fnt('latin400' if ord(c) in _cm else 'latin-ext400',s)
    if d: d.text((x,y),c,font=f,fill=fill,anchor='ls')
    x+=f.getlength(c)
  return x
REN=dict(b=((255,255,255),(18,30,14)),k=((22,48,31),(255,255,255)),n=((200,245,96),(18,38,18)),t=((246,152,40),(40,20,0)),m=((188,228,246),(10,40,60)))
def balon(lines,renk='b',fs=54,tail=None,q=2,pay=40,r=62):
  """lines: satirlar -> dict(f,e,s,q,w,h). renk: b beyaz, k koyu yesil, n neon, t turuncu, m mavi"""
  body,ink=REN[renk];tw=max(dtext(None,0,0,l,fs,None) for l in lines);w=int(tw+2*pay);L=fs*1.15;h=int(L*len(lines)+fs*1.12);pad=6;tp=26;R=min(r,h//2)
  im=Image.new('RGBA',((w+2*pad+2*tp)*q,(h+2*pad)*q),body+(0,));d=ImageDraw.Draw(im);X=pad+tp;d.rounded_rectangle([X*q,pad*q,(X+w)*q,(pad+h)*q],R*q,fill=body+(255,))
  if tail: P=[(-24,2),(-22,0),(60,0),(60,60),(0,60),(0,34)];d.polygon([((X+(a if tail=='l' else w-a))*q,(pad+b)*q) for a,b in P],fill=body+(255,))
  for i,l in enumerate(lines): dtext(d,(X+pay)*q,(pad+h/2+(i-(len(lines)-1)/2)*L+fs*.34)*q,l,fs*q,ink+(255,))
  o=np.array(im)[...,[2,1,0,3]];e=solid(o,tuple(int(v*.62+(30 if sum(body)<200 else 0)) for v in body[::-1]))
  return dict(f=T(o),e=T(e),s=T(shadow(cv2.resize(o,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))),q=q,w=w,h=h)
def yazi(t,s,renk=(255,255,255)):
  f=fnt('Anton',s*2);b=f.getbbox(t);im=Image.new('RGBA',(b[2]-b[0]+16,b[3]-b[1]+16),renk+(0,));ImageDraw.Draw(im).text((8-b[0],8-b[1]),t,font=f,fill=renk+(255,));o=np.array(im)[...,[2,1,0,3]];x=T(o);x.W=o.shape[1]/2;x.H=o.shape[0]/2;return x
_so=f'/tmp/_top_{os.getuid()}.so'
if not os.path.exists(_so): subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',_so+str(os.getpid()),HERE+'/top.c','-lm'],check=True);os.replace(_so+str(os.getpid()),_so)
_lib=ctypes.CDLL(_so)
def toplar(fr,a):
  a=np.ascontiguousarray(a,np.float32);_lib.ciz(fr.ctypes.data_as(ctypes.c_void_p),fr.shape[1],fr.shape[0],a.ctypes.data_as(ctypes.c_void_p),len(a))
