"""Muz dilimi (cizim, foto degil; yalniz bardaga dusen KUCUK parca icin): python3 arac/muz_dilim.py kutuphane/muz_dilim.png"""
import cv2,numpy as np,sys
q=620;r=np.random.default_rng(4);y,x=np.mgrid[0:q,0:q].astype(np.float32);u=(x-q/2)/(q*.45);v=(y-q/2)/(q*.43);th=np.arctan2(v,u);R=np.hypot(u,v)*(1+.018*np.cos(5*th+.6)+.01*np.cos(3*th))
n=cv2.GaussianBlur(r.normal(0,1,(q,q)).astype(np.float32),(0,0),2.2);n/=n.std();ray=np.sin(th*46+n*1.2)*np.clip((R-.45)/.3,0,1)*np.clip((.95-R)/.2,0,1)
L=.97-.10*R**3-.055*np.exp(-((R-.42)/.05)**2)+.012*n+.012*ray;L-=.16*np.exp(-(np.clip(R-.88,0,1)/.04)**2)*(R>.88)*.5
c=np.float32([176,226,250])[None,None]*L[...,None];co=np.exp(-(R/(.30+.05*np.cos(3*th)))**4)[...,None];c=c*(1-co*.35)+np.float32([140,205,240])*co*.35
for k in range(3):
  for j in range(5): a=k*2.094+.5+r.uniform(-.25,.25);d=q*.45*(.08+.035*j);cv2.ellipse(c,(int(q/2+d*np.cos(a)),int(q/2+d*np.sin(a))),(9,4),np.degrees(a),0,360,(60,90,118),-1,cv2.LINE_AA)
c*=(1.05-.12*(u*.5+v*.5+.5))[...,None];c=cv2.GaussianBlur(c,(0,0),1);a=np.clip((1-R)*q*.45/2+.5,0,1)*255;cv2.imwrite(sys.argv[1],np.dstack([c.clip(0,255),a]).astype(np.uint8))
