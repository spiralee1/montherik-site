#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère /faq.html — questions fréquentes, avec balisage FAQPage.
Les réponses ne contiennent que des faits vérifiés sur les deux logiciels.
Aucun prix n'est cité ici : la grille vit sur la page du produit, pour qu'il
n'existe qu'un seul endroit à corriger le jour où elle change.
"""
import json
import pathlib

CSS = 'assets/css/site.css?v=7b2f821e'

# (question, réponse visible en HTML, réponse texte pour le balisage)
Q = [
    ("PharmaCaisse POS fonctionne-t-il sans internet ?",
     "Oui, entièrement. La vente, le stock, les prix, le catalogue et l'impression du ticket se font "
     "sur l'appareil. Aucune étape de l'encaissement ne demande une connexion.",
     None),
    ("Où sont mes données, et est-ce qu'elles partent quelque part ?",
     "Sur votre machine, et nulle part ailleurs. Le logiciel n'envoie rien à un serveur distant. "
     "La contrepartie est assumée : <strong>rien n'est synchronisé dans le nuage</strong>, et c'est "
     "à la pharmacie de faire sa sauvegarde — sur une clé ou un disque externe.",
     None),
    ("Faut-il un abonnement d'hébergement, un serveur, un compte en ligne ?",
     "Non. Ni serveur à louer, ni compte à créer, ni connexion permanente. Le logiciel s'installe "
     "et fonctionne. C'est un choix de conception : moins de points de panne pour un outil dont le "
     "métier est de ne jamais s'arrêter.",
     None),
    ("Sur quels appareils PharmaCaisse POS tourne-t-il ?",
     "Sous Windows 10 et 11, et sur téléphone Android 8 et plus. Le même logiciel de part et "
     "d'autre, avec le même catalogue et les mêmes prix.",
     None),
    ("Combien de devises le logiciel gère-t-il ?",
     "Dix-sept. Le franc congolais et le dollar américain sont les plus utilisés, mais une vente "
     "peut être réglée dans les autres devises gérées, en une fois ou en plusieurs à la fois. Les "
     "taux sont décidés et saisis par la pharmacie, jamais téléchargés d'une source extérieure.",
     None),
    ("Le logiciel empêche-t-il vraiment de vendre une boîte périmée ?",
     "Oui. À l'encaissement, PharmaCaisse POS décrémente le lot dont la péremption est la plus "
     "proche — <strong>FEFO</strong>, first expired first out. Une boîte périmée est refusée et la "
     "vente est bloquée, avec le motif affiché. La sécurité ne dépend pas de la vigilance de la "
     "vendeuse.",
     None),
    ("Qui décide des taux de change ?",
     "La pharmacie. Le logiciel ne les fixe pas et ne les télécharge pas : il n'existe pas de taux "
     "officiel unique pour l'encaissement de détail. Le taux est saisi une fois, puis appliqué à "
     "toutes les opérations de la journée, même sans connexion.",
     None),
    ("Peut-on reprendre un stock tenu sur Excel ?",
     "Oui, mais progressivement, et sans fermer l'officine : on saisit d'abord le catalogue "
     "(produits, codes-barres, prix), puis on compte le stock rayon par rayon. Il n'y a pas de "
     "reprise automatique d'un fichier tableur — c'est un travail de saisie, et il vaut mieux le "
     "faire par étapes qu'en une nuit.",
     None),
    ("D.D- Spirity, c'est quoi exactement ?",
     "Le registre du Directeur de Discipline : élèves, cartes imprimables, présences, retards et "
     "justificatifs, horaires et séances, personnel et paie, sanctions et observations. Il "
     "s'installe sous Windows et vit dans un fichier local, sauvegardé et exportable.",
     None),
    ("À quoi sert Spirity Terrain, et faut-il internet ?",
     "Spirity Terrain est l'application Android du Directeur de Discipline : le portillon par "
     "carte, l'appel de la classe, le tour de cours, les horaires et le dossier des professeurs. "
     "Elle fonctionne hors ligne et sans compte, et rend son travail au poste par le câble ou par "
     "le Wi-Fi de l'école.",
     None),
    ("Y a-t-il un essai avant d'acheter ?",
     "Oui pour D.D- Spirity : trente jours d'essai, puis une clé. Pour PharmaCaisse POS, la page "
     "du produit indique les conditions d'installation et de démonstration en cours.",
     None),
    ("Où télécharger les logiciels, et quelle version ?",
     "Sur la page de téléchargement : <a href=\"telecharger.html\">montherik.com/telecharger.html</a>. "
     "La version de référence de PharmaCaisse POS est la <strong>4.0.12</strong>, avec son empreinte "
     "SHA-256 publiée. Les fichiers qui ne sont pas encore déposés sont annoncés comme tels, et "
     "aucun lien ne mène ailleurs.",
     None),
    ("Combien coûtent les logiciels ?",
     "La grille à jour est sur la page du produit, avec les formules mensuelle, annuelle et le tarif "
     "partenaire. Elle n'est pas recopiée ici, pour qu'il n'existe qu'un seul endroit à corriger.",
     None),
    ("Travaillez-vous avec des pharmacies partenaires ?",
     "Oui. Les vitrines partenaires et les conditions sont sur la page dédiée. Chaque partenaire "
     "dispose de sa propre vitrine, et les conditions commerciales se discutent par écrit.",
     None),
]


def construire():
    blocs = []
    items = []
    for q, r, _ in Q:
        blocs.append(f'''      <div class="coord__ligne" style="grid-template-columns:minmax(0,1fr)">
        <div>
          <dt style="font-size:17px;letter-spacing:0;text-transform:none;color:var(--encre);font-family:var(--voix);line-height:1.3">{q}</dt>
          <dd style="margin-top:8px;font-size:16px;color:var(--texte-doux);max-width:66ch">{r}</dd>
        </div>
      </div>''')
        # la réponse du balisage doit être du texte brut
        import re
        texte = re.sub(r'<[^>]+>', '', r).strip()
        items.append({"@type": "Question", "name": q,
                      "acceptedAnswer": {"@type": "Answer", "text": texte}})

    ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": "fr",
        "url": "https://montherik.com/faq.html",
        "isPartOf": {"@type": "WebSite", "name": "Montherik Software", "url": "https://montherik.com/"},
        "publisher": {"@type": "Organization", "name": "Montherik Software", "url": "https://montherik.com/"},
        "mainEntity": items,
    }

    titre = "Questions fréquentes — PharmaCaisse POS et D.D- Spirity · Montherik Software"
    desc = ("Les réponses courtes aux questions qu'on nous pose vraiment : hors ligne, données "
            "locales, 17 devises, blocage des boîtes périmées, appareils compatibles, reprise d'un "
            "stock Excel, essai et téléchargement.")

    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://montherik.com/faq.html">
<meta name="theme-color" content="#FFFFFF">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Montherik Software">
<meta property="og:locale" content="fr_CD">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://montherik.com/assets/medias/maquette-stockia.jpg">
<meta property="og:url" content="https://montherik.com/faq.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/img/montherik-logo-512.png">
<link rel="preload" href="assets/typo/InstrumentSerif-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/typo/InstrumentSans-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{CSS}">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
</head>
<body>

<header class="barre">
  <a class="marque" href="./" aria-label="Montherik Software — accueil">
    <svg class="marque__sceau" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="43" fill="none" stroke="#3FA0D8" stroke-width="5.5" stroke-linecap="round" stroke-dasharray="252 28" transform="rotate(128 50 50)"/><text x="50" y="53" text-anchor="middle" dominant-baseline="central" fill="#0A3E58" font-family="Instrument Serif, Georgia, serif" font-size="46" font-style="italic">M</text><circle cx="50" cy="7" r="4.6" fill="#3FA0D8"/></svg>
    <span><span class="marque__mot">Montherik<i>.</i></span><span class="marque__sous">Software · Kinshasa</span></span>
  </a>
  <nav class="barre__nav" aria-label="Navigation principale">
        <a class="barre__lien" href="#entreprise">Notre entreprise</a>
        <a class="barre__lien" href="#creations">Nos créations</a>
        <a class="barre__lien" href="pharmacaisse/">PharmaCaisse POS</a>
        <a class="barre__lien" href="contact.html">Contact</a>
  </nav>
  <a class="barre__appel" href="contact.html">Nous écrire <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 5.5l6.5 6.5-6.5 6.5"/></svg></a>
  <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false"><i></i><i></i></button>
</header>

<div class="panneau">
  <a href="#entreprise">Notre entreprise<small>Qui nous sommes</small></a>
  <a href="#creations">Nos créations<small>PharmaCaisse POS · D.D- Spirity</small></a>
  <a href="pharmacaisse/">PharmaCaisse POS<small>Le terminal de vente</small></a>
  <a href="dd-spirity/">D.D- Spirity<small>Le registre du D.D.</small></a>
  <a href="telecharger.html">Télécharger<small>Windows et Android</small></a>
  <a href="contact.html">Contact<small>Commencer un échange</small></a>
  <div class="panneau__pied">Kinshasa, République démocratique du Congo<br>WhatsApp +243 983 009 563<br>Heure de l'atelier : <span data-heure>—</span></div>
</div>

<section class="section bande--1" style="padding-top:calc(var(--barre) + clamp(24px,4vw,52px))">
  <div class="section__page">
    <div class="deux" style="grid-template-columns:minmax(0,1fr)">
      <div class="phare" data-ligne>
        <div class="phare__filet"></div>
        <span class="etiquette" style="margin-bottom:14px">Questions fréquentes</span>
        <h1 class="phare__dit">Ce qu'on nous demande<br><i>avant de télécharger.</i></h1>
      </div>
      <p class="chapo" data-monter>Quatorze questions, et des réponses courtes. Si la vôtre n'y est
      pas, écrivez-nous : la réponse rejoindra cette page.</p>
    </div>
  </div>
</section>

<section class="section bande--2">
  <div class="section__page">
    <dl class="coord" data-monter>
{chr(10).join(blocs)}
    </dl>
  </div>
</section>

<section class="section bande--4">
  <div class="section__page">
    <div class="phare" data-ligne>
      <div class="phare__filet"></div>
      <h2 class="phare__dit">Une question<br><i>qui n'est pas là ?</i></h2>
    </div>
    <p style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap">
      <a class="bouton bouton--plein" href="telecharger.html">Télécharger les logiciels</a>
      <a class="bouton bouton--blanc" href="contact.html">Poser la question</a>
    </p>
    <div class="suite">
      <a class="suite__lien" href="pharmacaisse/"><span><small>Le produit</small>PharmaCaisse POS</span>
        <span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 5.5l6.5 6.5-6.5 6.5"/></svg></span></a>
      <a class="suite__lien" href="dd-spirity/"><span><small>L'autre logiciel</small>D.D- Spirity</span>
        <span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 5.5l6.5 6.5-6.5 6.5"/></svg></span></a>
    </div>
  </div>
</section>

<footer class="pied">
  <div class="pied__inner">
    <span>© <span id="annee">2026</span> Montherik Software · Kinshasa, RDC</span>
    <span class="pied__liens">
      <a href="telecharger.html">Télécharger PharmaCaisse POS</a>
      <a href="telecharger.html">Télécharger D.D- Spirity</a>
      <a href="partenaires/">Nos partenaires</a>
      <a href="liens.html">Nos liens</a>
      <a href="contact.html">Contact</a>
    </span>
  </div>
</footer>

<script src="assets/js/versions.js?v=8bcf884d"></script>
<script src="assets/js/site.js?v=c011288b"></script>
<script>document.getElementById('annee').textContent = new Date().getFullYear();</script>
</body>
</html>
'''


if __name__ == '__main__':
    h = construire()
    pathlib.Path('faq.html').write_text(h, encoding='utf-8')
    print(f'écrite : faq.html · {len(h)//1024} Ko · {len(Q)} questions')
