import sys;sys.path.insert(0,'../../largo01')
from sonido import *
exec(open('../efectos.py').read())
BAN=1.9;PAR=fin('g5_5',.2);DAT=at('g5_6',-.4);JUI=at('g5_7',-.25);DUR_=w('g5_8',8,-.25);OLE=at('g5_9',-.9);PI4=fin('g5_10',.75);RES=PI4+1.85;ROM=fin('b1_10',.25);PHU=at('g7_1',-.35);BOC=at('g7_2',-.3);CEN=at('cl_6',-.25);PIE=fin('g7_3',.25);FAN=at('g7_4',-.3);EXT=at('g7_5',-.3)
musica('mapo',BAN,PAR+.02,1.1,fs=.1);musica('tele',PAR+.5,PAR+1.72,1.1,fs=.02);musica('vals',DAT,JUI,1);musica('chip',JUI,DUR_-.3,.8);musica('tele',at('g5_8'),DUR_-.05,.9,fs=.05);musica('cumbia',DUR_,OLE,1);musica('raro',at('g5_9'),fin('g5_9',.15),.7)
musica('vals',RES,ROM,1.1,fs=.03);musica('chip',ROM+.75,PHU,.9);musica('vals',PHU,BOC,.9);musica('mapo',BOC,CEN,1);musica('vals',CEN,at('cl_7',-.2),1);musica('noir',at('cl_7',-.2),at('g7_3',-.12),1.3,fs=.03);musica('pelea',at('g7_3',-.1),PIE,.9,fs=.03);musica('espera',PIE+1.1,FAN,.9);musica('raro',FAN,w('g7_4',12,-.1),1.2);musica('chip',w('g7_4',12,-.1),EXT,.8);musica('drama',EXT,D-.2,1)
pila(0)
def toc(a,n=3):[A(wood(330),a+i*.16,.6,-.3) for i in range(n)]
toc(BAN+.6);toc(BAN+1.3);toc(at('g5_4',-.55));toc(fin('b1_9',.0),2);[toc(q,1) for q in np.arange(at('g5_4'),fin('g5_4'),.31)];[toc(q,1) for q in np.arange(at('g5_5'),fin('g5_5'),.31)];grillos(PAR,1,.02)
A(slide(300,700,.5),PAR+.55,.12);[A(boing(),PAR+.7+i*.27,.13) for i in range(4)];A(slide(900,150,.45),PAR+1.75,.16);golpe_(PAR+2.2,1.1);A(bp(nz(.6),300,2500)*np.exp(-tt(.6)*6),PAR+2.2,.3)
aire(DAT,.4,.4);tada(DAT+.1,.1);golpe_(w('g5_6',21,-.1),.9);A(horn(196,.4),w('g5_6',21),.05);H=w('g5_6',29,-.1);golpe_(H,.8);[A(squeak(),H+i*.5,.05) for i in range(2)]
[A(wood(260),JUI+.05+i*.22,.8) for i in range(3)];ding(w('g5_7',1),.12);[A(wood(1300),w('g5_7',7)+i*.25,.12) for i in range(7)];tada(DUR_,.13);A(boing(),DUR_+.1,.2);brillo(DUR_+.4,.1)
[A(bp(nz(.05),2500,8000),w('g5_9',1)+0*i,.0) for i in range(1)]
for i in range(6):A(bp(nz(.09),1800,7000)*np.hanning(int(.09*sr)),OLE+.15+i*.13,.3)
A(tone(700,.5,6),fin('g5_9',.35),.05);A(tone(700,.4,8),fin('g5_9',.75),.025);golpe_(at('g5_10',-.05),.7);Z=fin('g5_10',.02);agua(Z,PI4+.35-Z,.5,300,3500);A(slide(700,120,.8),Z+.1,.1);pila(PI4)
# cena: ruido de cubiertos
[A(tone(2400+(i%3)*500,.12,24),RES+.5+i*1.13,.035,(-.4,.4)[i%2]) for i in range(5)]
A(squeak()[:int(.3*sr)],ROM,.16);A(slide(1400,250,.35),ROM,.12);A(ks(76,.5,.6,.98),ROM+.02,.3);V=ROM+.75;pasos(V,V+1.2,.15,.4);golpe_(V+1.25,.9);aire(ROM+2.2,.4,.4);[A(bp(nz(.09),400,2500)*np.hanning(int(.09*sr)),ROM+2.9+i*.2,.35) for i in range(6)];A(pop(180),ROM+4.2,.3)
aire(PHU,.35,.4);tada(w('g7_1',4,-.05),.08);A(slide(700,180,2.2),w('g7_1',12),.06);aire(BOC,.3,.4);q=w('g7_2',8,-.1);aire(q,.35,.6);golpe_(q+.42,1);A(boing(),q+.5,.1)
A(tone(2600,.7,5),CEN+.3,.09);A(kick(),w('cl_7',4),.7);A(kick(),w('cl_7',6),.8);golpe_(at('g7_3',-.12),.9);A(horn(196,.5),fin('g7_3',.02),.06)
vibra(PIE+.05,.5,.35);vibra(PIE+.7,.6,.35);pasos(PIE+1.15,PIE+2.1,.13,.15);A(slide(600,250,.4),PIE+2.2,.12);A(pop(600),PIE+2.6,.4);brillo(PIE+2.65,.1)
vibra(w('g7_4',1),.45,.16,-.3);A(slide(300,900,.9),w('g7_4',7,-.1),.09);A(slide(900,400,.8),w('g7_4',9,.3),.07);aire(w('g7_4',12,-.1),.4,.5);[A(pop(420+i*20),w('g7_4',12,-.1)+i*.05,.25) for i in range(10)];[(A(tone(523+i*60,.12,20,(1,.4)),w('g7_4',17,-.05)+i*.13,.13),vibra(w('g7_4',17,-.05)+i*.13,.1,.12)) for i in range(9)]
[A(pop(600),w('g7_5',k),.35) for k in(4,8)];aplauso(w('g7_5',13),1.2,.08);vibra(fin('g7_5',.35),.8,.4)
exporta()
