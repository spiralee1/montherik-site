/* ═══════════════════════════════════════════════════════════════════════════
   PORTAIL — accès aux données.
   Les pages ne lisent jamais les tables : elles appellent les fonctions
   (RPC PostgREST) de supabase/schema.sql, chacune ouverte par un jeton.
   Mode démonstration : si la base est injoignable (ou ?demo=1), un jeu de
   données local prend le relais — l'écran reste utilisable, comme sur la
   vitrine. Le bandeau « Mode démonstration » le signale.
   ═══════════════════════════════════════════════════════════════════════════ */
(function () {
  'use strict';

  const SUPABASE = {
    url: 'https://bcjrtulmrwfjpejobgvc.supabase.co',
    cle: 'sb_publishable_dyH8QgP3qvGSj8amsGHqDA_JsfIIALx'
  };

  const CLE_JETON_PARTENAIRE = 'portail.jeton.partenaire';
  const CLE_JETON_DIRECTION  = 'portail.jeton.direction';

  let demo = /[?&]demo=1/.test(location.search);

  async function rpc(nom, args) {
    if (demo) return Portail.Demo.rpc(nom, args);
    try {
      const r = await fetch(SUPABASE.url + '/rest/v1/rpc/' + nom, {
        method: 'POST',
        headers: {
          'apikey': SUPABASE.cle,
          'Authorization': 'Bearer ' + SUPABASE.cle,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(args || {})
      });
      const texte = await r.text();
      if (!r.ok) {
        let message = texte;
        try { message = JSON.parse(texte).message || texte; } catch (e) { /* texte brut */ }
        throw new Error(message);
      }
      return texte ? JSON.parse(texte) : true;
    } catch (e) {
      // hors ligne ou base injoignable : le mode démonstration prend le relais
      demo = true;
      afficherBadgeDemo();
      return Portail.Demo.rpc(nom, args);
    }
  }

  function afficherBadgeDemo() {
    if (document.querySelector('.badge-demo')) return;
    const b = document.createElement('div');
    b.className = 'badge-demo';
    b.textContent = 'Mode démonstration — hors ligne';
    document.body.appendChild(b);
  }

  function jetonPartenaire(v) {
    if (v !== undefined) { localStorage.setItem(CLE_JETON_PARTENAIRE, v); return v; }
    return localStorage.getItem(CLE_JETON_PARTENAIRE) || '';
  }
  function jetonDirection(v) {
    if (v !== undefined) { localStorage.setItem(CLE_JETON_DIRECTION, v); return v; }
    return localStorage.getItem(CLE_JETON_DIRECTION) || '';
  }

  /* ── WhatsApp : le portail ne fait que préparer le message du partenaire ── */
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

  window.Portail = {
    SUPABASE, rpc, jetonPartenaire, jetonDirection, lienWhatsApp,
    montant, dateCourte, echapper,
    estDemo: () => demo,
    signalerDemo: afficherBadgeDemo
  };
})();
