/* ═══════════════════════════════════════════════════════════════════════════
   PORTAIL — jeu de démonstration hors ligne.
   Mêmes fonctions, mêmes prix, mêmes règles que supabase/schema.sql, pour que
   les écrans restent utilisables sans base. Les clés affichées en démonstration
   sont aléatoires : seules les clés calculées par la base sont valides.
   ═══════════════════════════════════════════════════════════════════════════ */
(function () {
  'use strict';

  const OFFRES = {
    M: { code: 'M', libelle: 'Mensuelle', prix_public: 14.99, part_partenaire: 6.00, part_montherik: 8.99, duree_jours: 30 },
    Y: { code: 'Y', libelle: 'Annuelle', prix_public: 149.99, part_partenaire: 60.00, part_montherik: 89.99, duree_jours: 365 }
  };
  const AIRTEL = '+243 983 009 563';
  const LIEN_APK = 'https://github.com/kisalu-service/pharmacaisse-telechargements';
  const JOURS = 86400000;

  function isoJour(decalage) {
    return new Date(Date.now() + decalage * JOURS).toISOString().slice(0, 10);
  }
  function alea12() {
    const h = '0123456789ABCDEF'; let s = '';
    for (let i = 0; i < 12; i++) s += h[Math.floor(Math.random() * 16)];
    return s;
  }
  function aleaYmd(jours) {
    const d = new Date(Date.now() + jours * JOURS);
    return d.toISOString().slice(0, 10).replace(/-/g, '');
  }
  function refus(msg) { const e = new Error(msg); e.demo = true; throw e; }

  const etat = {
    partenaires: [
      { id: 'p1', nom: 'Pharmacie Espérance', code_partenaire: 'KWH5NAB6UCN3', whatsapp: '+243810000001',
        jeton: 'jeton-demo-partenaire-esp-00000000', api_cle: 'api-demo-esp-' + '0'.repeat(24),
        vitrine_url: 'https://montherik.com/p/pharmacie-esperance',
        modification_url: 'https://montherik.com/p/pharmacie-esperance?modifier=demo01',
        ancrage: isoJour(-20), actif: true, cree_le: '2026-05-12T09:00:00Z' },
      { id: 'p2', nom: 'Pharmacie du Fleuve', code_partenaire: 'JWH5NAB6UCN3', whatsapp: '+243810000002',
        jeton: 'jeton-demo-partenaire-fleuve-000000', api_cle: 'api-demo-fleuve-' + '0'.repeat(22),
        vitrine_url: 'https://montherik.com/p/pharmacie-du-fleuve',
        modification_url: 'https://montherik.com/p/pharmacie-du-fleuve?modifier=demo02',
        ancrage: isoJour(-5), actif: true, cree_le: '2026-08-03T09:00:00Z' },
      { id: 'p3', nom: 'Mediserve Distribution', code_partenaire: 'MWH5NAB6UCN3', whatsapp: '+243810000003',
        jeton: 'jeton-demo-partenaire-mediserve-0000', api_cle: 'api-demo-mediserve-' + '0'.repeat(20),
        vitrine_url: '', modification_url: '',
        ancrage: isoJour(-80), actif: false, cree_le: '2026-02-20T09:00:00Z' }
    ],
    cles: [],
    factures: [
      { id: 'f0', partenaire_id: 'p1', periode_debut: isoJour(-50), periode_fin: isoJour(-20),
        nb_m: 4, nb_y: 1, total_public: 209.95, part_partenaire: 84.00, part_montherik: 125.95,
        statut: 'payee', emise_le: isoJour(-20) + 'T06:00:00Z', due_le: isoJour(-13), payee_le: isoJour(-18) + 'T10:12:00Z' },
      { id: 'f1', partenaire_id: 'p2', periode_debut: isoJour(-35), periode_fin: isoJour(-5),
        nb_m: 2, nb_y: 0, total_public: 29.98, part_partenaire: 12.00, part_montherik: 17.98,
        statut: 'impayee', emise_le: isoJour(-5) + 'T06:00:00Z', due_le: isoJour(2), payee_le: null }
    ]
  };

  // quelques ventes pour l'historique
  [['p1', 'M', 'TEL-4410-0092'], ['p1', 'M', 'TEL-4410-0117'], ['p1', 'Y', 'TEL-7781-0003'],
   ['p1', 'M', 'TEL-4410-0231'], ['p2', 'M', 'TEL-9020-4471'], ['p2', 'M', 'TEL-9020-4472']].forEach(function (k, i) {
    const o = OFFRES[k[1]];
    const d = new Date(Date.now() - (i + 1) * JOURS * 3);
    etat.cles.push({
      id: 'k' + i, partenaire_id: k[0], offre: k[1], appareil: k[2],
      cle: 'STOCKIA-' + k[1] + '-' + aleaYmd(o.duree_jours) + '-' + alea12(),
      emise_le: d.toISOString(),
      expire_le: new Date(d.getTime() + o.duree_jours * JOURS).toISOString().slice(0, 10)
    });
  });

  // en démonstration, n'importe quel jeton ouvre l'espace de démonstration
  function partenaireDe(jeton) {
    return etat.partenaires.find(function (x) { return x.jeton === jeton; })
        || etat.partenaires.find(function (x) { return x.actif; });
  }
  function partenaireApi(cle) {
    return etat.partenaires.find(function (x) { return x.api_cle === cle; })
        || etat.partenaires.find(function (x) { return x.actif; });
  }

  function factureCourante(pid) {
    const liste = etat.factures.filter(function (f) { return f.partenaire_id === pid; })
      .sort(function (a, b) { return a.periode_debut < b.periode_debut ? 1 : -1; });
    return liste[0] || null;
  }
  function generationOuverte(p) {
    if (!p.actif) return { ouverte: false, motif: 'Partenaire révoqué.' };
    const f = factureCourante(p.id);
    if (f && f.statut === 'impayee' && new Date(f.due_le) < new Date()) {
      return { ouverte: false, motif: 'Facture échue non réglée : la génération de clés est suspendue jusqu’à confirmation du paiement par Montherik.' };
    }
    return { ouverte: true, motif: '' };
  }
  // période de facturation courante du partenaire (30 jours depuis son ancrage)
  function periodeCourante(p) {
    const ancre = new Date(p.ancrage + 'T12:00:00Z').getTime();
    const passees = Math.floor((Date.now() - ancre) / (30 * JOURS));
    const debut = new Date(ancre + passees * 30 * JOURS);
    const fin = new Date(ancre + (passees + 1) * 30 * JOURS);
    return {
      debut: debut.toISOString().slice(0, 10),
      fin: fin.toISOString().slice(0, 10),
      jours_restants: Math.max(0, Math.round((fin.getTime() - Date.now()) / JOURS))
    };
  }

  function emettre(p, appareil, offre) {
    const o = OFFRES[offre];
    const ymd = aleaYmd(o.duree_jours);
    const cle = 'STOCKIA-' + o.code + '-' + ymd + '-' + alea12();
    const ligne = {
      id: 'k' + Date.now() + Math.random(), partenaire_id: p.id, offre: o.code,
      appareil: String(appareil).trim(), cle: cle, emise_le: new Date().toISOString(),
      expire_le: ymd.slice(0, 4) + '-' + ymd.slice(4, 6) + '-' + ymd.slice(6, 8)
    };
    etat.cles.unshift(ligne);
    return { cle: cle, offre: o.code, appareil: ligne.appareil, expire_le: ligne.expire_le,
             part_partenaire: o.part_partenaire, part_montherik: o.part_montherik, emise_le: ligne.emise_le };
  }

  const fonctions = {
    generer_cle: function (a) {
      const p = partenaireDe(a.p_jeton);
      if (!p) return refus('JETON_INCONNU : ce jeton ne correspond à aucun partenaire.');
      if (!a.p_appareil || a.p_appareil.trim().length < 2) return refus('APPAREIL_INVALIDE : le code appareil doit faire entre 2 et 64 caractères.');
      if (!OFFRES[a.p_offre]) return refus('OFFRE_INVALIDE : attendu M (mensuelle) ou Y (annuelle).');
      const g = generationOuverte(p);
      if (!g.ouverte) return refus('GENERATION_SUSPENDUE : ' + g.motif);
      return emettre(p, a.p_appareil, a.p_offre);
    },

    generer_cle_api: function (a) {
      const p = partenaireApi(a.p_cle_api);
      if (!p) return refus('CLE_API_INCONNUE : cette clé API ne correspond à aucun partenaire.');
      if (!a.p_appareil || a.p_appareil.trim().length < 2) return refus('APPAREIL_INVALIDE : le code appareil doit faire entre 2 et 64 caractères.');
      if (!OFFRES[a.p_offre]) return refus('OFFRE_INVALIDE : attendu M (mensuelle) ou Y (annuelle).');
      const g = generationOuverte(p);
      if (!g.ouverte) return refus('GENERATION_SUSPENDUE : ' + g.motif);
      return emettre(p, a.p_appareil, a.p_offre);
    },

    regenerer_cle_api: function (a) {
      const p = partenaireDe(a.p_jeton);
      if (!p) return refus('JETON_INCONNU : ce jeton ne correspond à aucun partenaire.');
      p.api_cle = 'api-demo-' + alea12().toLowerCase() + alea12().toLowerCase();
      return p.api_cle;
    },

    modifier_whatsapp: function (a) {
      const p = partenaireDe(a.p_jeton);
      if (!p) return refus('JETON_INCONNU : ce jeton ne correspond à aucun partenaire.');
      if (!a.p_numero || a.p_numero.trim().length < 8) return refus('NUMERO_INVALIDE : numéro WhatsApp incomplet.');
      p.whatsapp = a.p_numero.trim();
      p.code_partenaire = (a.p_code || '').trim();
      return { whatsapp: p.whatsapp, code_partenaire: p.code_partenaire };
    },

    etat_partenaire: function (a) {
      const p = partenaireDe(a.p_jeton);
      if (!p) return refus('JETON_INCONNU : ce jeton ne correspond à aucun partenaire.');
      const miennes = etat.cles.filter(function (k) { return k.partenaire_id === p.id; });
      const periode = periodeCourante(p);
      const dansPeriode = miennes.filter(function (k) {
        const d = k.emise_le.slice(0, 10);
        return d >= periode.debut && d < periode.fin;
      });
      function compte(liste) {
        return {
          nb_m: liste.filter(function (k) { return k.offre === 'M'; }).length,
          nb_y: liste.filter(function (k) { return k.offre === 'Y'; }).length,
          ma_part: liste.reduce(function (s, k) { return s + OFFRES[k.offre].part_partenaire; }, 0),
          part_montherik: liste.reduce(function (s, k) { return s + OFFRES[k.offre].part_montherik; }, 0)
        };
      }
      const r = compte(dansPeriode), t = compte(miennes);
      return {
        partenaire: { nom: p.nom, code_partenaire: p.code_partenaire, whatsapp: p.whatsapp, actif: p.actif, cree_le: p.cree_le },
        totaux: { nb_m: t.nb_m, nb_y: t.nb_y, total: t.nb_m + t.nb_y },
        periode_courante: { debut: periode.debut, fin: periode.fin, jours_restants: periode.jours_restants,
                            nb_m: r.nb_m, nb_y: r.nb_y, ma_part: r.ma_part, part_montherik: r.part_montherik },
        facture_courante: factureCourante(p.id),
        factures: etat.factures.filter(function (x) { return x.partenaire_id === p.id; }),
        generation: generationOuverte(p),
        liens: {
          vitrine: p.vitrine_url || null,
          modification: p.modification_url || null,
          apk_portail: LIEN_APK,
          portail: 'partenaire.html?jeton=' + p.jeton
        },
        api: { cle: p.api_cle },
        airtel_money_montherik: AIRTEL,
        historique: miennes.slice(0, 25)
      };
    },

    etat_direction: function (a) {
      return {
        totaux: {
          partenaires_actifs: etat.partenaires.filter(function (p) { return p.actif; }).length,
          nb_cles: etat.cles.length,
          encaisse: etat.factures.filter(function (f) { return f.statut === 'payee'; })
            .reduce(function (s, f) { return s + f.part_montherik; }, 0),
          attendu: etat.factures.filter(function (f) { return f.statut === 'impayee'; })
            .reduce(function (s, f) { return s + f.part_montherik; }, 0)
        },
        airtel_money_montherik: AIRTEL,
        partenaires: etat.partenaires.map(function (p) {
          const k = etat.cles.filter(function (x) { return x.partenaire_id === p.id; });
          const f = factureCourante(p.id);
          const periode = periodeCourante(p);
          return {
            id: p.id, nom: p.nom, code_partenaire: p.code_partenaire, actif: p.actif, whatsapp: p.whatsapp,
            nb_m: k.filter(function (x) { return x.offre === 'M'; }).length,
            nb_y: k.filter(function (x) { return x.offre === 'Y'; }).length,
            part_montherik: k.reduce(function (s, x) { return s + OFFRES[x.offre].part_montherik; }, 0),
            jours_restants: periode.jours_restants,
            prochaine_cloture: periode.fin,
            derniere_facture: f ? f.statut : null
          };
        }),
        factures: etat.factures.slice().sort(function (a2, b) { return a2.periode_debut < b.periode_debut ? 1 : -1; })
      };
    },

    detail_partenaire: function (a) {
      const p = etat.partenaires.find(function (x) { return x.id === a.p_id; });
      if (!p) return refus('PARTENAIRE_INTROUVABLE.');
      const k = etat.cles.filter(function (x) { return x.partenaire_id === p.id; });
      const periode = periodeCourante(p);
      return {
        partenaire: { id: p.id, nom: p.nom, code_partenaire: p.code_partenaire, whatsapp: p.whatsapp,
                      actif: p.actif, cree_le: p.cree_le, vitrine: p.vitrine_url, modification: p.modification_url,
                      api_cle: p.api_cle, jours_restants: periode.jours_restants, prochaine_cloture: periode.fin },
        cles: { M: k.filter(function (x) { return x.offre === 'M'; }).length,
                Y: k.filter(function (x) { return x.offre === 'Y'; }).length, total: k.length },
        factures: etat.factures.filter(function (f) { return f.partenaire_id === p.id; }),
        historique: k.slice(0, 100)
      };
    },

    creer_partenaire: function (a) {
      const p = {
        id: 'p' + Date.now(), nom: (a.p_nom || '').trim(), code_partenaire: a.p_code || null,
        whatsapp: a.p_whatsapp || null,
        vitrine_url: a.p_vitrine || '', modification_url: a.p_modification || '',
        jeton: 'jeton-demo-' + alea12().toLowerCase() + alea12().toLowerCase(),
        api_cle: 'api-demo-' + alea12().toLowerCase() + alea12().toLowerCase(),
        ancrage: isoJour(0), actif: true, cree_le: new Date().toISOString()
      };
      etat.partenaires.push(p);
      return p;
    },

    revoquer_partenaire: function (a) {
      const p = etat.partenaires.find(function (x) { return x.id === a.p_id; });
      if (p) p.actif = false; return true;
    },
    reactiver_partenaire: function (a) {
      const p = etat.partenaires.find(function (x) { return x.id === a.p_id; });
      if (p) p.actif = true; return true;
    },

    confirmer_paiement: function (a) {
      const f = etat.factures.find(function (x) { return x.id === a.p_facture && x.statut === 'impayee'; });
      if (!f) return refus('FACTURE_INTROUVABLE : déjà payée ou inconnue.');
      f.statut = 'payee'; f.payee_le = new Date().toISOString();
      return { id: f.id, statut: f.statut, payee_le: f.payee_le };
    },

    emettre_factures: function (a) {
      return 0;   // en démonstration, les factures sont déjà là
    },

    creer_vitrine: function (a) {
      // en démonstration, la vitrine est « créée » localement
      return { ok: true, slug: (a.p_slug_souhaite || 'partenaire'), code: a.p_code, jeton: 'jeton-demo-vitrine-' + alea12().toLowerCase() };
    },

    connexion_direction: function (a) {
      // en démonstration, n'importe quel nom + PIN ouvre le tableau de bord
      return { ok: true, jeton: 'jeton-demo-direction-' + '0'.repeat(20) };
    },

    creer_partenaire_auto: function (a) {
      const dejala = etat.partenaires.find(function (x) { return x.whatsapp === (a.p_whatsapp || '').trim(); });
      if (dejala) return refus('NUMERO_DEJA_EQUIPE : ce numéro a déjà un accès portail.');
      const p = {
        id: 'p' + Date.now(), nom: (a.p_marque || a.p_nom || 'Nouveau partenaire').trim(),
        code_partenaire: a.p_code || null, whatsapp: (a.p_whatsapp || '').trim(),
        vitrine_url: a.p_vitrine || '', modification_url: a.p_modification || '',
        jeton: 'jeton-demo-' + alea12().toLowerCase() + alea12().toLowerCase(),
        api_cle: 'api-demo-' + alea12().toLowerCase() + alea12().toLowerCase(),
        ancrage: isoJour(0), actif: true, cree_le: new Date().toISOString()
      };
      etat.partenaires.push(p);
      return { id: p.id, nom: p.nom, code_partenaire: p.code_partenaire,
               jeton: p.jeton, api_cle: p.api_cle, whatsapp: p.whatsapp, cree_le: p.cree_le };
    }
  };

  window.Portail = window.Portail || {};
  window.Portail.Demo = {
    rpc: function (nom, args) {
      const f = fonctions[nom];
      if (!f) return Promise.reject(new Error('Fonction inconnue : ' + nom));
      try { return Promise.resolve(f(args || {})); }
      catch (e) { return Promise.reject(e); }
    }
  };
})();
