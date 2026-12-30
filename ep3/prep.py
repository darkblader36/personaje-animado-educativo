import json,subprocess,librosa,numpy as np
W=json.load(open('raww.json'));src=dict(h1='h1a',d1='d1',h2='h2',d2='d2',p1='p1',h3='h3',h4='h4',h5='h5',k1='k1b',h6='h6',h7='h7',n1='n1b',h8='h8',d3='d3',h9='h9b')
gap=dict(d1=.1,h2=-.1,d2=.0,p1=.1,h3=.42,h4=.1,h5=.12,k1=.4,h6=.12,h7=.4,n1=.4,h8=.15,d3=.4,h9=.12);T={};O={};t=.04;CUT=1.655
for k,s in src.items():
    y,sr=librosa.load(f'raw/{s}.mp3',sr=16000);e=np.where(abs(y)>.012)[0];end=min(len(y)/sr,e[-1]/sr+.05)
    if k=='h9':
        a,b=int(1.45*sr),int(1.85*sr);r=[float(np.sqrt((y[i:i+160]**2).mean())) for i in range(a,b,160)];print([round(v,3) for v in r]);end=1.45+(int(np.argmin(r[8:30]))+8)*.01+.005;print('corte',end)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'raw/{s}.mp3','-af',f'atrim=0:{end:.3f},afade=t=out:st={max(0,end-.02):.3f}:d=0.018','-ar','44100','-b:a','192k',f'au/{k}.mp3'],check=True)
    ws=[];tag=False
    for w,a,b in W[s]:
        if w.startswith('['):tag=True
        if not tag:ws.append([w,a,b])
        if w.endswith(']'):tag=False
    if k=='h9':ws=ws[:5];ws[4]=['sabes...',ws[4][1],end]
    O[k]=ws;t+=gap.get(k,0)
    if k=='h9':D=np.ceil((t+end)*2)/2;t=D-end-.005
    T[k]=round(float(t),3);t+=end
json.dump(T,open('times.json','w'));json.dump(O,open('words.json','w'),ensure_ascii=False);json.dump(float(D),open('dur.json','w'));print(D,T)
