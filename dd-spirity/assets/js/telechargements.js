/* ══════════════════════════════════════════════════════════════════════════════
   MONTHERIK SOFTWARE — les fichiers à télécharger, en un seul endroit
   ──────────────────────────────────────────────────────────────────────────────
   CE FICHIER NE SE MODIFIE PLUS À LA MAIN.

   Il se nourrit de `assets/js/versions.js`, le tableau que lit aussi la page
   dédiée /telecharger.html. Il y avait deux listes de versions — celle-ci et
   versions.js — et elles avaient divergé : le site proposait la 4.0.1 quand la
   page dédiée annonçait la 4.0.12. Une seule liste désormais, donc un seul
   endroit à toucher quand une version paraît : versions.js.

   CE QUI RESTE ICI : la correspondance entre les blocs d'écran
   (`data-tele="stockia:android"`) et la plateforme de versions.js, et la partie
   D.D- SPIRITY, qui n'a pas encore de fichiers publiés.

   RÈGLE : une version publiée dans versions.js apparaît ici automatiquement,
   avec son adresse, sa taille et son empreinte. Une version sans adresse
   affiche « Bientôt disponible » — jamais un lien mort.
   ══════════════════════════════════════════════════════════════════════════════ */
(function () {
  /* la liste publiée, lue à la source */
  var V = (typeof window !== 'undefined' && window.PHARMACAISSE_VERSIONS) || {};

  /* la version courante d'une plateforme : la première de la liste, et
     seulement si elle porte une adresse ET n'est pas retirée. */
  function courante(plateforme) {
    var liste = (V[plateforme] || []).filter(function (v) { return v && !v.retiree; });
    var v = liste[0];
    if (!v || !v.url) return null;
    return {
      url: v.url,
      version: v.version || '',
      taille: v.taille || '',
      sha256: v.sha256 || '',
      /* la version « sans installation » n'existe que si elle est nommée */
      secondaire: v.secondaire && v.secondaire.url
        ? { url: v.secondaire.url, libelle: v.secondaire.libelle || 'Autre format' }
        : { url: '', libelle: 'Version sans installation' }
    };
  }

  function vide() {
    return { url: '', version: '', taille: '', sha256: '',
             secondaire: { url: '', libelle: 'Version sans installation' } };
  }

  window.MONTHERIK_TELECHARGEMENTS = {
    /* ── PHARMACAISSE — la même source que /telecharger.html ── */
    stockia: {
      windows: courante('windows') || vide(),
      android: courante('android') || vide()
    },

    /* ── D.D- SPIRITY — aucun fichier publié pour l'instant.
       Le jour où l'un existera, il s'ajoute à `versions.js` et apparaît ici. ── */
    ddSpirity: { windows: vide(), html: vide(), android: vide() }
  };
})();
