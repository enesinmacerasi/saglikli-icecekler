import ncnn,numpy as np,cv2,sys,time
net=ncnn.Net();net.opt.num_threads=2;net.load_param('esr/models/realesrgan-x4plus.param');net.load_model('esr/models/realesrgan-x4plus.bin')
im=cv2.cvtColor(cv2.imread(sys.argv[1]),cv2.COLOR_BGR2RGB).astype(np.float32)/255;H,W=im.shape[:2];T=128;P=10;out=np.zeros((H*4,W*4,3),np.float32);p=np.pad(im,((P,P+T),(P,P+T),(0,0)),'reflect');t0=time.time();n=0
for y in range(0,H,T):
  for x in range(0,W,T):
    a=p[y:y+T+2*P,x:x+T+2*P].transpose(2,0,1).copy();ex=net.create_extractor();ex.input('data',ncnn.Mat(np.ascontiguousarray(a)));_,o=ex.extract('output');o=np.array(o).transpose(1,2,0)[P*4:-P*4,P*4:-P*4]
    h,w=min(T,H-y)*4,min(T,W-x)*4;out[y*4:y*4+h,x*4:x*4+w]=o[:h,:w];n+=1
    if n==1: print('ilk parca',time.time()-t0,flush=True)
cv2.imwrite(sys.argv[2],cv2.cvtColor((out.clip(0,1)*255).astype(np.uint8),cv2.COLOR_RGB2BGR));print('bitti',time.time()-t0,flush=True)
