import librosa,numpy as np
def an(f,a,b):
    y,sr=librosa.load(f,sr=22050);r=librosa.feature.rms(y=y,frame_length=512,hop_length=110)[0];db=20*np.log10(r/r.max()+1e-6)
    f0,v,_=librosa.pyin(y,fmin=80,fmax=500,sr=sr,hop_length=220)
    print(f,round(len(y)/sr,2),'dB cada 20ms',a,b,np.round(db[int(a*200):int(b*200):4]).astype(int).tolist())
    print('  f0 cada 40ms',[int(q) if q==q else 0 for q in f0[int(a*100):int(b*100):4]])
for i in(1,2,3): an(f'alt/e{i}.mp3',1.0,2.1)
an('au/h7.mp3',0,2.2); an('au/h1.mp3',0,.7); an('au/h6.mp3',2.5,4.6)
