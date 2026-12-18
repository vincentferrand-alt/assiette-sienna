import re,json,sys
from keys import K
from ciq import A,D
keys=[k for k in K if k!='texte français']
vals=[v.replace('\\n','\n') for v in open('en_vals.txt',encoding='utf-8').read().rstrip('\n').split('\n')]
assert len(keys)==len(vals),(len(keys),len(vals))
emo=lambda t:re.findall(r'[\U0001F000-\U0001FAFF\u2190-\u27BF\u2B00-\u2BFF]',t)
for k,v in zip(keys,vals):
    if sorted(re.findall(r'\{\w+\}',k))!=sorted(re.findall(r'\{\w+\}',v)) and '{u}' not in k: print('VAR',k,'=>',v)
    if sorted(emo(k))!=sorted(emo(v)): print('EMO',k,'=>',v)
    if sorted(re.findall(r'</?\w+',k))!=sorted(re.findall(r'</?\w+',v)): print('TAG',k,'=>',v)
T=dict(zip(keys,vals))
if '-v' in sys.argv:
    for k in keys[::12]: print(k[:60],'=>',T[k][:60])
json.dump(T,open('T_en.json','w'),ensure_ascii=False,indent=0)
