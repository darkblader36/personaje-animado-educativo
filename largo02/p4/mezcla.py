import sys;sys.path.insert(0,'../../largo01')
from sonido import *
exec(open('../efectos.py').read())
OFI=1.9;CLA=at('g7_6',-.4);TIR=fin('g7_7',.35);DER=at('b1_11',-.4);MES=w('g7_8',4,-.15);CAM=at('g7_9',-.35);CUA=at('g7_10',-.3);PI4=fin('g7_11',.35);NOV=PI4+1.85;SUS=at('g9_1',-.2);BOT=w('g9_1',7,-.05);TRA=at('cl_10',-.1);OFF=fin('cl_10',.25);SIL=OFF+1.1;LE=fin('ce_3',.2)
musica('chip',OFI,w('ce_3',6,-.1),.9,fs=.03);musica('sueno',w('ce_3',6,-.1),w('ce_3',9,-.1),1.2,fs=.02);musica('ofi',LE,CLA+.05,.9);musica('ofi',CLA,at('ce_4',-.1),.9,fs=.05);musica('mapo',at('g7_7'),TIR,.9,fs=.1)
musica('raro',DER,at('g7_8',-.05),1.1,fs=.03);musica('mapo',at('g7_8'),MES,.9);musica('chisme',MES,w('g7_8',20,-.15),.9,fs=.03);musica('pelea',w('g7_8',20,-.15),CAM,.85,fs=.05);musica('manana',CAM,w('g7_9',11,-.1),.9);musica('manana',w('g7_9',14,-.1),w('g7_9',18,-.1),.9,fs=.05);musica('epica',w('g7_9',18,-.1),CUA,.8);musica('cumbia',CUA,PI4,.85)
musica('drama',NOV,at('b1_13',-.1),1.25);musica('drama',at('b1_13',-.1),at('am_2',-.3),1.5,fs=.02);musica('vals',at('cl_9',-.3),SUS,.9);musica('mapo',SUS+.8,BOT,.8,fs=.05);musica('cumbia',BOT,TRA,1,fs=.05)
pila(0);a=OFI-.4;i=0
while a<8:
    A(pop(380+(i*97)%420),a,.2,(-.5,.5)[i%2]);i+=1;a+=.2
agua(OFI,LE-OFI+1.5,.05,300,1800);[A(slide(200+i*60,500+i*60,.12),OFI+.8+i*.9,.06) for i in range(4)];miau(w('ce_3',7,.0),.13);A(boing(),w('ce_3',9,-.1),.12);aire(LE-.3,.4,.5);ding(LE+1.05,.13)
A(wood(700),at('g7_6',.1),.3);A(slide(300,560,.6),w('g7_6',11,-.1),.1);golpe_(w('g7_6',14),.5);[A(boing(),w('g7_6',17,-.1)+j*.28,.13) for j in range(3)];A(slide(300,1100,1),w('g7_6',21,.3),.09);ding(w('g7_6',28),.12);A(horn(147,.4),at('ce_4',-.25),.04);tada(w('g7_7',8,-.1),.12);aire(TIR+.1,.6,.6,400,4000);vidrio(TIR+.85,.45);miau(TIR+1.0,.35)
[A(pop(200+j*30),DER+.3+j*.3,.2) for j in range(3)];A(slide(600,200,1.1),DER+.1,.08);A(slide(200,900,.35),at('g7_8'),.12);ding(at('g7_8',.4),.13);aire(MES,.3,.4);P=w('g7_8',20,-.15);[golpe_(P+j*.31,.55) for j in range(9)];[A(pop(300+(j*83)%300),P+j*.2,.2,(-.4,.4)[j%2]) for j in range(12)]
C=w('g7_9',11,-.1);aire(CAM,.35,.4);aire(C-.9,.5,.4);A(squeak()[:int(.12*sr)],C,.1);golpe_(C+.1,.8);A(tone(300,.5,9,(1,.5)),C+.15,.1);D_=w('g7_9',14,-.1);[A(wood(900),D_+j*.09,.2) for j in range(14)];ding(D_+1.3,.12);tada(w('g7_9',18,-.1),.12);[A(tone(900-j*40,.07,24),w('g7_9',25,-.1)+j*.11,.14) for j in range(11)];brillo(w('g7_9',25,1.0),.14)
[A(pop(420+j*60),CUA+.15+j*.12,.3) for j in range(4)];tada(w('g7_10',5,-.05),.1);aplauso(w('g7_10',5),1.3,.1);[A(horn(147,.18),w('g7_10',5,.3)+j*.1,.04) for j in range(1,4)];[A(pop(600),w('g7_11',3,-.1)+j*.15,.35) for j in range(1,4)];pila(PI4)
# telenovela: trueno, lluvia y pitido
def trueno(t,g=.5):y=bp(nz(1.8),40,400)*np.exp(-tt(1.8)*2.2)*(.6+.4*np.sin(tt(1.8)*17));A(y,t,g)
trueno(NOV,.7);agua(NOV,BOT-NOV,.045,1500,9000);agua(BOT-.1,TRA-BOT,.025,1500,9000);q=NOV+.3
while q<at('b1_13',-.2):A(tone(980,.09,8),q,.07);q+=1.05
for z in(.9,1.3):A(bp(nz(.16),400,2600)*np.hanning(int(.16*sr)),NOV+z,.35)
trueno(at('b1_13',-.05),.8);[A(brass(z,.9),at('b1_13',-.05),.05) for z in(45,48,52,57)];trueno(w('am_2',4,-.05),.6);aire(at('am_2',-.3),.3,.5);A(kick(),w('cl_9',15),.7);A(kick(),w('cl_9',16),.6);A(kick(),w('cl_9',18),.7)
rasca(SUS,.4);golpe_(SUS+.05,1);aire(BOT-.1,.4,.6);tada(BOT+.1,.12);c=fin('g9_1',.35);A(wood(1200),c,.7);dingN(c+.05,.35);aplauso(c+.1,1.2,.1);aire(TRA-.5,.4,.5)
golpe_(TRA,.7);A(slide(900,60,.9),OFF,.22);A(tone(2600,.08,20),OFF+.0,.1)
# silencio de verdad: solo un pajarito
def pio(t,g=.05):A(slide(2600,3600,.07),t,g,-.4);A(slide(3700,2900,.09),t+.1,g,-.4)
for z in(1.7,2.1,3.3,3.6,3.85):pio(SIL+z)
pio(fin('b1_14',.5));pio(fin('b1_14',.9));pio(fin('b1_14',1.6),.035)
exporta()
