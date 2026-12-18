# Fabrique l'aperçu (langues incluses, sans partage famille ni mise à jour)
import re
R='/home/claude/assiette-sienna/'
s=open(R+'index.html',encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('<link rel="manifest" href="manifest.webmanifest" id="mf">','<link id="mf">')
r('<link rel="apple-touch-icon" href="icon-192.png">','')
r('<title>Mon assiette</title>','<title>Mon assiette – aperçu des langues</title>\n<meta name="claude:search" content="Aperçu de test en français, anglais, italien et espagnol d\'une appli qui compte les glucides d\'un repas : on choisit un aliment par image, on tourne une roue pour le poids, le total s\'affiche en grand. Carb counting app, contacarboidrati, contador de hidratos.">')
m=[l for l in s.split('\n') if l.startswith("if(LANG!=='fr')document.write(")]; assert len(m)==1
inl=''
for c in('en','it','es'):
    t=open(R+f'lang/{c}.js',encoding='utf-8').read()+'\n'+open(R+f'lang/{c}-aliments.js',encoding='utf-8').read()
    assert '</script' not in t
    inl+="if(LANG==='%s'){\n%s\n}\n"%(c,t)
r(m[0],inl)
s,n=re.subn(r'const FIREBASE_CONFIG=\{.*?\n\};','const FIREBASE_CONFIG=null;',s,flags=re.S); assert n==1
r("{if(!document.hidden)checkUpdate()}","{}"); r('setTimeout(()=>checkUpdate(true),4000);',''); r('\nregisterSW();',''); r('baseLoad().then(()=>autoUpdateBase(false));','baseLoad();')
assert 'AIza' not in s
open('pub/index.html','w',encoding='utf-8').write(s); print(len(s))
