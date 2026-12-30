# python3 ../srt.py salida.srt p1 p2 ...  (desde largoNN): subtitulos .srt de todo el video
import json,sys
o=[];t0=0
for p in sys.argv[2:]:
    T=json.load(open(p+'/times.json'));W=json.load(open(p+'/words.json'))
    for k in T:
        c=[]
        for w,a,b in W[k]:
            c.append((w,a+T[k]+t0,b+T[k]+t0));s=' '.join(q[0] for q in c)
            if len(s)>42 or (w[-1] in '.!?…:' and len(s)>14):o.append(c);c=[]
        if c:o.append(c)
    t0+=round(json.load(open(p+'/dur.json'))*30)/30
o.sort(key=lambda c:c[0][1]);f=lambda t:f'{int(t//3600):02}:{int(t%3600//60):02}:{int(t%60):02},{int(t*1000%1000):03}'
with open(sys.argv[1],'w') as h:
    for i,c in enumerate(o):
        b=min(c[-1][2]+.5,o[i+1][0][1]-.03 if i+1<len(o) else 1e9);h.write(f"{i+1}\n{f(max(0,c[0][1]))} --> {f(b)}\n{' '.join(q[0] for q in c)}\n\n")
