# Page « Performance » de Google — ce qu'elle signifie, et ce qu'elle dit de nous

> 2026-07-02. Test fait sur le domaine réel **montherik.com**, en profil mobile
> (412 × 915, la taille d'un téléphone Android courant).

---

## 1. D'abord : quelle page avez-vous vue ?

Il y a **deux endroits différents** dans Google qui s'appellent « performance », et
ils ne veulent pas dire la même chose. C'est la première chose à trancher.

### A. « Performances » dans **Search Console** (menu de gauche)

C'est la page la plus probable si vous venez de vérifier le domaine.
**Elle ne mesure pas la vitesse.** Elle montre :

| Colonne | Ce que ça veut dire |
|---|---|
| **Clics** | combien de fois quelqu'un a cliqué sur notre site depuis Google |
| **Impressions** | combien de fois notre site est *apparu* dans des résultats, sans clic |
| **CTR** | le pourcentage de gens qui cliquent après avoir vu |
| **Position moyenne** | le rang moyen de nos pages |

**Si elle est vide, avec « Aucune donnée pour le moment » : c'est NORMAL, et ce
n'est pas une panne.** Trois raisons possibles, dans cet ordre :

1. **La propriété vient d'être créée.** Search Console ne montre l'historique
   qu'à partir du moment où la propriété est vérifiée — il n'y a pas de passé
   à afficher.
2. **Google n'a pas encore indexé les pages.** Un site neuf peut attendre
   plusieurs semaines. Tant qu'aucune page n'est indexée, il n'y a aucune
   impression, donc aucune donnée.
3. **Aucune recherche ne nous correspond encore** : personne ne tape
   « Montherik » ou « PharmaCaisse » dans Google, parce que personne ne connaît
   encore ces noms. C'est le cas le plus probable aujourd'hui.

**Ce que ça signifie pour nous, concrètement : cette page vide n'est pas un
problème à réparer, c'est une page à remplir — et elle se remplit avec du temps
et de la visibilité, pas avec du code.**

### B. « Core Web Vitals » / PageSpeed Insights (vitesse réelle)

L'autre « performance » de Google, celle qui mesure si les pages s'affichent vite.
C'est celle que j'ai testée ci-dessous.

---

## 2. Le test : ce que valent réellement nos pages

Mesuré dans Chromium, sur `https://montherik.com`, en profil mobile :

| Page | LCP (affichage du contenu principal) | Verdict Google | Poids | Requêtes |
|---|---|---|---|---|
| Accueil | **580 ms** | **bon** (seuil : ≤ 2 500 ms) | 291 Ko | 14 |
| PharmaCaisse | **152 ms** | **bon** | 186 Ko | 13 |
| D.D- Spirity | **268 ms** | **bon** | 130 Ko | 10 |
| Partenaires | **280 ms** | **bon** | 165 Ko | 13 |

**Aucune erreur JavaScript. Aucun débordement horizontal en 390 px.**

Autres contrôles faits sur le domaine réel :

- **Aucun `X-Robots-Tag`** dans les en-têtes — donc rien ne bloque l'indexation
  à l'insu de tout le monde. C'est le piège classique, il n'est pas là.
- **Googlebot et Bingbot reçoivent exactement la même page** que vous et moi
  (200, 23 970 octets, identiques). Certains sites servent une version dégradée
  aux robots : ce n'est pas notre cas.
- **`robots.txt`** : autorise tout le public, cite le sitemap, ne bloque aucun
  CSS, JavaScript ni image.
- **`sitemap.xml`** : 9 URL canoniques, en HTTPS, toutes accessibles.

**Conclusion technique : côté vitesse, nous sommes déjà dans le vert.** Il n'y a
rien à optimiser d'urgence — et c'est une bonne nouvelle qu'il vaut mieux dire
que de vendre un chantier inutile.

---

## 3. Ce qui nous coûte vraiment, et qui n'est pas de la vitesse

En regardant les mesures, **trois fichiers en erreur 404** apparaissent à chaque
chargement de l'accueil :

```
404 pharmacaisse-accueil-petit.jpg
404 android-accueil.jpg
404 institutionnel.mp4
```

Ce sont les images introuvables déjà signalées. Pour Google :

- `og:image` casse → **les partages WhatsApp et Facebook n'affichent pas
  d'aperçu**. Pour une entreprise qui vend par WhatsApp, c'est le vrai coût.
- `SoftwareApplication.screenshot` pointe dans le vide → Google ne peut pas
  illustrer nos logiciels dans ses résultats.
- Les balises `alt` soignées ne servent à rien sans fichier derrière.

**C'est le seul chantier qui vaut le coup maintenant.** Trois options, à vous :
les captures que vous me donnez, je les refais depuis `ecrans-android-4012/`,
ou on assume.

---

## 4. À quoi s'attendre, sans promesse

| Étape | Délai réaliste |
|---|---|
| Google découvre le sitemap | quelques jours |
| Premières pages indexées | 1 à 3 semaines |
| Premières **impressions** dans Search Console | dès que des pages sont indexées **et** qu'une recherche correspond |
| Premiers clics | quand quelqu'un cherche « PharmaCaisse » ou « caisse pharmacie Kinshasa » et nous trouve |

Un domaine acheté aujourd'hui, dont personne ne parle encore, met **plusieurs
semaines** à sortir de zéro — même parfaitement configuré. Le levier le plus
efficace n'est pas technique : **des liens vers `montherik.com` depuis des pages
que Google connaît déjà** (votre page TikTok, vos profils sociaux, votre
signature WhatsApp professionnelle). Un site vers lequel personne ne renvoie
reste invisible.

---

## 5. Le seul geste qui débloque la page Performance

Tant que la propriété n'est pas **vérifiée**, Search Console n'affiche aucune
donnée, quelle que soit la qualité du site. La marche à suivre est au §4.1 du
`RAPPORT-SEO.md` : propriété de type **Domaine**, enregistrement **TXT** dans
Cloudflare, avec **votre** code — que je ne peux ni deviner ni fabriquer.

Une fois vérifiée et le sitemap envoyé, cette page se remplira d'elle-même. La
revenir consulter tous les jours ne l'accélère pas ; y revenir dans deux
semaines, si.

---

## 6. Incident signalé pendant ce test

En travaillant, j'ai constaté que **mon dossier de travail local avait été
amputé** (`assets/`, `pharmacaisse/`, `dd-spirity/`, `partenaires/` et `.git`
avaient disparu). Cause probable : une manipulation de dossiers lors de la mise
en chemins, la veille.

**Aucune conséquence sur le site en ligne**, qui n'a jamais bougé. J'ai restauré
le dossier en le **reclonant depuis GitHub** : 132 fichiers, commit `d4b4bee`,
arbre identique à celui publié (`git status` vide), et le générateur de sitemap
reproduit le même fichier à l'identique. Vérifié, pas supposé.
