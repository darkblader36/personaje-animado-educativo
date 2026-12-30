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
def surf(t0,t1,mt=[]):  # 160, arena
    ME=[64,64,67,64,71,69,67,64, 64,64,67,64,72,71,69,67, 69,69,72,69,76,74,72,69, 71,71,75,71,78,76,75,71]
    for i,t,b in grid(t0,t1,160):
        if off(t,mt):continue
        c=['Em','Em','Am','B'][(i//8)%4];r={'Em':40,'Am':45,'B':47}[c]
        M(ks(r-12 if i%2==0 else r,.22,.35),t,.32);n=ME[i%32];M(twang(n,.3),t,.19,-.25)
        if i%8 in(0,3,4):M(kick(),t,.38)
        if i%8 in(2,6,7):M(snr(),t,.1)
        M(hat(),t,.07,.35)
        if (i//8)%4==3 and i%8>=4:M(tom(170-20*(i%4)),t,.35,.2)
        if i%16==12:
            for q in(0,b*.66):M(brass(r+24,.16),t+q,.05,.3);M(brass(r+31,.16),t+q,.05,.3)
def novelaM(t0,t1):
    t=t0
    for ch,d in(((57,60,64,69),1.55),((53,57,62,65),.45)):
        for n in ch:M(strg(n,d+.3),t,.028,(-.3,.3)[n%2]);M(organ(n-12,d+.2),t,.018)
        t+=d
    for i,n in enumerate((76,74,72,71,69,68,69)):M(strg(n+0,.42,.06),t0+.05+i*.27,.028,.1)
    def tan(z,ch,d=1.1,g=1):
        for n in ch:M(organ(n,d),z,.075*g);M(brass(n,d*.8),z,.06*g,.2);M(strg(n+12,d,.02),z,.03*g,-.2)
        M(tom(60),z,.8*g);M(tom(48),z,.7*g)
    R=at('d1',1.98);tan(R,(56,59,62,65,44));tan(R+.22,(56,59,62,65,44),.35,.6);tan(at('d1',2.62),(57,60,64,69,45),1.1);tan(at('d1',3.85),(56,60,63,66,44,68),1.2,1.15)
def bossa(t0,t1,mt=[]):  # 132 vecindad
    CH=[(45,60,64,67,71),(50,60,65,69,72),(43,59,62,65,69),(48,59,64,67,71)]
    ME=[76,None,79,None,None,83,None,81,None,79,None,None,77,None,None,None,74,None,77,None,None,81,None,79,None,76,None,None,74,None,71,None]
    for i,t,b in grid(t0,t1,132):
        if off(t,mt):continue
        c=CH[(i//8)%4]
        if i%8 in(0,3,4,7):M(ks(c[0]+(7 if i%8 in(4,3) else 0)-(12 if c[0]>47 else 0),.35,.25),t,.55)
        if i%16 in(0,3,6,10,13):
            for n in c[1:]:M(ks(n,.3,.4),t,.11,.25)
            M(clave(),t,.05,-.4)
        M(hat(.03),t,.05,.4);n=ME[i%32]
        if n:M(whistle(n,b*1.4),t,.07,-.1)
def muzak(t0,t1,mt=[]):  # 104 aerolinea
    CH=[(41,60,64,65,69),(46,62,65,69,74),(43,58,62,65,70),(48,58,64,67,70)]
    for i,t,b in grid(t0,t1,104):
        if off(t,mt):continue
        c=CH[(i//8)%4]
        if i%4==0:M(ks(c[0]-12 if i%8 else c[0],.6,.2),t,.5)
        if i%8 in(0,3,6):
            for n in c[1:]:M(ep_(n,.7),t,.055,(-.3,.3)[n%2])
        n=[84,None,81,79,None,81,None,None,82,None,81,77,None,74,None,None][i%16]
        if n:M(ep_(n,.8),t,.09,.1)
        M(tam(),t,.04,.4)
def alarma(t0,t1,mt=[]):  # 150
    for i,t,b in grid(t0,t1,150):
        if off(t,mt):continue
        M(saw([28,28,40,28,29,28,40,31][i%8]+12,.18,700+min(1,(t-t0)/2)*1500,8),t,.24)
        if i%2==0:M(kick(),t,.6)
        if i%4==2:M(snr(),t,.2)
        M(hat(.03),t+b/2,.08,.3)
        if i%8 in(0,3,6):
            for n in(64,67,70):M(saw(n,.14,3000,9),t,.05,-.3)
def corte(t0,t1,mt=[]):  # 6/8 medieval
    ME=[74,None,76,77,None,76,74,None,72,69,None,None,72,None,74,76,None,74,72,None,71,67,None,None]
    for i,t,b in grid(t0,t1,190):
        if off(t,mt):continue
        c=[(50,57,62,65),(48,55,60,64)][(i//12)%2]
        if i%6==0:M(ks(c[0],.7,.5),t,.45);M(tom(90),t,.4)
        if i%6 in(3,):M(tom(120),t,.25)
        if i%3!=1:M(ks(c[1+(i%3)],.5,.7),t,.14,.3)
        if i%6 in(2,5):M(tam(),t,.07,.4)
        n=ME[i%24]
        if n:M(whistle(n+12,b*1.3),t,.075,-.15);M(ks(n,.4,.8),t,.16,-.3)
def fiesta(t0,t1,mt=[]):  # norteña para los tacos
    for i,t,b in grid(t0,t1,190):
        if off(t,mt):continue
        c=['C','G'][(i//8)%2]
        if i%4==0:M(tuba(RT[c]-(0 if i%8==0 else 5),.3),t,.4)
        if i%4==2:
            for n in C4[c]:M(brass(n,.1),t,.03,.3)
            M(snr(),t,.12)
        n=[76,76,79,None,76,None,72,None,74,74,77,None,74,None,71,None][i%16]
        if n:M(brass(n,.2),t,.06,-.2);M(brass(n+3 if n in(76,) else n+3,.2),t,.045,-.1)
def ventas(t0,t1,mt=[]):  # funk de infomercial 116
    for i,t,b in grid(t0,t1,232):
        if off(t,mt):continue
        c=['F','G','Em','Am'][(i//16)%4];r={'F':41,'G':43,'Em':40,'Am':45}[c]
        if i%16 in(0,3,6,8,11,14):M(saw(r-12+(12 if i%16 in(3,11) else 0),.16,900,9),t,.36)
        if i%8==0 or i%16==10:M(kick(),t,.6)
        if i%8==4:M(snr(),t,.2);M(snap(),t,.3)
        M(hat(.03),t,.055+.03*(i%2),.3)
        if i%16 in(2,5,10,13):
            for n in C4[c]:M(ks(n+12,.1,.9),t,.12,-.35)
        if i%16 in(0,1,3,12):
            for n in C4[c]:M(brass(n+12,.12),t,.035,.25)
def triste(t0,t1,mt=[]):  # piano 70
    ME=[76,None,74,72,71,None,69,None,71,None,72,None,68,None,None,None]
    for i,t,b in grid(t0,t1,140):
        if off(t,mt):continue
        c=[(45,60,64),(41,57,60),(38,57,65),(40,56,62)][(i//4)%4];M(ep_(c[[0,1,2,1][i%4]],1.0),t,.16)
        n=ME[i%16]
        if n:M(ep_(n,1.2),t,.13);M(strg(n-12,.9),t,.016,.2)
CH_=at('l1',2.8);BU=at('l1',4.3);IN=at('h2',3.95);K=at('h3',2.42);MX=at('h4',.25);PF=at('h4',2.62);AL=at('h5',2.0);UY=at('b1',2.62);FL=at('h6',4.75);TC=at('d2',1.85);FA_=at('d2',2.72);l4=at('l4');AV=l4+1.32
surf(0,at('d1',-.5),[(CH_-.02,BU),(at('l2',2.85),at('l2',3.7))])
novelaM(at('d1',0),at('h2',-.5))
bossa(at('h2',.0),at('h4',.2),[(at('h3',1.45),at('v1',-.1)),(at('v1',1.15),at('v2',.1))]);
surf(MX,PF-.1)
muzak(at('c1',.0),at('h5',-.4),[(at('c1',2.68),at('c1',2.9))])
alarma(at('h5',.0),UY-.1)
corte(at('h6',2.05),TC-.05,[(at('h6',4.55),at('h6',4.75))]);fiesta(TC+.2,at('h7',-.6))
ventas(at('h7',-.05),at('h8',3.8))
triste(at('h9',.1),at('h10',.0));surf(at('z',.0),D)
fx=np.zeros((N,2));A=lambda s,t,g,p=0:add(fx,s,t,g,p)
spark=lambda t0,g=.1:[A(tone(f,.5,8),t0+i*.05,g) for i,f in enumerate((1568,1976,2349,3136))]
wood=lambda f=320:tone(f,.12,30,(1,.3,.4))+.3*bp(nz(.12),600,3000)*np.exp(-tt(.12)*60)
squish=lambda:bp(nz(.18),400,3500)*np.exp(-tt(.18)*22)*(1+np.sin(2*np.pi*40*tt(.18)))
def splash(g,t):A(bp(nz(.8),400,5000)*np.exp(-tt(.8)*6)*np.minimum(1,tt(.8)*60),t,g);[A(pop(300+rng.integers(0,500),.08),t+.08+i*.05,g*.35,(-.4,.4)[i%2]) for i in range(7)]
def stream(a,b,g,lo=700,hi=6500):d=b-a;z=tt(d);A(bp(nz(d),lo,hi)*(.8+.2*np.sin(2*np.pi*11*z))*np.minimum(1,z*8)*np.minimum(1,(d-z)*6),a,g)
def amb(f,a,b,rms,fd=.3):
    y=load(f);y=y/np.sqrt((y**2).mean())*rms;X=int(.4*sr);w=np.linspace(0,1,X);L=int((b-a)*sr);z=y.copy()
    while len(z)<L:z=np.concatenate([z[:-X],z[-X:]*(1-w)+y[:X]*w,y[X:]])
    z=z[:L];g=np.minimum(1,np.minimum(np.arange(L),np.arange(L)[::-1])/(fd*sr));A(z*g,a,1)
# letreros: golpe de lucha
for k,o in[('h1',.86),('h1',1.3),('l1',1.88),('m1',.02),('l2',.69),('l2',2.3),('h2',1.64),('h2',2.84),('h2',5.0),('h2',6.05),('h3',.68),('h4',.27),('h4',1.23),('h4',2.95),('c1',.0),('h5',.2),('h5',1.15),('b1',.0),('b1',1.17),('h6',.1),('h6',2.45),('h6',4.62),('h6',5.6),('d2',.3),('h7',.0),('h7',.7),('h7',1.28),('h7',2.72),('l3',.0),('h8',2.37),('h9',1.24),('h9',1.86),('h10',1.48),('h10',1.88),('z',.05),('z',.9)]:
    A(tom(130),at(k,o)+.09,.28);A(bp(nz(.05),1200,7000)*np.exp(-tt(.05)*70),at(k,o)+.09,.18)
bell_=sum(np.sin(2*np.pi*f*tt(1.1))*np.exp(-tt(1.1)*k)*g for f,k,g in((1180,4,1),(1905,5,.6),(2790,7,.5),(4100,9,.3)))/2
amb('crowd',at('l1',-.35),CH_,.04,.25);amb('crowd',BU+.1,at('d1',-.4),.016)
A(whoosh(.45,300,3000),at('l1',-.38),.6);[A(bell_,at('l1',-.15)+i*.17,.2) for i in range(2)]
A(whoosh(.35,500,4000),CH_-.32,.6);A(thud(),CH_,1.2);A(squish(),CH_,.6);A(wood(200),CH_,.7);A(slide(2600,2200,.5)*np.exp(-tt(.5)*6),CH_+.03,.1)
A(slide(300,900,1.25)*(1+.5*np.sin(2*np.pi*14*tt(1.25))),CH_+.25,.05)
stream(BU,at('l2',.3),.05);stream(at('l2',.3),at('d1',-.4),.016);splash(.4,BU);[A(boing(),BU+.02,.25)]
A(whoosh(.2,500,2500),BU+.5,.4);A(pop(300,.15),BU+.6,.4);[A(pop(700+rng.integers(0,500),.05),BU+.8+i*.13,.035,(-.4,.4)[i%2]) for i in range(40)]
A(whoosh(.5,300,2600),at('d1',-.5),.6);amb_r=at('d1',-.1);stream(amb_r,at('h2',-.4),.012,2000,9000)
for z,g in((at('d1',-.25),.3),(at('d1',1.98),.9),(at('d1',3.85),1.0)):A(bp(nz(1.4),40,900)*np.exp(-tt(1.4)*3),z,g)
for i in range(3):A(squish(),at('d1',3.85)+i*.09,.6,(-.4,0,.4)[i]);A(slide(2400,3400,.12),at('d1',3.85)+i*.09,.06)
[A(wood(1200+rng.integers(0,900))*.6,at('d1',3.95)+i*.05,.12,(-.5,.5)[i%2]) for i in range(14)]
for i in range(5):A(whoosh(.2,900,6000),at('h2',-.5)+i*.06,.35,(-.6,.6)[i%2])
A(whoosh(.8,200,2600),IN-.7,.6);A(pop(500,.15),IN+.05,.35);[A(pop(560+i*140,.09),IN+.55+i*.4,.25) for i in range(2)]
A(whoosh(.5,300,2500),at('h3',.3),.6);A(slide(3000,3600,.5)*np.exp(-tt(.5)*5),at('h3',.6),.08)
A(load('wall'),K,1.0);A(thud(),K,1.3);A(boing(),at('v1',-.12),.3);[A(wood(500),at('v2',.0)+i*.09,.12) for i in range(10)]
for i in range(int((PF-MX)/.09)):A(bp(nz(.06),500+300*(i%3),5000)*np.exp(-tt(.06)*35),MX+i*.09,.14+.012*i,(-.5,.5)[i%2]);
[A((boing,thud)[i%2](),MX+.2+i*.27,.25) for i in range(8)];A(slide(200,1500,1.1),PF-1.15,.1)
A(thud(),PF,1.4);A(bp(nz(.9),200,5000)*np.exp(-tt(.9)*5),PF,.6);stream(PF+.1,PF+1.2,.05,2500,9000);[A(pop(400+i*60,.12),PF+.1+i*.07,.2,(-.5,.5)[i%2]) for i in range(10)]
A(whoosh(.9,200,3500),at('h4',3.7),.8)
stream(at('c1',-.1),at('h5',-.4),.035,90,700);[A(tone(f,.9,3.5),at('c1',-.18)+i*.28,.16) for i,f in enumerate((880,698))]
A(slide(300,1200,1.1),at('c1',2.75),.06);A(whoosh(1.2,200,3800),at('c1',2.7),.7);[A(tone(1046,.09,20),at('c1',2.8)+i*.18,.12) for i in range(6)]
A(thud(),at('c1',3.95),1.0);[A(pop(260+rng.integers(0,500),.12),at('c1',3.95)+i*.07,.28,(-.5,.5)[i%2]) for i in range(16)];[A(boing(),at('c1',4.05)+i*.3,.18) for i in range(3)]
A(squish(),at('h5',-.22),.4);A(slide(500,1500,.9),at('h5',.95),.07);stream(at('h5',.95),AL,.03,900,4000);A(wood(180),AL,.9);A(pop(200,.15),AL,.6)
S_=siren(at('b1',1.2)-AL);A(S_,AL+.05,.085)
stream(at('b1',.15),UY-.25,.09);A(slide(180,520,1.7),at('b1',.7),.07);[A(pop(200+rng.integers(0,300),.12),at('b1',.6)+i*.1,.2,(-.5,.5)[i%2]) for i in range(19)]
[A(pop(420-(i%3)*60,.1),UY+.05+i*.45,.22) for i in range(3)];[A(pop(240+rng.integers(0,260),.1),UY+.3+i*.19,.1,(-.5,.5)[i%2]) for i in range(9)];A(pop(330,.1),UY+.95,.3)
splash(.6,at('h6',-.55));A(whoosh(.6,200,2500),at('h6',-.6),.7);stream(at('h6',-.05),at('h6',1.8),.035,1200,8000)
[A(bp(nz(.09),700,3500)*np.hanning(int(.09*sr)),at('h6',.0)+i*.11,.3,(-.4,.4)[i%2]) for i in range(12)];spark(at('h6',1.35),.12);A(slide(700,1100,.35),at('h6',1.8),.1)
[A(wood(260+40*(i%3)),at('h6',2.3)+i*.12,.1,(-.5,.5)[i%2]) for i in range(16)];stream(at('h6',4.35),at('h6',5.3),.06,2200,9000);[A(slide(900+i*140,400,.4),FL+.25+i*.07,.05,(-.5,.5)[i%2]) for i in range(6)]
A(whoosh(.35,300,3000),at('d2',-.05),.4);A(whoosh(.5,150,1800),TC-.1,.8);A(slide(400,1300,.45),TC+.2,.1);A(slide(1300,350,.4),FA_-.42,.1);A(squish(),FA_,.9);A(thud(),FA_,1.3);spark(FA_+.35,.08)
A(slide(5000,120,.25),at('h7',-.6),.12);stream(at('h7',-.38),at('h7',-.03),.16,1500,12000);[A(tone(f,.5,6),at('h7',.05)+i*.07,.08) for i,f in enumerate((1046,1318,1568,2093))]
spark(at('h7',1.4),.12);A(slide(900,350,1.2),at('h7',2.55),.06);A(whoosh(.3,300,2500),at('l3',-.18),.6);A(thud(),at('l3',.08),.8)
A(pop(500,.15),at('h8',-.05),.3);A(squish(),at('h8',1.2),.35);A(squish(),at('h8',2.72),.9);A(thud(),at('h8',2.72),.7);splash(.5,at('h8',2.75));[A(pop(600+rng.integers(0,900),.06),at('h8',2.8)+i*.05,.13,(-.5,.5)[i%2]) for i in range(16)]
A(slide(520,60,.35),l4-.5,.2);g_=load('grillo');add(fx,g_[:int(1.6*sr)]*np.minimum(1,np.arange(int(1.6*sr))[::-1]/6000),l4-.4,.45);[A(wood(140),l4+.75+i*.1,.2+.06*i) for i in range(6)]
A(load('wall')[:int(.7*sr)],AV,.6);[A(thud(),AV+i*.055,.6*(1-i/30),(-.5,.5)[i%2]) for i in range(18)];[A(wood(150+rng.integers(0,220)),AV+i*.04,.3,(-.5,.5)[i%2]) for i in range(26)]
A(pop(300,.15),at('l5',.78),.3);stream(at('l5',.9),at('h10',.75),.015,2500,9000);A(slide(620,470,.22),at('l5',1.75),.06);A(slide(600,430,.3),at('l5',2.05),.06)
stream(at('h10',1.0),at('z',-.2),.03);A(whoosh(.55,300,3000),at('z',-.42),.55)
v=voc.mean(1);e=np.sqrt(np.convolve(v**2,np.ones(4410)/4410,'same'));q=np.clip(e/.1,0,1)
print({k:round(float(20*np.log10(np.sqrt((mus[int(T[k]*sr):int(T[k]*sr)+2*sr]**2).mean())+1e-9)),1) for k in T});print('fx',{k:round(float(20*np.log10(np.sqrt((fx[int(T[k]*sr):int(T[k]*sr)+2*sr]**2).mean())+1e-9)),1) for k in T})
G=np.ones(N)*1.
o=mus*(1-.58*q)[:,None]*.6+fx*(1-.35*q)[:,None]+voc*1.3
sf.write('mix_raw.wav',np.tanh(o*.9),sr)
