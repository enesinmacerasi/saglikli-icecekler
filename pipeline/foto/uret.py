"""python3 uret.py tarif/<ad>.json [sc.json] cikti.mp4   -> cikti.mp4 (muzik+efekt, seslendirmesiz) ve cikti_ses.wav
sc verilmezse tarifteki 'sc' kullanilir. 2 cekirdekte ~8-12 dk: arka planda calistir, bitmesini bekle. Yarida kalirsa ayni komut kaldigi parcadan surer."""
import hashlib,json,os,subprocess,sys
H=os.path.dirname(os.path.abspath(__file__));tr=os.path.abspath(sys.argv[1]);o=os.path.abspath(sys.argv[-1]);sc=os.path.abspath(sys.argv[2]) if len(sys.argv)>3 else '/tmp/sc_'+os.path.basename(tr)
if len(sys.argv)<=3: json.dump(json.load(open(tr))['sc'],open(sc,'w'))
NF=round(json.load(open(sc))[-1][1]*30)
w='/tmp/foto_'+hashlib.md5((open(sc).read()+open(tr).read()+open(H+'/icecek.py').read()).encode()).hexdigest()[:10];os.makedirs(w,exist_ok=True);P=[(a,min(NF,a+150),f'{w}/{a:05d}.mp4') for a in range(0,NF,150)];env=dict(os.environ,REEL_SC=sc,TARIF=tr);n=os.cpu_count() or 2;q=[p for p in P if not os.path.exists(p[2])];run=[]
while q or run:
  while q and len(run)<n: a,b,p=q.pop(0);run.append((subprocess.Popen([sys.executable,H+'/icecek.py',str(a),str(b),p[:-4]+'.tmp.mp4'],env=env),p))
  x,p=run.pop(0);assert x.wait()==0,'parca hatasi '+p;os.rename(p[:-4]+'.tmp.mp4',p);print('parca tamam',p,flush=True)
open(w+'/l.txt','w').write(''.join(f"file '{p}'\n" for *_,p in P));wav=os.path.splitext(o)[0]+'_ses.wav';subprocess.run([sys.executable,H+'/ses.py',tr,sc,wav],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',w+'/l.txt','-i',wav,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True);print('BITTI',o)
