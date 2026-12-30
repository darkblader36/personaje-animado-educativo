import sys;sys.path.insert(0,'..')
from sonido import *
PEP=w('g6_1',12,-.12);LIC=fin('g6_1',.35);CAE=fin('ca_2',.25);BOM=fin('g6_6',.35);PAU=59.55;EMP=fin('gp_1',.35);FEM=EMP+1.75;C1=at('gp_4',-1.0);AG=fin('gp_4',.25);SOL=at('gp_5',-.25);VU=fin('gp_6',.15);EX=VU+.65;PLAY=VU+1.55;E_=LIC+.75;n1=w('g6_3',12)
reloj_horas(.1);aire(2.25,.4,.45)
musica('chisme',2.5,PEP-.05,.85,[(3.7,4.3)],fs=.05);musica('noche',PEP+.1,LIC-.05,1,fs=.1);musica('noir',LIC+.5,at('g6_3',-.35),1.35,[(at('g6_2',-.05),fin('g6_2',-.4))]);musica('cobro',at('g6_3',-.3),CAE+.1,.95,fs=.05);musica('pelea',CAE+.5,at('g6_5',-.35),1.25)
musica('noche',at('g6_5',-.3),at('g6_6',-.3),1);musica('noir',at('g6_6',-.25),BOM-.02,1,fs=.03);musica('mapo',57.55,PAU,.8,fs=.02)
musica('espera',PAU+1.0,EMP,.7);musica('espera',FEM+.5,AG,.85,[(w('gp_4',2),D)],fs=.05);musica('espera',at('gp_5',1.2),fin('gp_5',.3),.8,fs=.1);musica('mapo',VU+.6,D,1,fs=.6)
# refri, brocoli, portazo, pastel
aire(2.75,.25,.3);brillo(2.95,.05);A(boing(),3.15,.08);golpe_(3.85,.9);[A(tone(f,.2,20),3.88+i*.05,.07) for i,f in enumerate((900,1300,1100))];aire(4.2,.25,.3);brillo(4.42,.11);[A(tone(f,.9,4),4.5+i*.09,.06) for i,f in enumerate((1047,1319,1568,2093))]
burbujas(w('g6_1',4),18);A(wood(140),PEP,.5);z=tt(PEP and 4);A(bp(nz(4),90,240)*.5*np.minimum(1,z*3)*np.minimum(1,(4-z)*3),PEP,.12)
[A(tone(4300+100*(i%2),.05,30)*np.sin(2*np.pi*60*tt(.05)),PEP+.25+i*.42+q*.07,.05,.5) for i in range(8) for q in range(3)];burbujas(PEP+1.3,8);A(tone(1200,.2,20),PEP+2.2,.06)
z=tt(2.0);A(bp(nz(2.0),800,7000)*np.sin(np.pi*z/2)**.7,LIC+.3,.14);A(tone(130,1.4,2),E_,.2);aire(E_,.6,.4)
aire(w('ca_1',3,-.05),.3,.45);[A(tone(f,.3,14),w('ca_1',3)+.1+i*.05,.06) for i,f in enumerate((2800,3300,2500,3600))];golpe_(at('g6_2',-.1),.35)
aire(at('g6_3',-.4),.4,.4)
def toca(t,n,g):[(A(wood(150),t+i*.17,g,.2),A(thud(),t+i*.17,g*.5)) for i in range(n)]
toca(n1-.9,3,.35);toca(w('g6_3',17),2,.7);toca(w('g6_3',18,-.05),2,.8);toca(w('g6_3',20,-.05),3,.9);toca(at('g6_4',-.35),2,.4);toca(fin('g6_4',.05),2,.3)
aire(at('g6_4',-.4),.4,.35);burbujas(w('g6_3',11),10);burbujas(w('g6_3',11,.3),14);A(pop(250,.2),w('g6_4',5,.05),.7);A(tone(880,.4,10),fin('ca_2',-.1),.07)
A(slide(160,70,.5),CAE,.3);golpe_(CAE+.55,1.7);A(crash(),CAE+.6,.12);i=0;t=CAE+.5
while t<at('g6_5',-.3):A(thud(),t,.4*rng.random()+.2,rng.random()-.5);A(wood(200+rng.random()*150),t+.03,.14,rng.random()-.5);t+=.055;i+=1
[A(slide(500+rng.random()*300,300,.3),CAE+.6+i*.21,.05,rng.random()-.5) for i in range(11)]
aire(at('g6_5',-.35),.4,.4);[A(ks(76+i%2,.2,.7),w('g6_5',7)+i*.22,.12) for i in range(6)];golpe_(w('g6_5',14),.6);triste(w('g6_5',14,.1),.055)
aire(at('g6_6',-.35),.4,.45);golpe_(w('g6_6',4),.4);A(bp(nz(1.1),200,5000)*np.exp(-tt(1.1)*4),BOM,.9);golpe_(BOM,1);[A(wood(330+40*(i%2)),BOM+.6+i*.11,.22,.3) for i in range(7)];A(slide(900,200,.3),BOM+1.25,.13);golpe_(BOM+1.55,1.3);vidrio(BOM+1.6,.35)
# pausa
z=tt(.45);A(np.sin(2*np.pi*np.cumsum(500*np.exp(-z*7))/sr)*np.minimum(1,(.45-z)*8),PAU-.03,.3);A(tone(1200,.08,40),PAU,.2)
for p in(PAU+.45,PAU+.75):A(tone(2200,.18,28,(1,.5,.4)),p,.35);A(wood(500),p,.3)
A(slide(140,90,1.5),EMP,.12);[A(bp(nz(.22),120,700)*np.hanning(int(.22*sr)),EMP+i*.24,.7) for i in range(7)];[A(slide(240,320,.16),EMP+.1+i*.42,.10) for i in range(4)]
aire(FEM,.4,.4);golpe_(FEM+.45,.9);aire(at('gp_3',-.6),.35,.35);[A(tone(1500,.06,40),w('gp_3',k,.05),.14) for k in(0,2,3,4,5,11)]
aire(C1,.8,.25,500,1500);A(slide(700,420,.4),at('gp_4',.05),.08);A(slide(600,320,.5),w('gp_4',1,.1),.1);[A(tone(f,.7,6),w('gp_4',2)+i*.04,.08) for i,f in enumerate((2093,2489,3136))];golpe_(w('gp_4',3),.8);A(horn(220,.5),w('gp_4',3),.1)
aire(AG,.45,.5);[A(squeak()[:int(.22*sr)],AG+.6+i*.24,.06) for i in range(6)];[A(slide(200,290,.17),AG+.65+i*.4,.13) for i in range(4)]
A(tone(1000,.05,60),SOL,.5);A(wood(700),SOL,.5);tada(SOL+.08,.085);brillo(SOL+.3,.1);aplauso(SOL+.2,2.2,.1);burbujas(at('gp_5',.1),14)
# espera: grillos y chiflido
for i in range(5):
    for q in range(3):A(tone(4300,.05,30),fin('gp_5',.35)+i*.55+q*.07,.07,.5)
for i,(n,d) in enumerate(((79,.22),(81,.22),(83,.22),(79,.5))):A(whistle(n,d),fin('gp_5',1.35)+i*.23,.09)
aire(at('gp_6',-.3),.4,.35);ding(fin('gp_6',-.9),.08);aire(VU,.6,.45);A(slide(90,150,.55),EX,.15);golpe_(PLAY,1.0);A(tone(800,.1,30),PLAY+.03,.25)
exporta()
