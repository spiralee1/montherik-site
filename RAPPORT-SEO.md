# RAPPORT SEO — montherik.com

> 2026-07-02. Audit fait **avant** modification, corrections minimales ensuite.
> Aucune page redessinée, aucune fonctionnalité retirée, aucun dossier renommé,
> aucun sous-domaine créé, aucune dépendance payante introduite.
> Vérifications faites sur le domaine réel, pas sur des copies locales.

---

## 1. Les sites découverts, et leurs adresses réelles

L'arborescence a été lue dans le dépôt, pas supposée. Il n'y a **qu'un dépôt
publié** (`spiralee1/montherik-site`) et **19 fichiers HTML**, dont 5 ne sont
pas des pages : 4 redirections et un doublon.

| Page | Adresse publique | Rôle | Code |
|---|---|---|---|
| Accueil entreprise | **https://montherik.com/** | site principal, à la racine | 200 |
| PharmaCaisse POS | **https://montherik.com/pharmacaisse/** | logiciel de caisse pharmacie | 200 |
| PharmaCaisse Android | **…/pharmacaisse/pharmacaisse-android.html** | la même caisse sur téléphone | 200 |
| D.D- Spirity | **https://montherik.com/dd-spirity/** | registre du Directeur de Discipline | 200 |
| Spirity Terrain | **…/dd-spirity/dd-spirity-terrain.html** | application Android de terrain | 200 |
| Montherik Partner | **https://montherik.com/partenaires/** | programme partenaire | 200 |
| TikTok | **https://montherik.com/tiktok.html** | page de destination | 200 |
| Contact | **https://montherik.com/contact.html** | | 200 |
| Mentions légales | **https://montherik.com/mentions-legales.html** | | 200 |
| Page 404 | /404.html | servie par GitHub en cas d'erreur | 200 |

**Ce qui n'est pas indexable, et c'est voulu** : `partenaires/admin.html`,
`partenaires/modifier.html` (administration, noindex + Disallow) et
`partenaires/vitrine.html` (le contenu dépend du code du partenaire : noindex).
Les quatre fichiers `pharmacaisse.html`, `pharmacaisse-android.html`,
`dd-spirity.html`, `dd-spirity-terrain.html` à la racine sont des
**redirections** vers les dossiers.

Note d'honnêteté : vous citiez `https://montherik.com/partners/`. Le dossier
réel s'appelle **`partenaires`** (en français, comme le reste du site). Je ne
l'ai pas renommé : vous l'avez interdit, et le renommer casserait les liens déjà
partagés. Si vous préférez `/partners/`, c'est une redirection à ajouter, pas un
renommage — dites-le.

`https://spiralee1.github.io/moderic-site/` **n'est plus le site** : GitHub le
redirige (301) vers `montherik.com` depuis l'installation du domaine. Ces deux
adresses ne peuvent pas se faire concurrence.

---

## 2. Les corrections effectuées

### 2.1 Liens morts (les plus graves — ils bloquaient l'exploration)

| Problème | Occurrences | Correction |
|---|---|---|
| Liens vers `https://partenaires.montherik.com/` — **ce sous-domaine n'a jamais existé** | 10, sur 5 pages | → `https://montherik.com/partenaires/` |
| `/partenaires//` — barre oblique doublée | 4 | → `/partenaires/` |
| `/telecharger.html` — **fichier inexistant** depuis l'espace partenaire | 1 | → `/pharmacaisse/` |
| Liens vers `index.html` au lieu de `/` | toutes les pages | → `/` (forme canonique) |

Ces liens vers un sous-domaine inexistant dataient de mon propre travail de la
veille : quand la décision « pas de sous-domaine » a été prise, j'ai corrigé les
pages produits mais pas les liens du menu. C'est exactement le genre de chose
qu'un robots d'exploration suit jusqu'à une impasse.

### 2.2 Canonical trompeurs (le vrai problème de duplication)

`pharmacaisse-android.html` et `dd-spirity-terrain.html` portaient
`<link rel="canonical" href="…/pharmacaisse/">` et `…/dd-spirity/">`. Autrement
dit : **deux pages déclaraient elles-mêmes être la même que leur page parente.**
Google les traitait comme des doublons et n'en indexait qu'une.

Chacune a désormais **sa propre adresse canonique**. Et `/pharmacaisse/` +
`/pharmacaisse/pharmacaisse.html` — le même contenu sous deux adresses — : la
seconde est devenue une redirection.

Le canonical de l'accueil, qui désignait `/index.html`, désigne maintenant `/`.

### 2.3 Sitemap généré, pas écrit à la main

`sitemap.xml` est produit par **`outils-sitemap.py`**, à relancer après chaque
ajout de page. Il n'inscrit que des URL canoniques, et il **refuse de lui-même** :

- les pages `noindex` ;
- les pages de redirection (meta refresh) ;
- les dossiers d'administration et les fichiers de travail (`_*`) ;
- les doublons, c'est-à-dire toute page dont le canonical désigne une autre
  adresse — c'est cette règle qui a fait tomber le sitemap de 29 à 9 URL.

Les dates `lastmod` viennent de **git**, pas de la date du jour : une date qui
change à chaque exécution apprend aux moteurs que tout le site bouge sans arrêt,
et finit par ne plus être crue.

**9 URL inscrites**, toutes en HTTPS sur `montherik.com`, toutes accessibles sans
authentification :
`/` · `/pharmacaisse/` · `/pharmacaisse/pharmacaisse-android.html` ·
`/dd-spirity/` · `/dd-spirity/dd-spirity-terrain.html` · `/partenaires/` ·
`/tiktok.html` · `/contact.html` · `/mentions-legales.html`.

### 2.4 robots.txt

Autorise tout le public, bloque **seulement** l'administration
(`/partenaires/admin.html`, `/partenaires/modifier.html`), cite le sitemap.
**Aucun CSS, JavaScript ou image n'est bloqué** — les moteurs doivent pouvoir
rendre les pages.

### 2.5 Données structurées

| Page | Type | Vérifié |
|---|---|---|
| Accueil | `Organization` + `WebSite` (reliés par `@id`) | valide |
| PharmaCaisse (×2) | `SoftwareApplication` | valide |
| D.D- Spirity | `SoftwareApplication` | valide |
| Spirity Terrain | `MobileApplication` | valide |
| Partenaires | `WebPage` + `SoftwareApplication` | valide (ajouté) |
| Contact / TikTok | `ContactPage` / `Organization` | valide |

Contrôle d'honnêteté passé sur les 9 blocs : **aucun `aggregateRating`, aucun
`review`, aucun `offers`/`price`** — rien de non vérifiable n'a été inventé.

### 2.6 Redirections

GitHub Pages sert des fichiers statiques : **il ne sait pas répondre 301**. Ce qui
a été fait à la place : `canonical` + `noindex` + `meta refresh` sur les quatre
pages déplacées, et le canonical pour `/index.html`. C'est suffisant pour éviter
le contenu dupliqué ; ce n'est pas un 301. Le détail est dans
`_redirections/README.txt` — et une règle Cloudflare (sans toucher aux DNS)
pourrait le faire proprement, si vous le voulez.

---

## 3. Validation finale — 10 pages, mesurées dans Chromium en 390 px

| Vérification | Résultat |
|---|---|
| Domaine principal accessible | ✅ 200, HTTPS, certificat Let's Encrypt |
| Une adresse publique par site | ✅ 9 URL canoniques |
| Canonical = adresse réelle | ✅ les 9, vérifiées une par une |
| `sitemap.xml` | ✅ 200, 9 `<url>` |
| `robots.txt` | ✅ 200, sitemap cité, rien d'utile bloqué |
| Pages bloquées par erreur | ✅ aucune (seule l'administration est bloquée) |
| Liens internes | ✅ **aucun cassé** sur les 10 pages |
| Métadonnées (titre, description, OG, h1 unique, lang) | ✅ présentes partout |
| Données structurées | ✅ 9 blocs, tous valides |
| Mobile | ✅ **aucun débordement horizontal** en 390 px |
| Erreurs JavaScript | ✅ aucune |

---

## 4. Ce qui reste, et qui demande une intervention humaine

### 4.1 Google Search Console — je ne peux pas le faire à votre place

1. <https://search.google.com/search-console> → **Ajouter une propriété** →
   choisir **« Domaine »** (pas « Préfixe d'URL ») → saisir `montherik.com`.
2. Google affiche un enregistrement **TXT** du type
   `google-site-verification=…`. **Je ne peux pas le deviner ni le fabriquer** :
   il est propre à votre compte et change à chaque tentative.
3. Cloudflare → `montherik.com` → **DNS → Records → Add record** :
   Type `TXT`, Nom `@`, Contenu = la valeur donnée par Google, TTL auto.
   → **DNS only**, pas de proxy sur un TXT.
4. Revenir dans Search Console → **Vérifier**. Compter de quelques minutes à
   quelques heures.
5. **Sitemaps** → ajouter `https://montherik.com/sitemap.xml` → Envoyer.
6. **Inspection de l'URL** : tester les 9 adresses une par une et demander
   l'indexation. C'est lent et limité en quota : commencez par `/`,
   `/pharmacaisse/` et `/dd-spirity/`.

**Bing Webmaster Tools** (<https://www.bing.com/webmasters>) sait importer une
propriété depuis Search Console : faites-le après l'étape 4, puis soumettez le
même sitemap. Bing alimente aussi DuckDuckGo — un seul geste, deux moteurs.
Je n'ai **rien soumis automatiquement** : multiplier les soumissions ne sert à
rien et peut nuire.

### 4.2 Les 26 fichiers absents — cela coûte en SEO, pas seulement en esthétique

**25 images et 1 vidéo** sont référencées et introuvables (voir `TERRITOIRE.md`
§3 bis). Conséquences réelles : `og:image` casse les aperçus de partage,
`SoftwareApplication.screenshot` pointe dans le vide, et les balises `alt` que
j'ai vérifiées ne servent à rien sans fichier derrière.

**Dites-moi laquelle des trois issues vous voulez** : vous me donnez les
captures, je les refais depuis `ecrans-android-4012/`, ou on assume.

### 4.3 Ce que je ne peux pas garantir — la distinction demandée

- **Accessibilité technique** : ✅ **acquise et vérifiée** (HTTP 200, HTTPS).
- **Explorabilité** : ✅ **acquise et vérifiée** (robots, sitemap, liens, aucune
  balise bloquante).
- **Indexation** : ⏳ **possible, et c'est tout.** Google décide seul. Un site
  neuf sans historique et sans lien entrant peut mettre **plusieurs semaines** à
  apparaître, même parfaitement configuré. Je ne promets aucun classement.

Le levier le plus utile à court terme n'est pas technique : **des liens vers
`montherik.com` depuis des pages que Google connaît déjà** (vos profils
sociaux, votre page TikTok, vos messages WhatsApp professionnels). Un domaine
jeune auquel personne ne renvoie reste invisible, quelles que soient ses balises.

### 4.4 Deux points de sécurité, hors SEO

- **Le jeton GitHub donné dans cette conversation est toujours actif**, avec
  `delete_repo`, `admin:org`, `workflow`. À révoquer :
  <https://github.com/settings/tokens>.
- `partenaires/admin.html` répond **200** sur le domaine public. Le `noindex` et
  le `Disallow` empêchent l'indexation, **pas l'accès**. Si la protection est
  côté client, elle se contourne. À traiter avant de communiquer sur l'adresse.

---

## 5. Fichiers créés ou modifiés

**Créés** : `outils-sitemap.py` (générateur, à relancer après chaque page
ajoutée) · `_redirections/README.txt` · le présent rapport.

**Réécrits** : `sitemap.xml` (généré) · `robots.txt` · `pharmacaisse.html`,
`pharmacaisse-android.html`, `dd-spirity.html`, `dd-spirity-terrain.html`,
`pharmacaisse/pharmacaisse.html`, `dd-spirity/dd-spirity.html` (redirections).

**Modifiés pour les métadonnées** : `index.html` (canonical `/`, `WebSite`) ·
`pharmacaisse/index.html`, `pharmacaisse/pharmacaisse-android.html`,
`dd-spirity/index.html`, `dd-spirity/dd-spirity-terrain.html`, `tiktok.html`
(canonical propre) · `partenaires/index.html` (canonical + WebPage) ·
`partenaires/vitrine.html` (canonical + noindex) · plus les liens corrigés dans
`404.html`, `contact.html`, `mentions-legales.html` et les fichiers ci-dessus.

Commit `4fd8ec0`, poussé sur `spiralee1/montherik-site` (branche `main`).
