#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère les pages de contenu de D.D- Spirity (dossier dd-spirity/).
Même feuille de style, mêmes classes que le reste du site — aucun design parallèle.
Chaque page traite une intention de recherche précise, avec un titre et une
description uniques.
"""
import json
import pathlib

CSS = 'assets/css/site.css?v=7b2f821e'
PROF = '../'


def ldjson(titre, desc, chemin):
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": titre,
        "description": desc,
        "url": f"https://montherik.com/{chemin}",
        "inLanguage": "fr",
        "isPartOf": {"@type": "WebSite", "name": "Montherik Software", "url": "https://montherik.com/"},
        "publisher": {"@type": "Organization", "name": "Montherik Software", "url": "https://montherik.com/"},
    }, ensure_ascii=False, indent=2)


def tete(titre, desc, chemin):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://montherik.com/{chemin}">
<meta name="theme-color" content="#FFFFFF">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Montherik Software">
<meta property="og:locale" content="fr_CD">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://montherik.com/assets/medias/maquette-terrain.jpg">
<meta property="og:url" content="https://montherik.com/{chemin}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{PROF}assets/img/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/montherik-logo-512.png">
<link rel="preload" href="{PROF}assets/typo/InstrumentSerif-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{PROF}assets/typo/InstrumentSans-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{PROF}{CSS}">
<script type="application/ld+json">
{ldjson(titre, desc, chemin)}
</script>
</head>
<body>

<header class="barre">
  <a class="marque" href="{PROF}" aria-label="Montherik Software — accueil">
    <svg class="marque__sceau" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="43" fill="none" stroke="#3FA0D8" stroke-width="5.5" stroke-linecap="round" stroke-dasharray="252 28" transform="rotate(128 50 50)"/><text x="50" y="53" text-anchor="middle" dominant-baseline="central" fill="#0A3E58" font-family="Instrument Serif, Georgia, serif" font-size="46" font-style="italic">M</text><circle cx="50" cy="7" r="4.6" fill="#3FA0D8"/></svg>
    <span><span class="marque__mot">Montherik<i>.</i></span><span class="marque__sous">Software · Kinshasa</span></span>
  </a>
  <nav class="barre__nav" aria-label="Navigation principale">
        <a class="barre__lien" href="{PROF}#entreprise">Notre entreprise</a>
        <a class="barre__lien" href="{PROF}#creations">Nos créations</a>
        <a class="barre__lien" href="index.html">D.D- Spirity</a>
        <a class="barre__lien" href="https://montherik.com/contact.html">Contact</a>
  </nav>
  <a class="barre__appel" href="https://montherik.com/contact.html">Nous écrire <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 5.5l6.5 6.5-6.5 6.5"/></svg></a>
  <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false"><i></i><i></i></button>
</header>

<div class="panneau">
  <a href="{PROF}#entreprise">Notre entreprise<small>Qui nous sommes</small></a>
  <a href="{PROF}#creations">Nos créations<small>PharmaCaisse POS · D.D- Spirity</small></a>
  <a href="index.html">D.D- Spirity<small>Le registre du D.D.</small></a>
  <a href="dd-spirity-terrain.html">Spirity Terrain<small>L'application de terrain</small></a>
  <a href="https://montherik.com/contact.html">Contact<small>Commencer un échange</small></a>
  <div class="panneau__pied">Kinshasa, République démocratique du Congo<br>WhatsApp +243 983 009 563<br>Heure de l'atelier : <span data-heure>—</span></div>
</div>
'''


PIED = f'''
<footer class="pied">
  <div class="pied__inner">
    <span>© <span id="annee">2026</span> Montherik Software · Kinshasa, RDC</span>
    <span class="pied__liens">
      <a href="{PROF}telecharger.html">Télécharger PharmaCaisse POS</a>
      <a href="{PROF}telecharger.html">Télécharger D.D- Spirity</a>
      <a href="{PROF}partenaires/">Nos partenaires</a>
      <a href="{PROF}liens.html">Nos liens</a>
      <a href="{PROF}contact.html">Contact</a>
    </span>
  </div>
</footer>

<script src="{PROF}assets/js/versions.js?v=8bcf884d"></script>
<script src="{PROF}assets/js/site.js?v=c011288b"></script>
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
      <a class="bouton bouton--plein" href="{PROF}telecharger.html">Télécharger D.D- Spirity</a>
      <a class="bouton bouton--blanc" href="https://montherik.com/contact.html">Demander une présentation</a>
    </p>
    <div class="suite">
{suite}
    </div>
  </div>
</section>
'''


# ═══════════════════════════════════════════════════════════════════════════
#  PAGE — Le cahier d'appel numérique
# ═══════════════════════════════════════════════════════════════════════════
P_APPEL = [
    hero("Cahier d'appel · D.D- Spirity",
         "Le cahier d'appel<br><i>ne dit rien à personne.</i>",
         "Il contient tout — les absents, les retards, les justificatifs — mais il ne parle qu'à "
         "celui qui l'ouvre, au moment où il l'ouvre. Et le soir, il faut le recopier. Voici "
         "comment une école garde la même information, sans la recopier deux fois."),

    prose("Ce que le cahier fait bien, et ce qu'il ne fait pas",
          ["Il faut commencer par lui rendre justice : un cahier d'appel n'est pas un mauvais outil. "
           "Il ne tombe pas en panne, il ne demande pas de courant, il tient dans une main, et "
           "n'importe quel professeur sait s'en servir sans formation. C'est pour cela que les "
           "écoles y reviennent toujours après avoir essayé autre chose.",
           "Ce qu'il ne fait pas, c'est <strong>répondre à une question</strong>. Il conserve des "
           "traces, mais il ne calcule pas. Il n'additionne pas les absences d'un élève sur le "
           "mois. Il ne dit pas quels professeurs ont manqué trois fois cette semaine. Il ne "
           "signale pas qu'une classe a été tenue sans que personne ne soit pointé. Il ne relie "
           "pas une absence à une retenue, une retenue à une convocation, une convocation à un "
           "parent qui n'est jamais venu.",
           "Ce travail, quelqu'un le refait à la main — et c'est ce moment-là, en fin de journée ou "
           "en fin de mois, que le cahier coûte cher. Non pas le cahier lui-même, mais les "
           "<strong>heures de recopie</strong> qu'il impose, et les erreurs que la recopie apporte.",
           "La conséquence est connue : la paie du mois se règle sur des séances qu'on se rappelle "
           "plutôt que sur des séances qu'on a notées. Et un rappel à un parent peut arriver trop "
           "tard, simplement parce que personne n'avait vu le cumul."]),

    gestes("Les quatre moments où le cahier se perd",
           "Le cahier ne se perd pas d'un coup : il se perd à quatre endroits précis, et chacun se "
           "corrige séparément.",
           [("À la porte",
             "L'entrée est relevée sur un cahier tenu par un surveillant, et recopiée ailleurs le "
             "soir. Deux écritures pour un même fait.",
             "un seul relevé, à la source"),
            ("En classe",
             "L'appel de la 1<sup>re</sup> A se fait sur le cahier de la classe, qui s'ajoute au "
             "cahier de la porte. Qui compose les deux, et quand ?",
             "deux relevés qui se répondent"),
            ("Le soir",
             "Le surveillant recopie. C'est ce geste qui produit les erreurs les plus coûteuses, "
             "parce qu'il est fait vite, après la fatigue.",
             "zéro recopie"),
            ("En fin de mois",
             "Les heures faites se reconstituent de mémoire pour la paie. Une heure notée de "
             "mémoire est une heure qui se discute.",
             "la séance validée fait foi",)]),

    prose("La question du compte, et pourquoi elle compte",
          ["Le cœur du problème est une question de compte, au sens propre : qui a le droit de "
           "compter quoi.",
           "Dans beaucoup d'écoles, le Directeur de Discipline compte les présences, le secrétariat "
           "compte les heures, et le comptable compte l'argent. Trois comptes qui reposent sur les "
           "mêmes faits, mais tenus séparément. Quand les trois ne correspondent pas — et ils ne "
           "correspondent jamais parfaitement — la discussion porte sur la confiance entre les "
           "personnes au lieu de porter sur le fait.",
           "Un registre unique ne règle pas les problèmes d'autorité. Il règle un problème plus "
           "simple et plus quotidien : <strong>il n'y a qu'un seul chiffre</strong>. Quand le "
           "professeur, le D.D. et le comptable regardent la même séance, il n'y a plus rien à "
           "réconcilier.",
           "Ce n'est pas une question de logiciel. C'est une décision de direction : accepter que "
           "le fait enregistré une fois soit celui qui compte, et que personne ne le réécrive après "
           "coup."]),

    table("Ce que D.D- Spirity tient, précisément", [
        ("L'appel de la classe",
         "Trois statuts — présent, retard, absent — avec motif et heure. On ne coche que les "
         "absents ; un bouton dit « tout le monde est là ».<small>La feuille du jour se finit et "
         "se dit terminée.</small>"),
        ("Le portillon",
         "La carte de l'élève, son QR, ou le matricule dicté enregistre l'arrivée au poste. "
         "<small>Avec le nom de qui l'a laissé entrer.</small>"),
        ("La séance et la paie",
         "Les séances validées une par une alimentent la paie du mois, au taux écrit dans la fiche "
         "de l'agent.<small>Pas une reconstitution de mémoire en fin de mois.</small>"),
        ("Le dossier de l'élève",
         "Fiche complète — tuteur, sanctions, observations, pièces du dossier avec alerte quand il "
         "en manque une.<small>Recherche par nom, matricule, classe ou téléphone du parent.</small>"),
        ("Les cartes d'élèves",
         "Cartes imprimables, recto et verso, aux cotes d'usage, à partir des données du registre."
         "<small>Une carte gelée est refusée au portillon, et le refus s'explique.</small>"),
        ("Hors ligne, sans compte",
         "Le registre vit dans un fichier local, sauvegardé et exportable. Aucune connexion, aucun "
         "compte cliente.<small>L'école n'a rien à héberger, et rien à payer pour le stockage.</small>"),
    ]),

    prose("Ce qu'il ne fait pas, et qu'il faut savoir avant",
          ["D.D- Spirity n'est pas un logiciel de notes ni de bulletins scolaires au sens complet du "
           "terme : il imprime les feuilles et les états dont le Directeur de Discipline a besoin, "
           "mais la tenue des côtes et des palmarès reste le métier du secrétariat avec ses propres "
           "outils.",
           "Il ne remplace pas non plus le jugement. Un système d'appel dit qui est là, il ne dit "
           "pas pourquoi un élève ne vient plus. La convocation d'un parent reste une décision "
           "humaine, prise à partir d'un faisceau d'indices — parmi lesquels un cumul d'absences "
           "lisible est un excellent point de départ.",
           "Enfin, comme tout ce qui vit sur une machine, il dépend d'une sauvegarde qui existe "
           "vraiment. Un registre unique non sauvegardé est plus fragile qu'un cahier, pas moins. "
           "La sauvegarde doit être une habitude, prise par une personne nommée.",
           "Ces trois limites sont écrites ici pour une raison simple : une école qui les connaît "
           "achète un outil ; une école qui les découvre après coup se sent trompée."]),

    fin("Le fait noté une fois<br><i>compte une fois.</i>",
        "Trente jours d'essai, puis une clé. Le registre s'installe sous Windows, et le téléphone "
        "de terrain travaille hors ligne, dans la cour.",
        [("index.html", "Le produit", "D.D- Spirity, le registre du Directeur de Discipline"),
         ("dd-spirity-terrain.html", "Le terrain", "Spirity Terrain, l'application dans la main"),
         ("registre-de-discipline.html", "Autre sujet", "Le registre de discipline, tenu")]),
]

# ═══════════════════════════════════════════════════════════════════════════
#  PAGE — Le registre de discipline
# ═══════════════════════════════════════════════════════════════════════════
P_DISCIPLINE = [
    hero("Discipline · D.D- Spirity",
         'Un fait de discipline<br><i>sans trace ne tient pas.</i>',
         "Une sanction décidée de bonne foi, contestée par un parent trois semaines plus tard, avec "
         "pour seule réponse : « je me souviens ». C'est la situation que connaissent tous les "
         "Directeurs de Discipline — et elle ne se règle pas par la mémoire."),

    prose("Le problème n'est pas la sanction, c'est la preuve",
          ["Un Directeur de Discipline prend des dizaines de décisions par semaine, et la plupart "
           "sont justes. Le problème n'est donc pas le jugement : c'est ce qui reste du jugement "
           "après coup.",
           "Quand un parent vient contester un renvoi de cours, la direction ne peut opposer que "
           "trois choses : une date, une heure, un motif. Si ces trois éléments existent dans un "
           "cahier, la discussion est courte. S'ils dépendent du souvenir de celui qui a sanctionné, "
           "la discussion devient une affaire de personne — et c'est toujours celle qui parle le "
           "plus fort qui gagne.",
           "Il y a pire, et c'est plus fréquent qu'on ne le croit : <strong>deux élèves sanctionnés "
           "différemment pour le même fait</strong>. Non par injustice, mais parce que la première "
           "décision a été prise sans que la deuxième soit connue. Un registre qui se consulte règle "
           "cela tout seul.",
           "Enfin, l'inverse existe aussi : un élève sanctionné trois fois pour le même motif en un "
           "mois, et personne ne le voit, parce que les trois décisions ont été prises par trois "
           "personnes différentes, dans trois cahiers différents."]),

    gestes("Ce qu'une décision doit laisser derrière elle",
           "Quatre éléments, pas un de plus. S'il en manque un, la décision est contestable ; s'ils "
           "sont tous les quatre, elle est solide.",
           [("La date et l'heure",
             "Pas « la semaine dernière ». Un fait disciplinaire se date comme une séance de cours, "
             "parce qu'il se produit pendant une séance de cours.",
             "horodaté, jamais approximé"),
            ("Le motif écrit",
             "Le motif doit être lisible dans six mois, par quelqu'un qui n'était pas là. « Perturbe "
             "le cours » n'est pas un motif, c'est une impression.",
             "lisible hors contexte"),
            ("Qui a décidé",
             "Le nom de la session ouverte sur le poste, pas une signature illisible au bas d'une "
             "page. Une décision anonyme n'engage personne.",
             "la décision a un auteur"),
            ("Ce qui a été fait",
             "Convocation, avertissement écrit, retenue, information du tuteur — avec la date à "
             "laquelle chaque étape a été franchie.",
             "la suite est tracée",)]),

    prose("La discipline se joue aussi sur les présences",
          ["Il y a une erreur de conception fréquente : séparer la discipline des présences. Comme "
           "si un élève absent et un élève renvoyé étaient deux sujets différents.",
           "En réalité, l'absentéisme est le premier fait disciplinaire d'une école, et c'est celui "
           "qui se documente le plus mal. Un élève qui manque trois lundis de suite n'est pas "
           "forcément un problème de discipline — mais si personne ne voit le cumul, personne ne se "
           "pose la question, ni dans un sens ni dans l'autre.",
           "C'est pourquoi le registre de D.D- Spirity ne sépare pas les deux : la présence, le "
           "retard, l'absence justifiée ou non, la sanction et la convocation du tuteur sont des "
           "faits du même dossier, sur la même chronologie. Le D.D. ouvre la fiche de l'élève et "
           "voit la suite — pas un extrait.",
           "C'est ce qui permet une conversation différente avec le parent : non pas « votre enfant "
           "perturbe », mais « voici les six dates ». Une école qui arrive avec six dates n'a plus "
           "besoin d'élever la voix."]),

    table("Ce que D.D- Spirity tient, précisément", [
        ("Le fait, daté et signé",
         "Chaque observation, sanction ou décision porte sa date, son heure et le nom de la "
         "session ouverte.<small>L'historique du bureau : chaque fait, daté et signé de qui l'a "
         "écrit.</small>"),
        ("Le dossier de l'élève",
         "Recherche large — nom, matricule, classe, téléphone du parent — puis la fiche complète : "
         "tuteur, sanctions, observations.<small>Les pièces du dossier, avec alerte quand il en "
         "manque une.</small>"),
        ("Le cumul visible",
         "Les faits d'un élève se lisent dans l'ordre où ils sont arrivés, pas dispersés entre "
         "plusieurs cahiers.<small>C'est le cumul qui déclenche une convocation, pas un "
         "souvenir.</small>"),
        ("La présence et le retard",
         "Présent, retard, absent justifié ou non, avec motif et heure, au portillon comme en "
         "classe.<small>La discipline et l'assiduité dans la même chronologie.</small>"),
        ("L'appel des professeurs",
         "Qui est là, qui on attend, qui n'est pas arrivé — et l'heure de cours en cours, en grand."
         "<small>Une classe sans professeur se voit tout de suite.</small>"),
        ("Ce qui sort du poste",
         "Les feuilles et états dont le D.D. a besoin s'impriment depuis le registre."
         "<small>Cartes, appels, états et feuilles officielles.</small>"),
    ]),

    prose("Deux règles d'usage, à décider avant d'installer",
          ["Un registre ne vaut que par ce qu'on décide d'y écrire. Deux règles doivent être "
           "posées par la direction, explicitement, avant la mise en service.",
           "<strong>Premièrement : tout fait disciplinaire s'écrit le jour où il se produit.</strong> "
           "Pas le lendemain, pas en fin de semaine. Une école qui accepte la saisie différée "
           "retrouve exactement le problème du cahier — avec, en plus, l'illusion d'un système "
           "informatique.",
           "<strong>Deuxièmement : ce qui n'est pas écrit n'a pas eu lieu.</strong> C'est une règle "
           "dure, et c'est la seule qui protège tout le monde — l'élève, le professeur et le D.D. "
           "Elle évite les sanctions fondées sur la réputation, et elle oblige à la précision.",
           "Une dernière chose, qui relève du droit et non du logiciel : les données d'un mineur se "
           "conservent et se consultent dans un cadre défini. Le registre est un fichier local, il "
           "ne part nulle part — mais l'accès au poste doit être réservé à ceux dont le métier le "
           "justifie."]),

    fin("Ce qui est écrit<br><i>tient devant un parent.</i>",
        "Trente jours d'essai, puis une clé. Le registre s'installe sous Windows, et le téléphone "
        "de terrain enregistre hors ligne, dans la cour.",
        [("index.html", "Le produit", "D.D- Spirity, le registre du Directeur de Discipline"),
         ("cahier-appel-numerique.html", "Autre sujet", "Le cahier d'appel, tenu autrement"),
         ("dd-spirity-terrain.html", "Le terrain", "Spirity Terrain, l'application dans la main")]),
]

for slug, titre, desc, sections in [
    ("cahier-appel-numerique",
     "Le cahier d'appel numérique d'une école · D.D- Spirity",
     "Ce qu'un cahier d'appel ne fait pas — calculer, cumuler, prévenir — et comment une école garde la même information sans la recopier deux fois : appel à trois statuts, portillon par carte, séances validées qui alimentent la paie, et le registre hors ligne.",
     P_APPEL),
    ("registre-de-discipline",
     "Tenir un registre de discipline qui tient devant un parent · D.D- Spirity",
     "Une décision disciplinaire contestée trois semaines plus tard ne se défend qu'avec une date, une heure et un motif écrit. Comment D.D- Spirity relie présence, retard, sanction et convocation du tuteur dans un seul dossier, hors ligne.",
     P_DISCIPLINE),
]:
    chemin = f'dd-spirity/{slug}.html'
    h = tete(titre, desc, chemin) + ''.join(sections) + PIED
    p = pathlib.Path('dd-spirity') / f'{slug}.html'
    p.write_text(h, encoding='utf-8')
    print(f"écrite : {p}  ·  {len(h)//1024} Ko")
