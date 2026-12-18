import re,json,os
from keys import K
from ciq import D
from asm_it import nom
keys=[k for k in K if k!='texte français']
vals=[v.replace('\\n','\n') for v in open('it_vals.txt',encoding='utf-8').read().rstrip('\n').split('\n')]
assert len(keys)==len(vals),(len(keys),len(vals))
emo=lambda t:re.findall(r'[\U0001F000-\U0001FAFF\u2190-\u27BF\u2B00-\u2BFF]',t)
for k,v in zip(keys,vals):
    if sorted(re.findall(r'\{\w+\}',k))!=sorted(re.findall(r'\{\w+\}',v)) and '{u}' not in k: print('VAR',k,'=>',v)
    if sorted(emo(k))!=sorted(emo(v)): print('EMO',k,'=>',v)
    if sorted(re.findall(r'</?\w+',k))!=sorted(re.findall(r'</?\w+',v)): print('TAG',k,'=>',v)
T=dict(zip(keys,vals))
C=dict(l.split('|',1) for l in open('C_it.txt',encoding='utf-8').read().strip().split('\n'))
assert set(C)=={c[3] for c in D['C']},set(C)^{c[3] for c in D['C']}
NUT=('Mandorla','Nocciola','Arachid','Anacardo','Pistacchio','Noce','Sesamo','Girasole','Pinolo','Castagna','Frutta a guscio')
def fin(q):
    n=nom(q[0],q[1])
    if n.startswith(NUT): n=re.sub(r'alla griglia','tostat'+('i' if n.startswith('Arachidi') else 'o' if n.split(',')[0].split()[0] in('Anacardo','Pistacchio','Sesamo','Girasole','Pinolo') else 'a'),n)
    if n.startswith('Pasta secca') and 'cott' in n: n=n.replace('Pasta secca','Pasta',1)
    if n.startswith('Girasole, semi'): n=n.replace('tostato','tostati').replace('salato','salati')
    if n.startswith('Biscotto'): n=n.replace('medaglione o tortino','tondo')
    return n
Qn={q[0]:fin(q) for q in D['Q']}
U={'portion':'porzione','unité':'pezzo','pomme':'mela','banane':'banana','orange':'arancia','clémentine':'clementina','fraise':'fragola','grain':'chicco','poire':'pera','pêche':'pesca','nectarine':'nettarina','kiwi':'kiwi','cerise':'ciliegia','abricot':'albicocca','prune':'prugna','tranche':'fetta','tronçon 10 cm':'pezzo da 10 cm','biscotte':'fetta biscottata','croissant':'cornetto','pain au chocolat':'saccottino','crêpe':'crêpe','gaufre':'waffle','galette':'piadina','pain':'panino','pot':'vasetto','carré':'quadratino','barre':'barretta','biscuit':'biscotto','part':'fetta','donut':'ciambella','cuillère à café':'cucchiaino','cuillère à soupe':'cucchiaio','bonbon':'caramella','morceau':'zolletta','verre':'bicchiere','canette':'lattina','brique':'brick','tasse':'tazza','croque':'toast','pièce':'pezzo','bouteille':'bottiglia','paquet':'confezione','boîte':'scatola','boite':'scatola','sachet':'bustina','boule':'pallina','gâteau':'torta','bâtonnet':'bastoncino','gourde':'pouch','saucisse':'salsiccia','rouleau':'rotolo','œuf':'uovo','bol':'ciotola','gaufrette':'wafer','tablette':'tavoletta','bloc':'blocco','yaourt':'yogurt','barquette':'vaschetta','assiette':'piatto','glace':'gelato','plat':'piatto','cornet':'cono','tartelette':'tartelletta','chips':'patatina','biscotto':'biscotto','fetta':'fetta','porzione':'porzione','slices':'fetta'}
js=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
R='/home/claude/assiette-sienna/lang/'
lignes=',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(v,ensure_ascii=False) for k,v in T.items())
open(R+'it.js','w',encoding='utf-8').write('''/* ITALIANO : textes de l'appli. La clé est le texte français de index.html, la valeur est la traduction.
 {n}, {u}… sont remplacés par l'appli : à garder tels quels. */
L.loc='it-IT';
L.produits='produits-off-it.json';
L.T={
'''+lignes+'''
};
/* Unités (toujours enregistrées en français) */
L.U='''+js(U)+''';

/* ---------- ALERTE CRU / CUIT : comme en France, l'étiquette est pour le produit cru ---------- */
L.cru=n=>{const s=(' '+n.replace(/[^a-z0-9]+/g,' ')+' ').replace(/ (con|di|da|e|ai|alla) farin[ae] .*$/,' '); // « penne con farina d'avena » reste une pâte
  return / (pasta|spaghetti|spaghettoni|linguine|bucatini|maccheroni|penne|pennette|fusilli|farfalle|rigatoni|mezze maniche|paccheri|conchiglie|orecchiette|tagliatelle|fettuccine|pappardelle|ditalini|tortiglioni|sedani|vermicelli|noodles?|riso|couscous|cous cous|cuscus|bulgur|quinoa|orzo|farro|semola|miglio|lenticchi[ae]|ceci|fagioli|fave|legumi) /.test(s)
    &&!/ (cott[oaie]|precott[oaie]|lessat[oaie]|less[oaie]|pront[oaie]|microonde|sugo|salsa|insalata|budino|latte|torta|gallett[ae]|biscott[oi]|soffiat[oaie]|crackers?|snack|chips|in scatola|al naturale|frisella|bevanda|drink|farina|aceto|cioccolat[oa]|cacao|triangoli|mix|sfoglia|frolla|brisee|zuppa|minestra|vellutata|hummus|caffe|solubile|di mandorle|per pizza|di zucchero|gelato|yogurt|burger|polpette|olio) /.test(s)};
L.cruTxt=c=>c>=40?'⚠️ Valore del prodotto CRUDO (secco). Pesalo prima della cottura, o scegli “cotto” in “Pasta e riso”.'
  :'⚠️ Crudo o cotto? Guarda sulla confezione e pesa il cibo nello stesso modo. Se hai un dubbio, chiedi a un adulto.';

/* ---------- RECHERCHE : singulier / pluriel (mela, mele) et synonymes ---------- */
L.motif=w=>{ // « mele » trouve « mela », mais « mela » ne trouve pas « melone »
  if(w.length<4||/^pesc(a|e|i|he)$/.test(w)||!/[aeio]$/.test(w))return null;
  const r=w.replace(/[aeio]$/,'').replace(/([cg])[hi]$/,'$1');return [r,r+'[hi]?[aeio](?![a-z])'];
};
L.debutMot=true;
L.SYN='''+js({'cornetto':['croissant'],'cornetti':['croissant'],'merendina':['merendin','tortina'],'ciambella':['donut','bombolon'],'donut':['ciambell'],'bombolone':['donut'],'susina':['prugn'],'susine':['prugn'],'cocomero':['anguri'],'mandarino':['clementin'],'mandarini':['clementin'],'pesca':['pesche'],'pesche':['pesca'],'pesce':['pesci'],'pesci':['pesce'],'spigola':['branzin'],'gamberi':['gamberett','mazzancoll'],'ragu':['bolognese'],'bolognese':['ragu'],'verza':['cavolo'],'cannellini':['fagioli bianchi','fagiolo bianco'],'borlotti':['fagioli rossi','fagiolo rosso'],'songino':['valerianell'],'panna':['pann'],'grissini':['grissin'],'fette':['fett'],'merluzzo':['merluzz'],'aranciata':['bevanda gassata alla frutta','bibita gassata'],'limonata':['limonat','gazzos'],'sprite':['gazzos'],'coca':['cola'],'nutella':['nutella','crema spalmabile'],'fritte':['fritt'],'patatine':['patatin'],'wurstel':['wurstel'],'piadina':['tortilla'],'frullato':['smoothie','milkshake'],'sottiletta':['formaggio fuso'],'sottilette':['formaggio fuso'],'gelato':['gelat'],'ghiacciolo':['ghiacciol'],'marmellata':['confettur'],'confettura':['marmellat'],'pancarre':['pane in cassetta'],'tramezzino':['tramezzin','panin'],'pizzetta':['pizz'],'budino':['crema dessert'],'cioccolato':['cioccolat'],'cioccolata':['cioccolat'],'corn':['mais soffiato','corn']})+''';

/* ---------- ICÔNES pour les produits et aliments écrits en italien ---------- */
L.ICONS=[
 [/patat|rosti|crocchett|chips|pringles/,'🥔'],[/nutella|crema (spalmabile|di nocciol|alla nocciol|al cioccolato)/,'🌰'],[/gelat[oi]|sorbett|ghiacciol|magnum|semifreddo/,'🍦'],
 [/muffin|madeleine|plumcake|merendin|tortin/,'🧁'],[/biscott|cooki|frollin|wafer|savoiard|oreo|cracker|macine|pan di stelle|gocciole|abbracci|ringo|galletti|cantucc|amarett/,'🍪'],
 [/cereal|muesli|granola|corn ?flakes|fiocchi|avena|cheerios|nesquik|coco pops/,'🥣'],
 [/cioccolat|cacao|kinder|kitkat|mars |snickers|twix|bounty|milka|toblerone|lindt|baci /,'🍫'],
 [/lasagn|pasta |spaghett|linguin|bucatin|maccheron|penne|fusill|farfall|rigaton|tagliatell|orecchiett|noodle|vermicell|raviol|tortellin|gnocch|cannellon/,'🍝'],
 [/sushi/,'🍣'],[/ris[oi] |risott/,'🍚'],[/couscous|cous cous|bulgur|farro|quinoa|polenta|tabule|orzo|semol/,'🌾'],
 [/pizz|focacc|quiche/,'🍕'],[/burger/,'🍔'],[/panin|tramezzin|toast|kebab/,'🥪'],[/wrap|tortilla|burrito|taco|piadin/,'🌯'],
 [/zupp|minestr|brodo|vellutat|passato di/,'🍲'],[/croissant|cornett|brioche|saccottin|sfogliatell|panettone|pandoro|colomba/,'🥐'],[/pancake|crepe/,'🥞'],[/waffle/,'🧇'],[/donut|ciambell|bombolon|krapfen/,'🍩'],
 [/torta|crostat|dolce|tiramisu|brownie|bigne|eclair|babà|baba /,'🍰'],[/baguette|grissin|tarall/,'🥖'],[/\\bpane |\\bpan |fett[ae] biscottat|bruschett|crostin|friselle/,'🍞'],
 [/caramell|gommos|haribo|marshmallow|liquiriz|torron|lecca|zuccher/,'🍬'],[/miele|marmellat|confettur/,'🍯'],
 [/insalat/,'🥗'],[/yogurt|budin|mousse|panna cotta|creme caramel|crema dessert|quark/,'🍮'],[/formagg|parmigian|grana |mozzarell|pecorin|ricott|stracchin|gorgonzol|fontin|provol|scamorz/,'🧀'],
 [/succ[oh]|nettar|smoothie|sciropp|estathe/,'🧃'],[/cola |coca|pepsi|gazzos|aranciat|fanta|sprite|chinott|bibit|tonic|limonat|gassat/,'🥤'],[/caffe|\\bte |tisan|infus/,'☕'],
 [/latte /,'🥛'],[/burro|margarin/,'🧈'],[/uov[oa] /,'🥚'],[/prosciutt|salam|salsicc|pancett|wurstel|mortadell|bresaol|speck/,'🥓'],[/nugget|pollo|tacchin|anatr/,'🍗'],[/manzo|bistecc|vitell|maial|agnell|carne/,'🥩'],
 [/gamber|granchi|aragost/,'🍤'],[/pesce|tonno|salmon|merluzz|sardin|sgombr|acciugh|orata|branzin/,'🐟'],
 [/pomodor|ketchup|passata|ragu|sugo/,'🍅'],[/carot/,'🥕'],[/mais|popcorn/,'🌽'],[/broccol|cavol/,'🥦'],[/zucchin|cetriol/,'🥒'],[/peperon/,'🫑'],[/fungh|fungo/,'🍄'],[/cipoll/,'🧅'],[/aglio/,'🧄'],[/melanzan/,'🍆'],[/avocado|guacamole/,'🥑'],[/zucca/,'🎃'],[/spinac|lattug|rucol|radicch/,'🥬'],[/fagiol|lenticchi|piselli|ceci|hummus|fave/,'🫘'],
 [/ananas/,'🍍'],[/\\bmel[ae] /,'🍎'],[/\\bper[ae] /,'🍐'],[/banan/,'🍌'],[/aranc|clementin|mandarin|pompelm/,'🍊'],[/limon|lime /,'🍋'],[/fragol/,'🍓'],[/cilieg|amaren/,'🍒'],[/uva|uvetta/,'🍇'],[/pesc[ah]|albicocc|nettarin|prugn|susin/,'🍑'],[/mango/,'🥭'],[/kiwi/,'🥝'],[/anguri/,'🍉'],[/melon/,'🍈'],[/mirtill|lampon|ribes|mora |more |frutti (di bosco|rossi)/,'🫐'],[/cocco/,'🥥'],[/noci|nocciol|mandorl|arachid|pistacch|anacard/,'🥜'],[/frutt/,'🍎'],[/acqua/,'💧']];
''')
open(R+'it-aliments.js','w',encoding='utf-8').write("/* Noms italiens des aliments de la table Ciqual 2025 (Anses, Licence Ouverte). Il n'existe pas de noms italiens officiels :\n traduction faite pour l'appli, à relire par une personne italienne. C = liste simplifiée. */\nL.C="+js(C)+";\nL.Q="+js(Qn)+";\n")
print(os.path.getsize(R+'it.js'),os.path.getsize(R+'it-aliments.js'))
