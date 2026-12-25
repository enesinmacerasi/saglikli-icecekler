"""Izinli acik meyve arsivi (Fruits-360 original-size, Mihai Oltean, CC BY-SA 4.0): beyaz fonlu, doner tablada cekilmis 150 kadar tur.
python3 arac/arsiv.py liste                      -> turler
python3 arac/arsiv.py goster "Strawberry 3" o.png -> 14 acinin kucuk resmi (dosya adlariyla)
python3 arac/arsiv.py al "Strawberry 3" r0_0.jpg cikti.jpg"""
import os,subprocess,sys,cv2,numpy as np
D='/tmp/f360'
if not os.path.exists(D): subprocess.run(['git','clone','-q','--depth','1','--filter=blob:none','--no-checkout','https://github.com/fruits-360/fruits-360-original-size',D],check=True)
g=lambda *a:subprocess.run(['git','-C',D]+list(a),capture_output=True,check=True).stdout
if sys.argv[1]=='liste': print(g('ls-tree','-d','--name-only','HEAD','Training/').decode().replace('Training/','').replace('\n','; '))
elif sys.argv[1]=='al': open(sys.argv[4],'wb').write(g('show',f'HEAD:Training/{sys.argv[2]}/{sys.argv[3]}'))
else:
  L=g('ls-tree','--name-only','HEAD',f'Training/{sys.argv[2]}/').decode().split('\n')[:-1];o=[]
  for i in range(14): p=L[i*len(L)//14];im=cv2.imdecode(np.frombuffer(g('show','HEAD:'+p),np.uint8),1);k=200/max(im.shape[:2]);j=cv2.resize(im,None,fx=k,fy=k);z=np.full((225,200,3),255,np.uint8);z[:j.shape[0],:j.shape[1]]=j;cv2.putText(z,os.path.basename(p)+' %d'%max(im.shape[:2]),(2,220),0,.42,(0,0,0),1);o.append(z)
  cv2.imwrite(sys.argv[3],np.vstack([np.hstack(o[:7]),np.hstack(o[7:])]))
