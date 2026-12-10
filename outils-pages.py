#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère les pages de contenu de PharmaCaisse POS.
Réutilise les classes existantes de assets/css/site.css — aucune feuille nouvelle.
Chaque page : une intention de recherche, un titre unique, une description unique,
des données structurées Article, un chemin vers le téléchargement.
"""
import pathlib

SITE = pathlib.Path('.')
CSS = 'assets/css/site.css?v=7b2f821e'

TETE = '''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://montherik.com/pharmacaisse/{slug}.html">>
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
        <a class="barre__lien" href="../#entreprise">Notre entreprise</a>
        <a class="barre__lien" href="../#creations">Nos créations</a>
        <a class="barre__lien" href="../pharmacaisse/">PharmaCaisse POS</a>
        <a class="barre__lien" href="https://montherik.com/contact.html">Contact</a>
  </nav>
  <a class="barre__appel" href="https://montherik.com/contact.html">Nous écrire <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 5.5l6.5 6.5-6.5 6.5"/></svg></a>
  <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false"><i></i><i></i></button>
</header>

<div class="panneau">
  <a href="../#entreprise">Notre entreprise<small>Qui nous sommes</small></a>
  <a href="../#creations">Nos créations<small>PharmaCaisse POS · D.D- Spirity</small></a>
  <a href="../pharmacaisse/">PharmaCaisse POS<small>Le terminal de vente</small></a>
  <a href="../telecharger.html">Télécharger<small>Windows et Android</small></a>
  <a href="https://montherik.com/contact.html">Contact<small>Commencer un échange</small></a>
  <div class="panneau__pied">Kinshasa, République démocratique du Congo<br>WhatsApp +243 983 009 563<br>Heure de l'atelier : <span data-heure>—</span></div>
</div>
'''

PIED = '''
<footer class="pied">
  <div class="pied__inner">
    <span>© <span id="annee">2026</span> Montherik Software · Kinshasa, RDC</span>
    <span class="pied__liens">
      <a href="../telecharger.html">Télécharger PharmaCaisse POS</a>
      <a href="../telecharger.html">Télécharger D.D- Spirity</a>
      <a href="../partenaires/">Nos partenaires</a>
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


def hero(etiquette, dit, chapo, bande='bande--1'):
    return f'''
<section class="section {bande}" style="padding-top:calc(var(--barre) + clamp(24px,4vw,52px))">
  <div class="section__page">
    <div class="deux" style="grid-template-columns:minmax(0,1fr)">
      <div class="phare" data-ligne>
        <div class="phare__filet"></div>
        <span class="etiquette" style="margin-bottom:14px">{etiquette}</span>
        <h1 class="phare__dit">{dit}</h1>
      </div>
      <p class="chapo" data-monter>{chapo}</p>
    </div>
  </div>
</section>
'''


def prose(titre, paragraphs, bande='bande--2'):
    corps = '\n'.join(f'        <p>{p}</p>' for p in paragraphs)
    return f'''
<section class="section {bande}">
  <div class="section__page">
    <div class="deux" style="align-items:start">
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
        items.append(f'''      <div class="geste" data-monter data-rang="{rang % 3}"><span class="geste__n" aria-hidden="true">·</span>
        <h3>{t}</h3>
        <p>{p}</p>
        <div class="geste__note">{note}</div>
      </div>''')
    return f'''
<section class="section {bande}">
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


def table(nom, lignes, bande='bande--2'):
    rows = '\n'.join(f'''        <div class="coord__ligne"><dt>{a}</dt><dd>{b}</dd></div>''' for a, b in lignes)
    return f'''
<section class="section {bande}">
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
    <p style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap">
      <a class="bouton bouton--plein" href="../telecharger.html">Télécharger PharmaCaisse POS</a>
      <a class="bouton bouton--blanc" href="https://montherik.com/contact.html">Poser une question</a>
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


def ecrire(slug, titre, desc, sections):
    ld = dict(CDC)
    ld["@context"] = "https://schema.org"
    ld["name"] = titre
    ld["description"] = desc
    ld["url"] = f"https://montherik.com/pharmacaisse/{slug}.html"
    import json
    h = TETE.format(titre=titre, desc=desc, slug=slug, css=CSS,
                    jsonld=json.dumps(ld, ensure_ascii=False, indent=2)) + ''.join(sections) + PIED
    p = SITE / 'pharmacaisse' / f'{slug}.html'
    p.write_text(h, encoding='utf-8')
    return p, len(h)


# ═══════════════════════════════════════════════════════════════════════════
#  PAGE 1 — Gérer les péremptions sans Excel
# ═══════════════════════════════════════════════════════════════════════════
P1 = [
    hero("Péremptions · PharmaCaisse POS",
         'Une boîte périmée<br><i>est une perte déjà faite.</i>',
         "Le médicament qui expire ne se contente pas de coûter son prix d'achat : il a occupé un "
         "rayon, immobilisé de l'argent, et il faudra le porter à la main jusqu'à la poubelle. "
         "Voici comment une pharmacie arrête de perdre sur les dates — méthode d'abord, logiciel ensuite."),

    prose("Le vrai mécanisme de la perte",
          ["Presque aucun pharmacien ne perd de l'argent parce qu'il ignore qu'un médicament périme. "
           "Il perd de l'argent parce que l'information existe quelque part, mais n'est pas là où la "
           "décision se prend.",
           "La date figure sur la boîte, dans le rayon. Elle figure aussi dans le cahier d'entrée, "
           "écrite à la main le jour de l'arrivée. Et souvent dans un fichier Excel, tenu par une "
           "seule personne, sur un seul ordinateur, mis à jour quand il y a du temps. Trois endroits, "
           "trois formats, aucune conversation entre eux.",
           "Alors la perte ne vient pas d'un oubli : elle vient d'un calcul que personne ne fait "
           "jamais — <strong>quelle boîte, dans quel rayon, expire avant quelle autre</strong>. Ce "
           "calcul, un tableur peut le faire, mais uniquement si quelqu'un a saisi la date, à la main, "
           "pour chaque boîte, chaque jour. Dans une officine qui reçoit, vend et rend la monnaie du "
           "matin au soir, ce quelqu'un n'existe pas.",
           "Le médicament périmé est donc la conséquence mécanique d'une organisation, pas d'une "
           "négligence. C'est pour cela qu'aucune campagne de rappel ne le règle durablement : il "
           "faut changer l'endroit où la date se décide."]),

    gestes("La règle qui règle presque tout : FEFO",
           "FEFO — <i>first expired, first out</i> : ce n'est pas la boîte la plus ancienne qui sort "
           "en premier, c'est celle qui périme le plus tôt. La nuance est décisive : un produit reçu "
           "hier peut expirer avant un produit reçu il y a six mois.",
           [("À la réception",
             "Chaque ligne du bon d'entrée porte sa date de péremption. Pas sur la facture du "
             "fournisseur : dans le stock, sur le lot lui-même.",
             "un lot = une date"),
            ("À la vente",
             "C'est le logiciel qui choisit le lot, pas la vendeuse. Si la vente sortait la boîte la "
             "plus proche sur le rayon, le mauvais lot resterait au fond.",
             "le choix se fait tout seul"),
            ("Au contrôle",
             "Ce qui expire dans trois mois doit être une liste chiffrée, pas une inquiétude. Une "
             "liste qui se sort en une commande, au moment du réassort.",
             "chiffrer pour décider"),
            ("Au retrait",
             "Une boîte périmée ne doit pas pouvoir être vendue, même par erreur, même par une "
             "vendeuse pressée, même si le client la réclame.",
             "le blocage, pas la consigne",)]),

    prose("Ce qu'un tableur ne fait pas",
          ["Il faut être juste avec Excel : un bon tableur est un excellent outil de calcul. Le "
           "problème n'est pas le calcul, c'est le moment où il se fait et la personne qui le fait.",
           "Un tableur ne connaît pas la vente. Il ne sait pas qu'il vient de sortir deux boîtes de "
           "Doliprane du rayon, donc il ne peut pas décrémenter le bon lot. Il faut qu'une personne "
           "retourne le saisir, et c'est là que tout se défait : le soir, on saisit mal, on oublie, "
           "on reporte.",
           "Un tableur ne connaît pas non plus le prix d'achat réel de chaque lot. Sans lui, la "
           "valeur de ce qui va expirer reste une impression. Et une impression ne se met pas dans "
           "une décision d'achat.",
           "Enfin — et c'est ce que les pharmacies découvrent trop tard — un fichier unique sur un "
           "seul poste dépend d'une personne qui peut être absente, d'un ordinateur qui peut tomber "
           "en panne, et d'une sauvegarde que personne n'a jamais vérifiée."]),

    table("Ce que PharmaCaisse POS fait, précisément", [
        ("Le lot et sa date",
         "Chaque boîte du stock porte son lot et sa date de péremption, saisis à l'arrivée. "
         "<small>Le stock n'est plus un nombre : c'est une collection de lots datés.</small>"),
        ("Le choix du lot à la vente",
         "À l'encaissement, le logiciel décrémente le lot dont la péremption est la plus proche — "
         "FEFO, automatique et invisible.<small>La vendeuse vend ; le logiciel choisit.</small>"),
        ("Le blocage à la caisse",
         "Une boîte périmée est refusée : la vente est bloquée, avec le motif affiché."
         "<small>La sécurité ne dépend pas de la vigilance de l'opératrice.</small>"),
        ("Ce qui expire dans trois mois",
         "La liste est chiffrée, en quantité et en valeur, sortable avant de passer commande."
         "<small>C'est la seule liste qui évite une perte avant qu'elle existe.</small>"),
        ("Le rappel fabricant",
         "Un lot rappelé se retrouve en une recherche, et se retire partout où il est."
         "<small>Utile le jour — rare — où un laboratoire rappelle.</small>"),
        ("Sans internet",
         "Tout ce contrôle fonctionne hors ligne. Rien n'est délégué à un serveur distant."
         "<small>Une coupure de connexion n'arrête pas la caisse.</small>"),
    ]),

    prose("Les trois décisions qui précèdent le logiciel",
          ["Aucun outil ne fonctionne tout seul. Trois décisions de procédure doivent être prises "
           "par la pharmacie, avant ou en même temps.",
           "<strong>Premièrement, refuser un lot sans date lisible.</strong> C'est le point le plus "
           "efficace et le moins coûteux. Un carton qui arrive avec des dates effacées ou "
           "incomplètes n'entre pas dans le stock — il repart, ou il est refusé à la livraison. Cela "
           "s'applique à tout le monde, y compris au grossiste avec qui on travaille depuis dix ans.",
           "<strong>Deuxièmement, nommer une personne pour la liste des trois mois.</strong> Pas "
           "pour la calculer — le logiciel la calcule — mais pour décider : vendre en promotion, "
           "renvoyer au fournisseur quand le contrat le permet, ou acter la perte et la retirer du "
           "rayon. Une liste que personne ne lit ne vaut rien.",
           "<strong>Troisièmement, ne jamais sortir une boîte du rayon sans passer par la caisse.</strong> "
           "Un médicament donné à un membre du personnel, une boîte rendue au fournisseur, un "
           "échantillon : tout cela doit être une sortie de stock datée. Sinon les lots ne "
           "correspondent plus à la réalité, et tout le contrôle des dates devient un exercice "
           "théorique."]),

    fin("La date se décide<br><i>au moment de la vente.</i>",
        "Voyez la liste des trois mois sur vos propres données. Le logiciel s'installe sous Windows "
        "et sur téléphone Android, et il fonctionne sans connexion.",
        [("index.html", "Le produit", "PharmaCaisse POS, écran par écran"),
         ("francs-et-dollars.html", "Autre sujet", "Encaisser en francs et en dollars"),
         ("sans-internet.html", "Autre sujet", "Travailler sans internet")]),
]

# ═══════════════════════════════════════════════════════════════════════════
#  PAGE 2 — Francs et dollars
# ═══════════════════════════════════════════════════════════════════════════
P2 = [
    hero("Devises · PharmaCaisse POS",
         'Le comptoir paie en deux monnaies.<br><i>Le logiciel en tient dix-sept.</i>',
         "À Kinshasa, une journée de caisse se règle en francs congolais et en dollars. Mais une "
         "officine reçoit aussi d'autres devises, et c'est là que les cahiers et les tableurs "
         "lâchent. PharmaCaisse POS gère <strong>dix-sept devises</strong>, avec les taux saisis "
         "par la pharmacie elle-même."),

    prose("Deux monnaies au comptoir, dix-sept dans le logiciel",
          ["Il faut distinguer deux choses, parce que les confondre est la source de la plupart des "
           "erreurs de caisse.",
           "<strong>Ce que le client utilise</strong> se résume souvent à deux monnaies : le franc "
           "congolais et le dollar américain. C'est ce qui circule dans la rue, ce que les prix "
           "affichent, ce que le tiroir contient.",
           "<strong>Ce qu'une pharmacie finit par encaisser</strong> est plus large. Un client qui "
           "rentre de voyage, un fonctionnaire payé en devises, un expatrié, un transporteur "
           "transfrontalier : chacun arrive avec ses billets. Refuser la vente parce que la monnaie "
           "n'est pas prévue au logiciel n'est pas une option commerciale raisonnable — et la "
           "vendeuse n'a alors qu'un cahier pour noter ce qu'elle a accepté.",
           "C'est précisément là que le compte se perd. Une devise acceptée mais non enregistrée "
           "existe physiquement dans le tiroir et nulle part dans les chiffres. Le soir, l'écart ne "
           "s'explique pas : il n'est pas faux, il est incomplet.",
           "PharmaCaisse POS gère <strong>dix-sept devises</strong> simultanément. Chacune a son taux, "
           "saisi par l'officine. Le franc congolais et le dollar restent les plus utilisés — ce sont "
           "les autres qui faisaient défaut."]),

    gestes("Les quatre moments où une caisse se trompe",
           "Chacun de ces moments a une cause précise. Une caisse juste est une caisse qui a réponse "
           "à ces quatre-là, dans l'ordre où ils arrivent.",
           [("Le prix",
             "Le prix est libellé dans une devise. Si la vendeuse doit convertir de tête pour un "
             "client qui paie autrement, qui garantit qu'elle applique le bon taux ?",
             "un taux par devise, appliqué une fois"),
            ("Le paiement",
             "Le client peut payer en francs, en dollars, ou en plusieurs devises à la fois. Le "
             "logiciel doit composer le paiement sans que la vendeuse fasse l'arithmétique.",
             "composer, pas convertir de tête"),
            ("La monnaie",
             "Rendre la monnaie peut se faire en billets, en pièces, ou dans une autre devise. Il "
             "faut savoir ce qu'il y a réellement dans le tiroir.",
             "billets et pièces, dans chaque devise"),
            ("Le soir",
             "Le comptage doit séparer les devises et donner un écart par devise. Un total global ne "
             "dit pas d'où vient l'erreur.",
             "un comptage par devise",)]),

    table("Ce que PharmaCaisse POS fait, précisément", [
        ("Dix-sept devises",
         "Le logiciel gère dix-sept devises en parallèle, dont le franc congolais et le dollar "
         "américain.<small>Une devise acceptée au comptoir est une devise enregistrée dans la "
         "caisse.</small>"),
        ("Les taux, saisis par l'officine",
         "Chaque devise a son taux, décidé et saisi par la pharmacie — pas téléchargé d'une source "
         "extérieure.<small>Le taux du jour s'applique à toutes les opérations de la journée.</small>"),
        ("Le paiement mixte",
         "Une vente peut être réglée en plusieurs devises à la fois. La monnaie à rendre s'affiche "
         "dans la devise choisie.<small>La vendeuse n'a pas à convertir à la main.</small>"),
        ("Billets et pièces",
         "Le rendu de monnaie tient compte des billets et des pièces, pas seulement du montant "
         "théorique.<small>On ne promet pas une coupure qui n'existe pas dans le tiroir.</small>"),
        ("Le comptage du soir",
         "Le tiroir se compte devise par devise. L'écart se lit par devise, séparément."
         "<small>Un écart de 5 $ n'est pas un écart de 14 000 FC, et ce n'est pas non plus un écart "
         "en euros.</small>"),
        ("Le ticket",
         "Le reçu sort sur imprimante thermique 58 ou 80 mm, avec le détail du paiement et de la "
         "devise.<small>Le client repart avec une trace lisible.</small>"),
        ("Hors ligne",
         "Les taux saisis restent en vigueur même sans connexion. Aucun taux n'est demandé à un "
         "serveur.<small>Une coupure d'internet ne change ni les prix ni les devises acceptées.</small>"),
    ]),

    prose("Pourquoi les taux sont saisis, et jamais téléchargés",
          ["PharmaCaisse POS ne fixe pas les taux à votre place et ne les télécharge pas d'une "
           "source extérieure. C'est un choix, et il mérite d'être expliqué — surtout avec dix-sept "
           "devises.",
           "D'abord parce qu'il n'existe pas de taux officiel unique pour l'encaissement de détail : "
           "le taux accepté au comptoir est une décision commerciale de la pharmacie, pas une donnée "
           "publique. Deux officines de la même avenue ne pratiquent pas le même taux, et c'est "
           "leur droit.",
           "Ensuite parce qu'un taux téléchargé automatiquement deviendrait faux dès la coupure de "
           "connexion — et la caisse doit pouvoir fonctionner sans internet toute la journée.",
           "Enfin parce qu'une erreur de taux se propage à toutes les ventes d'une journée. Une "
           "saisie unique, consciente et visible vaut mieux qu'une mise à jour silencieuse que "
           "personne ne contrôle.",
           "Concrètement : la pharmacie décide de ses taux, les saisit une fois, et toute l'équipe "
           "travaille avec les mêmes. Avec dix-sept devises, cette saisie centralisée n'est pas un "
           "confort : c'est ce qui empêche deux vendeuses d'appliquer deux taux différents le même "
           "jour."]),

    prose("Deux précautions, avec dix-sept devises",
          ["Plus il y a de devises, plus la question n'est pas « combien » mais « lesquelles ». "
           "Deux précautions évitent de transformer une qualité en complication.",
           "<strong>Premièrement, n'activer que ce que le tiroir peut réellement rendre.</strong> "
           "Accepter une devise qu'on ne pourra pas rendre oblige à un calcul croisé au comptoir — "
           "exactement ce que le logiciel devait supprimer. Une devise s'active quand la pharmacie "
           "peut l'encaisser et rendre la monnaie.",
           "<strong>Deuxièmement, écrire le taux quelque part de visible.</strong> Un taux saisi "
           "dans le logiciel et affiché au comptoir évite la discussion du client qui a un autre "
           "chiffre en tête. La transparence coûte moins cher que le débat."]),

    fin("Le tiroir se compte<br><i>devise par devise.</i>",
        "Dix-sept devises, des taux que vous décidez, et la monnaie rendue en billets et en pièces. "
        "Le logiciel tourne sous Windows et sur téléphone Android, sans connexion.",
        [("index.html", "Le produit", "PharmaCaisse POS, écran par écran"),
         ("gerer-les-peremptions.html", "Autre sujet", "Gérer les péremptions"),
         ("sans-internet.html", "Autre sujet", "Travailler sans internet")]),
]

# ═══════════════════════════════════════════════════════════════════════════
#  PAGE 3 — Sans internet
# ═══════════════════════════════════════════════════════════════════════════
P3 = [
    hero("Hors ligne · PharmaCaisse POS",
         'Une caisse qui fonctionne<br><i>quand la connexion ne tient pas.</i>',
         "La connexion de Kinshasa n'est pas toujours là. Ni à 9 h quand la file attend, ni à "
         "17 h quand on veut clôturer. Une caisse qui dépend du réseau est une caisse qui s'arrête "
         "au pire moment — voici comment on fait autrement."),

    prose("Le jour où le réseau tombe",
          ["Un logiciel de caisse connecté fonctionne à merveille tant que la connexion fonctionne. "
           "Le matin, tout va bien : on bipe, on encaisse, les prix se chargent, les stocks se "
           "mettent à jour sur un serveur quelque part.",
           "Puis la connexion tombe. La page ne se charge plus, ou plus complètement. La file ne "
           "s'arrête pas pour autant. Que fait la vendeuse ? Deux possibilités, toutes deux "
           "mauvaises : elle arrête la caisse et le comptoir se vide — ou elle encaisse sur un "
           "cahier, et la journée entière devra être ressaisie le soir, de mémoire.",
           "Ce scénario n'est pas une situation d'urgence exceptionnelle. C'est un mardi ordinaire "
           "dans une ville où la connexion est un service variable, facturé au volume, et parfois "
           "coupée.",
           "Ce qui compte, ce n'est donc pas la vitesse de la connexion. C'est ce que le logiciel "
           "sait faire quand il n'y en a pas."]),

    gestes("Ce qui doit être sur la machine, et pas ailleurs",
           "La règle est simple : tout ce dont la vente a besoin doit être déjà là. Ce qui n'est "
           "pas là ne peut pas être demandé au moment où il faut.",
           [("Le catalogue",
             "Les médicaments, leurs prix, leurs codes-barres, leurs lots. Sur la machine, "
             "pas sur un serveur.",
             "chercher sans réseau"),
            ("Le prix et le stock",
             "Le prix affiché et le stock disponible se lisent localement. Aucune question posée "
             "à l'extérieur.",
             "répondre en une seconde"),
            ("La vente elle-même",
             "Une vente doit pouvoir se terminer, se valider et sortir son ticket sans qu'aucune "
             "donnée n'ait quitté l'appareil.",
             "encaisser jusqu'au bout"),
            ("La sauvegarde",
             "Ce qui est écrit reste écrit : coupure de courant, redémarrage, onduleur qui "
             "faiblit. Les données survivent.",
             "la panne n'efface rien",)]),

    prose("Pourquoi le choix a été fait ainsi",
          ["PharmaCaisse POS n'envoie rien à un serveur qui pourrait manquer. Ce n'est pas une "
           "limite technique : c'est une décision de conception, prise à cause du comptoir, pas du "
           "bureau.",
           "Un logiciel qui dépend d'un serveur dépend aussi de trois choses qui ne sont pas sous "
           "votre contrôle : la connexion, la disponibilité du serveur, et le paiement d'un "
           "abonnement d'hébergement. Trois points de panne pour un outil dont le métier est de "
           "ne jamais s'arrêter.",
           "Le corollaire est important, et il faut le dire : <strong>rien n'est synchronisé "
           "automatiquement dans le nuage</strong>. Les données vivent sur le poste, et c'est à la "
           "pharmacie de les sauvegarder — le logiciel fournit la sauvegarde, il ne la fait pas à "
           "distance.",
           "En échange, la caisse ne tombe pas. Et aucune donnée de vos ventes ne quitte votre "
           "pharmacie."]),

    table("Ce que PharmaCaisse POS fait, précisément", [
        ("Installation",
         "Un installateur Windows, ou une version sans installation à poser sur une clé."
         "<small>Windows 10 et 11. Le même logiciel sur téléphone Android.</small>"),
        ("Encaissement",
         "La vente se fait entièrement sur l'appareil, douchette USB comprise."
         "<small>Aucun aller-retour réseau dans le parcours de vente.</small>"),
        ("Catalogue",
         "Recherche par code-barres, par nom, ou par deux lettres."
         "<small>Registre des AMM — ACOREP intégré, et liste nationale des médicaments essentiels.</small>"),
        ("Sauvegarde",
         "La sauvegarde se fait et se vérifie depuis le poste."
         "<small>À faire sur un support qui survit à l'ordinateur : clé ou disque externe.</small>"),
        ("Poste et téléphone",
         "Le même catalogue sur les deux, avec les mêmes prix."
         "<small>Le téléphone travaille comme le poste, hors ligne aussi.</small>"),
        ("Mise à jour",
         "Le logiciel ne s'arrête pas pour se mettre à jour au milieu d'une vente."
         "<small>La version 4.0.12 est la référence actuelle.</small>"),
    ]),

    prose("Trois précautions qui complètent le hors-ligne",
          ["Le hors-ligne supprime la dépendance au réseau. Il ne supprime pas la dépendance au "
           "matériel — et c'est là que les pharmacies se font surprendre.",
           "<strong>Une sauvegarde qui n'a jamais été restaurée n'est pas une sauvegarde.</strong> "
           "Il faut essayer une fois, pour de vrai, sur un autre ordinateur. Tant que ce n'est pas "
           "fait, on espère ; après l'avoir fait, on sait.",
           "<strong>Le courant est un composant du système.</strong> Un onduleur ne protège pas "
           "seulement l'ordinateur : il protège la vente en cours. Sans lui, une coupure au moment "
           "de l'encaissement peut laisser une vente commencée et non enregistrée.",
           "<strong>Le téléphone doit être traité comme un poste.</strong> S'il sert de caisse, il "
           "contient les données de la caisse, et il doit être sauvegardé comme le poste — pas "
           "laissé dans une poche."]),

    fin("La caisse ne dépend<br><i>que de la caisse.</i>",
        "Installez le poste Windows ou le téléphone Android, puis coupez volontairement votre "
        "connexion et faites une vente. C'est le meilleur essai possible.",
        [("index.html", "Le produit", "PharmaCaisse POS, écran par écran"),
         ("gerer-les-peremptions.html", "Autre sujet", "Gérer les péremptions"),
         ("francs-et-dollars.html", "Autre sujet", "Encaisser en francs et en dollars")]),
]

P4 = [
    hero("Migration · PharmaCaisse POS",
         'Quitter Excel<br><i>sans perdre son stock.</i>',
         "Un tableur n'est pas un mauvais outil : c'est un bon outil au mauvais endroit. La "
         "question n'est donc pas de savoir s'il faut le quitter, mais comment le faire sans "
         "perdre ce qu'il contient — et sans arrêter la pharmacie."),

    prose("Ce qu'Excel fait très bien, et ce qu'il ne peut pas faire",
          ["Commençons par ce qui est vrai : un tableur bien tenu calcule juste, il est gratuit, tout "
           "le monde sait l'ouvrir, et il n'a besoin d'aucun serveur. Beaucoup de pharmacies "
           "tiennent leur stock sur un fichier, et certaines le tiennent remarquablement bien.",
           "Ce qu'un tableur ne peut pas faire, ce n'est pas le calcul : c'est <strong>le lien entre "
           "le calcul et la vente</strong>. Il ne sait pas qu'une boîte vient de sortir du rayon. Il "
           "faut donc qu'une personne retourne le lui dire, après coup, et c'est là que le fichier "
           "commence à s'éloigner de la réalité.",
           "Un fichier ne s'écarte pas d'un coup. Il s'écarte d'une boîte. Puis de dix. Puis il "
           "devient un document historique — la trace de ce que le stock était censé être, pas de ce "
           "qu'il est.",
           "Ce phénomène porte un nom dans toutes les officines : <strong>l'inventaire du "
           "samedi</strong>. On recompte tout, on corrige tout, on repart à zéro. Et trois semaines "
           "plus tard, l'écart est revenu."]),

    gestes("Les cinq signes qui disent qu'il est temps",
           "Il n'y a pas d'âge où un fichier devient mauvais. Il y a des symptômes — et quand trois "
           "d'entre eux sont présents, le tableur coûte plus qu'il ne rapporte.",
           [("Le stock ne tombe plus juste",
             "Même après recomptage, l'écart revient en quelques semaines. C'est le signe que la "
             "saisie manuelle ne suit plus le rythme des ventes.",
             "le symptôme le plus net"),
            ("Une seule personne sait",
             "Si la personne qui tient le fichier est absente — congé, maladie, départ — plus "
             "personne ne sait où en est le stock.",
             "un fichier, une personne"),
            ("Le prix d'achat est perdu",
             "Le stock est compté en boîtes, sans le prix réel de chaque lot. Impossible alors de "
             "savoir ce que vaut ce qui va expirer.",
             "compter ne suffit pas"),
            ("Le fichier a des copies",
             "stock-final.xlsx, stock-final-2.xlsx, stock-corrigé-juin.xlsx. Le vrai fichier n'est "
             "plus identifiable.",
             "le signe le plus avancé"),
            ("Le soir, on ressaisit",
             "Les ventes du jour sont recopiées du cahier vers le tableur. Une heure par jour, "
             "six jours par semaine.",
             "du temps qui ne produit rien",)]),

    prose("La migration, en quatre étapes, sans arrêter la pharmacie",
          ["Ce qui fait échouer les migrations, ce n'est pas la technique : c'est de vouloir tout "
           "faire le même jour. Une pharmacie ne ferme pas pour changer d'outil.",
           "<strong>Étape 1 — le catalogue, pas le stock.</strong> La première chose à entrer, ce "
           "sont les produits : nom, dosage, forme, code-barres, prix de vente. Pas les quantités. "
           "C'est le travail le plus long et le moins risqué, et il se fait sur plusieurs jours.",
           "<strong>Étape 2 — l'inventaire de départ, un rayon à la fois.</strong> On compte le "
           "rayon, on saisit, on recompte le rayon. Un rayon par jour, en dehors des heures "
           "d'affluence. Le stock n'est juste pour un rayon qu'à partir du moment où il a été compté "
           "dans le logiciel.",
           "<strong>Étape 3 — la caisse en parallèle, une semaine.</strong> Le logiciel encaisse, et "
           "le cahier continue en silence. Ce n'est pas pour vérifier le logiciel : c'est pour "
           "rassurer l'équipe. Une vendeuse qui doute de l'outil fait des erreurs qu'elle n'aurait "
           "pas faites.",
           "<strong>Étape 4 — le cahier s'arrête, et personne ne le reprend.</strong> C'est l'étape "
           "la plus importante, et la plus souvent ratée. Un cahier gardé « au cas où » devient en "
           "quelques jours un deuxième registre, et deux registres ne valent pas mieux qu'un."]),

    table("Ce que la migration coûte, et ce qu'elle rapporte", [
        ("Le temps de saisie du catalogue",
         "C'est le seul vrai coût. Il se fait en dehors des heures de vente, et il n'est pas "
         "compressible.<small>Compter plusieurs jours pour une officine de taille moyenne — c'est un "
         "investissement, pas une corvée.</small>"),
        ("Les codes-barres",
         "Un produit sans code-barres se retrouve par son nom ou par deux lettres."
         "<small>Rien n'empêche de démarrer : le catalogue des AMM est déjà là.</small>"),
        ("Ce que l'on cesse de faire",
         "La ressaisie du soir, le recomptage complet du samedi, la reconstitution de la paie et "
         "des heures de mémoire.<small>C'est là que le temps revient.</small>"),
        ("Ce que l'on gagne à la vente",
         "Le stock se déduit tout seul, la monnaie se calcule, le ticket sort."
         "<small>La file avance plus vite, et les erreurs de caisse diminuent.</small>"),
        ("Ce que l'on gagne à l'achat",
         "La liste de ce qui expire dans trois mois, chiffrée en valeur."
         "<small>C'est le seul tableau qui évite une perte avant qu'elle arrive.</small>"),
        ("Ce que l'on ne récupère pas",
         "L'historique complet du tableur, s'il n'est pas exporté proprement avant."
         "<small>À faire avant l'étape 4 : garder une copie du fichier, datée, dans un coin.</small>"),
    ]),

    prose("Ce qu'il faut accepter avant de commencer",
          ["Une migration n'est pas une amélioration immédiate. Les premières semaines demandent plus "
           "d'attention qu'avant, pas moins — et c'est exactement le moment où l'on abandonne.",
           "Il faut aussi accepter que <strong>le logiciel n'ait pas raison tout seul</strong>. Si "
           "l'inventaire de départ a été fait à la va-vite, le logiciel sera faux avec une belle "
           "interface : il ne fera qu'afficher, proprement, une erreur de comptage. Un outil juste "
           "sur des données fausses reste faux.",
           "Enfin, une sauvegarde vérifiée doit exister dès le premier jour. Un tableur qui plante "
           "laisse un fichier abîmé ; un logiciel qui plante sans sauvegarde laisse une pharmacie "
           "sans stock connu du tout."]),

    fin("Le fichier garde le passé.<br><i>La caisse tient le présent.</i>",
        "Le catalogue se saisit à votre rythme, la caisse démarre quand vous décidez, et le cahier "
        "s'arrête quand l'équipe est prête.",
        [("index.html", "Le produit", "PharmaCaisse POS, écran par écran"),
         ("gerer-les-peremptions.html", "Autre sujet", "Gérer les péremptions"),
         ("sans-internet.html", "Autre sujet", "Travailler sans internet")]),
]

P5 = [
    hero("Choisir · PharmaCaisse POS",
         "Un cahier ne tombe jamais en panne.<br><i>C'est son plus grand avantage.</i>",
         "Et c'est aussi ce qui le rend difficile à remplacer. Cette page ne cherche pas à vous "
         "vendre un logiciel : elle pose les questions qui permettent de savoir si vous en avez "
         "besoin — y compris quand la réponse est non."),

    prose("Ce que le cahier gagne, très honnêtement",
          ["Il faut commencer par là, parce que c'est vrai et parce qu'un pharmacien le sait déjà.",
           "<strong>Il ne tombe pas en panne.</strong> Pas de courant, pas de mise à jour, pas de "
           "fichier corrompu, pas de sauvegarde oubliée. Une panne de courant n'efface pas un cahier.",
           "<strong>Il ne demande aucune formation.</strong> N'importe quelle vendeuse sait écrire "
           "une ligne. Un logiciel demande un apprentissage, et cet apprentissage a un coût réel les "
           "premières semaines.",
           "<strong>Il ne coûte rien à l'achat.</strong> C'est un argument qu'on sous-estime quand on "
           "vend un logiciel : pour une petite officine, l'argent d'un logiciel est un argent qui ne "
           "part pas en stock.",
           "<strong>Il ne dépend de personne d'extérieur.</strong> Aucun fournisseur ne peut changer "
           "les conditions, arrêter le produit, ou disparaître.",
           "Une page qui passerait ces quatre lignes sous silence ne serait pas une comparaison : "
           "ce serait une plaidoirie."]),

    gestes("Les quatre questions qui tranchent",
           "Il n'y a pas de bonne réponse universelle. Il y a votre situation, et quatre questions "
           "suffisent presque toujours à savoir de quel côté elle penche.",
           [("Combien de personnes au comptoir ?",
             "Si une seule personne encaisse et connaît son stock par cœur, un cahier suffit "
             "souvent — et un logiciel lui fera d'abord perdre du temps.",
             "une main ou plusieurs"),
            ("Combien de références ?",
             "Quand le stock tient dans la tête, le cahier est un bon outil. Quand il faut chercher "
             "un médicament pendant que la file attend, la question change.",
             "mémoire ou recherche"),
            ("Avez-vous besoin de savoir ce qui expire ?",
             "Si personne ne se pose la question aujourd'hui, le cahier suffit. Si une boîte périmée "
             "vous a déjà coûté de l'argent, c'est le signe.",
             "le vrai déclencheur"),
            ("Qui tiendra le fichier si vous partez ?",
             "Un cahier se transmet à n'importe qui. Un tableur se transmet à celui qui l'a fait. "
             "Cette question décide souvent à elle seule.",
             "transmission ou dépendance",)]),

    table("La comparaison, ligne par ligne", [
        ("Coût de départ",
         "<strong>Le cahier gagne.</strong> Quelques pages et un stylo contre l'achat d'un logiciel."
         "<small>C'est un vrai avantage, pas un faux argument.</small>"),
        ("Panne de courant",
         "<strong>Le cahier gagne.</strong> Aucune panne n'efface une page écrite."
         "<small>Le logiciel demande un onduleur, et le poste doit être sauvegardé.</small>"),
        ("Formation de l'équipe",
         "<strong>Le cahier gagne.</strong> Savoir écrire suffit."
         "<small>Le logiciel demande quelques jours d'adaptation, à prévoir.</small>"),
        ("Justesse du stock",
         "<strong>Le logiciel gagne.</strong> Le stock se déduit à chaque vente, sans ressaisie."
         "<small>Le cahier dépend de la recopie du soir, et la recopie se rate.</small>"),
        ("Dates de péremption",
         "<strong>Le logiciel gagne.</strong> FEFO automatique, boîte périmée bloquée à la caisse, "
         "liste chiffrée des trois mois.<small>Aucun cahier ne calcule un cumul.</small>"),
        ("Comptage du soir",
         "<strong>Le logiciel gagne.</strong> Le tiroir se compte devise par devise, l'écart se lit."
         "<small>Le cahier donne un total, sans dire d'où vient l'écart.</small>"),
        ("Plusieurs vendeuses",
         "<strong>Le logiciel gagne.</strong> Un seul chiffre pour tout le monde."
         "<small>Trois cahiers, ce sont trois vérités à réconcilier le soir.</small>"),
        ("Historique",
         "<strong>Le logiciel gagne.</strong> Chaque vente, chaque fait, daté et consultable."
         "<small>Un cahier archivé se consulte page par page, quand il est encore lisible.</small>"),
        ("Recherche d'un produit",
         "<strong>Le logiciel gagne.</strong> Code-barres, nom, deux lettres."
         "<small>C'est ce qui fait avancer la file.</small>"),
        ("Transmission à un successeur",
         "<strong>Le cahier gagne.</strong> Il se donne tel quel, sans mode d'emploi."
         "<small>Un tableur mal tenu ne se transmet pas ; un logiciel demande une passation.</small>"),
    ]),

    prose("Les trois cas où il ne faut pas acheter de logiciel",
          ["Cette liste est courte, et elle est sérieuse. Si vous vous reconnaissez, ne l'achetez "
           "pas : vous perdriez du temps et de l'argent, et vous finiriez par revenir au cahier en "
           "disant que « l'informatique ne marche pas ici ».",
           "<strong>Premier cas : une seule personne au comptoir, une centaine de références, et un "
           "stock qu'elle connaît par cœur.</strong> Le gain de vitesse serait nul, et le coût "
           "d'apprentissage réel. Attendez d'avoir une deuxième vendeuse.",
           "<strong>Deuxième cas : pas d'électricité fiable et pas d'onduleur.</strong> Un logiciel "
           "sans courant ne sert à rien, et une coupure au milieu d'une vente est pire qu'un cahier. "
           "L'onduleur n'est pas un accessoire : c'est la condition.",
           "<strong>Troisième cas : personne pour tenir la sauvegarde.</strong> Un registre unique "
           "non sauvegardé est <em>plus</em> fragile qu'un cahier, pas moins. Si personne ne peut "
           "être nommé pour vérifier une sauvegarde une fois par semaine, le cahier est le choix "
           "raisonnable."]),

    prose("Les trois cas où le cahier coûte déjà plus cher",
          ["L'inverse existe aussi, et il se reconnaît à des signes très concrets — pas à une "
           "impression.",
           "<strong>Quand vous avez refait l'inventaire plus de deux fois sans que l'écart "
           "disparaisse.</strong> C'est le signe que la saisie manuelle ne suit plus le rythme des "
           "ventes. Recompter encore une fois ne changera rien.",
           "<strong>Quand une boîte périmée vous a coûté de l'argent ce mois-ci.</strong> Une seule "
           "fois suffit à payer plusieurs mois de logiciel. Et le cahier ne vous préviendra jamais "
           "à l'avance.",
           "<strong>Quand la recopie du soir prend une heure.</strong> Une heure par jour, six jours "
           "par semaine, c'est du temps qui ne produit rien — ni vente, ni conseil, ni repos. "
           "Multipliez par les mois et comparez au prix du logiciel.",
           "Et un signe qui ne trompe pas : <strong>si vous gardez un cahier en parallèle « au cas "
           "où »,</strong> c'est que le cahier ne suffit plus. Deux registres ne valent pas mieux "
           "qu'un seul, quel qu'il soit."]),

    prose("Et un tableur, alors ?",
          ["Entre le cahier et le logiciel, il y a le tableur — et c'est souvent la première étape. "
           "Il calcule juste, il est gratuit, et il n'a besoin d'aucun serveur.",
           "Ce qu'il ne fait pas, c'est le lien entre le calcul et la vente : il ne sait pas qu'une "
           "boîte vient de sortir du rayon. Il faut donc retourner le lui dire, et c'est là qu'il "
           "s'écarte de la réalité — d'une boîte, puis de dix, puis il devient un document "
           "historique.",
           "Si vous êtes déjà sur un tableur et que l'écart revient, la marche à suivre est "
           "détaillée ici : <a href=\"remplacer-excel.html\"><strong>Quitter Excel sans perdre son "
           "stock</strong></a>."]),

    fin("La bonne question n'est pas<br><i>« cahier ou logiciel ».</i>",
        "C'est : combien de temps votre organisation actuelle vous coûte-t-elle, chaque semaine ? "
        "Si la réponse est « rien », gardez votre cahier. Si elle est « trop », nous pouvons en "
        "parler sans engagement.",
        [("index.html", "Le produit", "PharmaCaisse POS, écran par écran"),
         ("remplacer-excel.html", "Migration", "Quitter Excel sans perdre son stock"),
         ("../faq.html", "Questions", "Ce qu'on nous demande avant de télécharger")]),
]


for slug, titre, desc, sections in [
    ("gerer-les-peremptions",
     "Gérer les péremptions d'une pharmacie, sans Excel · PharmaCaisse POS",
     "Comment une pharmacie arrête de perdre sur les dates : la règle FEFO, les trois moments du contrôle, et ce que PharmaCaisse POS fait automatiquement — lot choisi à la vente, boîte périmée bloquée, liste chiffrée des trois mois. Hors ligne.",
     P1),
    ("francs-et-dollars",
     "Encaisser dans 17 devises, dont francs et dollars, à Kinshasa · PharmaCaisse POS",
     "Une caisse de pharmacie qui gère 17 devises, dont le franc congolais et le dollar américain : taux saisis par l'officine, paiement mixte en plusieurs devises, monnaie rendue en billets et pièces, tiroir compté devise par devise. Sans internet.",
     P2),
    ("sans-internet",
     "Une caisse de pharmacie qui fonctionne sans internet · PharmaCaisse POS",
     "Pourquoi une caisse de pharmacie ne doit pas dépendre du réseau : ce qui reste sur la machine, ce qui se passe quand la connexion tombe, et les trois précautions qui complètent le hors-ligne. Windows et Android.",
     P3),
    ("remplacer-excel",
     "Quitter Excel pour un logiciel de caisse, sans perdre son stock · PharmaCaisse POS",
     "Les cinq signes qui disent qu'un tableur ne suit plus une pharmacie, et la migration en quatre étapes sans fermer l'officine : le catalogue, l'inventaire rayon par rayon, la caisse en parallèle une semaine, puis l'arrêt du cahier.",
     P4),
    ("logiciel-ou-cahier",
     "Cahier ou logiciel de caisse : comment choisir · PharmaCaisse POS",
     "Une comparaison honnête entre le cahier de caisse et un logiciel : ce que le cahier gagne (panne, formation, coût, transmission), ce que le logiciel gagne (stock juste, péremptions, comptage par devise), et les trois cas où il ne faut pas acheter de logiciel.",
     P5),
]:
    p, taille = ecrire(slug, titre, desc, sections)
    print(f"écrite : {p}  ·  {taille//1024} Ko")
