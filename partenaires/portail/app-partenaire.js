/* PORTAIL — écran partenaire : menu Accueil / Ventes / Facture / Rapports /
   Liens / API / Contact. Émettre une clé, suivre ses ventes, régler sa facture,
   piloter ses liens et sa clé API. */
(function () {
  'use strict';
  const P = window.Portail;
  const $ = function (id) { return document.getElementById(id); };

  let etat = null;
  let derniereCle = null;

  /* ── menu ─────────────────────────────────────────────────────────────── */
  const VUES = ['accueil', 'ventes', 'facture', 'rapports', 'liens', 'api', 'contact'];
  function ouvrirVue(nom) {
    VUES.forEach(function (v) {
      const el = $('vue-' + v);
      if (el) el.hidden = (v !== nom);
    });
    Array.prototype.forEach.call(document.querySelectorAll('.barre-nav button'), function (b) {
      b.classList.toggle('actif', b.getAttribute('data-vue') === nom);
    });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }
  Array.prototype.forEach.call(document.querySelectorAll('.barre-nav button'), function (b) {
    b.addEventListener('click', function () { ouvrirVue(b.getAttribute('data-vue')); });
  });

  function banniere(type, titre, corps) {
    const b = $('banniere');
    if (!type) { b.hidden = true; return; }
    b.hidden = false;
    b.className = 'banniere ' + type;
    b.innerHTML = '<div><div class="titre">' + P.echapper(titre) + '</div><div>' + corps + '</div></div>';
  }

  /* ── accueil : compte à rebours + génération ──────────────────────────── */
  function afficherAccueil() {
    const pc = etat.periode_courante;
    $('compte-a-rebours').textContent = pc.jours_restants + ' jour' + (pc.jours_restants > 1 ? 's' : '');
    $('compte-detail').textContent = 'facture de la période du ' + P.dateCourte(pc.debut) +
      ' au ' + P.dateCourte(pc.fin);
    $('mois-part').textContent = P.montant(pc.ma_part);
    $('mois-detail').textContent = pc.nb_m + ' mensuelle(s) + ' + pc.nb_y + ' annuelle(s) ce cycle';
  }

  /* ── ventes ───────────────────────────────────────────────────────────── */
  function afficherVentes() {
    const t = etat.totaux;
    $('ventes-chiffres').innerHTML = [
      ['Clés mensuelles', t.nb_m], ['Clés annuelles', t.nb_y], ['Total vendu', t.total]
    ].map(function (c) {
      return '<div class="mini-carte"><div class="etiquette">' + c[0] + '</div>' +
        '<div class="chiffre cyan">' + c[1] + '</div></div>';
    }).join('');

    $('historique').innerHTML = (etat.historique || []).map(function (k) {
      return '<tr><td class="mono" style="font-size:.82rem">' + P.echapper(k.cle) + '</td><td>' +
        P.echapper(k.appareil) + '</td><td>' + k.offre + '</td><td>' + P.dateCourte(k.emise_le) + '</td></tr>';
    }).join('') || '<tr><td colspan="4" class="discret">Aucune vente pour l’instant.</td></tr>';

    const lignes = [
      ['Mensuelle (M)', t.nb_m, t.nb_m * 6.00, t.nb_m * 8.99],
      ['Annuelle (Y)', t.nb_y, t.nb_y * 60.00, t.nb_y * 89.99]
    ];
    $('totaux-offres').innerHTML = lignes.map(function (l) {
      return '<tr><td><strong>' + l[0] + '</strong></td><td class="numerique">' + l[1] +
        '</td><td class="numerique">' + P.montant(l[2]) + '</td><td class="numerique">' + P.montant(l[3]) + '</td></tr>';
    }).join('');
  }

  /* ── facture : le bouton « J’ai réglé » ouvre le combiné téléphonique ─── */
  function afficherFacture() {
    const f = etat.facture_courante;
    const corps = $('facture-corps');
    const airtel = etat.airtel_money_montherik;
    const numTel = airtel.replace(/[^\d+]/g, '');

    if (f && f.statut === 'impayee') {
      corps.innerHTML =
        '<div class="banniere attente"><div><div class="titre">Facture à régler</div>' +
        '<div>Période du ' + P.dateCourte(f.periode_debut) + ' au ' + P.dateCourte(f.periode_fin) +
        ' — échéance ' + P.dateCourte(f.due_le) + '.</div></div></div>' +
        '<table><tbody>' +
        '<tr><td>Clés mensuelles</td><td class="numerique">' + f.nb_m + '</td></tr>' +
        '<tr><td>Clés annuelles</td><td class="numerique">' + f.nb_y + '</td></tr>' +
        '<tr><td><strong>Part Montherik (60 %) à verser</strong></td><td class="numerique"><strong>' +
          P.montant(f.part_montherik) + '</strong></td></tr>' +
        '<tr><td>Votre part (40 %)</td><td class="numerique">' + P.montant(f.part_partenaire) + '</td></tr>' +
        '</tbody></table>' +
        '<p class="discret" style="margin:12px 0">Réglez par Airtel Money au <strong>' +
          P.echapper(airtel) + '</strong>, puis signalez votre règlement :</p>' +
        '<div class="ligne-actions">' +
        '<a class="bouton tele" href="tel:' + numTel + '">J’ai réglé — appeler Montherik</a>' +
        '<a class="bouton whatsapp" target="_blank" rel="noopener" href="' +
          P.lienWhatsApp(airtel, 'Bonjour, je viens de régler la facture du portail d’abonnements (' +
            P.montant(f.part_montherik) + ', période du ' + P.dateCourte(f.periode_debut) +
            '). Voici la capture du paiement.') + '">Envoyer la preuve sur WhatsApp</a>' +
        '</div>';
    } else if (f && f.statut === 'payee') {
      corps.innerHTML =
        '<div class="banniere succes"><div><div class="titre">Facture réglée</div>' +
        '<div>Période du ' + P.dateCourte(f.periode_debut) + ' au ' + P.dateCourte(f.periode_fin) +
        ' — soldée le ' + P.dateCourte(f.payee_le) + '. Le portail reste ouvert.</div></div></div>';
    } else {
      corps.innerHTML =
        '<div class="banniere info"><div><div class="titre">Aucune facture</div>' +
        '<div>Votre première facture tombera à la fin de votre cycle de 30 jours, ' +
        'et seulement si vous avez vendu au moins une clé.</div></div></div>';
    }

    $('factures-passees').innerHTML = (etat.factures || []).map(function (x) {
      return '<tr><td>' + P.dateCourte(x.periode_debut) + ' → ' + P.dateCourte(x.periode_fin) +
        '</td><td class="numerique">' + (x.nb_m + x.nb_y) + '</td><td class="numerique">' +
        P.montant(x.part_montherik) + '</td><td>' +
        (x.statut === 'payee' ? '<span class="pastille verte">Payée</span>' : '<span class="pastille ambre">À régler</span>') +
        '</td></tr>';
    }).join('') || '<tr><td colspan="4" class="discret">Aucune facture passée.</td></tr>';
  }

  /* ── rapports : barres de progression ─────────────────────────────────── */
  function barre(libelle, valeur, total, couleur, texte) {
    const pct = total > 0 ? Math.round(valeur / total * 100) : 0;
    return '<div class="progression"><div class="ligne"><span><strong>' + libelle +
      '</strong></span><span>' + texte + '</span></div>' +
      '<div class="piste"><div class="rempli ' + couleur + '" style="width:' + Math.max(pct, 1) + '%"></div></div></div>';
  }
  function afficherRapports() {
    const t = etat.totaux, pc = etat.periode_courante;
    const totalCles = t.total || 1;
    $('barres-formules').innerHTML =
      barre('Mensuelle — 14,99 $', t.nb_m, totalCles, 'vert', t.nb_m + ' clé(s) · ' + Math.round(t.nb_m / totalCles * 100) + ' %') +
      barre('Annuelle — 149,99 $', t.nb_y, totalCles, '', t.nb_y + ' clé(s) · ' + Math.round(t.nb_y / totalCles * 100) + ' %') +
      '<p class="discret">Cycle en cours (' + P.dateCourte(pc.debut) + ' → ' + P.dateCourte(pc.fin) +
      ') : ' + pc.nb_m + ' mensuelle(s), ' + pc.nb_y + ' annuelle(s).</p>';

    const maPart = t.nb_m * 6.00 + t.nb_y * 60.00;
    const partM = t.nb_m * 8.99 + t.nb_y * 89.99;
    const totalArgent = (maPart + partM) || 1;
    $('barres-montants').innerHTML =
      barre('Votre part (40 %)', maPart, totalArgent, 'vert', P.montant(maPart)) +
      barre('Part Montherik (60 %)', partM, totalArgent, 'nuit', P.montant(partM)) +
      '<p class="discret">Chiffre d’affaires des licences : ' + P.montant(maPart + partM) +
      ' — votre part cumulée de ce cycle : ' + P.montant(pc.ma_part) + '.</p>';
  }

  /* ── mes liens ────────────────────────────────────────────────────────── */
  function afficherLiens() {
    const liens = etat.liens || {};
    const cases = [
      ['Ma vitrine', liens.vitrine, 'La page publique de mon officine.'],
      ['Modifier mon numéro / ma vitrine', liens.modification, 'Lien privé — le garde précieusement.'],
      ['Télécharger l’APK du portail', liens.apk_portail, 'L’application Android de l’espace partenaire.'],
      ['Mon espace partenaire', liens.portail, 'Ce lien ouvre directement votre portail.']
    ];
    $('liste-liens').innerHTML = cases.map(function (c) {
      const adresse = c[1] || '— à configurer par Montherik —';
      return '<div class="carte-lien"><div class="pastille-icone">' +
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M10 14 21 3M15 3h6v6" stroke-linecap="round" stroke-linejoin="round"/></svg>' +
        '</div><div class="corps"><div class="titre">' + c[0] + '</div>' +
        '<div class="adresse">' + P.echapper(adresse) + '</div>' +
        '<div class="discret" style="font-size:.8rem">' + c[2] + '</div></div>' +
        (c[1] ? '<a class="bouton fantome petit" target="_blank" rel="noopener" href="' +
          P.echapper(c[1]) + '">Ouvrir</a>' : '') + '</div>';
    }).join('');
  }

  /* ── API ──────────────────────────────────────────────────────────────── */
  function afficherApi() {
    $('cle-api').textContent = (etat.api && etat.api.cle) || '—';
    $('exemple-api').textContent =
'POST ' + (P.SUPABASE ? P.SUPABASE.url : 'https://VOTRE-PROJET.supabase.co') + '/rest/v1/rpc/generer_cle_api\n' +
'Content-Type: application/json\n' +
'apikey: <votre clé publique Supabase>\n\n' +
'{\n' +
'  "p_cle_api": "' + ((etat.api && etat.api.cle) || 'VOTRE_CLE_API') + '",\n' +
'  "p_appareil": "PC-A1B2C3D4E5F6",\n' +
'  "p_offre": "M"\n' +
'}\n\n' +
'→ réponse : { "cle": "STOCKIA-M-20270114-A1B2C3D4E5F6", "expire_le": "2027-01-14", ... }';
  }

  /* ── contact ──────────────────────────────────────────────────────────── */
  function afficherContact() {
    const numero = '+243983009563';
    $('contact-whatsapp').href = P.lienWhatsApp(numero,
      'Bonjour Montherik, je vous contacte depuis mon espace partenaire (' +
      ((etat && etat.partenaire && etat.partenaire.nom) || '') + ').');
    $('contact-tel').href = 'tel:' + numero;
    $('contact-email').href = 'mailto:contact@montherik.com?subject=' +
      encodeURIComponent('Assistance portail partenaire') + '&body=' +
      encodeURIComponent('Bonjour Montherik,\n\nPartenaire : ' +
        ((etat && etat.partenaire && etat.partenaire.nom) || '') + '\n\n');
  }

  /* ── génération de clé (accueil) ──────────────────────────────────────── */
  $('generer').addEventListener('click', async function () {
    const appareil = $('appareil').value.trim();
    const offre = document.querySelector('input[name=offre]:checked').value;
    $('message-generation').textContent = 'Calcul de la clé…';
    $('message-generation').className = 'discret clignote';
    try {
      const r = await P.rpc('generer_cle', { p_jeton: P.jetonPartenaire(), p_appareil: appareil, p_offre: offre });
      derniereCle = r;
      $('message-generation').textContent = '';
      $('message-generation').className = 'discret';
      $('carte-cle').hidden = false;
      $('cle-formule').textContent = offre === 'Y' ? 'Formule annuelle — 365 jours' : 'Formule mensuelle — 30 jours';
      $('cle-valeur').textContent = r.cle;
      $('cle-expiration').textContent = 'Valable jusqu’au ' + P.dateCourte(r.expire_le) +
        ' · votre part ' + P.montant(r.part_partenaire) + ' · part Montherik ' + P.montant(r.part_montherik);
      $('carte-cle').scrollIntoView({ behavior: 'smooth', block: 'center' });
      recharger();
    } catch (e) {
      $('message-generation').textContent = e.message;
      $('message-generation').className = 'discret';
      $('message-generation').style.color = '#B3261E';
    }
  });

  $('copier-cle').addEventListener('click', function () {
    if (!derniereCle) return;
    navigator.clipboard.writeText(derniereCle.cle).then(function () {
      $('copier-cle').textContent = 'Clé copiée';
      setTimeout(function () { $('copier-cle').textContent = 'Copier la clé'; }, 2000);
    });
  });

  $('envoyer-whatsapp').addEventListener('click', function () {
    if (!derniereCle) return;
    const numero = $('numero-client').value.trim() || (etat && etat.partenaire.whatsapp) || '';
    const message = 'Bonjour, voici la clé d’activation PharmaCaisse POS pour votre poste ' +
      (derniereCle.appareil || '') + ' :\n\n' + derniereCle.cle +
      '\n\nFormule ' + (derniereCle.offre === 'Y' ? 'annuelle' : 'mensuelle') +
      ', valable jusqu’au ' + P.dateCourte(derniereCle.expire_le) +
      '.\nDans le logiciel : Paramètres → Licence → coller la clé → Activer.\n\n' +
      etat.partenaire.nom + ' · assistance WhatsApp +243 983 009 563';
    window.open(P.lienWhatsApp(numero, message), '_blank');
  });

  /* ── liens : modifier son numéro WhatsApp ─────────────────────────────── */
  $('nouveau-numero').addEventListener('input', function () {
    try {
      const r = window.encoderCodePartenaire(this.value, 'CD');
      if (r && r.ok) $('nouveau-code').value = r.code;
    } catch (e) { /* saisie manuelle si mtp2 indisponible */ }
  });
  $('enregistrer-numero').addEventListener('click', async function () {
    try {
      const r = await P.rpc('modifier_whatsapp', {
        p_jeton: P.jetonPartenaire(),
        p_numero: $('nouveau-numero').value.trim(),
        p_code: $('nouveau-code').value.trim()
      });
      $('message-numero').textContent = 'Enregistré. Votre nouveau code partenaire : ' + r.code_partenaire;
      recharger();
    } catch (e) {
      $('message-numero').textContent = e.message;
    }
  });

  /* ── API : copier / régénérer ─────────────────────────────────────────── */
  $('copier-api').addEventListener('click', function () {
    const cle = (etat && etat.api && etat.api.cle) || '';
    navigator.clipboard.writeText(cle).then(function () {
      $('copier-api').textContent = 'Clé copiée';
      setTimeout(function () { $('copier-api').textContent = 'Copier la clé'; }, 2000);
    });
  });
  $('regenerer-api').addEventListener('click', async function () {
    const nouvelle = await P.rpc('regenerer_cle_api', { p_jeton: P.jetonPartenaire() });
    if (etat && etat.api) etat.api.cle = nouvelle;
    afficherApi();
    $('message-api').textContent = 'Nouvelle clé : les anciennes demandes ne fonctionnent plus.';
    recharger();
  });

  $('deconnexion').addEventListener('click', function () {
    P.jetonPartenaire('');
    location.href = 'index.html';
  });

  /* ── chargement ───────────────────────────────────────────────────────── */
  async function recharger() {
    try {
      etat = await P.rpc('etat_partenaire', { p_jeton: P.jetonPartenaire() });
    } catch (e) {
      banniere('bloquee', 'Jeton refusé', P.echapper(e.message) + ' — vérifiez le lien reçu de Montherik, ou <a href="index.html">revenez à l’accueil</a>.');
      return;
    }
    $('entete-nom').textContent = 'Espace de ' + etat.partenaire.nom +
      (etat.partenaire.code_partenaire ? ' · code ' + etat.partenaire.code_partenaire : '');
    const g = etat.generation;
    if (!g.ouverte) {
      banniere('bloquee', 'Génération suspendue', P.echapper(g.motif));
      $('generer').disabled = true;
    } else {
      banniere(null);
      $('generer').disabled = false;
    }
    afficherAccueil();
    afficherVentes();
    afficherFacture();
    afficherRapports();
    afficherLiens();
    afficherApi();
    afficherContact();
  }

  recharger();
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(function () {});
  let differe = null;
  window.addEventListener('beforeinstallprompt', function (e) {
    e.preventDefault(); differe = e;
    const b = $('installer'); b.hidden = false;
    b.addEventListener('click', function () { differe.prompt(); });
  });
})();
