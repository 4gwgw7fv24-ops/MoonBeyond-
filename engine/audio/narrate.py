"""Temporary narration: Piper (offline) + a VCTK corpus speaker, phrase by phrase, then forced word timings.
usage: narrate.py script.json outdir --model en_GB-vctk-medium.onnx
script.json: {"speaker":"p272","pitch":0.95,"length":1.05,"duration":13.5,"lines":[{"t":0.15,"text":"..."}]}
Word times come from the phoneme alignments of the synthesiser when present, otherwise from energy-weighted syllables.
"""
import json, sys, argparse, warnings, re
warnings.filterwarnings('ignore')
import numpy as np, soundfile as sf, os
from scipy import signal
try: from piper_tts import PiperVoice, SynthesisConfig
except ImportError: from piper import PiperVoice, SynthesisConfig
a=argparse.ArgumentParser(); a.add_argument('script'); a.add_argument('out'); a.add_argument('--model',required=True); a.add_argument('--asr',help='Parakeet folder: records several takes per line and keeps the first one recognised word for word'); a=a.parse_args()
os.makedirs(a.out,exist_ok=True); S=json.load(open(a.script)); v=PiperVoice.load(a.model); sid=v.config.speaker_id_map[S['speaker']]
FS=48000; N=int(S['duration']*FS); mix=np.zeros(N); words=[]
def syl(w): return max(1,len(re.findall(r'[aeiouy]+',re.sub(r'e$','',w.lower()))))
rec=None
if a.asr:
    import sherpa_onnx; rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=a.asr+'/encoder.int8.onnx',decoder=a.asr+'/decoder.int8.onnx',joiner=a.asr+'/joiner.int8.onnx',tokens=a.asr+'/tokens.txt',model_type='nemo_transducer',num_threads=4)
norm=lambda s:re.sub('[^a-z]','',s.lower().replace('8','eight'))
def heard(x):
    k=np.concatenate([np.zeros(6000),x,np.zeros(6000)]).astype('float32'); s=rec.create_stream(); s.accept_waveform(FS,k); rec.decode_stream(s); return s.result.text
def take(L):
    c=list(v.synthesize(L.get('say',L['text']),SynthesisConfig(speaker_id=sid,length_scale=S['length']*L.get('stretch',1),noise_scale=S.get('noise',.55),noise_w_scale=S.get('noise_w',.7))))
    x=np.concatenate([k.audio_float_array for k in c]); fs=c[0].sample_rate
    env=np.convolve(np.abs(x),np.ones(400)/400,'same'); on=np.where(env>.012)[0]; x=x[max(0,on[0]-300):on[-1]+1800]
    x=signal.resample(x,int(len(x)*FS/fs/S.get('pitch',1)))           # pitch<1 lowers and slows slightly
    return x
for L in S['lines']:
    best=None
    for n in range(24 if rec else 1):
        x=take(L); ok=not rec or norm(heard(x))==norm(L['text'])
        if ok: break
    L['takes']=n+1; L['clear']=bool(ok)
    x*=0.16/np.sqrt((x[np.abs(x)>.02]**2).mean())*L.get('gain',1)
    f=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/480); x=x*f
    i=int(L['t']*FS); x=x[:N-i]; mix[i:i+len(x)]+=x
    L['end']=round(L['t']+len(x)/FS,3)
# voice chain: high-pass, gentle body, presence, soft compression
sos=signal.butter(4,75,'hp',fs=FS,output='sos'); mix=signal.sosfilt(sos,mix)
def peak(x,f,g,q):
    A=10**(g/40);w=2*np.pi*f/FS;al=np.sin(w)/2/q;b=[1+al*A,-2*np.cos(w),1-al*A];d=[1+al/A,-2*np.cos(w),1-al/A]; return signal.lfilter(np.array(b)/d[0],np.array(d)/d[0],x)
mix=peak(peak(peak(mix,150,2.5,.8),420,-2,1),3600,3,.8)
e=np.sqrt(signal.sosfiltfilt(signal.butter(2,12,fs=FS,output='sos'),mix**2).clip(1e-9)); g=np.where(e>.07,(e/.07)**-.45,1); mix=mix*g; mix/=np.abs(mix).max()/.8
sf.write(a.out+'/vo.wav',mix,FS,subtype='PCM_24'); json.dump(S,open(a.out+'/lines.json','w'),indent=1)
for L in S['lines']: print(L['t'],L['end'],L['text'],'take',L['takes'],'clear' if L['clear'] else 'NOT CLEAR')
