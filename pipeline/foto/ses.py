"""Efekt + muzik yatagi (gercek kayitlar, sesler/). python3 ses.py tarif.json sc.json cikti.wav"""
import json,os,subprocess,sys
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','sesler')+'/'
_m=S+'muzik_wellness.wav'
if not os.path.exists(_m): subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'muzik.py'),_m],check=True)
TR=json.load(open(sys.argv[1]));ML=TR['malzemeler'];nI=len(ML);nK=len(TR['kapanis'])
SC=json.load(open(sys.argv[2]));D=SC[-1][1];s=[a for a,_ in SC];sv,ck,ss,oz,kp,ky=s[2+nI],s[3+nI],s[4+nI],s[5+nI],s[6+nI:6+nI+nK],s[-1]
C=[('swoosh.wav',s[1]-.1,.5),('fokur.mp3',s[1]+.2,.55)]
for i,m in enumerate(ML):
  a,b=SC[2+i];k=a+min(1.24,.5*(b-a));C.append(('swoosh.wav',a-.1,.45));o=m['olay']
  if o=='yaprak': C.append(('dokme.mp3',a+.2,.3))
  if o=='yagmur': C+=[('plop.mp3' if j%2 else 'pop.mp3',a+.16+.07*j,.4) for j in range(6)]
  if o=='dilim': C.append(('kapak.mp3',a+.4,.55))
  if o=='bol': C+=[('plop.mp3',a+.2,.55),('kapak.mp3',a+.43,.6)]
  if o=='dogra': C+=[('kapak.mp3',a+.33+.17*j,.5) for j in range(4)]
  C+=[('swoosh.wav',k-.12,.3)]+[('plop.mp3' if j%2 else 'pop.mp3',k+.12+.085*j,.36) for j in range(len(m['dusen']))]+[('pop.mp3',k+.60,.75),('pop.mp3',k+.80,.45)]
C+=[('dokme_kavanoz.mp3',sv+.05,.85),('calkalama.wav',ck+.05,.42),('swoosh.wav',ck-.1,.4),('fokur.mp3',ck+(ss-ck)*.7,.4),('buz.mp3',ss+.2,.35),('kadeh.mp3',ss+.45,.35),('swoosh.wav',oz-.1,.28)]+[('pop.mp3',oz+.32+.26*j,.6) for j in range(len(TR['ozet']))]
for a in kp: C+=[('swoosh.wav',a-.1,.25),('pop.mp3',a+.28,.45)]
C.append(('pop.mp3',ky+.15,.55))
uz={'calkalama.wav':max(.6,ss-ck-.2),'dokme_kavanoz.mp3':1.8,'dokme.mp3':.9,'kapak.mp3':.35}
i=['-stream_loop','-1','-i',S+TR.get('muzik','muzik_wellness.wav')];f=[f'[0:a]atrim=0:{D},loudnorm=I=-23:TP=-6,afade=t=out:st={D-1}:d=1,aformat=sample_rates=48000:channel_layouts=stereo[m]']
for j,(n,t,v) in enumerate(C): L=uz.get(n,2.2);i+=['-i',S+n];f.append(f'[{j+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{L:.2f},afade=t=out:st={L-.15:.2f}:d=0.15,volume={v},adelay={int(max(0,t)*1000)}:all=1[c{j}]')
f.append('[m]'+''.join(f'[c{j}]' for j in range(len(C)))+f'amix=inputs={len(C)+1}:normalize=0:duration=first,loudnorm=I=-16:TP=-2,aresample=48000,alimiter=limit=0.70:level=0[a]')
subprocess.run(['ffmpeg','-y','-loglevel','error']+i+['-filter_complex',';'.join(f),'-map','[a]','-t',str(D),sys.argv[3]],check=True)
