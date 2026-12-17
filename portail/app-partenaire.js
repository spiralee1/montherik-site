/* MONTHERIK PARTENAIRE — écrans de l’application.
   Connexion par le lien du partenaire, puis : donner une clé, voir ses ventes,
   sa part de gains, sa facture, ses liens, son API, l’aide. */
(function () {
  'use strict';
  const P = window.Portail;
  const $ = function (id) { return document.getElementById(id); };

  let etat = null;
  let derniereCle = null;

  /* ── écrans : connexion puis application ───────────────────────────────── */
  function afficherApplication() {
    $('ecran-connexion').hidden = true;
    $('app').hidden = false;
    P.signalerDemo();
    recharger();
  }
  function afficherConnexion() {
    $('app').hidden = true;
    $('ecran-connexion').hidden = false;
  }

  /* un lien complet ou un jeton nu : les deux sont acceptés */
  function extraireJeton(texte) {
    const t = String(texte || '').trim();
    if (!t) return '';
    try {
      const u = new URL(t, location.href);
      const q = u.searchParams.get('jeton') || u.searchParams.get('lien');
      if (q) return q;
    } catch (e) { /* ce n’est pas une adresse */ }
    return t.replace(/[^\w-]/g, '');
  }

  $('btn-connexion').addEventListener('click', function () {
    const jeton = extraireJeton($('champ-lien').value);
    const err = $('message-connexion');
    if (jeton.length < 6) {
      err.textContent = 'Collez le lien reçu à la création de votre vitrine (il contient votre accès).';
      return;
    }
    err.textContent = 'Connexion…';
    P.jetonPartenaire(jeton);
    afficherApplication();
  });
  $('champ-lien').addEventListener('keydown', function (e) {
    if (e.key === 'Enter') $('btn-connexion').click();
  });
  $('btn-coller').addEventListener('click', function () {
    if (navigator.clipboard && navigator.clipboard.readText) {
      navigator.clipboard.readText().then(function (t) {
        $('champ-lien').value = t;
        $('btn-connexion').click();
      }, function () {
        $('message-connexion').textContent = 'Collez vous-même le lien dans le champ.';
      });
    }
  });

  /* ── connexion Google : le remplaçant du lien-mot de passe ─────────────── */
  function afficherCarte(id) {
    ['carte-google', 'carte-lien', 'carte-premiere'].forEach(function (c) {
      $(c).hidden = (c !== id);
    });
    $('message-connexion') && ($('message-connexion').textContent = '');
    $('message-premiere') && ($('message-premiere').textContent = '');
  }
  $('btn-google').addEventListener('click', function () {
    $('message-connexion').textContent = '';
    try {
      P.Auth.connexionGoogle();
    } catch (e) {
      $('message-connexion').textContent = 'Impossible de lancer la connexion : ' + e.message;
    }
  });
  $('btn-ancien-lien').addEventListener('click', function (e) {
    e.preventDefault();
    afficherCarte('carte-lien');
  });
  $('btn-retour-google').addEventListener('click', function (e) {
    e.preventDefault();
    afficherCarte('carte-google');
  });
  $('btn-deconnexion-premiere').addEventListener('click', function (e) {
    e.preventDefault();
    P.Auth.deconnexion();
    location.reload();
  });

  function slugifier(s) {
    return String(s || '').toLowerCase().normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-+|-+$/g, '').slice(0, 40) || 'partenaire';
  }

  $('btn-creer-compte').addEventListener('click', async function () {
    const err = $('message-premiere');
    const nom = $('prem-nom').value.trim();
    const wa = $('prem-wa').value.trim();
    if (nom.length < 2) { err.textContent = 'Indiquez le nom de votre commerce.'; return; }
    if (wa.replace(/\D/g, '').length < 8) { err.textContent = 'Indiquez votre numéro WhatsApp (avec l’indicatif du pays).'; return; }
    const pays = $('prem-pays').value;
    const code = window.encoderCodePartenaire ? window.encoderCodePartenaire(wa, pays) : null;
    if (!code || !code.ok) {
      err.textContent = (code && code.message) || 'Numéro WhatsApp invalide.'; return;
    }
    this.disabled = true;
    err.textContent = 'Création de votre espace…';
    try {
      const r = await P.rpcAuth('creer_compte_partenaire', {
        p_nom: nom, p_whatsapp: code.numero, p_code: code.code, p_slug: slugifier(nom)
      });
      if (r && r.ok) {
        P.jetonPartenaire(r.jeton);
        afficherApplication();
      } else {
        err.textContent = (r && r.message) || 'Création impossible.';
      }
    } catch (e) {
      err.textContent = e.message;
    }
    this.disabled = false;
  });

  /* Au retour de Google : quel est mon compte ? */
  async function demarrageGoogle() {
    if (P.estDemo()) { afficherConnexion(); return; }
    let retour = false;
    try { retour = await P.Auth.sauverSessionDepuisUrl(); } catch (e) { /* rien */ }
    if (!retour && !P.Auth.connecte()) {
      afficherConnexion();
      afficherCarte('carte-google');
      if (/[?#&](code|access_token|error)=/.test(location.search + location.hash)) {
        $('message-connexion').textContent =
          'La connexion Google n’a pas abouti. Réessayez — ou utilisez votre lien de connexion.';
      }
      return;
    }
    try {
      const e = await P.rpcAuth('etat_compte');
      if (e.statut === 'lie' && e.jeton) {
        P.jetonPartenaire(e.jeton);
        afficherApplication();
      } else if (e.statut === 'direction') {
        afficherConnexion();
        afficherCarte('carte-google');
        $('message-connexion').textContent =
          'Ce compte Google est un compte direction : ouvrez l’application Montherik Direction.';
      } else {
        afficherConnexion();
        afficherCarte('carte-premiere');
      }
    } catch (e) {
      afficherConnexion();
      afficherCarte('carte-google');
      if (!/NON_CONNECTE/.test(e.message)) {
        $('message-connexion').textContent = e.message;
      }
    }
  }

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

  /* ── accueil : le cycle en cours + donner une clé ─────────────────────── */
  function afficherAccueil() {
    const pc = etat.periode_courante;
    $('compte-a-rebours').textContent = pc.jours_restants + ' jour' + (pc.jours_restants > 1 ? 's' : '');
    $('compte-detail').textContent = 'facture de la période du ' + P.dateCourte(pc.debut) +
      ' au ' + P.dateCourte(pc.fin);
    $('mois-part').textContent = P.montant(pc.ma_part);
    $('mois-detail').textContent = pc.nb_m + ' clé(s) 1 mois + ' + pc.nb_y + ' clé(s) 1 an';
  }

  /* ── ventes ───────────────────────────────────────────────────────────── */
  function afficherVentes() {
    const t = etat.totaux;
    $('ventes-chiffres').innerHTML = [
      ['Clés 1 mois', t.nb_m], ['Clés 1 an', t.nb_y], ['Total', t.total]
    ].map(function (c) {
      return '<div class="mini-carte"><div class="etiquette">' + c[0] + '</div>' +
        '<div class="chiffre cyan">' + c[1] + '</div></div>';
    }).join('');

    $('historique').innerHTML = (etat.historique || []).map(function (k) {
      return '<tr><td class="mono" style="font-size:.82rem">' + P.echapper(k.cle) + '</td><td>' +
        P.echapper(k.appareil) + '</td><td>' + (k.offre === 'Y' ? '1 an' : '1 mois') + '</td><td>' +
        P.dateCourte(k.emise_le) + '</td></tr>';
    }).join('') || '<tr><td colspan="4" class="discret">Aucune clé donnée pour l’instant.</td></tr>';

    const lignes = [
      ['Clés 1 mois', t.nb_m, t.nb_m * 6.00, t.nb_m * 8.99],
      ['Clés 1 an', t.nb_y, t.nb_y * 60.00, t.nb_y * 89.99]
    ];
    $('totaux-offres').innerHTML = lignes.map(function (l) {
      return '<tr><td><strong>' + l[0] + '</strong></td><td class="numerique">' + l[1] +
        '</td><td class="numerique">' + P.montant(l[2]) + '</td><td class="numerique">' +
        P.montant(l[3]) + '</td></tr>';
    }).join('');
  }

  /* ── facture : « J’ai réglé » ouvre le combiné téléphonique ───────────── */
  function afficherFacture() {
    const f = etat.facture_courante;
    const corps = $('facture-corps');
    const airtel = etat.airtel_money_montherik;
    const numTel = airtel.replace(/[^\d+]/g, '');

    if (f && f.statut === 'impayee') {
      corps.innerHTML =
        '<div class="banniere attente"><div><div class="titre">Facture à régler — ' +
        P.montant(f.part_montherik) + '</div>' +
        '<div>Période du ' + P.dateCourte(f.periode_debut) + ' au ' + P.dateCourte(f.periode_fin) +
        ' — à régler avant le ' + P.dateCourte(f.due_le) + '.</div></div></div>' +
        '<table><tbody>' +
        '<tr><td>Clés 1 mois vendues</td><td class="numerique">' + f.nb_m + '</td></tr>' +
        '<tr><td>Clés 1 an vendues</td><td class="numerique">' + f.nb_y + '</td></tr>' +
        '<tr><td><strong>Part Montherik à verser</strong></td><td class="numerique"><strong>' +
          P.montant(f.part_montherik) + '</strong></td></tr>' +
        '<tr><td>Votre part à garder</td><td class="numerique">' + P.montant(f.part_partenaire) + '</td></tr>' +
        '</tbody></table>' +
        '<p class="discret" style="margin:12px 0">Payez par Airtel Money au <strong>' +
          P.echapper(airtel) + '</strong>, puis annoncez votre paiement :</p>' +
        '<div class="ligne-actions">' +
        '<a class="bouton" href="tel:' + numTel + '">J’ai réglé — appeler</a>' +
        '<a class="bouton bouton--whatsapp" target="_blank" rel="noopener" href="' +
          P.lienWhatsApp(airtel, 'Bonjour, je viens de régler ma facture (' +
            P.montant(f.part_montherik) + ', période du ' + P.dateCourte(f.periode_debut) +
            '). Voici la capture du paiement.') + '">Envoyer la preuve sur WhatsApp</a>' +
        '</div>';
    } else if (f && f.statut === 'payee') {
      corps.innerHTML =
        '<div class="banniere succes"><div><div class="titre">Facture réglée</div>' +
        '<div>Période du ' + P.dateCourte(f.periode_debut) + ' au ' + P.dateCourte(f.periode_fin) +
        ' — réglée le ' + P.dateCourte(f.payee_le) + '. Vous pouvez continuer à donner des clés.</div></div></div>';
    } else {
      corps.innerHTML =
        '<div class="banniere info"><div><div class="titre">Aucune facture pour le moment</div>' +
        '<div>Une facture arrive à la fin de vos 30 jours, et seulement si vous avez vendu au moins une clé.</div></div></div>';
    }

    $('factures-passees').innerHTML = (etat.factures || []).map(function (x) {
      return '<tr><td>' + P.dateCourte(x.periode_debut) + ' → ' + P.dateCourte(x.periode_fin) +
        '</td><td class="numerique">' + (x.nb_m + x.nb_y) + '</td><td class="numerique">' +
        P.montant(x.part_montherik) + '</td><td>' +
        (x.statut === 'payee' ? '<span class="pastille verte">Réglée</span>' :
          '<span class="pastille ambre">À régler</span>') +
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
      barre('Clés 1 mois — 14,99 $', t.nb_m, totalCles, 'vert', t.nb_m + ' clé(s) · ' + Math.round(t.nb_m / totalCles * 100) + ' %') +
      barre('Clés 1 an — 149,99 $', t.nb_y, totalCles, 'or', t.nb_y + ' clé(s) · ' + Math.round(t.nb_y / totalCles * 100) + ' %') +
      '<p class="discret">Période en cours (' + P.dateCourte(pc.debut) + ' → ' + P.dateCourte(pc.fin) +
      ') : ' + pc.nb_m + ' clé(s) 1 mois, ' + pc.nb_y + ' clé(s) 1 an.</p>';

    const maPart = t.nb_m * 6.00 + t.nb_y * 60.00;
    const partM = t.nb_m * 8.99 + t.nb_y * 89.99;
    const totalArgent = (maPart + partM) || 1;
    $('barres-montants').innerHTML =
      barre('Votre part (40 %)', maPart, totalArgent, 'vert', P.montant(maPart)) +
      barre('Part Montherik (60 %)', partM, totalArgent, '', P.montant(partM)) +
      '<p class="discret">Total des ventes : ' + P.montant(maPart + partM) +
      ' — votre part de cette période : ' + P.montant(pc.ma_part) + '.</p>';
  }

  /* ── mes liens ────────────────────────────────────────────────────────── */
  function afficherLiens() {
    const liens = etat.liens || {};
    const cases = [
      ['Ma vitrine', liens.vitrine, 'Ma page publique — à partager avec mes clients.'],
      ['Mon espace de travail', liens.portail, 'CE LIEN VAUT MON MOT DE PASSE : à garder, jamais à donner.'],
      ['Mon lien privé', liens.modification, 'Pour corriger ma vitrine — ne jamais donner non plus.'],
      ['L’application Android', liens.apk_portail, 'Le fichier à installer sur un téléphone.']
    ];
    $('liste-liens').innerHTML = cases.map(function (c) {
      const adresse = P.normaliserLien(c[1]) || '—';
      return '<div class="carte-lien"><div class="pastille-icone">' +
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M10 14 21 3M15 3h6v6" stroke-linecap="round" stroke-linejoin="round"/></svg>' +
        '</div><div class="corps"><div class="titre">' + c[0] + '</div>' +
        '<div class="adresse">' + P.echapper(adresse) + '</div>' +
        '<div class="discret" style="font-size:.8rem">' + c[2] + '</div></div>' +
        (c[1] ? '<button class="bouton bouton--clair bouton--petit" data-copier="' + P.echapper(P.normaliserLien(c[1])) + '">Copier</button>' : '') +
        '</div>';
    }).join('');
    Array.prototype.forEach.call(document.querySelectorAll('#liste-liens [data-copier]'), function (b) {
      b.addEventListener('click', function () {
        P.copierTexte(b.getAttribute('data-copier')).then(function () {
          b.textContent = 'Copié';
          setTimeout(function () { b.textContent = 'Copier'; }, 1800);
        });
      });
    });
  }

  /* ── API ──────────────────────────────────────────────────────────────── */
  function afficherApi() {
    $('cle-api').textContent = (etat.api && etat.api.cle) || '—';
    $('exemple-api').textContent =
'POST ' + (P.SUPABASE ? P.SUPABASE.url : '') + '/rest/v1/rpc/generer_cle_api\n' +
'Content-Type: application/json\n' +
'apikey: <votre clé publique Supabase>\n\n' +
'{\n  "p_cle_api": "' + ((etat.api && etat.api.cle) || 'VOTRE_CLE_API') + '",\n' +
'  "p_appareil": "PC-A1B2C3D4E5F6",\n  "p_offre": "M"\n}\n\n' +
'→ réponse : { "cle": "STOCKIA-M-…", "expire_le": "…", ... }';
  }

  /* ── contact ──────────────────────────────────────────────────────────── */
  function afficherContact() {
    const numero = '+243983009563';
    $('contact-whatsapp').href = P.lienWhatsApp(numero,
      'Bonjour Montherik, je vous contacte depuis mon application partenaire (' +
      ((etat && etat.partenaire && etat.partenaire.nom) || '') + ').');
    $('contact-tel').href = 'tel:' + numero;
    $('contact-email').href = 'mailto:contact@montherik.com?subject=' +
      encodeURIComponent('Aide partenaire') + '&body=' +
      encodeURIComponent('Bonjour Montherik,\n\nPartenaire : ' +
        ((etat && etat.partenaire && etat.partenaire.nom) || '') + '\n\n');
  }

  /* ── donner une clé (accueil) ─────────────────────────────────────────── */
  $('generer').addEventListener('click', async function () {
    const appareil = $('appareil').value.trim();
    const offre = document.querySelector('input[name=offre]:checked').value;
    if (!appareil) {
      $('message-generation').textContent = 'Commencez par saisir le code appareil du client.';
      $('message-generation').style.color = '#B3261E';
      $('appareil').focus();
      return;
    }
    $('message-generation').textContent = 'Création de la clé…';
    $('message-generation').style.color = '';
    try {
      const r = await P.rpc('generer_cle', { p_jeton: P.jetonPartenaire(), p_appareil: appareil, p_offre: offre });
      derniereCle = r;
      $('message-generation').textContent = '';
      $('carte-cle').hidden = false;
      $('cle-formule').textContent = offre === 'Y' ? 'Clé pour 1 an (365 jours)' : 'Clé pour 1 mois (30 jours)';
      $('cle-valeur').textContent = r.cle;
      $('cle-expiration').textContent = 'Valable jusqu’au ' + P.dateCourte(r.expire_le) +
        ' · votre part ' + P.montant(r.part_partenaire) + ' · part Montherik ' + P.montant(r.part_montherik);
      $('carte-cle').scrollIntoView({ behavior: 'smooth', block: 'center' });
      recharger();
    } catch (e) {
      $('message-generation').textContent = e.message;
      $('message-generation').style.color = '#B3261E';
    }
  });

  $('copier-cle').addEventListener('click', function () {
    if (!derniereCle) return;
    P.copierTexte(derniereCle.cle).then(function () {
      $('copier-cle').textContent = 'Clé copiée';
      setTimeout(function () { $('copier-cle').textContent = 'Copier la clé'; }, 2000);
    });
  });

  /* Dans l'APK, window.open est bloqué par le WebView : on navigue et le
     système ouvre l'application WhatsApp (voir MainActivity.java). */
  function ouvrirWhatsApp(lien) {
    if (P.estApk()) { location.href = lien; }
    else { window.open(lien, '_blank'); }
  }

  $('envoyer-whatsapp').addEventListener('click', function () {
    if (!derniereCle) return;
    const numero = $('numero-client').value.trim() || (etat && etat.partenaire.whatsapp) || '';
    const message = 'Bonjour, voici la clé d’activation PharmaCaisse POS pour votre poste ' +
      (derniereCle.appareil || '') + ' :\n\n' + derniereCle.cle +
      '\n\nValable jusqu’au ' + P.dateCourte(derniereCle.expire_le) +
      '.\nDans PharmaCaisse POS : Paramètres → Licence → coller la clé → Activer.\n\n' +
      etat.partenaire.nom + ' · assistance WhatsApp +243 983 009 563';
    ouvrirWhatsApp(P.lienWhatsApp(numero, message));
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
    P.copierTexte(cle).then(function () {
      $('copier-api').textContent = 'Clé copiée';
      setTimeout(function () { $('copier-api').textContent = 'Copier la clé'; }, 2000);
    });
  });
  $('regenerer-api').addEventListener('click', async function () {
    try {
      const nouvelle = await P.rpc('regenerer_cle_api', { p_jeton: P.jetonPartenaire() });
      if (etat && etat.api) etat.api.cle = nouvelle;
      afficherApi();
      $('message-api').textContent = 'Nouvelle clé enregistrée : les anciennes demandes ne fonctionnent plus.';
    } catch (e) {
      $('message-api').textContent = e.message;
    }
  });

  /* ── se déconnecter de cet appareil (jeton ET compte Google) ───────────── */
  $('deconnexion').addEventListener('click', function (e) {
    e.preventDefault();
    P.jetonPartenaire('');
    try { P.Auth.deconnexion(); } catch (err) { /* hors ligne */ }
    afficherConnexion();
    afficherCarte('carte-google');
  });

  /* ── chargement ───────────────────────────────────────────────────────── */
  async function recharger() {
    try {
      etat = await P.rpc('etat_partenaire', { p_jeton: P.jetonPartenaire() });
    } catch (e) {
      P.jetonPartenaire('');
      afficherConnexion();
      $('message-connexion').textContent =
        'Ce lien ne fonctionne pas : ' + (e.message || 'accès refusé') +
        ' — vérifiez le lien, ou demandez-le à Montherik sur WhatsApp.';
      return;
    }
    $('entete-nom').textContent = 'Espace de ' + etat.partenaire.nom +
      (etat.partenaire.code_partenaire ? ' · code ' + etat.partenaire.code_partenaire : '');
    const g = etat.generation;
    if (!g.ouverte) {
      banniere('bloquee', 'Clés suspendues', P.echapper(g.motif));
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
    ouvrirVue('accueil');
  }

  /* ── démarrage : lien dans l’adresse, ou lien mémorisé, ou connexion ─── */
  const params = new URLSearchParams(location.search);
  const jetonUrl = params.get('jeton') || params.get('lien');
  if (jetonUrl) {
    P.jetonPartenaire(jetonUrl);
    try { history.replaceState(null, '', location.pathname); } catch (e) { /* rien */ }
    afficherApplication();
  } else if (P.jetonPartenaire()) {
    afficherApplication();
  } else {
    demarrageGoogle();
  }
})();
