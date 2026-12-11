# Pages de referencement local (une par accompagnement), generees depuis ce fichier.
#   python -I _pages.py
# A la mise en ligne : retirer noindex, mettre l'URL finale dans BASE, ajouter
# canonical + sitemap (memes regles que la page d'accueil).
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://shigyn.github.io/analytiatherapie/'
TEL, TEL_AFF = '+33783133156', '07 83 13 31 56'

PAGES = [
  {
    'slug': 'psychanalyste-nimes',
    'court': 'Psychanalyse',
    'titre': 'Psychanalyste à Nîmes : psychanalyse et psychothérapie analytique | Analytia Thérapie',
    'desc': 'Carole Schuman, psychanalyste à Nîmes, 6 rue Régale. Psychanalyse et psychothérapie analytique pour adultes, sur rendez-vous. 07 83 13 31 56.',
    'h1': 'Psychanalyste à Nîmes',
    'chapo': 'Psychanalyse et psychothérapie analytique au cabinet de la rue Régale, au cœur de l’Écusson.',
    'corps': [
      ('h2', 'Comprendre ce qui se répète'),
      ('p', 'On vient souvent voir un psychanalyste parce que quelque chose revient sans cesse : les mêmes disputes, les mêmes choix qui font mal, une angoisse qui s’installe sans raison apparente. La psychanalyse part d’une idée simple : ce qui nous fait souffrir a un sens, et en le parlant, on peut le transformer.'),
      ('p', 'En séance, vous dites ce qui vous vient, sans tri ni jugement : rêves, souvenirs, pensées du moment. Mon travail est de vous écouter et de vous aider à entendre ce que vous dites.'),
      ('h2', 'Psychanalyse ou psychothérapie analytique ?'),
      ('p', 'La psychanalyse est un travail au long cours, qui explore l’ensemble de votre histoire. La psychothérapie analytique s’appuie sur les mêmes outils, en face à face, et se concentre davantage sur une difficulté présente : anxiété, deuil, séparation, perte de confiance, épuisement. Nous choisissons ensemble lors du premier entretien.'),
      ('h2', 'Pour quoi consulter'),
      ('ul', ['Anxiété, crises d’angoisse', 'Tristesse, perte d’élan', 'Deuil, séparation', 'Burn-out, épuisement', 'Manque de confiance en soi', 'Schémas qui se répètent']),
    ],
  },
  {
    'slug': 'therapie-de-couple-nimes',
    'court': 'Thérapie de couple',
    'titre': 'Thérapie de couple à Nîmes : retrouver le dialogue | Analytia Thérapie',
    'desc': 'Thérapie de couple à Nîmes avec Carole Schuman, 6 rue Régale. Crise, infidélité, disputes, distance : un espace neutre pour se reparler. Sur rendez-vous.',
    'h1': 'Thérapie de couple à Nîmes',
    'chapo': 'Un espace neutre où chacun peut enfin être entendu, au cabinet de la rue Régale.',
    'corps': [
      ('h2', 'Quand on ne se parle plus'),
      ('p', 'Les disputes qui reviennent toujours sur les mêmes sujets, la distance qui s’installe, la confiance abîmée après une infidélité, un projet d’enfant ou de séparation qui divise : la thérapie de couple sert à remettre de la parole là où elle manque.'),
      ('p', 'Je ne prends parti pour personne. Mon rôle est que chacun puisse dire ce qu’il vit, et entendre ce que vit l’autre, sans que la séance tourne au tribunal.'),
      ('h2', 'Comment se passe une séance'),
      ('p', 'Vous venez à deux, au cabinet. La première séance sert à comprendre ce qui vous amène et ce que chacun attend. Ensuite, nous convenons ensemble du rythme des rendez-vous.'),
      ('p', 'Il arrive qu’un seul des deux fasse le premier pas : ce n’est pas un problème, on peut déjà beaucoup travailler ainsi.'),
      ('h2', 'Les motifs les plus fréquents'),
      ('ul', ['Conflits et disputes répétées', 'Infidélité', 'Distance, routine, manque de désir', 'Désaccord sur un projet de vie', 'Séparation à traverser au mieux']),
    ],
  },
  {
    'slug': 'sexotherapie-nimes',
    'court': 'Sexothérapie',
    'titre': 'Sexothérapeute à Nîmes : sexothérapie individuelle et de couple | Analytia Thérapie',
    'desc': 'Sexothérapie à Nîmes avec Carole Schuman, sexothérapeute, 6 rue Régale. Baisse du désir, douleurs, blocages : en individuel ou en couple, en toute discrétion.',
    'h1': 'Sexothérapeute à Nîmes',
    'chapo': 'En individuel ou en couple, sans jugement et dans la discrétion la plus totale.',
    'corps': [
      ('h2', 'En parler, c’est déjà avancer'),
      ('p', 'Les difficultés sexuelles sont fréquentes, et pourtant on en parle rarement. Baisse du désir, douleurs, troubles de l’érection ou de l’orgasme, blocages, questions sur sa sexualité : ce sont des motifs de consultation comme les autres.'),
      ('p', 'Vous n’osez pas aborder le sujet ? C’est très courant. On avance à votre rythme, avec vos mots, et rien n’est jamais imposé.'),
      ('h2', 'Seul ou à deux'),
      ('p', 'La sexothérapie peut se faire en individuel ou en couple. Le premier entretien permet de comprendre ce qui se passe et de choisir ensemble la meilleure façon de travailler.'),
      ('h2', 'On consulte souvent pour'),
      ('ul', ['Baisse ou absence de désir', 'Douleurs pendant les rapports', 'Troubles de l’érection, éjaculation précoce', 'Difficultés à atteindre l’orgasme', 'Blocages, appréhensions', 'Questionnements sur sa sexualité']),
    ],
  },
  {
    'slug': 'art-therapie-nimes',
    'court': 'Art-thérapie',
    'titre': 'Art-thérapie à Nîmes : s’exprimer par la création | Analytia Thérapie',
    'desc': 'Art-thérapie à Nîmes avec Carole Schuman, art-thérapeute, 6 rue Régale. Dessin, peinture, collage : passer par la création quand les mots ne viennent pas.',
    'h1': 'Art-thérapie à Nîmes',
    'chapo': 'Quand les mots ne viennent pas, ou pas encore, la création peut prendre le relais.',
    'corps': [
      ('h2', 'Passer par la création'),
      ('p', 'Dessin, peinture, collage : en art-thérapie, on passe par la création pour exprimer ce qui pèse. Ce qui naît sur la feuille devient ensuite un point d’appui pour en parler.'),
      ('p', 'Pas besoin de savoir dessiner : il ne s’agit pas de faire beau, mais de laisser sortir ce qui ne se dit pas facilement.'),
      ('h2', 'Pour qui'),
      ('p', 'L’art-thérapie convient à ceux qui ont du mal à mettre des mots sur ce qu’ils ressentent, à ceux qui ont déjà beaucoup parlé sans que les choses bougent, ou simplement à ceux qui ont envie d’une autre porte d’entrée.'),
      ('h2', 'Comment se passe une séance'),
      ('p', 'Après un premier entretien pour comprendre ce qui vous amène, chaque séance alterne un temps de création et un temps d’échange autour de ce qui a été fait. Le rythme se décide ensemble.'),
    ],
  },
]

esc = lambda t: str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')
SCEAU = '<svg class="sceau" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="22" fill="none" stroke="currentColor" stroke-width="1" stroke-dasharray="2 3.2"/><text x="24" y="31" text-anchor="middle" font-family="Cormorant Garamond, Georgia, serif" font-size="21" fill="currentColor">Ψ</text></svg>'
LIENS_PIED = ' · '.join(f'<a href="{{r}}{p["slug"]}/">{p["court"]}</a>' for p in PAGES)

def pied(r):
    return f'''<footer class="pied">
  <div class="pied-marque">
    {SCEAU}
    <p><b>Cabinet Analytia Thérapie</b><br>Carole Schuman · 6 rue Régale, 30000 Nîmes<br><a href="tel:{TEL}">{TEL_AFF}</a></p>
  </div>
  <p class="pied-liens">À Nîmes : {LIENS_PIED.replace('{r}', r)}</p>
  <p class="pied-urgence">En cas d’urgence ou de détresse, appelez le 3114 (prévention du suicide, 24 h/24) ou le 15.</p>
  <p class="pied-bas">© 2026 Cabinet Analytia Thérapie · Mentions légales</p>
</footer>'''

def corps_html(blocs):
    out = []
    for t, v in blocs:
        if t == 'ul': out.append('<ul class="page-liste">' + ''.join(f'<li>{esc(x)}</li>' for x in v) + '</ul>')
        else: out.append(f'<{t}>{esc(v)}</{t}>')
    return '\n      '.join(out)

def page(p):
    url = BASE + p['slug'] + '/'
    autres = ''.join(f'<a class="page-autre" href="../{a["slug"]}/"><span>{esc(a["court"])}</span><b>→</b></a>' for a in PAGES if a is not p)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": p['h1'], "url": url, "description": p['desc'],
         "about": {"@type": "LocalBusiness", "name": "Cabinet Analytia Thérapie", "telephone": TEL,
                   "address": {"@type": "PostalAddress", "streetAddress": "6 rue Régale", "addressLocality": "Nîmes", "postalCode": "30000", "addressCountry": "FR"}}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": p['court'], "item": url}]}]}
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<!-- Apercu : a la mise en ligne, retirer noindex, ajouter canonical et sitemap (voir _pages.py). -->
<meta name="robots" content="noindex, nofollow">
<title>{esc(p['titre'])}</title>
<meta name="description" content="{esc(p['desc'])}">
<meta name="theme-color" content="#1f2c25">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{esc(p['h1'])} · Carole Schuman">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:image" content="{BASE}photos/hero.webp">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='16' fill='%2324302a'/%3E%3Ctext x='16' y='22' font-family='Georgia,serif' font-size='17' text-anchor='middle' fill='%23c9a96e'%3E%CE%A8%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Manrope:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../style.css?v=5">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="page-seo">
<div class="apercu-bandeau">Aperçu de votre futur site, préparé par LocWeb</div>

<header class="tete colle" data-tete>
  <a class="marque" href="../" aria-label="Cabinet Analytia Thérapie, accueil">
    {SCEAU}
    <span class="marque-texte"><b>Analytia Thérapie</b><small>Carole Schuman · Nîmes</small></span>
  </a>
  <nav class="menu" data-menu aria-label="Menu">
    <a href="../#accompagnements">Accompagnements</a>
    <a href="../#carole">Qui suis-je</a>
    <a href="../#seances">Les séances</a>
    <a href="../#cabinet">Le cabinet</a>
    <a href="../#contact" class="menu-rdv">Prendre rendez-vous</a>
  </nav>
  <button class="burger" type="button" data-burger aria-label="Ouvrir le menu" aria-expanded="false"><span></span><span></span></button>
</header>

<main>
  <section class="page-tete">
    <div class="page-tete-in">
      <p class="fil-ariane"><a href="../">Accueil</a> / {esc(p['court'])}</p>
      <p class="sur-titre">Carole Schuman · 6 rue Régale, Nîmes</p>
      <h1>{esc(p['h1'])}</h1>
      <p class="page-chapo">{esc(p['chapo'])}</p>
      <div class="hero-actions">
        <a class="bouton bouton-or" href="tel:{TEL}">Appeler le {TEL_AFF}</a>
        <a class="bouton bouton-clair" href="../#contact">Écrire un message</a>
      </div>
    </div>
  </section>

  <section class="page-corps">
    <article>
      {corps_html(p['corps'])}
      <h2>Le cabinet</h2>
      <p>6 rue Régale, 30000 Nîmes, dans le centre historique. Sur rendez-vous uniquement. Tout ce qui se dit en séance reste dans le cabinet.</p>
      <p><a class="lien" href="tel:{TEL}">Prendre rendez-vous au {TEL_AFF}</a></p>
    </article>
  </section>

  <section class="page-autres-bloc">
    <p class="sur-titre">Les autres accompagnements</p>
    <div class="page-autres">{autres}</div>
  </section>
</main>

{pied('../')}

<a class="appel-flottant" href="tel:{TEL}" aria-label="Appeler le cabinet"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg></a>
<script>
(function () {{
  var b = document.querySelector('[data-burger]'), m = document.querySelector('[data-menu]');
  b.addEventListener('click', function () {{ var o = m.classList.toggle('ouvert'); b.setAttribute('aria-expanded', o); }});
}})();
</script>
</body>
</html>
'''

for p in PAGES:
    d = os.path.join(ICI, p['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8', newline='\n').write(page(p))

# Le lien vers ces pages dans le pied de la page d'accueil (rien d'autre n'y change).
idx = os.path.join(ICI, 'index.html'); h = open(idx, encoding='utf-8').read()
ligne = f'  <p class="pied-liens">À Nîmes : {LIENS_PIED.replace("{r}", "")}</p>\n'
import re
h = re.sub(r'  <p class="pied-liens">.*?</p>\n', '', h)
h = h.replace('  <p class="pied-urgence">', ligne + '  <p class="pied-urgence">', 1)
open(idx, 'w', encoding='utf-8', newline='\n').write(h)
print('ok :', ', '.join(p['slug'] for p in PAGES))
