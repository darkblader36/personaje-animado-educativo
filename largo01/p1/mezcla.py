import sys;sys.path.insert(0,'..')
from sonido import *
L=at('g1_3',-.45);RV=fin('g1_4');H=47.3;O=49.8;LN=at('g2_4',-1.3);TI=fin('g2_5',.25);B=at('g2_6');M_=w('g2_7',6)
musica('noche',.3,L-.05,.85,fs=.05);musica('mapo',L+.05,RV+.25,1);musica('tele',RV+.5,H-.05,.9,[(at('g2_2',-.6),at('g2_3',-.02))]);musica('ofi',O+.55,TI+.8,1,[(w('ce_1',7,-.05),at('g2_4',-.1))],fs=.05)
musica('cumbia',B-.15,at('g2_7',-.3),1.1);musica('tele',at('g2_7',-.3),M_-.1,.9,fs=.05);musica('drama',fin('g2_7',.25),D,1.3,fs=.6)
aire(.12,.5,.35,200,1500);A(boing(),.75,.12);ding(w('g1_2',3),.06)
q=w('g1_2',12);[A(tone(2100 if i%2 else 1700,.07,25),q+i*.075,.13) for i in range(11)]
A(wood(900),L,.6);golpe_(L,.6);aire(L,.3,.4);burbujas(w('g1_3',5),11);burbujas(w('g1_3',9,.2),14);A(boing(),w('g1_4',5,.1),.12)
aire(RV+.15,1.3,.6,200,2600);ratata(RV+.2,RV+1.3,.12,.1,220);brillo(RV+1.4);A(crash(),RV+1.4,.1)
A(squeak()[:int(.3*sr)],at('b1_1',-.15),.05);A(pop(500),w('b1_1',4),.4);burbujas(w('g2_1',6),12);golpe_(w('b1_2',5),.45);aire(w('b1_2',5,-.1),.25,.4)
# tic en el ojo
z=at('g2_2',-.3)
while z<fin('g2_2',.4):A(tone(2600,.06,40),z,.09);z+=.37
A(slide(90,240,2.2),at('g2_2',.4),.10);aire(fin('g2_2',.3),.35,.45);golpe_(fin('g2_2',.7),.3);[A(bp(nz(.09),2500,7000)*np.hanning(int(.09*sr)),fin('g2_2',.85)+i*.1,.3) for i in range(9)];ding(fin('g2_2',1.72),.12)
reloj_horas(H);aire(O,.9,.6,150,3000);A(slide(200,900,.8),O+.2,.09);A(pop(260,.25),O+.9,.6)
teclas(O+1,w('ce_1',7),.16,.42);teclas(LN,LN+.4,.1,.3);A(horn(180,.12),w('ce_1',7),.0);[A(slide(420,240,.16),w('ce_1',7)+i*.24,.09,.6) for i in range(3)];A(bp(nz(.9),300,2000)*(np.sin(2*np.pi*7*tt(.9))>0),fin('ce_1',.05),.10,.6)
aire(LN-.5,.45,.45);A(pop(700),LN+.45,.3);A(tone(2093,.6,6),LN+.95,.14);burbujas(w('g2_4',8),16);burbujas(w('g2_4',8,1.6),12)
aire(TI+.1,.65,.55,3500,500);vidrio(TI+.85,.5);golpe_(TI+.85,.6);miau(TI+1.6,.35)
aplauso(B-.1,1.6,.10);A(tone(2637,.5,7),B+1.4,.08);A(slide(300,700,.2),w('g2_6',14),.12);[A(clap(),w('g2_6',14)+i*.31,.2) for i in range(8)]
aire(at('g2_7',-.35),.4,.45);teclas(at('g2_7'),M_-.3,.1,.17);ding(M_-.08,.3);[A(horn(150,.09),M_+i*.13,.08) for i in range(3)];golpe_(fin('g2_7',.25),1);trueno(fin('g2_7',.3),.4)
exporta()
