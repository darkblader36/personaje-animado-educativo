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
def bell(n,d=.8,dec=5):return tone(m(n),d,dec,(1,.12,.3))
def saw(n,d,cut=2600,k=6):
    t=tt(d);f=m(n);y=sum(np.sin(2*np.pi*f*h*t*(1+.002*(h%2)))/h for h in range(1,min(14,int(9000/f))+1));return sosfilt(butter(2,cut,fs=sr,output='sos'),y)*np.minimum(1,t*120)*np.exp(-t*k)*np.minimum(1,(d-t)*30)
def brass(n,d):t=tt(d);p=2*np.pi*m(n)*t*(1+.0);return sum(np.sin(p*h)/h**.9 for h in range(1,9))*np.minimum(1,t*45)*np.exp(-t*2.2)*np.minimum(1,(d-t)*25)*.6
def accord(n,d):t=tt(d);a=2*np.pi*m(n)*t;return (np.sin(a)+.6*np.sin(2*a*1.003)+.45*np.sin(3*a)+.3*np.sin(4*a*1.002)+.2*np.sin(6*a))*np.minimum(1,t*40)*np.minimum(1,(d-t)*25)*.5
CR=dict(C4,Em=(64,67,71),Gm=(62,67,70),F_=(65,69,72));RT=dict(C=36,F=41,G=43,Am=45,Dm=38,E=40,D=38,A=45,Bb=46,Em=40,Gm=43)
clave=lambda:tone(2400,.06,60,(1,.0,.2));guiro=lambda d=.12:bp(nz(d),3500,9000)*(np.sin(2*np.pi*70*tt(d))>0)*np.minimum(1,tt(d)*60)*np.minimum(1,(d-tt(d))*60)
def sneak(t0,t1,mt=[]):  # biblioteca de puntitas, 116
    B=[45,None,None,None,52,None,None,None,44,None,None,None,52,None,None,None,43,None,None,None,50,None,None,None,42,None,None,None,40,None,40,None];ME=[69,None,72,71,None,69,None,None,68,None,71,69,None,68,None,None,67,None,71,69,None,67,None,None,66,None,69,None,68,71,76,None]
    for i,t,b in grid(t0,t1,116):
        if off(t,mt):continue
        if B[i%32]:M(ks(B[i%32],.35,.3),t,.5)
        if ME[i%32]:M(bell(ME[i%32]+12,.5,8),t,.085,.25);M(ks(ME[i%32],.18,.6),t,.2,-.25)
        if i%4==2:M(clave(),t,.06,.4)
def cumbia(t0,t1,mt=[]):  # 98
    for i,t,b in grid(t0,t1,98):
        if off(t,mt):continue
        c=['Am','E','Am','G'][(i//8)%4]
        if i%4 in(0,2,3):M(ks(RT[c]+(0 if i%4==0 else 7 if i%4==2 else 12)-(12 if RT[c]>44 and i%4==3 else 0),.3,.3),t,.55)
        M(guiro(.16 if i%2==0 else .07),t,.09,.4)
        if i%2==0:M(guiro(.05),t+b*.5,.05,.4)
        if i%4==0:M(kick(),t,.5)
        if i%4==2:M(snr(),t,.1)
        if i%2:
            for n in CR.get(c):M(accord(n,.13),t,.035,-.3)
        n=[81,80,81,None,84,None,83,81,80,None,83,None,80,76,None,None,81,80,81,None,84,86,84,81,79,None,83,None,79,74,None,None][i%32]
        if n:M(accord(n,b*.9),t,.07,-.1)
def gymM(t0,t1,mt=[]):  # aerobics ochentero, 126
    for i,t,b in grid(t0,t1,126):
        if off(t,mt):continue
        c=['F','G','Am','C'][(i//8)%4]
        for z in(0,b/2):M(saw(RT[c]+(12 if z else 0),.14,1400,9),t+z,.2)
        if i%2==0:M(kick(),t,.6)
        if i%4==2:M(snr(),t,.3);M(snap(),t,.25)
        M(hat(),t+b/2,.1,.3)
        if i%8 in(0,3,6):
            for n in C4[c]:M(saw(n+12,.32,3600,5),t,.05,-.3)
        M(bell(C4[c][i%3]+24,.2,14),t,.05,.4)
def chase(t0,t1,mt=[]):  # carrera de aire, 168
    for i,t,b in grid(t0,t1,168):
        if off(t,mt):continue
        k=(t-t0)/max(1,t1-t0)
        M(saw(40+(i//8)%4+[0,0,12,0,7,0,12,10][i%8],.15,900+1700*min(1,k),9),t,.15)
        if i%8 in(0,5):M(kick(),t,.6)
        if i%8 in(2,6):M(snr(),t,.14)
        for z in(0,b/2):M(hat(.03),t+z,.06,(-.4,.4)[i%2])
def show(t0,t1,mt=[]):  # big band, 148 con swing
    for i,t,b in grid(t0,t1,148):
        t+=b*.32*(i%2)
        if off(t,mt):continue
        c=['F','Dm','Gm','C'][(i//8)%4]
        if i%2==0:M(ks(RT[c]+[0,4 if c in'FC' else 3,7,9][(i//2)%4],.4,.25),t,.55);M(hat(.09),t,.09,.3)
        if i%4==3:M(hat(.05),t,.08,.3)
        if i%4==2:M(snr(),t,.12)
        if i%16 in(3,6,11,13):
            for n in CR[c]:M(brass(n+0,.17),t,.055,-.25)
            M(brass(CR[c][2]+12,.17),t,.05,.25)
        if i%4==0:M(kick(),t,.35)
def galop(t0,t1,mt=[]):  # circo, 152
    ME=[79,78,77,76,77,76,75,74,76,75,74,73,74,None,67,None,77,76,75,74,75,74,73,72,74,71,67,71,72,None,72,None]
    for i,t,b in grid(t0,t1,152):
        if off(t,mt):continue
        c=['C','C','G','C'][(i//8)%4]
        if i%2==0:M(tuba(RT[c]-(0 if i%4==0 else 5),.26),t,.32)
        else:
            for n in C4[c]:M(accord(n,.09),t,.045,.3);M(snr(),t,.03)
        n=ME[i%32]
        if n:M(accord(n+12,.13),t,.075,-.25);M(whistle(n+12,.13),t,.035,-.25)
        if i%16==0:M(hat(.4),t,.12,.2)
def rag(t0,t1,mt=[]):  # piano de cine mudo, 104
    P2=lambda n,d=.5:tone(m(n),d,6,(1,.45,.12))+tone(m(n)*1.006,d,6,(.6,.2,.05))
    ME=[76,77,78,79,None,84,None,79,None,84,None,76,77,79,None,None,74,75,76,77,None,83,None,77,None,83,None,74,76,77,None,None]
    for i,t,b in grid(t0,t1,208):
        if off(t,mt):continue
        c=['C','C','G','C'][(i//8)%4]
        if i%4==0:M(P2(RT[c]+(0 if i%8==0 else 7)-(12 if RT[c]>42 else 0)+12),t,.2)
        if i%4==2:
            for n in C4[c]:M(P2(n,.25),t,.08)
        n=ME[i%32]
        if n:M(P2(n,.4),t,.12);M(P2(n+12,.3),t,.04)
def dream(t0,t1,mt=[]):  # estanque, 76
    for i,t,b in grid(t0,t1,152):
        if off(t,mt):continue
        c=[(45,57,64,67,71),(41,57,60,64,69),(43,55,59,64,67),(40,56,59,64,68)][(i//16)%4]
        if i%16==0:
            for n in c[1:]:
                d=16*b+.6;z=tt(d);M(np.sin(2*np.pi*m(n)*z*(1+.0006*np.sin(5*z)))*np.minimum(1,z/1.2)*np.minimum(1,(d-z)/1.0),t,.045,(-.3,.3)[n%2])
            M(ks(c[0],1.8,.2),t,.5)
        if i%8!=7:M(bell(c[1+[0,2,1,3,2,3,1,2][i%8]]+12,1.0,4),t,.08,.35*np.sin(i))
        if i%8==4:M(pop(180,.12),t,.18)
H=[at('p1',.03),at('p1',.53),at('p1',2.52),at('p1',3.07)];HM=at('h9',1.5)
sneak(0,at('h2',-.45),[(H[0]-.1,H[1]+.55),(H[2]-.05,at('b1',1.9))])
cumbia(at('h2',.05),at('h3',-.45),[(at('h2',1.72),at('h2',1.95))])
gymM(at('h3',.0),at('g1',4.15),[(at('h3',2.2),at('h3',2.48))])
chase(at('h4',.0),at('h4',4.12),[(at('h4',3.3),at('h4',4.2))]);chase(at('h4',4.95),at('h5',-.5),[(at('h4',5.95),at('h4',6.7))])
show(at('h5',.02),at('h6',-.45));galop(at('h6',.0),at('h7',-.5),[(at('h6',1.2),at('h6',1.5)),(at('h6',4.0),at('h6',5.95))])
rag(at('h7',.05),at('h8',-.4));dream(at('h8',.0),at('p2',-.4),[])
sneak(at('p2',.0),D,[(HM-.05,at('h10',-.15))])
fx=np.zeros((N,2));A=lambda s,t,g,p=0:add(fx,s,t,g,p)
spark=lambda t0,g=.1:[A(tone(f,.5,8),t0+i*.05,g) for i,f in enumerate((1568,1976,2349,3136))]
swish=lambda:bp(nz(.16),900,5200)*np.sin(np.pi*tt(.16)/.16)**2
def splashS(g,t):n=nz(.7);A(bp(n,500,5000)*np.exp(-tt(.7)*7)*np.minimum(1,tt(.7)*60),t,g);[A(pop(300+rng.integers(0,500),.08),t+.08+i*.05,g*.35,(-.4,.4)[i%2]) for i in range(7)]
def load(f,pk=1):
    y,_=librosa.load(f'raw/{f}.mp3',sr=sr);return y/abs(y).max()*pk
def amb(f,a,b,rms,fd=.4):
    y=load(f);y=y/np.sqrt((y**2).mean())*rms;X=int(.5*sr);w=np.linspace(0,1,X);L=int((b-a)*sr);z=y.copy()
    while len(z)<L:z=np.concatenate([z[:-X],z[-X:]*(1-w)+y[:X]*w,y[X:]])
    z=z[:L];g=np.minimum(1,np.minimum(np.arange(L),np.arange(L)[::-1])/(fd*sr));A(z*g,a,1)
def wood(f=320):return tone(f,.12,30,(1,.3,.4))+.3*bp(nz(.12),600,3000)*np.exp(-tt(.12)*60)
drum=load('door');drum=drum[np.where(abs(drum)>.1)[0][0]:]
# letreros
for k,o in[('h1',.42),('p1',1.15),('b1',2.05),('h2',.45),('h2',1.75),('h2',2.6),('h2',3.95),('h3',.1),('h3',.65),('h3',2.5),('h3',4.3),('g1',4.4),('h4',.45),('h4',2.8),('h4',3.3),('h5',.1),('h6',.1),('h6',.35),('h6',2.4),('h6',4.4),('h6',6.35),('h7',.35),('h7',2.15),('h8',.1),('h8',1.6),('h8',3.1),('h8',4.45),('h8',7.0),('h8',7.8),('f1',1.6),('p2',.9),('h9',2.35),('h10',.05),('h10',.6)]:
    A(pop(420,.08),at(k,o)+.05,.2);A(pop(620,.06),at(k,o)+.13,.13)
A(whoosh(.5,300,3000),at('p1',-.38),.5)
for h in H:
    A(boing(),h,.3);A(thud(),h+.05,.7);[A(wood(240+rng.integers(0,260)),h+.16+i*.045,.16,(-.5,.5)[i%2]) for i in range(6)]
A(whoosh(.35,400,2500),at('b1',-.2),.5)
A(bp(nz(.5),1500,8000)*np.sin(np.pi*tt(.5)/.5)**2,at('h2',-.4),.5)
gl=load('gulp');y=gl[int(.75*sr):int(1.2*sr)]
for i in range(6):A(pop(170+i*16,.13),at('h2',1.72)+i*.26,.45);A(y/abs(y).max(),at('h2',1.72)+i*.26,.22)
A(slide(240,760,1.9),at('h2',3.6),.09)
for i in range(16):A(pop(500+rng.integers(0,700),.06),at('h2',3.5)+i*.13,.1,(-.5,.5)[i%2])
A(whoosh(.55,250,2600),at('h3',-.5),.8);A(slide(800,300,.5),at('h3',.5),.07);A(thud(),at('h3',1.6),.7)
for a in(at('h3',4.3),at('g1',.15),at('g1',2.05)):A(whoosh(.95,350,1900),a,.45)
z=at('g1',4.13);A(thud(),z,1.0);A(boing(),z,.4)
for i in range(5):A(bp(nz(.07),2000,9000)*np.exp(-tt(.07)*30),z+i*.13,.2,(-.5,.5)[i%2])
for i in range(2):A(clank(620+i*190),z+1.35+i*.13,.15)
b_=bp(nz(.35),200,6000)*np.exp(-tt(.35)*9);A(b_,at('h4',-.5),.7);A(whoosh(1.5,300,4200),at('h4',.4),.42)
A(slide(300,1100,1.1),at('h4',3.0),.06);z=at('h4',4.13);A(drum,z,1.1);A(thud(),z,1.2);A(drum[:int(.6*sr)],at('h4',6.3),.55);A(boing(),at('h4',6.3),.35)
A(drum[:int(.5*sr)],at('h5',-.28),.5)
def wheel(a,b,n):
    for i in range(n):A(wood(900),a+(b-a)*(1-(1-i/n)**.55 if 0 else (i/n)**1.0),.13,(-.3,.3)[i%2])
wheel(at('h5',-.1),at('h5',1.05),16);wheel(at('h5',1.85),at('h5',2.36),10);wheel(at('h5',3.35),at('h5',4.06),13)
for q,nn in((1.1,(72,76,79)),(2.4,(74,77,81)),(4.1,(76,79,84,88))):
    for i,n in enumerate(nn):A(tone(m(n+12),.6,5,(1,.4,.3)),at('h5',q)+i*.06,.13)
    A(hat(.5),at('h5',q),.25)
A(whoosh(.5,300,3500),at('h6',-.5),.8);z=at('h6',1.3);A(slide(300,1300,.35),z,.14);A(hat(.6),z,.35);A(boing(),z,.25)
A(slide(1600,500,.5),at('h6',2.25),.1)
for i in range(13):A(pop(800+rng.integers(0,500),.05),at('h6',2.6)+i*.1,.1,.3)
A(thud(),at('h6',4.05),.8);t=tt(.7);A(bp(nz(.7),400,1600)*(np.sin(2*np.pi*(14+20*t)*t)>0)*np.sin(np.pi*t/.7),at('h6',4.4),.25)
for i in range(28):A(bp(nz(.03),300,1500)*np.hanning(int(.03*sr)),at('h6',4.95)+i*.043,.3,.3*np.sin(i*.4))
for i in range(6):A(wood(1500 if i%2 else 1100),at('h6',6.2)+i*.25,.16)
spark(at('h6',7.1),.12)
A(whoosh(.6,200,1800),at('h7',-.55),.7)
L=int((at('h8',-.4)-at('h7',-.1))*sr);cr=np.zeros(L);cr[rng.integers(0,L,90)]=rng.uniform(-1,1,90);cr=bp(cr,800,7000)*3+.006*rng.standard_normal(L)
z=np.arange(L)/sr;cr+=.05*bp(rng.standard_normal(L),1500,5000)*(np.sin(2*np.pi*16*z)>.75);A(cr*np.minimum(1,np.minimum(np.arange(L),np.arange(L)[::-1])/9000),at('h7',-.1),.6)
for i in range(6):A(pop(330,.12),at('h7',1.24)+i*.62,.16);
for i in range(22):A(wood(700),at('h7',1.9)+i*.11,.09)
A(tone(988,.9,4),at('h7',4.3),.15)
A(bp(nz(.6),500,7000)*np.sin(np.pi*tt(.6)/.6)**2,at('h8',-.52),.4);amb('pond',at('h8',-.4),at('p2',-.3),.022)
A(whoosh(.9,150,900),at('h8',2.9),.5)
for i in range(12):A(pop(260+rng.integers(0,420),.1),at('h8',3.0)+i*.5,.12,(-.5,.5)[i%2])
spark(at('h8',7.9),.1);splashS(.5,at('f1',.05));A(slide(350,900,.35),at('f1',.1),.09);A(thud(),at('f1',.62),.6)
for i in range(12):A(wood(200+rng.integers(0,200)),at('p2',-.58)+i*.045,.3,(-.4,.4)[i%2])
A(boing(),HM,.4);A(thud(),HM+.04,1.2);A(drum[:int(.7*sr)],HM+.06,.5)
for i in range(20):A(wood(170+rng.integers(0,260)),HM+.35+i*.075,.32*(1-i/30),(-.5,.5)[i%2]);A(thud()[:6000],HM+.4+i*.09,.25*(1-i/30))
A(whoosh(.6,300,3000),at('h10',-.45),.55)
v=voc.mean(1);e=np.sqrt(np.convolve(v**2,np.ones(4410)/4410,'same'));q=np.clip(e/.1,0,1)
print({k:round(float(20*np.log10(np.sqrt((mus[int(T[k]*sr):int(T[k]*sr)+2*sr]**2).mean())+1e-9)),1) for k in T})
o=mus*(1-.58*q)[:,None]*.6+fx*(1-.3*q)[:,None]+voc*1.3
sf.write('mix_raw.wav',np.tanh(o*.9),sr)
