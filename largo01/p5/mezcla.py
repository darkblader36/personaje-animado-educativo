import sys;sys.path.insert(0,'..')
from sonido import *
VUE=fin('g9_1',.1);RON=fin('g9_5',.2);AMA=fin('g9_6',.25);DESP=AMA+1.0;CO=at('gf_1',-.35);BOR=fin('b2_7',.9);APA=fin('gf_10',.95)
def rasca(t,d=.4):A(np.sin(2*np.pi*np.cumsum(800*np.exp(-tt(d)*6))/sr)*np.minimum(1,(d-tt(d))*8),t,.2)
musica('epica',.1,VUE+.7,1.25,fs=.1);musica('sueno',5.95,at('g9_2',-.2),1,fs=.2);musica('noche',at('g9_2',-.2),w('ce_5',10,-.05),1.05);musica('espera',w('ce_5',10),at('am_3',-.28),1.1);musica('cumbia',at('am_3',-.25),at('g9_4',-.25),1,fs=.05);musica('noche',at('g9_4',-.2),at('g9_4',.48),.9,fs=.04);musica('drama',at('g9_4',.5),at('g9_5',-.35),1.1)
musica('chisme',at('g9_5',-.3),w('g9_5',26,-.05),.95,fs=.05);musica('pelea',w('g9_5',26),RON,.8,fs=.05);musica('sueno',RON,at('g9_6',-.3),1.2);musica('tele',at('g9_6',-.25),w('g9_6',22,-.12),.8,fs=.05);musica('sueno',AMA,DESP,.8,fs=.05);musica('manana',DESP,at('gf_2',-.3),1)
musica('mapo',at('gf_2',-.25),w('gf_2',22,-.1),.9);musica('sueno',w('gf_2',22),at('gf_3',-.3),.8);musica('manana',at('gf_3',-.25),at('ca_3',-.15),.95);musica('noir',at('ca_3',-.12),at('gf_4',-.1),1.1);musica('manana',at('gf_4',-.05),at('gf_5',-.95),.95);musica('noir',at('gf_5',-.85),w('gf_5',18,-.05),.9,fs=.03)
musica('vals',at('gf_7',-.5),at('b2_6',-.4),.7);musica('manana',at('b2_6',-.35),at('gf_8',-.1),.9);musica('cumbia',at('gf_8',-.08),at('b2_7',-.15),1.3);musica('manana',at('b2_7',-.1),fin('b2_7',.08),.75,fs=.03);musica('manana',at('gf_9',-.25),APA-.02,1.05,fs=.02)
# capitan
aire(.2,1.1,.6,250,3500);tada(.35,.08);golpe_(1.35,1.2);A(clap(),w('g9_1',3,.1),.4);aire(VUE,.35,.7,400,4000);golpe_(VUE+.3,.8);aire(VUE+.3,.7,.8,250,3500)
aire(5.2,.4,.3);[A(bp(nz(.22),800,4500)*np.exp(-tt(.22)*13),5.8+i*.14,.35) for i in range(1)];golpe_(5.82,.7);A(boing(),5.85,.2);[A(thud(),t,.22) for t in(6.05,6.35)]
for i in range(19):A(pop(700+i*30,.07),at('g9_2',.3)+i*.12,.09,(i/18-.5))
ding(w('g9_2',10,-.1),.14);aire(at('g9_3',-.2),.3,.3);[A(wood(900),at('g9_3',-.2)+i*.625,.2) for i in range(1,7)]
for a,g in((at('ce_5'),w('ce_5',3)),(w('ce_5',5),w('ce_5',8))):A(pop(520),a,.35);aire(g,.5,.35,500,3500);golpe_(g+.53,.45);A(tone(2500,.12,30),g+.53,.12)
A(pop(520),w('ce_5',10),.35);A(slide(500,250,.6),w('ce_5',10,.1),.07);aire(at('am_3',-.3),.35,.5);golpe_(at('am_3'),.5);A(boing(),w('am_3',2),.2);tada(w('am_3',5,.05),.07);ticks(w('am_3',5),at('g9_4',-.3),.125,.12)
A(tone(880,.09,14,(1,.3,0)),at('g9_4',.5),.12);golpe_(at('g9_4',.5),1);[A(brass(n,.8),at('g9_4',.5),.06) for n in(48,51,54,57)]
aire(at('g9_5',-.35),.4,.4);[A(bp(nz(.24),1500,6000)*np.hanning(int(.24*sr)),at('g9_5',.5)+i*.63,.16,(-.4,.4)[i%2]) for i in range(11)];burbujas(w('g9_5',6),18);ding(w('g9_5',18),.13);A(horn(196,.3),w('g9_5',21),.14);p=w('g9_5',26)
while p<RON-.1:A(bp(nz(.13),1500,6000)*np.hanning(int(.13*sr)),p,.3);A(squeak()[:int(.15*sr)],p+.07,.05);p+=.24
# ronquido que mueve las cortinas
for i in range(3):
    t=RON+i*2.0
    if t+1.8<at('g9_6',-.2):ronca(t+.05,.24,1.0);aire(t+1.0,.95,.5,200,1500);A(slide(900,500,.6),t+1.1,.05)
aire(at('g9_6',-.35),.35,.4);A(tone(1000,.12,20),at('g9_6',-.1),.1);[A(tone(900+i*40,.07,40),w('g9_6',7,.1)+i*(w('g9_6',13)-w('g9_6',7,.1))/14,.15) for i in range(14)];ding(w('g9_6',14),.12);golpe_(w('g9_6',22),.6)
[A(chi,AMA+.35+i*.21,.06,(i%3-1)*.5) for i in range(5) for chi in(slide(2600+300*(i%2),3500,.09),)];brillo(DESP,.12);tada(DESP+.02,.08);brillo(DESP+.6,.07)
def baja(t):[A(ks(40,.3,.5,.98),t,.3)];A(slide(900,300,.28),t,.08);golpe_(t+.3,.55);A(squeak()[:int(.3*sr)],t+.55,.03)
baja(w('gf_1',4,-.1));baja(at('gf_3',-.05));baja(at('gf_4',.05));[A(tone(3000,.04,60),CO+.2+i*.35,.06,.5) for i in range(16)]
[A(slide(2200,3000,.08),at('gf_2',.4)+i*.36,.07,.3) for i in range(12)];A(pop(600),w('gf_2',9),.4);ding(w('gf_2',9,.05),.1);golpe_(w('gf_2',19,-.03),1.2);A(clap(),w('gf_2',19,-.03),.5);ronca(w('gf_2',22,.75),.17,1.1)
triste(w('gf_3',9,.1),.04);aire(at('ca_3',-.2),.3,.3);k=w('gf_4',5,-.1);aire(k,.6,.7,400,4000);vidrio(k+.7,.4);miau(k+1.0,.13,1.1)
# confidencia
rasca(at('gf_5',-1.0),.3);rasca(w('gf_5',18,-.05));A(tone(140,1.2,2),w('gf_5',20,.8),.1);A(ks(40,.6,.5,.98),at('gf_6',-.15),.4);[A(wood(700),fin('gf_6',.1+i*.25),.3) for i in range(2)];ding(w('gf_7',16),.13)
ding(at('b2_6',-.2),.1);tada(at('gf_8',-.05),.12);aplauso(at('gf_8'),2.2,.13);aire(at('gf_8'),1.2,.6,200,3000);[silbato(.4) is None or A(silbato(.35),at('gf_8',.3)+i*.5,.05) for i in range(2)]
rasca(fin('b2_7',.08));[A(bp(nz(.03),1200,5000)*np.exp(-tt(.03)*150),fin('b2_7',.35+i*.3),.12) for i in range(2)];[A(bp(nz(.13),1500,5000)*np.hanning(int(.13*sr)),BOR+.35+i*.14,.3) for i in range(5)];[A(tone(2300,.05,60),BOR+1.0+i*.09,.2) for i in range(7)];triste(BOR+1.55,.05)
aire(APA-.75,.6,.4,300,2500);A(wood(1300),APA,.9);A(tone(1700,.05,60),APA+.03,.4);[A(tone(4300,.05,30),APA+.7+i*.5+j*.05,.02) for i in range(1) for j in range(3)];[A(pop(700,.05),at('gf_11',d),.25) for d in(-.75,-.25)];A(ks(33,.9,.5,.98),fin('gf_11',.1),.5)
exporta()
