"""bed.wav + gecis efektleri -> bed_sfx.wav (float). Tepe noktasi kesme anina oturur."""
import json,subprocess,numpy as np,soundfile as sf
SR=48000
def ld(f,af='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
sc=json.load(open('boston_sc.json')); cuts=[a for a,_ in sc[1:]]+[sc[-1][1]]
bed=ld('bed.wav'); fx=np.zeros_like(bed)
def koy(ad,t,gain):
    a=ld(f'sfx/{ad}.wav','highpass=f=140')          # dip gurultusu yok, telefonda duyulur
    m=np.convolve(np.abs(a).mean(1),np.ones(960)/960,'same'); p=int(m.argmax()); a=a/np.abs(a).max()*gain
    s=int(t*SR)-p; i=max(0,-s); n=min(len(a)-i,len(fx)-s-i)
    if n>0: fx[s+i:s+i+n]+=a[i:i+n]
sira=['whoosh_kisa','whoosh_orta','whoosh_bas_kisa']
for k,t in enumerate(cuts): koy(sira[k%3] if k<len(cuts)-1 else 'whoosh_ters',t,0.10 if k%3==2 and k<len(cuts)-1 else 0.18)
koy('swoosh_hizli',5.25,0.10); koy('swoosh_hizli',5.80,0.10)   # isim yazisi
sf.write('bed_sfx.wav',bed+fx/0.38,SR,subtype='FLOAT')
v=ld('boston.mp3'); r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('ses rms',round(r(v),1)); 
for t in cuts: i=int(t*SR); print(round(t,2),'fx',round(r(fx[i-4800:i+4800]),1),end=' | ')
