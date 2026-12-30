import json,subprocess,librosa,numpy as np
W=json.load(open('raww.json'));src=dict(h1='h1b',p1='p1a',b1='b1',h2='h2',h3='h3',g1='g1',h4='h4',h5='h5',h6='h6',h7='h7',h8='h8',f1='f1',p2='p2',h9='h9a',h10='h10b')
gap=dict(p1=.2,b1=-.05,h2=.4,h3=.45,g1=.15,h4=.5,h5=.55,h6=.5,h7=.5,h8=.5,f1=.0,p2=.5,h9=.05,h10=.35);T={};O={};t=.03
for k,s in src.items():
    y,sr=librosa.load(f'raw/{s}.mp3',sr=44100);e=np.where(abs(y)>.012)[0];a=max(0,e[0]/sr-.015);end=min(len(y)/sr,e[-1]/sr+.05)
    if k=='h10':
        i=int(1.70*sr);r=[float(np.sqrt((y[j:j+441]**2).mean())) for j in range(i,int(1.85*sr),441)];print([round(v,3) for v in r]);end=1.70+int(np.argmin(r))*.01+.008;print('corte',end)
    if k=='p1':y[int(.8*sr):int(2.2*sr)]*=3.2
    z=y[int(a*sr):int(end*sr)].copy();n=int(.016*sr);z[-n:]*=np.linspace(1,0,n)
    import soundfile as sf;sf.write('t.wav',z,sr);subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav','-b:a','192k',f'au/{k}.mp3'],check=True)
    ws=[];tag=False
    for w,b,c in W[s]:
        if w.startswith('['):tag=True
        if not tag:ws.append([w,max(0,b-a),c-a])
        if w.endswith(']'):tag=False
    if k=='h10':ws=ws[:5];ws[4]=['sabes...',ws[4][1],end-a]
    if k=='p1':ws=[['¡Hip!',.0,.25],['¡Hip!',.45,.75]]+[[w,max(b,.85),c] for w,b,c in ws[1:3]]+[['¡Hip!',2.5,2.75],['¡Hip!',3.05,3.4]]
    if k=='b1':ws=[['¡Shhhhh!',0,1.6]]+[[w,b,c] for w,b,c in ws[1:]]
    O[k]=ws;t+=gap.get(k,0);L=end-a
    if k=='h10':D=np.ceil((t+L)*2)/2;t=D-L-.005
    T[k]=round(float(t),3);t+=L
json.dump(T,open('times.json','w'));json.dump(O,open('words.json','w'),ensure_ascii=False);json.dump(float(D),open('dur.json','w'));print(D,T)
