import sys;sys.path.insert(0,'../../largo01')
from sonido import *
exec(open('../efectos.py').read())
TAQ=1.9;SER=fin('b1_7',.1);AZA=at('g4_4',-.35);SIE=w('g4_4',9,-.2);RUG=fin('g4_5',.45);HIP2=at('b1_8',-.75);CAS=at('g4_8',-.45);EXX=at('g4_9',-.35);VOL=fin('g4_9',.15);LAB=at('g4_10',-.35);OFI=at('ce_2',-.35);COM=at('g4_11',-.2);PI3=fin('g4_11',.55);BOL=PI3+1.85
musica('cumbia',TAQ,AZA,1,fs=.15);musica('chip',AZA+.05,SIE,.7,fs=.03);musica('pelea',SIE+.75,w('g4_4',12,-.1),.75,fs=.05);musica('espera',w('g4_4',12,-.1),at('g4_5',-.35),1.1,fs=.05);musica('pelea',at('g4_5',-.3),RUG,.8,fs=.03)
musica('sueno',RUG+.1,at('g4_7',-.36),1.3,fs=.02);musica('chip',CAS,EXX,.95,fs=.1);musica('tele',EXX,w('g4_9',9,-.4),.8,fs=.1);musica('noir',w('g4_9',9,-.3),w('g4_9',12,-.05),1.1,fs=.05);musica('cumbia',w('g4_9',12),VOL-.02,1.1,fs=.03)
musica('espera',LAB,OFI,1);musica('cobro',OFI,COM,.9);musica('mapo',COM,PI3,1);musica('noir',BOL+.2,fin('g5_1',.3),1.25,fs=.15);musica('raro',fin('g5_1',.35),fin('g5_1',1.45),.9,fs=.03);musica('noir',at('cl_5',-.3),fin('cl_5',.3),1.2,fs=.05);musica('noir',at('g5_3',-.2),D,1)
pila(0);aire(TAQ,.3,.3);[A(bp(nz(.5),2500,8000)*np.hanning(int(.5*sr)),TAQ+.3+i*.55,.035,-.5) for i in range(30)]
A(wood(800),at('g4_1',.1),.2)
t=SER;i=0
while t<at('g4_3',-.35):A(tone(1500+(i%4)*160,.08,30,(1,.5,.3)),t,.16,.3);A(pop(420+i*9,.05),t+.03,.2);t+=.11;i+=1
A(slide(200,700,1.6),SER+.5,.08);tada(SER+2.4,.1);ding(w('g4_3',3,-.05),.12);golpe_(w('g4_3',3,-.05),.5);aire(w('g4_3',5,-.1),.35,.4);P=w('g4_3',5,-.1);[A(tone(1800,.03,70),P+.3+i*.12,.12) for i in range(int((w('g4_3',10)-P)/.12))];golpe_(w('g4_3',10,.35),.7);pasos(w('g4_3',17),fin('g4_3'),.26,.3);ding(w('g4_3',18),.1)
A(bp(nz(.75),700,4500)*(np.sin(2*np.pi*13*tt(.75))>-.2),SIE,.45);A(crash(),SIE+.75,.12);golpe_(SIE+.75,1);A(slide(1700,350,1.9),SIE+.8,.14);aire(SIE+.8,2,.35,300,2500);A(boing(),w('g4_4',12,-.1),.22);A(pop(600),w('g4_4',18,-.1),.35);aire(at('g4_5',-.35),.4,.6)
# tapete
L=HIP2-RUG-.1;agua(RUG,L,.16,1200,7000);n=(HIP2-.1-RUG-.2)/6
for i in range(6):A(bp(nz(n),500,3000)*np.hanning(int(n*sr)),RUG+.2+i*n,.3,(-.5,.5)[i%2]);A(squeak()[:int(.12*sr)],RUG+.2+(i+.93)*n,.04)
musica('mapo',at('g4_7',-.05),CAS+.02,.8,fs=.1);brillo(HIP2-.12,.16);brillo(at('g4_6',-.2),.08);p=at('g4_7',-.35);aire(p-.2,.2,.5);A(clap(),p,1.1);golpe_(p,1.1);rasca(p,.3)
# casino
A(wood(700),w('g4_8',3,.1),.5);A(boing(),w('g4_8',4),.12);t=CAS+.3
while t<w('g4_8',8,.05):A(tone(1200+(int(t*18)%5)*90,.03,60),t,.07);t+=.06
for q in(6,7,8):golpe_(w('g4_8',q,.05),.8);A(tone(196,.3,9,(1,.5,.4)),w('g4_8',q,.05),.2)
q=w('g4_8',9,-.05);tada(q,.14);[A(tone(1568+(i%4)*262,.16,18),q+i*.075,.12,(i%3-1)*.4) for i in range(22)];aplauso(q,1.4,.12);t=w('g4_8',20,-.05)
while t<EXX-.1:A(wood(700),t,.3);t+=.35
# la ex
s=w('g4_9',5,-.1);[A(slide(700,1100,.09),s+i*.35,.13) for i in range(4)];A(slide(300,120,.5),w('g4_9',9,-.4),.06);dingN(w('g4_9',9,-.05),.3);pasos(w('g4_9',12),fin('g4_9',-.1),.17,.35);aire(w('g4_9',12,-.1),.8,.6);rasca(VOL,.4);A(squeak(),VOL+.3,.09);grillos(VOL+.9,2)
i=w('g4_10',10,-.1);[A(slide(600,1500,.09),i+j*.2,.07,-.5) for j in range(14)];A(slide(500,130,.9),w('g4_10',16,-.1),.1);ding(w('g4_10',20,-.1),.13)
aire(OFI,.5,.4,200,2500);[A(bp(nz(.05),2500,8000),OFI+.4+j*.09,.13) for j in range(16)];golpe_(w('ce_2',7,-.05),1);A(horn(196,.35),w('ce_2',7,-.05),.06);aire(COM,.35,.4);tada(COM+.1,.06);A(slide(900,140,.8),w('g4_11',3),.12);golpe_(fin('g4_11',.05),.7)
pila(PI3);A(bp(nz(.5),200,900)*np.hanning(int(.5*sr)),BOL+.05,.5);pasos(BOL+.35,BOL+1.5,.32,.16);brillo(BOL+1.5,.1);A(tone(2600,.7,5),fin('cl_3',.1),.08);[A(kick(),w('cl_4',17)+i*.5,.5) for i in range(4)];A(pop(600),w('cl_4',12,-.1),.25);A(pop(520),w('cl_4',21,-.1),.3)
S=fin('g5_1',.35);[A(bp(nz(.14),3000,9000)*np.hanning(int(.14*sr)),S+.15+i*.12,.22,.4) for i in range(8)];E_=S+1.15;A(slide(300,2600,.3),E_,.18);golpe_(E_,1.1);[A(brass(z,.9),E_,.05) for z in(48,51,54,57)];A(ks(84,.4,.6,.985),E_+.15,.25);A(tone(2600,.7,5),fin('cl_5',.1),.09)
L=fin('cl_5',.35);[A(squeak()[:int(.15*sr)],L+z,.05) for z in(.05,.95,1.85)];grillos(L+.15,4,.02)
exporta()
