# Repinta solo los cuadros [a,b) indicados: python3 ../gag/parche.py a-b a-b ...
import sys,subprocess,os,shutil
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));L=sorted({n for r in sys.argv[1:] for n in range(*map(int,r.split('-')))});K=3;P=[L[i::K] for i in range(K)]
ps=[subprocess.Popen(['node',R+'/render.js','film',f's{i+1}','still',*[repr(n/30) for n in p]]) for i,p in enumerate(P)]
assert not any(q.wait() for q in ps)
for i,p in enumerate(P):
    for j,n in enumerate(p):shutil.move(f's{i+1}/{j:04d}.jpg',f'fr/{n:04d}.jpg')
print(len(L),'cuadros')
