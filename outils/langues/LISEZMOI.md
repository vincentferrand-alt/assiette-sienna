# Fabrication des langues (pas publié avec l'appli)

Sert à refaire ou à ajouter une langue. Les chemins des scripts sont à adapter (`/home/claude/...`).

- `ciq.py` lit la table Ciqual 2025 (fichier `alim_2025_11_03.xml` de l'Anses) et les aliments de `index.html`.
- `keys.py` liste les textes de l'interface ; `en_vals.txt` et `it_vals.txt` donnent les traductions, dans le même ordre.
- Anglais : `build_en.py` puis `build2.py` (noms officiels Ciqual + corrections).
- Italien : pas de noms officiels. `seg2.py` coupe les noms français en morceaux (`H.txt` = aliments, `M.txt` = préparations),
  traduits dans `it_H1/2/3.txt` et `it_M.txt` (les lignes `=` vérifient l'alignement). `asm_it.py` assemble et accorde, `build_it.py` écrit `lang/`.
- Espagnol : refaire `es_*.txt` sur le même modèle.
