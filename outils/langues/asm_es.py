import re,collections
from align import load
from seg2 import MOY
from seg import segs
from ciq import D
Hk=open('H.txt',encoding='utf-8').read().split('\n'); Mk=open('M.txt',encoding='utf-8').read().split('\n')
H={**load(Hk[:640],'es_H1.txt')[0],**load(Hk[640:1260],'es_H2.txt')[0],**load(Hk[1260:],'es_H3.txt')[0]}
M,_=load(Mk,'es_M.txt')
G={}
def g(k,ws):
    for w in ws.split(): G[w.lower()]=k
g('fs',"Andouille Andouillette Ave Base Carne Chouquette Codorniz Col Coliflor Especialidad Focaccia Fougasse Fourme Galette Gougère Infusión Legumbre Leche Liebre Mantequilla Miel Mousse Nube Nuez Pissaladière Quenelle Quiche Raclette Sangre Tapenade Tartiflette Tielle Boulette Brousse Faisselle Cancoillotte Crème Mimolette Salmuera")
G['raclette']='ms';G['mimolette']='ms';G['tomme']='ms';G['samosa']='ms'
g('fp',"Rillettes")
g('mp',"Cacahuetes Cereales Champiñones Guisantes Mejillones Nuggets Picatostes Profiteroles Raviolis Tirabeques Brotes Chips Ñoquis Garbanzos Blinis Taquitos Callos Sesos Despojos Embutidos Gajos Corn")
def gn(it):
    w=re.sub(r"[(),]","",it.split()[0].lower())
    if w in G: return G[w]
    if w.endswith('as'): return 'fp'
    if w.endswith('os'): return 'mp'
    if w.endswith(('a','ión','dad')): return 'fs'
    return 'ms'
def acc(m,k):
    i={'ms':0,'fs':1,'mp':2,'fp':3}[k]
    def f(x):
        st,t=x.groups()
        if t=='~': return st if i<2 else st+('s' if st[-1] in 'aeiou' else 'es')
        return st+['o','a','os','as'][i]
    return re.sub(r"([A-Za-záéíóúñüç]+)([*~])",f,m)
OV={'19038':'Leche 1,2% de grasa, UHT, enriquecida con vitaminas','20044':'Calabaza (potiron), cruda','6270':'Vacuno, espaldilla (paleron) cruda','6530':'Ternera, solomillo crudo','28009':'Cerdo, paletilla (parte palette) cruda','23594':'Bizcocho tierno natural tipo genovés, envasado','6106':'Vacuno, redondo de contra crudo'}
NUT=('Almendra','Avellana','Cacahuete','Anacardo','Pistacho','Nuez','Coco','Sésamo','Girasol','Piñón','Castaña','Frutos secos')
def nom(code,fr):
    if code in OV: return OV[code]
    moy=bool(MOY.search(fr)); x=segs(MOY.sub('',fr).strip()); h=H[x[0]]; k=gn(h)
    COC=re.match('Pasta|Arroz|Cuscús|Sémola|Bulgur|Quinoa|Trigo|Polenta|Fideos|Ñoquis|Mijo|Cebada|Lenteja|Alubia|Judía|Guisante|Garbanzos|Haba|Legumbre|Soja|Huevo|Remolacha|Raviolis|Frik|Verdura|Zanahoria|Patata|Boniato|Lasaña|Maíz',h)
    r=', '.join([h]+[acc('cocid*' if COC and M[y]=='cocinad*' else M[y],k) for y in x[1:]])
    if fr.startswith('Hareng'): r=r.replace('dulce','poco salado')
    if fr.startswith('Veau, noix'): r=r.replace('carne sin coral','tapa (corte noix)')
    if h.startswith(('Pan ','Panecillo')): r=r.replace('en lonchas','en rebanadas')
    if h.startswith(('Patatas dauphine','Patatas duquesa','Patatas noisette','Patata salteada')): r=re.sub(r'cocid([oa]s?)',r'cocinad\1',r)
    if re.match('Mantequilla|Aceite de mantequilla|Grasa',r): r=r.replace('dulce','sin sal')
    if h.startswith(NUT): r=r.replace('a la plancha','tostad'+{'ms':'o','fs':'a','mp':'os','fp':'as'}[k])
    if h=='Pasta seca' and 'cocid' in r: r=r.replace('Pasta seca','Pasta',1)
    return r+(' (valor medio)' if moy else '')
if __name__=='__main__':
    N={q[0]:nom(q[0],q[1]) for q in D['Q']}
    assert not any(re.search(r'[*~]',v) for v in N.values()),[v for v in N.values() if re.search(r'[*~]',v)][:5]
    by=collections.defaultdict(list)
    for q in D['Q']: by[N[q[0]].lower()].append(q)
    for k,v in by.items():
        if len(v)>1: print('DOUBLON',k,[(a[0],a[1],a[2]) for a in v])
    R=[('cru',r'\bcru(e|s|es)?\b',r'\bcrud[oa]s?\b'),('cuit',r'\b(cuit|bouilli|grillé|rôti|frit|braisé|poêlé)',r'coc[id]|cocin|hervid|plancha|frit|estofad|horno|\basad|sartén|tostad|guisad|vapor|fundid|parrilla|sarté'),('sansS',r'sans sucres',r'sin azúcar'),('sucré',r'(?<!non )\bsucré',r'azucarad|dulce|condensada'),('edul',r'[ée]dulcorant',r'edulcorant'),('allS',r'allégé\w* en sucres|réduite en sucres',r'menos azúcar'),('déshy',r'déshydrat',r'deshidrat'),('recon',r'reconstitu',r'reconstit'),('égou',r'(?<!non )égoutt',r'(?<!sin )escurrid'),('sirop',r'\bsirop',r'almíbar|sirope'),('gluten','gluten','gluten'),('sel','sans sel','sin sal añad'),('allMG',r'allégé\w* en mati','menos grasa'),('enr','(?<!non )enrichi','(?<!sin )enriquecid')]
    for q in D['Q']:
        b=[n for n,a,c in R if bool(re.search(a,q[1],re.I))!=bool(re.search(c,N[q[0]],re.I))]
        b=[x for x in b if not(x=='cru' and ('crudit' in q[1].lower() or 'jambon cru' in q[1].lower())) and not(x=='sucré' and 'Maíz dulce' in N[q[0]])]
        if b and q[2]>2: print(q[0],q[2],'|',q[1][:90],'|',N[q[0]][:95],b)
    nb=lambda s:sorted(x.replace(',','.') for x in re.findall(r'\d+(?:[.,]\d+)?',s))
    for q in D['Q']:
        if nb(q[1])!=nb(N[q[0]]): print('NB',q[0],q[1][:90],'|',N[q[0]][:90])
    import random; random.seed(9)
    for q in random.sample(D['Q'],60): print('  ',N[q[0]][:130])
