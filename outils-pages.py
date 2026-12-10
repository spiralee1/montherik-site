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
         'Encaisser en francs et en dollars,<br><i>sans se tromper de monnaie.</i>',
         "À Kinshasa, une même journée de caisse mélange deux monnaies, plusieurs taux et un "
         "stock de billets qui ne permet pas toujours de rendre la monnaie qu'on doit. Ce n'est "
         "pas un détail de comptabilité : c'est la source d'erreur la plus fréquente au comptoir."),

    prose("Deux monnaies, ce n'est pas un taux",
          ["Un logiciel écrit pour l'Europe connaît une seule monnaie. Il affiche le prix, calcule la "
           "monnaie, et s'arrête là. Un tel logiciel ne peut pas tenir une caisse à Kinshasa, où "
           "certaines ventes sont exprimées en francs, d'autres en dollars, et où le client paie "
           "souvent dans une monnaie différente de celle du prix.",
           "Le vrai problème n'est donc pas la conversion — cela, toute calculatrice le fait. Le "
           "vrai problème est <strong>le rendu de monnaie mixte</strong> : un article à 12,50 $, "
           "payé avec un billet de 20 $ et des francs, avec un taux qui a bougé ce matin, et un "
           "tiroir-caisse qui ne contient pas assez de petites coupures pour rendre le reste.",
           "Dans cette situation, l'erreur ne se voit pas immédiatement. Elle se découvre le soir, "
           "au comptage, et elle ne se corrige jamais : on ne sait pas quelle vente l'a produite.",
           "Il y a aussi la question du prix affiché. Une pharmacie kinoise affiche souvent ses prix "
           "en dollars et encaisse en francs. Si le taux n'est pas appliqué au même endroit par tout "
           "le monde, deux clients paient deux prix différents pour le même médicament — et c'est le "
           "client qui s'en aperçoit en premier."]),

    gestes("Les quatre moments où une caisse se trompe",
           "Chacun de ces moments a une cause précise. Une caisse juste est une caisse qui a réponse "
           "à ces quatre-là, dans l'ordre où ils arrivent.",
           [("Le prix",
             "Le prix est-il libellé en francs ou en dollars ? Et si la vendeuse doit convertir de "
             "tête, qui garantit qu'elle applique le taux du jour ?",
             "un seul taux, appliqué une fois"),
            ("Le paiement",
             "Le client peut payer en francs, en dollars, ou en deux fois dans deux monnaies. Le "
             "logiciel doit l'accepter sans que la vendeuse fasse l'arithmétique.",
             "composer le paiement, pas le convertir"),
            ("La monnaie",
             "Rendre 7,30 $ peut se faire en dollars, en francs, ou autrement. Il faut savoir ce "
             "qu'il y a réellement dans le tiroir, sinon on promet une monnaie qu'on n'a pas.",
             "ce que le tiroir contient vraiment"),
            ("Le soir",
             "Le comptage doit séparer les deux caisses de monnaie, et donner un écart par devise. "
             "Un total global ne dit pas d'où vient l'erreur.",
             "deux devises, deux comptages",)]),

    table("Ce que PharmaCaisse POS fait, précisément", [
        ("Le taux du jour",
         "Le taux est saisi une fois, puis appliqué à toutes les opérations de la journée. "
         "<small>Il n'est pas deviné par le logiciel : il est décidé par la pharmacie.</small>"),
        ("Le paiement mixte",
         "Une vente peut être réglée en francs, en dollars, ou les deux à la fois. La monnaie à "
         "rendre s'affiche dans les deux.<small>La vendeuse n'a pas à convertir à la main.</small>"),
        ("Le libellé du prix",
         "Le prix peut être exprimé dans une devise et encaissé dans l'autre, avec le taux du jour "
         "rappelé sur le ticket.<small>Le client voit ce qu'il paie et pourquoi.</small>"),
        ("Le comptage du soir",
         "Le tiroir se compte par devise. L'écart de caisse se lit en francs et en dollars, "
         "séparément.<small>Un écart de 5 $ n'est pas un écart de 14 000 FC.</small>"),
        ("Le ticket",
         "Le reçu sort sur imprimante thermique 58 ou 80 mm, avec le détail du paiement mixte."
         "<small>Le client repart avec une trace lisible.</small>"),
        ("Hors ligne",
         "Le taux saisi reste en vigueur même sans connexion. Aucun taux n'est téléchargé d'un "
         "serveur.<small>Une coupure d'internet ne change pas les prix.</small>"),
    ]),

    prose("Une précision qui évite une déception",
          ["PharmaCaisse POS ne fixe pas le taux à votre place et ne le télécharge pas d'une source "
           "extérieure. C'est un choix, et il mérite d'être dit clairement.",
           "D'abord parce qu'il n'existe pas de taux officiel unique pour l'encaissement de détail : "
           "le taux accepté au comptoir est une décision commerciale de la pharmacie, pas une donnée "
           "publique.",
           "Ensuite parce qu'un taux téléchargé automatiquement deviendrait faux dès la coupure de "
           "connexion — et la caisse doit pouvoir fonctionner sans internet toute la journée.",
           "Enfin parce qu'une erreur de taux se propage à toutes les ventes d'une journée. Il vaut "
           "mieux une saisie unique, consciente et visible, qu'une mise à jour silencieuse que "
           "personne ne contrôle.",
           "Concrètement : la pharmacie décide du taux, le saisit, et toute l'équipe travaille avec "
           "le même."]),

    fin("Le tiroir se compte<br><i>par devise.</i>",
        "Essayez l'encaissement mixte sur une vraie vente. Le logiciel tourne sous Windows et sur "
        "téléphone Android, sans connexion.",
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

for slug, titre, desc, sections in [
    ("gerer-les-peremptions",
     "Gérer les péremptions d'une pharmacie, sans Excel · PharmaCaisse POS",
     "Comment une pharmacie arrête de perdre sur les dates : la règle FEFO, les trois moments du contrôle, et ce que PharmaCaisse POS fait automatiquement — lot choisi à la vente, boîte périmée bloquée, liste chiffrée des trois mois. Hors ligne.",
     P1),
    ("francs-et-dollars",
     "Encaisser en francs et en dollars à Kinshasa · PharmaCaisse POS",
     "Une caisse qui accepte francs congolais et dollars, avec le taux du jour saisi une fois, le paiement mixte, la monnaie rendue dans les deux devises et le tiroir compté par devise. Sans internet.",
     P2),
    ("sans-internet",
     "Une caisse de pharmacie qui fonctionne sans internet · PharmaCaisse POS",
     "Pourquoi une caisse de pharmacie ne doit pas dépendre du réseau : ce qui reste sur la machine, ce qui se passe quand la connexion tombe, et les trois précautions qui complètent le hors-ligne. Windows et Android.",
     P3),
]:
    p, taille = ecrire(slug, titre, desc, sections)
    print(f"écrite : {p}  ·  {taille//1024} Ko")
