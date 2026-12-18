# Fabrication des langues (pas publié avec l'appli)

Sert à refaire ou à ajouter une langue. Les chemins des scripts sont à adapter (`/home/claude/...`).

- `ciq.py` lit la table Ciqual 2025 (fichier `alim_2025_11_03.xml` de l'Anses) et les aliments de `index.html`.
- `keys.py` liste les textes de l'interface ; `en_vals.txt`, `it_vals.txt` et `es_vals.txt` donnent les traductions, dans le même ordre.
- Anglais : `build_en.py` puis `build2.py` (noms officiels Ciqual + corrections).
- Italien : pas de noms officiels. `seg2.py` coupe les noms français en morceaux (`H.txt` = aliments, `M.txt` = préparations),
  traduits dans `it_H1/2/3.txt` et `it_M.txt` (les lignes `=` vérifient l'alignement). `asm_it.py` assemble et accorde, `build_it.py` écrit `lang/`.
- Espagnol (Espagne) : même méthode, `es_H1/2/3.txt`, `es_M.txt`, `es_vals.txt`, `C_es.txt`, `asm_es.py`, `build_es.py`.
- Vérification : `ctx.py` affiche côte à côte français, italien et espagnol pour les mots dont le sens dépend du contexte (noix, doux, fermier…).

## Depuis le 18 décembre 2026 (trois styles)
- Les textes de l'interface se changent maintenant directement dans `lang/en.js`, `it.js` et `es.js` (ne plus relancer `build_*.py` pour les textes : ils ne connaissent pas les nouveaux).
- `outils/valeurs.py` fabrique `valeurs.js` (protéines, fibres, énergie de la table Ciqual).
- L'étiquette git `avant-nouveau-style` garde la version d'avant.
