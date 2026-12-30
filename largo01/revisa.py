# niveles por estilo: voz, musica (con y sin voz). cwd = pN
import re,numpy as np
s=open('mezcla.py').read().replace('exporta()','');exec(s)
r=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9)
e=np.abs(voc[:,0]);k=4410;q=np.array([e[i:i+k].max() for i in range(0,N-k,k)]);v=np.repeat(q>.05,k);n=len(v)
print('voz',round(r(voc[:n][v]*1.5),1))
for a,b,c in re.findall(r"musica\('(\w+)',(.+?),(.+?)[,)]",''):pass
for t in range(0,int(D),6):
    a,b=t*sr,min(n,(t+6)*sr);m_=mus[a:b]*.8;f_=fx[a:b]*.85;print(t,'mus',round(r(m_),1),'fx',round(r(f_),1),'pico fx',round(abs(f_).max(),2),end=' | ')
