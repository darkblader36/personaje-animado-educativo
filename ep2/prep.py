import json,subprocess,librosa,numpy as np
W=json.load(open('raww.json'));src=dict(h1='h1a',h2='h2',d1='d1a',b1='b1b',h3='h3',h4='h4',h5='h5',k1='k1',h6='h6',h7='h7',h8='h8',l1='l1',h9='h9',n1='n1',h10='h10b',h11='h11a')
fast={'h2','h4','h6','h7','h8','h9'};gap=dict(h2=.42,d1=.0,b1=-.25,h3=.0,h4=.3,h5=.3,k1=.2,h6=.05,h7=.4,h8=.1,l1=.05,h9=.4,n1=.05,h10=-.15,h11=.0)
bad=lambda w:w.startswith('[') or w.endswith(']') or w in('old','sleepy,')
T={};O={};t=.04
for k,s in src.items():
    r=1.07 if k in fast else 1;y,sr=librosa.load(f'raw/{s}.mp3',sr=16000);e=np.where(abs(y)>.012)[0];end=min(len(y)/sr,e[-1]/sr+.05)
    if k=='h11':end=1.585
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'raw/{s}.mp3','-af',f'atrim=0:{end:.3f},afade=t=out:st={max(0,end-.02):.3f}:d=0.018'+(f',atempo={r}' if r!=1 else ''),'-ar','44100','-b:a','192k',f'au/{k}.mp3'],check=True)
    ws=[];tag=k!='k1'
    for w,a,b in W[s]:
        if w.startswith('['):tag=True
        if not tag:ws.append([w,a/r,b/r])
        if w.endswith(']'):tag=False
    if k=='h11':ws=ws[:5];ws[4]=['sabes...',ws[4][1],1.57]
    if k=='k1':ws=[['¿Un',.05,.2],['bostezo?',.24,1.04]]+[w for w in ws if w[1]>1.3]
    O[k]=ws;t=t+gap.get(k,0)
    if k=='h11':
        D=np.ceil((t+end)*2)/2;t=D-end-.005
    T[k]=round(float(t),3);t+=end/r
json.dump(T,open('times.json','w'));json.dump(O,open('words.json','w'),ensure_ascii=False);json.dump(float(D),open('dur.json','w'));print(D,T)
