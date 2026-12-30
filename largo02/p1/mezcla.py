import sys;sys.path.insert(0,'../../largo01')
from sonido import *
PA1=fin('g1_4',.35);DEP=PA1+1.95;HIP=fin('g1_5',.25);PA2=fin('b1_3',.35);CAL=PA2+1.75;GYM=at('g1_8',-.35);SOP=fin('g1_9',.25);PA3=SOP+1.5;OID=PA3+1.65;OFI=OID+.55;DIN=at('am_1',-.95);CAB=at('g3_1',-.45);SIL=at('g3_2',-.35);DI2=fin('g3_2',.75);CAR=at('g3_3',-.3);REP=at('g3_4',-.1);LEE=fin('g3_4',.45);EST=at('g3_7',-.4);CAM=at('g3_8',-.35);GRI=at('g3_9',-.4);R0=fin('g3_9',.35)
def rasca(t,d=.4):A(np.sin(2*np.pi*np.cumsum(800*np.exp(-tt(d)*6))/sr)*np.minimum(1,(d-tt(d))*8),t,.2)
def coro(t,d,g=.05):
    for n in(60,64,67,72,76):A(strg(n+12,d,.5),t,g)
def vibra(t,d=.7,g=.3):A(np.sin(2*np.pi*150*tt(d))*(np.sin(2*np.pi*22*tt(d))>-.3)*np.minimum(1,tt(d)*60)*np.minimum(1,(d-tt(d))*40),t,g)
def dingN(t,g=.3):A(tone(1318,.5,7),t,g);A(tone(1975,.7,6),t+.11,g)
def pila(t,sube=0):
    aire(t-.05,.35,.4);n=9
    for i in range(n):A(tone((520+i*60) if sube else (900-i*60),.07,26,(1,.4,.2)),t+.32+i*.085,.13)
    golpe_(t+1.15,.55);A(pop(500),t+.8,.3)
musica('noche',.2,at('g1_3',-.45),.8);musica('chip',at('g1_3',-.4),fin('g1_3',.2),.5,fs=.1);musica('noir',fin('g1_3',.3),PA1-.05,1.1);musica('espera',DEP,HIP,1.15,fs=.05)
musica('magia',HIP+1.2,at('b1_2',-.3),.6);musica('raro',at('b1_2',-.25),PA2,.8,fs=.1);musica('tele',CAL,GYM,.95);musica('oeste',GYM,SOP,.9,fs=.2);musica('sueno',OFI,DIN,1.1,fs=.03);musica('poli',at('am_1',-.3),CAB,1.05)
musica('cumbia',CAB,SIL-.05,.95,fs=.1);musica('pelea',CAR,REP,1.05,fs=.05);musica('sueno',REP+.1,LEE,.9);musica('chisme',LEE+.2,at('g3_6',-.4),.85,fs=.05);musica('espera',at('b1_5',-.9),EST,1);musica('tele',EST+.1,CAM,.95);musica('poli',CAM+.05,w('g3_8',12,-.15),.6);musica('chisme',w('g3_8',12,-.15),GRI,.95);musica('raro',GRI,fin('g3_9',.1),.6,fs=.3)
# gancho
[ronca(t,.12,1) for t in(.7,)];vibra(1.45,.45,.12);aire(at('g1_3',-.4),.35,.5);A(boing(),at('g1_3',-.35),.2);brillo(w('g1_3',8),.08);golpe_(w('g1_3',15,-.05),.5);golpe_(w('g1_3',21),.6);aire(fin('g1_3',.35),.5,.4)
rasca(fin('g1_3',.35),.3);ding(fin('cl_2',.05),.13);A(pop(900,.05),w('cl_2',4),.3)
pila(PA1,1);aire(DEP,.3,.3);A(wood(900),at('b1_1',-.4),.2);[A(tone(3200+i*300,.09,30),DEP+.3+i*.13,.05,.3) for i in range(6)]
# hipnosis
h0=HIP+1.9;h1=at('b1_2',-.35);coro(HIP+.02,1.9,.05);brillo(HIP+.05,.18);aire(HIP+1.2,.5,.4);golpe_(HIP+1.6,.5)
t=h0
while t<h1:A(wood(1500 if int((t-h0)/.11)%2 else 1100),t,.12);t+=.11
[A(slide(300,900,.5),h0+i*(h1-h0)/3.5,.05) for i in range(4)];[A(tone(2100,.5,5),h0+i*(h1-h0)/3.5+.3,.03) for i in range(3)];A(pop(760),at('b1_2',.2),.3);[A(kick(),at('b1_2',.6+i*.35),.35) for i in range(6)];triste(fin('b1_3',.02),.04)
pila(PA2);aire(CAL,.3,.3);D0=w('g1_7',20,-.1);D1=w('g1_7',27);golpe_(w('g1_7',9,-.1),.7);[A(pop(420+(i%5)*60,.05),D0+i*(D1-D0)/35,.22,.3) for i in range(35)];golpe_(w('g1_7',22,-.1),1);A(crash(),w('g1_7',22,-.1),.08)
aire(GYM,.4,.4,200,1500);A(squeak(),GYM+1.0,.05);A(boing(),w('g1_8',12,-.35),.18);triste(fin('g1_8',.0),.05);S=fin('g1_9',.25);aire(S-.05,.4,.25,600,3000);aire(S+.4,.5,.9,400,3500);[A(bp(nz(.16),300,1600)*np.exp(-tt(.16)*22),S+.8+i*.24,.5) for i in range(3)]
pila(PA3);aire(OID+.1,.6,.6,200,2500)
# oficina
[A(pop(500,.06),at('ce_1',-.5)+i*.17,.06) for i in range(3)];dingN(DIN,.5);golpe_(DIN,.5);c=at('am_1',-.3);golpe_(c,1.6);A(crash(),c,.2);A(thud(),c+.05,.8);vidrio(c+.1,.2);A(siren(CAB-c-.3),c+.2,.035)
aire(CAB,.35,.4);aplauso(CAB+.3,2.2,.07);A(horn(233,.4),CAB+.35,.08);golpe_(w('g3_1',7),.6);rasca(w('g3_1',13,-.1),.3);A(boing(),w('g3_1',17),.2);tada(w('g3_1',23),.1)
[A(tone(4300,.05,30),SIL+.4+i*.6+j*.05,.012) for i in range(4) for j in range(3)];dingN(DI2,.5);A(squeak()[:int(.2*sr)],DI2+.05,.07);A(slide(300,1200,.16),DI2+.03,.12)
# carrera
A(silbato(.3),CAR+.02,.09);aplauso(CAR+.2,6.2,.12);t=CAR+.2
while t<w('g3_3',14):A(thud(),t,.28);t+=.185
for k,o in((2,0),):aire(w('g3_3',2),.6,.6);A(boing(),w('g3_3',2,.1),.25);golpe_(w('g3_3',2,.85),.7)
p=w('g3_3',5,.4);golpe_(p,.8);A(slide(900,2400,.45),p,.12);A(slide(1500,800,.2),p+.1,.12);p=w('g3_3',9,.45);aire(p,.5,.7);A(slide(500,1800,.9),p,.1);A(boing(),p+.2,.2);p=w('g3_3',14,.1);A(squeak(),p,.2);A(bp(nz(1.2),1500,6000)*np.exp(-tt(1.2)*1.6),p,.25);tada(w('g3_3',19),.14);aplauso(w('g3_3',19),1.2,.2)
rasca(REP,.45);A(slide(700,180,1.6),REP+.2,.08);golpe_(w('g3_4',7),.7);ding(w('g3_4',7),.12)
for i in range(7):A(bp(nz(.28),700,2600)*np.hanning(int(.28*sr)),LEE+.15+i*.36,.16)
A(pop(700),at('b1_4',.35),.4);ding(at('b1_4',.4),.1);[A(tone(4300,.05,30),at('g3_6',-.3)+j*.05,.02) for j in range(3)];[A(tone(4300,.05,30),fin('g3_6',.2)+i*.5+j*.05,.02) for i in range(2) for j in range(3)];A(pop(520),at('b1_5',-.7),.3);triste(fin('b1_5',.1),.05)
aire(at('g3_7',.1),.4,.4);A(slide(500,1500,.35),at('g3_7',.1),.07);golpe_(w('g3_7',4),.5);vibra(w('g3_7',10,-.05),.8,.35);teclas(w('g3_7',7),w('g3_7',26),.06)
q=w('g3_7',18,-.05);[A(tone(180,.12,14,(1,.6,.5)),q+i*.27,.13) for i in range(12)];golpe_(w('g3_7',26,-.1),.8)
A(pop(600),CAM+.4,.35);golpe_(w('g3_8',7),.8);dingN(w('g3_8',11),.22);[A(pop(500+i*50,.06),w('g3_8',12,-.15)+i*.06,.22) for i in range(10)];a=w('g3_8',20,-.1);b=w('g3_8',30);[A(tone(780+i*50,.1,20),a+i*(b-a)/9.9,.17) or golpe_(a+i*(b-a)/9.9,.2) for i in range(9)];A(tone(1400,.35,3)*(np.sin(2*np.pi*24*tt(.35))>0),w('g3_8',26,-.1),.08)
A(brass(48,.7),w('g3_9',4),.07);l=fin('g3_9',.2);A(tone(220,.4,6),l,.2);[A(tone(4300,.05,30),l+.5+i*.55+j*.05,.03,.4) for i in range(8) for j in range(3)];aire(R0+1.0,2.6,.35,200,1200);[A(bp(nz(.1),1500,5000)*np.exp(-tt(.1)*30),R0+1.2+i*.39,.12) for i in range(7)]
exporta()
