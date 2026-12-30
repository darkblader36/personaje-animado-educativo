# Revisa cada frase: orillas cortadas, pedazos pegados al inicio o final, y si el ultimo sonido termina despues del fin de la ultima palabra
import json,glob,numpy as np,librosa,os,subprocess
F=json.load(open('frases.json'));SR=24000
for k in F:
    y,_=librosa.load(f'au/{k}.mp3',sr=SR);y=y/abs(y).max();h=240;e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);on=e>.03
    # islas de voz
    I=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+7].any():j+=1
            I.append((i/100,j/100));i=j
        else:i+=1
    w=F[k]['w'];d=len(y)/SR;m=[]
    if len(I)>1 and I[0][1]-I[0][0]<.3 and I[1][0]-I[0][1]>.1:m.append(f'inicio suelto {I[0]} luego {I[1][0]}')
    if len(I)>1 and I[-1][1]-I[-1][0]<.25 and I[-1][0]-I[-2][1]>.1:m.append(f'final suelto {I[-1]} antes {I[-2][1]}')
    if e[-5:].max()>.12:m.append(f'final abrupto {e[-5:].round(2)}')
    if e[:2].max()>.25:m.append(f'inicio abrupto {e[:3].round(2)}')
    if d-w[-1][2]>.12:m.append(f'voz dura {d:.2f}, palabra acaba {w[-1][2]:.2f}')
    if w[0][1]>.2:m.append(f'1a palabra en {w[0][1]}')
    if m:print(k,w[0][0],'…',w[-1][0],'|',' ; '.join(m))
