import re,json
from ciq import A,D
T=json.load(open('T_en.json'))
C=dict(l.split('|',1) for l in open('C_en.txt',encoding='utf-8').read().strip().split('\n'))
assert set(C)=={c[3] for c in D['C']},set(C)^{c[3] for c in D['C']}
# corrections des noms officiels trompeurs (contrôle cru/cuit, ingrédients, doublons)
OV={'13176':"Apple, without skin, boiled/cooked in water",'13046':"Raisins (dried grapes)",'13042':"Prune (dried plum), pitted",'9901':"Rice vermicelli, cooked, no added salt",'9903':"Soy vermicelli (glass noodles), cooked, no added salt",
'25173':"Milanese-style veal escalope or breaded veal escalope, cooked",'36036':"Milanese-style chicken escalope or breaded chicken escalope, cooked",'36318':"Milanese-style turkey escalope or breaded turkey escalope, cooked",'25131':"Lasagna or cannelloni with vegetables, prepacked, cooked",'25169':"Chinese dumplings, steamed type, prepacked, cooked",
'25089':"Poultry cordon bleu (breaded escalope with ham and cheese), prepacked",'25242':"Paella (chicken, seafood, chorizo, fish), home-made",'25460':"Chicken fajitas, home-prepared from kit",'25635':"Lasagna or cannelloni with cheese and spinach, prepacked",'4036':"Potato, sautéed/pan-fried with duck fat",'4039':"Potato rosti",'7359':"Crispbread, rye, source or rich in fibre",
'24042':"Biscuit (cookie) with chocolate, fortified with vitamins and minerals",'24674':"Soft cake (pound cake, madeleine…), gluten free, prepacked",'26259':"Coleslaw salad (cabbage and carrot), with sauce, prepacked",'18039':"Lemonade with syrup, with sugar(s)",'18349':"Sports drink, with sugar(s) and sweeteners",'18328':"Syrup or concentrated drink (eg. mint, strawberry), sugar and sweetener content unknown, diluted in water (average)",
'19659':"Quark or dairy specialty, with fruits, 6-7% fat, with sugar(s)",'12033':"Soft-ripened cheese, triple cream, around 38% fat, from cow's milk",'16404':"Butter, 80% fat minimum, unsalted, easy-to-spread",'13172':"Dairy and cereal-based beverage for baby's dinner, with vegetables, from 12 months",'3000':"Baby milk, first infant formula, powder",'3002':"Baby milk, follow-on formula (stage 2), powder",'19013':"Baby milk, first infant formula, ready to drink",'19014':"Baby milk, follow-on formula (stage 2), ready to drink",
'11245':"Sauce for chips/fries, prepacked",'13153':"Stewed fruits, no added sugars (pulp or mixed fruits), prepacked, room temperature",'25081':"Lasagna or cannelloni with meat (bolognese sauce), prepacked",'23586':"Chocolate fondant or lava cake, prepacked"}
def fix(code,fr,en):
    if code in OV: return OV[code]
    if 'Pâtes sèches' in fr and re.search(r'cuites?\b',fr): en=re.sub(r',\s*dry\b','',en)  # « dry, cooked » prêtait à confusion
    en=en.replace('végétables','vegetables').replace('seasonned','seasoned').replace('miscellaneaous','miscellaneous').replace('hazelut','hazelnut').replace('Maiz/','Maize/').replace('rhum','rum').replace(' ,',',').replace(',)',')')
    en=re.sub(r'\s*-*>?\s*ARCHIVE\s*$','',en)
    en=re.sub(r'\s+',' ',en).strip(' ,'); return en[0].upper()+en[1:]
Qn={q[0]:fix(q[0],q[1],A[q[0]][1]) for q in D['Q']}
U={'portion':'portion','unité':'unit','pomme':'apple','banane':'banana','orange':'orange','clémentine':'clementine','fraise':'strawberry','grain':'grape','poire':'pear','pêche':'peach','nectarine':'nectarine','kiwi':'kiwi','cerise':'cherry','abricot':'apricot','prune':'plum','tranche':'slice','tronçon 10 cm':'10 cm piece','biscotte':'rusk','croissant':'croissant','pain au chocolat':'chocolate croissant','crêpe':'pancake','crepe':'pancake','gaufre':'waffle','galette':'piece','pain':'bun','pot':'pot','carré':'square','barre':'bar','part':'slice','donut':'doughnut','cuillère à café':'teaspoon','cuillère à soupe':'tablespoon','bonbon':'sweet','morceau':'piece','verre':'glass','canette':'can','brique':'carton','tasse':'cup','croque':'toastie','pièce':'piece','bouteille':'bottle','paquet':'packet','boîte':'box','boite':'box','sachet':'bag','boule':'ball','gâteau':'cake','bâtonnet':'stick','gourde':'pouch','saucisse':'sausage','rouleau':'roll','œuf':'egg','bol':'bowl','gaufrette':'wafer','tablette':'bar','bloc':'block','yaourt':'yoghurt','barquette':'tray','assiette':'plate','glace':'ice cream','plat':'dish','cornet':'cone','tartelette':'small tart','chips':'crisp'}
js=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
R='/home/claude/assiette-sienna/lang/'
import os; os.makedirs(R,exist_ok=True)
lignes=',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(v,ensure_ascii=False) for k,v in T.items())
open(R+'en.js','w',encoding='utf-8').write('''/* ENGLISH (UK) : textes de l'appli. La clé est le texte français de index.html, la valeur est la traduction.
 {n}, {u}… sont remplacés par l'appli : à garder tels quels. */
L.loc='en-GB';
L.produits='produits-off-gb.json'; // Royaume-Uni et Irlande
L.T={
'''+lignes+'''
};
/* Unités (toujours enregistrées en français) */
L.U='''+js(U)+''';

/* ---------- ALERTE CRU / CUIT ----------
 En France l'étiquette est presque toujours pour le produit cru ; au Royaume-Uni elle est souvent pour le produit CUIT.
 Le message dépend donc des glucides : plus de 40 g pour 100 g = forcément sec / cru. */
L.cru=n=>{const s=' '+n.replace(/[^a-z0-9]+/g,' ')+' ';
  return / (pastas?|spaghetti|linguine|macaroni|penne|fusilli|farfalle|rigatoni|conchiglie|tagliatelle|fettuccine|orzo|vermicelli|noodles?|rice|couscous|cous cous|bulgu?r|bulgh?ar|quinoa|lentils?|chickpeas?|chick peas?|barley|freekeh|split peas?|(kidney|haricot|butter|black|cannellini|pinto|borlotti) beans?) /.test(s)
    &&!/ (cooked|boiled|microwave|microwaveable|ready|sauces?|salad|pudding|milk|cakes?|krispies|crispies|puffed|biscuits?|crackers?|crisps|tinned|canned|in water|fried|drink|flour|vinegar|paper|bake|soup|meal|hoops) /.test(s)};
L.cruTxt=c=>c>=40?'⚠️ This value is for the RAW (dry) food. Weigh it before cooking, or choose “cooked” in “Pasta & rice”.'
  :'⚠️ Raw or cooked? Look on the packet. This value looks like COOKED food: if so, weigh it after cooking. If in doubt, ask an adult.';

/* ---------- RECHERCHE : pluriels et synonymes ---------- */
L.racine=w=>w.length<4||w==='peas'||/(ss|us|is)$/.test(w)?w:w.endsWith('ies')&&w.length>5?w.slice(0,-3):/(oes|shes|ches|xes)$/.test(w)?w.slice(0,-2):w.endsWith('s')?w.slice(0,-1):w;
L.debutMot=true; // « oat » ne doit pas trouver « goat » ni « coated »
L.SYN='''+js({
 'fries':['chips'],'fry':['chips'],'frie':['chips','fries'],'chip':['fries'],'chips':['fries'],'crisp':['potato crisps','chips'],'crisps':['potato crisps','chips'],'yogurt':['yoghurt'],'yoghurt':['yogurt'],'chickpea':['chick pea'],'chickpeas':['chick pea'],'aubergine':['eggplant'],'eggplant':['aubergine'],'zucchini':['courgette'],'prawn':['shrimp'],'shrimp':['prawn'],'sweetcorn':['corn'],'corn':['maize','sweetcorn'],'burger':['hamburger','cheeseburger'],'pea':['chickpea'],'sweet':['candy','candies'],'sweets':['candy','candies','jelly sweets'],'candy':['sweets'],'cookie':['biscuit'],'wholemeal':['wholewheat','whole wheat'],'wholewheat':['wholemeal'],'brown':['wholegrain','wholemeal'],'swede':['rutabaga'],'rocket':['arugula'],'lasagne':['lasagna'],'lasagna':['lasagne'],'bolognaise':['bolognese'],'donut':['doughnut'],'doughnut':['donut'],'porridge':['oat'],'oatmeal':['oat'],'mince':['minced','ground'],'soda':['carbonated','fizzy'],'fizzy':['carbonated'],'coke':['cola'],'squash':['syrup','pumpkin'],'cordial':['syrup'],'satsuma':['clementine','mandarin'],'tangerine':['mandarin'],'toastie':['toasted ham'],'bean':['beans'],'green':['french bean'],'mash':['mashed'],'fishfinger':['fish finger'],'icecream':['ice cream'],'tinned':['canned'],'peanut':['peanuts'],'bun':['rolls'],'roll':['bun'],'lolly':['lollipop','ice cream, stick'],'custard':['pastry cream'],'ketchup':['tomato sauce'],'pancake':['crepe'],'crepe':['pancake']})+''';

/* ---------- ICÔNES pour les produits et aliments écrits en anglais ---------- */
L.ICONS=[
 [/potato|chips|fries|rosti|wedges|hash brown|crisps|pringles/,'🥔'],[/peanut butter|nutella|chocolate spread|hazelnut spread/,'🌰'],[/ice.?cream|sorbet|magnum|cornetto|lolly/,'🍦'],
 [/chocolate (cake|muffin|brownie)|muffin|cupcake/,'🧁'],[/biscuit|cookie|digestive|hobnob|shortbread|oreo|custard cream|bourbon|cracker|oatcake|jammie|rich tea|belvita|flapjack/,'🍪'],
 [/cereal|muesli|granola|porridge|oats|weetabix|corn ?flakes|cheerios|krispies|shreddies|coco pops|bran flakes/,'🥣'],
 [/milkshake|chocolate milk/,'🥛'],[/chocolate|cocoa|kinder|kitkat|kit kat|mars |snickers|twix|bounty|milka|cadbury|maltesers|galaxy|wispa|toblerone|lindt/,'🍫'],
 [/lasagn|pasta|spaghetti|macaroni|penne|fusilli|tagliatelle|noodle|vermicelli|ravioli|tortellini|gnocchi/,'🍝'],
 [/sushi/,'🍣'],[/risotto|rice pudding|\\brice\\b/,'🍚'],[/couscous|bulgu|wheat grain|quinoa|polenta|tabbouleh|barley/,'🌾'],
 [/pizza|quiche/,'🍕'],[/burger/,'🍔'],[/sandwich|kebab|toastie/,'🥪'],[/wrap|tortilla|burrito|taco|fajita/,'🌯'],
 [/soup|broth|stew/,'🍲'],[/croissant|brioche|pain au chocolat|pastry|danish/,'🥐'],[/pancake|crepe|crumpet/,'🥞'],[/waffle/,'🧇'],[/doughnut|donut/,'🍩'],
 [/cake|tart|brownie|pie |eclair|scone|crumble/,'🍰'],[/baguette/,'🥖'],[/bread|toast|bagel|bun |roll |pitta|naan/,'🍞'],
 [/candy|sweets|haribo|jelly|gumm|marshmallow|toffee|fudge|liquorice|lollipop|sugar/,'🍬'],[/honey|\\bjam\\b|marmalade/,'🍯'],
 [/salad/,'🥗'],[/yogh?urt|fromage frais|custard|mousse|petits? filous/,'🍮'],[/cheese|cheddar|mozzarella|brie|babybel/,'🧀'],
 [/juice|smoothie|squash|cordial|capri.?sun|ribena|robinsons/,'🧃'],[/cola|coke|pepsi|lemonade|fanta|sprite|fizzy|soda|tonic|irn|lucozade/,'🥤'],[/coffee|\\btea\\b/,'☕'],
 [/milk/,'🥛'],[/butter /,'🧈'],[/\\beggs?\\b/,'🥚'],[/ham |sausage|bacon|salami|chorizo/,'🥓'],[/nugget|chicken|turkey|duck/,'🍗'],[/beef|steak|veal|pork|lamb|meat/,'🥩'],
 [/prawn|shrimp|crab|lobster/,'🍤'],[/fish|tuna|salmon|\\bcod\\b|haddock|sardine|mackerel/,'🐟'],
 [/tomato|ketchup/,'🍅'],[/carrot/,'🥕'],[/corn/,'🌽'],[/broccoli|cabbage|cauliflower|sprout/,'🥦'],[/courgette|cucumber|gherkin/,'🥒'],[/pepper/,'🫑'],[/mushroom/,'🍄'],[/onion/,'🧅'],[/garlic/,'🧄'],[/aubergine|eggplant/,'🍆'],[/avocado|guacamole/,'🥑'],[/pumpkin|butternut/,'🎃'],[/spinach|lettuce|rocket/,'🥬'],[/bean|lentil|peas|hummus|houmous|chickpea/,'🫘'],
 [/pineapple/,'🍍'],[/apple/,'🍎'],[/pear /,'🍐'],[/banana/,'🍌'],[/orange|clementine|satsuma|mandarin|tangerine/,'🍊'],[/lemon|lime /,'🍋'],[/strawberr/,'🍓'],[/cherr/,'🍒'],[/grape|raisin/,'🍇'],[/peach|apricot|nectarine|plum/,'🍑'],[/mango/,'🥭'],[/kiwi/,'🥝'],[/watermelon/,'🍉'],[/melon/,'🍈'],[/berr|currant/,'🫐'],[/coconut/,'🥥'],[/nut|almond|cashew|pistachio/,'🥜'],[/fruit/,'🍎'],[/water/,'💧']];
''')
open(R+'en-aliments.js','w',encoding='utf-8').write("/* Noms anglais officiels de la table Ciqual 2025 (Anses, Licence Ouverte), avec quelques corrections. C = liste simplifiée. */\nL.C="+js(C)+";\nL.Q="+js(Qn)+";\n")
print(os.path.getsize(R+'en.js'),os.path.getsize(R+'en-aliments.js'))
un={u[0] for u in re.findall(r"\['([^']+)',[\d.]+\]",'')}
