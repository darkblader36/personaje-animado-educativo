# Voces y tiempos de los chistes insertados. Uso: python3 ../gag/prep.py (desde la carpeta del episodio; en la raiz: python3 gag/prep.py)
import json,os,subprocess,numpy as np,librosa,soundfile as sf
# (punto de corte en el video viejo, aire al inicio, [(voz, pausa previa)], cola)
S={'personaje-animado-educativo':[(6.5,.35,[('ta1',0),('be1',.35),('ta2',.3)],.75),(24.2,.35,[('ch1',0),('ne1',.1),('ma1',.35)],.55),(38.3,.25,[('be2',0),('ma2',.35),('va1',.4)],.45),(43.2,.3,[('ta3',0),('be3',.25)],.55)],
'ep2':[(20.1,.35,[('co1',0),('do1',.05),('co2',.25)],.5),(26.9,.4,[('ox1',0),('ma1',.25),('ox2',.15)],.6),(47.1,.12,[('ln1',0),('cr1',1.4)],.75),(53.2,.45,[('ga1',0),('le1',.35),('ga2',.3)],.7),(65.2,.3,[('ma2',0)],.35)],
'ep3':[(16.2,.3,[('cu1',0),('ma1',.15)],.6),(19.866667,.5,[('es1',0),('ja1',.4)],.6),(32.4,.4,[('ob1',0),('je1',.3),('cu2',.35)],.6),(60.5,.3,[('li1',0),('lo1',.35)],.6)]}
e=os.path.basename(os.getcwd());R=json.load(open('gag/raww.json'));old=json.load(open('dur.json')) if os.path.exists('dur.json') else 45.
os.makedirs('gag/au',exist_ok=True);T,W,E,I={},{},{},[];off=0
for at,lead,ks,tail in S[e]:
    at=round(at*30)/30;t0=at+off;t=t0+lead
    for k,g in ks:
        t+=g;f=f'gag/raw/{k}.mp3';y,sr=librosa.load(f,sr=44100);n=np.where(abs(y)>.012)[0];a=max(0,n[0]/sr-.02);b=min(len(y)/sr,n[-1]/sr+.06);z=y[int(a*sr):int(b*sr)].copy()
        # silencios internos: maximo .32 s
        H=441;q=np.array([abs(z[i:i+H]).max() for i in range(0,len(z)-H,H)])<.015;keep=np.ones(len(q),bool);i=0
        while i<len(q):
            j=i
            while j<len(q) and q[j]:j+=1
            if j-i>32 and k!='be2':keep[i+16:j-16]=False
            i=max(j,i+1)
        cum=np.concatenate([[0],np.cumsum(keep)])*.01;seg=[];i=0
        while i<len(keep):
            j=i
            while j<len(keep) and keep[j]:j+=1
            if j>i:seg.append(z[i*H:(j*H if j<len(keep) else len(z))])
            i=max(j,i+1)
        z=np.concatenate(seg);sf.write('/tmp/_g.wav',z,sr);tp=1.05
        subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/_g.wav','-af',f'atempo={tp}','-b:a','192k',f'gag/au/{k}.mp3'],check=True)
        mp=lambda v:float(np.interp((v-a)/.01,np.arange(len(cum)),cum))/tp if v>a else 0.
        ws=[];tag=0
        for w,b0,b1 in R[k]:
            if w[0]=='[':tag=1
            if not tag:ws.append([w,round(mp(b0),3),round(mp(b1),3)])
            if w[-1]==']':tag=0
        L=len(z)/sr/tp;T[k]=round(t,3);W[k]=ws;t+=L
        y2,s2=librosa.load(f'gag/au/{k}.mp3',sr=24000);y2=y2/np.sqrt((y2[abs(y2)>.02]**2).mean())*.17;h=400
        r=librosa.feature.rms(y=y2,frame_length=900,hop_length=h)[0];c=librosa.feature.spectral_centroid(y=y2,sr=s2,n_fft=1024,hop_length=h)[0];r=np.clip(r/np.percentile(r,92)-.08,0,1.1)**.7;o=[];p=0
        for v in r:p+=(v-p)*(.65 if v>p else .38);o.append(round(float(p),3))
        E[k]={'t':0,'o':o,'w':np.clip((c-1200)/2600,0,1).round(3).tolist()};print(k,T[k],round(L,2))
    d=round((t+tail-t0)*30)/30;I.append({'at':at,'t0':round(t0,5),'d':round(d,5)});off+=d;print('  corte',I[-1])
json.dump({'ins':I,'T':T,'W':W,'E':E,'old':old,'D':round(old+off,5)},open('gag/gag.json','w'),ensure_ascii=False);print(e,old,'->',old+off,'cuadros',(old+off)*30)
