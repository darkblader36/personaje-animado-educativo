import sys;sys.path.insert(0,'../../largo01')
from sonido import *
exec(open('../efectos.py').read())
LUZ=at('g10_1',-.02);CLI=w('g10_2',16,-.1);TRA=w('g10_3',12,-.08);BOS=at('g10_4',-.6);DOR=fin('g10_5',.05)
grillos(.2,3,.03);vibra(.5,.2,.12);A(wood(1300),LUZ,.7);A(tone(1700,.05,60),LUZ+.03,.3);aire(LUZ+.5,.4,.35);A(pop(420,.2),LUZ+.6,.35);A(pop(560,.2),LUZ+1.0,.35)
musica('vals',LUZ+.4,BOS,.9,fe=.4,fs=.3);musica('sueno',BOS+.1,D,1.05,fe=.4,fs=1.1)
ding(CLI,.14);aire(CLI-.05,.3,.35);[A(pop(700),CLI+.3+i*.785,.1,-.5) for i in range(3)]
A(squeak()[:int(.4*sr)],TRA+.2,.03);A(pop(500),TRA+.3,.25);burbujas(w('g10_2',12),10,.06)
A(slide(420,250,.5),BOS,.05);grillos(DOR,3,.02)
for i in range(2):
    if DOR+1.0+i*1.5<D-.9:ronca(DOR+.75+i*1.4,.13,.85)
exporta()
