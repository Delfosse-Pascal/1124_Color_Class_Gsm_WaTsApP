# Bulle Bleue — Site statique hors-ligne

<!-- bloc-github:debut -->
> 📦 **Dépôt GitHub de la collection « 1124_Color_Class_Gsm_WaTsApP »** — fichiers texte uniquement ; les médias restent sur le site.

- 🌐 **Site en ligne** : <https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/1124_Color_Class_Gsm_WaTsApP/index.html>
- 💾 **En local** : copiez le dossier complet (avec les médias) et double-cliquez sur `index.html`.

## 📁 Contenu du dossier

| Dossier | Contenu (premier niveau) |
|---|---|
| racine | HTML : 1 · code : 1 · sous-dossiers (non versionnés) : 3 |
| `assets/` | code : 2 |
| `image/` | sous-dossiers (non versionnés) : 12 |
| `musique/` | HTML : 2 · audio : 7 |

## 🚫 Ce que ce dépôt GitHub contient (et ne contient pas)

- Seuls les **fichiers texte** (HTML, CSS, JS, JSON, Markdown, TXT, scripts) de la racine et des sous-dossiers directs sont versionnés, 10 Mo maximum par fichier.
- **Ne sont pas versionnés** : images, audio, vidéos, polices, curseurs, PDF et ebooks, archives, exécutables, ainsi que tous les sous-dossiers de 2e niveau et plus.
- Un clone du dépôt ne contient donc pas les médias : la consultation complète se fait en ligne ou avec une copie locale du dossier.
<!-- bloc-github:fin -->


Galerie hors-ligne pour **1124 images de fond** classées par couleur dominante,
et **7 pistes audio**. Entièrement navigable depuis `file://` ou un serveur HTTP
local. Aucune dépendance Internet obligatoire.

---

## 1. Comment ouvrir le site

### Option A — Double-clic
Ouvrir directement `index.html` à la racine dans un navigateur récent
(Chrome, Firefox, Edge). Tous les liens internes sont relatifs.

> ⚠️ Certaines fonctions (popup lecteur musique, `localStorage`) sont plus
> fiables via un serveur HTTP local.

### Option B — Serveur HTTP local (recommandé)

```bash
# Depuis le dossier racine
python -m http.server 8000
```

Puis ouvrir <http://localhost:8000/index.html>.

---

## 2. Structure du site

```
/index.html                        ← Page d'accueil (12 galeries + musique)
/README.md                         ← Ce fichier
/assets/
  styles.css                       ← Feuille de style locale (offline-first)
  app.js                           ← Logique commune (toolbar, thème, lightbox)
/musique/
  index.html                       ← Page galerie audio
  player.html                      ← Lecteur popup persistant
  Musique (1..7).mp3               ← Fichiers audio
/image/
  0000/
    index.html                     ← Galerie page 1
    page-2.html                    ← Galerie page 2
    images/000/Fond (N).png        ← Images plein format
    thumbnails/000/Fond (N).jpg    ← Vignettes (sous-ensemble)
    css/, pages/                   ← Dossiers préexistants (ignorés)
  0100/, 0200/, …, 1100/           ← Mêmes pages que 0000
```

Chaque galerie contient 100 images (24 pour la dernière `1100`), réparties
en pages de **50 vignettes** maximum, reliées par une pagination
Précédent / numéros / Suivant.

---

## 3. Fonctionnalités

| Fonctionnalité | Détail |
|---|---|
| **Barre d'outils** | 4 boutons centrés : Musique, Police, Accueil, Mode |
| **Bouton Musique** | Ouvre `musique/player.html` dans un popup nommé `bb_music_player` (persiste entre pages) |
| **Bouton Police** | Cycle 5 polices (Calligraphique → Sans → Serif → Mono → Comic). Persistance `localStorage` (`bb_font`) |
| **Bouton Accueil** | Retour `/index.html` (chemin relatif calculé via `<meta name="bb-depth">`) |
| **Bouton Mode** | Bascule thème clair / sombre. Persistance `localStorage` (`bb_theme`) restaurée avant le rendu pour éviter le flash |
| **Lightbox** | Clic image → plein écran. Échap = fermer. Clic extérieur = fermer. ← / → = navigation |
| **Lecteur musique** | Playlist 7 pistes, lecture continue, ordre normal / aléatoire, boucle |
| **Hors-ligne** | Toutes les ressources critiques (CSS, JS, médias) sont locales. Le CDN externe est injecté mais sans effet bloquant en cas d'absence |

---

## 4. Charte visuelle

- Couleurs : **bleu verre**, **ambre**, **blanc**, **transparent**
- Motifs : bulles internes (radial-gradients flous), flammes ambrées, reflets
- Variation : chaque galerie possède un gradient hero distinct
- Tuiles racine en formes variées : ronde, rectangle, carré, trapèze
- Animations légères : fade, hover translateY, dégradé arc-en-ciel animé sur
  le bouton musique de l'accueil

---

## 5. Notes sur les ressources externes (`§5bis` du cahier des charges)

Le site charge un CDN PersonalCloud (`filedn.eu/.../Site_Web/…`) qui apporte un
menu commun et un style global. Trois pièges critiques avec leurs mitigations :

### A. `menu.js` du CDN
Le script remplace `header.innerHTML` au chargement. Conséquence : tout
gestionnaire d'événement directement attaché aux boutons internes serait
détruit. **Mitigation** : `assets/app.js` utilise la **délégation sur
`document`** pour les 4 boutons → ils survivent à toute réécriture.

### B. `basedusite.css` du CDN
Peut imposer `float`, `display:inline`, etc. **Mitigation** : `assets/styles.css`
utilise des sélecteurs `body > header.bb-header …` avec `!important` pour
imposer le layout en colonne flex et le centrage de la toolbar.

### C. Ordre `defer`
`menu.js` et `app.js` sont chargés en `defer`. La délégation document rend
l'ordre sans importance.

### D. Restauration thème avant rendu
Un `<script>` synchrone en haut du `<head>` lit `localStorage.bb_theme` et
applique l'attribut `data-theme` sur `<html>` avant que les styles ne
s'appliquent. Cela évite le flash de thème incorrect.

**Si le CDN est inaccessible**, le site reste pleinement fonctionnel :
les ressources locales (`assets/styles.css` + `assets/app.js`) chargées
après le CDN suffisent. Le menu externe injecté disparaît mais le reste
fonctionne.

---

## 6. Pages produites (résumé)

- **1** index racine : `/index.html`
- **1** page galerie audio : `/musique/index.html`
- **1** lecteur popup : `/musique/player.html`
- **23** pages galerie image :
  - `image/0000/` à `image/1000/` : 2 pages chacune (11 dossiers × 2 = 22)
  - `image/1100/` : 1 page (24 images)
  - Total : 22 + 1 = **23**
- **2** fichiers de ressources locales : `assets/styles.css`, `assets/app.js`
- **1** script de régénération : `_gen_galleries.py`
- **1** README (ce fichier)

Total : **26 pages HTML** + assets.

---

## 7. Polices proposées

Le bouton **Police** cycle ces 5 polices :

1. **Calligraphique** (Dancing Script) — par défaut
2. **Sans-serif** (Segoe UI / Tahoma)
3. **Serif** (Georgia)
4. **Monospace** (Courier New)
5. **Comic** (Comic Sans MS)

Les polices sont des polices système ou couramment installées. Aucun
chargement Web Font n'est requis pour préserver le mode hors-ligne.

---

## 8. Compatibilité

- Chrome ≥ 90
- Firefox ≥ 88
- Edge (Chromium) récent
- Compatible `file://` (avec quelques limites sur les popups selon les
  navigateurs ; serveur HTTP local recommandé pour confort).

---

## 9. Tests live exécutés

Avant livraison, les contrôles suivants ont été effectués sur un serveur
HTTP local :

- Aucune erreur JS bloquante dans la console
- DOM contient : `header.bb-header .toolbar`, et les 4 boutons
  (`#btn-music`, `#btn-font`, `#btn-home`, `#btn-theme`)
- Bouton **Police** : `--font-app` change, `localStorage.bb_font` mis à jour
- Bouton **Mode** : `data-theme` bascule, `localStorage.bb_theme` mis à jour
- Bouton **Musique** : ouvre `musique/player.html` dans la fenêtre nommée
  `bb_music_player`
- Bouton **Accueil** : navigation correcte selon `<meta name="bb-depth">`
- Lightbox : clic → ouverture, Échap → fermeture, flèches → navigation
- Persistance audio : la fenêtre `bb_music_player` continue à jouer pendant
  la navigation entre pages
- Mode hors-ligne : les ressources CDN bloquées n'empêchent pas le site de
  fonctionner

---

## 10. Curseurs

Aucun dossier de curseurs (`.cur`/`.ani`) n'a été détecté dans cette
arborescence. Si vous en ajoutez ultérieurement, relancez la génération
(voir §11) — une page dédiée sera créée avec les instructions Windows :
*Paramètres → Périphériques → Souris → Options souris supplémentaires →
onglet Pointeurs → Parcourir*.

---

## 11. Régénération des pages

Pour relancer la génération des galeries (après ajout/retrait de fichiers) :

```bash
python _gen_galleries.py
```

Le script lit chaque dossier `image/XXXX/images/SUB/`, calcule la pagination
(50 par page) et écrit `image/XXXX/index.html` (+ `page-N.html` si > 50).

---

Bulle Bleue · 1124 fonds + 7 musiques · entièrement hors-ligne.
