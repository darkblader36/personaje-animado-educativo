import numpy as np,librosa,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
sr=44100; D=17.0; N=int(D*sr); rng=np.random.default_rng(3)
V={'jala':.45,'toto1':5.75,'haba':8.55,'toto2':13.45}
out=np.zeros((N,2)); voc=np.zeros(N); env={}
def add(b,s,t,g=1,pan=0):
    i=int(t*sr); s=s[:max(0,N-i)]; b[i:i+len(s),0]+=s*g*(1-max(0,pan)); b[i:i+len(s),1]+=s*g*(1+min(0,pan))
fps=60
for k,t in V.items():
    y,_=librosa.load(f'au/{k}.mp3',sr=sr); y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.17
    y=np.tanh(y*1.3)/1.15; i=int(t*sr); n=min(len(y),N-i); voc[i:i+n]+=y[:n]
    h=sr//fps; r=librosa.feature.rms(y=y,frame_length=1600,hop_length=h)[0]; c=librosa.feature.spectral_centroid(y=y,sr=sr,n_fft=2048,hop_length=h)[0]
    r=np.clip((r/np.percentile(r,92))-.08,0,1.1)**.7
    a=np.zeros_like(r); p=0
    for j,v in enumerate(r): p+=(v-p)*(.65 if v>p else .38); a[j]=p
    env[k]={'t':t,'o':a.round(3).tolist(),'w':np.clip((c-1200)/2600,0,1).round(3).tolist()}
json.dump(env,open('env.json','w'))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
tt=lambda d:np.arange(int(d*sr))/sr
def whoosh(d,f0,f1):
    x=rng.standard_normal(int(d*sr)); o=np.zeros_like(x); K=24; n=len(x)//K; w=np.hanning(2*n)
    for k in range(K-1):
        f=f0*(f1/f0)**(np.sin(np.pi*k/K)); s=bp(x[k*n:(k+2)*n],f*.6,min(f*1.6,18000)); o[k*n:(k+2)*n]+=s*w
    return o*np.sin(np.pi*np.linspace(0,1,len(o)))**1.4
def pop(f=500,d=.12): t=tt(d); return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*32)
def tone(f,d,dec=9,h=(1,.0,.25)): t=tt(d); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*dec*m**.7) for m,a in zip((1,2,3.9),h))*np.minimum(1,t*400)
def splash(): t=tt(.7); return bp(rng.standard_normal(len(t)),500,6000)*np.exp(-t*7)*.8+sum(np.roll(np.pad(pop(rng.uniform(350,1100),.09),(0,len(t)-int(.09*sr))),int(o*sr)) for o in rng.uniform(.02,.5,9))*.35
def slide(f0,f1,d): t=tt(d); f=f0*(f1/f0)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/sr+.35*np.sin(2*np.pi*7*t))*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)
def glass(): t=tt(.9); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*rng.uniform(8,20)) for f in rng.uniform(2200,8500,16))*.12+bp(rng.standard_normal(len(t)),3000,12000)*np.exp(-t*22)
def boing(): t=tt(.4); return np.sin(2*np.pi*(180*t+60*np.sin(2*np.pi*9*t)/9+260*t*t))*np.exp(-t*8)
# musica: marimba + bajo + shaker, 120bpm
mus=np.zeros((N,2)); m=lambda n:440*2**((n-69)/12); b=.5
A=[(60,64,67),(65,69,72),(67,71,74),(60,64,67)]; B=[(62,65,69),(58,62,65),(57,61,64),(62,65,69)]
for i in range(int(D/b*2)):
    t=i*b/2
    if 7.6<t<8.5 or 12.55<t<13.4: continue
    ch=(A if t<8 else B)[int(t/(b*4))%4]
    if i%2==0: add(mus,tone(m(ch[(i//2)%2*2]-24),.35,7,(1,.5,0)),t,.34)
    if i%8 in(1,3,4,6,7): add(mus,tone(m(ch[[0,2,1,2,0,1,2,1][i%8]]+12),.4),t,.17,.35 if i%2 else -.35)
    add(mus,bp(rng.standard_normal(int(.05*sr)),6000,14000)*np.exp(-tt(.05)*70),t,.14 if i%2 else .07,.2)
    if i%8==4: add(mus,bp(rng.standard_normal(int(.12*sr)),1200,7000)*np.exp(-tt(.12)*32),t,.22)
    if i%4==0: k=tt(.18); add(mus,np.sin(2*np.pi*(55*k+4*(1-np.exp(-k*30))))*np.exp(-k*16),t,.55)
fx=np.zeros((N,2))
for t,f in[(.05,420),(.2,520),(1.29,620),(6.4,700),(11.27,560)]: add(fx,pop(f),t,.4)
add(fx,boing(),4.72,.3); add(fx,splash(),5.02,.6,-.3); add(fx,slide(400,760,.6),5.15,.13); add(fx,tone(1318,.6,6),5.75,.25)
add(fx,whoosh(1.2,300,3200),7.5,.75); add(fx,pop(300),8.5,.5)
add(fx,boing(),12.3,.3); add(fx,splash(),12.6,.7,-.3); add(fx,slide(300,2600,.75),12.68,.17); add(fx,glass(),13.4,.6,.4)
f,_=librosa.load('au/fire.mp3',sr=sr); f/=abs(f).max(); add(fx,f,13.42,.6); add(fx,f,14.7,.4); k=tt(.6); add(fx,np.sin(2*np.pi*(48*k+8*(1-np.exp(-k*14))))*np.exp(-k*6),13.42,.8); add(fx,whoosh(1.1,400,2500),14.9,.5)
e=np.sqrt(np.convolve(voc**2,np.ones(4410)/4410,'same')); duck=1-.55*np.clip(e/.1,0,1)
out=mus*duck[:,None]*.62+fx*(1-.25*np.clip(e/.1,0,1))[:,None]+voc[:,None]*1.25
out[-int(.35*sr):]*=np.linspace(1,0,int(.35*sr))[:,None]
sf.write('mix_raw.wav',np.tanh(out*.9),sr)
