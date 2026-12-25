"""BALON ANIMASYONU (Enes, 25 Aralik 2026: sayfa artik bu tarzla yapiliyor). Sohbet acilir, kanca balonu ekrandan kopar, balonlardan
3 boyutlu bardak kurulur, malzeme balonlari icine dokulur, karisir, neden/sinir anlatilir, sohbete donulur.
Kullanim:  REEL_SC=<ad>_sc.json python3 balon.py <tarif>.json cikti.mp4        (REEL_SC yoksa json'daki "sc")
           python3 balon.py <tarif>.json --kare kareler.png 0.5 4.2 9           (kontrol kareleri)
Sahne sirasi: kanca, adimlar..., karistir, neden..., sinir, son  (sahne sayisi = 4 + adim + neden). Yaninda <cikti>_ses.wav (muzik+efekt) cikar."""
import tempfile
from motor import *
import motor
CF=json.load(open(sys.argv[1]));SC=json.load(open(os.environ['REEL_SC'])) if os.environ.get('REEL_SC') else CF['sc']
AD=CF['adimlar'];NE=CF['neden'];nA=len(AD);nN=len(NE)
assert len(SC)==4+nA+nN,f'sahne sayisi {4+nA+nN} olmali, {len(SC)} geldi'
DUR=SC[-1][1];NF=int(round(DUR*FPS));s0=[a for a,_ in SC]
tHOOK=s0[1];tST=s0[1+nA];tNE=s0[2+nA];tSI=s0[2+nA+nN];tSON=s0[3+nA+nN]
LO=max(1.5,min(tHOOK-1.6,2.0))            # isiklarin sondugu an
REPO=os.path.dirname(os.path.dirname(HERE))
CX,YB,GH,RB,RT=540.,1500.,560.,196.,250.
# --- sohbet
def dizilim(L,y,fs=56):
  o=[]
  for yon,ln in L:
    b=balon(ln,'b' if yon=='l' else 'k',fs,yon);x=44+b['w']/2 if yon=='l' else 1036-b['w']/2;o.append((b,x,y+b['h']/2));y+=b['h']+26
  return o
CH=dizilim(CF['sohbet'],400,62);KB=CF['kanca_balonu'];SON=dizilim(CF['son'],520,68)
def ust():
  im=Image.new('RGBA',(PW*2,230*2),(22,48,31,255));d=ImageDraw.Draw(im);lg=Image.open(REPO+'/marka/profil_8.png').convert('RGBA').resize((240,240),Image.LANCZOS);m=Image.new('L',(240,240));ImageDraw.Draw(m).ellipse([0,0,239,239],fill=255)
  im.paste(lg,(150,170),m);d.line([(100,260),(64,290),(100,320)],fill=(255,255,255),width=9,joint='curve');dtext(d,430,290,'Sağlıklı İçecekler',92,(255,255,255));dtext(d,430,374,'çevrimiçi',62,(200,245,96));return T(np.array(im)[...,[2,1,0,3]])
UST=ust()
# --- bardak tuglalari
rg=np.random.default_rng(4);TB=[balon([w],c,50,None,2,30,40) for w in CF['tugla'] for c in('b','n','k')];BR=[]
bh=62.
for r in range(int(GH//bh)+1):
  Rc=(RB+(RT-RB)*(r*bh/GH))+24;th=rg.uniform(0,6);k=[];tot=0;C=2*pi*Rc
  while tot<C-70:
    i=int(rg.integers(len(TB)));w=TB[i]['w']*(bh-7)/TB[i]['h']
    if w<185 and (not k or k[-1][0]!=i): k.append((i,w));tot+=w
  f=C/tot;a=th
  for i,w in k: am=a+w*f/2/Rc;BR.append((i,am,Rc,YB-bh*(r+.5)+14,w*f-7,r));a+=w*f/Rc
for a in np.arange(0,2*pi,2*pi/7): BR.append((int(rg.integers(len(TB))),float(a),None,YB+16,150,0))
BJ=[(rg.uniform(-420,420),rg.uniform(330,1250),rg.uniform(-1,1),rg.uniform(-1,1),rg.uniform(0,.2)) for _ in BR]
# --- taneler
RR=15.5;KAP=int(pi*((RB+RT)/2)**2*GH*.60/(4/3*pi*RR**3));ADB=[balon(a['balon'],a['renk'],66) for a in AD]
def dokme(i):
  a,b=SC[1+i];t0=a+(1.0 if i==0 else .42);return t0,max(t0+.6,b-.12)
em=[];GRP=[];RAD=[]
for i,a in enumerate(AD):
  t0,t1=dokme(i);se=a['tur']=='serp';n=260 if se else int(KAP*a['miktar']*.93);r=7.5 if se else RR
  em.append(f"{int(t0*FPS)} {int(t1*FPS)} {n} {r} {CX} {760 if se else 742} {0} {150 if se else 74}");GRP+=[i]*n;RAD+=[r]*n
GRP=np.array(GRP);RAD=np.array(RAD,np.float32)*np.float32(.80+.42*((np.arange(len(RAD))*7919%1000)/1000));NT=len(GRP);COL=np.array([a['tane'][::-1] for a in AD],np.float32)[GRP]*rg.uniform(.92,1.06,(NT,1)).astype(np.float32)
MIX=np.array(CF['karisim'][::-1],np.float32)
girdi=f"{NF} {len(em)} {int((tST+.25)*FPS)} {int((tNE-.1)*FPS)} {CX} {YB} {GH} {RB} {RT}\n"+"\n".join(em)
import hashlib
_h=hashlib.md5((girdi+open(HERE+'/sim.c').read()).encode()).hexdigest()[:10];SF=f'/tmp/_sim_{_h}.bin'
if not os.path.exists(SF):
  x=f'/tmp/_sim_{os.getpid()}';subprocess.run(['gcc','-O3','-march=native','-ffast-math','-o',x,HERE+'/sim.c','-lm'],check=True);subprocess.run([x,x+'.bin'],input=girdi.encode(),check=True);os.replace(x+'.bin',SF)
PZ=np.memmap(SF,np.float32,'r',shape=(NF,NT,3))
SEL=rg.random(NT)<np.where(np.array([a['tur']=='serp' for a in AD])[GRP],.8,.17);RNG=rg.uniform(0,2*pi,NT);RNY=rg.uniform(-1,1,NT);RNR=rg.uniform(.9,1.15,NT)
KAS=balon([CF['karistir']],'n',64);NW=[yazi(n['kelime'],250,(200,245,96)) for n in NE];NB=[balon(n['balon'],'b',58) for n in NE];SB=[balon(l,r,66) for r,l in CF['sinir']]
HC=Cam(540,960,0,1)
def kamera(t):
  K=[(0,(540,960,0,1,0,0,0)),(.55,1.0,(540,800,120,1.10,-.13,.07,.012),out),(LO,1.0,(540,1030,0,1.08,-.5,.16,0),io),(tHOOK-.1,tST-tHOOK,(540,1030,0,1.13,.55,.22,0),io),(tST,tNE-tST,(540,1060,0,1.2,1.5,.34,0),io),
   (tNE,.8,(540,960,0,1.04,1.75,.14,0),io),(tNE+.8,max(1,tSI-tNE-.8),(540,960,0,1.06,2.35,.10,0),lambda x:cl(x)),(tSI,1.2,(540,960,0,1.0,2.6,.14,0),io),(tSON-.05,.75,(540,960,0,1,2*pi,0,0),io)]
  v=kf(t,[(0,K[0][1])]+K[1:]);sx=sy=0
  for a,g in[(LO+.02,12)]+[(s0[2+nA+i]+.05,9) for i in range(nN)]+[(tSI+.05,10),(tSI+max(1.2,(tSON-tSI)*.5),16)]:
    if t>=a: d=g*exp(-(t-a)*9);sx+=d*sin((t-a)*70);sy+=d*cos((t-a)*83)
  return Cam(*v,ox=sx,oy=sy)
RG=[(LO,1.0)]+[(dokme(i)[0],.5) for i in range(nA)]+[(tST+.2,.8)]+[(s0[2+nA+i]+.05,.7) for i in range(nN)]+[(tSI+max(1.2,(tSON-tSI)*.5),1.)]
def hb(L,b,x,y,s,al=1,ry=0,rz=0,rx=0,z=0): slab(L,HC,b,(x,y,z,rx,ry,rz,s,al),18)
def render(t,fi=None):
  cam=kamera(t);dark=cl((t-LO)/.7)*1.
  if t>tSON+.25: dark=1-cl((t-tSON-.25)/.6)
  wz=-560*io((t-LO)/1.)*(1-io((t-tSON)/.7));rings=[((t-a)*1700+40,110+60*(t-a),s*exp(-(t-a)*1.9)) for a,s in RG if a<t<a+2.2]
  bc=Cam(cam.p[0],cam.p[1],0,1,0) ;ya=.10*sin(t*.5)*cl(t-LO)*(1-cl((t-tSON)/.6));bc=Cam(540,960,0,1.0+.05*sin(t*.4)*dark,ya,.03*dark,0,cam.o[0]-540,cam.o[1]-960) if t>LO else cam
  if t>LO: 
    k=io((t-LO)/1.) if t<tSON else 1-io((t-tSON)/.7)
  fr=bg(bc,wz,dark,rings,1.,(540,1000));L=[];hud=[]
  # acilis sohbeti
  if t<LO+.6:
    for i,(b,x,y) in enumerate(CH):
      z=ry=rx=0;s=1;px,py=x,y
      if i==KB: k=back((t-.45)/.7);z=420*k;px=x+(540-x)*k;py=y+(y*.0+20)*k;ry=(.28*sin(t*1.7+1))*cl(k);rx=-.10*cl(k)
      else: k=back((t-1.0-.10*i)/.6);z=150*max(0,k);ry=.16*sin(t*2+i)*cl(k);px=x+(-30 if i%2 else 30)*k
      g=inn((t-LO+.05)/.45);al=1-cl((t-LO-.25)/.15)
      if z>3 and dark<.3: q=b['s'];kk=1+z/2500;draw(fr,cam,q,quad(q.w*s*kk,q.h*s*kk,I3,(px+z*.10,py+z*.20,1)),.34*min(1,z/60)*(1-dark/.3),1)
      slab(L,cam,b,(px+(540-px)*g*.4,py+(950-py)*g*.5,z,rx+g*.8*(i%2*2-1),ry+g*1.0,g*.3*(1-i%3),s*(1-.45*g),al),20)
  # bardak
  arka=[];on=[]
  if LO+.1<t<tSON+1.0:
    for (i,am,R_,y,w,r),(jx,jy,ja,jb,jt) in zip(BR,BJ):
      t0=LO+.12+r*.045+jt;k=io((t-t0)/.62);e_=io((t-tSON+.05-.02*r)/.45)
      if t<LO+.12: continue
      if R_ is None: rot=R(pi/2,0,0);rot=np.array([[cos(am),0,sin(am)],[0,1,0],[-sin(am),0,cos(am)]])@rot;e=np.array([CX+118*sin(am),y,118*cos(am)]);rot=np.array([[cos(am+pi/2),0,sin(am+pi/2)],[0,1,0],[-sin(am+pi/2),0,cos(am+pi/2)]])@R(pi/2,0,0)
      else: rot=R(0,am,0);e=np.array([CX+R_*sin(am),y,R_*cos(am)])
      v=out((t-LO-.12)/.45);st=np.array([540+jx*(1+.4*v),jy,150+430*v*ja]);p=st+(e-st)*k;p[1]-=140*sin(pi*k)
      if k<1: rot=R(ja*(1-k)*2.4,jb*(1-k)*2.4,jb*(1-k))@rot
      if e_>0: p=p+np.array([sin(am)*900,-900+300*ja,cos(am)*900])*e_;rot=R(ja*e_*3,jb*e_*3,0)@rot
      nv=(cam.R@rot)[:,2];dep=float(cam.pr(p[None])[1][0]);yon=nv[2] if R_ else -1
      if R_ and yon<0 and k>=.98: rot=rot@R(0,pi,0)
      a=cl((t-LO-.12)/.12)*(1-cl((e_-.6)/.4));dolu=k*(1-e_)
      if R_ and yon>-.05: a*=1-dolu*(.80-.30*(1-cl(abs(yon)*1.5)))
      sh=min(1,.62+.38*abs(nv[2])-.16*nv[0]);b=TB[i]
      kayit=(dep,b,w*b['f'].w/b['q']/b['w'],(bh-7),rot,tuple(p),a,sh,0 if dep>900 else min(8,(900-dep)/50),7 if (R_ and yon<-.05) or k<1 else 0)
      (on if (R_ and yon>-.05 and k>=.98) else arka).append(kayit)
  flush(fr,arka+[l for l in L],cam);L=[]
  # taneler
  if s0[1]<t<tSON+.45:
    f=min(NF-1,max(0,int(t*FPS)));u=t*FPS-f;P=np.array(PZ[f]);P2=np.array(PZ[min(NF-1,f+1)]);gz=P[:,1]>-9000;P=np.where((P2[:,1:2]>-9000)&gz[:,None],P+(P2-P)*u,P)
    mk=io((t-tST-.4)/max(.8,tNE-tST-.6))*.85*max(1-io((t-tNE+.1)/.5),io((t-tSI)/.6));C=COL*(1-mk)+MIX*mk;al=np.ones(NT,np.float32);gl=np.zeros(NT,np.float32);rr=RAD.copy();C=C.copy()
    for i,n in enumerate(NE):
      a=s0[2+nA+i];b=s0[3+nA+i];k=io((t-a)/.6)*(1-io((t-b+.12)/.5))
      if k<=0: continue
      G_=GRP==n['grup'];C[~G_]+=(np.float32([44,66,36])-C[~G_])*np.float32(.86*k);gl[G_]=k;m=G_&SEL;an=RNG[m]+t*1.15;ra=430*RNR[m];hd=np.stack([CX+ra*np.sin(an),1180+RNY[m]*150+60*np.sin(an*2+i),ra*np.cos(an)],1);P[m]+=(hd-P[m])*np.float32(k);rr[m]*=1+.35*k*(rr[m]>10)+1.1*k*(rr[m]<10)
    if t>tSON-.05: e_=(t-tSON+.05);P[:,1]+=-900*e_*e_*2;P[:,0]+=(P[:,0]-CX)*e_*4;rr=rr*(1-io(e_/.45))
    q,Z=cam.pr(P[gz]);o=np.argsort(-Z);sc=F/Z;A=np.concatenate([(cam.o[0]+q[:,0]*sc)[:,None],(cam.o[1]+q[:,1]*sc)[:,None],(rr[gz]*sc)[:,None],C[gz],al[gz][:,None],gl[gz][:,None]],1)[o];A=A[Z[o]>200];toplar(fr,A)
  # karistirma cubugu
  if tST-.1<t<tNE+.3:
    k=back((t-tST+.05)/.45)*(1-inn((t-tNE+.15)/.35));an=t*7.5;p=np.array([CX+95*sin(an),1010-900*(1-k),95*cos(an)]);cr=np.linalg.inv(cam.R);rot=cr@R(0,0,-pi/2+.10*sin(an));slab(L,cam,KAS,(0,0,0,0,0,0,1,1),16);d_=list(L.pop());d_[0]=float(cam.pr(p[None])[1][0]);d_[4]=rot;d_[5]=tuple(p);d_[7]=1;L.append(tuple(d_))
  on+=L;flush(fr,on,cam);L=[]
  # malzeme balonlari
  for i,a in enumerate(AD):
    x0,x1=SC[1+i];b=ADB[i];d0,d1=dokme(i)
    if not x0-.05<t<x1+.35: continue
    k=back((t-x0+(-.25 if i==0 else .05))/.45);g=inn((t-x1+.02)/.3);yan=1 if i%2==0 else -1;ti=io((t-d0+.38)/.4)
    if a['tur']=='serp': hb(L,b,540+yan*1100*(1-k)-yan*1100*g+10*sin(t*46)*ti,560+22*abs(sin(t*23))*ti,1.12,1,.10*sin(t*5),(.10*sin(t*31))*ti)
    else:
      W=b['w']*1.12;h2=b['h']*1.12;an=.42*ti;px=540+yan*(W/2-70)*cos(an)*ti;py=430+80*ti+ (0);hb(L,b,px+yan*1100*(1-k)+yan*1200*g,py+0*g,1.12,1,-.12*yan*(1-ti),-yan*an)
      if d0<t<d1+.1: pass
  flush(fr,L,HC);L=[]
  # neden
  for i in range(nN):
    a=s0[2+nA+i];b=s0[3+nA+i]
    if a-.05<t<b+.12:
      k=out((t-a+.05)/.3);g=cl((t-b+.1)/.2);w=NW[i];s=(2.0-k);draw(fr,HC,w,quad(w.W*s,w.H*s,R(0,.16*sin((t-a)*1.6),0),(540,360-200*g*g,60)),cl((t-a+.05)/.1)*(1-g));q=back((t-a-.28)/.4)
      if t>a+.28: hb(L,NB[i],540,610,1.05*max(.05,q),1-g,.12*sin(t*2),0)
  # sinir
  if tSI<t<tSON+.2:
    g=cl((t-tSON+.05)/.2)
    for i,b in enumerate(SB):
      a=tSI+.05+i*max(1.2,(tSON-tSI)*.5)
      if t>a: k=out((t-a)/.26);s=(1.0 if i==0 else 1.32);hb(L,b,540,(400,650)[i] if i<2 else 940,s*(2.2-1.2*k),cl((t-a)/.08)*(1-g),.10*sin(t*1.8+i),0)
  flush(fr,L,HC);L=[]
  # kapanis sohbeti
  if t>tSON+.45:
    for i,(b,x,y) in enumerate(SON):
      a=tSON+.5+i*.62
      if t>a: k=back((t-a)/.38);hb(L,b,x,y+40*(1-cl(k)),max(.05,.6+.4*k),cl((t-a)/.1),0,0)
    flush(fr,L,HC)
  bar=io((t-LO+.1)/.5)*(1-io((t-tSON-.35)/.5))
  if bar<1: draw(fr,HC,UST,quad(PW,230,I3,(540,115-260*bar,0)))
  return fr
I3=np.eye(3)
HIZ=[(LO-.1,LO+1.3),(tST,tNE),(tSI,tSI+.25),(tSON-.1,tSON+.7)]+[(s0[1+i]-.1,s0[1+i]+.3) for i in range(nA+1)]+[(s0[2+nA+i]-.05,s0[2+nA+i]+.3) for i in range(nN)]
def frame(i):
  t=i/FPS
  if any(a<=t<=b for a,b in HIZ):
    acc=None
    for s in range(4): f=render(t+s/4*.5/FPS).astype(np.uint16);acc=f if acc is None else cv2.add(acc,f)
    return cv2.convertScaleAbs(acc,alpha=.25)
  return render(t)
def ses(out):
  C=[('swoosh',LO-.12,.55),('pop',.45,.6),('buz',LO+.55,.45)]
  for i,a in enumerate(AD):
    x=SC[1+i][0];d0,d1=dokme(i);C+=[('pop',x+.22 if i==0 else x,.6)]+([('dokme',d0-.05,.8)] if a['tur']=='dok' else [('fokur',d0,.35)])
  C+=[('swoosh',tST-.1,.4),('calkalama',tST+.3,.30)]+[('swoosh',s0[2+nA+i]-.1,.35) for i in range(nN)]+[('pop',s0[2+nA+i]+.3,.6) for i in range(nN)]+[('pop',tSI+.05,.6),('plop',tSI+max(1.2,(tSON-tSI)*.5),.7),('swoosh',tSON-.12,.55)]+[('pop',tSON+.5+i*.62,.7) for i in range(len(SON))]
  inp=['-stream_loop','-1','-i',REPO+'/sesler/muzik.mp3'];fl=[f"[0:a]atrim=0:{DUR},volume=0.32,afade=t=out:st={DUR-1}:d=1,aformat=sample_rates=48000:channel_layouts=stereo[m]"];kes={'calkalama':tNE-tST-.4,'dokme':2.2}
  for j,(n,t,v) in enumerate(C):
    p=[x for x in(f'{REPO}/sesler/{n}.wav',f'{REPO}/sesler/{n}.mp3') if os.path.exists(x)]
    p=p[0];inp+=['-i',p];l=kes.get(n,3);fl.append(f"[{j+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{l:.2f},afade=t=out:st={max(.05,l-.2):.2f}:d=0.2,volume={v},adelay={int(max(0,t)*1000)}:all=1[c{j}]")
  fl.append('[m]'+''.join(f'[c{j}]' for j in range(len(C)))+f"amix=inputs={len(C)+1}:normalize=0:duration=first,loudnorm=I=-16:TP=-2,aresample=48000,alimiter=limit=0.79:level=0[a]")
  subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fl),'-map','[a]','-t',str(DUR),out],check=True)
if __name__=='__main__':
  if sys.argv[2]=='--kare':
    cv2.imwrite(sys.argv[3],np.hstack([cv2.resize(frame(round(float(t)*FPS)),None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA) for t in sys.argv[4:]]))
  elif sys.argv[2]=='--parca':
    a,b,p=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','20','-preset','veryfast','-threads','1',p],stdin=subprocess.PIPE)
    for i in range(a,b): ff.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
    ff.stdin.close();assert ff.wait()==0
  else:
    o=sys.argv[2];w=tempfile.mkdtemp();n=os.cpu_count() or 2;e=[NF*i//n for i in range(n+1)];render(0)
    ps=[subprocess.Popen([sys.executable,os.path.abspath(__file__),sys.argv[1],'--parca',str(e[i]),str(e[i+1]),f'{w}/{i}.mp4']) for i in range(n)];assert all(p.wait()==0 for p in ps)
    open(w+'/l.txt','w').write(''.join(f"file '{w}/{i}.mp4'\n" for i in range(n)));sw=os.path.splitext(o)[0]+'_ses.wav';ses(sw)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',w+'/l.txt','-i',sw,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True);print('ok',o,DUR)
