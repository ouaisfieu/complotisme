# -*- coding: utf-8 -*-
"""Shell commun du site statique.

La coquille produit un <head> complet pour le référencement (SEO) et le web
sémantique : métadonnées standard, URL canonique, hreflang, Open Graph,
Twitter Cards, favicon/manifeste et données structurées JSON-LD (schema.org).
"""
import html
import json

# ---------------------------------------------------------------------------
# Identité du site (une seule source de vérité).
# ---------------------------------------------------------------------------
BASE = "https://ouaisfieu.github.io/complotisme/"
SITE = "Observatoire du complotisme"
LOCALE = "fr_FR"
OG_IMAGE = BASE + "assets/og.png"
SITE_DESC = ("De Catilina à l'IA générative : un dossier documenté sur le "
             "complotisme — définitions, histoire, psychologie, complots réels, "
             "diffusion numérique, dérives scientifiques et stratégies de "
             "résilience.")

NAV = [
    ("index.html", "Accueil"),
    ("definitions.html", "Définitions"),
    ("histoire.html", "Histoire"),
    ("psychologie.html", "Psychologie"),
    ("complots-reels.html", "Complots"),
    ("diffusion.html", "Diffusion"),
    ("prevalence.html", "Prévalence"),
    ("scientifiques.html", "Scientifiques"),
    ("ufologie.html", "Ufologie"),
    ("resilience.html", "Résilience"),
    ("glossaire.html", "Glossaire"),
    ("sources.html", "Sources"),
]

# Mots-clés par page — descripteurs sémantiques repris du contenu réel.
KEYWORDS = {
    "index.html": "complotisme, théorie du complot, désinformation, épistémologie, esprit critique, complot réel, panique persécutrice, fake news, QAnon",
    "definitions.html": "définition théorie du complot, Popper, Hofstadter, Taguieff, Barkun, Reichstadt, Cassam, typologie du complotisme, épistémologie",
    "histoire.html": "histoire du complotisme, Catilina, peste noire, Templiers, Barruel, Protocoles des Sages de Sion, McCarthy, JFK, COINTELPRO, QAnon, Doppelganger, deepfake",
    "psychologie.html": "psychologie du complotisme, mentalité conspirationniste, Goertzel, Boltanski, Fonagy, narcissisme collectif, Pennycook, biais cognitifs",
    "complots-reels.html": "complots réels, Gladio, COINTELPRO, MK-Ultra, Tuskegee, Dieselgate, agnotologie, Proctor, Oreskes, Conway, production du doute",
    "diffusion.html": "viralité de la désinformation, étude MIT, fake news, amplification algorithmique, infodémie, marché cognitif, réseaux sociaux, COVID-19",
    "prevalence.html": "prévalence du complotisme, Ifop, Fondation Jean-Jaurès, sondage, érosion démocratique, statistiques, adhésion",
    "scientifiques.html": "pseudoscience, Wakefield, Duesberg, Montagnier, Raoult, Henrion-Caude, intrusion épistémique, syndrome du Nobel, ultracrépidarianisme",
    "ufologie.html": "ufologie, OVNI, GEIPAN, zététique, Jean-Pierre Petit, Ummo, Avi Loeb, Oumuamua, John Mack, von Däniken, vague belge, pseudoscience",
    "resilience.html": "prebunking, debunking, inoculation psychologique, Bad News, effet d'influence continue, commission Bronner, éducation aux médias",
    "glossaire.html": "glossaire du complotisme, agnotologie, conglobation, confiance épistémique, savoir stigmatisé, marché cognitif, prebunking, ultracrépidarianisme",
    "sources.html": "sources, bibliographie, méthode, références académiques, enquêtes d'opinion, réserves méthodologiques",
}

LOGO = ('<svg width="30" height="30" viewBox="0 0 30 30" fill="none" aria-hidden="true">'
        '<circle cx="15" cy="15" r="13.2" stroke="#e8c547" stroke-width="1.3"/>'
        '<circle cx="15" cy="15" r="5.4" stroke="#e8c547" stroke-width="1.3" opacity=".55"/>'
        '<path d="M15 1.8v26.4M1.8 15h26.4" stroke="#e8c547" stroke-width=".8" opacity=".38"/>'
        '<circle cx="15" cy="15" r="1.7" fill="#e8c547"/></svg>')


def _canonical(slug):
    """URL canonique absolue : la racine pour l'accueil, sinon BASE + slug."""
    return BASE if slug == "index.html" else BASE + slug


def _jsonld(slug, title, description):
    """Graphe schema.org : Organization + WebSite, puis la page elle-même."""
    canonical = _canonical(slug)
    short = title.split(" — ")[0].strip()

    org = {
        "@type": "Organization",
        "@id": BASE + "#organization",
        "name": SITE,
        "url": BASE,
        "logo": {"@type": "ImageObject", "url": OG_IMAGE},
    }
    website = {
        "@type": "WebSite",
        "@id": BASE + "#website",
        "name": SITE,
        "url": BASE,
        "inLanguage": "fr-FR",
        "description": SITE_DESC,
        "publisher": {"@id": BASE + "#organization"},
        "license": "https://creativecommons.org/licenses/by-nc/4.0/",
    }
    graph = [org, website]

    if slug == "index.html":
        graph.append({
            "@type": "CollectionPage",
            "@id": canonical + "#webpage",
            "url": canonical,
            "name": title,
            "description": description,
            "inLanguage": "fr-FR",
            "isPartOf": {"@id": BASE + "#website"},
            "about": {"@type": "Thing", "name": "Théorie du complot"},
            "publisher": {"@id": BASE + "#organization"},
            "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMAGE},
        })
    else:
        graph.append({
            "@type": "Article",
            "@id": canonical + "#article",
            "headline": short,
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "fr-FR",
            "isPartOf": {"@id": BASE + "#website"},
            "mainEntityOfPage": canonical,
            "image": OG_IMAGE,
            "author": {"@id": BASE + "#organization"},
            "publisher": {"@id": BASE + "#organization"},
            "isAccessibleForFree": True,
            "license": "https://creativecommons.org/licenses/by-nc/4.0/",
        })
        graph.append({
            "@type": "BreadcrumbList",
            "@id": canonical + "#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Accueil", "item": BASE},
                {"@type": "ListItem", "position": 2, "name": short, "item": canonical},
            ],
        })

    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, indent=1)


def page(slug, title, description, body, extra_head=""):
    esc = lambda s: html.escape(s, quote=True)
    canonical = _canonical(slug)
    keywords = KEYWORDS.get(slug, "")
    og_type = "website" if slug == "index.html" else "article"
    jsonld = _jsonld(slug, title, description)

    nav_links = []
    for h, lbl in NAV:
        current = ' aria-current="page"' if h == slug else ''
        nav_links.append(f'<a href="{h}"{current}>{lbl}</a>')
    nav = "\n      ".join(nav_links)
    foot_a = "\n        ".join(
        f'<a href="{h}">{lbl}</a>' for h, lbl in NAV[1:7]
    )
    foot_b = "\n        ".join(
        f'<a href="{h}">{lbl}</a>' for h, lbl in NAV[7:]
    )

    t, d = esc(title), esc(description)
    head_seo = f"""<title>{t}</title>
<meta name="description" content="{d}">
<meta name="keywords" content="{esc(keywords)}">
<meta name="author" content="{SITE}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="theme-color" content="#15111f">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="fr" href="{canonical}">
<link rel="alternate" hreflang="x-default" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="{LOCALE}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="600">
<meta property="og:image:height" content="315">
<meta property="og:image:type" content="image/png">
<meta property="og:image:alt" content="{SITE} — dossier de synthèse">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="twitter:image:alt" content="{SITE} — dossier de synthèse">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/favicon.svg">
<link rel="manifest" href="site.webmanifest">"""

    return f"""<!DOCTYPE html>
<html lang="fr" prefix="og: https://ogp.me/ns#">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_seo}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="css/style.css">
<script type="application/ld+json">
{jsonld}
</script>
{extra_head}</head>
<body>
<a class="skip" href="#main">Aller au contenu</a>

<header class="site-header">
  <div class="hdr">
    <a class="brand" href="index.html">
      {LOGO}
      <span><b>Observatoire du complotisme</b><span>Dossier de synthèse</span></span>
    </a>
    <nav class="nav" aria-label="Sections du dossier">
      {nav}
    </nav>
  </div>
</header>

<main id="main">
{body}
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="foot">
      <div>
        <h4>À propos</h4>
        <p>Ce dossier synthétise un corpus de recherche sur le complotisme : définitions et épistémologie, généalogie historique, ressorts psychologiques, complots réellement documentés, économie de la diffusion numérique, dérives scientifiques et stratégies de résilience.</p>
        <p>Il ne défend aucune position partisane. Sa seule thèse est méthodologique : distinguer le complot avéré, la théorie du complot non réfutable et la panique persécutrice — et refuser que l'étiquette « complotiste » serve d'arme de disqualification contre la critique légitime des pouvoirs.</p>
      </div>
      <div>
        <h4>Le dossier</h4>
        {foot_a}
      </div>
      <div>
        <h4>Références</h4>
        {foot_b}
      </div>
    </div>
    <div class="colophon">
      Observatoire du complotisme — <span class="js-year"></span> · Site statique, sans traceur ni cookie.<br>
      Composé en Bodoni Moda, Spectral et JetBrains Mono. Contenu proposé sous licence CC BY-NC 4.0.
    </div>
  </div>
</footer>

<script src="js/site.js"></script>
</body>
</html>
"""
