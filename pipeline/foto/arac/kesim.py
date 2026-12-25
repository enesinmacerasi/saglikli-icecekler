"""Beyaz fonlu tek meyve fotografindan seffaf, 4x buyutulmus kesim.
python3 arac/kesim.py girdi.jpg kutuphane/ad.png [isik_kazanci=1.0] [dondur_derece=0]
Beyaz fon degilse: once arac/sam.py ile maske cikar (REHBER.txt)."""
import os,sys,subprocess,cv2,numpy as np
g,c=sys.argv[1:3];kz=float(sys.argv[3]) if len(sys.argv)>3 else 1.;dn=float(sys.argv[4]) if len(sys.argv)>4 else 0
im=cv2.imread(g);im=cv2.copyMakeBorder(im,12,12,12,12,cv2.BORDER_CONSTANT,value=(255,255,255))
if max(im.shape[:2])>1400: k=1400/max(im.shape[:2]);im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
z=np.zeros((im.shape[0]+2,im.shape[1]+2),np.uint8);cv2.floodFill(im.copy(),z,(0,0),0,(7,7,7),(7,7,7),4|(255<<8)|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE)
m=(z[1:-1,1:-1]==0).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));n,l,s,_=cv2.connectedComponentsWithStats(m);m=(l==1+s[1:,4].argmax()).astype(np.uint8)
m=(cv2.GaussianBlur(m*255.,(0,0),3)>140).astype(np.uint8);m=cv2.erode(m,np.ones((3,3)),iterations=1)          # tirtikli kenari yumusat
ic=cv2.erode(m,np.ones((3,3)),iterations=2);dol=cv2.inpaint(im,((1-ic)*255)&(cv2.dilate(m,np.ones((9,9)))*255),4,cv2.INPAINT_TELEA);dol[cv2.dilate(m,np.ones((9,9)))==0]=dol[ic>0].mean(0)
if max(im.shape[:2])<700:
  cv2.imwrite('/tmp/_k.png',dol);r=subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'up.py'),'/tmp/_k.png','/tmp/_k4.png'])
  b=cv2.imread('/tmp/_k4.png') if r.returncode==0 else cv2.resize(dol,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
else: b=dol
a=cv2.resize(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6),(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC);a=(np.clip((a-.5)*6+.5,0,1)*255).astype(np.uint8)
f=np.clip((b/255.)**(1/kz),0,1);o=np.dstack([(f*255).astype(np.uint8),a])
if dn: h,w=a.shape;q=int(np.hypot(h,w));M=cv2.getRotationMatrix2D((w/2,h/2),dn,1);M[:,2]+=[(q-w)/2,(q-h)/2];o=cv2.warpAffine(o,M,(q,q),flags=cv2.INTER_CUBIC)
y,x=np.where(o[...,3]>8);o=o[y.min():y.max()+1,x.min():x.max()+1];k=min(1,1100/max(o.shape[:2]));o=cv2.resize(o,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);cv2.imwrite(c,o);print(c,o.shape)
