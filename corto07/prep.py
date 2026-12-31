# Separa las voces en frases y arma los tiempos de cada parte. Uso: python3 prep.py [partes]
import json,os,sys,subprocess,difflib,re,numpy as np,librosa,soundfile as sf
from guion import P
V=json.load(open('raw/voces.json'));SR=44100
def lineas(g):
    o=V[g];L=o['p'].split('\n');y,_=librosa.load(f'raw/{g}.mp3',sr=SR)
    tk=[];tag=False
    for i,l in enumerate(L):
        for w in l.split():
            if w[0]=='[':tag=True
            tk.append((i,w,tag))
            if w[-1]==']':tag=False
    if o['w']:W=[[w,a,b] for w,a,b in o['w']];assert len(W)==len(tk),(g,len(W),len(tk));R=[(i,w,W[j][1],W[j][2]) for j,(i,w,t) in enumerate(tk) if not t]
    else:
        from faster_whisper import WhisperModel
        cf='raw/'+g+'_w.json'
        if not os.path.exists(cf):
            m=WhisperModel('small',compute_type='int8',cpu_threads=4);json.dump([[w.word.strip(),float(w.start),float(w.end)] for s in m.transcribe(librosa.load(f'raw/{g}.mp3',sr=16000)[0],language='es',word_timestamps=True)[0] for w in s.words],open(cf,'w'),ensure_ascii=False)
        H=json.load(open(cf));n=lambda s:re.sub(r'\W','',s.lower());S=[(i,w) for i,w,t in tk if not t];R=[None]*len(S)
        for a,b,k in difflib.SequenceMatcher(None,[n(w) for _,w in S],[n(h[0]) for h in H],autojunk=False).get_matching_blocks():
            for q in range(k):R[a+q]=(H[b+q][1],H[b+q][2])
        i=0
        while i<len(R):
            if R[i] is None:
                j=i
                while j<len(R) and R[j] is None:j+=1
                a=R[i-1][1] if i else 0;b=R[j][0] if j<len(R) else len(y)/SR;c=[len(S[q][1]) for q in range(i,j)];t=a
                for q in range(i,j):d=(b-a)*c[q-i]/sum(c);R[q]=(t,t+d);t+=d
                i=j
            else:i+=1
        R=[(S[q][0],S[q][1],*R[q]) for q in range(len(S))]
    H=441;e=np.array([np.sqrt((y[i:i+H]**2).mean()) for i in range(0,len(y)-H,H)]);cut=[0]
    # el corte va a la mitad del silencio mas largo que hay entre la penultima palabra de una frase y la segunda de la siguiente
    pk=np.percentile(e,95)
    for i in range(1,len(L)):
        A=[r for r in R if r[0]==i-1];B=[r for r in R if r[0]==i];a=max((A[-1][2]+A[-1][3])/2-.25,cut[-1]+.1);b=(B[0][2]+B[0][3])/2+.35;q=e[int(a*100):int(b*100)]<pk*.05;best=(0,0);j=0
        while j<len(q):
            k=j
            while k<len(q) and q[k]:k+=1
            if k-j>best[1]-best[0]:best=(j,k)
            j=max(k,j+1)
        cut.append(int(a*100)/100+sum(best)/200)
        if best[1]-best[0]<15 or '--ver' in sys.argv:print('corte',g,i,'silencio',best[1]-best[0],'cs |',A[-1][1],round(A[-1][3],2),'|',round(cut[-1],2),'|',B[0][1],round(B[0][2],2))
    cut.append(len(y)/SR);out={}
    for i in range(len(L)):
        c=y[int(cut[i]*SR):int(cut[i+1]*SR)];n=np.where(abs(c)>.012)[0];a=max(0,n[0]/SR-.02);b=min(len(c)/SR,n[-1]/SR+.06);c=c[int(a*SR):int(b*SR)];a+=cut[i]
        q=np.array([abs(c[j:j+H]).max() for j in range(0,len(c)-H,H)])<.015;keep=np.ones(len(q),bool);j=0
        while j<len(q):
            k=j
            while k<len(q) and q[k]:k+=1
            if k-j>42:keep[j+21:k-21]=False
            j=max(k,j+1)
        cum=np.concatenate([[0],np.cumsum(keep)])*.01;m=np.repeat(keep,H);m=np.concatenate([m,np.ones(len(c)-len(m),bool)]);c=c[m];f=220;c[:f]*=np.linspace(0,1,f);c[-f:]*=np.linspace(1,0,f)
        mp=lambda v:round(float(np.interp((v-a)/.01,np.arange(len(cum)),cum)),3)
        k=f'{g}.{i+1}';sf.write('/tmp/_l.wav',c,SR);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/_l.wav','-b:a','192k',f'au/{k}.mp3'],check=True)
        ws=[[w,mp(s),mp(t)] for r,w,s,t in R if r==i];ws[0][1]=.02;ws[-1][2]=round(len(c)/SR-.06,3);h=400;y2=librosa.resample(c,orig_sr=SR,target_sr=24000);y2=y2/np.sqrt((y2[abs(y2)>.02]**2).mean())*.17
        r=librosa.feature.rms(y=y2,frame_length=900,hop_length=h)[0];cc=librosa.feature.spectral_centroid(y=y2,sr=24000,n_fft=1024,hop_length=h)[0];r=np.clip(r/np.percentile(r,92)-.08,0,1.1)**.7;o_=[];p=0
        for v in r:p+=(v-p)*(.65 if v>p else .38);o_.append(round(float(p),3))
        out[k]={'d':len(c)/SR,'w':ws,'e':{'t':0,'o':o_,'w':np.clip((cc-1200)/2600,0,1).round(3).tolist()}}
    return out
if '--voces' in sys.argv or not os.path.exists('frases.json'):
    F={}
    for g in V:F.update(lineas(g))
    for k,v in{'hi.1':.68,'so.1':.66}.items():F[k]['w'][0][1]=v   # suspiro antes de la primera palabra
    json.dump(F,open('frases.json','w'),ensure_ascii=False)
F=json.load(open('frases.json'));tot=0
for n,(S,cola) in P.items():
    t=0;T,W,E={},{},{}
    for k,g in S:t+=g;i=k.replace('.','_');T[i]=round(t,3);W[i]=F[k]['w'];E[i]=F[k]['e'];t+=F[k]['d']
    D=round((t+cola)*30)/30;os.makedirs(f'p{n}',exist_ok=True);tot+=D
    for f,v in(('times',T),('words',W),('env',E),('dur',D)):json.dump(v,open(f'p{n}/{f}.json','w'),ensure_ascii=False)
    print(n,round(D,2),' '.join(f'{k}@{v:.1f}+{F[k.replace("_",".")]["d"]:.1f}' for k,v in T.items()))
print('total',round(tot,2),round(tot/60,2))
