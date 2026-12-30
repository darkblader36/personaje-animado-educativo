import librosa,sys
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8',cpu_threads=4)
for f in sys.argv[1:]:
    a=librosa.load(f,sr=16000)[0];print(f,[s.text for s in m.transcribe(a,language='es')[0]])
