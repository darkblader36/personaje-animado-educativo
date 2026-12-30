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
def pool(t0,t1,mel=True,mt=[]):   # ska de alberca, 150
    MEL=[76,None,79,76,81,None,79,None,77,None,81,77,79,None,None,None,76,None,79,76,84,None,81,None,79,77,76,74,72,None,None,None]
    for i,t,b in grid(t0,t1,150):
        if off(t,mt):continue
        c=['C','Am','F','G'][(i//8)%4]
        if i%2:
            for q,n in enumerate(C4[c]):M(ks(n+12,.16,.7),t+q*.006,.17,.4)
        else:M(ks(RT[c]+[0,4,7,4 if c!='Am' else 3][(i//2)%4],.4,.25),t,.5)
        if i%8 in(0,5):M(kick(),t,.5)
        if i%8==4:M(snr(),t,.16)
        M(hat(),t,.12 if i%2 else .06,-.3)
        n=MEL[i%32]
        if mel and n:M(whistle(n,b*1.7),t,.085,-.2)
def spy(t0,t1,mt=[]):  # detective, 104 con swing
    BL=[38,None,41,None,44,None,45,43,41,None,38,None,36,None,37,None]
    for i,t,b in grid(t0,t1,104):
        t+=b*.3*(i%2)
        if off(t,mt):continue
        if BL[i%16]:M(ks(BL[i%16]+0,.5,.3),t,.55)
        if i%4==2:M(snap(),t,.5,.35)
        M(hat(.04),t,.05 if i%2 else .09,-.4)
        v={0:(62,65,69),6:(62,66,71),11:(61,65,70)}.get(i%16)
        if v:
            for n in v:M(tone(m(n+12),.9,4,(1,.0,.2)),t,.055,.3)
        if i%16 in(13,14,15):M(ks(74-(i%16-13)*1,.25,.6),t,.2,-.35)
def fab(t0,t1,mt=[]):  # fabrica, 128
    for i,t,b in grid(t0,t1,128):
        if off(t,mt):continue
        c=['Dm','Dm','Bb','A'][(i//8)%4]
        if i%2==0:M(tuba(RT[c]+(0 if i%4==0 else 7)-(12 if RT[c]>44 else 0),.3),t,.3);M(kick(),t,.45 if i%4==0 else .2)
        if i%8 in(2,3,6):M(clank([820,1040,690][i%3]),t,.09,(-.5,.5)[i%2])
        if i%4==2:M(snr(),t,.14)
        M(tone(m(C4[c][[0,1,2,1,0,2,1,2][i%8]]+12),.25,13,(1,.3,.3)),t,.1,.3)
def calleM(t0,t1,mt=[]):  # funk lluvioso, 100 (semicorcheas)
    BL=[40,None,None,40,None,43,None,45,None,None,46,45,None,43,None,38]
    for i,t,b in grid(t0,t1,200):
        if off(t,mt):continue
        if BL[i%16]:M(ks(BL[i%16]-0,.28,.35),t,.62)
        if i%16 in(0,6,10):M(kick(),t,.55)
        if i%8==4:M(snr(),t,.26)
        M(hat(),t,.1 if i%2==0 else .05,.3)
        if i%16 in(2,3,9,11,14):
            for n in(64,67,71,74):M(ks(n,.09,.8),t,.09,-.35)
        if i%32 in(0,16):
            for n in(64,67,71,74):M(tone(m(n),2.2,1.3,(1,.12,0)),t,.04)
def surf(t0,t1,mt=[]):  # surf rock, 172
    RF=[64,64,67,64,69,69,71,69,64,64,67,64,62,62,59,62]
    for i,t,b in grid(t0,t1,172):
        if off(t,mt):continue
        c=['A','A','D','E'][(i//16)%4];tr={'A':0,'D':5,'E':7}[c]
        for z in(0,b/2):M(np.tanh(ks(RF[i%16]-7+tr,.2,.85)*2.2),t+z,.14,.25)
        M(ks(33+tr if tr<7 else 28,.25,.4),t,.4)
        if i%4==0:M(kick(),t,.5)
        if i%8 in(2,5,6):M(snr(),t,.22)
        M(hat(),t,.1,-.3)
def oompa(t0,t1,mt=[]):  # debate, 112
    for i,t,b in grid(t0,t1,112):
        if off(t,mt):continue
        c=['C','G','C','F'][(i//8)%4]
        if i%2==0:M(tuba(RT[c]-(0 if i%4==0 else 5),.34),t,.34)
        else:
            for n in C4[c]:M(ks(n+12,.18,.6),t,.13,.3)
        if i%8 in(0,3,4,6):M(ks([79,76,74,72][(i//2)%4]+(0 if (i//8)%2 else 5),.35,.7),t,.2,-.35 if (i//8)%2 else .35)
        if i%4==2:M(snap(),t,.3)
d2=at('d2');pool(0,at('h3',-.55),True,[(at('h2',1.1),at('h2',1.9)),(d2-.05,d2+.55),(at('p1',-.2),at('p1',.1))])
spy(at('h3',-.1),at('k1',-.45),[(at('h4',.05),at('h4',.7)),(at('h4',4.05),at('h4',4.38))])
fab(at('k1',.0),at('h6',5.95),[(at('h6',4.55),at('h6',5.4))])
calleM(at('h7',.0),at('n1',-.4),[(at('h7',1.5),at('h7',2.05))])
surf(at('n1',.0),at('h8',-.1),[(at('n1',2.65),at('n1',3.98))])
oompa(at('h8',.0),at('d3',-.5));pool(at('d3',.0),D,True,[(at('d3',1.95),at('d3',2.35))])
fx=np.zeros((N,2));A=lambda s,t,g,p=0:add(fx,s,t,g,p)
spark=lambda t0,g=.1:[A(tone(f,.5,8),t0+i*.05,g) for i,f in enumerate((1568,1976,2349,3136))]
swish=lambda:bp(nz(.16),900,5200)*np.sin(np.pi*tt(.16)/.16)**2
def splashS(g,t):n=nz(.7);A(bp(n,500,5000)*np.exp(-tt(.7)*7)*np.minimum(1,tt(.7)*60),t,g);[A(pop(300+rng.integers(0,500),.08),t+.08+i*.05,g*.35,(-.4,.4)[i%2]) for i in range(7)]
# letreros: roce de papel + golpecito
for k,o in[('h1',1.55),('h1',2.4),('d1',.35),('d1',2.9),('p1',.8),('h3',.5),('h3',1.6),('h4',1.02),('h4',4.35),('h4',4.75),('h5',.6),('h5',1.3),('h6',.2),('h6',1.6),('h6',3.0),('h6',4.65),('h7',.1),('h7',2.0),('h7',3.75),('h7',4.25),('h7',5.25),('n1',4.0),('h8',.15),('h8',4.0),('d3',.75),('d3',2.4),('h9',.05),('h9',.65)]:A(swish(),at(k,o),.45);A(pop(340,.07),at(k,o)+.13,.2)
def amb(f,a,b,rms,fd=.4):
    y,_=librosa.load(f'raw/{f}.mp3',sr=sr);y=y/np.sqrt((y**2).mean())*rms;X=int(.5*sr);w=np.linspace(0,1,X);L=int((b-a)*sr);z=y.copy()
    while len(z)<L:z=np.concatenate([z[:-X],z[-X:]*(1-w)+y[:X]*w,y[X:]])
    z=z[:L];g=np.minimum(1,np.minimum(np.arange(L),np.arange(L)[::-1])/(fd*sr));A(z*g,a,1)
amb('pool',at('d3',-.4),D+at('h3',-.3),.032)
for a in(.76,1.4):splashS(.4,a)
A(whoosh(.6,300,3000),at('d1',-.45),.6);A(whoosh(.7,300,3000),at('h9',-.45),.6)
A(boing(),d2,.35);splashS(.55,d2);splashS(.6,at('p1',-.12));A(slide(300,1100,.3),at('p1',-.2),.12)
A(whoosh(1.1,200,2400),at('h3',-.75),1.0);splashS(.6,at('h3',-.3))
A(slide(220,520,.6),at('h3',2.05),.12);A(thud(),at('h4',.12),1.0);A(whoosh(.5,300,1800),at('h4',.75),.5)
gl=lambda f:tone(f,.9,5,(1,.4,.5));A(gl(1318),at('h4',1.0),.12,-.4);A(gl(1568),at('h4',1.12),.12,.4)
for i in range(11):A(pop(700-i*22,.05),at('h4',2.7)+i*.15,.12,-.3)
spark(at('h4',4.4),.11);A(slide(420,1700,.75),at('h5',2.45),.13);A(pop(900,.2),at('k1',-.3),.35);A(whoosh(.6,300,2600),at('k1',-.5),.7)
t=tt(.65);A(bp(nz(.65),2500,9000)*(np.sin(2*np.pi*46*t)>0)*np.sin(np.pi*t/.65),at('k1',-.45),.3)
for f in(988,1318):A(tone(f,.35,7),at('k1',.02),.12)
for i in range(16):A(slide(240+i*14,170+i*12,.1),at('k1',1.95)+i*.19,.07,(-.5,.5)[i%2])
for i,f in enumerate((520,430,350,270)):A(tone(f,.4,7),at('h6',3.1)+i*.35,.12)
A(slide(520,140,1.0),at('h6',4.75),.12);A(thud(),at('h6',5.95),.7);A(pop(240,.25),at('h6',5.95),.4)
y,_=librosa.load('raw/balloon.mp3',sr=sr);y=y/abs(y).max();y=y[np.where(abs(y)>.03)[0][0]:][:int(1.75*sr)];y*=np.minimum(1,np.arange(len(y))[::-1]/3000);A(y,at('h6',6.25),.4);A(tuba(34,.6),at('h6',7.55),.3);A(tuba(33,.7),at('h6',7.8),.3)
rn=bp(rng.standard_normal(int((at('n1',-.2)-at('h7',-.4))*sr)),900,9000);L=len(rn);rn*=.035*np.minimum(1,np.minimum(np.arange(L),np.arange(L)[::-1])/(.3*sr));A(rn,at('h7',-.4),1)
A(whoosh(.8,120,1500),at('h7',-.6),1.1);A(slide(1500,300,.3),at('h7',1.75),.1);A(thud(),at('h7',2.05),1.1);splashS(.5,at('h7',2.05));A(thud(),at('h7',3.7),.8);splashS(.4,at('h7',3.7));A(slide(900,1900,.5),at('h7',5.5),.09);A(slide(1900,700,.5),at('h7',6.0),.08)
w=tt(.45);A(np.sin(2*np.pi*(2300*w+18*np.sin(2*np.pi*28*w)/6))*np.minimum(1,w*60)*np.minimum(1,(.45-w)*20),at('n1',-.12),.13)
A(whoosh(.6,400,3000),at('n1',-.5),.7);amb('crowd',at('n1',-.3),at('h8',.6),.03)
for i in range(15):A(snr(),at('n1',2.72)+i*.08,.05+.012*i)
c,_=librosa.load('raw/crowd.mp3',sr=sr);c=c/abs(c).max()*np.minimum(1,np.arange(len(c))[::-1]/(1.5*sr));A(c[:int(3.2*sr)]*np.minimum(1,np.arange(int(3.2*sr))[::-1]/(1.2*sr)),at('n1',3.95),.33)
for i,n in enumerate((72,76,79,84)):A(tone(m(n),.5,5,(1,.5,.3)),at('n1',3.95)+i*.09,.13)
for i in range(6):A(gl(1900+i*130),at('n1',.75)+i*.4,.05,-.3)
A(whoosh(.5,300,2000),at('h8',-.2),.5);A(thud(),at('h8',.12),.6)
for i in range(13):A(pop(500+i*40,.05),at('h8',1.0)+i*.11,.16)
spark(at('h8',2.45),.13)
for i in range(5):A(boing(),at('h8',4.1)+i*.75,.07,(-.5,.5)[i%2])
A(whoosh(.8,250,2600),at('d3',-.65),.8)
for i in range(14):A(pop(300+rng.integers(0,600),.09),at('d3',-.55)+i*.045,.16,(-.5,.5)[i%2])
A(thud(),at('d3',2.4),.7);splashS(.5,at('d3',2.4))
v=voc.mean(1);e=np.sqrt(np.convolve(v**2,np.ones(4410)/4410,'same'));q=np.clip(e/.1,0,1)
o=mus*(1-.58*q)[:,None]*.6+fx*(1-.3*q)[:,None]+voc*1.3
sf.write('mix_raw.wav',np.tanh(o*.9),sr)
