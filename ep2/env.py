import librosa,numpy as np,json,glob,os
E={}
for f in sorted(glob.glob('au/*.mp3')):
    k=os.path.basename(f)[:-4]
    if k in('goo','bite','copy','bus'):continue
    y,sr=librosa.load(f,sr=24000);h=sr//60;y=y/np.sqrt((y[abs(y)>.02]**2).mean())*.17
    r=librosa.feature.rms(y=y,frame_length=900,hop_length=h)[0];c=librosa.feature.spectral_centroid(y=y,sr=sr,n_fft=1024,hop_length=h)[0]
    r=np.clip(r/np.percentile(r,92)-.08,0,1.1)**.7;a=[];p=0
    for v in r:p+=(v-p)*(.65 if v>p else .38);a.append(round(float(p),3))
    E[k]={'t':0,'o':a,'w':np.clip((c-1200)/2600,0,1).round(3).tolist()}
json.dump(E,open('env.json','w'))
