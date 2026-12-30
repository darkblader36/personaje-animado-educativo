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
CJ=dict(est=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)],bus=[(65,69,72),(70,74,77),(60,64,67),(65,69,72)],lab=[(62,65,69),(58,62,65),(60,64,67),(62,65,69)],cer=[(57,60,64),(62,65,69),(64,68,71),(57,60,64)],sab=[(67,71,74),(60,64,67),(62,66,69),(67,71,74)])
def sec(t):
    for k,s in(('h9','est'),('h7','sab'),('h5','cer'),('h4','lab'),('h2','bus')):
        if t>=T[k]-.3:return s
    return 'est'
mute=[(at('b1',2.0),at('b1',2.75)),(at('h4',1.75),at('h4',2.0)),(at('n1',-.15),at('n1',1.4)),(at('h10',1.9),at('h10',3.0)),(at('l1',2.3),at('l1',2.65)),(at('h7',1.3),at('h7',3.1))]
for i in range(int(D/.25)):
    t=i*.25;z=sec(t)
    if any(a<=t<b for a,b in mute):continue
    c=CJ[z][int(t/2)%4];soft=z=='lab' and t<at('h4',3.5) or z=='est' and at('h9')<=t<at('h9',3.5);hot=at('h3',.5)<t<at('h4',-.3) or at('k1',1.4)<t<at('h7',-.3) or at('l1',2.6)<t<at('h9',-.3)
    if i%2==0:add(mus,tone(m(c[(i//2)%2*2]-24),.35,7,(1,.5,0)),t,.34)
    if (i%4 in(1,3) if soft else i%8 in(1,3,4,6,7)):add(mus,tone(m(c[[0,2,1,2,0,1,2,1][i%8]]+(0 if soft else 12)),.4),t,.17,.35 if i%2 else -.35)
    if hot and i%2:add(mus,tone(m(c[i%3]+24),.2,14),t,.07,-.3)
    add(mus,bp(nz(.05),6000,14000)*np.exp(-tt(.05)*70),t,.14 if i%2 else .07,.2)
    if z=='sab':  # tambores de mano
        if i%8 in(0,3,4,6,7):add(mus,np.sin(2*np.pi*({0:98,3:147,4:98,6:165,7:147}[i%8])*tt(.2))*np.exp(-tt(.2)*20),t,.3,(-.3,.3)[i%2])
    elif i%8==4 and not soft:add(mus,bp(nz(.12),1200,7000)*np.exp(-tt(.12)*32),t,.22)
    if i%4==0 or(hot and i%2==0):k=tt(.18);add(mus,np.sin(2*np.pi*(55*k+4*(1-np.exp(-k*30))))*np.exp(-k*16),t,.55)
fx=np.zeros((N,2));A=lambda s,t,g,p=0:add(fx,s,t,g,p)
spark=lambda t0,g=.1:[A(tone(f,.5,8),t0+i*.05,g) for i,f in enumerate((1568,1976,2349,3136))]
for k,o,f in[('h1',.6,560),('h1',1.72,480),('h1',2.75,700),('h2',.6,520),('h3',.9,520),('h3',1.25,680),('h4',.15,500),('h4',2.6,540),('h4',3.0,660),('h4',5.1,520),('h4',5.6,700),('h5',.6,480),('h5',1.0,560),('h5',2.0,680),('h6',1.7,560),('h7',.5,480),('h7',.75,540),('h7',1.0,600),('h7',3.4,560),('h7',4.4,680),('h8',.1,500),('h8',3.25,640),('h9',1.45,540),('h9',2.3,460),('h9',3.5,760),('n1',1.45,600),('h11',.05,560)]:A(pop(f),at(k,o),.33)
for k,o in(('h2',-.57),('h4',-.52),('h7',-.57),('h9',-.62)):A(whoosh(.8,300,3200),at(k,o),.7)
A(whoosh(1.0,200,2600),at('h5',-.45),.8)
b,_=librosa.load('raw/bus.mp3',sr=sr);b=b/np.sqrt((b**2).mean())*.03
L=int((at('h4',-.1)-at('h2',-.3))*sr);b=np.tile(b,4)[:L];w=np.minimum(1,np.minimum(np.arange(L),np.arange(L)[::-1])/(.4*sr));A(b*w,at('h2',-.3),1)
# brincos de Bostezo
def hopfx(t,g=.12):A(slide(420,1300,.22),t,g);A(slide(1300,520,.2),t+.2,g*.8)
hopfx(at('d1',1.45));A(slide(1500,260,.42),at('b1',2.2),.15);A(boing(),at('b1',2.6),.3)
for i in range(5):hopfx(at('h3',.05)+i*.34,.1)
A(boing(),at('h3',1.75),.3)
A(thud(),at('h4',1.92),.9);bz=tt(.42);A(np.sign(np.sin(2*np.pi*140*bz))*np.minimum(1,(.42-bz)*12),at('h4',1.94),.07)
for i in range(14):A(pop(300+rng.integers(0,400),.07),at('h4',3.4)+i*.12,.1,(-.5,.5)[i%2])
A(slide(900,300,.5),at('h4',5.5),.08)
for o in(1.76,2.96):A(bp(nz(.2),300,2500)*np.exp(-tt(.2)*30),at('k1',o),.8);A(thud(),at('k1',o),.8)
c,_=librosa.load('raw/copy.mp3',sr=sr);c/=abs(c).max();A(c,at('k1',1.8),.3);A(c,at('h6',.2),.24)
spark(at('h7',3.15),.12)
hopfx(at('h8',1.75));hopfx(at('h8',2.27))
for q in range(3):
    for d,f in((0,420),(.28,560),(.5,760)):A(pop(f,.1),at('h8',3.25)+q*.62+d*.6,.26)
for i in range(9):A(thud(),at('l1',2.66)+i*.175,.4)
A(slide(300,1000,.4),at('n1',-.1),.12);A(boing(),at('n1',.35),.35)
A(slide(1500,220,.5),at('h10',1.55),.16);A(boing(),at('h10',2.08),.35);A(thud(),at('h10',4.5),.4)
v=voc.mean(1);e=np.sqrt(np.convolve(v**2,np.ones(4410)/4410,'same'));q=np.clip(e/.1,0,1)
o=mus*(1-.6*q)[:,None]*.58+fx*(1-.3*q)[:,None]+voc*1.3
sf.write('mix_raw.wav',np.tanh(o*.9),sr)
