import re,json,os
from keys import K
from ciq import D
from asm_es import nom
keys=[k for k in K if k!='texte français']
vals=[v.replace('\\n','\n') for v in open('es_vals.txt',encoding='utf-8').read().rstrip('\n').split('\n')]
assert len(keys)==len(vals),(len(keys),len(vals))
emo=lambda t:re.findall(r'[\U0001F000-\U0001FAFF\u2190-\u27BF\u2B00-\u2BFF]',t)
for k,v in zip(keys,vals):
    if sorted(re.findall(r'\{\w+\}',k))!=sorted(re.findall(r'\{\w+\}',v)) and '{u}' not in k: print('VAR',k,'=>',v)
    if sorted(emo(k))!=sorted(emo(v)): print('EMO',k,'=>',v)
    if sorted(re.findall(r'</?\w+',k))!=sorted(re.findall(r'</?\w+',v)): print('TAG',k,'=>',v)
T=dict(zip(keys,vals))
C=dict(l.split('|',1) for l in open('C_es.txt',encoding='utf-8').read().strip().split('\n'))
assert set(C)=={c[3] for c in D['C']},set(C)^{c[3] for c in D['C']}
Qn={q[0]:nom(q[0],q[1]) for q in D['Q']}
U={'portion':'ración','unité':'unidad','pomme':'manzana','banane':'plátano','orange':'naranja','clémentine':'mandarina','fraise':'fresa','grain':'uva','poire':'pera','pêche':'melocotón','nectarine':'nectarina','kiwi':'kiwi','cerise':'cereza','abricot':'albaricoque','prune':'ciruela','tranche':'rebanada','tronçon 10 cm':'trozo de 10 cm','biscotte':'biscote','croissant':'cruasán','pain au chocolat':'napolitana','crêpe':'crepe','gaufre':'gofre','galette':'tortita','pain':'panecillo','pot':'tarrina','carré':'onza','barre':'barrita','biscuit':'galleta','part':'porción','donut':'dónut','cuillère à café':'cucharadita','cuillère à soupe':'cucharada','bonbon':'gominola','morceau':'terrón','verre':'vaso','canette':'lata','brique':'brik','tasse':'taza','croque':'sándwich','pièce':'pieza','bouteille':'botella','paquet':'paquete','boîte':'caja','boite':'caja','sachet':'sobre','boule':'bola','gâteau':'pastel','bâtonnet':'palito','gourde':'bolsita','saucisse':'salchicha','rouleau':'rollo','œuf':'huevo','bol':'bol','gaufrette':'barquillo','tablette':'tableta','bloc':'bloque','yaourt':'yogur','barquette':'bandeja','assiette':'plato','glace':'helado','plat':'plato','cornet':'cucurucho','tartelette':'tartaleta','chips':'patata frita'}
js=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
R='/home/claude/assiette-sienna/lang/'
lignes=',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(v,ensure_ascii=False) for k,v in T.items())
open(R+'es.js','w',encoding='utf-8').write('''/* ESPAÑOL (España) : textes de l'appli. La clé est le texte français de index.html, la valeur est la traduction.
 {n}, {u}… sont remplacés par l'appli : à garder tels quels. */
L.loc='es-ES';
L.produits='produits-off-es.json';
L.T={
'''+lignes+'''
};
/* Unités (toujours enregistrées en français) */
L.U='''+js(U)+''';

/* ---------- ALERTE CRU / CUIT : comme en France, l'étiquette est pour le produit cru ---------- */
L.cru=n=>{const s=(' '+n.replace(/[^a-z0-9]+/g,' ')+' ').replace(/ (con|de|y|a base de) harina .*$/,' ');
  return / (pasta|espaguetis?|spaghetti|macarron(es)?|penne|plumas|helices|fusilli|farfalle|lazos|rigatoni|tiburones|tallarin(es)?|tagliatelle|fettuccine|linguine|fideos?|noodles?|arroz|cuscus|couscous|cous cous|bulgu?r|quinoa|quinua|cebada|espelta|mijo|lentejas?|garbanzos?|alubias?|judias? (blancas?|pintas?|rojas?|negras?)|frijol(es)?|legumbres?) /.test(s)
    &&!/ (cocid[oa]s?|precocid[oa]s?|cocinad[oa]s?|hervid[oa]s?|list[oa]s?|microondas|minutos|salsa|ensalada|con leche|leche|bebida|tortitas?|galletas?|inflad[oa]s?|crackers?|snacks?|chips|en conserva|bote|al natural|frit[oa]s?|harina|vinagre|hojaldre|quebrada|filo|de dientes|de almendras?|de azucar|chocolates?|cacao|sopa|crema|caldo|hummus|postre|yogur|hamburguesas?|fideua|paella|tres delicias|aceite|morcilla|lasana|barritas?|pan|picos|crujiente|para untar) /.test(s)};
L.cruTxt=c=>c>=40?'⚠️ Valor del producto CRUDO (seco). Pésalo antes de cocinarlo, o elige «cocido» en «Pasta y arroz».'
  :'⚠️ ¿Crudo o cocido? Mira el paquete y pesa el alimento de la misma forma. Si dudas, pregunta a un adulto.';

/* ---------- RECHERCHE : pluriels et synonymes (Espagne et Amérique latine), sans accents ---------- */
L.racine=w=>w.length<5?w:/[bcdfghjklmnpqrtvxyz]es$/.test(w)&&w.length>5?w.slice(0,-2):w.endsWith('s')&&!/(is|us)$/.test(w)?w.slice(0,-1):w;
L.debutMot=true;
L.SYN='''+js({'papa':['patata'],'papas':['patata'],'jugo':['zumo'],'batata':['boniato'],'camote':['boniato'],'frijoles':['alubia'],'frijol':['alubia'],'judias':['alubia','judia'],'alubias':['judia blanca'],'habichuelas':['alubia','judia'],'durazno':['melocoton'],'frutilla':['fresa'],'banana':['platano'],'mani':['cacahuete'],'choclo':['maiz'],'elote':['mazorca','maiz'],'nuez':['nueces'],'nueces':['nuez'],'croissant':['cruasan'],'croquetas':['croqueta'],'donut':['berlina'],'torta':['pastel','tarta'],'tarta':['pastel'],'pastel':['tarta'],'bollo':['bolleria','brioche','bollito'],'bollos':['bolleria','brioche','bollito'],'tortitas':['tortita','pancake'],'pancake':['tortita'],'panqueque':['tortita','crepe'],'refresco':['cola','bebida con gas','limonada'],'limonada':['refresco de lima'],'sprite':['refresco de lima'],'coca':['cola'],'nutella':['crema de cacao'],'nocilla':['crema de cacao'],'colacao':['cacao'],'mazorca':['maiz'],'gambas':['gamba','langostino'],'langostinos':['langostino','gamba'],'bocata':['bocadillo'],'sandwich':['bocadillo'],'bocadillo':['sandwich'],'macarrones':['pasta'],'espaguetis':['pasta'],'chuches':['gominola','caramelo'],'caramelos':['caramelo'],'helados':['helado'],'polo':['polo, sorbete'],'salchichas':['salchicha'],'mermelada':['confitura','jalea'],'confitura':['mermelada'],'flan':['natilla'],'natillas':['natilla'],'setas':['seta','champinon'],'champinones':['champinon'],'cereales':['cereal','copos'],'galletas':['galleta','cookie'],'tostada':['pan tostado','biscote'],'barra':['baguette'],'yogurt':['yogur'],'batido':['smoothie','milkshake','bebida lactea'],'mandarina':['clementina'],'arandanos':['arandano'],'uvas':['uva'],'huevos':['huevo']})+''';

/* ---------- ICÔNES pour les produits et aliments écrits en espagnol ---------- */
L.ICONS=[
 [/patata|papas|chips|pringles|rosti/,'🥔'],[/nutella|nocilla|crema de (cacao|avellana|chocolate)/,'🌰'],[/helad|sorbete|magnum|cornetto|\\bpolos? /,'🍦'],
 [/muffin|magdalena|cupcake/,'🧁'],[/gallet|cooki|barquill|oreo|cracker|principe|digestive|chiquilin|maria |tostarica/,'🍪'],
 [/cereal|muesli|granola|copos|avena|corn ?flakes|cheerios|choco krispies|chocapic/,'🥣'],
 [/arroz con leche|natilla|flan|yogur|mousse|cuajada|danonino|petit suisse|actimel/,'🍮'],
 [/chocolat|cacao|colacao|cola cao|nesquik|kinder|kitkat|mars |snickers|twix|bounty|milka|toblerone|lindt|valor /,'🍫'],
 [/lasana|pasta |espagueti|spaghett|macarr|penne|fusilli|tallarin|tagliatell|fideo|noodle|ravioli|tortellin|noqui|canelon/,'🍝'],
 [/sushi/,'🍣'],[/paella/,'🥘'],[/arroz|risotto/,'🍚'],[/cuscus|couscous|bulgu|trigo |quinoa|polenta|tabule|cebada|espelta|semola/,'🌾'],
 [/pizza|quiche|coca de|focaccia/,'🍕'],[/hamburgues/,'🍔'],[/sandwich|bocadillo|kebab/,'🥪'],[/wrap|burrito|taco|fajita|tortillas? (de (trigo|maiz)|mexicana)/,'🌯'],
 [/sopa|caldo|pure de verdur|crema de (verdur|calab|champ)|gazpacho|salmorejo/,'🍲'],[/cruasan|croissant|brioche|napolitana|ensaimada|panettone|bolleria|bollit|roscon/,'🥐'],[/pancake|crepe|tortita/,'🥞'],[/gofre/,'🧇'],[/donut|berlina|rosquilla|churro/,'🍩'],
 [/pastel|tarta|bizcocho|brownie|tiramisu|petisu|eclair|milhojas|sobao/,'🍰'],[/baguette|barra de pan|colin|picos/,'🥖'],[/\\bpan |biscote|tostad/,'🍞'],
 [/gominola|caramelo|haribo|regaliz|turron|piruleta|azucar |marshmallow|chicle/,'🍬'],[/miel |mermelada|confitura|jalea/,'🍯'],
 [/ensalada/,'🥗'],[/queso|mozzarella|parmesano|manchego/,'🧀'],
 [/zumo|jugo|nectar|smoothie|sirope|mosto/,'🧃'],[/cola |coca|pepsi|gaseosa|refresco|fanta|sprite|kas |aquarius|tonica|limonada|con gas/,'🥤'],[/cafe|\\bte |infusion|tisana/,'☕'],
 [/leche|batido/,'🥛'],[/mantequilla|margarina/,'🧈'],[/huevo|tortilla/,'🥚'],[/jamon|chorizo|salchich|beicon|bacon|mortadela|fuet|lomo|salami|pavo/,'🥓'],[/nugget|pollo|\\bave |pato/,'🍗'],[/ternera|vacuno|cerdo|cordero|carne|bistec/,'🥩'],
 [/gamba|langostino|cangrejo|bogavante/,'🍤'],[/pescado|atun|salmon|merluza|bacalao|sardina|caballa|boqueron|anchoa/,'🐟'],
 [/tomate|ketchup/,'🍅'],[/zanahoria/,'🥕'],[/maiz|palomitas/,'🌽'],[/brocoli|\\bcol |coliflor|repollo/,'🥦'],[/calabacin|pepin/,'🥒'],[/pimiento/,'🫑'],[/champinon|seta/,'🍄'],[/cebolla/,'🧅'],[/\\bajo /,'🧄'],[/berenjena/,'🍆'],[/aguacate|guacamole/,'🥑'],[/calabaza/,'🎃'],[/espinaca|lechuga|rucula|acelga/,'🥬'],[/alubia|judia|lenteja|guisante|garbanzo|hummus|haba/,'🫘'],
 [/pina /,'🍍'],[/manzana/,'🍎'],[/\\bperas? /,'🍐'],[/platano|banana/,'🍌'],[/naranja|mandarina|clementina|pomelo/,'🍊'],[/limon|lima /,'🍋'],[/fresa/,'🍓'],[/cereza|guinda/,'🍒'],[/\\buvas? |pasas/,'🍇'],[/melocoton|albaricoque|nectarina|ciruela/,'🍑'],[/mango/,'🥭'],[/kiwi/,'🥝'],[/sandia/,'🍉'],[/melon/,'🍈'],[/arandano|frambuesa|\\bmoras? |grosella|frutos rojos/,'🫐'],[/coco/,'🥥'],[/nuez|nueces|avellana|almendra|cacahuete|pistacho|anacardo/,'🥜'],[/frut/,'🍎'],[/agua/,'💧']];
''')
open(R+'es-aliments.js','w',encoding='utf-8').write("/* Noms espagnols des aliments de la table Ciqual 2025 (Anses, Licence Ouverte). Il n'existe pas de noms espagnols officiels :\n traduction faite pour l'appli, à relire par une personne espagnole. C = liste simplifiée. */\nL.C="+js(C)+";\nL.Q="+js(Qn)+";\n")
