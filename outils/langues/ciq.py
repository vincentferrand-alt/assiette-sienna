import re,json,sys
raw=open('/home/claude/src/CiqualMcp-Hellorin/CiqualMcpServer/src/main/resources/ciqual/alim_2025_11_03.xml','rb').read()
enc=re.search(rb'encoding="([^"]+)"',raw[:200]); enc=enc.group(1).decode() if enc else 'utf-8'
t=raw.decode(enc); import html
A={}
for b in re.findall(r'<ALIM>(.*?)</ALIM>',t,re.S):
    g=lambda k:(html.unescape(m.group(1)).strip() if (m:=re.search(r'<%s>(.*?)</%s>'%(k,k),b,re.S)) else '')
    A[g('alim_code')]=(g('alim_nom_fr'),g('alim_nom_eng'))
s=open('/home/claude/assiette-sienna/index.html',encoding='utf-8').read()
l=[x for x in s.split('\n') if x.startswith('const DATA=')][0]
D=json.JSONDecoder().raw_decode(l[11:])[0]
if __name__=='__main__':
    print(enc,len(A)); miss=[q for q in D['Q'] if q[0] not in A or not A[q[0]][1]]; print('manquants',len(miss),miss[:10])
    print('noms FR identiques',sum(A.get(q[0],('',))[0]==q[1] for q in D['Q']),'/',len(D['Q']))
    for q in D['Q'][::45]: print(q[1],' => ',A[q[0]][1])
    print('--C'); 
    for c in D['C']: print(c[3],c[2],'=>',A.get(c[3]))
