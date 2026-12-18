import re,json,html
s=open('/home/claude/assiette-sienna/index.html',encoding='utf-8').read()
main=s[s.rindex('<script>'):]
K=[]
def add(k):
    if k not in K: K.append(k)
un=lambda x:x.replace("\\'","'").replace('\\n','\n')
for m in re.finditer(r"\bT\(((?:[^()']|'(?:\\'|[^'])*')*)",main):
    for q in re.findall(r"'((?:\\'|[^'])*)'",re.split(r",\s*\{",m.group(1))[0]): 
        if re.search(r'[a-zà-ÿ]{2}',q,re.I) : add(un(q))
body=s[s.index('<body>'):s.rindex('<script>')]
for m in re.finditer(r'<(\w+)[^>]* data-h>(.*?)</\1>',body,re.S): add(re.sub(r'\s+',' ',html.unescape(m.group(2)).replace('&','&')).strip())
b2=re.sub(r'<(\w+)[^>]* data-h>.*?</\1>','',body,flags=re.S); b2=re.sub(r'<!--.*?-->','',b2,flags=re.S)
for m in re.finditer(r'placeholder="([^"]+)"',b2):
    if re.search(r'[a-zà-ÿ]{2}',m.group(1),re.I): add(m.group(1))
for t in re.split(r'<[^>]+>',b2):
    t=re.sub(r'\s+',' ',t).strip()
    if re.search(r'[a-zà-ÿ]{2}',t,re.I): add(t)
if __name__=='__main__':
    print(len(K)); print('\n'.join(repr(k) for k in K))
