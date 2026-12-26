"""Word timings by recognising the finished VO (Parakeet TDT, offline) and matching to the script. usage: words.py vo.wav lines.json words.json modeldir"""
import sys,json,re,soundfile as sf,sherpa_onnx,difflib
vo,lines,out,d=sys.argv[1:]
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=d+'/encoder.int8.onnx',decoder=d+'/decoder.int8.onnx',joiner=d+'/joiner.int8.onnx',tokens=d+'/tokens.txt',model_type='nemo_transducer',num_threads=4)
x,fs=sf.read(vo,dtype='float32',always_2d=True); x=x.mean(1).copy(); L=json.load(open(lines))['lines']; W=[]; NUM=dict(zip('0 1 2 3 4 5 6 7 8 9 10'.split(),'zero one two three four five six seven eight nine ten'.split())); n=lambda s:(lambda w:NUM.get(w,w))(re.sub(r"[^a-z0-9']",'',s.lower()))
for l in L:
    a=max(0,l['t']-.1); seg=x[int(a*fs):int((l['end']+.15)*fs)]; s=r.create_stream(); s.accept_waveform(fs,seg); r.decode_stream(s); R=s.result
    hyp=[]
    for tok,t in zip(R.tokens,R.timestamps):
        if tok.startswith((' ','▁')) or not hyp: hyp.append([tok.strip(' ▁'),a+t])
        else: hyp[-1][0]+=tok
    hyp=[h for h in hyp if n(h[0])]; ref=l['text'].split()
    m=difflib.SequenceMatcher(None,[n(w) for w in ref],[n(h[0]) for h in hyp]); T=[None]*len(ref)
    for b in m.get_matching_blocks():
        for k in range(b.size): T[b.a+k]=hyp[b.b+k][1]
    miss=[ref[i] for i,t in enumerate(T) if t is None]
    T[0]=l['t'] if T[0] is None else min(T[0],l['t']+.12); T2=T+[l['end']]
    for i in range(len(ref)):
        if T2[i] is None:
            j=next(k for k in range(i,len(T2)) if T2[k] is not None); p=T2[i-1]; T2[i]=p+(T2[j]-p)/(j-i+1)
    for i,w in enumerate(ref): W.append(dict(w=w,s=round(T2[i],3),e=round(T2[i+1],3),line=L.index(l)))
    print(f"{l['t']:6.2f} heard: {R.text!r}", 'UNMATCHED '+str(miss) if miss else 'ok')
json.dump(W,open(out,'w'),indent=0)
