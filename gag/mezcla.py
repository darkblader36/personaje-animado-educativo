# Musica y efectos de los chistes + empalme con la mezcla original. Uso: python3 ../gag/mezcla.py <mezcla_original.wav> <salida.wav>
import sys,os,json,re,ast,subprocess,tempfile,numpy as np,soundfile as sf,librosa
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));e=os.path.basename(os.getcwd());old,out=map(os.path.abspath,sys.argv[1:3]);G=json.load(open('gag/gag.json'))
td=tempfile.mkdtemp();json.dump(G['D'],open(td+'/dur.json','w'));json.dump(G['T'],open(td+'/times.json','w'));os.symlink(os.path.abspath('gag/au'),td+'/au');os.chdir(td)
exec(open(R+'/ep6/mixlib.py').read())
src=open(R+'/ep6/mixown.py').read();tr=ast.parse(src)
for n in tr.body:
    if isinstance(n,ast.FunctionDef) or (isinstance(n,ast.Assign) and isinstance(n.value,ast.Lambda) and n.targets[0].id not in('load','at')):exec(ast.unparse(n))
RT.update(Em=40,Cm=36,Gm=43,Bm=35);C4.update(Em=(59,64,67),Gm=(58,62,67),Bm=(59,62,66),Cm=(60,63,67))
fx=np.zeros((N,2));A=lambda s,t,g,p=0:add(fx,s,t,g,p)
w=lambda k,i,o=0:T[k]+G['W'][k][i][1]+o;I=[(g['t0'],g['t0']+g['d']) for g in G['ins']]
def golpe(t,ns=(38,45,50,53),g=.09):
    for n in ns:M(brass(n,1.0),t,g)
    M(tom(55),t,.8);A(bp(nz(.9),200,5000)*np.exp(-tt(.9)*5),t,.07)
def triste(t,ns=(65,64,63,62),g=.08):  # trombon triste
    for i,n in enumerate(ns):
        d=.9 if i==len(ns)-1 else .24;z=tt(d);A(brass(n-12,d)*(1+(.35*np.sin(2*np.pi*7*z) if i==len(ns)-1 else 0)),t+i*.23,g)
def acorde(t,ns,d,g=.05,a=.2):
    for i,n in enumerate(ns):M(strg(n,d,a),t,g,(-.3,.3)[i%2])
def llanto(a,b):
    t=a
    while t<b:A(tone(1300+rng.uniform(-200,300),.12,25),t,.03,rng.uniform(-.5,.5));t+=.13
rasca=lambda t:(A(slide(1900,300,.16)+.5*bp(nz(.16),1500,6000),t,.13),A(slide(350,1500,.09),t+.15,.08))
def multitud(a,b,g):z=tt(b-a);A((bp(nz(b-a),350,1400)+.5*bp(nz(b-a),1200,3200))*(.75+.25*np.sin(2*np.pi*.9*z))*np.minimum(1,z*5)*np.minimum(1,(b-a-z)*5),a,g)
for i,(a,b) in enumerate(I):A(whoosh(.35,400,5000),max(0,a-.02),.25);A(pop(520),a+.02,.3);A(whoosh(.3,3000,500),b-.3,.2)
if e=='ep2':
    a,b=I[0];Y=w('co1',2);M0=T['do1'];trafM(a,Y);A(horn(310,.12),a+.05,.12);A(horn(310,.2),a+.22,.12);A(slide(700,180,1.5),Y+.2,.05)
    for k in range(5):z=tt(.55);A(bp(nz(.55),1400,2600)*np.sin(np.pi*z/.55)*np.sin(2*np.pi*37*z),Y+.75+k*.62,.16,(-.5,.5)[k%2])
    [A(horn(f,.3),t,.11,p) for f,t,p in((420,M0-.35,.5),(290,M0+1.0,-.5),(360,M0+1.55,.4))];[A(wood(300+60*k),M0-.6+k*.28,.3,(-.6,.6)[k%2]) for k in range(9)];marcha(M0-.4,M0+2.2);A(boing(),M0+2.35,.35);jazz(T['co2']-.05,b)
    a,b=I[1];S=w('ox1',5);O=T['ox2'];g=w('ox2',5)
    for k,ns in enumerate([(45,57,60,64),(41,57,60,65),(38,57,62,65),(40,56,59,64),(45,57,60,64),(41,57,60,65)]):
        t=a+.05+k*1.75
        if t<g-.3:acorde(t,ns,min(2.0,g-t),.035,.3);M(whistle(ns[3]+12,1.2),t+.3,.03)
    llanto(S,T['ma1']);llanto(O,g);A(boing(),T['ma1']-.1,.25);A(whoosh(1.4,300,3500),g-.1,.75);A(whoosh(1.2,500,6000),g+.4,.5,-.5);[A(tam(),g+k*.07,.1,-k*.08) for k in range(9)]
    a,b=I[2];E=T['ln1']+1.62;H=E+.42;K=T['cr1'];[acorde(a+.05+k*.95,n,1.0,.04,.2) for k,n in enumerate([(43,55,59,62),(48,60,64,67)])];A(slide(420,1500,.27),E-.12,.12);A(slide(1500,500,.27),E+.15,.1)
    [A(wood(420+45*k),H+.05+k*.09,.2,(-.4,.4)[k%2]) for k in range(max(1,int((K-H-.12)/.09)))];A(slide(240,700,K-H-.05),H,.06);A(boing(),K-.05,.25);acorde(K+.05,(43,55,59,62,67),b-K-.1,.045,.1);spark(K+1.1,.06)
    a,b=I[3];Y=T['ga1']+.95;L=T['le1']-.25;misterio(a,L-.05);[A(tone(4300+80*(k%3),.05,40),a+.1+k*.19,.018,(-.6,.6)[k%2]) for k in range(int((L-a)/.19))];A(slide(260,520,.8),Y,.05);golpe(L,(33,45,48,51));[A(bp(nz(.08),1500,7000)*np.hanning(int(.08*sr)),L+k*.07,.3) for k in range(6)]
    z=T['ga2']-.1;A(pop(300),z,.4);A(wood(260),z+.02,.5);[M(ks(n,.5,.4),z+.5+j*.33,.25) for j,n in enumerate((45,48,51,48,45,44))];spark(b-.55,.05)
    a,b=I[4];V=w('ma2',5);[M(ks(n,.5,.4),a+.1+j*.36,.3) for j,n in enumerate((45,45,48,45,51,50,48,45,44)) if a+.1+j*.36<V-.2];A(slide(200,900,.5),V-.5,.06);A(bp(nz(.05),2000,9000),V,.5);A(bp(nz(.06),1500,8000),V+.09,.4);golpe(V,(48,60,64,67),.05);[A(pop(400+90*k),V+.3+k*.1,.2) for k in range(4)]
elif e=='ep3':
    a,b=I[0];X=T['ma1']-.12;marcha(a,X);A(bp(nz(1.6),3000,12000)*np.exp(-tt(1.6)*1.6),a+.1,.2);rasca(X-.05);A(bp(nz(1.),3000,12000)*np.exp(-tt(1.)*3),X+.2,.12);golpe(w('ma1',3),(43,50,55,59),.05);jazz(w('ma1',3,.1),b)
    a,b=I[1];J=T['ja1']-.25;golpe(a+.05,(33,45,48,52));[M(walk(n,.5),a+.5+k*.42,.42) for k,n in enumerate((33,36,38,39,40,39,38,36)) if a+.5+k*.42<J-.2];[M(ride(),a+.5+k*.42,.07,.3) for k in range(8) if a+.5+k*.42<J-.2];llanto(a+.4,J);A(wood(200),J,.7);A(whoosh(.4,300,3000),J-.2,.35)
    for n in(57,60,63,69):M(organ(n,.5),J,.05);M(organ(n-1,.6),J+.45,.05)
    jazz(J+.95,b);spark(w('ja1',5),.09)
    a,b=I[2];C=T['cu2']-.15;[A(clank(420),a+.15+k*.5,.2,(-.4,.4)[k%2]) for k in range(int((C-a)/.5))];[M(tuba(n,.45),a+.15+k*.5,.4) for k,n in enumerate((38,33,38,33,36,31,38,33,38,33)) if a+.15+k*.5<C-.3];[A(tone(2100,.04,60),a+.3+k*.25,.05,.5) for k in range(int((C-a)/.25)-1)];triste(T['je1']+1.0,(62,61,60),.06);A(pop(600),C,.4)
    [(M(ks(n,.4,.8),C+.02+k*.16,.22,(-.3,.3)[k%2])) for k,n in enumerate((60,67,64,72,60,67,64,72,65,72,69,77,65,72,60,72)) if C+k*.16<b-.1];stream(C,b,.05,500,3000)
    a,b=I[3];L=T['lo1']-.2;V=w('lo1',2)-.12;multitud(a,L+.1,.22);marcha(a,L-.05);[A(horn(2900,.09),a+.02+k*.13,.05) for k in range(3)];rasca(L-.05);trafM(L+.12,V-.35);A(slide(500,90,.6),V-.4,.08);[A(tone(1500,.05,50),L+.3+k*.5,.1) for k in range(int((b-L)/.5))];triste(V+.35,(60,59,58),.06)
    [A(tone(4300,.05,40),V+.3+k*.2,.02,.5) for k in range(8)]
else:
    a,b=I[0];K=w('ta2',3);oeste(a,K-.35);A(slide(300,90,.5),K-.4,.08);golpe(K,(33,45,46,52),.1);[A(tone(f,.8,3),K+.35+j*.12,.05) for j,f in enumerate((880,831,784,740))]
    a,b=I[1];X=T['ma1']-.2
    for q in(0,.12,.24):
        z=tt(.1);A((np.sin(2*np.pi*440*z)+np.sin(2*np.pi*480*z))*np.hanning(len(z)),a+.02+q,.09)
    trafM(a+.35,T['ne1']-.2);A(siren(T['ma1']-T['ne1']-.4),T['ne1']-.05,.055);marcha(T['ne1']-.1,X-.1);rasca(X-.05);[A(wood(700+rng.uniform(-200,300)),X+.25+j*.11,.14) for j in range(4)];triste(T['ma1']+.95,(62,61,60,59),.07)
    a,b=I[2];X=w('be2',1)+.5;Y=w('be2',2)-.06;Z=T['ma2']-.18;V=T['va1']-.2;ML=w('ma2',7)-.05;marcha(a,Y-.2)
    k=0
    while X+k*.21<Y-.1:A(slide(180,420,.12),X+k*.21,.32);A(pop(260),X+.1+k*.21,.22);k+=1
    golpe(Y,(38,44,50,56),.08);z=tt(1.9);A(bp(nz(1.9),250,2600)*np.minimum(1,z*20)*np.exp(-z*.9),Y,.3)
    vals(Z,ML-.05);[A(tone(f,.3,10),Z+.15+j*.4,.04) for j,f in enumerate((1318,1568,1318,1568))];A(thud(),ML+.05,.9);A(bp(nz(.7),500,6000)*np.exp(-tt(.7)*6),ML+.1,.4);A(slide(900,150,.7),ML+.25,.09)
    for q,(n) in enumerate([(48,60,64,67,72),(53,60,65,69,72),(48,60,64,67,76)]):
        t=V+q*1.55
        if t<b-.3:acorde(t,n,min(1.75,b-t),.045,.15);[M(tone(m(p+12),.7,4),t+j*.09,.05,(-.4,.4)[j%2]) for j,p in enumerate(n)]
    a,b=I[3];K=T['be3'];S=w('be3',4)-.12;oeste(a,K-.1);golpe(K,(38,45,50,54),.08);A(boing(),S-.02,.3);[M(ks(n,.6,.4),S+.05+j*.2,.3) for j,n in enumerate((50,53,57,62))]
# musica baja bajo la voz
en=np.convolve(np.abs(voc).max(1),np.ones(2205)/2205,'same');en=np.minimum(1,en/.05);k=int(.12*sr);en=np.convolve(en,np.hanning(k)/np.hanning(k).sum(),'same');mus*=(1-.52*en)[:,None];fx*=(1-.25*en)[:,None]
mixg=voc+.8*mus+.85*fx;os.chdir(os.path.dirname(out))
seg=np.concatenate([mixg[int(a*sr):int(b*sr)] for a,b in I]);sf.write(td+'/s.wav',seg/max(1,abs(seg).max()),sr);s1=1/max(1,abs(seg).max())
lu=lambda f:float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-vn','-f','null','-'],capture_output=True,text=True).stderr)[-1])
y,s=sf.read(old)
if e=='ep2':  # el cachorro tambien bosteza detras del '¡Aaaah!' del leon
    c,_=librosa.load(R+'/ep2/gag/raw/cr1.mp3',sr=s);c=c/np.sqrt((c[abs(c)>.02]**2).mean())*.13;i=int((json.load(open(R+'/ep2/times.json'))['l1']+1.25)*s);y[i:i+len(c)]+=c[:,None]
g=10**((lu(old)-lu(td+'/s.wav'))/20)*s1;mixg=librosa.resample((mixg*g).T,orig_sr=sr,target_sr=s).T
n=round(G['D']*s);z=np.zeros((n,2));f=int(.02*s);r=np.linspace(0,1,f)[:,None];p=0;q=0
def pon(c,at,fi,fo):
    c=c.copy()
    if fi:c[:f]*=r
    if fo:c[-f:]*=1-r
    z[at:at+len(c)]+=c[:n-at]
for g_ in G['ins']:
    A0=round(g_['at']*s);d=round(g_['d']*s);pon(y[p:A0],q,p>0,1);q+=A0-p;t0=round(g_['t0']*s);pon(mixg[t0:t0+d],q,1,1);q+=d;p=A0
pon(y[p:],q,1,0);sf.write(out,z,s,subtype='FLOAT');print(e,len(z)/s,'seg',q+len(y)-p-n)
