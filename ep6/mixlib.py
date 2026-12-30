import numpy as np,librosa,json,soundfile as sf
from scipy.signal import butter,sosfilt
sr=44100;D=json.load(open('dur.json'));N=int(D*sr);rng=np.random.default_rng(5);T=json.load(open('times.json'))
def add(b,s,t,g=1,pan=0):
    i=int(t*sr)%N;n=len(s);ix=(i+np.arange(n))%N;b[ix,0]+=s*g*(1-max(0,pan));b[ix,1]+=s*g*(1+min(0,pan))  # envuelve: bucle sin corte
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
tt=lambda d:np.arange(int(d*sr))/sr;nz=lambda d:rng.standard_normal(int(d*sr))
voc=np.zeros((N,2))
for k,t in T.items():
    y,_=librosa.load(f'au/{k}.mp3',sr=sr);y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.17;add(voc,np.tanh(y*1.3)/1.15,t)
def whoosh(d,a,b):
    x=nz(d);o=np.zeros_like(x);K=24;n=len(x)//K;w=np.hanning(2*n)
    for k in range(K-1):
        f=a*(b/a)**np.sin(np.pi*k/K);o[k*n:(k+2)*n]+=bp(x[k*n:(k+2)*n],f*.6,min(f*1.6,18000))*w
    return o*np.sin(np.pi*np.linspace(0,1,len(o)))**1.4
def pop(f=500,d=.12):t=tt(d);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*32)
def tone(f,d,dec=9,h=(1,.0,.25)):t=tt(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*dec*m**.7) for m,a in zip((1,2,3.9),h))*np.minimum(1,t*400)
def slide(a,b,d):t=tt(d);f=a*(b/a)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)
def boing():t=tt(.4);return np.sin(2*np.pi*(180*t+60*np.sin(2*np.pi*9*t)/9+260*t*t))*np.exp(-t*8)
def thud():k=tt(.4);return np.sin(2*np.pi*(52*k+7*(1-np.exp(-k*18))))*np.exp(-k*9)
def siren(d):t=tt(d);f=620+240*np.sin(2*np.pi*1.7*t);p=2*np.pi*np.cumsum(f)/sr;return (np.sin(p)+.3*np.sin(3*p))*np.minimum(1,t*8)*np.minimum(1,(d-t)*8)
def squeak():t=tt(.8);f=900+500*np.abs(np.sin(2*np.pi*4*t));return np.sin(2*np.pi*np.cumsum(f)/sr)*np.abs(np.sin(2*np.pi*4*t))*np.exp(-t*1.5)


mus=np.zeros((N,2));m=lambda n:440*2**((n-69)/12);at=lambda k,o=0:T[k]+o
from scipy.signal import lfilter
KC={}
def ks(n,d=.5,br=.5,dec=.996):  # cuerda pulsada
    q=(n,d,br,dec)
    if q in KC:return KC[q]
    f=m(n);P0=int(round(sr/f));L=int(d*sr);x=np.zeros(L);e=rng.uniform(-1,1,P0);e=lfilter([br],[1,-(1-br)],e);x[:min(P0,L)]=e[:L];a=np.zeros(P0+2);a[0]=1;a[P0]=-dec*.5;a[P0+1]=-dec*.5
    y=lfilter([1],a,x);y=y/(abs(y).max()+1e-9)*np.minimum(1,(L-np.arange(L))/(.03*sr));KC[q]=y;return y
def whistle(n,d):t=tt(d);f=m(n)*(1+.007*np.sin(2*np.pi*5.5*t)*np.minimum(1,t*5));p=2*np.pi*np.cumsum(f)/sr;return (np.sin(p)+.12*np.sin(2*p))*np.minimum(1,t*35)*np.minimum(1,(d-t)*18)
def tuba(n,d):t=tt(d);p=2*np.pi*m(n)*t;return (np.sin(p)+.5*np.sin(2*p)+.28*np.sin(3*p)+.12*np.sin(4*p))*np.minimum(1,t*50)*np.exp(-t*3)*np.minimum(1,(d-t)*20)
def kick():k=tt(.2);return np.sin(2*np.pi*(52*k+5*(1-np.exp(-k*32))))*np.exp(-k*15)
hat=lambda d=.05:bp(nz(d),6000,14000)*np.exp(-tt(d)*70);snr=lambda:bp(nz(.14),1100,7500)*np.exp(-tt(.14)*28)+.5*np.sin(2*np.pi*190*tt(.14))*np.exp(-tt(.14)*30)
snap=lambda:bp(nz(.07),1800,3600)*np.exp(-tt(.07)*70);clank=lambda f:sum(np.sin(2*np.pi*f*r*tt(.25))*np.exp(-tt(.25)*(14+6*i)) for i,r in enumerate((1,2.76,5.4)))/2
M=lambda s,t,g,p=0:add(mus,s,t,g,p)
C4={'C':(60,64,67),'F':(60,65,69),'G':(59,62,67),'Am':(60,64,69),'Dm':(57,62,65),'E':(59,64,68),'D':(62,66,69),'A':(61,64,69),'Bb':(58,62,65)}
RT={'C':36,'F':41,'G':43,'Am':45,'Dm':38,'E':40,'D':38,'A':45,'Bb':46}
def grid(t0,t1,bpm):
    b=60/bpm/2;i=0
    while t0+i*b<t1-.02:yield i,t0+i*b,b;i+=1
off=lambda t,L:any(a<=t<b for a,b in L)
