import json,subprocess,librosa,numpy as np,soundfile as sf
W=json.load(open('raww.json'));TP=1.06
src=dict(h1='h1',h2='h2',g1='g1',h3='h3',g2='g2a',h4='h4',c1='c1a',h5='h5',h6='h6',s1='s1',k1='k1',h7='h7',c2='c2',h8='h8',r1='r1',h9='h9',t1='t1',h10='h10',q1='q1',g3='g3',h11='h11',q2='q2a',z='z')
gap=dict(h2=.28,g1=.4,h3=.45,g2=.3,h4=.45,c1=.35,h5=.15,h6=.5,s1=.2,k1=.45,h7=.6,c2=.12,h8=.5,r1=.45,h9=.55,t1=2.3,h10=.45,q1=.5,g3=.25,h11=.15,q2=.35,z=.3)
mx=dict(g1=.45,g2=.3,c1=.4,s1=.25,h7=.3,c2=.25,r1=.3,h11=.3,q2=.3,t1=.25,h2=.25)
T={};O={};t=.03
for k,s in src.items():
    y,sr=librosa.load(f'raw/{s}.mp3',sr=44100);e=np.where(abs(y)>.012)[0];a=max(0,e[0]/sr-.015);end=min(len(y)/sr,e[-1]/sr+.05)
    tp=1. if k in('h1','z') else TP
    if k=='z':
        i=int(1.52*sr);r=[float(np.sqrt((y[j:j+441]**2).mean())) for j in range(i,int(1.82*sr),441)];print([round(v,3) for v in r]);end=1.52+int(np.argmin(r))*.01+.008;print('corte',end)
    H=441;env=np.array([abs(y[i:i+H]).max() for i in range(int(a*sr),int(end*sr)-H,H)]);q=env<.02;M=mx.get(k,.16);keep=np.ones(len(env),bool);i=0
    if k not in('z','h1'):
        while i<len(q):
            if q[i]:
                j=i
                while j<len(q) and q[j]:j+=1
                n=j-i-int(M*100)
                if n>3 and i>0 and j<len(q):keep[i+int(M*50):i+int(M*50)+n]=False
                i=j
            else:i+=1
    x0=int(a*sr);cum=np.concatenate([[0],np.cumsum(keep)])*H/sr;segs=[];i=0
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
        else:n=220;w=np.linspace(0,1,n);z[-n:]=z[-n:]*(1-w)+c[:n]*w;z=np.concatenate([z,c[n:]])
    L0=len(z)/sr
    if k=='r1':  # voz de robot: anillo + cuantizacion de tono
        n=np.arange(len(z))/sr;z=.62*z*np.sign(np.sin(2*np.pi*55*n))+.5*z*np.sin(2*np.pi*110*n)+.45*np.concatenate([np.zeros(300),z[:-300]])
    n=int(.016*sr);z[-n:]*=np.linspace(1,0,n);sf.write('t.wav',z,sr)
    af=[]
    if k=='t1':af=['-af',f'asetrate={int(sr*1.3)},aresample={sr},atempo={TP/1.3:.4f}']
    elif tp!=1:af=['-af',f'atempo={tp}']
    subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav',*af,'-b:a','192k',f'au/{k}.mp3'],check=True)
    mp=lambda q:(float(np.interp((q-a)*sr/H,np.arange(len(cum)),cum)) if q>a else 0.)/tp
    ws=[];tag=False
    for w,b,c in W[s]:
        if w.startswith('['):tag=True
        if not tag:ws.append([w,round(mp(b),3),round(mp(c),3)])
        if w.endswith(']'):tag=False
    L=L0/tp
    if k=='z':ws=ws[:5];ws[4]=['sabes...',ws[4][1],L]
    O[k]=ws;t+=gap.get(k,0)
    if k=='z':D=np.ceil((t+L)*2)/2;t=D-L-.005
    T[k]=round(float(t),3);print(k,T[k],round(L,2),' '.join(f'{w}{b:.2f}' for w,b,c in ws));t+=L
json.dump(T,open('times.json','w'));json.dump(O,open('words.json','w'),ensure_ascii=False);json.dump(float(D),open('dur.json','w'));print(D)
