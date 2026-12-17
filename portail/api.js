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

  /* ── erreurs : jamais de message SQL brut à l'écran ────────────────────── */
  function messageAmical(brut) {
    const m = String(brut || '');
    if (!m) return 'Une erreur est survenue. Réessayez.';
    if (/NON_CONNECTE/.test(m)) return 'Connectez-vous d’abord avec Google.';
    if (/ACCES_REFUSE/.test(m)) return 'Accès refusé : ce compte n’est pas autorisé.';
    if (/vitrines_pays_check|pays_check/.test(m))
      return 'Le pays n’a pas été reconnu. Réessayez, ou écrivez-nous sur WhatsApp : +243 983 009 563.';
    if (/violates check constraint/.test(m))
      return 'Une information donnée n’a pas été acceptée. Vérifiez les champs et réessayez.';
    if (/violates unique constraint|duplicate key/.test(m))
      return 'Cette information existe déjà (numéro ou code déjà utilisé).';
    if (/new row for relation|violates/.test(m))
      return 'Le serveur a refusé une information. Réessayez, ou écrivez-nous sur WhatsApp : +243 983 009 563.';
    if (/PGRST202|Could not find the function/.test(m))
      return 'Le serveur n’est pas encore à jour. Réessayez dans quelques minutes.';
    if (/permission denied/.test(m)) return 'Accès refusé par le serveur.';
    if (/fetch|NetworkError|network/i.test(m))
      return 'Connexion impossible : vérifiez votre réseau, puis réessayez.';
    return m;
  }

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
      throw new Error(messageAmical(message));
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

  /* ── Connexion Google (Supabase Auth) ───────────────────────────────────
     « Continuer avec Google » remplace le lien-mot de passe. Le jeton interne
     est rendu par etat_compte() / creer_compte_partenaire() ensuite, et tout
     le reste de l'application fonctionne comme avant. */
  const CLE_SESSION = 'montherik.session';

  function session() {
    try {
      const s = JSON.parse(lire(CLE_SESSION) || 'null');
      if (!s || !s.access) return null;
      if (s.expire && Date.now() > s.expire - 60000) return null;   // expirée
      return s;
    } catch (e) { return null; }
  }
  function ecrireSession(s) { if (s) ecrire(CLE_SESSION, JSON.stringify(s)); }

  function urlRetour() {
    if (location.protocol === 'file:') {
      return /direction\.html/.test(location.pathname)
        ? 'montherik://connexion-direction'
        : 'montherik://connexion-partenaire';
    }
    return location.origin + location.pathname;
  }

  /* « Continuer avec Google » : on part vers Supabase, qui ouvre Google.
     PKCE : le code de retour voyage dans la REQUÊTE (et non le fragment),
     ce qui survit aux liens profonds Android où le fragment peut être perdu. */
  function base64UrlDeHex(hex) {
    const octets = [];
    for (let i = 0; i < hex.length; i += 2) octets.push(parseInt(hex.substr(i, 2), 16));
    let bin = '';
    for (let i = 0; i < octets.length; i++) bin += String.fromCharCode(octets[i]);
    return btoa(bin).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  }
  function connexionGoogle() {
    let verif = '';
    try {
      const tab = new Uint8Array(32);
      if (window.crypto && window.crypto.getRandomValues) {
        crypto.getRandomValues(tab);
        for (let i = 0; i < tab.length; i++) verif += tab[i].toString(16).padStart(2, '0');
      } else {
        verif = String(Date.now()) + Math.random().toString(36).slice(2) + Math.random().toString(36).slice(2);
      }
    } catch (e) {
      verif = String(Date.now()) + Math.random().toString(36).slice(2);
    }
    ecrire('montherik.verif', verif);
    let defi = '';
    try {
      if (window.sha256Hex) defi = base64UrlDeHex(window.sha256Hex(verif));
    } catch (e) { defi = ''; }
    const cible = SUPABASE.url + '/auth/v1/authorize?provider=google' +
      (defi ? '&code_challenge=' + defi + '&code_challenge_method=S256' : '') +
      '&redirect_to=' + encodeURIComponent(urlRetour());
    location.href = cible;
  }

  /* Au retour de Google : deux formats possibles.
     1) #access_token=…           (jetons directs)
     2) ?code=…                   (PKCE — échange contre les jetons) */
  async function sauverSessionDepuisUrl() {
    const h = location.hash.replace(/^#/, '');
    const q = location.search.replace(/^\?/, '');
    const p = new URLSearchParams(h || q);
    const access = p.get('access_token');
    if (access) {
      ecrireSession({
        access: access,
        refresh: p.get('refresh_token') || '',
        expire: Date.now() + (Number(p.get('expires_in')) || 3600) * 1000
      });
      try { history.replaceState(null, '', location.pathname); }
      catch (e) { /* file:// : tant pis */ }
      return true;
    }
    const code = p.get('code');
    if (code) {
      const verif = lire('montherik.verif') || '';
      try {
        const r = await fetch(SUPABASE.url + '/auth/v1/token?grant_type=pkce', {
          method: 'POST',
          headers: { 'apikey': SUPABASE.cle, 'Content-Type': 'application/json' },
          body: JSON.stringify({ auth_code: code, code_verifier: verif })
        });
        if (r.ok) {
          const d = await r.json();
          ecrireSession({
            access: d.access_token,
            refresh: d.refresh_token || '',
            expire: Date.now() + (Number(d.expires_in) || 3600) * 1000
          });
          try { history.replaceState(null, '', location.pathname); }
          catch (e) { /* file:// : tant pis */ }
          return true;
        }
      } catch (e) { /* réseau */ }
      return false;
    }
    return false;
  }

  async function rafraichirSession() {
    const s = session() || (function () {
      try { return JSON.parse(lire(CLE_SESSION) || 'null'); } catch (e) { return null; }
    })();
    if (!s || !s.refresh) return null;
    let r;
    try {
      r = await fetch(SUPABASE.url + '/auth/v1/token?grant_type=refresh_token', {
        method: 'POST',
        headers: { 'apikey': SUPABASE.cle, 'Content-Type': 'application/json' },
        body: JSON.stringify({ refresh_token: s.refresh })
      });
    } catch (e) { return null; }
    if (!r.ok) return null;
    const d = await r.json();
    ecrireSession({
      access: d.access_token, refresh: d.refresh_token || s.refresh,
      expire: Date.now() + (Number(d.expires_in) || 3600) * 1000
    });
    return session();
  }

  function deconnexion() {
    const s = session();
    if (s) {
      try {
        fetch(SUPABASE.url + '/auth/v1/logout', {
          method: 'POST',
          headers: { 'apikey': SUPABASE.cle, 'Authorization': 'Bearer ' + s.access }
        });
      } catch (e) { /* hors ligne */ }
    }
    try { localStorage.removeItem(CLE_SESSION); } catch (e) { ecrire(CLE_SESSION, ''); }
    sessionStorage.removeItem('montherik.liens');
    sessionStorage.removeItem('montherik.direction');
  }

  /* RPC appelée AVEC la session Google : auth.uid() fonctionne côté SQL. */
  async function rpcAuth(nom, args) {
    if (demo) {
      if (window.Portail && window.Portail.Demo) return window.Portail.Demo.rpc(nom, args);
      throw new Error('Le mode démonstration n’est pas chargé.');
    }
    let s = session();
    if (!s) s = await rafraichirSession();
    if (!s) throw new Error('NON_CONNECTE : connectez-vous avec Google.');
    let r = await fetch(SUPABASE.url + '/rest/v1/rpc/' + nom, {
      method: 'POST',
      headers: {
        'apikey': SUPABASE.cle,
        'Authorization': 'Bearer ' + s.access,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(args || {})
    });
    if (r.status === 401) {                    // jeton expiré : on réessaie
      s = await rafraichirSession();
      if (s) {
        r = await fetch(SUPABASE.url + '/rest/v1/rpc/' + nom, {
          method: 'POST',
          headers: {
            'apikey': SUPABASE.cle,
            'Authorization': 'Bearer ' + s.access,
            'Content-Type': 'application/json'
          },
          body: JSON.stringify(args || {})
        });
      }
    }
    const txt = await r.text();
    let d;
    try { d = JSON.parse(txt); } catch (e) { throw new Error('Réponse illisible du serveur.'); }
    if (!r.ok) throw new Error(messageAmical((d && (d.message || d.error_description)) || 'Erreur ' + r.status));
    return d;
  }

  const Auth = {
    session, connexionGoogle, sauverSessionDepuisUrl, deconnexion,
    urlRetour, rpcAuth,
    connecte: function () { return !!session(); }
  };

  window.Portail = {
    SUPABASE, BASE: BASE_MONTHERIK, normaliserLien, copierTexte, rpc, rpcAuth, Auth, jetonPartenaire, jetonDirection, lienWhatsApp,
    montant, dateCourte, echapper,
    estDemo: () => demo,
    estApk: () => location.protocol === 'file:',
    signalerDemo: afficherBadgeDemo
  };
})();
