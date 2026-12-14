/* ══════════════════════════════════════════════════════════════════════════
   MONTHERIK SOFTWARE — les versions publiées, et leurs fichiers
   ──────────────────────────────────────────────────────────────────────────
   C'EST LE SEUL FICHIER À MODIFIER quand une version paraît. La page
   « telecharger.html » lit ce tableau et se dessine toute seule : les portes
   Windows / Android, la version retenue, le lien du fichier, sa taille, son
   empreinte.

   UNE VERSION SANS LIEN EST AFFICHÉE « LIEN À VENIR » : on peut donc annoncer la
   version courante — 4.0.12 aujourd'hui — avant que son fichier soit déposé,
   sans écrire une adresse qui n'existe pas encore. Le jour du dépôt, on remplit
   `url`, `taille` et `sha256` : le bouton apparaît, rien d'autre à toucher.

   TROIS RÈGLES DE TENUE, à respecter à chaque publication :
     1. une version nouvelle se met EN HAUT de sa liste : c'est la première que
        le visiteur voit, et celle que le bouton « Télécharger » du site sert ;
     2. on écrit toujours la taille ET le sha256 : c'est ce qui permet au
        visiteur de vérifier que le fichier reçu est bien le nôtre
        (Windows : certutil -hashfile <fichier> SHA256) ;
     3. on ne supprime pas une version, on la garde : une pharmacie peut avoir
        besoin de réinstaller celle qu'elle utilise. Une version retirée se
        marque `retiree: true` et n'est plus proposée.

   L'ADRESSE D'UN FICHIER est celle d'une Release GitHub :
     https://github.com/<compte>/<dépôt>/releases/download/<étiquette>/<fichier>
   ══════════════════════════════════════════════════════════════════════════ */
/* Les blocs des pages écrivent data-tele="stockia:android" et
   data-tele="stockia:windows" : « stockia » est le nom d'atelier du produit, il
   est resté dans le HTML. On publie donc les deux clés, qui pointent sur les
   MÊMES listes — sans quoi le bouton de la page produit ne trouvait rien et
   restait sur « Bientôt disponible ». */
window.PHARMACAISSE_VERSIONS = {

  /* ── ce qui ne change pas d'une version à l'autre ── */
  application: {
    nom: 'PharmaCaisse POS',
    editeur: 'Montherik Software',
    paquet: 'com.montherik.pharmacaisse',
    /* Une seule version à l'écran. Le client : « les anciennes versions peuvent
       être source de complication pour l'utilisateur ». On garde la trace des
       fichiers publiés dans les listes ci-dessous — rien ne se perd — mais la page
       ne montre QUE la version courante. Passer à true les réafficherait toutes. */
    afficherAnciennes: false,
    depot: 'https://github.com/kisalu-service/pharmacaisse-telechargements',
    page: 'pharmacaisse-pos.html'
  },

  /* ── ANDROID ──
     La plus récente en premier. `taille` et `sha256` peuvent rester vides : le lien
     s'affiche quand même, la ligne technique disparaît simplement. */
  android: [
    {
      version: '4.0.16',
      date: '2026-12-13',
      /* 61,8 Mo = 64 815 210 octets ÷ 1 048 576. C'est la convention déjà
         utilisée par toutes les autres lignes de ce fichier, et c'est celle que
         Windows affiche dans les propriétés d'un fichier. Le même fichier fait
         64,8 Mo en mégaoctets DÉCIMAUX (÷ 1 000 000) : annoncer « 64,8 Mo » ici
         ferait croire à un fichier plus gros qu'il n'est.

         La valeur de cette ligne avait été recopiée d'un AUTRE fichier — celui
         produit par la chaîne de fabrication du dépôt privé (117 795 383
         octets). Le fichier réellement servi aux visiteurs est celui du dépôt
         public, et il fait 64 815 210 octets. C'est celui-là qu'on annonce. */
      taille: '61,8 Mo',
      sha256: '06129b608f12e23de1917b9dcb5f53299958ab4ea9dbc7a715370226fc9c5623',
      note: 'Le numéro d’assistance est à jour : +243 983 009 563.',
      /* 4.0.16 : le +243 808 097 202, qui ne répondait plus, a été remplacé
         PARTOUT — code de l'application, configuration de compilation, secrets
         de la CI et poste Windows. Le numéro actif est +243 983 009 563.
         Taille et empreinte mesurées sur CE fichier, téléchargé comme le fait
         un visiteur (117 795 383 octets, somme 3b70a733…). */
      url: 'https://github.com/kisalu-service/pharmacaisse-telechargements/releases/download/android-4.0.16/PharmaCaisse-POS-Android-4.0.16.apk'
    },
    {
      version: '4.0.15',
      date: '2026-12-13',
      taille: '61,8 Mo',
      sha256: '94c1c6f1432892298a94b2916d09ca646189028129acede587eb264d90f57147',
      note: 'Pour réinstaller la version précédente (ancien numéro d’assistance).',
      /* ── L'ADRESSE QUI MARCHE POUR UN VISITEUR ──
         Le code source de PharmaCaisse est sur un dépôt PRIVÉ
         (kisalu-service/stockia-caisse-windows-pc) : une adresse de Release
         prise là renvoie 404 à quiconque n'a pas de compte — donc à tout le
         monde. Le fichier est donc servi depuis le dépôt PUBLIC de
         téléchargement (pharmacaisse-telechargements), qui ne contient que les
         fichiers d'installation.

         C'est le fichier .apk DIRECT : pas d'archive .zip, pas de page
         intermédiaire, pas de compte. Vérifié sans jeton, en se faisant passer
         pour un visiteur : HTTP 200, application/vnd.android.package-archive.

         On nomme la version dans l'adresse plutôt que d'utiliser « latest » :
         l'adresse reste valable même le jour où une version plus récente
         paraît. */
      url: 'https://github.com/kisalu-service/pharmacaisse-telechargements/releases/download/android-4.0.15/PharmaCaisse-POS-Android-4.0.15.apk'
    },
    {
      version: '4.0.12',
      date: '2026-12-04',
      taille: '61,8 Mo',
      sha256: 'dbc14006aeffce49552d9d7711b0ebfd43b31b76628f8dd75e660713f95c4ddb',
      note: 'Pour réinstaller la version précédente.',
      url: 'https://github.com/kisalu-service/pharmacaisse-telechargements/releases/download/android-4.0.12/PharmaCaisse-POS-Android-4.0.12.apk'
    },
    {
      version: '4.0.10',
      date: '2026-12-03',
      taille: '61,8 Mo',
      sha256: '7fff442aab941ddf2cab754f384238a6e88d7c74308e8e62634b3cc937f2b4e6',
      note: 'Pour réinstaller la version précédente.',
      url: 'https://github.com/kisalu-service/pharmacaisse-telechargements/releases/download/android-4.0.10/PharmaCaisse-POS-Android-4.0.10.apk'
    },
    {
      version: '4.0.5',
      date: '2026-12-02',
      taille: '112 Mo',
      sha256: 'd3cc69563811d317a33b67e7be09f226b12f06715c10cc304b88ab6e6e2adcf8',
      note: 'La dernière version publiée — utilisable tout de suite.',
      url: 'https://github.com/kisalu-service/pharmacaisse-telechargements/releases/download/android-4.0.5/PharmaCaisse-POS-Android-4.0.5.apk'
    },
    {
      version: '4.0.4',
      date: '2026-12-02',
      taille: '112 Mo',
      sha256: '',
      note: 'Pour réinstaller une version précédente.',
      url: 'https://github.com/kisalu-service/pharmacaisse-telechargements/releases/download/android-4.0.4/PharmaCaisse-POS-Android-4.0.4.apk'
    },
    {
      version: '4.0.3',
      date: '2026-12-02',
      taille: '112 Mo',
      sha256: '',
      note: '',
      url: 'https://github.com/kisalu-service/pharmacaisse-telechargements/releases/download/android-4.0.3/PharmaCaisse-POS-Android-4.0.3.apk'
    },
    {
      version: '4.0.2',
      date: '2026-12-02',
      taille: '112 Mo',
      sha256: '',
      note: '',
      url: 'https://github.com/kisalu-service/pharmacaisse-telechargements/releases/download/android-4.0.2/PharmaCaisse-POS-Android-4.0.2.apk'
    },
    {
      version: '4.0.1',
      date: '2026-12-01',
      taille: '112 Mo',
      sha256: 'd1d87d5206e624f15aa2dc68d3c99858c3af0832811009aa0c8823be528e6e52',
      note: 'La première version publiée.',
      url: 'https://github.com/kisalu-service/pharmacaisse-telechargements/releases/download/android-4.0.1/PharmaCaisse-POS-Android-4.0.1.apk'
    }
  ],

  /* ── WINDOWS ──
     L'installeur du poste existe (4.0.19, publié), mais sur le dépôt PRIVÉ du
     code : son adresse renverrait 404 à un visiteur. Il sera déclaré ici le
     jour où le fichier sera déposé sur le dépôt PUBLIC de téléchargement.
     D'ici là, la page affiche « Bientôt disponible » — jamais un lien mort. */
  windows: []

  /* ── UNE VERSION PARAÎT ? ──
     Android 4.0.12, par exemple — il suffit de la poser en tête de `android` :

       { version: '4.0.10', date: '2026-12-10', taille: '112 Mo',
         sha256: '…', note: 'La version courante.',
         url: 'https://github.com/kisalu-service/pharmacaisse-telechargements/releases/download/android-4.0.10/PharmaCaisse-POS-Android-4.0.10.apk' }

     Tant que la Release n'existe pas, ce lien renverrait une erreur : on ne
     déclare donc une version QU'APRÈS l'avoir publiée sur GitHub. */
};

/* ── LES CLÉS ATTENDUES PAR LE HTML ──
   Après la déclaration, pour ne pas dupliquer les listes : `stockia` EST le
   produit PharmaCaisse. Les deux noms désignent le même tableau.
   (`application.depot` plus bas indique le dépôt public qui sert les fichiers.) */
window.PHARMACAISSE_VERSIONS.stockia = {
  android: window.PHARMACAISSE_VERSIONS.android,
  windows: window.PHARMACAISSE_VERSIONS.windows
};
