# Junta solo las voces, para escucharlas antes de animar. Uso: python3 oir.py salida.mp3
import json,sys,subprocess,numpy as np,librosa,soundfile as sf
T=json.load(open('p1/times.json'));SR=44100;o=np.zeros(int(json.load(open('p1/dur.json'))*SR)+SR)
for k,t in T.items():
    y=librosa.load(f"au/{k.replace('_','.')}.mp3",sr=SR)[0];y*=.12/np.sqrt((y[abs(y)>.02]**2).mean());i=int(t*SR);o[i:i+len(y)]+=y
sf.write('/tmp/_o.wav',o,SR);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/_o.wav','-af','alimiter=limit=.9,loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','192k',sys.argv[1]],check=True)
