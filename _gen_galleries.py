#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate gallery index pages for each image/XXXX folder."""
import os
import re
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
IMAGE_ROOT = os.path.join(ROOT, 'image')
PER_PAGE = 50

GALLERIES = [
    ('0000', '000'),
    ('0100', '0100'),
    ('0200', '0200'),
    ('0300', '0300'),
    ('0400', '0400'),
    ('0500', '0500'),
    ('0600', '0600'),
    ('0700', '0700'),
    ('0800', '0800'),
    ('0900', '0900'),
    ('1000', '1000'),
    ('1100', '1100'),
]

HERO_GRADIENTS = [
    "linear-gradient(135deg,rgba(108,198,255,.5),rgba(255,183,51,.3))",
    "linear-gradient(120deg,rgba(255,94,108,.4),rgba(108,198,255,.4))",
    "linear-gradient(150deg,rgba(126,63,242,.4),rgba(255,209,102,.35))",
    "linear-gradient(135deg,rgba(6,214,160,.35),rgba(17,138,178,.4))",
    "linear-gradient(110deg,rgba(255,183,51,.45),rgba(255,94,108,.35))",
    "linear-gradient(160deg,rgba(108,198,255,.45),rgba(126,63,242,.35))",
    "linear-gradient(135deg,rgba(255,209,102,.45),rgba(6,214,160,.3))",
    "linear-gradient(130deg,rgba(17,138,178,.45),rgba(255,94,108,.3))",
    "linear-gradient(145deg,rgba(255,94,108,.4),rgba(126,63,242,.4))",
    "linear-gradient(135deg,rgba(6,214,160,.4),rgba(255,183,51,.35))",
    "linear-gradient(150deg,rgba(108,198,255,.4),rgba(255,209,102,.4))",
    "linear-gradient(140deg,rgba(255,183,51,.4),rgba(108,198,255,.45))",
]

DESCRIPTIONS = [
    "Premier lot du tri par couleur dominante. Tons variés, à explorer librement.",
    "Deuxième tranche de la collection, transitions chromatiques douces.",
    "Troisième série, avec une palette plus contrastée.",
    "Quatrième sélection, mélange de fonds chauds et froids.",
    "Cinquième galerie, accents flamboyants et reflets vifs.",
    "Sixième tranche, textures riches et bulles colorées.",
    "Septième série, gammes intermédiaires entre les classes.",
    "Huitième galerie, dominantes profondes et nocturnes.",
    "Neuvième tranche, scintillements et ambiances feutrées.",
    "Dixième série, tonalités lumineuses et chaleureuses.",
    "Onzième galerie, contrastes accentués et reflets ambrés.",
    "Dernière tranche : 24 images supplémentaires clôturant les 1124 fonds.",
]


def natural_key(s):
    return [int(t) if t.isdigit() else t.lower()
            for t in re.split(r'(\d+)', s)]


def human_size(n):
    if n < 1024:
        return f"{n} o"
    if n < 1024 * 1024:
        return f"{n/1024:.1f} Ko"
    return f"{n/(1024*1024):.2f} Mo"


def url_enc(name):
    return urllib.parse.quote(name)


def page_filename(page):
    return 'index.html' if page == 1 else f'page-{page}.html'


def build_pagination(current, total, base_dir):
    if total <= 1:
        return ''
    parts = ['<nav class="pagination" aria-label="Pagination">']
    # Prev
    if current > 1:
        prev_url = page_filename(current - 1)
        parts.append(f'<a href="{prev_url}">&laquo; Précédent</a>')
    else:
        parts.append('<span class="disabled">&laquo; Précédent</span>')
    # Numbers
    for p in range(1, total + 1):
        if p == current:
            parts.append(f'<span class="current">{p}</span>')
        else:
            parts.append(f'<a href="{page_filename(p)}">{p}</a>')
    # Next
    if current < total:
        next_url = page_filename(current + 1)
        parts.append(f'<a href="{next_url}">Suivant &raquo;</a>')
    else:
        parts.append('<span class="disabled">Suivant &raquo;</span>')
    parts.append('</nav>')
    return '\n'.join(parts)


HEAD_TPL = '''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="bb-depth" content="2">

<script>
(function(){{
  try {{
    var t = localStorage.getItem('bb_theme');
    if (t) document.documentElement.setAttribute('data-theme', t);
  }} catch(e){{}}
}})();
</script>

<link rel="canonical" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/">
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.png" type="image/png">
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.ico" type="image/x-icon">
<link rel="stylesheet" type="text/css" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/style.css">
<script src="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/script.js"></script>
<script src="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/menu.js" defer></script>
<link rel="stylesheet" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/basedusite.css">

<link rel="stylesheet" href="../../assets/styles.css">
<script src="../../assets/app.js" defer></script>
</head>
<body>

<nav class="social-menu">
  <ul>
    <li><a href="https://fr.pinterest.com/pascal509/mes-tableaux-tous-genre/" target="_blank" rel="noopener">Pinterest</a></li>
    <li><a href="https://www.flickr.com/photos/delfossepascal" target="_blank" rel="noopener">Flickr</a></li>
    <li><a href="https://www.tumblr.com/lestoilesdepascal" target="_blank" rel="noopener">Tumblr</a></li>
    <li><a href="https://x.com/PascalDelfossee" target="_blank" rel="noopener">X</a></li>
    <li><a href="https://www.youtube.com/c/DelfossePascal" target="_blank" rel="noopener">YouTube</a></li>
  </ul>
</nav>

<header class="bb-header">
  <div class="toolbar" role="toolbar" aria-label="Barre d'outils">
    <button id="btn-music" type="button">Musique</button>
    <button id="btn-font"  type="button">Police</button>
    <button id="btn-home"  type="button">Accueil</button>
    <button id="btn-theme" type="button">Mode</button>
  </div>
</header>

<main class="container">
  <section class="hero" style="background:{gradient};">
    <h1>🎨 Galerie {gallery_id} — page {page}/{total}</h1>
    <p>{description}</p>
  </section>

  <section class="intro">
    <h2>À propos de cette tranche</h2>
    <p>Cette page affiche {count} images de fond (numéros {first_num}). Cliquez sur une vignette pour l'agrandir en lightbox plein écran. Utilisez les flèches du clavier pour naviguer entre les images, et la touche <kbd>Échap</kbd> pour fermer.</p>
  </section>

  {pagination_top}

  <section class="media-grid">
'''

ITEM_TPL = '''    <div class="media-item">
      <img class="thumb" src="{thumb_src}" alt="{name}" loading="lazy"
           data-lb-full="{full_src}" data-lb-name="{name}" data-lb-info="{info}">
      <div class="caption"><span class="name">{name}</span>{info}</div>
    </div>
'''

FOOT_TPL = '''  </section>

  {pagination_bot}

</main>

<footer class="page-footer">Bulle Bleue · Galerie {gallery_id} · <a href="../../index.html" style="color:inherit;">Accueil</a></footer>

</body>
</html>
'''


def build_page(gallery_id, sub, files, page, total, out_path):
    start = (page - 1) * PER_PAGE
    end = min(start + PER_PAGE, len(files))
    chunk = files[start:end]

    idx_in_list = GALLERIES.index((gallery_id, sub))
    gradient = HERO_GRADIENTS[idx_in_list % len(HERO_GRADIENTS)]
    description = DESCRIPTIONS[idx_in_list]

    if chunk:
        m = re.search(r'\((\d+)\)', chunk[0])
        n0 = m.group(1) if m else '?'
        m = re.search(r'\((\d+)\)', chunk[-1])
        n1 = m.group(1) if m else '?'
        first_num = f"de Fond ({n0}) à Fond ({n1})"
    else:
        first_num = ""

    pag_top = build_pagination(page, total, out_path)
    pag_bot = pag_top

    head = HEAD_TPL.format(
        title=f"Galerie {gallery_id} — page {page} — Bulle Bleue",
        gallery_id=gallery_id,
        page=page,
        total=total,
        gradient=gradient,
        description=description,
        count=len(chunk),
        first_num=first_num,
        pagination_top=pag_top,
    )

    items = []
    img_dir = os.path.join(IMAGE_ROOT, gallery_id, 'images', sub)
    thumb_dir = os.path.join(IMAGE_ROOT, gallery_id, 'thumbnails', sub)
    for fname in chunk:
        full_path = os.path.join(img_dir, fname)
        try:
            size = os.path.getsize(full_path)
            sz = human_size(size)
        except OSError:
            sz = "—"
        thumb_name = os.path.splitext(fname)[0] + '.jpg'
        thumb_full = os.path.join(thumb_dir, thumb_name)
        if os.path.exists(thumb_full):
            thumb_src = f"thumbnails/{url_enc(sub)}/{url_enc(thumb_name)}"
        else:
            thumb_src = f"images/{url_enc(sub)}/{url_enc(fname)}"
        full_src = f"images/{url_enc(sub)}/{url_enc(fname)}"
        items.append(ITEM_TPL.format(
            thumb_src=thumb_src,
            full_src=full_src,
            name=fname,
            info=sz,
        ))

    foot = FOOT_TPL.format(
        pagination_bot=pag_bot,
        gallery_id=gallery_id,
    )

    html = head + ''.join(items) + foot
    with open(out_path, 'w', encoding='utf-8') as fh:
        fh.write(html)


def main():
    for gallery_id, sub in GALLERIES:
        img_dir = os.path.join(IMAGE_ROOT, gallery_id, 'images', sub)
        if not os.path.isdir(img_dir):
            print(f"SKIP {gallery_id}: dir manquant")
            continue
        files = [f for f in os.listdir(img_dir)
                 if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp'))]
        files.sort(key=natural_key)
        if not files:
            print(f"SKIP {gallery_id}: vide")
            continue
        total = (len(files) + PER_PAGE - 1) // PER_PAGE
        gal_dir = os.path.join(IMAGE_ROOT, gallery_id)
        for page in range(1, total + 1):
            out = os.path.join(gal_dir, page_filename(page))
            build_page(gallery_id, sub, files, page, total, out)
            print(f"OK {gallery_id}/{page_filename(page)} ({len(files)} files, {total} pages)")


if __name__ == '__main__':
    main()
