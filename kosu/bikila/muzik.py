"""Ozgun sentez altyapi: Dm, 84 bpm, kosu nabzi; gecis ve yazi efektleri. -> bed_sfx.wav"""
import numpy as np, soundfile as sf, subprocess, sys
sys.argv=['x']; import render as r
SR=48000; N=int((r.END+.1)*SR); t=np.arange(N)/SR; rng=np.random.default_rng(3); b=60/84
mix=np.zeros((N,2))
ak=[(146.83,174.61,220.0),(116.54,146.83,233.08),(130.81,164.81,196.0),(110.0,164.81,220.0)]   # Dm Bb C Am
L=4*b
for k in range(int(r.END/L)+1):
    s=int(k*L*SR); n=min(int((L+1.2)*SR),N-s)
    if n<=0: break
    x=np.arange(n)/SR; env=np.minimum(x/.9,1)*np.clip((L+1.2-x)/1.2,0,1)
    for j,f in enumerate(ak[k%4]):
        for dt,p in((-.25,.35),(.3,.65)):
            w=sum(np.sin(2*np.pi*(f+dt)*h*x+j)*a for h,a in((1,1),(2,.28),(3,.1)))*env*.05
            mix[s:s+n,0]+=w*(1-p); mix[s:s+n,1]+=w*p
    w=np.sin(2*np.pi*ak[k%4][0]/2*x)*env*.10; mix[s:s+n]+=w[:,None]
q=b/2
for k in range(int(r.VOICE_END/q)):        # nabiz: sag-sol ayak
    s=int(k*q*SR); n=min(int(.22*SR),N-s); x=np.arange(n)/SR; g=min(1,.45+k*q/r.VOICE_END*.7)
    w=np.sin(2*np.pi*(62*x+18*(1-np.exp(-x*30))/30*3))*np.exp(-x*17)*(.20 if k%2==0 else .12)*g
    hs=rng.normal(0,1,n)*np.exp(-x*60)*.012*g; p=.42 if k%2 else .58
    mix[s:s+n,0]+=w+hs*(1-p); mix[s:s+n,1]+=w+hs*p
mix*=np.minimum(t/.3,1)[:,None]*np.clip((r.END-t)/1.2,0,1)[:,None]; mix*=.5/np.abs(mix).max()
fx=np.zeros_like(mix)
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'sfx/{f}.wav','-af','highpass=f=140','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
S={k:ld(k) for k in('whoosh_kisa','whoosh_orta','whoosh_bas_kisa','whoosh_ters','swoosh_hizli')}
def koy(ad,T,g):
    a=S[ad]; m=np.convolve(np.abs(a).mean(1),np.ones(960)/960,'same'); p=int(m.argmax()); a=a/np.abs(a).max()*g; s=int(T*SR)-p; i=max(0,-s); n=min(len(a)-i,N-s-i)
    if n>0: fx[s+i:s+i+n]+=a[i:i+n]
buyuk={19,55,72}; sira=0      # sadece yer/donem degisince (Roma, Etiyopya, Tokyo)
for s in r.SHOTS[1:]:
    if s['k'] in buyuk: koy(('whoosh_kisa','whoosh_orta')[sira%2],s['t'],.15); sira+=1; print('whoosh',round(s['t'],2))
    elif s['k']==13: koy('swoosh_hizli',s['t'],.055); print('hafif',round(s['t'],2))
koy('whoosh_ters',r.VOICE_END,.17)
for v in r.VUR:                              # yazi vurusu: yumusak dip
    for T in v[1][:1]:
        s=int(T*SR); n=min(int(.6*SR),N-s); x=np.arange(n)/SR; fx[s:s+n]+=(np.sin(2*np.pi*(95*x-40*x*x))*np.exp(-x*7)*.16)[:,None]
sf.write('bed_sfx.wav',mix+fx/.38,SR,subtype='FLOAT'); print('ok',r.END)
