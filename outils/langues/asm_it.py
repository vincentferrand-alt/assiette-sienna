import re,collections
from align import load
from seg2 import MOY
from seg import segs
from ciq import D
Hk=open('H.txt',encoding='utf-8').read().split('\n'); Mk=open('M.txt',encoding='utf-8').read().split('\n')
H={**load(Hk[:640],'it_H1.txt')[0],**load(Hk[640:1260],'it_H2.txt')[0],**load(Hk[1260:],'it_H3.txt')[0]}
M,_=load(Mk,'it_M.txt')
# genre et nombre du premier mot
G={}
def g(k,ws):
    for w in ws.split(): G[w]=k
g('ms',"cordon pesce carne_ ragù tabulè kefir yogurt pane latte caffè tè olio aceto succo rosmarino salame cervelas chorizo surimi ketchup miso tofu tempeh seitan hummus guacamole ktipiti tzatziki burger hamburger cheeseburger hot wrap croque-madame croque-monsieur pan risotto pasticcio cake plumcake muffin pancake waffle wafer éclair brownie cookie donut sorbetto gelato milkshake smoothie cola kombucha cocktail cacao cioccolato mango kiwi cachi lime litchi durian longan kumquat pomelo taro gombo couscous bulgur riso frik mais bambù crosne platano avocado finocchio porro peperone cardo fiore cavolfiore scalogno cuore fegato rognone cervello ventriglio sanguinaccio boudin confit foie corned pavé bretzel bagel popcorn blinis toast sushi yakitori falafel carpaccio pâté pesto chili cassoulet chop pot-au-feu aligot soufflé gratin chewing marshmallow marron calisson macaron speculoos florentin muesli baba cheesecake paris-brest canelé kouign-amann far baklava crumble flan bignè dulce lievito germe pollo tonno tonnetto salmone branzino persico merlano carango capelin halibut ippoglosso storione cefalo squalo suro spratto coregone tilapia- grongo astice scampo calamaro polpo baccalà gattuccio cavallo capretto montone maiale capriolo cinghiale cervo tacchino piccione struzzo cappone fagiano coniglio strutto lardo fruttosio polline isolato gouda cheddar edam camembert brie reblochon roquefort comté beaufort cantal emmental gruyère parmigiano pecorino grana asiago provolone mascarpone gorgonzola morbier munster livarot maroilles époisses coulommiers langres chaource neufchâtel saint-marcellin saint-félicien saint-nectaire saint-paulin salers abondance pont-l'évêque carré chabichou pélardon crottin picodon pouligny selles-sur-cher chevrot rocamadour valençay sainte-maure mont bleu brocciu ossau-iraty tramezzino dattero babà french coulis fondo fumetto court-bouillon bicarbonato tiramisù crème_ panettone croissant pain girasole- dessert minestrone spezzatino prosciutto pomodoro eglefino caviale pilchard haddock rillette- pesto sedano cetriolo cappello caramello pollame sangue brodo tortino merluzzo tronchetto salmerino muso budino pettine buccino cuore baccello maracuja melone limone pompelmo lampone mandarino rombo nasello scorfano dentice sgombro luccio pangasio lupo pagello granatiere ciclottero abramide sarago uovo grongo gambero gamberetto granchio tarassaco crescione gallo rambutan tamarindo amido zucchero miele sciroppo edulcorante nettare estratto gelificante sostituto preparato grasso burro tajine- mirtillo fico ribes- sesamo lino chia- seme radicchio topinambur igname- pancarré muffin cono pisello fagiolo legume ananas cetriolino superalcolico lecca-lecca hummus zabaione semolino tête- fourme- navarin zampa- dolce confetto rocher pasto kefir snack cracker tapioca- ricotta- flammkuchen- torrone misto granoturco capperi- manzo vitello agnello anatra-")
g('fs',"carne trota paella carota moussaka quiche pizza focaccia fougasse crêpe lattuga bietola chayote indivia insalata cicoria scarola rucola rapa zucca zucchina melanzana patata cipolla manioca igname lenticchia fava noce nocciola mandorla arachide pecan castagna soia chia canapa quinoa polenta semola pasta farina fecola crusca vaniglia gelatina tapenade besciamella maionese salsa vinaigrette harissa senape panna burrata feta brousse ricotta mozzarella raclette mimolette fontina tomme tome tête fourme boulette cancoillotte faisselle mousse île acerola anona feijoa papaya anguria pera mela pesca albicocca ciliegia fragola mora uva banana arancia clementina prugna susina melagrana guava carambola giaca nespola macedonia composta confettura marmellata composta brioche chouquette meringa madeleine torta crostata charlotte galette tarte cialda meringa coppa limonata gazzosa bevanda bibita acqua tisana cicoria cioccolata infuso- anguilla carpa sogliola limanda platessa razza triglia orata palamita boga salpa molva aringa acciuga sardina cernia gallinella corvina lampuga aguglia tanuta tilapia bottatrice lucioperca rana cozza ostrica aragosta vongola capasanta seppia lumaca granseola mazzancolla littorina orecchia faraona gallina quaglia oca lepre anatra lingua trippa fesa coppa bresaola mortadella andouille andouillette galantina testa pancetta salsiccia rillettes- quenelle- taramasalata accra margarina omelette tortilla piperade ratatouille terrina ossobuco- mulukhiyah tajine choucroute tartiflette gougère pissaladière tielle pastilla tartina salicornia moringa tetragonia acetosa valerianella pastinaca scorzonera scorzobianca barbabietola rutabaga erba verdura frutta bacca tahina lecitina melassa tonica polpetta base sfogliatina girella merendina tortina barretta caramella pastiglia scorza crema corona baked costata paletta spalla selvaggina zuppa minestra pera misticanza amarena nettarina frutta foglia platessa dorata fetta galletta polvere gazzosa preparazione scaglia")
g('mp',"funghi nuggets straccetti bocconcini ravioli gnocchi noodles germogli fagiolini piselli ceci spinaci crauti capperi crostini vermicelli fiocchi cereali corn chicchi gamberetti gamberi frutti latterini salumi dadini chips- spicchi cipolline- canditi profiteroles-")
g('fp',"lasagne verdure polpette cozze taccole olive uova cipolline proteine codette arachidi patatine crocchette patate melanzane animelle frattaglie rillettes quenelle albicocche pere palline chips fave profiteroles tartine")
def gn(it):
    w=re.sub(r"[(),]","",it.split()[0].lower()); w=w.split("'")[-1] if "'" in w and w not in G else w
    if it.startswith('Uova'): return 'fp'
    if w in G: return G[w]
    if w.endswith('a'): return 'fs'
    if w.endswith('o'): return 'ms'
    return None
def acc(m,k):
    i={'ms':0,'fs':1,'mp':2,'fp':3}[k]
    def f(x):
        st=x.group(1);t=x.group(2)
        if t=='~': return st+'eeii'[i]
        if t=='#' and st in('bianc','fresc','ricc','secc','bianch'): return st+['o','a','hi','he'][i]
        if t=='#': return st+(['o','a','i','he'][i] if st.endswith('c') else 'oaie'[i])
        if st.endswith('i') and i==2: return st
        return st+'oaie'[i]
    return re.sub(r"([A-Za-zàèéìòù]+)([*#~])",f,m)
g('fs','specialità millefoglie'); g('ms','purè medaglione vol-au-vent caffellatte bombolone brick ribes girasole flammkuchen rösti piede sebaste clafoutis profiterole'); g('mp','würstel fagioli'); g('fp','fette'); G['crème']='fs'
G['samosa']='ms'
OV={'19038':'Latte 1,2% di grassi, UHT, arricchito con vitamine','20044':'Zucca (potiron), cruda','6106':'Manzo, rotolo di girello crudo'}
manq=collections.Counter()
def nom(code,fr):
    if code in OV: return OV[code]
    moy=bool(MOY.search(fr)); x=segs(MOY.sub('',fr).strip()); h=H[x[0]]; k=gn(h)
    if k is None: manq[h.split()[0]]+=1; k='ms'
    r=', '.join([h]+[acc(M[y],k) for y in x[1:]]); r=re.sub(r'\bdolc[ei]\b(?=,|$)',lambda m:m.group(0),r)
    if re.match('Yogurt|Latte ferm|Formaggio bianco|Formaggio fresco|Faisselle|Specialità a base di latte',r): r=r.replace('al naturale','bianco')
    if re.match('Burro|Olio di burro|Grasso',r): r=r.replace('dolce','non salato')
    if fr.startswith('Hareng'): r=r.replace('dolce','poco salata')
    if fr.startswith('Veau, noix'): r=r.replace('polpa senza corallo','fesa (taglio noix)')
    return r+(' (valore medio)' if moy else '')
if __name__=='__main__':
    N={q[0]:nom(q[0],q[1]) for q in D['Q']}
    print(manq)
    print('decimales',[ (q[0],q[1],N[q[0]]) for q in D['Q'] if re.search(r'\d,\d',q[1])])
    by=collections.defaultdict(list)
    for q in D['Q']: by[N[q[0]].lower()].append(q)
    print('DOUBLONS'); 
    for k,v in by.items():
        if len(v)>1: print(k,[(a[0],a[1],a[2]) for a in v])
    print('DOUX',[(q[1],N[q[0]]) for q in D['Q'] if re.search(r', (doux|entier|brun|jaune|frais|coeur|cône|choix|beurre|nature|sifflet|laitier|chaude)\b',q[1])][:45])
