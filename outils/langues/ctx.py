import json,re,collections
from ciq import D,A
from seg2 import dec
def lang(c):
    s=open(f'/home/claude/assiette-sienna/lang/{c}-aliments.js',encoding='utf-8').read(); return json.loads(s[s.index('L.Q=')+4:].rstrip().rstrip(';'))
IT,ES,EN=lang('it'),lang('es'),lang('en')
MOTS="noix,coeur,côte,fond,doux,choix,sifflet,pastille,quetsche,feuille,chair,pied,queue,tête,jaune,vert,verte,blanche,blanc,brun,graine,gousse,fruit,pousse,pousses,tige,tubercule,fraise,ananas,concentré,entier,frais,fraîche,fondante,croquante,moulu,marinés,râpé,confit,sec,sèche,séché,séchée,surgelé,tranches,en tranche,miettes,bloc,stick,base orange,supérieur,tendre,bio,laitier,fermier,élevage,nature,joue,ris,langue,cuite,cuit,grillée,grillé,rond,plate,gazeuse,chaude,froide,allumettes,poitrine,maigre,fumés,crus,cuits,boisson instantanée,infusé,reine ou regina,boeuf,veau,porc,jambon,filet,lardon,sauce,beurre,vierge,pelé,pelée,émondée,épluchée,cerneau,en branches,avec sauce,en sauce,type cordon bleu,fourrée aux fruits,tablette,coulis".split(',')
if __name__=='__main__':
    for m in MOTS:
        q=[x for x in D['Q'] if m in dec(x[1])[0][1:]]
        heads=collections.OrderedDict()
        for x in q: heads.setdefault(dec(x[1])[0][0],x)
        if len(heads)<1: continue
        print('##',m,'|',len(q))
        if len(heads)<=14 or m in('noix','doux','cuit','cuite','frais','fond','coeur'):
            for h,x in list(heads.items())[:26]: print('  ',x[2],x[1][:60],'|',IT[x[0]][:70],'|',ES[x[0]][:70])
