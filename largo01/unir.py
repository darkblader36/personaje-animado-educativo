# python3 unir.py  (desde largo01): junta las 6 partes en una sola secuencia. Barrido entre 1-2, 2-3 y 3-4; destello de 4 a 5; audio continuo.
import os,json,shutil,subprocess,numpy as np,soundfile as sf
from PIL import Image
from scipy.signal import butter,sosfilt
O='/tmp/completo';shutil.rmtree(O,ignore_errors=True);os.makedirs(O);n=0;A=[];J=[];sr=44100;N=13;prev=None
io=lambda p:4*p**3 if p<.5 else 1-(2-2*p)**3/2
for p in range(1,7):
    D=round(json.load(open(f'p{p}/dur.json'))*30);y,_=sf.read(f'p{p}/mix.wav');m=round(D/30*sr);y=np.pad(y,((0,max(0,m-len(y))),(0,0)))[:m];J.append(sum(map(len,A)));A.append(y)
    assert len(os.listdir(f'p{p}/fr'))==D,(p,D)
    for i in range(D):
        s=os.path.abspath(f'p{p}/fr/{i:04d}.jpg');d=f'{O}/{n:05d}.jpg'
        if p in(2,3,4) and i<N:
            b=Image.open(s);k=io((i+1)/(N+1));c=Image.new('RGB',b.size)
            for q in range(3,-1,-1):
                kk=io(max(0,(i+1)/(N+1)-q*.02));z=Image.new('RGB',b.size);z.paste(prev,(round(-kk*1920),0));z.paste(b,(1920-round(kk*1920),0));c=z if q==3 else Image.blend(c,z,1/(4-q)) if 0<i<N-1 else z
            c.save(d,quality=94,subsampling=0)
        elif p==5 and i<N:Image.blend(Image.open(s),Image.new('RGB',(1920,1080),(255,250,230)),max(0,1-io((i+1)/N))).save(d,quality=94,subsampling=0)
        else:os.symlink(s,d)
        n+=1
    prev=Image.open(s).convert('RGB');prev.load()
y=np.concatenate(A);r=np.random.default_rng(3)
for j in J[1:4]:
    L=int(.46*sr);w=sosfilt(butter(2,[400,3800],'band',fs=sr,output='sos'),r.standard_normal(L))*np.hanning(L)*.11;pan=np.linspace(1,0,L);y[j-1500:j-1500+L]+=np.stack([w*(1-pan*.6),w*(.4+pan*.6)],1)
y=np.clip(y,-.89,.89);sf.write('/tmp/completo.wav',y,sr);print(n,n/30,len(y)/sr,[round(j/sr,2) for j in J])
