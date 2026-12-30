# Musica y efectos sintetizados para los videos largos. Se usa desde pN/mezcla.py (cwd = pN).
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np,librosa,json,soundfile as sf
from scipy.signal import butter,sosfilt,lfilter
_src=open(os.path.dirname(os.path.abspath(__file__))+'/../ep6/mixlib.py').read();_own=open(os.path.dirname(os.path.abspath(__file__))+'/../ep6/mixown.py').read()
sr=44100;D=json.load(open('dur.json'));N=int(D*sr);T=json.load(open('times.json'));WD=json.load(open('words.json'));rng=np.random.default_rng(5)
exec(_src[_src.index('bp=lambda'):_src.index('voc=np.zeros')]);exec(_src[_src.index('def whoosh'):_src.index('mus=np.zeros')])
def add(b,s,t,g=1,pan=0):
    i=int(t*sr)
    if i<0:s=s[-i:];i=0
    s=s[:max(0,N-i)]
    if len(s):b[i:i+len(s),0]+=s*g*(1-max(0,pan));b[i:i+len(s),1]+=s*g*(1+min(0,pan))
exec(_src[_src.index('mus=np.zeros'):_src.index("C4={")]);exec(_own[_own.index('def saw'):_own.index('RT.update')])
exec(_own[_own.index('tam=lambda'):_own.index('def marcha')])
w=lambda k,i,o=0:T[k]+WD[k][i][1]+o;fin=lambda k,o=0:T[k]+WD[k][-1][2]+o
voc=np.zeros((N,2))
NIV={'b':1.0,'g':1.0,'ce':.95,'am':.95,'ca':1.05}
for k,t in T.items():
    y,_=librosa.load('../au/'+k.replace('_','.')+'.mp3',sr=sr);y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.17;add(voc,np.tanh(y*1.3)/1.15,t,NIV.get(k.split('_')[0].rstrip('0123456789pf'),1))
fx=np.zeros((N,2));A=lambda s,t,g,p=0:add(fx,s,t,g,p)
# ---------- secuenciador ----------
Q={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10),'M7':(0,4,7,11),'d':(0,3,6,9)};NO=dict(zip('C C# D Eb E F F# G Ab A Bb B'.split(),range(12)))
def ac(s):
    r=s[:2] if s[:2] in NO else s[:1];return NO[r],Q[s[len(r):]]
def pad(n,d):return strg(n,d,.4)
def marimba(n,d):t=tt(min(d*2,.5));f=m(n);return (np.sin(2*np.pi*f*t)*np.exp(-t*9)+.35*np.sin(2*np.pi*f*3.9*t)*np.exp(-t*24))*np.minimum(1,t*600)
def caja_m(n,d):t=tt(1.4);f=m(n);return (np.sin(2*np.pi*f*t)*np.exp(-t*3.2)+.3*np.sin(2*np.pi*f*3*t)*np.exp(-t*7)+.12*np.sin(2*np.pi*f*5.8*t)*np.exp(-t*14))*np.minimum(1,t*500)
def sax(n,d):
    t=tt(d);f=m(n)*(1+.010*np.sin(2*np.pi*5*t)*np.minimum(1,t*2.2))*(1-.03*np.exp(-t*18));p=2*np.pi*np.cumsum(f)/sr;y=sum(np.sin(p*h)*g for h,g in zip(range(1,9),(1,.8,.65,.5,.3,.22,.12,.08)));return (y*.35+bp(nz(d)[:len(t)],1500,5000)*.03)*np.minimum(1,t*22)*np.minimum(1,(d-t)*14)
def acord(n,d):t=tt(d);return sum(np.where((m(n)*r*t)%1<.5,1.,-1.) for r in(1,1.006))*.22*np.minimum(1,t*40)*np.minimum(1,(d-t)*25)
def bajo(n,d):t=tt(d);p=2*np.pi*m(n)*t;return (np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p)*np.exp(-t*9))*np.minimum(1,t*180)*np.exp(-t*2.4)*np.minimum(1,(d-t)*30)
def pizz(n,d):return ks(n,.35,.55,.985)
def timbal(n,d):return tom(m(n))
rim=lambda:tone(1750,.05,70,(1,.4,.3));guiro=lambda:bp(nz(.13),2500,7000)*(np.sin(2*np.pi*55*tt(.13))>0)*.8;shk=lambda:bp(nz(.06),6000,13000)*np.hanning(int(.06*sr));clap=lambda:bp(nz(.1),900,4500)*np.exp(-tt(.1)*38);crash=lambda:bp(nz(1.6),4000,15000)*np.exp(-tt(1.6)*3)
KIT={'k':(kick,.55,0),'s':(snr,.17,0),'h':(hat,.07,.3),'r':(rim,.13,-.3),'g':(guiro,.08,.4),'m':(shk,.12,-.35),'c':(clap,.2,.1),'t':(lambda:tom(110),.4,-.2),'T':(lambda:tom(75),.5,.2),'R':(ride,.07,.35),'x':(crash,.09,0),'n':(snap,.3,-.1)}
INS=dict(ks=ks,pizz=pizz,mar=marimba,caja=caja_m,sax=sax,acc=acord,bajo=bajo,tuba=tuba,walk=walk,ep=ep_,org=organ,brass=brass,strg=strg,pad=pad,tw=twang,chip=chip,whi=whistle,saw=saw)
E={
 'noche':dict(b=84,p=['Am','Am','Dm','E7'],d={'m':'..x...x...x...x.','r':'....x.......x...'},bj=('pizz','0...7...0...7...',.42),c=('pizz','..x...x...x...x.',.13),me=('caja',[76,0,72,0,71,0,72,0, 69,0,0,0,64,0,0,0, 77,0,74,0,72,0,71,0, 68,0,71,0,76,0,0,0],.10)),
 'mapo':dict(b=112,p=['C','Am','F','G7'],d={'k':'x...x...x...x...','s':'....x.......x...','h':'..x...x...x...x.','m':'x.x.x.x.x.x.x.x.'},bj=('bajo','0..0..7.0..0..5.',.34),c=('ks','..x...x...x..x..',.16),me=('mar',[79,0,76,79,0,81,0,79, 76,0,72,76,0,74,0,72, 77,0,74,77,0,79,0,81, 83,0,79,77,74,0,0,0],.17)),
 'tele':dict(b=100,p=['F','Dm','Bb','C7'],d={'k':'x.....x.x.......','n':'....x.......x...','h':'x.x.x.x.x.x.x.x.'},bj=('walk','0...7...9...7...',.4),c=('ep','..x..x....x..x..',.08),me=('whi',[84,0,81,0,77,0,79,81, 0,0,0,0,77,0,0,0, 82,0,81,0,79,0,77,79, 0,0,0,0,76,0,0,0],.05)),
 'ofi':dict(b=92,p=['Dm7','G7','CM7','A7'],d={'k':'x.....x.x.....x.','r':'x..x..x...x.x...','m':'x.x.x.x.x.x.x.x.'},bj=('walk','0.....7.0.....7.',.4),c=('ep','x..x..x...x..x..',.075),me=('org',[0,0,77,0,76,0,74,0, 71,0,0,74,0,0,0,0, 0,0,76,0,74,0,71,0, 73,0,0,69,0,0,0,0],.03)),
 'cumbia':dict(b=96,p=['Am','E7','E7','Am'],d={'k':'x.......x.......','g':'x.xxx.xxx.xxx.xx','s':'....x.......x...','t':'..............xx'},bj=('bajo','0.....7.0...7...',.42),c=('acc','..x...x...x...x.',.05),me=('acc',[81,0,81,83,84,0,83,81, 80,0,80,81,83,0,0,0, 83,0,83,84,86,0,84,83, 81,0,76,0,81,0,0,0],.075)),
 'poli':dict(b=138,p=['Em','Em','C','B7'],d={'k':'x...x...x...x..x','s':'....x..x....x...','h':'x.xxx.xxx.xxx.xx'},bj=('saw','0.0.12.0.0.10.7.0.',.12),c=('brass','x.....x.........',.06),me=('tw',[64,0,67,0,69,70,69,67, 64,0,0,0,62,64,0,0, 64,0,67,0,72,0,71,67, 66,0,63,0,59,0,0,0],.2)),
 'drama':dict(b=76,p=['Am','F','Dm','E7'],d={'T':'x.......x.......','x':'x...............'},bj=('strg','0.......0.......',.16),c=('strg','x...x...x...x...',.05),me=('strg',[81,0,80,81,84,0,81,0, 77,0,76,77,81,0,0,0, 86,0,84,83,81,0,79,0, 80,0,83,0,88,0,0,0],.075)),
 'chisme':dict(b=104,p=['Dm','Dm','Gm','A7'],d={'n':'....x.......x...','h':'..x...x...x...x.','k':'x.......x.......'},bj=('pizz','0...7...3...7...',.42),c=('pizz','..x.x...x.x...x.',.12),me=('mar',[74,0,77,0,74,0,73,74, 0,0,69,0,0,0,0,0, 79,0,82,0,79,0,78,79, 76,0,73,0,69,0,0,0],.14)),
 'oeste':dict(b=100,p=['Dm','Dm','Bb','A'],d={'k':'x.......x.......','t':'............x.x.'},bj=('tw','0.....0.7.......',.26),c=('ks','....x.xx....x.xx',.11),me=('whi',[81,86,81,86,81,0,0,0, 77,0,79,0,74,0,0,0, 81,86,81,86,81,0,0,0, 77,0,76,72,74,0,0,0],.075)),
 'pelea':dict(b=176,p=['E','E','A','B7'],d={'k':'x...x...x...x...','s':'..x...x...x...xx','h':'x.x.x.x.x.x.x.x.','x':'x...............'},bj=('saw','0.4.7.9.10.9.7.4.',.11),c=('saw','x.x...x.x.x...x.',.035),me=('tw',[76,0,76,79,0,76,74,71, 76,0,76,79,81,79,76,0, 81,0,81,84,0,81,79,76, 83,81,78,75,71,0,0,0],.18)),
 'noir':dict(b=72,p=['Cm7','Ab7','Dm7','G7'],d={'R':'x...x.x.x...x.x.','r':'....x.......x...'},bj=('walk','0...3...7...10...',.46),c=('ep','......x.......x.',.08),me=('sax',[0,0,72,75,79,0,0,78, 77,0,75,72,0,0,0,0, 0,0,74,77,81,0,80,0, 79,0,0,77,75,74,71,0],.075)),
 'cobro':dict(b=126,p=['Cm','Cm','Ab','G7'],d={'k':'x...x...x...x...','s':'....x..x.x..x...','T':'x.......x.......'},bj=('tuba','0...7...0...7...',.36),c=('pizz','..x...x...x...x.',.16),me=('brass',[60,0,63,0,67,0,63,60, 0,0,0,0,0,0,0,0, 60,0,63,0,68,0,67,63, 62,0,59,0,55,0,0,0],.07)),
 'espera':dict(b=88,p=['CM7','Am7','Dm7','G7'],d={'r':'x..x..x...x.x...','m':'x.x.x.x.x.x.x.x.','k':'x.....x.x.....x.'},bj=('walk','0.....7.0.....7.',.38),c=('ks','x..x..x...x..x..',.1),me=('whi',[76,0,79,83,0,81,79,0, 76,0,72,0,0,0,0,0, 77,0,81,84,0,83,81,0, 79,0,77,0,74,0,0,0],.045)),
 'sueno':dict(b=66,p=['CM7','Am7','F','G'],d={},bj=('ep','0...............',.2),c=('pad','x...............',.035),me=('caja',[79,0,76,0,72,0,76,0, 74,0,72,0,67,0,0,0, 81,0,77,0,72,0,77,0, 79,0,74,0,71,0,0,0],.12)),
 'raro':dict(b=80,p=['Am','Abd','Am','Fd'],d={'m':'x.......x.......'},bj=('pizz','0.....6.........',.36),c=('caja','..x...x...x...x.',.05),me=('org',[76,0,75,76,0,0,72,0, 71,0,70,71,0,0,68,0, 76,0,75,76,0,0,79,0, 77,0,74,0,71,0,0,0],.032)),
 'magia':dict(b=108,p=['Dm','A7','Dm','E7'],d={'k':'x...x...x...x...','s':'..xx..xx..xx..xx','x':'x...............'},bj=('tuba','0...7...0...7...',.38),c=('pizz','..x...x...x...x.',.17),me=('whi',[86,0,85,86,89,0,86,0, 85,0,82,0,81,0,0,0, 86,0,85,86,89,0,91,0, 88,0,86,85,83,0,0,0],.05)),
 'chip':dict(b=140,p=['C','Am','F','G'],d={'k':'x...x...x...x...','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'},bj=('chip','0.0.12.0.0.0.12.0.',.07),c=('chip','x.xx.x.xx.xx.x.x',.012),me=('chip',[84,0,83,84,0,79,0,76, 81,0,79,81,0,76,0,0, 77,79,81,0,84,0,81,0, 83,0,79,0,74,0,0,0],.035)),
 'epica':dict(b=120,p=['Dm','Bb','F','C'],d={'k':'x..xx...x..xx...','T':'x..x..x.x..x..x.','s':'..xx..xx..xxxxxx','x':'x...............'},bj=('brass','0.......0...0.0.',.12),c=('strg','x.xxx.xxx.xxx.xx',.028),me=('brass',[74,0,0,77,81,0,0,79, 77,0,0,79,82,0,81,0, 84,0,0,81,77,0,79,81, 79,0,0,0,76,0,79,0],.10)),
 'vals':dict(b=132,p=['F','C7','Bb','C7'],d={'k':'x...........','h':'....x...x...'},st=12,bj=('tuba','0...........',.34),c=('acc','....x...x...',.04),me=('acc',[81,0,82,81,77,0, 79,0,76,0,72,0, 74,0,77,0,82,0, 79,0,76,0,0,0],.06)),
 'manana':dict(b=108,p=['G','Em','C','D7'],d={'k':'x...x...x...x...','c':'....x.......x...','m':'x.x.x.x.x.x.x.x.'},bj=('bajo','0...7...0..0.7..',.34),c=('ks','x..x..x.x..x..x.',.13),me=('whi',[83,0,86,0,83,81,79,0, 76,0,79,0,83,0,0,0, 84,0,83,81,79,0,76,0, 78,0,81,0,86,0,0,0],.05)),
}
def musica(nom,t0,t1,g=1,mudo=(),fe=.08,fs=.35):
    """toca el estilo entre t0 y t1; mudo=[(a,b)] silencios; fe/fs = entrada y salida"""
    s=E[nom];st=s.get('st',16);b=60/s['b']/4;buf=np.zeros((N,2));i=0
    P_=lambda y,t,gg,p=0:add(buf,y,t,gg,p)
    pat=lambda p:[x for x in __import__('re').findall(r'1[0-2]|[0-9x.]',p)]
    bj=pat(s['bj'][1]);
    while t0+i*b<t1:
        t=t0+i*b;bar=i//st;q=i%st;r,cu=ac(s['p'][bar%len(s['p'])]);i+=1
        for k,p in s['d'].items():
            if p[q]=='x':
                if k=='x' and bar%4:continue
                f,gg,pn=KIT[k];P_(f(),t,gg*(1 if q%4==0 else .8),pn)
        # bajo en semitonos sobre la raiz (3a y 7a se ajustan al acorde)
        ins,_,gg=s['bj']
        if q<len(bj) and bj[q] not in'.':
            n=int(bj[q]);n={3:cu[1],4:cu[1]}.get(n,n);L=next((j for j in range(1,st) if bj[(q+j)%st] not in '.'),st);P_(INS[ins](36+r-(12 if r>7 else 0)+(12 if ins in('pizz','tw','ep') else 0)+n,max(.2,L*b*.95)),t,gg)
        ins,p,gg=s['c']
        if p[q]=='x':
            L=next((j for j in range(1,st+1) if p[(q+j)%st]=='x'),st)
            for z,c in enumerate(cu):n=60+(r+c)%12;P_(INS[ins](n if n<70 else n-12,max(.12,min(L*b*.9,3))),t+z*.004,gg,(-.35,.3,-.1,.4)[z])
        ins,me,gg=s['me']
        if q%2==0:
            j=(bar%(len(me)//(st//2)))*(st//2)+q//2;n=me[j]
            if n:
                L=1
                while j+L<len(me) and not me[j+L] and L<4:L+=1
                if (bar//4)%4!=3:P_(INS[ins](n,L*b*2*.92),t,gg,.12)
    z=np.arange(N)/sr;e=np.clip((z-t0)/fe,0,1)*np.clip((t1-z)/fs,0,1)
    for a,c in mudo:e*=1-np.clip((z-a)/.06,0,1)*np.clip((c-z)/.06,0,1)
    mus[:]+=buf*e[:,None]*g
# ---------- efectos ----------
def horn(f,d):t=tt(d);return sum(np.sign(np.sin(2*np.pi*f*r*t)) for r in(1,1.26))*.3*np.minimum(1,t*60)*np.minimum(1,(d-t)*40)
def silbato(d=.9):t=tt(d);f=2350+120*np.sign(np.sin(2*np.pi*34*t));return (np.sin(2*np.pi*np.cumsum(f)/sr)+.15*bp(nz(d),2000,5000))*np.minimum(1,t*60)*np.minimum(1,(d-t)*25)
wood=lambda f=320:tone(f,.12,30,(1,.3,.4))+.3*bp(nz(.12),600,3000)*np.exp(-tt(.12)*60)
def golpe_(t,g=1):A(thud(),t,1.1*g);A(pop(220,.2),t,.5*g);A(bp(nz(.25),200,2500)*np.exp(-tt(.25)*16),t,.4*g)
def brillo(t,g=.1,n=(1568,1976,2349,3136)):[A(tone(f,.6,7),t+i*.05,g,(-.3,.3)[i%2]) for i,f in enumerate(n)]
def aire(t,d=.4,g=.5,a=300,b=3800,p=0):A(whoosh(d,a,b),t,g,p)
def ticks(a,b,p=.5,g=.12):[A(tone(1900 if i%2 else 1500,.05,60),a+i*p,g) for i in range(int((b-a)/p))]
def teclas(a,b,g=.1,v=.14):
    t=a
    while t<b:A(bp(nz(.03),1500,7000)*np.exp(-tt(.03)*120),t,g*(.6+rng.random()*.6),.2);t+=v*(.6+rng.random()*.9)
def burbujas(t,n,g=.09):[A(pop(420+i*45,.06),t+i*.022,g,(i/n-.5)*.7) for i in range(n)]
def vidrio(t,g=.3):[A(tone(1800+rng.random()*4200,.5,9+rng.random()*8),t+rng.random()*.22,g*.35,rng.random()*1.2-.6) for _ in range(14)];A(bp(nz(.4),3000,12000)*np.exp(-tt(.4)*14),t,g)
def miau(t,g=.2,s=1):
    d=.75;z=tt(d);f=(560+330*np.sin(np.pi*np.clip(z/d*1.15,0,1))**1.2)*s;p=2*np.pi*np.cumsum(f)/sr;A(sum(np.sin(p*h)*a for h,a in((1,1),(2,.7),(3,.45),(4,.25)))*np.minimum(1,z*14)*np.minimum(1,(d-z)*7),t,g*.5)
def trueno(t,g=.7):z=tt(2.2);A(bp(nz(2.2),35,260)*np.exp(-z*1.6)*(1+.6*np.sin(2*np.pi*5*z)),t,g*2.2);A(bp(nz(.3),600,6000)*np.exp(-tt(.3)*14),t,g*.6)
def redoble(a,b,g=.1):[A(snr(),a+i*.052,g*(.35+.65*i*.052/(b-a))) for i in range(int((b-a)/.052))]
def tada(t,g=.09,L=(55,59,62,67,71)):[A(brass(n,.16),t,g) for n in L];[A(brass(n,1.1),t+.18,g) for n in L];A(crash(),t+.18,.1)
def triste(t,g=.13):[A(brass(n,.34 if i<3 else 1.1),t+i*.36,g) for i,n in enumerate((58,57,56,55))]
def ratata(a,b,g=.2,v=.13,f=150):[A(wood(f+20*(i%2)),a+i*v,g,(-.3,.3)[i%2]) for i in range(int((b-a)/v))]
def ding(t,g=.16):A(tone(1318,.5,7),t,g);A(tone(1760,.7,6),t+.11,g)
def reloj_horas(t0,g=1):
    aire(t0-.05,.5,.5)
    for i in range(26):A(tone(1300+i*24,.04,70),t0+.15+1.2*(i/26)**.8*.98,.13*g)
    golpe_(t0+1.36,.9);[A(tone(f,1.4,2.6),t0+1.36,.16*g) for f in(392,523,659)]
def aplauso(a,d,g=.12):
    z=tt(d);e=np.minimum(1,z*4)*np.minimum(1,(d-z)*3);y=np.zeros(len(z))
    for _ in range(int(d*70)):
        c=clap();i=int(rng.random()*(len(y)-len(c)));y[i:i+len(c)]+=c*(.4+rng.random()*.6)
    A(y*e,a,g,0)
def ronca(t,g=.16,d=1.5):z=tt(d);A(bp(np.sign(np.sin(2*np.pi*(38+9*z)*z))*(.6+.4*rng.random(len(z))),90,900)*np.sin(np.pi*z/d)**1.3,t,g);A(slide(700,420,.8),t+d+.2,g*.18)
def exporta(gm=.8,gv=1.5):
    # la musica baja sola cuando alguien habla
    e=np.abs(voc[:,0]);k=int(.02*sr);r=np.sqrt(np.convolve(e**2,np.ones(k)/k,'same')[::k]);o=np.zeros(len(r));p=0
    for i,v in enumerate(r):v=min(1,v/.05);p+=(v-p)*(.5 if v>p else .035);o[i]=p
    d=1-.56*np.interp(np.arange(N),np.arange(len(o))*k,o);y=voc*gv+mus*gm*d[:,None]+fx*.85*(1-.25*(1-d)[:,None]);f=int(.02*sr);y[-f:]*=np.linspace(1,0,f)[:,None];sf.write('mix_raw.wav',y,sr)
