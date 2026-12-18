import re,json,sys
r=open('/home/claude/src/CiqualMcp-Hellorin/CiqualMcpServer/src/main/resources/ciqual/compo_2025_11_03.xml','rb').read().decode('windows-1252','ignore')
s=open('/home/claude/assiette-sienna/index.html',encoding='utf-8').read(); i=s.index('const DATA=')+11; D=json.JSONDecoder().raw_decode(s[i:])[0]
codes={q[0] for q in D['Q']}|{c[3] for c in D['C']}; carb={q[0]:q[2] for q in D['Q']}; carb.update({c[3]:c[4] for c in D['C']})
def val(v):
    v=v.strip().replace(',','.')
    if v=='traces': return 0
    if v.startswith('<'): return 0
    try: return round(float(v),2)
    except: return None
T={}
for b in re.findall(r'<COMPO>(.*?)</COMPO>',r,re.S):
    g=lambda k:(m.group(1).strip() if (m:=re.search(r'<%s>(.*?)</%s>'%(k,k),b,re.S)) else '')
    c=g('const_code')
    if c in('328','25000','34100','31000') and g('alim_code') in codes: T.setdefault(g('alim_code'),{})[c]=val(g('teneur'))
o={}
for k in sorted(codes,key=int):
    t=T.get(k,{}); kc=t.get('328'); o[k]=[t.get('25000'),t.get('34100'),None if kc is None else round(kc)]
miss=[sum(v[j] is None for v in o.values()) for j in range(3)]
print(len(codes),len(o),'manquants p/f/k',miss)
bad=[(k,carb[k],T[k].get('31000')) for k in codes if k in T and T[k].get('31000') is not None and abs(T[k]['31000']-carb[k])>.11]
print('glucides différents',len(bad),bad[:5])
# cohérence énergie : 4p+4c+2f <= kcal+marge
inc=[(k,o[k],carb[k]) for k in o if None not in o[k] and 4*o[k][0]+3.6*carb[k]>o[k][2]*1.25+15]; print('énergie incohérente',len(inc),inc[:8])
open('/home/claude/assiette-sienna/valeurs.js','w').write('/* Table Ciqual 2025 (Anses, Licence Ouverte), pour 100 g : code -> [protéines g, fibres g, énergie kcal] ; null = pas connu */\nvar NUT='+json.dumps(o,separators=(',',':'))+';\n')
