import json,re,jiwer,cn2an
from opencc import OpenCC
t2s=OpenCC('t2s')
res=json.load(open('res.json',encoding='utf-8')); meta=json.load(open('meta.json'))
def n(s):
    s=t2s.convert(s).lower()
    s=s.replace('两','二')
    try: s=cn2an.transform(s,'cn2an')
    except Exception: pass
    s=re.sub(r'[^0-9a-z\u4e00-\u9fff]+','',s)
    return s
def wn(s):
    s=s.lower(); s=re.sub(r"[^a-z0-9' ]+",' ',s); return ' '.join(s.split())
mods=['whisper-turbo','nano-forced','nano-auto','nano-clean']
print('CER% (spaces/punct removed, numerals normalized)')
print('clip',*[f'{m:>14}' for m in mods])
tot={m:[0,0] for m in mods}; totz={m:[0,0] for m in mods}; tote={m:[0,0] for m in mods}
for k in meta:
    ref=n(open(f'{k}.ref.txt',encoding='utf-8').read()); row=[]
    for m in mods:
        h=n(res[f'{k}|{m}']['hyp']); o=jiwer.process_characters(ref,h); e=o.substitutions+o.deletions+o.insertions
        row.append(e/len(ref)*100); tot[m][0]+=e; tot[m][1]+=len(ref)
        (totz if k[0]=='Z' else tote)[m][0]+=e; (totz if k[0]=='Z' else tote)[m][1]+=len(ref)
    print(k,*[f'{x:14.2f}' for x in row])
print('pooled zh+mixed',*[f'{totz[m][0]/totz[m][1]*100:14.2f}' for m in mods])
print('pooled en     ',*[f'{tote[m][0]/tote[m][1]*100:14.2f}' for m in mods])
print('English WER% (E clips)')
for k in ['E1','E2']:
    ref=wn(open(f'{k}.ref.txt',encoding='utf-8').read())
    print(k,*[f'{jiwer.wer(ref,wn(res[f"{k}|{m}"]["hyp"]))*100:14.2f}' for m in mods])
