/**
 * MONTHERIK PARTNER — stockage.
 *
 * Volontairement simple : un fichier JSON, lu et écrit par le serveur seul.
 * Pas de compte partenaire, pas de tableau de bord, pas de mot de passe. Un
 * partenaire = une vitrine = un code = un lien public + un lien privé.
 *
 * Les écritures passent par une file d'attente séquentielle : deux créations
 * simultanées ne peuvent pas s'écraser l'une l'autre, ce qui est la seule
 * course réelle dans une plateforme de cette taille.
 */
import { readFileSync, writeFileSync, existsSync, mkdirSync, renameSync } from 'node:fs';
import { jeton, fabriquerSlug } from '../public/noms.js';

export { jeton, fabriquerSlug };
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ici = dirname(fileURLToPath(import.meta.url));
const DONNEES = process.env.MP_DATA || join(ici, '..', 'data');
const FICHIER = join(DONNEES, 'vitrines.json');

/* ── état ─────────────────────────────────────────────────────────────── */

function etatNeuf() {
  return {
    vitrines: [],
    offres: {
      /* LES DEUX GRILLES, en dollars. La vitrine affiche le standard barré,
         le tarif partenaire, et calcule l'économie. */
      prixStandard: { mensuel: 19.99, annuel: 199.99 },
      prixPartenaire: { mensuel: 14.99, annuel: 149.99 },
      /* l'offre de lancement, réservée aux premières officines */
      offreLancement: { actif: true, prix: 99.99, mois: 12, limite: 20 },
      /* conservé : les formules annoncées, utilisées par l'ancienne vitrine */
      tarifs: [
        { libelle: 'Abonnement mensuel', prix: 14.99, devise: 'USD', mois: 1 },
        { libelle: 'Abonnement annuel', prix: 149.99, devise: 'USD', mois: 12 }
      ],
      /* Vide par défaut, et volontairement : une vitrine ne doit jamais
         publier une adresse de téléchargement inventée. L'admin la renseigne
         quand elle est réellement en ligne. */
      lienTelechargement: '',
      siteMontherik: 'https://spiralee1.github.io/moderic-site/',
      essaiJours: 30,
      commissionPartenaire: 40,
      commissionEditeur: 60,
      exemple: { total: 100, partenaire: 40, editeur: 60 }
    },
    journal: []
  };
}

let db = null;

export function charger() {
  if (db) return db;
  if (!existsSync(DONNEES)) mkdirSync(DONNEES, { recursive: true });
  if (existsSync(FICHIER)) {
    try {
      db = JSON.parse(readFileSync(FICHIER, 'utf8'));
      /* une base d'avant les offres ne doit pas planter */
      if (!db.offres) db.offres = etatNeuf().offres;
      if (!Array.isArray(db.vitrines)) db.vitrines = [];
      if (!Array.isArray(db.journal)) db.journal = [];
    } catch {
      db = etatNeuf();
    }
  } else {
    db = etatNeuf();
  }
  return db;
}

/* ── écriture sérialisée ──────────────────────────────────────────────── */

let file = Promise.resolve();
function enSerie(travail) {
  const suivant = file.then(travail);
  /* une erreur ne doit pas bloquer la file pour les écritures suivantes */
  file = suivant.catch(() => undefined);
  return suivant;
}

function persister() {
  const tmp = `${FICHIER}.tmp`;
  writeFileSync(tmp, JSON.stringify(db, null, 2), 'utf8');
  renameSync(tmp, FICHIER);
}

/* ── outils ───────────────────────────────────────────────────────────── */

export function journaliser(action, detail = {}) {
  const base = charger();
  base.journal.unshift({ quand: new Date().toISOString(), action, detail });
  base.journal = base.journal.slice(0, 500);
}

/* ── opérations ───────────────────────────────────────────────────────── */

export function listerVitrines({ inclureInactives = false } = {}) {
  const base = charger();
  return base.vitrines.filter((v) => inclureInactives || v.active !== false);
}

export function parSlug(slug) {
  return charger().vitrines.find((v) => v.slug === slug) || null;
}

export function parCode(code) {
  return charger().vitrines.find((v) => v.code === code) || null;
}

/** Toutes les vitrines portant ce code, actives ou non. */
export function vitrinesAvecCode(code) {
  return charger().vitrines.filter((v) => v.code === code);
}

export function parJetonEdition(token) {
  if (!token) return null;
  return charger().vitrines.find((v) => v.jetonEdition === token) || null;
}

export function creerVitrine(donnees) {
  return enSerie(async () => {
    const base = charger();
    const prises = base.vitrines.map((v) => v.slug);
    const v = {
      id: `v_${jeton(8)}`,
      slug: fabriquerSlug(donnees.marque, prises),
      jetonEdition: jeton(24),
      active: true,
      creeeLe: new Date().toISOString(),
      ...donnees
    };
    base.vitrines.push(v);
    journaliser('creation', { slug: v.slug, code: v.code });
    persister();
    return v;
  });
}

export function modifierVitrine(token, changements) {
  return enSerie(async () => {
    const base = charger();
    const v = base.vitrines.find((x) => x.jetonEdition === token);
    if (!v) return null;
    Object.assign(v, changements, { modifieeLe: new Date().toISOString() });
    journaliser('modification', { slug: v.slug });
    persister();
    return v;
  });
}

/** modification par identifiant : réservée à l'administration, qui n'a pas le jeton privé */
export function modifierVitrineParId(id, changements) {
  return enSerie(async () => {
    const base = charger();
    const v = base.vitrines.find((x) => x.id === id);
    if (!v) return null;
    Object.assign(v, changements, { modifieeLe: new Date().toISOString() });
    journaliser('modification-admin', { slug: v.slug, ...changements });
    persister();
    return v;
  });
}

export function setActive(id, active) {
  return enSerie(async () => {
    const base = charger();
    const v = base.vitrines.find((x) => x.id === id);
    if (!v) return null;
    v.active = Boolean(active);
    journaliser(active ? 'reactivation' : 'desactivation', { slug: v.slug });
    persister();
    return v;
  });
}

export function majOffres(offres) {
  return enSerie(async () => {
    const base = charger();
    base.offres = { ...base.offres, ...offres };
    journaliser('offres', {});
    persister();
    return base.offres;
  });
}

export function offres() {
  return charger().offres;
}

export function journal() {
  return charger().journal;
}

/** remise à zéro, pour les tests uniquement */
export function _reinitialiser() {
  db = etatNeuf();
  if (!existsSync(DONNEES)) mkdirSync(DONNEES, { recursive: true });
  persister();
}
