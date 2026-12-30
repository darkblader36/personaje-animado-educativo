import sys;sys.path.insert(0,'..')
from sonido import *
DR=fin('b1_3',.35);AG=DR+.75;TK=DR+1.75;PU=TK+.75;PI_=9.75;TR=fin('g4_4',.25);GL=TR+.75;C30=38.75;KD=46.12;cut=w('g5_2',10);FR=fin('b1_6',.15);GI=fin('b1_6',.7);PL=fin('g5_6',.05);FP=at('g5_7',-.55);a=at('b1_5');c1=w('g4_2',17,-.1)
musica('manana',2.4,PI_-.05,.8,fs=.04);musica('poli',at('g4_1',.2),TR+.6,.95,[(at('g4_4',-.2),w('g4_4',12,-.05))]);musica('noche',at('g4_4',-.2),w('g4_4',12),1,fs=.05);musica('noche',GL+1,C30-.1,.55,fe=.8)
musica('noche',C30+2.4,a-.55,.8,fs=.05);musica('drama',a-.1,fin('b1_5',.1),.9);musica('drama',KD+.02,at('ce_3',-.15),1.9,fs=.04);musica('drama',at('am_2',-.1),at('g5_1',-.25),1.6,fs=.1);musica('chisme',at('g5_1',-.15),at('b1_6',-.5),1,[(cut-.05,at('g5_3',-.3)),(w('g5_4',3,-.05),D)])
musica('pelea',at('b1_6',-.4),FR,.7,fs=.02);musica('oeste',GI,at('b1_7',-.1),1,fe=.4,fs=.04);musica('pelea',at('g5_6',-.12),FP,1.25,fs=.02);musica('vals',FP+.35,D,.75,fs=.5)
reloj_horas(.15);aire(2.3,.4,.45)
for i in range(6):A(tone(3000+rng.random()*1800,.12,30),at('b1_3')+i*.42,.05,.2)
aire(DR,.4,.2);[A(tone(f,.35,14),DR+.42+i*.035,.13) for i,f in enumerate((3100,4200,3600,5100,2700))];A(slide(500,220,.4),AG,.12);A(pop(500),TK+.1,.35);A(boing(),TK+.3,.12);[A(thud(),TK+.35+i*.2,.35) for i in range(2)]
[A(squeak()[:int(.16*sr)],PU+.1+i*.34,.05) for i in range(6)];ratata(PU+.1,PI_-.15,.08,.24,300)
A(silbato(.75),PI_-.35,.3);golpe_(PI_+.28,1.2);aire(PI_-.05,.35,.5,3500,400);A(siren(1.6),at('g4_1',.9),.05)
burbujas(w('g4_2',4),16);burbujas(w('g4_2',12),14);aire(c1-.1,.4,.5);musica('cumbia',c1,at('b1_4',-.15),.8);[A(horn(f,.35),c1+.6+i*1.5,.09,.5-i*.5) for i,f in enumerate((392,330,294))];A(slide(900,500,.6),c1+1.4,.08)
aire(at('b1_4',-.15),.35,.5);A(brass(48,.5),fin('b1_4',.02),.0);aire(at('g4_4',-.25),.35,.4);z=w('g4_4',12,-.05);aire(z-.1,.35,.5);A(horn(392,.7),z+.35,.13);A(siren(.8),z+.3,.04);aire(TR-.1,.35,.4)
aire(TR+.05,.6,.4,400,2600);A(slide(260,110,.28),GL,.4);A(pop(180,.2),GL+.12,.9);[A(tone(f,.4,12),GL+.95+i*.05,.09) for i,f in enumerate((3300,4400,3900))];burbujas(w('g4_5',5),18);golpe_(w('g4_5',5),.4)
reloj_horas(C30)
[A(bp(nz(.16),2500,11000)*np.hanning(int(.16*sr)),C30+2.5+i*.17,.16+.1*rng.random(),(-.2,.2)[i%2]) for i in range(4)];A(slide(320,150,.5),a-.5,.08)
aire(fin('b1_5',-.1),.7,.6,150,3000);A(pop(260,.25),fin('b1_5',.5),.5);ratata(KD-.6,KD-.05,.2,.11,120);golpe_(KD,1.6);trueno(KD+.05,.8);trueno(w('am_1',4),.6);trueno(at('am_2',.9),.6);z=tt(5);A(bp(nz(5),250,1400)*(.7+.3*np.sin(2*np.pi*.9*z))*np.minimum(1,z*3)*np.minimum(1,(5-z)*3),KD,.10)
[A(brass(n,.9),fin('am_2',.02),.05) for n in(45,48,51,54)]
aire(at('g5_1',-.2),.4,.4);burbujas(at('g5_1',.3),12);burbujas(at('g5_1',.6),12);A(slide(260,1300,.9),w('g5_1',21),.12);ding(w('g5_1',21,.9),.12)
aire(at('g5_2',-.25),.4,.4);A(ks(40,.7,.9),cut,.7);A(tone(1300,.4,12),cut,.2);A(slide(900,160,.7),cut+.1,.12);[A(horn(420,.16),fin('g5_2',.35)+i*.34,.07) for i in range(3)]
aire(at('g5_3',-.3),.4,.4);ding(w('g5_3',4,-.05),.2);A(ks(45,.6,.8),w('g5_3',4,.5),.5);triste(w('g5_3',4,.75),.08);golpe_(w('g5_3',14,-.1),.35);ticks(w('g5_3',16),fin('g5_3'),.5,.08)
teclas(at('g5_4'),fin('g5_4',-2.2),.16,.09);ding(w('g5_4',3,-.1),.12);A(horn(130,.35),w('g5_4',3,.5),.17);golpe_(w('g5_4',3,.5),.5)
aire(at('b1_6',-.5),.35,.5);aire(w('b1_6',8,-.1),.25,.4);A(ks(33,1.2,.9),FR,.5);z=tt(.5);A(np.sin(2*np.pi*np.cumsum(900*np.exp(-z*6))/sr)*np.minimum(1,(.5-z)*8),FR,.16)
ticks(FR+.3,GI+.8,.5,.16);A(np.convolve(bp(nz(1.5),300,1500)*np.hanning(int(1.5*sr)),[1],'same'),GI,.1);A(slide(70,180,2.4),at('g5_5',.2),.13);golpe_(at('b1_7',-.05),.4)
golpe_(at('g5_6',-.12),1.2);[A(bp(nz(.9),1500,6000)*np.exp(-tt(.9)*2),at('g5_6',i*.7),.13,(-.4,.4)[i]) for i in range(2)];A(horn(330,.9),w('g5_6',3),.07)
t=PL
i=0
while t<FP-.15:
    golpe_(t,.55+.4*rng.random())
    if i%2:A(squeak()[:int(.2*sr)],t+.1,.06,rng.random()-.5)
    if i%3==0:aire(t,.3,.35)
    t+=.24+rng.random()*.14;i+=1
miau(PL+1.2,.25,1.1);vidrio(PL+2.2,.4);[A(boing(),PL+.5+i*.8,.12) for i in range(4)]
for i in range(16):
    t=FP+.15+i*.29
    if not at('g5_7',-.05)<t<fin('g5_7'):A(bp(nz(.09),1800,9000)*np.exp(-tt(.09)*40),t,.22,(-.3,.3)[i%2])
A(tone(180,.5,9),FP+.2,.0)
exporta()
