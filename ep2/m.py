import librosa,numpy as np,glob,os
for n in ['d1a','d1b','b1a','b1b','h3','h10a','h10b','l1','h2','n1','h6','h7','h1a','h1b','copy']:
    y,sr=librosa.load(f'raw/{n}.mp3',sr=16000);r=librosa.feature.rms(y=y,frame_length=800,hop_length=1600)[0];d=20*np.log10(r/r.max()+1e-4)
    print(n,round(len(y)/sr,2),''.join('█▆▄▂·'[min(4,int(-v/8))] for v in d))
def f0(n,a,b):
    y,sr=librosa.load(f'raw/{n}.mp3',sr=22050);f,_,_=librosa.pyin(y,fmin=80,fmax=500,sr=sr,hop_length=220);r=librosa.feature.rms(y=y,frame_length=512,hop_length=110)[0];db=20*np.log10(r/r.max()+1e-6)
    print(n,[int(q) if q==q else 0 for q in f[int(a*100):int(b*100):4]],np.round(db[int(1.45*200):int(1.75*200):3]).astype(int).tolist())
f0('h11a',1.0,1.9);f0('h1a',0,.6);f0('h1b',0,.6)
