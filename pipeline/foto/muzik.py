"""Ozgun wellness-hareketli fon muzigi (tamamen sentez, telif yok). python3 muzik.py cikti.wav [ton_kaydirma] [tempo]
Kalimba arpeji + naylon gitar + yumusak ped + dort vurus hafif davul + shaker. 16 olcu, basa sarilabilir."""
import sys,numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
SR=48000;ton=int(sys.argv[2]) if len(sys.argv)>2 else 0;BPM=float(sys.argv[3]) if len(sys.argv)>3 else 112
B=60/BPM;BAR=4*B;N=int(16*BAR*SR);rg=np.random.default_rng(7);W=int(3*SR)
hz=lambda m:440*2**((m+ton-69)/12)
kn={k:np.zeros((N+W,2)) for k in('kal','git','ped','bas','dav','sk')}
def koy(k,t,s,v=1,pan=0.): i=int(t*SR);s=s[:N+W-i];kn[k][i:i+len(s),0]+=s*v*np.cos((pan+1)*np.pi/4);kn[k][i:i+len(s),1]+=s*v*np.sin((pan+1)*np.pi/4)
def flt(x,f,tip): return sosfilt(butter(2,f,tip,fs=SR,output='sos'),x)
def kalimba(m,d=1.5):
  t=np.arange(int(d*SR))/SR;f=hz(m);a=np.minimum(1,t/.002);return a*(np.sin(2*np.pi*f*t)*np.exp(-t*3.4)+.28*np.sin(2*np.pi*f*2.0*t)*np.exp(-t*6)+.16*np.sin(2*np.pi*f*5.42*t)*np.exp(-t*22))
def gitar(m,d=1.4):
  P=SR/hz(m);n=int(P);b=flt(rg.uniform(-1,1,n*3),4800,'low')[-n:];o=np.empty(int(d*SR));o[:n]=b
  for i in range(n,len(o),n-1):
    e=min(n-1,len(o)-i);s=o[i-n:i-n+e+1];o[i:i+e]=.497*(s[:e]+s[1:e+1])
  return o/max(1e-6,abs(o).max())*np.exp(-np.arange(len(o))/SR*1.2)
def ped(ms,d):
  t=np.arange(int(d*SR))/SR;x=0
  for m in ms:
    for c in(-.05,.05): f=hz(m+c);x=x+sum(np.sin(2*np.pi*f*h*t+rg.uniform(0,6))/h**1.8 for h in(1,2,3,4))
  return x*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5).clip(0)
def kick(): t=np.arange(int(.3*SR))/SR;return np.sin(2*np.pi*(48*t+5.5*(1-np.exp(-t*28))))*np.exp(-t*13)
def sik(): t=np.arange(int(.16*SR))/SR;return flt(rg.normal(0,1,len(t)),[1500,3600],'band')*(np.exp(-t*42)+.5*np.exp(-abs(t-.012)*260))
def shk(u): t=np.arange(int(.07*SR))/SR;return flt(rg.normal(0,1,len(t)),6500,'high')*np.minimum(1,t/.012)*np.exp(-t*(52 if u else 80))
AK=[(48,[64,67,71,74]),(45,[64,67,72,76]),(41,[65,69,72,76]),(43,[62,67,71,74])]   # Cmaj9 Am7 Fmaj7 G
PEN=[72,74,76,79,81,84];EZ=[(0,4),(1.5,3),(2.5,2),(3,3)],[(0,2),(1,3),(2.5,4),(3.5,5)],[(0,4),(1.5,2),(2,1),(3,2)],[(0,3),(1.5,1),(2.5,0)]
for b in range(16):
  t0=b*BAR;ko,ak=AK[b%4];koy('ped',t0-.0,ped([m-12 for m in ak[:3]]+[ak[3]],BAR+.5),.045)
  for j,k in enumerate((0,2,1,3,2,1,3,2)): koy('git',t0+j*B/2+.008*(j%2),gitar(ak[k]-(12 if k==0 else 0)),.26*(1 if j%2==0 else .72),-.35)
  for q,n in EZ[b%4] if b>=2 or b%2==0 else []: koy('kal',t0+q*B,kalimba(PEN[n]),.40,.3)
  if b%4==3:
    for q in range(4): koy('kal',t0+3*B+q*B/4,kalimba(PEN[2+q]),.13,.5)
  for q,L in((0,1.4),(1.5,.45),(2.5,1.2)): t=np.arange(int(L*B*SR))/SR;f=hz(ko-(0 if ko<44 else 12));koy('bas',t0+q*B,(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.minimum(1,t/.008)*np.exp(-t*1.8)*np.minimum(1,(t[-1]-t)/.03),.30)
  for q in range(4): koy('dav',t0+q*B,kick(),.42)
  for q in(1,3): koy('dav',t0+q*B,sik(),.30,.1)
  for q in range(16): koy('sk',t0+q*B/4+(.012 if q%2 else 0),shk(q%4==2),(.30 if q%4==2 else .15),.35)
tt=np.arange(N+W)/SR;yan=1-.45*np.exp(-((tt%B)/.11));mx=sum(kn[k]*(yan[:,None] if k in('ped','bas') else 1) for k in kn)
g=kn['kal']*.9+kn['git']*.5+kn['ped']*.4+kn['dav']*.04;ir=rg.normal(0,1,(int(1.5*SR),2))*np.exp(-np.arange(int(1.5*SR))/SR*4.2)[:,None];ir=np.stack([flt(flt(ir[:,c],4800,'low'),300,'high') for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));mx=mx+.30*np.stack([fftconvolve(g[:,c],ir[:,c])[:N+W] for c in(0,1)],1)
o=mx[:N].copy();o[:W]+=mx[N:N+W]                                     # kuyrugu basa ekle: dikissiz dongu
o=np.stack([flt(o[:,c],32,'high') for c in(0,1)],1);o=o+.9*np.stack([flt(o[:,c],2400,'high') for c in(0,1)],1);o=np.tanh(o/abs(o).max()*1.5)*.8
import wave
with wave.open(sys.argv[1],'wb') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((o*32767).astype('<i2').tobytes())
