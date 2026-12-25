"""Efekt + muzik yatagi (gercek kayitlar, sesler/). python3 ses.py sc.json cikti.wav"""
import json,os,subprocess,sys
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','sesler')+'/'
SC=json.load(open(sys.argv[1]));D=SC[-1][1];s=[a for a,_ in SC];K=[a+min(1.24,.5*(b-a)) for a,b in SC[2:6]]
C=[('swoosh.wav',s[1]-.1,.5),('fokur.mp3',s[1]+.2,.55),('swoosh.wav',s[2]-.1,.5),('dokme.mp3',s[2]+.2,.3),('swoosh.wav',s[3]-.1,.45),('kapak.mp3',s[3]+.4,.55),('swoosh.wav',s[4]-.1,.45),('plop.mp3',s[4]+.2,.55),('kapak.mp3',s[4]+.43,.6),('swoosh.wav',s[5]-.1,.45)]
C+=[('kapak.mp3',s[5]+.33+.17*j,.5) for j in range(4)]
for k,n in zip(K,(7,4,4,4)): C+=[('swoosh.wav',k-.12,.3)]+[('plop.mp3' if j%2 else 'pop.mp3',k+.12+.085*j,.36) for j in range(n)]+[('pop.mp3',k+.60,.75),('pop.mp3',k+.80,.45)]
C+=[('dokme_kavanoz.mp3',s[6]+.05,.85),('calkalama.wav',s[7]+.05,.42),('swoosh.wav',s[7]-.1,.4),('fokur.mp3',s[7]+(s[8]-s[7])*.7,.4),('buz.mp3',s[8]+.2,.35),('kadeh.mp3',s[8]+.45,.35),('swoosh.wav',s[9]-.1,.28)]+[('pop.mp3',s[9]+.32+.26*j,.6) for j in range(3)]+[('swoosh.wav',s[10]-.1,.25),('swoosh.wav',s[11]-.2,.28),('pop.mp3',s[12]+.15,.55)]
uz={'calkalama.wav':max(.6,s[8]-s[7]-.2),'dokme_kavanoz.mp3':1.8,'dokme.mp3':.9,'kapak.mp3':.35}
i=['-stream_loop','-1','-i',S+'muzik.mp3'];f=[f'[0:a]atrim=0:{D},volume=0.34,afade=t=out:st={D-1}:d=1,aformat=sample_rates=48000:channel_layouts=stereo[m]']
for j,(n,t,v) in enumerate(C): L=uz.get(n,2.2);i+=['-i',S+n];f.append(f'[{j+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{L:.2f},afade=t=out:st={L-.15:.2f}:d=0.15,volume={v},adelay={int(max(0,t)*1000)}:all=1[c{j}]')
f.append('[m]'+''.join(f'[c{j}]' for j in range(len(C)))+f'amix=inputs={len(C)+1}:normalize=0:duration=first,loudnorm=I=-16:TP=-2,aresample=48000,alimiter=limit=0.70:level=0[a]')
subprocess.run(['ffmpeg','-y','-loglevel','error']+i+['-filter_complex',';'.join(f),'-map','[a]','-t',str(D),sys.argv[2]],check=True)
