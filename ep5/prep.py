import json,subprocess,librosa,numpy as np,soundfile as sf
W=json.load(open('raww.json'))
W['v2b']=[['¡Ay,',.149,.52],['no!',.64,1.2],['¡Que',1.36,1.44],['estoy',1.52,1.76],['en',1.88,2.0],['bata!',2.04,2.72]]
W['v2c']=[['¡Ay,',.149,.48],['no!',.56,1.04],['¡Que',1.2,1.28],['estoy',1.4,1.6],['en',1.72,1.84],['bata!',1.88,2.56]]
src=dict(h1='h1',l1='l1b',m1='m1',l2='l2',d1='d1b',h2='h2',h3='h3',v1='v1',v2='v2b',h4='h4',c1='c1',h5='h5',b1='b1',h6='h6',d2='d2',h7='h7',l3='l3',h8='h8',l4='l4',h9='h9',l5='l5',h10='h10',z='z1')
gap=dict(l1=.25,m1=.12,l2=.18,d1=.5,h2=.5,h3=.12,v1=.75,v2=.12,h4=.4,c1=.45,h5=.45,b1=.2,h6=.6,d2=.15,h7=.65,l3=.12,h8=.08,l4=.55,h9=.75,l5=.25,h10=.35,z=.4)
mx=dict(l1=.3,l2=.4,d1=.35,b1=.45,l5=.35,h10=.45)  # pausa maxima permitida (el humor necesita aire)
T={};O={};t=.03;A0=0
for k,s in src.items():
    y,sr=librosa.load(f'raw/{s}.mp3',sr=44100);e=np.where(abs(y)>.012)[0];a=max(0,e[0]/sr-.015);end=min(len(y)/sr,e[-1]/sr+.05)
    if k=='z':
        i=int(1.52*sr);r=[float(np.sqrt((y[j:j+441]**2).mean())) for j in range(i,int(1.78*sr),441)];print([round(v,3) for v in r]);end=1.52+int(np.argmin(r))*.01+.008;print('corte',end)
    H=441;env=np.array([abs(y[i:i+H]).max() for i in range(int(a*sr),int(end*sr)-H,H)]);q=env<.02;M=mx.get(k,.17);keep=np.ones(len(env),bool);i=0
    if k not in('z','h1'):
        while i<len(q):
            if q[i]:
                j=i
                while j<len(q) and q[j]:j+=1
                n=j-i-int(M*100)
                if n>3 and i>0 and j<len(q):keep[i+int(M*50):i+int(M*50)+n]=False
                i=j
            else:i+=1
    parts=[];i=0;x0=int(a*sr);cum=np.concatenate([[0],np.cumsum(keep)])*H/sr
    segs=[]
    while i<len(keep):
        if keep[i]:
            j=i
            while j<len(keep) and keep[j]:j+=1
            segs.append((x0+i*H,x0+j*H if j<len(keep) else int(end*sr)));i=j
        else:i+=1
    z=None
    for u,v in segs:
        c=y[u:v].copy()
        if z is None:z=c
        else:
            n=220;w=np.linspace(0,1,n);z[-n:]=z[-n:]*(1-w)+c[:n]*w;z=np.concatenate([z,c[n:]])
    n=int(.016*sr);z[-n:]*=np.linspace(1,0,n);sf.write('t.wav',z,sr);subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav','-b:a','192k',f'au/{k}.mp3'],check=True)
    mp=lambda q:float(np.interp((q-a)*sr/H,np.arange(len(cum)),cum)) if q>a else 0.
    ws=[];tag=False
    for w,b,c in W[s]:
        if w.startswith('['):tag=True
        if not tag:ws.append([w,round(mp(b),3),round(mp(c),3)])
        if w.endswith(']'):tag=False
    L=len(z)/sr
    if k=='z':ws=ws[:5];ws[4]=['sabes...',ws[4][1],L]
    O[k]=ws;t+=gap.get(k,0)
    if k=='z':D=np.ceil((t+L)*2)/2;t=D-L-.005
    T[k]=round(float(t),3);print(k,T[k],round(L,2),' '.join(f'{w}{b:.2f}' for w,b,c in ws));t+=L
json.dump(T,open('times.json','w'));json.dump(O,open('words.json','w'),ensure_ascii=False);json.dump(float(D),open('dur.json','w'));print(D)
