import subprocess,re,soundfile as sf,numpy as np
y,s=sf.read('mix_raw.wav');lu=lambda f:float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-vn','-f','null','-'],capture_output=True,text=True).stderr)[-1])
g=10**((-14-lu('mix_raw.wav'))/20)
for _ in range(3):
    z=y*g;a=abs(z);k=.6;c=.8;z=np.where(a>k,np.sign(z)*(k+(c-k)*np.tanh((a-k)/(c-k))),z);sf.write('mix.wav',z,s);l=lu('mix.wav');g*=10**((-14-l)/20)
print(l,abs(z).max())
