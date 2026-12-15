/* ═══════════════════════════════════════════════════════════════════════════
   MONTHERIK PARTENAIRE — accès aux données.
   Les écrans appellent uniquement les fonctions (RPC) de la base Supabase,
   chacune ouverte par le lien/jeton du partenaire. Aucune donnée inventée :
   si la base ne répond pas, l’écran l’annonce et propose de réessayer.
   La démonstration n’existe que sur demande explicite (?demo=1).
   ═══════════════════════════════════════════════════════════════════════════ */
(function () {
  'use strict';

  const SUPABASE = {
    url: 'https://bcjrtulmrwfjpejobgvc.supabase.co',
    cle: 'sb_publishable_dyH8QgP3qvGSj8amsGHqDA_JsfIIALx'
  };

  const BASE_MONTHERIK = 'https://montherik.com/partenaires/';
  const CLE_JETON_PARTENAIRE = 'portail.jeton.partenaire';
  const CLE_JETON_DIRECTION  = 'portail.jeton.direction';

  const demo = /[?&]demo=1/.test(location.search);

  async function rpc(nom, args) {
    if (demo) {
      if (window.Portail && window.Portail.Demo) return window.Portail.Demo.rpc(nom, args);
      throw new Error('Le mode démonstration n’est pas chargé.');
    }
    let r;
    try {
      r = await fetch(SUPABASE.url + '/rest/v1/rpc/' + nom, {
        method: 'POST',
        headers: {
          'apikey': SUPABASE.cle,
          'Authorization': 'Bearer ' + SUPABASE.cle,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(args || {})
      });
    } catch (e) {
      throw new Error('Connexion impossible : vérifiez votre réseau, puis réessayez.');
    }
    const texte = await r.text();
    if (!r.ok) {
      let message = texte;
      try { message = JSON.parse(texte).message || texte; } catch (e) { /* texte brut */ }
      throw new Error(message);
    }
    return texte ? JSON.parse(texte) : true;
  }

  /* stockage : le navigateur peut le refuser (mode privé, file://) —
     on garde alors la valeur en mémoire pour la session, sans jamais planter */
  const memoire = {};
  function lire(cle) {
    try { return localStorage.getItem(cle) || memoire[cle] || ''; }
    catch (e) { return memoire[cle] || ''; }
  }
  function ecrire(cle, v) {
    memoire[cle] = v;
    try { localStorage.setItem(cle, v); } catch (e) { /* stockage refusé */ }
    return v;
  }
  function jetonPartenaire(v) {
    if (v !== undefined) return ecrire(CLE_JETON_PARTENAIRE, v);
    return lire(CLE_JETON_PARTENAIRE);
  }
  function jetonDirection(v) {
    if (v !== undefined) return ecrire(CLE_JETON_DIRECTION, v);
    return lire(CLE_JETON_DIRECTION);
  }

  /* copier : presse-papiers indisponible en file:// — repli automatique */
  function copierTexte(texte) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(texte);
    }
    return new Promise(function (resolve) {
      const z = document.createElement('textarea');
      z.value = texte;
      z.style.position = 'fixed'; z.style.opacity = '0';
      document.body.appendChild(z);
      z.select();
      try { document.execCommand('copy'); } catch (e) { /* rien de plus */ }
      document.body.removeChild(z);
      resolve();
    });
  }

  /* ── WhatsApp : le portail prépare seulement le message du partenaire ──── */
  function lienWhatsApp(numero, message) {
    const n = String(numero || '').replace(/[^\d]/g, '');
    return 'https://wa.me/' + n + '?text=' + encodeURIComponent(message);
  }

  /* ── petites aides de présentation ──────────────────────────────────────── */
  function montant(x) {
    return (Number(x) || 0).toFixed(2).replace('.', ',') + ' $';
  }
  function dateCourte(iso) {
    if (!iso) return '—';
    const d = new Date(iso);
    return d.toLocaleDateString('fr-FR', { day: '2-digit', month: 'short', year: 'numeric' });
  }
  function echapper(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  /* ── la démonstration : visible seulement quand elle est demandée ─────── */
  function afficherBadgeDemo() {
    if (!demo || document.querySelector('.badge-demo')) return;
    const b = document.createElement('div');
    b.className = 'badge-demo';
    b.textContent = 'Démonstration — données d’exemple';
    document.body.appendChild(b);
  }

  /* Les liens affichés au partenaire portent TOUJOURS le domaine Montherik,
     même si la base renvoie une autre adresse (ancien domaine, miroir…). */
  function normaliserLien(url) {
    const u = String(url || '').trim();
    if (!u) return '';
    const m = u.match(/https?:\/\/[^/]+\/(?:[^?]*\/)?(p\/[^#]*|modifier\.html[^#]*|portail\.html[^#]*)$/);
    return m ? BASE_MONTHERIK + m[1] : u;
  }

  window.Portail = {
    SUPABASE, BASE: BASE_MONTHERIK, normaliserLien, copierTexte, rpc, jetonPartenaire, jetonDirection, lienWhatsApp,
    montant, dateCourte, echapper,
    estDemo: () => demo,
    estApk: () => location.protocol === 'file:',
    signalerDemo: afficherBadgeDemo
  };
})();
