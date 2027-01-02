import sys;sys.path.insert(0,'../../largo01')
from sonido import *
import sonido
exec(open('../efectos.py').read())
at=lambda k,o=0:T[k]+o
W1=json.load(open('words.json'))
# mismos instantes que parte.js
S1b=at('ru_1',-.25);S1c=at('g1_2',-.2);CARM=w('g1_2',8,-.15);S1d=at('do_1',-.25);S1e=fin('do_1',.15);S2=at('g1_3',-.5)
RAP=w('g1_3',7,-.12);REF=w('g1_3',10,-.1);LLE=w('g1_3',13,-.12);S2c=at('g1_4',-.5);ARR=w('g1_4',3,-.05);OTR=w('g1_4',4,-.15);CAM=w('g1_4',6,-.05)
S3=at('g1_5',-.6);CORTA=w('g1_5',8,-.1);LANZ=w('g1_5',13,-.05);S3b=w('g1_5',16,-.1);TUS=w('g1_5',21,-.08);S3c=at('ba_1',-.15);S3d=fin('ba_1',.12);SUEL=w('g1_6',2,-.05);ESG=w('g1_6',6,-.05)
S4=at('g1_7',-.55);PRO=w('g1_7',9,-.05);S4b=at('az_1',-.55);EXT=w('az_1',3,-.15);FOTO=fin('az_1',.2);S4c=FOTO+.1
S5=at('g2_1',-.75);REV=w('g2_1',6,-.05);SER=w('g2_1',14,-.1);S5b=at('ca_1',-.2);CRED=fin('ca_1',.1);PASA=CRED+.85;S5c=at('g2_2',-.12);S5d=at('g2_3',-.35);TUS2=w('g2_3',1,-.1)
S6=at('g2_4',-.65);S6b=w('g2_4',5,-.1);SANG=w('g2_4',10,-.15);PUL=w('g2_4',14,-.15);S6c=w('g2_4',16,-.1);SUS=at('ru_2',.05);S6d=at('g2_5',-.15);CARA=w('g2_5',6,-.1)
S7=at('g2_6',-.55);DES=w('g2_6',5,-.1);REM=w('g2_6',7,-.1);TIRA=w('g2_6',11,-.1);POC=w('g2_6',20,-.1);S7b=at('g2_7',-.2);N24=w('g2_7',1,-.05);N25=w('g2_7',1,.4);S7c=w('g2_7',7,-.2);S7d=w('g2_7',8,-.12)
S8=fin('g2_7',.3);TUB=S8+.8;APAG=TUB+.45;VOL=TUB+1.95;S8b=at('ru_3',-.3);PER=fin('ru_3',.3);S8d=at('g2_8',-.45);PERR=w('g2_8',5,-.05);S8e=at('g2_9',-.3)
# ---------- musica propia ----------
E.update(
 huapango=dict(b=138,p=['G','C','D7','G'],d={'k':'x.....x...x.....','g':'x.xx.xx.x.xx.xx.','t':'....x.......x...'},bj=('bajo','0.....7...4.....',.4),c=('ks','x.xx.xx.x.xx.xx.',.06),me=('acc',[79,0,83,86,0,83,79,0, 84,0,88,0,86,84,83,0, 81,0,78,0,81,84,0,81, 83,0,79,0,74,0,79,0],.06)),
 vals=dict(b=92,p=['Cm','G7','Fm','G7'],d={'r':'x.......x.......'},bj=('pizz','0.......7.......',.36),c=('pizz','....x.......x...',.14),me=('pizz',[72,0,71,0,72,0,75,0, 74,0,71,0,67,0,0,0, 68,0,72,0,77,0,75,0, 74,0,0,0,67,0,0,0],.15)),
 acuatico=dict(b=168,p=['A','F#m','D','E7'],d={'k':'x...x...x...x...','s':'....x.......x..x','h':'x.x.x.x.x.x.x.x.'},bj=('bajo','0.0.7.0.0.0.7.9.',.34),c=('org','..x...x...x...x.',.024),me=('tw',[81,0,85,88,0,85,81,0, 78,0,81,85,0,81,78,0, 74,78,81,0,86,0,81,0, 80,0,83,0,88,0,0,0],.13)),
 cumbia=dict(b=98,p=['Am','G','F','E7'],d={'k':'x...x...x...x...','g':'x.xxx.xxx.xxx.xx','T':'......x.......x.','t':'..x...x...x...x.'},bj=('bajo','0.....7.4.....7.',.44),c=('acc','..x...x...x...x.',.03),me=('acc',[76,0,81,0,84,83,81,0, 79,0,83,0,81,79,0,0, 77,0,81,0,79,77,0,76, 0,0,80,0,83,0,0,0],.065)),
 minue=dict(b=120,p=['F','C7','Bb','C7'],d={},bj=('pizz','0...4...7...4...',.3),c=('caja','x.......x.......',.05),me=('caja',[84,0,81,0,77,0,81,82, 84,0,79,0,76,0,0,0, 86,0,82,0,77,0,82,0, 84,82,81,79,77,0,0,0],.11)),
 tio=dict(b=84,p=['E7','E7','A7','B7'],d={'k':'x.....x...x.....','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'},bj=('walk','0..0.7..10...7.4.',.5),c=('org','....x.......x...',.03),me=('sax',[64,0,67,68,0,71,0,68, 67,64,0,0,62,0,64,0, 69,0,72,73,0,76,0,0, 71,0,69,0,67,0,64,0],.075)),
 antro=dict(b=126,p=['Em','Em','C','D'],d={'k':'x...x...x...x...','c':'....x.......x...','h':'..x...x...x...x.'},bj=('saw','0.0.0.0.0.0.12.0.',.14),c=('strg','x..x..x...x.x...',.028),me=('chip',[76,0,0,79,0,0,83,0, 81,0,79,0,76,0,0,0, 72,0,0,76,0,0,79,0, 78,0,76,0,74,0,0,0],.045)),
 elev=dict(b=112,p=['CM7','Am7','Dm7','G7'],d={'m':'x.x.x.x.x.x.x.x.','r':'x..x..x...x..x..'},bj=('bajo','0.....7.0.....7.',.34),c=('ep','..x..x....x..x..',.05),me=('mar',[88,0,84,0,79,0,83,84, 86,0,0,0,81,0,0,0, 86,0,81,0,77,0,81,0, 83,0,0,0,79,0,0,0],.11)),
 plaza=dict(b=116,p=['D','A7','A7','D'],d={'k':'x...x...x...x...','c':'..x...x...x...x.','x':'x...............'},bj=('tuba','0...7...0...7...',.36),c=('ks','..x...x...x...x.',.1),me=('whi',[86,0,90,0,93,90,86,0, 85,0,88,0,81,0,0,0, 88,0,85,0,83,81,0,79, 78,0,81,0,86,0,0,0],.055)),
 estadio=dict(b=140,p=['C','F','G7','C'],d={'k':'x...x...x...x...','s':'....x..x....x.xx','x':'x...............'},bj=('tuba','0...7...0...7...',.4),c=('brass','x.....x.x.......',.026),me=('org',[72,0,76,0,79,0,84,0, 81,0,77,0,81,0,84,0, 83,79,83,0,86,0,83,0, 84,0,0,0,84,84,0,0],.06)))
M=musica
M('huapango',0,S1b+.05,1,fe=.02,fs=.04);M('vals',S1b+.1,CARM-.02,.95,fs=.05);M('huapango',CARM,S1e+.1,.95,fs=.1)
M('acuatico',S2+.15,OTR,1,mudo=[(ARR-.02,ARR+.85)],fs=.1);M('acuatico',CAM,S3+.1,.95,fs=.2)
M('cumbia',S3+.15,S4+.1,1,mudo=[(ESG-.35,ESG+.55)],fs=.2);M('minue',S4+.25,PRO-.04,1.05,fs=.03);M('tio',S4b+.05,S5+.05,1,fs=.2)
M('antro',S5+.2,S5b-.02,.9,fs=.05);M('antro',PASA+.05,S5d-.02,.9,fs=.05);M('vals',S6+.1,S6b,.95,fs=.05);M('elev',S6b+.15,S6c,1.05,fs=.05);M('vals',S6d+.05,S7,.8,fs=.1)
M('plaza',S7+.25,S7b+.05,1,fs=.1);M('estadio',S7b+.15,S7c-.02,.95,fs=.03);M('vals',S7d,S8,.8,fs=.2);M('minue',PER+1.3,S8d,.85,fe=.5,fs=.1);M('huapango',at('g2_8',-.1),D,.9,mudo=[(PERR-.1,PERR+.5)],fe=.05,fs=.02)
# ---------- instrumentos que hacen el ruido ----------
def tubaL(t,d,f0=92,f1=58,g=.3,trem=9):
    z=tt(d);f=f0+(f1-f0)*(z/d)**.8+3*np.sin(2*np.pi*trem*z);p=2*np.pi*np.cumsum(f)/sr;y=sum(np.sin(k*p+.3*k)/k**.75 for k in range(1,11))*(.72+.28*np.sin(2*np.pi*trem*2.1*z));y=np.tanh(y*1.1)*np.minimum(1,z*30)*np.minimum(1,(d-z)*14);A(bp(y,45,1500),t,g)
def trompetita(t,n=76,d=.13,g=.1,p=0):A(brass(n,d)*np.minimum(1,(d-tt(d))*30)[:len(brass(n,d))] if 0 else brass(n,d),t,g,p)
def inflar(t,d=.5,g=.09):A(bp(nz(d),900,5000)*np.linspace(.2,1,int(d*sr))[:len(nz(d))],t,g*1.6);A(slide(260,900,d),t,g*.7)
def desinfla(t,d=.6,g=.07):z=tt(d);f=900*np.exp(-z*1.6)+60*np.sign(np.sin(2*np.pi*31*z));A(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*.35*np.minimum(1,(d-z)*9),t,g)
# ---------- 1 ----------
golpe_(.02,.6);A(boing(),.05,.2);[A(pop(400+i*60,.07),.05+i*.05,.22,(i/8-.5)) for i in range(8)];A(slide(300,1300,.5),.05,.07);A(tone(2093,.5,6),w('g1_1',4,.1),.05);desinfla(S1b-.15,.5,.05)
[A(bp(nz(.25),60,260)*np.hanning(int(.25*sr)),S1b+.3+i*.62,.5) for i in range(5)];tubaL(w('ru_1',1,.6),.26,80,62,.08);tubaL(fin('ru_1',-.02),.3,95,74,.1);ticks(S1b+.1,S1c,.34,.07)
A(pop(300,.2),S1c-.05,.4);A(tone(440,.5,6),w('g1_2',2,.1),.06);pasos(CARM,CARM+.55,.13,.25);golpe_(CARM+.6,.55);A(clank(330),CARM+.62,.18);brillo(w('g1_2',12),.05)
[golpe_(S1d+.25+i*.32,.3) for i in range(5)];[A(pop(240+rng.random()*240,.06),S1d+.2+i*.07,.2,rng.random()-.5) for i in range(20)];A(clank(520),S1d+.15,.12)
aire(S1e,1.2,.4,200,2600);A(slide(300,1400,1.1),S1e+.1,.07);A(horn(330,.3),S1e+.25,.1);agua(S1e,1.3,.1,400,4000)
# ---------- 2 ----------
aire(S2-.1,.7,.55,150,2500);agua(S2+.2,RAP-S2-.2,.13,400,6000);inflar(S2+.35,.4);burbujas(S2+.7,12,.12);desinfla(RAP-.3,.45,.05)
golpe_(RAP,.4);ratata(RAP+.05,REF-.05,.16,.055,300);[A(clank(600),RAP+.1+i*.11,.06,(-.4,.4)[i%2]) for i in range(8)]
A(bp(nz(.9),2500,11000)*np.exp(-tt(.9)*2.2),REF,.3);burbujas(REF+.1,18,.13);burbujas(REF+.55,16,.12);A(pop(300,.15),REF,.5)
golpe_(LLE,.35);[A(bp(nz(.05),500,3500)*np.exp(-tt(.05)*40),LLE+.1+i*.16,.22) for i in range(8)];[A(pop(380+rng.random()*200,.05),LLE+.2+i*.1,.15,rng.random()-.5) for i in range(11)]
burbujas(S2c-.05,24,.14);aire(S2c,.5,.35);tubaL(ARR,.72,78,118,.42,11);golpe_(ARR,.5);[A(pop(500+i*70,.06),ARR+.05+i*.05,.2,i/9-.5) for i in range(9)];A(slide(900,500,.3),OTR,.05);aire(CAM,.9,.5,200,3000);A(slide(1100,240,.9),CAM,.09);agua(CAM,S3-CAM+.1,.14)
# ---------- 3 ----------
aire(S3-.05,.45,.4);ding(S3+.45,.14);A(clank(380),S3+.5,.12);inflar(S3+.3,.35,.05);brillo(w('g1_5',3,-.05),.07,(1175,1397,1568,1976,2349));[A(pop(900+i*90,.05),w('g1_5',3)+i*.07,.15) for i in range(5)]
q=CORTA
while q<LANZ-.35:A(wood(240),q,.32);A(tone(2600,.1,30),q,.07);q+=.145
A(boing(),LANZ-.3,.15);aire(LANZ-.03,.5,.45);A(slide(400,1500,.5),LANZ,.07);aire(S3b-.05,.5,.45);A(slide(1700,380,1.2),S3b,.07);[A(slide(500+i*90,800+i*90,.18),TUS+i*.06,.035,(i-2)/3) for i in range(5)]
golpe_(S3c+.05,.5);aplauso(S3c+.1,1.9,.06);tada(w('ba_1',4,-.1),.05)
for i in range(26):A(bp(nz(.05),700,4200)*np.exp(-tt(.05)*55),S3d+.05+i*.11+rng.random()*.04,.2,rng.random()-.5)
q=S3d+.25
for i,(d_,n) in enumerate(((.3,76),(.34,79),(.3,72),(.42,84),(.3,76),(.36,81),(.5,74),(.5,79),(.4,77),(.4,82))):
    if q<ESG-.3 and not(at('g1_6',-.05)<q<at('g1_6',.1)):trompetita(q,n,.12,.1 if q<at('g1_6') else .055,(-.5,.5)[i%2]);A(pop(500+n*3,.08),q+.1,.25,(-.5,.5)[i%2])
    q+=d_
[trompetita(ESG+.95+i*.13,(72,76,79,84,79,84,88)[i],.11,.11,(-.5,.5)[i%2]) for i in range(7)];aire(ESG+.1,1.2,.3,200,2000);[A(pop(300+rng.random()*500,.07),ESG+.2+i*.06,.18,rng.random()-.5) for i in range(18)]
# ---------- 4 ----------
[A(pop(350+i*25,.08),S4-.02+i*.03,.2,rng.random()-.5) for i in range(20)];brillo(S4+.5,.05);brillo(w('g1_7',6),.06);A(slide(500,800,.4),w('g1_7',8),.03)
rasca(PRO-.02,.35);golpe_(PRO+.05,.5);A(tone(110,1.4,1.5,(1,.5,.3)),PRO+.1,.1)
pasos(S4b,S4b+.9,.18,.22);inflar(S4b+.15,.4,.06);[A(slide(700+i*60,300,.3),S4b+.3+i*.07,.03,(i-2)/3) for i in range(5)];[A(bp(nz(.08),1200,5000)*np.hanning(int(.08*sr)),EXT+.1+i*.14,.2) for i in range(8)];trompetita(fin('az_1',-.02),55,.25,.09)
A(tone(2600,.05,50),FOTO+.02,.25);aire(FOTO+.04,.4,.5,2500,11000);A(clank(300),S4c+.2,.15);A(wood(150),S4c+.28,.4)
# ---------- 5 ----------
golpe_(S5+.05,.7);aire(S5+.28,.5,.4);trueno(S5,.2);inflar(S5+.45,.35,.05);A(slide(300,600,.25),REV,.05);A(tone(73,1.6,1.2,(1,.5,.3)),SER,.18);[A(thud(),SER+i*.27,.4) for i in range(4)]
q=S5b
while q<PASA-.05:A(lp(kick(),160) if 'lp' in globals() else kick(),q,.25);q+=60/126
golpe_(S5b+.03,.5);A(slide(400,900,.2),w('ca_1',2),.05);A(pop(640),CRED,.45);A(tone(1568,.4,8),CRED+.08,.1);[A(tone(900,.06,40),CRED+.3+i*.1,.07) for i in range(3)];tada(PASA,.08);A(clank(700),PASA+.05,.15);trompetita(PASA+.5,84,.12,.08,.3)
A(tone(1760,.5,6),fin('g2_2'),.07);rasca(TUS2-.3,.3);aire(TUS2-.05,.5,.3,150,1500);A(tone(65,2.6,.7,(1,.5,.25)),TUS2,.16);ronca(S5d+.3,.07,1.2);ronca(S5d+2.1,.06,1.0);[A(wood(320),S5d+.55+i*.27,.13,.4-i*.06) for i in range(10)]
# ---------- 6 ----------
inflar(S6-.05,.8,.13);A(boing(),S6+.2,.2);A(squeak()[:int(.4*sr)],S6+.6,.03);ticks(S6+.5,S6b,.34,.06);desinfla(S6b-.35,.4,.05)
aire(S6b-.05,.5,.45);ding(S6b+.2,.14);[ding(q-.05,.14) for q in(SANG+.1,PUL)];[A(tone(70,d_,.2,(1,.4,.2)),q,.13) for q,d_ in((S6b+.3,SANG-S6b-.2),(SANG+.5,PUL-SANG-.5),(PUL+.4,.6))];[A(kick(),SANG+.1+i*.42,.5) for i in range(3)];aire(PUL+.05,.9,.3,400,3000);ding(S6c-.02,.18)
z=tt(1.75);A(bp(nz(1.75),500,3800)*np.sin(np.pi*z/1.75)**.6,SUS+.2,.42);desinfla(SUS+.25,1.7,.035);brillo(SUS+1.0,.04);[A(tone(1400+i*130,.25,10),SUS+.6+i*.12,.03) for i in range(6)];ticks(S6c+.3,SUS,.34,.06)
A(tone(2093,.7,5),fin('ru_2',-.1),.07);[A(slide(700,900,.09),CARA+.1+i*.12,.035) for i in range(4)]
# ---------- 7 ----------
aire(S7,.6,.45);inflar(S7+.15,.4,.06)
for q,f in((DES,392),(REM,494),(POC,587)):aire(q-.02,.25,.35);golpe_(q+.12,.5);A(tone(f*2,.7,5),q+.12,.14);A(tone(f*3,.6,6),q+.12,.07)
burbujas(REM+.1,20,.12);agua(TIRA+.1,1.25,.4,350,5500);A(slide(700,300,.4),TIRA,.05);golpe_(TIRA+.45,.3);[A(pop(560+i*120,.09),POC+(-.3,.35,.55)[i],.35) for i in range(3)]
aire(S7b-.05,.45,.45);aplauso(S7b+.1,2.3,.09);[(A(horn(f,.24),q,.13),golpe_(q,.6)) for q,f in((N24,233),(N25,277))];A(horn(349,.7),N25+.28,.13);silbato_=silbato(.4);A(silbato_,N25+.1,.04)
rasca(S7c-.02,.25);grillos(S7c+.3,1,.05);[A(tone(1500,.04,70),S7d+.05+i*.314,.15) for i in range(5)];A(whistle(84,.3),S7d+.2,.03,.4);A(whistle(81,.4),S7d+.6,.03,.4)
# ---------- 8 cierre ----------
aire(S8-.02,.5,.35);tubaL(TUB,1.85,98,50,.5,8);aire(APAG-.15,.45,.3,300,2500);[A(tone(600-i*120,.25,10),APAG+.02+i*.06,.05) for i in range(3)];[A(bp(nz(.14),800,3500)*np.hanning(int(.14*sr)),VOL+i*.05,.15,(i-2)/3) for i in range(5)];golpe_(VOL+.12,.35);grillos(VOL+.4,1,.05)
A(tone(587,.25,9),PER+.05,.03);[A(bp(nz(.16),2200,8000)*np.hanning(int(.16*sr)),PER+.15+i*.2,.16,.2) for i in range(6)];tubaL(fin('na_1',.05),.22,88,70,.13)
aire(S8d-.05,.4,.4);A(boing(),PERR+.02,.15);A(slide(330,200,.5),fin('g2_8',.02),.06);inflar(S8e+.1,.4,.05);desinfla(D-.55,.5,.05);A(slide(1200,300,.4),D-.48,.06);A(clank(300),D-.1,.15)
exporta()
