import onnxruntime as ort,numpy as np,cv2,pickle
im=cv2.cvtColor(cv2.imread('b.png'),cv2.COLOR_BGR2RGB);H,W=im.shape[:2]
e=ort.InferenceSession('enc.onnx');d=ort.InferenceSession('dec.onnx');print([(i.name,i.shape,i.type) for i in e.get_inputs()],[(i.name,i.shape) for i in d.get_inputs()])
s=1024/max(H,W);r=cv2.resize(im,None,fx=s,fy=s).astype(np.float32);inp=e.get_inputs()[0]
if len(inp.shape)==3: emb=e.run(None,{inp.name:r})[0]
else:
  x=(r-[123.675,116.28,103.53])/[58.395,57.12,57.375];x=np.pad(x,((0,1024-x.shape[0]),(0,1024-x.shape[1]),(0,0)));emb=e.run(None,{inp.name:x.transpose(2,0,1)[None].astype(np.float32)})[0]
Q=dict(elma=((0,565,250,780),[(110,640,1)]),kiwisol=((0,738,136,964),[(60,850,1)]),kiwitam=((105,685,330,810),[(230,720,1)]),kiwi=((132,752,363,934),[(245,840,1)]),lime=((543,650,792,812),[(690,690,1)]),salata=((580,725,792,920),[(720,820,1),(615,830,1)]),dilim1=((436,868,580,955),[(510,900,1)]),dilim2=((495,882,648,950),[(600,915,1)]),dilim3=((630,915,745,975),[(690,940,1)]),
yap1=((303,865,445,960),[(370,920,1)]),yap2=((378,838,497,920),[(440,880,1)]),yap3=((0,925,470,1024),[(200,985,1)]),yap4=((445,943,792,1018),[(570,980,1)]),yap5=((0,650,258,762),[(150,690,1)]),nane=((272,133,692,402),[(460,250,1),(400,270,1),(630,270,1)]),pipet=((497,108,645,398),[(575,230,1),(530,360,1)]),bardak=((222,323,580,864),[(400,600,1),(400,360,1)]))
M={}
for n,(b,p) in Q.items():
  c=np.array([[x,y] for x,y,_ in p]+[b[:2],b[2:]],np.float32)*s;l=np.array([q for *_,q in p]+[2,3],np.float32)
  low=np.zeros((1,1,256,256),np.float32);hm=0
  for it in range(2):
    m,sc,low=d.run(None,dict(image_embeddings=emb,point_coords=c[None],point_labels=l[None],mask_input=low,has_mask_input=np.array([hm],np.float32),orig_im_size=np.array([H,W],np.float32)));k=int(sc[0].argmax());low=low[:,k:k+1];hm=1
  M[n]=cv2.resize(low[0,0],(1024,1024),interpolation=cv2.INTER_CUBIC)[:H,:W];print(n,sc[0,k])
pickle.dump(M,open('M.pkl','wb'))
rg=np.random.default_rng(2);o=cv2.resize(im,None,fx=1.6,fy=1.6)[...,::-1].copy()
t=[]
for n,m in M.items():
  a=(cv2.resize(m,(o.shape[1],o.shape[0]))>0);v=np.full_like(im,(190,60,160));v[m>0]=im[m>0];x0,y0,x1,y1=Q[n][0];q=v[max(0,y0-10):y1+10,max(0,x0-10):x1+10];f=300/max(q.shape[:2]);q=cv2.resize(q,None,fx=f,fy=f);z=np.zeros((320,320,3),np.uint8);z[:q.shape[0],:q.shape[1]]=q;cv2.putText(z,n,(5,314),0,.7,(255,255,255),2);t.append(z)
while len(t)%6: t.append(np.zeros((320,320,3),np.uint8))
cv2.imwrite('masks.png',cv2.cvtColor(np.vstack([np.hstack(t[i:i+6]) for i in range(0,len(t),6)]),cv2.COLOR_RGB2BGR))
