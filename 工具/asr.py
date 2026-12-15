import sherpa_onnx, numpy as np, librosa, json, sys
M='/home/user/asr/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17'
rec=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=M+'/model.int8.onnx',tokens=M+'/tokens.txt',language='zh',use_itn=False,num_threads=4)
src=sys.argv[1]; off=float(sys.argv[2]); out=sys.argv[3]
y,_=librosa.load(src,sr=16000)
res=[]; win=12; step=10
for s in np.arange(0,len(y)/16000-1,step):
    seg=y[int(s*16000):int((s+win)*16000)]
    st=rec.create_stream(); st.accept_waveform(16000,seg); rec.decode_stream(st)
    r=st.result
    toks=list(r.tokens); ts=list(r.timestamps)
    lo=s+(0 if s==0 else 1); hi=s+step+1
    for tk,tt in zip(toks,ts):
        T=s+tt
        if lo<=T<hi and not tk.startswith('<|'): res.append((round(T-off,3),tk))
    print(f'{s-off:6.1f}', r.text[:80])
json.dump(res,open(out,'w'),ensure_ascii=False)
