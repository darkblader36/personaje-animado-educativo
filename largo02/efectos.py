# Efectos que se repiten en las partes del largo 02 (exec desde mezcla.py, despues de sonido)
def rasca(t,d=.4):A(np.sin(2*np.pi*np.cumsum(800*np.exp(-tt(d)*6))/sr)*np.minimum(1,(d-tt(d))*8),t,.2)
def coro(t,d,g=.05):
    for n in(60,64,67,72,76):A(strg(n+12,d,.5),t,g)
def vibra(t,d=.7,g=.3,p=0):A(np.sin(2*np.pi*150*tt(d))*(np.sin(2*np.pi*22*tt(d))>-.3)*np.minimum(1,tt(d)*60)*np.minimum(1,(d-tt(d))*40),t,g,p)
def dingN(t,g=.3):A(tone(1318,.5,7),t,g);A(tone(1975,.7,6),t+.11,g)
def pila(t,sube=0):
    aire(t-.05,.35,.4);n=9
    for i in range(n):A(tone((520+i*60) if sube else (900-i*60),.07,26,(1,.4,.2)),t+.32+i*.085,.13)
    golpe_(t+1.15,.55);A(pop(500),t+.8,.3)
def grillos(t,n=5,g=.025):[A(tone(4300,.05,30),t+i*.55+j*.05,g,.4) for i in range(n) for j in range(3)]
def pasos(a,b,v=.2,g=.25):
    while a<b:A(thud(),a,g);a+=v
def agua(a,d,g=.12,lo=900,hi=6000):y=bp(nz(d),lo,hi)*np.minimum(1,tt(d)*8)*np.minimum(1,(d-tt(d))*8);A(y,a,g)
