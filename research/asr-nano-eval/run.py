"""Run whisper turbo and Cohere Nano on clips; save hyp + timing."""
import json,time,sys,os,torch
meta=json.load(open('meta.json')); which=sys.argv[1]
res=json.load(open('res.json',encoding='utf-8')) if os.path.exists('res.json') else {}
def save(): json.dump(res,open('res.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
if which=='whisper':
    from faster_whisper import WhisperModel
    m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=8)
    for k,v in meta.items():
        t=time.time(); segs,_=m.transcribe(f'{k}.wav',language=v['lang'],vad_filter=True,beam_size=5)
        txt=''.join(s.text for s in segs); dt=time.time()-t
        res[f'{k}|whisper-turbo']={'hyp':txt,'sec':dt}; print(k,'whisper',round(dt),flush=True); save()
else:
    from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor
    mid='CohereLabs/cohere-transcribe-2.0-nano'
    torch.set_num_threads(8)
    p=AutoProcessor.from_pretrained(mid); m=AutoModelForSpeechSeq2Seq.from_pretrained(mid,dtype=torch.float32)
    for variant in ['forced','auto','clean']:
        for k,v in meta.items():
            kw={'language':None} if variant=='auto' else {'language':v['lang']}
            if variant=='clean': kw['transcript_mode']='clean'
            if f'{k}|nano-{variant}' in res: continue
            t=time.time()
            try:
                inp=p.apply_transcription_request(f'{k}.wav',**kw).to(m.device,dtype=m.dtype)
            except TypeError:
                kw.pop('transcript_mode',None); inp=p.apply_transcription_request(f'{k}.wav',**kw).to(m.device,dtype=m.dtype)
            with torch.inference_mode(): out=m.generate(**inp)
            txt=p.decode(out,skip_special_tokens=True,audio_chunk_index=inp['audio_chunk_index'])[0]
            dt=time.time()-t; res[f'{k}|nano-{variant}']={'hyp':txt,'sec':dt}; print(k,variant,round(dt),flush=True); save()
