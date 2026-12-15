# Intégration de l’API de licences — guide du développeur

**Pour qui ?** Le développeur de la plateforme d’un partenaire PharmaCaisse POS
qui veut **générer les clés d’abonnement automatiquement** — par exemple dès
qu’un client a payé par mobile money — sans intervention d’une personne.

**En une phrase :** votre serveur appelle une fonction avec votre **clé API** et
le code appareil du client ; il reçoit la clé d’activation, valable par
l’application PharmaCaisse POS exactement comme si le délégué l’avait émise à la
main depuis le portail.

---

## 1. Ce que vous recevez

- votre **clé API** (dans le portail, menu **API**) — c’est votre identifiant ;
- l’adresse de la base : `https://bcjrtulmrwfjpejobgvc.supabase.co` ;
- la **clé publique** Supabase (elle est dans le code de toute page du portail,
  `sb_publishable_…`) : elle n’autorise rien par elle-même, elle ouvre l’accès
  réseau ; c’est votre clé API qui vous identifie.

## 2. Générer une clé — la seule requête nécessaire

```
POST https://bcjrtulmrwfjpejobgvc.supabase.co/rest/v1/rpc/generer_cle_api
Content-Type: application/json
apikey: <clé publique Supabase>

{
  "p_cle_api":  "VOTRE_CLE_API",
  "p_appareil": "PC-A1B2C3D4E5F6",
  "p_offre":    "M"
}
```

- `p_appareil` : le **code appareil** affiché chez le client dans
  Paramètres → Licence (2 à 64 caractères).
- `p_offre` : `M` (mensuelle, 30 jours) ou `Y` (annuelle, 365 jours).

**Réponse (200) :**

```json
{
  "cle": "STOCKIA-M-20270114-A1B2C3D4E5F6",
  "offre": "M",
  "appareil": "PC-A1B2C3D4E5F6",
  "expire_le": "2027-01-14",
  "part_partenaire": 6.00,
  "part_montherik": 8.99,
  "emise_le": "2026-12-15T10:12:03.412+00:00"
}
```

La clé est **liée à l’appareil** : elle ne fonctionne que pour ce code appareil.
Transmettez-la au client (WhatsApp, SMS, écran de paiement) : il la colle dans
Paramètres → Licence → Activer. Rien d’autre à faire.

### Exemple Node.js

```js
async function emettreCle({ codeAppareil, offre }) {
  const r = await fetch('https://bcjrtulmrwfjpejobgvc.supabase.co/rest/v1/rpc/generer_cle_api', {
    method: 'POST',
    headers: {
      'apikey': '<clé publique Supabase>',
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      p_cle_api: process.env.CLE_API_PARTENAIRE,
      p_appareil: codeAppareil,
      p_offre: offre            // 'M' ou 'Y'
    })
  });
  if (!r.ok) throw new Error(await r.text());
  return r.json();              // { cle, expire_le, ... }
}
```

### Exemple cURL

```bash
curl -s -X POST 'https://bcjrtulmrwfjpejobgvc.supabase.co/rest/v1/rpc/generer_cle_api' \
  -H 'apikey: <clé publique Supabase>' \
  -H 'Content-Type: application/json' \
  -d '{"p_cle_api":"VOTRE_CLE_API","p_appareil":"PC-A1B2C3D4E5F6","p_offre":"M"}'
```

## 3. Branchement mobile money — le schéma conseillé

```
le client paie sur votre plateforme (mobile money)
        │
        ▼
votre serveur vérifie le paiement (webhook opérateur ou contrôle manuel)
        │
        ▼
POST generer_cle_api  →  { cle, expire_le }
        │
        ▼
vous remettez la clé au client (WhatsApp, écran, SMS)
```

- Générez la clé **après** confirmation du paiement, jamais avant : une clé
  émise est comptée et facturée.
- Chaque clé émise apparaît dans le portail (menu **Ventes**) et sur la
  facture des 30 jours — votre plateforme et le portail racontent la même chose.
- Conservez la réponse (clé, expiration) : le support Montherik pourra
  retrouver la vente par code appareil.

## 4. Erreurs

| Réponse | Message | Ce qu’il faut faire |
|---|---|---|
| 400 | `CLE_API_INCONNUE : …` | clé API erronée — la voir dans le portail (menu API) |
| 400 | `APPAREIL_INVALIDE : …` | code appareil vide ou trop court |
| 400 | `OFFRE_INVALIDE : …` | `p_offre` doit être `M` ou `Y` |
| 400 | `GENERATION_SUSPENDUE : …` | facture échue non réglée — le portail l’explique aussi (menu Facture) ; la génération reprend dès que la direction confirme le paiement |
| 400 | `SECRET_ABSENT : …` | le secret de licence n’est pas encore installé côté Montherik |

## 5. Le code partenaire (MTP2)

Le code que les pharmacies saisissent (format alphanumérique, calculé depuis
votre numéro WhatsApp) ne passe **pas** par cette API : il est calculé par le
protocole **MTP2**, copie conforme de celui de l’application
(`public/mtp2.js` dans le portail). Côté page :

```js
const r = encoderCodePartenaire('+243810000001', 'CD');
// r.ok === true, r.code = 'KWH5NAB6UCN3', r.numero = '243810000001'
```

Si vous voulez l’afficher sur votre plateforme, utilisez ce module — jamais une
autre implémentation : deux calculs, deux codes, un partenaire mal payé.

## 6. Sécurité — les règles du jeu

- La **clé API est personnelle** : quiconque la détient émet des clés en votre
  nom. Serveur uniquement, jamais dans une page web ni une application mobile.
- Vous pouvez la **tourner** à tout moment (portail → menu API → Régénérer) :
  l’ancienne cesse de fonctionner aussitôt.
- Votre clé API n’ouvre que l’émission de clés (et le compte de vos propres
  ventes via le portail) : pas de lecture des autres partenaires, pas de
  factures, pas de paiements.
- Les clés générées par l’API sont **les mêmes** que celles du portail : même
  moteur, même secret, même format. Aucune différence pour le client.

## 7. Tarifs (rappel)

| Offre | Prix public | Votre part (40 %) | Montherik (60 %) |
|---|---|---|---|
| `M` Mensuelle (30 jours) | 14,99 $ | 6,00 $ | 8,99 $ |
| `Y` Annuelle (365 jours) | 149,99 $ | 60,00 $ | 89,99 $ |

Le portail additionne vos parts automatiquement ; la facture des 30 jours
reprend ces montants.

---

Une question technique ? contact@montherik.com · WhatsApp +243 983 009 563.
