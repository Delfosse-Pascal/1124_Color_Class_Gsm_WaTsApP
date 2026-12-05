/* =====================================================================
   Bulle Bleue — Application locale (offline-first)
   - Délégation document (survit aux réécritures innerHTML par menu.js)
   - Thème clair/sombre persistant
   - Cycle 5 polices persistant
   - Lecteur musique popup persistant
   - Lightbox (clic, flèches, Échap, clic extérieur)
   - Calcul chemin relatif via <meta name="bb-depth">
   ===================================================================== */
(function () {
  'use strict';

  /* -------- Restauration thème (avant rendu si possible) -------- */
  try {
    var t0 = localStorage.getItem('bb_theme');
    if (t0) document.documentElement.setAttribute('data-theme', t0);
  } catch (e) {}

  /* -------- Polices : cycle de 5 -------- */
  var FONTS = [
    "'Dancing Script', 'Brush Script MT', cursive",
    "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
    "Georgia, 'Times New Roman', serif",
    "'Courier New', 'Lucida Console', monospace",
    "'Comic Sans MS', 'Comic Neue', cursive"
  ];
  var FONT_LABELS = [
    'Calligraphique',
    'Sans-serif',
    'Serif',
    'Monospace',
    'Comic'
  ];

  function applyFont(idx) {
    if (idx == null || isNaN(idx)) idx = 0;
    idx = ((idx % FONTS.length) + FONTS.length) % FONTS.length;
    document.documentElement.style.setProperty('--font-app', FONTS[idx]);
    try { localStorage.setItem('bb_font', String(idx)); } catch (e) {}
    var btn = document.getElementById('btn-font');
    if (btn) btn.setAttribute('title', 'Police: ' + FONT_LABELS[idx]);
  }
  function cycleFont() {
    var cur = 0;
    try { cur = parseInt(localStorage.getItem('bb_font') || '0', 10); } catch (e) {}
    applyFont(cur + 1);
  }

  /* -------- Thème -------- */
  function applyTheme(name) {
    if (name === 'light') document.documentElement.setAttribute('data-theme', 'light');
    else document.documentElement.removeAttribute('data-theme');
    try { localStorage.setItem('bb_theme', name); } catch (e) {}
  }
  function toggleTheme() {
    var cur = document.documentElement.getAttribute('data-theme') === 'light' ? 'light' : 'dark';
    applyTheme(cur === 'light' ? 'dark' : 'light');
  }

  /* -------- Chemin relatif -------- */
  function depthFromMeta() {
    var m = document.querySelector('meta[name="bb-depth"]');
    var d = m ? parseInt(m.getAttribute('content') || '0', 10) : 0;
    if (isNaN(d) || d < 0) d = 0;
    return d;
  }
  function computeHome() {
    var d = depthFromMeta();
    return (d === 0 ? '' : '../'.repeat(d)) + 'index.html';
  }
  function computeMusicPlayer() {
    var d = depthFromMeta();
    return (d === 0 ? '' : '../'.repeat(d)) + 'musique/player.html';
  }

  /* -------- Lecteur musique popup -------- */
  function openMusicWindow() {
    var url = computeMusicPlayer();
    var features = 'width=460,height=640,menubar=no,toolbar=no,location=no,status=no,resizable=yes,scrollbars=yes';
    var w = window.open(url, 'bb_music_player', features);
    if (w) { try { w.focus(); } catch (e) {} }
  }

  /* -------- Délégation des clics sur la toolbar -------- */
  document.addEventListener('click', function (e) {
    if (!e.target || !e.target.closest) return;
    var btn = e.target.closest('#btn-music, #btn-font, #btn-home, #btn-theme');
    if (!btn) return;
    e.preventDefault();
    switch (btn.id) {
      case 'btn-music': openMusicWindow(); break;
      case 'btn-font':  cycleFont(); break;
      case 'btn-home':  window.location.href = computeHome(); break;
      case 'btn-theme': toggleTheme(); break;
    }
  });

  /* -------- Lightbox -------- */
  var lb = null, lbImg = null, lbInfo = null, lbItems = [], lbIdx = 0;
  function buildLightbox() {
    if (lb) return;
    lb = document.createElement('div');
    lb.className = 'lightbox';
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-hidden', 'true');
    lb.innerHTML =
      '<button class="lb-close" type="button" aria-label="Fermer">&times;</button>' +
      '<button class="lb-prev"  type="button" aria-label="Précédent">&#9664;</button>' +
      '<button class="lb-next"  type="button" aria-label="Suivant">&#9654;</button>' +
      '<img alt="" />' +
      '<div class="lb-info"></div>';
    document.body.appendChild(lb);
    lbImg  = lb.querySelector('img');
    lbInfo = lb.querySelector('.lb-info');

    lb.addEventListener('click', function (ev) {
      if (ev.target === lb) closeLightbox();
    });
    lb.querySelector('.lb-close').addEventListener('click', closeLightbox);
    lb.querySelector('.lb-prev').addEventListener('click', function (ev) { ev.stopPropagation(); navLightbox(-1); });
    lb.querySelector('.lb-next').addEventListener('click', function (ev) { ev.stopPropagation(); navLightbox(1); });
  }
  function refreshLightboxList() {
    lbItems = Array.prototype.slice.call(document.querySelectorAll('[data-lb-full]'));
  }
  function showLightbox(i) {
    if (!lbItems.length) return;
    lbIdx = (i + lbItems.length) % lbItems.length;
    var el = lbItems[lbIdx];
    var src = el.getAttribute('data-lb-full');
    var name = el.getAttribute('data-lb-name') || '';
    var info = el.getAttribute('data-lb-info') || '';
    lbImg.src = src;
    lbImg.alt = name;
    lbInfo.textContent = (name ? name : '') + (info ? ' — ' + info : '');
    lb.classList.add('open');
    lb.setAttribute('aria-hidden', 'false');
  }
  function closeLightbox() {
    if (!lb) return;
    lb.classList.remove('open');
    lb.setAttribute('aria-hidden', 'true');
    if (lbImg) lbImg.src = '';
  }
  function navLightbox(delta) {
    showLightbox(lbIdx + delta);
  }

  document.addEventListener('click', function (e) {
    var el = e.target && e.target.closest && e.target.closest('[data-lb-full]');
    if (!el) return;
    e.preventDefault();
    buildLightbox();
    refreshLightboxList();
    var idx = lbItems.indexOf(el);
    showLightbox(idx >= 0 ? idx : 0);
  });

  document.addEventListener('keydown', function (e) {
    if (!lb || !lb.classList.contains('open')) return;
    if (e.key === 'Escape') closeLightbox();
    else if (e.key === 'ArrowRight') navLightbox(1);
    else if (e.key === 'ArrowLeft')  navLightbox(-1);
  });

  /* -------- Init au DOM ready -------- */
  function init() {
    // Restaurer police
    var f = 0;
    try { f = parseInt(localStorage.getItem('bb_font') || '0', 10); } catch (e) {}
    applyFont(f);

    // Restaurer thème (au cas où le script de tête n'aurait pas tourné)
    var t = null;
    try { t = localStorage.getItem('bb_theme'); } catch (e) {}
    if (t) applyTheme(t);
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  // Exposé pour debug
  window.BB = {
    cycleFont: cycleFont,
    toggleTheme: toggleTheme,
    openMusicWindow: openMusicWindow,
    computeHome: computeHome
  };
})();
