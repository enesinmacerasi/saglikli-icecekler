"""Real-ESRGAN x4plus (ncnn, islemci) 4x buyutme: python3 up.py girdi.png cikti.png   (pip install ncnn; model ilk calismada iner)"""
import cv2,ncnn,numpy as np,os,sys,urllib.request,zipfile
E=os.environ.get('ESR',os.path.expanduser('~/esr'));P=E+'/models/realesrgan-x4plus'
if not os.path.exists(P+'.bin'):
  os.makedirs(E,exist_ok=True);urllib.request.urlretrieve('https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesrgan-ncnn-vulkan-20220424-ubuntu.zip',E+'/e.zip');z=zipfile.ZipFile(E+'/e.zip');[z.extract(n,E) for n in z.namelist() if 'x4plus.' in n]
net=ncnn.Net();net.opt.num_threads=2;net.load_param(P+'.param');net.load_model(P+'.bin')
im=cv2.cvtColor(cv2.imread(sys.argv[1]),cv2.COLOR_BGR2RGB).astype(np.float32)/255;H,W=im.shape[:2];T=128;B=10;out=np.zeros((H*4,W*4,3),np.float32);p=np.pad(im,((B,B+T),(B,B+T),(0,0)),'reflect')
for y in range(0,H,T):
  for x in range(0,W,T):
    a=p[y:y+T+2*B,x:x+T+2*B].transpose(2,0,1).copy();ex=net.create_extractor();ex.input('data',ncnn.Mat(np.ascontiguousarray(a)));_,o=ex.extract('output');o=np.array(o).transpose(1,2,0)[B*4:-B*4,B*4:-B*4];h,w=min(T,H-y)*4,min(T,W-x)*4;out[y*4:y*4+h,x*4:x*4+w]=o[:h,:w]
cv2.imwrite(sys.argv[2],cv2.cvtColor((out.clip(0,1)*255).astype(np.uint8),cv2.COLOR_RGB2BGR))
