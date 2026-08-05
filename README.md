# Observatoire du complotisme

Site Jamstack statique — HTML, CSS et JavaScript purs, sans build, sans dépendance, sans traceur. Douze pages synthétisant un corpus de recherche sur le complotisme.

## Contenu

| Fichier | Section |
| --- | --- |
| `index.html` | Accueil — thèse, repères chiffrés, sommaire |
| `definitions.html` | Épistémologie : Popper, Hofstadter, Taguieff, Barkun, Reichstadt, Cassam, les 5 règles, la critique de la notion |
| `histoire.html` | Frise chronologique filtrable, de Catilina (63 av. J.-C.) à l'IA générative |
| `psychologie.html` | Boltanski, Goertzel, Fonagy, Golec de Zavala, Pennycook & Rand |
| `complots-reels.html` | Gladio, COINTELPRO, MK-Ultra, Tuskegee + agnotologie (Proctor, Oreskes & Conway) |
| `diffusion.html` | Étude MIT sur la viralité, marché cognitif, risque par plateforme, conséquences matérielles |
| `prevalence.html` | Enquêtes Ifop 2018 / 2019 / 2023, données internationales, érosion démocratique |
| `scientifiques.html` | Duesberg, Wakefield, Jones, Montagnier, Raoult, Henrion-Caude, Fourtillan, Vanden Bossche |
| `ufologie.html` | GEIPAN (méthode étrangeté × consistance), zététique, Petit/Ummo/Janus, Loeb, Mack, Nolan, von Däniken, vague belge |
| `resilience.html` | Debunking, prebunking, Bad News, résultats 2024-2025, commission Bronner + quiz interactif |
| `glossaire.html` | 27 termes clés |
| `sources.html` | Bibliographie et réserves méthodologiques |

Assets : `css/style.css` (système de design complet) et `js/site.js` (navigation active, filtre chronologique, animation des graphiques, quiz).

## Déploiement sur GitHub Pages

Le dépôt cible est `ouaisfieu/complotisme`, publié sur `https://ouaisfieu.github.io/complotisme/`. Tous les liens sont relatifs : le site fonctionne aussi bien à la racine d'un domaine que dans un sous-répertoire.

```bash
git clone https://github.com/ouaisfieu/complotisme.git
cd complotisme

# copier ici le contenu de ce dossier (index.html, css/, js/, .nojekyll, etc.)

git add .
git commit -m "Observatoire du complotisme"
git push origin main
```

Puis, dans **Settings → Pages** du dépôt : *Build and deployment* → **Deploy from a branch**, branche `main`, dossier `/ (root)`. Le site est en ligne en quelques minutes.

Sans terminal : sur la page du dépôt, **Add file → Upload files**, glisser-déposer l'ensemble en conservant les dossiers `css/` et `js/`, puis committer.

> Le fichier `.nojekyll` est présent pour désactiver le traitement Jekyll de GitHub Pages. Ne pas le supprimer.

## Régénérer le site

Les pages sont produites par un générateur Python (fourni dans le dossier parent) : `gen_layout.py` fournit la coquille commune, `gen_a.py`, `gen_b.py` et `gen_c.py` contiennent le contenu, `build.py` assemble le tout dans `dist/`.

```bash
python3 build.py
cp -r css js dist/
```

Pour modifier ponctuellement une page, éditer directement le HTML généré convient aussi : les fichiers sont autonomes.

## Personnalisation

- **Palette et typographie** : variables CSS en tête de `css/style.css`, bloc `:root`. Les trois couleurs sémantiques (`--verdigris` documenté, `--crimson` fabriqué, `--amber` persécutoire) encodent la distinction centrale du dossier — les changer change le sens.
- **Quiz** : le tableau `Q` dans `js/site.js`.
- **Frise** : chaque `<article class="ev" data-era="…">` ; les valeurs de `data-era` doivent correspondre aux `data-era` des boutons de filtre.

## Licence

Contenu proposé sous CC BY-NC 4.0. Polices servies par Google Fonts (Bodoni Moda, Spectral, JetBrains Mono), sous licence SIL Open Font.
