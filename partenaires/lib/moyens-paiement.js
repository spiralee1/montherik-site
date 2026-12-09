/**
 * MONTHERIK PARTNER — catalogue des moyens de paiement.
 *
 * ═══════════════════════════════════════════════════════════════════════════
 * CE QUE CE CATALOGUE EST, ET CE QU'IL N'EST PAS
 *
 * C'est une liste de POSSIBILITÉS, organisée par région. Ce n'est pas une
 * affirmation que chaque service fonctionne dans chaque pays : Orange Money
 * n'existe pas au Kenya, M-Pesa n'existe pas au Sénégal, Interac n'existe qu'au
 * Canada. C'est au partenaire de cocher ce qu'il utilise RÉELLEMENT, et à lui
 * de fournir les coordonnées auxquelles il reçoit vraiment l'argent.
 *
 * Chaque moyen déclare les CHAMPS dont il a besoin. Un virement bancaire ne
 * demande pas les mêmes informations qu'un portefeuille mobile, et l'écran
 * s'adapte : on ne montre jamais un champ inutile, et on n'en oublie pas un
 * qui rendrait le paiement impossible.
 *
 * RÈGLE DE SÉCURITÉ, SANS EXCEPTION : aucun champ de ce catalogue ne demande
 * jamais un mot de passe, un code PIN, un code OTP, une réponse secrète ou un
 * identifiant de connexion. On ne collecte que ce qu'il faut pour RECEVOIR un
 * paiement : un nom, un numéro, une banque, un IBAN, un lien de paiement.
 * ═══════════════════════════════════════════════════════════════════════════
 */

/** Les champs possibles. Le type décide du clavier et de la validation. */
export const CHAMPS = {
  titulaire: { label: 'Nom du titulaire du compte', type: 'texte', requis: true, exemple: 'Aminata Diallo' },
  numero: { label: 'Numéro de réception', type: 'tel', requis: true, exemple: '77 123 45 67' },
  pays: { label: 'Pays', type: 'pays', requis: true },
  reseau: { label: 'Réseau', type: 'texte', requis: false, exemple: 'Orange, MTN, Moov…' },
  beneficiaire: { label: 'Nom du bénéficiaire', type: 'texte', requis: true },
  banque: { label: 'Nom de la banque', type: 'texte', requis: true, exemple: 'Ecobank' },
  compte: { label: 'Numéro de compte ou IBAN', type: 'texte', requis: true },
  swift: { label: 'Code SWIFT / BIC', type: 'texte', requis: false, exemple: 'ECOCCDKI' },
  ville: { label: 'Ville et agence', type: 'texte', requis: false },
  email: { label: 'Adresse e-mail de réception', type: 'email', requis: true },
  lien: { label: 'Lien de paiement (facultatif)', type: 'url', requis: false },
  identifiant: { label: 'Identifiant de réception', type: 'texte', requis: true },
  precision: { label: 'Précision utile pour le paiement', type: 'texte', requis: false }
};

/**
 * Un moyen de paiement.
 *   id       identité stable, utilisée en base — ne change jamais
 *   nom      nom affiché
 *   region   pour le regroupement à l'écran
 *   champs   ce qu'on demande au partenaire
 *   logo     clé du logo officiel (voir public/logos/)
 *   note     mise en garde honnête quand il y en a une
 */
const moyen = (id, nom, region, champs, logo, note) => ({ id, nom, region, champs, logo, note });

export const MOYENS = [
  /* ── Afrique de l'Est ──────────────────────────────────────────────────── */
  moyen('mpesa', 'M-Pesa', 'afrique-est', ['titulaire', 'numero', 'pays', 'reseau'], 'mpesa'),
  moyen('airtel-est', 'Airtel Money', 'afrique-est', ['titulaire', 'numero', 'pays'], 'airtel'),
  moyen('mtn-est', 'MTN Mobile Money', 'afrique-est', ['titulaire', 'numero', 'pays'], 'mtn'),
  moyen('tkash', 'T-Kash', 'afrique-est', ['titulaire', 'numero', 'pays'], 'tkash'),
  moyen('mixx', 'Tigo Pesa / Mixx by Yas', 'afrique-est', ['titulaire', 'numero', 'pays'], 'mixx'),
  moyen('halopesa', 'HaloPesa', 'afrique-est', ['titulaire', 'numero', 'pays'], 'halopesa'),
  moyen('equitel', 'Equitel', 'afrique-est', ['titulaire', 'numero', 'pays'], 'equitel'),

  /* ── Afrique de l'Ouest ────────────────────────────────────────────────── */
  moyen('orange-ouest', 'Orange Money', 'afrique-ouest', ['titulaire', 'numero', 'pays'], 'orange'),
  moyen('wave', 'Wave', 'afrique-ouest', ['titulaire', 'numero', 'pays'], 'wave'),
  moyen('mtn-ouest', 'MTN Mobile Money', 'afrique-ouest', ['titulaire', 'numero', 'pays'], 'mtn'),
  moyen('moov', 'Moov Money', 'afrique-ouest', ['titulaire', 'numero', 'pays'], 'moov'),
  moyen('airtel-ouest', 'Airtel Money', 'afrique-ouest', ['titulaire', 'numero', 'pays'], 'airtel'),
  moyen('telecel', 'Telecel Cash', 'afrique-ouest', ['titulaire', 'numero', 'pays'], 'telecel'),
  moyen('free-money', 'Free Money', 'afrique-ouest', ['titulaire', 'numero', 'pays'], 'free'),

  /* ── Afrique centrale ──────────────────────────────────────────────────── */
  moyen('mtn-centre', 'MTN Mobile Money', 'afrique-centrale', ['titulaire', 'numero', 'pays'], 'mtn'),
  moyen('airtel-centre', 'Airtel Money', 'afrique-centrale', ['titulaire', 'numero', 'pays'], 'airtel'),
  moyen('orange-centre', 'Orange Money', 'afrique-centrale', ['titulaire', 'numero', 'pays'], 'orange'),
  moyen('mpesa-centre', 'M-Pesa', 'afrique-centrale', ['titulaire', 'numero', 'pays'], 'mpesa'),
  moyen('afrimoney', 'Afrimoney', 'afrique-centrale', ['titulaire', 'numero', 'pays'], 'afrimoney'),

  /* ── Afrique australe ──────────────────────────────────────────────────── */
  moyen('mpesa-sud', 'M-Pesa', 'afrique-australe', ['titulaire', 'numero', 'pays'], 'mpesa'),
  moyen('mtn-sud', 'MTN Mobile Money', 'afrique-australe', ['titulaire', 'numero', 'pays'], 'mtn'),
  moyen('airtel-sud', 'Airtel Money', 'afrique-australe', ['titulaire', 'numero', 'pays'], 'airtel'),
  moyen('ecocash', 'EcoCash', 'afrique-australe', ['titulaire', 'numero', 'pays'], 'ecocash'),
  moyen('onemoney', 'OneMoney', 'afrique-australe', ['titulaire', 'numero', 'pays'], 'onemoney'),
  moyen('mukuru', 'Mukuru', 'afrique-australe', ['titulaire', 'numero', 'pays'], 'mukuru'),

  /* ── Afrique du Nord ───────────────────────────────────────────────────── */
  moyen('vodafone-cash', 'Vodafone Cash', 'afrique-nord', ['titulaire', 'numero', 'pays'], 'vodafone'),
  moyen('orange-cash', 'Orange Cash', 'afrique-nord', ['titulaire', 'numero', 'pays'], 'orange'),
  moyen('etisalat-cash', 'Etisalat Cash', 'afrique-nord', ['titulaire', 'numero', 'pays'], 'etisalat'),
  moyen('fawry', 'Fawry', 'afrique-nord', ['titulaire', 'numero', 'pays'], 'fawry'),
  moyen('instapay', 'InstaPay', 'afrique-nord', ['identifiant', 'pays'], 'instapay'),
  moyen('baridimob', 'BaridiMob', 'afrique-nord', ['titulaire', 'numero', 'pays'], 'baridimob'),
  moyen('cashplus', 'Cash Plus', 'afrique-nord', ['titulaire', 'numero', 'pays'], 'cashplus'),
  moyen('wafacash', 'Wafacash', 'afrique-nord', ['titulaire', 'numero', 'pays'], 'wafacash'),
  moyen('inwi', 'Inwi Money', 'afrique-nord', ['titulaire', 'numero', 'pays'], 'inwi'),
  moyen('d17', 'D17', 'afrique-nord', ['titulaire', 'numero', 'pays'], 'd17'),

  /* ── Europe ────────────────────────────────────────────────────────────── */
  moyen('sepa', 'Virement bancaire SEPA', 'europe', ['beneficiaire', 'banque', 'compte', 'swift', 'pays'], 'sepa',
    'Le SWIFT n’est nécessaire que si le payeur se trouve hors de la zone SEPA.'),
  moyen('paypal', 'PayPal', 'europe', ['email', 'lien', 'pays'], 'paypal',
    'Attention aux frais : PayPal prélève une commission sur les envois internationaux.'),
  moyen('revolut', 'Revolut', 'europe', ['identifiant', 'lien', 'pays'], 'revolut'),
  moyen('wise', 'Wise', 'europe', ['email', 'lien', 'pays'], 'wise',
    'Wise convient bien aux envois entre pays différents, avec un taux de change réel.'),
  moyen('carte-europe', 'Carte bancaire ou lien de paiement', 'europe', ['lien', 'precision', 'pays'], 'carte',
    'N’utilisez ce moyen que si vous disposez réellement d’un lien de paiement sécurisé.'),

  /* ── Canada et Amérique du Nord ────────────────────────────────────────── */
  moyen('virement-nord', 'Virement bancaire', 'amerique-nord', ['beneficiaire', 'banque', 'compte', 'swift', 'pays'], 'banque'),
  moyen('interac', 'Interac e-Transfer', 'amerique-nord', ['email', 'pays'], 'interac',
    'Disponible au Canada uniquement. Le payeur envoie à l’adresse e-mail indiquée.'),
  moyen('paypal-nord', 'PayPal', 'amerique-nord', ['email', 'lien', 'pays'], 'paypal'),
  moyen('wise-nord', 'Wise', 'amerique-nord', ['email', 'lien', 'pays'], 'wise'),
  moyen('revolut-nord', 'Revolut', 'amerique-nord', ['identifiant', 'lien', 'pays'], 'revolut',
    'Revolut n’est pas disponible dans tous les pays d’Amérique du Nord.'),

  /* ── Amérique latine ───────────────────────────────────────────────────── */
  moyen('virement-latam', 'Virement bancaire', 'amerique-latine', ['beneficiaire', 'banque', 'compte', 'swift', 'pays'], 'banque'),
  moyen('mercado', 'Mercado Pago ou autre service local', 'amerique-latine', ['identifiant', 'lien', 'pays'], 'mercado'),

  /* ── Autres ────────────────────────────────────────────────────────────── */
  moyen('virement-autre', 'Virement bancaire international', 'autres', ['beneficiaire', 'banque', 'compte', 'swift', 'pays'], 'banque'),
  moyen('personnalise', 'Autre moyen non répertorié', 'autres', ['titulaire', 'numero', 'pays', 'precision'], 'autre',
    'Décrivez clairement comment vous recevez l’argent : le pharmacien doit pouvoir payer sans vous rappeler.')
];

export const REGIONS = [
  { id: 'afrique-est', nom: 'Afrique de l’Est' },
  { id: 'afrique-ouest', nom: 'Afrique de l’Ouest' },
  { id: 'afrique-centrale', nom: 'Afrique centrale' },
  { id: 'afrique-australe', nom: 'Afrique australe' },
  { id: 'afrique-nord', nom: 'Afrique du Nord' },
  { id: 'europe', nom: 'Europe' },
  { id: 'amerique-nord', nom: 'Canada et Amérique du Nord' },
  { id: 'amerique-latine', nom: 'Amérique latine' },
  { id: 'autres', nom: 'Autres moyens' }
];

export function moyenParId(id) {
  return MOYENS.find((m) => m.id === id) || null;
}

/**
 * Vérifie les informations de réception d'un moyen choisi.
 * On ne stocke JAMAIS un moyen incomplet : un partenaire qui affiche
 * « Orange Money » sans numéro fait perdre l'argent du pharmacien.
 */
export function verifierMoyen(id, valeurs = {}) {
  const m = moyenParId(id);
  if (!m) return { ok: false, erreurs: { _: 'Moyen de paiement inconnu.' } };
  const erreurs = {};
  for (const cle of m.champs) {
    const champ = CHAMPS[cle];
    const v = String(valeurs[cle] ?? '').trim();
    if (champ.requis && !v) erreurs[cle] = `${champ.label} est nécessaire.`;
  }
  /* le téléphone doit avoir l'air d'un téléphone, et l'e-mail d'un e-mail */
  if (valeurs.numero && String(valeurs.numero).replace(/[^0-9]/g, '').length < 6) {
    erreurs.numero = 'Ce numéro semble incomplet.';
  }
  if (valeurs.email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(String(valeurs.email))) {
    erreurs.email = 'Cette adresse e-mail n’est pas valide.';
  }
  if (valeurs.lien && !/^https?:\/\/.+/i.test(String(valeurs.lien))) {
    erreurs.lien = 'Un lien doit commencer par http:// ou https://.';
  }
  return { ok: Object.keys(erreurs).length === 0, erreurs };
}

/**
 * Garde-fou de sécurité : refuse toute valeur qui ressemble à un secret.
 * Le partenaire ne doit jamais saisir un mot de passe bancaire ici, et la
 * plateforme ne doit jamais le lui demander.
 */
const MOTS_INTERDITS = /mot de passe|password|code pin|\bpin\b|\botp\b|code secret|réponse secrète|cvv|mot de passe bancaire/i;
export function contientUnSecret(valeurs = {}) {
  for (const [k, v] of Object.entries(valeurs)) {
    const label = CHAMPS[k]?.label ?? k;
    if (MOTS_INTERDITS.test(String(v))) return label;
  }
  return null;
}
