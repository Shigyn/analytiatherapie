/* Cabinet Analytia Therapie — apercu LocWeb : menu, defilement fluide, revelations, lierre, formulaire. */
(function () {
  document.documentElement.classList.add('js');
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Titres : chaque ligne monte de son masque */
  $$('.titre-section h2, .carole h2, .cabinet-carte h2, .contact h2').forEach(function (h) {
    h.innerHTML = h.innerHTML.split(/<br\s*\/?>/i).map(function (l) { return '<span class="ligne"><span>' + l + '</span></span>'; }).join('');
  });

  /* Rubans de motifs : on double le contenu pour une boucle sans couture */
  $$('.piste').forEach(function (ul) {
    $$('li', ul).forEach(function (li) { var c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); ul.appendChild(c); });
  });

  /* Menu */
  var tete = $('[data-tete]'), burger = $('[data-burger]'), menu = $('[data-menu]');
  addEventListener('scroll', function () { tete.classList.toggle('colle', scrollY > 10); }, { passive: true });
  burger.addEventListener('click', function () {
    var o = menu.classList.toggle('ouvert'); burger.setAttribute('aria-expanded', o);
  });
  $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { menu.classList.remove('ouvert'); burger.setAttribute('aria-expanded', 'false'); }); });

  /* Revelations */
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('vu'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    $$('.revele').forEach(function (el, i) { el.style.transitionDelay = (i % 3) * 80 + 'ms'; io.observe(el); });
  } else $$('.revele').forEach(function (el) { el.classList.add('vu'); });

  /* Defilement fluide */
  var lenis = null;
  if (!calme && window.Lenis) {
    lenis = new Lenis({ duration: 1.15, easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); } });
    window.lenis = lenis;
    $$('a[href^="#"]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        var id = a.getAttribute('href'); var cible = id.length > 1 && $(id);
        if (!cible) return;
        e.preventDefault(); lenis.scrollTo(cible, { offset: -80 });
      });
    });
  }

  /* Parallaxe, lierre et fil d'or, recalcules a chaque image */
  var heroPhoto = $('.hero-photo'), cabinet = $('.cabinet'), cabPhoto = $('.cabinet-photo');
  var lianes = $$('.liane').map(function (svg) {
    return { svg: svg, tige: $('.tige', svg), feuilles: $$('.feuille', svg).map(function (f) { return { el: f, p: +f.getAttribute('data-p') }; }) };
  });
  var seances = $('.seances'), fil = $('.fil span');
  function borne(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
  function maj() {
    var vh = innerHeight, y = scrollY;
    if (!calme) {
      if (y < vh * 1.2) heroPhoto.style.translate = '0 ' + (y * 0.22).toFixed(1) + 'px';
      var rc = cabinet.getBoundingClientRect();
      if (rc.top < vh && rc.bottom > 0) {
        var t = (rc.top + rc.height / 2 - vh / 2) / vh;
        cabPhoto.style.transform = 'translateY(' + (t * -60).toFixed(1) + 'px) scale(1.15)';
      }
    }
    lianes.forEach(function (l) {
      var r = l.svg.getBoundingClientRect();
      var p = calme ? 1 : borne((vh * 0.92 - r.top) / (r.height + vh * 0.25));
      l.tige.style.setProperty('--off', (1 - p).toFixed(3));
      l.feuilles.forEach(function (f) { f.el.classList.toggle('on', p > f.p); });
    });
    if (fil) {
      var rs = seances.getBoundingClientRect();
      fil.style.setProperty('--p', calme ? 1 : borne((vh * 0.75 - rs.top) / (rs.height * 0.6)).toFixed(3));
    }
  }
  function boucle(t) { if (lenis) lenis.raf(t); maj(); requestAnimationFrame(boucle); }
  requestAnimationFrame(boucle);

  /* Formulaire (apercu) */
  $('[data-formulaire]').addEventListener('submit', function (e) {
    e.preventDefault();
    var r = $('[data-retour]');
    r.hidden = false;
    r.textContent = 'Ceci est un aperçu : le message n’est pas envoyé. Sur votre vrai site, il arrivera directement dans votre boîte mail.';
  });
})();
