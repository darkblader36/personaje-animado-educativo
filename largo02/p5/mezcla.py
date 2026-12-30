import sys;sys.path.insert(0,'../../largo01')
from sonido import *
exec(open('../efectos.py').read())
C1=at('g9_3',-.35);C2=at('g9_4',-.35);C3=at('g9_5',-.35);C4=at('g9_6',-.5);CAJ=fin('g9_6',.7);TI=fin('b1_16',.15);VOL=at('b1_16',2.35);BRI=at('g9_8',-1.35);NO_=at('g9_9',-.05);PI=fin('g9_9',.5);SOF=PI+1.85;NEG=fin('g9_12',.95);GU=CAJ+1.3
def pio(t,g=.05):A(slide(2600,3600,.07),t,g,-.4);A(slide(3700,2900,.09),t+.1,g,-.4)
musica('manana',.15,C1,1);musica('chip',C1,C2,.8,fs=.1);musica('mapo',C2,w('g9_4',3,-.05),.9,fs=.02);musica('vals',w('g9_4',3,.35),C3,1);musica('sueno',C3,w('g9_5',6,-.1),1.1,fs=.03);musica('mapo',w('g9_5',9,-.1),w('g9_5',11,-.1),.8,fs=.05);musica('vals',w('g9_5',11,-.1),w('g9_5',20,-.15),.8,fs=.03);musica('epica',w('g9_5',20,-.15),C4,.8);musica('sueno',C4,CAJ,.9)
musica('manana',CAJ,at('g9_7',-.05),1,fs=.05);musica('cumbia',at('g9_7',-.05),at('b1_16',-.1),1);musica('noir',at('b1_17'),NO_,1.1,fs=.03);musica('epica',NO_,PI,.9,fs=.05);musica('noir',SOF,NEG-.25,1.05,fs=.25)
for z in(.3,.9,1.6):pio(z)
agua(.6,4.5,.04,1500,7000);A(slide(900,200,.6),w('g9_2',8),.09);golpe_(w('g9_2',9,.1),.5);tada(w('g9_2',10,-.1),.1)
aire(C1,.35,.4);[A(pop(420+i*60),C1+.2+i*.08,.25) for i in range(5)];of=w('g9_3',1);[(A(wood(500),of+i*.22,.35),A(slide(700,200,.4),of+i*.22+.05,.05)) for i in(0,1,3,4)];ding(w('g9_3',7,-.1),.12);aire(w('g9_3',12,-.1),.3,.5);A(pop(600),w('g9_3',12,.3),.35);triste(fin('g9_3',-.1),.03)
aire(C2,.35,.4);g=w('g9_4',3,-.05);A(slide(1500,120,.45),g,.16);golpe_(g+.15,.7);A(horn(147,.3),g+.35,.04);tada(w('g9_4',12,-.05),.08);aire(w('g9_4',19,-.2),.35,.5);brillo(w('g9_4',30,-.1),.12);A(pop(500),w('g9_4',30,.15),.3)
aire(C3,.35,.4);A(pop(600),w('g9_5',5,-.55),.35);d=w('g9_5',6,-.1);A(boing(),d,.12)
def riing(t,n,gg=.07):[A(tone(2100+(i%2)*350,.05,24,(1,.5,.4)),t+i*.045,gg) for i in range(int(n/.045))]
riing(w('g9_5',8),1.0,.06);D_=w('g9_5',20,-.15);golpe_(D_,1);A(bp(nz(1.2),60,700)*np.sin(np.pi*tt(1.2)/1.2)*(.6+.4*np.sin(tt(1.2)*60)),D_+.1,.5);riing(D_+.6,1.2,.05);aire(w('g9_5',11,-.1),.3,.3)
A(wood(300),GU,.7);golpe_(GU,.4);A(bp(nz(.3),200,900)*np.hanning(int(.3*sr)),GU-.28,.3);tada(at('g9_7',-.05),.13);aplauso(at('g9_7'),1.6,.12)
rasca(at('b1_16',-.05),.3);A(tone(1200,.05,40),TI+.6,.0);t=TI+.3
while t<BRI-.2:A(wood(1500),t,.12);A(wood(1200),t+.45,.09);t+=.9
A(squeak()[:int(.5*sr)],VOL+.1,.025);A(squeak()[:int(.5*sr)],VOL+.8,.025);brillo(BRI-.1,.12);coro(BRI,1.35,.05);coro(at('g9_8',.25),2.2,.03)
aire(NO_+.1,1.7,.6,200,1800);A(slide(700,110,1.7),NO_+.15,.1);golpe_(NO_+1.95,1.2);A(crash(),NO_+1.95,.1);pila(PI,1);dingN(PI+1.2,.25)
aire(SOF,.3,.3);[A(bp(nz(.14),3000,9000)*np.hanning(int(.14*sr)),fin('b1_2',.15)+i*.13,.16,.5) for i in range(5)];ding(w('g9_11',6,-.1),.1);A(slide(400,60,.5),NEG-.4,.15);golpe_(NEG,.5)
A(tone(1318,.2,16),NEG+.7,.12);A(tone(82,D-NEG-1.0,.35,(1,.4)),NEG+.8,.09);vibra(NEG+.75,.18,.15);A(kick(),NEG+1.6,.4);A(kick(),NEG+1.95,.35);A(kick(),NEG+2.7,.4);A(tone(2600,.6,6),fin('cl_11',.12),.07)
exporta()
