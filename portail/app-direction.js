/* MONTHERIK DIRECTION — tableau de bord : partenaires, clés, factures,
   confirmation des paiements, équipement d’un nouveau partenaire. */
(function () {
  'use strict';
  const P = window.Portail;
  const $ = function (id) { return document.getElementById(id); };
  let filtre = 'toutes';
  let donnees = null;

  function banniere(type, titre, corps) {
    const b = $('banniere');
    if (!type) { b.hidden = true; return; }
    b.hidden = false;
    b.className = 'banniere ' + type;
    b.innerHTML = '<div><div class="titre">' + P.echapper(titre) + '</div><div>' + corps + '</div></div>';
  }

  function etiquetteFacture(statut) {
    if (statut === 'payee') return '<span class="pastille verte">Réglée</span>';
    if (statut === 'impayee') return '<span class="pastille ambre">À encaisser</span>';
    return '<span class="discret">—</span>';
  }

  function afficherChiffres() {
    const t = donnees.totaux;
    $('chiffres-direction').innerHTML = [
      ['Partenaires actifs', t.partenaires_actifs, 'qui peuvent donner des clés'],
      ['Clés données', t.nb_cles, 'toutes durées confondues'],
      ['Encaissé', P.montant(t.encaisse), 'factures confirmées réglées'],
      ['À recevoir', P.montant(t.attendu), 'factures émises, en attente']
    ].map(function (c, i) {
      return '<div class="mini-carte"><div class="etiquette">' + c[0] + '</div>' +
        '<div class="chiffre' + (i === 2 ? ' vert' : ' cyan') + '">' + c[1] + '</div>' +
        '<div class="detail">' + c[2] + '</div></div>';
    }).join('');
  }

  function afficherPartenaires() {
    $('tableau-partenaires').innerHTML = (donnees.partenaires || []).map(function (p) {
      return '<tr class="ligne-cliquable" data-id="' + p.id + '">' +
        '<td><strong>' + P.echapper(p.nom) + '</strong>' + (p.actif ? '' : ' <span class="pastille ambre">Suspendu</span>') + '</td>' +
        '<td class="mono" style="font-size:.82rem">' + P.echapper(p.code_partenaire || '—') + '</td>' +
        '<td class="numerique">' + p.nb_m + '</td><td class="numerique">' + p.nb_y + '</td>' +
        '<td class="numerique">' + P.montant(p.part_montherik) + '</td>' +
        '<td>' + (p.jours_restants != null
          ? '<span class="discret">dans ' + p.jours_restants + ' j</span>' : '—') + '</td>' +
        '<td>' + etiquetteFacture(p.derniere_facture) + '</td></tr>';
    }).join('') || '<tr><td colspan="7" class="discret">Aucun partenaire pour l’instant.</td></tr>';

    Array.prototype.forEach.call(document.querySelectorAll('.ligne-cliquable'), function (l) {
      l.addEventListener('click', function () { ouvrirDetail(l.getAttribute('data-id')); });
    });
  }

  function afficherFactures() {
    // Règle : « Confirmer le paiement » n’apparaît que sur une facture en attente
    // avec au moins une clé vendue — jamais pour rien.
    const liste = (donnees.factures || []).filter(function (f) {
      return filtre === 'toutes' || f.statut === filtre;
    });
    $('tableau-factures').innerHTML = liste.map(function (f) {
      const avecVentes = (f.nb_m + f.nb_y) > 0;
      return '<tr><td><strong>' + P.echapper(f.partenaire) + '</strong></td>' +
        '<td>' + P.dateCourte(f.periode_debut) + ' → ' + P.dateCourte(f.periode_fin) + '</td>' +
        '<td class="numerique">' + (f.nb_m + f.nb_y) + '</td>' +
        '<td class="numerique">' + P.montant(f.part_montherik) + '</td>' +
        '<td>' + etiquetteFacture(f.statut) + '</td>' +
        '<td class="numerique">' + (f.statut === 'impayee' && avecVentes
          ? '<button class="bouton bouton--vert bouton--petit confirmer" data-id="' + f.id + '">Confirmer le paiement</button>'
          : (f.statut === 'payee'
            ? '<span class="discret">reçu le ' + P.dateCourte(f.payee_le) + '</span>'
            : '')) + '</td></tr>';
    }).join('') || '<tr><td colspan="6" class="discret">Aucune facture dans ce filtre.</td></tr>';

    Array.prototype.forEach.call(document.querySelectorAll('.confirmer'), function (b) {
      b.addEventListener('click', async function () {
        try {
          await P.rpc('confirmer_paiement', { p_jeton: P.jetonDirection(), p_facture: b.getAttribute('data-id') });
          banniere('succes', 'Paiement confirmé', 'Le partenaire continue de donner des clés — la facture passe dans les encaissés.');
          await recharger();
        } catch (e) {
          banniere('bloquee', 'Confirmation impossible', P.echapper(e.message));
        }
      });
    });
  }

  async function ouvrirDetail(id) {
    const d = await P.rpc('detail_partenaire', { p_jeton: P.jetonDirection(), p_id: id });
    const p = d.partenaire;
    const zone = $('detail-partenaire');
    zone.hidden = false;
    zone.innerHTML =
      '<div class="carte"><div>' +
      '<h2>' + P.echapper(p.nom) + '</h2>' +
      '<p class="sous-titre">' + d.cles.total + ' clé(s) · prochaine facture dans ' +
        (p.jours_restants != null ? p.jours_restants + ' jour(s)' : '—') + '</p>' +
      '<p class="discret">Code ' + P.echapper(p.code_partenaire || '—') +
      ' · WhatsApp ' + P.echapper(p.whatsapp || '—') +
      ' · clé API <span class="mono">' + P.echapper((p.api_cle || '').slice(0, 12)) + '…</span></p>' +
      (p.vitrine || p.modification
        ? '<p class="discret">Vitrine : ' + (p.vitrine ? '<a href="' + P.echapper(p.vitrine) + '" target="_blank" rel="noopener">ouvrir</a>' : '—') +
          ' · Lien privé : ' + (p.modification ? '<a href="' + P.echapper(p.modification) + '" target="_blank" rel="noopener">ouvrir</a>' : '—') + '</p>'
        : '') +
      '<table style="margin-top:12px"><thead><tr><th>Ses factures</th><th>Période</th><th class="numerique">Clés</th><th class="numerique">Part Montherik</th><th>État</th></tr></thead><tbody>' +
      (d.factures || []).map(function (f) {
        return '<tr><td class="mono" style="font-size:.8rem">' + f.id.slice(0, 8) + '</td><td>' +
          P.dateCourte(f.periode_debut) + ' → ' + P.dateCourte(f.periode_fin) + '</td><td class="numerique">' +
          (f.nb_m + f.nb_y) + '</td><td class="numerique">' + P.montant(f.part_montherik) + '</td><td>' +
          etiquetteFacture(f.statut) + '</td></tr>';
      }).join('') + '</tbody></table>' +
      '<table style="margin-top:12px"><thead><tr><th>Ses dernières clés</th><th>Appareil</th><th>Durée</th><th>Date</th></tr></thead><tbody>' +
      (d.historique || []).slice(0, 12).map(function (k) {
        return '<tr><td class="mono" style="font-size:.8rem">' + P.echapper(k.cle) + '</td><td>' +
          P.echapper(k.appareil) + '</td><td>' + (k.offre === 'Y' ? '1 an' : '1 mois') + '</td><td>' +
          P.dateCourte(k.emise_le) + '</td></tr>';
      }).join('') + '</tbody></table>' +
      '<div class="ligne-actions" style="margin-top:12px">' +
      (p.actif
        ? '<button class="bouton bouton--fantome bouton--petit" id="revoquer" data-id="' + p.id + '">Suspendre ce partenaire</button>'
        : '<button class="bouton bouton--fantome bouton--petit" id="reactiver" data-id="' + p.id + '">Réactiver ce partenaire</button>') +
      '</div></div></div>';
    zone.scrollIntoView({ behavior: 'smooth', block: 'start' });

    const rv = $('revoquer'), ra = $('reactiver');
    if (rv) rv.addEventListener('click', async function () {
      await P.rpc('revoquer_partenaire', { p_jeton: P.jetonDirection(), p_id: p.id });
      await recharger(); ouvrirDetail(p.id);
    });
    if (ra) ra.addEventListener('click', async function () {
      await P.rpc('reactiver_partenaire', { p_jeton: P.jetonDirection(), p_id: p.id });
      await recharger(); ouvrirDetail(p.id);
    });
  }

  // code partenaire calculé par le protocole MTP2 (même protocole que l’app)
  $('nouveau-whatsapp').addEventListener('input', function () {
    try {
      const r = window.encoderCodePartenaire(this.value, 'CD');
      if (r && r.ok) $('nouveau-code').value = r.code;
    } catch (e) { /* mtp2 indisponible : saisie manuelle */ }
  });

  $('creer-partenaire').addEventListener('click', async function () {
    const nom = $('nouveau-nom').value.trim();
    const whatsapp = $('nouveau-whatsapp').value.trim();
    const code = $('nouveau-code').value.trim();
    const vitrine = $('nouveau-vitrine').value.trim();
    const modification = $('nouveau-modification').value.trim();
    if (!nom) { $('message-creation').textContent = 'Le nom du partenaire est requis.'; return; }
    try {
      const r = await P.rpc('creer_partenaire', {
        p_jeton: P.jetonDirection(), p_nom: nom, p_code: code, p_whatsapp: whatsapp,
        p_vitrine: vitrine, p_modification: modification
      });
      const lien = P.BASE + 'portail.html?jeton=' + r.jeton;
      const message = 'Bonjour ' + r.nom + ', voici votre accès à Montherik Partenaire. ' +
        'Ce lien vous est propre et vaut votre mot de passe : gardez-le bien, ne le donnez à personne. Il ouvre votre espace pour donner les clés de PharmaCaisse POS à vos clients. ' +
        lien;
      $('carte-nouveau').hidden = false;
      $('carte-nouveau').innerHTML =
        '<div class="banniere succes" style="margin-top:14px"><div style="width:100%">' +
        '<div class="titre">Partenaire créé — voici ses liens privés</div>' +
        '<div class="mono" style="word-break:break-all;margin:8px 0">' + P.echapper(lien) + '</div>' +
        '<div class="discret">Jeton d’accès : <span class="mono">' + P.echapper(r.jeton) + '</span><br>' +
        'Clé API : <span class="mono">' + P.echapper(r.api_cle || '') + '</span> — conservez-les, ils ne s’affichent qu’une fois.</div>' +
        '<div class="ligne-actions" style="margin-top:10px">' +
        '<a class="bouton bouton--whatsapp bouton--petit" target="_blank" rel="noopener" href="' +
          P.lienWhatsApp(r.whatsapp || whatsapp, message) + '">Envoyer sur WhatsApp</a>' +
        '<button class="bouton bouton--clair bouton--petit" id="copier-lien">Copier le lien</button></div>' +
        '</div></div>';
      $('copier-lien').addEventListener('click', function () {
        P.copierTexte(lien);
      });
      $('message-creation').textContent = '';
      recharger();
    } catch (e) {
      $('message-creation').textContent = e.message;
    }
  });

  $('emettre').addEventListener('click', async function () {
    try {
      const n = await P.rpc('emettre_factures', { p_jeton: P.jetonDirection() });
      $('message-action').textContent = n > 0
        ? n + ' facture(s) émise(s) pour les périodes closes.'
        : 'Aucune période close à facturer pour l’instant.';
      recharger();
    } catch (e) {
      $('message-action').textContent = e.message;
    }
  });
  $('recharger').addEventListener('click', function () { recharger(); });

  Array.prototype.forEach.call(document.querySelectorAll('.filtre'), function (b) {
    b.addEventListener('click', function () {
      filtre = b.getAttribute('data-filtre');
      Array.prototype.forEach.call(document.querySelectorAll('.filtre'), function (x) {
        x.classList.toggle('actif', x === b);
      });
      afficherFactures();
    });
  });

  $('deconnexion').addEventListener('click', function () {
    P.jetonDirection('');
    try { P.Auth.deconnexion(); } catch (e) { /* rien */ }
    $('zone-direction').hidden = true;
    $('connexion').hidden = false;
    $('carte-pin').hidden = true;
    $('carte-google-direction').hidden = false;
    $('message-connexion').textContent = '';
  });

  /* ── accès : lien spécial ?admin=…, ou nom administrateur + code PIN ───── */
  async function ouvrirTableauDeBord() {
    $('connexion').hidden = true;
    $('zone-direction').hidden = false;
    P.signalerDemo();
    await recharger();
  }
  function traiterConnexion() {
    P.rpc('connexion_direction', {
      p_nom: $('admin-nom').value.trim(),
      p_pin: $('admin-pin').value.trim()
    }).then(function (r) {
      P.jetonDirection(r.jeton);
      ouvrirTableauDeBord();
    }).catch(function (e) {
      $('message-pin').textContent = e.message;
    });
  }
  $('connexion-direction').addEventListener('click', traiterConnexion);
  $('admin-pin').addEventListener('keydown', function (e) {
    if (e.key === 'Enter') traiterConnexion();
  });

  /* ── connexion Google (équipe Montherik) ────────────────────────────────── */
  $('btn-google-direction').addEventListener('click', function () {
    $('message-connexion').textContent = '';
    try {
      P.Auth.connexionGoogle();
    } catch (e) {
      $('message-connexion').textContent = 'Impossible de lancer la connexion : ' + e.message;
    }
  });
  $('btn-ancien-pin').addEventListener('click', function (e) {
    e.preventDefault();
    $('carte-google-direction').hidden = true;
    $('carte-pin').hidden = false;
  });
  $('btn-retour-google-dir').addEventListener('click', function (e) {
    e.preventDefault();
    $('carte-pin').hidden = true;
    $('carte-google-direction').hidden = false;
    $('message-pin') && ($('message-pin').textContent = '');
  });

  async function demarrageGoogle() {
    let retour = false;
    try { retour = await P.Auth.sauverSessionDepuisUrl(); } catch (e) { /* rien */ }
    if (!retour && !P.Auth.connecte()) {
      if (/[?#&](code|access_token|error)=/.test(location.search + location.hash)) {
        $('message-connexion').textContent =
          'La connexion Google n’a pas abouti. Réessayez — ou ouvrez avec le nom et le PIN.';
      }
      return false;
    }
    try {
      const r = await P.rpcAuth('connexion_google_direction');
      if (r && r.ok && r.jeton) {
        P.jetonDirection(r.jeton);
        ouvrirTableauDeBord();
        return true;
      }
    } catch (e) {
      $('message-connexion').textContent = /ACCES_REFUSE/.test(e.message)
        ? 'Ce compte Google n’est pas autorisé pour la direction.'
        : e.message;
    }
    return false;
  }

  const params = new URLSearchParams(location.search);
  const lienSpecial = params.get('admin');
  if (lienSpecial) {
    P.jetonDirection(lienSpecial);
    try { history.replaceState(null, '', location.pathname); } catch (e) { /* rien */ }
    ouvrirTableauDeBord();
  } else if (P.jetonDirection()) {
    ouvrirTableauDeBord();
  } else {
    $('connexion').hidden = false;
    $('zone-direction').hidden = true;
    demarrageGoogle();
  }

  async function recharger() {
    try {
      donnees = await P.rpc('etat_direction', { p_jeton: P.jetonDirection() });
    } catch (e) {
      P.jetonDirection('');
      $('zone-direction').hidden = true;
      $('connexion').hidden = false;
      $('message-connexion').textContent = e.message || 'Accès refusé.';
      return;
    }
    banniere(null);
    $('airtel-direction').textContent = donnees.airtel_money_montherik;
    afficherChiffres();
    afficherPartenaires();
    afficherFactures();
  }
})();
