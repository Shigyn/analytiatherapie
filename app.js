/* Cabinet Analytia Therapie — apercu LocWeb : menu, revelations, formulaire. */
(function () {
  document.documentElement.classList.add('js');
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  var tete = $('[data-tete]'), burger = $('[data-burger]'), menu = $('[data-menu]');
  addEventListener('scroll', function () { tete.classList.toggle('colle', scrollY > 10); }, { passive: true });
  burger.addEventListener('click', function () {
    var o = menu.classList.toggle('ouvert'); burger.setAttribute('aria-expanded', o);
  });
  $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { menu.classList.remove('ouvert'); burger.setAttribute('aria-expanded', 'false'); }); });

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('vu'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    $$('.revele').forEach(function (el, i) { el.style.transitionDelay = (i % 3) * 80 + 'ms'; io.observe(el); });
  } else $$('.revele').forEach(function (el) { el.classList.add('vu'); });

  $('[data-formulaire]').addEventListener('submit', function (e) {
    e.preventDefault();
    var r = $('[data-retour]');
    r.hidden = false;
    r.textContent = 'Ceci est un aperçu : le message n’est pas envoyé. Sur votre vrai site, il arrivera directement dans votre boîte mail.';
  });
})();
