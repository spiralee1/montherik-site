#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère les pages des trois branches Montherik Software :
  - Branche Terminal point de vente (PharmaCaisse POS Standard)
  - Branche Propriétaire (licence par pharmacie — 20,99 $/pharmacie + 9,00 $/nouvelle pharmacie
    ou 15,99 $ + 7,00 $ avec l'offre partenaires)
  - Branche Entreprise (PharmaCaisse Enterprise)

Chaque branche : 1 page-hub + 1 page par fonctionnalité importante.
Contenu 100 % français, autorité positive, sans invention : seuls les faits
documentés (caisse, stock FEFO, DGI, rapports PDF WhatsApp, 24 exercices,
+8 000 médicaments, 17 devises, multi-sites, tiers-payant, RBAC, SYSCOHADA)
sont utilisés, ainsi que les tarifs officiels spécifiés par l'utilisateur.
"""
import pathlib
import json

SITE = pathlib.Path('.')
CSS = 'assets/css/site.css?v=03bf397a'

# ── structure commune ─────────────────────────────────────────────────────────

TETE = '''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://montherik.com/pharmacaisse/{slug}.html">
<meta name="theme-color" content="#FFFFFF">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Montherik Software">
<meta property="og:locale" content="fr_CD">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://montherik.com/assets/medias/maquette-stockia.jpg">
<meta property="og:url" content="https://montherik.com/pharmacaisse/{slug}.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/montherik-logo-512.png">
<link rel="preload" href="assets/typo/InstrumentSerif-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/typo/InstrumentSans-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{css}">
<script type="application/ld+json">
{jsonld}
</script>
</head>
<body>

<header class="barre">
  <a class="marque" href="../" aria-label="Montherik Software — accueil">
    <svg class="marque__sceau" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="43" fill="none" stroke="#3FA0D8" stroke-width="5.5" stroke-linecap="round" stroke-dasharray="252 28" transform="rotate(128 50 50)"/><text x="50" y="53" text-anchor="middle" dominant-baseline="central" fill="#0A3E58" font-family="Instrument Serif, Georgia, serif" font-size="46" font-style="italic">M</text><circle cx="50" cy="7" r="4.6" fill="#3FA0D8"/></svg>
    <span><span class="marque__mot">Montherik<i>.</i></span><span class="marque__sous">Software · Kinshasa</span></span>
  </a>
  <nav class="barre__nav" aria-label="Navigation principale">
        <a class="barre__lien" href="../#pourquoi">Pourquoi nous</a>
        <a class="barre__lien" href="../#comparatif">Comparatif</a>
        <a class="barre__lien" href="../#ecosysteme">Solutions</a>
        <a class="barre__lien" href="../#tarifs">Tarifs</a>
        <a class="barre__lien" href="../#faq">Questions</a>
        <a class="barre__lien barre__lien--branche" href="./terminal-point-de-vente.html">Terminal POS</a>
        <a class="barre__lien barre__lien--branche" href="./branche-proprietaire.html">Propriétaire</a>
        <a class="barre__lien barre__lien--branche" href="./branche-entreprise.html">Entreprise</a>
        <a class="barre__lien" href="../contact.html">Contact</a>
  </nav>
  <a class="barre__appel" href="../contact.html">Nous écrire <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 5.5l6.5 6.5-6.5 6.5"/></svg></a>
  <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false"><i></i><i></i></button>
</header>

<div class="panneau">
  <a href="../#pourquoi">Pourquoi nous<small>La référence incontournable des pharmaciens</small></a>
  <a href="../#comparatif">Comparatif<small>PharmaCaisse face aux autres solutions en RDC</small></a>
  <a href="../#ecosysteme">Solutions<small>PharmaCaisse POS &amp; Enterprise · D.D- Spirity</small></a>
  <a href="./terminal-point-de-vente.html">Terminal point de vente<small>La branche pour l'officine indépendante</small></a>
  <a href="./branche-proprietaire.html">Branche propriétaire<small>20,99 $ / pharmacie + 9,00 $ par nouvelle pharmacie</small></a>
  <a href="./branche-entreprise.html">Branche entreprise<small>Chaînes, cliniques &amp; dépôts · 5 sites inclus</small></a>
  <a href="../#tarifs">Tarifs<small>Sans frais cachés, sans facturation par poste</small></a>
  <a href="../#faq">Questions fréquentes<small>Réponses aux pharmaciens &amp; décideurs</small></a>
  <a href="../contact.html">Contact<small>Obtenir ou activer une licence</small></a>
  <div class="panneau__pied">Kinshasa, République démocratique du Congo<br>WhatsApp +243 983 009 563<br>Heure de l'atelier : <span data-heure>—</span></div>
</div>
'''

PIED = '''
<footer class="pied">
  <div class="pied__inner">
    <span>© <span id="annee">2026</span> Montherik Software · Kinshasa, RDC</span>
    <span class="pied__liens">
      <a href="../telecharger.html">Télécharger PharmaCaisse POS</a>
      <a href="./terminal-point-de-vente.html">Terminal point de vente</a>
      <a href="./branche-proprietaire.html">Branche propriétaire</a>
      <a href="./branche-entreprise.html">Branche entreprise</a>
      <a href="../partenaires/">Nos partenaires</a>
      <a href="../faq.html">Questions fréquentes</a>
      <a href="../liens.html">Nos liens</a>
      <a href="../contact.html">Contact</a>
    </span>
  </div>
</footer>

<script src="assets/js/versions.js?v=8bcf884d"></script>
<script src="assets/js/site.js?v=c011288b"></script>
<script>document.getElementById('annee').textContent = new Date().getFullYear();</script>
</body>
</html>
'''


# ── blocs ─────────────────────────────────────────────────────────────────────

def hero(etiquette, dit, chapo, fil, bande='bande--1'):
    return f'''
<section class="section {bande}" style="padding-top:calc(var(--barre) + clamp(24px,4vw,52px));padding-bottom:0">
  <div class="bande__decor" aria-hidden="true"><span class="bande__arc bande__arc--1"></span><span class="bande__arc bande__arc--2"></span><span class="bande__arc bande__arc--3"></span><span class="bande__halo bande__halo--a"></span><span class="bande__halo bande__halo--b"></span><span class="bande__points"></span></div>
  <div class="section__page">
    <div class="produit-tete">
      <div>
        <div class="produit-fil" data-monter>
          {fil}
        </div>
        <div class="phare" data-ligne>
          <div class="phare__filet"></div>
          <span class="etiquette" style="margin-bottom:14px;display:inline-block">{etiquette}</span>
          <h1 class="phare__dit">{dit}</h1>
        </div>
        <p class="chapo" data-monter data-rang="1">{chapo}</p>
      </div>
    </div>
  </div>
</section>
'''


def prose(titre, paragraphs, bande='bande--2'):
    corps = '\n'.join(f'        <p>{p}</p>' for p in paragraphs)
    return f'''
<section class="section {bande}">
  <div class="bande__decor" aria-hidden="true"><span class="bande__arc bande__arc--1"></span><span class="bande__arc bande__arc--2"></span><span class="bande__arc bande__arc--3"></span><span class="bande__halo bande__halo--a"></span><span class="bande__halo bande__halo--b"></span><span class="bande__points"></span></div>
  <div class="section__page">
    <div class="deux">
      <div class="phare" data-ligne>
        <div class="phare__filet"></div>
        <h2 class="phare__dit" style="font-size:clamp(26px,3.4vw,44px)">{titre}</h2>
      </div>
      <div class="corps" data-monter>
{corps}
      </div>
    </div>
  </div>
</section>
'''


def gestes(titre, chapo, blocs, bande='bande--3'):
    items = []
    for rang, (t, p, note) in enumerate(blocs):
        items.append(f'''      <div class="geste" data-monter data-rang="{rang % 3}"><span class="geste__n" aria-hidden="true"></span>
        <h3>{t}</h3>
        <p>{p}</p>
        <div class="geste__note">{note}</div>
      </div>''')
    return f'''
<section class="section {bande}">
  <div class="bande__decor" aria-hidden="true"><span class="bande__arc bande__arc--1"></span><span class="bande__arc bande__arc--2"></span><span class="bande__arc bande__arc--3"></span><span class="bande__halo bande__halo--a"></span><span class="bande__halo bande__halo--b"></span><span class="bande__points"></span></div>
  <div class="section__page">
    <div class="deux" style="margin-top:0">
      <div class="phare" data-ligne>
        <div class="phare__filet"></div>
        <h2 class="phare__dit" style="font-size:clamp(26px,3.4vw,44px)">{titre}</h2>
      </div>
      <p class="chapo" data-monter style="align-self:end">{chapo}</p>
    </div>
    <div class="gestes">
{chr(10).join(items)}
    </div>
  </div>
</section>
'''


def cards(titre, chapo, blocs, bande='bande--2'):
    items = []
    for t, p, href, label in blocs:
        items.append(f'''      <a class="card-branche" href="{href}" data-monter>
        <div class="card-branche__n" aria-hidden="true">·</div>
        <h3>{t}</h3>
        <p>{p}</p>
        <div class="geste__note">{label}</div>
      </a>''')
    return f'''
<section class="section {bande}">
  <div class="bande__decor" aria-hidden="true"><span class="bande__arc bande__arc--1"></span><span class="bande__arc bande__arc--2"></span><span class="bande__arc bande__arc--3"></span><span class="bande__halo bande__halo--a"></span><span class="bande__halo bande__halo--b"></span><span class="bande__points"></span></div>
  <div class="section__page">
    <div class="phare" data-ligne>
      <div class="phare__filet"></div>
      <h2 class="phare__dit" style="font-size:clamp(26px,3.4vw,44px)">{titre}</h2>
    </div>
    <p class="chapo" data-monter style="margin-top:18px;color:inherit">{chapo}</p>
    <div class="cards-branche">
{chr(10).join(items)}
    </div>
  </div>
</section>
'''


def table(nom, lignes, bande='bande--3'):
    rows = '\n'.join(f'''        <div class="coord__ligne"><dt>{a}</dt><dd>{b}</dd></div>''' for a, b in lignes)
    return f'''
<section class="section {bande}">
  <div class="bande__decor" aria-hidden="true"><span class="bande__arc bande__arc--1"></span><span class="bande__arc bande__arc--2"></span><span class="bande__arc bande__arc--3"></span><span class="bande__halo bande__halo--a"></span><span class="bande__halo bande__halo--b"></span><span class="bande__points"></span></div>
  <div class="section__page">
    <h2 class="etiquette" style="margin-bottom:18px">{nom}</h2>
    <dl class="coord">
{rows}
    </dl>
  </div>
</section>
'''


def fin(titre, chapo, liens):
    suite = '\n'.join(
        f'''      <a class="suite__lien" href="{u}"><span><small>{petit}</small>{grand}</span>
        <span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 5.5l6.5 6.5-6.5 6.5"/></svg></span></a>'''
        for u, petit, grand in liens)
    return f'''
<section class="section bande--4">
  <div class="section__page">
    <div class="phare" data-ligne>
      <div class="phare__filet"></div>
      <h2 class="phare__dit">{titre}</h2>
    </div>
    <p class="chapo" data-monter style="margin-top:18px;color:rgba(255,255,255,.86)">{chapo}</p>
    <p style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap" data-monter>
      <a class="bouton bouton--plein" href="../telecharger.html">Télécharger PharmaCaisse POS</a>
      <a class="bouton bouton--blanc" href="../contact.html">Poser une question</a>
    </p>
    <div class="suite">
{suite}
    </div>
  </div>
</section>
'''


CDC = {"@type": "WebPage", "inLanguage": "fr",
       "isPartOf": {"@type": "WebSite", "name": "Montherik Software", "url": "https://montherik.com/"},
       "publisher": {"@type": "Organization", "name": "Montherik Software", "url": "https://montherik.com/"}}


def ecrire(slug, titre, desc, fil, sections, offers=None):
    ld = dict(CDC)
    ld["@context"] = "https://schema.org"
    ld["name"] = titre
    ld["description"] = desc
    ld["url"] = f"https://montherik.com/pharmacaisse/{slug}.html"
    if offers:
        ld["mainEntity"] = {
            "@type": "SoftwareApplication",
            "name": "PharmaCaisse POS & Enterprise",
            "operatingSystem": "Android, Windows",
            "applicationCategory": "BusinessApplication",
            "offers": offers,
        }
    h = TETE.format(titre=titre, desc=desc, slug=slug, css=CSS,
                    jsonld=json.dumps(ld, ensure_ascii=False, indent=2)) + ''.join(sections) + PIED
    p = SITE / 'pharmacaisse' / f'{slug}.html'
    p.write_text(h, encoding='utf-8')
    return p, len(h)


# ── contenu ───────────────────────────────────────────────────────────────────
# Fil de navigation (breadcrumb) commun
FIL_HOME = '<a href="../">Accueil</a><span>·</span><a href="./">PharmaCaisse POS</a><span>·</span><span>{branche}</span>'
FIL_BRANCHE = '<a href="../">Accueil</a><span>·</span><a href="./">PharmaCaisse POS</a><span>·</span><a href="./{hub}.html">{hub_label}</a><span>·</span><span>{page}</span>'


# ═══════════════════════════════════════════════════════════════════════════
#  1. BRANCHE TERMINAL POINT DE VENTE — HUB
# ═══════════════════════════════════════════════════════════════════════════
hub_terminal = prose('L’officine,<br><i>en service continu.</i>', [
    '<strong>La branche Terminal point de vente</strong> — PharmaCaisse POS — est la solution conçue pour l’officine indépendante : une seule pharmacie, un comptoir rapide, des stocks fiables et une facture conforme à la DGI de la RDC, sans serveur cloud, sans abonnement coûteux et à tout moment en Afrique francophone.',
    'Chaque bouton, chaque écran et chaque rapport de la branche Terminal est conçu pour que la caisse reste <strong>en service pendant les coupures de courant, les pannes d’Internet et les journées chargées</strong> — ce que les logiciels importés ne savent pas faire. L’officine garde ses données, ses droits d’accès et son argent sur son propre compte Google Drive, sans aucune dépendance externe.',
    'La branche Terminal ne remplace pas la pharmacie : elle lui redonne son temps. Moins de temps à chercher un médicament dans un cahier, moins de temps à calculer la monnaie à la main, moins de temps à expliquer sa situation financière au propriétaire à la fin de journée.',
], 'bande--2')

gestes_terminal = gestes('Ce que fait la caisse, au quotidien',
    'Quatre gestes, chaque fois dans les secondes qui comptent, et aucun n’a besoin d’Internet.', [
    ('Le scan', 'La douchette USB 2D/3D ou la caméra de l’appareil Android ouvre l’article en un clic. L’autocomplétion propose le médicament dès 2 lettres, même si le stock n’est pas complètement saisi.', '2 lettres · 1 clic · 0 retard'),
    ('La vente', 'Mode Suivi de Stock ou Mode Vente Libre : l’officine décide selon la journée. FEFO décrémente le bon lot, l’anti-péremption bloque le produit périmé.', 'FEFO · double mode'),
    ('Le paiement', 'Cash, Mobile Money, Carte, Crédit client : tous les moyens cohabitent et le rendu monnaie se calcule automatiquement — CDF ou USD, billets ou mélange.', '17 devises · rendu automatique'),
    ('Le ticket', 'Impression thermique directe de la facture normalisée DGI — et version PDF envoyée en 1 clic au propriétaire sur WhatsApp ou par email.', 'DGI · PDF WhatsApp'),
], 'bande--3')

table_terminal = table('La branche Terminal au chiffre', [
    ('+8 000 médicaments', 'Base pré-chargée, hors-ligne et à jour — saisie des prix, stock et péremptions sur place.<small>Aucune base de données externe.</small>'),
    ('17 devises', 'CDF, USD, XAF, XOF, RWF, BIF — encaissement mixte Cash + Mobile Money + Carte + Crédit.<small>Taux figés par l’officine.</small>'),
    ('Facture DGI', 'Normalisée pour la RDC et la francophonie — reçu thermique ou PDF partagé.<small>Sans module tiers payant.</small>'),
    ('Rapports PDF WhatsApp', 'Bilan journalier (ventes, marge, dépenses, crédits, stock) envoyé par WhatsApp ou email en 1 clic.<small>Le propriétaire suit la journée à distance.</small>'),
    ('30 jours d’essai gratuit', 'Testez la branche Terminal sur votre propre caisse, sur vos propres données, avant toute inscription.<small>Aucun frais caché.</small>'),
], 'bande--2')

cards_features_terminal = cards('Ce que peut faire la branche',
    'Quatre pages, quatre spécialités — à découvrir, une par fonctionnalité.',
    [('Caisse ultra-rapide', 'Double scan code-barres, rendu monnaie automatique, +8 000 médicaments et 17 devises.', './caisse-ultra-rapide.html', 'Fonctionnalité'),
     ('Stock & Bons QR', 'Lots FEFO, bons de commande WhatsApp, réception par scan QR Code.', './stock-et-bons-de-commande.html', 'Fonctionnalité'),
     ('Facture DGI & Rapports PDF', 'Facture normalisée, bilan PDF WhatsApp et clôture de caisse en 1 clic.', './facture-dgi-rapports.html', 'Fonctionnalité'),
     ('Tableau de bord & Fidélité', 'Chiffre d’affaires temps réel, Top 5, alertes péremption, fidélité patients.', './tableau-de-bord.html', 'Fonctionnalité')], 'bande--3')

fin_terminal = fin('La branche Terminal,<br><i>à votre caisse.</i>',
    'La pharmacie qui choisit le Terminal change son quotidien. 30 jours d’essai gratuit, aucune installation compliquée, aucune dépendance externe.',
    [('./caisse-ultra-rapide.html', 'Fonctionnalité', 'Caisse ultra-rapide'),
     ('./facture-dgi-rapports.html', 'Fonctionnalité', 'Facture DGI & Rapports PDF'),
     ('../pharmacaisse/', 'PharmaCaisse POS', 'La page produit complète')])

pages_terminal = [
    ('terminal-point-de-vente',
     'Branche Terminal point de vente · PharmaCaisse POS',
     'Branche Terminal point de vente : caisse ultra-rapide, +8 000 médicaments, double scan code-barres, facture normalisée DGI, rapports PDF WhatsApp — 30 jours d’essai gratuit.',
     hero('Branche Terminal point de vente',
          'La caisse qui travaille<br><i>avec la pharmacie, pas contre elle.</i>',
          'PharmaCaisse POS — conçue pour l’officine indépendante : enregistrez en 10 secondes, calculez la monnaie tout seul, imprimez la facture DGI et partagez le rapport PDF WhatsApp. 100 % hors-ligne, +8 000 médicaments, 17 devises.',
          FIL_HOME.format(branche='Terminal point de vente')),
     [hub_terminal, gestes_terminal, table_terminal, cards_features_terminal, fin_terminal],
     [{"@type": "Offer", "name": "Branche Terminal point de vente — PharmaCaisse POS",
       "price": "19.99", "priceCurrency": "USD",
       "description": "Standard, 1 pharmacie, postes illimités en réseau local."},
      {"@type": "Offer", "name": "Branche Terminal — avec l’offre partenaires",
       "price": "14.99", "priceCurrency": "USD"}]),
]

# ═══════════════════════════════════════════════════════════════════════════
#  2. BRANCHE PROPRIÉTAIRE — HUB
# ═══════════════════════════════════════════════════════════════════════════
hub_proprio = prose('La formule directe,<br><i>la licence qui appartient.</i>', [
    '<strong>La branche Propriétaire</strong> est la formule directe de PharmaCaisse, pensée pour les officines qui décident d’acheter leur licence en toute responsabilité : <strong>20,99 $ pour une pharmacie + 9,00 $ par nouvelle pharmacie</strong>. Avec l’offre partenaires : <strong>15,99 $ pour une pharmacie + 7,00 $ par nouvelle pharmacie</strong>.',
    'C’est la même caisse, le même stock, les mêmes 17 devises, la même facture DGI que dans les autres branches — avec une différence très simple : <strong>vous êtes propriétaire de la licence, pas utilisateur d’un service</strong>. Vous êtes responsable de votre caisse, vous gardez vos données, et vous ne payez que les pharmacies que vous avez réellement.',
    'Que vous soyez 2 pharmacies dans un quartier, 5 à Kinshasa, ou un réseau de petits propriétaires indépendants, la branche Propriétaire est conçue pour vous faire grandir sans payer pour des fonctionnalités que vous n’utilisez pas — et pour couper les comptes de vos partenaires.',
], 'bande--2')

gestes_proprio = gestes('Ce que la branche Propriétaire inclut',
    'La licence par pharmacie : prix simple, déploiement rapide, partage impossible à la demande.', [
    ('Licence par pharmacie', '20,99 $ par pharmacie. Pas de verrouillage de fonctionnalités, pas de formule dégressive obligatoire — la licence suit le rythme de la branche que vous utilisez.', '20,99 $ + 9,00 $'),
    ('Parties supplémentaires', '+9,00 $ par nouvelle pharmacie — la licence suit la croissance réelle de l’officine, pas un seuil caché.', '+9,00 $ / pharmacie'),
    ('Avec l’offre partenaires', '15,99 $ par pharmacie + 7,00 $ par nouvelle pharmacie — avec le code partenaire, la branche devient nettement plus rentable pour l’officine et pour le distributeur.', '15,99 $ + 7,00 $'),
    ('30 jours d’essai gratuit', 'Testez la branche Propriétaire sur la caisse de votre pharmacie, avec la vraie base médicamentaire de +8 000 produits, avant toute inscription.', 'essai 30 jours'),
], 'bande--3')

table_proprio = table('La branche Propriétaire au chiffre', [
    ('1 pharmacie — Tarif Direct', '20,99 $ / pharmacie.<small>Licence directe, sans abonnement.</small>'),
    ('+1 pharmacie', '+9,00 $ par nouvelle pharmacie.<small>Pas de tout-ou-rien : chaque site est facturé séparément.</small>'),
    ('Avec l’offre partenaires', '15,99 $ / pharmacie + 7,00 $ / nouvelle pharmacie.<small>-24 % environ sur le tarif direct.</small>'),
    ('30 jours d’essai', 'Test complet sur votre propre caisse, vos propres données.<small>Aucune carte requise pour le test.</small>'),
    ('100 % hors-ligne', 'Même base de +8 000 médicaments, même facture DGI, même 17 devises — sans aucune dépendance au cloud.<small>Vos données, sur vos propres appareils.</small>'),
], 'bande--2')

cards_features_proprio = cards('Ce que peut faire la branche',
    'La branche Propriétaire en deux pages — à découvrir, une par fonctionnalité.',
    [('Licence Propriétaire', '20,99 $ / pharmacie + 9,00 $ / nouvelle pharmacie — ou 15,99 $ + 7,00 $ avec l’offre partenaires.', './licence-proprietaire.html', 'Fonctionnalité'),
     ('Déploiement multi-pharmacies', 'Acheter, implanter et suivre vos pharmacies, pharmacie après pharmacie, avec un seul compte propriétaire.', './deployement-multi-pharmacies.html', 'Fonctionnalité')], 'bande--3')

fin_proprio = fin('La branche Propriétaire,<br><i>à vos conditions.</i>',
    'Le propriétaire de pharmacie qui choisit la branche Propriétaire paie pour son propre rythme. 30 jours d’essai gratuit, sans carte, sans abonnement caché.',
    [('./licence-proprietaire.html', 'Fonctionnalité', 'Licence Propriétaire'),
     ('./deployement-multi-pharmacies.html', 'Fonctionnalité', 'Déploiement multi-pharmacies'),
     ('../pharmacaisse/', 'PharmaCaisse POS', 'La page produit complète')])

pages_proprio = [
    ('branche-proprietaire',
     'Branche propriétaire · PharmaCaisse POS',
     'Branche Propriétaire : 20,99 $ par pharmacie + 9,00 $ par nouvelle pharmacie, ou 15,99 $ + 7,00 $ avec l’offre partenaires. 30 jours d’essai gratuit.',
     hero('Branche Propriétaire',
          'La licence qui appartient<br><i>à sa pharmacie.</i>',
          '20,99 $ pour une pharmacie + 9,00 $ par nouvelle pharmacie — ou 15,99 $ + 7,00 $ avec l’offre partenaires. PharmaCaisse POS, chez vous, chez vous, chez vous.',
          FIL_HOME.format(branche='Propriétaire')),
     [hub_proprio, gestes_proprio, table_proprio, cards_features_proprio, fin_proprio],
     [{"@type": "Offer", "name": "Branche propriétaire — 1 pharmacie",
       "price": "20.99", "priceCurrency": "USD"},
      {"@type": "Offer", "name": "Branche propriétaire — nouvelle pharmacie",
       "price": "9.00", "priceCurrency": "USD"},
      {"@type": "Offer", "name": "Branche propriétaire — avec l’offre partenaires",
       "price": "15.99", "priceCurrency": "USD"}]),
]

# ═══════════════════════════════════════════════════════════════════════════
#  3. BRANCHE ENTREPRISE — HUB
# ═══════════════════════════════════════════════════════════════════════════
hub_ent = prose('Le réseau,<br><i>sans serveur, sans cloud.</i>', [
    '<strong>La branche Entreprise</strong> est conçue pour les chaînes, cliniques, hôpitaux et dépôts pharmaceutiques : <strong>5 pharmacies incluses + dépôt central + assurances + OHADA</strong>, avec un tarif de <strong>49,99 $ / mois</strong> ou <strong>499,99 $ / an</strong> — ou <strong>37,49 $ / mois</strong> / <strong>374,99 $ / an</strong> avec le code partenaire.',
    'Dans cette branche, chaque succursale synchronise ses ventes, stocks FEFO et transferts directement via le compte Google Drive de votre entreprise : <strong>aucune infrastructure cloud à installer, aucun serveur à héberger</strong>, une vision consolidée en temps réel pour de 2 à 20+ sites — sans payer un seul dollar de serveur.',
    'La branche Entreprise n’est pas un ERP léger : c’est un système de contrôle interne complet — RBAC à 5 rôles, journal d’audit SHA-256, inventaire à l’aveugle, comptabilité SYSCOHADA — sans aucun coût de serveur et sans bloquer la caisse de vos succursales.',
], 'bande--2')

gestes_ent = gestes('Ce que fait la branche Entreprise',
    'Chaque rôle, chaque site, chaque transfert — gardé accessible, contrôlable et auditable.', [
    ('Tour de contrôle', 'Supervision centrale des 5 sites inclus : chiffre d’affaires consolidé, marges nettes, valeur des stocks et fraîcheur de connexion — depuis un seul tableau de bord.', '5 sites inclus'),
    ('Dépôt central', 'Transferts inter-sites FEFO : bons de transfert PDF + QR Code, réception en 1 clic — pile de stocks synchronisée.', 'B2B FEFO · QR Code'),
    ('Tiers-payant', 'Patients + assureurs : calcul split automatique au comptoir (part patient + part organisme), plafonds, bordereaux mensuels PDF &amp; Excel.', 'Split · Bordereau mensuel'),
    ('Gouvernance', '5 rôles RBAC, journal de vérification SHA-256, clôture et inventaire à l’aveugle, comptabilité OHADA équilibrée en débit = crédit.', 'RBAC · SHA-256 · OHADA'),
], 'bande--3')

table_ent = table('La branche Entreprise au chiffre', [
    ('Jusqu’à 5 sites', 'Consolidés, tous synchronisés par Google Drive de l’entreprise.<small>+9,99 $ / mois supplémentaires au-delà, ou +7,49 $ avec le code partenaire.</small>'),
    ('49,99 $ / mois · 499,99 $ / an', 'Direct — sans facturation par poste ou par appareil, sans serveur.<small>Inclure Dépôt + Assurances + OHADA.</small>'),
    ('37,49 $ / mois · 374,99 $ / an', 'Avec le code partenaire (-25 %).<small>0 $ d’adhésion au programme partenaire.</small>'),
    ('Édition sans abonnement bloqué', 'Mode observation : l’éditeur voit TOUT le module Enterprise — ses vraies données — sans pouvoir écrire. Le passage à Actif est immédiat dès paiement.<small>Essayez avant de signer.</small>'),
    ('5 rôles RBAC + PIN', 'Caissier, Magasinier, Pharmacien-Chef, Comptable, Direction PDG — avec chaînage cryptographique des actions.<small>Audit SHA-256, irréversible.</small>'),
], 'bande--2')

cards_features_ent = cards('Ce que peut faire la branche',
    'Quatre pages, quatre spécialités — à découvrir, une par fonctionnalité.',
    [('Tour de contrôle multi-sites', 'KPI consolidés, alertes, classement des pharmacies — depuis un tableau central.', './tour-de-controle.html', 'Fonctionnalité'),
     ('Dépôt central & Transferts QR', 'Bons de transfert FEFO, réception par scan, stock synchronisé.', './depot-central-transferts.html', 'Fonctionnalité'),
     ('Tiers-payant & Assurances', 'Split patient/assureur, plafonds, bordereaux PDF/Excel.', './tiers-payant-assurances.html', 'Fonctionnalité'),
     ('Gouvernance & OHADA', 'RBAC, journal SHA-256, clôture aveugle, comptabilité SYSCOHADA.', './gouvernance-ohada.html', 'Fonctionnalité')], 'bande--3')

fin_ent = fin('La branche Entreprise,<br><i>à votre réseau.</i>',
    'Le réseau de pharmacies qui choisit la branche Entreprise convainc chaque DAF. 30 jours d’essai gratuit — le mode observation vous montre la réalité avant le paiement.',
    [('./tour-de-controle.html', 'Fonctionnalité', 'Tour de contrôle multi-sites'),
     ('./tiers-payant-assurances.html', 'Fonctionnalité', 'Tiers-payant & Assurances'),
     ('../pharmacaisse/', 'PharmaCaisse POS', 'La page produit complète')])

pages_entreprise = [
    ('branche-entreprise',
     'Branche entreprise · PharmaCaisse Enterprise',
     'Branche Entreprise : 5 sites inclus, dépôt central, transferts FEFO QR, tiers-payant, RBAC 5 rôles + SHA-256, comptabilité SYSCOHADA — 49,99 $/mois, 37,49 $ avec code partenaire.',
     hero('Branche Enterprise',
          'La tour de contrôle<br><i>des chaînes de pharmacies.</i>',
          'PharmaCaisse Enterprise — pour les chaînes, cliniques, hôpitaux et dépôts. 5 sites inclus, dépôt central FEFO, tiers-payant assurances, RBAC 5 rôles, comptabilité SYSCOHADA. 30 jours d’essai gratuit.',
          FIL_HOME.format(branche='Entreprise')),
     [hub_ent, gestes_ent, table_ent, cards_features_ent, fin_ent],
     [{"@type": "Offer", "name": "Branche entreprise — direct",
       "price": "49.99", "priceCurrency": "USD"},
      {"@type": "Offer", "name": "Branche entreprise — offre partenaires",
       "price": "37.49", "priceCurrency": "USD"}]),
]

# ── Feature: Caisse ultra-rapide ─────────────────────────────────────────────
F_CAISSE = [
    hero('Terminal point de vente · Caisse',
         'La caisse qui<br><i>ne ralentit jamais.</i>',
         'Double scan code-barres, autocomplétion dès 2 lettres, rendu monnaie automatique, 17 devises et tous les moyens de paiement — la caisse qui travaille avec la pharmacie, pas contre elle.',
         FIL_BRANCHE.format(hub='terminal-point-de-vente', hub_label='Terminal point de vente', page='Caisse ultra-rapide')),
    prose('Ce que la caisse doit faire', [
        'Chaque seconde au comptoir coûte du temps au client — et du temps à la pharmacie. La caisse n’est pas un rituel : c’est la ligne entre la vente qui passe et celle qui se perd.<strong> PharmaCaisse POS</strong> a été conçue pour rendre cette seconde inévitable et rapide.',
        '<strong>Double scan</strong> : utilisez la caméra de l’Android ou la douchette USB 2D/3D sur PC — les deux donnent le même résultat, en un clic.<strong> Autocomplétion</strong> : dès 2 lettres, la base de +8 000 médicaments propose le bon produit — même si le stock n’est pas encore saisi.',
        '<strong>Rendu monnaie automatique</strong> : l’application calcule la monnaie exacte à rendre à partir du billet donné par le client — 1 000 CDF ou 20 USD — sans erreur humaine, sans calcul mental, sans retard.',
    ], 'bande--2'),
    gestes('Les quatre gestes de la caisse rapide',
        'Quatre secondes, à chaque vente, pour rester compétitif.', [
        ('Le scan', 'La douchette USB 2D/3D ou la caméra de l’Android ouvre l’article en un clic — plus rapide que de taper deux lettres.', 'USB · Android · 1 clic'),
        ('La recherche', 'Dès 2 lettres, l’autocomplétion hors-ligne montre le médicament — sans internet, sans saisie complète.', 'Autocomplétion 2 lettres'),
        ('Le rendu', 'Cash, Mobile Money, Carte, Crédit : le billet donné est converti automatiquement en monnaie rendue, exacte et lisible.', 'Rendu automatique'),
        ('Le ticket', 'Facture normalisée DGI imprime thermiquement en 1 clic — version PDF envoyée sur WhatsApp en 1 clic.', 'DGI + PDF WhatsApp'),
    ], 'bande--3'),
    table('La caisse au chiffre', [
        ('+8 000 médicaments', 'Base pré-chargée, hors-ligne.<small>Aucune base externe, aucune saisie.</small>'),
        ('Rendu monnaie automatique', 'Billet donné par le client → monnaie rendue exacte.<small>CDF ou USD, en billets ou mélanges.</small>'),
        ('17 devises', 'CDF, USD, XAF, XOF, RWF, BIF — encaissement mixte.<small>Taux figés par l’officine.</small>'),
        ('Facture DGI', 'Normalisée pour la RDC.<small>Imprimante thermique USB/Bluetooth.</small>'),
        ('30 jours d’essai gratuit', 'Testez la caisse sur votre propre base, avant toute inscription.<small>Aucun frais caché.</small>'),
    ], 'bande--2'),
    fin('La caisse ultra-rapide,<br><i>prête à payer.</i>',
        'Chaque seconde gagnée au comptoir profite à la pharmacie — et aux clients. 30 jours d’essai gratuit, aucune installation compliquée.',
        [('./terminal-point-de-vente.html', 'Branche', 'Terminal point de vente'),
         ('./facture-dgi-rapports.html', 'Fonctionnalité', 'Facture DGI & Rapports PDF'),
         ('../faq.html', 'Questions', 'Ce qu’on nous demande')]),
]

# ── Feature: Stock & Bons QR ────────────────────────────────────────────────
F_STOCK = [
    hero('Terminal point de vente · Stock',
         'Le stock qui<br><i>choisit pour vous.</i>',
         'Lots FEFO, bons de commande PDF envoyés en 1 clic sur WhatsApp et réception par scan QR Code — le stock d’une pharmacie, sans excel ni cahier.',
         FIL_BRANCHE.format(hub='terminal-point-de-vente', hub_label='Terminal point de vente', page='Stock & Bons de commande')),
    prose('Le médicament qui expire se protège à la vitesse de la caisse', [
        'Le lot et sa date sont saisis à la réception — pas sur la facture du fournisseur, dans le stock, sur le lot lui-même. Pas dans trois documents qui ne parlent pas entre eux : le ticket, le rayon et l’Excel. Un logiciel qui tient ses lots change la donne.',
        '<strong>Le choix se fait tout seul</strong> : à la vente, le logiciel décrémente le lot dont la péremption est la plus proche — FEFO, automatique et invisible. La vendeuse vend ; l’ordinateur choisit.',
        '<strong>Le blocage, pas la consigne</strong> : une boîte périmée est refusée à la caisse, avec le motif affiché — même par erreur, même par une vendeuse pressée. Le stock ne devient jamais un indicateur : c’est un contrôle.',
    ], 'bande--2'),
    gestes('Les quatre gestes du stock',
        'Le stock d’une pharmacie en quatre gestes, sans aucun tableur.', [
        ('La réception', 'Chaque livraison entre au stock avec son lot, son date de péremption et son fournisseur — saisi une fois, conservé pour toujours.', 'Lot = une date'),
        ('La vente', 'FEFO : le lot dont la péremption est la plus proche sort en premier — automatique à chaque encaissement.', 'FEFO automatique'),
        ('Le contrôle', 'Les lots proches de l’expiration sont affichés sur le tableau de bord — une liste chiffrée, pas une inquiétude.', 'Alerte péremption'),
        ('Le bon de commande', 'PDF envoyé en 1 clic sur WhatsApp au grossiste — réception par scan QR Code à l’arrivée.', 'PDF WhatsApp · QR Code'),
    ], 'bande--3'),
    table('Stock & Bons de commande au chiffre', [
        ('Lots FEFO', 'Décrément automatiquement au moindre encaissement.<small>Pas de choix manuelle par la vendeuse.</small>'),
        ('Bons PDF WhatsApp', 'PDF de commande envoyé en 1 clic au grossiste.<small>À l’aide, à la réception.</small>'),
        ('Scan QR réception', 'À la livraison, intégrez vos arrivages par scan QR Code — stock mis à jour en 1 clic.<small>Pas de saisie manuelle.</small>'),
        ('Blocage péremption', 'Périmé = refusé à la caisse.<small>Même par erreur.</small>'),
        ('30 jours d’essai gratuit', 'Découvrez le stock FEFO sur votre propre base.<small>Aucun frais caché.</small>'),
    ], 'bande--2'),
    fin('Le stock relégué —<br><i>vous commandez mieux.</i>',
        'La pharmacie qui choisit le stock FEFO commande mieux — et perd moins de médicaments aux péremptions.',
        [('./terminal-point-de-vente.html', 'Branche', 'Terminal point de vente'),
         ('./caisse-ultra-rapide.html', 'Fonctionnalité', 'Caisse ultra-rapide'),
         ('./gerer-les-peremptions.html', 'Autres ressources', 'Gérer les péremptions')]),
]

# ── Feature: Facture DGI & Rapports PDF ─────────────────────────────────────
F_DGI = [
    hero('Terminal point de vente · Facture & Rapports',
         'La facture DGI,<br><i>en 1 clic.</i>',
         'Facture normalisée DGI en impression thermique ou en PDF partagé sur WhatsApp — et le rapport de clôture, envoyé au propriétaire, en 1 clic.',
         FIL_BRANCHE.format(hub='terminal-point-de-vente', hub_label='Terminal point de vente', page='Facture DGI & Rapports')),
    prose('Le reçu, la facture, le rapport', [
        'Une pharmacie en RDC doit être capable de rendre un reçu au client — et de remettre une facture à la DGI. Le reçu simple s’imprime thermiquement en 1 clic, et la facture normalisée DGI se génère automatiquement.<strong> Pas de module tiers, pas de serveur, pas de pro forma.</strong>',
        'À la fin de journée, le bilan PDF automatique (ventes, gain net, dépenses, crédits, état du stock) s’envoie sur <strong>WhatsApp ou par email</strong> — au propriétaire, au comptable, au PDG. Personne n’a besoin de rentrer à la pharmacie pour vérifier la journée.',
        '<strong>Export et partage en 1 clic</strong> : le PDF peut être partagé sur WhatsApp, email ou WhatsApp Business — pas de fichier scanné, pas de partage en tête à tête.',
    ], 'bande--2'),
    gestes('Les quatre gestes du ticket',
        'Quatre étapes pour un reçu et un rapport sans erreur.', [
        ('Le reçu', 'Impression thermique directe depuis l’imprimante USB/Bluetooth — en 1 clic, sans étape de validation.', 'Thermal · 1 clic'),
        ('La facture', 'Facture normalisée DGI, sérialisée et numérotée — conforme aux contrôles DGI, RDC et francophone.', 'DGI · RDC · conforme'),
        ('Le PDF', 'Bilan journalier PDF avec ventes, marges, dépenses, crédits et stock — déjà dans la caisse.', 'PDF · WhatsApp · Email'),
        ('Le partage', 'WhatsApp ou email : le propriétaire voit la journée en quelques secondes — jamais de numéro d’inventaire perdu.', 'Partage instantané'),
    ], 'bande--3'),
    table('Facture & Rapports au chiffre', [
        ('DGI RDC & francophone', 'Facture normalisée, conforme aux contrôles.<small>Sans module tiers payant.</small>'),
        ('Rapport PDF WhatsApp', 'Bilan quotidien (ventes, marge, dépenses, crédits, stock) partagé en 1 clic.<small>Au propriétaire, au comptable.</small>'),
        ('Impression thermique', 'Imprimante USB/Bluetooth — reçus simples et factures normalisées.<small>Aucéun serveur, aucun pro forma.</small>'),
        ('Export PDF partagé', 'PDF ou email — la traçabilité de chaque vente, sans saisie manuelle.<small>Aucune dépendance externe.</small>'),
        ('30 jours d’essai gratuit', 'Testez la facture DGI sur votre propre caisse.<small>Aucun frais caché.</small>'),
    ], 'bande--2'),
    fin('Facture DGI & Rapports,<br><i>en 1 clic.</i>',
        'Une pharmacie qui calcule son encaissement, facture DGI et partage son bilan en 1 clic gagne du temps — chaque jour.',
        [('./caisse-ultra-rapide.html', 'Fonctionnalité', 'Caisse ultra-rapide'),
         ('./terminal-point-de-vente.html', 'Branche', 'Terminal point de vente'),
         ('../faq.html', 'Questions', 'Ce qu’on nous demande')]),
]

# ── Feature: Tableau de bord & Fidélité ─────────────────────────────────────
F_DASHBOARD = [
    hero('Terminal point de vente · Tableau de bord',
         'Le tableau de bord<br><i>qui décide pour vous.</i>',
         'Chiffre d’affaires temps réel, marges nettes, Top 5 médicaments, alertes péremption, crédits à recouvrer — tout dans un seul écran, sans aucune donnée manquante.',
         FIL_BRANCHE.format(hub='terminal-point-de-vente', hub_label='Terminal point de vente', page='Tableau de bord & Fidélité')),
    prose('Le tableau de bord unique', [
        'Le propriétaire de pharmacie ne veut pas savoir où son argent est passé — il veut savoir ce qu’il va se passer demain. Le tableau de bord répond à cette question en 30 secondes, à partir des seules données vues au comptoir.',
        '<strong>Chiffre d’affaires jour et mois</strong>, <strong>gain net réel</strong> calculé sur les marges, <strong>alertes de péremption</strong> et de rupture, <strong>dépenses du jour</strong> et <strong>crédits à recouvrer</strong> — tout dans un seul écran, sans rechercher dans plusieurs menus.',
        '<strong>Histoires et Top 5 médicaments</strong> : le tableau de bord montre la croissance mensuelle de Janvier à Décembre — et les médicaments les plus vendus — en une glance.<strong> Fidélité patients</strong> : les numéros de téléphone des clients qui paient régulièrement — et les badges automatiquement attribués.',
    ], 'bande--2'),
    gestes('Les quatre gestes du tableau de bord',
        'Quatre écrans, quatre décisions, un seul dashboard.', [
        ('Le jour', 'Ventes, dépenses, marges nettes, Top 5 — tout en temps réel, sans recalculer.', 'Temps réel'),
        ('Les alertes', 'Péremptions proches et ruptures de stock — liste chiffrée, pas une inquiétude.', 'Alertes chiffrées'),
        ('Les histoires', 'Croissance mensuelle Janvier → Décembre avec barres — et l’archive complète de chaque ticket.', 'Janvier → Décembre'),
        ('La fidélité', 'Les clients réguliers et leur numéro — badges automatiquement attribués à chaque ticket.', 'Fidélité + badges'),
    ], 'bande--3'),
    table('Tableau de bord au chiffre', [
        ('Temps réel', 'Chiffre d’affaires, marges nettes, nombre de ventes — mis à jour à chaque encaissement.<small>Temps réel.</small>'),
        ('Alertes péremption', 'Lots proches de l’expiration et ruptures de stock — affichés sur le Tableau de bord.<small>Alertes chiffrées.</small>'),
        ('Top 5 médicaments', 'Les 5 médicaments les plus vendus — la sélection de commande.<small>Top 5.</small>'),
        ('Fidélité', 'Numéros de téléphone des clients + badges automatiques — fidélité sans aucune saisie.<small>Badges + numéro de téléphone.</small>'),
        ('30 jours d’essai gratuit', 'Testez le tableau de bord sur votre propre base.<small>Aucun frais caché.</small>'),
    ], 'bande--2'),
    fin('Tableau de bord & fidélité,<br><i>tout en un.</i>',
        'Le propriétaire de pharmacie qui sait où son argent a été passé prend les bonnes décisions. 30 jours d’essai gratuit.',
        [('./terminal-point-de-vente.html', 'Branche', 'Terminal point de vente'),
         ('./formation-integree.html', 'Fonctionnalité', 'Formation intégrée'),
         ('../faq.html', 'Questions', 'Ce qu’on nous demande')]),
]

# ── Feature: Formation intégrée ─────────────────────────────────────────────
F_FORMATION = [
    hero('Terminal point de vente · Formation',
         'La formation qui<br><i>se fait en 1 après-midi.</i>',
         '24 exercices pratiques intégrés, directement dans l’application, avec des données d’essai — la formation la plus rapide du marché pharmaceutique.',
         FIL_BRANCHE.format(hub='terminal-point-de-vente', hub_label='Terminal point de vente', page='Formation intégrée')),
    prose('La formation en 1 après-midi', [
        'La formation d’un caissier n’a pas besoin de 3 jours, de cours ni de documentation externe. <strong>24 exercices pratiques intégrés</strong> dans l’application — sur des données d’essai — suffisent à faire d’un débutant un opérateur compétent.',
        '<strong>Pas de risque de fausser la caisse</strong> : les exercices utilisent des données d’essai, jamais vos encaissements réels. Le caissier apprend sur un terrain sûr et retourne à la caisse à la fin de la formation.',
        'L’officine qui commence l’après-midi avec la formation finit le soir avec un caissier qui en sait plus que l’assistant. Pas de formation payante externe. Pas de cours.<strong> 24 exercices, 1 après-midi.</strong>',
    ], 'bande--2'),
    gestes('Les quatre gestes de la formation',
        'La formation la plus rapide et la plus concrète du marché.', [
        ('Le scan', 'Le caissier apprend à scanner, à identifier le médicament et à encaisser — 2 lettres, 1 clic, 1 ticket.', 'Scan + identité'),
        ('La caisse', 'Encaissement complet : scan + prix + rendu monnaie — entièrement automatisé.', 'Encaissement'),
        ('Le ticket', 'Impression de la facture et partage PDF WhatsApp — en 1 clic.', 'Ticket + WhatsApp'),
        ('La fermeture', 'Validation et fermeture de caisse — et partage du rapport avec le propriétaire.', 'Fermeture + rapport'),
    ], 'bande--3'),
    table('Formation intégrée au chiffre', [
        ('24 exercices', 'Pratiqués sur des données d’essai — jamais vos vraies caisse.<small>24 exercices.</small>'),
        ('1 après-midi', 'Du débutant à l’opérateur compétent — sans formation externe coûteuse.<small>1 après-midi.</small>'),
        ('Données d’essai', 'Les exercices utilisent des données fictives — aucun risque de fausse caisse.<small>Données d’essai.</small>'),
        ('Aucune formation externe', 'Pas de cours payant, pas de documentation externe, pas de certification à acheter.<small>Aucune externe.</small>'),
        ('30 jours d’essai gratuit', 'Testez la formation sur votre propre caisse.<small>Aucun frais caché.</small>'),
    ], 'bande--2'),
    fin('Formation intégrée,<br><i>en 1 après-midi.</i>',
        'La pharmacie qui prend 30 jours d’essais avec formation intégrée obtient une équipe opérationnelle — avant la fin de la première semaine.',
        [('./terminal-point-de-vente.html', 'Branche', 'Terminal point de vente'),
         ('./tableau-de-bord.html', 'Fonctionnalité', 'Tableau de bord & Fidélité'),
         ('../faq.html', 'Questions', 'Ce qu’on nous demande')]),
]

# ── Feature: Tour de contrôle ───────────────────────────────────────────────
F_TOUR = [
    hero('Branche Entreprise · Tour de contrôle',
         'Le tour de contrôle<br><i>en temps réel.</i>',
         'Supervision centrale des 5 sites inclus : chiffre d’affaires consolidation, marges nettes, valeur des stocks et fraîcheur de connexion — depuis un seul tableau de bord.',
         FIL_BRANCHE.format(hub='branche-entreprise', hub_label='Branche entreprise', page='Tour de contrôle')),
    prose('Le tour de contrôle', [
        'Un propriétaire de 5 pharmacies ne doit pas rentrer à chaque succursale pour vérifier sa journée. <strong>Le tour de contrôle consolide</strong> le chiffre d’affaires, la marge nette, la valeur des stocks et la fraîcheur de connexion de chaque site — et s’affiche en temps réel.',
        'Les transferts, le tiers-payant et la gouvernance sont tous synchronisés par <strong>Google Drive de l’entreprise</strong> — chaque site a son propre compte de travail, et la caisse de chaque succursale continue de fonctionner quand le réseau tombe.',
        '<strong>Pas de serveur ni de cloud</strong> : le site se synchronise via le Google Drive de l’entreprise — un simple compte personnel, gratuit, chiffré — pas plus de 15 Go par appareil, totalement traçable, et aucun frais d’infrastructure.',
    ], 'bande--2'),
    gestes('Les quatre gestes du tour de contrôle',
        'Quatre écrans, quatre décisions, un seul tableau central.', [
        ('Le chiffre d’affaires', 'Consolidé en temps réel sur les 5 sites — quel est le total consommé toute la semaine ?', '5 sites · temps réel'),
        ('La marge nette', 'Nette calculée sur chaque site — le propriétaire voit les bénéfices réels, pas les ventes.', 'Marge nette'),
        ('La valeur des stocks', 'Valeur des stocks en temps réel — et fraîcheur de connexion de chaque site affichée.', 'Stocks + connexions'),
        ('Les alertes', 'Péremptions, ruptures et paiements en retard — affichés en un seul tableau, sans avoir à rentrer dans chaque caisse.', 'Alertes consolidées'),
    ], 'bande--3'),
    table('Tour de contrôle au chiffre', [
        ('5 sites inclus', 'Consolidés — dépôt + toutes les succursales.<small>5 sites inclus.</small>'),
        ('Temps réel', 'Chiffre d’affaires, marges, stocks — mis à jour chaque encaissement.<small>Temps réel.</small>'),
        ('100 % Google Drive', 'Synchronisation par Google Drive — sans serveur, sans cloud payant.<small>Google Drive.</small>'),
        ('+9,99 $ / mois par site', 'Au-delà du 5e site — +7,49 $ avec le code partenaire.<small>+9,99 $/mois/site.</small>'),
        ('30 jours d’essai gratuit', 'Testez le tour de contrôle sur votre propre caisse multi-sites.<small>Aucun frais caché.</small>'),
    ], 'bande--2'),
    fin('Tour de contrôle,<br><i>en temps réel.</i>',
        'Le propriétaire de 5 sites qui suit tout en temps réel priorise les livraisons, les alertes et la caisse des 5 sites — sans rentrer à la pharmacie.',
        [('./branche-entreprise.html', 'Branche', 'Branche Entreprise'),
         ('./depot-central-transferts.html', 'Fonctionnalité', 'Dépôt central & Transferts QR'),
         ('../faq.html', 'Questions', 'Ce qu’on nous demande')]),
]

# ── Feature: Dépôt central & Transferts QR ───────────────────────────────────
F_DEPOT = [
    hero('Branche Entreprise · Dépôt central',
         'Le dépôt central<br><i>qui distribue bien.</i>',
         'Bons de transfert PDF + QR Code, réception en 1 clic, FEFO, tous synchronisés — le dépôt qui pilote les succursales.',
         FIL_BRANCHE.format(hub='branche-entreprise', hub_label='Branche entreprise', page='Dépôt central & Transferts QR')),
    prose('Le dépôt qui distribue', [
        'Le dépôt central d’une chaîne de pharmacies ne doit pas faire que distribuer des boîtes — il doit distribuer des lots, des péremptions et des contenus synchronisés avec chaque succursale.',
        '<strong>Bon de transfert PDF + QR Code</strong> : le dépôt génère le bon de transfert sur le PDF, envoie au QR Code à la succursale, et la succursale reçoit le transfert en 1 clic — sans avoir à saisir chaque lot à la main.',
        '<strong>FEFO strict</strong> : la succursale reçoit les lots dont la péremption est la plus proche — et le dépôt continue à connaître la valeur du stock en temps réel.',
    ], 'bande--2'),
    gestes('Les quatre gestes du transfert',
        'Quatre gestes, du bon de transfert à la réception.', [
        ('Le génération', 'Le dépôt génère le bon de transfert PDF + QR Code — en 1 clic.', 'Bon PDF + QR'),
        ('Le départ', 'Le lot est envoyé avec son péremption et son prix — synchronisé via Google Drive.', 'Lot + prix'),
        ('La réception', 'La succursale scanne le QR Code — le stock est mis à jour en 1 clic, sans saisie manuelle.', 'QR Code · 1 clic'),
        ('La synchro', 'La succursale synchronise immédiatement avec le tour de contrôle — marge et stocks consolidés.', 'Tour de contrôle'),
    ], 'bande--3'),
    table('Dépôt central au chiffre', [
        ('Bon de transfert PDF', 'Généré en 1 clic — synchronisé avec la succursale via Google Drive.<small>Bon PDF.</small>'),
        ('Scan QR Code', 'Réception en 1 clic — stock mis à jour sans saisie manuelle.<small>Scan QR Code.</small>'),
        ('FEFO', 'Lots distribués par ordre de péremption.<small>FEFO.</small>'),
        ('5 sites inclus', 'Tous synchronisés via le Google Drive de l’entreprise.<small>5 sites inclus.</small>'),
        ('30 jours d’essai gratuit', 'Testez le dépôt central sur votre propre réseau.<small>Aucun frais caché.</small>'),
    ], 'bande--2'),
    fin('Dépôt central & Transferts QR,<br><i>en 1 clic.</i>',
        'La chaîne de pharmacies qui reçoit les lots de la péremption juste en 1 clic — et gagne du temps.',
        [('./tour-de-controle.html', 'Fonctionnalité', 'Tour de contrôle'),
         ('./branche-entreprise.html', 'Branche', 'Branche Entreprise'),
         ('../faq.html', 'Questions', 'Ce qu’on nous demande')]),
]

# ── Feature: Tiers-payant & Assurances ──────────────────────────────────────
F_TIERS = [
    hero('Branche Entreprise · Tiers-payant',
         'Le split au comptoir,<br><i>tout seul.</i>',
         'Patients + assureurs : split part patient / part organisme, plafonds, bordereaux mensuels PDF &amp; Excel — sans aucun module externe.',
         FIL_BRANCHE.format(hub='branche-entreprise', hub_label='Branche entreprise', page='Tiers-payant & Assurances')),
    prose('Le trou du marché RDC', [
        'ONG, mines, banques, mutuelles — les acheteurs de la RDC paient 70–100 % des ordonnances. Mais aucun POS classique ne gère le split + le bordereau de recouvrement — <strong>jusqu’à PharmaCaisse Enterprise</strong>.',
        '<strong>Split automatique au comptoir</strong> : la part patient est facturée sur le ticket, la part organisme est calculée et affichée — le vendeur et le patient savent exactement combien chacun paye, immédiatement.',
        '<strong>Bordereau mensuel</strong> : PDF et Excel prêts pour le comptable ou l’assureur — en 1 clic, chaque mois, sans requête manuelle.',
    ], 'bande--2'),
    gestes('Les quatre gestes du tiers-payant',
        'Quatre gestes pour un split propre et un bordereau clair.', [
        ('La part patient', 'Facturée au comptoir — calculée et affichée en temps réel.', 'Part patient'),
        ('La part organisme', 'Calculée sur la base du conventionnement — part organisme affichée en temps réel.', 'Split automatique'),
        ('Le plafond', 'Le plafond contractuel est affiché sur le ticket — si la consommation de la succursale approche le plafond, le message apparaît en temps réel.', 'Plafond affiché'),
        ('Le bordereau', 'Bordereau mensuel PDF et Excel — sans avoir à reconstituer les tickets à la main.', 'Bordereau mensuel'),
    ], 'bande--3'),
    table('Tiers-payant au chiffre', [
        ('Split automatique', 'Part patient + part organisme — calculé à chaque encaissement.<small>Split automatique.</small>'),
        ('Plafonds', 'Plafond contractuel affiché sur le ticket.<small>Plafonds.</small>'),
        ('Bordereau mensuel', 'PDF et Excel — sans reconstitution manuelle des tickets.<small>PDF · Excel.</small>'),
        ('Conventions', 'ONG, mines, banques, mutuelles — taux et plafonds configurés.<small>Conventions.</small>'),
        ('30 jours d’essai gratuit', 'Testez le tiers-payant sur votre propre caisse.<small>Aucun frais caché.</small>'),
    ], 'bande--2'),
    fin('Tiers-payant & Assurances,<br><i>en 1 clic.</i>',
        'La chaîne qui fait le split en 1 clic — et remplit le bordereau mensuel en 10 minutes — gagne plus d’argent.',
        [('./branche-entreprise.html', 'Branche', 'Branche Entreprise'),
         ('./gouvernance-ohada.html', 'Fonctionnalité', 'Gouvernance & OHADA'),
         ('../faq.html', 'Questions', 'Ce qu’on nous demande')]),
]

# ── Feature: Gouvernance & OHADA ────────────────────────────────────────────
F_GOUVERNANCE = [
    hero('Branche Entreprise · Gouvernance',
         'La gouvernance<br><i>qui empêche la fraude.</i>',
         '5 rôles RBAC + PIN superviseur, journal SHA-256, inventaire à l’aveugle et comptabilité SYSCOHADA équilibrée — la gouvernance de niveau bancaire.',
         FIL_BRANCHE.format(hub='branche-entreprise', hub_label='Branche entreprise', page='Gouvernance & OHADA')),
    prose('La sécurité de niveau bancaire', [
        'Le propriétaire absent d’une succursale est un risque de vol. <strong>La branche Entreprise</strong> a été conçue pour rendre ce risque improbable : chaque annulation de ticket, chaque remise exceptionnelle et chaque suppression de ligne exige un <strong>PIN superviseur</strong> et est scellée dans un <strong>journal cryptographiquement chaîné SHA-256</strong>.',
        '<strong>Inventaire à l’aveugle</strong> : le comptage physique se fait sans afficher les montants théoriques — impossible d’tricher. <strong>Clôture aveugle</strong> : la clôture se fait sans afficher le total attendu — impossible d’ajuster la différence.',
        '<strong>Comptabilité SYSCOHADA</strong> : journaux équilibrés (débit = crédit) générés automatiquement — export CSV prêt pour le cabinet comptable ou le DAF. <strong>Hash SHA-256</strong> — le journal ne peut pas être modifié après coup.',
    ], 'bande--2'),
    gestes('Les quatre gestes de la gouvernance',
        'Quatre gestes, un seul résultat : l’entreprise protégée.', [
        ('RBAC', '5 rôles : Caissier, Magasinier, Pharmacien-Chef, Comptable, Direction PDG — droits strictement attribués.', '5 rôles'),
        ('Le PIN', 'Chaque suppression de ligne ou annulation de ticket exige un PIN superviseur.', 'PIN superviseur'),
        ('Le journal', 'Chaque action scellée cryptographiquement (SHA-256) — jamais modifiable.', 'Journal SHA-256'),
        ('L’inventaire', 'Comptage physique sans afficher les montants théoriques — aucun risque de triche.', 'Inventaire aveugle'),
    ], 'bande--3'),
    table('Gouvernance & OHADA au chiffre', [
        ('5 rôles RBAC', 'Caissier, Magasinier, Pharmacien-Chef, Comptable, Direction PDG.<small>5 rôles.</small>'),
        ('PIN superviseur', 'Chaque annulation/remise/suppression exige un PIN — validé par le superviseur.<small>PIN superviseur.</small>'),
        ('SHA-256', 'Journal chaîné cryptographiquement — impossible à falsifier.<small>SHA-256.</small>'),
        ('SYSCOHADA', 'Journaux équilibrés (débit = crédit) — export CSV prêt pour le cabinet comptable.<small>SYSCOHADA.</small>'),
        ('30 jours d’essai gratuit', 'Testez la gouvernance sur votre propre caisse.<small>Aucun frais caché.</small>'),
    ], 'bande--2'),
    fin('Gouvernance & OHADA,<br><i>la sécurité bancaire.</i>',
        'La chaîne qui scelle chaque action — et donne au DAF la traçabilité qu’il mérite.',
        [('./branche-entreprise.html', 'Branche', 'Branche Entreprise'),
         ('./tiers-payant-assurances.html', 'Fonctionnalité', 'Tiers-payant & Assurances'),
         ('../faq.html', 'Questions', 'Ce qu’on nous demande')]),
]

# ── Feature: Licence Propriétaire ────────────────────────────────────────────
F_LICENCE = [
    hero('Branche Propriétaire · Licence',
         'La licence à<br><i>vos conditions.</i>',
         '20,99 $ par pharmacie + 9,00 $ par nouvelle pharmacie — ou 15,99 $ + 7,00 $ avec l’offre partenaires. 30 jours d’essai gratuit, aucune carte requise.',
         FIL_BRANCHE.format(hub='branche-proprietaire', hub_label='Branche propriétaire', page='Licence Propriétaire')),
    prose('La formule directe', [
        'La licence Propriétaire est la formule directe de PharmaCaisse — sans abonnement, sans formule dégressive et sans frais caché. <strong>20,99 $ pour une pharmacie + 9,00 $ par nouvelle pharmacie</strong> — ou <strong>15,99 $ + 7,00 $</strong> avec l’offre partenaires.',
        '<strong>Propriété de la licence</strong> : vous êtes propriétaire de la licence, pas utilisateur d’un service. Vous gardez vos données, vos droits d’accès et votre prix.',
        '<strong>Sans plafond</strong> : aucune dépendance à un service externe. La licence suit le rythme de la branche que vous utilisez — pas un seuil caché.',
    ], 'bande--2'),
    gestes('Les quatre gestes de la licence',
        'Quatre règles, une formule simple.', [
        ('Le tarif', '20,99 $ par pharmacie — ou 15,99 $ avec l’offre partenaires.', '20,99 $ / 15,99 $'),
        ('La pharmacie suppl.', '+9,00 $ par nouvelle pharmacie — ou +7,00 $ avec l’offre partenaires.', '+9,00 $ ou +7,00 $'),
        ('L’essai', '30 jours d’essai gratuit — testez sur votre propre caisse, avant toute inscription.', 'Essai 30 jours'),
        ('La proprié.', 'Propriété de la licence : vous gardez vos données, vos droits d’accès et votre prix.', 'Propriété'),
    ], 'bande--3'),
    table('Licence Propriétaire au chiffre', [
        ('1 pharmacie', '20,99 $ / pharmacie — 15,99 $ avec l’offre partenaires.<small>Directe.</small>'),
        ('+1 pharmacie', '+9,00 $ / nouvelle pharmacie — +7,00 $ avec l’offre partenaires.<small>Supplémentaire.</small>'),
        ('Essai', '30 jours d’essai gratuit — aucune carte requise pour le test.<small>Essai gratuit.</small>'),
        ('Propriété', 'Vous êtes propriétaire de la licence — pas utilisateur d’un service.<small>Propriété.</small>'),
        ('Sans plafond', 'Aucune dépendance externe — la licence suit le rythme réel de la branche.<small>Sans plafond.</small>'),
    ], 'bande--2'),
    fin('Licence Propriétaire,<br><i>à vos conditions.</i>',
        'Le propriétaire de pharmacie qui choisit la licence Propriétaire paie pour son propre rythme. 30 jours d’essai gratuit.',
        [('./branche-proprietaire.html', 'Branche', 'Branche propriétaire'),
         ('./deployement-multi-pharmacies.html', 'Fonctionnalité', 'Déploiement multi-pharmacies'),
         ('../faq.html', 'Questions', 'Ce qu’on nous demande')]),
]

# ── Feature: Déploiement multi-pharmacies ────────────────────────────────────
F_DEPLOIEMENT = [
    hero('Branche Propriétaire · Déploiement',
         'Déployez partout,<br><i>simplement.</i>',
         'Acheter, implanter et suivre vos pharmacies, pharmacie après pharmacie — avec un seul compte propriétaire et un tarif au site.',
         FIL_BRANCHE.format(hub='branche-proprietaire', hub_label='Branche propriétaire', page='Déploiement multi-pharmacies')),
    prose('Le déploiement par site', [
        'Le propriétaire qui a 5 pharmacies n’a pas besoin de 5 abonnements séparés. <strong>La branche Propriétaire</strong> est conçue pour suivre le rythme réel de chaque site — <strong>+9,00 $ par nouvelle pharmacie</strong> (ou <strong>+7,00 $</strong> avec l’offre partenaires) — avec <strong>un seul compte propriétaire</strong>.',
        '<strong>Installation en quelques minutes</strong> : chaque nouvelle pharmacie provient du déploiement initial — 100 % hors-ligne, aucune dépendance externe, aucune installation compliquée.',
        '<strong>Sans abonnement caché</strong> : chaque site est facturé séparément — le propriétaire paie pour les pharmacies qu’il a réellement — pas pour les pharmacies qui n’existent pas encore.',
    ], 'bande--2'),
    gestes('Les quatre gestes du déploiement',
        'Quatre gestes, du déploiement initial au suivi.', [
        ('L’achat', '1 pharmacie — 20,99 $ (ou 15,99 $ avec partenaires) — puis +9,00 $ / pharmacie supplémentaire.', 'Achat'),
        ('L’implantation', 'Installation en quelques minutes — 100 % hors-ligne, aucune dépendance externe.', 'Implantation'),
        ('Le suivi', 'Un seul compte propriétaire — chaque site vu en temps réel, avec ses alertes et ses stocks.', 'Suivi'),
        ('La facturation', 'Chaque site est facturé séparément — le propriétaire paie pour son propre rythme.', 'Facturation séparée'),
    ], 'bande--3'),
    table('Déploiement au chiffre', [
        ('+9,00 $ / pharmacie', 'Nouvelle pharmacie — ou +7,00 $ avec l’offre partenaires.<small>+9,00 $ ou +7,00 $.</small>'),
        ('1 compte propriétaire', 'Un seul compte — tous les sites — suivi simple.<small>Un compte.</small>'),
        ('Installation simple', 'Installation en quelques minutes — sans installation compliquée ni formation.<small>Installation simple.</small>'),
        ('Sans abonnement caché', 'Chaque site est facturé séparément — pas de formule dégressive cachée.<small>Sans abonnement caché.</small>'),
        ('30 jours d’essai gratuit', 'Testez le déploiement sur votre propre caisse.<small>Aucun frais caché.</small>'),
    ], 'bande--2'),
    fin('Déploiement multi-pharmacies,<br><i>à votre rythme.</i>',
        'Le propriétaire qui déploie en 1 clic — et qui paie pour son propre rythme — gagne du temps. 30 jours d’essai gratuit.',
        [('./licence-proprietaire.html', 'Fonctionnalité', 'Licence Propriétaire'),
         ('./branche-proprietaire.html', 'Branche', 'Branche propriétaire'),
         ('../faq.html', 'Questions', 'Ce qu’on nous demande')]),
]

# ── enregistrement des pages ─────────────────────────────────────────────────
# (slug, titre, desc, hero, sections, offers)
EPAGES = pages_terminal + pages_proprio + pages_entreprise
EPAGES += [
    ('caisse-ultra-rapide',
     'Caisse ultra-rapide · PharmaCaisse POS',
     'Caisse ultra-rapide : double scan code-barres, autocomplétion dès 2 lettres, rendu monnaie automatique, 17 devises — 30 jours d’essai gratuit.',
     F_CAISSE[0], F_CAISSE[1:], None),
    ('stock-et-bons-de-commande',
     'Stock FEFO & Bons QR · PharmaCaisse POS',
     'Stock FEFO, bons de commande PDF WhatsApp et réception par scan QR Code — le stock d’une pharmacie sans Excel ni cahier.',
     F_STOCK[0], F_STOCK[1:], None),
    ('facture-dgi-rapports',
     'Facture DGI & Rapports PDF · PharmaCaisse POS',
     'Facture normalisée DGI en 1 clic, rapport PDF WhatsApp et clôture de caisse en 1 clic — sans aucun module tiers.',
     F_DGI[0], F_DGI[1:], None),
    ('tableau-de-bord',
     'Tableau de bord & Fidélité · PharmaCaisse POS',
     'Chiffre d’affaires temps réel, marges nettes, Top 5 médicaments, alertes péremption, fidélité patients — tout en 1 écran.',
     F_DASHBOARD[0], F_DASHBOARD[1:], None),
    ('formation-integree',
     'Formation intégrée · PharmaCaisse POS',
     '24 exercices pratiques intégrés sur données d’essai — une équipe opérationnelle en 1 après-midi.',
     F_FORMATION[0], F_FORMATION[1:], None),
    ('tour-de-controle',
     'Tour de contrôle multi-sites · PharmaCaisse Enterprise',
     'Supervision centrale des 5 sites inclus : chiffre d’affaires consolidé, marges nettes, stocks, fraîcheur de connexion — temps réel.',
     F_TOUR[0], F_TOUR[1:], None),
    ('depot-central-transferts',
     'Dépôt central & Transferts QR · PharmaCaisse Enterprise',
     'Bons de transfert PDF + QR Code, réception en 1 clic, FEFO — le dépôt qui distribue bien.',
     F_DEPOT[0], F_DEPOT[1:], None),
    ('tiers-payant-assurances',
     'Tiers-payant & Assurances · PharmaCaisse Enterprise',
     'Patients + assureurs : split part patient / part organisme, plafonds, bordereaux mensuels PDF & Excel — split automatique au comptoir.',
     F_TIERS[0], F_TIERS[1:], None),
    ('gouvernance-ohada',
     'Gouvernance & OHADA · PharmaCaisse Enterprise',
     'RBAC 5 rôles, PIN superviseur, journal SHA-256, inventaire aveugle, comptabilité SYSCOHADA équilibrée — la gouvernance bancaire.',
     F_GOUVERNANCE[0], F_GOUVERNANCE[1:], None),
    ('licence-proprietaire',
     'Licence Propriétaire · PharmaCaisse POS',
     '20,99 $ par pharmacie + 9,00 $ par nouvelle pharmacie — ou 15,99 $ + 7,00 $ avec l’offre partenaires. 30 jours d’essai gratuit.',
     F_LICENCE[0], F_LICENCE[1:], None),
    ('deployement-multi-pharmacies',
     'Déploiement multi-pharmacies · PharmaCaisse POS',
     '+9,00 $ par nouvelle pharmacie (ou 7,00 $ avec partenaires) — un seul compte propriétaire, installation simple.',
     F_DEPLOIEMENT[0], F_DEPLOIEMENT[1:], None),
]


for slug, titre, desc, hero_html, sections, offers in EPAGES:
    h_html = hero_html + ''.join(sections)
    # le hero est déjà rendu ; on ne reconstruit pas l'ordre, mais on stocke hero_html en section
    p, taille = ecrire(slug, titre, desc, '', [hero_html] + sections, offers)
    print(f'écrite : pharmacaisse/{slug}.html  ·  {taille//1024} Ko')
