import sys;sys.path.insert(0,'..')
from sonido import *
CLI=w('g10_3',14,-.1);BOS=at('g10_5',-.55);DOR=fin('g10_6',.05)
[A(tone(4300,.05,30),.15+j*.05,.02) for j in range(3)];A(wood(1300),.75,.8);A(tone(1700,.05,60),.78,.35);aire(.95,.4,.35);A(pop(420,.2),1.05,.4);A(pop(560,.2),1.4,.35)
musica('noche',.85,BOS,.95,fe=.4,fs=.3);musica('sueno',BOS+.1,D,1.05,fe=.4,fs=1.1)
ding(CLI,.14);aire(CLI-.05,.3,.35);[A(pop(700),CLI+.3+i*.785,.1,-.5) for i in range(3)]
A(ks(40,.6,.5,.98),at('g10_4',-.05),.3);A(slide(420,250,.5),BOS,.05);[A(bp(nz(.25),700,3500)*np.hanning(int(.25*sr)),DOR+i*.3,.2) for i in range(2)]
for i in range(2):
    if DOR+1.0+i*1.5<D-.9:ronca(DOR+.75+i*1.4,.13,.85)
exporta()
