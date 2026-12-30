import numpy as np,librosa,json,soundfile as sf
from scipy.signal import butter,sosfilt
sr=44100;D=46.0;N=int(D*sr);rng=np.random.default_rng(5);T=json.load(open('times.json'))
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
mus=np.zeros((N,2));m=lambda n:440*2**((n-69)/12)
MJ=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)];MN=[(57,60,64),(53,57,60),(52,56,59),(57,60,64)];FN=[(62,66,69),(67,71,74),(69,73,76),(62,66,69)]
for i in range(int(D/.25)):
    t=i*.25;S=MJ if t<11 or t>=38 else MN if t<28 else FN
    if 9.3<=t<9.5 or 20<=t<20.75 or 27.75<=t<28 or 29.5<=t<29.75:continue
    c=S[int(t/2)%4];hot=24.5<t<27.75 or 29.7<t<35
    if i%2==0:add(mus,tone(m(c[(i//2)%2*2]-24),.35,7,(1,.5,0)),t,.34)
    sneaky=11<t<16.4
    if (i%4 in(1,3) if sneaky else i%8 in(1,3,4,6,7)):add(mus,tone(m(c[[0,2,1,2,0,1,2,1][i%8]]+(0 if sneaky else 12)),.4),t,.17,.35 if i%2 else -.35)
    if hot and i%2:add(mus,tone(m(c[i%3]+24),.2,14),t,.07,-.3)
    add(mus,bp(nz(.05),6000,14000)*np.exp(-tt(.05)*70),t,.14 if i%2 else .07,.2)
    if i%8==4 and not sneaky:add(mus,bp(nz(.12),1200,7000)*np.exp(-tt(.12)*32),t,.22)
    if i%4==0 or(hot and i%2==0):k=tt(.18);add(mus,np.sin(2*np.pi*(55*k+4*(1-np.exp(-k*30))))*np.exp(-k*16),t,.55)
fx=np.zeros((N,2));A=lambda s,t,g,p=0:add(fx,s,t,g,p)
for t,f in[(.45,480),(1.2,620),(2.2,700),(4.15,520),(10.12,420),(14.02,640),(16.5,500),(16.75,560),(17.15,620),(17.5,680),(20.25,520),(21.98,500),(22.55,720),(25.35,480),(26.45,520),(26.85,640),(30.4,480),(33,460),(37.5,700),(40,520),(40.95,440),(41.75,640),(43.55,560)]:A(pop(f),t,.33)
for t in(3.15,24.25,27.55,38.3):A(whoosh(.8,300,3200),t,.7)
A(whoosh(1.0,200,2600),10.55,.8);A(whoosh(.9,2600,250),34.95,.7)
b,_=librosa.load('au/bite.mp3',sr=sr);A(b/abs(b).max(),6.8,.6)
A(slide(300,1500,.75),9.35,.13);A(boing(),9.4,.25)
A(slide(1400,240,.4),12.33,.14);A(thud(),12.72,.9);A(boing(),12.74,.3)
A(siren(2.9),16.7,.045);A(siren(2.4),25.0,.06)
for i in range(4):A(bp(nz(.09),900,5000)*np.exp(-tt(.09)*40),20.25+i*.12,.4)
A(slide(500,1700,.5),23.7,.1)
A(bp(nz(.2),300,2500)*np.exp(-tt(.2)*30),26.74,.9);A(thud(),26.76,.9)
for i in range(4):A(squeak(),28.95+i*.12,.05,(-.5,.5)[i%2])
g,_=librosa.load('au/goo.mp3',sr=sr);g/=abs(g).max();A(g,29.75,.5);A(g,32.1,.4);A(thud(),29.8,.7)
A(slide(900,220,.55),35.5,.15);A(boing(),36.14,.35);A(thud(),36.14,.5)
for t in(1.9,2.6,37.2,38):A(slide(500,1100,.07),t,.2)
A(slide(300,900,.5),41.5,.08);A(tone(1568,1.3,3.5),42.05,.3);A(tone(2349,1.3,4),42.07,.16);A(thud(),42.05,.7)
v=voc.mean(1);e=np.sqrt(np.convolve(v**2,np.ones(4410)/4410,'same'));q=np.clip(e/.1,0,1)
o=mus*(1-.6*q)[:,None]*.58+fx*(1-.3*q)[:,None]+voc*1.3
sf.write('mix_raw.wav',np.tanh(o*.9),sr)
