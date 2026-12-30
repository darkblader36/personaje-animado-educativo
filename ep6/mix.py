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
load=lambda f:(lambda y:y/abs(y).max())(librosa.load(f'raw/{f}.mp3',sr=sr)[0])
def saw(n,d,cut=2600,k=6):
    t=tt(d);f=m(n);y=sum(np.sin(2*np.pi*f*h*t*(1+.002*(h%2)))/h for h in range(1,min(14,int(9000/f))+1));return sosfilt(butter(2,cut,fs=sr,output='sos'),y)*np.minimum(1,t*120)*np.exp(-t*k)*np.minimum(1,(d-t)*30)
def brass(n,d):t=tt(d);p=2*np.pi*m(n)*t+.12*np.sin(2*np.pi*5.5*t)*np.minimum(1,t*3);return sum(np.sin(p*h)/h**.9 for h in range(1,9))*np.minimum(1,t*45)*np.exp(-t*1.6)*np.minimum(1,(d-t)*25)*.6
def strg(n,d,at_=.25):t=tt(d);p=2*np.pi*m(n)*t+.2*np.sin(2*np.pi*5.8*t);return sosfilt(butter(2,3200,fs=sr,output='sos'),sum(np.sin(h*p)/h for h in range(1,10)))*np.minimum(1,t/at_)*np.minimum(1,(d-t)*5)
def organ(n,d):t=tt(d);a=2*np.pi*m(n)*t+.12*np.sin(2*np.pi*6.5*t);return (np.sin(a)+.7*np.sin(2*a)+.5*np.sin(3*a)+.35*np.sin(4*a)+.25*np.sin(8*a))*np.minimum(1,t*70)*np.minimum(1,(d-t)*20)*.5
def ep_(n,d):t=tt(d);a=2*np.pi*m(n)*t;return np.sin(a+1.6*np.exp(-t*7)*np.sin(a))*np.exp(-t*2.6)*np.minimum(1,t*200)*np.minimum(1,(d-t)*20)
def tom(f):t=tt(.3);return np.sin(2*np.pi*(f*t+f*.05*(1-np.exp(-t*25))))*np.exp(-t*11)
def twang(n,d):  # guitarra surf con tremolo
    y=ks(n,d,.8,.997);t=tt(d)[:len(y)];return y*(.75+.25*np.sin(2*np.pi*9*t))+.35*np.concatenate([np.zeros(int(.11*sr)),y])[:len(y)]
RT.update(Em=40,Cm=36,Gm=43,Bm=35);C4.update(Em=(59,64,67),Gm=(58,62,67),Bm=(59,62,66),Cm=(60,63,67))
tam=lambda:bp(nz(.09),5000,12000)*np.exp(-tt(.09)*40);clave=lambda:tone(2400,.06,60,(1,.0,.2))
def ther(ns,g=.07,pan=0,t0=0):  # theremin: [(nota,dur)]
    f=[];
    for n,d in ns:f+= [m(n)]*int(d*sr)
    f=np.array(f);k=int(.09*sr);f=np.convolve(np.pad(f,(k,k),'edge'),np.ones(k)/k,'same')[k:-k];z=np.arange(len(f))/sr
    p=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*5.6*z)))/sr;M((np.sin(p)+.25*np.sin(2*p))*np.minimum(1,z*6)*np.minimum(1,(z[-1]-z)*5),t0,g,pan)
def chip(n,d,w=.25):t=tt(d);return np.where((m(n)*t)%1<w,1.,-1.)*np.minimum(1,t*300)*np.exp(-t*5)*np.minimum(1,(d-t)*60)*.6
def walk(n,d=.4):t=tt(d);p=2*np.pi*m(n)*t;return (np.sin(p)+.4*np.sin(2*p)*np.exp(-t*8)+.15*np.sin(3*p)*np.exp(-t*20))*np.minimum(1,t*150)*np.exp(-t*4)*np.minimum(1,(d-t)*30)
ride=lambda:bp(nz(.25),7000,15000)*np.exp(-tt(.25)*14)
def marcha(t0,t1,mt=[]):  # 124 marcha real con flautin
    ME=[79,None,79,81,83,None,79,None,84,None,83,81,79,None,None,None, 81,None,81,83,84,None,81,None,79,83,86,83,79,None,None,None]
    for i,t,b in grid(t0,t1,248/2*1.0):
        if off(t,mt):continue
        c=['G','G','C','G','D','D','G','G'][(i//4)%8]
        if i%4 in(0,2):M(tuba(RT[c]+(12 if RT[c]<40 else 0)-(5 if i%4==2 else 0),.3),t,.42)
        if i%4==0:M(tom(70),t,.45)
        for q in((0,) if i%4!=3 else (0,b/4,b/2,3*b/4)):M(snr(),t+q,.10 if q==0 else .06,.2)
        n=ME[i%32]
        if n:M(whistle(n+5,b*.95),t,.075,-.15);M(brass(n-19+0,b*.9),t,.04,.25)
def misterio(t0,t1,mt=[]):  # 92 carpa de adivina
    for i,t,b in grid(t0,t1,184/1.0/2*1.0):
        if off(t,mt):continue
        c=[(45,57,60,64),(44,56,59,64),(43,55,60,64),(41,57,60,65)][(i//4)%4]
        M(ks(c[0]-(0 if i%2 else 0),.6,.3),t,.4) if i%4 in(0,2) else M(ks(c[2],.4,.6),t,.2,.3);M(ks(c[3],.35,.7),t+b/2,.14,-.3)
        if i%4==1:M(tam(),t,.1,.4)
        if i%4==3:M(tam(),t,.1,.4);M(clave(),t+b/2,.05,-.4)
    L=[(76,.65),(77,.33),(76,.33),(72,.65),(71,.65),(72,.33),(74,.33),(76,.98),(69,.98),(68,.65),(71,.65),(69,1.3)];t=t0+.05;i=0;run=[]
    while t<t1-.5:
        n,d=L[i%12]
        if off(t,mt):
            if run:ther(run[1],.045,.1,run[0]);run=[]
        else:
            if not run:run=[t,[]]
            run[1].append((n,d))
        t+=d;i+=1
    if run:ther(run[1],.045,.1,run[0])
def oeste(t0,t1):  # spaghetti western
    ME=[69,74,69,74,69,None,None,None,65,None,67,None,62,None,None,None,69,74,69,74,69,None,None,None,65,None,64,60,62,None,None,None]
    for i,t,b in grid(t0,t1,220):
        r=[38,38,46,45][(i//8)%4]
        if i%4==0:M(twang(r+12 if r<40 else r,.6),t,.32,-.2)
        if i%4 in(2,3):M(ks(62,.2,.8),t,.13,.3);M(ks(65,.2,.8),t,.1,.3)
        n=ME[i%32]
        if n:M(whistle(n+12,b*(2.6 if ME[(i+1)%32] is None else 1)),t,.085,.05)
        if i%16==15:M(tom(100),t,.3)
def robotM(t0,t1,mt=[]):  # chiptune 140
    AR=[(60,64,67,72),(57,60,64,69),(53,57,60,65),(55,59,62,67)];ME=[84,None,83,84,None,79,None,76,81,None,79,81,None,76,None,None]
    for i,t,b in grid(t0,t1,280/2*1.0):
        if off(t,mt):continue
        c=AR[(i//8)%4]
        for q in range(2):M(chip(c[(i*2+q)%4],b*.5,.12),t+q*b/2,.035,(-.4,.4)[q])
        M(chip(c[0]-24,b*.9,.5),t,.09);n=ME[i%16]
        if n:M(chip(n,b*1.1),t,.05,.1)
        if i%2==0:M(kick(),t,.45)
        else:M(snr(),t,.12)
        M(hat(.03),t+b/2,.06,.3)
def trafM(t0,t1,mt=[]):  # musica de espera
    for i,t,b in grid(t0,t1,120):
        if off(t,mt):continue
        c=[(48,64,67,71),(45,60,64,67)][(i//8)%2]
        if i%4==0:M(walk(c[0],.5),t,.35)
        if i%4==2:
            for n in c[1:]:M(ep_(n,.4),t,.06)
        M(tam(),t,.05,.4);n=[79,None,76,79,84,None,83,None][i%8]
        if n:M(ep_(n,.5),t,.1,.1)
def jazz(t0,t1,mt=[]):  # club, swing 150
    BL=[41,45,48,50,51,50,48,45, 46,50,53,55,56,55,53,50];ME={0:77,3:80,5:81,6:84,9:82,11:80,13:77,14:75}
    for i,t,b in grid(t0,t1,150):
        if off(t,mt):continue
        s=t+b*.33/2*0
        if i%2==0:M(walk(BL[(i//2)%16]-0,.42),t,.45)
        M(ride(),t+(b*.3 if i%2 else 0),.06 if i%2 else .1,.35)
        if i%4==2:M(snr(),t,.07);M(snap(),t,.25)
        if i%16 in(3,9):
            for n in((57,60,63,67) if i%32<16 else (56,58,62,65)):M(ep_(n,.35),t+b*.3,.08,-.3)
        n=ME.get(i%16)
        if n:M(brass(n-12,b*1.4),t+(b*.3 if i%2 else 0),.055,.2)
def vals(t0,t1,mt=[]):  # 3/4 juguetón
    ME=[76,79,84,None,83,81,79,None,76,77,None,None,74,77,83,None,81,79,76,None,72,76,None,None]
    for i,t,b in grid(t0,t1,186/2*1.0):
        if off(t,mt):continue
        c=[(48,64,67),(45,64,69),(53,65,69),(43,62,65)][(i//3)%4]
        if i%3==0:M(tuba(c[0],.35),t,.42)
        else:
            for n in c[1:]:M(ks(n,.3,.7),t,.2,.3)
            M(tam(),t,.06,.4)
        n=ME[i%24]
        if n:M(whistle(n,b*.9),t,.09,-.1);M(tone(m(n+12),.4,7),t,.04,.2)
h2=at('h2');g1=at('g1');BR=at('g2',2.35);AB=at('h4',2.36);TQ=at('c2',-.05);JA2=at('c2',1.95);SP=at('s1',1.5);QL=at('h8',4.5);JL=at('h8',5.98);DD=at('r1',1.65);SI=at('h9',2.3);J=at('t1');h11=at('h11');QR=at('q2',1.75)
marcha(0,at('h4',-.5),[(g1+1.95,at('h3',1.3)),(at('g2',.0),BR),(at('g2',5.95),at('h4'))])
[M(snr(),at('g2')+i*.055,.03+.0022*i) for i in range(int(2.3/.055))]
misterio(at('h4',-.1),at('h6',-.5),[(at('c1',3.4),at('h5',-.1))]);misterio(at('h7',.0),at('h8',-.5),[(TQ,JA2)])
oeste(at('h6',-.05),SP+.9);robotM(at('h8',.0),at('r1',-.45),[(QL,JL)]);trafM(at('r1',.0),at('h9',-.5),[(DD,DD+.55)])
jazz(at('h9',.0),at('h10',-.4),[(SI,J)]);vals(at('h10',.0),at('q1',-.5))
marcha(at('g3',.05),D,[(h11-.1,h11+2.0),(at('q2'),QR),(QR+2.85,at('z',-.02))])
[M(snr(),at('q2')+i*.055,.03+.003*i) for i in range(int(1.7/.055))]
for z,g in((at('q1',.0),1),(at('q1',.3),.8)):
    for n in(43,55,59,62,67):M(brass(n,1.0),z,.08*g)
    M(tom(60),z,.7*g)
_g=np.interp(np.arange(N)/sr,[0,at('h4',-.5),at('h4'),at('h9',-.5),at('h9'),at('h10',-.4),at('h10'),at('q1',-.5),at('q1'),D],[.62,.62,1,1,.68,.68,.8,.8,.68,.62]);mus*=_g[:,None]
fx=np.zeros((N,2));A=lambda s,t,g,p=0:add(fx,s,t,g,p)
spark=lambda t0,g=.1:[A(tone(f,.5,8),t0+i*.05,g) for i,f in enumerate((1568,1976,2349,3136))]
wood=lambda f=320:tone(f,.12,30,(1,.3,.4))+.3*bp(nz(.12),600,3000)*np.exp(-tt(.12)*60)
def stream(a,b,g,lo=700,hi=6500):d=b-a;z=tt(d);A(bp(nz(d),lo,hi)*(.8+.2*np.sin(2*np.pi*11*z))*np.minimum(1,z*8)*np.minimum(1,(d-z)*6),a,g)
tickle=lambda a,b,g=.12:[A(bp(nz(.07),1800,8000)*np.hanning(int(.07*sr)),a+i*.085,g,(-.4,.4)[i%2]) for i in range(int((b-a)/.085))]
def horn(f,d):t=tt(d);return sum(np.sign(np.sin(2*np.pi*f*r*t)) for r in(1,1.26))*.3*np.minimum(1,t*60)*np.minimum(1,(d-t)*40)
# letreros: burbujitas de goma, una por letra
for k,o,n in [('h1',1.2,9),('h1',1.7,7),('h2',.45,7),('h2',4.5,9),('g1',.34,4),('g1',.74,4),('g1',1.5,4),('g1',2.34,4),('h3',2.3,6),('g2',6.0,6),('h4',.05,8),('h4',1.35,8),('h4',2.8,8),('h4',3.5,8),('c1',2.16,7),('c1',4.25,7),('h5',1.55,9),('h6',.4,8),('s1',2.1,8),('k1',.46,7),('h7',.3,8),('h7',1.9,8),('h7',3.24,8),('c2',.6,8),('h8',.5,9),('h8',2.1,6),('h8',4.6,9),('h8',6.0,9),('r1',2.45,8),('h9',.5,8),('h9',1.2,7),('t1',-.3,7),('t1',3.6,7),('h10',.0,9),('h10',1.3,9),('h10',3.2,8),('h10',4.5,8),('q1',.02,7),('g3',.0,8),('h11',.0,7),('h11',.7,7),('h11',3.0,8),('z',.05,8),('z',.75,6)]:
    for i in range(n):A(pop(420+i*55,.06),at(k,o)+i*.024,.1,(i/n-.5)*.7)
A(whoosh(.35,300,3000),h2-.3,.5);A(wood(180),h2+.05,.4);A(whoosh(.2,500,3500),g1-.1,.35);tickle(g1+.3,g1+1.95)
A(tone(98,1.2,3),g1+2.34,.3);g_=load('../../ep5/raw/grillo')
if g_ is not None:L=int(1.0*sr);add(fx,g_[:L]*np.minimum(1,np.arange(L)[::-1]/6000),g1+1.95,.3)
A(whoosh(.3,400,4000),at('h3',.3),.5);spark(at('h3',.4),.1);tickle(at('g2'),BR,.14);A(slide(180,900,2.2),at('g2',.1),.07)
A(thud(),BR,1.2);A(pop(300,.2),BR,.7);A(whoosh(.5,400,4500),BR,.6);[A(boing(),BR+.05+i*.45,.16) for i in range(7)];tickle(BR,at('g2',5.9),.1);[A(wood(140+20*(i%2)),BR+i*.12,.16,(-.3,.3)[i%2]) for i in range(29)]
A(slide(900,200,.25),at('g2',5.95),.12);A(wood(200),at('g2',6.1),.5)
for i in range(6):A(whoosh(.25,900,7000),at('h4',-.5)+i*.07,.3,(-.6,.6)[i%2])
A(whoosh(.55,250,2500),AB,.7);spark(AB+.25,.14);A(sum(np.sin(2*np.pi*f*tt(2.2))*np.exp(-tt(2.2)*k)*g for f,k,g in((196,1.5,1),(310,2,.6),(523,3,.4),(811,4,.3)))/2,AB+.1,.4)
stream(at('c1',.0),at('c1',2.1),.012,2500,9000);A(pop(300,.2),at('c1',2.1),.5);spark(at('c1',2.15),.1);A(slide(520,180,.6),at('c1',3.4),.1);tickle(at('c1',4.3),at('h5',1.9),.04)
A(whoosh(.3,300,2600),at('h5',2.0),.5);A(wood(240),at('h5',2.2),.5);[A(tone(300+rng.integers(0,8)*60,.1,18),at('h5',2.3)+i*.11,.06,(-.3,.3)[i%2]) for i in range(16)];A(slide(1400,120,.55),at('h5',4.05),.16);[A(wood(900),at('h5',4.05)+i*.06,.2) for i in range(9)]
A(whoosh(.5,150,1800),at('h6',-.55),.7);A(wood(150),at('h6',-.28),.5);stream(at('h6'),at('h7',-.4),.007,300,5000)
A(boing(),at('s1',-.12),.25);[A(wood(700+rng.integers(0,600)),at('s1',-.1)+i*.18,.05,-.3) for i in range(12)]
A(whoosh(.25,400,3000),SP+1.25,.5);A(tone(70,1.0,3),SP+1.0,.4);A(slide(300,60,.3),SP+.95,.2)
ca=load('caballo')[:int(1.5*sr)];ca*=np.minimum(1,np.arange(len(ca))[::-1]/8000);A(ca,at('k1',.95),.42);A(thud(),at('k1',-.02),1.2);[A(pop(500+rng.integers(0,900),.06),at('k1')+i*.05,.16,(-.6,.6)[i%2]) for i in range(24)]
A(slide(250,1300,.45),at('h7',-.5),.1);A(pop(900,.15),at('h7',-.03),.5);[A(tone(880,.12,16),at('h7',.3)+i*.35,.06) for i in range(4)];A(slide(500,900,.35),at('h7',1.8),.08)
A(whoosh(.28,400,4500),TQ-.25,.7);A(boing(),TQ,.35);stream(TQ,at('h8',-.5),.045,1500,9000);[A(horn(140,.09),TQ+.1+i*.22,.09) for i in range(5)];tickle(TQ,at('h8',-.5),.12)
A(thud(),JA2,1.0);A(pop(320,.2),JA2,.6);[A(boing(),JA2+.05+i*.45,.15) for i in range(5)]
[A(wood(500+i*60),at('h8',-.52)+i*.04,.18,(-.5,.5)[i%2]) for i in range(12)];stream(at('h8',.0),at('h8',7.3),.006,300,2500);[A(pop(500+rng.integers(0,400),.08),at('h8',.1)+i*.3,.05,-.5) for i in range(14)]
[A(slide(260+80*(i%2),340-80*(i%2),.3),at('h8',2.3)+i*.35,.08) for i in range(6)];tickle(at('h8',2.3),QL-.3,.08);A(slide(700,200,.3),QL-.1,.12);[A(tone(1200,.07,30),QL+.12+i*.2,.12) for i in range(7)]
A(tone(1568,.5,6),JL-.1,.2);A(thud(),JL,1.2);A(whoosh(.4,400,4000),JL,.5);[A(boing(),JL+.05+i*.4,.16) for i in range(4)];tickle(JL,at('r1',-.4),.14)
A(whoosh(.55,120,1500),at('r1',-.5),1.0);A(horn(233,.4),at('r1',-.42),.3)
tm=tt(at('h9',-.4)-at('r1',-.1));A(np.sign(np.sin(2*np.pi*62*tm+2*np.sin(2*np.pi*3*tm)))*bp(rng.standard_normal(len(tm)),60,900)*np.minimum(1,tm*8)*np.minimum(1,(tm[-1]-tm)*8),at('r1',-.1),.1)
[A(horn(f,d),DD+o,g,p) for o,f,d,g,p in((.0,330,.3,.3,-.5),(.12,262,.45,.28,.5),(.3,392,.12,.2,.3),(1.8,330,.25,.2,-.4),(2.0,294,.4,.2,.5),(2.2,392,.1,.16,-.1))]
[A(wood(110+rng.integers(0,60)),at('h9',-.55)+i*.035,.35,(-.5,.5)[i%2]) for i in range(14)];A(thud(),at('h9',-.2),.8)
[A(bp(nz(.05),900,4000)*np.exp(-tt(.05)*60),at('h9',.0)+rng.random()*1.2,.1,rng.random()*1.4-.7) for i in range(50)]
A(slide(700,160,.35),SI-.02,.12)  # se apaga la musica
gi=at('h9',4.2);A(tone(660,.1,18),gi-.15,.12)
if g_ is not None:L=int(1.8*sr);add(fx,g_[:L]*np.minimum(1,np.arange(L)[::-1]/6000),gi+.1,.3)
A(whoosh(.3,400,3500),at('t1',-.6),.5);A(wood(300),at('t1',-.32),.6);A(pop(700,.1),at('t1',-.3),.4)
A(thud(),J,1.0);[A(boing(),J+.1+i*.5,.12) for i in range(8)];tickle(J,at('t1',4.6),.08);[A(wood(200+30*(i%2)),J+i*.11,.1,(-.3,.3)[i%2]) for i in range(20)]
# ba dum tss
for o,s,g in((4.62,tom(130),.7),(4.76,tom(90),.8),(4.92,ride(),.8)):A(s,J+o-.12,g)
A(boing(),at('h10',-.45),.5);A(whoosh(.45,300,3000),at('h10',-.45),.5);[A(pop(520+i*70,.1),at('h10',1.0)+i*.09,.2,(i-3)/6) for i in range(7)];[A(slide(320+90*(i%2),410-90*(i%2),.4)*.7,at('h10',.2)+i*1.013,.07) for i in range(5)];tickle(at('h10',3.55),at('q1',-.5),.08);spark(at('h10',4.5),.1)
A(whoosh(.3,150,1800),at('q1',-.55),.6);A(thud(),at('q1',-.3),1.0);A(slide(200,120,.35),at('q1',-.25),.1);A(thud(),at('q1',.0),1.0)
A(whoosh(.2,500,3500),at('g3',-.1),.5);A(slide(700,350,.4),at('g3',.75),.07);A(tone(98,1.0,3),h11,.3)
A(whoosh(.3,400,4000),h11+1.65,.4);spark(h11+1.75,.1);[A(wood(260+i*60),h11+2.55+i*.19,.4) for i in range(6)];A(slide(300,1200,1.15),h11+2.5,.08)
tickle(at('q2',1.0),QR+2.9,.13);A(slide(250,900,1.6),at('q2',.1),.05);A(thud(),QR,1.2);A(pop(300,.2),QR,.7);[A(boing(),QR+.05+i*.45,.16) for i in range(6)];[A(tone(2093+400*(i%3),.2,14),QR+i*.17,.05,(-.4,.4)[i%2]) for i in range(16)]
A(whoosh(.45,300,3000),at('z',-.4),.6)
v=voc.mean(1);e=np.sqrt(np.convolve(v**2,np.ones(4410)/4410,'same'));q=np.clip(e/.1,0,1)
print({k:round(float(20*np.log10(np.sqrt((mus[int(T[k]*sr):int(T[k]*sr)+2*sr]**2).mean())+1e-9)),1) for k in T});print('fx',{k:round(float(20*np.log10(np.sqrt((fx[int(T[k]*sr):int(T[k]*sr)+2*sr]**2).mean())+1e-9)),1) for k in T})
G=np.ones(N)*1.
o=mus*(1-.58*q)[:,None]*.6+fx*(1-.35*q)[:,None]+voc*1.3
sf.write('mix_raw.wav',np.tanh(o*.9),sr)
