import sys;sys.path.insert(0,'..')
from sonido import *
DESP=at('b2_1',-.25);OFF=fin('g7_4',.3);GT=at('g7_5');CON=fin('g7_5',.25);MAMA=CON+1.7;CHA=fin('g7_6',.15);MAQ=at('g7_8',-.3);C72=fin('g7_8',.3);TIM=fin('g8_5',.2);SIL=at('b2_5',-1.1);CAI=fin('g8_6',.25);GUA=at('g10_2',-.12);SAL=fin('g10_2',.2);TV=w('b2_3',4,-.05);so=w('g8_2',18);cj=w('g8_2',22)
reloj_horas(.1);aire(2.25,.4,.4)
musica('raro',2.4,at('g7_2',-.3),1);musica('espera',at('g7_2',-.2),at('g7_3',-.3),.8);musica('tele',at('g7_3',-.25),w('g7_3',11,-.05),.8,fs=.04);musica('raro',DESP+.3,OFF,.9,fs=.03)
musica('magia',GT-.1,CON-.02,1.1,[(w('g7_5',19,.3),D)],fs=.05);musica('magia',MAMA+.45,at('b2_2',-.1),.9);musica('drama',at('b2_2',-.12),at('g7_6',-.15),1.6,fs=.05);musica('raro',at('g7_6'),CHA,.8,fs=.03);musica('triste' if 0 else 'noche',CHA+1.5,MAQ,.9);musica('chip',MAQ+.05,C72-.05,1.15,fs=.05)
musica('epica',C72+2.4,TV,1.25,fs=.04);musica('espera',TV,at('g8_1',-.2),1.2);musica('chisme',at('g8_1',-.15),at('g8_2',-.25),.95);musica('cumbia',at('g8_2',-.2),cj-.04,.75,fs=.03);musica('mapo',at('g8_3',-.25),fin('g8_3',.25),.95);musica('drama',fin('g8_3',.3),at('g8_4',-.45),1.2)
musica('tele',at('g8_4',-.4),at('b2_4',-.12),.8);musica('epica',at('b2_4',-.1),at('g8_5',-.06),1.1,fs=.03);musica('mapo',at('g8_5',.2),TIM,.85,fs=.05);musica('pelea',TIM,SIL,1.25,fs=.01);musica('cobro',TIM,SIL,.8,fs=.01);musica('sueno',at('b2_5',-.2),CAI,.8,fe=.8,fs=.1);musica('sueno',CAI+1.2,GUA-.05,.7,fe=.4,fs=.1);musica('noir',GUA,SAL,.75,fs=.06)
[aire(w('g7_1',1,-.1)+i*.2,.18,.22,600,3000) for i in range(4)];aire(fin('g7_1',.05),.7,.5,150,2600);A(slide(700,180,1.2),at('g7_2',-.1),.09);[A(squeak()[:int(.3*sr)],at('g7_2',.4)+i*.92,.025,.3) for i in range(6)];burbujas(w('g7_2',3),10)
aire(at('g7_3',-.35),.4,.4);z=w('g7_3',11,-.05);d=DESP-.35-z;A(bp(nz(d),800,9000)*np.minimum(1,(d-tt(d))*20),z,.07);A(tone(1000,.25,2,(1,0,0)),z,.1)
golpe_(DESP,.5);A(slide(300,900,.25),DESP,.15);A(slide(900,60,.7),OFF,.2);A(tone(90,.5,6),OFF,.5)
redoble(OFF+.6,GT-.15,.13);A(wood(700),GT-1.2,.7);A(crash(),GT-.12,.1);aire(w('g7_5',2),.3,.3);brillo(w('g7_5',6),.1);A(crash(),w('g7_5',7),.12);tada(w('g7_5',7,.5),.0);burbujas(w('g7_5',9,.2),14);burbujas(w('g7_5',9,.7),14)
A(pop(500,.2),CON+.05,.6);A(boing(),CON+.05,.22);brillo(CON+.1,.09);A(pop(650),CON+.8,.45);redoble(CON+.95,MAMA,.1);golpe_(MAMA,1.3);[A(brass(n,1.2),MAMA,.09) for n in(38,45,50,53,56)];trueno(MAMA+.05,.5)
aire(at('b2_2',-.2),.35,.5);[A(thud(),at('b2_2')+i*.36,.4) for i in range(8)];aire(CHA-.12,.42,.9,700,5000);A(clap(),CHA+.3,.9);golpe_(CHA+.3,1.2);A(wood(500),CHA+.31,.5);A(slide(800,250,.5),CHA+.4,.1);A(pop(200,.2),CHA+.95,.4);[A(tone(f,.4,10),CHA+1.1+i*.12,.06,(-.4,.4)[i%2]) for i,f in enumerate((2300,2700,2300,2700,2300,2700,2300,2700))]
aire(MAQ-.05,.4,.4);t=MAQ+1.0
while t<C72-.1:
    q=(t-MAQ-1)/(C72-MAQ-1);A(whoosh(.22,500,2600),t,.12+.4*q*q,.7*(1-q));A(tone(1500,.06,40),t,.05+.13*q);t+=.42-.27*q
reloj_horas(C72);golpe_(C72+1.4,1);trueno(C72+2.3,.8);[trueno(at('b2_3',.2+i*1.1),.35) for i in range(2)]
A(tone(1000,.1,20),TV,.2);ding(TV+.1,.1);[A(tone(f,.8,5),w('b2_3',9)+i*.07,.07) for i,f in enumerate((1047,1319,1568,2093))];burbujas(w('g8_1',2),14);burbujas(w('g8_1',9),9)
aire(at('g8_2',-.3),.4,.4);[A(tone(1760,.09,14,(1,.3,0)),at('g8_2',.9)+i*1.45,.09,.4) for i in range(4)];[A(tone(f,.6,6),so-.2+i*.06,.06) for i,f in enumerate((1319,1568,2093))];z=tt(.35);A(np.sin(2*np.pi*np.cumsum(700*np.exp(-z*5))/sr)*np.minimum(1,(.35-z)*8),cj-.05,.2);A(tone(1760,.09,14,(1,.3,0)),fin('g8_2',.08),.12)
aire(at('g8_3',-.3),.4,.4);ronca(at('g8_3',1.0),.06,.9);ding(w('g8_3',8),.12);A(boing(),w('g8_3',11,-.1),.2);[A(tone(1900,.1,14),w('g8_3',11)+i*.2,.1) for i in range(2)];burbujas(w('g8_3',15),14)
a=fin('g8_3',.3);d=at('g8_4',-.4)-a;z=tt(d);A(bp(nz(d),60,900)*(.7+.3*np.sin(2*np.pi*6*z))*np.minimum(1,z*4)*np.minimum(1,(d-z)*4),a,.32);[A(bp(nz(.03),2000,9000)*np.exp(-tt(.03)*150),a+rng.random()*d,.35,rng.random()-.5) for _ in range(26)];[A(bp(nz(.13),1200,5000)*np.hanning(int(.13*sr)),at('ce_4',-1.4)+i*.16,.22) for i in range(11)];triste(fin('ce_4',-.3),.05)
aire(at('g8_4',-.45),.4,.4);A(tone(1000,.12,20),w('g8_4',5,-.1),.12);b=w('g8_4',15,-.2)+.4;e=w('g8_4',19,-.1)+.6;[A(tone(900+i*60,.07,40),b+(e-b)*i/11,.16) for i in range(12)];golpe_(e,.4)
aire(at('b2_4',-.15),.3,.4);golpe_(at('b2_4'),.6);z=tt(.4);A(np.sin(2*np.pi*np.cumsum(800*np.exp(-z*6))/sr)*np.minimum(1,(.4-z)*8),at('g8_5',-.1),.2);A(pop(400),w('g8_5',5),.4);golpe_(w('g8_5',8,.05),1);A(clap(),w('g8_5',8,.05),.4);u=w('g8_5',15,-.1);aire(u-.1,.4,.4);[A(bp(nz(.06),2500,9000)*np.exp(-tt(.06)*50),u+i*.4762+.05,.22,rng.random()-.5) for i in range(7)];A(slide(260,900,2.3),u+.2,.05)
# caos
for i in range(9):trueno(TIM+i*.5,.35+.05*i)
z=tt(SIL-TIM);f=880*(1+.03*np.sin(2*np.pi*6*z))*np.where(z%1.4<.7,1,1.335);A((np.sin(2*np.pi*np.cumsum(f)/sr)+.4*np.sin(4*np.pi*np.cumsum(f)/sr)+.2*np.sin(6*np.pi*np.cumsum(f)/sr))*np.minimum(1,z*5),TIM,.09,-.3);A(siren(SIL-TIM),TIM,.09,.4);ratata(TIM,SIL,.16,.07,200)
[A(bp(nz(.03),1200,5000)*np.exp(-tt(.03)*150),t,.1) for t in(SIL+.35,SIL+.95)];A(tone(4200,2.0,1.2,(1,0,0)),SIL,.012)
A(slide(520,90,.65),CAI,.16);aire(CAI+.1,.55,.4,300,1500);golpe_(CAI+.62,1.9);vidrio(CAI+.75,.12);A(tone(1500,.3,14),CAI+1.2,.09);ronca(CAI+1.35,.13,1.0)
brillo(w('g10_2',7,.1),.1);[A(wood(600+80*(i%2)),SAL+i*.065,.3,-.2-i*.09) for i in range(8)];aire(SAL,.5,.6,300,3500,-.6)
z=tt(.55);A(bp(nz(.55),900,7000)*(.5+.5*np.sign(np.sin(2*np.pi*38*z)))*np.minimum(1,(.55-z)*9),SAL+.85,.22,-.7);A(boing(),SAL+1.35,.12,-.7);ronca(SAL+.7,.14,1.0);redoble(D-1.15,D,.17)
exporta()
