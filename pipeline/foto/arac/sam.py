"""Karisik fonlu fotograftan malzeme kesimi (SAM vit_b, islemci). pip install onnxruntime opencv-python-headless
python3 arac/sam.py foto.jpg kutuphane/ad.png x0,y0,x1,y1 [ic_nokta_x,y ...]
Kutu: malzemeyi saran dikdortgen (piksel). Ic nokta: kesin malzeme olan yer (istege bagli). Kucukse sonra up.py ile buyut."""
import os,sys,urllib.request,cv2,numpy as np,onnxruntime as ort
D=os.environ.get('SAMD',os.path.expanduser('~/sam'));os.makedirs(D,exist_ok=True);U='https://github.com/danielgatis/rembg/releases/download/v0.0.0/vit_b-%s-quant.onnx'
for a,b in(('encoder','enc'),('decoder','dec')):
  if not os.path.exists(f'{D}/{b}.onnx'): urllib.request.urlretrieve(U%a,f'{D}/{b}.onnx')
im=cv2.imread(sys.argv[1]);k=min(1,2600/max(im.shape[:2]));im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else im
kt=[float(v)*k for v in sys.argv[3].split(',')];pt=[[float(v)*k for v in p.split(',')] for p in sys.argv[4:]]
H,W=im.shape[:2];s=1024/max(H,W);r=cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2RGB),None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype(np.float32)
e=ort.InferenceSession(D+'/enc.onnx');d=ort.InferenceSession(D+'/dec.onnx');i=e.get_inputs()[0]
if len(i.shape)==3: emb=e.run(None,{i.name:r})[0]
else: x=(r-[123.675,116.28,103.53])/[58.395,57.12,57.375];x=np.pad(x,((0,1024-x.shape[0]),(0,1024-x.shape[1]),(0,0)));emb=e.run(None,{i.name:x.transpose(2,0,1)[None].astype(np.float32)})[0]
c=np.array(pt+[kt[:2],kt[2:]],np.float32)*s;l=np.array([1]*len(pt)+[2,3],np.float32);low=np.zeros((1,1,256,256),np.float32);hm=0
for _ in range(2): m,sc,low=d.run(None,dict(image_embeddings=emb,point_coords=c[None],point_labels=l[None],mask_input=low,has_mask_input=np.array([hm],np.float32),orig_im_size=np.array([H,W],np.float32)));q=int(sc[0].argmax());low=low[:,q:q+1];hm=1
B=int(np.ceil(1024/s));u=cv2.resize(cv2.GaussianBlur(low[0,0],(0,0),.7),(B,B),interpolation=cv2.INTER_CUBIC)[:H,:W];a=np.clip((u-.6)*.45+.5,0,1)
n,lb,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8));a=a*cv2.dilate((lb==1+st[1:,4].argmax()).astype(np.uint8),np.ones((7,7)));y,x=np.where(a>.03)
o=np.dstack([im,(a*255).astype(np.uint8)])[y.min():y.max()+1,x.min():x.max()+1];cv2.imwrite(sys.argv[2],o);print(sys.argv[2],o.shape,'skor',round(float(sc[0,q]),3))
